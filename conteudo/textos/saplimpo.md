# ideia
## A nota mede uma promessa, e não a qualidade do programa
Duas extensões fazem a mesma conta de frete. Uma foi escrita com cuidado, tem teste e nunca falhou. Lê uma tabela interna, e recebe C. A outra é confusa, lenta e lê uma visão liberada. Recebe A. Quem lê a nota como boletim escolar acha isso injusto, e tem razão: **a nota não fala do programa. Fala de quem prometeu o quê sobre aquilo em que ele se apoia.**

::: definicao Nota de uma extensão
Seja $E$ uma extensão e $P(E)$ o conjunto de pontos em que ela toca o produto: interfaces chamadas, tabelas lidas ou gravadas, lugares em que o código entra. Cada ponto $p$ tem uma classe $c(p)$ na ordem $A > B > C > D$. A nota de $E$ é a pior classe entre os seus pontos:
$$ \text{nota}(E) = \min_{p \in P(E)} c(p). $$
:::

A formulação é da aula. A regra é da SAP: a extensão é avaliada pela tecnologia de menor classe usada nela [@sapcurso]. As quatro classes, segundo o mesmo material:

| Classe | O ponto de contato | O que a SAP diz sobre ele |
|---|---|---|
| A | interface ou ponto **liberado** | estável, com contrato formal |
| B | interface **clássica**, indicada por especialistas da SAP | estável na prática, sem contrato formal |
| C | objeto **interno** | pode mudar sem aviso; haverá um registro de mudanças para consulta |
| D | objeto ou técnica **não recomendada** | modificação, gravação em tabela da SAP, ampliação implícita |

Repare no que varia de uma linha para a outra: a força da palavra do fornecedor. O contrato tem nome técnico, **contrato de liberação**, e vem em tipos numerados, conforme o uso que o objeto promete aguentar [@sapnuvem]. Um objeto liberado para um uso pode não estar para outro. "Está liberado" é meia frase. A inteira é "está liberado para isto".

## Esconder a decisão que pode mudar é uma ideia de 1972
A distinção entre o que se promete e o que fica por dentro não nasceu com a SAP. David Parnas propôs que cada módulo escondesse uma decisão difícil ou sujeita a mudança; as aulas [aula:ocultar] e [aula:interfacepequena] contam essa história. Aqui interessa o que acontece quando alguém de fora fura o esconderijo.

Quem lê uma tabela interna passa a depender de uma decisão que o fornecedor se reservou o direito de mudar. O defeito não aparece no dia em que a leitura é escrita. Aparece quando o fornecedor exerce um direito que sempre teve. Por isso a conversa sobre C costuma azedar: um lado diz "funciona há doze anos", o outro diz "nunca foi permitido", e as duas frases são verdadeiras.

Há uma complicação que nenhuma tabela de classes resolve. Um engenheiro do Google deu nome a ela, a lei de Hyrum: com usuários suficientes, todo comportamento observável de uma interface acaba virando dependência de alguém, não importa o que o contrato diga [@winters2020]. Uma interface liberada promete os campos e o significado. Ela não promete a ordem das linhas, o tempo de resposta nem o texto de uma mensagem. Uma extensão A que depende da ordem das linhas é A na verificação e frágil na vida.

## Quem decide sobre aquilo que o contrato não diz
Existe uma teoria econômica para a tabela interna, e ela nasceu longe do software. Em 1983, Sanford Grossman e Oliver Hart se perguntaram por que uma empresa compra outra em vez de assinar um contrato com ela. A resposta parte de um fato que advogadas conhecem: todo contrato real é incompleto. Ele esquece coisas. A pergunta que importa passa a ser quem tem o direito de decidir sobre o que ficou de fora. Os dois chamaram isso de **direito residual de controle**, e o atribuíram a quem é dono do bem [@hart2016, p. 372-373].

O exemplo de Hart é uma usina que se instala ao lado de uma mina de carvão. O contrato fala em quantidade e preço, e esquece o teor de cinza. Anos depois, a mina prefere entregar carvão com mais cinza. Está no direito dela. A usina não tem para onde ir, e a mina pode cobrar caro para mudar [@hart2016, p. 373-374].

Troque a mina pelo fornecedor do ERP e a cinza por uma coluna. A leitura abaixo é da aula.

| Classe | O que está escrito | Quem decide sobre o resto |
|---|---|---|
| A | o uso prometido, por tipo de contrato | o fornecedor, dentro do que prometeu |
| B | documentação, e nenhuma promessa formal | o fornecedor, contido pela própria reputação |
| C | nada | o fornecedor, sem dever nada |
| D | um aviso para não usar | você, por sua conta, em um bem que não é seu |

A teoria ajuda a ver três coisas. **O nível A também é incompleto.** O contrato cobre campos e significado, e cala sobre velocidade, preço do serviço e ritmo de mudança. **A distância entre A e B é menor do que parece**, porque a reputação também segura: quebrar uma função usada no mundo todo custaria clientes. **E quem se instala ao lado da mina deveria saber disso antes.** Uma empresa pode aceitar um C com os olhos abertos. O que a teoria condena é a surpresa.

Ela também tem limite. Hart modela duas partes que negociam. Uma fábrica de móveis não renegocia com a SAP: escolhe entre usar, contornar e sair. O poder dela aparece em grupo, nos canais de sugestão e nas associações de clientes.

## De três camadas para quatro notas, e o motivo declarado
Até 2025, a SAP ensinava um modelo de três camadas: a primeira só com interfaces liberadas, a segunda de pontes, a terceira com o código clássico. O material atual diz que ele foi aposentado, e conta por quê. A mensagem do núcleo limpo tinha virado tudo ou nada, "ou você está limpo, ou não está". Isso não combinava com interfaces antigas que, sem contrato, eram bastante estáveis, nem com empresas que não vão jogar fora o próprio código [@sapcurso]. O anúncio é de 12 de agosto de 2025 [@sapniveis].

A mudança merece duas leituras. Na generosa, o fornecedor ouviu quem usa e trocou um sim ou não por uma escala. Na desconfiada, a escala traz as clientes de código antigo para dentro da conversa sobre a plataforma nova, que é um produto à venda. As duas cabem no mesmo texto. O próprio anúncio recomenda estratégia que começa pela plataforma da SAP [@sapniveis].

Fora do fornecedor, a gradação é bem mais velha. Em 2001, Brehm, Heinzl e Markus já descreviam um conjunto de opções entre configurar e modificar, com consequências para o risco e para a troca de versão [@brehm2001]. Uma revisão de 2024 reuniu 137 definições de 26 artigos e viu o deslocamento: no ERP instalado em casa, falava-se de mudar o código; no ERP em nuvem, fala-se de interfaces e integração [@abendroth2024, p. 17]. A escolha entre configurar, estender e modificar é de [aula:nucleo]. Esta aula começa depois: a extensão existe, e é preciso saber em que ela se apoia.

## Quatro confusões que custam reunião
**Limpo não é "sem extensão".** Uma empresa com 60 extensões A tem o núcleo mais limpo do que uma com três D.

**"Ao lado" não é uma nota.** A SAP tem uma página de treinamento que diz que a extensão em outra plataforma "é sempre estável" e não é afetada por novas versões [@sapestrategia]. A página das notas diz outra coisa: vale a pior tecnologia usada, dentro ou fora [@sapcurso]. As duas são oficiais, e a segunda é a que descreve o risco. Um programa ao lado que chama uma função interna por conexão remota quebra na mesma segunda-feira que o de dentro.

**Nota não é prioridade.** Ela diz o tamanho da exposição. Falta multiplicar pelo que a extensão faz e por quem depende dela.

**Nota não é para sempre.** A SAP avisa que um objeto interno pode ser reclassificado para B ou para D [@sapcurso]. A extensão muda de nota sem que ninguém toque nela. Quanto isso acontece, na prática, é o que a parte "Linha a linha" mede.

# imagine
## O mercado acerta a fiação e esconde o síndico
As quatro geladeiras gelam igual, e só a ligação conta o futuro. É a ideia inteira. Três coisas ficaram fora do desenho.

**Quem promete também decide quando trocar.** No mercado, a administração instalou a tomada e marcou a obra. Ela pode dizer que a tomada nova é a única segura, e pode também cobrar por ela. A feirante não está errada em perguntar quem ganha com a troca.

**A emenda no cabo às vezes foi a única saída.** Se o mercado levou três anos para instalar a tomada, e o peixe chegava toda manhã, a feirante que furou a parede salvou a banca. Chamar aquilo de relaxo apaga a pergunta útil: por que a tomada demorou tanto?

