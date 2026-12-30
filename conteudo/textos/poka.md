# ideia
## O nome antigo ofendia, e a troca virou parte da ideia
Nas fábricas da Toyota, os primeiros dispositivos desse tipo se chamavam *baka-yoke*, "à prova de bobos". Mais tarde se reconheceu que a palavra ofendia quem trabalhava, e ela virou *poka-yoke*, à prova de erros. Gabriel Vidor e Tarcísio Saurin, da Universidade Federal do Rio Grande do Sul, contam essa passagem no começo da revisão que fizeram sobre o assunto [@vidor2011, p. 345].

A troca de nome é também uma troca de teoria. "À prova de bobos" supõe dois tipos de gente, a que erra e a que não erra. "À prova de erros" supõe um tipo só. Quando Fábio perguntou quem tinha digitado as 48 caixas, ele estava na primeira teoria. Ione passou para a segunda ao perguntar em que momento já dava para saber.

A ideia é mais velha que o nome. John Grout, que escreveu o manual do governo dos Estados Unidos sobre o tema na saúde, aponta um caso de 1853: Elisha Otis subiu em um elevador diante do público, mandou cortar o cabo, e um freio automático o segurou [@grout2007, p. 3]. O que os japoneses fizeram nos anos 1960 foi dar método a um bom senso espalhado.

## Erro, defeito e dano são três momentos
Metade da confusão some quando se separam três palavras que a conversa comum usa como sinônimos.

::: definicao Erro, defeito e dano, nesta aula
**Erro** é a ação ou decisão que sai diferente do que deveria. **Defeito** é o resultado errado que ela deixa. **Dano** é o que alguém sofre por causa do defeito. Um controle pode agir antes do erro, entre o erro e o defeito, ou entre o defeito e o dano.
:::

No caso da escola Sul, o erro foi escrever 48 pensando em unidades. O defeito foi um pedido de 48 caixas. O dano foi a geladeira cheia e o leite perdido. O formulário novo não impede Teresinha de digitar 48. Ele impede que o erro vire defeito.

A distinção tem peso. Vidor e Saurin examinaram 19 definições de poka-yoke publicadas e notaram que a maioria fala em prevenir defeitos ou detectar erros sem separar uma coisa da outra. Eles propõem a divisão: um dispositivo que detecta o **erro** é preventivo, porque o defeito ainda não existe; um que detecta o **defeito** é reativo [@vidor2011, p. 351]. Quando alguém vender um "poka-yoke", a primeira pergunta é qual dos dois.

## Por que procurar culpado parece funcionar
A primeira pergunta de Fábio não veio de maldade. Nelson Repenning e John Sterman lembram que a psicologia tem um nome para esse reflexo, o erro fundamental de atribuição: ver a causa de um problema no caráter de quem estava lá, e não no sistema em que a pessoa estava [@repenning2001, p. 76]. A causa mais visível de um pedido errado é a mão que digitou. O formulário não estava na sala para ser interrogado.

O reflexo se alimenta sozinho. Depois da bronca, o erro raro demora a voltar, porque é raro. Quem deu a bronca vê o silêncio e conclui que ela funcionou. Seis meses depois outra pessoa pede 48 caixas, e a conclusão passa a ser que aquela também é desatenta. Em nenhum momento a informação "o formulário não diz que é de caixa" chega a quem poderia mudá-lo.

Há um custo a mais, que não aparece em relatório. Quem pode ser punido por contar um erro conta menos. A organização perde os avisos justamente onde o processo é pior, e o assunto continua em [aula:segpsico].

Trocar a pergunta não dispensa ninguém de responder pelo que faz. Alguém que desliga uma proteção para ganhar um bônus tomou uma decisão, e decisão se discute com a pessoa. O critério prático é imaginar outra profissional competente no mesmo lugar, com a mesma tela e a mesma pressa. Se ela também poderia ter pedido 48 caixas, o problema é do lugar.

## Três inspeções, três distâncias da origem
Shigeo Shingo, o engenheiro que organizou o método, classificou as inspeções pelo que elas conseguem evitar. A versão abaixo segue o resumo de Vidor e Saurin [@vidor2011, p. 348-351]; os exemplos são da aula.

| Inspeção | O que olha | O que evita | Na prefeitura |
|---|---|---|---|
| Por julgamento | O produto pronto | Que o defeito chegue a quem usa | A cozinha confere o caminhão |
| Informativa | O defeito, com aviso a quem fez | Que ele se repita muitas vezes | Relatório mensal de pedidos devolvidos |
| Na fonte | A condição que gera o erro | Que o defeito exista | O formulário recusa na hora |

Repare no que muda de uma linha para a outra: o tamanho do ciclo entre errar e saber. Um mês, no relatório. Dois dias, no caminhão. Dois segundos, no formulário. Quanto menor o ciclo, mais a pessoa ainda se lembra do que queria. O gráfico de [aula:controle] é uma inspeção informativa, e Shingo o colocava nessa categoria: ótimo para mostrar **onde** pôr uma barreira, e tarde demais para ser a barreira.

```svg alt="Três pontos em uma linha: o formulário avisa em 2 segundos, o caminhão em 2 dias e o relatório em 1 mês; cada um tem uma barra maior que a anterior" legenda="Desça pela linha do tempo. A barra é o tempo entre o erro e o aviso, em tamanho ilustrativo. Quanto mais longe da origem, mais gente já pagou pelo erro e menos se sabe sobre ele."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><path d="M44 34V268" stroke="#64748b" stroke-width="4"/><circle cx="44" cy="44" r="11" fill="#12302a" stroke="#34d399" stroke-width="3"/><text x="68" y="42" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Na fonte: o formulário</text><text x="68" y="63" font-size="15" fill="#a9b7c6" text-anchor="start">a pessoa ainda lembra o que queria</text><rect x="68" y="72" width="20" height="10" rx="5" fill="#34d399"/><text x="96" y="82" font-size="15" fill="#e6edf3" text-anchor="start">2 segundos</text><circle cx="44" cy="128" r="11" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="68" y="126" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Na chegada: o caminhão</text><text x="68" y="147" font-size="15" fill="#a9b7c6" text-anchor="start">o leite já foi comprado</text><rect x="68" y="156" width="110" height="10" rx="5" fill="#facc15"/><text x="186" y="166" font-size="15" fill="#e6edf3" text-anchor="start">2 dias</text><circle cx="44" cy="212" r="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="68" y="210" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">No relatório do mês</text><text x="68" y="231" font-size="15" fill="#a9b7c6" text-anchor="start">ninguém sabe mais por quê</text><rect x="68" y="240" width="250" height="10" rx="5" fill="#fb8b8b"/><text x="326" y="250" font-size="15" fill="#e6edf3" text-anchor="start">1 mês</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M44 44V212"/></circle><text x="200" y="300" font-size="15" fill="#e6edf3" text-anchor="middle">A barra é o tempo entre errar e saber.</text></svg>
```

## Dispositivo, procedimento ou sistema
As 19 definições que Vidor e Saurin compararam discordam em um ponto que parece pequeno. Para 63% delas, o poka-yoke é um **dispositivo**. Para 21%, é um procedimento, método ou técnica. Para 16%, é um **sistema** [@vidor2011, p. 353].

A escolha da palavra muda o que se compra. Quem pensa em dispositivo pede um orçamento, instala e risca o item da lista. Quem pensa em procedimento escreve uma instrução e treina. Quem pensa em sistema pergunta também quem alimenta, quem testa, quem atende a exceção e quando desligar. Os dois autores ficam com a terceira, e a razão deles é prática: sensores falham, processos mudam, e nada disso cabe na palavra "dispositivo".

Existe uma quarta posição, que eles não discutem e que a parte sobre o que dá errado apresenta: a de que o importante não é o tipo da barreira, e sim o encaixe entre ela e o erro. As duas ideias se completam. O sistema diz como manter. O encaixe diz se vale a pena manter aquele.

## Quatro forças, dois momentos
Grout organiza os dispositivos em duas perguntas. Quando ele age: antes do erro ou depois? E o que ele faz: força o caminho certo, para o processo, avisa ou dá uma pista aos sentidos? A ordem de preferência dele vai do que menos depende de atenção ao que mais depende [@grout2007, p. 9-10].

| Força | Antes do erro | Depois do erro, antes do dano |
|---|---|---|
| Forçar o certo | A lista só mostra "caixa" para leite | O sistema converte 48 unidades em 4 caixas e pede confirmação |
| Parar | O botão de enviar fica apagado | O pedido fica retido em Compras |
| Avisar | "Leite se pede por caixa" ao abrir o item | "Você pediu 48 caixas: cerca de 576 litros" |
| Dar uma pista | O desenho de uma caixa ao lado do campo | O total aparece em letra grande |

A tabela usa um número inventado, 12 litros por caixa. Ela serve também de lista de ideias. Quando uma equipe só consegue pensar em "colocar um aviso", percorra as oito casas: quase sempre aparece uma opção mais forte pelo mesmo preço.

O aviso "cerca de 576 litros" parece fraco, e às vezes é a melhor compra. Ele não impede nada. Traduz a unidade para uma quantidade que Teresinha conhece com o corpo, e o engano salta aos olhos dela.

## Nem todo erro cabe em uma barreira
Donald Norman separou dois tipos de erro que pedem remédios diferentes. No **deslize**, a intenção estava certa e a execução saiu errada: a pessoa sabia o que queria e apertou outra coisa [@norman1983]. No **engano**, a própria intenção estava errada: ela fez exatamente o que queria, e o que queria não servia.

Um dispositivo só consegue barrar o que contraria uma resposta certa conhecida de antemão. Por isso Grout conclui que o poka-yoke funciona melhor contra deslizes que contra enganos [@grout2007, p. 3]. O catálogo sabe que leite vem em caixa. Ele não sabe se a escola Sul deveria ter pedido leite.

| | Deslize | Engano |
|---|---|---|
| Exemplo | Digitou 48 no campo errado | Pediu leite para uma semana de férias |
| A pessoa percebe? | Costuma perceber, se vir o resultado | Não percebe, porque concorda com o que fez |
| O que ajuda | Barreira, valor já preenchido, desfazer | Informação no momento da decisão, conversa, outra pessoa que discorde |
| O que não ajuda | Treinamento | Travar o formulário |

O caso real é mais teimoso que a tabela. O erro das 48 caixas foi um pouco dos dois: a intenção estava certa ("48 leites") e a leitura do formulário estava errada. Quem investiga deve perguntar o que a pessoa **achava que estava fazendo**, e só depois escolher o remédio.

## Quem cuida faz parte do dispositivo
A aula insiste em um dono, e a pesquisa dá um motivo forte. Vidor e Saurin compararam cinco roteiros conhecidos para criar poka-yokes. Todos param na implantação. Nenhum diz como manter o dispositivo, como saber se ele ainda funciona nem quando retirá-lo [@vidor2011, p. 358-360]. O que um processo não previu, ninguém faz.

