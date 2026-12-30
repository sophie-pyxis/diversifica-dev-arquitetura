# ideia
## Uma regra que acorda sozinha
Flow, gatilho e validação têm a mesma forma por baixo: **quando** algo acontece, **se** uma condição vale, **faça** isto. Bancos de dados com regras assim são estudados desde os anos 1980, com o nome de bancos ativos. A vantagem é não depender de alguém lembrar. O preço está no nome: ninguém chama a regra. Quem lê o programa que salvou a oportunidade não vê, ali, o que mais vai rodar.

Quando duas regras acordam com o mesmo evento, alguém precisa decidir quem vai primeiro. Cada produto decide de um jeito.

| Onde | Quem escolhe a ordem entre duas regras do mesmo evento |
|---|---|
| norma do SQL, segundo o manual do PostgreSQL | a data de criação [@pgtrigger] |
| PostgreSQL 19 | a ordem alfabética do nome [@pgtrigger] |
| gatilhos em Apex, versão 68.0 | ninguém: a ordem não é garantida [@sfapex, p. 282] |
| tipos diferentes de peça na Salesforce, versão 68.0 | a lista publicada, com 20 passos [@sfapex, p. 280-282] |

A segunda linha parece estranha e é honesta: renomear um gatilho pode mudar um preço, mas qualquer pessoa consegue prever quando. A terceira é a que derrubou a livraria Farol na primeira passada.

## "Funciona" esconde três perguntas
Em 1992, Alexander Aiken, Jennifer Widom e Joseph Hellerstein separaram o que se pode perguntar sobre um conjunto de regras, e mostraram como conferir cada coisa sem executar [@aiken1992].

::: definicao Três garantias
Um conjunto de regras **termina** quando, para qualquer estado inicial, chega uma hora em que nenhuma regra tem mais o que fazer. É **confluente** quando, para cada estado inicial, o estado final é o mesmo em qualquer ordem permitida. E é **observavelmente determinístico** quando a sequência do que se vê de fora, como e-mails e mensagens, também é sempre a mesma.
:::

As três são independentes. Duas regras podem terminar sempre e deixar valores diferentes: foi a Farol. Podem deixar o mesmo valor e mandar os e-mails em outra ordem. Um teste com uma oportunidade só não responde a nenhuma das três, porque vê uma ordem e um estado inicial.

O problema tem história no Brasil. Uma dissertação da USP, de 1999, parte da queixa que Lúcia fez na livraria: quem desenvolve não consegue ter uma visão global das regras que já existem, e assim não sabe se o conjunto é confluente. A proposta era escrever as regras em **tabelas de decisão** [@furtado1999]. Vinte e sete anos depois, a página única com todas as automações do objeto continua sendo o melhor primeiro passo.

## "Flow ou Apex?" são duas perguntas, e elas se confundem
A primeira é sobre **quando agir**: antes ou depois de gravar, neste registro ou em outro. Flow e Apex têm lugar nos dois momentos. A segunda é sobre **quem escreve e quem conserta**. Trocar a ferramenta não resolve a primeira: um erro de ordem em blocos continua sendo erro de ordem em programa.

O guia da Salesforce para arquitetos, que lemos no site em 30/12/2026, acrescenta uma terceira recomendação: escolher **uma porta de entrada por objeto**, Flow ou gatilho, e evitar as duas juntas. Ele não está na lista de obras desta aula, porque o site recusou a nossa conferência automática do endereço.

Ficam para outras aulas os limites de cada transação, em [aula:sflimites], o caminho do teste à produção, em [aula:sfambientes], e quem pode ver o registro que a automação mexeu, em [aula:sfacesso].

# imagine
## O que o forno explica e onde ele engana
A padaria acerta no ponto principal: antes do forno, mudar a massa custa pouco; depois, só dá para embrulhar e avisar. Acerta também em outra coisa: quem confere o peso vê a massa como ela chegou, e não como foi pedida.

Em três pontos, a comparação falha.

- **O pão assado não volta. O registro volta.** "Gravado" ainda não é "confirmado". Se algo falhar até o passo 19 da lista, tudo é desfeito, inclusive a tarefa do depósito. O forno de verdade é a confirmação.
- **A padaria tem uma massa por vez. A carga tem duzentas.** Se uma sai ruim, a plataforma pode tirar essa do tabuleiro e **assar as outras de novo, desde o começo**. As mãos que já trabalharam trabalham outra vez. Um defeito inteiro da parte "Quebre de propósito" mora aí.
- **Na padaria, as pessoas conversam.** Quem recheia avisa quem pesa. Automações não se avisam. A única conversa entre elas é o valor que uma deixou no campo e a outra encontrou.

# preveja
## A pergunta para a frente e a pergunta para trás
"Se eu salvar isto, o que acontece?" é uma pergunta **para a frente**. "Este valor está errado; o que o causou?" é **para trás**. Nara fez a segunda, e é ela que toma a tarde.

Um experimento britânico de 2001 mediu a diferença em programas desenhados como caixas ligadas por setas. Sessenta estudantes de primeiro ano responderam aos dois tipos de pergunta. Seguir o desenho para trás demorou mais em **todos** os arranjos testados, com setas ou com linhas simples [@chattratichart2001, p. 5-6]. Em um programa curto, que cabia na tela, a diferença não apareceu nos desenhos [@chattratichart2001, p. 5]. São iniciantes lendo desenhos artificiais. Ainda assim, o recado combina com a experiência de quem dá suporte: um Flow mostra bem o caminho de ida e ajuda menos quando você chega pelo fim.

O que fazer com isso? Guardar a pista de volta. Um campo "última automação que mudou o desconto", preenchido por quem muda, transforma uma pergunta para trás em uma leitura.

