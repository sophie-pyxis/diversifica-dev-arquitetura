# ideia
## "Sobreviver" são duas promessas, e uma delas engole dinheiro sozinha
Ramalingam e Vaswani começam o estudo deles pelo mesmo exemplo desta aula: uma transferência que debita em um lugar e credita em outro. Eles separam duas exigências que costumam andar juntas na conversa [@ramalingam2013, p. 4].

::: definicao Idempotência observável e ausência de falha visível
Chame de **história** a sequência de pedidos e respostas que alguém de fora enxerga. Um programa é **idempotente aos olhos de quem observa** se toda história dele, com quedas e pedidos repetidos, também poderia ter saído de um programa ideal, que nunca cai e nunca recebe o mesmo pedido duas vezes. Ele é **livre de falha** se, além disso, tudo o que o programa ideal conseguiria concluir ele também acaba concluindo.
:::

A diferença parece de filósofo até alguém escrever a primeira sem a segunda. Imagine que o serviço anota "já vi o pedido k1" e só depois debita e credita. Uma queda entre o débito e o crédito deixa o pedido marcado. Toda repetição será recusada com educação, e nenhuma história terá dois efeitos. O programa é idempotente, e os 40 de Rosa sumiram.

A primeira exigência é de *segurança*: se for quebrada, existe um instante em que dá para apontar o erro. A segunda é de *progresso*: em qualquer instante ainda se pode dizer "espere mais um pouco". Um projeto de pagamento precisa das duas, e elas pedem provas de naturezas diferentes. O `assert` da aula confere a primeira em pontos escolhidos. A segunda aparece na aula sem ser nomeada: é a volta do laço que roda *sem* queda. Tire essa volta e, no cenário que cai depois do commit, Rosa fica com 60 e o recebedor com nada.

## Quatro perguntas que o projeto precisa separar
Quem apresenta este projeto ouve quatro perguntas parecidas. Cada uma tem um método que responde melhor, e nenhum responde a todas.

| Pergunta | Método | O que a resposta cobre |
|---|---|---|
| O que acontece se cair *aqui*? | injeção de falha | o código real, nos pontos exercitados |
| Existe *alguma* sequência que quebre? | teste por propriedade e simulação | o código real, em uma amostra de sequências |
| O que as pessoas *viram* faz sentido? | verificação de histórico | uma execução, do lado de fora |
| O desenho está certo para *qualquer* número de quedas? | modelo formal e prova | o desenho, e não o código |

Estas linhas de trabalho têm origens separadas. O teste por propriedade nasceu entre programadores de Haskell: em vez de escrever casos, escreve-se uma lei, e a ferramenta sorteia entradas que tentem violá-la [@claessen2000]. A injeção de falha dirigida, de Alvaro, Rosen e Hellerstein, parte do resultado correto e pergunta quais mensagens e máquinas o sustentaram; só vale a pena derrubar essas [@alvaro2015, p. 2]. A verificação de histórico trata o sistema como caixa fechada e procura uma ordem que explique as respostas. E a especificação formal entrou na prática de nuvem quando engenheiros da AWS relataram defeitos sutis achados em desenhos que já tinham passado por revisão e teste [@newcombe2015, p. 3].

Nos últimos dez anos elas se misturaram. O caso mais claro está em Bornholt e colegas, na validação de um nó de armazenamento do S3: modelo de referência, teste por propriedade com quedas e exploração de ordens, cada ferramenta na propriedade em que é mais forte [@bornholt2021, p. 2]. É essa divisão de trabalho que esta aula defende. O erro comum é escolher *um* método e apresentar o resultado dele como se fosse a resposta das quatro perguntas.

```svg alt="Quadro com quatro métodos nas linhas e quatro alcances nas colunas. Injeção de falha e propriedade alcançam o código real. Histórico alcança o código e a operação. Modelo alcança todas as ordens e qualquer tamanho, mas não o código" legenda="Círculo cheio: o método alcança. Círculo vazio com traço: não alcança. Nenhuma linha está completa, e as duas de cima não substituem a de baixo."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="158" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">código</text><text x="158" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">real</text><text x="222" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">todas as</text><text x="222" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">ordens</text><text x="292" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">todo</text><text x="292" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">tamanho</text><text x="360" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">em</text><text x="360" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">operação</text><rect x="8" y="58" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="82" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">queda injetada</text><circle cx="158" cy="77" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="222" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 77h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 77h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 77h12" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="104" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="128" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">propriedade</text><circle cx="158" cy="123" r="10" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="222" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 123h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 123h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 123h12" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="150" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="174" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">histórico</text><circle cx="158" cy="169" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="169" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 169h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="169" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 169h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="169" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="8" y="196" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="220" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">modelo</text><circle cx="158" cy="215" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M152 215h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="215" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><circle cx="292" cy="215" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><circle cx="360" cy="215" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 215h12" stroke="#a9b7c6" stroke-width="2"/></svg>
```

## Seis pessoas leem a palavra "garantido"
As quatro perguntas são técnicas. Quem as faz não é. O Banco Alameda é fictício, e as pessoas também. Você trabalha ao lado de Iná, que escreve os testes.

| Quem | O que faz | O que entende por "sobrevive à falha" | O que teme |
|---|---|---|---|
| **Iná** | testa o pagamento | cada queda listada tem uma volta medida | assinar algo que não mediu |
| **Valdir** | escreveu o publicador | o programa dele não perde aviso | virar o nome do incidente |
| **Valdirene** | cuida do produto e prometeu a data | segunda-feira, 8h, para todo mundo | explicar um atraso que não entende |
| **Otacílio** | dirige a área de pagamentos | ninguém vai me ligar | descobrir o problema pelo conselho |
| **Zuleica** | faz a conferência diária | sou a última a olhar | deixar passar uma linha |
| **Gisele** | cuida do sistema da outra instituição | se veio repetido, a culpa é de quem mandou | mudar algo que funciona há anos |

Rosa não está na tabela porque ninguém a convidou. Ela entende uma coisa só: pagou uma vez, tem de sair uma vez.

Repare que ninguém mente ao dizer "está garantido". Cada um garante um pedaço e ouve o todo. A palavra atravessa a sala sem que ninguém perceba que ela mudou de sentido no caminho. Neste projeto, escrever o que se provou é metade do trabalho. A outra metade é conseguir que a frase chegue inteira a quem decide.

# imagine
A ponte acerta no essencial: a engenheira escolhe a carga, mede e assina só o que mediu. E acerta em um detalhe discreto: quem mede não é quem construiu. No programa da aula, o `assert` lê o saldo do banco, e não de uma variável do próprio pagamento.

A analogia engana em dois pontos. Concreto é quase contínuo: se a ponte aguenta 40 toneladas, provavelmente aguenta 39. Programa não tem essa cortesia. Ele pode aguentar uma queda, aguentar três e falhar com duas. O segundo engano é o caminhão. Na ponte, a carga máxima é conhecida; aqui, o que derruba é uma *sequência*, e o número de sequências cresce mais rápido do que qualquer calendário de testes.

Ela também esconde o terreno. A assinatura vale enquanto o solo for o que o laudo diz. O nosso solo é o banco de dados, o disco e o sistema operacional, e a parte "Quebre de propósito" mostra que ele já cedeu.

# preveja
## O palpite "se passa em todas as quedas, está certo"
O programa da aula testa todos os pontos de queda e passa. A tentação é concluir que faltaria pouco para declarar o desenho provado. Veja um recebedor com um defeito modesto: para economizar memória, ele guarda só a *última* chave que creditou. O publicador entrega os pendentes e marca o lote no fim. O programa abaixo testa todas as quedas possíveis, em mundos de tamanhos diferentes.

```python rodar
from itertools import product


def mundo(pagamentos, quedas):
    outbox, enviados, credito, ultima = (
        list(range(pagamentos)),
        set(),
        0,
        None,
    )
    for queda in [*quedas, None]:
        pendentes = [k for k in outbox if k not in enviados]
        for passo, chave in enumerate(pendentes):
            if passo == queda:
                break
            if chave != ultima:
                credito += 1
                ultima = chave
        else:
            if queda != len(pendentes):
                enviados.update(pendentes)
    return credito


print("pagamentos  quedas  mundos  errados")
for pagamentos in [1, 2, 3]:
    for quedas in [0, 1, 2]:
        casos = list(product(range(pagamentos + 1), repeat=quedas))
        errados = sum(mundo(pagamentos, c) != pagamentos for c in casos)
        print(f"{pagamentos:10}  {quedas:6}  {len(casos):6}  {errados:7}")
```

A primeira faixa da tabela é o teste da aula: um pagamento, todas as quedas, nenhum erro. O defeito existe e é invisível ali, porque com uma chave só a última é sempre a certa. Com dois pagamentos e uma queda ele aparece. A cobertura dos pontos de queda era total; o **mundo** é que era pequeno.

Isso muda a pergunta da revisão. "Quantos pontos de queda você testou?" vale menos do que "qual é o menor mundo em que cada defeito que você teme consegue aparecer?".

## O tamanho do mundo já foi medido em sistemas reais
Há uma boa notícia empírica. Yuan e colegas sortearam 198 falhas graves relatadas por usuários em cinco sistemas distribuídos abertos. Em 98% delas, três máquinas ou menos bastavam para reproduzir o problema [@yuan2014, p. 253]. Em 77%, porém, foi preciso mais de um evento, e a ordem deles importava em 88% desses casos [@yuan2014, p. 252]. Alquraan e colegas olharam 136 falhas causadas por rede partida em 25 sistemas e chegaram perto: todas reproduzíveis com cinco máquinas, 83% com três [@alquraan2018, p. 60].

Lidos juntos, os dois estudos dizem onde gastar o tempo: poucas máquinas, poucos eventos, **muitas ordens**. Vale registrar o limite. As duas amostras vêm de armazenamento e processamento de dados, e só contêm falhas que alguém relatou. Defeitos que exigem trinta máquinas e que ninguém entendeu não estão nas tabelas.

## Três previsões que gente experiente erra
**"O perigo está no caminho principal."** Entre as 48 falhas catastróficas da amostra de Yuan, 92% vieram do tratamento errado de um erro que o programa *tinha* sinalizado. Em 35%, o tratamento era um bloco vazio, uma parada geral por exceção ampla demais ou um comentário do tipo "consertar depois" [@yuan2014, p. 250]. O código que cuida da falha é o menos executado de todos.