Por isso esta aula define o controle pelo conjunto, e a definição é nossa: **uma regra, um ponto do processo em que ela age, uma resposta para o que ela não conhece, um teste que mostra que ela está viva e uma pessoa que responde por tudo isso**. Tire qualquer uma das cinco partes e sobra um objeto que já foi um controle.

## Vizinhos com que a ideia é confundida
- **Validação de dados.** É a forma que o poka-yoke toma em um sistema. A escolha entre barrar, avisar e separar para análise está em [aula:gate].
- **Restrição no banco.** A mesma regra escrita onde nenhum programa consegue contorná-la, em [aula:restricao0].
- **Fazer duas vezes com um só efeito.** Em vez de impedir o clique repetido, torna-o inofensivo. É outra família de defesa, em [aula:idem].
- **Controle de auditoria.** Precisa também deixar prova para quem está de fora. Veja [aula:controleevidencia].
- **Checklist.** Ajuda a memória e não impede nada. É a linha "dar uma pista", com disciplina em volta.

# imagine
## O que a máquina de lavar ensina e o que ela cala
**Onde acerta.** A trava da porta não dá aula de segurança. Ela age no único momento em que importa, custa pouco e não cansa ninguém. E não acusa: ninguém se sente vigiado por uma porta.

**Onde engana.** A máquina conhece todas as situações possíveis. Porta aberta ou fechada, e mais nada. O formulário da prefeitura vive em um mundo que muda: entra feijão, muda o fornecedor, a caixa passa de 12 para 10 litros. Trava de lavadora se instala e se esquece. Catálogo esquecido vira a causa do próximo erro.

**O que esconde.** Um dia a trava quebra, e a máquina não liga com a porta fechada. Alguém descobre que um pedaço de fita no sensor resolve. A roupa volta a ser lavada, e a proteção acabou sem que nada na cozinha pareça diferente. Esta aula passa boa parte do tempo nesse pedaço de fita.

# preveja
## "Vou prestar mais atenção" é a previsão que mais falha
Pergunte em uma reunião o que fazer depois de um erro, e as primeiras respostas serão treinar, avisar e reforçar a regra. Isso foi contado. Kathryn Kellogg e colegas leram 302 investigações de acidentes feitas ao longo de oito anos em um grande hospital universitário dos Estados Unidos. As equipes propuseram 731 soluções. As mais comuns foram treinamento, com 20%, mudança de processo, com 19,6%, e reforço de norma, com 15,2%. Vários tipos de acidente se repetiram apesar das investigações repetidas [@kellogg2016].

O estudo mostra que a repetição e as soluções fracas andaram juntas em um hospital. Não prova que uma causou a outra. Mas a preferência por elas tem uma explicação que você pode testar em si: treinar e avisar não mexem no trabalho de quem decide. Mudar o formulário mexe no orçamento, no sistema e na agenda de alguém.

## A atenção tem prazo, e ele é curto
Lisanne Bainbridge resumiu em 1983 o que os estudos de vigilância já mostravam: nem uma pessoa muito motivada consegue manter a atenção visual efetiva em algo em que quase nada acontece por mais de cerca de meia hora [@bainbridge1983, p. 776]. Quem confere pedidos quase sempre certos está exatamente nessa situação. O erro raro é o mais difícil de ver, porque os cem anteriores ensinaram que não há nada para ver.

Os avisos na tela sofrem do mesmo mal. Heleen van der Sijs e colegas reuniram 17 trabalhos sobre alertas de segurança em sistemas de prescrição. As médicas e os médicos passaram por cima de 49% a 96% deles. A revisão não conclui que eram descuidados. Muitas vezes o alerta estava errado ou não servia para aquele paciente, e ignorá-lo era a decisão correta [@vandersijs2006]. A culpa do aviso ignorado costuma ser do aviso.

::: exemplo Três previsões que a conta desmente
**"O controle acerta 95% das vezes, então posso confiar na recusa."** Depende de quantos erros existem. A próxima parte faz a conta: com erro raro, a maior parte das recusas cai sobre quem estava certo.

**"Duas pessoas conferindo é o dobro de segurança."** Só se uma não souber o que a outra viu.

**"Se nunca deu problema, o controle funciona."** Um controle quebrado que deixa passar tudo também nunca dá problema, até o dia em que o erro aparece.
:::

## Consertar cedo é sempre mais barato?
"Na origem" soa como lei econômica. Muita gente repete que um defeito custa dez vezes mais a cada etapa que avança. Tim Menzies e colegas foram procurar o efeito em 171 projetos de software feitos entre 2006 e 2014 e não encontraram evidência dele: resolver um problema tarde não exigiu, de forma consistente, mais esforço que resolvê-lo cedo [@menzies2016].

O resultado tem contexto. Todos os projetos usavam um mesmo método disciplinado, criado pelo instituto em que dois dos autores trabalhavam, e a medida foi o esforço de quem conserta. O dano de quem sofreu o defeito ficou de fora.

A diferença ajuda a escolher bem as palavras. O argumento desta aula para agir na origem **não** é que o conserto seja sempre mais barato. São dois outros. Perto da origem, quem errou ainda lembra o que queria. E entre a origem e o fim existem pessoas que não erraram e pagam assim mesmo: o motorista, a cozinha, quem ficou sem lanche. Se alguém lhe apresentar o múltiplo de dez como fato, peça o estudo.

::: experimento A folha de cem linhas
Prepare uma lista de cem pedidos fictícios, com item, quantidade e unidade. Plante cinco erros: três óbvios e dois discretos. Peça a quatro pessoas que confiram a lista, sem dizer quantos erros existem. Anote quem achou o quê e em que linha.

Em seguida, entregue a mesma folha a uma quinta pessoa, com os vistos de uma colega à vista. Compare.

Três coisas costumam aparecer e merecem conversa. Os erros do fim da lista escapam mais que os do começo. Os vistos alheios encurtam a leitura. E quase ninguém pergunta qual é a regra antes de começar. Com cinco pessoas, isto é uma demonstração para pensar junto, e não uma medida.

Termine com a pergunta de Ione: quais dos cinco erros o formulário já poderia saber?
:::

# rodar
## A recusa certa e a recusa injusta
Um controle toma uma decisão sobre cada pedido, e erra de dois modos, como todo classificador. Deixa passar o errado, ou barra o certo. A pergunta de quem é barrado é uma só: "quando ele me recusa, qual a chance de eu estar mesmo errada?".

Chame de $e$ a fração de pedidos com erro, de $d$ a chance de o controle pegar um erro e de $f$ a chance de ele barrar um pedido certo. A fração de recusas justas é

$$ P(\text{erro} \mid \text{recusa}) = \frac{e\,d}{e\,d + (1-e)\,f} $$

::: exemplo O mesmo controle, duas prefeituras
Um formulário pega 95% dos erros e barra 1% dos pedidos certos. Os números são inventados. São mil pedidos por mês.

**Prefeitura A, com 2% de erro.** Vinte pedidos errados, 19 recusados. Dos 980 certos, 9,8 recusados. Duas em cada três recusas são justas (66%).

**Prefeitura B, com 0,2% de erro.** Dois errados, 1,9 recusado. Dos 998 certos, 10 recusados. Só 16% das recusas são justas.
:::

O controle é idêntico, e a experiência de quem usa é oposta. Na prefeitura B, cinco em cada seis pessoas barradas estavam certas. Elas vão reclamar, com razão, e em seguida vão achar um atalho. Daqui sai uma consequência que parece paradoxo: **quanto melhor a equipe trabalha, mais injusto o controle fica**. Um dispositivo que era bom no começo pode piorar sem ter mudado, porque os erros que ele pegava acabaram.

Por isso o relatório mensal de Ione precisa de duas colunas, e não de uma: quantos recusou e quantos recusou **com razão**. Só a segunda diz se ele ainda merece existir.

## Parar, avisar ou deixar passar: a conta
Agora dá para escolher a resposta do controle com um critério. Suponha que o controle desconfie de um pedido, com probabilidade $p$ de estar errado. Parar custa $C_p$ se o pedido estava certo. Deixar passar custa $C_e$ se estava errado.

::: teorema O limiar da parada
Parar custa menos, em média, quando $p > \dfrac{C_p}{C_p + C_e}$.
:::

::: demonstracao
Parar só dá prejuízo quando o pedido estava certo: custo esperado $(1-p)\,C_p$. Deixar passar só dá prejuízo quando estava errado: $p\,C_e$. Parar é melhor se $(1-p)C_p < p\,C_e$, isto é, $C_p < p\,(C_p + C_e)$. Dividindo por $C_p + C_e$, sai o limiar.
:::

Dois casos mostram o alcance da fórmula.

- **Leite na escola.** Parar custa um telefonema, digamos 10 reais. O erro custa 600. O limiar é $10/610 = 1{,}6\%$. É suficiente uma desconfiança pequena para compensar a parada.
- **Remédio de urgência.** Parar um pedido certo pode custar uma vida. O limiar sobe muito, e diante de uma desconfiança pequena o controle deveria avisar com força e deixar a pessoa decidir.

A primeira passada disse que em um pronto-socorro a resposta muda. Agora você sabe o que, na conta, a faz mudar. O valor de $C_p$ raramente é perguntado, porque quem paga por ele, a pessoa que espera, não está na reunião em que o controle é desenhado.

::: limite O que a conta não vê
Ela trata os custos como números somáveis e do mesmo dono. Quando o custo de parar cai sobre uma pessoa e o ganho fica com outra, o limiar correto na média pode ser injusto para quem é barrado sempre. A parte sobre o que dá errado traz um caso em que isso foi medido.
:::

## Conferir em dupla: a conta que muda tudo é a da cópia
O desafio da primeira passada mostrou que copiar metade das vezes leva de 4 para 12 erros. O resultado é um caso de uma fórmula geral.

::: teorema Copiar é o mesmo que estar correlacionado
Cada pessoa deixa passar um erro com probabilidade $q$. A segunda copia o visto da primeira com probabilidade $c$; caso contrário, confere de forma independente. A chance de o erro passar pelas duas é
$$ P = q^2 + c\,q(1-q), $$
e $c$ é exatamente a correlação entre as falhas das duas.
:::

::: demonstracao
O erro passa pela primeira com probabilidade $q$. Dado isso, passa pela segunda com certeza se ela copia, e com probabilidade $q$ se não copia. Então $P = q\,[c + (1-c)q] = q^2 + c\,q - c\,q^2 = q^2 + c\,q(1-q)$.

A segunda também falha com probabilidade total $q$: copiando, repete a primeira; conferindo, falha com $q$. Assim, a covariância das falhas é $P - q^2 = c\,q(1-q)$. A variância de cada uma é $q(1-q)$. A correlação é o quociente, $c$.
:::

Com $q = 0{,}2$ e $c = 0{,}5$: $0{,}04 + 0{,}5 \times 0{,}16 = 0{,}12$. Confere com os 12 da primeira passada.

