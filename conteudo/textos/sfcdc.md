# ideia
## Um canal de mudanças é um registro que alguém poda
Todo banco escreve um registro das próprias mudanças antes de confirmá-las. Capturar mudanças, ou **CDC**, é deixar outro sistema ler esse registro. [aula:cdc] mostra a técnica em um banco seu. Aqui o banco é de outra empresa, e ela decide o que sai, em que formato e por quanto tempo.

Martin Kleppmann resume a relação de poder em uma frase útil: a origem vira a líder, e as cópias viram seguidoras [@kleppmann2017, p. 455]. A seguidora aceita a ordem da líder. Ela também herda um problema de armazenamento: guardar todas as mudanças para sempre custa caro, então o registro é cortado. Quem chega depois do corte precisa de uma **fotografia**, uma cópia completa ligada a uma posição conhecida do registro [@kleppmann2017, p. 455].

::: definicao Canal com retenção
É uma sequência de eventos em ordem de confirmação, da qual o serviço guarda os mais recentes, por um prazo. Um leitor guarda a **posição** do último evento tratado. Ele consegue reconstruir a origem a partir de uma fotografia na posição $s$ se todos os eventos depois de $s$ ainda existem e nenhum foi omitido.
:::

As duas condições do fim são diferentes, e quase todo desenho ruim cuida só da primeira. O prazo você mede no relógio. A omissão não deixa marca.

## O que a documentação promete, e o que ela recusa prometer
O guia do Change Data Capture, na versão 68.0, Winter '27, é mais franco do que a página de venda costuma ser. Lemos em 30/12/2026.

| O guia diz | Onde | O que muda no seu desenho |
|---|---|---|
| os eventos seguem a ordem das transações confirmadas | [@sfcdcguia, p. 18] | você pode aplicar na ordem de chegada |
| ficam guardados por três dias | [@sfcdcguia, p. 18] | parada maior pede fotografia |
| em casos raros, um evento não é gravado, não é entregue e **não se recupera** | [@sfcdcguia, p. 3] | nenhuma leitura do canal prova que está completa |
| mandar para a lixeira gera evento; apagar **da** lixeira, não | [@sfcdcguia, p. 72] | quem perdeu o primeiro aviso não recebe um segundo |
| não é recomendado para trilha de auditoria | [@sfcdcguia, p. 3] | "quem mudou o quê" pede outra fonte |
| a captura contínua é a etapa 2 de três: cópia inicial, captura, reconciliação | [@sfcdcguia, p. 2] | quem compra só a etapa 2 fica com um terço do trabalho sem dono |

A última linha merece ser levada para a reunião de orçamento. O próprio fornecedor conta três etapas. O projeto costuma ter verba para uma.

## Vizinhos que parecem iguais
**Evento de plataforma** é uma mensagem que alguém decidiu publicar, com o conteúdo que escolheu. **Evento de mudança** sai sozinho quando o registro muda. O primeiro pode dizer "venda aprovada". O segundo diz "o campo `StageName` agora vale isto", e cabe a você descobrir o que aquilo significa para o estoque.

**Consulta por data de modificação** pergunta à origem o que mudou desde ontem. Não depende de retenção, mas não vê o que foi apagado, e só enxerga o último valor. Quantas chamadas ela gasta está em [aula:sfapis].

**Extração de um ERP** tem rotas e regras próprias: [aula:sapextrair] e [aula:protheusextrair]. O raciocínio de repetição e exclusão se repete nas três aulas. O prazo e a permissão, não.

# imagine
## O que o caderno da portaria ensina, e o que ele esconde
O caderno acerta na ordem, na repetição e na folha que vai para a reciclagem. Ele esconde três coisas.

- **O porteiro também esquece.** Você imagina que toda caixa foi anotada e que o risco está em chegar tarde. O guia avisa que uma anotação pode nunca ter sido feita. Ler o caderno com capricho não revela a linha que falta.
- **O depósito muda enquanto você caminha.** Você lê "chegou algo para o 42", vai até lá e encontra o que existe *agora*. Se alguém já trocou a caixa, você viu o futuro da anotação. A próxima folha do caderno vai contar a troca como novidade.
- **O caderno conta o que saiu, e não o que ficou sem dono.** Se uma encomenda é cancelada, o porteiro anota uma vez. Quem pulou aquela linha fica com uma caixa que ninguém pediu, e nenhuma folha futura vai lembrar. Essa é a cena da parte prática.

# preveja
## "A leitura é mais nova, então é melhor"
Na lacuna, o programa da primeira passada pergunta à origem. A resposta é o estado de agora. Quase todo mundo para aí. Mas o canal continua, e os próximos eventos podem ser **mais velhos** do que a leitura.

A venda V2 foi cancelada às 6h por engano e fechada de novo às 8h. A lacuna fez o programa ler a origem às 9h: fechada. Depois disso, chegam os eventos das 6h, das 8h e das 12h. Preveja o que cada regra faz com a bancada de Jurema.

```python rodar
lida_em, copia = 9, "fechada"
canal = [(6, "cancelada"), (8, "fechada"), (12, "fechada")]


def seguir(fase, eventos):
    efeitos = []
    for hora, nova in eventos:
        if nova != fase:
            efeitos.append(f"{hora}h: {fase} -> {nova}")
        fase = nova
    return fase, efeitos


novos = [e for e in canal if e[0] > lida_em]
print("aceita tudo:     ", seguir(copia, canal))
print("só os posteriores:", seguir(copia, novos))
```

As duas regras terminam no mesmo lugar: fechada. Quem compara só o fim conclui que tanto faz. No meio do caminho, a primeira cancelou uma entrega que estava certa e criou outra. A **cópia** se corrigiu sozinha. O **efeito** já tinha acontecido: uma caixa foi desmontada, e outra, separada.