**"Já temos testes de unidade para a repetição."** Stoica e colegas examinaram oito aplicações Java abertas. Só entre 0,1% e 0,5% dos testes de unidade tinham algum mecanismo para injetar um erro passageiro, e a maioria deles verificava apenas se a exceção era capturada [@stoica2024, p. 2].

**"O teste passa há meses, então presta."** Goldstein e colegas entrevistaram 31 pessoas de uma empresa financeira que usa teste por propriedade a sério. Uma das observações: quem desenvolve pode não questionar a propriedade que nunca encontra defeito, mesmo reconhecendo que deveria [@goldstein2024, p. 9]. É uma empresa só, com voluntários na maioria satisfeitos, como os autores avisam. A observação incomoda mesmo assim, porque um teste que nunca acusou nada tem duas explicações, e só uma é boa.

# rodar
## Teste o teste: quebre o programa de propósito e veja quem percebe
Como saber se um conjunto de quedas é bom? Estrague o programa de um jeito conhecido e conte quantas quedas denunciam. A técnica se chama *teste de mutação*, e aqui ela mede o experimento, não o pagamento.

O programa abaixo tem seis versões. A correta é o desenho da aula. Quatro têm um erro clássico cada uma: a chave é gravada antes do débito; o débito é gravado sem o aviso; o publicador marca antes de entregar; o recebedor não tem memória. A sexta é mais esperta: o recebedor lembra da chave até ver a primeira repetição e então a apaga, supondo que não virá outra. O relógio conta passos, e a queda acontece em um passo numerado, não em um lugar com nome.

```python rodar
from itertools import combinations as escolhas


class Queda(Exception):
    pass


def rodar(versao, quedas, chaves):
    disco = {
        "saldo": 100,
        "pagos": set(),
        "outbox": [],
        "enviados": set(),
    }
    credito, vistos, relogio = {}, set(), [0]

    def passo():
        relogio[0] += 1
        if relogio[0] in quedas:
            raise Queda

    def pagar(chave):
        passo()
        if chave in disco["pagos"]:
            return
        if versao == "débito solto":
            disco["pagos"].add(chave)
            passo()
        disco["saldo"] -= 10
        disco["pagos"].add(chave)
        if versao == "aviso solto":
            passo()
        disco["outbox"].append(chave)

    def publicar():
        for chave in disco["outbox"]:
            if chave in disco["enviados"]:
                continue
            passo()
            if versao == "marca antes":
                disco["enviados"].add(chave)
                passo()
            if versao == "sem memória" or chave not in vistos:
                credito[chave] = credito.get(chave, 0) + 10
                vistos.add(chave)
            elif versao == "esquece cedo":
                vistos.discard(chave)
            passo()
            disco["enviados"].add(chave)

    while True:
        try:
            for chave in chaves:
                pagar(chave)
            publicar()
            return disco["saldo"], credito
        except Queda:
            continue


VERSOES = [
    "correta",
    "débito solto",
    "aviso solto",
    "marca antes",
    "sem memória",
    "esquece cedo",
]


def certo(versao, quedas, chaves):
    saldo, credito = rodar(versao, quedas, chaves)
    return saldo == 100 - 10 * len(chaves) and credito == {c: 10 for c in chaves}


def comparar():
    print(f"{'versão':14}{'sem queda':>10}{'1 queda':>10}{'2 quedas':>10}")
    for versao in VERSOES:
        linha = [versao]
        for quantas in [0, 1, 2]:
            casos = [set(q) for q in escolhas(range(1, 13), quantas)]
            ruins = sum(not certo(versao, q, ["k1", "k2"]) for q in casos)
            linha.append(f"{ruins}/{len(casos)}")
        print(f"{linha[0]:14}{linha[1]:>10}{linha[2]:>10}{linha[3]:>10}")


comparar()
```

Leia por coluna. **Sem queda, as seis versões são iguais**: o teste do dia bom não distingue o certo do errado. Com uma queda, quatro defeitos aparecem, cada um em 2 dos 12 instantes. A sexta versão passa em todas as quedas simples e só cai com duas. Quem para na coluna do meio aprova um recebedor que credita em dobro na terceira entrega.

Repare também na mudança de método. A aula escolheu três pontos e deu nomes. Aqui a queda pode ser em *qualquer* passo, e ninguém precisou imaginar onde. Quando o número de passos é pequeno, enumerar é melhor do que ter bom gosto.

## Quinta-feira, 16h: um defeito que ninguém provou que existe
O lançamento é na segunda. A sexta versão da tabela acaba de passar por todas as quedas simples. Iná mostra a tela a Valdirene: "este recebedor credita em dobro na terceira entrega, e os nossos testes de quarta-feira teriam aprovado".

Valdirene faz a pergunta certa: "o recebedor de verdade é assim?". Iná não sabe. O código é da instituição de Gisele, e o contrato diz só que ela "trata duplicidades".

"Então não achamos um defeito", diz Valdirene. "Achamos uma dúvida."

As duas estão certas. A dúvida tem um tamanho, e dá para calculá-lo. Suponha 900 mil pagamentos por mês, com uma entrega repetida a cada 2 mil. Quantos chegam à terceira?

```python rodar
pagamentos, repete, valor = 900_000, 1 / 2000, 180
for nome, de_novo in [("quedas independentes", 1 / 2000), ("quedas que vêm juntas", 1 / 20)]:
    casos = pagamentos * repete * de_novo
    print(f"{nome:<22} {casos:5.1f} por mês, {casos * valor:6.0f} reais")
```

A diferença entre um caso a cada quatro meses e vinte e dois por mês está em uma hipótese: se uma repetição torna a próxima mais provável. Quedas costumam vir juntas, porque a causa ainda está lá, como em [aula:catalogopadroes]. Valdirene esperava ouvir "é raro". Ouviu "depende disto, e isto nós não medimos".

### A mensagem de três semanas atrás
Valdir, que estava quieto, abre o canal da equipe e lê o que escreveu no começo do mês: "acho que o parceiro esquece a chave depois de um tempo. Alguém sabe?". Sessenta pessoas no canal. Nenhuma resposta. Ele achou que, se fosse importante, alguém diria.

Aqui há uma tentação: perguntar por que ele não insistiu. A pergunta mais útil é por que uma dúvida sobre dinheiro não tinha para onde ir, além de um canal com sessenta pessoas. Iná escreve no registro: "risco apontado por Valdir no dia 4". É crédito, e é verdade. Se ela escrevesse "descoberto pelos testes", ele pensaria duas vezes na próxima.

Um experimento ajuda a entender o silêncio, e a desconfiar da coragem repentina. Park, Im e Keil estudaram quando alguém conta a má notícia de um projeto de tecnologia. A disposição mudava conforme de quem era a falha, e podia **subir** quando ela era de um fornecedor de fora [@park2008]. Lemos o resumo. Note como a conversa já ia por aí: "o problema é da Gisele". Pode ser. O contrato vago foi assinado pelos dois lados.

### Quatro saídas para segunda-feira
| Saída | O que ganha | O que custa, e a quem |
|---|---|---|
| Lançar como está | a data | se a dúvida for real, até uns 4 mil reais por mês saem em dobro, e parte não volta |
| Adiar duas semanas | tempo para a resposta e o conserto | Valdirene desmarca com o conselho; a equipe perde crédito por algo que talvez não exista |
| Lançar para todos, com uma trava que segura a terceira entrega | a data, e nenhum crédito em dobro por esse caminho | a trava foi escrita ontem à noite, e ninguém a quebrou de propósito ainda |
| Lançar para 5% das contas, até 200 reais por pagamento, com a trava | a data, menor; e o que der errado cabe na mão | um lançamento sem festa, e alguém para olhar cada pagamento segurado |

A trava merece uma segunda leitura, porque ela é a primeira definição desta aula com gente dentro. Segurar a terceira entrega protege a **segurança**: ninguém recebe duas vezes. E ataca o **progresso**: aquele pagamento fica parado até uma pessoa consultar. Com 5% das contas, a conta pessimista dá cerca de um caso por mês. Alguém como Rosa vai esperar, e precisa ler na tela que o pagamento está em verificação, em vez de "erro".

Iná não escolhe. Ela recomenda, e escreve a Valdirene e a Otacílio, juntos, para que nenhum dos dois ouça a versão do outro:

"Recomendo lançar na segunda para 5% das contas, até 200 reais. Provamos todas as quedas simples do nosso lado. Não sabemos se o parceiro lembra da chave depois da primeira repetição. Se não lembrar, no pior cálculo seriam 22 pagamentos em dobro por mês com todas as contas, e um com 5%. A trava evita isso e segura o pagamento até alguém consultar. Perguntei a Gisele hoje. Amplio quando a resposta vier com teste. Preciso do sim dos dois até amanhã, ao meio-dia."

Otacílio responde com uma linha: "por que só soube disso hoje?". É justo, e a resposta também foi: "porque só hoje fizemos o teste que mostra. A dúvida existia desde o dia 4 e não chegou a quem podia perguntar ao parceiro". Ele assina. Valdirene também, sem esconder que preferia a festa.

### A sorte não pode virar método
Na terça, Gisele responde. O sistema dela lembra da chave para sempre depois de uma repetição. O que ele esquece é qualquer chave com mais de 24 horas. **O defeito imaginado não existia, e outro, ao lado, sim.** Valdir tinha acertado quase palavra por palavra. O publicador ganhou um limite: aviso com mais de 20 horas não é reenviado, é consultado.

Agora imagine a outra história. Lançam para todos na segunda, e o acaso ajuda: em três meses, nenhum aviso passa de um dia. O que a empresa aprende sobre Iná? Que ela exagera.

Dillon, Tinsley e Rogers testaram esse julgamento. Escreveram o caso de um gestor de missão espacial que pula uma revisão e decide não investigar um problema improvável e grave. As decisões eram idênticas, e o fim mudava: sucesso, fracasso, ou um defeito que só não foi fatal por sorte. Entre 24 gestores da Nasa e 178 estudantes, a capacidade de decidir dele recebeu 4,7 no sucesso, 4,4 no quase desastre e 3,8 no fracasso, em uma escala até 7. As duas primeiras notas não se distinguiam com segurança [@dillon2006, p. 12, 13 e 16]. É um texto de conferência, com um caso no papel. A defesa que ele sugere é barata: **julgue a decisão pelo que se sabia na quinta-feira**, e por isso escreva na quinta-feira o que se sabia.

