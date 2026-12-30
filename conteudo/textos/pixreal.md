# ideia
::: limite Leia isto antes
Esta aula é sobre o desenho de um sistema. Não é orientação jurídica. O Banco Alameda, Ana e a equipe são inventados, e os números deles também. As regras do Pix foram lidas em **29/12/2026**, nos documentos públicos do Banco Central, nas versões indicadas. Várias delas já têm data para mudar em 2027.

Se você caiu em um golpe e quer saber o que fazer agora, vá para "Quebre de propósito": há uma tabela com os canais oficiais, na ordem de uso.
:::

## Aceitar, liquidar, creditar e ver são quatro fatos
A primeira passada dividiu o caminho em duas corridas. Agora vamos dar nome ao que acontece em cada uma. Quase todo defeito de um Pix recebido nasce de uma frase vaga, "o Pix caiu", usada para quatro fatos diferentes.

::: definicao Os quatro fatos de um recebimento
1. **Aceitar.** O banco de quem recebe diz ao Banco Central que a conta existe e pode receber. Ainda não há dinheiro.
2. **Liquidar.** O Banco Central troca os saldos das contas dos dois bancos. A partir daqui não há volta.
3. **Creditar.** O banco de quem recebe grava o valor no livro de lançamentos da pessoa.
4. **Ver.** A pessoa recebe o aviso, ou abre a tela e encontra o dinheiro.
:::

A divisão é da aula. Cada fato, porém, está em um documento oficial. O fluxo do Banco Central separa a confirmação que o banco recebedor envia, a transferência entre as contas dos bancos, o crédito na conta da pessoa e a comunicação a ela [@fluxospix, p. 31].

O segundo fato tem definição na norma. A liquidação está feita no momento em que mudam, nos registros do Banco Central, os saldos das duas contas envolvidas. Uma vez feita, ela é irrevogável e incondicional [@res195, regulamento, art. 40]. Essas contas não são a de Ana nem a de quem pagou. São as **Contas PI**, que os bancos mantêm no Banco Central só para isso.

Guarde a consequência. Depois da liquidação, o Alameda **já recebeu** os 250 reais. Se o sistema dele cair nesse instante, o banco tem o dinheiro e Ana não tem o número na tela. O atraso do segundo trecho é uma dívida do banco com ela. Por isso o nome "atraso de tela" engana.

## Quem manda em cada trecho está escrito em nove documentos
Um projeto de Pix começa por uma lista de leituras. Esta é a nossa, com a versão que valia no dia da leitura.

| Pergunta | Documento | Versão lida |
|---|---|---|
| Quando a liquidação é definitiva? | Regulamento do SPI, o sistema de liquidação [@res195] | texto com alterações até março de 2026 |
| Quando rejeitar, bloquear e devolver? | Regulamento do Pix [@bcb1] | texto com alterações até setembro de 2026 |
| Em quantos segundos? | Manual de Tempos [@bcbtempos] | 7.0 |
| Quais são os limites de validação e de liquidação? | Instrução Normativa 243 [@in243] | texto com alterações até outubro de 2024 |
| Em que sequência? | Manual de Fluxos [@fluxospix] | 2.1; a 2.2 vale a partir de 1º/2/2027 |
| Como a mensagem viaja? | Manual das Interfaces de Comunicação [@icom] | 1.12 |
| O que é repetição, e como tratá-la? | Catálogo de mensagens do SPI [@catspi] | 5.13 |
| O que a pessoa vê? | Requisitos Mínimos de Experiência [@requisitos] | 7.3; a 7.4 vale a partir de 1º/3/2027 |
| Como devolver em caso de fraude? | Guia do Mecanismo Especial de Devolução [@guiamed] | 4.4 |

A coluna da direita é parte do projeto. Dois desses documentos já têm sucessor publicado. Quem escreve um limite no código, sem dizer de que versão ele saiu, deixa para a próxima equipe uma investigação. Em [aula:consignado] há um exemplo de regra que mudou cinco vezes em um ano.

## "Instantâneo" junta duas ideias que viviam separadas
Sistemas de pagamento conheciam duas receitas. Na **liquidação bruta em tempo real**, cada ordem move dinheiro entre os bancos na hora. Na **compensação**, muitas ordens pequenas são somadas, e só a diferença é paga depois.

Mauro Arcese, Domenico Di Giulio e Vitangelo Lasorella trabalharam no sistema europeu de pagamentos instantâneos, o TIPS, e explicam a separação. A liquidação bruta servia aos valores altos entre bancos, em máquinas centrais e caras. O varejo ia para a compensação, porque os volumes não cabiam nessa arquitetura. O preço da compensação era a espera: até o acerto final, não havia garantia, e o dinheiro não estava disponível para quem recebia [@arcese2021, p. 7]. A paginação é a impressa.

O pagamento instantâneo quer o volume do segundo e a certeza do primeiro. A norma brasileira o define pelas duas pontas: a transmissão **e a disponibilidade dos fundos para quem recebe** ocorrem em tempo real, em todas as horas de todos os dias do ano [@res195, regulamento, art. 2º, II]. Repare em quem a definição protege. Ela não termina no banco. Termina na pessoa.

Isso responde a uma dúvida comum em reunião. "Nosso Pix liquida em dois segundos" é uma frase sobre o Banco Central. "O dinheiro está disponível para Ana em dois segundos" é uma frase sobre o Alameda. A norma pede a segunda.

## Definitivo entre os bancos, e não para sempre na conta de Ana
A palavra "irrevogável" costuma ser esticada até onde não vai. Ela descreve a transferência **entre os dois bancos**. O crédito na conta de Ana tem outra regra.

O contrato dela com o Alameda precisa trazer uma cláusula em destaque: o banco pode bloquear e debitar valores recebidos por Pix, sem pedir autorização na hora, nos casos do mecanismo de devolução [@bcb1, regulamento, art. 41-C, § 1º]. São casos de fraude com suspeita fundada e de falha do próprio sistema. E, se o Alameda creditou mais do que recebeu por um erro seu, pode retirar a diferença [@guiamed, p. 21].

Quem vem do cartão procura aqui um estorno por contestação de compra. Não é o mesmo mecanismo, e o guia diz isso com todas as letras: não reconhecer a compra não é suficiente, e vendedor de boa-fé não pode ser debitado só porque o mecanismo existe [@guiamed, p. 13].

Para o projeto, sobram três consequências. O livro precisa de lançamentos que **desfazem**, com motivo e ligação com o original, e nunca de linhas apagadas. O dinheiro de Ana tem um estado a mais, o **retido**, que aparece no saldo e não pode ser gasto. E a tela precisa explicar os dois sem linguagem de contrato.

Vale também o contrário. Se o banco pode tirar, precisa provar por que tirou. A pessoa que perde 250 reais em uma terça à noite não quer saber de artigo. Quer saber quem pediu, por qual pagamento, o que ela pode fazer e até quando.

## Um argumento de 1984 diz onde pôr a certeza
Jerome Saltzer, David Reed e David Clark escreveram que certas garantias só ficam completas nas pontas, com o conhecimento de quem usa o sistema. A camada de baixo pode ajudar no desempenho, mas não consegue prometer sozinha [@saltzer1984].

O caso de Ana mostra a ideia inteira. A rede entre os bancos confirma cada pacote. A interface do Banco Central confirma cada mensagem gravada. O sistema de liquidação confirma cada transferência. Nenhuma dessas confirmações prova que Ana pode gastar o dinheiro. Só o livro do Alameda prova, e só uma conferência entre o livro e o Banco Central prova que o livro está certo.

Três decisões da aula saem daí:

- a chave que evita crédito repetido mora **no livro**, junto do lançamento, e não na fila;
- a prova de que nada se perdeu é uma **conferência** com a lista do Banco Central, e não a ausência de erros no registro;
- a tela mostra a versão do livro, para que se saiba de que certeza ela fala.

## O que fica com as aulas vizinhas
O índice de disponibilidade, os percentis e as estatísticas de contestação estão em [aula:metricapix], refeitos com os dados públicos. A devolução lida como compensação está em [aula:saga]. Gravar o fato e o aviso na mesma transação é o assunto de [aula:outbox]. O limite de consultas ao diretório de chaves está em [aula:gateway]. A reserva de dinheiro que o banco mantém para pagar, em [aula:liquidez]. Dividir o tempo de uma pontuação de fraude fica com [aula:fraudelinha], e o número que a tela mostra, com [aula:saldoreal].

Aqui seguimos **um** recebimento, do aviso do Banco Central até a tela de Ana, e perguntamos três coisas em cada passo. Quanto tempo ele pode gastar? O que acontece se a mensagem vier antes, depois ou duas vezes? O que resta fazer se a máquina parar exatamente ali?

# imagine
## O revezamento acerta na passagem e esconde três coisas
A imagem do bastão ensina o principal: não se corre a segunda perna antes de receber a primeira. Creditar antes da liquidação é isso. O tempo ganho é aparente, porque a prova pode ser anulada.

A narradora que numera as passagens também acerta. Ela não precisa de um relógio igual ao dos corredores. Precisa de números seguidos, e de coragem para dizer "falta a 18" em vez de inventar.

**O que a imagem esconde primeiro: o bastão é uma cópia.** Na pista existe um bastão só. Se ele está com a terceira corredora, não está com a segunda. A mensagem de pagamento não é assim. Ela pode chegar duas vezes, e as duas são iguais. Um corredor não recebe dois bastões; um banco recebe.

**Depois: na pista, a equipe para quando o bastão cai.** Todo mundo vê. Em um sistema, o leitor que caiu não avisa. Quem percebe é quem está esperando do outro lado, e a espera se parece com lentidão.

**Por fim: ninguém tenta roubar o bastão.** No Pix, uma parte pequena das corridas é armada por alguém que quer que ela seja rápida. A velocidade que ajuda Ana ajuda também quem precisa sumir com o dinheiro. Todo o desenho da segunda metade desta aula existe por causa dessa diferença, e nenhuma analogia esportiva a mostra.

# preveja
## Quatro previsões que falham depois que se lê o fluxo oficial
**"Quem pagou viu 'concluído', então Ana já tem o dinheiro."** Os dois avisos saem de caminhos separados. Depois da liquidação, o Banco Central avisa o banco de Ana e avisa o banco de quem pagou. Cada um credita ou debita, e cada um fala com o seu cliente [@fluxospix, p. 31-32]. Nada obriga o aviso de Ana a chegar primeiro. É perfeitamente possível a pessoa do outro lado do balcão mostrar o comprovante e a tela de Ana continuar igual. Os dois sistemas estão certos, e a conversa entre as duas pessoas fica tensa.

**"Se o nosso sistema cair, perdemos pagamentos."** Perdem-se **vendas**, e isso já é sério. Dinheiro, não. Uma ordem só é liquidada depois que o banco de quem recebe confirma que pode recebê-la [@res195, regulamento, art. 37 e 38]. Banco parado não confirma. A ordem vence em 40 segundos, o Banco Central a rejeita, e o valor volta a ficar livre para quem pagou. Sobra um grupo pequeno e perigoso: as ordens confirmadas um instante antes da queda. A parte "Linha a linha" prova que ele tem tamanho máximo.

