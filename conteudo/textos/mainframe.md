# ideia
## O computador costuma ser a parte mais nova
A palavra mainframe faz pensar em uma máquina velha. Os relatórios de auditoria contam outra história. Em 2025, o escritório de contas do Congresso dos Estados Unidos, o GAO, listou os 11 sistemas federais que mais precisavam de modernização. Os sistemas tinham de 23 a 60 anos. O equipamento em que eles rodavam tinha de seis meses a 23 anos [@gao2025]. Nove anos antes, o mesmo órgão descreveu o cadastro central de contribuintes do imposto de renda: cerca de 56 anos de vida, escrito em linguagem de montagem, sobre um mainframe IBM já trocado por um modelo mais moderno [@gao2016, p. 28].

O que tem sessenta anos, portanto, é outra coisa. Para decidir entre conviver, mover e substituir, é preciso saber o quê. Esta aula separa seis camadas, da mais fácil de trocar à mais difícil:

- **Máquina.** O equipamento. Troca-se a cada poucos anos.
- **Ambiente.** O sistema operacional, o gerente de telas, o agendador da noite, o cofre de senhas.
- **Dados.** Os arquivos, os bancos e o jeito de gravar cada número.
- **Texto.** O programa, em COBOL ou em outra linguagem.
- **Regra.** O que o programa decide: cortar o centavo, somar o dependente, bloquear a conta.
- **Pessoas.** Quem sabe por que a regra é assim e o que fazer quando ela falha às três da manhã.

```svg alt="Tabela com seis camadas e quatro caminhos. Conviver mantém quase tudo; mover troca ambiente e máquina; converter troca também o texto; substituir troca inclusive a regra. Pessoas podem mudar nos quatro" legenda="Leia por coluna: cada quadrado vermelho é uma coisa a provar. Leia a primeira linha por inteiro: nenhum caminho deixa as pessoas no mesmo lugar. O quadro é da aula."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="142" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">conviver</text><text x="214" y="40" font-size="15" text-anchor="middle" fill="#a9b7c6">mover</text><text x="290" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">converter</text><text x="362" y="40" font-size="15" text-anchor="middle" fill="#a9b7c6">substituir</text><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Pessoas</text><path d="M130 82L142 58L154 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M202 82L214 58L226 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M278 82L290 58L302 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M350 82L362 58L374 82Z" fill="none" stroke="#facc15" stroke-width="3"/><text x="12" y="113" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Regra</text><circle cx="142" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="214" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="349" y="95" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="151" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Texto</text><circle cx="142" cy="146" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="214" cy="146" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="277" y="133" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="133" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="189" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Dados</text><circle cx="142" cy="184" r="11" fill="none" stroke="#34d399" stroke-width="3"/><path d="M202 196L214 172L226 196Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M278 196L290 172L302 196Z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="349" y="171" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="227" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Ambiente</text><circle cx="142" cy="222" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="201" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="277" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="265" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Máquina</text><path d="M130 272L142 248L154 272Z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="201" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="277" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><circle cx="22" cy="300" r="8" fill="none" stroke="#34d399" stroke-width="3"/><text x="36" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">fica</text><path d="M104 308L112 292L120 308Z" fill="none" stroke="#facc15" stroke-width="3"/><text x="127" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">pode mudar</text><rect x="236" y="292" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="259" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">muda</text></svg>
```

Os três caminhos da primeira passada mexem em camadas diferentes. Entre mover e substituir aparece um quarto, que a conversa costuma esconder dentro de um dos vizinhos: **converter**, isto é, traduzir o texto para outra linguagem e prometer que a regra ficou igual.

::: definicao Conviver, mover, converter e substituir
**Conviver**: o texto e o ambiente ficam; em volta deles nascem telas, APIs e cópias de dados. **Mover**: o texto fica e o ambiente muda. **Converter**: o texto muda, e a regra, por promessa, fica. **Substituir**: a regra é reescrita, e pode mudar de propósito. Cada camada que muda é uma **obrigação de prova**: alguém precisa mostrar que o resultado continua aceitável.
:::

A definição é da aula. Ela serve para ler propostas. Quando um fornecedor diz "migração", pergunte quais camadas mudam. A resposta diz o que precisa ser provado, e é da prova que vem o prazo.

## Quatro riscos, e nenhum caminho evita todos
A pergunta "qual é o caminho menos arriscado?" não tem resposta, porque a palavra risco junta quatro coisas.

| Risco | O que pode acontecer | Quem o aumenta |
|---|---|---|
| De resultado | A conta sai diferente e ninguém percebe | Converter e substituir |
| De continuidade | O suporte, a peça ou a pessoa acaba | Conviver sem plano |
| De dinheiro | A economia prometida não aparece | Mover e converter, durante a travessia |
| De paralisia | A regra precisa mudar e não dá para mudar | Conviver; e qualquer projeto que congela o antigo |

O quarto é o menos lembrado. Dois casos desta aula giram em torno dele, um brasileiro e um dos Estados Unidos, e nos dois o sistema antigo calculava certo. O problema foi não conseguir mudar a tempo.

A tabela tem uma consequência prática. Ficar parado também é uma aposta, com risco próprio e data de vencimento. A diferença é que ninguém assina essa aposta. Um projeto de troca tem orçamento, responsável e comitê. A decisão de não trocar costuma acontecer por falta de reunião.

## "Legado" é um elogio com uma reclamação dentro
Keith Bennett definiu sistemas legados em 1995, informalmente, como grandes sistemas com os quais não sabemos lidar e que são vitais para a organização [@bennett1995]. As duas metades importam. O sistema só chegou a trinta anos porque fez falta todos os dias.

Quem trabalha com eles concorda. Ravi Khadka e colegas, na Holanda, entrevistaram 26 profissionais e depois ouviram outros 198 em um questionário. As pessoas dão muito valor aos sistemas antigos, e os obstáculos que apontam são também de negócio e de organização [@khadka2014].

Os governos começaram a escrever a definição sem falar de idade. Em agosto de 2026, o Reino Unido adotou uma que se apoia em **peso ou risco inaceitável**, e avisa que não importam a idade, o tipo de tecnologia nem estar fora de moda. Um sistema é legado quando falha em qualquer um de sete critérios. Entre eles estão a falta de suporte, a falta de gente que o entenda e a incapacidade de atender à necessidade atual [@gdslegado2026]. Por essa régua, um programa em COBOL com equipe, contrato e testes não é legado. Um sistema de três anos que só uma pessoa entende é.

## O que fica com as aulas vizinhas
Quanto custa manter dois ambientes está em [aula:dualrun]. O preço de trocar de fornecedor é de [aula:lockin], e o plano escrito para sair, de [aula:saida]. Comparar as saídas dos dois lados com tráfego real é [aula:sombra]. O desvio jornada por jornada está em [aula:strangler], e o sistema cujas respostas só uma pessoa sabe, em [aula:pessoachave]. Classificar dezenas de aplicações de uma vez é assunto de [aula:setecaminhos].

Aqui o objeto é um só: um sistema grande, que calcula dinheiro ou direito de alguém, e a comparação dos caminhos pelo que cada um pode estragar.

# imagine
## O forno acerta na receita e erra no pão que ninguém vê
**Onde acerta.** Os clientes comparam bolo com bolo, e não forno com forno. É a restrição da seguradora: o que se protege é o resultado. A história também acerta ao separar o equipamento da receita, que são camadas diferentes.

**Onde engana.** A confeiteira prova o bolo e sabe na hora se ele mudou. Um cálculo não tem gosto. A diferença de um centavo atravessa a cozinha, a embalagem e a entrega sem que ninguém faça careta. Por isso a prova, aqui, precisa ser construída.

**O que esconde.** Na confeitaria, quem sabe acender a lenha é uma pessoa que está na história de passagem, como parte do problema. No mainframe, essa pessoa é a única documentação completa. Ela aparece em quase todos os casos adiante, às vezes pela ausência.

# preveja
## "O culpado é o COBOL" explica menos do que parece
Em março de 2020, milhões de pessoas pediram seguro-desemprego ao mesmo tempo nos Estados Unidos. Vários sistemas estaduais travaram, e a notícia elegeu um culpado: uma linguagem de 1959.

Michael Navarrete, economista do Federal Reserve de Atlanta, transformou a manchete em pergunta mensurável. Comparou os 28 estados que ainda usavam COBOL no sistema do benefício com os 22 que já tinham trocado. De março a dezembro de 2020, o gasto com cartões caiu 2,8 pontos percentuais a mais no primeiro grupo. A parte dos pedidos com mais de 70 dias de atraso subiu 2,1 pontos a mais [@navarrete2026, p. 1, 14].

O número é grande, e vale ler o que ele mede.

- **COBOL é um sinal, e não a causa isolada.** O autor usa a linguagem como indicador de sistema não modernizado. Ele escreve que COBOL faz as mesmas tarefas que uma linguagem moderna. O atraso pode vir de um site ruim, da falta de versão para celular ou da plataforma [@navarrete2026, p. 2, 6].
- **Antes da pandemia, o quadro era o contrário.** Os estados com COBOL tinham uma parte **menor** de pedidos muito atrasados. O sistema antigo virou limite quando o volume explodiu e a regra mudou às pressas [@navarrete2026, p. 9].
- **Os estados não foram sorteados.** Os que tinham trocado eram, em geral, os de benefício menos generoso. O autor controla por isso e testa outros métodos, e reconhece a ameaça [@navarrete2026, p. 7, 19].
- **A estimativa mudou com a revisão.** O resumo de uma versão de 2021 falava em 3,7 pontos [@navarrete2021]. A tese de 2024 já trazia 2,8 [@navarrete2024].

A lição para a sua previsão: um sistema antigo pode ser o mais confiável da casa em um ano comum e o pior no ano em que a lei muda. Perguntar "ele funciona?" cobre metade do assunto. A outra metade é "em quanto tempo ele aceita uma regra nova?".

## "Mover é barato, porque nada muda"
O texto muda pouco. Quase todo o resto muda, e o resto não estava documentado. Na maior mudança desse tipo que o governo britânico descreve, onze sistemas de benefícios saíram do mainframe com o programa convertido e a regra mantida. O serviço que rodava os lotes da noite do sistema de pensões precisou ser redesenhado por inteiro: era antigo e complexo, e, nas palavras da equipe, já não havia ninguém que o conhecesse [@dwp2021].

## Quem estuda o assunto costuma vender uma das respostas
Procure "custo de sair do mainframe" e as respostas se contradizem com muita segurança.

| Quem fala | O que afirma | O que essa pessoa vende |
|---|---|---|
| IBM, em apresentação de 2013 | Em 96% de 97 estudos com clientes, sair custaria mais do que ficar [@ibmeagle2013, p. 5] | O mainframe |
| AWS, lida em 29/12/2026 | A ferramenta que analisa e converte é gratuita; paga-se o que for criado na nuvem [@awstransform2026] | O destino |
| GAO, em 2026 | Uma saída concluída esperava economizar 48 milhões de dólares e economizou zero [@gao2026, p. 15] | Nada |

