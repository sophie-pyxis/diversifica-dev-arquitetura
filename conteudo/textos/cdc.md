# ideia
## O log foi escrito para outra leitora
O log de um banco não nasceu para alimentar relatórios. Ele existe para o dia da queda. A regra é escrever a descrição da mudança em lugar seguro **antes** de mexer nos arquivos da tabela; se a máquina cair, o banco relê o log e refaz o que faltou [@pgwal]. A leitora original do log é o próprio banco, na hora de se levantar.

CDC é pôr uma segunda leitora diante do mesmo texto. Isso explica quase tudo o que você vai encontrar nesta aula. O que a recuperação precisa está no log. O que só a análise precisa, como o valor de antes ou o motivo, pode não estar.

O PostgreSQL chama a tradução de **decodificação lógica**. O log descreve mudanças no nível do armazenamento, e um programa as converte em algo como "linha 1, saldo 30" [@pglogical]. Quem traduz decide o que aparece. Duas traduções do mesmo log podem contar histórias com detalhes diferentes, e a parte "Quebre de propósito" mostra uma delas errando um valor.

::: definicao Fluxo de mudanças
É uma sequência de eventos $e_1, e_2, \dots$ Cada um traz uma **posição**, uma **chave**, uma **operação** (cria, muda, apaga) e a linha depois da mudança. Alguns trazem também a linha de antes. O fluxo **reproduz** uma tabela se, para todo $n$, aplicar $e_1, \dots, e_n$ em uma cópia vazia dá o estado da tabela logo depois da confirmação que contém $e_n$ como último evento.
:::

A definição fala de uma cópia vazia, e o log raramente vai até o começo. Juntar a cópia inicial com o fluxo, sem buraco nem linha fantasma, tem prova completa em [aula:migrarbanco]. Esta aula cuida do que vem depois: o que cada evento diz, em que ordem, e o que se pode calcular com ele.

## Estado e movimento são dois produtos do mesmo log
Quem pede "os dados em tempo real" costuma querer uma de duas coisas.

- **Estado**: a cópia da tabela, como ela está. Para isso, só interessa o último evento de cada chave.
- **Movimento**: a história do que aconteceu no caminho. Para isso, cada evento interessa, inclusive o que durou dois segundos.

A primeira passada fez o estado. O `QUALIFY` joga fora os eventos do meio, e está certo ao fazer isso. Quem precisa do movimento tem de guardar o fluxo antes dessa linha. São decisões com custos, donos e riscos diferentes, e a cena desta aula nasce de alguém que pediu um e recebeu os dois.

## Quatro caminhos, e uma ideia que quase se perdeu
Em 2000, Prabhu Ram e Lyman Do, da Boeing, notaram que a pesquisa sobre atualizar armazéns de dados supunha que as mudanças já chegavam prontas, e que extraí-las era a parte pouco estudada. Compararam quatro caminhos: carimbo de tempo, comparação de fotografias, gatilho e log arquivado [@ram2000]. Os quatro continuam sendo os que se escolhem hoje.

Eles defenderam um quinto, a **Op-Delta**: capturar a *operação* que o sistema executou, e não os valores que mudaram nas linhas [@ram2000]. "Reajuste a tarifa do estudante em 5%" é uma operação. O log de linhas entrega 40 mil alterações de saldo e perde a frase. Lemos o resumo do artigo, e nele a comparação é favorável ao método dos autores.

No Brasil, Isabel Italiano descreveu o caminho do log em sua dissertação na USP, em 2002, com um aviso que envelheceu bem: uma versão nova do banco pode mudar a estrutura do log e quebrar o programa que o lê [@italiano2002, p. 77]. A contribuição central dela é outra, e é prática. **Partes diferentes do armazém pedem ritmos diferentes**, então o desenho deve ser híbrido, com critérios por porção de dados [@italiano2002, p. 16, 102]. Ligar a captura "no banco todo" é não ter feito essa escolha.

## Vizinhos que se confundem com CDC
- **Evento de negócio.** Diz "recarga estornada a pedido". O CDC diz que o saldo da linha 1 agora é 30. Quem publica o evento escolheu as palavras; quem lê o log herda os nomes das colunas. Veja [aula:eventodominio] e [aula:outbox].
- **Marca d'água.** Pergunta à tabela o que mudou desde ontem. Não vê exclusão nem o que mudou duas vezes. É [aula:incremental].
- **Trilha de auditoria.** Responde quem fez, com que autorização. O log de linhas não foi desenhado para isso, e parece que foi. Guarde essa frase.
- **Réplica.** Recebe o log e serve o mesmo banco. A comparação entre as opções está em [aula:htap].

# imagine
## A narração acerta na ordem e esconde quem escolheu as palavras
A comparação acerta no principal. O placar é um estado, e a narração é um fluxo de lances com hora. Ela engana em três pontos.

**A narradora só fala do que foi confirmado.** Um gol anulado aparece na narração do rádio. No log lido por decodificação lógica, uma transação desfeita nunca aparece [@pgplugin]. O "gol anulado" que você verá é outra coisa: uma mudança confirmada e depois corrigida por outra.

**Dois jogos passam no mesmo rádio.** Um banco atende muitas pessoas ao mesmo tempo, e as jogadas se misturam no log. Quem narra espera cada jogada **terminar** e só então a conta inteira. A ordem da narração é a de término, e não a de começo.

**A narração fala de camisas, e não de intenções.** "O número 7 tocou na bola" não diz se foi passe ou erro. Um evento diz que a linha mudou. A intenção fica do lado de fora.

# preveja
## A mudança que veio antes foi entregue depois
Faça uma aposta. Duas pessoas mexem no banco ao mesmo tempo. A primeira muda o cartão 1 e fica com a transação aberta. A segunda muda o cartão 2 e confirma na hora. Depois a primeira confirma. Em que ordem o leitor do log recebe as duas?

Fizemos isso em um PostgreSQL 18.7, na nossa máquina, com o tradutor `test_decoding`, que vem com o banco. Trocamos as posições, que são longas, por números curtos que guardam a mesma ordem:

| Entregue | Mudança | Posição da mudança | Posição da confirmação |
|---|---|---|---|
| 1º | cartão 2, saldo 70 | 48 | 80 |
| 2º | cartão 1, saldo 30 | **40** | 90 |

A posição da mudança **andou para trás**. O leitor recebeu 48 e depois 40. Não é defeito: o manual diz que transações simultâneas são decodificadas em ordem de confirmação [@pgplugin].