O problema é antigo. Em 1995, um grupo de Stanford mostrou que manter uma cópia avisada por eventos, e que volta à origem para perguntar, produz anomalias se usar os métodos feitos para um banco só, porque a origem muda entre o aviso e a pergunta. A saída deles foi mandar consultas que compensam a diferença [@zhuge1995]. A equipe da Netflix deu ao sintoma um nome fácil de lembrar, viagem no tempo: uma versão antiga da linha chega depois da nova [@andreakis2020, p. 1].

O guia da Salesforce trata o mesmo caso com uma marca. Ao receber a lacuna, marque o registro como **sujo** e ignore os eventos dele. Leia a origem, grave, limpe a marca. Para saber se um evento é anterior à leitura, compare a data de modificação do evento com a do registro lido [@sfcdcguia, p. 25]. A função `novos`, no programa, é essa comparação em uma linha.

## "Campo vazio quer dizer vazio"
Pela Pub/Sub API, um evento de atualização traz **todos** os campos do registro. Os que não mudaram vêm vazios, mesmo quando têm valor na origem [@sfcdcguia, p. 10]. Quem grava o evento por cima da cópia faz isto:

```python rodar
copia = {"fase": "proposta", "telefone": "99-1234", "caixas": 6}
evento = {"fase": "fechada", "telefone": None, "caixas": None}
mudaram = ["fase"]

ingenua = {**copia, **evento}
cuidadosa = {**copia, **{c: evento[c] for c in mudaram}}
print("grava tudo:       ", ingenua)
print("grava o que mudou:", cuidadosa)
```

O telefone sumiu, e ninguém o apagou. A lista `changedFields`, no cabeçalho, diz o que mudou, e `nulledFields` diz o que foi esvaziado de propósito. Pela Pub/Sub API, as duas chegam codificadas e precisam ser decodificadas antes de ler [@sfcdcguia, p. 9-10]. Este defeito não aparece no primeiro teste, em que se cria um registro, porque a criação traz tudo preenchido. Ele aparece na primeira edição.

## "Sem permissão, daria erro"
O canal ignora as regras de compartilhamento de registro e entrega mudanças de todos os registros do objeto. Já o campo que o usuário do canal não pode ver **sai da mensagem**, sem aviso [@sfcdcguia, p. 69-70]. Um campo ausente por permissão e um campo que não mudou podem acabar iguais na sua cópia. Teste com o usuário de produção, e não com o de quem administra. Quem pode ver o quê é assunto de [aula:sfacesso].

# rodar
## Por que reler um pedaço antigo não estraga a cópia
A primeira passada mandou guardar a posição **antes** da leitura completa e depois tratar os eventos a partir dela. O guia pede o mesmo no estouro [@sfcdcguia, p. 25-26]. Parece errado: você vai aplicar mudanças que a fotografia já contém. Vale a pena provar que funciona, porque a prova mostra também **onde** deixa de funcionar.

Escreva a história como uma lista de eventos $e_1, e_2, \dots, e_n$, e cada evento como gravações em campos: "fase recebe fechada". Apagar o registro é gravar "não existe" em um campo a mais. O estado da origem depois de $e_n$ é, para cada campo, a última gravação feita nele.

::: teorema Reler um trecho termina no estado certo
Seja $F$ uma fotografia tirada depois de $e_s$. Se você aplica sobre $F$, na ordem, todos os eventos de $e_r$ até $e_n$, com $r \le s + 1$, a cópia termina igual à origem depois de $e_n$.
:::

::: demonstracao
Escolha um campo $c$. Há dois casos.

*Algum evento entre $e_r$ e $e_n$ grava $c$.* O último deles é também a última gravação de $c$ em toda a história, porque nada vem depois de $e_n$. Aplicando na ordem, a cópia fica com esse valor. É o da origem.

*Nenhum evento entre $e_r$ e $e_n$ grava $c$.* Então a última gravação de $c$ aconteceu antes de $e_r$. Como $r \le s + 1$, ela está entre os eventos até $e_s$, e a fotografia já a contém. A cópia não toca em $c$ e fica com o valor certo.

Os dois casos cobrem todos os campos.
:::

Leia as hipóteses como uma lista de compras. **Na ordem**: dois programas lendo em paralelo o mesmo registro quebram a prova. **Todos** os eventos: uma omissão no meio quebra. **$r \le s + 1$**: guardar a posição depois da fotografia pode deixar um buraco. E a conclusão fala do **fim**. O programa sorteia 2.000 histórias, relê um trecho antigo em cada uma e conta as duas coisas.

```python rodar
import random


def aplicar(ficha, evento):
    for campo, valor in evento.items():
        ficha[campo] = valor


def rodada(sorte):
    campos = ["fase", "valor", "cidade"]
    historia = [{c: 0 for c in campos}]
    for n in range(1, 13):
        mexe = sorte.sample(campos, sorte.randint(1, 2))
        historia.append({c: n for c in mexe})
    fotos, atual = [], {}
    for evento in historia:
        aplicar(atual, evento)
        fotos.append(dict(atual))
    lida = sorte.randint(3, 12)
    volta = sorte.randint(1, lida)
    copia, recuou = dict(fotos[lida]), False
    for n in range(volta, len(historia)):
        antes = dict(copia)
        aplicar(copia, historia[n])
        recuou |= any(copia[c] < antes[c] for c in campos)
    return copia == fotos[-1], recuou


def sortear(vezes):
    sorte = random.Random(4)
    return [rodada(sorte) for _ in range(vezes)]


def conta(casos, coluna):
    return sum(c[coluna] for c in casos)


casos = sortear(2000)
print("terminou igual à origem:", conta(casos, 0))
print("voltou no tempo no caminho:", conta(casos, 1))
```

Todas terminaram certas. Em 1.547, mais de três quartos, algum campo da cópia **voltou** a um valor mais velho antes de chegar ao fim. Se a cópia é uma tabela que alguém lê de manhã, isso passa sem ninguém notar. Se cada mudança dispara uma caixa, um e-mail ou uma cobrança, não passa.