Os 97 estudos da IBM foram feitos de graça, pela própria empresa, para clientes que pensavam em sair. É uma amostra escolhida por quem tem interesse no resultado, e ainda assim ela informa: mostra que é possível montar 93 contas em que ficar é melhor. A gratuidade da ferramenta também informa. Mostra que o fornecedor não considera a conversão a parte cara.

Não encontramos, nesta busca, um estudo independente com muitas migrações, custo medido antes e depois e método publicado. Quem disser "a maioria economiza" ou "a maioria fracassa" está devendo a fonte.

# rodar
## Um sistema de pensões, três documentos e uma regra que ninguém moveu
A manhã da Seguradora Jequitibá é inventada. Existe um caso real, com documentos públicos, em que o mesmo sistema passou por dois dos três caminhos. É o que calcula e paga a aposentadoria do Estado no Reino Unido.

```svg alt="Linha do tempo de um sistema de pensões britânico: 1988 entra em operação; 2005 ganha tela nova; 2013 a auditoria o acha estável; 2021 sai do mainframe; 2021 outra auditoria encontra 134 mil pessoas pagas a menos" legenda="De cima para baixo, o mesmo sistema. O verde marca os dois caminhos, conviver e mover. O vermelho nasceu muito antes de 2021 e nenhum dos dois caminhos o tocou."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><path d="M70 20V330" stroke="#94a3b8" stroke-width="3"/><circle cx="70" cy="36" r="9" fill="#6aaeff"/><text x="54" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">1988</text><text x="92" y="38" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">entra em operação</text><text x="92" y="58" font-size="15" text-anchor="start" fill="#e6edf3">no mainframe</text><circle cx="70" cy="102" r="9" fill="#34d399"/><text x="54" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">2005</text><text x="92" y="104" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">conviver</text><text x="92" y="124" font-size="15" text-anchor="start" fill="#e6edf3">tela nova por cima</text><circle cx="70" cy="168" r="9" fill="#facc15"/><text x="54" y="173" font-size="15" text-anchor="end" fill="#a9b7c6">2013</text><text x="92" y="170" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">auditoria 1</text><text x="92" y="190" font-size="15" text-anchor="start" fill="#e6edf3">estável, 2,3% do custo</text><circle cx="70" cy="234" r="9" fill="#34d399"/><text x="54" y="239" font-size="15" text-anchor="end" fill="#a9b7c6">2021</text><text x="92" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">mover</text><text x="92" y="256" font-size="15" text-anchor="start" fill="#e6edf3">sai do mainframe</text><circle cx="70" cy="300" r="9" fill="#fb8b8b"/><text x="54" y="305" font-size="15" text-anchor="end" fill="#a9b7c6">2021</text><text x="92" y="302" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">auditoria 2</text><text x="92" y="322" font-size="15" text-anchor="start" fill="#e6edf3">134 mil pagos a menos</text></svg>
```

**Conviver.** O sistema entrou em operação no fim dos anos 1980; a auditoria de 2013 fala em 1987, com implantação completa em 1991, e a de 2021 fala em 1988 [@naopensao2013, p. 11; @naoerro2021, p. 24]. Em 2005, o departamento pôs uma camada nova por cima, para quem atende não precisar das telas antigas. Oito anos depois, a auditoria achou o conjunto robusto, estável e bem gerido. Ele bateu a meta de disponibilidade em 23 de 24 meses. Custou 8,9 milhões de libras no ano, ou 2,3% do custo do serviço [@naopensao2013, p. 4].

Pare nesse percentual. Um serviço com cerca de seis mil pessoas gastava dois centavos de cada libra com o computador que todos queriam trocar. A economia possível com a troca tinha um teto baixo. O motivo para sair estava em outra linha do mesmo relatório: o fornecedor avisou que deixaria de dar suporte ao ambiente em 2020, porque rareavam as pessoas que o conheciam [@naopensao2013, p. 5]. Era risco de continuidade, e não de dinheiro.

**Mover.** O departamento trouxe o projeto para dentro de casa em 2016. Começou por um dos menores sistemas, o do auxílio para aquecimento no inverno, e subiu de tamanho conforme aprendia. Em março de 2021, onze sistemas tinham saído do mainframe, com cerca de 26 milhões de linhas convertidas e 10 bilhões de linhas de dados. A equipe afirma que não perdeu um dia de operação e que os lotes ficaram de 50% a 60% mais rápidos [@dwp2021]. O relato é de quem fez, e não de uma auditoria. A sequência, do menor para o maior, é a parte que qualquer organização pode copiar.

**O que ficou no lugar.** Seis meses depois, outra auditoria examinou o pagamento das mesmas aposentadorias. Estimou que 134 mil pessoas tinham recebido a menos, durante anos, num total de 1,053 bilhão de libras [@naoerro2021, p. 2, 42]. O cálculo não tinha defeito. O erro estava entre os sistemas. Quando a pessoa fazia 80 anos, ou quando o cônjuge se aposentava, alguém precisava rever o valor. O aviso para essa revisão era criado **à mão**, por quem atendia, e às vezes não era criado, ou era e ninguém agia. As regras só eram entendidas por inteiro por um grupo pequeno de especialistas [@naoerro2021, p. 8, 26].

::: limite O que este caso não prova
A mudança de plataforma não causou os pagamentos a menor: eles são muito anteriores. Também não se pode dizer que ela deveria tê-los resolvido, porque não era esse o objetivo. O que o caso mostra é mais estreito. Uma mudança fiel leva junto o que o sistema **não faz**, e ninguém percebe a ausência, porque ela já estava lá.
:::

A leitura da aula: a pergunta "a saída nova é igual à antiga?" é necessária e tem um ponto cego. Acrescente outra, feita a quem atende: "o que vocês fazem à mão porque o sistema não faz?". A lista que sai daí costuma ser a parte mais valiosa da regra, e não está em nenhum programa.

## As mesmas 32 telas, por dois caminhos, na Argentina
Comparar caminhos é difícil porque ninguém migra a mesma coisa duas vezes. Um órgão público argentino migrou. Juan Manuel Rodriguez e colegas, da universidade UNICEN, descrevem as duas tentativas sobre as mesmas 32 transações, com 261.688 linhas de COBOL, que guardam dados pessoais, de trabalho e de benefícios [@rodriguez2013, p. 2].

| | Embrulhar (2009) | Reescrever (2010) |
|---|---|---|
| O que foi feito | Uma camada automática em volta de cada transação | Ler o código, redesenhar e reescrever em outra linguagem |
| Tempo | 5 dias | 13 meses |
| Pessoas | 1 | 8 que desenvolvem e 3 especialistas |
| Custo informado | 3 mil dólares | 320 mil dólares |
| Código resultante | O mesmo, mais a camada | 44.154 linhas |
| Prova | Comunicação testada; o cálculo não foi tocado | Os mesmos casos nos dois lados, comparados |

Se a história terminasse aqui, embrulhar ganharia por cem a um. Ela continua. Seis dessas transações respondiam por 56% da carga do mainframe, e o órgão estava prestes a contratar mais capacidade, por cerca de 2 milhões de dólares ao ano. A camada fina não tirava carga nenhuma: cada chamada nova continuava caindo no mesmo lugar, e o texto antigo continuava lá, agora com duas camadas para manter. A reescrita evitou a compra, e os autores concluem que ela se pagou [@rodriguez2013, p. 7].

Três ressalvas. A economia é uma compra **evitada**, estimada pela própria área, e não um gasto que caiu. O artigo não deixa claro o papel dos autores no projeto que avaliam. E a parte reescrita era, em boa medida, de consulta e validação de entrada; um motor de cálculo costuma ser mais duro.

Vale notar o que a leitura humana achou no caminho: 12 das 32 transações faziam quase a mesma coisa [@rodriguez2013, p. 3]. Uma tradução automática teria produzido 12 cópias novas em folha. Ler custou três meses e apagou trabalho dos meses seguintes.

## A conta cobra a hora mais cheia, e não o trabalho
O caso argentino depende de um detalhe comercial que muda a comparação entre os caminhos. No modelo tradicional da IBM, o preço mensal de boa parte dos programas segue o **pico** de uso, medido como média móvel de quatro horas. Chame de $c_h$ o consumo na hora $h$. O valor cobrado no mês é proporcional a

$$ P(c) = \max_h \; \tfrac{1}{4}\,(c_h + c_{h-1} + c_{h-2} + c_{h-3}) $$

A própria IBM explica o efeito: algumas horas muito cheias podem fixar o preço do mês inteiro, mesmo que o resto do mês seja calmo. Por isso ela criou modelos alternativos, em que se paga pelo consumo somado, sem olhar o pico [@ibmtfp2019, p. 6]. Os dois modelos existem. Qual vale para você está no contrato, e essa leitura foi feita em 29/12/2026, em documento de 2019.

O programa abaixo usa um dia inventado, com o processo da noite, as telas e a consulta de extrato.

```python rodar
# carga inventada, em unidades por hora, das 0h às 23h
noite = [70, 75, 80, 80, 60, 20] + [0] * 16 + [30, 60]
telas = [5] * 8 + [40, 60, 65, 60, 50, 60, 60, 55, 40] + [15] * 7
extrato = [2] * 8 + [20, 25, 25, 25, 20, 20, 20, 15, 10] + [5] * 7


def cobrada(*partes):
    hora = [sum(p[h] for p in partes) for h in range(24)]
    janelas = [sum(hora[(h - k) % 24] for k in range(4)) / 4 for h in range(24)]
    pico = max(janelas)
    return pico, janelas.index(pico), sum(hora)


for nome, partes in {
    "tudo": (noite, telas, extrato),
    "sem o extrato": (noite, telas),
    "sem as telas": (noite, extrato),
    "só a noite": (noite,),
}.items():
    pico, hora, total = cobrada(*partes)
    print(f"{nome:15}pico {pico:5.2f} às {hora}h, total {total}")
```

Tirar o extrato do mainframe elimina 17% do trabalho e baixa o pico em 2,4%. Tirar extrato **e** telas elimina 65% do trabalho e baixa o pico em 8,4%. A equipe comemora dois terços da carga fora, e a fatura quase não se mexe, porque quem a define é a noite.