## Enumerar para de caber; sortear, não
Com $n$ passos e $k$ quedas há $\binom{n}{k}$ cenários. Doze passos e duas quedas dão 66. Duzentos passos e quatro quedas passam de 64 milhões, e isso sem contar a ordem das mensagens. Nesse tamanho, sortear parece desistir. Majumdar e Niksic mostraram por que não é, com um argumento curto [@majumdar2018, p. 46:4].

::: teorema Poucos sorteios cobrem muitos alvos
Seja $m$ o número de situações que você quer exercitar e suponha que um teste sorteado exercite cada uma com probabilidade pelo menos $p$. Se
$$ N \ge \frac{\ln m + \ln (1/\varepsilon)}{p}, $$
então $N$ testes independentes exercitam *todas* as $m$ situações com probabilidade pelo menos $1 - \varepsilon$.
:::
::: demonstracao
Fixe uma situação. A chance de um teste não a exercitar é no máximo $1-p$, e a de nenhum dos $N$ exercitá-la é no máximo $(1-p)^N \le e^{-pN}$. A chance de *alguma* das $m$ ficar de fora é no máximo a soma: $m\,e^{-pN}$. Com o $N$ do enunciado, $e^{-pN} \le \varepsilon/m$, e a soma não passa de $\varepsilon$.
:::

O número de situações entra pelo logaritmo. O que custa caro é $p$ pequeno. Tudo depende, portanto, de mostrar que cada situação interessante não é rara, e foi isso que os autores fizeram para partições de rede: os defeitos conhecidos que examinaram pediam separar dois ou três papéis, e não uma coreografia de toda a frota [@majumdar2018, p. 46:3].

Há um caso que se confere na mão. Queremos separar *cada par* de máquinas em algum teste. Em cada corte, uma moeda decide o lado de cada máquina, então $p = 1/2$ para qualquer par. Depois de $N$ cortes, cada máquina tem um código de $N$ bits, o lado em que ficou em cada corte. Um par nunca foi separado se, e somente se, os dois códigos são iguais.

```python rodar
import math
import random


def sorteios_para(pares, risco):
    return math.ceil(math.log2(pares / risco))


def separou_todos(maquinas, sorteios, dado):
    codigos = {dado.getrandbits(sorteios) for _ in range(maquinas)}
    return len(codigos) == maquinas


def tabela():
    dado = random.Random(14)
    print("máquinas  pares  cortes possíveis  sorteios  separou todos")
    for n in [3, 5, 10, 30]:
        pares = n * (n - 1) // 2
        s = sorteios_para(pares, 0.01)
        bons = sum(separou_todos(n, s, dado) for _ in range(20_000))
        print(f"{n:8}  {pares:5}  {2 ** (n - 1) - 1:16,}  {s:8}  {bons / 20_000:13.1%}")


tabela()
```

Com 30 máquinas existem 536 milhões de cortes possíveis em dois lados. Dezesseis, sorteados, separam todos os 435 pares em mais de 99% das vezes. A saída fica um pouco acima dos 99% prometidos porque a soma do teorema conta algumas coincidências mais de uma vez.

```svg alt="Quatro máquinas, A a D, e três cortes sorteados. Em cada corte a máquina cai no lado azul ou no amarelo. Os códigos são A 011, B 001, C 110 e D 001. B e D têm o mesmo código" legenda="Cada coluna é um corte sorteado. Leia o código de cada máquina na linha. B e D têm códigos iguais: nenhum dos três cortes separou as duas. Um quarto corte tem metade da chance de resolver."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="130" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">corte 1</text><text x="205" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">corte 2</text><text x="280" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">corte 3</text><text x="362" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">código</text><text x="40" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="104" y="40" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="40" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="205" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="254" y="40" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="64" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">011</text><text x="40" y="111" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="104" y="86" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="86" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="205" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="254" y="86" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="110" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">001</text><text x="40" y="157" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="104" y="132" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="130" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="179" y="132" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="205" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="254" y="132" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="280" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><text x="362" y="156" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">110</text><text x="40" y="203" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">D</text><rect x="104" y="178" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="178" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="205" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="254" y="178" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="202" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">001</text><path d="M388 104h6v92h-6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="248" font-size="15" fill="#fb8b8b" text-anchor="middle">B e D nunca foram separadas</text></svg>
```

::: limite O que o teorema não diz
Ele fala de *exercitar a situação*, e não de achar o defeito. Se o teste separa as duas máquinas certas e ninguém confere o saldo, passou à toa. Os autores deixam a conferência por conta de quem testa [@majumdar2018, p. 46:3]. E a conta supõe que o defeito cabe nas situações listadas. Para sequências de mensagens, Ozkan e colegas têm uma garantia parecida, em função da *profundidade* do defeito, isto é, de quantos eventos precisam cair em uma ordem certa: a chance por rodada é de pelo menos $1/(w^2 n^{d-1})$, com $n$ eventos, no máximo $w$ simultâneos e profundidade $d$ [@ozkan2018, p. 160:1]. O expoente $d-1$ cobra caro por defeitos profundos.
:::

## Quanto vale um mês sem defeito
Outro uso do acaso é medir confiança. Suponha que cada pagamento falhe com probabilidade $p$, de forma independente, e que você observe $n$ sem falha. Para afirmar com 95% de confiança que $p$ é menor que um certo valor, é preciso que $(1-p)^n \le 0{,}05$.

```python rodar
import math

print("defeito aparece em   testes sem falha para 95%")
for uma_em in [100, 10_000, 1_000_000]:
    n = math.ceil(math.log(0.05) / math.log(1 - 1 / uma_em))
    print(f"1 a cada {uma_em:>9,}   {n:>12,}")
```

O número cresce como $3/p$. Para sustentar "menos de um defeito por milhão" só com observação, são quase 3 milhões de pagamentos sem nenhum erro, *nas mesmas condições* da produção. Littlewood e Strigini levaram o raciocínio ao fim: sem outra evidência, depois de um tempo $t$ sem falhas, a chance de passar mais um tempo $t$ sem falhas é de 50% [@littlewood1993, p. 7]. Observar não alcança exigências muito altas. É preciso evidência de outra origem: um desenho simples, uma prova, uma conferência independente.

## A queda de mentira e a queda de verdade
A `Queda` da aula é uma exceção. Exceção é uma forma *educada* de parar: o Python ainda executa `finally`, `with` e `except` no caminho para fora. Um processo morto não executa nada. O programa a seguir usa os dois jeitos na mesma função e lê o arquivo depois, de outro processo.

```python rodar
import os
import sqlite3


def pagar(caminho, morrer):
    banco = sqlite3.connect(caminho)
    banco.execute("UPDATE conta SET situacao = 'ocupada'")
    banco.commit()
    try:
        banco.execute("UPDATE conta SET saldo = saldo - 40")
        morrer()
        banco.commit()
    finally:
        banco.rollback()
        banco.execute("UPDATE conta SET situacao = 'livre'")
        banco.commit()


def excecao():
    raise RuntimeError("queda de mentira")


def processo_morto():
    os._exit(9)


for nome, morrer in [
    ("exceção", excecao),
    ("processo morto", processo_morto),
]:
    caminho = f"{nome.split()[0]}.db"
    with sqlite3.connect(caminho) as banco:
        banco.execute("CREATE TABLE conta (saldo INTEGER, situacao TEXT)")
        banco.execute("INSERT INTO conta VALUES (100, 'livre')")
    filho = os.fork()
    if filho == 0:
        try:
            pagar(caminho, morrer)
        except RuntimeError:
            os._exit(1)
    os.waitpid(filho, 0)
    print(
        f"{nome:15}",
        sqlite3.connect(caminho).execute("SELECT * FROM conta").fetchone(),
    )
```

O saldo está certo nos dois casos, porque o banco desfaz a transação sozinho quando alguém reabre o arquivo. A situação, não. Com a exceção, a limpeza do `finally` libera a conta. Com o processo morto, ela fica ocupada para sempre. Um teste feito só com exceções aprova todo código que depende de limpeza, que é justamente o código que a queda real castiga.

Mesmo este teste tem um degrau acima. Matar o processo não apaga o que o sistema operacional já recebeu e ainda não pôs no disco. Falta de energia apaga. E o programa da aula usa `:memory:`, um banco sem arquivo: ele não pode dizer nada sobre durabilidade, e o projeto entregue precisa declarar isso.

# linhas
## A propriedade que se escreve antes do teste
Cada linha do programa da aula ganha sentido quando se diz o que ela protege. Para cada chave $k$ de valor $v_k$, chame de $P_k$ o débito confirmado, de $C_k$ o número de créditos feitos no recebedor e de $S$ o saldo de Rosa, que começou em $S_0$. O projeto promete quatro coisas:

1. **Um efeito:** $C_k \le 1$, sempre.
2. **Sem invenção:** $C_k \le P_k$, sempre. Ninguém recebe o que não saiu.
3. **Conservação:** $S + \sum_k v_k C_k + \sum_k v_k (P_k - C_k) = S_0$, sempre. A segunda soma é o dinheiro em trânsito.
4. **Conclusão:** se $P_k = 1$ e as quedas param, então $C_k = 1$ em algum momento.

As três primeiras são de segurança, e a quarta é de progresso. Escrever a terceira obriga a dar nome ao que está no caminho. Muita conferência de fim de dia acusa diferença só porque ninguém deu esse nome.

## O juiz fraco aprova o defeito forte
Quem decide se um teste passou é o **oráculo**. Barr e colegas dedicaram uma revisão inteira a ele, porque gerar entradas ficou barato e dizer qual saída é a certa continua caro [@barr2015, p. 1]. O programa compara três oráculos diante de cinco finais possíveis, com um pedido repetido e outro não.