Agora a segunda aposta. O leitor guarda a maior posição que já viu, para retomar dali depois de uma queda. Ele cai logo depois do primeiro evento. O que acontece com o cartão 1?

```python rodar
# (posição da mudança, posição da confirmação, cartão, saldo)
canal = [(48, 80, 2, 70), (40, 90, 1, 30)]


def ler(coluna, guardada):
    return [e for e in canal if e[coluna] > guardada]


def copia_apos_queda(coluna):
    copia = {1: 50, 2: 80}
    primeiro = canal[0]
    copia[primeiro[2]] = primeiro[3]
    guardada = primeiro[coluna]  # caiu aqui e voltou
    for evento in ler(coluna, guardada):
        copia[evento[2]] = evento[3]
    return copia


print("retoma pela mudança:    ", copia_apos_queda(0))
print("retoma pela confirmação:", copia_apos_queda(1))
print("origem:                  {1: 30, 2: 70}")
```

Se a posição guardada for a da mudança, o cartão 1 fica com 50 para sempre. O filtro `> 48` descartou um evento de posição 40 que nunca tinha sido lido. Nada falha, nenhum alarme toca, e o erro só aparece quando duas transações se cruzam **e** o leitor cai entre elas. Em um teste com uma pessoa só, não aparece nunca.

```svg alt="Linha do log com quatro pontos: muda 1 na posição 40, muda 2 na 48, fecha 2 na 80 e fecha 1 na 90. Embaixo, a entrega: primeiro o cartão 2, posição 48, depois o cartão 1, posição 40" legenda="Siga as cores. Círculo é mudança, quadrado é confirmação. A transação 1 começa antes e fecha depois, então chega por último, com a posição menor."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="26" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">No log, por posição</text><path d="M20 88H380" stroke="#4b5b6e" stroke-width="3"/><circle cx="55" cy="88" r="9" fill="#6aaeff"/><text x="55" y="64" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">40</text><text x="55" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">muda 1</text><circle cx="145" cy="88" r="9" fill="#facc15"/><text x="145" y="64" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">48</text><text x="145" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">muda 2</text><rect x="236" y="79" width="18" height="18" fill="#facc15"/><text x="245" y="64" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">80</text><text x="245" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">fecha 2</text><rect x="331" y="79" width="18" height="18" fill="#6aaeff"/><text x="340" y="64" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">90</text><text x="340" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">fecha 1</text><path d="M55 132V146H340V132" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M145 132V138H245V132" fill="none" stroke="#facc15" stroke-width="2"/><text x="20" y="184" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">Na entrega ao leitor</text><rect x="20" y="198" width="165" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="215" y="198" width="165" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M187 218H211" stroke="#e6edf3" stroke-width="2"/><path d="M205 212l8 6l-8 6" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="102" y="223" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">cartão 2 · 48</text><text x="297" y="223" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">cartão 1 · 40</text><text x="200" y="272" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">filtro “&gt; 48” perde o cartão 1</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" repeatCount="indefinite" path="M20 88H380"/></circle></svg>
```

## Outras três apostas que costumam falhar
**"O último evento diz a linha inteira."** Nem sempre. No mesmo servidor, mudamos a fase de uma ficha que tinha um texto de 9 mil letras. O evento trouxe a fase nova e, no lugar do texto, o aviso `unchanged-toast-datum`: o valor não mudou e não veio. O Debezium troca essa falta por uma marca configurável [@debezium]. Quem grava o evento por cima da linha apaga o texto, ou grava a marca no lugar dele.

**"Duas mudanças na mesma transação viram uma."** Não. Dentro de uma transação, pusemos o saldo em 500 e logo em 50. Os dois eventos chegaram, com posições próprias. Ninguém que consultasse a tabela teria visto o 500. O log o viu.

**"Trocar a chave é uma mudança comum."** Trocamos o identificador do cartão 2 por 9. Chegou **um** evento, com a chave velha ao lado da linha nova. O `MERGE` da primeira passada, que casa pelo `id` novo, deixaria o cartão 2 vivo:

```python rodar
canal = [
    ("c", 100, None, {"id": 2, "saldo": 80}),
    ("u", 110, {"id": 2}, {"id": 9, "saldo": 80}),
    ("u", 120, None, {"id": 9, "saldo": 60}),
]


def aplicar(trata_troca):
    copia = {}
    for op, posicao, chave_velha, linha in canal:
        if trata_troca and chave_velha:
            copia.pop(chave_velha["id"], None)
        copia[linha["id"]] = linha["saldo"]
    return copia


for trata in (False, True):
    copia = aplicar(trata)
    print(f"trata a troca: {trata!s:5}", copia, sum(copia.values()))
```

O dinheiro do cartão aparece duas vezes, 140 no lugar de 60. O Debezium evita isso ao converter a troca em uma exclusão da chave velha e uma criação da nova [@debezium]. Se você lê o log com outra ferramenta, pergunte o que ela faz.

# rodar
## Duas posições, dois usos
A primeira passada ordenou pelo `lsn` e deu certo. A parte anterior mostrou o `lsn` andando para trás. As duas coisas são verdade, porque respondem a perguntas diferentes: "qual destas duas versões **do mesmo cartão** é a mais nova?" e "até onde eu já li?".

::: teorema Na mesma linha, as duas ordens concordam
Suponha que quem grava uma linha a mantém travada até confirmar ou desistir. Se duas transações confirmadas $T$ e $T'$ gravam a mesma linha, e a mudança de $T$ tem posição menor no log que a de $T'$, então $T$ confirma antes de $T'$.
:::
::: demonstracao
$T$ gravou primeiro e segurou a trava. $T'$ só pôde gravar depois que $T$ terminou. Como $T$ foi confirmada, a posição da confirmação dela vem antes da gravação de $T'$. E a gravação de $T'$ vem antes da confirmação de $T'$. Em posições: $m(T) < c(T) < m(T') < c(T')$.
:::

Por isso a condição `s.lsn > t.lsn` da aula é correta: ela compara duas versões da **mesma** chave. A prova depende da trava. Entre bancos diferentes não há trava comum, e a comparação perde o sentido, como a parte curta avisou.

::: teorema Para retomar, só a confirmação serve
O leitor recebe transações inteiras, em ordem de confirmação. Se ele guarda a posição $p$ da **confirmação** da última transação que aplicou por inteiro, retomar com as transações de confirmação maior que $p$ não perde nenhuma. Se guarda a maior posição de **mudança** já vista, pode perder.
:::
::: demonstracao
*Confirmação.* Toda transação de confirmação até $p$ foi entregue antes da última aplicada, ou é ela. Já foram aplicadas. As outras têm confirmação maior que $p$ e passam no filtro.