**A conta da obra não vai para quem furou.** Quando a parede abre, quem passa a noite ali é o eletricista do mercado. Quem ganhou com o furo e quem paga por ele são pessoas diferentes. Quase toda briga sobre extensão tem essa forma.

# preveja
## A média parece justa, e mede outra coisa
A pergunta da primeira passada tinha uma isca: nove peças boas em dez. A média parece premiar o esforço. Ela falha por dois motivos diferentes.

O primeiro é de sentido. Uma extensão para quando **qualquer** ponto dela para. É uma corrente, e não uma sacola de notas.

O segundo é de medida. As letras têm ordem e não têm distância. Ninguém disse que de A para B é o mesmo tanto que de C para D.

::: teorema A pior nota resiste à troca de números; a média, não
Seja $f$ qualquer forma de trocar as letras por números que respeite a ordem $D < C < B < A$. A comparação de duas extensões pelo **mínimo** dá o mesmo resultado para toda $f$. A comparação pela **média** pode se inverter de uma $f$ para outra.
:::
::: demonstracao
Mínimo: como $f$ cresce com a nota, $\min f(c) = f(\min c)$. Comparar $f(\min c)$ de duas extensões é comparar as duas piores letras, qualquer que seja $f$.

Média: um exemplo decide. A extensão $X$ tem um ponto A e um D. A extensão $Y$ tem dois pontos C. Com $A = 4$, $B = 3$, $C = 2$, $D = 1$, a média de $X$ é 2,5 e a de $Y$ é 2: $X$ vence. Com $A = 4$, $B = 3{,}9$, $C = 3{,}8$, $D = 1$, a ordem das letras é a mesma, a média de $X$ é 2,5 e a de $Y$ é 3,8: $Y$ vence.
:::

Uma planilha que tira média de letras está medindo a escolha de quem pôs os números. Isso vale para nota de risco, de satisfação e de maturidade.

## Três previsões para testar antes de abrir a lista
**"As D são as mais usadas, porque nasceram de urgência."** Pode ser. Também há D que ninguém roda há anos. Sebastian Eder e colegas mediram dois anos de uso de um sistema de uma resseguradora: 25% dos métodos nunca foram executados [@eder2012, p. 1107]. É um sistema só, escrito em C# para a própria empresa, por uma equipe pequena, e não um ERP. Serve como motivo para medir o seu, e não como estimativa do seu.

**"Quem pediu sabe o que usa."** O mesmo grupo relata, de um estudo anterior seu, que para mais de 70% das funções sem uso nenhum as pessoas responsáveis se surpreenderam ao saber [@eder2012, p. 1102].

**"A verificação automática acha tudo o que importa."** Ela acha o que está escrito no código. Não vê o relatório de fora que se conecta direto ao banco, nem a planilha que grava por uma conexão antiga. Pergunte antes quem entra pela lateral.

# rodar
## A pior nota não conta quantas peças podem falhar
O mínimo é uma boa regra de triagem e uma má medida de risco. O programa abaixo dá a cada classe uma chance de quebrar em uma versão nova. **As chances são inventadas.** A extensão para se ao menos uma peça quebrar, e as peças são tratadas como independentes.

```python rodar
chance = {"A": 0.01, "B": 0.04, "C": 0.25, "D": 0.60}


def parar(pecas):
    segue = 1.0
    for nota, quantas in pecas.items():
        segue *= (1 - chance[nota]) ** quantas
    return 1 - segue


extensoes = {
    "etiqueta": {"A": 9, "D": 1},
    "frete": {"C": 1},
    "compra": {"B": 40},
    "aviso": {"A": 10},
}
for nome, pecas in extensoes.items():
    nota = max(pecas)
    total = sum(pecas.values())
    risco = f"{parar(pecas):.0%}"
    print(f"{nome:9} nota {nota} pecas {total:2} para {risco:>4}")
```

A regra põe a compra (B) acima do frete (C). A conta diz que a compra para com muito mais frequência: 80% contra 25%. São quarenta peças pequenas, e uma falha para tudo. Troque os números, e a ordem muda. O que não muda é a lição.

::: teorema Quantas peças boas valem uma ruim
Se uma peça de classe boa quebra com chance $b$ e uma de classe ruim com chance $r > b$, e as quebras são independentes, uma extensão só de peças boas tem mais chance de parar do que a de uma única peça ruim quando o número de peças $n$ satisfaz
$$ n > \frac{\ln(1 - r)}{\ln(1 - b)}. $$
:::
::: demonstracao
A primeira segue viva com chance $(1-b)^n$, e a segunda com chance $1 - r$. A primeira corre mais risco quando $(1-b)^n < 1 - r$. Aplique o logaritmo e divida por $\ln(1-b)$, que é negativo: a desigualdade vira.
:::

Com $b = 0{,}04$ e $r = 0{,}25$, o limite é 7,05: a partir de oito peças B, a chance de parar passa a de uma C. A independência é uma hipótese forte. Uma versão nova costuma mexer em um pedaço do produto, e quebra várias peças vizinhas juntas. Isso diminui a chance de "ao menos uma" e aumenta o estrago quando acontece.

Então a regra da SAP está errada? Não: ela responde a outra pergunta. A nota diz **de que tipo** é a pior dependência, e isso é suficiente para decidir o que consertar primeiro **dentro** da extensão. Para comparar extensões, leve junto a contagem. A ficha honesta tem três colunas: pior nota, quantas peças nessa nota, quantas peças ao todo.

## Os 36 dias da Jatobá, refeitos com o que ninguém usa
A decisão da primeira passada gastou 36 dias para levar seis D a B e poupou 42 dias por versão. Falta comparar com um caminho que não estava na mesa. Suponha que a medição de uso mostre 15 das 60 extensões sem nenhuma execução: três A, seis B, quatro C e duas D. Aposentar cada uma custa um dia, com cópia guardada e aviso.

```python rodar
quantas = {"A": 12, "B": 22, "C": 18, "D": 8}
dias = {"A": 0.5, "B": 1, "C": 3, "D": 8}


def teste(lista):
    return sum(lista[n] * dias[n] for n in lista)


def linha(nome, lista, gasto):
    poupa = teste(quantas) - teste(lista)
    versoes = f"{gasto / poupa:.1f}" if poupa else "-"
    agora = teste(lista)
    print(f"{nome:22} {agora:6.1f} {gasto:6} {versoes:>5}")


print(f"{'plano':22} {'teste':>6} {'gasto':>6} {'paga':>5}")
linha("como esta", quantas, 0)
linha("seis D para B", {"A": 12, "B": 28, "C": 18, "D": 2}, 36)
linha("tudo para A", {"A": 60, "B": 0, "C": 0, "D": 0}, 720)
metade = {"A": 9, "B": 16, "C": 14, "D": 6}
linha("apagar 15 sem uso", metade, 15)
melhor = metade | {"B": 20, "D": 2}
linha("apagar 15, 4 D para B", melhor, 15 + 24)
```

```svg alt="Três barras: como está, 146 dias de teste; seis D para B, 104 dias com 36 de gasto; apagar 15 e levar quatro D a B, 82,5 dias com 39 de gasto" legenda="O comprimento da barra é o teste que se paga em toda versão. O valor em amarelo se paga uma vez. Os dois planos de baixo custam quase o mesmo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">dias de teste em cada versão</text><text x="20" y="52" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">como está</text><rect x="20" y="60" width="248" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="276.2" y="76" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">146</text><text x="384" y="52" font-size="15" text-anchor="end" fill="#facc15">gasto: 0</text><text x="20" y="110" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">seis D para B</text><rect x="20" y="118" width="177" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="204.79999999999998" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">104</text><text x="384" y="110" font-size="15" text-anchor="end" fill="#facc15">gasto: 36 dias</text><text x="20" y="168" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">apagar 15, quatro D para B</text><rect x="20" y="176" width="140" height="20" rx="4" fill="#34d399" opacity=".85"/><text x="168.25" y="192" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">82,5</text><text x="384" y="168" font-size="15" text-anchor="end" fill="#facc15">gasto: 39 dias</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">a barra menor é a melhor</text></svg>
```

Leia as duas linhas que gastam quase o mesmo. "Seis D para B" usa 36 dias e baixa o teste de 146 para 104. "Apagar 15, e levar a B as quatro D mais urgentes" usa 39 e baixa para 82,5. Três dias a mais compram 21,5 dias a menos **em cada versão**. E a linha "tudo para A" precisa de mais de seis versões para se pagar, se nada mudar no caminho.