A fórmula ensina onde pôr o esforço. Treinar as duas pessoas para falhar menos, de 20% para 15%, com a cópia em metade das vezes, leva de 12 para 8,6 erros. Eliminar a cópia, sem treinar ninguém, leva de 12 para 4. A independência vale mais que a atenção, e custa uma mudança de formulário: a segunda pessoa escreve o que leu antes de ver o que a primeira escreveu.

## Quando a terceira pessoa atrapalha
Se duas ajudam pouco, por que não três? Scott Sagan, de Stanford, estudou a pergunta em um lugar em que ela é grave, a guarda de instalações nucleares, e mostrou três caminhos pelos quais acrescentar proteção piora a segurança [@sagan2004, p. 937].

1. **Causa comum.** O reforço traz um modo novo de derrubar todos de uma vez. Um motor a mais no avião segura o voo quando outro para, e é mais um que pode pegar fogo.
2. **Uma conta com a outra.** Máquinas redundantes não sabem que têm companhia. Pessoas sabem, e relaxam.
3. **Compensação.** Quem se sente protegido acelera.

O programa refaz as duas primeiras curvas do artigo. Uma proteção sozinha funciona 75% das vezes. Na coluna da causa comum, 4 em cada 10 falhas derrubam as outras. Na última, cada pessoa a mais reduz em 15 pontos a confiabilidade de todas. São hipóteses de Sagan para ilustrar a forma, e não medidas.

```python rodar
def independentes(n, falha=0.25):
    return 1 - falha**n


def com_causa_comum(n, falha=0.25, comum=0.4):
    nenhuma_grave = (1 - falha * comum) ** n
    todas_leves = (falha * (1 - comum)) ** n
    return nenhuma_grave - todas_leves


def com_folga(n, falha=0.25, queda=0.15):
    cada = max(0.0, 1 - falha - queda * (n - 1))
    return 1 - (1 - cada) ** n


print("pessoas  máquinas  causa comum  confiam nas outras")
for n in range(1, 6):
    a, b, c = independentes(n), com_causa_comum(n), com_folga(n)
    print(f"{n:7}  {a:8.1%}  {b:11.1%}  {c:19.1%}")
```

```svg alt="Três curvas para uma a cinco proteções. A primeira sobe de 75% a quase 100%. A segunda sobe a 79% e cai a 59%. A terceira sobe a 84% e cai a 56%" legenda="Linha cheia: proteções independentes. Tracejada: uma falha pode derrubar todas. Pontilhada: cada pessoa relaxa por ter companhia. A segunda proteção ajuda nas três; a partir da terceira, só na linha cheia. Hipóteses de Sagan, refeitas aqui."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M46 34V230H276" fill="none" stroke="#64748b" stroke-width="2"/><path d="M46 230H276" stroke="#263241" stroke-width="1"/><text x="40" y="235.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M46 135H276" stroke="#263241" stroke-width="1"/><text x="40" y="140.0" font-size="15" fill="#a9b7c6" text-anchor="end">75%</text><path d="M46 40H276" stroke="#263241" stroke-width="1"/><text x="40" y="45.0" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M60 135.0L110 63.8L160 45.9L210 41.5L260 40.4" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="60" cy="135.0" r="4.5" fill="#34d399"/><circle cx="110" cy="63.8" r="4.5" fill="#34d399"/><circle cx="160" cy="45.9" r="4.5" fill="#34d399"/><circle cx="210" cy="41.5" r="4.5" fill="#34d399"/><circle cx="260" cy="40.4" r="4.5" fill="#34d399"/><path d="M60 135.0L110 120.7L160 144.3L210 170.9L260 195.6" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="9 5"/><circle cx="60" cy="135.0" r="4.5" fill="#fb8b8b"/><circle cx="110" cy="120.7" r="4.5" fill="#fb8b8b"/><circle cx="160" cy="144.3" r="4.5" fill="#fb8b8b"/><circle cx="210" cy="170.9" r="4.5" fill="#fb8b8b"/><circle cx="260" cy="195.6" r="4.5" fill="#fb8b8b"/><path d="M60 135.0L110 100.8L160 103.2L210 131.2L260 208.6" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 5"/><circle cx="60" cy="135.0" r="4.5" fill="#facc15"/><circle cx="110" cy="100.8" r="4.5" fill="#facc15"/><circle cx="160" cy="103.2" r="4.5" fill="#facc15"/><circle cx="210" cy="131.2" r="4.5" fill="#facc15"/><circle cx="260" cy="208.6" r="4.5" fill="#facc15"/><text x="60" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="110" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="160" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="210" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="260" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="284" y="45.37109375" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">como máquina</text><text x="284" y="189.64265625" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">causa comum</text><text x="284" y="223.60801874999996" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">relaxam</text><text x="161" y="276" font-size="15" fill="#e6edf3" text-anchor="middle">número de proteções</text></svg>
```

A segunda pessoa ajuda nos três cenários. A terceira já não ajuda em dois deles. Com cinco, no último cenário, o grupo fica pior que uma pessoa sozinha. O caso que Sagan conta é de 1994, no Iraque: dois caças americanos derrubaram dois helicópteros do próprio lado. O segundo piloto disse que via os helicópteros, sem dizer que os tinha identificado. O primeiro entendeu como confirmação [@sagan2004, p. 940-941]. É o visto copiado, com outro preço.

## Quanto a porta de urgência custa
Todo controle precisa de uma saída, e toda saída tem um preço que quase ninguém calcula. Volte aos mil pedidos com 20 erros. O formulário pega 95% deles, e passa 1.

Agora suponha que 100 pedidos por mês entrem pela urgência, sem conferência. Parece pouco, 10%. Só que esses pedidos não são uma amostra qualquer. São os feitos com pressa, de itens estranhos, em véspera de feriado. Suponha que 8 deles tenham erro. Nos outros 900 sobram 12 erros, e o formulário deixa passar 0,6.

$$ 8 + 0{,}05 \times 12 = 8{,}6 $$

Dez por cento de urgência multiplicam por quase nove os erros que chegam ao caminhão. O controle continua pegando 95% **do que passa por ele**, e o relatório continua bonito. O número que Ione precisa olhar é o outro: a fração de pedidos que nunca passou.

A conta não pede para fechar a porta. Pede para tratá-la como parte do controle. A seção sobre a exceção, na próxima parte, mostra como.

## Três controles no mesmo orçamento
As contas anteriores se juntam quando é preciso escolher. A prefeitura tem mil pedidos por mês, 20 com unidade errada. Cada erro que chega ao caminhão custa 600 reais. Barrar um pedido certo custa 10. Os números são inventados.

| Opção | Erros que passam | Pedidos certos barrados | Custo de operar | Custo total por mês |
|---|---|---|---|---|
| Nada | 20 | 0 | 0 | 12.000 |
| Aviso na tela, que muda 30% dos casos | 14 | 0 | 0 | 8.400 |
| Duas pessoas, com cópia em metade das vezes | 2,4 | 0 | 2.500 | 3.940 |
| Formulário que recusa, pega 95% e barra 1% dos certos | 1 | 9,8 | 400 | 1.098 |

A linha das duas pessoas supõe que cada uma deixa passar 20% e usa os 12% da fórmula: $20 \times 0{,}12 = 2{,}4$. O formulário vence com folga, e mesmo assim a tabela pede três perguntas antes da compra.

**Quem paga cada coluna?** Os 12.000 saem da merenda. Os 2.500 saem do tempo de duas funcionárias. Os 9,8 pedidos barrados saem da manhã de quem está na escola. A soma esconde a mudança de bolso.

**De que número a decisão depende?** Se o aviso mudasse 90% dos casos, custaria 1.200, quase o mesmo que o formulário, e estaria pronto hoje. Vale um teste de duas semanas antes de encomendar o sistema.

**O que acontece quando o erro ficar raro?** Com 2 erros por mês em vez de 20, não fazer nada custa 1.200, e o formulário custa cerca de 560. A vantagem encolhe de onze vezes para duas. É a hora de rever, e não de comemorar.

## O controle morto que ninguém enterrou
Falta o modo de falhar mais traiçoeiro. O controle para de funcionar e nada avisa, porque o sinal de que ele funciona e o sinal de que ele morreu são o mesmo: silêncio.

Suponha que um controle pare, em média, uma vez a cada 200 dias, em um dia qualquer, e que alguém o teste a cada $T$ dias. Quanto tempo, em média, ele passa morto sem que se saiba?

$$ \text{fração do tempo sem proteção} = 1 - \frac{1 - e^{-T/200}}{T/200} \approx \frac{T}{400} \quad (T \text{ pequeno}) $$

A fórmula é a média, dentro do intervalo entre dois testes, da chance de ele já ter parado.

| Teste | Tempo sem proteção |
|---|---|
| Todo dia | 0,25% |
| Todo mês (20 dias) | 4,8% |
| A cada trimestre (60 dias) | 13,6% |
| Nunca | 71% de chance de já estar morto depois de 250 dias |

Uma fábrica gaúcha de painéis de carro tem um nome ótimo para o teste diário: **peça coelho**. É uma peça com um defeito conhecido, que a equipe passa pelo dispositivo no começo de cada turno para ver se ele a recusa. Magno Malheiro descreveu a prática em sua dissertação na Universidade Federal do Rio Grande [@malheiro2020, p. 47-49]. Os detalhes estão na parte sobre o que dá errado.

O pedido coelho da prefeitura seria "leite, 1 unidade", enviado toda segunda às sete da manhã por um pedido de teste. Se voltar recusado, o controle vive. Se for aceito, a semana começa com um telefonema, e não com um caminhão.

## A mesma falha no banco de dados
O defeito que Fábio criou, aceitar em silêncio o item desconhecido, existe pronto em qualquer banco de dados. Veja uma regra que parece segura: a unidade do pedido tem de ser igual à unidade certa, buscada no catálogo.

```sql rodar
create table catalogo (item text primary key, unidade text not null);
insert into catalogo values ('leite', 'caixa'), ('arroz', 'saco');

create table pedido (
  item text,
  unidade text,
  unidade_certa text,
  check (unidade = unidade_certa)
);

insert into pedido
select 'leite', 'caixa', (select unidade from catalogo where item = 'leite')
union all
select 'feijão', 'quilo', (select unidade from catalogo where item = 'feijão');

select item, unidade, coalesce(unidade_certa, '(ninguém sabe)') as catalogo
from pedido
order by item;
```

O feijão entrou. Como o catálogo não tem feijão, a unidade certa ficou vazia, e a comparação "quilo é igual a não sei?" não deu falso: deu desconhecido. A regra de verificação do SQL só recusa o que é **falso**. O desconhecido passa. É a regra curta de Fábio, escrita há décadas no padrão da linguagem. O porquê dessa lógica está em [aula:null].