*Mudança.* A tabela da parte anterior é o contraexemplo: depois de aplicar a mudança 48, a de posição 40 ainda não tinha sido entregue, e o filtro a exclui.
:::

Repare na expressão "por inteiro". Parar no meio de uma transação obriga a repeti-la desde o começo, e repetir tem de ser inofensivo. O manual avisa que, depois de uma queda, o leitor pode receber de novo o que já recebeu, e que evitar o efeito disso é tarefa dele [@pglogical]. Gravar a posição e o dado juntos resolve, com prova em [aula:htap]. A próxima seção trata do caso em que a ordem de chegada também se perde.

## Quando a ordem se perde no caminho
Entre o banco e o destino costuma haver um canal com várias faixas, novas tentativas e às vezes dois programas gravando. O que sobrevive a isso?

Pense em cada chave da cópia como uma ficha com posição, valor e situação. A regra é: **fique com a de maior posição**. Um máximo não se importa com ordem, repetição nem agrupamento. $\max(a, \max(b, c))$ é igual a $\max(\max(a, b), c)$, $\max(a, b)$ é igual a $\max(b, a)$, e $\max(a, a)$ é $a$. A família de estruturas construída sobre essas três propriedades tem aula própria, [aula:crdt].

Falta decidir o que é "a ficha" de um cartão apagado. O programa testa as 120 ordens de chegada de cinco eventos do mesmo cartão. Ele foi criado, mudou, foi apagado, voltou e foi apagado outra vez.

```python rodar
from itertools import permutations

canal = [
    (100, "c", 50),
    (110, "u", 40),
    (120, "d", None),
    (130, "c", 15),
    (140, "d", None),
]


def esquece(copia, evento):
    posicao, op, saldo = evento
    if copia is None:
        return None if op == "d" else (posicao, saldo)
    if posicao <= copia[0]:
        return copia
    return None if op == "d" else (posicao, saldo)


def lembra(copia, evento):
    posicao, op, saldo = evento
    if copia is not None and posicao <= copia[0]:
        return copia
    return (posicao, saldo)


def finais(regra):
    contagem = {}
    for ordem in permutations(canal):
        copia = None
        for evento in ordem:
            copia = regra(copia, evento)
        fim = "apagado" if not copia or copia[1] is None else copia[1]
        contagem[fim] = contagem.get(fim, 0) + 1
    return contagem


print("esquece a exclusão:", finais(esquece))
print("lembra a exclusão: ", finais(lembra))
```

As duas regras usam a mesma condição de posição. A única diferença é a memória. Quem apaga a ficha acertou em 36 das 120 ordens. Quem mantém a ficha, marcada como apagada, acertou em todas. É o conserto que a primeira passada pediu em "Agora você". A próxima parte mostra que ele não é uma escolha entre outras.

O problema tem mais de cinquenta anos. Em janeiro de 1975, Paul Johnson e Robert Thomas escreveram sobre como manter cópias de um cadastro de usuários em máquinas da ARPANET. Deram a cada entrada a marca da última mudança e a regra "fique com a mais recente". E escreveram, sem rodeio, que a exclusão era **o principal problema** do sistema: quem apaga de verdade recria a entrada ao receber uma mudança atrasada, e por isso precisa lembrar da exclusão até ser seguro esquecer [@johnson1975, p. 4-7].

# linhas
## Linha 4: guardar só o último evento é seguro para a cópia
O `QUALIFY` descarta todos os eventos de um cartão, menos o de maior posição. Isso muda o resultado?

::: teorema Efeito líquido
Seja a regra "fique com a ficha de maior posição", com a exclusão guardada como ficha. Aplicar um lote inteiro de eventos, em qualquer ordem e com repetições, deixa a cópia igual a aplicar somente o evento de maior posição de cada chave.
:::
::: demonstracao
Tome uma chave. A ficha final é o máximo, por posição, entre a ficha que já estava lá e todos os eventos do lote. O máximo de um conjunto não muda se tirarmos dele elementos que não são o maior. Chaves diferentes não interferem.
:::

O efeito líquido economiza trabalho no destino. A equipe da Snowflake, em 2023, descreveu consultas que devolvem as mudanças de uma tabela entre dois momentos, e aponta que o SQL tem como **aplicar** mudanças e não tinha como **perguntar** por elas [@akidau2023]. Quando você usa um recurso assim, a primeira pergunta à documentação é se ele entrega o efeito líquido ou cada passo. Um cartão criado e apagado entre os dois momentos some do primeiro e aparece no segundo.

## Linha 7: esquecer uma exclusão tem um preço que se pode provar
Marcar como apagado incomoda: toda consulta precisa do filtro. Dá para apagar de verdade e inventar uma regra mais esperta?

::: teorema Quem esquece não distingue
Suponha que eventos podem chegar repetidos ou fora de ordem. Um destino que não guarda nada sobre as chaves ausentes não consegue ficar certo em todos os casos.
:::
::: demonstracao
Dois mundos. No primeiro, o cartão 2 nunca existiu no destino, e chega o evento "criado, posição 105". O certo é inseri-lo. No segundo, o cartão 2 foi criado na 105 e apagado na 130, o destino aplicou os dois, e chega uma **repetição** de "criado, posição 105". O certo é ignorá-la.

O destino está no mesmo estado, sem nada sobre o cartão 2, e recebe o mesmo evento. Fará a mesma coisa nos dois mundos, e em um deles estará errado.
:::

A prova indica as saídas, porque cada uma nega uma hipótese. Se a ordem é garantida e a posição é gravada junto com o dado, não há repetição que passe, e a exclusão pode ser definitiva. Se não é, guarde a lembrança da exclusão, chamada de **lápide**.

## A lápide não precisa durar para sempre
Johnson e Thomas já tinham a resposta: esqueça quando souber que nenhuma mudança antiga pode mais chegar [@johnson1975, p. 7-8]. Em um fluxo de um banco só, isso cabe em um número.