## Quando a ordem não está escrita, a gente inventa uma
Pesquisadores de Chicago e de Brown mostraram regras do tipo "se isto, então aquilo" a 153 pessoas e perguntaram o que ia acontecer. Quando duas regras disparavam ao mesmo tempo e nada dizia qual vinha primeiro, a resposta certa era "depende". Acertaram **22,4%**. Com regras sem essa ambiguidade, 83,6%. Das que erraram, metade supôs a ordem que lhe pareceu natural [@brackenbury2019, p. 8].

Saber programar ajudou um pouco. Quem programava acertava mais e tinha **menos** confiança na própria resposta [@brackenbury2019, p. 9]. As regras eram de casa automatizada, as pessoas foram recrutadas em uma plataforma de tarefas pagas, e elas liam regras prontas em vez de escrever. O que se leva para a livraria é modesto: "é óbvio que o desconto vem antes" é uma frase que merece ser escrita, porque para a outra pessoa o óbvio é o contrário.

## "Desenho é mais claro que código"
Depende da pergunta. Uma revisão de estudos, assinada por quatro pesquisadores da área, conta que fluxogramas ajudaram a entender condições aninhadas, e que nenhum estudo achou vantagem deles no trabalho de programar como um todo [@blackwell2001, p. 3]. Em um experimento com uma linguagem visual muito usada em laboratórios, entender a versão desenhada levou o **dobro** do tempo da versão em texto [@blackwell2001, p. 4]. A explicação preferida dos autores não é "imagem é pior". É treino: há um jeito de ler e de arrumar um desenho, e quase ninguém o ensina.

Então, se a sua empresa escolheu Flow para que vendas consiga ler, teste a leitura. Mostre um Flow a Nara e peça que ela diga o que acontece com 6.000 reais. Dez minutos valem mais do que a promessa do produto.

# rodar
## A mesma troca de ordem dá 450 a mais ou 50 a menos
A primeira passada mostrou dois gatilhos e uma venda de 6.000. A tentação é concluir que uma das ordens "dá mais desconto". Rode com outros valores antes de levar isso a uma reunião.

```python rodar
from itertools import permutations


def desconto(v):
    return v * 90 // 100


def vale(v):
    return v - 500 if v >= 6000 else v


def finais(regras, inicio):
    saida = {}
    for ordem in permutations(regras):
        v = inicio
        for regra in ordem:
            v = regra(v)
        nomes = " > ".join(r.__name__ for r in ordem)
        saida[nomes] = v
    return saida


for inicio in (5000, 6000, 6600, 6700, 7000):
    r = finais([desconto, vale], inicio)
    a, b = r["desconto > vale"], r["vale > desconto"]
    print(inicio, a, b, "diferença", a - b)
```

Até 6.000, exclusive, a ordem não importa. De 6.000 a 6.666, começar pelo desconto deixa o preço 450 **maior**. A partir daí, começar pelo desconto deixa o preço 50 **menor**. O sinal virou.

A conta explica. Seja $v$ o valor. Com o vale primeiro, $v \ge 6000$ dá $0{,}9(v - 500) = 0{,}9v - 450$. Com o desconto primeiro, o vale só entra se $0{,}9v \ge 6000$, ou seja, a partir de $6.666{,}67$. Abaixo disso sobra $0{,}9v$, que é 450 a mais. Acima, $0{,}9v - 500$, que é 50 a menos.

```svg alt="Gráfico em degraus: diferença zero até 6.000, mais 450 de 6.000 a 6.667 e menos 50 depois" legenda="Acima da linha, começar pelo desconto deixa o preço mais alto. Abaixo, mais baixo. O sinal vira em 6.667."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">desconto primeiro, comparado com vale primeiro</text><path d="M50 150H384" stroke="#475569" stroke-width="2"/><path d="M50 150H149" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/><path d="M149 51H259" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><path d="M259 161H380" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><path d="M149 44V182" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M259 44V182" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><text x="99.5" y="138.0" font-size="15" fill="#c3cedb" text-anchor="middle" font-weight="400">igual</text><text x="203.94500000000002" y="75.0" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+450</text><text x="319.445" y="187.0" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">−50</text><text x="44" y="155.0" font-size="15" fill="#a9b7c6" text-anchor="end" font-weight="400">0</text><text x="149.0" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">6.000</text><text x="259.00055" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">6.667</text><text x="200" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">valor da venda, em reais</text></svg>
```

Dois cuidados saem daqui. Quem testou só com 6.000 diria ao financeiro que a ordem escolhida protege a margem, e estaria errado para toda venda maior. E "primeiro o desconto, depois o vale" é uma **política comercial**: ela decide quanto uma escola grande paga. Não deveria sair de uma conversa entre quem programa.

## Quais pares precisam de conversa?
Com cinco automações, são 10 pares. Com 20, são 190. Ninguém discute 190 pares. Dá para descartar quase todos sem rodar nada, olhando **o que cada uma lê e o que cada uma grava**.

::: teorema Quem não mexe no que a outra usa pode trocar de lugar
Seja cada automação uma função que lê os campos de um conjunto $L$, muda só os campos de um conjunto $G$, e cujo resultado depende só do que leu. Se $G_1$ não tem campo em comum com $L_2 \cup G_2$, e $G_2$ não tem campo em comum com $L_1 \cup G_1$, então rodar 1 e depois 2 dá o mesmo que rodar 2 e depois 1.
:::

::: demonstracao
Compare campo a campo. Um campo de $G_1$ não está em $G_2$, então só a automação 1 o grava. Ela lê $L_1$, em que a automação 2 não mexe, e por isso grava o mesmo valor nas duas ordens. O mesmo vale, trocando os papéis, para um campo de $G_2$. Um campo fora de $G_1$ e de $G_2$ ninguém muda. Todos os campos terminam iguais.
:::