**"Uma fila só resolve a ordem."** O Banco Central entrega as mensagens por leitura, e permite até seis leitores ao mesmo tempo por canal [@icom, p. 25]. Com dois leitores já não existe uma ordem única de chegada. Com um só, existe, e a vazão cai seis vezes. A pergunta útil vem antes: que pares de mensagens **precisam** de ordem?

**"Responder depressa melhora o tempo de todo mundo."** Melhora o indicador. Mas confirmar uma conta sem conferi-la transfere o problema para depois da liquidação, onde não existe rejeição. Ali, a única saída é outro pagamento, no sentido contrário.

## O erro comum tem uma raiz: contar a história pelo caminho feliz
As quatro previsões olham para um pagamento que dá certo. Nele, a ordem chega uma vez, o banco aceita, o desfecho chega depois e a máquina não para. É também o único caminho que a demonstração para a diretoria mostra.

O caminho feliz tem uma sequência. Os outros têm dezenas, e ninguém os imagina todos em uma reunião. Na parte seguinte, um programa pequeno faz isso no nosso lugar. Antes de olhar, arrisque: em quantas situações diferentes um único Pix recebido pode estar, se a ordem e o desfecho puderem se repetir, trocar de lugar e encontrar o banco caído?

::: exemplo Escreva antes de continuar
Escolha uma das regras para o Alameda, e diga o que ela deixa passar:
1. creditar quando a ordem chega;
2. creditar quando o aviso de liquidação chega;
3. creditar quando o aviso de liquidação chega, se aquele pagamento ainda não foi encerrado.

A terceira parece perfeita. Tem um defeito que não envolve dinheiro.
:::

# rodar
## Dezesseis passos, e seis deles são do banco de Ana
O Manual de Fluxos descreve o recebimento entre dois bancos ligados direto ao Banco Central. A parte de quem recebe começa no sexto passo [@fluxospix, p. 31]:

| Passo | Quem age | O que acontece |
|---|---|---|
| 6 | Banco Central | Envia a ordem ao banco de quem recebe |
| 7 e 8 | Alameda | Lê a ordem, valida a conta de Ana e faz uma **anotação provisória de crédito** |
| 9 | Alameda | Pede que o pagamento prossiga |
| 10 e 11 | Banco Central | Recebe o pedido e transfere entre as contas dos bancos |
| 12 | Banco Central | Avisa o Alameda que terminou |
| 13 e 14 | Alameda | Lê o aviso e efetiva o crédito |
| 15 e 16 | Alameda e Ana | O aviso sai, e Ana o recebe |

A expressão do passo 8 é a mais valiosa da página. O regulador previu um estado intermediário: o crédito existe como anotação e não como dinheiro. Quem pula esse estado acaba guardando a informação em algum lugar sem nome, como uma fila, uma variável ou um registro de erros.

```svg alt="Três colunas: Banco Central, Alameda e Ana. A ordem vai do Banco Central ao Alameda, que faz a nota provisória e responde aceito. O Banco Central liquida e manda o desfecho. O Alameda grava o crédito e avisa Ana" legenda="De cima para baixo, com os números dos passos do manual. A caixa amarela tracejada é uma anotação: Ana não a vê e não pode gastá-la. A caixa verde é dinheiro no livro."
<svg viewBox="0 0 400 402" font-family="system-ui"><rect width="400" height="402" fill="#0f1419"/><rect x="8" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="60" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">B. Central</text><rect x="148" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Alameda</text><rect x="288" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="340" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Ana</text><path d="M60 44V372M200 44V372M340 44V366" stroke="#475569" stroke-width="2"/><path d="M60 82H196" stroke="#c084fc" stroke-width="2.5"/><path d="M187 76L196 82L187 88" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="128" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">6 ordem</text><rect x="142" y="98" width="116" height="44" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="117" font-size="15" text-anchor="middle" fill="#facc15">nota</text><text x="200" y="135" font-size="15" text-anchor="middle" fill="#facc15">provisória</text><path d="M200 176H64" stroke="#6aaeff" stroke-width="2.5"/><path d="M73 170L64 176L73 182" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="130" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">9 aceito</text><rect x="10" y="194" width="100" height="40" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="60" y="219" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">liquida</text><path d="M60 268H196" stroke="#c084fc" stroke-width="2.5"/><path d="M187 262L196 268L187 274" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="128" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">12 desfecho</text><rect x="142" y="284" width="116" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="309" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">crédito</text><path d="M200 360H336" stroke="#34d399" stroke-width="2.5"/><path d="M327 354L336 360L327 366" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="270" y="352" font-size="15" text-anchor="middle" fill="#e6edf3">15 aviso</text><text x="340" y="388" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">vê</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M60 82H200V176H60V268H200V360H340"/></circle></svg>
```

Três desses passos carregam o relógio do Banco Central. O tempo do Alameda começa quando a ordem fica **disponível para leitura** e termina quando a resposta **chega** ao Banco Central [@bcbtempos, p. 9]. Metade precisa caber em 1,4 segundo, e 95%, em 2,3 segundos [@bcbtempos, p. 10]. Os dois extremos ficam fora das paredes do banco. Se o leitor do Alameda dorme meio segundo entre uma leitura e outra, esse meio segundo já está na conta.

Agora procure, na mesma tabela, um relógio para os passos 13 a 16. Não há. Voltaremos a isso.

## Todas as histórias possíveis de um pagamento
O programa abaixo faz o que ninguém consegue fazer de cabeça. Ele parte de uma ordem recém-chegada e visita **todas** as situações alcançáveis, com estas liberdades:

- o Banco Central pode rejeitar por tempo a qualquer momento antes de liquidar;
- a ordem e o desfecho podem ser processados em qualquer ordem;
- o banco pode cair depois de processar uma mensagem e antes de confirmar a leitura. A mensagem então volta.

Em cada situação, ele procura cinco defeitos. É a ideia da verificação de modelos, em miniatura.

```python rodar
def passos(e, regra):
    """Todos os próximos estados possíveis a partir de um."""
    spi, ordem, aviso, nota, creditos, encerrado = e
    # o SPI rejeita por tempo ou, se o banco aceitou, liquida
    if spi in ("espera", "aceito"):
        yield "rejeitado", ordem, 1, nota, creditos, encerrado
    if spi == "aceito":
        yield "liquidado", ordem, 1, nota, creditos, encerrado
    if ordem:  # o banco processa a ordem
        novo = "aceito" if spi == "espera" else spi
        n, c = nota, creditos
        if regra == "cedo":
            c = min(2, c + 1)
        elif not (regra == "lápide" and encerrado):
            n = 1
        for fica in (0, 1):  # 1: caiu antes de confirmar
            yield novo, fica, aviso, n, c, encerrado
    if aviso and spi != "espera":  # o banco processa o desfecho
        c = creditos
        if spi == "liquidado" and regra != "cedo":
            if regra == "sem memória" or not encerrado:
                c = min(2, c + 1)
        for fica in (0, 1):
            yield spi, ordem, fica, 0, c, 1


def defeitos(e):
    spi, ordem, aviso, nota, creditos, _ = e
    if creditos > 1:
        yield "creditou duas vezes"
    if creditos and spi != "liquidado":
        yield "creditou sem liquidação"
    if not (ordem or aviso) and spi in ("liquidado", "rejeitado"):
        if spi == "liquidado" and creditos == 0:
            yield "liquidou e não creditou"
        if nota:
            yield "sobrou nota provisória"


def explorar(regra):
    inicio = ("espera", 1, 0, 0, 0, 0)
    vistos, fila, achados = {inicio}, [inicio], set()
    while fila:
        e = fila.pop()
        achados.update(defeitos(e))
        for p in passos(e, regra):
            if p not in vistos:
                vistos.add(p)
                fila.append(p)
    return len(vistos), sorted(achados)


for regra in ("cedo", "sem memória", "chave única", "lápide"):
    total, achados = explorar(regra)
    print(f"{regra}: {total} estados")
    for a in achados or ["nenhum defeito"]:
        print("   ", a)
```

São no máximo 32 situações, e cada regra tropeça em algumas delas. Leia de cima para baixo.

**Creditar cedo** cria dinheiro. A ordem pode ser rejeitada depois do crédito, e a repetição credita de novo. São os dois defeitos caros.

**Sem memória** espera a liquidação, e credita uma vez por entrega. Como a entrega pode repetir, Ana recebe 500.

**Chave única** acerta o dinheiro em todas as situações. Sobra um defeito discreto: a ordem repetida, processada depois do fim, reabre a anotação provisória. Se a tela soma as anotações em um campo "a receber", Ana vê um Pix fantasma. Se um relatório as soma, o fechamento não bate. O mesmo acontece quando a rejeição é lida antes da ordem.

**Lápide** guarda que aquele pagamento terminou, mesmo que nada tenha sido creditado. Uma mensagem que chega depois encontra a marca e não faz nada. Nenhum defeito, em nenhuma das situações.

::: limite O que esta exploração não prova
O programa verifica o **desenho**, com um pagamento, um banco e estes defeitos. Não verifica o código real, nem a disputa de dois pagamentos pela mesma conta, nem um erro do Banco Central. Também não diz que o desfecho chega: diz que, **quando** as mensagens acabam, o estado está certo. Para o caso em que uma mensagem não vem, existe a conferência.
:::

## A noite em que o leitor parou por três minutos
Uma segunda-feira, 19h02. O Alameda recebe 40 Pix por segundo. Jandira está de plantão. Uma versão nova do leitor de mensagens entra no ar e trava. Os números são inventados.

1. **19h02min10s.** O leitor para. Nenhuma ordem é lida e nenhuma resposta sai.
2. **19h02min50s.** As primeiras ordens sem resposta chegam a 40 segundos e são rejeitadas. As pessoas que pagavam veem uma mensagem de falha. A regra manda que ela deixe claro que o erro é da instituição, e não de quem paga [@requisitos, p. 15].
3. **19h05min10s.** Jandira volta a versão anterior. A leitura recomeça.
4. **19h05min20s.** O acumulado acabou, e o tempo de resposta volta ao normal.

Dois grupos ficaram para trás, e pedem trabalhos diferentes.

O primeiro é grande. Em três minutos chegaram cerca de $40 \times 180 = 7\,200$ ordens que ninguém respondeu. Nenhuma foi liquidada. O dano é gente que não conseguiu pagar a farmácia, e isso não se conserta com programa.

O segundo é pequeno. Entre a resposta do Alameda e a leitura do desfecho passam, digamos, 0,8 segundo. No instante da queda, cerca de $40 \times 0{,}8 = 32$ pagamentos estavam nesse intervalo. Alguns foram liquidados: o dinheiro entrou no banco, e 32 pessoas, no pior caso, não o viam. Com o valor médio de R\$ 440 por Pix em 2025 [@gestaopix2025, p. 16], são cerca de R\$ 14 mil.

O painel de Jandira mostrava 7.200 em vermelho e não mostrava os 32. Essa é a parte da história que vale lembrar. **O número que assusta é o das vendas perdidas; a dívida está no número pequeno.**

A volta também tem uma conta. Se cada um dos seis leitores leva 40 milissegundos por ciclo e traz dez mensagens, a leitura dá 1.500 mensagens por segundo. O acumulado tem duas por pagamento, a ordem e a rejeição: 14.400. Como continuam chegando 80 por segundo, o escoamento leva $14\,400 / (1\,500 - 80) \approx 10$ segundos. Nesse intervalo, uma ordem nova espera atrás das velhas, e perto de 400 pagamentos bons estouram os 2,3 segundos. Supusemos que tudo o que ficou para trás é entregue. O manual não diz por quanto tempo a interface guarda uma mensagem não lida.