::: teorema Um piso no lugar das lápides
Seja $F$ uma posição tal que todo evento até $F$ já foi aplicado no destino. Apague as lápides de posição até $F$ e passe a ignorar todo evento de posição até $F$ cuja chave esteja ausente. O destino se comporta como se tivesse guardado todas as lápides.
:::
::: demonstracao
Chega um evento de posição $q$ para uma chave ausente. Se $q \le F$, ele já foi aplicado antes, porque todos até $F$ foram. É repetição, e a chave está ausente porque algo de posição maior a apagou. Ignorar é o que a lápide faria. Se $q > F$, nenhuma lápide apagada tem posição maior que $q$, então nenhuma o barraria. O evento segue a regra comum.
:::

O perigo mora na palavra "todo". Se o fluxo tem doze faixas e uma delas parou, $F$ é a posição da mais atrasada, e não a do relógio. Uma limpeza do tipo "apague lápides com mais de sete dias" troca a prova por uma aposta: a de que nenhuma faixa fica parada por uma semana. Pode ser uma boa aposta. Escreva-a, com o alarme que avisa quando ela deixar de valer.

Lápide também não é licença para guardar dado de quem pediu para sair. Para barrar a repetição são suficientes a chave e a posição; nome, saldo e telefone podem ser esvaziados na mesma hora. E a chave, sozinha, ainda pode identificar alguém. O tema continua em [aula:kafkaseg].

## Linha 8: sem o valor de antes, não há total que se mantenha
Copiar uma tabela pede só o depois. Manter um **resumo** pede mais. O painel quer a soma dos saldos sem reler a tabela a cada evento.

```sql rodar
CREATE TABLE evento (n INT, op TEXT, antes INT, depois INT);
INSERT INTO evento VALUES
  (1, 'c', NULL, 50), (2, 'c', NULL, 80),
  (3, 'u', 50, 30), (4, 'd', 80, NULL);

SELECT sum(coalesce(depois, 0) - coalesce(antes, 0)) AS com_antes,
       sum(coalesce(depois, 0)) AS so_depois
FROM evento;
```

Com o antes, cada evento contribui com a diferença, e a soma dá 30, o certo. Sem ele, a conta trata cada mudança como dinheiro novo.

::: teorema A soma não se sustenta sozinha
Um destino que guarda somente o total e recebe eventos com a linha nova, sem a antiga, não consegue manter o total certo em todos os casos.
:::
::: demonstracao
Mundo A: cartões com 50 e 80. Mundo B: cartões com 60 e 70. O total guardado é 130 nos dois. Chega "cartão 1 agora tem 30". O total certo é 110 em A e 100 em B. Mesmo estado, mesmo evento, respostas diferentes.
:::

Nam Huyn deu a forma geral dessa pergunta em 1997. Uma visão se mantém sozinha diante de uma mudança quando o novo valor é o mesmo para **toda** base compatível com o que o armazém guarda [@huyn1997, p. 27, 29]. A prova acima exibe duas bases compatíveis que discordam. Ele mostrou também que visões que falham cada uma por si às vezes se sustentam **juntas** [@huyn1997, p. 27]. É o nosso caso: se o destino guarda a cópia das linhas, o antes está ali, e o total volta a ser possível. Timothy Griffin e Leonid Libkin já tinham tratado a versão com repetições, que é a que somas e contagens exigem [@griffin1995].

Um cuidado: o antes vale para somas e contagens. O maior saldo não se conserta com ele. Se o cartão de maior saldo é apagado, saber que ele tinha 80 não diz qual é o segundo. A família de resumos em que isso acontece está em [aula:groupby].

## O que cada evento traz é uma configuração, e ela tem preço
No PostgreSQL, a tabela declara o que o log guarda da linha antiga. O nome é **identidade de réplica**. Medimos a padrão, a cheia e a vazia no nosso servidor; a linha com índice vem do manual [@pgalter].

| Identidade | Mudança comum | Exclusão |
|---|---|---|
| padrão, a chave primária | a linha nova, e a chave velha se ela mudou | só a chave |
| por índice único | as colunas do índice, se mudarem | as colunas do índice |
| cheia | a linha antiga e a nova | a linha antiga inteira |
| nenhuma | só a linha nova | evento sem dado nenhum |

Para ter o antes, a saída comum é a identidade cheia. Quanto ela pesa? Atualizamos 10 mil linhas, cada uma com um texto de 200 letras, e medimos quanto log foi escrito:

| O que estava ligado | Log escrito | Em relação ao primeiro |
|---|---|---|
| identidade padrão | 4,3 MB | 1,0 |
| identidade cheia | 6,4 MB | 1,5 |
| identidade padrão e um gatilho que grava antes e depois em outra tabela | 10,1 MB | 2,4 |

É uma máquina, uma tabela e uma forma de gatilho. Linhas largas aumentam a conta, e colunas grandes guardadas à parte aumentam mais: elas passam a ir para o log mesmo sem mudar. O sentido da comparação serve de guia. O gatilho escreve uma linha nova, dentro da transação de quem está vendendo. O log já ia ser escrito.

```svg alt="Três barras com o log escrito: identidade padrão 4,3 MB, identidade cheia 6,4 MB, padrão com gatilho 10,1 MB" legenda="Compare os comprimentos. O valor de antes tem preço, e quem o paga é o banco de origem."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="34" fill="#e6edf3" font-size="15" text-anchor="start">identidade padrão</text><rect x="20" y="42" width="120" height="28" rx="5" fill="#34d399"/><text x="148.39999999999998" y="62" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">4,3 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.0s" repeatCount="indefinite" path="M26 56H134"/></circle><text x="20" y="108" fill="#e6edf3" font-size="15" text-anchor="start">identidade cheia</text><rect x="20" y="116" width="179" height="28" rx="5" fill="#facc15"/><text x="207.20000000000002" y="136" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">6,4 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.8s" repeatCount="indefinite" path="M26 130H193"/></circle><text x="20" y="182" fill="#e6edf3" font-size="15" text-anchor="start">padrão e um gatilho</text><rect x="20" y="190" width="283" height="28" rx="5" fill="#fb8b8b"/><text x="310.8" y="210" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">10,1 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.6s" repeatCount="indefinite" path="M26 204H297"/></circle><text x="20" y="242" fill="#a9b7c6" font-size="15" text-anchor="start">10 mil atualizações, linha de 200 letras</text></svg>
```

Antes de pedir a identidade cheia à dona do banco, veja se o destino já guarda a versão anterior. Muitas vezes guarda, e o antes sai de uma consulta à própria cópia.