Os números são inventados, e a proporção de um quarto sem uso veio de um sistema que não é um ERP. O que o exemplo mostra é a ordem das perguntas: **alguém usa?** vem antes de **que nota tem?** Refazer com perfeição uma extensão morta é o gasto mais limpo e mais inútil da lista.

O cuidado é com o que parece morto. O relatório de encerramento do ano roda uma vez em doze meses. A rotina de emergência não roda nunca, e existe para o dia ruim. No estudo da resseguradora, parte do que não era usado era tratamento de exceção [@eder2012, p. 1109]. Três meses de silêncio não autorizam a apagar: autorizam a perguntar.

## Esperar pela interface liberada tem um preço por versão
"Não vamos mexer agora, porque a SAP deve liberar uma interface." A frase pode ser sabedoria ou adiamento. Dá para separar as duas com uma conta curta.

Suponha que o destino final seja o nível A, e que ele só fique possível quando a interface sair. Chame de $q$ a chance de ela sair até a próxima versão. Existe um passo intermediário, a função clássica, que custa $K$ dias agora e poupa $s$ dias de teste por versão. Quem espera corre atrás de não pagar $K$.

::: teorema Quando vale esperar
Se $q$, $K$ e $s$ não mudam de uma versão para outra, esperar compensa somente quando
$$ q \cdot K > s. $$
:::
::: demonstracao
Compare dar o passo hoje com esperar uma versão e então decidir igual. Quem espera paga $s$ dias a mais de teste. Com chance $q$, a interface saiu, e os $K$ dias do passo intermediário não são gastos. Com chance $1 - q$, eles são gastos do mesmo jeito, só mais tarde. O saldo esperado da espera é $qK - s$. Se é negativo, não vale esperar uma vez. Como a situação na versão seguinte é idêntica, também não vale esperar duas, nem três.
:::

Ponha os dias da Jatobá. Os custos de C e de B são novos e inventados.

| Passo | Custa $K$ | Poupa $s$ por versão | Só espere se a chance passar de |
|---|---|---|---|
| D para B | 6 | 7 | nunca: $7/6$ é mais que 100% |
| C para B | 5 | 2 | 40% |
| B para A | 15 | 0,5 | 3% |

A tabela transforma uma discussão de gosto em três regras. **D não espera.** O teste de uma única versão já custa mais do que o conserto. **C depende de informação**, e a informação existe: há pedido aberto no fornecedor? A sucessora aparece na lista? **B espera quase sempre**, e por isso levar todas as B para A é o pedaço mais caro e menos urgente do plano "tudo para A".

A conta deixa duas coisas de fora. O D que grava onde não deve pode estragar dado hoje, e isso só reforça a primeira linha. E $q$ é um palpite. Se o comitê não consegue dizer de onde ele saiu, use zero.

## Comprar teste em vez de comprar nota
Há uma terceira alavanca que o debate sobre notas esconde. Os 8 dias da D não são uma lei da natureza. São o custo de testar **à mão**. Uma prova automática de três entregas, uma delas impressa duas vezes, roda em minutos em toda versão.

Suponha que montar essa prova custe 5 dias e baixe o teste de 8 para 3. Paga-se em uma versão, como a mudança de D para B. E serve para qualquer nota: uma B com quarenta peças ganha mais com prova automática do que com uma letra melhor.

O que ela não faz é tirar o risco. A prova avisa que quebrou. A extensão continua apoiada em algo que o fornecedor pode mudar, e, se ela grava em tabela alheia, continua pulando conferências toda noite. Por isso a ordem sugerida é: tirar primeiro o que **estraga dado**, automatizar o teste do que tem **muitas peças**, e subir a nota do que sobra quando houver outro motivo para mexer. É opinião da aula, apoiada na conta, e não em estudo.

## O trabalho de testar também é um estoque
Exceções entram e saem. Se entram 2 por mês e cada uma fica em média 15 meses, a empresa convive com 30, mesmo que ninguém decida ter 30. É a lei de Little, que [aula:littleproc] demonstra: o estoque é a entrada vezes a permanência. Para baixar o estoque, só há duas alavancas, aceitar menos ou encurtar a vida. Um comitê que discute cada pedido e nunca discute a **saída** está mexendo em uma alavanca só.

# linhas
## O nível A cumpriu a promessa? Uma contagem em três versões
A SAP publica a lista de objetos liberados em um arquivo por versão, em repositório aberto [@saplista]. Dá para comparar os arquivos e perguntar: do que estava liberado na versão 2022, o que continua liberado na 2025? Baixamos os arquivos em 30 de dezembro de 2026 e casamos os objetos por tipo e nome. **A contagem é da aula, e não da SAP.**

::: experimento Da versão 2022 à 2025, segundo pacote de funções
Arquivos `objectReleaseInfo_PCE2022.json` e `objectReleaseInfo_PCE2025_2.json`. Objetos com estado "liberado" no primeiro: 12.594.

| Situação no arquivo de 2025 | Objetos | Parte |
|---|---|---|
| continuam liberados | 12.272 | 97,4% |
| marcados como obsoletos | 38 | 0,3% |
| não constam mais | 283 | 2,2% |
| outro estado | 1 | menos de 0,1% |

Entre os tipos que um programa costuma chamar, a parte que não consta mais foi de 1,0% nas visões de dados, 2,4% nas interfaces de classe, 2,8% nas classes e 4,4% nos pontos de encaixe.
:::

```svg alt="Cem quadrados: noventa e sete verdes cheios, dois vermelhos tracejados e um amarelo" legenda="Cada quadrado vale 1% dos 12.594 objetos liberados na versão 2022. O amarelo está arredondado para cima: são 0,3%. Não constar é diferente de ter quebrado."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">de cada 100 liberados em 2022</text><rect x="30.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="110" width="12" height="12" rx="2" fill="#3a3214" stroke="#facc15" stroke-width="2"/><rect x="339.6" y="110" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><rect x="356.8" y="110" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><rect x="30" y="142" width="12" height="12" rx="2" fill="#34d399"/><text x="50" y="153" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">97 seguem liberados</text><rect x="30" y="166" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><text x="50" y="177" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">2 não constam mais</text><rect x="30" y="190" width="12" height="12" rx="2" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="50" y="201" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">menos de 1 ficou obsoleto</text></svg>
```

Cuidados com esses números. **Sumir da lista não é quebrar.** Dos 283, 110 são de um tipo só, que não é interface de programa, e 28 reaparecem com o mesmo nome em outro tipo. Vários podem ter sido listados por engano em 2022. **Continuar na lista não é funcionar igual**: o arquivo diz o estado, e não o comportamento. **É a palavra do fornecedor sobre si mesmo**, publicada por ele. O arquivo de 2022 pode ter sido corrigido depois de publicado. E três versões são uma janela curta.

Dito isso, o resultado é informativo. A promessa do nível A é forte e **não é absoluta**. Quem tem 100 pontos de contato liberados pode esperar, nesse intervalo, dois ou três casos para olhar, em média. É pouco trabalho, e não é zero. Planeje a verificação antes de cada versão mesmo para as extensões A.

## O nível B, sem contrato, não perdeu nenhum
Se o contrato formal é o que separa A de B, as interfaces clássicas deveriam ser menos confiáveis. O repositório da SAP guarda as versões antigas do arquivo que lista as clássicas. Comparamos a de 31 de julho de 2025, duas semanas antes do anúncio dos níveis, com a de 22 de dezembro de 2026.

::: experimento Dezessete meses de classificação
| Estado em julho de 2025 | Objetos | Em dezembro de 2026 |
|---|---|---|
| clássica | 7.676 | as 7.676 continuam clássicas |
| não use | 479 | 458 continuam, 20 saíram da lista, 1 virou clássica |

No período entraram 1.093 clássicas novas e 15 marcações de "não use".
:::

Nenhuma clássica daquela lista perdeu o posto. Os dois resultados não se comparam direto: aqui são 17 meses, e no nível A são três versões do produto; uma lista é curada à mão por especialistas, e a outra sai do sistema. E uma classificação estável pode querer dizer só que ninguém a revisou.