O programa aplica o teorema à folha da livraria, com uma peça a mais: o vale de um fornecedor.

```python rodar
from itertools import combinations

folha = {
    "Flow desconto": ({"valor", "desconto"}, {"desconto"}),
    "Gatilho valor": ({"valor", "desconto"}, {"final"}),
    "Flow região": ({"cep"}, {"região"}),
    "Regra mínimo": ({"final", "aprovador"}, set()),
    "Fornecedor vale": ({"valor", "final"}, {"final"}),
}


def disputa(a, b):
    (le_a, grava_a), (le_b, grava_b) = a, b
    return sorted(grava_a & (le_b | grava_b) | grava_b & (le_a | grava_a))


livres = 0
for x, y in combinations(folha, 2):
    campos = disputa(folha[x], folha[y])
    if campos:
        print(f"{x} / {y}: {', '.join(campos)}")
    else:
        livres += 1
print("pares sem disputa:", livres)
```

De 10 pares, 6 estão livres. Sobraram 4, e cada linha diz **por causa de qual campo**. É a pauta da reunião, já escrita.

```svg alt="Cinco automações; quatro ligações com o nome do campo disputado; a da região não tem ligação" legenda="Cada linha liga duas peças que brigam por um campo, escrito ao lado. Quem não tem linha pode rodar em qualquer posição."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M80 60L200 140" stroke="#f472b6" stroke-width="2.5"/><path d="M200 140L88 236" stroke="#f472b6" stroke-width="2.5"/><path d="M200 140L306 236" stroke="#f472b6" stroke-width="2.5"/><path d="M88 236L306 236" stroke="#f472b6" stroke-width="2.5"/><text x="92" y="108" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">desconto</text><text x="108" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><text x="294" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><text x="200" y="229" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><rect x="11.0" y="41" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="80" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Flow desconto</text><rect x="131.0" y="121" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="200" y="145" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Gatilho valor</text><rect x="19.0" y="217" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="88" y="241" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Regra mínimo</text><rect x="258.0" y="217" width="96" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="306" y="241" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Vale</text><rect x="253.0" y="41" width="138" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="322" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Flow região</text><text x="322" y="98" font-size="15" fill="#34d399" text-anchor="middle" font-weight="400">sozinha</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">4 linhas, 4 conversas</text></svg>
```

::: limite O que a folha não vê
O teste é prudente: aponta disputa possível, e não defeito. "Flow desconto" e "Gatilho valor" disputam o desconto, e a ordem publicada já resolve o par. Ele também depende de a folha dizer a verdade. Uma automação que lê o campo por um caminho indireto, como uma fórmula, ou que grava em outro objeto que grava de volta, precisa entrar com essas leituras e gravações. E a condição que liga a automação conta como leitura.
:::

Elena Baralis e Jennifer Widom refinaram essa ideia em 1994. Em vez de só comparar nomes de campos, o método delas olha as **condições**: uma regra que mexe em contas abaixo de 500 e outra que mexe em contas acima de 5.000 usam o mesmo campo e nunca se encontram [@baralis1994, p. 485]. Se a sua folha apontar disputas demais, esse é o próximo passo.

# linhas
## A lista de 20 passos, dobrada em seis
A documentação da versão 68.0 lista 20 passos [@sfapex, p. 280-282]. Decorar não ajuda. Agrupar, sim.

| Passos | O que acontece | A pergunta que você faz aqui |
|---|---|---|
| 1 e 2 | carrega o registro antigo e põe os valores novos por cima | quem salvou: uma tela, um programa, uma carga? |
| 3 e 4 | Flows antes de salvar; depois gatilhos antes de salvar | dois deles gravam o mesmo campo? |
| 5 e 6 | validações; depois regras de duplicidade | elas julgam o valor digitado ou o valor deixado? |
| 7 | grava, sem confirmar | |
| 8 a 18 | gatilhos depois de salvar, atribuição, regras antigas de *workflow*, Flows depois de salvar, somas nos registros acima, compartilhamento | quem aqui grava de novo e recomeça a fila? |
| 19 e 20 | confirma; só então saem e-mails e tarefas assíncronas | o que não pode ser desfeito está mesmo depois do 19? |

A lista muda com a versão. O mesmo manual avisa que, até a versão 53.0 da API, os Flows depois de salvar rodavam em outra posição [@sfapex, p. 282]. Um texto antigo pode estar certo para a época e errado para você.

## O passo 11 abre uma porta depois da portaria
As regras antigas de *workflow* podem mudar um campo no passo 11. O manual conta o que roda de novo depois disso: a gravação, as verificações do sistema e os gatilhos de alteração, **uma** vez. E conta o que não roda: as validações personalizadas, os Flows e as regras de duplicidade [@sfapex, p. 281].

Pense na regra do Rubem, que recusa desconto acima de 10% sem aprovação. Ela olha no passo 5. Se uma regra de *workflow* esquecida puser 15% no passo 11, o registro é gravado com um valor que a validação teria recusado. Ninguém burlou nada. A portaria fica no quinto andar, e alguém entrou pelo décimo primeiro. Se a sua empresa ainda tem *workflow* ativo, comece o inventário por ele.

## Recomeçar não é repetir tudo
Quando uma automação grava de novo o próprio registro, a fila recomeça. Só que uma nota curta do manual diz que, nessa **gravação recursiva**, os passos 9 a 17 são pulados [@sfapex, p. 280]. O passo 14 está no meio: os Flows depois de salvar. Quem conta com um deles para reagir à segunda mudança pode ficar sem a reação. É mais um motivo para mexer no próprio registro **antes** de salvar, quando não há segunda volta.

## Comparar aos pares é suficiente?
A folha compara duas automações por vez. Com três ou mais, a ordem entre todas ainda poderia pregar uma peça?