# quebre
## A coluna certa no primeiro dia e vazia na terça
O caso a seguir é da prática da autora, contado em uma biblioteca fictícia. A multa é uma coluna calculada: dias de atraso vezes tarifa. A equipe liga a captura. A carga inicial chega com todas as multas preenchidas, alguém compara os totais, e a entrega é aprovada. Na semana seguinte, toda ficha **alterada** aparece com a multa vazia.

A carga inicial é uma consulta, e a consulta calcula a coluna. O fluxo vem do log, e o log só tem o que foi gravado. Reproduzimos no PostgreSQL 18.7 com duas colunas de mesma fórmula, uma guardada no disco (`stored`) e outra calculada na leitura (`virtual`):

| Caminho | Multa guardada | Multa calculada na leitura |
|---|---|---|
| consulta à tabela | 10 | 10 |
| `test_decoding` | 10 | **nulo** |
| replicação nativa, configuração de fábrica | não chega | não chega |
| replicação nativa, com `publish_generated_columns = stored` | 10 | não chega |

O mesmo log, lido de três modos, deu três respostas. A opção de publicar as guardadas chegou na versão 18; antes dela, a replicação nativa não levava coluna calculada nenhuma [@pggencols]. A documentação do Debezium, lida em 30/12/2026, diz que o tradutor usual não captura valores de colunas calculadas [@debezium].

A saída escolhida foi levar dias e tarifa e multiplicar no destino. Custa caro de um jeito discreto: a fórmula passa a morar em dois lugares, e alguém precisa de um teste que compare os dois.

A lição maior vale para qualquer captura. **Conferir a carga inicial não confere a captura.** São dois programas, que leem de lugares diferentes. O teste que falta tem cinco minutos: na origem, crie uma linha, mude uma coluna de cada tipo, mude a chave, apague. Depois compare o que chegou, coluna por coluna.

## Ligar a captura parou o balcão
Há uma armadilha pior, porque atinge quem não pediu nada. Criamos uma tabela sem chave primária, com o sistema funcionando. Em seguida, criamos uma publicação para ela, o passo normal de quem liga a captura. A próxima atualização feita pelo **sistema de origem** devolveu:

```text
ERROR:  cannot update table "solta" because it does not have
a replica identity and publishes updates
```

O leitor nem existia ainda. O manual diz que uma tabela publicada precisa de identidade para replicar mudanças e exclusões [@pgpub]. O que ele não grita é quem sofre: o erro sai no balcão, e não no relatório. Liste as tabelas sem chave **antes** de publicar, e publique uma lista escolhida de tabelas, em vez de "todas".

O outro jeito de a captura derrubar a origem, o log que se acumula enquanto o leitor está parado, está em [aula:htap], com a conta do teto.

## Quatro horas viraram seis segundos, mas não por causa do log
Luís Leite conta, em sua dissertação na Universidade do Porto, uma troca feita em um sistema de cursos. Antes, uma rotina diária fazia pelo menos 8.695 chamadas a uma API para buscar 1.739 cursos, e levava mais de quatro horas. Depois de passar a captura por Debezium e Kafka, a busca passou a durar 5,98 segundos em média, em dez medidas [@leite2024, p. 42, 45].

É um resultado real e útil. A leitura "o CDC é 2.400 vezes mais rápido" seria errada, e o próprio texto dá os elementos para ver isso. O tempo de seis segundos foi medido com as tabelas **já sincronizadas** [@leite2024, p. 45]. E a mudança trocou milhares de chamadas pequenas por seis consultas em lote [@leite2024, p. 43-44]. Boa parte do ganho pode ter vindo daí. Um terceiro arranjo, seis consultas em lote direto na origem, separaria os dois efeitos, e não foi medido.

O autor registra ainda o preço que ficou: 26 tabelas copiadas, 4 visões e 22 consultas para manter, e mudanças no banco de origem podem quebrá-las [@leite2024, p. 44-45]. O fluxo de linhas entrega as tabelas **por dentro**. O que a API escondia passou a ser problema de quem copia.

## O log contou quem corrigiu, e a sala ouviu quem errou
A empresa do cartão de ônibus, as pessoas e os números daqui em diante são inventados.

A captura está no ar há um mês, para manter o saldo dos cartões na análise. Na segunda-feira, Januário, da auditoria, descobre que o fluxo guarda **cada** mudança. Ele procura uma coisa específica há um ano. Em 2025, alguém recarregava um cartão, imprimia o recibo e depois corrigia o valor. A perda foi de 4.100 reais, e ninguém foi identificado. A tabela mostrava só o valor final. O log mostra o caminho.

Ele pede a Mirtes, que construiu a captura, uma lista de correções por atendente. Ela leva vinte minutos. Zuleide, do terminal Norte, aparece com 212 no mês. A segunda colocada tem 31.

O pedido é legítimo, e a lista não tem nenhum número errado. Abílio, que chefia os guichês, lê a primeira linha e diz: "Zuleide? Eu vi essa moça treinar metade da equipe". Januário responde: "Então ela sabe como se faz". Os dois olham para Mirtes.

```sql rodar
CREATE TABLE evento (pos INT, recarga INT, valor INT, quem TEXT);
INSERT INTO evento VALUES
  (1, 1, 500, 'máquina 7'), (2, 1, 50, 'Zuleide'),
  (3, 2, 300, 'máquina 7'), (4, 2, 30, 'Zuleide'),
  (5, 3, 40, 'Zuleide'),
  (6, 4, 200, 'Benício'), (7, 4, 20, 'Zuleide'),
  (8, 5, 900, 'máquina 7'), (9, 5, 90, 'Zuleide');

WITH v AS (
  SELECT *, lag(quem) OVER (
    PARTITION BY recarga ORDER BY pos) AS digitou
  FROM evento)
SELECT quem AS nome, count(digitou) AS corrigiu,
       (SELECT count(*) FROM v AS x WHERE x.digitou = v.quem)
         AS teve_corrigido
FROM v GROUP BY quem ORDER BY corrigiu DESC, teve_corrigido DESC;
```

A consulta usa nove linhas inventadas do mesmo tipo. A coluna `quem` é preenchida pelo sistema com **quem gravou por último**. Em uma correção, essa pessoa é quem consertou. Quem digitou o valor corrigido está no evento **anterior** da mesma recarga. Contado assim, Zuleide consertou quatro e não teve nenhum corrigido. Três nasceram na máquina 7 e um no guichê de Benício.

A história real estava a um telefonema. As máquinas de autoatendimento do Norte leem mal notas velhas, e quem sai com o valor errado é mandado ao guichê dela.