Mesmo com esses cuidados, o dado enfraquece um argumento comum em proposta: o de que B é "quase C" e precisa sair logo. Até aqui, na palavra do próprio fornecedor, B foi um lugar estável para ficar. Ele também mostra a direção do movimento. A lista cresce por **promoção**: objetos que ontem eram C, por não constarem, hoje são B. Vale rodar a verificação de novo antes de gastar um dia com uma extensão C.

## A lista cresceu, e quase tudo que cresceu é tipo de dado
Os liberados passaram de 12.594 para 43.611. Uma apresentação diria "três vezes e meia mais interfaces". Separe um tipo: os elementos de dados, que descrevem campos, passaram de 1.070 para 24.994. Tirando-os, o crescimento é de 11.524 para 18.617, ou **62%**. É um crescimento real, e bem menor do que o título sugere.

Para quem decide, a pergunta nunca é quantos objetos há. É se há um **para o seu caso**. A lista ajuda com o que não será liberado: são 619 objetos nesse estado, e 602 trazem uma sucessora ou o nome de um conceito que a substitui. Com os obsoletos, o arquivo é menos generoso: dos 310, só 99 trazem esse caminho.

O outro arquivo, o das interfaces clássicas, lista 8.770 objetos no nível B e 473 marcados como "não use", que levam a D. Mais da metade das clássicas são funções, 4.790. O nível B é grande porque a história do produto é grande.

## O que outras plataformas aprenderam com a mesma porta
A SAP não é a primeira a conviver com clientes que usam o que não deviam. Três ecossistemas foram estudados ou documentados com mais detalhe.

**Eclipse.** John Businge, Alexander Serebrenik e Mark van den Brand analisaram 467 extensões de terceiros, com 1.447 versões. As que dependiam só de interfaces públicas tiveram taxa muito alta de compatibilidade com versões novas, comparadas às que usavam ao menos uma interna. E veio a surpresa: extensões **recentes** que usavam interfaces internas também iam bem, porque se apoiavam em peças internas **antigas**, e não nas recém-criadas [@businge2012a]. Em outro trabalho, com 288 extensões, o mesmo grupo achou chance alta de compatibilidade quando só peças internas antigas eram usadas [@businge2012b].

Isso sugere um refinamento que a escala da SAP não tem: **dentro do C, a idade do objeto importa**. Uma tabela interna que não muda há vinte anos e uma criada na última versão recebem a mesma letra. A sugestão é da aula. O registro de mudanças que a SAP promete para objetos internos [@sapcurso] permitiria testá-la com dados do próprio produto.

**Android.** Li Li e colegas examinaram 17 versões do código do Android. A cada versão, some uma parte das interfaces inacessíveis, de quase nada a 62,9% das internas [@li2016, p. 415]. Somamos os números do gráfico deles para as interfaces escondidas: nas 16 passagens de versão, 1.786 foram removidas e 382 viraram públicas [@li2016, p. 417]. Para cada uma promovida, quase cinco sumiram. "Vou usar agora, e um dia ela será oficial" é uma aposta ruim, naquele ecossistema.

**Java.** O projeto da linguagem dividiu as interfaces internas em duas: as que se usavam por comodidade, fechadas logo, e as críticas, que não tinham substituta e ficaram abertas até haver uma [@jep260]. O fechamento veio em etapas: aviso na versão 9, em 2017, bloqueio por padrão na 16, em março de 2021, e na 17 o fim da opção geral que afrouxava a regra [@jep403].

| | O que acontece com quem usa o interno | Quem decide o ritmo |
|---|---|---|
| Android | desde a versão 9, há listas: bloqueada, bloqueada conforme a versão alvo, tolerada sem suporte [@androidlistas] | a plataforma, em tempo de execução |
| Java | aviso, depois bloqueio, com anos de intervalo | a plataforma, em tempo de execução |
| SAP, edição privada | nota e apontamento; a cliente escolhe se bloqueia [@sapatc] | cada empresa |

A última linha explica por que o assunto chega ao comitê. No Android e no Java, a plataforma fechou a porta. Na edição privada do SAP, a porta segue aberta, e **a decisão de fechar foi entregue a você**. Isso é liberdade, e é também trabalho político que o fornecedor não quis fazer.

## Aviso sem data vira papel de parede
A verificação automática aponta B como informação, C como aviso e D como erro [@sapcurso]. Também pode bloquear o transporte de um programa com erro ou aviso, se a empresa ligar isso [@sapatc].

O livro de engenharia do Google separa dois jeitos de aposentar uma peça. O aviso sem prazo serve para divulgar a alternativa, e quase não move quem já usa. A aposentadoria com data move, desde que alguém ajude na mudança [@wright2020]. É relato de uma empresa sobre si mesma. O que os estudos dizem de quem ignora avisos está em [aula:paralela].

Brittany Johnson e colegas entrevistaram 20 pessoas que programam sobre ferramentas de verificação. Todas achavam útil. Os alarmes falsos e o modo de apresentar os avisos estavam entre as razões para não usar [@johnson2013]. Some isso à primeira rodada de uma verificação em um sistema de vinte anos, com milhares de apontamentos, e a reação é previsível: ninguém abre a lista na segunda semana.

A saída conhecida é congelar o passado e proteger o futuro. A SAP recomenda registrar isenções ou uma linha de base para o código antigo e aplicar a regra ao que é novo [@sapatc]. Acrescente duas colunas à isenção, dona e data, e ela deixa de ser perdão e vira plano.

## O que a verificação não alcança, e quanto ler à mão
O guia de exemplos da própria SAP traz um caso instrutivo. Um comando de leitura com o nome da tabela escrito como **texto**, montado na hora, passa pela compilação sem apontar nada, mesmo quando a tabela não está liberada. O erro só aparece quando o programa roda, na versão restrita da linguagem [@sapnuvem]. Uma verificação que lê o código parado tem o mesmo limite: ela não sabe que valor um texto terá às três da tarde.

Isso não é preguiça de quem fez a ferramenta. Decidir o que um programa qualquer vai fazer, sem rodá-lo, é impossível no caso geral. Toda verificação desse tipo escolhe entre avisar demais e avisar de menos.

Uma amostra lida por gente dá a medida do que escapa. Sorteie 30 extensões que a verificação aprovou e leia cada uma por meia hora. Se nenhuma tiver problema, o que se pode afirmar?

$$ (1 - p)^{30} = 0{,}05 \;\Rightarrow\; p = 1 - 0{,}05^{1/30} \approx 9{,}5\% $$

Se a parte de aprovações erradas fosse maior do que 9,5%, a chance de não achar nenhuma em 30 seria menor que 5%. É a regra prática do "três dividido pelo tamanho da amostra". Quinze horas de leitura, e a frase honesta para o comitê fica pronta: "a verificação pode estar errando em até uma a cada dez, e não achamos nenhuma". Não achar nada em 30 não é o mesmo que não haver nada em 200.

## Escreva a exceção para quem vai removê-la
A SAP sugere um comitê que registre a razão de cada desvio, para que alguém possa tirá-lo quando o produto ganhar a função [@sapestrategia]. O registro costuma nascer para a auditoria. Escreva-o para outra leitora: a pessoa que, daqui a três anos, vai querer apagar a extensão e ter medo.

Ela precisa de seis linhas, que a "Agora você" preenche com um caso: o que decide a nota; o que a empresa perde se a extensão parar; quem percebe primeiro; que condição permite removê-la; como testar que deu certo; e quem assinou o risco até lá.

Exceções anotadas saem? Bavota e Russo olharam comentários em que a própria pessoa admite uma solução provisória, em 159 projetos. O número cresce com o tempo, porque entram mais do que saem [@bavota2016]. Jiakun Liu e colegas, em sete projetos de aprendizado de máquina, mediram a meia-vida: de 36 a 463 dias conforme o projeto. Os tipos mais comuns foram removidos, na maior parte, por quem os escreveu [@liu2021, p. 4, 21]. São comentários em código aberto, e não extensões de ERP. O segundo achado pede atenção mesmo assim: se quem anota é quem limpa, **a saída de uma pessoa transforma as exceções dela em permanentes**. É o assunto da próxima cena.

# quebre
## O quadro com os nomes
Celeste coordena o projeto da troca de versão na Móveis Jatobá. A diretoria cobra avanço, e ela põe na parede uma tabela que qualquer pessoa entende em dois segundos:

| Quem programou | Extensões D |
|---|---|
| Olavo | 6 |
| consultoria, de 2019 | 2 |
| Bia | 0 |

A intenção é boa: sem nome, ninguém age. Na semana seguinte, Olavo entrega a classificação de dois relatórios novos. Marcou B nos dois. Dandara abre o código e acha, em cada um, a leitura de uma tabela interna. Seriam C.