```svg alt="Barras das 24 horas do dia. O processo da noite faz o ponto mais alto, entre 0h e 3h. Telas e extrato enchem o meio do dia, abaixo da linha cobrada" legenda="A linha vermelha é a média das quatro horas mais cheias. O amarelo está quase todo debaixo dela: tirá-lo dali alivia a máquina e mal mexe na conta. Números inventados."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><rect x="44" y="100.0" width="11" height="112.0" fill="#6aaeff"/><rect x="44" y="92.0" width="11" height="8.0" fill="#34d399"/><rect x="44" y="88.8" width="11" height="3.2" fill="#facc15"/><rect x="58" y="92.0" width="11" height="120.0" fill="#6aaeff"/><rect x="58" y="84.0" width="11" height="8.0" fill="#34d399"/><rect x="58" y="80.8" width="11" height="3.2" fill="#facc15"/><rect x="72" y="84.0" width="11" height="128.0" fill="#6aaeff"/><rect x="72" y="76.0" width="11" height="8.0" fill="#34d399"/><rect x="72" y="72.8" width="11" height="3.2" fill="#facc15"/><rect x="86" y="84.0" width="11" height="128.0" fill="#6aaeff"/><rect x="86" y="76.0" width="11" height="8.0" fill="#34d399"/><rect x="86" y="72.8" width="11" height="3.2" fill="#facc15"/><rect x="100" y="116.0" width="11" height="96.0" fill="#6aaeff"/><rect x="100" y="108.0" width="11" height="8.0" fill="#34d399"/><rect x="100" y="104.8" width="11" height="3.2" fill="#facc15"/><rect x="114" y="180.0" width="11" height="32.0" fill="#6aaeff"/><rect x="114" y="172.0" width="11" height="8.0" fill="#34d399"/><rect x="114" y="168.8" width="11" height="3.2" fill="#facc15"/><rect x="128" y="204.0" width="11" height="8.0" fill="#34d399"/><rect x="128" y="200.8" width="11" height="3.2" fill="#facc15"/><rect x="142" y="204.0" width="11" height="8.0" fill="#34d399"/><rect x="142" y="200.8" width="11" height="3.2" fill="#facc15"/><rect x="156" y="148.0" width="11" height="64.0" fill="#34d399"/><rect x="156" y="116.0" width="11" height="32.0" fill="#facc15"/><rect x="170" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="170" y="76.0" width="11" height="40.0" fill="#facc15"/><rect x="184" y="108.0" width="11" height="104.0" fill="#34d399"/><rect x="184" y="68.0" width="11" height="40.0" fill="#facc15"/><rect x="198" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="198" y="76.0" width="11" height="40.0" fill="#facc15"/><rect x="212" y="132.0" width="11" height="80.0" fill="#34d399"/><rect x="212" y="100.0" width="11" height="32.0" fill="#facc15"/><rect x="226" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="226" y="84.0" width="11" height="32.0" fill="#facc15"/><rect x="240" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="240" y="84.0" width="11" height="32.0" fill="#facc15"/><rect x="254" y="124.0" width="11" height="88.0" fill="#34d399"/><rect x="254" y="100.0" width="11" height="24.0" fill="#facc15"/><rect x="268" y="148.0" width="11" height="64.0" fill="#34d399"/><rect x="268" y="132.0" width="11" height="16.0" fill="#facc15"/><rect x="282" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="282" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="296" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="296" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="310" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="310" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="324" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="324" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="338" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="338" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="352" y="164.0" width="11" height="48.0" fill="#6aaeff"/><rect x="352" y="140.0" width="11" height="24.0" fill="#34d399"/><rect x="352" y="132.0" width="11" height="8.0" fill="#facc15"/><rect x="366" y="116.0" width="11" height="96.0" fill="#6aaeff"/><rect x="366" y="92.0" width="11" height="24.0" fill="#34d399"/><rect x="366" y="84.0" width="11" height="8.0" fill="#facc15"/><path d="M44 78.8H380" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="8 5"/><text x="384" y="52.79999999999998" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">o que a conta cobra: 83,25</text><path d="M44 212H380" stroke="#94a3b8" stroke-width="2"/><text x="50" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">0h</text><text x="134" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">6h</text><text x="218" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">12h</text><text x="302" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">18h</text><rect x="44" y="248" width="14" height="14" fill="#6aaeff"/><text x="64" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">noite</text><rect x="142" y="248" width="14" height="14" fill="#34d399"/><text x="162" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">telas</text><rect x="250" y="248" width="14" height="14" fill="#facc15"/><text x="270" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">extrato</text></svg>
```

::: teorema Sair do vale não paga
Seja $w_h \ge 0$ o consumo da parte retirada. A queda da conta, $P(c) - P(c-w)$, nunca é negativa e nunca passa da média de $w$ na janela de pico **antiga**. Se a parte retirada não consome nada nessa janela, a conta não cai.
:::

::: demonstracao
Escreva $m_h(c)$ para a média das quatro horas que terminam em $h$. Ela é linear: $m_h(c-w) = m_h(c) - m_h(w)$. Como $w \ge 0$, vale $m_h(c-w) \le m_h(c)$ em toda hora, e o máximo não sobe. A queda não é negativa.

Seja $h^*$ a hora em que $m_h(c)$ é máxima. Então $P(c-w) \ge m_{h^*}(c-w) = P(c) - m_{h^*}(w)$. Logo a queda é no máximo $m_{h^*}(w)$. Se a parte retirada não consome nada nessa janela, $m_{h^*}(w) = 0$, e a queda é zero. ∎
:::

O teorema dá uma instrução. Antes de escolher o que mover para economizar, peça a curva do mês hora a hora e marque a janela mais cheia. No modelo de pico, **a primeira peça a sair por dinheiro mora dentro dessa janela**. No modelo de consumo somado, a ordem é outra, e o extrato vale seus 17%. A mesma arquitetura tem duas ordens de saída, e quem decide entre elas é uma cláusula.

O preço por unidade costuma cair com o volume, o que piora o cálculo de quem sai aos poucos. A aula [aula:dualrun] mostra essa conta por inteiro.

## O que o Serpro escolheu, e o que deixou de fora
No Brasil, o Serpro mantém cerca de 400 soluções no mainframe, algumas com trinta ou quarenta anos de operação contínua. Em maio de 2026, a empresa descreveu em público como pensa os caminhos [@serpro2026]. Ela afirma não trabalhar com os dois extremos. A simples troca de lugar é descartada porque "pouco agrega". A substituição total é descartada por risco e custo, no caso de sistemas críticos do Estado. Sobra a transformação gradual, com conversão automática como uma das ferramentas, começando pelos sistemas de menor impacto.

O texto é de comunicação institucional, sem números de resultado. Três frases dele, porém, são raras em material desse tipo.

- **A expectativa é contida.** A gerente do projeto diz que o código não melhora: boa parte da estrutura original vai junto.
- **Existe uma etapa para achar o que não deve ir.** O diagnóstico procura código sem uso antes de converter.
- **A ferramenta também prende.** As bibliotecas que imitam os comandos antigos funcionam bem e podem criar dependência de quem as fornece.

A terceira merece destaque. Quem sai do mainframe para fugir de um fornecedor pode chegar a outro, menor, dono da peça que faz o programa convertido se comportar como COBOL. A aula [aula:lockin] ensina a medir essa corda antes de assinar.

Uma aplicação do próprio Serpro, a que cuida de senhas da rede, foi o estudo de caso de uma dissertação da Universidade do Estado do Rio de Janeiro, em 2025. Jefson Florêncio combinou um tradutor automático com assistentes de inteligência artificial e levou o resultado para serviços na nuvem. O resumo relata viabilidade técnica e ganho de desempenho [@florencio2025]. Uma aplicação é uma prova de que dá para fazer, e ainda diz pouco sobre as outras 399.

## Três bancos do mesmo país, três respostas
H. Emre Hayretci acompanhou por dentro a modernização de três bancos grandes da Turquia, entre 2014 e 2020. Eles competem pelos mesmos clientes, sob as mesmas regras. Escolheram caminhos opostos, e cada escolha tem uma biografia.

- **O banco A ficou.** Tinha metade da lógica no mainframe e metade fora, com os dados nos dois lados, e gastava muito esforço para mantê-los iguais. Mesmo assim, preferiu reter e reformar aos poucos. O motivo declarado foi a lembrança de uma tentativa fracassada de trocar tudo por um pacote [@hayretci2021, p. 24, 38].
- **O banco B já tinha saído** por inteiro em um programa anterior. Para ele, a pergunta era outra: levar o que já rodava em servidores comuns para uma plataforma nova [@hayretci2021, p. 39].
- **O banco C decidiu reescrever.** O mainframe serviu bem por vinte anos. Então o número de clientes digitais multiplicou as transações, a conta por uso subiu acima da dos concorrentes, e as pessoas novas aprendiam COBOL e iam embora [@hayretci2021, p. 26, 38].

O autor não diz qual banco foi melhor. O que se aprende é a pergunta que cada um respondia. O A respondia ao medo de repetir um fracasso. O C respondia a uma curva de custo e a uma curva de gente, as duas subindo. Copiar a resposta do vizinho sem ter o problema dele é o atalho mais caro deste assunto.

## O relógio que o contrato não mostra
O contrato da seguradora acaba em 18 meses, e todos sabem a data. Existe outro prazo, sem data na parede: o dia em que sai a última pessoa que sabe explicar uma regra. Ele cabe em uma conta simples.

Suponha que cada pessoa tenha a mesma chance $a$ de sair em um ano, por aposentadoria, mudança ou doença, e que as saídas sejam independentes. Depois de $t$ anos, cada uma saiu com chance $q = 1-(1-a)^t$. Uma regra conhecida por $k$ pessoas fica sem ninguém com chance $q^k$. Se $n_k$ regras são conhecidas por exatamente $k$ pessoas, o número esperado de regras sem dono é

$$ E(t) = \sum_k n_k\, q^k $$

Tome 40 regras que não estão escritas: 20 na cabeça de uma pessoa só, 15 na de duas e 5 na de três. Com $a = 15\%$, depois de três anos $q$ é 38,6%, e a conta dá cerca de 10 regras perdidas. Depois de cinco anos, perto de 17. Os números são inventados; a forma da conta, não.

Dois usos. O primeiro é escolher por onde começar a entrevista: as 20 regras de uma pessoa só respondem por quase 8 das 10 perdas esperadas em três anos. O segundo é comparar com o prazo do projeto. Um programa de cinco anos que só pretende ouvir as pessoas "na fase do módulo" planeja ouvi-las tarde.

::: limite Onde a conta é otimista
Pessoas da mesma geração saem juntas, e isso quebra a independência: duas que se aposentam no mesmo ano valem por uma. A conta também trata a regra como sabida ou não sabida, e muita gente sabe **metade**. Os dois erros vão para o mesmo lado. A perda real tende a ser maior.
:::

Documentar uma regra a tira dessa soma, em qualquer caminho. É por isso que a entrevista vem antes da escolha.

## Do caso para o método: a mesma peça, quatro perguntas
Junte as três histórias e sobra um roteiro curto, para fazer **por peça** e não para o mainframe inteiro.