```svg alt="Dois cartões ligados por seta: a máquina 7 grava 500 e Zuleide grava 50. Embaixo, a lista contou 4 correções de Zuleide; os erros foram 3 da máquina 7, 1 de Benício e nenhum de Zuleide" legenda="O nome fica no segundo evento, e o erro nasceu no primeiro. As duas contas leem as mesmas nove linhas."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="26" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">Uma recarga, dois eventos</text><rect x="20" y="44" width="150" height="86" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="95" y="70" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">máquina 7</text><text x="95" y="95" fill="#e6edf3" font-size="16" text-anchor="middle">valor 500</text><text x="95" y="118" fill="#a9b7c6" font-size="15" text-anchor="middle">quem digitou</text><rect x="230" y="44" width="150" height="86" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305" y="70" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">Zuleide</text><text x="305" y="95" fill="#e6edf3" font-size="16" text-anchor="middle">valor 50</text><text x="305" y="118" fill="#a9b7c6" font-size="15" text-anchor="middle">quem consertou</text><path d="M172 87H224" stroke="#e6edf3" stroke-width="2.5"/><path d="M216 80l10 7l-10 7" fill="none" stroke="#e6edf3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M172 87H224"/></circle><text x="20" y="166" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">O que a lista contou</text><text x="20" y="192" fill="#fb8b8b" font-size="17" text-anchor="start" font-weight="700">Zuleide: 4 correções</text><text x="20" y="226" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">O que a sala queria saber</text><text x="20" y="252" fill="#facc15" font-size="17" text-anchor="start" font-weight="700">máquina 7: 3 erros</text><text x="20" y="276" fill="#facc15" font-size="17" text-anchor="start" font-weight="700">Benício: 1 · Zuleide: 0</text></svg>
```

### O mesmo dado, três usos
Januário não estava errado em procurar. Fraude com dinheiro de passageiro é problema dele. Também não estava errado em achar que o log ajudaria. O que mudou, sem ninguém decidir, foi a **finalidade**. Mirtes pediu acesso ao log para copiar saldos. A equipe do guichê nunca soube que cada correção ficava guardada.

A lei brasileira de proteção de dados pede propósito específico e informado, uso compatível com ele e o mínimo necessário [@lgpd, art. 6º, I a III]. Se uma apuração de fraude cabe ali é pergunta para quem responde por dados pessoais na empresa, e não para Mirtes às cinco da tarde.

**Entregar a lista toda semana.** Januário ganha velocidade. O preço aparece em um mês: quem corrige passa a evitar a correção, ou a pedir que outra pessoa grave. A coluna que ele queria ler deixa de dizer a verdade.

**Apagar os eventos do meio na captura.** O destino recebe só o estado final. Ninguém é exposto. A empresa abre mão da única pista de uma fraude que já aconteceu.

**Separar em dois destinos.** A análise recebe o estado. As correções vão para uma tabela à parte, por 90 dias, com o número da máquina ou do guichê e sem nome. O nome abre para um caso determinado, com o motivo escrito e duas assinaturas, a da auditoria e a de quem cuida de dados pessoais. A equipe é avisada, com exemplo, do que fica registrado.

Escolheram a terceira. Ela custa. Januário espera dois dias por algo que sabe estar pronto. Uma fraude espalhada em valores pequenos por muitos guichês talvez nunca junte motivo para abrir um nome, e ele deixou isso por escrito. Mirtes ganhou uma tabela sensível para cuidar. E Zuleide foi avisada por Abílio de que o nome dela tinha circulado, o que ninguém queria fazer.

### O que a pesquisa diz sobre ler pessoas em registros
Hospitais passaram antes por aqui. O prontuário eletrônico grava cada acesso, por segurança, e pesquisadores passaram a usar esse registro para estudar o trabalho clínico. Adam Rule e colegas revisaram 85 desses estudos. Só 19 conferiram a medida de alguma forma, e 9 o fizeram olhando as pessoas trabalhar, com exatidão variável [@rule2019]. Lemos o resumo. O número não prova que as medidas estavam erradas. Diz que quase ninguém tinha verificado.

Um artigo de 2026, ainda sem revisão por pares, explica por que a leitura engana. Cada linha pertence ao mesmo tempo ao trabalho de uma pessoa, à trajetória de um paciente, à ação de uma equipe e a um processo, e ler por um eixo só é parcial [@eberhard2026, p. 2]. A correção de Zuleide está no eixo dela e no eixo da máquina. Os autores tiram daí uma regra de governo: estudar processos e avaliar indivíduos são usos de natureza diferente, e o segundo é de alto risco e pede justificativa própria [@eberhard2026, p. 4].

É saúde, e não transporte, e o texto é um argumento, e não um experimento. Sobre o efeito do monitoramento em quem é monitorado há metanálises, discutidas em [aula:metricaspessoas].

::: exercicio Responda a Januário
Ele escreve: "Preciso da lista de correções por atendente até amanhã, a diretora já sabe". Você é Mirtes. Escreva a resposta em até sete frases.
:::
::: solucao
Uma versão: "Januário, dá para usar o registro de correções na apuração, e quero ajudar. A lista por atendente que fiz ontem engana: ela conta quem consertou, e não quem gravou o valor errado, então peço que não circule. Hoje consigo mandar as correções por máquina e por guichê, sem nome, com o valor de antes e o de depois. Para abrir nomes, preciso do caso que você quer apurar e do aval de quem cuida de dados pessoais, porque a captura foi autorizada para copiar saldos. Se você me passar datas e valores de 2025, separo esses eventos agora, para não se perderem no prazo de 90 dias. Aviso a diretora desses dois pontos, com você em cópia."

**Correção, de 0 a 5.** Reconhece que a apuração é legítima (1). Corrige o próprio erro, com o motivo, e pede que a lista pare (1). Entrega algo útil no prazo (1). Diz o que falta para abrir nomes, sem fingir que é impossível (1). Preserva a prova que o prazo apagaria (1). Zera quem manda a lista "só desta vez", e quem acusa Januário de perseguir alguém.
:::

**Um degrau acima.** Uma principal separa estado e movimento no primeiro desenho, e pergunta de cada coluna o que ela revela sobre quem trabalha. Quem dirige pode reconhecer a própria frase. Leonor, a diretora, tinha aprovado a captura com "peguem tudo, depois a gente vê para que serve". Pareceu prudência. Na prática, transferiu para uma técnica, um auditor e uma tarde de segunda-feira a decisão de vigiar uma equipe inteira. A pergunta que faltou na aprovação cabe em uma linha: *o que passaremos a saber que hoje não sabemos, e sobre quem?*