```python rodar
def soma_fecha(saldos, pedidos):
    return sum(saldos.values()) == 300


def ninguem_negativo(saldos, pedidos):
    return min(saldos.values()) >= 0


def igual_ao_modelo(saldos, pedidos):
    modelo = {"Ana": 100, "Rosa": 100, "Davi": 100}
    for de, para, valor in {p[0]: p[1:] for p in pedidos}.values():
        modelo[de] -= valor
        modelo[para] += valor
    return saldos == modelo


pedidos = [
    ("k1", "Rosa", "Davi", 40),
    ("k1", "Rosa", "Davi", 40),
    ("k2", "Ana", "Davi", 10),
]
defeitos = {
    "certo": {"Ana": 90, "Rosa": 60, "Davi": 150},
    "sumiu dinheiro": {"Ana": 90, "Rosa": 60, "Davi": 110},
    "pagou duas vezes": {"Ana": 90, "Rosa": 20, "Davi": 190},
    "conta trocada": {"Ana": 130, "Rosa": 60, "Davi": 110},
    "nada aconteceu": {"Ana": 100, "Rosa": 100, "Davi": 100},
}
print(f"{'':18}soma  negativo  modelo")
for nome, saldos in defeitos.items():
    notas = [
        "passa" if f(saldos, pedidos) else "acusa"
        for f in (soma_fecha, ninguem_negativo, igual_ao_modelo)
    ]
    print(f"{nome:18}{notas[0]:6}{notas[1]:10}{notas[2]}")
```

A soma, que é a conferência mais popular, só pega o dinheiro que evapora. Pagar duas vezes conserva a soma: saiu mais de Rosa e entrou mais em Davi. Trocar a conta também conserva. E "nada aconteceu" passa nas duas primeiras colunas, porque um sistema parado nunca viola segurança. O **modelo de referência**, um programa tão simples que cabe em cinco linhas e dispensa quedas, acusa os quatro.

O nó do S3 usa essa ideia em escala. O modelo de uma árvore de armazenamento inteira é uma tabela de chave e valor na memória, e todos os modelos somam cerca de 1% do tamanho do código [@bornholt2021, p. 2]. Na empresa estudada por Goldstein, comparar com um modelo também foi o tipo de propriedade mais usado [@goldstein2024, p. 6].

Há um cuidado que o programa revela na linha do modelo: ele agrupa os pedidos por chave. O modelo precisa saber o que é repetição. Se você copiar para ele a mesma lógica do programa, os dois erram juntos.

## Achar a sequência é metade; encolher é a outra
Uma ferramenta de teste por propriedade sorteia sequências até uma violar a lei e depois a **encolhe**. A sequência sorteada é ruim de ler; a encolhida conta uma história. O programa testa um pagamento com devolução e uma decisão que parece inofensiva: ao devolver, ele retira a chave da lista de pagos.

```python rodar
import random


def programa(passos):
    saldo, pagos = 100, set()
    for acao, chave in passos:
        if acao == "pagar" and chave not in pagos:
            saldo -= 10
            pagos.add(chave)
        elif acao == "devolver" and chave in pagos:
            saldo += 10
            pagos.discard(chave)
    return saldo


def modelo(passos):
    pagos, devolvidos = set(), set()
    for acao, chave in passos:
        if acao == "pagar":
            pagos.add(chave)
        elif chave in pagos:
            devolvidos.add(chave)
    return 100 - 10 * len(pagos - devolvidos)


def falha(passos):
    return programa(passos) != modelo(passos)


def encolher(passos):
    n = 0
    while n < len(passos):
        menor = passos[:n] + passos[n + 1 :]
        passos, n = (menor, 0) if falha(menor) else (passos, n + 1)
    return passos


def procurar(tamanho):
    dado = random.Random(7)
    for tentativa in range(1, 1000):
        passos = [
            (
                dado.choice(["pagar", "devolver"]),
                dado.choice(["k1", "k2", "k3"]),
            )
            for _ in range(tamanho)
        ]
        if falha(passos):
            return tentativa, passos


tentativa, passos = procurar(12)
print("falhou na tentativa", tentativa, "com", len(passos), "passos")
for acao, chave in encolher(passos):
    print(" ", acao, chave)
```

De doze passos sobram três, e a história é boa: pagar, devolver e receber de novo o *primeiro* pedido, atrasado em alguma fila. O programa esqueceu a chave e debitou outra vez. É por isso que a tabela da aula guarda `devolvido` como estado, em vez de apagar a linha.

O encolhimento feito aqui é o mais simples: tira um passo, vê se ainda falha, repete. O resultado é mínimo em um sentido preciso: nenhum passo *sozinho* pode sair. Não há garantia de que seja a menor falha existente. Hughes, um dos autores do QuickCheck, conta por que isso importa. Na Klarna, empresa sueca de faturamento para lojas virtuais, arquivos do banco se corrompiam de tempos em tempos. Um especialista passou seis semanas investigando, e a melhor teoria envolvia arquivos perto de 1 GB. Com chamadas sorteadas em paralelo e encolhidas, dois defeitos apareceram em cerca de dez minutos de teste cada um, com no máximo *um* registro no banco e cinco ou seis chamadas [@hughes2016, p. 15]. O tamanho do arquivo era coincidência. A sequência curta mostrou o que importava.

No nó do S3, a primeira sequência que revelou um dos defeitos tinha 61 operações, com nove quedas. Encolhida, ficou com seis operações e uma queda [@bornholt2021, p. 7].

## Verificar o que as pessoas viram
Os testes acima abrem o sistema e leem o saldo por dentro. Um cliente não pode fazer isso. Ele tem um **histórico**: quando perguntou, quando ouviu a resposta e o que ela dizia. Um histórico é aceitável se existe *alguma* ordem das operações que respeite o tempo real e explique cada resposta. É a linearizabilidade, tratada em [aula:cap] e em [aula:quorum].

O que torna pagamentos difíceis aqui é a operação sem resposta. Não se pode supor que ela falhou nem que aconteceu. A saída é dizer a verdade: ela começou em um instante e *nunca terminou* de ser observada. O verificador fica livre para encaixá-la em qualquer momento depois do início, ou em nenhum.

```python rodar
INFINITO = 10**9


def explica(historia, saldo=100):
    def tentar(faltam, saldo):
        if all(fim == INFINITO for _, _, fim, _ in faltam):
            return []
        limite = min(fim for _, _, fim, _ in faltam)
        for op in faltam:
            nome, inicio, fim, valor = op
            if inicio > limite:
                continue
            resto = [o for o in faltam if o is not op]
            if nome == "pagar":
                volta = tentar(resto, saldo - valor)
            elif valor == saldo:
                volta = tentar(resto, saldo)
            else:
                continue
            if volta is not None:
                return [f"{nome} {valor}", *volta]
        return None

    return tentar(historia, saldo)


historias = {
    "tudo respondeu": [("pagar", 0, 2, 40), ("ler", 3, 4, 60)],
    "leitura velha": [("pagar", 0, 2, 40), ("ler", 3, 4, 100)],
    "sem resposta, leu 60": [
        ("pagar", 0, INFINITO, 40),
        ("ler", 3, 4, 60),
    ],
    "sem resposta, leu 100": [
        ("pagar", 0, INFINITO, 40),
        ("ler", 3, 4, 100),
    ],
    "voltou no tempo": [
        ("pagar", 0, INFINITO, 40),
        ("ler", 3, 4, 60),
        ("ler", 5, 6, 100),
    ],
}
for nome, historia in historias.items():
    ordem = explica(historia)
    print(f"{nome:22} {'nenhuma ordem explica' if ordem is None else ordem}")
```

Leia as três últimas linhas. Um pagamento sem resposta combina com a leitura de 60 e também com a de 100: nenhuma das duas acusa o sistema. Mas ler 60 e *depois* ler 100 não tem explicação. A primeira leitura decidiu que o pagamento aconteceu, e ele não pode desacontecer. Quem trata o silêncio como falha acusaria a primeira história, que é inocente.

```svg alt="Linha do tempo com três faixas. Um pagamento de 40 começa e não tem fim, desenhado com borda aberta à direita. Uma leitura devolve 60 e outra, mais tarde, devolve 100. A segunda leitura está marcada com um X" legenda="A barra aberta pode ter efeito em qualquer ponto à direita do começo. A leitura de 60 obriga o efeito a estar antes dela. Por isso a leitura de 100, mais tarde, não cabe em nenhuma ordem."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M20 206H384" stroke="#a9b7c6" stroke-width="2"/><path d="M388 206l-9-5v10z" fill="#a9b7c6"/><text x="372" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo</text><text x="20" y="24" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">pagar 40</text><path d="M380 34H30v28H380" fill="#3a3213" stroke="#facc15" stroke-width="2.5"/><path d="M380 34V62" stroke="#facc15" stroke-width="2" stroke-dasharray="3 5"/><text x="205" y="54" font-size="15" fill="#facc15" text-anchor="middle">sem resposta: pode valer a qualquer hora</text><rect x="140" y="92" width="80" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="180" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">leu 60</text><rect x="280" y="144" width="80" height="30" rx="4" fill="#3b1f24" stroke="#fb8b8b" stroke-width="2" /><text x="320" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">leu 100</text><path d="M140 88V206" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M368 146l14 24M382 146l-14 24" stroke="#fb8b8b" stroke-width="4"/><text x="134" y="190" font-size="15" fill="#34d399" text-anchor="end">já tinha valido</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M30 206H140"/></circle></svg>
```

O programa tenta todas as ordens, e isso tem preço. Decidir se um histórico qualquer é linearizável é um problema NP-completo, resultado de Gibbons e Korach que Lowe retoma ao comparar algoritmos; com um registrador simples e número fixo de processos, há algoritmo rápido [@lowe2016, p. 3]. Para transações, Biswas e Enea mostraram que alguns níveis fracos se verificam em tempo polinomial, e que a verificação de instantâneo é NP-completa em geral [@biswas2019, p. 1].

A resposta prática de Kingsbury e Alvaro foi mudar a pergunta. No verificador Elle, as operações são escolhidas para deixar rastro, por exemplo acrescentar um número único a uma lista. Quem lê a lista descobre quem veio antes de quem, e procurar anomalia vira procurar ciclo em um grafo, em tempo linear [@kingsbury2020, p. 278]. Há uma lição de projeto aí: **um sistema cujos efeitos deixam identidade é mais verificável**. A chave que acompanha cada crédito serve ao recebedor e também a quem audita.

## O modelo pequeno que visita tudo
Os testes de código param na amostra. Um **modelo** descreve só as decisões: quais estados existem e quais passos são permitidos em cada um. Como é pequeno, uma máquina visita *todos* os estados alcançáveis. O programa faz isso para um pagamento, em largura, de modo que o primeiro erro encontrado é também o mais curto.