```svg alt="Doze eventos em linha; a posição guardada é a 5, a fotografia foi tirada depois do 8, e os eventos 5 a 8 são relidos" legenda="Os números são eventos, em ordem. O trecho tracejado é aplicado duas vezes. Guardar a posição antes da fotografia garante que nada fica de fora entre as duas."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="157" y="72" width="116" height="54" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><circle cx="50" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="50" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">1</text><circle cx="80" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="80" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">2</text><circle cx="110" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="110" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">3</text><circle cx="140" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="140" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">4</text><circle cx="170" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="170" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><circle cx="200" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><circle cx="230" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="230" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">7</text><circle cx="260" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="260" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">8</text><circle cx="290" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="290" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">9</text><circle cx="320" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="320" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">10</text><circle cx="350" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="350" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">11</text><circle cx="380" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="380" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">12</text><text x="215" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">relido sem precisar</text><text x="215" y="50" font-size="15" fill="#facc15" text-anchor="middle" font-weight="400">(já está na fotografia)</text><path d="M260 186L260 128" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M260 128L255.7 137.0L264.3 137.0z" fill="#6aaeff"/><text x="260" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">fotografia</text><path d="M170 160L170 128" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M170 128L165.7 137.0L174.3 137.0z" fill="#34d399"/><text x="166" y="180" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">posição guardada</text><path d="M170 146H380" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M170 146H380"/></circle><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Depois do 12, a cópia é igual à origem.</text></svg>
```

Daí sai uma regra de desenho que serve fora da Salesforce: **separe a cópia do efeito**. Primeiro, um programa mantém a cópia. Depois, outro compara o estado desejado, "toda venda fechada tem uma entrega", com o que já existe, e age sobre a diferença. O efeito passa a depender do estado, e não do caminho até ele.

## A janela em que você não sabe quem veio primeiro
A regra "ignore o que é anterior à leitura" precisa saber *quando* a leitura aconteceu dentro da história. Um banco raramente conta isso. A Netflix resolveu com duas marcas. O programa grava uma marca na origem, faz a leitura e grava outra. As duas aparecem no próprio registro de mudanças. A leitura caiu em algum ponto entre elas, e por isso todo registro que mudou **dentro da janela** é descartado da leitura: vale o que vier do registro de mudanças [@andreakis2020, p. 4].

A ideia é elegante porque transforma "não sei a hora exata" em "sei um intervalo que a contém". Ela exige gravar na origem e ler em blocos. Em uma plataforma de outra empresa, cada gravação extra gasta limite e dispara automações. Usar um registro próprio como marca é uma possibilidade que **a aula** levanta, e não um procedimento do guia. Teste antes, com volume.

| Quem relê | O que faz com a sobreposição |
|---|---|
| Databus, do LinkedIn, e Maxwell, segundo a equipe da Netflix | aceita voltar no tempo e confia no fim [@andreakis2020, p. 2] |
| DBLog | descarta da leitura o que mudou na janela [@andreakis2020, p. 4] |
| Salesforce, na lacuna | marca o registro como sujo e compara datas [@sfcdcguia, p. 25] |
| Salesforce, no estouro | relê tudo e reprocessa a partir da posição guardada [@sfcdcguia, p. 25-26] |

A comparação entre produtos vem de quem fez um deles. Confira antes de usar como critério de compra.

# linhas
## Linha 2: quatro motivos para uma lacuna, e um deles é seu
O guia lista quatro: evento acima de 1 MB; certas trocas de tipo de campo; erro interno; mudança feita direto no banco, como arquivamento de atividades [@sfcdcguia, p. 13]. As considerações gerais acrescentam um caso que pega equipes de surpresa: campo de fórmula numérico cujo valor, completado com zeros até as casas decimais configuradas, passa de 18 dígitos [@sfcdcguia, p. 73]. Alguém aumenta as casas decimais de uma fórmula em uma tela, e a taxa de lacunas de outro sistema sobe.

Fórmula, aliás, tem outra armadilha. Ela vem no evento, mas a mudança do **resultado** nem sempre gera um evento [@sfcdcguia, p. 73]. Se "total" é "caixas vezes preço", leve caixas e preço e multiplique no destino. Quem copia o total recebe um número certo no primeiro dia e velho depois.

## Linha 6: qual é o nome de uma mudança
O par transação e ordem funciona porque o guia numera cada mudança dentro da transação, a partir de 1 [@sfcdcguia, p. 9]. Três candidatos piores aparecem em código de verdade.

- **A posição, `ReplayId`.** Ela é opaca, pode ter saltos e não tem garantia de ser única quando a organização muda de instância [@sfplataforma, p. 8]. Serve para retomar, e não para reconhecer.
- **O número de confirmação, `commitNumber`.** O guia o oferece para diagnóstico e avisa que ele só é único dentro de um banco [@sfcdcguia, p. 9].
- **O código universal do evento, `EventUuid`.** É o certo para eventos de plataforma [@sfplataforma, p. 8]. A página da Pub/Sub API sobre durabilidade, lida em 30/12/2026, diz que o campo equivalente existe neles e **não** nos eventos de mudança. Essa página fica fora da nossa lista de obras porque recusou a conferência automática do endereço.

Um cuidado a mais: quando várias mudanças iguais acontecem na mesma transação e no mesmo segundo, a Salesforce junta tudo em um evento com vários registros em `recordIds` [@sfcdcguia, p. 11]. O par identifica o **evento**. Se você grava uma linha por registro, a chave precisa do registro também. A lista pode ter até um curinga, como `001*`, quando uma troca de tipo de campo perde dados [@sfcdcguia, p. 8]. Esse caso pede releitura do objeto inteiro.

## Linha 9: por quanto tempo lembrar
A memória de eventos tratados cresce para sempre? Não precisa.

::: teorema Prazo da memória
Suponha que o canal nunca entrega um evento com mais de $R$ horas. Se a memória guarda cada chave por pelo menos $R$ horas depois da confirmação do evento, nenhuma repetição passa despercebida.
:::