# agora
## O teste de cinco minutos, escrito
Antes de aprovar uma captura, rode estes seis gestos na origem, em uma tabela de teste com as **mesmas colunas** da verdadeira. Anote o que chegou ao destino.

| Gesto na origem | O que você quer ver | Defeito que ele revela |
|---|---|---|
| criar uma linha | todas as colunas, inclusive as calculadas | coluna que o tradutor não leva |
| mudar uma coluna pequena | as outras continuam como estavam | texto grande apagado ou trocado por marca |
| mudar a chave | a chave velha sumiu | linha fantasma |
| mudar duas vezes na mesma transação | os dois passos, ou só o último, conforme o combinado | estado confundido com movimento |
| apagar, e depois criar com a mesma chave | uma linha, a nova | lápide que barra a criação |
| duas sessões cruzadas, com queda do leitor entre elas | as duas mudanças | retomada pela posição errada |

A última linha é a única que pede duas janelas abertas, e é a que quase ninguém faz.

## Exercícios, da leitura à prova
::: exercicio 1. Leia o fluxo
Chegam, nesta ordem, com posição de mudança e de confirmação: cartão 5, saldo 20 (210, 230); cartão 6, saldo 90 (205, 240); cartão 5, saldo 25 (235, 250). O leitor cai depois do primeiro. Que posição ele deve ter guardado? O que se perde se guardou a da mudança? O estado final do cartão 5 corre risco?
:::
::: solucao
Deve ter guardado 230. Com 210, o filtro descarta a mudança do cartão 6, de posição 205, e o cartão 6 fica com o valor velho. O cartão 5 não corre risco: 235 é maior que 210 e que 230, e passa nos dois filtros. O erro cai em um cartão diferente do que estava sendo processado, e isso o torna difícil de achar.
:::

::: exercicio 2. Quanto log a mais?
O banco escreve 2 GB de log por hora, e metade vem de atualizações nas tabelas que você quer capturar. Use as razões medidas na aula para estimar o log por hora com identidade cheia nessas tabelas, e com gatilho. Por que a estimativa pode errar muito?
:::
::: solucao
As atualizações escrevem 1 GB. Com identidade cheia, $1 \cdot 1{,}5 = 1{,}5$, e o total vai a 2,5 GB. Com gatilho, $1 \cdot 2{,}4 = 2{,}4$, e o total vai a 3,4 GB. A razão depende da largura da linha, da presença de colunas grandes guardadas à parte, dos índices e da frequência com que o banco grava páginas inteiras no log. Meça no seu banco, em ambiente de teste, com linhas do tamanho real.
:::

::: exercicio 3. O total por linha de ônibus
O destino guarda somente o total de embarques por linha. Um evento muda um embarque da linha 10 para a linha 32, e traz só a linha nova. Mostre que o destino não consegue acertar **duas** linhas do painel. Que informação mínima resolve?
:::
::: solucao
Com o evento, o destino sabe que há um embarque na 32. Não sabe se ele já estava lá, com outra coluna mudada, nem de que linha saiu. Mundo A: veio da 10. Mundo B: veio da 41. Os totais guardados podem ser iguais nos dois, e a resposta certa é diferente. A informação mínima é a linha de ônibus **antiga** do embarque: subtrai um dela, soma um na nova. Se forem iguais, nada muda. A identidade cheia traz isso, e uma cópia dos embarques no destino também.
:::

::: exercicio 4. Prove o piso, e depois quebre-o
Um fluxo tem três faixas, com tudo aplicado até as posições 900, 870 e 400. Uma pessoa apaga lápides até a posição 870, "a mediana". Construa uma sequência que ressuscita um cartão. Qual é o piso correto? O que se ganha ao consertar a faixa parada?
:::
::: solucao
O cartão 8 está na terceira faixa: criado na 300, mudado na 500 e apagado na 600. A terceira faixa está em 400. Uma segunda cópia do canal, usada em uma retomada, já trouxe a exclusão de posição 600, e a lápide foi gravada. A limpeza até 870 a remove. Quando a faixa anda e entrega a mudança de posição 500, a chave está ausente. Se o programa segue só a regra comum, insere o cartão 8. Se ele ignora tudo até 870 em chaves ausentes, acerta este e erra outro: um cartão criado na 700 e ainda não entregue seria descartado para sempre.

O piso correto é o mínimo, 400. Consertar a faixa parada faz o piso saltar de 400 para perto de 870 e libera todas as lápides do intervalo. A faixa mais lenta decide quanto o destino precisa lembrar.
:::

::: exercicio 5. Uma ligação que nunca existiu
A origem tem pedidos e itens. Uma transação cria o pedido 7 e dois itens dele. As duas tabelas seguem por canais separados. O destino recusa item sem pedido. Dê duas soluções e o preço de cada uma. O que o identificador de transação ajuda a fazer?
:::
::: solucao
**Aceitar o item órfão** em uma área de espera, e juntá-lo quando o pedido chegar. O preço é decidir quanto esperar e o que fazer com quem nunca encontra par. **Aplicar por transação**: juntar os eventos pelo identificador e gravar todos de uma vez. O Debezium pode acrescentar a cada evento o identificador da transação e a ordem dele dentro dela [@debezium]. O preço é esperar a transação inteira, inclusive a que mudou um milhão de linhas.

Tirar a regra de integridade do destino também "resolve", e transfere a dúvida para quem consulta. Sobre cortes coerentes entre tabelas, veja [aula:htap].
:::

::: exercicio 6. Nível de qualificação: o hospital que quer tudo
Um hospital fictício quer capturar o banco de leitos. **Operação** precisa saber em um minuto que um leito vagou. **Finanças** quer o total de diárias do mês, sem diferença. **Qualidade** quer estudar quantas vezes uma alta é marcada e desfeita. **Pesquisa** pede "todos os eventos, para sempre". O banco é de um fornecedor, que permite a leitura do log e não permite mudar tabelas. Três das 40 tabelas não têm chave. O total de diárias é uma coluna calculada na leitura.