::: teorema Se todos os pares trocam, todas as ordens dão no mesmo
Sejam $f_1, \dots, f_n$ automações que rodam uma vez cada. Se, para todo par e todo estado, rodar $f_i$ e depois $f_j$ dá o mesmo que rodar $f_j$ e depois $f_i$, então as $n!$ ordens levam ao mesmo estado final.
:::

::: demonstracao
Tome uma ordem qualquer. Se há duas vizinhas fora da posição que você quer, troque-as. O que rodou antes delas não mudou, então elas partem do mesmo estado. Como o par troca, as duas deixam o mesmo estado que deixavam. O que roda depois também parte do mesmo lugar. Logo, o estado final não mudou. Trocando vizinhas, como quem ordena cartas na mão, se chega de qualquer ordem a qualquer outra em um número finito de passos. Todas têm o mesmo final.
:::

É a versão simples do resultado de Baralis e Widom, que vale também para regras que acordam outras regras [@baralis1994, p. 484]. Elas exigem mais: que uma regra não ligue nem desligue a outra. E são francas sobre o alcance: a condição é **suficiente**, e parece forte demais, mas não há como afrouxá-la sem dar às regras uma **prioridade**.

A volta não vale. Três automações podem dar sempre no mesmo final com um par que não troca. Imagine uma que dobra o desconto, outra que o eleva ao quadrado e uma terceira que o zera. Dobrar e elevar não trocam: 3 vira 36 ou 18. Mas depois do zero tudo continua zero, e antes dele nada importa. As seis ordens dão zero. A folha apontaria uma disputa que, naquele conjunto, não faz diferença.

Repare no que isso diz sobre o conserto da Farol. Os dois gatilhos **nunca** vão trocar de lugar sem mudar o preço: é aritmética. Pôr as regras em uma ordem escrita não os tornou compatíveis. Tornou a escolha visível, com nome e data. A prioridade é a decisão que faltava.

# quebre
## A bandeira que funciona até o dia da carga
A Maré segue o plano da primeira passada: um gatilho em Apex reserva livros. Para que ele não rode duas vezes na mesma gravação, Ivana usa um truque conhecido, uma variável que começa em "ainda não rodei" e muda depois da primeira vez. O manual mostra a possibilidade: variáveis assim valem para a transação inteira e podem dizer a um gatilho a hora de sair [@sfapex, p. 70].

Passa em todos os testes. Aí chega um arquivo com um registro ruim no meio.

O manual descreve o que a plataforma faz quando a carga aceita **sucesso parcial**. Ela tenta todos. Se alguns falham, separa esses e tenta **de novo** com os bons, até três vezes no total. Os gatilhos rodam outra vez [@sfapex, p. 168]. E a variável não volta ao valor inicial [@sfapex, p. 282]. O programa abaixo imita só isso.

```python rodar
def salvar(lote, trava):
    memoria = {"rodou": False}
    pendentes = list(lote)
    for tentativa in (1, 2, 3):
        reservas = {}
        ruins = [r for r in pendentes if r["novo"] == 0]
        if trava == "bandeira":
            agir = not memoria["rodou"]
            memoria["rodou"] = True
            escolhidos = pendentes if agir else []
        else:
            escolhidos = [r for r in pendentes if r["novo"] != r["antigo"]]
        for r in escolhidos:
            reservas[r["id"]] = r["novo"]
        if not ruins:
            return tentativa, len(pendentes), reservas
        pendentes = [r for r in pendentes if r not in ruins]


lote = [
    {"id": 1, "antigo": 0, "novo": 30},
    {"id": 2, "antigo": 0, "novo": 0},
    {"id": 3, "antigo": 0, "novo": 50},
]
for trava in ("bandeira", "comparar"):
    vez, gravados, reservas = salvar(lote, trava)
    print(f"{trava}: tentativa {vez}, {gravados} gravados, reservas {reservas}")
```

Com a bandeira, dois registros foram gravados e **nenhum** livro foi reservado. Siga a sequência. Na primeira tentativa, o gatilho reservou e levantou a bandeira. O registro ruim derrubou a tentativa, e as reservas foram desfeitas. Na segunda, o gatilho viu a bandeira e saiu. A gravação deu certo.

```svg alt="Duas tentativas lado a lado; na primeira a reserva é feita e desfeita; na segunda nada é reservado; uma faixa amarela, a bandeira, atravessa as duas" legenda="O que foi gravado volta atrás entre as tentativas. A variável, em amarelo, não volta. É ela que cala o gatilho na segunda."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="136" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">tentativa 1</text><text x="300" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">tentativa 2</text><path d="M218 12V154" stroke="#475569" stroke-width="2" stroke-dasharray="5 5"/><rect x="60" y="40" width="146" height="40" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="133" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3 registros</text><rect x="230" y="40" width="146" height="40" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="303" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">2 registros</text><rect x="60" y="94" width="146" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="133" y="117" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">reserva feita</text><text x="133" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">e desfeita</text><rect x="230" y="94" width="146" height="54" rx="8" fill="#141c26" stroke="#475569" stroke-width="2" stroke-dasharray="6 4"/><text x="303" y="117" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">nada reservado</text><text x="303" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">e gravado</text><path d="M133 184H368" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><path d="M133 184V162l22 8l-22 8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M133 184H368"/></circle><text x="262" y="212" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">a bandeira continua erguida</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400"></text></svg>
```

Nada fica vermelho. A tela diz "2 de 3 gravados", o que é verdade. O defeito aparece dias depois, no depósito.

A saída está no guia do site para arquitetos e na segunda parte do programa: em vez de lembrar "já rodei", o gatilho pergunta **"o valor mudou?"**, comparando o registro novo com o antigo. Essa pergunta tem a mesma resposta em qualquer tentativa. Guardar os códigos dos registros já tratados, outra receita comum, cai no mesmo buraco da bandeira: a lista também sobrevive à tentativa desfeita. [aula:idem] dá nome geral à propriedade que faltava.