A versão fechada muda a pergunta. Em vez de "esta unidade contraria o catálogo?", pergunta "este par existe no catálogo?".

```sql rodar falha
create table catalogo (
  item text, unidade text not null, primary key (item, unidade)
);
insert into catalogo values ('leite', 'caixa'), ('arroz', 'saco');

create table pedido (
  item text not null,
  unidade text not null,
  foreign key (item, unidade) references catalogo (item, unidade)
);

insert into pedido values ('leite', 'caixa');
insert into pedido values ('feijão', 'quilo');
```

O leite passou, e o feijão foi recusado com uma mensagem que diz o motivo. As duas tabelas têm quase o mesmo tamanho. A diferença está em quem precisa provar o quê: na primeira, o controle precisa achar uma prova contra o pedido; na segunda, o pedido precisa trazer uma prova a seu favor.

# linhas
## Negar por padrão: a regra que veio da segurança
A pergunta "o que o controle faz quando não sabe?" foi respondida com clareza em 1975, em outro assunto. Jerome Saltzer e Michael Schroeder escreveram princípios para proteger informação em computadores, e um deles diz para basear o acesso na permissão, e não na exclusão. O estado inicial é "não pode". O mecanismo identifica quando pode [@saltzer1975].

O argumento deles é sobre a **visibilidade do erro**, e serve à merenda tanto quanto ao computador. Se a regra que concede permissão tiver um defeito, ela tende a negar algo que deveria aceitar, e alguém reclama no mesmo dia. Se a regra que exclui tiver um defeito, ela tende a aceitar o que deveria recusar, e ninguém percebe no uso normal [@saltzer1975].

| Desenho | Quando a regra falha | Quem descobre | Quando |
|---|---|---|---|
| Só passa o que está no catálogo | Barra um pedido certo | A escola, pelo telefone | Na hora |
| Passa tudo, menos o proibido | Aceita um pedido errado | A cozinha, no caminhão | Dias depois, ou nunca |

O preço de fechar também fica claro. Alguém precisa atender o telefone. Fechar por padrão sem ninguém do outro lado da linha é transferir o custo do erro para quem estava certo.

```svg alt="Dois painéis. À esquerda, o item novo fica parado e o erro da regra gera um telefonema no mesmo dia. À direita, o item novo é aceito e o erro da regra não é percebido" legenda="O mesmo item novo entra nas duas regras. À esquerda, quando a regra erra, uma pessoa barrada reclama. À direita, o erro segue calado até o caminhão."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="14" width="184" height="236" rx="12" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="104" y="40" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Só passa o que sei</text><text x="104" y="62" font-size="15" fill="#b9c5d2" text-anchor="middle">negar por padrão</text><rect x="34" y="76" width="140" height="36" rx="8" fill="#0f1419" stroke="#94a3b8" stroke-width="1.5"/><text x="104" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">item novo</text><path d="M104 112V142" stroke="#34d399" stroke-width="3"/><path d="M104 150l-7 -11h14z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M104 112V146"/></circle><text x="104" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fica parado</text><text x="104" y="204" font-size="15" fill="#b9c5d2" text-anchor="middle">erro da regra:</text><text x="104" y="226" font-size="15" fill="#b9c5d2" text-anchor="middle">alguém liga hoje</text><rect x="204" y="14" width="184" height="236" rx="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="296" y="40" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">Passa o que não sei</text><text x="296" y="62" font-size="15" fill="#b9c5d2" text-anchor="middle">aceitar por padrão</text><rect x="226" y="76" width="140" height="36" rx="8" fill="#0f1419" stroke="#94a3b8" stroke-width="1.5"/><text x="296" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">item novo</text><path d="M296 112V142" stroke="#fb8b8b" stroke-width="3"/><path d="M296 150l-7 -11h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M296 112V146"/></circle><text x="296" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">é aceito</text><text x="296" y="204" font-size="15" fill="#b9c5d2" text-anchor="middle">erro da regra:</text><text x="296" y="226" font-size="15" fill="#b9c5d2" text-anchor="middle">ninguém percebe</text><text x="200" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">De que lado o erro da regra faz barulho?</text></svg>
```

## Falhar aberto ou falhar fechado
Há um segundo "não sei", que o texto de segurança trata pouco: o próprio controle parou. O servidor do catálogo caiu. A porta da lavadora está fechada e o sensor quebrou. O que acontece?

::: definicao Falha segura
O controle falha **fechado** quando, ao parar de funcionar, bloqueia o processo. Falha **aberto** quando deixa tudo passar. É seguro o lado em que a falha causa menos dano, e esse lado depende do processo.
:::

Grout dá dois exemplos que apontam para lados opostos. O freio a ar do caminhão aciona quando a pressão some: parar é seguro. O regulador do mergulhador, quando falha, solta ar sem parar: continuar é seguro [@grout2007, p. 64]. A norma brasileira de máquinas escolhe por você: os sistemas de segurança devem paralisar os movimentos perigosos quando ocorrer uma falha [@nr12, item 12.5.2]. Fora das máquinas, pense caso a caso. A porta de incêndio com tranca eletrônica deve abrir se faltar luz. O cofre, não.

Escreva a resposta antes da falha, com três linhas: o que acontece se o controle parar, por quanto tempo isso é aceitável e quem é avisado. A terceira é a mais esquecida. Um formulário que falha aberto e manda uma mensagem é um incômodo. Um que falha aberto calado é o feijão de Fábio em todos os itens.

## A escada dos controles, lida na norma brasileira
A pirâmide da primeira passada, impedir, avisar e lembrar, tem parentes com força de lei. A Norma Regulamentadora 12, sobre máquinas, manda adotar as proteções em ordem de prioridade: primeiro as coletivas, depois as administrativas ou de organização do trabalho, por fim as individuais [@nr12, item 12.1.8]. Uma grade na máquina vem antes do treinamento, e o treinamento vem antes da luva.

O texto diz mais duas coisas que poderiam estar em um manual de sistemas.

- **Procedimento não substitui barreira.** Procedimentos de trabalho e segurança não podem ser as únicas medidas; eles complementam as proteções coletivas [@nr12, item 12.14.1.1].
- **Espere a burla.** Vários itens exigem que o dispositivo seja instalado de modo que dificulte a burla. Um deles pede monitoramento automático quando a análise de risco indicar [@nr12, item 12.5.2].

A norma também manda o operador inspecionar as condições de segurança no início de cada turno [@nr12, item 12.14.2]. É a peça coelho, na lei. Lemos a redação publicada pelo ministério em 2022; confira a vigente antes de aplicar, e procure quem é habilitado para segurança do trabalho.

::: debate A escada vale fora da fábrica?
**A favor.** Controles que não dependem de alguém lembrar funcionam às três da manhã, com gente nova e com gente cansada. É uma vantagem que treinamento nenhum tem.

**Contra.** Elisa Liberati, Mohammad Farhad Peerally e Mary Dixon-Woods acompanharam quatro equipes de hospitais britânicos que planejaram 42 controles de risco. Pela escada, 35 seriam fracos. Elas sustentam que o defeito pode estar na escada: "treinamento" cobre desde uma palestra até uma simulação em grupo; a escada não pergunta se o controle combina com o perigo; e ignora o que faz um controle pegar, como apoio e legitimidade. Concluem que aplicá-la direto acrescenta pouco à saúde [@liberati2017].

**Onde cada um tem razão.** O estudo classificou planos e não mediu quais controles funcionaram. Ele derruba a pretensão de que a escada **prevê** o resultado, e não a utilidade dela como lista de perguntas. A regra desta aula: use a escada para gerar opções, e escolha pela combinação com o erro. Para um deslize repetido, comece do topo. Para uma decisão difícil com informação incompleta, um colega que discorde pode valer mais que uma trava.
:::

## Barreira física, funcional e simbólica
Vidor e Saurin tomam de Erik Hollnagel uma classificação que mostra do que cada barreira depende [@vidor2011, p. 353-354].

- **Física.** Impede a passagem e não precisa ser entendida. Um muro. Um conector que só entra de um lado.
- **Funcional.** Cria uma condição a cumprir antes. Uma senha. Um campo obrigatório.
- **Simbólica.** Precisa ser vista, entendida e obedecida. Um cartaz. Um aviso na tela.

Em um sistema, quase tudo que parece físico é funcional. O campo obrigatório "alergia" não obriga ninguém a perguntar sobre alergia: obriga a escrever algo no campo. Quem tem pressa escreve um ponto final. A barreira funcional pode ser satisfeita sem que a condição seja verdadeira, e é por essa fresta que a maior parte dos atalhos entra.

**Um teste para cada campo obrigatório.** Pergunte qual é a resposta mais curta que o formulário aceita. Se ela for falsa e aceitável, o campo produz dado falso com aparência de completo, o que é pior que um campo vazio.

## O tempo também é barreira
Nem toda barreira diz não. Algumas dizem "amanhã". No Brasil, uma regra do Banco Central obriga as instituições a limitar a mil reais, por conta, o total das transferências entre pessoas naturais das 20 às 6 horas. E determina que o aumento de limite pedido pelo cliente, nos canais eletrônicos, só passe a valer depois de no mínimo 24 horas [@bcb142, art. 2º].

O segundo inciso é um dispositivo elegante. O erro que ele enfrenta não é um deslize. É uma decisão tomada sob ameaça ou engano: alguém com medo, ou convencido por um golpista, pede o aumento e transfere em seguida. Nenhuma pergunta de confirmação ajuda, porque a pessoa vai confirmar. O que muda a situação é o tempo, que devolve a ela a companhia, a calma ou a polícia.

Leia a regra com as ferramentas da aula.

- **Onde age.** Entre a decisão e o dano, sem tentar adivinhar a intenção.
- **O que custa.** Quem precisa de verdade transferir mais naquela noite espera. É o $C_p$, e recai sobre pessoas honestas.
- **Qual é a saída.** A pessoa pode ajustar limites e cadastrar contas com antecedência [@bcb142, art. 3º].
- **Quem cuida.** A instituição deve registrar diariamente as fraudes e tentativas, e um relatório mensal sobe até a diretoria e o conselho [@bcb142, art. 4º].

O quarto item é raro e merece cópia: a norma exige a barreira **e** a medida que diz se ela funciona. O texto não traz estudo de efeito, e esta aula não encontrou um para citar. A resolução tem mudanças já publicadas, que passam a valer em 2027. Lemos a redação disponível em 28 de dezembro de 2026; confira a vigente.

O mesmo princípio cabe em um processo pequeno. Um cadastro de fornecedor com conta bancária nova que só recebe pagamento no dia seguinte, depois de um telefonema para o número antigo, custa um dia e barra um golpe conhecido.

## Desenhe a exceção com o mesmo cuidado que a regra
A trava sem saída leva ao atalho. A saída sem dono vira a entrada principal. No estudo de Koppel e colegas, quem atendia passou por cima do alerta do código de barras em 10,3% dos remédios registrados [@koppel2008]. Exceção, em um processo real, é volume.