Uma melhoria sai direto dessa conta: ao voltar, olhe primeiro a hora de cada ordem. Uma ordem com mais de 40 segundos não merece consulta de fraude nem validação de conta. Responder depressa às que ainda têm prazo salva gente de verdade.

## A corrida que o banco de Ana costuma perder
Agora troque Ana por alguém que empresta a conta a um golpe. O pagamento chega igual. Nenhum passo da tabela muda. Muda o que acontece depois: o dinheiro sai em minutos.

Pesquisadores de Manaus publicaram em 2026 um simulador aberto do Pix, o PixSim, ajustado aos dados públicos do Banco Central. Ele parte de um caso descrito em um treinamento do próprio regulador, em que as primeiras contas repassavam o valor de dois a quatro minutos depois do crédito [@pixsim2026, p. 2]. Para a demora da vítima em reclamar, usa dois grupos: 35% com mediana de 20 minutos, e os demais com mediana de 120 horas [@pixsim2026, p. 6].

Uma conta de guardanapo mostra o tamanho do problema. Suponha que o tempo até o dinheiro sair e o tempo até a reclamação sejam exponenciais e independentes, com medianas $m_s$ e $m_r$. A chance de a reclamação chegar primeiro é

$$ P = \frac{m_s}{m_s + m_r} $$

Com $m_s = 3$ minutos e $m_r = 20$, dá 13%. No grupo que demora cinco dias, perto de zero. Misturando os dois, **menos de 5%**. A forma exponencial é uma escolha da aula, feita para caber em uma linha. O simulador, com muito mais detalhe, chegou a uma ordem de grandeza parecida: sem nenhuma defesa antes da liquidação, 6,5% do valor das vítimas volta pelo mecanismo de devolução, 15% volta por bloqueios preventivos do banco recebedor, e 78,5% se perde [@pixsim2026, p. 13-16].

Os autores são claros sobre o alcance disso. É um modelo, com parâmetros supostos e outros ajustados. A simulação não trata da detecção no banco que recebe, porque contas simuladas são mais fáceis de separar que as reais [@pixsim2026, p. 2]. E um dos períodos de 2026 não foi reproduzido, o que eles registram como falha do modelo.

Ainda assim, a conclusão para o arquiteto é firme, porque nasce da fração acima. Encurtar $m_r$ pela metade ajuda pouco enquanto $m_s$ for de minutos. O que muda o resultado é **agir antes de o dinheiro ficar disponível**. No banco de Ana, isso tem um lugar exato: entre os passos 8 e 14.

# linhas
## Ler a próxima mensagem é o recibo da anterior
A linha 2 do código da previsão traz uma lista de chegadas com o 18 repetido. De onde vem uma repetição, no caso real? O manual da interface responde com uma precisão rara [@icom, p. 19-25].

O Banco Central não chama o Alameda. É o Alameda que busca. O leitor pede a primeira mensagem e recebe, junto com ela, um endereço para a próxima leitura. Ele grava a mensagem e só então usa o endereço novo. **Usar o endereço novo é o que diz "a anterior está guardada".** Para encerrar, o leitor avisa que terminou, e isso confirma as últimas.

```svg alt="O leitor pede uma mensagem; a interface devolve a mensagem 1 e o endereço 2; o leitor grava a mensagem 1 e usa o endereço 2, o que confirma a guarda. Uma queda antes de gravar faz a mensagem voltar; uma queda depois de gravar e antes de pedir faz a mensagem se repetir" legenda="De cima para baixo. Cada X marca um lugar onde a máquina pode parar. Nos dois a mensagem é entregue outra vez; só no amarelo ela já estava gravada, e a chave precisa reconhecê-la."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="8" y="8" width="130" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="73" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Leitor</text><rect x="262" y="8" width="130" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="327" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Interface do BC</text><path d="M73 44V296M327 44V296" stroke="#475569" stroke-width="2"/><path d="M73 80H323" stroke="#6aaeff" stroke-width="2.5"/><path d="M314 74L323 80L314 86" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="72" font-size="15" text-anchor="middle" fill="#e6edf3">há algo para mim?</text><path d="M327 120H77" stroke="#c084fc" stroke-width="2.5"/><path d="M86 114L77 120L86 126" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">mensagem 1 + endereço 2</text><rect x="18" y="138" width="110" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="73" y="162" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">grava 1</text><path d="M73 214H323" stroke="#6aaeff" stroke-width="2.5"/><path d="M314 208L323 214L314 220" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="230" y="207" font-size="15" text-anchor="middle" fill="#e6edf3">endereço 2</text><text x="318" y="236" font-size="15" text-anchor="end" fill="#34d399">1 está guardada</text><path d="M150 130L166 146M166 130L150 146" stroke="#fb8b8b" stroke-width="3.5"/><text x="174" y="144" font-size="15" text-anchor="start" fill="#fb8b8b">queda aqui: volta</text><path d="M150 168L166 184M166 168L150 184" stroke="#facc15" stroke-width="3.5"/><text x="174" y="182" font-size="15" text-anchor="start" fill="#facc15">queda aqui: repete</text><path d="M327 276H77" stroke="#c084fc" stroke-width="2.5"/><path d="M86 270L77 276L86 282" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">mensagem 2 + endereço 3</text><text x="200" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">usar o endereço novo confirma a anterior</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M73 80H327V120H73V214H327V276H73"/></circle></svg>
```

Leia a figura procurando o ponto fraco. Se o Alameda pede a próxima **antes** de gravar, confirma algo que ainda pode perder. Se cai **depois** de gravar e antes de pedir, a mensagem volta. Só existem essas duas posições para a queda. A primeira perde dinheiro de alguém; a segunda repete uma linha. O manual manda escolher a segunda, e avisa que a repetição pode acontecer mesmo com tudo certo [@icom, p. 25].

O manual traz ainda três conselhos que valem para qualquer leitor de fila:

- grave e passe adiante; não processe nada entre duas leituras, porque a demora aumenta a espera de todo mundo e provoca mais repetições [@icom, p. 24];
- a mensagem repetida traz o mesmo identificador de armazenamento, que serve para reconhecê-la [@icom, p. 25];
- no envio, um erro da família 500 quer dizer "talvez tenha gravado". A saída é enviar de novo, porque o sistema é idempotente [@icom, p. 15].

Dois identificadores aparecem aí, e confundi-los é um defeito comum. O de **armazenamento** reconhece a mesma mensagem entregue duas vezes. O do **pagamento**, que o catálogo chama de identificador fim a fim, reconhece o mesmo Pix, ainda que venha em outra mensagem. Se quem pagou reenvia a ordem, cada envio recebe um protocolo diferente [@icom, p. 16]. O catálogo é explícito: o controle é por operação, e nunca por mensagem [@catspi, p. 15]. A chave do livro de Ana é a do pagamento.

## Seis leitores, e a conta da vazão
Quantos pagamentos por segundo cabem nesse desenho? Sejam $k$ leitores, $m$ mensagens por leitura e um ciclo de $c$ segundos, que soma a viagem do pedido e a gravação. A vazão máxima é

$$ V = \frac{k \cdot m}{c} $$

O manual fixa $k \le 6$ por canal e $m \le 10$ [@icom, p. 20, 25]. O ciclo é seu. Com 40 milissegundos, $V = 6 \cdot 10 / 0{,}04 = 1\,500$ mensagens por segundo. Cada Pix recebido gasta pelo menos duas, a ordem e o desfecho, o que dá 750 pagamentos por segundo. Se a equipe esquece de pedir as mensagens em pacote, $m = 1$, e o mesmo hardware atende 75.

Compare com o que se exige. No teste de entrada, um banco com mais de 10 milhões de contas precisa responder a 40 mil ordens em dez minutos, perto de 67 por segundo, e consumir 99% das mensagens em até 200 milissegundos [@roteirospi, p. 9-10]. O dia mais movimentado que o Banco Central registra em seu relatório teve 313 milhões de transações [@gestaopix2025, p. 14]. Dividido pelos segundos do dia, dá 3.627 por segundo no país inteiro, na média, e o pico do dia fica acima disso.

A fórmula ensina onde mexer. A gravação está dentro de $c$. Trocar uma gravação de 30 milissegundos por uma de 5 faz mais pela vazão do que qualquer máquina nova na etapa seguinte. Por isso o primeiro passo só guarda e passa adiante.

## Só três pares precisam de ordem
Com seis leitores, a ordem de chegada deixa de existir. Isso só é um problema se alguém depender dela. Vamos listar quem depende.

**A ordem e o desfecho do mesmo pagamento.** O desfecho pode ser processado antes. A lápide resolve, e a razão merece uma prova, porque ela libera o projeto de uma exigência cara.

::: teorema O estado de um pagamento depende só do conjunto de mensagens
Dê a cada pagamento um de três estados: **nada** < **anotado** < **encerrado**. Ao processar a ordem, o estado vira o maior entre o atual e *anotado*. Ao processar o desfecho, vira o maior entre o atual e *encerrado*, e o crédito é gravado só na passagem para *encerrado*. Então o estado final e o número de créditos são os mesmos para qualquer ordem de chegada e qualquer número de repetições.
:::

::: demonstracao
O estado depois de processar uma lista de mensagens é o maior valor entre *nada* e os valores das mensagens. O máximo não muda quando se trocam os termos de lugar, nem quando um termo se repete. Logo, o estado só depende de quais mensagens apareceram.

O crédito acontece quando o estado passa a *encerrado*. Como o estado nunca diminui, essa passagem ocorre no máximo uma vez. Ela ocorre se, e só se, o desfecho apareceu. Falta ver que o conteúdo do desfecho não depende da ordem: para um mesmo pagamento, o Banco Central ou liquida ou rejeita, e a liquidação não se desfaz. Portanto há um só desfecho possível, e o número de créditos é 1 se ele for "liquidado" e 0 se for "rejeitado".
:::

Quem leu [aula:crdt] reconhece a construção: um valor que só sobe e uma operação de máximo. A anotação provisória só pode existir no estado do meio. Quem a guarda em uma tabela separada, sem o estado, reabre o fantasma que o programa encontrou.

**Dois lançamentos da mesma conta, na tela.** Somar 250 e tirar 30 dá o mesmo em qualquer ordem. O saldo final não precisa de sequência. A **tela** precisa, porque mostra o caminho. É para isso que serve o número da versão na linha 1, e a espera da linha 8.

**Um crédito e um débito com limite.** Se Ana tem 100, recebe 250 e paga 300, a ordem decide se o pagamento passa. Aqui não há truque: alguém precisa decidir a sequência daquela conta, em um lugar só. O livro faz isso.

Todo o resto comuta. Dois pagamentos para pessoas diferentes não se importam um com o outro. Essa é a licença para dividir o trabalho por conta, e ela tem apoio na pesquisa: Tarcisio Ceolin Junior resume, em tese de doutorado na PUCRS, que pedidos sem conflito podem ser processados em paralelo sem ferir a consistência forte [@ceolin2023, resumo]. O próprio Banco Central avisa que a liquidação pode não seguir a cronologia de chegada das ordens [@res195, regulamento, art. 38].