```python rodar
from collections import deque


def vizinhos(estado, lembra, junto):
    fato, aviso, visto, enviado, credito = estado
    if fato == "novo":
        yield (
            "confirmar",
            ("pago", True, visto, enviado, credito)
            if junto
            else ("meio", False, visto, enviado, credito),
        )
    if fato == "meio":
        yield "avisar", ("pago", True, visto, enviado, credito)
        yield "cair", ("pago", False, visto, enviado, credito)
    if aviso and not enviado:
        yield (
            "entregar",
            (
                fato,
                aviso,
                True,
                enviado,
                credito if visto and lembra else credito + 1,
            ),
        )
    if visto and not enviado:
        yield "marcar", (fato, aviso, visto, True, credito)


def explorar(lembra=True, junto=True):
    inicio = ("novo", False, False, False, 0)
    antes, fila = {inicio: None}, deque([inicio])
    while fila:
        estado = fila.popleft()
        saidas = list(vizinhos(estado, lembra, junto))
        parou = not saidas and estado[4] != 1
        if estado[4] > 1 or parou:
            caminho = []
            while antes[estado]:
                acao, estado = antes[estado]
                caminho.insert(0, acao)
            return f"{'parou sem crédito' if parou else 'crédito em dobro'}: {', '.join(caminho)}"
        for acao, novo in saidas:
            if novo not in antes:
                antes[novo] = (acao, estado)
                fila.append(novo)
    return f"{len(antes)} estados, nenhum ruim"


print("completo:   ", explorar())
print("sem memória:", explorar(lembra=False))
print("sem outbox: ", explorar(junto=False))
```

A queda quase não aparece no texto do modelo. Parar entre `entregar` e `marcar` é, do ponto de vista do desenho, não ter feito `marcar` ainda. Como `entregar` continua permitido, a repetição já está ali, *sem limite de vezes*. Só no desenho sem outbox a queda precisa de um passo próprio, porque ali ela destrói uma informação que estava só na memória.

O modelo achou também um erro de outra família. "Parou sem crédito" não viola nenhuma regra de segurança. É um estado sem saída, e só aparece porque o programa pergunta se todo estado final é um bom final.

Quem faz isso a sério usa uma linguagem própria. O trecho abaixo está em TLA+, para leitura; ele não é executado aqui.

```tla
---- MODULE Pagamento ----
EXTENDS Naturals
CONSTANT Chaves
VARIABLES pago, aviso, visto, enviado, credito

Init == /\ pago = {} /\ aviso = {} /\ visto = {} /\ enviado = {}
        /\ credito = [k \in Chaves |-> 0]

Confirmar(k) == /\ k \notin pago
                /\ pago' = pago \cup {k}
                /\ aviso' = aviso \cup {k}
                /\ UNCHANGED <<visto, enviado, credito>>

Entregar(k) == /\ k \in aviso \ enviado
               /\ credito' = IF k \in visto THEN credito
                             ELSE [credito EXCEPT ![k] = @ + 1]
               /\ visto' = visto \cup {k}
               /\ UNCHANGED <<pago, aviso, enviado>>

Marcar(k) == /\ k \in visto \ enviado
             /\ enviado' = enviado \cup {k}
             /\ UNCHANGED <<pago, aviso, visto, credito>>

Next == \E k \in Chaves : Confirmar(k) \/ Entregar(k) \/ Marcar(k)
UmEfeito == \A k \in Chaves : credito[k] <= 1
====
```

Repare que `Confirmar` muda `pago` e `aviso` no mesmo passo: é o outbox. E `Entregar` muda `credito` e `visto` no mesmo passo: é a transação do recebedor. Os dois lugares em que o desenho exige atomicidade estão à vista. No código eles ficam a dezenas de linhas de distância.

## A prova que vale para qualquer número de quedas
Visitar estados cobre uma chave, ou três, ou cinco. Uma prova por indução cobre todas. Ela segue o método usual: achar uma afirmação que vale no começo e que nenhum passo consegue estragar.

::: teorema Segurança do desenho
No modelo acima, com qualquer conjunto de chaves e qualquer número de repetições e quedas, valem sempre $C_k \le 1$, $C_k \le P_k$ e a conservação.
:::
::: demonstracao
Escreva $A_k$, $V_k$ e $E_k$ para "há aviso", "o recebedor viu" e "está marcado", valendo 0 ou 1. A afirmação que se conserva é
$$ I:\quad A_k = P_k, \qquad C_k = V_k, \qquad V_k \le A_k, \qquad E_k \le V_k \qquad \text{para toda chave } k. $$
**Começo.** Tudo é zero, e $I$ vale.

**Confirmar(k).** Só ocorre com $P_k = 0$. Por $I$, $A_k = 0$, e portanto $V_k = C_k = E_k = 0$. Depois do passo, $P_k = A_k = 1$ e o resto não mudou. $I$ vale.

**Entregar(k).** Só ocorre com $A_k = 1$. Se $V_k = 1$, nada muda. Se $V_k = 0$, então $C_k = 0$, e o passo faz os dois virarem 1 juntos. Continua valendo $V_k = 1 \le A_k$. $I$ vale.

**Marcar(k).** Só ocorre com $V_k = 1$, e faz $E_k = 1$. $I$ vale.

**Queda.** Não muda nenhum valor gravado, pois cada passo é uma transação: ou aconteceu inteiro, ou não aconteceu. $I$ vale.

De $I$ sai $C_k = V_k \le A_k = P_k \le 1$, que são as duas primeiras promessas. Para a terceira, note que só `Confirmar` altera $S$, subtraindo $v_k$ no mesmo passo em que $P_k$ vira 1. Logo $S = S_0 - \sum_k v_k P_k$, e a conservação é uma reescrita dessa igualdade.
:::

::: teorema Conclusão
Se a partir de algum instante não há mais quedas, o publicador continua rodando e cada entrega tentada acaba respondida, então toda chave com $P_k = 1$ chega a $C_k = E_k = 1$.
:::
::: demonstracao
Por $I$, $P_k = 1$ dá $A_k = 1$. Enquanto $E_k = 0$, `Entregar(k)` está permitido, e o publicador, que percorre os não marcados, acaba executando esse passo. Daí $V_k = 1$, que nunca volta a 0. Agora `Marcar(k)` está permitido e continua assim até acontecer. Quando acontece, $E_k = 1$, e por $I$ temos $C_k = V_k = 1$.
:::

O ganho sobre o teste é a palavra *qualquer*. O preço está nas hipóteses, e vale listá-las em voz alta, porque cada uma é um jeito de o projeto falhar com a prova intacta:

| A prova supõe | Vira falso quando |
|---|---|
| cada passo é atômico e durável | o banco ou o disco descumpre a promessa |
| o recebedor credita e lembra em um passo só | a memória dele está em outro lugar, ou expira |
| a chave identifica uma intenção | o aplicativo gera chave nova a cada toque |
| as quedas param e o publicador volta | ninguém percebe que ele está parado |

## A ponte entre o modelo e o código
O teorema é sobre o modelo. Quem garante que o programa se comporta como ele? Uma ponte barata é a **validação de rastro**: o programa registra cada passo que deu, e um verificador confere se o modelo permitiria aquela sequência.

```python rodar
def permitido(estado, acao):
    pago, visto, enviado = estado
    if acao == "confirmar" and not pago:
        return (True, visto, enviado)
    if acao == "entregar" and pago and not enviado:
        return (pago, True, enviado)
    if acao == "marcar" and visto and not enviado:
        return (pago, visto, True)
    return None


def conferir(rastro):
    estados = {}
    for n, (acao, chave) in enumerate(rastro, 1):
        novo = permitido(estados.get(chave, (False, False, False)), acao)
        if novo is None:
            return f"linha {n}: o modelo não permite {acao} {chave}"
        estados[chave] = novo
    return f"{len(rastro)} linhas aceitas"


com_queda = [
    ("confirmar", "k1"),
    ("entregar", "k1"),
    ("entregar", "k1"),
    ("marcar", "k1"),
]
marca_antes = [
    ("confirmar", "k1"),
    ("marcar", "k1"),
    ("entregar", "k1"),
]
sem_registro = [
    ("confirmar", "k1"),
    ("entregar", "k1"),
    ("marcar", "k1"),
    ("confirmar", "k2"),
]
for nome, rastro in [
    ("com queda", com_queda),
    ("marca antes", marca_antes),
    ("k2 parado", sem_registro),
]:
    print(f"{nome:12}", conferir(rastro))
```

A primeira linha tem uma queda no meio e é aceita, porque o modelo permite entregar duas vezes. A segunda é recusada na linha exata em que o código saiu do desenho. A terceira mostra o limite: `k2` foi confirmado e abandonado, e o rastro é aceito, porque cada passo dado era legal. O rastro prova que o programa não fez nada proibido *nesta execução*. Não prova que fez o que devia.

Cirstea e colegas aplicaram a técnica a vários programas distribuídos e encontraram diferenças entre código e especificação em todos eles. Eles também avisam que um rastro com pouca informação pode ser aceito por engano [@cirstea2024, p. 11]. Howard e colegas levaram a ideia para a integração contínua de um sistema em produção, com 63 mil linhas de C++, e acharam seis defeitos sutis antes que chegassem a clientes [@howard2024, p. 1]. O modelo explorou ordens de grandeza mais estados do que os testes do código [@howard2024, p. 9].

## O que a regra brasileira pede, linha por linha
Os textos abaixo foram lidos na versão vigente em 26 de dezembro de 2026, no portal de normas do Banco Central. Eles valem para as instituições que cada norma alcança; confirme com o jurídico se a sua é uma delas.

**Reconhecer a repetição é obrigação escrita.** O regulamento do SPI, o sistema que liquida o Pix, define idempotência como o princípio pelo qual uma operação pode ser repetida muitas vezes com o mesmo resultado (art. 2º, XVII). E impõe a participantes diretos e indiretos o dever de preparar seus sistemas para isso, tratando pedidos em duplicidade *com a repetição da resposta anterior* (art. 17, IV) [@bcb195]. Compare com o código: `INSERT OR IGNORE` evita o segundo efeito, mas a aula não guarda a resposta. A norma pede as duas coisas.

**Receber não é liquidar.** O código de envio bem-sucedido confirma que a mensagem foi gravada e *será* processada (art. 35). A ordem que passa do tempo máximo é rejeitada pelo sistema (art. 42). Liquidada, ela é irrevogável e incondicional (art. 40) [@bcb195]. São três respostas diferentes, e só a segunda e a terceira encerram a dúvida. É por isso que `pendente` precisa ser um estado gravado.

