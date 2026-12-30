# ideia
::: limite O que esta aula é
O Passe da Feira, as pessoas e os números dele são inventados. As regras e os documentos foram lidos em **29/12/2026**. Nada aqui é orientação jurídica, contábil ou financeira. Se a dúvida é sobre a **sua** conta, fale com a instituição; se ela não resolver, os canais oficiais estão em [aula:pixreal].
:::

## "Qual é o saldo?" são quatro perguntas com a mesma roupa
A primeira passada separou saldo, reserva e disponível. Falta ver por que uma palavra tão comum causa tanta confusão. Ela responde a quatro perguntas, feitas por pessoas diferentes.

| Quem pergunta | O que quer saber | O número certo |
|---|---|---|
| Lara, na fila da barraca | Posso gastar 60 agora? | Disponível |
| Bento, conferindo o mês | O que já entrou e saiu de verdade? | Saldo, ou saldo contábil |
| A contadora | Quanto havia em 31 de março? | Saldo **em uma data** |
| O suporte | O que a tela mostrava às 14h02, quando ela reclamou? | Saldo **como se sabia** naquela hora |

Nenhum número responde às quatro. Quem mostra um só, sem dizer qual, deixa a pessoa escolher a pergunta e errar a resposta.

O Brasil tem uma definição pública útil. O compartilhamento de contas do Open Finance obriga a separar três valores: o **disponível** para uso imediato, o **bloqueado** e o disponível somado ao que está aplicado automaticamente. E avisa que o primeiro não inclui o cheque especial nem os investimentos ligados à conta [@ofcontas]. A mesma especificação exige um quarto campo, a data e a hora da última atualização, e admite que ela seja de poucos momentos ou de "horas ou dias no passado", conforme a instituição capture o dado.

Repare no que o padrão fez. Em vez de prometer um saldo fresco, obrigou cada um a **dizer a idade** do que envia. É a ideia desta aula, escrita em uma norma técnica.

Nos Estados Unidos, um texto do órgão de proteção ao consumidor descreveu o par de números que os bancos de lá usam. O saldo **contábil** não é reduzido pelas reservas de transações pendentes. O **disponível** é, em geral, o contábil, mais os depósitos ainda não compensados que o banco já liberou, menos os débitos autorizados e não liquidados [@cfpb2022, p. 66937]. Guarde a parcela do meio. Lá, dinheiro que ainda não chegou de verdade pode contar como disponível, por decisão do banco. A parte "Linha a linha" mostra o risco dessa soma.

## O saldo é uma conta, e a conta tem uma álgebra
Chame de **livro** a sequência de lançamentos de uma conta, $e_1, e_2, \dots, e_n$, cada um com seu valor $v_i$.

::: definicao Saldo em uma posição
O saldo até a posição $k$ é $S_k = \sum_{i \le k} v_i$. A **versão** de um saldo é a posição até onde ele somou. Um saldo sem posição é um número sem data.
:::

Da definição saem duas propriedades que sustentam quase toda a engenharia do assunto.

**Dá para continuar de onde parou.** Se você tem $S_{17}$, soma os lançamentos seguintes e chega a $S_{20}$ sem reler os primeiros. Matemáticos dizem que a soma transforma a emenda de duas listas na soma de dois números. É isso que permite guardar uma cópia pronta.

**A ordem não muda o total.** Trocar dois lançamentos de lugar não altera o fim. Altera o caminho: o menor valor do mês, e cada saldo intermediário. Muita regra de tarifa, juro e bloqueio olha o caminho, e não o fim. Voltaremos a isso com um processo na Justiça.

## Um lançamento sozinho não existe
O livro de Zica diz "-80, barraca de frutas". Esse dinheiro foi para algum lugar: a conta da barraca recebeu 80. Um livro que só anota um lado consegue somar certo e esconder que dinheiro nasceu ou sumiu.