Uma boa exceção tem cinco peças.

- **Um motivo escolhido em lista curta**, com "outro" no fim. A lista é o que permite contar depois. Texto livre obrigatório produz "urgente" mil vezes.
- **Uma pessoa com nome**, que abriu. Não para punir: para poder perguntar.
- **Um efeito limitado.** Vale para este pedido, e não para o dia. A regra volta sozinha. A terceira opção da decisão da primeira passada, desligar até depois do feriado, falha exatamente aqui.
- **Uma compensação.** Se a conferência não foi feita antes, alguém a faz depois, em um dia. A urgência adia o controle, e não o dispensa.
- **Uma leitura mensal.** Motivo que aparece dez vezes deixou de ser exceção. É um caso que a regra deveria conhecer.

A última peça transforma a porta de urgência na melhor fonte de melhoria do controle. O feijão da escola Oeste entra uma vez pela urgência e, no mês seguinte, está no catálogo. Se ele entrar pela urgência doze meses seguidos, a porta está funcionando e o controle não.

## A mensagem é metade do controle
A recusa "peça por caixa" fez três trabalhos em três palavras: disse que algo estava errado, o quê, e como sair. Compare com "erro 422: unidade inválida". O controle é igual, e a pessoa fica parada.

Grout conta de um brinquedo de Natal de 1997, feito para moldar metal derretido em casa. Era tão protegido que havia muitos motivos para ele travar, e todos travavam do mesmo jeito. As crianças não conseguiam descobrir o que faltava [@grout2007, p. 66]. A regra que ele tira serve para qualquer formulário: motivos diferentes de parada precisam parecer diferentes.

Uma boa recusa responde a quatro perguntas, e cabe em duas linhas:

1. O que foi barrado?
2. Por qual regra, em palavras de quem usa?
3. O que faço para seguir?
4. E se a regra estiver errada, com quem eu falo?

A quarta quase nunca aparece. Sem ela, a única saída de quem tem razão é o atalho.

## Quanto custa e por que ninguém compra
O preço surpreende. Dos 112 exemplos do livro de Shingo, em dólares de 1986, metade custava até cerca de 100, e nove em cada dez custavam mil ou menos [@grout2007, p. 14]. São exemplos escolhidos por quem os defendia, e um sistema hospitalar custa milhões. Mesmo assim, o dinheiro raramente explica por que uma equipe convive anos com um erro conhecido.

Nelson Repenning e John Sterman, do MIT, dão outra explicação já no título do artigo: ninguém recebe crédito por resolver problemas que nunca aconteceram. Investir em prevenção tira tempo do trabalho de hoje e devolve o ganho depois, de forma espalhada, e a pressão do dia vence [@repenning2001, p. 73]. O melhor resultado de um controle é uma tarde sem notícia, e tarde sem notícia não entra em apresentação.

Uma resposta prática é **contar o que não aconteceu**. O relatório de Ione pode dizer: "19 pedidos corrigidos antes de sair; custo médio de uma devolução, 600 reais". O número é uma estimativa, e a frase deve dizer isso. Ele dá ao controle um lugar na mesa em que se decide o orçamento.

## Seis passos para escolher
O roteiro junta o que veio até aqui. Ele é uma proposta da aula.

1. **Descreva um erro só, com data.** "Em 12 de maio a escola Sul pediu 48 caixas querendo 48 unidades." Erro no plural não se barra.
2. **Pergunte o que a pessoa achava que estava fazendo.** Deslize pede barreira. Engano pede informação. Pressão pede outra conversa.
3. **Ache o primeiro momento em que dava para saber.** É ali que o controle tem mais chance de ser barato.
4. **Percorra as oito casas da tabela de forças.** Escreva uma opção em cada uma, mesmo ruim. Descarte depois.
5. **Faça as três contas.** Recusas injustas, limiar da parada e tempo morto entre testes.
6. **Experimente por duas semanas em um lugar só.** Conte também os atalhos. Shingo recomendava manter uma inspeção depois do dispositivo no começo, para medir se ele funciona, e retirá-la aos poucos [@vidor2011, p. 356].

O passo 6 é o mais pulado. Um controle ruim instalado em toda parte é mais difícil de tirar que o erro que ele combatia.

## A ficha do controle
Cinco partes, uma página. O exemplo está preenchido com o caso da prefeitura, e os números são inventados.

| Campo | Exemplo |
|---|---|
| Erro que ele barra | Unidade diferente da de compra |
| Tipo de erro | Deslize e leitura trocada |
| Onde age | No formulário, antes de o pedido existir |
| O que faz | Recusa e mostra a unidade certa |
| Quando não sabe | Item fora do catálogo fica parado; Compras responde em um dia útil |
| Se ele parar | Falha fechado; pedido por telefone, com registro |
| O que ele não vê | Quantidade absurda na unidade certa; item trocado |
| Quem pode abrir a porta | Ione e a substituta, Dalva; uma vez, com motivo escrito |
| Teste de vida | "Leite, 1 unidade", toda segunda às 7h |
| Medidas | Recusas; recusas com razão; aberturas de urgência; dias parado |
| Quando mudar | Mais de metade das recusas sem razão, por dois meses |
| Quando aposentar | Fornecedor passar a vender só por unidade |
| Quem responde | Ione, coordenação de Compras |

Dois campos fazem diferença. **O que ele não vê** impede que o controle dê uma confiança que não merece. **Quando aposentar** é o que Vidor e Saurin não encontraram em roteiro nenhum. Controles se acumulam, porque retirar um parece irresponsável e acrescentar um parece prudente. Uma condição de saída escrita no primeiro dia resolve a discussão antes que ela tenha donos.

# quebre
## A urna: um controle que mudou quem era ouvido
O melhor estudo que encontramos sobre um dispositivo desse tipo em grande escala é brasileiro, e não fala de fábrica. Até meados dos anos 1990, o voto era escrito à mão em uma cédula com instruções por escrito. Em um país onde 23% dos adultos não conseguiam ler ou escrever um bilhete simples, uma quantidade enorme de votos saía em branco ou com erro e não era contada [@fujiwara2015, p. 424].

A urna eletrônica trouxe quatro ajudas: conduzia o voto passo a passo, usava um teclado parecido com o do telefone, mostrava a foto da pessoa candidata e avisava "número errado" quando o número não existia [@fujiwara2015, p. 429-430]. Em 1998, por falta de máquinas, só municípios com mais de 40.500 eleitores a usaram. Thomas Fujiwara comparou os que ficaram um pouco acima com os que ficaram um pouco abaixo desse corte, que são muito parecidos em tudo o mais.

Os votos válidos para deputado estadual passaram de pouco mais de 75% do comparecimento para perto de 90%. O salto estimado no corte é de 12 pontos percentuais [@fujiwara2015, p. 433-436]. Usando a chegada da urna aos estados em anos diferentes, ele calcula ainda que o gasto estadual com saúde aumentou e que caiu o nascimento de bebês com baixo peso entre mães com pouca escolaridade, e não entre as outras [@fujiwara2015, p. 426].

Três lições cabem nesta aula.

1. **O erro não era distribuído por igual.** A cédula de papel tratava todos da mesma forma e barrava sobretudo quem tinha estudado menos. Um processo que exige atenção e leitura escolhe quem fica de fora.
2. **Quase todas as ajudas eram fracas pela escada.** Foto, passo a passo e aviso são pistas e alertas. O eleitor continuava podendo confirmar um número inexistente. A combinação com o erro certo valeu mais que a força.
3. **Ninguém planejou o efeito principal.** O objetivo declarado era contar mais rápido. O responsável pelo projeto chamou a queda dos votos perdidos de surpresa [@fujiwara2015, p. 430].

O efeito sobre os votos vem de um desenho forte. A ligação com saúde e nascimentos passa por mais hipóteses, que o autor testa e que merecem mais cautela.

## A trava que funcionou tão bem que foi desligada
Dois hospitais universitários da Filadélfia queriam evitar a prescrição conjunta de dois remédios cuja combinação é perigosa. Avisos comuns eram ignorados. Brian Strom e colegas sortearam 1.981 profissionais: um grupo recebeu uma trava quase total no sistema, o outro seguiu a prática habitual.

A trava funcionou. O pedido deixou de ser refeito em 57,2% das vezes, contra 13,5% no outro grupo. E o estudo foi interrompido antes da hora, porque quatro pacientes que precisavam daqueles remédios tiveram o tratamento atrasado por causa dela [@strom2010].

Leia o caso com a conta da parte anterior. A trava foi avaliada pela chance de barrar, e a chance de barrar subiu. O custo de barrar errado, $C_p$, estava em outro lugar, em quatro pessoas doentes. Quem mede só o que o controle impede verá sempre um sucesso.

```svg alt="Em cima, duas barras: 57,2% dos pedidos perigosos não foram refeitos com a trava, contra 13,5% sem ela. Embaixo, quatro pessoas com o tratamento atrasado" legenda="A parte de cima é o sucesso que aparece no relatório. A de baixo são quatro pacientes que precisavam do remédio barrado. As duas partes vêm do mesmo ensaio."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">O que o controle mede</text><text x="16" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">com a trava</text><rect x="16" y="66" width="229" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="252.8" y="82" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">57,2% desistem</text><text x="16" y="112" font-size="15" fill="#a9b7c6" text-anchor="start">prática habitual</text><rect x="16" y="120" width="54" height="20" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="78.0" y="136" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">13,5% desistem</text><path d="M16 166H384" stroke="#263241" stroke-width="2"/><text x="16" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">O que ele não mede</text><circle cx="40" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M25 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="92" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M77 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="144" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M129 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="196" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M181 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="236" y="240" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">tratamento atrasado</text><text x="200" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">O estudo parou pela parte de baixo.</text></svg>
```

Emily Powers e colegas revisaram 32 estudos sobre travas desse tipo. Entre os que mediram resultado de saúde, 79% mostraram melhora. Onze relataram efeitos indesejados, como gente evitando o fluxo travado, mais alertas e cuidado atrasado. As experiências bem recebidas tinham muita participação de quem usa e ajustes em ciclos curtos [@powers2018]. A trava é forte nos dois sentidos.

## Metade dos erros a menos, e a pergunta que ficou
A troca da receita de papel pela prescrição em sistema é um dos poucos casos em que alguém somou os estudos. David Radley e colegas estimaram que passar um pedido pelo sistema reduz em 48% a chance de erro nele, com intervalo de 41% a 55% [@radley2013]. É muito para uma mudança de tela.

A frase seguinte do resumo é a que os vendedores cortam: não está claro se isso se traduz em menos dano aos pacientes [@radley2013]. Muitos erros evitados seriam corrigidos adiante, ou não fariam mal. As definições de erro também variavam entre os estudos, e os hospitais eram sobretudo grandes e universitários.