## Comparar não segura um pingue-pongue
A comparação resolve a repetição. Não resolve duas regras que discordam. Em abril, a livraria tem um teto de desconto de 10% e um programa de fidelidade que garante **no mínimo** 12%. Cada regra só age se o valor mudar.

```python rodar
LIMITE = 16


def teto(d):
    return min(d, 10)


def fidelidade(d):
    return max(d, 12)


def salvar(desconto, regras):
    historia, mudou = [desconto], True
    while mudou and len(historia) <= LIMITE:
        mudou = False
        for regra in regras:
            novo = regra(historia[-1])
            if novo != historia[-1]:
                historia.append(novo)
                mudou = True
    return historia, mudou


for nome, regras in (("só o teto", [teto]), ("as duas", [teto, fidelidade])):
    historia, corta = salvar(15, regras)
    print(nome, historia[:6], "mudanças:", len(historia) - 1, "cortado pelo limite:", corta)
```

Os valores mudam de verdade, a cada volta. A trava não tem o que segurar. No programa, um limite de 16 mudanças encerra a briga. Ele imita um que existe: na versão 68.0, uma cadeia de gatilhos que se chamam para em 16 níveis [@sfapex, p. 354], e a transação falha com um erro que o próprio código não consegue tratar.

A teoria diz onde procurar antes que aconteça. Faça um ponto para cada regra e uma seta de uma para outra quando a primeira pode acordar a segunda. Se o desenho **não tem volta**, o conjunto termina [@baralis1994, p. 481-483]. Se tem, talvez termine, e alguém precisa explicar por quê. Aqui, a volta é "teto acorda fidelidade, fidelidade acorda teto", e nenhuma explicação existe. O conserto é de negócio: qual das duas vence?

## As ferramentas avisam pouco
Uma equipe da Universidade de Washington testou oito produtos comerciais que deixam pessoas sem formação técnica criar regras. Queria saber quais erros conhecidos cada um impedia. **Todos os oito** permitiam regras que se contradizem [@palekar2019, p. 141]. Um deles se chama Microsoft Flow, que é outro produto, e não o Flow da Salesforce. O estudo é de 2019 e olhou automação de casa.

A razão que as autoras e os autores dão vale para qualquer produto: a ferramenta consegue ver que duas regras brigam, mas não sabe qual delas você queria. Um aviso ajudaria. A decisão continuaria sendo sua.

## O único experimento que achamos com Flow e Apex, lido com calma
Uma dissertação da Universidade Aalto, na Finlândia, fez o que os debates de internet não fazem: ensinou as duas ferramentas às mesmas 18 pessoas, deu a mesma tarefa e corrigiu com os mesmos casos [@kermanchi2022, p. 24-26]. A tarefa se parece com a nossa: oportunidade acima de 10 mil cria uma tarefa, preenche um campo e manda um e-mail.

| | Flow | Apex |
|---|---|---|
| nota média, de 0 a 10 | 9,10 | 7,28 |
| quem tinha 2 anos ou mais de programação | 9,08 | 8,67 |
| quem tinha menos de 2 anos | 9,11 | 5,89 |

Fonte: [@kermanchi2022, p. 28-29]. A diferença média é de 1,82 ponto. Com o teste publicado, calculamos um intervalo de 95% de cerca de 0,8 a 2,9. Para quem programa, as ferramentas quase empatam. Para quem está começando, o Flow vale três pontos.

Agora, o que **não** se pode tirar daí.

- **A ordem foi a mesma para todo mundo**: Flow primeiro, Apex uma semana depois. Na segunda vez, as pessoas já conheciam a tarefa. Isso deveria ajudar o Apex, e mesmo assim ele perdeu. O autor reconhece o problema [@kermanchi2022, p. 45].
- **O enunciado pedia que a solução aguentasse muitos dados** [@kermanchi2022, p. 55]. Os três casos de correção usam **um registro por vez** [@kermanchi2022, p. 69-72]. Uma solução que quebra com 200 podia tirar 10. É justamente a carga da Maré que ficou sem resposta.
- **Eram 18 pessoas que programam**, parte delas recém-contratada pela mesma empresa. Téo, que não programa e conhece o negócio, não está na amostra.
- **O estudo mediu escrever em uma hora**, e não mudar dois anos depois.

Um detalhe para quem for citar: na página 28, o texto diz que a nota das pessoas menos experientes em Apex foi 5,39; a tabela da página 29 diz 5,89. Os dois grupos tinham nove pessoas, e só 5,89 fecha com a média geral de 7,28.

## O que os fóruns contam, e o que eles não podem contar
Uma pesquisa com 301 mensagens de dois fóruns sobre ferramentas de pouco código achou que quase todo elogio tem uma queixa espelhada: rápido de aprender e curva longa; barato e caro; de fácil manutenção e difícil de depurar [@luo2021, p. 8-9]. Não é incoerência das pessoas. Elas estão em momentos diferentes: a primeira semana e o segundo ano. Em outra base, com cerca de 33 mil mensagens, a Salesforce aparece em perto de 30% das perguntas [@alamin2022, p. 42]. Isso mede quem pergunta ali, e não quanta dificuldade cada produto dá.

# agora
## A quinta-feira em que ninguém podia mudar 10 para 12
Março. A decisão da primeira passada está valendo: o desconto da oportunidade saiu do Flow do Téo e foi para o gatilho da Ivana. A ordem ficou em um lugar só, e nenhuma escola recebeu proposta errada desde então.

Quarta-feira, seis da tarde, chega esta mensagem no grupo:

*"Pessoal, a Semana do Professor abre amanhã, e eu combinei 12% com quatro escolas. Téo, muda para mim? Nara."*