**Desfazer é outro pagamento, com condições.** A devolução pressupõe saldo na conta de quem recebeu e deve começar em até 90 dias (art. 41-A). O mecanismo especial cobre falha operacional nos sistemas de um participante (art. 41-B, II), e exclui dessa hipótese o Pix iniciado corretamente e creditado no valor indicado (art. 41-B, § 3º) [@bcb1]. Para o projeto, a consequência é dura: um crédito em dobro causado pelo seu publicador pode não ter volta, se o dinheiro já saiu da conta. A defesa que conta é a de antes.

**Há teste com número.** Para acessar diretamente o diretório de chaves do Pix, a instituição passa por testes de funcionalidade e depois por um teste de capacidade: ao menos mil, 2 mil ou 4 mil consultas por minuto, conforme o número de contas, durante dez minutos (arts. 6º e 23) [@bcbin508]. É prova de vazão, e não de queda.

**O teste de queda entra pelo relatório.** A Resolução CMN 4.893, com a redação de dezembro de 2025, manda incluir no relatório anual os resultados dos testes de continuidade, com cenários de indisponibilidade causada por incidentes (art. 8º, § 1º, IV) [@cmn4893]. A Resolução BCB 85 traz regra equivalente para instituições de pagamento e outras que ela lista [@bcb85]. O texto pede o resultado, e não diz qual método usar. Quem chega com os pontos de queda, a matriz de defeitos plantados e as hipóteses da prova tem o que anexar.

### A frase do contrato que os dois lados assinaram
A obrigação de repetir a resposta anterior está escrita na norma. No contrato entre as duas instituições, ela virou "trata duplicidades". Cada lado leu o que lhe convinha, sem perceber que era uma leitura.

Iná poderia abrir a conversa com o artigo na mão. Teria razão, e Gisele responderia por meio do jurídico, em trinta dias. Gisele também tem um bom motivo para se fechar: o sistema dela atende quarenta instituições, funciona há anos, e a última vez que alguém "só perguntou" terminou em auditoria.

A mensagem que saiu foi outra: "Gisele, testando o **nosso** lado, descobrimos que o resultado depende de por quanto tempo vocês lembram de uma chave. Hoje não sabemos responder isso à nossa diretoria. Podemos mandar o mesmo pagamento de teste três vezes, com uma hora e com 25 horas de intervalo? Mando os resultados a vocês primeiro".

O pedido é pequeno, começa pela própria lacuna e promete que ela não será surpreendida. Também tem um custo. Se o teste mostrar um defeito do lado de lá, Iná terá dado ao parceiro alguns dias para se explicar antes de avisar outras instituições. Ela combinou o prazo antes, dois dias, e disse a Gisele que o risco subiria com ou sem resposta. Cortesia com prazo é diferente de silêncio combinado.

# quebre
## Quatro ferramentas olharam para o mesmo lugar e não viram
O TigerBeetle é um banco de dados feito para contabilidade: ele guarda contas e transferências, e quase nada mais. É testado com dedicação incomum. Um simulador reproduz um grupo inteiro de máquinas, com relógio, disco e rede defeituosos, e repete qualquer execução a partir de um número. Em 2025, a equipe pagou uma análise externa ao Jepsen, projeto de Kyle Kingsbury.

O resultado principal foi favorável: a partir da versão 0.16.26, o que se observou era compatível com a consistência forte prometida, sob quedas, partições, relógios errados e disco corrompido [@jepsentiger, §4]. A parte instrutiva é a exceção. Consultas com dois filtros devolviam listas *incompletas*, com o grupo saudável, sem falha nenhuma. A equipe tinha quatro testes com entrada sorteada que faziam consultas [@jepsentiger, §3.6].

A equipe explicou o motivo em público. Para facilitar a conferência, o gerador criava objetos que ficavam sempre *vizinhos* em cada índice. O defeito só aparecia quando os índices tinham registros intercalados [@tigerblog]. O sorteio era intenso, mas acontecia dentro de um corredor.

```svg alt="Dois índices lado a lado, em duas situações. À esquerda, o que o gerador criava: os registros procurados ficam juntos nos dois índices. À direita, o que o defeito exigia: registros procurados intercalados com outros" legenda="Quadrados amarelos são os registros que a consulta procura. À esquerda a busca nunca precisa saltar, e o trecho defeituoso não roda. À direita ela salta, e o defeito aparece."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="98" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">o que era gerado</text><text x="14" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">índice 1</text><rect x="14" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="35" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="56" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="77" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="98" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="119" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="140" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="161" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="14" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">índice 2</text><rect x="14" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="35" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="56" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="77" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="98" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="119" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="140" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="161" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">o que faltava</text><text x="214" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">índice 1</text><rect x="214" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="235" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="256" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="277" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="298" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="319" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="340" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="361" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="214" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">índice 2</text><rect x="214" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="235" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="256" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="277" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="298" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="319" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="340" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="361" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><path d="M200 14V170" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="98" y="196" font-size="15" fill="#34d399" text-anchor="middle">vizinhos: passa</text><text x="298" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">saltos: falha</text><path d="M223 90Q254 116 286 90" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M286 90Q318 116 349 90" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M223 90Q254 116 286 90Q318 116 349 90"/></circle></svg>
```

O mesmo relatório traz um segundo exemplo. O simulador corrompia o disco em blocos inteiros. Blocos inteiros quebram a soma de verificação, que aciona o reparo. O analista virou *um bit* em uma área de preenchimento que a soma não cobria, e o servidor parou ao iniciar [@jepsentiger, §3.7]. A falha mais violenta era a mais fácil de tratar.

O caso não é isolado. A equipe do S3 conta um defeito que os próprios testes deveriam ter pego e só apareceu na leitura do código. Todos os testes usavam uma memória auxiliar muito grande, e o trecho que roda quando ela *não* tem o dado quase nunca era alcançado. Reduzido o tamanho, a ferramenta achou o defeito sozinha [@bornholt2021, p. 11].

Tire três lições para o seu projeto. O gerador precisa de juiz: meça com que frequência cada situação difícil *aconteceu*, e não quantos testes rodaram. A equipe do FoundationDB faz isso com marcas no código que contam em quantas simulações uma condição rara ocorreu [@zhou2021, p. 9]. A segunda: o atalho que facilita a conferência costuma estreitar a entrada. A terceira: chame alguém de fora. O teste do Jepsen achou o que achou porque foi escrito a partir da documentação, por quem não conhecia os atalhos.

Um registro sobre a fonte: a análise foi paga pela empresa analisada, segundo uma política de ética publicada, e os dois lados divulgaram os defeitos. Isso não invalida o achado. Pede que você leia "nenhum outro defeito" como "nenhum outro encontrado", que é também o que o relatório diz.

## O sistema provado também tinha defeitos
Em 2017, Fonseca e colegas examinaram três sistemas distribuídos com prova verificada por máquina. Leram código, testaram e acharam 16 defeitos, alguns capazes de derrubar servidores ou devolver resposta errada. Nenhum estava nos protocolos provados [@fonseca2017, p. 1].

```svg alt="Barras com a origem dos 16 defeitos: 11 na camada que liga a prova ao sistema operacional, 3 nas ferramentas de verificação, 2 na especificação e 0 no protocolo provado" legenda="Conte onde a prova terminava. O miolo ficou limpo, e tudo o que quebrou estava na borda: o que a prova supunha e ninguém conferiu."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="168" y="36" font-size="15" fill="#e6edf3" text-anchor="end">ligação com o sistema</text><rect x="180" y="16" width="176" height="30" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="366" y="37" font-size="18" fill="#fb8b8b" text-anchor="start" font-weight="700">11</text><text x="168" y="82" font-size="15" fill="#e6edf3" text-anchor="end">ferramentas</text><rect x="180" y="62" width="48" height="30" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="238" y="83" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">3</text><text x="168" y="128" font-size="15" fill="#e6edf3" text-anchor="end">especificação</text><rect x="180" y="108" width="32" height="30" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="222" y="129" font-size="18" fill="#c084fc" text-anchor="start" font-weight="700">2</text><text x="168" y="174" font-size="15" fill="#e6edf3" text-anchor="end">protocolo provado</text><path d="M180 154v30" stroke="#34d399" stroke-width="4"/><text x="192" y="175" font-size="18" fill="#34d399" text-anchor="start" font-weight="700">0</text></svg>
```

O estudo costuma ser citado para os dois lados, e os dois recortes estão errados. Ele não mostra que provar é inútil: oito meses de busca não acharam um único defeito de protocolo, enquanto uma amostra de 555 relatos em quatro sistemas sem prova continha 12 [@fonseca2017, p. 12]. Também não mostra que o provado está certo. Mostra que a prova *muda o endereço* do risco. Ele vai para a especificação, para o adaptador e para as hipóteses. No nosso desenho, isso tem nome: a transação do recebedor, a vida da chave e o vigia do publicador.

Um dos 16 merece atenção especial de quem trabalha com pagamentos. Um dos sistemas tinha, no código, a proteção contra pedidos repetidos, mas a especificação não a exigia. Os pesquisadores mudaram sete linhas, desligaram a proteção, e a verificação *continuou passando*. O programa que executaria duas vezes o mesmo pedido estava provado, porque ninguém tinha escrito que isso era proibido [@fonseca2017, p. 9]. Os desenvolvedores responderam que essa garantia nunca fez parte do que prometiam. A lição serve para qualquer método desta aula: estrague a proteção de propósito e confira se algo reclama. É o teste de mutação da parte "Veja rodar", aplicado à prova.

A mesma mudança de endereço explica por que Newcombe e colegas, entusiastas da especificação na AWS, listaram o que ela não alcança: degradações que se sustentam sozinhas, como a repetição de pedidos que alimenta a própria lentidão [@newcombe2015, p. 5]. É o assunto de [aula:cascata], e nenhum teorema desta aula o toca.

## O chão também cede
Toda a prova apoia-se em "a transação é atômica e durável". Zheng e colegas testaram essa frase. Eles simularam cortes de energia *limpos*, o caso mais bem-comportado, em oito bancos de dados muito usados, abertos e comerciais. Os oito mostraram algum comportamento errado [@zheng2014, p. 449]. Um dos defeitos aparecia em 0,05% das execuções [@zheng2014, p. 461].