1. **O que esta peça pode estragar?** Resultado, continuidade, dinheiro ou capacidade de mudar. Escolha o pior.
2. **Que camada precisa mudar para esse risco cair?** Se o problema é o suporte do ambiente, mude o ambiente. Se é a regra que não acompanha a lei, trocar o ambiente não ajuda.
3. **Como se prova que o resto ficou igual?** Sem resposta, o prazo é um palpite.
4. **O que as pessoas fazem em volta dela?** Pergunte antes, porque depois a lista some.

# linhas
## Linhas 1 e 2: cortar o centavo pode ter sido uma decisão, ou o silêncio da linguagem
Otília conta que um diretor pediu para cortar. Pode ser. Existe outra explicação, e quem for documentar a regra precisa conhecê-la.

Em COBOL, o corte é o que acontece quando ninguém diz nada. O manual da IBM explica: quando o resultado tem mais casas decimais do que o campo que vai recebê-lo, o excesso é truncado, **a não ser** que a pessoa escreva a palavra ROUNDED [@ibmcobol2024, p. 283]. Várias histórias, então, produzem exatamente o mesmo programa. Duas delas:

- um diretor decidiu proteger o cliente, e a pessoa que programou deixou a palavra de fora de propósito;
- ninguém pensou no assunto, a palavra ficou de fora, e o preço saiu cortado por trinta anos.

No Brasil há uma terceira, e ela costuma surpreender. A lei do Plano Real, no capítulo que trata da conversão para a moeda nova, diz que em todos os pagamentos, liquidações e registros contábeis serão **desprezados** os valores inferiores a um centavo [@lei9069, art. 12, § 1º]. Quem adaptou um programa em 1994 pode ter posto o corte ali por causa da lei. Se ela alcança o preço de um seguro em 2026 é pergunta para a área jurídica, e não para a arquitetura. A aula [aula:reversivel] usa o mesmo artigo para falar do que não volta.

O texto do programa não distingue as três. Ele registra **o que** se faz e cala sobre **o porquê**. Isso põe um teto em qualquer ferramenta que lê código, com ou sem inteligência artificial. Ela pode extrair "o valor é truncado em duas casas". Não pode extrair "por promessa ao cliente", porque essa parte nunca foi escrita ali.

::: definicao Três estados de uma regra
**Declarada**: há um documento, uma lei ou um contrato que a pede. **Herdada**: o programa a executa e alguém sabe explicar o motivo. **Órfã**: o programa a executa, os clientes dependem dela e ninguém sabe se foi decisão. A classificação é da aula.
:::

A classe muda o que fazer. A regra declarada se confere contra o documento. A herdada se escreve hoje, com o nome de quem contou. A órfã precisa de uma decisão nova, tomada por quem responde pelo negócio, porque mantê-la já é escolher.

## Linhas 3 a 6: o erro que nunca se cancela
Na folha do caso, três de quatro valores sobem um centavo. Alguém dirá que, em milhões de contas, os centavos se compensam. Eles não se compensam, e dá para provar.

::: teorema A diferença entre arredondar e cortar tem um lado só
Para todo valor $v \ge 0$, seja $T(v)$ o corte em centavos e $R(v)$ o arredondamento que sobe a partir da metade. Então $R(v) - T(v)$ é zero ou um centavo, nunca um valor negativo.
:::

::: demonstracao
Conte em centavos e escreva $v = n + f$, com $n$ inteiro e $0 \le f < 1$. O corte dá $T(v) = n$. O arredondamento dá $n$ quando $f < \tfrac12$ e $n+1$ quando $f \ge \tfrac12$. A diferença é $0$ no primeiro caso e $1$ no segundo. ∎
:::

Como nenhuma parcela é negativa, a soma só cresce. Se a primeira casa que sobra for bem distribuída de 0 a 9, metade das contas difere, e cada conta custa meio centavo em média. Em 2 milhões de cobranças por mês, são 10 mil reais por mês, sempre do bolso do cliente para o da empresa.

```python rodar
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal as D

C = D("0.01")
antiga = lambda v: v.quantize(C, ROUND_DOWN)
nova = lambda v: v.quantize(C, ROUND_HALF_UP)


def contar(valores):
    dif = [nova(v) - antiga(v) for v in valores]
    n = sum(d != 0 for d in dif)
    return f"{n} de {len(dif)}, soma {sum(dif)}"


def faixa(inicio, fim, divisor):
    return [D(n) / divisor for n in range(inicio, fim)]


redondos = faixa(1000, 2000, 100)
milesimos = faixa(10000, 20000, 1000)
print("mil valores já em centavos:", contar(redondos))
print("dez mil valores com milésimos:", contar(milesimos))
print("só os que têm 4 na sobra:", contar(milesimos[4::10]))
print("só os que têm 5 na sobra:", contar(milesimos[5::10]))
```

Olhe as quatro linhas como quatro planos de teste. O primeiro tem mil casos e não acha nada, porque usa valores redondos. O terceiro também tem mil casos, já com milésimos, e também não acha nada. O quarto tem mil casos e acha mil. **O tamanho do teste não mudou. Mudou onde ele foi procurar.**

Esse é o ponto fraco de "rodamos um mês inteiro em paralelo". Um mês traz os valores que apareceram naquele mês. A regra que só age no 29 de fevereiro, no centésimo dia ou no terceiro dependente pode não ter aparecido. Dados reais e casos de borda acham coisas diferentes, e uma troca séria usa os dois.

## O dia em que uma conta de 147 dias parou um jornal
O caso mais instrutivo sobre "igual ao antigo" está em um artigo de três pessoas que participaram da mudança. A empresa é a do jornal The New York Times. O sistema de entrega em domicílio rodava no mainframe desde 1979 e tinha mais de dois milhões de linhas de COBOL. Uma tentativa de refazê-lo, de 2006 a 2009, fracassou. Em 2015, a empresa escolheu converter o código para Java por menos de um décimo do que a tentativa anterior havia custado [@demarco2018, p. 1].

No **primeiro dia** de operação, uma pessoa ligou para dizer que não recebia o jornal havia 147 dias. O programa que calculava o crédito guardava os dias em um campo de dois dígitos, que vai até 99. O sistema novo acusou o estouro e parou um processo crítico da noite. A equipe repetiu o caso no mainframe. Lá, o valor era cortado em silêncio: a conta saía **errada**, e o processo seguia [@demarco2018, p. 4].

O manual da linguagem confirma o mecanismo. Se o valor não cabe e o programa não disse o que fazer nesse caso, valem as regras de truncamento [@ibmcobol2024, p. 284]. Em um campo de dois dígitos, 147 vira 47: a conta é da aula, porque o artigo não dá o valor que restou.

Qual dos dois sistemas estava certo? Há três respostas honestas.

| Resposta | O que se faz | O preço |
|---|---|---|
| Igual é igual | O novo também corta para 47 | Reproduz um erro que tira dinheiro do cliente |
| O novo tem razão | O campo cresce, e o crédito sai certo | Deixa de ser equivalente; a comparação acusa diferença |
| Parar é melhor | O caso vai para uma pessoa decidir | O lote precisa saber separar um caso e seguir |

A terceira costuma faltar na conversa. O defeito do sistema novo foi menos ter percebido o estouro do que ter deixado **um caso** derrubar todos os outros. Antes da troca, combine por escrito: diferença encontrada vira igualdade, correção ou fila de análise, e quem decide.

Nesse projeto, o teste consumiu de 70% a 80% do tempo, e a entrada em operação atrasou um ano. Quase não havia testes do sistema antigo para reaproveitar. O sistema produzia mais de 3.500 arquivos e relatórios por dia, e a equipe não conhecia todos os destinatários [@demarco2018, p. 3]. As pessoas que assinam o artigo o chamam de sucesso, e é. Também é o melhor retrato disponível de para onde vai o dinheiro de uma conversão.

## O mesmo texto pode ter outro comportamento
Andrey Terekhov e Chris Verhoef mostraram, em 2000, por que a promessa "a linguagem muda e a regra fica" é difícil de cumprir. Os exemplos deles cabem em três linhas.

- Somar 1,005 a −1 dá 0,005 em COBOL. A tradução literal para Visual Basic, com o tipo numérico comum, dá pouco menos que isso, porque os dois guardam frações de jeitos diferentes [@terekhov2000, p. 114].
- Trocar para o tipo de moeda conserta esse caso e estraga outro. Somar 1,00005 a −1 passa a dar o dobro do certo, porque o tipo só tem quatro casas [@terekhov2000, p. 115].
- Pôr 100 em um campo de dois dígitos dá 00 em COBOL. A versão em Java mostra 100 [@terekhov2000, p. 116].

O exemplo mais incômodo nem troca de linguagem. Entre duas versões do COBOL da própria IBM, o mesmo comando, sem uma letra diferente, alinha a palavra à direita em uma e à esquerda na outra. Um curso de migração citado no artigo chama isso de mesma sintaxe com comportamento diferente; o artigo, de problema dos **homônimos** [@terekhov2000, p. 117]. Se nem a mesma linguagem garante a mesma regra, "o código não mudou" não é prova.

A saída técnica é imitar o tipo antigo dentro da linguagem nova: criar uma peça que corta, estoura e alinha como o COBOL. Funciona, e cobra depois. O programa vira um COBOL escrito em Java. Foi o que o jornal encontrou: o código convertido exigia conhecer os costumes do COBOL, que quem programa em Java não tinha, e ficou difícil contratar gente interessada em trabalhar nele [@demarco2018, p. 4]. A empresa saiu do mainframe e levou junto o problema de pessoal.

## A máquina que traduz: o que se mediu até o fim de 2026
Desde 2023, programas de inteligência artificial traduzem código. A pergunta útil deixou de ser "conseguem?" e virou "quem confere, e com o quê?".

| Estudo | O que testou | Resultado | O limite |
|---|---|---|---|
| Pan e colegas, 2024 | 1.700 amostras entre C, C++, Go, Java e Python; sem COBOL | De 2,1% a 47,3% de traduções certas, conforme o modelo [@pan2024] | Modelos de 2023; lemos o resumo |
| Dau e colegas, 2026 | 143 pares de COBOL e Java, com um modelo treinado para COBOL | 83,9% passam nos testes de primeira [@dau2026, p. 15] | Exercícios curtos, longe de um sistema de seguradora |
| Entin e colegas, 2026 | COBOL para C, com testes gerados por análise do código | De 29% a 39% sem ajuda; de 58% a 72% com o método [@entin2026, p. 11] | A referência é um compilador aberto, e não o do mainframe |
| Kalohia, 2026, no setor financeiro | Extrair regras de negócio de 3,4 milhões de linhas | 93% das regras conferidas estavam certas; 70% menos esforço para documentar [@kalohia2026, p. 47, 48] | 158 de 881 programas, escolhidos com especialistas |