Até fevereiro, Téo mudava em vinte minutos. Agora, o número mora em um programa. Ivana trabalha às terças e quartas, e a quarta acabou. A próxima mudança sai na terça que vem.

Téo tem uma ideia, e escreve só para Nara: *"Faço um Flow de depois de salvar que troca 10 por 12 nessas quatro. Ninguém precisa esperar."*

**Pare aqui.** Antes de julgar Téo, faça a conta do que ele propõe. O Flow novo gravaria 12 depois de tudo pronto. A fila recomeçaria, o gatilho refaria o preço, e a regra do Rubem, que recusa mais de 10% sem o nome dele, derrubaria a gravação inteira. Nara veria a mesma recusa sem sentido que abriu esta aula. E seriam dois escritores no mesmo campo, que é o defeito que a mudança de fevereiro veio tirar. E ele não está sabotando nada. Está ajudando uma colega, com a ferramenta que sobrou na mão dele.

Na quinta, Lúcia junta as quatro pessoas por meia hora. O que se ouviu:

- **Nara**: "Duas escolas já compraram de outro. Foram 9 mil reais. A ordem estava linda."
- **Téo**: "Eu respondia por vendas. Hoje eu respondo 'terça'."
- **Rubem**, do financeiro: "Eu prefiro a demora. Desde que saiu do Flow, ninguém dá desconto sem o meu nome."
- **Ivana**: "Preciso dizer uma coisa contra mim. Eu ganho por dia. Cada pedido desses é um dia meu. Não quero ser a pessoa que decide se vale a pena."

Repare no que apareceu. Ninguém discutiu Flow contra Apex. Discutiram **quem segura a velocidade de vendas**. Em fevereiro, mudar o cálculo de lugar pareceu técnico. Também tirou de Téo um pedaço do cargo, deu a Rubem um controle que ele não tinha pedido e fez uma prestadora virar passagem obrigatória.

**A proposta de Lúcia** separa duas coisas que tinham viajado juntas. **Como** se calcula, e em que ordem, continua no gatilho, com teste. **Quanto** é o desconto vira um registro de configuração, que o gatilho lê: percentual, valor mínimo, data de começo e de fim. Téo edita esse registro. Acima de 10%, a regra de validação continua exigindo o nome de Rubem.

O preço, dito em voz alta:

| Quem | Ganha | Perde |
|---|---|---|
| Téo | muda o número em minutos | continua sem poder criar regra nova na oportunidade |
| Rubem | o nome dele continua obrigatório acima de 10% | precisa responder no mesmo dia em semana de campanha |
| Ivana | deixa de ser gargalo | um dia de trabalho agora, 900 reais, e menos dias depois |
| Nara | campanha que abre na data | não promete 12% antes do sim de Rubem |
| Lúcia | a ordem em um lugar | mais uma peça para explicar, e um teste a mais, com 0, 10 e 15% |

Havia uma saída mais barata: um plantão de Ivana em semana de campanha, 900 reais por vez. Com duas campanhas por ano, o registro de configuração custa a metade em um ano. Se a campanha fosse uma só, o dinheiro empataria, e o plantão deixaria uma peça a menos para cuidar.

### O que ajuda a ler essa cena
Beth Bechky estudou uma fábrica em que engenharia, técnicos e montagem trabalhavam sobre os mesmos desenhos e as mesmas máquinas. O resumo do artigo diz duas coisas ao mesmo tempo: esses objetos **ajudam** a resolver problemas entre grupos, e quem tem autoridade sobre eles reforça ou redesenha a fronteira do trabalho de cada um [@bechky2003]. O Flow era um objeto assim. Quando Téo perdeu a tela, perdeu também a prova diária de que vendas precisava dele. Aplicar o estudo a uma livraria é leitura desta aula.

Sobre pouco código, um artigo de 2025 ouviu 57 pessoas de duas multinacionais de tecnologia. O resumo conclui que liberdade e padrão precisam ser tratados juntos e revistos com o tempo, e não escolhidos um contra o outro [@viljoen2025]. No Brasil, uma dissertação da FGV, com 11 entrevistas, pôs governança e acordo entre negócio e tecnologia entre os principais fatores para dar certo [@souza2024]. São resumos, entrevistas e gente que aceitou falar do assunto. Nenhum mede quanto se perde quando a fronteira muda sem conversa.

::: exercicio Cinco frases para Téo, na quinta de manhã
Você é Lúcia e viu a mensagem que ele mandou só para Nara. Escreva a ele antes da reunião. A mensagem precisa impedir o Flow paralelo sem tratá-lo como culpado.
:::

::: solucao
*Téo, vi a sua ideia do Flow para as quatro escolas, e entendi o motivo: a mudança de fevereiro tirou isso da sua mão, e eu não perguntei como você ia atender uma campanha. Peço que não publique. O seu Flow grava 12 no fim, a fila recomeça, e a regra dos 10% derruba tudo: a Nara veria aquela recusa misteriosa de novo. Às 10h quero sair da sala com um jeito de você mudar o percentual sem depender da Ivana. Leve os três últimos pedidos que você não conseguiu atender: eles são o argumento.*

Um ponto para cada item: reconhece o motivo antes do pedido; assume a parte de quem decidiu; diz **por que** o Flow faz mal, com o fato técnico; pede algo claro, com hora; dá a ele um papel na solução. Zero se a mensagem disser "você tentou burlar o processo".
:::

**Um degrau acima.** Quem dirige a livraria veria três erros seus. Aprovou em fevereiro uma mudança que concentrava um campo de vendas em uma pessoa que vem dois dias por semana, e a pergunta "e em semana de campanha?" não estava na folha. Pagava por dia a única pessoa capaz de destravar. E ficou sabendo da perda de 9 mil por uma mensagem irritada, porque ninguém media quanto tempo um pedido de vendas espera. A próxima decisão de arquitetura deveria chegar à mesa com uma linha a mais: *quem fica mais lento com isto, e quem avisou essa pessoa?* [aula:pessoachave] trata do risco de uma pessoa só saber.