Rebello e colegas olharam um degrau abaixo: o que acontece quando o pedido de gravar de verdade, `fsync`, *falha*. Estudaram três sistemas de arquivos e cinco programas, entre eles PostgreSQL, SQLite e Redis. Nenhuma das estratégias encontradas era suficiente, e o desfecho podia ser perda ou corrupção de dados [@rebello2020].

São estudos de 2014 e 2020, sobre as versões da época. Não servem para dizer que o banco de hoje é ruim. Servem para calibrar a frase "o banco garante". A garantia é um produto de software sobre um disco e tem taxa de defeito. A conferência diária do projeto é a peça que não depende dela, porque compara duas gravações feitas por instituições diferentes.

## A conferência é uma peça, e quem a opera é Zuleica
Todas as camadas desta aula deixam algo passar, e o que passa chega a uma lista. Todo dia, às 9h, Zuleica recebe as diferenças entre os dois bancos. São umas 240 linhas. Em um dia comum, 238 são pagamentos em trânsito, que se resolvem sozinhos. Duas pedem ação.

No segundo mês, em um dia 12, ela marcou como "em trânsito" um crédito repetido de 40 para Davi, a quem Rosa tinha pagado. O engano apareceu nove dias depois. Na reunião, alguém disse: "a conferência devia ter pego".

Devia, e a frase esconde o resto do caminho. O aviso saiu duas vezes, com chaves diferentes, porque uma correção manual na fila tinha gerado chave nova. Nenhum teste cobria correção manual. Nenhum alarme olhava para valor e conta iguais no mesmo minuto. Zuleica foi a quinta camada a falhar e a única que tinha nome.

Jeremy Wolfe e colegas estudaram quem procura alvos raros em imagens, como em bagagens e exames. Quando o alvo aparece em 1% ou 2% das vezes, as pessoas o perdem muito mais do que quando aparece em metade. Várias tentativas de levá-las a um critério melhor falharam. Funcionaram períodos curtos de treino com muitos alvos e resposta completa [@wolfe2007]. Lemos o resumo, e uma lista de pagamentos não é uma imagem. Mas a lista de Zuleica tem 0,8% de casos reais. Pedir a ela mais atenção é apostar no que costuma falhar.

O desafio da primeira passada já traz metade da saída. Um pagamento pendente há menos de 10 minutos não é erro. Com essa regra aplicada **antes** da lista, sobram nove linhas, e duas são reais. O trabalho muda de natureza. O custo é que uma perda verdadeira demora 10 minutos a mais para aparecer, e que alguém precisa cuidar da regra, porque um filtro errado esconde sem avisar. A outra metade foi ideia dela: toda semana, Iná planta duas diferenças falsas, e Zuleica sabe que elas existem, embora não saiba quais são. O teste é da lista, e não dela. Isso foi combinado por escrito.

### O telefonema para Davi
Falta a parte que nenhuma prova desta aula cobre. Davi já gastou os 40. O banco errou, e o dinheiro não era dele.

Alguém propõe debitar a conta e pronto. Outra pessoa propõe esquecer, porque a ligação custa mais do que 40. A primeira trata Davi como quem fez algo errado. A segunda parece generosa, e deixa sem resposta o próximo caso, de 4 mil. Antes de qualquer das duas, o jurídico diz o que o banco pode fazer sem autorização da pessoa. Só então alguém liga:

"Davi, no dia 12 creditamos duas vezes o mesmo pagamento de 40. O erro foi nosso, e a Rosa não pagou a mais. Precisamos acertar isso com você. Se devolver agora aperta, combinamos uma data. Nada sai da sua conta sem você saber. Tem alguma cobrança que caiu por causa disso?"

A última pergunta é a que mais ensina o projeto. Um crédito errado não termina no saldo: a pessoa decide com base nele, como em [aula:lerescrita]. E quem liga leva no bolso um limite combinado, até quanto pode perdoar sem perguntar a ninguém. Sem isso, a empresa manda uma pessoa pedir desculpas e lhe tira o poder de consertar.

## O cenário de falha que o ambiente de teste não deixa ver
Meiklejohn propôs injetar falhas nas chamadas entre serviços já durante o desenvolvimento, dentro do teste funcional, e levou a técnica a uma empresa de entregas com mais de 500 serviços. O primeiro resultado foi estranho: *menos* falhas do que o esperado. Olhando de perto, muitos testes chamavam dependências que nem estavam simuladas. Elas já respondiam erro o tempo todo, e os testes passavam assim mesmo [@meiklejohn2024, p. 101]. Injetar falha em quem já está falhando não ensina nada.

Batista chegou a uma cautela parecida em um contexto distante. Sua dissertação no INPE construiu um injetor que se coloca no canal entre os subsistemas de um nanossatélite e atrasa, trava ou altera mensagens. Ele funciona, e mesmo assim medir a cobertura e definir o propósito do teste continuam por conta de quem testa [@batista2019, p. 43].

A regra prática cabe em uma frase: antes de derrubar, confirme que o cenário *sem* queda faz o que diz. O primeiro item da lista da aula, `nenhum`, existe para isso.

## Onde o projeto para e outro assunto começa
Derrubar partes da produção para aprender é outra atividade, com hipótese, limite de dano e hora de parar, e está em [aula:caos]. Aqui falamos do que se prova *antes* de publicar. As duas se completam: este projeto não vê configuração, capacidade nem gente. Aquela raramente encontra uma ordem de eventos que ocorre uma vez em um milhão.

# agora
## Exercícios
::: exercicio Que frase o teste sustenta?
O programa da aula passou. Diga se cada frase está sustentada: (a) "nestes quatro cenários, com um pagamento, o efeito foi único"; (b) "o pagamento aguenta qualquer queda"; (c) "o dinheiro sobrevive a uma falta de energia".
:::
::: solucao
(a) Sim, é o que foi executado. (b) Não: foram três pontos, uma queda por vez e um pagamento só. A tabela do mundo pequeno mostra um defeito invisível nesse tamanho. O teorema da parte "Linha a linha" sustenta "qualquer número de quedas", mas para o *modelo*. (c) Não: o banco estava na memória, e a queda era uma exceção.
:::

::: exercicio Conte os cenários
Seu fluxo tem 40 passos. Quantos cenários há com exatamente uma queda? E com exatamente duas? Se cada um leva 0,2 segundo, dá para rodar todos em cada envio de código?
:::
::: solucao
Com uma, 40. Com duas, $\binom{40}{2} = 780$. Juntos são 820 cenários e 164 segundos. Cabe em uma rotina noturna e pesa em cada envio. Uma divisão razoável: todas as quedas simples a cada envio, e as duplas à noite. Com três quedas seriam mais 9.880, e aí o sorteio passa a ser a escolha melhor.
:::

::: exercicio Quantos sorteios bastam?
Você quer exercitar 200 combinações de operação e ponto de queda. Cada teste sorteado exercita uma combinação dada com probabilidade de pelo menos 2%. Quantos testes dão 99,9% de chance de exercitar todas?
:::
::: solucao
Com $m = 200$, $p = 0{,}02$ e $\varepsilon = 0{,}001$:
$$ N \ge \frac{\ln 200 + \ln 1000}{0{,}02} = \frac{5{,}298 + 6{,}908}{0{,}02} \approx 610{,}3. $$
São 611 testes. Se fossem 2.000 combinações, com a mesma probabilidade, seriam 726: dez vezes mais alvos por 19% mais testes. Se $p$ caísse para 0,2%, seriam 6.104. Trabalhe no gerador antes de comprar máquina.
:::

::: exercicio O silêncio não é recusa
A saga da aula devolve o dinheiro quando há recusa. Alguém propõe devolver também quando a espera passa do limite. Mostre em código para quais atrasos isso cria dinheiro.
:::
::: solucao
O programa compara as duas políticas. "Efeitos" soma crédito e devolução; o certo é sempre 1.

```python rodar
from itertools import product


def mundo(atraso_do_credito, espera, politica):
    credito_chega = atraso_do_credito is not None
    devolveu = politica == "devolve no silêncio" and (
        not credito_chega or atraso_do_credito > espera
    )
    if politica == "devolve na recusa":
        devolveu = not credito_chega
    return int(credito_chega) + int(devolveu)


for politica in ["devolve no silêncio", "devolve na recusa"]:
    print(politica)
    for espera, atraso in product([10, 40], [3, 25, None]):
        efeitos = mundo(atraso, espera, politica)
        destino = "recusado" if atraso is None else f"credita em {atraso} s"
        print(f"  espera {espera} s, {destino:14} efeitos: {efeitos}")
```

O erro acontece quando o crédito chega depois da espera. Aumentar a espera diminui os casos e não elimina nenhum tipo. Com a política da recusa, o número de efeitos não depende da espera, e é isso que se quer de uma regra de dinheiro. O preço é um pagamento que pode ficar pendente, e por isso existe um alarme de idade.
:::

::: exercicio Estenda a prova para a devolução (nível de qualificação)
Acrescente ao modelo o estado $R_k$, que vale 1 quando o dinheiro voltou para Rosa, e a decisão $D_k \in \{\text{aberta}, \text{creditar}, \text{recusar}\}$, tomada pelo recebedor uma única vez, na mesma transação em que ele processa a chave. A devolução só ocorre com $D_k = \text{recusar}$. Prove que $C_k + R_k \le 1$ sempre. Depois diga qual hipótese a política "devolve no silêncio" viola.
:::
::: solucao
Tome como afirmação conservada:
$$ J:\quad C_k = 1 \Rightarrow D_k = \text{creditar}, \qquad R_k = 1 \Rightarrow D_k = \text{recusar}, \qquad C_k, R_k \in \{0,1\}. $$
**Começo.** $C_k = R_k = 0$ e $D_k$ está aberta. $J$ vale.

**Processar(k).** Se $D_k$ está aberta, o recebedor escolhe. Ao escolher creditar, faz $C_k = 1$ no mesmo passo. Como $D_k$ estava aberta, $J$ garante $R_k = 0$, e $J$ continua valendo. Ao escolher recusar, só $D_k$ muda, e por $J$ tínhamos $C_k = 0$. Se $D_k$ já estava decidida, o recebedor repete a resposta anterior e nada muda.

**Devolver(k).** Ocorre com $D_k = \text{recusar}$ e $R_k = 0$, e faz $R_k = 1$. A condição e a mudança estão na mesma transação, então $R_k$ não passa de 1. $J$ vale.