::: demonstracao
Uma repetição entregue na hora $t$ é de um evento confirmado na hora $h$, com $t - h \le R$. A chave foi gravada no primeiro tratamento e só sai da memória depois de $h + R \ge t$. Ela ainda está lá.
:::

São 9.000 eventos por dia na Umbu Doce, então 27.000 chaves em três dias. É pouco. Só que a hipótese merece desconfiança: a mesma página da Pub/Sub API diz que a limpeza pode atrasar e que eventos com mais de 72 horas às vezes continuam disponíveis. Guarde uma semana, 63.000 chaves, e a folga custa quase nada.

## Linha 11: a consulta que faz parte da conta
Cada lacuna é uma chamada. Em dia comum, são poucas. No dia em que alguém arquiva 30 mil atividades, chegam lacunas juntas, e elas podem vir agrupadas em `recordIds` [@sfcdcguia, p. 14]. Buscar uma por uma transforma um evento em milhares de chamadas. Junte os códigos e pergunte em lote, como em [aula:sflimites].

## A volta depois da parada, com a cota no caminho
A primeira passada escolheu um programa só por causa da cota. Há uma segunda razão, e ela aparece quando se faz a conta da **volta**. O limite conta as últimas 24 horas e soma todos os assinantes. Quem passa dele é desconectado [@sfcdcguia, p. 75-76]. Depois de uma parada, a fila acumulada e os eventos novos disputam a mesma cota.

O programa simula 9.000 eventos por dia, 25.000 de cota e parada de 24 a 71 horas. Com dois leitores, cada evento é contado duas vezes.

```python rodar
COTA, RETEM, POR_HORA = 25_000, 72, 375


def volta(parado, leitores):
    fila = [[h, POR_HORA] for h in range(parado)]
    entregues, perdidos, hora = {}, 0, parado
    while True:
        fila.append([hora, POR_HORA])
        while fila and hora - fila[0][0] > RETEM:
            perdidos += fila.pop(0)[1]
        usado = sum(entregues.get(h, 0) for h in range(hora - 23, hora))
        livre = (COTA - usado) // leitores
        saiu = 0
        while fila and livre > 0:
            leva = min(livre, fila[0][1])
            fila[0][1] -= leva
            livre, saiu = livre - leva, saiu + leva
            if fila[0][1] == 0:
                fila.pop(0)
        entregues[hora] = saiu * leitores
        if not fila or hora > 900:
            return hora - parado, perdidos
        hora += 1


for leitores in (1, 2):
    for parado in (24, 48, 60, 71):
        horas, perdidos = volta(parado, leitores)
        print(
            f"{leitores} leitor(es), parado {parado} h:",
            f"em dia após {horas} h, perdidos {perdidos}",
        )
```

Com um leitor, até 60 horas de parada se resolvem na primeira hora, porque a cota estava parada também. Com dois, uma parada de 60 horas leva **três dias** para sumir, e uma de 71, **cinco**. Ninguém perdeu evento na simulação. Mas durante esses dias o estoque trabalha com atraso, e uma segunda parada encontra a cota já gasta.

```svg alt="Barras por duração da parada. Com um leitor: 0, 0, 0 e 24 horas. Com dois: 0, 48, 72 e 120 horas" legenda="Cada par compara a mesma parada. A barra de cima é de um leitor; a de baixo, de dois. O segundo leitor não custa nada em dia comum e custa dias depois de uma parada."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">horas até ficar em dia</text><text x="16" y="70" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">parou 24 h</text><rect x="120" y="44" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="59" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="68" width="4" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="132" y="83" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="16" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">parou 48 h</text><rect x="120" y="102" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="117" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="126" width="84.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="212.0" y="141" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">48</text><text x="16" y="186" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">parou 60 h</text><rect x="120" y="160" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="175" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="184" width="126.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="254.0" y="199" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">72</text><text x="16" y="244" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">parou 71 h</text><rect x="120" y="218" width="42.0" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="170.0" y="233" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">24</text><rect x="120" y="242" width="210.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="338.0" y="257" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">120</text><rect x="20" y="284" width="16" height="14" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="44" y="297" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">um leitor</text><rect x="180" y="284" width="16" height="14" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="297" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">dois leitores</text></svg>
```

O modelo supõe entrega instantânea até o limite e chegada constante. A vida real tem lotes, picos e tempo de processamento, e tudo isso piora a conta. Use o resultado como piso.

# quebre
## A cópia pode estar igual ao canal e diferente da origem
Imagine que você guardou cada evento, tratou lacuna e estouro e nunca parou por três dias. Dá para afirmar que nada se perdeu?

::: teorema O canal não prova que está completo
Nenhum programa que recebe só os eventos entregues consegue decidir, em todos os casos, se algum evento foi omitido.
:::

::: demonstracao
Construa dois mundos. No primeiro, a origem teve as mudanças $a$ e $b$, e o canal entregou as duas. No segundo, a origem teve $a$, $x$ e $b$, e $x$ não foi gravado no canal. O que chega ao programa é igual nos dois: $a$ e $b$. A posição não ajuda, porque pode saltar sem perda [@sfplataforma, p. 8]. A ordem dentro da transação também não, porque salta quando um objeto não foi escolhido para o canal [@sfcdcguia, p. 24]. Com a mesma entrada, o programa dá a mesma resposta, e ela está errada em um dos mundos.
:::

É uma versão pequena de um argumento famoso. Em 1984, Jerome Saltzer, David Reed e David Clark defenderam que certas garantias só podem ser dadas por completo **nas pontas**, por quem conhece o objetivo. O que o meio faz para ajudar melhora o desempenho, e não substitui a conferência final [@saltzer1984, p. 2-3]. Eles contam um caso do MIT. A rede conferia cada pacote em cada trecho, e quem programava confiava nela. Um equipamento no meio trocava bytes enquanto copiava dados de uma área de memória para outra. Arquivos de um sistema operacional foram se corrompendo, e a conferência final acabou sendo feita à mão, contra listagens antigas [@saltzer1984, p. 3-4].