## A folha das automações, preenchida
Uma por objeto. É a página que Lúcia pediu na primeira passada, com as colunas que os defeitos desta aula mostraram fazer falta.

| Peça | Passo | Lê | Grava | Quem decide a regra | Quem conserta | Se rodar duas vezes |
|---|---|---|---|---|---|---|
| Flow região | 3 | CEP | região | vendas | Téo | mesmo valor |
| Gatilho preço | 4 | valor, configuração | desconto, final | vendas e financeiro | Ivana | mesmo valor |
| Validação desconto | 5 | desconto, aprovador | nada | financeiro | Téo | nada muda |
| Gatilho reserva | 8 | itens, valor antigo | reserva | depósito | Ivana | compara antes de agir |
| Flow tarefa | 14 | situação | tarefa | depósito | Téo | **cria outra: corrigir** |

A última célula é um achado de verdade. A folha não é papelada quando alguém a preenche com vontade de encontrar um problema.

## Exercícios
::: exercicio 1. Em que passo?
Diga antes ou depois de salvar, e por quê: (a) pôr o nome da escola em maiúsculas; (b) criar um registro de visita ligado à conta nova; (c) avisar o depósito por e-mail; (d) impedir valor negativo.
:::

::: solucao
(a) Antes: é o próprio registro, e não há segunda gravação. (b) Depois: a visita precisa do código da conta, que só existe depois de gravar. (c) Depois da confirmação, no passo 20: um e-mail não se desfaz se a gravação cair no passo 15. (d) Validação, no passo 5, porque vale para o valor que as automações deixaram, e não só para o digitado.
:::

::: exercicio 2. Quantas escolas ficaram sem livro?
Uma carga pela interface de grandes volumes manda 1.000 oportunidades em um pedido. O gatilho recebe 200 por vez. Os limites de uso são zerados a cada chamada; as variáveis de classe, não [@sfapex, p. 71]. O gatilho usa a bandeira "já rodei". Nenhum registro é ruim. Quantas ficam sem reserva?
:::

::: solucao
São 5 chamadas do gatilho. A primeira reserva 200 e levanta a bandeira. As outras quatro encontram a bandeira erguida e saem. Ficam **800** sem reserva, e as 1.000 aparecem como gravadas. Um teste com até 200 registros não vê o defeito. O caso de teste mínimo é 201.
:::

::: exercicio 3. Prove que sem volta há fim
Desenhe uma seta da regra $a$ para a regra $b$ quando $a$ pode acordar $b$. Suponha que o começo acorda um número finito de regras e que cada execução acorda cada vizinha no máximo uma vez. Mostre que, se não há volta no desenho, o total de execuções é finito.
:::

::: solucao
Sem volta, dá para pôr as regras em fila de modo que toda seta vá para a frente. Seja $N_b$ quantas vezes $b$ roda e $s_b$ quantas vezes o começo a acorda. Só as que estão antes na fila podem acordá-la, então $N_b \le s_b + \sum_{a \to b} N_a$. A primeira da fila tem $N \le s$, finito. Se todas as anteriores a $b$ rodam um número finito de vezes, a soma é finita, e $N_b$ também. Por indução, todas são finitas, e o total é uma soma de parcelas finitas. O argumento falha no pingue-pongue porque ali não existe fila: cada uma teria de vir antes da outra.
:::

::: exercicio 4. Mesmo final, outra história
Dê um exemplo de duas automações da livraria que deixam sempre o mesmo registro final e, mesmo assim, incomodam alguém quando trocam de ordem.
:::

::: solucao
Duas automações depois da confirmação: uma manda à escola o e-mail "proposta aprovada", outra manda "sua proposta foi recebida". O registro é o mesmo nas duas ordens. A escola que lê "recebida" depois de "aprovada" liga para saber o que mudou. O conjunto é confluente e não é observavelmente determinístico [@aiken1992]. Conserto: um só responsável pelas mensagens daquele objeto.
:::

::: exercicio 5. Ache o valor que separa as ordens
O vale passa a ser de 300 e a valer a partir de 4.000. O desconto passa a 8%. Em que faixa de valores começar pelo desconto deixa o preço mais alto, e de quanto é a diferença? E depois dela?
:::

::: solucao
Com o desconto primeiro, o vale só entra se $0{,}92v \ge 4000$, ou $v \ge 4.347{,}83$. De 4.000 até ali, uma ordem dá $0{,}92v$ e a outra $0{,}92(v - 300) = 0{,}92v - 276$: diferença de **276** a mais. Depois, $0{,}92v - 300$ contra $0{,}92v - 276$: **24** a menos. Teste com 4.000, 4.347 e 4.348. É na fronteira que os erros moram.
:::

## Questão de qualificação
::: exercicio 6. "A ciência provou: Flow para todo mundo"
O diretor de uma rede fictícia de laboratórios leu que pessoas tiraram 9,1 com Flow e 7,3 com Apex. Quer proibir código novo a partir de julho. A empresa tem 60 automações no objeto Exame, cargas noturnas de 40 mil registros, 5 pessoas que administram a plataforma e 2 que programam. No último ano, 7 incidentes vieram desse objeto: 4 na carga, 2 por ordem entre peças e 1 por erro de fórmula. Escreva o parecer, em uma página.
:::

::: solucao
Um bom parecer não defende o Apex. Separa o que o número mostra do que o diretor quer decidir.