Os números não se comparam entre si: cada linha mede uma coisa. O que eles têm em comum é a posição da pessoa. No último, a revisão humana é obrigatória, e as falhas relatadas são regras que faltaram e regras atribuídas à área errada [@kalohia2026, p. 48, 49]. O próprio artigo faz uma advertência rara: as regras recuperadas podem refletir políticas antigas ou injustas, e devem ser revistas, e não obedecidas [@kalohia2026, p. 49].

O estudo que mais interessa a esta aula veio de uma equipe da American Express, em outubro de 2026. Ela pegou um programa COBOL de 33.429 linhas, gerou 849 casos de teste e fez a versão em Java concordar com a antiga em **todos** eles. Os casos passavam por 95,7% dos parágrafos e 78,1% dos desvios do programa [@ferenczi2026, p. 4]. Muita gente assinaria a troca nesse dia.

A equipe fez então a pergunta seguinte: se houvesse um defeito, este teste veria? Plantou 450 defeitos na versão Java, um por vez, e rodou os testes de novo. Acharam 214, menos da metade [@ferenczi2026, p. 5, 6].

```svg alt="Barras com a parte dos defeitos plantados que os testes acharam: gravação apagada 100%, condição invertida 93%, atribuição apagada 68%, comparação trocada 51%, E por OU 29%, sinal 16%, arredondamento 0%" legenda="De cima para baixo, o defeito fica mais silencioso. O último é justamente o da Seguradora Jequitibá. Sete dos dez tipos do estudo da American Express, só entre os defeitos que algum teste alcançou."
<svg viewBox="0 0 400 263" font-family="system-ui"><rect width="400" height="263" fill="#0f1419"/><text x="172" y="31" font-size="15" text-anchor="end" fill="#e6edf3">gravação apagada</text><rect x="182" y="16" width="160" height="20" fill="#17202c"/><rect x="182" y="16" width="160" height="20" fill="#34d399"/><text x="392" y="31" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">100%</text><text x="172" y="62" font-size="15" text-anchor="end" fill="#e6edf3">condição invertida</text><rect x="182" y="47" width="160" height="20" fill="#17202c"/><rect x="182" y="47" width="149" height="20" fill="#34d399"/><text x="392" y="62" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">93%</text><text x="172" y="93" font-size="15" text-anchor="end" fill="#e6edf3">atribuição apagada</text><rect x="182" y="78" width="160" height="20" fill="#17202c"/><rect x="182" y="78" width="109" height="20" fill="#34d399"/><text x="392" y="93" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">68%</text><text x="172" y="124" font-size="15" text-anchor="end" fill="#e6edf3">comparação trocada</text><rect x="182" y="109" width="160" height="20" fill="#17202c"/><rect x="182" y="109" width="82" height="20" fill="#facc15"/><text x="392" y="124" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">51%</text><text x="172" y="155" font-size="15" text-anchor="end" fill="#e6edf3">E trocado por OU</text><rect x="182" y="140" width="160" height="20" fill="#17202c"/><rect x="182" y="140" width="46" height="20" fill="#facc15"/><text x="392" y="155" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">29%</text><text x="172" y="186" font-size="15" text-anchor="end" fill="#e6edf3">sinal do número</text><rect x="182" y="171" width="160" height="20" fill="#17202c"/><rect x="182" y="171" width="26" height="20" fill="#facc15"/><text x="392" y="186" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">16%</text><text x="172" y="217" font-size="15" text-anchor="end" fill="#e6edf3">arredondamento</text><rect x="182" y="202" width="160" height="20" fill="#17202c"/><text x="392" y="217" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">0%</text><text x="200" y="249" font-size="15" text-anchor="middle" fill="#a9b7c6">defeitos plantados que o teste achou</text></svg>
```

A última barra é a que importa para a Seguradora Jequitibá. Dos 35 defeitos de arredondamento e precisão que os testes chegaram a executar, **nenhum** foi percebido. A explicação dos autores é a mesma do nosso programa de quatro linhas: os casos quase nunca encostavam nos valores de fronteira [@ferenczi2026, p. 6, 7].

::: limite Um programa, uma equipe
É um artigo ainda sem revisão por pares, sobre um único programa confidencial, e os defeitos foram plantados por sorteio. Zero em 35 também não quer dizer impossível: com 35 tentativas, uma chance real de até 8% ainda seria compatível com zero acertos. O padrão é claro o bastante para agir e pequeno demais para virar lei.
:::

Guarde o método, que qualquer equipe pode repetir: **antes de confiar no teste, estrague o programa de propósito e veja se o teste reclama**. O nome é teste de mutação. Vinte defeitos plantados à mão, em uma tarde, dizem mais do que o percentual de cobertura.

## Provar em vez de testar: o que a matemática já alcança
Existe um caminho mais forte que o teste. Em vez de experimentar entradas, pergunta-se a um programa de lógica se **existe alguma** entrada em que os dois lados discordam. Se ele demonstra que não existe, a igualdade vale para todas.

Um preprint de outubro de 2026 faz isso de COBOL para Python e tem uma franqueza incomum. De 2.345 programas, 782 chegaram à etapa de prova, e 606 foram provados iguais. Nos programas escritos por outras pessoas, a taxa cai para 52,6%; nos escritos pelo próprio autor, é de 92,3%. Em dois conjuntos públicos que imitam aplicações de empresa, nenhum programa pôde ser provado de ponta a ponta [@blain2026, p. 1].

O detalhe que interessa está na seção de limites. A lógica usada trabalha com frações exatas. Ela **não modela** estouro de campo, corte ao gravar nem arredondamento [@blain2026, p. 4]. Um certificado de igualdade emitido por essa ferramenta poderia estar certo, nos termos dele, e a Seguradora Jequitibá ainda cobraria um centavo a mais.

São três métodos independentes com o mesmo buraco. O teste com valores redondos não vê o centavo, os 849 casos fabricados não o viram, e a prova formal o deixou de fora do modelo. A regra mais comum em um sistema que lida com dinheiro é a que as ferramentas conferem pior. Enquanto isso não mudar, alguém precisa ir até a fronteira a pé.

## O sistema antigo é um juiz, e não a verdade
Para saber se um resultado está certo, é preciso alguém ou algo que diga qual era o esperado. Na pesquisa sobre testes, isso se chama **oráculo**, e a falta dele é um dos problemas centrais da área: quando nada mais serve, quem decide é uma pessoa, com o que ela sabe do assunto [@barr2015].

Em uma troca de sistema, o antigo faz o papel de oráculo. É uma sorte, porque ele responde a qualquer pergunta de graça. E é um limite, que uma tabela de quatro casas mostra.

| | O novo dá igual | O novo dá diferente |
|---|---|---|
| **O antigo está certo** | Tudo bem | Defeito do novo: o teste acha |
| **O antigo está errado** | Erro copiado: o teste **aprova** | Conserto ou outro erro: o teste reclama |

A casa de baixo, à esquerda, é invisível para qualquer comparação. Só aparece com uma segunda fonte: a lei, o contrato, uma pessoa que recalcula à mão, uma reclamação. A de baixo, à direita, gera atrito, porque a equipe fez certo e o relatório mostra vermelho. As 134 mil pensões pagas a menos moravam na linha de baixo.

Dali sai uma prática barata. Antes de comparar milhões de linhas com o antigo, escolha trinta casos e peça a alguém que os calcule **a partir da norma**, sem olhar o sistema. Se o antigo errar um deles, você descobriu algo mais importante que a migração.

## O que a palavra "equivalente" precisa listar
Junte os casos desta seção e "o novo faz igual" vira uma lista. Cada item já derrubou alguém.

- **Valor.** Mesmo centavo, com casos na fronteira.
- **Estouro e ausência.** O que acontece com 147 em dois dígitos, com campo vazio, com data impossível.
- **Ordem.** Mainframes da IBM usam outro código de letras, o EBCDIC, e a ordenação de letras e números sai diferente. Um relatório pode trazer as mesmas linhas em outra ordem.
- **Tempo.** A mesma resposta em minutos, no lugar de dois segundos, é outra resposta. Você verá um caso na próxima parte.
- **Vizinhança.** Os arquivos que saem de madrugada e que alguém, em algum lugar, lê.
- **Falha.** Um caso ruim para um caso ou para todos?

O item da ordem é conhecimento geral de quem migra; os demais têm um caso citado nesta aula.

# quebre
## O sistema que ninguém podia mudar porque ia ser desligado
Este caso é brasileiro. A arrecadação previdenciária da Receita Federal rodava no mainframe da Dataprev. A plataforma ia ser desativada, para acabar com a dependência de um único fornecedor, e isso estava em um termo assinado com o Ministério Público Federal. Era uma decisão defensável. A conclusão estava prevista para fevereiro de 2010.

Desde 2009, as alterações no sistema antigo ficaram **praticamente suspensas**, à espera do novo. O novo atrasou, várias vezes, e só chegou em dezembro de 2013. Enquanto isso, os pedidos da Receita se acumulavam sem resposta. O Tribunal de Contas da União interveio porque o atraso ameaçava deixar prescrever créditos tributários da ordem de 12,1 bilhões de reais em 2014 [@tcudataprev2015].

Nenhum centavo saiu errado. O dano, se ocorresse, viria do **congelamento**. O TCU acompanhou o caso até maio de 2015 e considerou cumpridas as determinações, de modo que o valor é o tamanho do risco evitado, e não de uma perda.

A regra que sai daqui cabe em uma linha e é dura de cumprir: *todo congelamento do sistema antigo tem prazo máximo e uma lista de exceções, e as mudanças que a lei exige passam por cima dele.* Quando o prazo do novo escorrega, o do congelamento não escorrega junto. Ele acaba, e o antigo volta a receber mudanças.

Uma década depois, o mesmo tribunal voltou aos sistemas da previdência. Em 2026, apontou limitações de um sistema dos anos 1990 entre as causas de a concessão automática de benefícios não ter reduzido a fila como se esperava. A mudança para plataformas mais novas foi concluída naquele ano, e a auditoria registrou que ainda não era possível medir melhora [@tcuinss2026]. Outra inspeção, meses depois, ligou as quedas dos sistemas à complexidade da estrutura, a problemas técnicos acumulados e a peças compartilhadas [@tcuprev2026]. Trocar a plataforma resolveu a dependência de 2009. Não era remédio para as outras doenças.

## O motor que acertava a conta e chegou tarde
Na Austrália, um sistema dos anos 1980 calcula a maior parte dos benefícios sociais. As regras estão escritas dentro do programa, e uma mudança de política leva meses. Em 2018, o governo começou a comprar um motor de cálculo novo, para trocar o coração do antigo sem trocar o resto.

A auditoria nacional olhou o projeto em 2020 e descreveu três fragilidades.