O sistema europeu fez a escolha contrária no miolo, e pelo mesmo raciocínio. São poucas contas de bancos, e quase todo pagamento mexe em alguma das grandes. Não há o que dividir. Os autores puseram o trabalho paralelo nas bordas e uma única linha de execução no centro, que aplica uma lista ordenada de pedidos em memória [@arcese2021, p. 13-15]. Em seus testes, a latência ficou abaixo de 230 milissegundos até 7 mil pagamentos por segundo e passou de 1,3 segundo com 8 mil, quando os componentes da borda saturaram [@arcese2021, p. 22]. A lição para o Alameda: paralelize por conta, e dentro de cada conta faça uma coisa por vez.

## Quanto tempo a tela deve esperar pelo número que falta
A linha 8 guarda o evento adiantado, e a linha 9 pergunta se já dá para seguir. Falta a linha que diz **até quando**. O problema tem nome desde os anos 1980. François Baccelli, Erol Gelenbe e Brigitte Plateau separaram a demora total em três partes: a da rede que embaralha, a de recolocar na ordem e a de entregar [@baccelli1984, resumo]. A segunda é a que Ana sente quando a tela segura o 19 à espera do 18.

O prazo de espera é um percentil escolhido. Se 99,9% dos eventos atrasados chegam em até 800 milissegundos, esperar mais do que isso quase nunca ajuda: o evento provavelmente se perdeu. Passado o prazo, a tela pergunta ao livro. Duas regras completam o desenho:

- **o prazo conta do primeiro buraco**, e não de cada evento novo, ou uma conta movimentada espera para sempre;
- **a resposta do livro traz a versão**, e tudo o que estava guardado com número menor ou igual vai para o lixo.

Há um caso que o buraco não mostra. Se o **último** evento se perde, não existe número seguinte para denunciar a falta. A tela fica no 18, contente e errada. O remédio é o canal repetir de tempos em tempos a última versão conhecida, ou a tela perguntar ao ser aberta. [aula:eventos] mostra quem mais sofre com isso.

## O grupo em dúvida tem tamanho máximo
Voltemos aos 32 pagamentos da noite de Jandira. Quantos podem existir, no pior caso?

::: teorema Se o banco para de aceitar, a dúvida fecha sozinha
Seja $L$ o prazo máximo de liquidação, contado de antes do envio da ordem, e $D$ o maior tempo entre uma liquidação e o crédito correspondente enquanto o leitor funciona. Suponha que o banco deixe de aceitar ordens e de ler desfechos no instante $T$. Então:
1. todo pagamento liquidado e não creditado foi aceito no intervalo de $T - L - D$ a $T$;
2. a partir de $T + L$, nenhum outro pagamento entra nesse grupo.
:::

::: demonstracao
Tome um pagamento liquidado e não creditado. Ele só pôde ser liquidado depois de aceito, então o instante do aceite $a$ é no máximo $T$. Seja $s$ o instante da liquidação. O prazo $L$ começou a correr antes do aceite, então $s \le a + L$.

Se fosse $s + D \le T$, o crédito teria sido feito com o leitor ainda funcionando. Como não foi, $s > T - D$. Juntando as duas desigualdades, $a \ge s - L > T - D - L$. Isso prova a primeira parte.

Para a segunda, $s \le a + L \le T + L$. Depois de $T + L$, toda ordem aceita já foi liquidada ou rejeitada, e nenhuma nova foi aceita.
:::

Com $L$ de 40 segundos, a frase prática é: **quarenta segundos depois da parada, a lista de pagamentos em dúvida está pronta e não cresce mais.** A equipe não corre atrás de um alvo móvel. Pode consultar, creditar e conferir com calma.

```svg alt="Linha do tempo: antes da faixa, pagamentos já creditados; na faixa amarela, de T menos L menos D até T, os aceites em dúvida; em T o banco para; em T mais L a lista fecha" legenda="O tempo corre para a direita. A linha rosada é a parada. Depois da linha verde, nenhum pagamento novo entra na lista."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 150H384" stroke="#94a3b8" stroke-width="2.5"/><rect x="96" y="84" width="104" height="66" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="148" y="112" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">em dúvida</text><text x="148" y="132" font-size="15" text-anchor="middle" fill="#facc15">aceitos aqui</text><path d="M200 50V166" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">para</text><path d="M322 50V166" stroke="#34d399" stroke-width="3"/><text x="322" y="40" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">fecha</text><path d="M206 100H316" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="261" y="90" font-size="15" text-anchor="middle" fill="#6aaeff">SPI liquida</text><text x="261" y="120" font-size="15" text-anchor="middle" fill="#6aaeff">ou rejeita</text><text x="52" y="142" font-size="15" text-anchor="middle" fill="#34d399">creditados</text><text x="96" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T − L − D</text><text x="200" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T</text><text x="322" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T + L</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">só a faixa amarela pode ter ficado sem crédito</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 150H384"/></circle></svg>
```

A prova também entrega um alerta. O valor de $L$ depende do canal. No canal secundário, usado para pagamentos agendados, o limite é de 45 minutos [@in243, art. 19]. Ele recebe volumes grandes de madrugada, por desenho: entre meia-noite e oito, cada instituição pode enviar dez vezes mais operações por segundo do que de dia [@icom, p. 17]. Trocar uma versão às três da manhã, "porque está calmo", pode abrir uma janela de dúvida mais de 60 vezes maior. A hora calma para quem olha a tela não é a hora calma para a fila.

E há uma condição escondida na prova. Ela supõe que o banco **para** de aceitar. O pior desenho é o que aceita por uma peça e credita por outra: a primeira continua de pé, a segunda caiu, e o grupo em dúvida cresce a noite toda. Se o crédito está parado, a resposta certa à próxima ordem é não aceitá-la. Recusar uma venda por 40 segundos é ruim. Acumular dívida com pessoas que não sabem dela é pior.

## Três listas, e o que fazer com cada diferença
Fechada a lista, a recuperação é uma comparação. O Banco Central oferece os dados por mensagem: o saldo da conta do banco, os detalhes de um lançamento, ou a relação de lançamentos em um intervalo de até 24 horas [@res195, regulamento, art. 16, III; @catspi, p. 20]. Do outro lado estão as anotações provisórias e o livro.

```python rodar
# nota no banco, liquidação no SPI, crédito no livro
aceitos = {"E1": 250, "E2": 40, "E3": 90, "E4": 15}
spi = {"E1": 250, "E2": 40, "E5": 70}
livro = {"E1": 250, "E9": 33}

for chave in sorted(aceitos.keys() | spi.keys() | livro.keys()):
    a, s, c = (m.get(chave) for m in (aceitos, spi, livro))
    if s and c:
        acao = "confere" if s == c else "valor diferente: parar"
    elif s:
        acao = "creditar agora" if a else "creditar e investigar"
    elif c:
        acao = "crédito sem liquidação: parar e investigar"
    else:
        acao = "desfazer a nota"
    print(chave, "|", acao)
```

Leia as ações na ordem em que doem.

**E2** é um dos 32: foi anotado e liquidado, e não foi creditado. O programa credita, com a mesma chave. Se o aviso atrasado chegar depois, a chave o recusa.

**E5** foi liquidado e o banco não tem anotação. Isso não deveria existir, porque a liquidação exige o aceite do banco. Credite, porque o dinheiro é de alguém, e investigue, porque uma peça aceitou sem anotar.

**E9** é o caso que para tudo. Existe crédito e não existe liquidação. Ou o banco creditou cedo, ou a lista veio incompleta. Corrigir sozinho, aqui, é tirar dinheiro de uma pessoa com base em uma lista que pode estar errada. Chame gente.

**E3 e E4** foram anotados e não liquidados. A nota sai. Só faça isso depois de $T + L$: antes, a ausência na lista não quer dizer nada.

::: exemplo A armadilha do sábado
A conferência pode falhar por causa do calendário. Uma liquidação feita em dia não útil recebe a data contábil do próximo dia útil, no fuso de Brasília, embora o instante registrado siga o horário universal [@res195, regulamento, art. 40 e 43]. Um Pix de sábado às 22h aparece com a data de segunda. Quem compara "os lançamentos de sábado" dos dois lados acha centenas de diferenças que não existem. Compare por chave, e use a data só para escolher o intervalo.
:::

## O orçamento de 2,3 segundos se divide por riscos
O indicador pede que 95% das respostas saiam em 2,3 segundos. O caminho tem quatro etapas: ler, validar a conta, avaliar fraude e responder. Que meta dar a cada equipe? A resposta intuitiva, "cada uma cumpre o seu P95", está errada, e [aula:metricapix] mostra por que percentis não se somam. Existe uma regra que funciona sempre.

::: teorema Divida o tempo e divida também o risco
Sejam $X_1, \dots, X_n$ os tempos das etapas, $q_i$ o limite de cada uma e $\alpha_i$ a chance de a etapa $i$ passar do seu limite. Então

$$ \Pr\Big[\sum_i X_i > \sum_i q_i\Big] \le \sum_i \alpha_i $$

sem nenhuma suposição sobre a dependência entre as etapas.
:::

::: demonstracao
Se a soma dos tempos passa da soma dos limites, pelo menos uma etapa passou do seu limite. Se nenhuma passasse, somando as desigualdades $X_i \le q_i$ teríamos o contrário. Logo, o evento da esquerda está contido na união dos eventos $X_i > q_i$. A probabilidade de uma união é no máximo a soma das probabilidades.
:::

Para cumprir 5% com quatro etapas, dê a cada uma um limite que ela estoure em 1,25% dos casos. Ou seja, o P98,75 de cada etapa, com limites que somam 2,3 segundos. É mais rígido do que parece necessário, e o programa mostra quanto da rigidez é exagero.

```python rodar
from random import Random


def percentil(valores, p):
    return sorted(valores)[int(len(valores) * p / 100)]


def simular(juntos, n=20_000):
    """Quatro etapas; `juntos`: ficam lentas ao mesmo tempo."""
    r, etapas = Random(7), [[], [], [], []]
    for _ in range(n):
        comum = r.gauss(0, 1)
        for e in etapas:
            z = comum if juntos else r.gauss(0, 1)
            e.append(0.30 * 2.0**z)  # mediana de 0,30 s
    somas = [sum(t) for t in zip(*etapas)]
    return sum(percentil(e, 95) for e in etapas), somas


for juntos in (False, True):
    p95s, somas = simular(juntos)
    dentro = sum(s <= 2.3 for s in somas) / len(somas)
    print("lentas juntas" if juntos else "independentes")
    print(f"   soma dos quatro P95: {p95s:.1f} s")
    print(f"   P95 da soma:         {percentil(somas, 95):.1f} s")
    print(f"   dentro de 2,3 s:     {dentro:.0%}")
```

Com etapas independentes, a soma dos quatro P95 exagera: 3,8 segundos contra 2,6 de verdade. Muita gente conclui que pode relaxar. A segunda metade do resultado explica o perigo. Quando as etapas ficam lentas **juntas**, a soma dos P95 vira a verdade. E elas costumam ficar lentas juntas: dividem o banco de dados, a rede, a máquina e o horário de pico. A garantia que não depende de independência existe para esse dia.

Os números do programa são inventados, e nenhum dos dois cenários cumpre a meta. É de propósito. A conta diz de quanto precisa ser o corte antes de alguém escolher onde cortar.