Repare onde estava a prova: em um registro que não passava pelo equipamento com defeito. Guarde isso para a parte prática.

## Contar não é conferir
A conferência mais comum compara dois totais. Veja um dia em que ela aprova um erro duplo.

```sql rodar
CREATE TABLE origem (venda VARCHAR, fase VARCHAR);
INSERT INTO origem VALUES ('V1', 'fechada'), ('V2', 'fechada'),
  ('V4', 'fechada'), ('V5', 'fechada');
CREATE TABLE entrega (venda VARCHAR);
INSERT INTO entrega VALUES ('V1'), ('V2'), ('V3'), ('V4');

SELECT (SELECT count(*) FROM origem WHERE fase = 'fechada')
         AS vendas_fechadas,
       (SELECT count(*) FROM entrega) AS entregas;

SELECT coalesce(o.venda, e.venda) AS venda,
       CASE WHEN e.venda IS NULL THEN 'falta entregar'
            ELSE 'entrega sem venda' END AS diferenca
FROM origem AS o
FULL JOIN entrega AS e ON e.venda = o.venda
WHERE o.venda IS NULL OR e.venda IS NULL
ORDER BY venda;
```

Quatro de um lado, quatro do outro. A venda V5 não virou entrega, e a entrega de V3 é de uma venda que não existe mais. Um erro cobriu o outro. A segunda consulta é uma junção externa **completa**, que mostra o que sobra em cada lado. Wilburt Labio e Hector Garcia-Molina estudaram esse problema em 1996, para fontes que não avisam mudanças: comparar duas fotografias é quase uma junção externa pela chave [@labio1996, p. 65]. Eles o tratam como um mal necessário que cresce com o volume [@labio1996, p. 63-64]. O canal de mudanças barateia o dia a dia. Ele não aposenta a comparação.

A direção esquecida é quase sempre a segunda. "Toda venda tem entrega?" todo mundo pergunta. "Toda entrega tem venda?" só ocorre a quem já viu uma caixa sobrar. Esse lado depende da exclusão, e ela tem duas etapas. Mandar o registro para a lixeira gera um evento. Apagá-lo da lixeira não gera nada [@sfcdcguia, p. 72]. Se o seu programa perdeu ou ignorou o primeiro aviso, perguntar à origem "o que está na lixeira?" só funciona enquanto ninguém a esvazia. Depois disso, a única forma de achar a exclusão é comparar com o que continua vivo. O guia lista os dois caminhos na recuperação do estouro [@sfcdcguia, p. 25-26]; o da comparação é o que não depende da faxina de ninguém.

```svg alt="Quatro vendas de um lado e quatro entregas do outro; três se ligam. V5 fica sem entrega e V3 fica sem venda" legenda="Siga os tracejados. Cada pergunta acha uma ponta solta, e nenhuma acha a outra. O total é quatro nos dois lados."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><rect x="14" y="44" width="120" height="188" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><rect x="266" y="44" width="120" height="188" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="74" y="32" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">vendas</text><text x="326" y="32" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">entregas</text><text x="74" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V1</text><text x="326" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V1</text><path d="M96 70H304" stroke="#475569" stroke-width="2"/><text x="74" y="105" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V2</text><text x="326" y="105" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V2</text><path d="M96 100H304" stroke="#475569" stroke-width="2"/><text x="74" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V4</text><text x="326" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">V4</text><path d="M96 130H304" stroke="#475569" stroke-width="2"/><text x="74" y="177" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">V5</text><path d="M96 172H190" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="202" y="177" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="326" y="213" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">V3</text><path d="M304 208H212" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><text x="200" y="213" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">?</text><text x="16" y="262" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Toda venda tem entrega?</text><text x="384" y="262" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="400">acha V5</text><text x="16" y="288" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Toda entrega tem venda?</text><text x="384" y="288" font-size="15" fill="#facc15" text-anchor="end" font-weight="400">acha V3</text></svg>
```

Há ainda a hora da conferência. Se você lê a origem às 22h00 e a cópia às 22h05, as vendas desses cinco minutos aparecem como diferença. Compare o que já teve tempo de chegar, por exemplo registros parados há mais de uma hora, e confirme cada diferença uma segunda vez antes de chamar alguém.

## Três falhas que passam no teste
| Falha | Por que o teste não vê | O que mostraria |
|---|---|---|
| campo que não mudou grava vazio por cima | o teste cria registros e não edita | editar um campo e comparar a ficha inteira |
| evento em dobro cria duas entregas | o ambiente de teste nunca cai no meio | derrubar o programa entre o efeito e a gravação da posição |
| parada maior que a retenção | ninguém deixa o teste desligado por quatro dias | trocar a retenção por minutos em um canal de mentira, e forçar a releitura |

A releitura completa é o caminho mais raro e o mais importante, e por isso costuma ser o menos testado. Rode-a em um dia tranquilo, meça quanto demora e anote. No dia ruim, a pergunta será "quanto tempo?", e um número medido vale mais do que uma boa arquitetura.

::: debate Quem deve guardar a história longa?
Os autores do Databus, do LinkedIn, desenharam um sistema em que o consumidor pode olhar para trás sem limite de tempo [@das2012]. A Kafka oferece outra saída: guardar para sempre a última versão de cada chave, e assim dispensar nova fotografia da origem [@kleppmann2017, p. 456]. A Salesforce guarda três dias e indica a API para o resto. Cada escolha põe o custo em um lugar: na plataforma, no barramento da sua empresa ou no seu programa de releitura. Se três sistemas seus precisam das mesmas mudanças, redistribuir por um canal próprio paga a história longa uma vez só. Se é um, pode ser peça demais.
:::

# agora
## O caderno de Jurema
Leia primeiro as provas. A explicação vem depois.