Guarde a distinção para qualquer relatório. "Erros barrados" mede o controle. "Danos evitados" mede o motivo de ele existir. A distância entre os dois é onde mora a honestidade de quem apresenta.

## Pedir que a pessoa refaça vale mais que pedir que confirme
Jason Adelman e colegas compararam dois jeitos de evitar que um pedido médico fosse feito para o paciente errado. Um mostrava um aviso para confirmar a identidade. O outro exigia digitar de novo a identificação. Foram 4.028 profissionais, sorteados em três grupos, e 901.776 sessões de pedidos.

O aviso reduziu a chance relativa do erro em 16%, com intervalo de 2% a 28%. Digitar de novo reduziu em 40%, com intervalo de 29% a 50% [@adelman2013]. O clique em "sim, tenho certeza" vira gesto automático. Digitar obriga os olhos a voltar ao nome.

Os dois erros não sumiram, e o segundo custa segundos em cada sessão, multiplicados por centenas de milhares. A conta do custo pertence à decisão. A escolha de **que gesto pedir** também: se for pedir confirmação, peça que a pessoa produza a resposta, e não que concorde com a que está na tela.

## Conferência dupla: 92% de cumprimento, quase nada de independência
A primeira passada recusou a dupla conferência com base em uma revisão. O mesmo grupo de pesquisa fez depois um estudo maior. Johanna Westbrook e colegas observaram 298 profissionais de enfermagem em um hospital pediátrico de Sydney, em 5.140 doses de remédio.

Em 3.563 doses a dupla conferência era obrigatória. Ela aconteceu quase sempre. Foi **independente** em 36, ou 1%. Em 92,5% delas, uma pessoa contava à outra o que esperava encontrar. Não houve associação entre conferir em dupla e errar menos: razão de chances de 0,89, com intervalo de 0,65 a 1,21. Cada conferência tomava em média 6,4 minutos da segunda pessoa [@westbrook2021].

Quando a dupla conferência era opcional e a pessoa **escolhia** fazê-la, os erros eram menos frequentes: 0,71, com intervalo de 0,54 a 0,95 [@westbrook2021]. É tentador concluir que a escolha torna a conferência melhor. Pode ser. Pode ser também que quem escolhe conferir seja mais cuidadoso, ou esteja com menos pressa. O estudo observou, sem sortear, e não separa as duas histórias.

A revisão anterior continua valendo: poucos estudos bons, resultados misturados e poucas descrições do que "dupla" queria dizer [@koyama2019]. O que o estudo novo acrescenta é a causa provável do fracasso. A regra escrita pedia independência, com fluxograma. O trabalho real produziu cópia. Uma auditoria que contasse vistos daria nota máxima a esse hospital.

## O atalho é informação
Ross Koppel e colegas acompanharam o uso de código de barras na administração de remédios em cinco hospitais. A ideia do sistema é perfeita: ler a pulseira do paciente, ler o remédio, e o computador confere. Encontraram 15 tipos de atalho. Etiquetas de pacientes coladas no carrinho, no batente da porta, no cinto de quem atende. Contaram também 31 causas para eles: pulseira molhada ou mastigada, leitor sem bateria, rede que cai, remédio sem código, emergência [@koppel2008].

Diante dessa lista, há duas reações. A primeira é proibir os atalhos, com advertência. A segunda é ler as 31 causas como uma lista de defeitos do controle, escrita de graça por quem o usa. Nenhuma delas é preguiça. Todas dizem em que situação real o desenho não pensou.

::: exemplo Três perguntas quando você encontrar a fita no sensor
**O que a pessoa estava tentando fazer?** Quase sempre, o trabalho dela.

**O que a regra custou a ela naquele momento?** Tempo, uma ida ao outro andar, alguém esperando.

**O que acontece com o erro original agora?** Ele voltou, e o relatório continua dizendo que está controlado.
:::

O pior desfecho é o do meio: manter a regra no papel, tolerar o atalho e guardar a advertência para o dia do acidente. A organização fica com a aparência do controle, e quem trabalha fica com a culpa.

## Quinze e quarenta: a trava recusa, e o telefone toca
O relato abaixo é de um teleférico turístico fictício. A trava impede a partida quando o vento passa de 50 km/h. A chave que a libera fica com quem opera a cabine de comando.

- **15h40.** O sensor marca 56. A trava segura as cabines. Há 240 pessoas na fila, com bilhetes de 45 reais.
- **15h44.** Dirceu, o gerente, liga: "aqui embaixo não venta nada. Vira a chave".
- **15h45.** Safira, a operadora, diz que o sensor marca 56.
- **15h46.** "Esse sensor vive errado. Eu me responsabilizo."
- **15h47.** Safira olha para a chave. Tem 7 meses de casa.

Todo o desenho desta aula cabe na pergunta desse minuto: por que a decisão mais pesada do dia está na mão de quem tem menos poder para recusá-la?

### Dirceu não está inventando
A trava parou o teleférico 19 vezes na temporada. Em 4 delas, uma em cada cinco, o sensor estava com defeito e o vento era fraco. Ele pediu a troca em outubro. A fila de agora vale 10.800 reais, e há uma excursão de crianças que viajou três horas. Vilma, a secretária de turismo, ligou para ele às 15h41, e não foi para perguntar do vento.

Ele também está errado em algo que não percebe. "Eu me responsabilizo" não muda o vento. E, se algo acontecer, a mão na chave é a dela.

### O que ela fez
Safira poderia virar a chave: o chefe mandou, e em 4 de 19 vezes ele teria razão. Poderia recusar e desligar, certa, com três meses de escala ruim pela frente. O que ela fez foi mudar o pedido de lugar: "não consigo saber daqui se o sensor errou. O Baltazar, da manutenção, está na torre e lê o outro aparelho em dez minutos. Se os dois derem abaixo de 50, eu parto. O senhor pode avisar a fila?".

O segundo aparelho marcou 54. O teleférico ficou parado até o fim da tarde. Os bilhetes foram devolvidos. Dirceu não falou com ela naquele dia.

**O preço.** Dez mil e oitocentos reais, uma excursão que voltou sem passeio e uma operadora que passou a noite pensando em emprego. Não houve acidente evitado para mostrar. Talvez não houvesse acidente. Um controle que funciona deixa quem o respeitou sem nenhuma prova de que valeu a pena.

### Um treino curto ajuda quem precisa contestar, e não resolve sozinho
Zeev Friedman e colegas puseram 34 residentes de anestesia em uma emergência simulada, em que um superior tomava decisões claramente erradas. Uns tiveram um superior rígido; outros, um aberto. A diferença entre os grupos não foi conclusiva. Nos dois, os residentes não conseguiram contestar de modo eficaz [@friedman2015]. Um chefe simpático, sozinho, não resolveu.

Dois anos depois, o mesmo pesquisador sorteou 50 residentes. Quem recebeu um treino curto sobre como contestar tirou nota 5,0 em uma situação parecida, duas semanas depois; quem não recebeu, 3,5 [@friedman2017]. Lemos os resumos. São simulações, com gente em formação, e não sabemos quanto o ganho dura. As duas juntas sugerem uma ordem: treine as pessoas e, ao mesmo tempo, pare de depender da coragem delas.

### A chave mudou de mão
Uma semana depois, o desenho novo cabia em quatro linhas.

1. A chave fica com a manutenção, que não responde à bilheteria.
2. Libera-se com **duas leituras** abaixo do limite, de aparelhos diferentes, nunca com uma ligação.
3. Quem pede a liberação escreve o nome e a hora, inclusive a diretoria.
4. O número de paradas sem razão vai todo mês à mesma reunião que decide a compra do sensor.

A quarta linha é de Dirceu, e é a que conserta a causa. A primeira tem um custo diário: dez minutos de fila a cada dúvida, mesmo quando o vento é fraco. O limite de 50, aliás, não é assunto de nenhum deles. Vem do fabricante e de quem responde tecnicamente pela instalação, e esta aula não o ensina.

::: exercicio "Pode liberar, eu assumo"
Você cuida de pagamentos. O sistema recusa um de 60 mil por falta de contrato. O diretor, no aeroporto, liga: "é o fornecedor da obra, vai parar tudo. Libera, eu assumo". Escreva a sua resposta, em até cinco frases, e uma mudança no desenho para que a próxima pessoa não precise tê-la pronta.
:::
::: solucao
"Entendi que a obra para sem isso. Não consigo liberar sem o contrato, e um telefonema não me deixa provar que era você. Dois caminhos rápidos: o jurídico manda o contrato assinado, ou você e a diretora financeira abrem a exceção no sistema, com o motivo. Já estou ligando para o jurídico. Se a obra tiver risco para pessoas hoje, me diga, porque aí a conversa é outra."

Desenho: exceção com duas pessoas nomeadas, nenhuma delas subordinada a quem pede; e retorno da ligação para o número do cadastro, porque o pedido urgente por telefone também é o jeito preferido dos golpes.

**Correção, de 0 a 5.** Recusa a abertura, e não a pessoa (1). Oferece um caminho rápido e legítimo (1). Pergunta por risco a gente (1). A mudança tira o peso de quem tem menos poder (1). Prevê que quem liga pode não ser quem diz (1).
:::

**Um degrau acima.** Uma principal testa cada trava com uma pergunta de organograma: quem pode mandar abrir, e o que acontece com quem disser não? Uma diretora soma o que deixou montado: um sensor ruim que não trocou, uma meta de bilhetes sem a conta do vento e a chave na mão de quem chegou há sete meses. A ligação das 15h44 estava pronta desde outubro.

## O pino que faltava
Em janeiro de 2002, duas mulheres morreram no mesmo hospital, na mesma sala, durante um exame de rotina do coração. Receberam óxido nitroso no lugar de oxigênio. O encaixe dos dois gases tinha pinos em posições diferentes, para que um nunca entrasse no lugar do outro. Um pino estava quebrado [@grout2007, p. 63-64].

Era um dispositivo físico, o tipo mais forte da escada. Ele falhou calado. Grout levanta ainda uma hipótese, que apresenta como especulação: a visão da tomada estava obstruída, e isso talvez fosse tolerado porque todos confiavam no pino [@grout2007, p. 68]. A barreira havia substituído o olhar, e quando ela sumiu não havia nenhum dos dois.

Sagan chamaria isso de compensação. A lição não é desconfiar de barreiras. Na conta do próprio manual, com um erro que ocorre 5 vezes em 100 e um dispositivo que falha 1 vez em 100, a chance de dano cai de 0,05 para 0,0005 [@grout2007, p. 64]. É cem vezes menos. A lição é tratar a morte silenciosa do controle como parte do desenho: teste de vida, falha para o lado seguro e a proteção anterior mantida, quando for barata.

## O erro que mudou de endereço
Uma barreira pode funcionar no lugar em que foi posta e piorar o conjunto. Grout conta o caso das pás de um motor de avião. Cada encaixe recebeu um parafuso de medida própria, para que só a pá certa coubesse. A montagem ficou à prova de troca, e a oficina que fura os encaixes passou a ter de acertar dezenas de medidas diferentes [@grout2007, p. 65].