Em doze anos, ele nunca tinha errado uma dessas. **O quadro não consertou nenhuma extensão. Estragou a planilha.**

### A conta que faltava na parede
Dandara não discute se Olavo é bom. Ela pede dez minutos a Celeste e leva as 60 extensões separadas por outra coluna: o prazo que a área deu quando pediu.

| | Pedidas com menos de uma semana | Pedidas com prazo normal |
|---|---|---|
| Olavo | 12, das quais 5 D | 33, das quais 1 D |
| consultoria | 3, das quais 1 D | 2, das quais 1 D |
| Bia | nenhuma | 10, nenhuma D |
| **Total** | **15, das quais 6 D (40%)** | **45, das quais 2 D (4%)** |

```svg alt="Dois grupos de quadrados: quinze pedidos urgentes, seis com xis; quarenta e cinco pedidos com prazo normal, dois com xis" legenda="Cada quadrado é uma extensão. O xis marca as D. Os grupos separam o prazo dado, e não quem programou."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="92" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">menos de 1 semana</text><text x="282" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">prazo normal</text><path d="M180 14V190" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><rect x="34" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M38 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="58" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M62 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="82" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M86 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="106" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M110 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="130" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M134 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="34" y="66" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M38 70l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="58" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="82" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="34" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="58" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="82" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M200 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="217" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M221 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="238" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="92" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">6 em 15: 40%</text><text x="286" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2 em 45: 4%</text><rect x="40" y="204" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M44 208l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><text x="64" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">nota D</text><rect x="210" y="204" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="234" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">outras notas</text></svg>
```

Olavo escreveu 45 das 60. Em proporção, 13% das dele são D, contra 40% das da consultoria. E, com prazo normal, ele errou uma em 33. O que acompanha o D é a semana curta. O quadro culpava quem atendeu o telefone.

A conta tem limites, e Dandara os diz antes que alguém os ache. São poucos casos. Pedido urgente pode ser também pedido difícil. E Bia chegou faz um ano, quando a regra já existia. A tabela sugere onde olhar. Não prova que a pressa causou o D. Os números são inventados.

### O que cada um está defendendo
**Celeste** defende o avanço. Já viu lista sem dona envelhecer dois anos. Ela não quer humilhar ninguém, e se assusta ao ouvir que a parede fez isso.

**Olavo** defende doze anos. Durante esse tempo, o elogio na empresa era "o Olavo resolve", e resolver queria dizer entrar por onde desse. A regra nova chama de D o que a festa de fim de ano chamava de heroísmo. Ele não diz nada disso. Diz que a verificação "tem muito alarme falso", e em parte é verdade.

**Murilo**, diretor comercial, pediu 11 das 15 urgentes. Ele não está na parede nem sabe que ela existe.

### Três paredes possíveis
Dandara propõe trocar a tabela, e as duas conversam sobre o que cada opção cobra.

**Por quem pediu.** É mais justo com quem programou, e muda o alvo da vergonha. Murilo reagiria como Olavo, com mais poder: pediria exceção para as dele.

**Sem dono nenhum, só o total.** Ninguém se fere. E volta o problema de Celeste: 8 é um número que não acorda ninguém.

**Por processo, com o custo e a próxima ação.** "Etiqueta: 8 dias por versão; mover a marca para tabela nossa; Rosa e Olavo; 14 de março." Cada linha tem gente, ligada ao conserto e não ao pecado. O preço é que dá mais trabalho atualizar, e a diretoria precisa ler oito linhas em vez de um pódio.

Fica a terceira. Celeste acrescenta uma coluna que é dela: "pedido feito com que prazo". Não para acusar, e porque é a única que muda o ano que vem.

Falta Olavo. Dandara não faz discurso. Leva os dois relatórios, em particular: "estes dois leem tabela interna. Pela regra são C. O que eu não estou vendo?". Ele olha, demora e corrige as letras. Depois ela pergunta o que ele faria com as seis. Ele sabe, de cor, qual derruba o faturamento se alguém mexer errado. Isso não estava em registro nenhum.

### O que a pesquisa ajuda a entender, e onde ela para
Jennifer Marr e Stefan Thau estudaram o que acontece com o desempenho de quem perde posição. No beisebol profissional, a queda atingiu quem estava no alto, e não quem estava embaixo. Em experimento, reafirmar o valor da pessoa recuperou o desempenho [@marr2014]. Lemos o resumo, e jogador de beisebol não é programador. A hipótese que se leva para a Jatobá é modesta: a mesma parede pesa diferente para quem era a referência da casa, e pedir a Olavo o que só ele sabe pode valer mais do que consolá-lo.

Hal Varian ajuda com a regra. Ele modela sistemas que dependem do esforço de várias pessoas. No caso do elo mais fraco, mostra que cobrar o prejuízo de quem falhou não produz, em geral, o esforço certo: é preciso definir antes qual é o cuidado devido, e responsabilizar quem ficou abaixo dele [@varian2006, p. 4 do PDF]. Em português de comitê: **"quem quebrou paga" não funciona; "o combinado era este, e aqui está o que não foi feito" funciona melhor.** É um modelo, com pessoas que calculam. Serve de argumento contra o quadro de nomes e a favor de uma regra escrita antes do pedido urgente chegar.

O que acontece com um número quando ele vira cobrança é assunto de [aula:goodhart]. A cena acima é um caso.

::: exercicio Dois minutos com Murilo
Você vai falar com o diretor comercial, que pediu 11 das 15 extensões urgentes. Ele não sabe o que é núcleo limpo. Escreva o que diria, em até seis frases, terminando com um pedido que ele possa aceitar ou recusar. Não use "D", "C" nem "dívida técnica".
:::
::: solucao
Um caminho: "Murilo, em outubro o sistema troca de versão, e nós gastamos 8 dias testando cada programa que grava onde não devia. São oito programas, e seis nasceram de pedidos com menos de uma semana de prazo, boa parte da sua área. Na época, a venda valia a pressa, e ninguém avisou do custo. Queria combinar uma coisa daqui para a frente: quando for urgente de verdade, a gente faz, e você já assina junto a data para refazer direito. Se a data passar, o assunto vai para a sua pauta, e não para a nossa. Topa testar isso até junho?"

**Correção, de 0 a 5.** Fala em dias ou em consequência que ele reconhece (1). Reconhece que o pedido fazia sentido (1). Admite que a área técnica não avisou (1). Faz um pedido concreto, com prazo, que aceita um não (1). A solução faz quem pede participar do custo (1). Perde dois pontos quem levar a lista das 11 como prova contra ele.
:::

**Um degrau acima.** Uma principal desconfia de todo ranking com nome de gente em que falta a coluna de quem pediu. Uma diretora faz a pergunta desconfortável: durante doze anos, quem nesta sala agradeceu a Olavo por passar por cima da regra que agora o condena? O D da parede é também uma nota da diretoria, que pagou pela pressa com um elogio, e mandou a conta para o time da troca de versão. Consertar as oito extensões leva semanas. Parar de fabricar a nona depende de quem diz "é para sexta".

## Quando a adaptação pesada encontra um programa grande
A agência de seguros e trânsito do Quebec trocou sistemas antigos por um ERP da SAP e uma loja digital. A imprensa especializada resumiu assim o relatório da comissão de inquérito, chefiada por um juiz: a primeira fase correu razoavelmente bem, e a segunda, com licenças e veículos, no coração da missão da agência, pedia alto grau de adaptação do ERP. A comissão situou ali o começo dos problemas de dinheiro [@register2026].

Os números foram organizados por pesquisadoras da HEC Montréal. A primeira entrega estava orçada em 122 milhões de dólares canadenses e saiu por 117. A segunda, de 97 milhões, foi reestimada em 416: mais de quatro vezes [@hec2026, p. 9]. O sistema entrou no ar em fevereiro de 2023 com 6% dos testes finais por terminar [@hec2026, p. 9].

É tentador escrever "adaptou demais, e quebrou". Não dá para isolar isso. Na mesma fase, o escopo aumentou, as regras de negócio eram mal documentadas, e faltava gente [@register2026]. As pesquisadoras leem o caso pela governança: controles que existiam no papel e não paravam nada [@hec2026]. Para esta aula, sobra algo mais útil do que uma moral: **a parte mais própria da empresa é a que o produto padrão cobre pior, e é a última que alguém aceita padronizar.** Ali, "núcleo limpo" não responde. A pergunta honesta é se aquela parte deveria estar dentro do ERP.