- **A documentação tinha buracos desde a origem.** Parte dos registros se perdeu quando o editor de texto mudou. No lugar do papel, o órgão contava com pessoas que conheciam o sistema. A auditoria chamou isso de controle parcialmente eficaz, porque a pessoa pode sair, ou não saber tudo [@anao2020, p. 42].
- **O órgão recusou preencher os buracos.** O argumento era que o sistema ia ser desligado. A auditoria avisou que, se ele continuasse, seria preciso [@anao2020, p. 42].
- **O risco foi rebaixado na hora errada.** O de não conseguir desligar o antigo no prazo era "crítico" em 2014. Deixou de ser em julho de 2017, **depois** de cair a premissa de que uma solução única o substituiria [@anao2020, p. 40].

O motor novo ficou pronto para um tipo de aposentadoria e rodou em paralelo com o antigo. Segundo o relato público do órgão, o resultado era **idêntico**: valor certo, data certa. O antigo respondia em dois segundos. O novo levava minutos. Depois de 784 pedidos e 191 milhões de dólares australianos, o governo encerrou o projeto, em julho de 2023 [@itnews2023]. O antigo continua.

O caso separa duas coisas que o vocabulário mistura. O motor passava no teste de equivalência de valor e reprovava no de serviço. E a prova do desempenho veio no fim, embora fosse barata no começo: calcular **um** benefício, na estrutura definitiva, com a carga de um dia comum, e olhar o relógio.

Repare também no que ficou pior. Durante anos, o plano de desligar serviu de motivo para não documentar. O plano caiu, e o sistema continuou com os mesmos buracos e algumas pessoas a menos. Documentar o antigo é o único gasto do projeto que rende nos três caminhos.

## A economia que sumiu entre dois documentos
Nos Estados Unidos, o departamento de habitação tirou sistemas de um mainframe com dinheiro de um fundo de modernização. O projeto usou 13,85 milhões de dólares do fundo, foi concluído e esperava economizar cerca de 48 milhões até 2029.

Em março de 2026, o próprio departamento informou ao GAO que não houve nem haverá economia em relação ao ponto de partida. O custo anual caiu mesmo depois da saída. Os custos de levar o ambiente para a nuvem e os da transição cresceram, e engoliram a diferença [@gao2026, p. 15, 16].

Isso é um fracasso? Depende da meta que estava escrita. Se era sair de um ambiente com suporte e gente em extinção, o projeto chegou lá. Se era gastar menos, não chegou. O erro que se pode evitar é vender um risco de continuidade **como** economia, porque dinheiro aprova mais rápido. Anos depois, um sucesso técnico aparece em um relatório como meta perdida.

## O que acontece com uma conversão bem-sucedida, anos depois
Relatos de conversão costumam terminar na entrada em operação. Stefan Strobl, em tese na Universidade Técnica de Viena, voltou a quatro sistemas grandes e olhou o que veio depois. Dois achados mudam a leitura do assunto.

**O aeroporto.** Um deles tentou sair do mainframe várias vezes e fracassou. Uma das tentativas foi a tradução automática de COBOL para Java, descrita em artigo pela equipe que a fez, em 2010 [@sneed2010]. Quem lê só o artigo encontra um método que avança. Quem lê a tese sabe que o cliente precisou recomeçar por outro caminho [@strobl2019, p. 85].

**A seguradora.** Uma empresa de seguros, como a Jequitibá, converteu o cálculo de benefícios de COBOL para Java, com uma boa bateria de testes. Funcionou, e uma equipe pequena mantinha o sistema. Anos depois, Strobl encontrou o preço. O código só rodava sobre uma peça fechada, da empresa que fez a conversão. Essa peça impedia atualizar o servidor. Quando o fornecedor decidiu encerrar o suporte, entregou o código dela [@strobl2019, p. 86].

A tese traz também o contraponto ao congelamento. No aeroporto, quando um voo decolava e voltava, o sistema antigo remendava o registro da partida. A equipe decidiu mudar isso **no antigo**, durante a troca, contra a vontade da direção. Foi a maior mudança funcional em anos. O autor a considera um dos fatores do sucesso, e a falta dela, uma razão dos fracassos anteriores [@strobl2019, p. 82].

## O sistema que está saindo desde o ano 2000
Outro caso do GAO parece piada e é um estudo sobre o tempo. O sistema que paga os contratos de defesa dos Estados Unidos nasceu em 1964. Em março de 2000, o departamento anunciou que ele seria aposentado em outubro de 2002. Em 2025, ele continuava lá. Não tinha plano de modernização nem data de fim. As pessoas da equipe tinham, em média, mais de 60 anos [@gao2025].

Faça a conta de dinheiro com os números informados. Modernizar custaria de 60 a 90 milhões de dólares e pouparia de 870 mil a 2,6 milhões por ano. Na melhor combinação, o retorno viria em 23 anos. Na pior, em 103. Por essa conta, a decisão sensata seria ficar para sempre.

A conta está certa e responde à pergunta errada. Ela põe zero na linha "ninguém mais sabe mexer". Um sistema pode dar prejuízo para sair **e** ser imprudente de manter. Quando isso acontece, o caso de negócio precisa trazer o risco pelo nome, com a data em que a equipe perde a última pessoa que domina cada parte. Fazer a planilha fechar inflando a economia repete o erro da história anterior.

## Conviver também acumula dívida, e ela não aparece na tela
O sistema de pensões britânico foi descrito como robusto e estável. O mesmo relatório, uma página adiante, lista o que a estabilidade escondia [@naopensao2013, p. 5].

- O teste de recuperação de desastre não era anual. Pelo rodízio adotado, aquele sistema podia passar quatro anos sem ser testado.
- Ele não tinha a certificação de segurança do governo. O departamento concluiu que certificar custaria mais do que o risco justificava.
- O registro de auditoria não mostrava como as mudanças no sistema eram feitas.
- O pedido de aposentadoria feito pela internet era impresso, digitalizado e digitado de novo.

Nenhum item impedia o pagamento do mês. Todos crescem com o tempo, e o último mostra o jeito mais comum de conviver mal: uma porta digital na frente e uma pessoa digitando atrás.

Por isso, escolher conviver pede a sua própria lista, com data. Teste de recuperação feito neste ano. Acesso revisto. Mudança registrada. Regra escrita. Conviver com essa lista em dia é uma estratégia. Sem ela, é adiamento.

## Uma regra que ninguém explica pode ter de ser explicada
Há um motivo jurídico para resolver as regras órfãs. A lei brasileira de proteção de dados dá à pessoa o direito de pedir revisão de decisões tomadas só por tratamento automatizado que afetem os interesses dela [@lgpd, art. 20]. Um preço, uma negativa ou um bloqueio calculado de madrugada pode cair aí, conforme o caso.

Quando o pedido chega, "o sistema sempre fez assim" não responde. Alguém terá de dizer o critério. Se o critério está só no programa, a resposta depende de quem ainda o lê. A aula não dá parecer: leve a situação concreta à área jurídica. O ponto para a arquitetura é que escrever a regra tem valor **antes** e **independentemente** de qualquer troca.

## "Dinossauro", "risco humano" e outras palavras que atrapalham
Todos os relatórios deste assunto trazem uma frase sobre pessoas, e quase sempre como ameaça: faltam, custam, vão se aposentar. É verdade que rareiam. O GAO contou, em 2016, que o órgão de previdência dos Estados Unidos recontratava aposentados para manter seus sistemas em COBOL [@gao2016, p. 28]. No Brasil, a gerente que cuida do assunto no Serpro diz que há cada vez menos especialistas e que quem começa agora se interessa pouco [@serpro2026].

A mesma evidência permite outra leitura. Agnieszka Ciborowska e colegas ouviram 30 pessoas que trabalham com COBOL e 74 que trabalham com linguagens atuais. A experiência média era de 22,3 anos no primeiro grupo e de 9,8 no segundo. Diante de um defeito, os dois procuravam a causa de modo bastante parecido [@ciborowska2021, p. 5, 9]. A amostra é pequena e se formou por listas e fóruns da área. Ainda assim, ela não sustenta a ideia de um ofício à parte, feito por gente à parte. São profissionais experientes com ferramentas piores.

A história ajuda a desconfiar do desdém. Nathan Ensmenger mostra que, no fim dos anos 1960, programar era visto como um campo aberto a mulheres, e que observadores confiáveis da época estimavam a presença delas perto de 30% [@ensmenger2010, p. 116]. Muitos sistemas que hoje chamamos de legado foram escritos nesse período. Quem os trata como lixo está falando do trabalho de alguém.

Há ainda uma injustiça de desenho. O projeto pede a Otília que ensine tudo o que sabe a quem vai tornar o trabalho dela desnecessário. Se a oferta termina aí, o silêncio dela é razoável. Uma proposta decente diz antes:

- o que acontece com o emprego e o salário dela durante e depois da mudança;
- que o tempo de ensinar sai de outra tarefa, em vez de se somar ao plantão;
- que ela decide junto o que é regra e o que é acidente, com o nome registrado;
- que há um caminho de estudo pago, se ela quiser um.

A aula [aula:pessoachave] trata da dependência de poucas pessoas, e [aula:racional], de escolher sem despejar o custo em quem fica.

## Quando cada caminho é a pior escolha

| Caminho | Não escolha quando | O sinal que aparece antes |
|---|---|---|
| Conviver | A lei muda todo ano e cada mudança leva meses | A fila de pedidos só cresce |
| Mover | O problema é a regra, a tela ou o processo à mão | Ninguém sabe dizer o que melhora para quem usa |
| Converter | Não há como comparar com o antigo, ou a equipe nova não aceita o código | A proposta fala em cobertura e não fala em fronteira |
| Substituir | Ninguém consegue listar as regras, e o prazo é o de um contrato | O levantamento "vai sendo feito durante" |

A última linha encontra apoio em uma pesquisa-ação feita dentro de uma empresa de energia, discutida em [aula:racional]: as pessoas concordavam sobre o que o sistema novo devia ter e discordavam sobre o que o antigo **já fazia**.

# agora
## A ficha por peça, preenchida
A primeira passada pediu para separar telas, processos, cálculos e dados. Esta é a ficha da Seguradora Jequitibá, em uma página. Os números são inventados.

| Peça | O pior risco hoje | Camada que muda | Caminho | Como se prova | Quem sabe |
|---|---|---|---|---|---|
| Telas do atendimento | Paralisia: cada campo novo leva 3 meses | Nenhuma; ganha API na frente | Conviver | A tela nova mostra o mesmo que a antiga em 200 casos | Samira |
| Cálculo do preço | Resultado | Ambiente | Mover | Um ciclo real mais casos de fronteira | Otília |
| Processo da noite | Continuidade: um só agendador, sem suporte em 14 meses | Ambiente | Mover | Mesmos arquivos, mesma hora de fim | Otília e o plantão |
| Relatórios | Dinheiro: 60 por dia, uso desconhecido | Nenhuma | Desligar os sem leitor | Trinta dias sem reclamação, com cópia guardada | Ninguém sabe ao certo |
| Dados | Resultado: formato antigo dos números | Dados | Mover por último | Totais e contagem por tabela, todo dia | Fábia |