As **partidas dobradas** resolvem isso há séculos. Cada fato entra em pelo menos duas contas, e a soma de tudo é zero. David Ellerman mostrou que o método usa, sem dizer, uma construção que a matemática só formalizou no século XIX. Uma conta em T é um par de números sem sinal, débito e crédito. Dois pares são iguais quando as somas cruzadas são iguais: [102 // 100] vale o mesmo que [2 // 0]. Esse conjunto de pares é um grupo, em que inverter os lados dá o oposto, e ele o batizou de grupo de Pacioli [@ellerman2014, p. 2-5].

A leitura dele corrige uma explicação repetida em cursos. O "dobrado" não é "mexe em duas contas". Isso vale para qualquer transação, em qualquer método. O dobrado é o **lado duplo** de cada conta [@ellerman2014, p. 5-7]. E um sistema com números de sinal e um lado só chega ao mesmo resultado. As vantagens do método antigo, diz ele, são humanas: evitar o número negativo e dar uma conferência que se faz com lápis.

Para quem programa, isso libera e obriga. Libera: um lançamento pode ter sinal, como no código da aula. Obriga: **a soma por transação tem de ser zero**, e quem confere é o banco de dados, e não a boa vontade.

## O dinheiro de Lara é uma dívida de alguém
Há uma pegadinha de sinal que derruba muita integração. Para Lara, os 420 do cartão são dinheiro dela. Para a empresa que emite o cartão, são **uma dívida com Lara**. No livro da empresa, a conta dela fica do lado das obrigações, junto do que a empresa deve aos fornecedores. A empresa guarda o dinheiro correspondente em outra conta, do lado do que possui.

Por isso a mesma recarga de 500 aparece como crédito no extrato de Lara e, no livro da empresa, como **duas** linhas: entrou dinheiro no banco da empresa e cresceu a dívida com Lara. Ellerman mostra que o par débito e crédito vira número com sinal de dois modos, e que a escolha depende do tipo da conta [@ellerman2014, p. 5]. Quem programa a integração sem perguntar "sinal de quem?" acerta metade das contas e inverte a outra metade.

A visão de dívida também explica uma regra de desenho. Se a soma de todos os saldos dos clientes não bate com o dinheiro separado para eles, o problema não é de tela. É de promessa. Essa é a conferência que a contabilidade faz com o sistema inteiro, e que nenhuma conferência por conta substitui.

## De quem é essa ideia?
A história costuma começar em 1494, com o tratado de Luca Pacioli. B. M. Lall Nigam contestou em 1986. Ele descreveu o *bahi-khata*, sistema indiano de livros, como partida dobrada muitos séculos mais antiga, levada à Itália por comerciantes [@nigam1986, resumo]. No ano seguinte, Christopher Nobes respondeu na mesma revista que as provas eram de ouvir dizer [@nobes1987, resumo].

Lemos só os resumos, e não decidimos a disputa. Ela serve a esta aula por outro motivo. Os dois lados aceitam que comerciantes em lugares diferentes precisaram da mesma coisa: saber quanto tinham, sem confiar em uma memória só.

Em 1982, William McCarthy deu o passo que interessa à arquitetura. Propôs que um sistema compartilhado guarde **recursos, eventos e agentes**, de um jeito que sirva a contadores e a quem não é contador [@mccarthy1982, resumo]. Nessa visão, que é a nossa leitura dela, o saldo deixa de ser um campo que alguém atualiza e vira uma pergunta que se faz aos eventos. O livro do Passe da Feira nasce daí. A cópia pronta existe por velocidade, e nunca por autoridade.

## O que fica com as aulas vizinhas
Como manter uma cópia de leitura, e refazê-la, está em [aula:leituramodelo]. Quem grava e lê em seguida, em [aula:lerescrita]. Por que uma cópia atrasa, em [aula:replica]. Guardar eventos como fonte, com as duas linhas do tempo, em [aula:sourcing]. Dividir uma quantidade em cotas, em [aula:agregado]. O extrato como documento, com o que a regra manda mostrar, em [aula:extrato]. A conferência diária em grande escala será de [aula:reconciliar].

Aqui tratamos do **número**: que pergunta ele responde, quando se pode decidir com ele, como mostrar a idade dele e o que acontece quando ele engana alguém.

# imagine
## A caderneta acerta quase tudo, e falta nela a barraca do lado
A caderneta de Dona Zica tem as duas peças certas. As linhas são o livro. O total a lápis é a cópia, e "até a linha 18" é a versão. Quando a capa e as linhas discordam, ninguém discute com as linhas.

**O lápis é uma escolha.** Tinta sugere verdade. O total a lápis diz, sem palavras, que pode ser apagado e refeito. Uma tela de aplicativo não tem lápis. Todo número nela parece tinta, e por isso a idade precisa ser escrita.

**A imagem esconde as reservas.** Na padaria, a pessoa pega o pão e a linha é escrita. No cartão, existe um intervalo entre "pode levar" e "foi pago", e nele o dinheiro está prometido. Seria preciso imaginar um segundo lápis, de outra cor, com a lista do que foi combinado e ainda não entregue.

**E esconde quem mais escreve.** Dona Zica é a única que anota. Em um sistema, três barracas, um aplicativo e uma rotina da madrugada escrevem ao mesmo tempo. A pergunta deixa de ser "quanto deu a soma?" e passa a ser "em que ordem todos nós escrevemos?".

A última diferença é a mais séria. Na padaria, quem discorda abre a caderneta e soma junto. No aplicativo, a pessoa vê só a capa. Um sistema justo dá a ela um caminho até as linhas.

# preveja
## Quatro previsões sobre saldo que parecem óbvias
**"Se vão me devolver 50, já posso contar com eles."** Uma entrada pendente é uma promessa de outra pessoa. A saída pendente é uma promessa **sua**. As duas aparecem com a mesma palavra, pendente, e devem ser tratadas de modos opostos. Contar a entrada antes da hora é aprovar hoje um gasto que depende de alguém cumprir amanhã.

**"A ordem dos lançamentos não importa, porque a soma é a mesma."** O total é o mesmo. O número de vezes que a conta ficou negativa no caminho, não. Com um saldo de 100 e onze compras, a mesma lista pode gerar um descoberto ou dez, conforme a ordem em que entram. A parte "Linha a linha" prova quais ordens são a melhor e a pior.

**"Atualizar mais vezes deixa o saldo mais certo."** Deixa mais **novo**. Um saldo errado, atualizado a cada segundo, continua errado, agora com aparência de cuidado. Certo e novo são eixos diferentes. O primeiro se testa comparando na mesma versão; o segundo, medindo a distância até o fim do livro.

**"Quem olha o saldo toda hora se organiza melhor."** Pode ser. Mas quem está pior pode olhar menos, e quem olha muito pode ser quem já está tranquilo. Para saber se o aviso ajuda, é preciso sortear quem recebe aviso. A parte "Quebre de propósito" traz dois estudos que chegaram perto disso.

## Por que tanta gente responde 420
Na pergunta da previsão, 420 é a resposta de quem fez a conta certa para outra pergunta. Somou o que está concluído, e isso é o saldo.

O estudo de Victor Stango e Jonathan Zinman, com contas americanas acompanhadas por até três anos, cita uma pesquisa em que a maioria das pessoas disse ter estourado a conta porque **achava que havia dinheiro suficiente** [@stango2011, p. 3]. Elas não erraram a soma. Usaram um número que respondia a outra coisa, ou que estava velho.

::: exemplo Antes de seguir, faça este teste
Abra o aplicativo de uma conta sua. Sem tocar em nada, responda: o número grande é saldo ou disponível? Inclui limite de crédito? De que horas é? Se você não souber uma das três, imagine alguém com pressa, na fila, com o sol na tela.
:::

# rodar
## O disponível é o pior caso, e não o mais provável
O código da previsão calculou `saldo - reservado`. Por que subtrair todas as reservas, se algumas serão desfeitas? Porque o disponível não é uma aposta. É uma garantia. O programa abaixo testa isso à força: ele experimenta **todos** os desfechos possíveis das pendências, em **todas** as ordens, e guarda o menor valor que o saldo atinge.

```python rodar
from itertools import permutations, product

saldo = 420
pendentes = [("barraca de mel", -60), ("aluguel da tenda", -90), ("reembolso prometido", +50)]


def menor_saldo(incluidos):
    """O menor saldo, em qualquer desfecho e ordem."""
    menor = saldo
    for desfecho in product((0, 1), repeat=len(incluidos)):
        pares = zip(desfecho, incluidos)
        valores = [v for d, (_, v) in pares if d]
        for ordem in permutations(valores):
            atual = saldo
            for v in ordem:
                atual += v
                menor = min(menor, atual)
    return menor


saidas = sum(v for _, v in pendentes if v < 0)
otimista = saldo + sum(v for _, v in pendentes)
print("saldo:", saldo)
print("menor saldo possível:", menor_saldo(pendentes))
print("saldo menos as saídas pendentes:", saldo + saidas)
print("contando também a entrada pendente:", otimista)
```

A busca completa deu 270, o mesmo que tirar as duas saídas e ignorar a entrada. Não é coincidência, e a próxima parte prova. A última linha do resultado é a armadilha: contando o reembolso prometido, o programa diria 320. Alguém gastaria 300, e bastaria o reembolso atrasar para a conta virar.

```svg alt="Dois caminhos do saldo, partindo de 420 e terminando em 320. No primeiro, a entrada vem antes e o saldo nunca passa de 320 para baixo. No segundo, as saídas vêm antes e o saldo chega a 270" legenda="Os dois caminhos têm as mesmas três pendências e o mesmo fim. A linha amarela é o disponível: o ponto mais baixo que algum caminho alcança."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M52 20V214H388" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M76 82L168 51L260 88L352 144" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><circle cx="76" cy="82" r="5" fill="#34d399"/><circle cx="168" cy="51" r="5" fill="#34d399"/><circle cx="260" cy="88" r="5" fill="#34d399"/><circle cx="352" cy="144" r="5" fill="#34d399"/><path d="M76 82L168 138L260 175L352 144" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="76" cy="82" r="5" fill="#fb8b8b"/><circle cx="168" cy="138" r="5" fill="#fb8b8b"/><circle cx="260" cy="175" r="5" fill="#fb8b8b"/><circle cx="352" cy="144" r="5" fill="#fb8b8b"/><path d="M52 175H388" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="46" y="87.0" font-size="15" text-anchor="end" fill="#e6edf3">420</text><text x="46" y="180.0" font-size="15" text-anchor="end" fill="#facc15">270</text><text x="200" y="34" font-size="15" text-anchor="middle" fill="#34d399">a entrada vem primeiro</text><text x="258" y="199.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">as saídas vêm primeiro</text><text x="374" y="166.0" font-size="15" text-anchor="middle" fill="#e6edf3">320</text><text x="76" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">agora</text><text x="352" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">fim</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M76 82L168 138L260 175L352 144"/></circle></svg>
```

Uma leitura prática: pergunte de cada parcela, "ela pode piorar a conta?". Se pode, entra no cálculo **já**, inteira. Se só pode melhorar, fica de fora até acontecer.

## A vida de uma reserva tem quatro fins
Uma reserva não é um lançamento pequeno. É um objeto com começo, prazo e fim. O caso mais comum no Passe da Feira:

1. **10h02.** Lara encomenda um pote de mel. A barraca ainda não sabe o peso. O sistema **reserva** 60. O saldo continua 420, e o disponível cai para 360.
2. **10h09.** O pote pesou menos. A barraca cobra 48. A reserva vira um **lançamento de 48**, e os 12 restantes voltam para o disponível.
3. Ou a barraca desiste. A reserva é **anulada**, e os 60 voltam.
4. Ou ninguém faz nada. O prazo vence, e a reserva **expira**.

```svg alt="Uma reserva de 60 com quatro saídas: confirmada inteira, confirmada em parte, anulada ou vencida, cada uma com o que acontece ao saldo e ao disponível" legenda="A caixa tracejada é uma promessa. As quatro da direita são os únicos fins possíveis, e cada reserva chega a um só. A de baixo é a que as equipes esquecem."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="8" y="104" width="112" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="64" y="127" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Reserva</text><text x="64" y="147" font-size="15" text-anchor="middle" fill="#facc15">60</text><path d="M120 131C160 131 150 36 186 36" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M178 30L187 36L178 42" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="190" y="10" width="202" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="291" y="32" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">confirmada inteira</text><text x="291" y="52" font-size="15" text-anchor="middle" fill="#e6edf3">saldo cai 60</text><path d="M120 131C160 131 150 102 186 102" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M178 96L187 102L178 108" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="190" y="76" width="202" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="291" y="98" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">confirmada em parte</text><text x="291" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">cai 48, volta 12</text><path d="M120 131C160 131 150 168 186 168" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 162L187 168L178 174" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><rect x="190" y="142" width="202" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="291" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">anulada</text><text x="291" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">volta 60</text><path d="M120 131C160 131 150 234 186 234" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M178 228L187 234L178 240" fill="none" stroke="#f472b6" stroke-width="2.5"/><rect x="190" y="208" width="202" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="291" y="230" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">vencida</text><text x="291" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">volta 60; avise</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M64 131H120C160 131 150 36 186 36H290"/></circle></svg>
```

O TigerBeetle, um banco de dados feito para lançamentos financeiros, documenta esse desenho com nomes próprios. A transferência pendente ocupa um campo separado e não mexe no valor lançado. Depois ela é confirmada, inteira ou em parte, anulada, ou vence. Só pode ser resolvida uma vez [@tigerbeetle]. Dois detalhes dali valem para qualquer sistema:

- **o limite é conferido na reserva**, e não na confirmação. Se a promessa passaria do saldo, ela falha na hora;
- **resolver não altera a reserva**. Cria um registro novo que aponta para ela. A história de como o dinheiro foi prometido e devolvido continua inteira.

O desenho não é só de cartão. No sistema de liquidação do Pix, o Banco Central faz o mesmo com o dinheiro dos bancos: ao receber uma ordem, bloqueia o valor na conta do banco que paga, e a liquidação usa justamente o que foi bloqueado [@res195, regulamento, art. 36 e 39]. Se o banco de quem recebe não aceita, ou o prazo vence, a ordem é rejeitada e não há o que desfazer.

O fim que as equipes esquecem é o quarto. Uma reserva sem prazo é dinheiro preso para sempre, e ninguém reclama dela no lugar certo. A pessoa liga dizendo "sumiu dinheiro", o atendimento soma o extrato e encontra tudo certo. Os dois têm razão: o saldo está certo e o disponível está errado.

## Uma retenção que cresce sozinha
Existe um tipo de reserva que não nasce de uma compra. No Pix, quando chega uma contestação por suspeita de fraude, o banco de quem recebeu retém o valor pedido ou, se for menor, o que houver. A redação atual exige mais: se entrar dinheiro depois, a retenção é **completada**, até o valor pedido ou até o fim da análise [@bcb1, regulamento, art. 41-D].

Isso é um saldo com memória. Cada entrada muda dois números, e a ordem das operações conta.

```python rodar
saldo, retido, pedido = 80, 0, 250


def mostrar(texto):
    print(f"{texto}: saldo {saldo}, retido {retido}, disponível {saldo - retido}")


def completar():
    """Retém até o pedido, sem passar do dinheiro que existe."""
    global retido
    retido = min(pedido, saldo)


mostrar("antes da notificação")
completar()
mostrar("notificação de 250")
for valor in (100, 40, 90):
    saldo += valor
    completar()
    mostrar(f"entram {valor}")
pedido = 0
completar()
mostrar("análise encerrada sem fraude")
```

Acompanhe a terceira linha. Entram 100 reais e o disponível continua em zero. Para a pessoa, o dinheiro "não caiu". Para o livro, caiu. As duas frases são verdadeiras, e a tela precisa dizer ambas: "recebido: 100; retido: 100, por causa da análise do pagamento de tal dia". A regra do Pix pede quase isso: aviso imediato com o motivo, o valor retido, o prazo máximo e os dados do pagamento contestado [@requisitos, p. 113].

Agora imagine o crédito e a retenção em dois passos separados. Entre eles, o disponível vale 100 por um instante. Um pagamento automático programado para aquela conta passa. O pedido de 250 nunca se completa, e ninguém acha o defeito, porque os dois números finais fecham. Creditar e reter precisam estar na **mesma** transação.

## Um dia do cartão de Zica, visto de quatro lugares
Dona Zica paga fornecedores com o Passe. Acompanhe uma manhã. O livro é a verdade; a cópia do aplicativo está alguns segundos atrás.

| Hora | O que aconteceu | Livro: saldo e disponível | Tela dela |
|---|---|---|---|
| 8h00 | Começo do dia, versão 40 | 700 e 700 | 700, versão 40 |
| 8h15 | Reserva de 150 na barraca de farinha | 700 e 550 | 700, versão 40 |
| 8h15 e 3 s | A cópia alcança | 700 e 550 | 550, versão 41 |
| 8h40 | A farinha é cobrada: 150 | 550 e 550 | 550, versão 42 |
| 9h10 | Venda de 90 entra | 640 e 640 | 640, versão 43 |
| 9h11 | Correção: a venda era de 80 | 630 e 630 | 630, versão 45 |

Três perguntas que o suporte recebe, e onde está cada resposta.

**"Às 8h15 a tela dizia 700 e a compra seguinte foi recusada."** A tela estava na versão 40, e a decisão usou o livro, na 41. As duas certas. Se a tela mostrasse "até o lançamento 40", a atendente explicaria em dez segundos.

**"Meu saldo diminuiu sozinho às 9h11."** Diminuiu porque alguém corrigiu. A correção deixou dois lançamentos: um que desfaz os 90 e outro de 80. A tela pulou da versão 43 para a 45. Uma tela que mostra só o valor final transforma um acerto honesto em susto. Mostre a correção como linha, com o motivo.

**"Quanto eu tinha às 9h10?"** Depende do que se quer dizer. Naquele momento, o sistema **dizia** 640. Hoje sabemos que eram 630. As duas respostas servem a pedidos diferentes, e guardar só uma delas é perder a outra.

## Uma noite de conferência, do começo ao fim
A primeira passada escreveu a comparação. Em volta dela existe uma rotina, com gente dentro. Esta é a do Passe, com números inventados.

1. **1h00. Fixar o corte.** A rotina anota a última posição global do livro, digamos 9.441.207. Nada depois dela entra na conversa desta noite.
2. **1h01. Somar o livro até o corte.** Por conta, com a versão. Isso roda em uma réplica, longe das compras.
3. **1h20. Ler as cópias.** Cada uma declara a sua versão. A comparação usa o livro **naquela** versão, e não no corte.
4. **1h35. Separar em três montes.** 79.640 conferem. 352 estão atrasadas. 8 estão diferentes.
5. **1h36. Refazer as atrasadas** que passaram de cinco minutos de atraso, e contar quantas são. O número vai para o painel. Atraso que cresce noite após noite é um aviso.
6. **1h40. Guardar as 8.** Os dois valores, as duas versões, o caminho que montou a cópia. Só depois, refazer.
7. **8h30. Uma pessoa olha as 8.** Seis vieram do mesmo minuto da mesma versão do programa. Ela procura outras contas daquele minuto, inclusive entre as que "conferem".
8. **9h00. A equipe decide se avisa alguém.** Se a tela de uma pessoa mostrou valor errado e ela comprou com base nele, ela merece saber.

O passo 6 antes do refazer é a diferença entre consertar e aprender. O passo 8 é o que quase nunca está escrito. E o total da noite, 79.640 mais 352 mais 8, precisa dar 80 mil: uma conta que não entrou em monte nenhum é um defeito da conferência.

# linhas
## A linha 8 é uma promessa, e dá para provar
A linha 8 do código subtrai o reservado do saldo. A busca da parte anterior testou um caso. Agora vale para todos.

::: teorema O disponível é o menor saldo que ainda pode acontecer
Uma conta tem saldo $S$ e pendências com valores $p_1, \dots, p_n$, positivos ou negativos. Cada pendência pode terminar em qualquer valor entre zero e $p_i$, e em qualquer ordem. Então o menor saldo possível, em todos os desfechos e momentos, é

$$ D = S + \sum_{p_i < 0} p_i $$
:::

::: demonstracao
**Nenhum desfecho fica abaixo de $D$.** Em um momento qualquer, o saldo é $S$ mais a soma dos valores já resolvidos. Cada valor resolvido é no mínimo $p_i$, se $p_i$ é negativo, e no mínimo zero, se é positivo. As pendências ainda abertas contribuem com zero, que também não é menor que o $p_i$ negativo. Logo, a soma é no mínimo $\sum_{p_i<0} p_i$.

**Algum desfecho chega a $D$.** Resolva primeiro todas as pendências negativas, inteiras, e nenhuma positiva. Nesse momento o saldo é exatamente $D$.
:::

::: teorema Aceitar até o disponível é a regra mais generosa que nunca falha
Um gasto novo de valor $v$ mantém a conta sem ficar negativa em todos os desfechos se, e somente se, $v \le D$.
:::

::: demonstracao
O gasto entra como mais uma pendência negativa. O menor saldo possível passa a ser $D - v$. Se $v \le D$, ele é maior ou igual a zero, e nenhum desfecho deixa a conta negativa. Se $v > D$, ele é negativo, e a primeira demonstração mostra um desfecho em que isso acontece.
:::

É uma prova curta com duas consequências grandes.

**Quem aprova acima de $D$ está apostando.** Pode ser uma boa aposta: o banco conhece a pessoa e assume o risco. Mas é crédito, e deve ter nome, preço e autorização de crédito.

**A hipótese escondida é "entre zero e $p_i$".** Se a cobrança final pode passar da reserva, como em um hotel que acrescenta o frigobar, o teorema não protege. Ou se reserva pelo máximo, ou se proíbe cobrar acima do reservado. O TigerBeetle recusa a confirmação que excede a reserva [@tigerbeetle].

A ideia de aceitar só o que cabe em qualquer desfecho é a do método *escrow*, de Patrick O'Neil, criado para que transações longas não travassem um valor muito disputado [@oneil1986, resumo]. Em [aula:agregado] ela aparece dividindo lugares em cotas.

## Conferir e descontar em um gesto só
O teorema fala de um instante. O sistema real tem duas barracas cobrando ao mesmo tempo. Se cada uma lê $D = 100$ e desconta 80, as duas respeitaram a regra e a conta quebrou.

A solução da primeira passada põe a condição e a mudança no mesmo comando. Vale olhar por que isso é suficiente. O banco de dados põe em fila as duas escritas na mesma linha. A segunda encontra o valor já descontado e a condição falsa. Nenhuma linha muda, e o programa fica sabendo pela contagem. A regra não depende de quem escreveu o programa ter lembrado de travar.

Três condições sustentam isso:

- o disponível é **uma coluna** ou cabe em uma linha travada. Se ele é calculado na hora, somando uma tabela de reservas, o comando não protege: duas somas simultâneas não veem uma à outra. [aula:corrida] mostra esse caso;
- a reserva e o desconto entram na **mesma transação**. Descontar sem gravar a reserva cria um buraco que ninguém sabe explicar;
- a restrição `CHECK` fica como segunda trava, para o programa que alguém vai escrever daqui a dois anos.

E quando a conta é disputada demais? Uma barraca grande recebe centenas de créditos por minuto, e todos esperam na mesma linha. Antes de dividir a conta em pedaços, olhe o sinal da operação. **Créditos não precisam de condição.** Eles só melhoram $D$. Podem ser gravados no livro sem tocar no disponível e somados em lotes, com um pequeno atraso a favor da segurança. Só o débito precisa da linha travada. Essa assimetria, que vem do teorema, resolve muitos casos sem nenhuma peça nova.

## A mesma lista, dez vezes mais tarifa
Um banco processa de madrugada os débitos do dia. A conta não tem saldo para todos. Em que ordem eles entram? O saldo final é o mesmo. O número de débitos sem cobertura, não.

::: teorema A maior primeiro é a pior ordem; a menor primeiro é a melhor
Uma conta tem saldo $B \ge 0$ e recebe só débitos positivos. Chame de descoberto cada débito que deixa a conta negativa. Entre todas as ordens, "do maior para o menor" produz o maior número de descobertos, e "do menor para o maior", o menor.
:::

::: demonstracao
Como só há débitos, depois que a conta fica negativa ela não volta. Os débitos cobertos são, portanto, os primeiros $k$ da ordem, para o maior $k$ em que a soma deles não passa de $B$.

Ponha os débitos do maior para o menor e seja $k$ o número de cobertos. A soma dos $k$ maiores é no máximo $B$. Em qualquer outra ordem, a soma dos $k$ primeiros é no máximo a soma dos $k$ maiores, e também não passa de $B$. Então toda ordem cobre pelo menos $k$. Logo, a maior primeiro cobre o mínimo.

O outro lado é igual. Se alguma ordem cobre $m$ débitos, a soma dos $m$ menores é no máximo a soma daqueles $m$, e não passa de $B$. Então a menor primeiro cobre pelo menos $m$.
:::

```python rodar
from itertools import permutations


def descobertos(saldo, debitos):
    """Quantos débitos entram sem saldo que os cubra."""
    n = 0
    for d in debitos:
        saldo -= d
        n += saldo < 0
    return n


compras = [990] * 10 + [10_000]  # em centavos
print("na ordem do dia: ", descobertos(10_000, compras))
maior = sorted(compras, reverse=True)
print("maior primeiro:  ", descobertos(10_000, maior))

pequeno = [5, 12, 20, 33, 41, 60]


def todas():
    return [descobertos(90, p) for p in permutations(pequeno)]


casos = todas()
print(len(casos), "ordens: de", min(casos), "a", max(casos))
print("menor primeiro:", descobertos(90, pequeno))
print("maior primeiro:", descobertos(90, pequeno[::-1]))
```

```svg alt="Duas filas com os débitos 5, 12, 20, 33, 41 e 60 e uma linha no saldo de 90. Do menor para o maior, quatro ficam cobertos e dois descobertos. Do maior para o menor, um fica coberto e cinco descobertos" legenda="A largura de cada bloco é o valor do débito. As duas filas têm o mesmo comprimento. Só os blocos que terminam antes da linha amarela estão cobertos."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">menor primeiro</text><rect x="12" y="40" width="8" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="23" y="40" width="23" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34.7" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><rect x="49" y="40" width="41" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="69.9" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><rect x="93" y="40" width="70" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="128.20000000000002" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">33</text><rect x="166" y="40" width="87" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="209.6" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">41</text><rect x="256" y="40" width="129" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="320.7" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><text x="12" y="124" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">maior primeiro</text><rect x="12" y="138" width="129" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="76.5" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><rect x="144" y="138" width="87" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="187.6" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">41</text><rect x="234" y="138" width="70" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="269.0" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">33</text><rect x="307" y="138" width="41" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="327.3" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><rect x="351" y="138" width="23" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="362.5" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><rect x="377" y="138" width="8" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><path d="M210 32V190" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="210.00000000000003" y="208" font-size="15" text-anchor="middle" fill="#facc15">saldo 90</text><text x="388" y="26" font-size="15" text-anchor="end" fill="#a9b7c6">2 descobertos</text><text x="388" y="124" font-size="15" text-anchor="end" fill="#a9b7c6">5 descobertos</text><rect x="14" y="222" width="18" height="16" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="40" y="236" font-size="15" text-anchor="start" fill="#34d399">coberto</text><rect x="170" y="222" width="18" height="16" rx="3" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="196" y="236" font-size="15" text-anchor="start" fill="#fb8b8b">descoberto</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M12 60H376"/></circle></svg>
```

Os dois primeiros números não são inventados pela aula. São o exemplo de um tribunal americano: 100 dólares na conta, dez compras pequenas que somam 99 e uma de 100. Na ordem do dia, um descoberto. Do maior para o menor, dez [@gutierrez2012, p. 7]. A história completa está em "Quebre de propósito".

A lição para quem projeta é incômoda. A expressão `order by valor desc`, em uma rotina da madrugada, decidiu quanto as pessoas pagaram. Ela não parecia uma decisão de negócio. **Toda ordenação de lançamentos em que o caminho gera cobrança precisa de dono, motivo escrito e uma frase que a pessoa entenda.** A ordem em que os fatos aconteceram costuma ser a mais fácil de defender, e exige guardar a hora do fato, e não só a do processamento.

## De quantas em quantas linhas vale anotar o total
Somar o livro inteiro a cada consulta é lento. Guardar o saldo a cada lançamento custa uma escrita a mais. Existe um meio-termo: anotar o total a cada $k$ linhas e somar o resto. Qual é o melhor $k$?

Seja $C$ o custo de gravar uma anotação, $a$ o custo de ler uma linha e $r$ o número de consultas por lançamento. Com uma anotação a cada $k$ linhas, a consulta lê, em média, perto de $k/2$ linhas depois da última. O custo por lançamento é

$$ f(k) = \frac{C}{k} + \frac{r \, a \, k}{2} $$

::: demonstracao O ponto de menor custo
Para dois números positivos, a soma é pelo menos o dobro da raiz do produto, com igualdade quando são iguais. Aqui, $f(k) \ge 2\sqrt{C \, r \, a / 2}$, com igualdade quando $C/k = r a k/2$. Resolvendo, $k^* = \sqrt{2C/(r a)}$.
:::

Ponha números inventados: gravar custa 50 vezes ler uma linha, então $C = 50a$.

| Conta | Consultas por lançamento, $r$ | $k^*$ | O que fazer |
|---|---|---|---|
| Cartão de Lara | 100 | 1 | Guardar o saldo a cada lançamento |
| Barraca, consulta de hora em hora | 0,25 | 20 | Anotar a cada 20 linhas |
| Conta interna de arredondamento | 0,01 | 100 | Anotar a cada 100 linhas |

O caso da primeira linha é o de quase todo aplicativo: as pessoas olham muito mais do que gastam. A escolha da aula, guardar o saldo pronto, não é um palpite. É o canto da fórmula em que $r$ é grande.

O sistema europeu de pagamentos instantâneos usa a mesma ideia para outra coisa. Ele tira fotos do estado de tempos em tempos e, depois de uma queda, carrega a última e reaplica só o que veio depois dela [@arcese2021, p. 16]. Lá, $r$ é o número de quedas, e o que se poupa é tempo de volta.

Uma regra acompanha qualquer anotação: ela guarda **a posição**, e pode ser jogada fora. Se apagar todas as anotações muda algum saldo, elas deixaram de ser cópia e viraram fonte, sem que ninguém decidisse.

## Duas datas em cada linha, e três respostas para a mesma pergunta
Volte à pergunta da contadora: quanto havia em 5 de março? O livro abaixo é de Bento. No dia 9, chegou uma cobrança atrasada, com data de 4 de março, de 200. Era engano: o valor certo era 20. No dia 12 o erro foi desfeito e lançado de novo.

Cada linha guarda duas datas. `vale` é o dia a que o fato pertence. `soube` é o dia em que o livro o aprendeu.

```svg alt="Plano com duas datas. Na horizontal, o dia em que o fato vale; na vertical, o dia em que o livro soube. A pergunta sobre 5 de março dá 420 se feita em 5 de março, 220 em 10 de março e 400 em 15 de março" legenda="Cada ponto é um lançamento. Para responder, some os pontos à esquerda de 5/3 e abaixo da linha escolhida. Subir a linha muda a resposta sobre o mesmo dia."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M70 20V200H388" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="114" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">2/3</text><text x="260" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">5/3</text><text x="64" y="159.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="64" y="101.5" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><text x="64" y="44.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M70 154H246" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="262" y="159.0" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">saldo 420</text><path d="M70 96H246" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="262" y="101.5" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">saldo 220</text><path d="M70 39H246" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="262" y="44.0" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">saldo 400</text><circle cx="114" cy="188" r="6" fill="#facc15"/><circle cx="246" cy="154" r="6" fill="#facc15"/><circle cx="202" cy="108" r="6" fill="#facc15"/><circle cx="202" cy="74" r="6" fill="#facc15"/><text x="190" y="124.0" font-size="15" text-anchor="end" fill="#facc15">-200</text><text x="190" y="78.5" font-size="15" text-anchor="end" fill="#facc15">+200, -20</text><text x="230" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">dia em que o fato vale</text><text x="8" y="14" font-size="15" text-anchor="start" fill="#e6edf3">dia em que o livro soube</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M70 200V39"/></circle></svg>
```

```sql rodar
create table livro (n int, vale date,
                    soube date, valor int);
insert into livro values
  (1, '2026-03-02', '2026-03-02', 500),
  (2, '2026-03-05', '2026-03-05', -80),
  (3, '2026-03-04', '2026-03-09', -200),
  (4, '2026-03-04', '2026-03-12', 200),
  (5, '2026-03-04', '2026-03-12', -20);
select soube_ate, sum(valor) as saldo_de_5_de_marco
from livro, (values (date '2026-03-05'), (date '2026-03-10'),
                    (date '2026-03-15')) t(soube_ate)
where vale <= '2026-03-05' and soube <= soube_ate
group by soube_ate order by soube_ate;
```

Três respostas, e nenhuma é mentira. Em 5 de março, o livro dizia 420. Em 10 de março, dizia que no dia 5 havia 220. Em 15 de março, dizia 400.

Quem usa cada uma? A tela de hoje mostra a última. O suporte precisa da primeira para entender a reclamação do dia 5. E quem cobrou juro no dia 10 com base em 220 precisa das três: do valor usado, do valor certo e da diferença a devolver. Sem a coluna `soube`, o juro indevido não pode nem ser achado.

O nome técnico é registro bitemporal. Solange Alves de Souza propôs, em tese de doutorado na USP, um modelo em que cada objeto leva quatro marcas de tempo: começo e fim do que se registrou, começo e fim do que valeu no mundo [@souza1998, resumo]. No livro de lançamentos, a versão enxuta com duas datas costuma ser suficiente, porque nada é apagado. [aula:sourcing] aprofunda as duas linhas do tempo.

A regra que faz isso funcionar é antiga: **não se corrige um lançamento; lança-se a correção.** As linhas 4 e 5 fazem isso. A borracha apaga a pergunta junto com o erro.

## Três idades moram em um saldo
A linha 12 do código mediu o atraso em lançamentos. É a melhor medida para um programa. Para uma pessoa, "3 lançamentos atrás" não diz nada. Existem três idades, e cada uma engana de um jeito.

| Idade | Como se mede | Quando engana |
|---|---|---|
| Em posição | último do livro menos versão da cópia | Conta parada há um mês: atraso zero, e a cópia pode estar desligada |
| Em tempo do fato | agora menos a hora do último lançamento | Conta parada: parece velha, e está em dia |
| Em tempo de conferência | agora menos a última vez que a cópia **confirmou** que não havia nada novo | É a que interessa, e quase ninguém guarda |

A terceira idade exige que a cópia registre também o "olhei, e não havia nada". Sem isso, uma cópia quebrada e uma conta tranquila são idênticas. [aula:replica] trata do mesmo silêncio.

O que mostrar, então? Doug Terry imaginou um jogo de beisebol e perguntou o que cada leitor do placar precisa. Quem anota os pontos precisa do último valor. A pessoa do rádio, que lê o placar de meia em meia hora, aceita um valor velho, desde que ele **tenha existido** e nunca ande para trás [@terry2013, p. 9]. Ele cita os bancos para questionar um hábito: supõe-se que dado bancário precise sempre da consistência mais forte, e o que decide é também **quem lê** [@terry2013, p. 12]. A tela de saldo é a pessoa do rádio. A autorização é quem anota os pontos.

Para o cartão da feira, a tradução é esta:

- **idade de conferência menor que 10 segundos:** mostre o disponível, sem alarde, com "agora há pouco";
- **entre 10 segundos e 2 minutos:** mostre a hora por extenso, "às 14h02";
- **acima de 2 minutos:** mostre o valor em tom apagado, com a hora e o aviso de que a compra será conferida na hora de pagar;
- **sem nenhuma confirmação desde a instalação:** não mostre número. "Não conseguimos consultar" é melhor que um valor de ontem com cara de hoje.

Os limites são inventados. A forma, não: a tela muda de **frase**, e não só de cor.

## O contrato do número, em oito linhas
Tudo isso cabe na resposta que o serviço de saldo devolve. O trecho é um exemplo para leitura.

```yaml
conta: "lara-01"
versao: 3                 # até que lançamento somamos
saldo: 42000              # em centavos, sempre inteiro
retido: 6000              # reservas e retenções abertas
disponivel: 36000         # saldo menos retido; nunca inclui limite
limite_de_credito: 0      # separado, com nome próprio
conferido_em: "2026-12-29T17:02:11Z"
serve_para: "mostrar"     # nunca para autorizar
```

Quatro escolhas merecem defesa. O valor em centavos evita as frações que o computador não guarda exatamente. O limite de crédito fica fora do disponível, como no padrão brasileiro de compartilhamento. A hora vai no padrão universal, e a tela converte. E a última linha é um aviso para a próxima pessoa que programar: este número não autoriza nada. Um campo que diz o que **não** se pode fazer com ele evita a reunião em que alguém "aproveita" o serviço de saldo para aprovar compras.

## Um número que muda sozinho também precisa ser ouvido
Quando o saldo se atualiza ao vivo, quem enxerga vê o número mudar. Quem usa leitor de tela pode não saber de nada, ou ser interrompido a cada segundo. As diretrizes de acessibilidade da web tratam dos dois lados. Mensagens de situação devem poder ser anunciadas por tecnologia assistiva sem tirar o foco da pessoa. E informação que se atualiza sozinha, ao lado de outro conteúdo, deve poder ser pausada, escondida ou ter a frequência controlada, salvo quando for essencial [@wcag22, critérios 4.1.3 e 2.2.2].

Na prática do Passe: anuncie uma vez, com a frase inteira, "disponível: 360 reais; compra de 60 pendente". Não anuncie cada passo da animação. Nunca use só a cor para separar pendente de concluído. E escreva o sinal: "menos 60" soa diferente de "60" para quem ouve.

Existe ainda quem não quer que o número apareça. O botão de esconder o saldo é usado no ônibus, no balcão e em casa. Ele protege de olhares, e às vezes de cobrança e de violência. Guarde a escolha entre um uso e outro, não mostre o valor na notificação e não o deixe na miniatura do aplicativo aberto.

## Quando o atraso pesa de verdade
A resposta "a tela fica alguns segundos para trás" costuma encerrar a conversa. Dá para fazer melhor: em quantas consultas esse atraso muda alguma coisa?

Suponha que os lançamentos de uma pessoa cheguem ao acaso, com média de $\lambda$ por hora, e que a cópia esteja $a$ horas atrás. A chance de ter havido ao menos um lançamento nesse intervalo é $1 - e^{-\lambda a}$. Com 4 lançamentos por hora em um sábado de feira e 9 segundos de atraso, dá 1%. Com uma hora de atraso, 98%.

O modelo é otimista em um ponto, e vale saber qual. As pessoas não gastam ao acaso. **Elas olham o saldo logo depois de comprar.** A consulta e o lançamento vêm juntos, e o atraso cai justamente na hora em que mais aparece. Para medir, não use a média do dia: conte, entre as consultas feitas até um minuto depois de uma compra, quantas mostraram uma versão anterior a ela. Esse é o número que explica as ligações do suporte.

A conta também mostra onde investir. Baixar o atraso de 9 para 3 segundos melhora pouco para quem consulta por curiosidade. Mostrar a compra que a pessoa acabou de fazer, já no próprio aparelho e com a palavra "pendente", resolve quase todos os casos que doem.

## Dinheiro com destino certo pede mais de um número
A prefeitura da história carrega 200 reais no Passe de Lara que só valem para alimento. Somados aos 300 dela, dão 500. A tela que mostra 500 mente na barraca de roupas.

O saldo aqui não é um número. É uma lista: livre 300, alimento 200. Ellerman generaliza a partida dobrada exatamente assim, trocando cada número por uma lista ordenada deles, e tudo o que valia continua valendo, parcela por parcela [@ellerman2014, p. 1, 3]. O lançamento passa a dizer **de qual parcela** saiu.

Surge uma pergunta que o número único escondia: em uma compra de alimento, de qual parcela tirar primeiro? Do dinheiro com destino, quase sempre, porque ele é o menos flexível. Gastar o livre primeiro deixaria Lara com 200 que não pagam o ônibus. A ordem de uso é outra decisão que parece detalhe de programa e decide a vida de alguém. Escreva-a.

O disponível também muda de pergunta: "disponível **para quê**?" Para alimento, 500. Para o resto, 300. A tela de abertura mostra os dois, com nome. O teorema vale para cada pergunta, com as pendências daquela parcela.

## O saldo de sexta-feira já pode ser calculado
Lara tem 360 disponíveis na segunda. Na quarta, sai a mensalidade de 200. Na quinta, entra o pagamento de 150. Na sexta, sai o aluguel da tenda, 280. Dá para saber hoje se vai faltar?

Some na ordem das datas: $360 \to 160 \to 310 \to 30$. Não falta. Agora tire a entrada, que depende de outra pessoa: $360 \to 160 \to -120$. Falta na sexta, e a causa é a quinta.

As duas linhas juntas dizem algo que nenhuma diz sozinha: **o aluguel depende de um pagamento que ainda não é seu.** É o teorema do disponível, agora com calendário. A previsão pessimista só conta saídas; a otimista conta tudo. A distância entre elas é o tamanho da dependência.

Uma tela que mostra isso na segunda-feira dá quatro dias para agir. O aviso de saldo insuficiente, na sexta, dá nenhum. Mantenha as duas previsões fora do número grande: previsão não é saldo, e vestir uma com a roupa do outro repete o erro do limite.

## O menor saldo do mês também pode ser emendado
A soma tem a propriedade de continuar de onde parou. Outras perguntas sobre o caminho não têm, se você guardar pouco. "Qual foi o menor saldo de março?" não se responde com os saldos de cada semana. Com dois números por trecho, resolve.

::: teorema Dois números que se emendam
Para um trecho de lançamentos, guarde $s$, a soma, e $m$, o menor valor que a soma parcial atinge, contando o zero do começo. Para dois trechos seguidos, a soma do conjunto é $s_1 + s_2$, e o menor valor é $\min(m_1,\; s_1 + m_2)$.
:::

::: demonstracao
A soma é imediata. As somas parciais do conjunto são de dois tipos. As que terminam no primeiro trecho têm mínimo $m_1$. As que terminam no segundo valem $s_1$ mais uma soma parcial do segundo, e têm mínimo $s_1 + m_2$. O mínimo geral é o menor dos dois.
:::

Com esse par por dia, o menor saldo do mês sai de 31 leituras, e não de milhares. A mesma receita serve para o dia em que a conta ficou negativa, ou para saber se um pagamento agendado cabe em qualquer ponto da semana. O que não se emenda dessa forma é o que depende de **lançamentos atrasados**: um valor com data de 4 de março muda o caminho de março inteiro. Por isso os resumos por dia guardam também a data em que foram calculados, e um atraso manda refazer daquele dia em diante.

## Juro por dia, e a correção que não refaz o mês
Uma conta rende, ou cobra, uma taxa $t$ por dia sobre o saldo do fim do dia. No mês de $n$ dias, o total é $t \sum_{d=1}^{n} S_d$. Chega um lançamento atrasado, com data do dia 4. É preciso refazer os 28 dias?

::: teorema Cada lançamento rende sozinho
Se a taxa é a mesma para qualquer saldo, um lançamento de valor $v$ com data $d$ contribui com $t \cdot v \cdot (n - d + 1)$ para o total do mês.
:::

::: demonstracao
O lançamento entra em $S_d$ e em todos os saldos seguintes, até $S_n$. São $n - d + 1$ dias, com $v$ em cada um. Como o total é uma soma de saldos, e cada saldo é uma soma de lançamentos, as contribuições se separam.
:::

Então a correção de um atraso é uma multiplicação. A cobrança errada de 200 de Bento, com data de 4 de março, mexeu em 28 dias. Trocada por 20, a diferença é de 180 vezes 28 vezes a taxa.

A condição do teorema é a parte que se esquece. Se a taxa muda quando o saldo é negativo, ou acima de um valor, os lançamentos deixam de ser independentes, e aí é preciso refazer o caminho. Quase todo produto real tem essa quebra. O teorema serve para saber **quando** o atalho vale, e para desconfiar do sistema que o usa sempre.

## Dividir 100 por três sem perder um centavo
Três pessoas racham uma compra de 100 reais. A conta dá 33,33 para cada uma, e falta um centavo. Em um livro de soma zero, um centavo não pode faltar: a transação é recusada.

A regra é decidir quem fica com a sobra antes de lançar. Em centavos, $10\,000 = 3 \times 3\,333 + 1$. Duas pagam 33,33 e uma paga 33,34. A soma fecha por construção, e a escolha de quem paga o centavo é escrita, estável e a mesma em toda repetição. Arredondar cada parte sozinha, e torcer para a soma bater, é a origem de muita "diferença de um centavo" que ninguém mais procura. Procure. Um centavo que sobra todo dia é um defeito pequeno; o mesmo programa, com outra tabela, erra reais.

## Seis frases que uma máquina pode testar
Os teoremas e as regras desta parte viram testes. Em vez de exemplos escolhidos à mão, sorteie sequências de lançamentos, reservas e repetições, e verifique frases que devem valer sempre:

1. a soma das linhas de cada transação é zero;
2. `disponivel` nunca é maior que `saldo`;
3. depois de resolver todas as reservas, `disponivel` é igual a `saldo`;
4. apagar as anotações e recalcular dá os mesmos números;
5. aplicar duas vezes o mesmo lançamento dá o mesmo que aplicar uma;
6. a versão que uma tela mostra nunca diminui.

A terceira frase acha a reserva esquecida. A quarta acha a cópia que virou fonte. A sexta merece uma história própria, na parte seguinte.

# quebre
## Autorizado com dinheiro, cobrado sem
O defeito da primeira passada foi decidir pela cópia. Existe um parente dele em que a decisão foi certa e a pessoa pagou mesmo assim.

O texto americano sobre tarifas inesperadas descreve o caso, conhecido lá pela sigla APSN: autoriza positivo, liquida negativo. A pessoa olha o disponível, vê que cobre a compra e passa o cartão. O banco autoriza. Dias depois a compra é cobrada. Nesse meio-tempo outras transações entraram, em uma ordem que a pessoa não conhece, e a conta não cobre mais. O banco cobra tarifa de descoberto por uma compra que ele mesmo aprovou com saldo [@cfpb2022, p. 66936-66938].

O argumento do órgão era que a pessoa não podia evitar o dano. Ela fez tudo certo: consultou, comparou e gastou menos do que viu. O que a derrubou foi a distância entre autorizar e liquidar, que ela não controla.

Uma ressalva importante. Esse texto era uma orientação, e **foi retirado** em 12 de maio de 2025, junto com dezenas de outras do mesmo órgão [@cfpb2025]. A retirada diz respeito à força do documento naquele país. O defeito de projeto que ele descreve continua existindo onde houver reserva, liquidação e tarifa.

Pelo teorema do disponível, o caso não deveria acontecer: a reserva da compra já estava descontada. Ele acontece por três frestas:

- a reserva **venceu** antes da cobrança, e o dinheiro voltou a parecer livre;
- a cobrança final foi **maior** que a reserva;
- a tarifa é calculada por **outro** número, o contábil, ou em outra ordem.

A primeira é a mais comum em cartões, e tem conserto barato: quando uma reserva vence, avise, e guarde a informação de que uma cobrança ainda pode chegar. A terceira é de governança. O número que decide a tarifa precisa ser o número que a pessoa viu.

## Um banco que escolheu a ordem mais cara
Em abril de 2001, o banco Wells Fargo mudou a rotina na Califórnia. Antes, processava os débitos do dia do menor para o maior. Passou a processar as compras no cartão do maior para o menor. Entre 2005 e 2007, cobrou mais de 1,4 bilhão de dólares em tarifas de descoberto [@gutierrez2012, p. 5, 7].

Duas clientes foram à Justiça. Uma pagou 143 dólares em tarifas por ter passado 49 do saldo. A outra pagou 506 por ter passado 120 [@gutierrez2012, p. 8]. O juiz de primeira instância concluiu que o motivo dominante, e na verdade único, da mudança foi aumentar o número de descobertos. Mandou parar a prática e devolver 203 milhões [@gutierrez2012, p. 5-6].

O tribunal de apelação, em 2012, não absolveu nem confirmou tudo. Decidiu que a lei federal impede o estado de regular a **ordem** dos lançamentos de um banco nacional. Mas não impede que ele responda por **enganar** clientes sobre ela, e devolveu o processo para nova análise [@gutierrez2012, p. 6]. O litígio continuou depois. Aqui usamos a decisão de 2012, que é a que lemos.

O detalhe que interessa a quem programa está nos fatos. Segundo a primeira instância, o banco reforçava a expectativa de que as compras entravam na ordem em que eram feitas, enquanto fazia o contrário [@gutierrez2012, p. 6]. A tela contava uma história, e a rotina da madrugada executava outra.

**O teste que pega isso.** Refaça a tela de um dia só com o que a pessoa viu, e calcule as tarifas. Compare com as cobradas. Se a diferença não é zero, ou a tela mente ou a rotina precisa mudar.

## O limite com roupa de saldo
"Disponível: R\$ 1.300." Lara tem 300 reais e um limite de cheque especial de 1.000. A tela somou os dois. A partir do real 301, cada compra é um empréstimo caro, e nada na tela mudou de cara.

O Brasil discutiu exatamente isso. Em 2018, a federação dos bancos anunciou regras de autorregulação para o cheque especial. O Idec, instituto de defesa do consumidor, criticou o conjunto como insuficiente, e apontou como a medida mais efetiva a de mostrar no extrato o saldo separado do limite [@idec2018]. O padrão de compartilhamento de contas foi pelo mesmo caminho: disponível sem cheque especial [@ofcontas].

Por que isso pesa? Eduardo Arakaki estudou em sua dissertação, na Fundação Getulio Vargas, o que leva alguém ao uso **recorrente** do cheque especial. Fatores individuais, como renda e escolaridade, e macroeconômicos, como a inflação dos alimentos e o desemprego, mexem no risco, sobretudo entre pessoas de menor renda e escolaridade [@arakaki2025, resumo]. Não é um estudo sobre telas, e não prova que a tela cause nada. Ele diz quem está mais perto da borda. Para essas pessoas, um número que mistura o próprio com o emprestado custa mais.

A regra de projeto é seca: **limite nunca entra no disponível, e nunca aparece com a mesma cor, o mesmo tamanho ou a mesma palavra.** E o momento de cruzar a linha merece uma pergunta, "esta compra usa 40 reais de empréstimo, a tal custo; continuar?", e não um aviso depois.

## Dois totais iguais, duas contas erradas
A conferência da noite somou as cópias de todas as contas e comparou com a soma do livro. Deu igual: 4.815.220 dos dois lados. A equipe foi dormir. De manhã, Zica tinha 90 a mais e Bento, 90 a menos.

Um lançamento foi aplicado à conta errada. O total não muda, porque o que saiu de uma entrou na outra. **A soma confere o dinheiro do sistema, e não o dinheiro de cada pessoa.** Quanto mais bem fechado o livro, mais esse erro se esconde: partidas dobradas garantem soma zero, e um lançamento na conta trocada também soma zero.

A conferência que pega é a da primeira passada: por conta, na mesma versão. Quando as contas são milhões, vem a tentação da amostra. Faça a conta antes. São 200 mil contas e 5 estão erradas. Sorteando mil, a chance de encontrar ao menos uma é

$$ 1 - \Big(1 - \frac{5}{200\,000}\Big)^{1000} \approx 2{,}5\% $$

A amostra é ótima para estimar uma **taxa** e quase inútil para achar um caso raro. Para achar, percorra todas, aos poucos: em dez noites, um décimo por noite, começando pelas que mudaram.

E, ao encontrar uma diferença, resista ao impulso de copiar o valor certo por cima. Primeiro guarde os dois números, a versão e a hora. A cópia errada é a única testemunha do defeito. Depois refaça a cópia a partir do livro, e procure as outras contas que passaram pelo mesmo caminho naquele minuto.

## O saldo que andou para trás
Bento abre o aplicativo e vê 640. Troca de aba, volta, e vê 700. Nada foi devolvido. O aplicativo consultou duas cópias, e a segunda estava mais atrasada que a primeira. Ele liga para o atendimento achando que ganhou 60 reais, ou que perdeu 60, conforme a ordem.

Sem versão, o aparelho não tem como saber qual resposta é a mais nova. Com versão, a regra cabe em uma linha: **ignore toda resposta com versão menor que a que já está na tela.** O pior que acontece é o número parar por alguns segundos, com a hora ao lado.

A regra tem um limite. Se a pessoa troca de aparelho, o segundo não sabe o que o primeiro mostrou. A saída é o serviço receber, junto do pedido, a última versão que a pessoa viu, guardada na sessão dela. [aula:lerescrita] desenvolve essa ideia.

## A atendente e a cliente olham números diferentes
Lara liga: "meu saldo está errado". A atendente abre o sistema dela e lê 420. Lara vê 360. As duas passam oito minutos discutindo, cada uma com razão.

A tela do atendimento foi feita por outra equipe, há mais tempo, e mostra o saldo. A do aplicativo mostra o disponível. Ninguém decidiu que seriam diferentes. Também ninguém percebeu, porque cada equipe testa a sua.

O conserto é barato e raramente está em um plano: o atendimento precisa de um botão que mostre **exatamente o que a cliente vê**, com a versão e a hora, ao lado dos números internos. Com ele, a conversa começa por "vejo aqui os seus 360; faltam 60 da barraca de mel, reservados às 10h02". Sem ele, a pessoa mais bem treinada do mundo vai defender o número errado com segurança.

A mesma pergunta vale para o caixa eletrônico, o arquivo em PDF e o assistente por voz. Faça a lista de todos os lugares onde o saldo aparece. Escreva, ao lado de cada um, qual dos números ele mostra e com que idade. É comum achar três definições em uma empresa só.

## Dois saldos certos e uma promessa feita no almoço
Duas mensagens saíram no mesmo minuto, de duas salas vizinhas. A cena é composta e fictícia, com números inventados.

**Virgílio, comercial, para 15 barracas:** "Confirmado! Na sexta cai o adiantamento de R\$ 6 mil para cada uma."

**Adalgisa, financeiro, para Virgílio:** "Vi a mensagem. São 90 mil. Temos 71."

Virgílio abre a tela dele: **R\$ 118 mil**. Responde com uma foto da tela e a frase "o sistema diz outra coisa". Adalgisa lê aquilo como desafio. Ele achava que estava ajudando.

A associação que organiza a feira tem uma conta só. A tela do comercial mostra o saldo. A do financeiro mostra o disponível para adiantamentos. As duas dizem "Saldo", no mesmo tipo de letra.

| Parcela | R\$ mil | Quem enxerga |
|---|---|---|
| Saldo da conta | 118 | os dois |
| Reservado para compras ainda não cobradas | -32 | só o financeiro |
| Verba da prefeitura, que só paga limpeza | -15 | só o financeiro |
| **Disponível para adiantar** | **71** | só o financeiro |

A tabela leva dez minutos para ser montada e encerra a discussão sobre **quem está certo**. Sobra a difícil: 15 feirantes já contam com 6 mil na sexta, e dois deles assinaram compra de mercadoria à vista por causa disso.

### O que cada um protege
Virgílio passou o ano convencendo barracas a não irem para a feira do outro bairro. A palavra dele é o que tem para oferecer. Adalgisa responde se uma compra já autorizada não puder ser paga, e responde à prefeitura se o dinheiro da limpeza virar adiantamento. Nenhum dos dois escondeu nada. O número de 118 estava na tela dele havia dois anos, e o de 71 estava na dela, e ninguém tinha reunido os dois.

Na sala ao lado, alguém sugere: "paga os 90; as reservas raramente vêm inteiras". É o teorema desta aula, virado do avesso. Faltariam 19 mil, tirados de promessas já feitas a outras pessoas. Pode dar certo. Se der, a associação aprende que pode.

### Por que 118 pareceu a resposta certa
Maurice Schweitzer e Christopher Hsee fizeram quatro experimentos sobre como as pessoas comunicam informação incerta que só elas têm, quando há interesse em jogo. Quanto mais vaga a informação, mais o valor relatado se esticava para o lado conveniente, mesmo com o ganho e o custo de exagerar mantidos iguais. E havia freio: as pessoas iam até onde conseguiam **se justificar** [@schweitzer2002]. Lemos o resumo.

A ponte para a cena é da aula. Os experimentos não tinham saldo nem feira. Mas dois números com o mesmo nome são uma folga pronta: cada área fica com o que lhe serve, com a consciência tranquila. O achado também traz a boa notícia. Se o exagero depende da folga, dar um nome a cada número faz mais do que pedir honestidade a quem já se acha honesto.

### Sexta-feira, com um preço para cada um
Adalgisa podia recusar tudo e mandar Virgílio se explicar. Ganharia a discussão, e as barracas perderiam a sexta. Os dois montam outra saída: **4 mil por barraca na sexta**, 60 ao todo, e o resto na outra quarta, **se** as reservas se resolverem e o saldo permitir. Ficam 11 mil de folga. A primeira versão dizia "o resto na quarta". Adalgisa riscou: seria a mesma promessa de novo, com outra data.

Os preços são reais. Virgílio volta atrás por escrito, com 15 pessoas lendo. Adalgisa aceita ficar com a folga mais curta do ano. E as duas barracas que já compraram precisam de um telefonema antes da mensagem geral. Uma delas perde o sinal que pagou.

::: exercicio A mensagem que desfaz a outra
Escreva a mensagem de Virgílio às 15 barracas, em até seis frases. Ela sai hoje, quarta-feira.
:::
::: solucao
Uma versão: "Na segunda eu confirmei R\$ 6 mil para cada barraca na sexta, e errei: olhei o saldo da conta sem descontar o que já estava comprometido. Na sexta caem R\$ 4 mil para cada uma. Os outros 2 mil dependem de compras que ainda vão ser cobradas, e eu aviso até a outra terça se eles saem na quarta. Não contem com eles até lá. Se você já assumiu algum compromisso por causa da minha mensagem, me ligue hoje, que eu quero ver caso a caso. O erro foi meu, e não do financeiro."

**Correção, de 0 a 5.** Diz o valor certo e o dia nas duas primeiras frases (1). Separa o garantido do possível, com data para saber (2). Assume o erro sem culpar a tela nem Adalgisa (1). Procura quem já agiu com base na promessa (1). Tire um ponto de "por motivos operacionais".
:::

**Um degrau acima.** Quem é principal não unifica as telas em um número só. Dá nome às duas, "na conta" e "livre para adiantar", e põe em cada uma a pergunta que ela responde. Uma diretora volta à reunião de segunda. Foi ela quem perguntou "quanto temos em caixa?", ouviu 118 e disse "ótimo, então avisa o pessoal". Ninguém a enganou. **Ela fez uma pergunta com duas respostas e premiou a mais rápida.** Na semana seguinte, passa a perguntar: "quanto podemos prometer hoje, e o que já está prometido?".

## A reserva que ninguém enterrou
Peça a lista das reservas abertas há mais de trinta dias. Em um sistema novo, ela vem vazia. Em um sistema de três anos, traz surpresas: uma barraca que fechou, um teste feito em produção, uma cobrança que falhou no meio.

Cada linha dessas é dinheiro de alguém, parado. O valor de cada uma é pequeno, e por isso nenhuma reclamação chega longe. Somadas, viram um número que a contabilidade pergunta e ninguém explica.

O conserto tem três partes. Toda reserva nasce com prazo, escolhido pelo tipo de compra. Uma rotina diária vence as que passaram, com um registro para cada uma. E alguém recebe a contagem semanal por barraca, porque dez reservas vencidas do mesmo lugar são um terminal com defeito, e não dez coincidências.

## Mostrar mais não é cuidar melhor
A defesa mais comum do saldo ao vivo é moral: informação ajuda a pessoa a se organizar. O que se sabe é mais interessante.

Stango e Zinman aproveitaram um acidente. Pessoas de um painel de pesquisa, com as contas acompanhadas, respondiam a questionários. Alguns traziam perguntas sobre tarifa de descoberto. Responder a um deles reduziu a chance de pagar essa tarifa no mês em 3,7 pontos, de uma base de 30%. O efeito acumulava com novos questionários e durava até dois anos. Era forte entre pessoas com menos escolaridade e menor conhecimento financeiro, e não apareceu com clareza nas demais [@stango2011, p. 4]. As perguntas quase não traziam informação nova. Elas **lembravam**.

E as pessoas não passaram a guardar mais. Fizeram menos compras no débito e cancelaram cobranças automáticas, as que são mais difíceis de prever [@stango2011, p. 5]. Usamos a versão preliminar, de 2011, depositada pelos autores em um banco regional americano.

Daniel Ben-David, Ido Mintz e Orly Sade foram além, com um experimento sorteado em um aplicativo de finanças pessoais nos Estados Unidos e no Canadá. Avisar quando era preciso reduziu o uso do descoberto. Mensagens mais simples funcionaram melhor. E quem respondeu mais foram pessoas de renda média e alta e com crédito razoável ou bom. Para quem está em situação difícil, dizem eles, pode ser mais duro agir depois do aviso [@bendavid2026, resumo].

Junte os dois, com cautela, porque medem coisas diferentes em lugares diferentes. Um lembrete na hora certa pode ajudar mais do que um número sempre visível. E um aviso não cria dinheiro. Dizer "seu saldo está baixo" a quem já sabe disso, três vezes por dia, é repassar ansiedade.

Uma equipe que quer ajudar mede o que aconteceu depois do aviso, por faixa de renda, e aceita desligar o que não ajuda. E oferece algo que se possa fazer: adiar uma cobrança, mudar uma data, cancelar uma assinatura em dois toques.

## Quem a tela não imaginou
**Quem não é a única pessoa a usar a conta.** Em uma dissertação da USP sobre inclusão financeira, uma entrevistada que trabalha com assistência social descreve avós que não vão ao banco nem usam o aplicativo. Um filho ou neto cuida da conta e do cartão, e às vezes pega emprestado [@miura2025, p. 113]. O projeto supõe uma pessoa e um aparelho. Para essa avó, o saldo em tempo real é visto por outra pessoa. Um extrato em papel, um aviso por voz ou um segundo contato de confiança, escolhido por ela, servem mais do que um gráfico.

**Quem está sem rede.** A barraca fica no fim da rua, e o sinal cai. A tela guarda o último número. Se não diz a hora, a pessoa decide com um valor de ontem.

**Quem tem medo de ser vista com o saldo.** O número grande na abertura do aplicativo é uma escolha de quem nunca precisou escondê-lo.

**Quem recebe em dinheiro e converte aos poucos.** Várias cargas pequenas por dia fazem do extrato uma lista longa. Agrupar ajuda a ler, e esconde o lançamento que ela procura. Ofereça os dois, e deixe a escolha guardada.

## Quando a tela em tempo real é a resposta errada
**Se quase ninguém olha.** Uma conta de condomínio com dez consultas por mês fica bem com um saldo do dia anterior, escrito "posição de ontem".

**Se o livro responde a tempo.** A cópia só acrescenta trabalho. É a primeira pergunta, e a mais pulada.

**Se a equipe não consegue operar a conferência.** Uma cópia sem conferência é pior que nenhuma: tem a velocidade de um sistema sério e a confiabilidade de um boato.

**Se o número vai decidir algo que não volta.** Cortar um benefício, encerrar uma conta, negar um saque no caixa. Aí, consulte o livro, e registre a versão usada.

Um caso público mostra até onde isso vai. No sistema dos correios britânicos, a diferença entre o caixa e o número da tela virou dívida de quem trabalhava no balcão. [aula:conflitonumero] conta essa história. A lição que trazemos para cá tem uma linha: **quem é cobrado por um número precisa poder abrir as linhas que o formam.**

# agora
## Uma hora com a tela de saldo aberta
Reúna quem programa, quem atende e quem desenha a tela. Abra uma conta de teste e responda, em ordem. Anote o que ninguém souber.

1. **Que pergunta este número responde?** Peça a cada pessoa que escreva a resposta sozinha. Se as frases diferem, a tela também confunde.
2. **Até que lançamento ele vai?** Se o serviço não devolve versão, pare aqui: é a primeira tarefa.
3. **O que está fora dele?** Reservas, retenções, limite, investimento automático. Cada um tem linha própria na tela?
4. **Quem usa este número para decidir?** Procure no código quem chama o serviço de saldo. Toda chamada que aprova, nega ou cobra é um defeito esperando o dia.
5. **O que acontece com uma reserva que ninguém resolve?** Mostrem a mais antiga em aberto.
6. **Quando foi a última conferência por conta, e quantas ficaram diferentes?**
7. **Desligue a rede do aparelho.** A tela diz a hora do número?

A quarta pergunta costuma render mais do que as outras juntas.

## As frases da tela, prontas para adaptar
| Situação | Evite | Prefira |
|---|---|---|
| Compra reservada | "Transação em processamento" | "R\$ 60 reservados para a barraca de mel. Se não for cobrado até sexta, volta para você" |
| Reserva vencida | (nada) | "Os R\$ 60 da barraca de mel voltaram. A barraca ainda pode cobrar; nesse caso avisamos" |
| Correção | "Ajuste" | "Corrigimos a venda de 9h10: era R\$ 80, e não R\$ 90" |
| Dado antigo | "Saldo" | "Disponível às 14h02. Vamos conferir de novo quando você pagar" |
| Retenção | "Saldo bloqueado" | "R\$ 100 retidos até 12/3, por causa da análise do pagamento de Rui. Veja o que você pode enviar" |
| Uso de limite | "Disponível: R\$ 1.300" | "Seu dinheiro: R\$ 300. Limite, que é empréstimo: R\$ 1.000" |

Todas dizem quanto, por quê e até quando. Teste com pessoas que não trabalham na empresa, e peça que expliquem com as próprias palavras o que podem gastar.

## O registro da decisão, preenchido
**Título.** Dois números com trabalhos diferentes: um decide, outro mostra.

**Contexto.** 80 mil contas, cem consultas de saldo para cada compra, pico na feira de sábado. Em junho, uma promoção autorizou compras pela cópia e deixou 212 contas negativas (caso inventado).

**Decisão.** (1) `disponivel` vive na linha da conta, junto do livro, e muda na mesma transação do lançamento ou da reserva. (2) O aplicativo lê uma cópia que carrega versão e hora de conferência. (3) O serviço da cópia não aceita chamada de quem autoriza; o acesso é negado, e não só desaconselhado. (4) Limite de crédito tem campo próprio e nunca é somado. (5) Débitos do dia entram na ordem em que as compras foram feitas.

**Alternativas recusadas.** Ler tudo do livro: o sábado não aguenta. Autorizar pela cópia abaixo de um valor: concentra o erro em quem tem pouco. Processar do maior para o menor, "porque o aluguel é mais importante": é a ordem que mais gera descobertos, e a justificativa não sobrevive à lista de tarifas.

**Consequências.** A tela pode ficar alguns segundos para trás, e diz isso. A equipe mantém uma conferência toda noite.

**Revisar quando.** Houver menos de cinco consultas por compra; a conferência achar mais de dez contas diferentes em um mês; ou o livro responder consultas em menos de 20 milissegundos no pico.

O item 3 é o que transforma a decisão em arquitetura. Uma regra que depende de lembrança dura até a próxima promoção.

## Exercícios
::: exercicio Três números
Uma conta tem saldo de 900. Pendências: saída de 200, saída de 350, entrada de 400. (a) Qual é o disponível? (b) Qual é o maior saldo que ainda pode acontecer? (c) A pessoa tenta gastar 400. Aceitar ou recusar? Mostre o desfecho que justifica.
:::

::: solucao
(a) $900 - 200 - 350 = 350$. (b) O maior valor aparece se só a entrada se confirma: $900 + 400 = 1\,300$. (c) Recusar. Se as duas saídas se confirmam antes da entrada, o saldo vai a 350, e o gasto de 400 deixaria a conta em $-50$. Aceitar seria emprestar 50 por um tempo desconhecido.
:::

::: exercicio A ordem que ninguém escolheu
Um saldo de 90 recebe débitos de 5, 12, 20, 33, 41 e 60. (a) Quantos ficam cobertos na melhor ordem, e quantos na pior? (b) O programa ordena por identificador do lançamento, que é sorteado. A regra é neutra?
:::

::: solucao
(a) Do menor para o maior: $5 + 12 + 20 + 33 = 70$ e, com 41, passa. São 4 cobertos e 2 descobertos. Do maior para o menor: 60 cabe, e com 41 passa. É 1 coberto e 5 descobertos. O programa da aula confirma, testando as 720 ordens. (b) É neutra na média e injusta em cada caso: duas pessoas com o mesmo dia pagam tarifas diferentes, e nenhuma consegue explicar por quê. Neutro não é o mesmo que defensável.
:::

::: exercicio O intervalo entre anotações
Um sistema guarda um saldo a cada 50 linhas. Medidas: gravar uma anotação custa 2 milissegundos, ler uma linha custa 0,01 milissegundo, e há 4 consultas por lançamento. (a) O intervalo está bom? (b) Quanto se economiza com o melhor?
:::

::: solucao
(a) $k^* = \sqrt{2 \cdot 2 / (4 \cdot 0{,}01)} = \sqrt{100} = 10$. Com 50, está cinco vezes acima. (b) O custo é $f(50) = 2/50 + 4 \cdot 0{,}01 \cdot 50/2 = 0{,}04 + 1 = 1{,}04$ milissegundo por lançamento. Com 10: $0{,}2 + 0{,}2 = 0{,}4$. Menos da metade. Note que errar para cima custa caro devagar: a curva é achatada perto do mínimo, e $k = 8$ ou $k = 13$ dão quase o mesmo.
:::

::: exercicio Refazer o juro
No dia 10 de março, uma rotina cobrou juro de quem tinha menos de 250 em 5 de março. Bento foi cobrado. Usando a tabela da aula, escreva a consulta que encontra todas as contas cobradas por engano, e diga o que falta no livro para respondê-la.
:::

::: solucao
```sql
select conta,
       sum(valor) filter (where soube <= '2026-03-10') as usado,
       sum(valor) as certo
from livro
where vale <= '2026-03-05'
group by conta
having sum(valor) filter (where soube <= '2026-03-10') < 250
   and sum(valor) >= 250;
```
O trecho é para leitura. Para Bento, `usado` é 220 e `certo` é 400. Falta a coluna `conta`, que o exemplo da aula omitiu por ter uma pessoa só. E falta uma pergunta que a consulta não faz: outras decisões usaram o valor errado no mesmo período? Uma recusa de compra não deixa lançamento, e só aparece se a decisão guardou a versão.
:::

::: exercicio Prove ou dê um contraexemplo
"Se cada conta confere na sua própria versão, a soma das cópias é igual à soma do livro."
:::

::: solucao
Falso. Zica transfere 50 para Bento. A cópia de Zica já aplicou a saída, e a de Bento ainda não aplicou a entrada. Cada uma confere na versão que declara. A soma das cópias está 50 abaixo da soma do livro. O dinheiro não sumiu: está entre as duas versões. Para comparar totais, é preciso um corte comum, uma posição **global** do livro até onde todas as contas foram lidas. A versão por conta serve à pessoa; a posição global serve à contabilidade.
:::

## Um caso de qualificação: "só mais um segundo"
O Passe da Feira tem 80 mil contas. Uma rede de mercados quer aceitar o cartão, com uma condição: autorizar em até 300 milissegundos em 99% dos casos. Hoje são 420. A gerente de parcerias propõe autorizar pela cópia "só quando o valor for pequeno". Os dados são inventados.

| Fato | Valor |
|---|---|
| 1. Autorização hoje, 99% | 420 ms, dos quais 260 ms de espera pela linha da conta do **mercado**, que recebe o crédito |
| 2. Atraso da cópia, metade e 99% | 0,4 s e 9 s |
| 3. Compras até 30 reais | 71% das compras, 18% do valor |
| 4. Contas com menos de 30 reais de disponível em um dia comum | 22 mil |
| 5. Intervalo entre duas compras da mesma pessoa menor que 9 s | 0,6% das compras |
| 6. Receita da parceria por mês | R\$ 95 mil |
| 7. Reclamações abertas de "saldo errado" | 340 por mês, das quais 290 são reservas vencidas sem aviso |

**Escreva a recomendação.** Até duas páginas, com o que fazer nesta semana, neste trimestre e o que recusar.

::: solucao Uma resposta defensável, e outra
**O diagnóstico muda a pergunta.** Dos 420 milissegundos, 260 são espera pela conta do mercado, que recebe. Créditos não precisam de condição. O crédito do mercado pode ser gravado no livro sem disputar a linha do saldo dele, e somado em lotes de um segundo. Sobrariam cerca de 160 milissegundos, e a meta caberia **sem** autorizar pela cópia. É uma estimativa: percentis não se subtraem, como mostra [aula:metricapix], e o ganho precisa ser medido em um mercado antes da assinatura.

**Por que recusar a proposta.** O fato 4 diz que 22 mil contas, mais de uma em quatro, têm menos de 30 reais. É a parte da clientela em que uma compra pequena mais facilmente passa do saldo. A regra "só valores pequenos" concentra o erro em quem tem menos. O fato 5 mostra que o caso não é teórico: 0,6% das compras acontecem dentro do atraso ruim da cópia.

**Nesta semana.** Avisar sobre reservas vencidas. São 290 das 340 reclamações, 85%, e não dependem da parceria.

**Neste trimestre.** Separar crédito de débito na conta do mercado, medir de novo e só então assinar a meta. Colocar no contrato a medida do **nosso** trecho, e não a da rede do mercado.

**Outra resposta defensável.** Autorizar pela cópia com um teto por pessoa e o banco assumindo a perda, sem tarifa e sem saldo negativo para o cliente. É crédito, e então passa pela área de crédito, com limite total e revisão mensal. Fica mais atraente se o conserto da conta do mercado levar seis meses.

**Critérios de correção.** Perceber que a espera está do lado que recebe (3 pontos); usar a assimetria entre crédito e débito (2); dizer sobre quem o erro cai, com o fato 4 (2); separar as reclamações da parceria (2); prazo, medida e condição de volta (1). Perde ponto quem aprova a proposta citando só o fato 6.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** As pessoas entendem a diferença entre saldo, disponível e limite nas telas que usam? Que forma de mostrar reduz o erro?

**Método.** Experimento com 300 participantes, recrutados também fora da internet: feiras, postos de atendimento e associações de bairro. Cada pessoa vê uma de três telas fictícias: um número só; saldo e disponível; saldo, disponível e a frase com motivo e prazo. A tarefa é dizer se uma compra pode ser feita e quanto sobra. A tela é sorteada.

**Dado.** Proporção de respostas certas e tempo, por tela. Com 100 por grupo, uma diferença de 60% para 80% de acerto é detectada com boa folga; uma de 60% para 68%, não. Escreva isso antes de coletar.

**Ameaças à validade.** Uma tela fictícia não tem a pressa da fila. A atenção no experimento é maior que na vida. E quem aceita participar pode ter mais escolaridade. Relate o resultado por faixa de escolaridade, mesmo que os grupos fiquem pequenos, e diga que ficaram.

**O que mudaria esta aula.** Se a tela de um número só tiver o mesmo acerto das outras, as frases que recomendamos seriam enfeite.

# lembrar
## O que está firme, e com que apoio
| Afirmação | Apoio |
|---|---|
| O disponível é o menor saldo que ainda pode acontecer | Prova nesta aula, se a cobrança não passa da reserva |
| Do maior para o menor é a ordem que mais gera descobertos | Prova nesta aula, só com débitos |
| A mesma ordem foi usada para multiplicar tarifas | Decisão judicial de 2012, com os fatos do primeiro julgamento |
| Mostrar o limite como dinheiro próprio confunde | Posição de um instituto de consumidores e definição do padrão brasileiro; não achamos experimento nesta busca |
| Lembretes reduzem tarifas de descoberto | Um estudo com contas reais e um experimento sorteado, fora do Brasil |
| O efeito é igual para todas as pessoas | **Não** há apoio; os dois estudos encontraram diferenças, e em direções que não se comparam diretamente |

A última linha merece releitura. No primeiro estudo, lembrar ajudou mais quem tinha menos escolaridade. No segundo, responderam mais as pessoas de renda média e alta. Países parecidos, medidas diferentes, amostras diferentes. Quem cita só um deles escolhe a conclusão.

## O debate: guardar o saldo ou calculá-lo?
Uma posição diz que saldo guardado é uma cópia a mais, e toda cópia pode divergir. Calcule sempre a partir dos lançamentos, com anotações descartáveis. É a visão que o modelo de McCarthy inspira: guarde eventos, derive o resto.

A outra diz que, em uma conta, o saldo é a **regra**, e não um resumo. Se ele não está em uma linha que se possa travar, não há como recusar a segunda compra. Bancos de dados feitos para lançamentos seguem essa linha, e mantêm valores lançados e pendentes na própria conta [@tigerbeetle].

As duas cabem no mesmo sistema, em lugares diferentes. O saldo que **decide** vive junto do livro, muda na mesma transação e é travado. O saldo que **mostra** é derivado, tem versão e pode ser apagado. A confusão começa quando um faz o trabalho do outro.

## Problemas em aberto
**Quão velho pode ser um saldo antes de prejudicar alguém?** Os limites desta aula, 10 segundos e 2 minutos, foram inventados. *Como investigar:* cruzar a idade do número na tela com compras recusadas logo depois. *Ameaça:* quem é recusado também olha mais.

**Como mostrar incerteza sem assustar?** "Entre 270 e 420" é honesto e difícil. *Como investigar:* o experimento da parte "Agora você", com uma quarta tela. *Ameaça:* o resultado depende da familiaridade com faixas de valor.

**Uma inteligência artificial pode responder "posso gastar?"** O experimento de Ben-David e colegas estudou avisos automáticos, e concluiu que ajudam e não bastam em todos os casos [@bendavid2026, resumo]. Falta estudar respostas geradas, que podem errar o número com segurança na voz. *Como investigar:* medir quantas respostas citam o disponível correto, com a hora. *Ameaça:* o modelo muda entre um teste e outro.

**Como conferir uma conta sem ler o que a pessoa comprou?** A conferência precisa dos valores, e não das descrições. *Como investigar:* rotinas que recebem só valor, conta trocada por um código e posição. *Ameaça:* o padrão dos valores também identifica gente.

## O que faria esta aula mudar de ideia
Se ler o livro ficar tão rápido e barato quanto ler a cópia, a cópia deixa de se pagar. O teste é a primeira linha da tabela de intervalos.

Se a regra da casa permitir saldo negativo sem custo, o disponível perde parte da função. Ele continua útil como informação, e deixa de ser barreira.

E, se as pessoas entenderem melhor um número só do que três com frases, o certo é mostrar um, o disponível, e deixar os outros a um toque.

## Cinco perguntas para a segunda-feira
1. Quem, no nosso código, aprova ou cobra usando o número feito para mostrar?
2. Em que ordem processamos os débitos do dia, quem escolheu e onde está escrito?
3. Qual é a reserva mais antiga em aberto, e quem é o dono dela?
4. Se eu apagar todas as cópias hoje, elas voltam iguais?
5. Uma pessoa cobrada por um número consegue ver as linhas que o formam?