Escreva uma página: o que cada área recebe, o que é negado, que teste precede a entrega e qual fato mudaria o desenho.
:::
::: solucao
**Uma resposta defensável.** Operação recebe o estado de uma tabela, com filtro por posição e lápide. Finanças recebe o total calculado no destino, a partir das diárias copiadas, porque a coluna calculada não viaja; a conferência é com o fechamento do hospital, e não com a própria cópia. Qualidade recebe movimento de **uma** coluna, a situação da alta, sem identificar quem marcou. Pesquisa recebe um não com porta: diga a pergunta, e o prazo e as colunas saem dela.

As três tabelas sem chave ficam fora da publicação até o fornecedor criar uma chave, porque publicá-las pode impedir atualizações no hospital. Se a leitura do antes for necessária e o fornecedor recusar a identidade cheia, o antes sai da cópia no destino.

**Outra resposta defensável.** Para a operação, um aviso publicado pelo próprio sistema do fornecedor, se existir, no lugar do log. Fica mais estável quando o fornecedor muda as tabelas, e depende da boa vontade dele.

**Correção, de 0 a 10.** Separa estado e movimento por área (2). Percebe a coluna calculada e o lugar da conta (2). Trata as tabelas sem chave como risco para o hospital, e não para a análise (2). Limita o dado sobre quem marcou a alta, com finalidade escrita (2). Descreve o teste com exclusão, troca de chave e sessões cruzadas (1). Diz o fato que muda o desenho, por exemplo a troca de versão do banco pelo fornecedor (1).
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Que parte das mudanças de uma tabela dura menos do que o intervalo da carga diária, e portanto só existe no log?

**Dado.** Uma tabela sua, com autorização, durante quatro semanas: chave, posição, hora da confirmação e nome da coluna que mudou. Nada de valores nem de pessoas.

**Método.** Para cada mudança, calcule quanto tempo o valor durou até o próximo. Trace a distribuição inteira. Marque a fatia que durou menos que um minuto, uma hora e um dia.

**Ameaças.** Rotinas que gravam a linha sem mudar nada inflam a contagem: separe-as. Quatro semanas podem não ter um fechamento de trimestre. E a presença do estudo muda o comportamento, se a equipe souber que correções estão sendo contadas; avise que o estudo é sobre a tabela, e cumpra.

**O que mudaria sua opinião.** Se quase nada dura menos que um dia, uma carga diária com lista de chaves para achar exclusões entrega quase o mesmo, com uma peça a menos.

# lembrar
## O que está firme, o que foi medido e o que é escolha
- **Provado, com as hipóteses à vista.** Na mesma linha, a posição da mudança dá a ordem certa. Para retomar a leitura, só a posição da confirmação serve. Guardar o último evento de cada chave é suficiente para o estado. Quem esquece a exclusão não consegue acertar sempre. Um total sozinho não se mantém sem o valor de antes.
- **Medido por nós, em PostgreSQL 18.7.** A ordem de entrega andou para trás na posição. Uma tabela sem chave parou de aceitar atualizações quando foi publicada. A coluna calculada na leitura chegou vazia. A identidade cheia escreveu 1,5 vez o log; o gatilho, 2,4 vezes. O manual citado é o da versão 19, que saiu em novembro de 2026.
- **Escolha.** Que tabelas entram, estado ou movimento, por quanto tempo, e quem pode ver o caminho.

Até onde lemos: das 18 obras desta aula, 4 foram lidas só no resumo, a de 2000 sobre os quatro caminhos, a de 1995 sobre visões com repetição, a da Snowflake e a revisão sobre registros de acesso. A nota de cada uma diz isso.

## O debate: ler o log ou pedir à aplicação
::: debate A quem pertence o que está no log?
**Ler o log.** Ninguém precisa mudar o sistema de origem, e nada escapa: a correção feita à mão no banco também aparece. É o argumento de quem herdou um sistema que não pode alterar.

**Pedir à aplicação.** O log expõe nomes de colunas, valores do meio e decisões internas. Quando a equipe de origem renomeia uma coluna, quebra algo que nunca soube que existia. A dissertação do Porto mostra os dois lados no mesmo caso: a leitura do log eliminou a espera, e as 26 tabelas copiadas viraram dependência [@leite2024, p. 44-45]. A Op-Delta, de 2000, já apostava em capturar a operação, mais perto da intenção [@ram2000].

As duas posições concordam em algo que o desenho costuma esquecer: a equipe dona do banco precisa **saber** que é lida. O pedido por escrito é [aula:confirmarorigem]; a forma de publicar o combinado, [aula:contrato].
:::

## Problemas em aberto
::: aberto Uma visão que se mantém sozinha, para qualquer consulta
Budiu e colegas mostram como transformar uma consulta qualquer, dentro de uma linguagem rica, em outra que trabalha só com as mudanças [@budiu2022, p. 1-2]. O custo não some: junções pedem guardar um volume de dados proporcional às tabelas [@budiu2022, p. 2]. **Pergunta:** quais painéis da sua empresa cabem em um estado pequeno? **Método:** classifique as consultas mais usadas em lineares, com junção e com máximo, e meça o estado de cada uma. **Ameaça:** consulta usada pouco pode ser a do fechamento do ano. **Mudaria a conclusão:** se quase todas forem somas e contagens, a cópia por mudanças ganha com folga.
:::
::: aberto Medidas sobre pessoas tiradas de registros de máquina
A revisão dos 85 estudos encontrou poucas medidas conferidas por observação [@rule2019], e o texto de 2026 pede testes em vários lugares antes de comparar [@eberhard2026, p. 3-4]. **Pergunta:** quem o seu registro nomeia, quem fez, quem consertou ou quem estava com a sessão aberta? **Método:** sorteie 50 eventos e pergunte às pessoas envolvidas. **Ameaça:** a memória falha depois de poucos dias, e quem responde pode se sentir em julgamento. **Mudaria a conclusão:** concordância alta e estável, verificada por alguém de fora da área.
:::

## Para a segunda-feira
1. O nosso leitor retoma por qual posição, a da mudança ou a da confirmação?
2. Quais tabelas publicadas não têm chave?
3. Que colunas são calculadas, e o que chegou delas depois de uma **alteração**?
4. Quanto tempo uma lápide dura, e que alarme avisa quando esse prazo deixa de ser seguro?
5. O que o fluxo passou a saber sobre quem trabalha aqui, e quem decidiu isso?

Para continuar, leia o texto de Johnson e Thomas, que tem dez páginas e contém metade desta aula. Depois abra duas sessões em um banco de teste, cruze duas transações e veja a posição andar para trás. A aula [aula:connect] leva esse fluxo até o Kafka, e [aula:backfill] mostra o que fazer quando ele errou por uma semana inteira.