Três coisas para notar. A coluna "quem sabe" tem um "ninguém", e ele vale como achado. Um quinto caminho apareceu sem ser convidado: **desligar**. E o cálculo, a peça que todos queriam reescrever, é a que menos muda.

## Uma hora com quem cuida do sistema
Marque uma hora, com o convite dizendo para que serve e o que acontece depois com o trabalho dela. Leve estas perguntas e anote com as palavras da pessoa.

1. Conte a última vez que o sistema fez algo que surpreendeu alguém. O que era?
2. Que cliente, produto ou data tem tratamento só dele?
3. O que você confere de manhã antes de dizer que a noite correu bem?
4. O que as áreas fazem à mão porque o sistema não faz?
5. Que regra você acha errada e mantém mesmo assim? Quem pediu?
6. Se você ficasse três meses fora, o que quebraria primeiro?
7. Que parte você apagaria hoje sem medo? E qual ninguém deve tocar?
8. Quem mais sabe disso?

A quinta pergunta separa regra herdada de regra órfã. A sétima costuma surpreender, porque quem mantém um sistema antigo conhece o que nele já morreu. Devolva a anotação no dia seguinte para ela corrigir, e ponha o nome dela no documento, se ela quiser.

## A herdeira também tem o que perder
Aquela hora de conversa supõe que alguém vai receber o que foi dito. Falta ouvir essa pessoa. A ferrovia de carga desta cena é fictícia.

O programa que monta os trens decide que vagão pode ficar ao lado de qual. Teobaldo cuida dele há 27 anos e se aposenta em 30 de junho. Hoje é 3 de fevereiro: faltam **21 semanas**. São 64 regras de montagem, e 19 estão escritas. As outras 45 moram com ele.

Maiara tem três anos de casa e foi escolhida para aprender. O diretor, Romeu, anunciou na reunião: "é uma honra, e uma prova de confiança". Ela agradeceu. À noite, começou a responder mensagens de recrutadores.

### Quatro medos, e um só foi dito
**Romeu** disse o dele: um trem montado errado. Já tem a solução no bolso, recontratar Teobaldo como consultor por R\$ 18 mil mensais, durante um ano. São R\$ 216 mil, e ele dorme.

**Teobaldo** gostaria do contrato, e isso o constrange. Se ensinar tudo até junho, ninguém precisará dele em julho. Se ensinar devagar, vão dizer que escondeu. Ele não escolheu nenhuma das duas coisas; percebeu que o arranjo faz qualquer ritmo parecer interesse.

**Maiara** olha para Teobaldo e vê 27 anos sem poder mudar de área, porque ninguém mais sabia. Ela não despreza o sistema. Teme virar a próxima pessoa insubstituível, com o salário de quem está aprendendo.

**Cleonice**, chefe do plantão, soube que "cederia o Teobaldo duas horas por semana". Ninguém lhe disse quem atenderia o telefone nessas horas.

### Duas horas por semana não chegam a junho
Maiara cronometrou as três primeiras regras. Cada uma levou cerca de três horas dos dois, entre explicar, achar o caso real e escrever o teste. Para 45 regras são 135 horas.

| Ritmo | Quando termina |
|---|---|
| 2 horas por semana, o prometido | 68 semanas: maio do ano seguinte, com a mesa de Teobaldo vazia |
| 8 horas por semana | 17 semanas, com quatro de folga |

A segunda linha tem dono e preço. Oito horas de Teobaldo saem do plantão. E, para que ninguém herde sozinha, aprendem duas pessoas: Maiara e Adalberto, da operação de pátio, que conhece os vagões e não programa. Somadas, são 24 horas por semana, ou 408 em 17 semanas. O portal de consulta para clientes, prometido para maio, vai para agosto.

Romeu podia recusar. O contrato de consultoria custa mais dinheiro e não atrasa nada. É uma resposta razoável, com um defeito: em junho do ano que vem a pergunta volta igual, com Teobaldo um ano mais longe do sistema. Ele ficou com um meio-termo. O plano de 8 horas começa já, e o contrato encolhe para dez dias avulsos, usados quando Maiara e Adalberto chamarem.

Maiara pôs as condições dela por escrito, e Romeu assinou duas das três: rodízio em 18 meses, com a data e o nome de quem entra depois dela; e o trabalho reconhecido no cargo, e não só no discurso. A terceira, escolher a área seguinte, ele disse que não podia prometer. Ela aceitou, porque ouviu um "não" em vez de um "vamos ver".

### Nem tudo o que se perde é regra, e nem tudo o que se perde faz falta
Joe, Yoong e Patel entrevistaram 17 pessoas em cinco empresas pequenas e médias da Nova Zelândia sobre o que some quando um especialista experiente sai. Além do conhecimento do assunto, apareceram as relações de negócio, a memória da casa, o saber sobre processos e sobre quem decide [@joe2013]. É um estudo pequeno, e lemos o resumo. Ele corrige a planilha de Maiara: 45 regras não incluem **para quem Teobaldo liga** quando o pátio de Serra Funda diz que o vagão não existe. Ela acrescentou uma folha de telefones, e o motivo de cada um.

O contraponto vem de longe. Pierre Azoulay e colegas acompanharam o que houve em subáreas da biomedicina depois da morte prematura de 452 cientistas de destaque. As publicações de quem colaborava com eles caíram cerca de 21%. As de quem **não** colaborava subiram perto de 9% [@azoulay2019]. Gente de fora entrou com outras ideias. Ferrovia não é ciência: um erro na montagem descarrila um trem, e Teobaldo está vivo e atende o telefone. A pergunta que atravessa é boa mesmo assim: qual das 45 regras só existe porque ninguém ousou perguntar a Teobaldo? Ele, consultado, riu e riscou quatro.

::: exercicio Responda à honra
Você é Maiara. Escreva a resposta a "é uma honra", em até seis frases. Você quer aprender o sistema e não quer ficar presa a ele. Teobaldo vai ler a mensagem.
:::
::: solucao
Uma versão: "Romeu, quero fazer isto, e quero fazer direito. No ritmo de duas horas por semana, terminamos em maio do ano que vem; com oito, terminamos antes de Teobaldo sair. Peço três coisas: as oito horas dele fora do plantão, combinadas com Cleonice; uma segunda pessoa aprendendo comigo; e uma data, em até 18 meses, para eu passar isto adiante. Ele fez este trabalho por 27 anos sem ninguém ao lado, e não quero que a empresa repita isso com ele nem comigo. O que disso você pode decidir nesta semana? Se algo não for possível, prefiro saber agora."

**Correção, de 0 a 5.** Aceita ou recusa com clareza (1). Traz a conta das semanas (1). Pede condições que protegem a empresa também, e não só ela (1). Trata Teobaldo com respeito, sem usá-lo como aviso do que não quer ser (1). Pede uma resposta com data e admite ouvir não (1). Ameaçar com a proposta de outra empresa, sem intenção de sair, tira um ponto.
:::

**Um degrau acima.** Uma principal conta, para cada sistema antigo, quantas pessoas sabem e qual foi a última a sair **por vontade própria** para outra área. Romeu tem uma lembrança a fazer. Teobaldo pediu um ajudante em três orçamentos seguidos. Foram três cortes, cada um justificado, e ele assinou os três. A pressa de fevereiro é a soma deles. O risco nunca foi a aposentadoria, que tinha data conhecida havia décadas.

## Exercícios
::: exercicio 1. Que caminho é este?
Diga se cada proposta é conviver, mover, converter ou substituir, e que camada muda. (a) "Vamos recompilar os programas em servidores comuns." (b) "Uma ferramenta gera Java a partir do COBOL." (c) "O aplicativo novo chama o mainframe por uma API." (d) "Compramos um sistema de seguros pronto e adaptamos os produtos a ele."
:::

::: solucao
(a) **Mover**: mudam máquina e ambiente; o texto fica. (b) **Converter**: muda também o texto; a regra é promessa. (c) **Conviver**: nada muda no antigo, e nasce uma camada nova. A carga do mainframe não cai, e pode subir. (d) **Substituir**: a regra passa a ser a do pacote. "Adaptar os produtos" quer dizer que alguns preços vão mudar, e isso precisa ser dito aos clientes.
:::

::: exercicio 2. Escolha os casos
O campo de dias de atraso tem três dígitos. A multa é de 2% e entra só a partir do 31º dia. O valor final é cortado em centavos. Escreva oito casos de teste que valham mais do que oitocentos sorteados.
:::

::: solucao
Uma resposta boa cobre cada fronteira pelos dois lados: atraso de 30 e de 31 dias (a regra muda aí); 0 dias; 999 e 1.000 dias (o campo estoura aí); um valor cuja multa termine com 4 na terceira casa e outro com 5, para separar corte de arredondamento; e um valor vazio ou negativo.

Para o par do arredondamento, procure valores cuja multa de 2% sobre: 10,20 × 0,02 = 0,204 e 10,25 × 0,02 = 0,205. No primeiro, cortar e arredondar dão 0,20. No segundo, 0,20 e 0,21. Oitocentos casos sorteados com atrasos comuns, de 1 a 90 dias, nunca visitariam o milésimo dia.
:::

::: exercicio 3. A peça que não economiza
No contrato de pico, a carga da noite é de 80 unidades por quatro horas seguidas. A do dia nunca passa de 60. A diretoria quer mover metade da carga do dia "para cortar a conta pela metade". Quanto cai? E se a noite cair para 50?
:::

::: solucao
A conta segue o pico, que é 80 e vem da noite. A carga do dia não consome nada na janela de pico, e pelo teorema a queda é **zero**.

Se a noite cair para 50, o pico passa a ser o do dia, 60. A conta cai de 80 para 60, isto é, 25%, e não 37,5%, porque outra janela assumiu o lugar. Depois disso, mover carga do dia passa a render. A ordem é noite primeiro, dia depois.
:::

::: exercicio 4. Prove
Considere o arredondamento **ao par**: quando a sobra é exatamente metade, vai-se para o centavo par. Mostre que a diferença entre ele e o corte também nunca é negativa. Depois compare com o arredondamento comum: em que casos os dois diferem, e para que lado?
:::

::: solucao
Escreva $v = n + f$ centavos, com $0 \le f < 1$. O corte dá $n$. O arredondamento ao par dá $n$ se $f < \tfrac12$; $n+1$ se $f > \tfrac12$; e, em $f = \tfrac12$, o par entre $n$ e $n+1$. Nos três casos o resultado é $n$ ou $n+1$, e a diferença para $n$ é $0$ ou $1$. Nunca é negativa. ∎

O arredondamento comum dá sempre $n+1$ em $f = \tfrac12$. Os dois diferem só quando $f = \tfrac12$ e $n$ é par, e aí o comum dá um centavo **a mais**. A troca de um pelo outro também tem um lado só. É mais rara e, por isso, mais fácil de passar despercebida: na folha do caso, 10,005 vira 10,01 em um e 10,00 no outro.
:::