## O que precisa caber na resposta, e o que não pode estar lá
Antes do aceite só entra o que muda o aceite. Esta é a lista do Alameda.

| Trabalho | Antes de aceitar? | Por quê |
|---|---|---|
| A conta existe, está aberta e é da pessoa indicada | Sim | A norma manda rejeitar se houver problema na identificação [@bcb1, regulamento, art. 39] |
| O pagamento já foi visto | Sim | Responder o mesmo da primeira vez [@catspi, p. 15] |
| A pessoa está marcada por fraude confirmada | Sim, em base local | Quem confirmou a fraude deve rejeitar os pagamentos dela, salvo devoluções [@bcb1, regulamento, art. 89, § 2º] |
| Suspeita sem confirmação | Sim, com prazo curto | Decide entre aceitar e aceitar com bloqueio |
| Consulta ao diretório central sobre a pessoa | Não | O guia recomenda consultar a base inteira de tempos em tempos e deixar o resultado pronto [@guiamed, p. 19] |
| Aviso no celular | Não | Só depois do crédito |
| Pontos, relatórios, modelos | Não | Leem o livro depois |

A quinta linha é uma lição geral. O regulador percebeu que não há tempo para perguntar durante a corrida e mandou **perguntar antes**. A regra pede atualização pelo menos a cada seis meses [@bcb1, regulamento, art. 89, § 3º], e o guia sugere, por exemplo, todo mês. Quanto mais velha a base, mais barato o aceite e pior a decisão. É a mesma troca da réplica atrasada, com outro nome.

Falta decidir o que fazer quando a avaliação de suspeita não responde a tempo. Aceitar sem olhar abre a porta. Rejeitar tudo pune todo mundo pela falha de uma peça. Entre as duas existe uma saída, e ela depende da próxima seção.

## Três respostas para uma suspeita, com donos diferentes do prejuízo
O banco que recebe tem três momentos para agir, e cada um põe o custo do erro em uma pessoa diferente.

```svg alt="Três momentos em uma linha: antes da liquidação, rejeitar, e o erro pesa em quem pagava; no crédito, bloquear por até 72 horas, e o erro pesa em quem recebe; depois, devolver se houver saldo, e o erro pesa em quem pagou" legenda="Da esquerda para a direita, o tempo passa. Embaixo de cada ação está quem carrega o erro. Não há coluna sem ninguém."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M30 40H384" stroke="#475569" stroke-width="3"/><circle cx="68" cy="40" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="68" y="24" font-size="15" text-anchor="middle" fill="#6aaeff">antes</text><rect x="6" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="68" y="90" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Rejeitar</text><text x="68" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">o dinheiro</text><text x="68" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">nem sai</text><text x="68" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">se errar, perde</text><text x="68" y="204" font-size="15" text-anchor="middle" fill="#6aaeff">quem pagava,</text><text x="68" y="223" font-size="15" text-anchor="middle" fill="#6aaeff">na hora</text><circle cx="200" cy="40" r="9" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#facc15">no crédito</text><rect x="138" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="90" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Bloquear</text><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">entra e fica</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">retido 72 h</text><text x="200" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">se errar, perde</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#facc15">quem recebe,</text><text x="200" y="223" font-size="15" text-anchor="middle" fill="#facc15">por dias</text><circle cx="332" cy="40" r="9" fill="#0f1419" stroke="#f472b6" stroke-width="3"/><text x="332" y="24" font-size="15" text-anchor="middle" fill="#f472b6">depois</text><rect x="270" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="332" y="90" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Devolver</text><text x="332" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">se ainda</text><text x="332" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">houver saldo</text><text x="332" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">se errar, perde</text><text x="332" y="204" font-size="15" text-anchor="middle" fill="#f472b6">quem pagou,</text><text x="332" y="223" font-size="15" text-anchor="middle" fill="#f472b6">sem retorno</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M30 40H384"/></circle></svg>
```

**Rejeitar antes de liquidar.** Exige *fundada* suspeita [@bcb1, regulamento, art. 39]. É a única das três em que o dinheiro nem sai do outro lado. Se o banco errou, o prejuízo é um pagamento que falhou, e as duas pessoas ficam sabendo na hora.

**Aceitar e bloquear.** Aqui a suspeita é suficiente, sem precisar ser fundada. O valor entra e fica retido por até 72 horas, enquanto alguém analisa [@bcb1, regulamento, art. 39-B]. A norma tem um detalhe de arquitetura: o bloqueio deve acontecer **simultaneamente ao crédito**. O guia operacional diz "assim que o crédito na conta for efetivado" [@guiamed, p. 19]. A diferença parece de redação, e é de projeto. Se crédito e bloqueio são dois comandos, existe um instante em que o dinheiro está livre, e um programa do outro lado pode estar esperando por ele. Grave os dois na mesma transação. A lista de critérios que a avaliação deve olhar está no artigo: notificações anteriores, idade da conta, horário, perfil de quem pagou e outros que o banco escolher.

**Devolver depois.** O dinheiro já está livre, talvez já tenha ido. Depende de saldo, de prazo e de outra instituição. É o caminho que [aula:saga] detalha.

Agora dá para responder à pergunta que ficou. Quando a avaliação de suspeita não responde, uma saída defensável é aceitar com bloqueio os casos que uma regra simples e local considera de risco, e aceitar os demais. É uma escolha com vítimas dos dois lados, e por isso precisa ser escrita antes, com o nome de quem a aprovou. [aula:descarte] ajuda a escrevê-la.

## Devolver é um pagamento novo, com relógio próprio
Quando Ana recebe por engano e quer devolver, nada volta pelo mesmo trilho. O Alameda debita a conta dela e envia uma **ordem de devolução**, que tem chave própria e não reaproveita a do pagamento original [@catspi, p. 16]. Pode ser parcial, e pode haver várias, até o valor total [@bcb1, regulamento, art. 40].

Isso cria uma regra que o livro precisa guardar: a soma das devoluções nunca passa do valor recebido. Duas devoluções de 150 sobre um Pix de 250, pedidas de dois aparelhos, passam cada uma sozinha e estouram juntas. A conferência e o lançamento precisam estar no mesmo comando, como em [aula:corrida].

E o papel se inverte. Na devolução, o Alameda vira quem envia, e o outro banco precisa aceitar. Se ele recusar, Ana já foi debitada. O débito, portanto, também passa por um estado provisório. Quem construiu as quatro etapas do recebimento com cuidado reaproveita tudo, espelhado.

# quebre
## O trecho que ninguém cobra
A falha da primeira passada estava na conta: a média escondia a cauda. Existe uma falha anterior, a de não medir. Percorra a lista de indicadores do Manual de Tempos e procure o intervalo entre a liquidação e o crédito na conta de quem recebeu. Nesta leitura, ele não apareceu. O manual mede a preparação do banco de quem paga, a resposta do banco de quem recebe, a experiência de quem paga e os prazos de contestação [@bcbtempos, p. 9-18].

Isso não quer dizer que a demora seja permitida. A definição de pagamento instantâneo exige que os fundos fiquem disponíveis em tempo real para quem recebe [@res195, regulamento, art. 2º, II]. Quer dizer que o painel regulatório pode ficar inteiro verde com Ana sem o dinheiro.

É um padrão conhecido: a organização cuida do que é cobrado. O remédio é um indicador da casa, com dono. O Alameda escreveu o dele assim:

- **o que mede:** do instante em que o desfecho fica disponível até o lançamento no livro, e do lançamento até a versão aparecer no canal;
- **meta:** 95% em 2 segundos, 99,9% em 10 segundos;
- **ao lado:** quantos pagamentos liquidados há mais de um minuto continuam sem crédito. A meta desse número é zero;
- **quem vê:** o plantão, no mesmo painel do indicador oficial.

A terceira linha é a que teria mostrado os 32 de Jandira. Os dois primeiros números são metas inventadas pelo banco da aula, e não regra.

## A memória que esquece antes da hora
O catálogo define uma janela de 24 horas para a idempotência no ciclo de pagamento e devolução [@catspi, p. 18]. É a promessa do Banco Central sobre o que **ele** lembra. Uma equipe apressada lê a frase como instrução para o banco e configura a própria memória de repetidos com o mesmo prazo. Funciona por meses.

```python rodar
import sqlite3

DIA = 24 * 60  # em minutos
PIX = ("E77", 250)
entregas = [(0, *PIX), (3, *PIX), (30 * 60, *PIX)]


def com_prazo():
    vistos, saldo = {}, 100
    for minuto, chave, valor in entregas:
        visto = vistos.get(chave)
        if visto is None or minuto - visto >= DIA:
            vistos[chave] = minuto
            saldo += valor
    return saldo


def com_livro():
    b = sqlite3.connect(":memory:")
    b.execute("create table livro (chave text unique, valor int)")
    b.execute("insert into livro values ('abertura', 100)")
    for _, chave, valor in entregas:
        b.execute(
            "insert or ignore into livro values (?, ?)",
            (chave, valor),
        )
    return b.execute("select sum(valor) from livro").fetchone()[0]


print("memória de 24 horas:", com_prazo())
print("chave no livro:     ", com_livro())
```

A terceira entrega chega 30 horas depois. De onde ela viria? De casa. Um leitor restaurado a partir de uma cópia antiga, um arquivo reprocessado depois de um incidente, uma fila de falhas que alguém reenviou na segunda-feira. O Banco Central não tem nada com isso.

A comparação com o sistema europeu ajuda a ver o porquê. Lá, a remoção de repetidos na saída não guarda uma lista. Guarda **um número**: o da última posição processada, e descarta tudo o que vem antes. Isso só funciona porque a sequência é única e estrita [@arcese2021, p. 17-19]. O Alameda lê com seis leitores e não tem sequência. Precisa de uma chave por pagamento, e ela precisa durar tanto quanto o lançamento. O livro já guarda os lançamentos por anos. Pôr a chave única ali não custa uma tabela nova, e nenhum prazo de limpeza pode apagá-la por engano.

## Perguntar demais também derruba
Em abril de 2025, o sistema indiano de pagamentos instantâneos, o UPI, sofreu uma pane grande. Segundo a imprensa que cobriu o caso, a operadora ligou a pane ao excesso de consultas de situação: bancos perguntavam repetidas vezes se uma transação tinha terminado. Ela então mandou os bancos vigiarem e moderarem essas consultas, em especial as repetidas sobre a mesma transação [@inc42upi]. Lemos a reportagem, e não o comunicado original.

O mecanismo se deixa reconstruir, e a reconstrução é nossa. Quando o sistema fica lento, mais transações ficam sem resposta. Cada uma gera perguntas. As perguntas ocupam o sistema, que fica mais lento. É a falha em cascata de [aula:cascata], alimentada por quem só queria saber.

O Pix fez uma escolha de projeto que merece ser vista ao lado. O catálogo diz que não é necessário enviar uma consulta para saber se uma operação terminou. Na dúvida, reenvie a **mesma** operação: se ela já foi processada, a resposta anterior volta; se não foi, o processamento começa [@catspi, p. 15]. Pergunta e pedido viram uma mensagem só. O número de tipos de mensagem cai, e o caminho da dúvida é o mesmo caminho do dia a dia, testado milhões de vezes.