Mudar o erro de lugar pode ser um bom negócio. Ele lista três condições: que no lugar novo haja menos interrupção, que ali seja mais fácil perceber, ou que a consequência seja menor ou reversível [@grout2007, p. 65]. No formulário da prefeitura, o erro mudou da merendeira para quem cadastra o catálogo. A troca é boa: Compras cadastra um item por semana, com calma e com a nota do fornecedor na mão. Mas um erro ali agora vale para todas as escolas. **Centralizar a regra centraliza também o engano**, e por isso o cadastro merece a segunda leitura às cegas que cada pedido deixou de precisar.

Sagan cita outro deslocamento, dos frascos de remédio com tampa à prova de crianças. Segundo os estudos que ele menciona, intoxicações aumentaram, porque os pais passaram a deixar o frasco fora do armário [@sagan2004, p. 941]. Lemos isso no artigo dele e não na pesquisa original, então trate como exemplo do mecanismo, e não como número.

A pergunta para a reunião é curta: se este erro ficar impossível aqui, onde ele vai aparecer?

## A peça coelho e o silêncio do organograma
Malheiro estudou por dentro os dispositivos de uma fábrica de painéis de carro no Rio Grande do Sul, com visita técnica e quatro entrevistas: gerência, engenharia, chefia de turno e operação. A fábrica tinha dispositivos em praticamente todas as etapas e testava com a peça coelho no começo de cada turno.

As falhas vinham de batidas na bancada, calibração errada, falta de calibração e fim da vida útil. Algumas aprovavam peça ruim; outras recusavam peça boa. Ele notou também que o dispositivo mais sofisticado, com câmeras, podia ser confundido por um colete refletivo [@malheiro2020, p. 48-58].

A parte mais reveladora é uma pergunta simples feita às quatro pessoas: existe manutenção preventiva desses dispositivos? A gerência respondeu que todos **deveriam** estar no cronograma. A engenharia, que nem todos estavam. A chefia de turno não tinha certeza. A operação disse que aquilo era com a gerência [@malheiro2020, p. 49-50]. Quatro respostas, e o buraco aparece no meio delas.

São quatro pessoas de uma empresa, e o autor não pretende generalizar. Você pode repetir a pergunta amanhã, em qualquer lugar, com um controle importante. O padrão das respostas mostra se ele tem dono.

## Quem perde quando o trabalho fica à prova de erros
Grout conta uma história bonita e, em seguida, a sombra dela. Um centro de formação profissional para jovens com deficiência intelectual montava braçadeiras para a indústria. Com um gabarito que tornava difícil montar errado, a produção por hora passou de cerca de 62 para 167 peças boas, e mais pessoas puderam fazer o trabalho. O ânimo do grupo subiu [@grout2007, p. 69].

O mesmo gabarito, escreve ele, serve a uma empresa que queira gastar menos com formação e tratar gente como peça trocável [@grout2007, p. 69]. O dispositivo é igual. O que muda é para onde vai o ganho.

Bainbridge mostrou outra perda, menos visível. Automatizar a parte fácil deixa para a pessoa a parte difícil, com menos prática para enfrentá-la. Quem só vigia desaprende, e é chamado exatamente quando algo sai do previsto [@bainbridge1983, p. 775-777]. Em um formulário isso acontece devagar. Depois de três anos de unidade conferida, quem ainda sabe por que o leite vem em caixa?

Três cuidados, que são proposta da aula:

- Diga, antes de instalar, o que será feito com o tempo poupado.
- Mantenha viva a habilidade: uma vez por trimestre, resolvam juntos três casos sem o formulário.
- Pergunte a quem usa se ficou mais fácil acertar ou mais difícil trabalhar. As duas respostas podem ser sim.

## O que o tipo de dado pega, e o que ele deixa
Quem trabalha com software tem um dispositivo desses à mão, a verificação de tipos, que recusa somar um texto com um número antes de o programa rodar. Quanto isso evita? Zheng Gao, Christian Bird e Earl Barr sortearam 400 defeitos já corrigidos de projetos públicos em JavaScript, voltaram à versão com defeito, acrescentaram as anotações de tipo e viram se duas ferramentas os teriam apontado. Cada uma pegou cerca de 15% [@gao2017].

Quinze por cento é muito e é pouco. São defeitos que passaram por teste e revisão e chegaram ao público, e o estudo não conta os que a ferramenta teria barrado antes, durante a escrita. Por outro lado, 85% são de outra natureza: a unidade certa com a quantidade errada, a regra mal-entendida, o pedido de leite na semana de férias. A barreira na origem é a primeira linha de defesa, e quem a vende como a única está vendendo os outros 85% também.

## Sete maneiras de ter um controle e não ter controle
| Falha | Sinal | Conserto |
|---|---|---|
| Aceita o que não conhece | Nunca há item parado | Perguntar se o par existe, e não se contraria |
| Recusa demais | Telefonemas, planilhas por fora | Medir recusas com razão; ajustar ou retirar |
| Morreu calado | Recusas caem a zero e ninguém estranha | Pedido coelho com data |
| Dupla que copia | Vistos com segundos de diferença | Segunda leitura às cegas |
| Campo obrigatório com lixo | Muitos "não", "ok" e pontos | Opção "não sei", com encaminhamento |
| Trava sem saída | Pessoas certas paradas | Caminho de urgência com registro e revisão |
| Sem dono | Cada área aponta para outra | Um nome, uma substituta, uma data |

# agora
## Exercícios, do reconhecimento à decisão

::: exercicio 1. Onde cada um age?
Uma creche quer evitar que uma criança seja entregue à pessoa errada. Classifique cada medida pelo momento (antes do erro, depois do erro e antes do dano) e pela força (forçar, parar, avisar, dar pista): (a) cartaz "só entregamos a pessoas autorizadas"; (b) foto das pessoas autorizadas na ficha; (c) porta que só abre depois de a educadora conferir a ficha; (d) mensagem automática à família quando a criança sai; (e) lista de presença conferida no fim do dia.
:::

::: solucao
(a) Antes, pista fraca. Depende de alguém ler e lembrar. (b) Antes, pista forte: traduz um nome em um rosto. (c) Antes, parada. (d) Depois do erro e antes do dano, aviso: ainda há minutos para agir. (e) Depois, julgamento. Chega tarde para esta criança e só serve para o próximo dia.

Uma boa combinação é (b) com (c) e (d). A porta para, a foto dá à educadora algo que ela consegue comparar, e a mensagem cobre o caso em que as duas falham. Pergunte o que acontece com a avó que veio no lugar da mãe doente. Se a resposta for "a porta não abre e pronto", o caminho de urgência ainda não foi desenhado.
:::

::: exercicio 2. O filtro de fraude
Um sistema de pagamentos pega 90% das fraudes e barra 0,5% dos pagamentos legítimos. Uma fraude ocorre em 1 de cada 1.000 pagamentos. De cada 100 pessoas barradas, quantas estavam cometendo fraude? O que isso exige do atendimento?
:::

::: solucao
Em 100 mil pagamentos, há 100 fraudes, e 90 são barradas. Dos 99.900 legítimos, 0,5% dá 499,5 barrados. A fração justa é $90/589{,}5 = 15\%$. De cada 100 barradas, 85 eram clientes de boa-fé.

Exige que a mensagem não acuse, que haja uma saída rápida e que ela não peça mais do que o necessário. Exige também que alguém verifique **quem** são os 85. Se o filtro barra mais pagamentos de um bairro ou de um tipo de nome, o controle está distribuindo o próprio erro, como a cédula de papel fazia.
:::

::: exercicio 3. Três pessoas em fila
Três pessoas conferem em sequência. Cada uma deixa passar um erro com probabilidade $q$. A segunda copia a primeira com probabilidade $c$, e a terceira copia a segunda com probabilidade $c$; quando não copiam, conferem de forma independente. Ache a chance de o erro passar pelas três. Calcule para $q = 0{,}2$ e $c = 0{,}5$ e compare com duas pessoas.
:::

::: solucao
Dado que a segunda deixou passar, a terceira deixa passar com probabilidade $c + (1-c)q$, pelo mesmo raciocínio do teorema, e só o resultado da segunda importa. Então $P_3 = q\,[c + (1-c)q]^2$.

Com os números, $c + (1-c)q = 0{,}5 + 0{,}1 = 0{,}6$. $P_2 = 0{,}2 \times 0{,}6 = 0{,}12$ e $P_3 = 0{,}2 \times 0{,}36 = 0{,}072$. A terceira pessoa derruba de 12 para 7,2 erros em cem. Duas pessoas independentes dariam 4. Trocar a regra de anotação vence contratar mais uma pessoa.

O modelo supõe que $q$ não muda com a companhia. Se a presença de colegas fizer cada um relaxar, a conta de Sagan se aplica, e $P_3$ pode passar de $P_2$.
:::

::: exercicio 4. De quanto em quanto tempo testar?
Um controle para, em média, uma vez a cada 200 dias. Testar custa 6 reais. Cada dia sem proteção custa, em média, 30 reais em erros que passam. Usando a aproximação de que a fração do tempo sem proteção é $T/400$, ache o intervalo $T$ que minimiza o custo por dia.
:::

::: solucao
O custo por dia é $K(T) = \dfrac{6}{T} + 30 \times \dfrac{T}{400} = \dfrac{6}{T} + 0{,}075\,T$. A derivada é $-6/T^2 + 0{,}075$. Igualando a zero, $T^2 = 80$ e $T \approx 9$ dias. A segunda derivada, $12/T^3$, é positiva, e o ponto é um mínimo.

Um teste a cada uma ou duas semanas de trabalho está perto do ótimo, e o custo é plano em volta: com 5 dias dá 1,58 real por dia; com 9, 1,34; com 15, 1,53. Escolha o intervalo que cabe na rotina. A forma geral é $T = \sqrt{2 \times 200 \times 6/30}$: quanto mais o controle quebra e quanto mais dói, mais vezes se testa, com raiz quadrada. Dobrar o prejuízo não pede dobrar os testes.
:::

::: exercicio 5. Reescreva a recusa
Um sistema de reservas de quadra responde: "Operação não permitida. Código 17." A regra por trás é que cada equipe pode ter duas reservas por semana. Escreva a recusa e aponte uma situação em que ela estaria errada.
:::

::: solucao
"Sua equipe já tem duas reservas nesta semana, na terça e na quinta. Você pode trocar uma delas aqui ou reservar a partir de segunda. Se for para o campeonato, fale com Neide, ramal 12."

A mensagem mostra os fatos que a regra usou, e isso permite descobrir quando ela erra. Se a reserva de terça foi cancelada por chuva e continua contando, a pessoa vê "terça" e sabe explicar o problema. Com "código 17", ela só poderia insistir.
:::