::: exercicio 5. Leia o gráfico de quem vende
Uma apresentação da IBM diz: "em 96% dos casos de saída do mainframe, os clientes acabam gastando mais". Na mesma página está escrito que são 97 estudos de custo feitos pela equipe da empresa entre 2007 e 2011 [@ibmeagle2013, p. 5]. O que a frase pode e o que não pode dizer?
:::

::: solucao
São **estudos de custo** feitos para ajudar a escolher, e não medições de quem saiu. "Acabam gastando" sugere um resultado observado que a nota não sustenta.

A amostra é de clientes que a empresa atendeu, em análises gratuitas dela mesma, entre 2007 e 2011. Não representa quem saiu sem chamar a IBM, nem os preços de hoje.

O que a frase pode dizer: para quem conta tudo, incluindo licenças, energia e ambientes de teste, o resultado muitas vezes se inverte. A pergunta útil para o seu caso é quais linhas da conta estão faltando, e em que lado.
:::

::: exercicio 6. Zero erros em mil
A equipe comparou mil contas sorteadas e não achou diferença. Conclui que menos de uma conta em mil difere. Está certo? E o que muda se as contas forem de um mês sem nenhum contrato vencido?
:::

::: solucao
Não. Com zero erros em $n$ sorteios independentes, o limite de 95% de confiança é perto de $3/n$. Aqui, até 3 contas em mil ainda são compatíveis com o que se viu. A dedução está em [aula:saida]. Para afirmar "menos de uma em mil", seriam precisas umas três mil.

A segunda parte é pior. O sorteio vale para a população sorteada. Se ela não tem contrato vencido, o teste não diz **nada** sobre essa regra, com mil contas ou com um milhão. Some casos construídos para as situações que o mês não trouxe.
:::

## Um caso de qualificação: a previdência de Serra Branca
::: exercicio 7. Recomende e defenda
A previdência dos servidores do estado de Serra Branca, fictícia, calcula 90 mil aposentadorias em um mainframe. O que se sabe:

- O contrato vence em 24 meses. O fornecedor oferece renovar por cinco anos, com 30% de desconto.
- A despesa com o ambiente é de 9 milhões por ano, 3% do custo total do órgão.
- Uma reforma muda as regras de cálculo em 14 meses. No sistema atual, a última mudança desse porte levou 11.
- Quatro pessoas conhecem o cálculo. Duas podem se aposentar em um ano e meio.
- Uma empresa propõe converter tudo em 10 meses, por 12 milhões, com "95% de cobertura de testes".
- Outra propõe um sistema novo em 30 meses, por 40 milhões.
- No ano passado, 1.100 pessoas entraram na justiça por valor errado. Ninguém sabe quantas têm razão.

Recomende, com um caminho por peça, o que fica para depois, o que faria você mudar de ideia e a frase que você diria às quatro pessoas.
:::

::: solucao Uma resposta defensável, comentada
**O fato que manda é a reforma**, e não o contrato. Em 14 meses a regra muda, por lei, onde quer que o sistema esteja. A última mudança levou 11, e a folga é de 3. Converter em 10 meses ao mesmo tempo colocaria duas equipes sobre o mesmo programa: a que traduz persegue um alvo em movimento, e quem conhece o cálculo é requisitado pelos dois lados.

**Recomendação.** Fazer a reforma no sistema atual. Negociar renovação curta, de 24 a 30 meses, e tratar o desconto de cinco anos com desconfiança: 30% de 9 milhões são 2,7 milhões por ano, menos de 1% do custo do órgão. Começar já, e pagar bem, a escrita das regras com as quatro pessoas, usando a reforma como ocasião. As telas ganham uma camada nova. A conversão do cálculo fica para depois da reforma, com as regras escritas e casos de fronteira prontos.

**As ações na justiça entram na primeira semana.** Podem ser erro de cálculo, regra controvertida ou processo à mão. Uma amostra de cem, recalculada por uma pessoa especialista, diz qual. Se o cálculo atual está errado, "igual ao antigo" deixa de ser meta. Copiar com fidelidade seria converter o erro.

**"95% de cobertura" não responde** se o teste acharia um centavo. Peça à empresa que plante 30 defeitos, dez deles de arredondamento e de data, e mostre quantos encontra.

**O que mudaria a recomendação.** O fornecedor recusar prazo curto; as duas pessoas anunciarem a saída antes da reforma; ou a amostra mostrar que o cálculo erra muito. No último caso, substituir o cálculo sobe na lista.

**A frase.** "Vamos escrever com vocês o que o sistema decide e por quê. O tempo sai do plantão, o nome de vocês fica no documento, e o que acontece com o cargo de cada um depois está nesta folha, assinada."

**Outra resposta defensável** renova por cinco anos com cláusula de saída sem multa a partir do terceiro. Ganha desconto e tempo. Perde pressão para sair, e precisa dizer o que substituirá essa pressão.

**Como corrigir** (10 pontos): enxerga o conflito entre a reforma e a conversão (3); separa caminhos por peça (2); trata as ações como evidência sobre a regra (2); questiona a cobertura com um pedido verificável (1); trata as pessoas como parte da decisão (1); diz o que o faria mudar (1). Uma resposta que só compara os três orçamentos fica abaixo de 4.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Que parte das regras de um programa antigo tem motivo conhecido?

**Método.** Escolha um programa de cálculo de 500 a 2.000 linhas. Liste as decisões que ele toma: cada condição, limite, corte e exceção. Para cada uma, procure o motivo em documento, lei ou contrato, e depois com duas pessoas ouvidas em separado. Classifique em declarada, herdada ou órfã.

**Resultado.** A proporção de cada classe, e a concordância entre as duas pessoas. Compare com o que um assistente de inteligência artificial responde ao ler só o código, contando quantas vezes ele **inventa** um motivo.

**Ameaças.** Um programa não representa os outros. Quem é ouvido pode reconstruir um motivo plausível de boa-fé. Por isso, peça sempre um segundo sinal: um e-mail, uma data, um nome.

**Tamanho.** Uma pessoa, de quatro a seis semanas. O levantamento serve ao sistema mesmo que o estudo não saia.

## Para a segunda-feira
1. Escolha **um** programa que calcula dinheiro e pergunte quem sabe explicá-lo.
2. Procure nele um valor que termine em 5 na terceira casa e veja o que acontece.
3. Pergunte a quem atende o que se faz à mão em volta dele.
4. Peça a curva de uso do mês, hora a hora, e a cláusula do preço.
5. Escreva, em três linhas, por que o sistema está onde está e quem decidiu.

# lembrar
## O que está firme, o que é indício e o que é opinião
| Afirmação | Força | De onde vem |
|---|---|---|
| A máquina costuma ser mais nova que o programa | Firme, para o governo dos Estados Unidos | Dois relatórios do GAO |
| Um sistema antigo pode calcular certo e falhar em mudar | Firme | Dois casos de auditoria e um estudo econômico |
| Provar igualdade toma a maior parte de uma conversão | Indício forte | Um caso descrito por quem o conduziu |
| Testes com boa cobertura podem não ver o arredondamento | Indício forte | Um programa, um estudo sem revisão |
| Sair do mainframe economiza | Em disputa | Números de quem vende os dois lados |
| Ouvir as pessoas antes de escolher o caminho | Opinião da aula | Raciocínio a partir dos casos |

## Um debate vivo: a inteligência artificial muda a escolha?
::: debate Converter ficou barato, então converta?
**A favor.** Ler milhões de linhas era a parte cara. Com 93% de acerto na extração de regras e 70% menos esforço para documentar [@kalohia2026, p. 47, 48], o levantamento que levava meses cabe em semanas. O fornecedor cobra pouco ou nada pela ferramenta. O caminho que era recusado por prazo volta para a mesa.

**Contra.** O custo que caiu foi o de **escrever**. O de provar continua. No jornal, o teste levou de 70% a 80% do tempo [@demarco2018, p. 3], e a fatia que a máquina barateou era a outra. Com 984 regras no conjunto de referência do estudo, 7% de erro são quase 70 regras, e ninguém sabe de antemão quais.

**O que separa os dois lados** é uma pergunta sobre o seu sistema: existe um jeito automático de dizer se o resultado está certo? Onde existe, a máquina que escreve rápido ajuda muito. Onde não existe, ela produz mais depressa algo que ninguém consegue aprovar.
:::

A leitura da aula é que a inteligência artificial deixa mais barato **entender** antes de decidir. Usá-la primeiro para escrever as regras, e só depois para traduzir o código, serve aos quatro caminhos, inclusive ao de ficar.

## Problemas em aberto, e como investigar
::: aberto Quantos defeitos de fronteira um mês de dados reais deixa passar?
**Por que está aberto.** O estudo de 2026 mediu casos fabricados, e não dados de produção [@ferenczi2026, p. 7].
**Método.** Pegar um programa de cálculo que já existe em duas versões. Plantar defeitos de arredondamento, estouro e sinal. Rodar com um mês real e com casos de fronteira, e comparar o que cada conjunto acha.
**Ameaça.** Defeito plantado não é defeito cometido. Vale repetir com defeitos históricos do próprio sistema.
:::

::: aberto Quanto custa ficar?
**Por que está aberto.** Os relatórios somam manutenção e não estimam a mudança que deixou de ser feita. A auditoria australiana registrou que o órgão não conseguia separar o custo por parte do sistema [@anao2020, p. 32].
**Método.** Seguir por um ano a fila de pedidos de mudança em um sistema antigo e em um trocado, da data do pedido à data em produção, com o valor atribuído por quem pediu.
**Ameaça.** Quem tem sistema novo pede coisas diferentes.
:::

::: aberto O que acontece com as pessoas depois?
**Por que está aberto.** Não encontramos, nesta busca, estudo que acompanhasse a carreira de quem mantinha o mainframe depois da saída.
**Método.** Entrevistas com quem passou por uma troca há mais de dois anos, nos três papéis: quem ficou, quem mudou de tecnologia e quem saiu.
**Ameaça.** Quem saiu mal é mais difícil de achar.
:::

## O que faria esta aula mudar de conselho
Um conjunto de migrações com custo medido antes e depois, por gente sem produto para vender, mudaria a tabela de riscos. Um método que provasse equivalência de programas inteiros, com arquivos, ordem e tempo, tiraria da conversão a maior parte do prazo. E uma mudança de contrato que cobrasse pelo consumo somado, e não pelo pico, inverteria a ordem de saída das peças.

## Se você guardar quatro frases
- Pergunte que **camada** muda; cada uma traz uma prova.
- Ficar também é uma decisão, e precisa de data e de assinatura.
- Teste a fronteira de propósito, porque o caso comum não a visita.
- A regra que ninguém escreveu mora em uma pessoa. Comece por ela, e com respeito.