O site da comissão recusou a leitura automática do relatório. O que está aqui vem da reportagem e da nota acadêmica, e não do relatório.

## Um número que anda sozinho há décadas
"Quando 5% do código do pacote é modificado, o custo da implantação quintuplica." A frase aparece em uma dissertação brasileira de 2003, que a cita de um manual de sistemas de informação [@souza2003, p. 58]. A regra é redonda e fácil de lembrar. Não achamos, na dissertação nem nesta busca, o estudo que a mediu: quantas empresas, que pacote, custo de quê.

Não a use em proposta. O que há de medido é mais humilde. Em uma pesquisa com 30 das maiores indústrias que atuam no Brasil, 80% puseram parametrização e customização nos dois níveis mais altos de dificuldade, e 57%, a adaptação à economia e à legislação do país [@oliveira2012, p. 602]. É a opinião de gestores de tecnologia, em 2006. Ela lembra que parte do que se chama de capricho, por aqui, é lei.

E nem todo desencaixe é real. Van Beijsterveld e Van Groenendaal acompanharam quatro empresas pequenas e médias e separaram desencaixe **verdadeiro** de **percebido**. Elas mudavam o sistema muitas vezes para resolver o segundo tipo, sem necessidade [@beijsterveld2016]. Quatro casos, lidos no resumo. A pergunta que fica serve para qualquer pedido: o sistema não faz, ou faz de outro jeito?

## Quem ganha quando a nota sobe
Levar tudo para A custaria 720 dias à Jatobá. Alguém venderia esses dias. A consultoria ganha com o projeto, o fornecedor ganha com a assinatura da plataforma de extensão, e a equipe interna ganha uma tecnologia nova no currículo. Nenhum desses interesses é feio. Todos empurram na mesma direção, e é por isso que precisam ser ditos.

Mover uma extensão para a plataforma do fornecedor troca uma corda por outra. Diminui a dependência da **versão** do ERP e aumenta a da **plataforma**, com preço, limite e calendário próprios. Como medir essa corda está em [aula:lockin].

O caminho ao lado traz também defeitos que não existiam dentro. O que era uma gravação só vira uma conversa entre dois sistemas. A chamada pode ser atendida e a resposta se perder: [aula:falhaparcial]. A mensagem pode chegar duas vezes: [aula:outbox]. A ligação pode cair às 22h: um serviço no ar 99,5% do tempo, chamado por outro com 99,9%, deixa o conjunto em 99,4%, se as quedas forem independentes. São cerca de 52 horas por ano, contra 9 do ERP sozinho. Para o aviso ao cliente, tanto faz. Para a conferência de crédito no meio do pedido, não.

## A medicina estudou por que ninguém tira o que já não serve
Quem já tentou apagar uma extensão antiga conhece a cena: todo mundo concorda que ela não deveria existir, e ninguém aperta o botão. Outra profissão tem a mesma dificuldade, com consequência bem mais séria, e a pesquisou. Kristen Anderson e colegas reuniram 21 estudos sobre o que ajuda e o que impede quem receita de suspender remédios que deixaram de ser adequados. Acharam quatro temas [@anderson2014].

| Tema no estudo | Na receita | Na extensão (analogia da aula) |
|---|---|---|
| consciência do problema | não perceber que aquele remédio já não cabe | ninguém mede o uso |
| inércia | saber, e não agir, porque parar parece valer menos do que continuar | "está funcionando, deixa" |
| confiança na própria capacidade | não ter segurança para mudar o que outra pessoa receitou | "foi o Olavo que fez, só ele sabe" |
| viabilidade | falta de tempo, de apoio e de rotina | não há dia de trabalho para remover |

A inércia é a mais instrutiva. O medo de consequências desconhecidas apareceu em 15 dos 22 artigos da revisão. E uma forma de não decidir é **devolver a decisão a quem receitou**, mesmo quando essa pessoa já não acompanha o caso [@anderson2014]. No comitê, isso se chama "precisamos ouvir quem pediu", e quem pediu saiu em 2021.

A analogia tem limite claro. Um remédio age em um corpo, e uma extensão se recria a partir da cópia. O erro de remover um programa quase sempre dá para desfazer, e essa é uma boa notícia: **o que torna a remoção possível é a volta barata**. Desligue antes de apagar. Deixe a extensão desligada por um ciclo inteiro do negócio, com a cópia guardada e um telefone que alguém atende. Quem ligar ensina mais sobre o uso do que qualquer reunião.

A segunda lição é sobre quem começa. Se cada tema pede um remédio diferente, um aviso geral por mensagem não resolve nenhum. Falta de consciência pede medida. Inércia pede data. Insegurança pede Olavo ao lado de quem vai mexer. Falta de tempo pede dias no plano, com nome.

## Por que a extensão existe muda o que fazer com ela
A nota diz em que a extensão se apoia. Falta a outra metade: por que ela existe. Três motivos cobrem quase tudo, e cada um envelhece de um jeito.

**A lei pede.** No Brasil, esse grupo é grande. A dificuldade de adaptar o ERP à economia e à legislação aparece na pesquisa com as indústrias citada acima [@oliveira2012, p. 602]. Uma extensão fiscal tem data de nascimento e, às vezes, de morte. O produto costuma absorver a regra depois. Guarde a norma que a justificou e o período em que vale, como em [aula:ibscbs]. Se a norma foi revogada, a extensão é candidata a sair, qualquer que seja a nota.

**A empresa faz diferente, e isso traz cliente.** A Jatobá aceita pedido com madeira escolhida pela cliente, tábua por tábua. Nenhum produto vai cobrir isso. É a extensão que merece os dias caros: levar a A, com prova automática, e manter alguém que a entenda.

**Sempre foi assim.** Um relatório com as colunas em outra ordem, uma tela com o nome antigo do setor. A conversa aqui não é técnica. Pergunte o que daria errado se sumisse na segunda-feira. Muitas vezes a resposta é uma pessoa que perderia um hábito, e isso tem peso: ela merece aviso, ajuda e tempo, e não uma extensão para sempre.

| | A ou B | C ou D |
|---|---|---|
| **Lei** | mantenha, com a data da norma | conserte já: erro aqui vira multa |
| **Diferença** | cuide bem | invista: é onde os dias rendem mais |
| **Hábito** | deixe sair na próxima versão | tire primeiro |

O canto de baixo, à direita, é onde a Jatobá deveria começar. São extensões de risco alto que não servem a uma lei nem a uma cliente. Quem as classifica como "diferença" precisa mostrar a cliente. A matriz é da aula, e o erro previsível é todo pedido virar diferença: peça a outra área que confira.

## Quando um assistente escreve a extensão
O anúncio dos níveis já vende um assistente que gera código ABAP limpo [@sapniveis], e o repositório oferece a lista de interfaces em um formato mais curto, feito para modelos de linguagem [@saplista]. É uma boa notícia, com uma conta escondida.

Se escrever uma extensão passa de dez dias para dois, a área vai pedir mais. O gargalo sai da escrita e vai para o que o assistente não faz: decidir se a extensão deve existir, testar com a Rosa e removê-la um dia. Volte à lei de Little. Com a permanência igual, dobrar a entrada dobra o estoque, **mesmo que todas nasçam A**. E uma extensão A também se testa, também confunde quem chega e também sobrevive a quem pediu.

Por isso a regra de entrada precisa de uma pergunta que não é técnica: quem vai sentir falta disto daqui a dois anos? Não encontramos medida do efeito desses assistentes sobre o número de extensões de ERP. O raciocínio é da aula, e a contagem é possível em qualquer empresa que guarde a data de criação.

## Cinco defeitos que passam pelo comitê
**A ponte que lava a nota.** Alguém embrulha uma tabela interna em uma função da casa e usa a função na extensão nova. A verificação da extensão nova fica limpa. A dependência mudou de endereço. Dê à ponte a própria nota, e conte quem passa por ela.

**A nota congelada.** A planilha é de março. A lista da SAP é de setembro. Guarde, junto da nota, a versão da lista que a produziu.

**A exceção sem saída.** "Até haver interface liberada." Quem confere se já há? Sem uma pessoa e uma data, a condição nunca é verificada.

**A extensão dividida para baixar a conta.** Uma D com dez peças vira nove A e uma D. O painel melhora, e o risco é o mesmo. Conte também os processos afetados.