A integração da Umbu Doce está no ar há 60 dias. Toda noite, a conferência manda uma mensagem para o grupo. Foram 60 mensagens iguais: **zero diferenças**.

Jurema tem um caderno de capa azul em que anota cada caixa que separa. Ninguém pediu. Em agosto, sete linhas têm um asterisco. Três delas:

| Dia | O que ela escreveu |
|---|---|
| 4 | V812, 14 potes. Pronta desde ontem. A coleta não levou: sem destino. |
| 19 | V840. Liguei para o Nilo. Ele diz que essa venda não existe. |
| 28 | V871. De novo. Desmontei. |

Na segunda-feira, Celeste, que coordena a operação, avisa que o caderno acaba na sexta. Quem certifica os produtos orgânicos da cooperativa pediu **um** registro de expedição, e hoje há dois. O caderno também custa 25 minutos por dia. Jurema diz "tá bom" e continua escrevendo.

**Pare aqui.** A conferência diz zero. O caderno diz sete. Suponha que as duas estão certas sobre o que olharam. O que precisa ser verdade para isso acontecer? Escreva duas hipóteses antes de seguir.

### O que cada pessoa sabia
Na quarta, Breno, que escreveu a integração, passa na bancada para explicar por que o caderno não faz falta. Ele tem um bom argumento: nenhum evento foi perdido, e ele pode mostrar o registro. Jurema abre o caderno na linha do dia 19.

Breno procura V840 na Salesforce. Não acha. Procura na lixeira. Não acha. "Essa venda nunca existiu", ele diz. "Eu separei a caixa", ela responde.

A resposta aparece no registro do canal. Em 18 de agosto chegou um evento `DELETE` de V840. O programa o recebeu e seguiu em frente. Em fevereiro, Breno tinha escrito ali um comentário: *exclusão: ver com a operação*. Ninguém viu com a operação.

E a conferência? Ela pergunta se toda venda fechada tem entrega. V840 não é mais uma venda fechada. Ela nem entra na pergunta.

Falta uma peça. Nilo, de vendas, apaga as vendas que digitou em dobro, e no primeiro dia útil do mês esvazia a lixeira. "Para não deixar bagunça", ele conta. Está cuidando da casa. Sem saber, apagava também a única pista que Breno encontraria.

Repare no que cada pessoa tem de verdade:

- **Breno** não mentiu. O canal entregou tudo. Ele respondeu a uma pergunta que ninguém tinha feito.
- **Jurema** tinha a prova há um mês. Não mostrou porque a mensagem das 22h dizia "zero" para o grupo inteiro, e ela achou que o erro fosse dela.
- **Celeste** precisa do registro único, com prazo de quem certifica.
- **Nilo** perdeu uma liberdade que não sabia que incomodava alguém.

### Duas saídas, e o que cada uma cobra
**Encerrar o caderno na sexta, como combinado.** Breno trata a exclusão, corrige a conferência para os dois lados e refaz os sete casos em um ambiente de teste. Se os sete aparecem, a prova existe. Jurema recupera os 25 minutos, e quem certifica recebe um registro só. O preço: se houver um oitavo tipo de erro, ninguém estará escrevendo.

**Manter o caderno por mais 30 dias, com uma função.** Toda sexta, Breno e Jurema comparam as linhas com asterisco com as diferenças da conferência. O caderno acaba quando passarem 30 dias sem uma linha que a conferência não tenha visto, e quem declara isso é Jurema. O preço: cerca de 9 horas dela no mês, e Celeste pede mais prazo.

Escolheram a segunda. O motivo pesou mais do que a conta: a primeira usa como prova os sete erros que já são conhecidos. O caderno achou o que ninguém procurava, e um teste montado por quem não o achou da primeira vez tende a ter o mesmo ponto cego. Se o prazo da certificação fosse inadiável, a primeira seria a melhor, com um aviso claro do que ficou sem vigia.

Mais duas decisões, pequenas e com custo. Nilo passa a esvaziar a lixeira só depois da conferência do dia 1º, e perde um dia. E uma exclusão com caixa **já despachada** não cancela nada sozinha: vira uma tarefa para Nilo ligar para a cliente. Apagar um registro não traz a caixa de volta.

### O que a pesquisa ajuda a ver
Em hospitais, esse caderno tem nome, *workaround*, um contorno. Uma equipe observou 120 profissionais em 11 ambulatórios de três instituições tidas como referência em prontuário eletrônico. As pessoas continuavam usando papel, e as razões mais constantes foram eficiência, memória e **percepção do que está acontecendo** [@flanagan2013]. O resumo conclui que olhar para os contornos ensina sobre o sistema. Ele não diz que o papel estava certo, e a amostra é de saúde.

O estudo que tira a paz de quem confia em "os dois sistemas batem" vem do varejo. Nicole DeHoratius e Ananth Raman examinaram quase 370 mil registros de estoque de 37 lojas de uma rede: 65% não batiam com a realidade [@dehoratius2008]. O resumo aponta que auditorias de estoque reduzem o erro e que ambientes complexos o aumentam. É uma rede só, e o número não vale para a sua empresa. O que vale é a distinção: Salesforce e estoque podem concordar entre si, e os dois discordarem da prateleira. O caderno era a única das três fontes que tinha tocado na caixa.

**Um degrau acima.** Quem dirige a cooperativa leria a mensagem das 22h com outra pergunta: *qual foi a última diferença que esta conferência encontrou?* Sessenta zeros seguidos podem ser saúde ou cegueira, e a mensagem é igual nos dois casos. Aqui, a direção tinha posto "zero divergências" na meta do trimestre. Com isso, transformou em fracasso o primeiro dia em que a conferência funcionasse, e fez Jurema duvidar de si antes de duvidar do número. O conserto custa pouco: uma vez por mês, alguém planta uma diferença de propósito e vê se ela aparece. E a meta passa a ser o tempo entre a diferença e o conserto.