$D_k$ nunca volta a aberta nem troca de valor. Como não pode ser creditar e recusar ao mesmo tempo, $C_k$ e $R_k$ não valem 1 juntos.

Devolver no silêncio executa `Devolver(k)` com $D_k$ ainda aberta. A segunda implicação de $J$ quebra nesse passo. Depois, `Processar(k)` pode escolher creditar, e a soma chega a 2. Note que a resposta repetida do recebedor é o que permite a Rosa descobrir $D_k$ mais tarde. É o mesmo comportamento que o regulamento do SPI pede.
:::

::: exercicio Julgue um histórico
Saldo inicial 100. Um pagamento de 40 começa no instante 0 e fica sem resposta. Outro, de 30, começa em 5 e termina em 7 com sucesso. Leituras: 100 entre 8 e 9; 70 entre 10 e 11; 30 entre 12 e 13. Existe ordem que explique? E se a leitura de 100 for retirada?
:::
::: solucao
Não existe. O pagamento de 30 terminou em 7, antes da leitura que começou em 8. Ela precisa enxergá-lo, então 100 é impossível. Sem essa leitura há explicação: 30 sai, lê-se 70, o pagamento de 40 tem efeito entre 10 e 13, lê-se 30. O pagamento sem resposta só se decidiu bem depois de começar, e isso é permitido.
:::

::: exercicio "Está garantido?"
Amanhã, a diretoria decide se o pagamento abre para todas as contas. Você provou todas as quedas simples, com dois pagamentos. Não testou processo morto. O parceiro respondeu por mensagem, sem teste, que lembra da chave por 24 horas. O diretor pergunta: "está garantido?". Escreva a resposta em até oito frases, para ser lida sem você na sala.
:::
::: solucao
Uma versão: "Recomendo abrir para 30% das contas amanhã e para todas em dez dias. Está provado que uma queda, em qualquer passo do nosso programa, não cobra nem credita duas vezes. Não está provado o que acontece quando a máquina desliga no meio; o teste fica pronto na quinta. Dependemos também de o parceiro lembrar da chave por 24 horas: ele disse que sim, e ainda não vimos o teste. Por isso, aviso com mais de 20 horas é consultado, e não reenviado. Se algo escapar, a conferência mostra no dia seguinte, e o valor por pagamento está limitado a 200 reais. Paro a abertura se houver um crédito em dobro ou mais de cinco pagamentos segurados em um dia. Quem decide parar é Iná, a qualquer hora, sem precisar de reunião."

**Correção, de 0 a 5.** Recomenda, em vez de só listar riscos (1). Separa o provado, o não testado e o que depende da palavra de outra pessoa (2). Diz o tamanho do dano possível e quem o vê primeiro (1). Dá o sinal de parada e o nome de quem pode parar (1). Vale no máximo 2 a resposta que diz "sim, está garantido" ou "nada é 100% garantido": a primeira é falsa, e a segunda não ajuda ninguém a decidir.
:::

## Um roteiro de pesquisa para seis semanas
**Pergunta.** Em fluxos de pagamento pequenos, qual conjunto de quedas acha mais defeitos plantados com o mesmo tempo de execução: pontos escolhidos por quem escreveu o código, todas as quedas simples, ou quedas sorteadas em pares?

**Material.** Três implementações abertas de outbox com consumidor idempotente, em linguagens diferentes. De cada uma, 20 versões estragadas segundo uma lista fechada *antes* de começar: ordem trocada, transação partida, chave esquecida, exceção engolida.

**Medida.** Defeitos achados por minuto de máquina e defeitos que nenhum método achou. Registre também quantas vezes cada passo foi interrompido, para separar "não passou por lá" de "passou e ninguém percebeu".

**Ameaças.** Defeito plantado pode ser mais fácil do que defeito real; use a classificação de Stoica e colegas para as falhas de repetição [@stoica2024, p. 2] e diga que proporção ficou de fora. Quem escolhe os pontos não pode conhecer a lista de defeitos. E o resultado vale para fluxos curtos.

**O que mudaria a conclusão.** Se as quedas duplas acharem pouco mais do que as simples, a recomendação da aula muda para "todas as simples, e pare". Em nossos seis exemplos de brinquedo, uma versão em seis exigiu duas quedas, e isso não é estimativa de nada.

# lembrar
## Quanto vale cada camada de prova
Um projeto real não faz tudo. A ordem abaixo é uma opinião desta aula, apoiada nos estudos citados, e cada degrau só faz sentido depois do anterior.

| Degrau | O que entrega | O que continua sem resposta |
|---|---|---|
| Escrever as quatro promessas | o que é erro e o que é trânsito | se o código cumpre |
| Todas as quedas simples, com dois pagamentos | o tratamento de falha roda ao menos uma vez | ordens com duas ou mais quedas |
| Versões estragadas de propósito | se os testes enxergam | defeitos fora da lista |
| Sequências sorteadas contra um modelo | casos que ninguém imaginou | o que o gerador não gera |
| Processo morto e arquivo real | limpeza que não roda | falta de energia, disco ruim |
| Modelo explorado ou provado | o desenho, em qualquer tamanho | a distância até o código |
| Conferência diária entre os dois lados | o que escapou de tudo acima | erro igual nos dois lados |

O custo do meio da tabela é menor do que a fama. No nó do S3, propriedades e modelos ocupam 13% do código, e a primeira versão levou dois especialistas por nove meses e um terceiro por três; depois disso, a própria equipe passou a manter e ampliar as verificações [@bornholt2021, p. 11]. É um caso de uma empresa muito grande, em um componente crítico. Para um fluxo com quatro passos, o equivalente é uma tarde e as tabelas desta aula.

## O que cada camada de prova pede de alguém
A tabela dos degraus diz o que cada prova entrega. Cada uma também depende de uma conduta, e é por ela que costuma falhar primeiro.

| Camada | A conduta que a sustenta | Como ela se perde |
|---|---|---|
| As quatro promessas escritas | produto e engenharia assinam a mesma frase | cada área guarda a sua versão |
| Versões estragadas de propósito | quem escreveu o código aceita vê-lo quebrado | o resultado vira nota de alguém |
| Hipóteses do modelo | cada uma tem quem a vigie | a dúvida vai para um canal de sessenta pessoas |
| Limite na abertura | quem prometeu a data aceita um lançamento menor | a data vira a única promessa que importa |
| Conferência diária | quem confere pode parar o processo | ela responde pelo erro sem poder evitá-lo |

**Um degrau acima, como principal.** Você não vai revisar o próximo pagamento. Vai deixar três coisas que funcionam sem você: um modelo de parecer que separa provado, não testado e prometido por terceiros; uma regra de que toda hipótese tem um nome ao lado; e um lugar com prazo de resposta para dúvidas como a de Valdir. Procure também o que atrapalha no seu próprio hábito. Se as pessoas só trazem risco com prova pronta, talvez seja porque você pergunta "tem certeza?" antes de "o que você viu?".

**Como diretora.** Leia a pergunta de Otacílio outra vez: "por que só soube disso hoje?". Parte da resposta é dele. A data foi ao conselho antes de o contrato com o parceiro dizer o que era tratar duplicidade. Ninguém recebeu verba para testar o lado de lá. E a frase "não quero surpresas", dita em janeiro, ensinou a equipe a esperar por certezas antes de falar. O que ele pode mudar não está no código. É prometer ao conselho uma abertura em etapas, com o critério de cada uma. É perguntar, em todo lançamento, "o que ainda não sabemos, e quem percebeu primeiro?". E é agradecer em público a quem fez a data encolher, em um dia em que nada deu errado, porque é nesse dia que todos esquecem o motivo.

## Onde a pesquisa ainda discute
::: aberto Máquinas que escrevem a especificação
Se escrever o modelo é a parte cara, um modelo de linguagem poderia escrevê-lo. Bisharat e colegas montaram em 2026 um teste com 342 especificações de referência e 11 modelos. Na melhor configuração, 69% das especificações geradas passavam no verificador, mas só 41% tinham o mesmo comportamento da referência [@bisharat2026, p. 1]. A distância entre os dois números é o problema: "o verificador aceitou" é um oráculo fraco. **Como investigar:** dar a mesma descrição a pessoas e a modelos e comparar por refinamento, não por aprovação. **Ameaça:** as descrições em inglês do estudo também foram escritas por modelos, como os autores avisam.
:::

::: aberto Quanto registrar para o rastro valer
A validação de rastro aceita por engano quando o registro é pobre, e registrar tudo custa desempenho e intimidade com o código. Não encontramos nesta busca um critério que diga, para um modelo dado, o menor conjunto de variáveis que detecta uma classe de defeitos. **Como investigar:** plantar defeitos, retirar campos do registro um a um e medir quando cada defeito some. **O que mudaria a conclusão:** se poucos campos bastarem em modelos variados, a técnica deixa de exigir especialista.
:::

::: aberto Verificar históricos de filas
Lowe conjectura que decidir se um histórico de fila ou pilha é linearizável continua difícil em geral mesmo com número fixo de processos, e diz não conhecer resultado que resolva a questão [@lowe2016, p. 21]. O texto é de 2016, e não encontramos nesta busca uma resposta, o que não prova que ela não exista. Interessa a quem audita mensageria, porque uma fila é o objeto central do nosso projeto.
:::

::: debate Simular por dentro ou atacar por fora
A equipe do FoundationDB construiu o banco dentro do simulador e atribui a isso a velocidade com que evolui. A mesma equipe admite que ele não vê desempenho nem código de terceiros, e que vários defeitos vieram de supor do sistema operacional mais do que ele entrega [@zhou2021, p. 9]. O Jepsen faz o contrário: sistema pronto, falhas reais, observação externa, com muito menos execuções. O caso do TigerBeetle sugere que são complementares, porque o ataque externo achou uma falha em um componente simulado à exaustão, e a equipe só conseguiu *consertar e manter* a correção depois de reproduzi-la dentro. É um caso, não uma medição comparativa.
:::

## O que levar para a banca do projeto
Diga o que foi provado, com que método e em que tamanho. Mostre a versão estragada que o teste pegou, porque ela vale mais do que a lista de testes verdes. Leia as hipóteses em voz alta e aponte quem vigia cada uma. E, quando perguntarem se está garantido, responda com a frase que um relatório do Jepsen usa sobre si mesmo: dá para provar a presença de defeitos, e não a ausência deles [@jepsentiger, §4].