**A regra que empurra para fora.** Proibido o caminho de dentro, a área monta uma planilha que lê do ERP e grava em outro lugar. A nota do núcleo melhora, e o processo fica mais frágil. A pesquisa sobre contornos vê neles, às vezes, o ensaio de uma mudança planejada [@alter2014]. Leia a planilha como pedido, e não só como desobediência.

# agora
## A ficha de exceção, preenchida
A extensão é a de desconto da Jatobá, que grava toda noite na tabela de pedidos.

| Campo | Preenchido |
|---|---|
| O que decide a nota | um ponto entre quatro: a gravação direta na tabela de pedidos |
| O que se perde se parar | 120 pedidos por noite saem sem o desconto combinado; o cliente reclama na fatura |
| Quem percebe primeiro | Lena, do atendimento, por volta das 9h |
| O que permite remover | a função clássica aceitar os quatro tipos de desconto; hoje aceita três |
| Como provar que deu certo | rodar as duas versões por cinco noites e comparar pedido a pedido |
| Dona, data e assinatura | Dandara; revisão em 30 de junho; risco aceito pelo diretor comercial até lá |

O campo mais ignorado é o terceiro. Quem percebe primeiro raramente está no comitê, e é quem pode dizer se a extensão ainda serve.

## Uma tarde para saber onde se está
1. Peça a lista de extensões com a data da última execução. Se ninguém mede, comece a medir hoje, e a tarde termina aqui.
2. Separe as que não rodaram em um ano inteiro. Pergunte às áreas, uma a uma.
3. Para as que sobram, anote pior nota, quantas peças nessa nota e quantas ao todo.
4. Marque as que gravam em tabela do produto. São as que podem estragar dado hoje.
5. Escolha três, e só três, para a próxima versão.

## Um comitê que decide pouco decide melhor
Se toda extensão passa pelo comitê, ele vira fila, e a fila vira o motivo para contorná-lo. Reparta a decisão pelo risco. O modelo abaixo é da aula, para adaptar.

| Nota pedida | Quem decide | Em quanto tempo | O que fica escrito |
|---|---|---|---|
| A | a pessoa que programa, com a verificação ligada | na hora | nada além do pedido |
| B | ela e mais uma colega | dois dias | a interface usada e a sucessora, se houver |
| C | a arquitetura e a área que pediu | uma semana | a ficha de exceção, com data |
| D | o comitê, com quem assina o risco presente | na próxima reunião, ou por urgência com prazo de 30 dias | a ficha, a assinatura e o dia de sair |

Faça a conta do tempo de gente. Com 90 pedidos por ano, 20 minutos cada e 7 pessoas na sala, são 210 horas. Se só as 8 D forem ao comitê, por uma hora cada, são 56. E 25 pedidos C, vistos por duas pessoas em 15 minutos, somam 12,5. As outras 140 horas voltam para o trabalho.

Duas proteções. **A urgência tem porta própria**, com validade: aprovada hoje, volta em 30 dias, ou é desligada. Sem essa porta, a área abre outra. **E o comitê olha a saída antes da entrada**: a reunião começa pelas exceções vencidas. Quem não removeu nada no trimestre explica isso antes de aprovar a próxima. Até onde vai a autoridade de cada pessoa é assunto de [aula:alcada].

## Exercícios, do balcão à prova de qualificação
::: exercicio Dar a nota e dizer o que falta
Três extensões. (1) Um aplicativo na plataforma ao lado chama, por conexão remota, uma função interna do ERP. (2) Um relatório dentro do ERP usa uma visão liberada e uma ponte da casa; a ponte lê uma tabela interna. (3) Um campo novo criado pela ferramenta de quem não programa. Dê a nota de cada uma e aponte uma informação que a nota não mostra.
:::
::: solucao
(1) C, pela função interna. Estar ao lado não muda nada. A nota não mostra que, além disso, a ligação pode cair.

(2) O relatório, visto sozinho, parece A. Com a ponte, o conjunto é C. Anote as duas, e quantas extensões usam a mesma ponte: consertá-la melhora todas.

(3) A. A nota não mostra se alguém preenche o campo.
:::

::: exercicio Quando a D pode esperar
Uma D grava em tabela da SAP uma vez por mês, com 5 registros, conferidos à mão por duas pessoas. Uma C lê uma tabela interna para calcular o frete de 900 pedidos por dia, sem conferência. Há seis dias de trabalho para uma das duas. Qual primeiro?
:::
::: solucao
Há defesa para as duas, e a letra sozinha não decide. Pela C: 900 pedidos por dia, erro silencioso, ninguém confere. Pela D: ela pula as conferências do produto já hoje, e não só na versão nova.

Uma resposta boa compara o **dano provável** e a **chance de alguém perceber**. Aqui, a C vence para a maioria das empresas. A D fica com exceção escrita, e com a pergunta: cinco registros por mês precisam de um programa?
:::

::: exercicio Quantas peças B valem uma C
A equipe estima em 2% a chance de uma peça B quebrar em uma versão, e em 15% a de uma C. A partir de quantas peças B a extensão corre mais risco do que uma com uma única C? O que muda se as quebras vierem em grupo?
:::
::: solucao
$$ n > \frac{\ln 0{,}85}{\ln 0{,}98} = \frac{-0{,}1625}{-0{,}0202} \approx 8{,}04. $$
A partir de nove peças.

Se as quebras vêm em grupo, a chance de haver ao menos uma cai, porque os estragos se concentram nas mesmas versões. No limite em que todas quebram juntas, vinte peças B têm 2% de chance, como uma só. O limite de nove é o caso independente, o pior para "ao menos uma".
:::

::: exercicio O estoque de exceções
Um comitê aprova 3 exceções por mês. Cada uma vive, em média, 20 meses. (a) Quantas haverá, no regime? (b) A diretoria quer 30. Escreva duas metas que chegam lá. (c) Por que "zerar as exceções até dezembro" é uma meta ruim?
:::
::: solucao
(a) $3 \times 20 = 60$.

(b) Aprovar 1,5 por mês com a mesma duração, ou manter 3 por mês e baixar a duração para 10 meses. Uma mistura também serve: 2 por mês com 15 meses.

(c) Porque se cumpre renomeando. Exceção vira "regra provisória", ou a extensão é reclassificada. Uma meta de **duração**, com a data de saída à vista, é mais difícil de enganar e mostra o trabalho feito.
:::

::: exercicio Ler o anúncio do fornecedor
Um slide diz: "As interfaces liberadas cresceram 3,5 vezes em três anos. 97% do que foi liberado continua liberado. Migre tudo para o nível A." Usando os números da parte "Linha a linha", diga o que está certo, o que engana e o que falta.
:::
::: solucao
**Certo:** de 12.594 para 43.611 são 3,5 vezes, e 97,4% permanecem.

**Engana:** a maior parte do crescimento é de elementos de dados; sem eles, 62%. E os 97,4% medem presença na lista, e não comportamento igual.

**Falta:** se existe interface para o **seu** caso; quanto custa migrar; e a conclusão não decorre dos dados. A estabilidade do A é um motivo para fazer extensão **nova** em A. Para as antigas, depende de quanto se poupa por versão: na Jatobá, "tudo para A" se paga depois de seis.
:::

::: exercicio Nível de qualificação: três propostas para a mesma cooperativa
A Cooperativa Pitanga, inventada, tem 200 extensões e troca de versão em nove meses. Dados: 140 têm nota; 60 ninguém classificou. Entre as 140, há 30 D. O uso foi medido por quatro meses: 70 extensões não rodaram. A cooperativa fecha safra em outubro, fora da janela medida.

**Proposta 1**, da consultoria: refazer as 30 D ao lado, por 600 dias. **Proposta 2**, da TI: apagar as 70 sem uso e testar o resto. **Proposta 3**, da diretoria: proibir extensão nova por um ano.

Recomende um caminho para os nove meses. Diga o que cada proposta acerta, o que os dados não permitem afirmar, quem perde com a sua recomendação e que evidência faria você mudar de ideia.
:::
::: solucao
**O que os dados não permitem.** Dizer que há 30 D: há 30 **conhecidas**. Se as 60 sem nota tiverem a mesma proporção, seriam mais umas 13, e não há razão para achar que têm, porque ninguém classificou justamente aquelas. Dizer que 70 não têm uso: a safra ficou fora da medida.

**O que cada uma acerta.** A 1 mira o risco maior. A 2 pergunta pelo uso antes de gastar. A 3 vê que a entrada importa tanto quanto o estoque.