A escolha não elimina o risco. Reenviar sem pausa também sobrecarrega, e por isso a interface tem limite de fichas por instituição [@icom, p. 17]. Mas ela tira do ar um erro: o de quem pergunta, recebe "não encontrei", conclui que falhou e paga de novo com outra chave.

## A redundância que falhou junto
Em 27 de fevereiro de 2025, uma falha de hardware no armazenamento parou serviços do TARGET, a infraestrutura europeia. O sistema de grandes valores ficou fora por cerca de dez horas, e o de títulos, por cerca de oito. O de pagamentos instantâneos teve perturbação parcial de uma hora. A primeira suspeita foi o banco de dados. A causa era outra: uma peça crítica e o mecanismo que deveria substituí-la falharam ao mesmo tempo, algo que o fabricante disse nunca ter visto. A análise posterior listou vinte ações [@ecb2025, p. 65].

Três leituras servem ao Alameda.

**Duas cópias não são independentes por serem duas.** Mesmo fabricante, mesma versão, mesmo comando: a falha comum entra pela semelhança.

**O diagnóstico errado custa horas.** Enquanto se investiga o banco de dados, o relógio anda. Vale ter um roteiro que não dependa de saber a causa: parar de aceitar, esperar o fechamento da lista, conferir, voltar.

**O serviço instantâneo sofreu por tabela.** Ele dependia do outro para uma parte do trabalho.

O SPI brasileiro declara dois centros de processamento ativos ao mesmo tempo, com cópia síncrona, retorno em até quinze minutos e perda de dados igual a zero [@pfmispi, p. 9]. E descreve o que faz ao voltar: identifica as ordens que tinha recebido e não liquidado, e rejeita as que passaram de 40 segundos, para que nenhuma fique em estado indefinido [@pfmispi, p. 15]. São declarações do operador sobre si mesmo, feitas em um documento de transparência.

Quinze minutos sem Pix pedem uma resposta do Alameda que não é técnica. O que a tela diz? "Tente de novo" é um mau conselho quando a pane é geral. Diga o que se sabe: o Pix está indisponível, o dinheiro de quem tentou pagar não saiu, e o banco avisa quando voltar.

## Assinar é o ato mais perigoso do sistema
Nada do que vimos protege de alguém que emite uma ordem **válida**. Uma ordem assinada e enviada com observância das regras presume-se legítima e é liquidada [@res195, regulamento, art. 41]. Quem controla a chave de assinatura controla o dinheiro do banco. O caso público de 2025 está contado em [aula:c4ctx].

As regras mudaram em resposta a esse tipo de risco, e mostram quatro defesas que vale copiar em qualquer sistema que move dinheiro.

- **Separar as chaves.** O certificado que abre a conexão não pode ser o que assina mensagens. Em caso de suspeita de ataque, a orientação é trocar os dois juntos, mesmo que só um pareça exposto [@informe3].
- **Limitar o valor de quem está em transição.** Instituições que se ligam por um provedor de tecnologia, ou que ainda não têm autorização própria, ficam limitadas a R\$ 15 mil por Pix, com exceções para quem comprova controles [@bcb1, regulamento, art. 37, §§ 3º e 4º].
- **Um piso que freia sozinho.** Desde março de 2026, o banco pode configurar um saldo mínimo na sua conta de liquidação. Se uma ordem passaria desse piso, é rejeitada, e a conta pode ser bloqueada automaticamente até alguém desbloquear à mão [@res195, regulamento, art. 26-A e 36, § 4º].
- **Uma porta separada para olhar e parar.** Existe um acesso pela internet, fora do canal de mensagens, para ver o saldo e bloquear o envio, com duas pessoas para comandar [@informe10].

O terceiro item é uma ideia rara e boa: uma parada que não precisa entender o ataque. Ela só precisa notar que o dinheiro está saindo além do combinado.

E do lado de quem **recebe**? A mesma equipe que protege a assinatura de saída precisa conferir a assinatura de entrada. Uma mensagem "liquidado" que não veio do Banco Central cria dinheiro na conta de alguém. A conferência de três listas é a segunda barreira: ela pega o crédito sem liquidação, ainda que tarde.

## Quando a proteção machuca quem é honesto
Um bloqueio preventivo retém o dinheiro de quem ainda não foi acusado de nada. [aula:metricapix] mostra que, em outubro de 2026, mais da metade dos Pix retidos acabou liberada. Para quem vende almoço e compra os ingredientes no fim da tarde, 72 horas são três dias de trabalho.

As regras reconhecem isso e dão à pessoa quatro garantias, que são também quatro requisitos de tela:

1. **Aviso imediato**, com motivo, valor, nome de quem pagou, data e hora da transação e o prazo máximo de 72 horas [@requisitos, p. 44].
2. **Poder devolver.** Enquanto o valor está retido, a pessoa pode devolvê-lo inteiro a quem pagou [@bcb1, regulamento, art. 39-B, § 9º]. O guia explica a utilidade: a venda pode ser concluída por outro meio [@guiamed, p. 20].
3. **Fim automático.** Sem indício, o bloqueio cessa na hora e a pessoa é avisada.
4. **Contestar a marca.** Se a análise terminou em marcação por suspeita de fraude, a pessoa pode pedir o cancelamento. O banco responde em até sete dias e guarda os motivos. Sem pedido, a marca fica por cinco anos [@bcb1, regulamento, art. 78-HC e 78-HD].

O quarto item merece mais atenção do que recebe. A marca acompanha o CPF, e outros bancos a consultam. Um erro do Alameda pode fechar portas que o Alameda não vê. Trate a decisão de marcar como a mais grave do sistema: duas pessoas, motivo escrito, amostra revista por quem não participou.

Há também uma palavra que as telas evitam. "Análise de segurança" não diz nada. "Seguramos R\$ 250 que Rui enviou às 14h02. Vamos decidir até quinta, às 14h02. Você pode devolver o valor agora" diz tudo o que a norma pede e o que a pessoa precisa para organizar o dia.

Jane Ngan reconstruiu a história desse tipo de golpe no Reino Unido, com documentos, inquéritos parlamentares e relatos de vítimas. Segundo ela, a pressa por pagamentos instantâneos avançou apesar de riscos conhecidos, e a responsabilidade foi empurrada para o indivíduo sob o nome de educação do consumidor [@ngan2025, resumo]. O argumento serve de freio a uma saída fácil. Escrever mais avisos na tela é barato e transfere trabalho. Antes do próximo aviso, pergunte o que o banco poderia ter feito naquele segundo e não fez.

## Setenta e duas horas, do lado de quem atende o telefone
As quatro garantias acima estão na norma. Às 18h05 de uma sexta-feira, elas dependem de Corina, que tem cinco minutos por ligação. A cena é composta e fictícia, com números inventados.

**17h40.** Higino monta móveis planejados. Um cliente novo paga R\$ 1.840 por Pix, e o Alameda retém. O valor é alto para a conta dele, e quem pagou nunca tinha pagado antes. O prazo máximo termina na segunda, às 17h40. No sábado, às 7h, ele precisa pagar o frete e o ajudante.

**18h05.** Ele liga. Corina lê na tela: "restrição de segurança; não informar detalhes". Ela diz isso, com outras palavras. Ele pergunta até quando. Ela não pode dizer. Ele grita. Ela pede que aguarde.

**18h11.** Ele desliga e liga de novo. Atende outra pessoa, e a história recomeça.

### Três pessoas razoáveis e uma instrução ruim
Orestes, da análise de fraude, escreveu a instrução. Ele tem um bom motivo: quem engana também liga, e cada detalhe sobre **critérios** ensina alguém a passar por baixo deles. Corina quer ajudar, e a nota dela cai quando a ligação se alonga. Higino quer organizar o sábado.

Repare no que a instrução esconde. Motivo, valor, nome de quem pagou, hora e prazo máximo **já foram enviados a Higino**, porque o aviso é obrigatório [@requisitos, p. 44]. O texto do regulamento, lido em 29/12/2026, manda comunicar o bloqueio na hora e limita a retenção a 72 horas [@bcb1, regulamento, art. 39-B, §§ 3º e 4º]. Corina estava proibida de repetir o que o banco tinha acabado de escrever. E ninguém contou a ele a saída que mais servia: devolver o valor inteiro a quem pagou e receber por outro meio. O guia diz que essa função existe justamente para proteger quem foi retido sem motivo, sobretudo na urgência [@guiamed, p. 20].

Orestes juntou em uma palavra, "detalhes", duas coisas diferentes: **o que aconteceu com o dinheiro**, que é de Higino, e **como o banco desconfia**, que não se conta.

### Falar mais custa tempo, e calar também
Domingas, que coordena o atendimento, faz a conta de um dia. São 60 pessoas retidas que ligam. Cada uma liga, em média, 2,6 vezes, e cada ligação dura 6 minutos: 15,6 horas. Se a primeira ligação levar 10 minutos e resolver mais, com 1,3 ligação por pessoa, são 13 horas. O 1,3 é uma aposta, a conferir em duas semanas de teste.

A escolha tem dois preços. A média por ligação, que aparece no painel dela todo mês, piora de 6 para 10 minutos. E alguém mal-intencionado que ligar ouvirá, com calma, o que já leu no aviso. O primeiro preço é de Domingas. O segundo é pequeno, desde que Corina confirme quem está falando e **nunca** diga que sinal acendeu, nem que o dinheiro "vai sair". Ela não sabe se vai.

::: exemplo A fala nova, com o que ela não pode dizer
"Confirmei os seus dados. O banco reteve R\$ 1.840 que Fulano mandou hoje às 17h40, para conferir se há fraude. A decisão sai até segunda, 17h40, no máximo. Pode sair antes, e eu não consigo prometer. Se o senhor precisa receber hoje, há um caminho: devolver o valor inteiro a quem pagou, pelo aplicativo, e combinar outra forma. Quer que eu fique na linha enquanto o senhor decide?"

**Fora da fala:** o critério usado, um palpite sobre o resultado e a palavra "suspeito" para falar de Higino.
:::

Naquela sexta ninguém disse isso. O cliente era honesto, o valor foi liberado no domingo, e Higino pagou o frete com dinheiro emprestado do cunhado.

### O que a pesquisa mostra do outro lado da linha
Lailah Vilela e Ada Ávila Assunção estudaram por dentro uma central brasileira com 2.285 pessoas. O tempo de cada ligação valia nota. Em um dos setores, passar de 4min46 para 5min02 derrubava a avaliação de oito para um [@vilela2004, p. 1072-1073]. **Dezesseis segundos.** Havia roteiro até para o tom de voz, e as situações reais não cabiam nele [@vilela2004, p. 1074-1075].

O mesmo artigo impede uma conclusão apressada. Parte da pressa vinha de uma exigência do regulador, a de atender 95% das chamadas em menos de dez segundos [@vilela2004, p. 1072]. Essa regra protege quem está na fila. A empresa, segundo as autoras, a cumpriu apertando cada pessoa em vez de ajustar o número delas. É uma central de telefonia, em 2002, estudada a partir de queixas ao sindicato. Não é um retrato de todas.