::: exercicio A mensagem de Breno
O grupo recebeu 60 vezes "zero diferenças". Você é Breno. Escreva até seis frases para esse mesmo grupo. Celeste, Nilo e Jurema vão ler.
:::

::: solucao
*Pessoal, as mensagens de "zero diferenças" destes 60 dias estavam incompletas, e a falha é minha. A conferência perguntava se toda venda tem entrega, e não se toda entrega tem venda; além disso, o programa ignorava vendas apagadas. Sete caixas foram separadas à toa em agosto. Quem percebeu foi a Jurema, pelas anotações dela. A partir de hoje, a mensagem mostra os dois lados e a data da última diferença encontrada. Se a prateleira discordar da mensagem, acreditem na prateleira e me chamem.*

Um ponto para cada item, até cinco: diz que a informação anterior estava errada, sem "melhoria"; explica o erro em uma frase que Nilo entende; dá o crédito com nome e pelo motivo certo; diz o que muda e quando; convida a discordar da próxima mensagem. Perde um ponto quem cita a faxina do Nilo como causa: ela escondeu a pista, e não criou o erro. Combine antes com Jurema se ela quer o nome dela ali.
:::

## Exercícios
::: exercicio 1. Que releitura cada caso pede?
Diga o que reler: (a) chegou um `GAP_UPDATE` com 40 códigos em `recordIds`; (b) o evento traz o registro `001*`; (c) o programa ficou parado 50 horas; (d) ficou parado 75 horas; (e) um `GAP_DELETE`.
:::

::: solucao
(a) Os 40 registros, em lote. (b) O objeto inteiro: o curinga não diz quais registros mudaram. (c) Nada: retome da posição guardada; as 50 horas ainda estão no canal. (d) Todos os objetos assinados. Mesmo que alguns eventos antigos ainda apareçam, o prazo prometido passou. (e) Nada na origem viva: o registro não está lá. Confirme a ausência e aplique a exclusão. Se a consulta encontrar o registro, ele foi recuperado depois; vale o estado lido.
:::

::: exercicio 2. A marca de sujo
Uma lacuna de V9 tem horário 10h00. O programa lê a origem às 10h07, e o registro traz modificação às 10h05. Chegam eventos de V9 com horários 10h03, 10h05 e 10h06. Quais aplicar? E o que muda se a leitura tivesse falhado?
:::

::: solucao
10h03 já está na leitura: ignore. 10h05 é a própria última modificação lida: ignorar ou repetir dá no mesmo na cópia. 10h06 é posterior ao que foi lido: aplique. Se a leitura falhou, V9 continua sujo, e nenhum evento dele entra. A marca só sai depois de uma leitura gravada. Um registro que fica sujo por horas é sinal de problema: conte quantos são e há quanto tempo.
:::

::: exercicio 3. O total que envelhece
A venda tem `Caixas__c`, `Preco__c` e uma fórmula `Total__c`, com o produto. A cópia guarda o total que vem no evento. Em qual situação o total da cópia fica errado, e qual é o desenho que evita isso?
:::

::: solucao
O guia avisa que a mudança de uma fórmula nem sempre gera evento [@sfcdcguia, p. 73]. Se a fórmula usa um valor de **outro** registro, como o preço da tabela, ele pode mudar sem que a venda mude, e a cópia da venda não é avisada. Leve os campos de base, copie também o objeto do preço e calcule no destino. Preço de uma solução dessas: a regra do total passa a existir em dois lugares, e alguém precisa ser dono dela. Se a empresa muda a fórmula toda semana, consulte o total na origem quando precisar dele.
:::

::: exercicio 4. Conferir sem ler tudo
São $n$ registros, dos quais $d$ estão diferentes. Você divide os registros em $b$ blocos iguais e compara um resumo por bloco. Onde o resumo difere, lê o bloco inteiro. No pior caso, cada diferença cai em um bloco. Que $b$ dá o menor custo? Calcule para $n = 40.000$ e $d = 4$.
:::

::: solucao
O custo é $b$ resumos mais $d$ blocos de $n/b$ registros: $C(b) = b + \frac{dn}{b}$. Para dois números positivos, a soma é pelo menos o dobro da raiz do produto, então $C(b) \ge 2\sqrt{dn}$, com igualdade quando $b = \sqrt{dn}$. Aqui, $b = \sqrt{160.000} = 400$ blocos de 100. O custo é $400 + 4 \times 100 = 800$, em vez de 40.000.

Com vários níveis de blocos, o custo cai mais. E há métodos em que a troca é proporcional ao **tamanho da diferença**, sem blocos [@eppstein2011, p. 1]. O limite é prático: alguém precisa calcular o resumo na origem. Em uma plataforma alugada, veja quais contagens e somas ela faz por você e quanto cobram do limite. Um resumo por contagem não vê uma troca que preserva a contagem, como V3 e V5 acima.
:::

::: exercicio 5. Quantos leitores cabem
Na edição Unlimited, sem pacote extra, a cota é de 50.000 eventos em 24 horas. Com 9.000 eventos por dia, quantos leitores cabem? Com o número máximo, uma parada de 48 horas se recupera em quanto tempo?
:::

::: solucao
$5 \times 9.000 = 45.000$ cabe; $6 \times 9.000 = 54.000$ não cabe nunca. Com cinco, a parada acumula $5 \times 18.000 = 90.000$ entregas. A cota parada libera 50.000 de uma vez. As 40.000 restantes saem com a sobra de 5.000 por dia: **oito dias**. O programa da aula, que anda hora a hora, dá nove. A lista "cabe na cota" olhava o dia comum. O desenho precisa caber também no dia seguinte à queda.
:::

## Questão de qualificação
::: exercicio 6. Três áreas e um canal
Uma rede fictícia de aluguel de instrumentos musicais usa a Salesforce, edição Enterprise, e produz 11.000 mudanças por dia. **Logística** precisa saber em segundos que um aluguel fechou. **Finanças** quer a posição do dia às 7h e não tolera diferença no fim do mês. **Marketing** quer "tudo, em tempo real", e já contratou uma ferramenta que assina o canal sozinha. A equipe de integração tem uma pessoa e meia. Em dezembro, a rede para por seis dias.