**O que cada uma erra.** A 1 gasta 600 dias sem saber quais das 30 ainda servem. A 2 pode apagar a rotina da safra. A 3 empurra a necessidade para planilhas, e pune a área que não causou o problema.

**Um caminho defensável.** Primeiro mês: classificar as 60 com a verificação automática e mandar às áreas a lista das 70, com a pergunta "você usa isto na safra?". Segundo ao quarto: aposentar, com cópia e possibilidade de volta, só o que a área confirmar por escrito, e nada ligado à safra. Quarto ao oitavo: das D em uso, levar a B as que gravam em tabela do produto, começando pelas de maior volume. O que não couber vira exceção com dona e data. Extensão nova: aceita se nascer A ou B; D, só com assinatura de quem pediu. Último mês: teste e margem.

**Quem perde.** As áreas com pedido na fila esperam. Quem escreveu as D vê o próprio trabalho virar lista, e precisa entrar na conversa como quem sabe, e não como réu. A consultoria perde um contrato grande.

**O que mudaria a recomendação.** Uma classificação que mostre muitas D entre as 60. Uma interface liberada que cubra o caso mais pesado. Uma data de versão que não pode mover e um mês a menos.

**Correção, de 0 a 10.** Percebe que 30 é um piso (2). Percebe a safra fora da janela (2). Usa algo de cada proposta (1). Ordena uso antes de nota (1). Limita a entrada sem proibir (1). Diz quem perde e como falar com essas pessoas (2). Dá uma evidência que inverteria a escolha (1). Quem escolhe uma das três sem emendar fica com, no máximo, 5.
:::

## Quem paga os oito dias
::: exercicio Desenhar a cobrança sem criar um esconderijo
Hoje a conta do teste cai na equipe de Ítalo. A diretoria pensa em cobrar de cada área os dias das extensões dela. A área comercial tem 6 D e 10 C; a expedição tem 2 D e 8 C. Calcule a conta de cada uma por versão, só com essas notas. Diga um efeito bom, um efeito ruim e uma regra que reduza o ruim.
:::
::: solucao
Comercial: $6 \times 8 + 10 \times 3 = 78$ dias. Expedição: $2 \times 8 + 8 \times 3 = 40$.

**Bom:** quem pede passa a ver o preço, e a pergunta "ainda uso isto?" ganha dona. **Ruim:** a área passa a ter motivo para esconder a extensão, para tirá-la do ERP sem avisar ou para brigar pela nota. E a comercial paga por decisões de uma gestão anterior.

**Uma regra:** no primeiro ano, mostrar a conta sem cobrar. Perdoar o que for declarado até uma data. Depois, cobrar só o que entrar de novo e o que passar do prazo combinado. A ideia vem do argumento de Varian sobre cuidado devido: responsabiliza-se quem ficou abaixo do combinado, e não quem teve azar. A diferença entre mostrar e cobrar está em [aula:showback].

**Correção, de 0 a 5.** As duas contas certas (1). O efeito ruim é um comportamento, e não um sentimento (2). A regra trata o passado diferente do futuro (1). Diz quem perde (1).
:::

## Um roteiro de pesquisa que cabe em seis semanas
**Pergunta.** Dentro do nível C, a idade do objeto interno prevê se a extensão precisará de mudança na próxima versão?

**Método.** Em uma empresa que trocou de versão há pouco, liste as extensões C e os objetos internos que cada uma usa. Anote a versão em que cada objeto apareceu e se a extensão precisou mudar. Compare as que usam só objetos antigos com as que usam ao menos um novo, como Businge e colegas fizeram no Eclipse [@businge2012b].

**Ameaças.** Extensão antiga usa objeto antigo e já passou por várias peneiras: a que quebrava foi trocada. Isso faz o objeto antigo parecer mais seguro do que é. Uma empresa é um caso.

**O que o resultado muda.** Se a idade prevê, a escala ganha uma letra a mais dentro do C, e os dias de teste podem ir para onde rendem.

# lembrar
## O que está firme, e com que apoio
| Afirmação | Tipo de apoio |
|---|---|
| A nota é a da pior peça | regra do fornecedor |
| Média de letras depende dos números escolhidos | prova |
| Muitas peças B podem arriscar mais que uma C | prova, sob independência; as chances são estimativa de quem usa |
| 97,4% dos liberados em 2022 seguem na lista em 2025 | contagem da aula em arquivos do fornecedor |
| Nenhuma das 7.676 clássicas de 2025 perdeu o posto até o fim de 2026 | contagem da aula; janela de 17 meses |
| Quem usa só o que é público sofre menos com versão nova | medido no Eclipse; não encontramos o mesmo estudo em SAP |
| Apagar o que ninguém usa rende mais que refazer | exemplo com números inventados; depende da sua medição |
| Núcleo limpo reduz o custo total | promessa do fornecedor; não achamos medida independente |

**Até onde lemos.** Das 32 obras desta aula, 10 foram lidas só no resumo: os dois trabalhos sobre o Eclipse, o de promoção de interfaces, o de mudanças que quebram, o de opções de adaptação, o de desencaixes, o de perda de posição, o de ferramentas de verificação, o de soluções provisórias em 159 projetos e o de contornos. A aula não diz deles mais do que o resumo diz. A documentação da SAP foi aberta em 30 de dezembro de 2026, e muda.

## Onde o debate está vivo
::: debate A saída do C é promover ou proibir?
André Hora e colegas estudaram cinco sistemas em Java. De 2.722 interfaces internas, 195 foram promovidas a públicas, cerca de 7%, e as promovidas tinham mais clientes [@hora2016]. É a leitura otimista: se muita gente usa, o dono abre. No Android, as escondidas foram muito mais removidas do que abertas [@li2016, p. 417].

Os dois podem ter razão, porque medem donos diferentes. Um sistema de código aberto vê quem o usa. Um fornecedor de ERP vê o que a cliente conta, por canais de sugestão ou pela verificação. A SAP mantém um canal para pedir novas interfaces [@saplista]. **Pedir a promoção é parte do trabalho de quem tem uma C**, e quase nenhum comitê põe isso na lista de tarefas.
:::

::: debate Quebra se conserta com ferramenta?
Danny Dig e Ralph Johnson olharam cinco componentes e viram que mais de 80% das mudanças que quebravam aplicações eram reorganizações: mover, renomear, mudar a forma sem mudar a função [@dig2006]. Se for assim também no ERP, uma lista de sucessoras resolve a maior parte, quase no automático. A lista da SAP traz sucessora para quase todos os objetos que não serão liberados. O resto, em que a **função** mudou, é o que consome a reunião. Que parte é cada uma, no SAP, nós não sabemos.
:::

## Problemas em aberto
::: aberto Quanto custa uma nota, em dias?
A conta da Jatobá usa dias por nota que Ítalo anotou, em um caso inventado. Não encontramos medida pública do esforço de troca de versão por nível. **Como investigar:** registrar horas por extensão em três trocas de versão, com a nota de antes. **Ameaça:** quem sabe que a D é difícil gasta mais tempo olhando para ela. **O que mudaria a prática:** se C e B custarem o mesmo, o esforço de subir de C para B perde o argumento.
:::
::: aberto Ao lado custa menos, no fim?
A extensão ao lado poupa teste de versão e cria operação, integração e assinatura. **Como investigar:** comparar, por três anos, pares de extensões parecidas, uma de cada jeito, contando incidentes e fatura. **Ameaça:** as mais fáceis são movidas primeiro. **O que mudaria a prática:** saber a partir de que tamanho a mudança se paga.
:::
::: aberto A nota muda o comportamento de quem programa?
Dar letra ao trabalho pode melhorar o que é novo e piorar o registro do que é velho, como na parede da Jatobá. **Como investigar:** comparar a classificação feita à mão com a da verificação, antes e depois de publicar o quadro. **Ameaça:** a verificação também erra. **O que mudaria a prática:** publicar por processo, e não por pessoa, deixaria de ser opinião.
:::

## Sete perguntas para a segunda-feira
1. Quantas das nossas extensões rodaram no último ano?
2. Quais gravam em tabela do produto, e quem percebe primeiro se derem errado?
3. Com que versão da lista as nossas notas foram dadas?
4. Que exceção já passou da data, e quem tem medo de removê-la?
5. Que interface nós deveríamos estar pedindo ao fornecedor?
6. Quem é a única pessoa que sabe por que uma extensão existe?
7. Quem pediu para sexta, e soube depois quanto isso custou?