::: exercicio Quarenta segundos ao telefone
Uma confeiteira ligou. O banco reteve R\$ 960 às 9h15 de quarta, e ela entrega um bolo amanhã. Escreva o que você diria e leia em voz alta. Precisa caber em 40 segundos.
:::
::: solucao
Uma versão: "Obrigada, confirmei que é a senhora. O banco reteve os R\$ 960 que chegaram hoje às 9h15, para conferir se há fraude. O prazo máximo é sábado, às 9h15, e a senhora será avisada quando houver decisão. Eu não consigo acelerar nem saber o resultado. Se o dinheiro é para o bolo de amanhã, a senhora pode devolver o valor inteiro a quem pagou e receber de outro jeito. Mostro onde fica?"

**Correção, de 0 a 5.** Diz valor, hora e prazo certo: quarta mais 72 horas é sábado (2). Oferece a devolução como escolha dela, sem empurrar (1). Admite o que não sabe (1). Não revela critério nem trata a pessoa como culpada (1). Se passou de 40 segundos, corte a desculpa, e não o prazo.
:::

**Um degrau acima.** Quem é principal trata a tela de Corina como parte do desenho do Pix, com o mesmo cuidado da tela de Higino, e põe no painel quantas pessoas ligaram de novo no mesmo dia. Uma diretora encontra a própria assinatura em dois lugares. Ela cobra de Orestes a fraude que passou e de Domingas o tempo da ligação. **Ninguém é cobrado pelo sábado de Higino.** E as 72 horas, que a norma dá como limite, viraram o plano de trabalho da equipe porque ela nunca perguntou quantas daquelas horas eram análise.

## Se você caiu em um golpe, comece por aqui
Esta tabela é para ser usada, e não estudada. Lida em 29/12/2026. A pressa ajuda: o dinheiro costuma sair depressa da conta que o recebeu.

| Ordem | O que fazer | O que saber |
|---|---|---|
| 1 | No aplicativo do **seu** banco, área Pix, procure "MED" ou "Contestar Pix" e registre. Se não conseguir, ligue para o atendimento do banco | Vale para golpe, coação, roubo do aparelho e transação que você não fez, mesmo que tenha usado a sua senha. O prazo é de 80 dias [@guiamed, p. 12-14] |
| 2 | Anote o número do protocolo | Você vai precisar dele nos passos seguintes [@senado2026] |
| 3 | Registre boletim de ocorrência. Em alguns estados dá para fazer pela internet | Serve de prova [@senado2026]. O banco **não** pode exigir o boletim para abrir o pedido; pode pedir documentos depois [@guiamed, p. 14] |
| 4 | Se o banco não resolver, fale com a ouvidoria dele e com o Procon | O Banco Central indica esses caminhos para o caso individual [@cartabc, p. 144] |
| 5 | Registre reclamação no Banco Central, pela internet ou pelo telefone **145**, de segunda a sexta, das 8h às 18h | O banco tem até 10 dias úteis para responder. O Banco Central não decide o seu caso; usa a queixa para fiscalizar [@cartabc, p. 144-146] |
| 6 | Procure a Defensoria Pública ou uma advogada | O mecanismo de devolução não esgota os seus direitos |

Para se proteger daqui em diante, há dois serviços gratuitos do Banco Central. O **BC Protege+** avisa as instituições de que você não quer que abram contas em seu nome [@protege]. O **Registrato** mostra contas, dívidas e chaves Pix ligadas ao seu CPF [@agbrasil2026]. Os dois pedem conta gov.br de nível prata ou ouro. Entre digitando o endereço oficial. Ninguém do Banco Central liga oferecendo ajuda para recuperar um Pix, e quem cobra para fazer isso está tentando o segundo golpe. Essa última frase é conselho da aula.

O mecanismo **não** serve para compra que atrasou, arrependimento ou Pix enviado à pessoa errada por engano [@guiamed, p. 13]. No engano, peça a devolução a quem recebeu, pelo seu banco.

E se o seu dinheiro foi **bloqueado** por uma contestação injusta? Responda ao banco com o que prova a venda: conversa, nota, comprovante de entrega. Se o valor for debitado, você pode contestar a devolução [@guiamed, p. 18].

## O que os tribunais têm perguntado ao banco que recebeu
Quem projeta o lado recebedor deveria ler duas decisões do Superior Tribunal de Justiça. Lemos as reportagens, e não os acórdãos inteiros. Nada aqui substitui uma advogada.

Em janeiro de 2025, por maioria, a Terceira Turma decidiu que um banco digital não respondia por um golpe só porque a conta usada era dele. Se a instituição cumpriu o dever de verificar a identidade do titular e de prevenir lavagem de dinheiro, não há defeito no serviço. Se descumpriu, há [@stjleilao2025].

Em outubro do mesmo ano, por unanimidade, a mesma turma acrescentou outra peça. Se ficar provado que o banco, em tempo razoável, não monitorou e não agiu contra movimentações suspeitas em uma conta **usada repetidas vezes** para fins ilícitos, a responsabilidade é dele. No caso julgado, o banco não foi condenado, porque a vítima não trouxe essa prova nem pediu que o ônus fosse invertido [@stjconta2025].

Para a arquitetura, as duas decisões viram uma pergunta: daqui a três anos, conseguiremos mostrar **o que sabíamos daquela conta, em que dia, e o que fizemos**? Isso pede registro da decisão com a versão da regra e os dados usados, e não só o resultado. O registro que protege o banco honesto é o mesmo que ajuda a vítima.

## Quando este desenho é demais
Uma cooperativa com dois mil associados pode não precisar de quase nada disto. Instituições menores participam por meio de outra, que se liga ao Banco Central e liquida por elas. O contrato define a conexão entre as duas [@res195, regulamento, art. 7º, § 2º].

Nesse caso, seis leitores, lápides e orçamento por etapa são problema do fornecedor. Três coisas continuam sendo suas, e não se contratam:

- a **chave única no livro**, porque o fornecedor também repete mensagens;
- a **conferência diária** entre o seu livro e a lista dele;
- a **decisão sobre a conta da pessoa**: bloquear, marcar, avisar e ouvir.

O sinal de que é hora de crescer não é o volume. É a primeira vez que o fornecedor caiu e você não soube dizer quem tinha dinheiro a receber.

# agora
## Uma tarde com a equipe do Pix, em seis perguntas
Este roteiro serve para revisar um recebimento que já existe. Reserve duas horas e chame quem opera, quem atende e quem cuida de fraude. Peça para ver a tela, o registro e o código, e não o desenho.

1. **Mostrem um Pix de hoje nas quatro etapas.** Aceite, liquidação, crédito e aviso, com os quatro horários. Se um dos horários não existe, você achou o trecho cego.
2. **Onde mora a chave que impede o crédito repetido?** Se a resposta tem um prazo de validade, pergunte o que acontece no dia seguinte.
3. **O que acontece com uma ordem que chega depois do desfecho?** Peça para simular em ambiente de teste.
4. **Se o crédito parar agora, o aceite para junto?** Quem desliga, e em quantos segundos?
5. **Quando foi a última conferência com a lista do Banco Central, e o que ela achou?** "Nunca acha nada" é um sinal de que ela pode estar comparando a coisa errada com ela mesma.
6. **Mostrem a mensagem que a pessoa recebe quando o dinheiro é bloqueado.** Leiam em voz alta. Alguém entenderia até quando esperar?

As respostas cabem em uma página. O que não tiver resposta vira a lista de trabalho, na ordem: 4, 2, 5, 3, 6 e 1. As quatro primeiras protegem dinheiro.

## O registro da decisão, preenchido
A escolha principal da aula, no formato curto de [aula:adrmodelo].

**Título.** Creditar o Pix no desfecho, com chave única no livro e parada conjunta.

**Contexto.** Recebemos 40 Pix por segundo no pico. O desfecho chega por leitura, com repetições e sem ordem global. Em agosto, uma versão com defeito deixou 32 recebimentos sem crédito por quatro horas (caso inventado).

**Decisão.** (1) A ordem gera anotação provisória, invisível para a pessoa. (2) O desfecho gera lançamento e aviso na mesma transação, com a chave do pagamento única no livro. (3) Pagamento encerrado nunca reabre. (4) Se o crédito está parado há mais de cinco segundos, o aceite para. (5) Quarenta e cinco segundos depois de toda parada, uma conferência automática compara as três listas.

**Alternativas recusadas.** Creditar no aceite: cria dinheiro se a ordem é rejeitada. Memória de repetidos em cache, com 24 horas: esquece antes de um reprocessamento. Leitor único para manter a ordem: a vazão cai seis vezes, e a ordem não é necessária.

**Consequências.** Recusamos vendas quando o crédito para. A diretoria comercial sabe disso e assinou. A tabela de lançamentos ganha uma restrição, e a gravação fica um pouco mais lenta.

**Revisar quando.** O prazo de 40 segundos mudar; o número de leitores permitido mudar; ou a conferência achar um crédito sem liquidação.

O item 4 é o que mais gera briga, e por isso está escrito. Ele troca um dano visível, a venda perdida, por outro invisível. Sem o registro, na próxima pane alguém religa o aceite para "não perder venda".

## Exercícios
::: exercicio O tamanho da dúvida
O banco recebe 120 Pix por segundo no canal primário. O tempo entre o aceite e o crédito é de 0,5 segundo em média. O leitor e o aceite param juntos às 10h00. (a) Quantos pagamentos ficam em dúvida, em média? (b) Qual é o limite dado pelo teorema, com $L = 40$ s e $D = 1$ s? (c) A que horas a conferência pode começar?
:::

::: solucao
(a) Pela lei de Little, a quantidade média no intervalo é $120 \times 0{,}5 = 60$. (b) O intervalo tem $L + D = 41$ segundos, então são no máximo os aceites desse período: $120 \times 41 = 4\,920$. (c) Às 10h00min40s, com alguma folga para diferenças de relógio. O item (a) é o que se espera; o item (b) é o que se garante. A distância entre os dois mostra quanto o limite é pessimista: ele supõe que toda liquidação demora o máximo.
:::

::: exercicio Lápide sem ordem
A equipe propõe economizar espaço: gravar a lápide só para pagamentos **liquidados**. Os rejeitados não mexem em dinheiro. O que dá errado? Mostre uma sequência.
:::

::: solucao
A rejeição é lida primeiro e, como não gera lápide, nada fica gravado. Depois a ordem atrasada é processada, encontra o pagamento desconhecido e cria a anotação provisória. O desfecho já passou e não volta. A anotação fica para sempre. O dinheiro está certo, e o campo "a receber" e qualquer relatório que some anotações estão errados. Há ainda um custo: o banco responde "aceito" a uma ordem que já morreu.

A alternativa que economiza espaço de verdade é outra: dar prazo às anotações. Uma anotação com mais de $L$ segundos sem desfecho pode ser consultada e desfeita. Isso troca memória por uma rotina a mais.
:::

::: exercicio O orçamento com garantia
O caminho tem três etapas. A equipe de leitura promete 0,3 segundo com 0,5% de estouro. A de contas promete 0,6 segundo com 1%. Quanto tempo e quanto risco sobram para a avaliação de fraude, se a meta é 2,3 segundos em 95% dos casos? E se a meta interna for 2,0 segundos em 99%?
:::

::: solucao
Tempo: $2{,}3 - 0{,}3 - 0{,}6 = 1{,}4$ segundo. Risco: $5\% - 0{,}5\% - 1\% = 3{,}5\%$. A avaliação precisa responder em 1,4 segundo em 96,5% dos casos. Com a meta interna, sobram 1,1 segundo, e o risco fica em $1\% - 0{,}5\% - 1\% = -0{,}5\%$. É impossível garantir por esse caminho. A saída é renegociar o risco das duas primeiras etapas, e não apertar a terceira. O teorema dá uma condição suficiente: a meta ainda pode ser cumprida na prática, mas ninguém pode prometê-la.
:::