## Um caso de qualificação: as bandejas da cozinha
::: exercicio 6. Alergia no hospital Santa Rita
O hospital Santa Rita, fictício, serve 1.200 bandejas por dia. Uma bandeja errada para uma pessoa com alergia pode causar um dano grave. Há seis meses, a direção criou um campo obrigatório "alergias" na internação e a dupla conferência das bandejas, com dois vistos. Os números são inventados.

- Bandejas erradas relatadas: 7 por mês antes, 3 por mês depois. No mesmo período, o relato deixou de ser anônimo.
- Os dois vistos aparecem em 97% das bandejas. Em uma amostra de 200, a diferença entre o primeiro e o segundo visto foi menor que 5 segundos em 160.
- O campo "alergias" está preenchido em 100% das fichas. Antes, estava em 71%. O texto "nenhuma" passou de 40% para 68% das fichas.
- Uma nutricionista visitou 50 pessoas cuja ficha dizia "nenhuma". Nove relataram alguma alergia alimentar.
- Um fornecedor oferece uma câmera que identifica bandejas erradas, com "99% de acerto". Uma contagem interna estima 6 bandejas erradas por dia, de todos os tipos. Cada parada da esteira leva 4 minutos.
- A direção quer publicar "queda de 57% nos erros" e comprar a câmera.

Escreva até duas páginas para a direção: (1) o que os números permitem dizer; (2) o que há de errado com cada controle; (3) o que você acha da câmera; (4) o que fazer, com dono, preço e condição de revisão.
:::

::: solucao Uma resposta defensável, comentada
**(1) Os números.** A queda de 7 para 3 não pode ser publicada como melhora. O relato deixou de ser anônimo no mesmo período, e isso sozinho pode explicar a queda. A contagem interna estima 6 bandejas erradas por **dia**; os relatos eram 7 por **mês**. O sistema de relatos nunca viu a maior parte dos erros, e agora vê menos.

**(2) Os controles.** O campo obrigatório produziu preenchimento, e não informação. Antes, 29% das fichas diziam, pelo vazio, "ninguém perguntou". Agora dizem "nenhuma", e quem lê acredita. Nove em cinquenta é 18%. O intervalo de confiança é largo, de uns 10% a 31%, e mesmo o menor valor é alarmante. O controle criou um defeito pior que o original.

A dupla conferência é cópia em pelo menos 160 de 200. Menos de cinco segundos não dão tempo de ler duas etiquetas. Os 97% de vistos medem obediência.

**(3) A câmera.** Suponha que "99% de acerto" valha para bandejas certas e erradas. Ela pegaria 5,9 das 6 erradas e pararia 11,9 das 1.194 certas. São 18 paradas por dia, 72 minutos de esteira, e uma em cada três teria razão. Pode valer a pena, dado o dano possível, desde que a cozinha aguente. O problema maior é outro: a câmera compara a bandeja com a ficha. Se a ficha diz "nenhuma" para quem tem alergia, ela confirma a bandeja errada. É a versão cara da regra curta de Fábio.

**(4) O que fazer.** Começar pela origem. O campo passa a ter três respostas: "tem, qual", "perguntei e não tem", "ainda não perguntei". A terceira é aceita e gera uma tarefa para a nutrição, com prazo de duas horas; até lá, a bandeja sai sem os alimentos que mais causam alergia. A segunda conferência passa a ser às cegas: a pessoa lê a bandeja, escreve o que vê e só então o sistema compara com a ficha. O relato volta a ser anônimo. **Dona:** a chefia de nutrição, com substituta. **Teste de vida:** uma bandeja coelho por turno, retirada antes de sair da cozinha. **Preço:** entrevistas para a fila de "ainda não perguntei", algumas refeições mais pobres nas primeiras horas e um número publicado que vai **piorar** antes de melhorar. **Revisão:** em 60 dias, com nova visita a 50 pessoas. A câmera volta à pauta se a ficha estiver confiável e ainda houver erro de montagem.

**Outra resposta também se sustenta:** comprar a câmera já, como barreira temporária para erros de montagem, enquanto a ficha é consertada. Custa mais e protege antes os casos em que a ficha está certa. É preciso dizer, por escrito, o que ela não vê.

**O que a resposta precisa admitir.** Não sabemos quantas das 6 bandejas erradas por dia envolvem alergia. E as nove pessoas relataram alergia; algumas podem ter intolerância ou lembrança imprecisa. Na dúvida, o custo de tratar como alergia é uma refeição sem graça.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Queda de 57% | Comemora | Nota o fim do anonimato | Compara relatos por mês com a estimativa por dia |
| Campo obrigatório | "Está 100%" | Vê o salto do "nenhuma" | Explica que o vazio informava e que o falso engana |
| Dupla conferência | "97% cumprem" | Desconfia dos 5 segundos | Redesenha para ser às cegas |
| Câmera | Aceita os 99% | Calcula as paradas injustas | Percebe que ela herda o erro da ficha |
| Decisão | "Treinar a equipe" | Age na origem | Dá dona, teste, preço, revisão e avisa que o número vai piorar |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma recusa que explica a regra e oferece saída reduz os atalhos, em comparação com uma recusa seca?

**Método.** Experimento com sorteio em um sistema interno de pedidos de uma organização que aceite participar. Metade das recusas mostra a mensagem atual. A outra metade responde às quatro perguntas desta aula. O sorteio é por setor, e não por pessoa, porque colegas conversam.

**Dado.** Tempo até o pedido certo; fração de pedidos refeitos por outro caminho em 24 horas; uso do caminho de urgência; recusas sem razão descobertas. Os três primeiros saem do registro do sistema.

**Análise.** Diferença entre os grupos, com intervalo que leve em conta os setores. Registre antes qual é a medida principal.

**Ameaças à validade.** O atalho mais comum pode ser o telefone, que o sistema não registra: combine uma semana de anotação em Compras. A novidade da mensagem pode render só no começo. E uma organização que aceita ser estudada já cuida melhor de quem usa.

**Ética.** Ninguém é avaliado pelos atalhos que usou. Diga isso por escrito, antes.

# lembrar
## O que está em disputa hoje
**Trava ou aviso.** Na revisão de Powers e colegas, a trava superou o aviso em três de quatro comparações diretas [@powers2018]. O ensaio de Strom e colegas mostra por que isso não encerra a conversa [@strom2010]. A trava decide por todos os casos futuros no dia em que é desenhada. Existe um caminho do meio, a trava com chave: ela para, e uma pessoa identificada pode abrir, com motivo. O preço é alguém de plantão.

**A escada é teoria ou costume?** Ela ordena controles pela força suposta. Liberati e colegas dizem que falta evidência de que a ordem se mantenha em ambientes como a saúde [@liberati2017]. O caso da urna, em que pistas fracas tiveram efeito enorme, dá razão a eles. O caso do pino, em que a barreira forte falhou calada, também. O que ninguém mostrou, que saibamos, é uma ordem melhor.

**Uma inteligência artificial como conferente.** É barata, não cansa e lê a etiqueta inteira. Três perguntas desta aula se aplicam sem mudar nada. Ela é independente, ou recebe a resposta da primeira pessoa junto com o pedido? Quando não sabe, diz que não sabe, ou responde com a mesma segurança? E qual é o pedido coelho dela, refeito a cada troca de versão? Trocar de modelo ajuda menos do que parece. Elliot Kim e colegas compararam centenas de modelos de linguagem e viram, em um dos conjuntos de perguntas, que dois modelos que erram juntos dão a mesma resposta errada em cerca de 60% das vezes, quando o acaso daria um terço. Entre os modelos mais precisos, os erros se parecem ainda mais [@kim2025]. São perguntas de múltipla escolha e currículos, e não bandejas nem pedidos. O teorema da cópia diz o que esperar: com falhas correlacionadas, a segunda conferência vale pouco.

## Três perguntas abertas e como investigar cada uma
::: aberto Quando a conferência em dupla ajuda?
**Por que está aberta:** Westbrook e colegas quase não observaram conferências independentes, e por isso não puderam medir o efeito delas [@westbrook2021].
**Método:** sorteio por setor entre conferência habitual e conferência às cegas, em que a segunda pessoa registra antes de ver.
**Dado:** erros encontrados por observação direta, com quem observa sem saber o grupo; minutos gastos.
**Ameaça:** ser observado muda o comportamento, e a cegueira pode se desfazer com o tempo.
**O que mudaria a conclusão:** se a versão às cegas também não reduzir erros, o tempo deveria ir para outra barreira.
:::

::: aberto Como cuidar de um controle até o fim?
**Por que está aberta:** Vidor e Saurin apontam a manutenção e a retirada como fases ausentes nos roteiros, e a falta de indicadores de eficácia [@vidor2011, p. 363].
**Método:** acompanhar por um ano um conjunto de controles em várias organizações, com teste periódico e registro de cada mudança.
**Dado:** tempo até a primeira falha silenciosa; tempo até alguém notar; controles sem uso que continuam ligados.
**Ameaça:** o próprio acompanhamento lembra as pessoas de cuidar.
**O que mudaria a conclusão:** se as falhas silenciosas forem raras, o teste de vida pode ser anual, e não semanal.
:::

::: aberto Quem paga pelas recusas injustas?
**Por que está aberta:** Powers e colegas pedem que os estudos relatem também os efeitos indesejados das travas [@powers2018]. Fujiwara mostrou que o erro de um processo pode cair sobretudo sobre quem tem menos escolaridade [@fujiwara2015]; a pergunta inversa, sobre quem recai o erro do controle, é a que propomos.
**Método:** em um sistema com recusas registradas, sortear uma amostra e reavaliar cada uma às cegas.
**Dado:** fração de recusas sem razão por região, idade, idioma ou canal de acesso.
**Ameaça:** quem desistiu depois da recusa não volta para ser contado.
**O que mudaria a conclusão:** se as recusas injustas se espalharem por igual, o ajuste é técnico; se não, é também de justiça.
:::

## Leve isto para a segunda-feira
Escolha um controle que sua equipe considera resolvido. Depois:

1. Pergunte a quatro pessoas, de níveis diferentes, quem cuida dele. Compare as respostas.
2. Prepare um pedido coelho, com autorização, e veja se ele é barrado.
3. Conte, no último mês, as recusas e as recusas com razão.
4. Descubra o que ele faz com um caso que não conhece. Se a resposta for "aceita", já existe uma tarefa.
5. Procure o atalho, e agradeça a quem mostrar.
6. Escreva em que condição ele deveria ser retirado.

**Quando não usar uma barreira.** Quando ninguém sabe qual é a resposta certa: aí falta informação ou conversa. Quando o erro é barato e se desfaz em um clique: um bom "desfazer" vale mais que uma trava. Quando parar pode custar mais que errar e não há quem atenda: avise e deixe decidir. E quando a barreira serve para não ter de falar sobre a carga de trabalho: gente exausta erra em lugares que nenhum formulário previu.
