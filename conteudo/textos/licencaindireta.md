# ideia
## Uma licença responde a três perguntas, e a briga costuma ser sobre a segunda
A primeira passada contou documentos. Antes da conta, separe o que a palavra "licença" junta: **quem pode usar** o programa, **o que se conta** para medir esse uso e **quanto custa** cada unidade. São o direito, a métrica e a tarifa. As três costumam morar em papéis diferentes: contrato, anexo de definições e tabela de preços.

::: definicao Uso indireto, nesta aula
Alguém ou alguma coisa se vale do que o ERP faz sem entrar na tela dele: outro sistema fica no meio. A **métrica** é a unidade que o contrato conta. O uso indireto vira problema de licença quando a métrica foi escrita para gente diante de uma tela, e o trabalho passou a chegar por outro caminho.
:::

Repare que a definição não diz se é preciso pagar. Isso depende do contrato. A lei brasileira do software diz que o uso de programa no país será objeto de contrato de licença [@lei9609, art. 9º], e deixa a métrica para as partes. Por isso "acesso indireto é cobrado?" não tem resposta geral. "O **meu** contrato cobra **este** registro?" tem.

| Métrica | O que conta | O que ela não enxerga |
|---|---|---|
| Pessoa nomeada | quem está autorizado a usar | quanto cada pessoa usa |
| Uso simultâneo | quantas conexões ao mesmo tempo | quem está por trás de cada uma |
| Documento criado | registros que nasceram de fora | leitura, tela, relatório |
| Volume de mensagens | o que passou pelo tubo | se a mensagem serviu para algo |
| Capacidade | processadores, memória | pessoas e registros |
| Tamanho da empresa | receita, funcionários | se o programa é usado |

A coluna da direita é uma leitura nossa, e é a mais útil. Toda métrica é cega para alguma coisa. **O projeto novo quase sempre cresce no ponto cego da métrica antiga.** Foi o que o site da Manacá fez com a conta por usuário.

## O mesmo coletor, quatro fornecedores e quatro respostas
Dirceu perguntou pelo coletor. Imagine a pergunta feita a quatro fornecedores. Lemos os documentos em 30 de dezembro de 2026. Eles tratam de produtos diferentes e mudam; o quadro serve para ver a variedade, e não para decidir a sua conta.

| Fonte | O que ela diz sobre um sistema no meio |
|---|---|
| SAP, direitos de uso, julho de 2026 | Na licença Digital Access, pessoas e aparelhos usam o ERP por aplicação de fora sem licença nomeada; paga-se por documento criado no ano [@sur2026, itens 4.4 e 4.4.2] |
| Microsoft, Power Platform e Dynamics 365 | Agrupar, automatizar ou pôr um intermediário não reduz as licenças. O que se exige depende das tabelas e de a pessoa ler ou alterar dados [@msdataverse] |
| Oracle, programas de tecnologia | Na métrica por usuário nomeado, aparelhos sem pessoa também contam. Se há um concentrador, conta-se na ponta da frente. Cópia automática de computador para computador é permitida sem contar quem está antes dela [@oraclebasics, p. 11 e 12] |
| TOTVS, serviços REST do Protheus | Cada chamada pode pedir uma licença só enquanto roda. Se não houver licença livre, a resposta é o erro 503 [@tdnlicenca] |

Em um fornecedor, o coletor vira documentos. Em outro, vira pessoas ou aparelhos. Em outro, disputa uma vaga com quem está trabalhando, e o sintoma não chega na fatura: chega como erro na tela do depósito. **A pergunta de Dirceu é a mesma. A arquitetura que a responde bem muda com o contrato.**

A linha da TOTVS merece mais uma olhada, porque mistura licença com engenharia. O modo por demanda precisa ser ligado na configuração. Sem ele, cada trabalhador do servidor segura uma licença desde que é iniciado. Com ele, a própria TOTVS mede de 50 a 80 milissegundos a mais por chamada e, no laboratório dela, 20% menos chamadas atendidas por segundo [@tdnlicenca, seções 3 e 8]. Economizar licença custou tempo. Quem escolhe só pela planilha de compras não vê esse preço.

## Do assento ao resultado: por que o documento virou unidade
Vender programa por pessoa funcionou enquanto trabalho e tela andavam juntos. Nick Bontis e Honsan Chung já notavam, em 2000, que os fornecedores tentavam alinhar o preço às atividades em que o comprador percebe valor, e que não existe um modelo genérico perfeito [@bontis2000]. Quando sites, robôs e sensores passaram a trabalhar sozinhos, a contagem de assentos ficou distante do valor, e do faturamento do fornecedor.

A SAP apresentou o modelo por documento em abril de 2018 e o descreveu como cobrança por resultado: contam-se nove tipos de documento, na criação, e não em leitura, alteração ou exclusão [@sapdaap2019, p. 3 a 5]. A página de treinamento da empresa repete a regra hoje e acrescenta um detalhe que muda projetos: um robô que age **junto** de uma pessoa conta como acesso direto dela; um robô que trabalha **sozinho** pede a licença por documento [@saplearning2026].

Há duas leituras honestas dessa mudança. Na primeira, o cliente deixou de adivinhar quantas pessoas tocam o sistema. Na segunda, o fornecedor passou a participar de cada venda feita pelo site. As duas cabem no mesmo contrato, e a diferença entre elas é um número: o seu volume daqui a três anos.

## Por que quem vende prefere oferecer as duas contas
Arun Sundararajan modelou um vendedor de bem digital que pode cobrar por uso ou por valor fixo, e para quem **medir também custa**. Quando esse custo existe, oferecer o valor fixo ao lado da tarifa por uso sempre melhora o lucro. No modelo, a presença da taxa fixa também aumenta o ganho dos consumidores e o ganho total [@sundararajan2004]. Dan Ma e Abraham Seidmann estudaram a disputa entre um serviço cobrado por transação e um pacote comprado, e recomendam ao primeiro reduzir o preço por transação e também o custo de adaptar e integrar [@ma2015].

São modelos, com hipóteses fortes e sem auditoria nem contrato antigo. Mesmo assim, deixam uma lição de mesa: a existência de duas tarifas não é gentileza nem armadilha. É um jeito de separar clientes. **Se o vendedor lhe mostra uma só, pergunte pela outra.** O objetivo não é achar a melhor em geral. É saber em que volume elas se cruzam, e a parte 4 faz essa conta.

## O que esta aula deixa para as vizinhas
Escolher entre arquivo, chamada e evento é de [aula:sapinterface]. O que se pode extrair, e por qual rota, é de [aula:sapextrair]. Os limites de chamadas da Salesforce, que são cota e não licença, estão em [aula:sfapis]. Prometer consumo mínimo em troca de desconto é de [aula:compromisso]. Escrever as cláusulas é de [aula:clausulas]. Quanto custa ir embora, de [aula:lockin]. Aqui a pergunta é: **o que este desenho vai fazer a métrica contar, e quem precisa saber disso antes de ele existir?**

Nada aqui é parecer jurídico. A arquitetura descreve o que o sistema faz, com números. O que isso significa no contrato é resposta de quem advoga pela empresa.

# imagine
## Onde a lavanderia acerta, e o morador que ela não mostra
**Onde acerta.** Nair não burlou nada. Ela usou a chave que tinha para um trabalho que a regra não previa. As perguntas da síndica, meia carga, enxágue automático, falta de luz, são quase iguais às do contrato de software: item ou capa, documento gerado em cadeia, reenvio.

**Onde engana.** Uma lavagem gasta água, sabão e motor. Criar mais um registro custa muito pouco a quem vende o programa. O preço por documento não repõe um gasto: ele divide um valor. Por isso é negociável de um jeito que a conta de água não é.

**O que esconde.** Na lavanderia, todos veem a pilha de lençóis. No ERP, ninguém vê. Os 40 quartos entram pelo cabo, com o nome de um usuário técnico. Falta na cena uma pessoa: quem deu a chave a Nair, dois anos antes, sem avisar a síndica. Ela aparece na parte 6.

# preveja
## "Entre os dois há uma fila, então ninguém acessa o ERP"
É a previsão mais comum de quem desenha integração. O site fala com um barramento, o barramento fala com o ERP de madrugada, e a conclusão parece natural: o cliente do site nunca tocou no sistema.

Um tribunal inglês examinou esse argumento em 2017, no caso SAP contra Diageo, que a parte 6 conta inteiro. A juíza respondeu que o momento da troca não muda se houve uso ou acesso [@diageo2017, § 81]. E tratou o programa que ficava no meio como o caminho pelo qual o acesso indireto acontecia [@diageo2017, § 79]. Aquele era **um** contrato, sob o direito inglês. Os documentos de hoje mostram que a resposta varia: a SAP escreve que uma aplicação ligada por um conector continua tratada como diretamente integrada [@sur2026, item 4.4.3], e a Oracle, na métrica citada, dispensa de contar quem está antes de uma cópia automática entre computadores [@oraclebasics, p. 12].