Desenhe a solução em uma página. Diga o que cada área recebe, o que negou, o que faz na volta de janeiro e qual número faria você mudar de ideia.
:::

::: solucao
Duas respostas são defensáveis. **Um leitor que redistribui**: 11.000 por dia, folga de 14.000, e as três áreas leem de um canal da empresa. Custa uma peça a mais para uma equipe pequena. **Canal só para a logística**, consulta programada para finanças e uma extração diária para marketing. Custa dizer a marketing que a ferramenta contratada não assina o canal.

Três assinantes diretos somam 33.000 e passam da cota. Dois somam 22.000 e cabem, com volta lenta depois de qualquer parada.

Critério, de 0 a 10. **Dois** por fazer a conta da cota com a volta. **Dois** por tratar finanças como reconciliação nos dois lados, e não como velocidade. **Dois** pela volta de janeiro: seis dias passam da retenção, então releitura completa, com posição guardada antes. **Um** por perguntar a marketing que decisão muda em segundos. **Um** por dar nome a quem cuida da conferência com uma pessoa e meia. **Um** pelo usuário do canal, que enxerga todos os registros do objeto. **Um** pelo número que muda a escolha, por exemplo o preço do pacote de eventos contra o custo da peça própria. Perde dois quem promete "sem perda" sem conferência com a origem.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que tipo de diferença entre CRM e estoque é achado por pessoas antes de ser achado pela conferência automática?

**Método.** Em três empresas, colete por 90 dias as diferenças da conferência e, com autorização, os registros informais: caderno, planilha, mensagem de grupo. Classifique cada caso por causa e por quem viu primeiro. Duas pessoas classificam em separado.

**Medida.** Proporção de casos vistos primeiro por pessoas, tempo até o conserto e concordância entre quem classificou.

**Ameaças.** Quem mantém caderno pode parar ao saber que está em estudo, ou caprichar. O registro informal pode ter dado pessoal: recolha a menor parte possível e combine o descarte. E há um risco ético: o caderno pode virar prova contra quem escreveu. Acerte com a empresa, por escrito, que não será usado em avaliação.

# lembrar
## O que está firme e o que tem data
| Afirmação | Que apoio tem |
|---|---|
| reler em ordem, a partir de antes da fotografia, termina certo | prova, com as hipóteses escritas |
| os estados do meio podem voltar no tempo | sorteio que você rodou; descrito pela equipe da Netflix |
| o canal sozinho não prova que está completo | prova |
| a memória precisa durar pelo menos a retenção | prova, se a retenção for cumprida |
| três dias, 1 MB, 100 mil mudanças, 25.000 entregas | documentação de Winter '27, lida em 30/12/2026 |
| pessoas contornam sistemas por eficiência, memória e percepção | estudo observacional em saúde |
| 65% de registros de estoque errados | uma rede de lojas; não transfira o número |

Até onde lemos: das 12 obras desta aula, cinco foram lidas só no resumo. São a de 1995 sobre cópias avisadas por eventos, a do Databus, a dos contornos em ambulatórios, a dos registros de estoque e a tese da USP. Quando aparecem, o texto diz só o que o resumo diz.

## O debate: acompanhar tudo ou comparar de vez em quando
::: debate Sincronizar na hora ou deixar para depois?
Uma tese da USP, de 2011, estudou bancos em que um esquema antigo e um novo convivem durante uma mudança. A saída conhecida mantinha os dois iguais **na mesma transação**. A autoria aponta que isso interfere no funcionamento das aplicações, propõe um processo assíncrono e o compara em laboratório com o método anterior [@domingues2011]. É a mesma troca do canal da Salesforce: a origem não espera por você, e em compensação você fica atrasada e precisa saber quanto. Kleppmann lembra que toda captura assíncrona herda os problemas de atraso das réplicas [@kleppmann2017, p. 455]. David Eppstein e colegas lembram o outro lado do balcão: um registro de mudanças obriga a gravar a cada alteração e supõe que as duas pontas têm uma história em comum, e comparar conjuntos dispensa as duas coisas [@eppstein2011, p. 1]. É por isso que o dia do conserto pede comparação, e não mais registro. Uma comparação diária simples, com um dia de atraso e dona conhecida, pode servir melhor a uma empresa pequena do que um canal de segundos que ninguém sabe religar.
:::

## Perguntas em aberto
::: aberto Com que frequência a plataforma omite um evento?
O guia diz "em casos raros" e não dá número [@sfcdcguia, p. 3]. Uma empresa consegue estimar a sua taxa: conte, por mês, as diferenças que não têm nenhum evento correspondente nem parada que as explique. O dado é difícil de publicar, porque mistura falha da plataforma com falha do próprio programa. Separar as duas exige guardar o canal bruto.
:::

::: aberto Como testar a releitura sem parar o negócio?
A releitura completa é rara, longa e gasta limite. Uma saída a estudar é reler um pedaço por noite, de modo que o objeto inteiro seja conferido a cada semana. Falta medir quanto isso custa em chamadas e quanto tempo um erro fica vivo, em média.
:::

## O que faria esta aula mudar de conselho
Retenção maior ou contratável; um número de sequência sem saltos, que tornaria a omissão visível; a saída do modo beta da assinatura em que o próprio serviço guarda a posição, citada na página da Pub/Sub API; ou uma taxa de omissão publicada. Confira a cada versão.

## Cinco perguntas para a segunda-feira
1. Qual foi a última diferença que a nossa conferência encontrou?
2. Ela pergunta nos dois sentidos?
3. O que o nosso programa faz com um evento de exclusão?
4. Quando rodamos a releitura completa pela última vez, e quanto demorou?
5. Quem mantém um caderno, e já perguntamos o que ele tem que o sistema não tem?