::: exercicio Bloquear e creditar
Escreva, em SQL, o recebimento com bloqueio preventivo em uma transação só. A conta tem as colunas `saldo` e `bloqueado`; o disponível é a diferença. Explique o que se vê se a máquina cair no meio.
:::

::: solucao
```sql
begin;
insert into livro (chave, conta, valor, tipo)
  values ('E77', 'conta-1', 250, 'pix recebido');
insert into bloqueio (chave, conta, valor, ate)
  values ('E77', 'conta-1', 250, '2026-12-29 14:02');
update conta set saldo = saldo + 250,
                 bloqueado = bloqueado + 250
  where id = 'conta-1';
commit;
```
O trecho é para leitura e não foi executado. Se a máquina cai antes do `commit`, nada aconteceu, e a mensagem será entregue de novo. Se cai depois, tudo aconteceu, e a chave única do livro recusa a repetição. Em nenhum instante outra transação vê o saldo maior com o bloqueio menor. Com dois comandos em transações separadas, veria.
:::

::: exercicio Quando a hipótese da corrida falha
A fração $m_s/(m_s+m_r)$ supôs tempos independentes. Dê um motivo para eles serem dependentes na vida real, e diga para que lado o erro vai.
:::

::: solucao
Um golpe grande e rápido chama atenção: a pessoa percebe na hora, e quem recebeu também corre mais. Os dois tempos caem juntos. Se caem na mesma proporção, a fração não muda. Outro caminho: contas usadas muitas vezes têm saída automática, com $m_s$ muito pequeno, e atingem muitas vítimas. Ponderar por vítima, e não por conta, piora o resultado. O exercício mostra que a mediana de um grupo misturado engana: calcule por tipo de golpe e some depois, como em [aula:taxabase].
:::

## Um caso de qualificação: a proposta de 0,9 segundo
O Alameda quer anunciar "seu Pix cai em menos de 1 segundo". A diretora de produto traz a proposta e os dados. Os números são inventados.

| Fato | Valor |
|---|---|
| 1. Tempo do aceite hoje, metade e 95% | 0,7 s e 1,9 s |
| 2. Tempo da liquidação ao crédito, metade e 95% | 0,2 s e 0,6 s |
| 3. Parte do aceite gasta com avaliação de fraude, em média | 0,45 s |
| 4. Bloqueios preventivos por dia, e quantos são liberados | 310, e 190 liberados |
| 5. Contas marcadas por fraude confirmada no mês | 420 |
| 6. Dessas, quantas o motor já tinha sinalizado no primeiro recebimento | 260 |
| 7. Reclamações do tipo "o Pix não caiu", por mês | 1.150 |
| 8. Dessas, quantas eram bloqueio sem aviso compreensível | 610 |

A proposta: avaliar fraude **depois** do crédito, em segundo plano. O aceite cairia para 0,25 segundo. O time de fraude é contra. O de atendimento é a favor, porque "metade das reclamações é demora".

**Escreva a recomendação em até duas páginas.** Diga o que os dados permitem concluir, o que falta perguntar e o que fazer na segunda-feira.

::: solucao Uma resposta defensável, e outras possíveis
**O que os dados dizem.** A frase do atendimento está errada. Das 1.150 reclamações, 610 (53%) são de bloqueio mal explicado, e não de demora. Acelerar o aceite não resolve nenhuma delas.

Mudar a avaliação para depois do crédito tira o banco da única posição em que a corrida é ganha. O fato 6 dá o tamanho: 260 de 420 contas (62%) foram sinalizadas no **primeiro** recebimento. Em segundo plano, esse sinal chegaria com o dinheiro livre. A norma também restringe: o bloqueio preventivo deve ser simultâneo ao crédito, o que é incompatível com "depois" [@bcb1, regulamento, art. 39-B].

**O que se pode prometer.** O anúncio mistura relógios. O banco controla o aceite e o crédito. A liquidação e o tempo do outro banco não são dele. "Em menos de 1 segundo" seria falso em boa parte dos casos, e o fato 1 já mostra 95% em 1,9 segundo só no aceite.

**A recomendação.** (1) Recusar a proposta. (2) Reescrever o aviso de bloqueio e medir de novo em 30 dias; é a mudança mais barata, para 53% das queixas. (3) Reduzir a avaliação sem tirá-la do lugar: dados da conta prontos em base local, regra simples primeiro e modelo só para o que ela não decide. (4) Anunciar o que é verdade: "você recebe o aviso assim que o dinheiro está disponível".

**O que falta perguntar.** Quantos dos 190 liberados por dia são as mesmas pessoas, repetidas? Qual o prejuízo por conta sinalizada tarde? Quanto do 0,45 segundo é espera por outra equipe?

**Outra resposta defensável** aceita avaliar em segundo plano pagamentos **pequenos** de quem paga sempre a mesma pessoa, com bloqueio preventivo só para os demais. Ela precisa mostrar o que isso faz com golpes de valor baixo e repetido, e quem aprova o limite.

**Critérios de correção.** Vale mais: notar que a reclamação principal não é de velocidade (3 pontos); usar o fato 6 e a exigência de simultaneidade (3); separar o que o banco controla do que não controla (2); propor medida com prazo e número (1); dizer quem perde com cada escolha (1). Perde ponto quem escreve "melhorar a experiência" sem dizer de quem.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto tempo passa entre a liquidação e a visibilidade para quem recebe, e quanto disso varia entre instituições?

**Por que importa.** Não encontramos um indicador público desse trecho nesta leitura.

**Método.** Voluntários com contas em pelo menos cinco instituições enviam Pix de R\$ 0,01 a si mesmos, em horários sorteados, durante quatro semanas. O comprovante de quem paga traz data e hora da transação. Um segundo aparelho registra quando o aviso chega e quando o saldo muda. O protocolo passa pelo comitê de ética, e ninguém usa conta de terceiro.

**Dado.** Cerca de 20 envios por dia por par de instituições dão mais de 500 observações por par no período. Compare medianas e P95 com intervalos por reamostragem, em blocos de dia.

**Ameaças à validade.** O relógio do aparelho e o do comprovante são diferentes: meça o desvio com uma fonte de hora antes de cada sessão. O aviso depende do sistema do celular: analise o saldo separado do aviso. Pix de valor mínimo entre contas da mesma pessoa pode ter tratamento diferente. E os voluntários têm aparelhos melhores que a média do país.

**O que mudaria a conclusão desta aula.** Se o P95 da visibilidade for igual ao da liquidação em quase todas, o trecho cego é um problema de norma, e não de prática.

# lembrar
## O que está firme, e com que apoio
| Afirmação | Apoio |
|---|---|
| Depois da liquidação não há volta, só outro pagamento | Norma vigente |
| A liquidação exige o aceite do banco de quem recebe | Norma vigente |
| Mensagens podem se repetir, e o banco precisa tratar isso | Manual oficial |
| O estado do pagamento não depende da ordem das mensagens, com três estados e lápide | Prova nesta aula, com as condições dela |
| A dúvida fecha em um prazo conhecido depois da parada | Prova nesta aula, se o aceite parar junto |
| O dinheiro de golpe costuma sair em minutos | Caso do regulador e um simulador; faltam dados por transação |
| Bloquear antes de o dinheiro ficar livre recupera mais do que pedir de volta | Consequência da corrida, com apoio de simulação |

As duas últimas linhas são mais fracas que as outras. Elas vêm de um caso contado em treinamento e de um modelo com suposições declaradas. O Banco Central publica totais por mês, e não o tempo entre o crédito e a saída.

## O debate: quanto de atrito vale um pagamento instantâneo
Uma posição defende a pausa. Se o dano acontece em minutos, um intervalo obrigatório nos casos suspeitos devolve à vítima o tempo que o sistema tirou. A regra brasileira já permite ao banco de quem paga segurar uma ordem suspeita por até 30 minutos de dia e 60 à noite [@bcbtempos, p. 5], e ao de quem recebe, reter por 72 horas.

A outra posição lembra quem paga pela pausa. A maior parte do que se retém é honesta. Quem vende na rua, quem recebe por diária e quem não tem reserva sente a espera de um jeito que a média não mostra. Uma dissertação da USP, com nove entrevistas e um questionário de cerca de 300 respostas, encontrou que a desconfiança das pessoas em relação ao Pix vem dos golpes e das interações, e não de falhas do sistema [@miura2025, p. 10 do PDF]. A amostra tinha escolaridade muito acima da média, como a autora registra, então a opinião de quem mais sentiria a pausa está pouco representada.

As duas posições podem estar certas para pessoas diferentes. O que decide é o par de números que quase nenhum painel mostra junto: quanto a pausa evitou, e de quem ela tirou o quê.

## Problemas em aberto
**Quanto a troca de informação entre bancos encurta a corrida?** O Banco Central planeja um fluxo direto e automatizado entre a instituição que bloqueou e a que iniciou o pagamento [@gestaopix2025, p. 25]. *Como investigar:* comparar o tempo até a decisão antes e depois da adoção, em instituições que entram em datas diferentes. *Ameaça:* quem adota primeiro costuma ser quem já ia melhor.

**O rastreio por várias contas muda o jogo ou muda o jogador?** Os autores do PixSim projetam que ele aumenta a parte recuperada, e avisam que a projeção depende de suposições ainda sem dado publicado [@pixsim2026, p. 19]. *Como investigar:* a série oficial de 2026 e 2027, separada por mudança de regra. *Ameaça:* quem frauda também se adapta.

**Como verificar o código, e não só o desenho?** O nosso programa explora 32 situações de um desenho. A distância até o sistema real é grande. *Como investigar:* gerar as sequências do modelo e executá-las contra o sistema em ambiente de teste. *Ameaça:* a simulação do Banco Central feita pela própria equipe repete os enganos da equipe.

**Existe um bloqueio justo?** Não há, nos documentos lidos, meta pública de quantos bloqueios podem ser injustos. *Como investigar:* amostras revistas por pessoas independentes, com resultado por faixa de renda e tipo de conta. *Ameaça:* o próprio dado de renda é sensível.

## O que faria esta aula mudar de ideia
Um desenho que creditasse no aceite passaria a ser defensável se o aceite viesse com garantia: se a norma obrigasse a liquidação depois dele. Hoje ela não obriga, porque o prazo pode vencer no meio.

A parada conjunta deixaria de valer se o grupo em dúvida fosse sempre conferido e creditado em segundos, sem gente. Aí aceitar durante a pane custaria pouco.

E a chave no livro perderia a importância se a entrega fosse em sequência única. Foi a escolha europeia no centro do sistema. Ela cabe em quem tem poucas contas e controla as duas pontas.

## Cinco perguntas para a segunda-feira
1. Entre "liquidado" e "creditado", quantos pagamentos nossos estão agora? Quem sabe responder sem abrir um chamado?
2. Se o crédito parar, o aceite para?
3. Qual foi a última diferença que a conferência encontrou, e quem a explicou?
4. Quantas pessoas honestas bloqueamos ontem, e o que dissemos a elas?
5. De que versão do manual saiu cada número que está no código?