Então a fila pode mudar a conta ou pode não mudar nada. Quem decide é o texto. **Um componente técnico não é um argumento de licença até alguém achar a cláusula em que ele aparece.**

## "Ler não custa"
No modelo por documento da SAP, consultar não conta [@saplearning2026]. A frase circula sem a primeira metade, "no modelo por documento", e vira regra geral. No contrato da Diageo, a juíza entendeu "acesso" como obter visibilidade ou conexão com o sistema [@diageo2017, § 77]: ver já podia contar. No mundo da Microsoft, depende da tabela, do caminho e de a pessoa ler ou alterar [@msdataverse].

Os exemplos oficiais são mais instrutivos que a regra. Um fluxo automático que copia dados para uma pasta, sem que ninguém o dispare, não é tratado como desvio. Se várias pessoas enviam arquivos e o fluxo devolve a cada uma um e-mail, todas precisam de licença, porque disparam o fluxo e recebem valor dele [@mspaflow]. A fronteira não está no cabo. Está em **quem causa e quem se beneficia**.

## "A gente sabe mais ou menos quanto usa"
Anja Lambrecht e Bernd Skiera analisaram escolhas de tarifa com três conjuntos de dados de consumidores. Muita gente preferia o valor fixo mesmo pagando mais. O erro contrário, escolher a tarifa por uso e gastar mais do que no fixo, aparecia menos, e tinha uma causa principal: **subestimar o próprio uso**. Esse segundo erro também fazia mais clientes irem embora [@lambrecht2006].

São pessoas escolhendo planos, e não empresas assinando contrato de ERP. Transportar o resultado é aposta nossa. Ainda assim, ele aponta para o lado certo da desconfiança: na conta por uso, desconfie primeiro do número pequeno. Três fontes de subestimativa voltam sempre: o sistema que ninguém lembrou, o carrinho grande que a média esconde e o ano que vem.

::: exemplo Teste a sua previsão antes de medir
Escreva em um papel: quantos sistemas de fora gravam no ERP da sua empresa, e qual deles cria mais registros. Peça o mesmo palpite a alguém da operação e a alguém de compras. Depois conte. A diferença entre os três papéis já é um resultado: ela mostra onde a informação está presa.
:::

# rodar
## O número de documentos por compra é uma média, e médias mentem com amostra pequena
Escreva a conta da Manacá com letras. São $N$ compras por ano. Na compra $i$, o sistema $j$ cria $n_{ij}$ itens, e cada um pesa $w_j$. O total de documentos é $D$.

::: teorema O volume esperado
Se a compra é sorteada entre as do ano, então
$$ \mathbb{E}[D] = N \sum_j w_j\, \mathbb{E}[n_j] $$
qualquer que seja a dependência entre os sistemas.
:::

::: demonstracao
$D = \sum_i \sum_j w_j\, n_{ij}$ é uma soma finita. A esperança da soma é a soma das esperanças, com ou sem independência. Cada compra tem a mesma distribuição, então o somatório em $i$ vira o fator $N$. Os pesos são constantes e saem da esperança.
:::

O teorema diz o que procurar: **uma média por sistema**, e mais nada. Ele também avisa o que não vale. Suponha que o coletor grave um registro por **lote**, e que um item possa sair de vários lotes. Agora $n_{estoque}$ é itens vezes lotes. É tentador multiplicar as duas médias. Só que compras grandes esvaziam mais prateleiras, e as duas quantidades crescem juntas.

Com as cinco compras da aula, itens 1, 2, 2, 3 e 12, e lotes por item 1, 1, 1, 1 e 3, o coletor grava 1, 2, 2, 3 e 36 registros. A média é 8,8. O produto das médias dá $4 \times 1{,}4 = 5{,}6$. A diferença é a covariância, e aqui ela muda a decisão:

| Hipótese do coletor | Documentos por compra | Pacotes no ano | Reais |
|---|---|---|---|
| um registro por item | $4 + 4 \times 0{,}25 = 5$ | 300 | 45.000 |
| produto das médias | $4 + 5{,}6 \times 0{,}25 = 5{,}4$ | 324 | 48.600 |
| contagem certa, por lote | $4 + 8{,}8 \times 0{,}25 = 6{,}2$ | 372 | 55.800 |

As duas primeiras cabem no orçamento de 50 mil. A terceira não. Nenhuma multiplicação está errada; o erro é não ter perguntado a Dirceu como o coletor grava.

E quantas compras é preciso olhar? O programa usa uma lista inventada de 100 compras que imita um mês: muitas pequenas, duas de 30 itens. Ele sorteia amostras de tamanhos diferentes e mostra a conta anual a que 90% delas chegariam.

import random

compras = [1] * 22 + [2] * 30 + [3] * 18 + [4] * 11
compras += [6] * 8 + [9] * 5 + [14] * 4 + [30] * 2
media = sum(compras) / len(compras)
print(f"mês inteiro: média {media:.1f}, mais comum 2")