**O que o estudo permite dizer.** Em uma tarefa curta, com 18 pessoas que programam, o Flow deu notas melhores, sobretudo a quem tinha menos de dois anos de prática. **O que não permite.** Nada sobre carga: a correção usou um registro por vez. Nada sobre manutenção nem sobre 60 peças no mesmo objeto.

**O que os dados da casa dizem.** De 7 incidentes, 6 são de carga e de ordem, e nenhum dos dois tipos o estudo mediu. Proibir código ataca o que não está doendo.

**Recomendação defensável.** Uma porta de entrada no objeto Exame, folha das automações em 30 dias, ensaio com 201 registros e com um registro ruim no meio. Nos objetos de baixo volume, Flow por padrão, com as 5 pessoas. **Outra, também defensável**: aceitar a proibição fora do Exame por seis meses e medir espera e incidentes antes e depois.

Critério, de 0 a 10: **2** por citar amostra e tarefa; **2** por achar que a carga não foi testada; **2** por usar os 7 incidentes; **1** por notar que 40 mil registros são 200 chamadas de 200; **2** por propor medida com data; **1** por dizer o que o diretor ganha de verdade com a ideia dele, que é não depender de 2 pessoas. Perde 2 quem escrever que o estudo "não vale nada".
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma folha com o que cada automação lê e grava ajuda a achar a causa de um valor errado?

**Método.** Trinta pessoas que administram ou programam recebem dois casos fictícios com oito automações cada. Em um, têm só a ferramenta; no outro, também a folha. A ordem dos casos e a presença da folha são sorteadas em quatro combinações, para não repetir o problema de ordem do estudo finlandês. A pergunta é sempre para trás: "o que pôs 15 aqui?".

**Medida.** Acerto da causa e tempo, com a diferença calculada dentro de cada pessoa.

**Ameaças.** Quem fez a folha sabe onde está o defeito: peça a outra pessoa que a escreva. Oito automações são poucas perto de sessenta. E uma folha recém-feita está certa; a da vida real envelhece. Um terceiro caso, com um erro plantado na folha, mede quanto ela engana.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Apoio |
|---|---|
| peças que não leem nem gravam o que a outra grava podem trocar de lugar | prova, se a folha estiver completa |
| se todos os pares trocam, qualquer ordem serve | prova |
| sem volta no desenho das regras, o conjunto termina | prova |
| a ordem dos 20 passos, os 16 níveis e as três tentativas | documentação da versão 68.0, lida em 30/12/2026 |
| pessoas adivinham a ordem quando ela não está escrita | um experimento com 153 pessoas, em automação de casa |
| Flow rende mais a quem começa | uma dissertação com 18 pessoas e tarefa de uma hora |
| Apex aguenta melhor a carga | posição do guia do fornecedor; não achamos medida independente |
| uma porta de entrada por objeto | recomendação do fornecedor, coerente com a teoria |

Das 16 obras da lista, cinco foram lidas só no resumo: o artigo de 1992 sobre regras em bancos, a dissertação da USP, o estudo da fábrica, o artigo de 2025 e a dissertação da FGV. Delas, o texto diz só o que o resumo diz.

## Um debate que continua
::: debate A ordem deve ser fixa ou deve ser indiferente?
Há duas escolas. Uma quer **ordem escrita**: um número para cada peça, uma lista, um gatilho que chama as outras. A outra quer peças que **não se importem** com a ordem, porque toda lista envelhece. A teoria mostra que a segunda é melhor onde dá, e que nem sempre dá: desconto e vale não trocam de lugar, e nenhum programa muda isso. Uma combinação razoável é tornar indiferente tudo o que for possível, com a folha, e escrever a ordem só dos pares que sobraram. A lista fica curta, e lista curta alguém lê.
:::

Uma lembrança da palestra de 2008 do arquiteto-chefe da plataforma ajuda a pôr a ferramenta no lugar: regras de validação e fórmulas eram apresentadas como algo que analistas de negócio poderiam "programar" [@weissman2008]. A promessa era boa e tinha meia verdade. Escrever uma regra ficou ao alcance de mais gente. Prever o que **sessenta** regras fazem juntas continua sendo trabalho de especialista, em qualquer ferramenta.

## Perguntas em aberto
::: aberto Dá para extrair a folha sozinha?
Flow e Apex são metadados, e um programa pode ler os dois. As leituras diretas saem; as indiretas, por fórmula, por outro objeto ou por nome montado na hora, não. Uma pesquisa útil compararia a folha extraída com a de quem conhece o sistema, e contaria o que cada uma deixou passar. O que muda a conclusão: se os erros da extração forem justamente os que causam incidente.
:::

::: aberto Quem deveria poder mudar o quê, e como saber se acertamos?
Os estudos que lemos falam em equilíbrio entre liberdade e padrão e trazem entrevistas. Falta medir os dois lados na mesma empresa: tempo de espera de quem pede e incidentes de quem opera, antes e depois de mudar a fronteira. A ameaça principal é que empresas mudam a fronteira **por causa** de um incidente, e melhorariam um pouco de qualquer jeito.
:::

## Quando rever esta aula
A cada edição, releia as páginas 280 a 282 do manual de Apex: o número de passos, a nota sobre gravação recursiva e o que o passo 11 não repete. Se a plataforma passar a garantir ordem entre gatilhos, a Farol vira história. Se alguém medir Flow e Apex com 200 registros e gente que administra, troque a nossa tabela pela dela.

## Cinco perguntas para a segunda-feira
1. Quais automações gravam o mesmo campo no nosso objeto mais importante?
2. Algum gatilho usa uma bandeira "já rodei"? O teste dele tem 201 registros e um ruim no meio?
3. Ainda existe regra de *workflow* ativa que muda campo depois da validação?
4. Que número de negócio está preso em um programa, e quem espera por ele?
5. Quem ficou mais lento com a nossa última decisão técnica, e quem contou isso a essa pessoa?