def faixa(tamanho, vezes=400):
    sorteio = random.Random(7)
    contas = sorted(
        sum(sorteio.choices(compras, k=tamanho)) / tamanho
        for _ in range(vezes)
    )
    return contas[vezes // 20], contas[-vezes // 20]


for tamanho in [5, 50, 500]:
    menor, maior = faixa(tamanho)
    a, b = menor * 11.25, maior * 11.25
    print(f"{tamanho:3} compras: de {a:.0f} a {b:.0f} mil reais")

Cinco compras não estimam nada: a conta pode sair por 18 ou por 94 mil. Com 50, ainda não se sabe se o orçamento aguenta. Com 500, a faixa inteira cabe nos 50 mil.

```svg alt="Três faixas da conta anual estimada: com 5 compras, de 18 a 94 mil; com 50, de 32 a 58 mil; com 500, de 40 a 48 mil. O orçamento de 50 mil corta as duas primeiras" legenda="Cada barra vai do menor ao maior valor a que 90% das amostras chegaram. A linha tracejada é o orçamento. Só com 500 compras a barra inteira fica de um lado dela."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">conta anual estimada, em mil reais</text><text x="58" y="81" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="125.8" y="60" width="235.6" height="32" rx="5" fill="#fb8b8b" opacity=".85"/><text x="133.8" y="82" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">18</text><text x="367.4" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">94</text><text x="58" y="133" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><rect x="169.2" y="112" width="80.6" height="32" rx="5" fill="#facc15" opacity=".85"/><text x="164.2" y="134" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">32</text><text x="255.8" y="134" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">58</text><text x="58" y="185" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">500</text><rect x="194.0" y="164" width="24.8" height="32" rx="5" fill="#34d399" opacity=".85"/><text x="189.0" y="186" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">40</text><text x="233.0" y="186" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">48</text><path d="M225.0 44V216" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 5"/><text x="225.0" y="236" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">orçamento: 50</text><text x="12" y="260" font-size="15" fill="#a9b7c6" text-anchor="start">à esquerda, quantas compras foram olhadas</text></svg>
```

A regra por trás do desenho é a do erro da média, que cai com a raiz do tamanho da amostra. Para ficar a 5% do valor verdadeiro em 95% das vezes, com esta lista, seriam cerca de 2.280 compras, umas duas semanas de site. **Se o registro existe, não faça amostra: conte o mês inteiro.** A amostra fica para o que precisa ser visto a olho, como os lotes do coletor.

::: limite O sorteio supõe um mundo parado
A conta trata as compras como sorteios independentes da mesma urna. Dezembro não sai da urna de março, e um cliente grande que entra em julho não estava nela. Medir bem o mês passado não prevê o ano. Prevê o mês passado.
:::

## Onde as duas tarifas se cruzam
Na Manacá, uma compra custa 5 documentos a 15 centavos: 75 centavos. Um cliente com senha custaria 60 reais por ano. As contas se cruzam em $60 / 0{,}75 = 80$ compras por cliente ao ano, o número que a aula usa como gatilho.

A média é de 25, então documento ganha. Agora olhe para dentro da média. Suponha que 200 clientes grandes comprem 120 vezes por ano, e os outros 2.200 dividam as 36 mil compras restantes. Se o contrato deixasse escolher **por cliente**, os grandes ficariam em 12 mil por usuário, em vez de 18 mil por documento, e os demais em 27 mil. Total: 39 mil, e não 45.

$$ \sum_c \min(60,\; 0{,}75\, f_c) \;\le\; \min\Big(\sum_c 60,\; \sum_c 0{,}75\, f_c\Big) $$

A desigualdade vale sempre: o mínimo de cada parcela nunca passa da parcela. Traduzindo: quem pode misturar nunca paga mais. É por isso que o contrato costuma proibir, e a proibição está em uma linha do anexo de métricas. Procure-a. Procure também o custo de administrar duas regras, que a fórmula ignora.

## Quantos pacotes contratar quando o ano é incerto
O contrato por documento quase nunca é uma linha reta. Há um pacote pago antes e um preço para o que passar. Lambrecht, Katja Seim e Skiera estudaram essa tarifa em clientes de internet: quanto mais o uso varia, maior a conta esperada, e isso empurra as pessoas para franquias grandes. Naquele mercado, a incerteza diminuía o ganho do consumidor e aumentava a receita de quem vende [@lambrecht2007].

Quanto comprar é o problema do jornaleiro, demonstrado em [aula:compromisso]: com pacote a $c$ e excesso a $p$, contrate até que a chance de passar caia para $c/p$. O programa aplica a regra a seis volumes possíveis, com chances inventadas e excesso cobrado a quatro preços.

demandas = [240, 270, 300, 330, 360, 420]   # pacotes no ano
chances = [10, 20, 30, 20, 15, 5]           # em %
PACOTE = 150


def esperado(comprados, excesso):
    total = 0
    for demanda, chance in zip(demandas, chances):
        falta = max(0, demanda - comprados)
        custo = comprados * PACOTE + falta * excesso
        total += custo * chance
    return total / 100


for excesso in [180, 225, 450, 900]:
    contas = {q: esperado(q, excesso) for q in demandas}
    melhor = min(contas, key=contas.get)
    print(f"excesso a {excesso}: contrate {melhor} "
          f"e espere pagar {contas[melhor]:.0f}")

O volume mais provável é 300. Se o excesso custa só 20% a mais, vale contratar **menos** que isso e pagar a diferença quando ela vier. Se custa seis vezes mais, contrate 360 e aceite sobra. O preço do excesso, que aparece em letra pequena, muda a compra tanto quanto o preço do pacote. Em muitas propostas ele nem está escrito: vem como "a negociar". Nesse caso a conta não tem solução, e o risco inteiro é seu.

Duas coisas a fórmula não vê. Uma empresa com orçamento fechado até julho sofre mais com 5 mil a pagar em maio do que com 5 mil de sobra em dezembro. E passar do contratado costuma abrir uma conversa que inclui outros assuntos do fornecedor.

## Quando a métrica é "ao mesmo tempo", a conta é de fila
Suponha agora que a Manacá usasse um ERP em que cada chamada segura uma licença enquanto roda, como no modo por demanda descrito pela TOTVS [@tdnlicenca]. O volume do ano deixa de importar. Importa o minuto mais cheio.

A lei de Little, demonstrada em [aula:little], dá a ocupação média: chegadas por segundo vezes duração. No pico, 20 chamadas por segundo, cada uma com 0,4 segundo, ocupam em média 8 licenças. Somando 80 milissegundos por chamada para pedir e devolver a licença, são $20 \times 0{,}48 = 9{,}6$.

Contratar 10 parece suficiente, e não é. Oito ou nove é a **média** do pico, e chegadas vêm aos trancos. Se as chamadas chegam ao acaso e quem não acha licença recebe erro na hora, vale a fórmula de Erlang para sistemas com perda:

$$ B(c, a) = \frac{a^c / c!}{\sum_{k=0}^{c} a^k / k!} $$

em que $a$ é a ocupação média e $c$, o número de licenças. Com $a = 9{,}6$, dez licenças recusam 19,6% das chamadas do pico; catorze recusam 4,7%; dezoito, 0,5%.

Três decisões de arquitetura mexem nesse número sem falar com o fornecedor: encurtar a chamada, tirar do pico o que pode esperar e tratar o erro 503 com nova tentativa espaçada. A terceira tem um limite. Se todos tentam de novo ao mesmo tempo, o pico cresce. E quem paga a tentativa é Dirceu, com o coletor parado na mão.

## Reenvio pesa menos do que se diz, até alguém recarregar um mês
Na aula, refazer 12 mil pedidos custava 7.200 reais. E o reenvio acidental? Se 2% das compras do site forem enviadas duas vezes sem proteção, são $60.000 \times 0{,}02 \times 4 = 4.800$ documentos, ou 720 reais por ano. É pouco. O dano grande está em outro lugar: 1.200 pedidos em dobro, com mercadoria separada e cliente irritado.

A licença entra de verdade em dois casos. O primeiro é a **recarga**: a integração falha por um mês, e alguém reenvia tudo por garantia. São 25 mil documentos de uma vez, 3.750 reais. O segundo é o **laço**: um pedido que grava e devolve erro, tentado de novo a cada cinco minutos de sexta a domingo, cria 576 cópias. Como evitar as duas coisas está em [aula:sapidoc] e em [aula:casoerpcrm]. Use a licença como mais um motivo, e não como o principal.

# linhas
## Linha 1: os pesos são a parte do contrato que mais parece técnica
O programa da aula começa por um dicionário: pedido vale 1, estoque vale 0,25, fatura vale 1. Os pesos são inventados. No documento da SAP de julho de 2026, são nove tipos, e a tabela cabe em uma mão [@sur2026, itens 4.4.2 e 17.5]:

| O que se conta por item ou registro | Peso |
|---|---|
| Venda, compra, fatura, produção, qualidade, serviço e manutenção, tempo de trabalho | 1 |
| Movimento de material e lançamento financeiro | 0,2 |

Um peso é uma decisão de preço com cara de física. Quem o propõe costuma justificar: movimentos de estoque são muitos e valem pouco cada um. É razoável. E cria um efeito que a arquitetura precisa conhecer: **o mesmo fato custa cinco vezes mais ou cinco vezes menos conforme o tipo em que você o grava.** Uma saída registrada como movimento de material pesa 0,2. Se a equipe a modela como ordem de serviço, pesa 1.

Isso não autoriza a escolher o tipo pelo preço. Um lançamento no lugar errado custa auditoria, imposto e fechamento. Autoriza a perguntar, quando dois desenhos servem igualmente ao negócio, qual deles a métrica trata melhor.

## Linhas 3 e 4: a lista que ninguém tem inteira
Duas linhas do programa representam o site e o coletor. Em uma empresa de verdade, são dez, vinte. Joana passou uma tarde com Dirceu e com o financeiro, e a lista da Manacá ficou assim. Continuam sendo números inventados.

| Quem grava ou lê | O que faz no ERP | Itens por ano | Documentos |
|---|---|---|---|
| Loja virtual | cria pedido | 240 mil | 240 mil |
| Coletor do depósito | cria saída de estoque | 240 mil | 60 mil |
| Ajuste de inventário, por planilha carregada | cria movimento | 9.600 | 2.400 |
| Arquivo do banco | cria lançamento financeiro | 60 mil | 15 mil, se o peso for 0,25 |
| Painel da diretoria | lê | 0 criados | 0 |
| Site da transportadora | lê e altera a situação | 0 criados | 0 |

Total: 317.400 documentos, ou 318 pacotes: 47.700 reais. Ainda cabe. Só que a folga de 11% virou menos de 5%, com duas linhas que ninguém tinha citado. O orçamento não mudou, o site não vendeu mais, e a decisão ficou bem mais frágil.

```svg alt="Duas colunas de pacotes. A primeira tem 240 da loja e 60 do coletor, total 300. A segunda ganha uma fatia fina de 17 no topo e chega a 318, quase encostada na linha do orçamento, em 333" legenda="A linha amarela é o que cabe em 50 mil reais. A fatia rosa são duas integrações que ninguém tinha citado. Ela parece fina; o que ela come é a folga."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">pacotes por ano</text><rect x="70" y="113.2" width="104" height="148.8" fill="#6aaeff" stroke="#0f1419" stroke-width="1"/><text x="122" y="192.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">loja</text><rect x="70" y="76.0" width="104" height="37.2" fill="#34d399" stroke="#0f1419" stroke-width="1"/><text x="122" y="99.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">coletor</text><rect x="236" y="113.2" width="104" height="148.8" fill="#6aaeff" stroke="#0f1419" stroke-width="1"/><text x="288" y="192.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">loja</text><rect x="236" y="76.0" width="104" height="37.2" fill="#34d399" stroke="#0f1419" stroke-width="1"/><text x="288" y="99.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">coletor</text><rect x="236" y="65.2" width="104" height="10.8" fill="#f472b6" stroke="#0f1419" stroke-width="1"/><text x="122" y="70.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">300</text><path d="M50 55.5H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="12" y="60.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">333</text><text x="350" y="77.2" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">318</text><text x="122" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">a primeira lista</text><text x="288" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">a lista inteira</text><text x="200" y="310" font-size="15" fill="#f472b6" text-anchor="middle">rosa: planilha de inventário e banco</text></svg>
```

Três perguntas acham o que falta nessa lista, e nenhuma é sobre licença. **Quem tem senha técnica no ERP?** A segurança sabe. **Que arquivo alguém carrega todo mês?** O financeiro sabe. **O que para se a rede cair às dez da manhã?** O depósito sabe.

A linha do banco tem uma dúvida honesta: o contrato inventado da aula não dizia o peso de lançamento financeiro. Joana não chutou. Escreveu "se", e a pergunta foi para Otávio com data.

## Linhas 5 e 9: "nasce sozinha" é uma frase sobre quem manda na sequência
A fatura não soma porque o ERP a cria a partir do pedido. No texto da SAP, a exclusão tem três condições: o processamento é **automático**, acontece **dentro do ERP** e o que resulta é documento de **outro tipo** [@sur2026, item 4.4.2]. Tire uma delas, e a conta pode mudar.

Agora veja uma decisão de arquitetura muito comum. A equipe do site quer controlar o processo inteiro. Em vez de criar o pedido e deixar o ERP seguir, um programa de fora comanda cada passo: cria o pedido, cria a remessa, cria a fatura.

```svg alt="Dois fluxos. No de cima, o sistema de fora manda criar o pedido, e remessa e fatura nascem em cadeia, tracejadas. No de baixo, ele manda criar os três, e os três ficam amarelos" legenda="Os três registros existem no ERP nos dois casos. Siga as setas amarelas: são as ordens que vieram de fora. Na regra desta aula, é a origem da ordem que decide o que entra na conta. Confirme no seu contrato."
<svg viewBox="0 0 400 394" font-family="system-ui"><rect width="400" height="394" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">O ERP segue sozinho</text><rect x="12" y="42" width="376" height="34" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="65" font-size="15" fill="#f9a8d4" text-anchor="middle" font-weight="700">sistema de fora</text><rect x="12" y="116" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="68" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">pedido</text><path d="M68 76V106" stroke="#facc15" stroke-width="2.5"/><path d="M61 104h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 76V112"/></circle><rect x="144" y="116" width="112" height="40" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">remessa</text><path d="M124 136h9" stroke="#94a3b8" stroke-width="2.5"/><path d="M132 129v14l11-7z" fill="#94a3b8"/><rect x="276" y="116" width="112" height="40" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fatura</text><path d="M256 136h9" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 129v14l11-7z" fill="#94a3b8"/><text x="200" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">1 ordem de fora: 1 tipo conta</text><text x="12" y="222" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">O sistema de fora comanda tudo</text><rect x="12" y="236" width="376" height="34" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="259" font-size="15" fill="#f9a8d4" text-anchor="middle" font-weight="700">sistema de fora</text><rect x="12" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="68" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">pedido</text><path d="M68 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M61 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 270V306"/></circle><rect x="144" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">remessa</text><path d="M200 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M193 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 270V306"/></circle><rect x="276" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="332" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fatura</text><path d="M332 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M325 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M332 270V306"/></circle><text x="200" y="378" font-size="15" fill="#a9b7c6" text-anchor="middle">3 ordens de fora: 3 tipos podem contar</text></svg>
```

Na regra da aula, a segunda versão grava 240 mil itens de fatura por fora. São 540 mil documentos com o coletor, ou 81 mil reais em vez de 45. Os registros no ERP são os mesmos. **Mudou quem deu a ordem.** Essa leitura é nossa, e é exatamente o tipo de frase para confirmar por escrito antes de escolher o desenho: "se o nosso sistema dispara a criação da fatura, ela conta?".

A escolha entre deixar o ERP encadear e orquestrar por fora tem motivos melhores que a licença. Orquestrar por fora dá visão e permite parar no meio. Encadear por dentro aproveita regras que já existem. O ponto é que a decisão tem um preço que não aparece no diagrama.

## Linha 8: sem origem gravada, a conta é de quem mede
O laço do programa percorre três informações: tipo, origem e quantidade. As duas primeiras colunas todo ERP tem. A do meio, a origem, só existe se alguém a gravou.

Quando todas as integrações entram com o mesmo usuário técnico, o registro diz "criado por INTEGRA01", e fim. Ninguém consegue mostrar que 40 mil itens vieram de um teste, ou que o painel só lê. Na hora de discutir o número, quem não tem dado próprio discute com o dado do outro lado.

O desenho que resolve é pouco vistoso: **um usuário técnico por sistema**, com nome que diga o que é; o identificador da operação de origem gravado no documento; e uma consulta mensal que some itens criados por tipo e por usuário. A mesma medida ajuda a segurança, porque cada usuário recebe só a permissão de que precisa, e ajuda quem está de plantão, porque mostra de onde veio o registro errado. Licença é o terceiro motivo.

A SAP tem uma tecnologia que marca a origem ao longo dos sistemas e relatórios para acompanhar o consumo; o nome do relatório muda conforme a edição [@saplearning2026]. Em 2019, a própria empresa avisava que as medições eram **estimativas** e que decidir quantos documentos contratar era responsabilidade só do cliente [@sapdaap2019, p. 9]. É uma frase para ler duas vezes: a ferramenta é deles, e o risco é seu.

## Quem conta também decide
A regra diz o que se conta. Outra cláusula diz **quem** conta, com que ferramenta e quantas vezes. No contrato da Diageo, a cliente rodava as ferramentas da SAP e entregava o resultado, uma vez por ano e no máximo três vezes em dois anos. Se não fizesse, abria acesso razoável ao fornecedor. Cada lado pagava os próprios custos [@diageo2017, § 22].

Repare no que foi combinado ali e no que ficou de fora. Há frequência, ferramenta e custo. Não há o que fazer quando a ferramenta não enxerga o uso em discussão. Foi o que aconteceu: os relatórios foram entregues, e a disputa sobre os dois sistemas novos exigiu outras informações [@diageo2017, § 104].

Leia a sua cláusula com quatro perguntas. A medição usa dado que nós também vemos? Quanto tempo temos para conferir e contestar? Quem mede é a mesma área que vende? E o que sai da empresa junto com o relatório? A última costuma passar. Um relatório de uso pode levar nomes de pessoas, e aí a segurança e quem cuida de dados pessoais entram na conversa antes do envio.

## Linha 12: o ano que se multiplica não é o ano que virá
O programa multiplica por 60 mil. Para a conversa com o fornecedor, três volumes dizem mais que um: hoje, o previsto pela área de vendas e o dobro. Acrescente ao lado de cada um **quem** consegue mudá-lo:

- compras por ano: vendas e marketing;
- itens por compra: a equipe do site, quando cria um kit ou um brinde;
- registros por item: quem configura o coletor;
- sistemas ligados: qualquer pessoa com um projeto aprovado.

Só a primeira linha costuma aparecer na projeção. As outras três são decisões internas, tomadas por gente que nunca viu o contrato. Um aviso em 80% do contratado ajuda, desde que chegue a quem pode agir, e não a uma caixa de mensagens. A teoria de Michael Grubb sobre contas-surpresa lembra que o aviso tem efeito sobre o preço também: quando a surpresa rende dinheiro, obrigar a avisar muda a tarifa que se oferece, e o resultado para o cliente depende de quanto ele já se enganava [@grubb2014]. Na sua empresa, não espere que o aviso venha de fora.

## As doze perguntas da regra de contagem
Esta folha vai anexa ao contrato, respondida pelo fornecedor. É uma lista da aula; o jurídico corta e acrescenta.

1. O que é um documento: a capa, o item ou o evento?
2. Quais tipos contam, e com que peso?
3. O que o sistema gera a partir de outro documento conta? E quando a ordem vem de fora?
4. Ler, alterar, cancelar e apagar contam?
5. Ambientes de teste, treinamento e cópia de segurança contam?
6. Reenvio, carga inicial e migração contam?
7. Um item dividido em lotes, parcelas ou entregas conta uma vez ou várias?
8. Robô que age com uma pessoa ao lado e robô que age sozinho são tratados igual?
9. Quem mede, com que relatório, e quem mais pode rodá-lo?
10. O que acontece ao passar: preço, prazo, e o que **não** acontece, como cobrança retroativa?
11. O ano da contagem começa quando? Sobra passa para o ano seguinte?
12. Se a regra pública do fornecedor mudar, vale a da assinatura ou a nova?

A última parece detalhe. O documento público da SAP é numerado, e a versão que lemos é a sétima de 2026 [@sur2026]. Um contrato que aponta para "a regra vigente" muda sem que ninguém assine de novo.

# quebre
## SAP contra Diageo: o que foi pedido, o que foi decidido e o que o jornal contou
A Diageo, fabricante de bebidas, usava o ERP da SAP com licença por pessoa nomeada. Por volta de 2012, pôs no ar dois sistemas novos sobre a plataforma da Salesforce. Em um, seus vendedores registravam visitas. No outro, bares e distribuidores faziam pedidos sozinhos, em vez de telefonar para a central. Os dois conversavam com o ERP por um programa de integração da própria SAP, pelo qual a Diageo já pagava conforme o volume de mensagens [@diageo2017, § 5 a 9 e 50 a 55].

A SAP pediu £54,5 milhões em licenças e manutenção adicionais. Era fato comum às partes que, até novembro de 2015, a Diageo já havia pago entre £50 e £61 milhões [@diageo2017, § 8 e 37]. A audiência tratou **só de responsabilidade, e não de valor** [@diageo2017, § 10].

| Ponto | O que as partes alegaram | O que a juíza decidiu |
|---|---|---|
| Quem pode usar | Diageo: a licença do integrador era a porta de entrada. SAP: só pessoa nomeada | só pessoa nomeada; o integrador é um adicional (§ 45 e 49) |
| Clientes que pedem pelo portal | Diageo: era igual a telefonar | não era. Ao telefone, quem usava o sistema era a atendente, que tinha licença (§ 80) |
| Vendedores em visita | SAP: usam o ERP | só quando entram para registrar barril devolvido; não quando leem material preparado por colegas (§ 98) |
| Categoria | SAP: usuário profissional | nenhuma categoria servia aos clientes; valor a apurar pela tabela da SAP (§ 89 a 91) |
| Esconder o uso | houve disputa sobre a informação prestada | a Diageo não escondeu a integração, e a SAP não provou essa quebra (§ 103 a 107) |

Os parágrafos são da decisão [@diageo2017]. A SAP ganhou o ponto principal: aqueles clientes e vendedores usavam o sistema sem autorização. Não ganhou tudo. E não há, nessa decisão, ordem de pagar £54,5 milhões: o valor ficou para depois. Uma reportagem de 2018 escreveu que a empresa tinha sido condenada a pagar 54,5 milhões, e em dólares [@register2018]. O texto da juíza não diz isso. **Leia a decisão antes de citar o caso em uma reunião.** Não encontramos, nesta busca, decisão pública sobre o valor final.

```svg alt="Quadro com quatro interações. Bar que pede pelo portal e vendedor que registra barril: sim, usaram o ERP. Vendedor que lê relatório e bar que telefona: não. Embaixo, o aviso de que o valor não foi decidido" legenda="A mesma pessoa aparece dos dois lados: o vendedor conta quando grava e não conta quando lê material preparado por outra. A coluna da direita resume a decisão inglesa de 2017 sobre aquele contrato, parágrafos 79, 80 e 98."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">a interação</text><text x="388" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">usou o ERP?</text><rect x="12" y="42" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="68" font-size="15" fill="#e6edf3" text-anchor="start">bar pede pelo portal</text><rect x="290" y="42" width="98" height="42" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="339" y="68" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sim</text><rect x="12" y="94" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="120" font-size="15" fill="#e6edf3" text-anchor="start">vendedor registra barril</text><rect x="290" y="94" width="98" height="42" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="339" y="120" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sim</text><rect x="12" y="146" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="172" font-size="15" fill="#e6edf3" text-anchor="start">vendedor lê relatório</text><rect x="290" y="146" width="98" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="339" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">não</text><rect x="12" y="198" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="224" font-size="15" fill="#e6edf3" text-anchor="start">bar telefona à central</text><rect x="290" y="198" width="98" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="339" y="224" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">não</text><text x="200" y="274" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">valor a pagar: não decidido ali</text></svg>
```

Três lições sobrevivem à fronteira inglesa, com o aviso de que outro contrato e outro direito podem levar a outro resultado:

- **O contrato era de 2004, e a pergunta, de 2012.** A própria juíza notou que portais em nuvem não eram comuns quando as categorias foram escritas [@diageo2017, § 84]. Palavras velhas julgaram um desenho novo.
- **O desenho decidiu partes do caso.** Vendedores que recebiam relatórios prontos ficaram de fora; quando gravavam, entravam. A fronteira seguiu cada interação, uma por uma.
- **"Fez sentido comercial" não salvou o argumento.** A Diageo dizia que licenciar todo mundo seria absurdo. A resposta foi que, com palavras claras, não há espaço para isso [@diageo2017, § 48].

No Brasil, o ponto de partida também é o texto, com regras próprias de leitura. O Código Civil manda dar ao negócio o sentido confirmado pelo comportamento posterior das partes, e o mais benéfico a quem não redigiu a cláusula, se for possível identificar quem redigiu. Em contrato de adesão, cláusula ambígua se lê a favor de quem aderiu [@cc2002, art. 113, § 1º, e art. 423]. Entre empresas, a lei também presume contratos paritários até prova concreta em contrário [@cc2002, art. 421-A]. Como isso se aplica ao seu caso é pergunta para uma advogada. Não achamos, nesta busca, decisão brasileira sobre acesso indireto a ERP.

## Seiscentos milhões que ninguém julgou
Em fevereiro de 2017, a SAP pediu arbitragem contra uma empresa do grupo AB InBev, por uso direto e indireto sem licença adequada. O pedido passava de 600 milhões de dólares, e as partes fizeram acordo em 30 de junho do mesmo ano, sem detalhes públicos [@register2018].

O que esse caso prova sobre a cláusula? Nada. Arbitragem não publica fundamento, e acordo não diz quem tinha razão. Ele prova outra coisa: o tamanho de um **pedido** já é um fato para a diretoria, mesmo que o valor pago seja zero ou metade. Quando alguém usar esses dois números como se fossem "o preço do acesso indireto", separe: um é pedido sem julgamento, o outro é pedido com responsabilidade reconhecida e valor em aberto.

## A regra nova respondeu a uma pergunta e abriu outras
Depois dos dois casos, veio o modelo por documento. Grupos de usuários da SAP elogiaram a separação entre quem vende licença e quem audita, e cobraram garantia de que ninguém pagaria mais pelo mesmo uso. Lembraram que muitos clientes tinham ligado sistemas de boa-fé, às vezes com ajuda de funcionários da própria SAP [@register2018].

Dois anos mais tarde, uma pesquisa publicada na revista alemã E3 encontrou 12% dos participantes com contrato por documento, e cerca de metade sem nenhuma regra combinada sobre uso indireto. A dúvida mais citada era de transparência: não sabiam o que se contava nem como [@e32020]. Leia com três ressalvas. Os autores são fundadores de empresas que vendem serviço de licenciamento. O artigo não diz quantas pessoas responderam. E é de 2020.

Um escritório de advocacia alemão foi mais longe e escreveu que cobrar por uso indireto, em boa parte dos casos, contraria a lei de direito autoral e as regras de cláusula padrão daquele país. A mesma nota conta que a associação VOICE levou uma queixa à autoridade de concorrência em 2018 [@noerr2019]. É a opinião de um escritório, em 2019, e não uma decisão. Não encontramos o desfecho da queixa nesta busca.

O que fazer com um debate que não terminou? Tratar a regra como **negociável e datada**. Quem assina hoje pode pedir que o texto da assinatura valha até o fim do prazo.

## Cinco economias que saem caras
Toda métrica convida a trabalhar para ela. O assunto geral mora em [aula:goodhart]. Aqui, o que aparece em integração de ERP:

| Ideia | O que parece ganhar | O que acontece |
|---|---|---|
| Um usuário técnico para todos | "uma licença só" | para SAP, Microsoft e Oracle, o meio do caminho não apaga quem está atrás dele, com as exceções de cada texto; e a origem some |
| Juntar as compras do dia | 240 mil itens viram 15 mil | alguém precisa guardar, fora do ERP, o que cada restaurante comprou |
| Um item genérico "diversos" | cada pedido conta 1 | estoque, custo e nota perdem o produto |
| Não registrar movimentos pequenos | menos documentos | o estoque deixa de bater, e o inventário cobra |
| Redigitar à mão | nada criado "de fora" | erro de digitação e gente boa fazendo trabalho de máquina |

A segunda ideia foi avaliada e recusada na aula, com conta. As outras quatro costumam ser adotadas sem conta nenhuma, em uma conversa de corredor. O critério que propomos: **uma mudança de desenho feita por causa da licença é aceitável quando a pessoa que usa o dado diria sim sem saber da licença.** Alterar o pedido em vez de cancelar e refazer passa nesse teste. Item "diversos", não.

## Quem paga quando a ambiguidade fica
Uma cláusula vaga não prejudica todo mundo por igual. Em 2020, os autores da pesquisa da E3 observaram que as respostas sobre uso indireto vinham quase sempre em conversa individual com o vendedor, e que esses acordos paralelos distorcem o mercado e deixam o cliente pequeno em desvantagem [@e32020]. A opinião vem de quem vende consultoria. O mecanismo é plausível mesmo assim: quem tem advogada própria e volume grande recebe uma carta de esclarecimento, e quem não tem recebe "fique tranquilo".

Há mais três que raramente estão na sala:

- **O fornecedor do sistema de fora.** A fabricante do coletor perde a venda se cada leitura custar um documento, e pode nunca saber o motivo.
- **Quem opera.** Se a empresa decide economizar registros, é no depósito que alguém volta a anotar no papel.
- **A próxima equipe.** Ela herda usuários compartilhados e itens "diversos" sem a conversa que os explicava.

A saída barata é a mesma para os quatro: escrever. Uma resposta por e-mail do vendedor ajuda a lembrar o que foi dito. O que vale como contrato, e quem pode falar pelo fornecedor, é pergunta para o jurídico.

## Pagar por medo também é prejuízo
Até aqui, o erro foi pagar de menos. O Tribunal de Contas da União olhou o outro lado em 2018, em uma auditoria sobre grandes fabricantes de software. Relatou licenças de ERP compradas em conjunto por um grupo estatal de energia que ficaram sem uso, porque os projetos de implantação foram suspensos [@tcu2018, § 161]. E registrou, na mesma auditoria, que a negociação centralizada, segundo o próprio grupo, tinha derrubado o valor das licenças de 180 para 35 milhões de reais [@tcu2018, § 357]. O preço caiu, e parte do que se comprou barato não foi usada. As duas coisas são verdadeiras.

Nos Estados Unidos, o órgão de auditoria do Congresso examinou seis agências federais e concluiu que nenhuma tinha orientação completa para identificar e tratar o impacto de licenças restritivas na nuvem [@gao2024]. Uma dissertação da Escola de Pós-Graduação Naval americana entrevistou gente de seis organizações militares e civis e chegou perto da mesma ideia por outro caminho: ferramentas de descoberta ajudam a ver o que existe, e sozinhas não resolvem a gestão de licenças [@hughes2022]. São amostras pequenas e do setor público. Elas sugerem que o problema raramente é falta de programa que conte. É falta de alguém cujo trabalho seja perguntar.

## O coletor já gravava antes de o contrato existir
Joana estava fechando a lista quando pediu a Renan, do desenvolvimento, a data em que o coletor entrou no ar. A resposta veio por mensagem, às 18h40: "abril de 2024. são 14 aparelhos. todos com o usuário DEPOSITO01. posso te ligar?"

O contrato em vigor ainda é o antigo, por pessoa nomeada. Há uma licença para DEPOSITO01. Há catorze pessoas usando.

Renan liga. Naquele abril, o inventário tinha dado errado por duas semanas seguidas. O gerente da época pediu o coletor funcionando em nove dias. Renan perguntou sobre usuário, ouviu "usa um só, depois a gente vê", e depois ninguém viu. Ele foi elogiado na reunião geral. "Se isso virar problema, o nome que está lá é o meu."

Célia, de compras, está a dez dias de assinar o contrato novo. Quando Joana conta, ela fica um tempo calada. "Me faz um favor? Não me manda isso por e-mail." Não é má-fé. Ela negocia há quatro meses, conseguiu um preço bom e sabe que um fornecedor com essa informação na mesa muda de tom. Otávio, que ouve pouco e pergunta bem, já pediu "o histórico de volumes do depósito".

Joana tem três respostas na cabeça, e todas têm defesa.

**Assinar primeiro, falar depois.** O contrato novo resolve o futuro, e talvez ninguém pergunte do passado. Protege o preço. Deixa quatro pessoas guardando um segredo que está gravado, com data e hora, em um sistema que o fornecedor pode medir. E deixa Renan sozinho com ele.

**Contar a Otávio hoje.** É limpo e rápido. Também é decidir, sem mandato, uma questão que pertence à empresa. Joana não sabe o que o contrato antigo diz sobre informar uso. Pode ser obrigação. Pode haver forma certa de fazer.

**Levar ao jurídico e à diretoria nesta semana, com o tamanho da exposição escrito.** Custa a Célia a ideia de assinar no dia 10. Custa a Renan uma reunião desconfortável. E tira da mão de quem conta documentos uma decisão que não é técnica.

Joana escolhe a terceira e faz duas coisas antes da reunião. Calcula: treze licenças a mais, 1.200 reais por ano cada uma, dois anos, 31.200 reais. É um número inventado que cabe em uma frase, e o medo era muito maior que ele. E liga para Renan: "Vou levar o assunto como 'a empresa ligou o coletor em nove dias, sem regra de usuário'. É o que aconteceu. Quero você na sala para explicar o que mudar. Se alguém perguntar quem decidiu, a ordem do gerente está no chamado?" Está.

À noite, Célia escreve de novo: "e se a gente trocasse os usuários agora e limpasse o histórico?" Aqui não há três respostas. Separar os usuários daqui para a frente é bom. **Apagar ou mexer em registro depois de descobrir um problema transforma uma dúvida de contrato em outra coisa, muito pior.** Joana diz isso com essas palavras, por telefone, e sugere que Célia pergunte à advogada antes de mudar qualquer registro.

O silêncio de quase todos nessa história tem estudo. Frances Milliken, Elizabeth Morrison e Patricia Hewlin entrevistaram 40 pessoas empregadas. A maioria já tinha deixado de levar uma preocupação à chefia. O motivo mais citado foi o medo de ser vista de forma negativa e, com isso, estragar relações que valiam [@milliken2003]. É uma amostra pequena e baseada em lembrança. Ela descreve Renan com precisão desconfortável: ele não calou por dinheiro.

Há também o caso inglês. Lá, o contrato obrigava a cliente a informar uso acima do combinado [@diageo2017, § 19]. E a juíza aceitou que a Diageo não tinha escondido a integração [@diageo2017, § 103]. Isso não a livrou de dever licenças, e ajudou em outro ponto: a SAP não conseguiu provar que a cliente tinha quebrado o dever de dar informações para conferência [@diageo2017, § 107]. Transparência não é absolvição. É uma acusação a menos.

::: exercicio Escreva o parágrafo que Joana leva
Em até seis linhas, para a diretoria e o jurídico: o que aconteceu, o que se sabe, o que não se sabe, o tamanho e a decisão pedida. Não cite nomes no papel. Depois escreva, em duas frases, o que você diria a Renan antes da reunião.
:::
::: solucao
"Desde abril de 2024, 14 coletores do depósito gravam no ERP com um único usuário técnico, criado durante a recuperação do inventário. O contrato em vigor é por pessoa nomeada. A diferença, se cada aparelho exigir uma licença, seria de 31.200 reais em dois anos. Não sabemos se o contrato conta aparelho ou pessoa, nem se há dever de informar. Pedimos ao jurídico essa leitura até quinta, e à diretoria que a assinatura do contrato novo espere por ela. Nenhum registro será alterado."

A Renan: "Você vai estar na sala, e o assunto é o prazo de nove dias, não você. Se houver algo que eu não sei e que piora isso, me conte agora, que eu levo junto."

**Correção, de 0 a 5.** Separa fato, conta e dúvida (2). Pede uma decisão com data (1). Diz que nada será apagado (1). Não expõe a pessoa no papel e fala com ela antes (1). Perde dois pontos quem afirma que a empresa "deve" ou "não deve": isso ninguém na sala sabe ainda.
:::

O que Joana perde: Célia passa duas semanas falando com ela o estritamente necessário, e o desconto de fim de trimestre não volta. É um preço de verdade. Ela o paga em relação, e não em dinheiro, e vai precisar de um café e de tempo.

**Um degrau acima.** Uma principal lê a cena e vê uma lacuna de processo: nenhum projeto da Manacá pergunta "o que isso cria no ERP e em nome de quem?" antes de entrar no ar. Uma diretora vê mais longe, porque o começo da história é dela. Ela elogiou nove dias em uma reunião geral e não perguntou como. Todo mundo ali aprendeu o que rende elogio. Se quer ouvir o próximo problema em nove dias, e não em dois anos, o elogio que falta é o de Joana, na mesma reunião, com o assunto dito em voz alta.

# agora
## A folha de contagem, preenchida
Uma página por contrato, com dono e data. Esta é a da Manacá. Tudo é inventado.

| Pergunta | Resposta |
|---|---|
| Que métrica vale hoje? | pessoa nomeada, até a assinatura; documento criado, depois |
| Onde está escrito? | anexo B, item 3; lido em 12 de março por Joana e pelo jurídico |
| Quem grava de fora? | loja, coletor, planilha de inventário, arquivo do banco |
| Documentos por compra, e de onde veio o número? | 5; mês de fevereiro inteiro, 5.120 compras |
| Volume: hoje, previsto, dobro | 317 mil, 365 mil, 635 mil |
| Folga até o orçamento | 15 pacotes, menos de 5% |
| O que multiplica sem avisar? | lote no coletor; fatura comandada de fora; recarga |
| Quem recebe o aviso de 80%? | Joana, Célia e a dona do site |
| Dúvidas abertas | peso do lançamento financeiro; ambiente de teste |
| O que se sabe do passado? | com o jurídico, em papel separado |

A última linha tem um motivo. Uma folha de trabalho circula. A avaliação de uma possível dívida não deve circular junto.

## A decisão registrada, com o que a derruba
A folha diz quanto. Falta dizer **por que assim**, para quem chegar em dois anos. A Manacá escreveu isto no registro da decisão, no formato de [aula:adr]:

**Decisão.** O site cria o pedido e para ali. Remessa e fatura são criadas pelo ERP, a partir do pedido. Alteração de pedido usa alteração, e nunca cancelamento seguido de criação.

**Motivos, em ordem.** Um: as regras de crédito e de imposto já estão no ERP, e repetir fora criaria duas versões. Dois: o histórico do pedido fica inteiro. Três: na regra de contagem assinada, a fatura comandada de fora custaria mais 36 mil reais por ano.

**O que perdemos.** O site não consegue segurar a fatura quando o cliente pede para esperar. Vendas pediu isso e ouviu não. Está anotado, com o nome da área.

**Cai se:** o contrato mudar de métrica; vendas provar que segurar a fatura vale mais que 36 mil; ou o ERP oferecer um jeito padrão de pausar.

A ordem dos motivos importa. Se a licença fosse o primeiro, a decisão morreria com o contrato. Como é o terceiro, a próxima arquiteta consegue tirar a linha e ver se o resto fica de pé.

## Quatro semanas, uma pessoa, meio período
1. **Semana 1. Junte os papéis.** Contrato, aditivos, anexo de métricas e a regra pública na versão citada. Se não achar, peça a compras, e não ao fornecedor.
2. **Semana 1. Peça à segurança a lista de usuários técnicos** do ERP, com data de criação e último uso.
3. **Semana 2. Siga cinco operações do início ao fim**, sentada ao lado de quem faz: uma venda, uma compra, uma devolução, um inventário, um pagamento. Anote cada registro e quem o criou.
4. **Semana 3. Conte um mês inteiro** por tipo e por usuário técnico. Compare com o que você anotou. O que não bater é a melhor parte.
5. **Semana 4. Escreva a folha e três volumes**, e leve a compras e ao jurídico antes de qualquer conversa com o fornecedor.

Se na semana 2 aparecer um uso que o contrato atual talvez não cubra, pare o roteiro. Leve ao jurídico, sem mudar registro algum, e só depois continue.

## Quando não vale fazer nada disto
Se o ERP é alugado com preço por empresa, e nenhum anexo fala de documento, usuário técnico ou conexão, uma leitura de meia hora e uma pergunta por escrito resolvem. Se o contrato é por capacidade, quem precisa medir é a infraestrutura. E se a empresa tem três integrações e 500 pedidos por mês, a conta provavelmente cabe no menor pacote: gaste o tempo na proteção contra repetição, que protege o cliente.

## Uma conversa com Otávio, sem jogo
Compras conduz. A arquitetura está ali para que as perguntas técnicas tenham resposta técnica. Um bom começo, em um minuto:

"Medimos fevereiro inteiro. São 5 documentos por compra, com esta composição. Trouxemos doze perguntas sobre a regra de contagem e queremos as respostas como anexo. Trouxemos também três volumes, e o preço que nos interessa é o do excesso, porque é ele que decide quanto contratamos. Que relatório vocês usam para medir? Queremos rodar o mesmo."

O que essa fala não faz: não esconde um uso passado, não o anuncia sem mandato e não finge que a medição é uma cortesia. Se Otávio perguntar pelo histórico, a resposta honesta é "essa parte está com o jurídico, e ele fala com vocês até sexta". É verdade, e tem data.

Otávio também tem uma meta, um chefe e um trimestre. Um fornecedor que responde às doze perguntas por escrito está abrindo mão de ambiguidade que o favorecia. Reconheça isso em voz alta. É um bom negócio para os dois, e o tipo de gesto que se lembra na renovação.

## Exercícios
::: exercicio 1. Conta ou não conta?
Use a regra da aula: conta o item criado de fora; não conta leitura, alteração, exclusão nem o que o ERP cria sozinho a partir de outro tipo. Diga se conta, se não conta ou o que falta perguntar: (a) o site mostra o saldo de estoque; (b) o site muda a quantidade de um item já pedido; (c) o cliente acrescenta um produto ao pedido; (d) um robô abre a tela do ERP, com a senha de Lúcia, enquanto ela almoça, e digita 40 pedidos; (e) o ambiente de teste recebe uma cópia dos pedidos de março.
:::
::: solucao
(a) Não conta: é leitura. (b) Não conta: é alteração. (c) Conta: nasceu um item. (d) Falta perguntar. O registro parece feito por Lúcia, e ela não estava lá; a página da SAP, por exemplo, distingue robô com e sem pessoa ao lado [@saplearning2026]. E há um problema anterior à licença: a senha dela está em um programa. (e) Falta perguntar: é a pergunta 5 da folha.

**Correção:** um ponto por item. Em (d), só vale o ponto quem notar também a senha.
:::

::: exercicio 2. A covariância escondida
Quatro compras têm 1, 1, 2 e 8 itens. O coletor grava, por item, 1, 1, 1 e 4 registros. O peso do estoque é 0,25. Calcule os documentos por compra de três jeitos: supondo um registro por item, multiplicando médias e contando certo. Quanto a segunda conta esconde, em 60 mil compras?
:::
::: solucao
A média de itens é 3. A de registros por item é 1,75. Um por item: $3 + 3 \times 0{,}25 = 3{,}75$. Produto das médias: $3 + 5{,}25 \times 0{,}25 = 4{,}3125$. Certo: registros 1, 1, 2 e 32, média 9, e $3 + 9 \times 0{,}25 = 5{,}25$. A segunda conta esconde $0{,}9375 \times 60.000 = 56.250$ documentos, 57 pacotes, 8.550 reais. **Correção:** as três contas (3), a diferença no ano (1), dizer que o motivo é compra grande sair de mais prateleiras (1).
:::

::: exercicio 3. Misturar tarifas
Na Manacá, 300 clientes compram 100 vezes por ano e 2.100 clientes dividem as 30 mil compras restantes. Quanto a empresa pagaria só por documento, só por usuário e misturando? O que faria você recusar a mistura mesmo sendo mais barata?
:::
::: solucao
Só documento: $60.000 \times 0{,}75 = 45.000$. Só usuário: $2.400 \times 60 = 144.000$. Misturando: $300 \times 60 = 18.000$ mais $30.000 \times 0{,}75 = 22.500$, total de 40.500. Economia de 4.500 por ano. Recusar é defensável: alguém precisa manter a lista de quem é grande, provar a cada medição que esses clientes não entraram na conta de documentos e rever a lista todo ano. Um dia de trabalho por mês custa mais que isso em muitas empresas. **Correção:** três contas (3), custo de administrar (1), pergunta sobre o contrato permitir (1).
:::

::: exercicio 4. O preço do excesso
O pacote custa 150. O volume do ano pode ser 280, 320 ou 400 pacotes, com chances de 30%, 50% e 20%. Quantos contratar se o excesso custar 200? E se custar 1.000? Mostre pela regra e confira pela conta.
:::
::: solucao
Pela regra, contrate a menor quantidade cuja chance de ser ultrapassada não passe de $c/p$. Com 200, $c/p = 0{,}75$: a chance de passar de 280 é 0,70, então 280 já serve. Conta: $42.000 + 0{,}5 \times 40 \times 200 + 0{,}2 \times 120 \times 200 = 50.800$. Com 320, dá $48.000 + 0{,}2 \times 80 \times 200 = 51.200$. Com 1.000, $c/p = 0{,}15$: a chance de passar de 320 é 0,20, maior que isso; contrate 400, por 60.000. Com 320 seriam $48.000 + 16.000 = 64.000$. **Correção:** regra (2), conferência (2), dizer o que a conta ignora, como orçamento fechado (1).
:::

::: exercicio 5. O pedido e a decisão
Uma apresentação interna diz: "Em 2017 um tribunal condenou uma empresa a pagar 54,5 milhões por ligar um CRM ao ERP. Portanto, precisamos comprar licença por documento." Aponte os erros de fato e o erro de raciocínio. Reescreva em três frases.
:::
::: solucao
De fato: 54,5 milhões de libras foi o valor **pedido**; a audiência decidiu responsabilidade, e não valor [@diageo2017, § 8, 10 e 91]. O CRM não era proibido: o que faltava era autorização para quem usava o ERP por meio dele. De raciocínio: o contrato era outro, e o direito também; e dali não se deduz qual licença comprar.

Versão possível: "Em 2017, a Justiça inglesa entendeu que clientes que faziam pedidos por um portal usavam o ERP e precisavam de licença naquele contrato. O valor não foi decidido ali. Antes de comprar qualquer coisa, precisamos saber o que o nosso contrato conta." **Correção:** dois fatos (2), raciocínio (1), texto novo sem alarme e sem alívio (2).
:::

::: exercicio 6. O pico das nove
Um coletor faz chamadas de 0,5 segundo. No pico, chegam 12 por segundo. O contrato dá 8 licenças simultâneas, e quem não acha licença recebe erro na hora. Qual é a ocupação média? Oito licenças servem? Proponha duas mudanças que não passem por comprar licença e diga quem paga cada uma.
:::
::: solucao
A ocupação média é $12 \times 0{,}5 = 6$. Com $a = 6$ e $c = 8$, a fórmula dá perto de 12% de recusas no pico, uma em cada oito leituras. Para um depósito, é muito. Mudanças possíveis: enviar as leituras em grupos de dez, com uma chamada maior e mais rara, o que paga quem programa o coletor e quem espera a confirmação; ou guardar a leitura no aparelho e enviar em segundo plano, o que paga quem consulta o saldo, que fica atrasado por alguns segundos. **Correção:** média (1), reconhecer que média não é pico instantâneo (1), a fórmula ou um argumento equivalente (1), duas mudanças com quem paga (2).
:::

## Uma questão de qualificação: a rede de clínicas
::: exercicio 7. Rede Aroeira de Fisioterapia
Rede fictícia, 31 clínicas. O ERP é licenciado por pessoa nomeada: 120 licenças, 96 em uso. A diretoria quer um aplicativo em que 18 mil pacientes marcam sessões. Os dados do caso discordam, de propósito.

- Cada sessão marcada cria uma ordem de serviço com 1 item. Na alta, o fisioterapeuta registra em média 6 procedimentos.
- O fornecedor propõe documento: 1 por item, 120 reais por mil, excesso a 480 por mil. Mínimo de 400 pacotes por ano, contrato de cinco anos.
- A área de tecnologia estima 150 mil sessões por ano. O financeiro, pelo faturamento, chega a 210 mil.
- Hoje, recepcionistas digitam as marcações. São 14 pessoas, e a diretora de pessoas soube do aplicativo pelo corredor.
- Um desenvolvedor sugere que o aplicativo entre no ERP com a licença de uma recepcionista. "Já está paga."
- Uma coordenadora clínica avisa: 1 em cada 5 marcações muda de horário, e o sistema atual cancela e cria outra.
- O registro mostra um usuário técnico, MIGRA, criando 30 mil itens por ano. Ninguém sabe o que é.

Escreva uma página: a recomendação, a conta, as duas primeiras ações e o que faria você mudar de ideia.
:::
::: solucao
**A conta.** Se só a marcação vier de fora, são de 150 a 210 mil itens. O cancela e cria acrescenta 20%: de 180 a 252 mil. Se os procedimentos também passarem a ser lançados pelo aplicativo, são mais 900 mil a 1,26 milhão, e o caso muda de tamanho. Quem lança a alta é a pergunta mais cara da folha. MIGRA pode acrescentar 30 mil.

O mínimo é de 400 mil documentos, 48 mil reais por ano. Só com marcações, a rede pagaria por um volume que não usa durante cinco anos.

**Caminho A: documento, com mínimo menor.** Defensável se o fornecedor aceitar cerca de 250 pacotes, revisão anual e o preço do excesso perto do preço do pacote. Pede que a troca de horário vire alteração, o que também melhora o histórico do paciente.

**Caminho B: manter pessoas nomeadas e uma fila de marcações conferida pela recepção.** Defensável por um ano. As marcações ficam fora do ERP até alguém confirmar. É preciso perguntar ao jurídico se essa confirmação é suficiente no contrato atual, e não supor que sim. Preserva o trabalho das 14 pessoas por ora e pode ficar lento.

**Resposta fraca:** usar a licença da recepcionista. O caso inglês distinguiu a atendente que digita do cliente que pede sozinho [@diageo2017, § 80]; e a senha dela apareceria em milhares de atos que ela não praticou.

**Duas primeiras ações:** descobrir o que é MIGRA, sem desligá-lo; e chamar a diretora de pessoas antes da próxima reunião, porque 14 rotinas mudam em qualquer caminho.

**Critérios, de 0 a 10.** Separa marcação de procedimento (2). Inclui o cancela e cria (1). Trata a divergência entre 150 e 210 como faixa, e não escolhe em silêncio (1). Nota o mínimo de cinco anos (1). Recusa a senha emprestada com dois motivos (2). Investiga MIGRA (1). Trata das pessoas da recepção com respeito e cedo (1). Diz o que faria mudar de ideia (1). Conclusão jurídica afirmada como certa perde dois.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Quanto erram as empresas ao estimar, antes de medir, os registros que sistemas de fora criam no ERP, e de onde vem o erro?

**Método.** Quinze empresas de porte médio com pelo menos cinco integrações. Primeiro, três palpites separados: arquitetura, compras e operação. Depois, contagem de um mês por tipo e por usuário técnico.

**Dado.** Razão entre palpite e contagem, por pessoa e por sistema; número de sistemas esquecidos; se a origem estava gravada.

**Análise.** Distribuição da razão e decomposição do erro em três partes: sistema esquecido, itens por operação e volume.

**Ameaças.** Quem aceita participar já se preocupa com o tema. Um mês não é o ano. E a pesquisa pode achar um uso não coberto: combine antes, por escrito, que o achado é da empresa, vai ao jurídico dela e não sai no artigo de modo reconhecível.

# lembrar
## O que está firme, o que é regra de hoje e o que é escolha nossa
**Demonstrado.** O volume esperado depende só das médias por sistema, sem exigir independência. Multiplicar duas médias que crescem juntas dá um número menor que o certo. Quem pode escolher a tarifa cliente a cliente nunca paga mais que na melhor tarifa única, antes de contar o custo de administrar.

**Lido na fonte, em 30 de dezembro de 2026.** As regras de SAP, Microsoft, Oracle e TOTVS citadas aqui. Elas têm versão e data. Leia de novo antes de usar.

**Decidido.** Em um contrato, na Inglaterra, em 2017: clientes de um portal usavam o ERP e precisavam de autorização; o valor não foi fixado naquela decisão [@diageo2017].

**Observado, com limites.** Consumidores que escolhem a tarifa por uso e perdem com ela costumam ter subestimado o próprio uso [@lambrecht2006]. Pessoas calam preocupações por medo de como serão vistas [@milliken2003].

**Escolha desta aula.** O teste "quem usa o dado diria sim sem saber da licença?". A folha das doze perguntas. Medir antes de negociar. Parecem sensatos, e não encontramos nesta busca um estudo que os compare com outra prática.

**Até onde lemos.** Das 23 obras desta aula, 6 foram lidas só no resumo. A decisão inglesa, as páginas da SAP, da TOTVS e da Microsoft foram lidas nas partes citadas ou inteiras, como diz a nota de cada uma.

## O que está em disputa
::: debate Cobrar por documento é mais justo que por pessoa?
**Sim.** Paga mais quem faz mais negócio com o sistema, ninguém precisa contar gente, e robôs deixam de ser um caso estranho. É o argumento da própria SAP [@sapdaap2019, p. 4].

**Não.** O comprador já pagou pelo programa. Pagar de novo por cada registro criado com esforço próprio seria um pedágio sobre a integração, e encarece o produto concorrente ligado ao lado. É o centro da crítica reunida pelo escritório alemão [@noerr2019].

**O que separa os dois.** Se o preço por documento substitui o anterior, é troca de régua. Se se soma a ele, é aumento. Pergunte, no seu caso, quanto a empresa pagaria pelas duas regras **com o uso de hoje**. Foi essa garantia que os grupos de usuários pediram em 2018 [@register2018].
:::

::: debate A arquitetura deve conhecer o contrato?
**Sim.** Ela decide quantos registros nascem, e por qual porta. Desenhar sem saber a métrica é gastar dinheiro de outra pessoa sem avisar.

**Com medida.** Uma equipe que desenha para a licença envelhece junto com o contrato. A métrica muda em cinco anos, e o modelo de dados torto fica.

**Como juntar.** O contrato entra como restrição escrita na decisão, com data de validade. O modelo de dados segue o negócio.
:::

## Perguntas em aberto
::: aberto Um agente de inteligência artificial é um robô acompanhado ou sozinho?
A distinção de hoje separa robô que age com uma pessoa ao lado e robô que age sozinho [@saplearning2026]. Um agente recebe um pedido de alguém às nove, trabalha até as onze e cria 40 documentos, dos quais a pessoa aprova dois. Há fornecedores cobrando a parte de inteligência artificial por outra unidade ainda, a tarefa executada [@saplearning2026]. **Como investigar:** juntar cláusulas públicas de dez fornecedores, com data, e aplicar todas ao mesmo roteiro de cinco casos. **Ameaça:** o texto público não é o contrato assinado.
:::

::: aberto Quanto a métrica deforma o desenho dos sistemas?
Todo mundo tem uma história de integração torta por causa de licença. Não achamos medida. **Como investigar:** comparar, em empresas que trocaram de métrica, o número de integrações, o uso de itens genéricos e os usuários compartilhados, um ano antes e um ano depois. **Ameaça:** a troca de métrica costuma vir junto com a troca de sistema.
:::

## O que faria esta aula mudar de conselho
Uma decisão brasileira que fixasse critério para uso indireto: a leitura do contrato começaria por ela. Uma métrica pública e estável, igual entre fornecedores, com medição aberta aos dois lados: as doze perguntas virariam três. Ou um estudo mostrando que empresas que mediram antes de negociar não pagaram menos nem tiveram menos disputa: o trabalho das quatro semanas perderia o motivo principal.

## Se você guardar quatro frases
1. Pergunte o que o contrato conta antes de perguntar quanto custa.
2. O sistema esquecido fica longe da sala em que se negocia.
3. Quem dá a ordem pode mudar a conta, mesmo que os registros sejam os mesmos.
4. Descobriu um uso antigo: não apague nada, meça, e leve a quem advoga pela empresa.
