# ideia
## O encaixe é um contrato em que o fornecedor escolheu a pergunta
A primeira passada mostrou um lugar marcado, uma lista de dados e uma resposta. Isso já é um contrato, só que curto demais para trabalhar com ele. Quando algo dá errado, a discussão é sempre sobre o que ninguém escreveu.

::: definicao Ponto de extensão, em cinco cláusulas
Um **ponto de extensão** é um acordo entre uma rotina e um código que ela não conhece, com cinco partes: (1) o **momento** em que a rotina pergunta; (2) a **lista** que ela entrega, com posição, tipo e significado; (3) a **resposta** que ela aceita e o que faz com cada valor; (4) o que ela faz **se ninguém responder**; (5) o que ela faz **se a resposta falhar**. (Formulação desta aula.)
:::

O material público da TOTVS para quem escreve pontos de entrada pede as três primeiras por escrito: o momento do disparo, a posição e o tipo de cada item de `PARAMIXB`, e o efeito do retorno [@totvspe; @totvspelista]. A quarta está resolvida pelo desenho: a rotina pergunta por `ExistBlock` e, se não houver função com aquele nome no repositório compilado, segue sozinha [@totvspe]. A quinta fica com você, e a parte Veja rodar mostra que ela é a mais cara das cinco.

A ideia de contrato entre duas rotinas vem de Bertrand Meyer: cada lado espera um ganho e aceita um dever, e nenhuma exigência pode ficar escondida do outro [@meyer1992, p. 41-42]. As cláusulas quatro e cinco são as que costumam ficar escondidas. O detalhe novo é quem chama quem. Em uma biblioteca, você chama o código dos outros. Em um ponto de extensão, o código dos outros chama o seu, no momento que ele escolheu, com os dados que ele escolheu. Você não controla a pergunta. A arquitetura desse estilo, com núcleo e peças encaixadas, está em [aula:microkernel]; aqui interessa a ligação de uma peça só.

## O que o Protheus chama de extensão são três coisas
A palavra "customização" cobre caminhos com preços diferentes.

| Caminho | Quem decide o momento | O que quebra na atualização |
|---|---|---|
| Ponto de entrada | A rotina padrão | Se o ponto sair, mudar de lista ou de lugar |
| Serviço REST em TLPP | Quem chama de fora | Se a rotina que ele chama por dentro mudar |
| Cópia alterada da rotina | Você | Tudo o que o fornecedor mudou no original |

Lars Brehm, Armin Heinzl e Lynne Markus argumentaram em 2001 que pacotes de ERP não cabem na divisão entre "pronto" e "sob medida". Há um leque de adaptações entre configurar e modificar o código, com consequências para o risco da implantação e para a dificuldade de atualizar [@brehm2001]. Ben Light estudou dois casos em que modificar trouxe ganho real, com o alerta de pesar o efeito na manutenção futura [@light2001]. A escolha entre os caminhos, com a conta dos anos, é a aula [aula:nucleo]. Esta começa depois dela: você decidiu usar o encaixe e o serviço. O que precisa estar certo para que a decisão valha?

## Onde a documentação confirma, e onde ela muda de assunto
O TLPP publica um endereço com uma anotação sobre a função, como `@Post`, e entrega à função um objeto `oRest` para ler o pedido e montar a resposta [@totvsrest]. A documentação do servidor deixa uma distinção que evita um engano comum: o código de status escrito na anotação serve só para documentar, e o código que o cliente recebe depende do que o programa define em `oRest` [@totvsrestavisos]. O contrato publicado e o comportamento são **duas coisas**, e nada as mantém iguais além de um teste.

# imagine
## A convidada acerta na marca e esconde o que acontece quando ela desmaia
**Onde acerta.** O texto da peça não muda de cidade para cidade. A convidada só precisa conhecer a sua página. Se ela não vier, o espetáculo segue.

**Onde engana.** No palco, a plateia percebe quando a convidada diz a fala errada. Em um ponto de entrada, uma resposta do tipo errado pode ser ignorada em silêncio, como avisa a própria TOTVS [@totvspeproblemas]. A peça continua, e ninguém no teatro sabe que a fala não valeu.

**O que esconde.** Há uma terceira situação entre vir e faltar: a convidada entra, começa a falar e passa mal. O elenco segue como se ela tivesse dito sim? Para tudo? A folha impressa não diz. A companhia descobre a resposta na noite em que acontece, a não ser que alguém tenha combinado antes.

# preveja
## A intuição confere a regra e esquece o caminho até ela
Diante do programa da primeira passada, quem erra costuma procurar o defeito na comparação com 5000. É onde está a regra de negócio, e é a parte que alguém leu com cuidado. As falhas de verdade moram em volta: o tipo que voltou, a posição que mudou, a função que não foi compilada naquele ambiente.

A página de problemas da TOTVS é uma boa lista do que dá errado na prática, e nenhum item dela é "a regra estava errada". Os que ela traz: a função não dispara, porque o nome tem um prefixo a mais ou não está no repositório compilado; a lista vem vazia, porque nem todo ponto entrega dados; um erro dentro da extensão sobe e derruba a operação padrão inteira; o retorno de tipo errado é ignorado; funciona em um ambiente e não em outro, por versão ou por módulo; uma janela aberta no meio de uma gravação trava ou derruba [@totvspeproblemas].

Guarde a ordem dessa lista para o próximo chamado. Antes de ler a regra, responda: ela **rodou**? Uma linha de registro no começo da função, com a versão e a quantidade de itens recebidos, separa metade dos casos em um minuto.

## Preveja quem levou a culpa
O programa abaixo põe um vigia entre a rotina e a extensão. Ele confere a lista na ida e o tipo na volta. Antes de rodar, diga quais das quatro chamadas ele acusa e qual das duas partes ele culpa.

```python rodar
def chamar(ponto, paramixb, espera=(str, float), devolve=bool):
    tipos = tuple(type(x) for x in paramixb)
    if tipos != espera:
        return "culpa da rotina: mudou a lista"
    resposta = ponto(paramixb)
    if type(resposta) is not devolve:
        return "culpa da extensão: tipo do retorno"
    return "segue" if resposta else "recusa"


def limite(p):
    return p[1] <= 5000


def texto(p):
    return "não" if p[1] > 5000 else "sim"


print("combinado       ", chamar(limite, ["000001", 9000.0]))
print("devolveu texto  ", chamar(texto, ["000001", 9000.0]))
print("trocou a ordem  ", chamar(limite, [9000.0, "000001"]))
print("mandou desconto ", chamar(limite, ["000001", 10.0]))
```

A quarta linha é a que ninguém prevê. A rotina mandou o desconto no lugar do valor. Os dois são números. O vigia não acha nada errado, a regra compara 10 com 5000 e aprova. **Conferir tipos pega a troca de um texto por um número, e não a troca de um número por outro.** Para essa, só serve um caso de teste com valores conhecidos, que passe pela rotina de verdade.

# rodar
## Quem monta a resposta "não sei" decide a política da empresa
O que acontece quando a regra não consegue responder? Digamos que o limite dependa de um serviço de crédito, e o serviço caiu. O programa testa as duas escolhas possíveis com um pedido pequeno e um grande.

```python rodar
credito_no_ar = True


def limite(paramixb):
    if not credito_no_ar:
        raise ConnectionError("serviço de crédito fora do ar")
    return paramixb[1] <= 5000


def consultar(ponto, paramixb, se_falhar):
    try:
        return ponto(paramixb)
    except Exception as erro:
        print("   registrado:", erro)
        return se_falhar


for no_ar in (True, False):
    credito_no_ar = no_ar
    for politica, padrao in (("abre", True), ("fecha", False)):
        r = [consultar(limite, ["000001", v], padrao) for v in (800, 9000)]
        print(f"no ar={no_ar} falha {politica}:", *r)
```

Com o serviço no ar, as duas escolhas são idênticas. Nenhum teste feito em um dia normal as separa. Com o serviço fora, a política que **abre** aprova o pedido de 9000, e a que **fecha** recusa o de 800.

```svg alt="Com o serviço no ar, 800 grava e 9000 é recusado; fora do ar, abrir grava os dois e fechar recusa os dois" legenda="Leia uma linha por vez. A caixa tracejada é o erro de cada política: abrir aprova o pedido grande, fechar barra o pequeno."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><g font-size="16" fill="#a9b7c6" text-anchor="middle"><text x="212" y="28">pedido 800</text><text x="328" y="28">pedido 9000</text></g><text x="14" y="73" font-size="15" fill="#e6edf3">serviço no ar</text><rect x="158" y="42" width="108" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="212" y="73" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">grava</text><rect x="274" y="42" width="108" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="328" y="73" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">recusa</text><text x="14" y="135" font-size="15" fill="#e6edf3">fora do ar, abre</text><rect x="158" y="104" width="108" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="212" y="135" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">grava</text><rect x="274" y="104" width="108" height="50" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 4"/><text x="328" y="135" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">grava</text><text x="14" y="197" font-size="15" fill="#e6edf3">fora do ar, fecha</text><rect x="158" y="166" width="108" height="50" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 4"/><text x="212" y="197" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">recusa</text><rect x="274" y="166" width="108" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="328" y="197" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">recusa</text></svg>
```

O modelo público da TOTVS para ponto de entrada escolhe abrir. A variável de retorno nasce verdadeira, a função devolve verdadeiro se a lista não vier como esperado, e o tratamento de erro registra a falha e devolve verdadeiro de novo [@totvspemodelo]. A orientação chama isso de padrão seguro e explica o sentido da palavra: não bloquear a rotina padrão [@totvspe].

Em segurança, a mesma expressão quer dizer o contrário. Jerome Saltzer e Michael Schroeder escreveram em 1975 que o padrão seguro é **não dar** acesso, e deram a razão prática: um defeito em um mecanismo que concede permissão tende a falhar recusando, o que logo se percebe; um defeito em um mecanismo que recusa tende a falhar liberando, o que pode passar despercebido no uso normal [@saltzer1975, seção I.A.3].

As duas orientações têm razão em perguntas diferentes. Um ponto que acrescenta um botão na tela deve abrir: travar o faturamento por causa de um botão é absurdo. Um ponto que **autoriza** gasto é um mecanismo de permissão, e abrir em silêncio apaga o controle. O erro está em copiar o modelo sem ler a quinta cláusula. O trecho em TLPP desenhado na primeira passada faz isso: `lOk` nasce `.T.`, e, sem a lista, o pedido de 9000 passa. Para um limite de crédito, troque o ponto de partida.

E há uma incoerência útil de notar dentro do próprio produto. Na função que valida o usuário do servidor REST, qualquer retorno que não seja verdadeiro é tratado como negativa, e a documentação explica que é uma proteção contra defeito [@totvsauth]. Mesma linguagem, mesmo tipo de erro, decisão oposta. Quem fez as duas escolheu conforme o risco de cada lugar. Faça o mesmo.

::: teorema Quando vale abrir
Durante uma queda, seja $q$ a fração dos pedidos que a regra teria recusado, $L$ a perda média de aprovar um deles e $B$ a perda média de barrar um pedido que seria aceito. Sem outra alternativa, abrir custa menos que fechar quando
$$ \frac{q}{1-q} < \frac{B}{L} $$
:::
::: demonstracao
Por pedido, abrir custa em média $qL$, porque só os que a regra recusaria causam perda. Fechar custa $(1-q)B$, porque só os bons fazem falta. A condição $qL < (1-q)B$ dividida por $(1-q)L$, que é positivo, dá o resultado. $\square$
:::

Com números inventados: 2% dos pedidos passam do limite, cada um traz em média R\$ 900 de perda, e barrar um pedido bom custa R\$ 60 em retrabalho e desistência. Abrir custa $0{,}02 \times 900 = 18$ por pedido. Fechar custa $0{,}98 \times 60 = 58{,}80$. Vale abrir. Se a perda média for de R\$ 5.000, abrir custa 100, e vale fechar. A conta pertence a quem responde pelo crédito. O papel de quem programa é levar a pergunta antes do dia da queda.

A saída que quase sempre ganha das duas não está em nenhuma delas. Um booleano só sabe dizer sim e não. O serviço em volta sabe dizer **ainda não**: guardar o pedido como pendente, ou responder 503, que significa uma incapacidade temporária e pode levar um cabeçalho com o tempo sugerido para tentar de novo [@rfc9110, seção 15.6.4]. Se o tipo do ponto não comporta o "não sei", a dúvida precisa ser resolvida antes da rotina, e não dentro dela.

## A extensão mora dentro da gravação dos outros
Alguns pontos rodam **no meio de uma transação**, antes ou depois de gravar. A orientação da TOTVS proíbe abrir janela ali, porque trava ou derruba [@totvspeproblemas]. O motivo é geral: a transação segura linhas do banco, e quem segura faz os outros esperarem. Uma chamada de rede dentro do ponto tem o mesmo efeito, sem janela nenhuma à vista.

::: teorema O teto de quem usa a mesma linha
Se toda gravação precisa da mesma linha, como a de um contador ou a do saldo de um produto, e a mantém presa por $S$ segundos, o sistema não passa de $1/S$ gravações por segundo.
:::
::: demonstracao
Os intervalos em que a linha está presa não se sobrepõem, porque só uma transação a tem por vez. Em um período de $T$ segundos cabem no máximo $T/S$ intervalos inteiros, mais dois incompletos nas pontas. Dividindo por $T$ e deixando $T$ crescer, a taxa não passa de $1/S$. $\square$
:::

Com 20 milésimos de segundo por gravação, o teto é de 50 por segundo. Uma consulta de crédito que leva 300 milésimos, feita dentro do ponto, muda $S$ para 0,32 e o teto para 3,1. A regra parece rápida para quem a testa sozinha. O preço aparece na fila do balcão, no dia de movimento.

O segundo efeito não é de tempo. O que a extensão faz **fora do banco** não volta atrás.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:", isolation_level=None)
banco.execute("CREATE TABLE pedidos (numero, valor)")
banco.execute("CREATE TABLE avisos (numero)")
enviados = []


def gravar(numero, valor, ponto):
    banco.execute("BEGIN")
    banco.execute("INSERT INTO pedidos VALUES (?, ?)", (numero, valor))
    ponto(numero)
    if valor > 5000:
        banco.execute("ROLLBACK")
    else:
        banco.execute("COMMIT")


def manda_na_hora(numero):
    enviados.append(numero)


def anota_na_mesma_transacao(numero):
    banco.execute("INSERT INTO avisos VALUES (?)", (numero,))


for ponto in (manda_na_hora, anota_na_mesma_transacao):
    banco.execute("DELETE FROM pedidos")
    gravar("000123", 800, ponto)
    gravar("000124", 9000, ponto)

lista = "SELECT numero FROM {} ORDER BY numero"
print("pedidos: ", banco.execute(lista.format("pedidos")).fetchall())
print("enviados:", enviados)
print("anotados:", banco.execute(lista.format("avisos")).fetchall())
```

O pedido 000124 foi desfeito, e o aviso dele já tinha saído. Uma loja recebeu a confirmação de um pedido que não existe. A versão que anota o aviso em uma tabela, na mesma transação, some junto com o pedido. Outro processo lê a tabela depois e envia. É o padrão da aula [aula:outbox]. Aqui fica a regra curta: **dentro do ponto, só fale com o banco da própria transação.**

# linhas
## Atribuir a culpa certa economiza a semana
O vigia da parte Preveja usa uma ideia com nome. Robert Findler e Matthias Felleisen partem do caso simples: se o argumento está fora do combinado, a culpa é de quem chamou; se o resultado está fora, a culpa é da função [@findler2002, relatório, p. 1]. O trabalho deles é o caso difícil, em que se passa uma **função** como argumento e o defeito só aparece muito depois, longe do lugar onde o contrato foi firmado.

É a sua situação. Você entrega uma função ao Protheus. A rotina a chama meses depois, em uma tela que você não abriu. Quando o limite "não funciona", três pessoas têm uma explicação: a de TLPP acha que a atualização mudou a lista, o fornecedor acha que a customização está errada, e a consultoria acha que ninguém testou. O vigia responde com uma linha de registro: que lista chegou, que resposta saiu, quem saiu do combinado.

Ponha isso na própria função, em toda extensão que decide algo. São três conferências: a lista existe e tem o tamanho esperado; cada posição usada tem o tipo esperado; o retorno é do tipo combinado. O modelo da TOTVS já traz a primeira [@totvspemodelo]. E registre a **versão** da sua extensão, porque a pergunta "qual código estava rodando na terça?" vai chegar.

::: limite O que um vigia não vê
Ele não sabe se a posição 2 é valor ou desconto quando as duas são números. Não protege da extensão que nunca foi chamada, porque o silêncio não gera registro. E o próprio vigia roda dentro da extensão: se o ambiente está errado, ele também está.
:::

O isolamento de verdade seria outro. Michael Swift, Brian Bershad e Henry Levy construíram uma camada que isola extensões do núcleo do Linux. Em 2000 testes com falhas injetadas, ela recuperou o sistema de 99% das falhas que o derrubavam [@swift2003]. Um ponto de entrada não tem camada assim: a TOTVS avisa que um erro não tratado dentro dele pode abortar a operação inteira [@totvspeproblemas]. O tratamento de erro que você escreve é a única parede.

## Os códigos de resposta dizem de quem é a vez de agir
A primeira passada separou o 400, "conserte o envio", do 422, "o envio está certo e a regra recusou". A norma do HTTP dá o fundamento: o 422 cabe quando o servidor entende o formato, a sintaxe está correta, e mesmo assim não consegue processar as instruções [@rfc9110, seção 15.5.21].

| Situação | Código | Quem age, e como |
|---|---|---|
| Falta um campo | 400 | Quem programou a loja corrige |
| Sem credencial, ou sem direito | 401, 403 | Quem administra o acesso |
| Método que o endereço não aceita | 405 | Quem programou a loja; a resposta **precisa** listar os aceitos em `Allow` |
| Regra recusou | 422 | Uma pessoa: vendedora ou cliente |
| Regra não pôde responder | 503 | Ninguém ainda; a loja tenta de novo |
| Defeito no serviço | 500 | A equipe do ERP |

A linha do 405 corrige uma falta da primeira passada: a norma obriga o servidor a mandar o cabeçalho `Allow` com os métodos aceitos [@rfc9110, seção 15.5.6], e a solução do desafio devolve só o código e a mensagem.

Agora compare com o que se publica. O contrato aberto da TOTVS para implantar pedido de venda, `OrdersPublic`, declara para o `POST` duas respostas: 200 e 500 [@ttalkpedidos]. Quem integra lendo só o contrato não sabe como distinguir "o cliente passou do limite" de "o servidor quebrou". E repare no campo de produto: ele aponta o **Datasul**, e não o Protheus. A primeira passada mandou procurar uma API pronta antes de escrever a sua. A busca só termina quando você confirma para **qual produto** o contrato foi escrito e se ele está instalado no seu ambiente.

O corpo do erro também se combina. O modelo da TOTVS tem código, mensagem para a pessoa e um campo descrito como mensagem técnica mais detalhada [@ttalktipos]. O modelo da IETF tem título, detalhe e tipo, e recomenda que o detalhe ajude quem chamou a corrigir o problema, em vez de trazer informação de depuração [@rfc9457, seção 3.1.4]. Os dois servem. O cuidado está no conteúdo. Os exemplos públicos de serviço em TLPP devolvem ao cliente a descrição do erro interno [@totvsrestmodelo], enquanto a lista de conferência do mesmo material pede que não haja dado sensível na mensagem [@totvsrest]. A documentação do servidor mostra o caminho melhor: um código de rastreio para o cliente e o erro real no registro interno [@totvserro]. Siga esse.

## Repetir sem duplicar exige guardar a pergunta junto da resposta
A primeira passada terminou com uma dívida: a proteção contra o mesmo pedido enviado duas vezes. Por que ela é necessária? A loja envia, o ERP grava, e a conexão cai antes da resposta. A loja não sabe se gravou. A norma diz que um cliente não deve repetir sozinho um método que não seja idempotente, a menos que tenha como saber que a repetição é segura [@rfc9110, seção 9.2.2]. `POST` não é. Cabe ao contrato tornar a repetição segura.

A solução usual é uma chave escolhida por quem envia. Um rascunho da IETF padroniza o cabeçalho `Idempotency-Key`; em 30 de dezembro de 2026 ele está na versão 09, ainda em elaboração. Ele sugere 422 quando a chave volta com outro conteúdo e 409 quando a primeira tentativa ainda está em andamento [@idempotencia2026, p. 6-7].

```python rodar
import hashlib
import json
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE envios (chave TEXT PRIMARY KEY, marca, numero)")
pedidos = []


def criar(chave, corpo):
    texto = json.dumps(corpo, sort_keys=True)
    marca = hashlib.sha256(texto.encode()).hexdigest()
    with banco:
        velho = banco.execute(
            "SELECT marca, numero FROM envios WHERE chave = ?",
            (chave,),
        ).fetchone()
        if velho and velho[0] != marca:
            return 422, "chave usada com outro corpo"
        if velho:
            return 201, velho[1]
        numero = f"{len(pedidos) + 1:06}"
        pedidos.append(corpo)
        banco.execute(
            "INSERT INTO envios VALUES (?, ?, ?)",
            (chave, marca, numero),
        )
    return 201, numero


print(criar("a1", {"cliente": "000001", "valor": 800}))
print(criar("a1", {"valor": 800, "cliente": "000001"}))
print(criar("a1", {"cliente": "000001", "valor": 900}))
print(criar("b2", {"cliente": "000001", "valor": 800}))
print("pedidos gravados:", len(pedidos))
```

Três detalhes sustentam o resultado. A chave é guardada **na mesma transação** que grava o pedido: se fosse depois, a queda entre os dois criaria o segundo pedido. A marca do conteúdo é calculada com os campos em ordem fixa, e por isso a segunda chamada, com os campos trocados, é reconhecida como igual. E a terceira chamada falha com barulho: responder 201 com o pedido antigo faria a loja acreditar que vendeu 900.

O programa atende uma chamada por vez, então o 409 não aparece. Em um serviço com várias chamadas simultâneas, a chave única da tabela é quem impede as duas de passar, como mostra [aula:corrida]. A última chamada mostra o limite da ideia: outra chave com o mesmo conteúdo é **outro pedido**. A cliente que quer duas caixas iguais tem esse direito. Decidir o que é repetição é do negócio, e a chave só transporta a decisão. A aula [aula:umpedido] segue um pedido por todos os controles.

## Um contrato publicado muda em uma direção
Quando a loja já usa o serviço, que mudanças são seguras? A resposta depende do lado.

```python rodar
ANTES = {
    "pede": {"cliente": "obrigatório", "valor": "obrigatório"},
    "devolve": {"numero", "situacao"},
}
DEPOIS = {
    "pede": {
        "cliente": "obrigatório",
        "valor": "obrigatório",
        "canal": "obrigatório",
        "obs": "opcional",
    },
    "devolve": {"numero", "situacao_atual"},
}


def comparar(antes, depois):
    for campo, tipo in depois["pede"].items():
        if campo not in antes["pede"]:
            quebra = tipo == "obrigatório"
            yield campo, f"pedido novo, {tipo}", quebra
    for campo in sorted(antes["devolve"] - depois["devolve"]):
        yield campo, "sumiu da resposta", True
    for campo in sorted(depois["devolve"] - antes["devolve"]):
        yield campo, "novo na resposta", False


for campo, o_que, quebra in comparar(ANTES, DEPOIS):
    print(f"{campo:<15} {o_que:<25} {'QUEBRA' if quebra else 'ok'}")
```

A assimetria tem uma razão. No **pedido**, quem manda é a loja: exigir um campo a mais recusa todas as lojas antigas. Na **resposta**, quem manda é o ERP: tirar um campo quebra quem o lia, e acrescentar não incomoda, se a loja ignora o que não conhece. Pedir menos e devolver mais é seguro; pedir mais e devolver menos quebra. A aula [aula:versaoapi] desenvolve isso, e [aula:expandir] mostra como atravessar a mudança com as duas versões no ar.

```svg alt="No pedido, exigir menos é seguro e exigir mais quebra; na resposta, devolver mais é seguro e devolver menos quebra" legenda="Siga a seta. Quem recebe dita o que é seguro: o serviço recebe o pedido, a loja recebe a resposta."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="16" width="86" height="230" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="55" y="137" font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle">Loja</text><rect x="302" y="16" width="86" height="230" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="345" y="137" font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle">Serviço</text><path d="M100 48H288" stroke="#94a3b8" stroke-width="2.5"/><path d="M300 48l-12-6v12z" fill="#94a3b8"/><path d="M300 160H112" stroke="#94a3b8" stroke-width="2.5"/><path d="M100 160l12-6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 48H288"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 160H112"/></circle><g text-anchor="middle"><text x="200" y="36" font-size="16" font-weight="700" fill="#e6edf3">pedido</text><text x="200" y="78" font-size="16" fill="#34d399">exigir menos: seguro</text><text x="200" y="104" font-size="16" fill="#fb8b8b">exigir mais: quebra</text><text x="200" y="148" font-size="16" font-weight="700" fill="#e6edf3">resposta</text><text x="200" y="190" font-size="16" fill="#34d399">devolver mais: seguro</text><text x="200" y="216" font-size="16" fill="#fb8b8b">devolver menos: quebra</text></g></svg>
```

O programa só enxerga a forma. Alexander Lercher e colegas entrevistaram 17 pessoas de 11 empresas sobre a evolução de APIs entre serviços. Todas consideravam que apagar ou renomear quebra. Só 5 mencionaram as mudanças de **comportamento**, como trocar o fuso horário de uma data, entre as que quebram [@lercher2024, versão do arXiv, p. 7]. No nosso serviço, baixar o limite de 5000 para 3000 não muda uma vírgula do contrato e recusa pedidos que ontem passavam.

::: experimento O que 17 versões públicas de um contrato mostram
A TOTVS publica no GitHub os esquemas da sua mensagem padronizada de pedido. É a mensagem trocada entre produtos, e não o serviço REST desta aula. Em 30 de dezembro de 2026, comparamos as 17 versões ali disponíveis, da 2.000 à 4.009 [@ttalkorder], cada uma com a anterior, contando os campos que entram e os que saem.

| Passagem | Quantas | O que aconteceu |
|---|---|---|
| Dentro da mesma versão maior | 14 | 12 só acrescentaram campos |
| 3.002 para 3.003 | uma delas | `Status` deixou de ser texto e virou objeto |
| 3.003 para 3.004 | outra | a estrutura foi reorganizada, e 63 caminhos mudaram de lugar |
| De 2.000 para 3.000 | 1 | um caminho saiu e 12 entraram |
| De 3.007 para 4.000 | 1 | 74 caminhos saíram e 68 entraram |

A disciplina existe: quase toda versão menor só acrescenta, e a grande ruptura ganhou número novo. E a disciplina falha, em 2 de 14. Na 4.003, a comparação ainda acusa dois campos novos que já nascem marcados como obrigatórios para o Protheus, o que pode quebrar quem envia. **Limites:** é a contagem de um programa da aula sobre os arquivos publicados, sem saber que versões foram instaladas em clientes, nem se alguém sofreu com as mudanças.
:::

Jerin Yasmin, Yuan Tian e Jinqiu Yang mediram o quadro geral. Entre 251 versões de APIs REST que quebraram a anterior, 87,3% não tinham avisado nada na versão anterior sobre algo que seria descontinuado [@yasmin2020, p. 2, 5]. O leitor de contratos otimista supõe que será avisado. Teste como quem não será.

## Cinco testes que atravessam a atualização
A extensão sobrevive à versão nova quando alguém confere que o encaixe continua igual. A TOTVS distribui um motor de testes para TLPP e AdvPL, o PROBAT, com funções que chamam um endereço REST e devolvem cabeçalho, corpo e código para comparar [@totvsprobat]. Confirme se o seu ambiente o tem: a documentação diz a partir de que versão ele vem no pacote. A ferramenta importa menos que a lista.

| Teste | O que ele prova | O defeito que só ele pega |
|---|---|---|
| Pedido no limite e um real acima, pela rotina de verdade | A regra está ligada | A função não foi compilada neste ambiente |
| Cliente e valor conhecidos conferidos no registro | As posições da lista significam o mesmo | Desconto no lugar do valor |
| Regra que falha de propósito | A quinta cláusula é a combinada | Aprovação silenciosa na queda |
| Mesma chave enviada duas vezes | A repetição é segura | Pedido em dobro |
| Resposta comparada com o contrato publicado | Contrato e comportamento batem | Campo que mudou de nome só no código |

O primeiro é o mais esquecido e o mais valioso. Um teste que chama a sua função diretamente passa mesmo quando a rotina padrão nunca a chama. Escreva-o de fora para dentro.

# quebre
## O exemplo do fornecedor pula a rotina que esta aula manda usar
O modelo público da TOTVS para um `POST` de clientes trava a tabela, preenche os campos e grava direto nela [@totvsrestmodelo]. É um bom exemplo de **como** o TLPP escreve um serviço. Como modelo de integração, ele contradiz o conselho da primeira passada, que é chamar a rotina padrão. O texto do mesmo repositório recomenda a gravação por área de trabalho para operações comuns e avisa que o comando SQL direto passa por fora das validações e dos gatilhos do dicionário [@totvsquery]. Não achamos nessas páginas a afirmação de que preencher os campos em TLPP executa as validações da **tela** de clientes. Pergunte ao fornecedor, para cada tabela, qual é a rotina automática suportada, e trate o exemplo como exemplo.

O repositório diz isso de si mesmo: foi feito para assistentes de inteligência artificial, não garante a qualidade final do código e pede curadoria humana [@totvsrepo]. Um assistente que leu esse modelo vai escrever serviços que gravam direto na tabela, com boa aparência e testes verdes. A revisão precisa perguntar o que nenhum teste gerado junto com o código pergunta: **por qual porta este pedido entrou no ERP?**

## A senha no endereço
A documentação do servidor REST mostra dois esquemas de autenticação. No segundo, chamado OAuth2, a pessoa pede um token enviando usuário e senha na **própria URL**, por `GET` [@totvsauth]. Dois problemas, e nenhum é do TLPP em particular.

O primeiro é o tipo de concessão. A norma de 2012 previa a troca direta de usuário e senha por um token [@rfc6749, seção 4.3]. A recomendação de segurança publicada em 2025 diz que ela **não deve ser usada**: expõe a credencial da pessoa ao programa cliente, aumenta os lugares por onde a senha pode vazar e não combina com autenticação em dois passos [@rfc9700, seção 2.4]. O segundo é o lugar. Endereços ficam em registros de servidores, de intermediários e em históricos, coisa que o corpo de uma requisição não costuma fazer. Esta última frase é da aula.

O que fazer com um produto que oferece isso? Verifique primeiro o que a sua versão tem: a página se declara documentação de apoio, e o que vale é a referência oficial. Se o esquema for esse mesmo, ponha um intermediário na frente, com o fluxo recomendado, e deixe o servidor do ERP alcançável só por ele. Use uma conta técnica por sistema, com direito só ao que o serviço faz. A diferença entre identificar e autorizar está em [aula:oauth].

## O que a alteração direta cobra, medido em um ERP brasileiro
A opção recusada na primeira passada foi copiar e alterar a rotina. Há um retrato raro do que isso vira. Em 2015, na dissertação de mestrado na Universidade Federal de Sergipe, Lidiany Santos catalogou as alterações que a equipe da universidade tinha feito em **um módulo** do sistema integrado de gestão acadêmica: 311 variações, de 24 tipos [@santos2015, p. 109-110].

Os detalhes valem mais que o total. Um único pedido, permitir que docentes de fora usassem o módulo, exigiu mudar 87 pontos do código [@santos2015, p. 107]. As alterações eram marcadas com uma etiqueta no comentário, para serem reencontradas na atualização. Algumas vinham sem o número da tarefa, e uma tinha a etiqueta escrita errado, o que a tornava invisível para a busca [@santos2015, p. 105-107].

Santos tirou 310 das 311 alterações do código original e as reescreveu como extensões, com uma técnica que intercepta chamadas. Depois atualizou o módulo. Surgiram seis erros. Quatro foram corrigidos; um exigia resolver um conflito de projeto, e o outro vinha de duas classes que **deixaram de existir** na versão nova [@santos2015, p. 112-113]. A extensão ficou mais barata de reaplicar e continuou dependendo do que o fornecedor resolveu apagar. Das onze pessoas da equipe que responderam ao questionário, nove não tinham experiência com a técnica [@santos2015, p. 118]. É um caso só, em um módulo, e a autora diz que não generaliza.

Fernando Luizão, em dissertação na Universidade Estadual de Londrina, partiu do mesmo incômodo em um ERP na web: a equipe copiava o original e alterava, e as versões se multiplicavam. Ele separou as customizações em módulos com regra de precedência e relatou menos versões e código do cliente isolado do original, ao custo de aprender a nova estrutura [@luizao2011, p. 104]. Os dois trabalhos apontam para o mesmo lugar que o ponto de entrada. E mostram a conta que ele não elimina: alguém precisa **conhecer** o encaixe.

## "Libera só esse, é cliente antigo"
A mensagem chega a Ivo às 18h40 de uma sexta-feira. Ivo é a única pessoa da Rede Aurora, fictícia, que programa em TLPP.

*"Ivo, o pedido do restaurante de sempre travou. São 12 mil, a festa é amanhã. O limite novo é seu, né? Põe uma exceção para eles, por favor. Segunda a gente vê isso direito. Dalva."*

Dalva é a diretora comercial. Ela não está pedindo nada absurdo. O cliente existe há nove anos e nunca atrasou. A regra de 5 mil foi escrita pensando em cliente novo da loja on-line, e ninguém avisou a equipe dela que valeria para todos. Quem vai ligar para o restaurante se o bolo não sair é ela.

Ivo sabe fazer. É uma linha, `If` do código do cliente, compilada em cinco minutos. Ele também sabe três coisas que Dalva não tem como saber. A linha vai ficar lá depois de segunda. Ninguém além dele vai saber que ela existe. E, se o próximo pedido desse cliente for de 60 mil, ela aprova também.

Quem responde pelo crédito é Marta. O telefone dela está desligado: é aniversário do filho.

**O que está em jogo não é a exceção.** Empresas saudáveis abrem exceções toda semana. O que está em jogo é que a regra foi parar em um lugar onde só uma pessoa consegue lê-la, e por isso essa pessoa virou, sem querer, a autoridade de crédito. Mark Bovens e Stavros Zouridis descreveram a versão pública disso. Quando os sistemas substituem os atendentes, a margem de decisão não desaparece: ela passa para quem analisa e desenha o sistema, e surge a pergunta de quem controla **essa** decisão [@bovens2002]. Eles escrevem sobre grandes órgãos do Estado, e a ponte para uma padaria é da aula. O movimento é o mesmo.

### Três respostas que Ivo pode defender
**Fazer a linha e avisar na segunda.** A festa acontece. Dalva se lembra de quem ajudou. O preço vem em parcelas: a regra deixa de valer para quem tiver o telefone do Ivo, e Marta descobre a exceção pela auditoria. Se Ivo sair, ninguém sabe quantas linhas dessas existem.

**Recusar e apontar a regra.** Está dentro do que lhe cabe, e protege o controle. Ele também entrega a Dalva a prova de que "a TI atrapalha a venda", em uma situação em que a venda era boa. Na próxima vez ela não pergunta: manda a loja dividir o pedido em três de 4 mil. Marie-Claude Boudreau e Daniel Robey acompanharam um ERP em um grande órgão público e viram isso: as pessoas primeiro evitaram o sistema e depois passaram a contornar as limitações dele de formas que ninguém tinha previsto [@boudreau2005].

**Abrir a exceção em um lugar visível, com o nome de quem decidiu.** É a melhor das três e custa mais naquela noite. Dalva escreve que assume o pedido, com valor e prazo. Ivo grava um registro com teto, data de fim, dona e motivo. Marta recebe o aviso e pode desfazer. Só funciona se a tabela de exceções existir antes da sexta-feira, e se alguém tiver dito que uma diretora comercial **pode** assumir 12 mil. Se não pode, a resposta certa é procurar a substituta de Marta, e a falta de uma substituta é o verdadeiro achado da noite.

```python rodar
from datetime import date

EXCECOES = [
    {
        "cliente": "000777",
        "teto": 20000,
        "ate": date(2027, 1, 31),
        "dona": "diretora comercial",
        "motivo": "campanha de verão",
    },
]


def limite(cliente, valor, hoje):
    for e in EXCECOES:
        if e["cliente"] == cliente and hoje <= e["ate"]:
            return valor <= e["teto"], f"exceção de {e['dona']}"
    return valor <= 5000, "regra geral"


for hoje in (date(2027, 1, 15), date(2027, 2, 1)):
    print(hoje, limite("000777", 12000, hoje))
print(date(2027, 1, 15), limite("000001", 12000, date(2027, 1, 15)))
```

Compare com o `If` escondido. O pedido de 12 mil passa hoje, um de 60 mil não passaria, e em fevereiro a regra geral volta sem ninguém precisar lembrar. O programa que lê a tabela não muda de exceção para exceção, então abrir uma não exige compilar nada, nem depende do Ivo. O registro de exceção com validade está em [aula:alcada].

::: exercicio Responda a Dalva
Você é Ivo, são 18h45, a tabela de exceções não existe, e Marta não atende. Escreva a resposta a Dalva, em até oito linhas, e a mensagem para Marta, em até quatro.
:::
::: solucao
**Para Dalva:** "Dalva, vi o pedido e entendi a pressa. Eu consigo liberar, mas não posso decidir: o limite é da Marta, e ela não está atendendo. Liguei para a Renata, diretora financeira e chefe dela, e aguardo até 19h30. Se ela aprovar, libero só este pedido, de 12 mil, e desfaço a liberação na segunda. Me manda por escrito o valor e que você apoia, para ela decidir rápido. Se ninguém puder autorizar hoje, te aviso às 19h30, para você combinar com o restaurante a entrega de uma parte dentro do limite."

**Para Marta:** "Marta, pedido de 12 mil do restaurante parado no limite novo. Quem decidiu foi a Renata, e a mensagem dela segue junto. A liberação vale só para o pedido e eu a retiro na segunda, às 9h. A regra não previa cliente antigo: podemos ver isso juntas na semana?"

**Correção, de 0 a 5.** Um ponto por item: reconhece que o pedido é razoável; separa conseguir de poder decidir; procura quem decide em vez de parar na recusa; limita a liberação a um pedido, com hora para desfazer; deixa registro para quem não estava. Tire dois pontos se a resposta propuser dividir o pedido em partes para **passar por baixo** do limite. A entrega parcial da solução é diferente: o que fica acima do limite continua esperando a decisão.
:::

A dependência de Ivo também tem número. Guilherme Avelino e colegas estimaram quantas pessoas precisariam sair para um projeto ficar em sério risco. Em 133 projetos populares do GitHub, 65% dependiam de uma ou duas [@avelino2016, p. 1]. São projetos abertos, e não extensões de ERP. Serve para tirar a vergonha da conversa: depender de uma pessoa é o comum, e continua sendo um risco que alguém precisa aceitar pelo nome.

**Um degrau acima.** Quem dirige pode ler a cena como um problema de disciplina de Dalva ou de firmeza de Ivo. Repare no que a direção não fez. Aprovou uma regra de crédito sem ouvir quem vende, não nomeou quem decide na ausência de Marta e deixou um processo da empresa inteira depender do telefone de um programador na sexta à noite. As três coisas se resolvem em uma reunião de uma hora, e nenhuma delas é código.

# agora
## Exercícios, do balcão à prova de qualificação
::: exercicio De quem é a vez
Diga o código de resposta e quem age, em cada caso. (a) O valor veio como o texto "oitocentos". (b) O cliente está bloqueado por falta de pagamento. (c) O banco do ERP está em manutenção até as 6h. (d) A loja enviou `DELETE /pedidos`. (e) A mesma chave chegou de novo com outro cliente.
:::
::: solucao
(a) 400: o envio está malformado, e quem programou a loja conserta. (b) 422: o pedido está certo e uma regra o recusou; quem age é uma pessoa, com o motivo em palavras que ela entenda. (c) 503, com o tempo sugerido para nova tentativa: ninguém precisa mudar nada. (d) 405, com `Allow: POST`. Um 404 diria que o endereço não existe, e ele existe. (e) 422, pelo rascunho da IETF: a chave foi reutilizada com outro conteúdo. Muita gente responde 409, que o rascunho reserva para a primeira tentativa ainda em andamento.
:::

::: exercicio As cinco cláusulas de um ponto
Escreva o contrato do ponto fictício `ZZVALPED`, da primeira passada, com as cinco cláusulas. Diga quais delas a primeira passada deixou em aberto.
:::
::: solucao
**Momento:** antes de gravar o pedido, fora ou dentro da transação (a primeira passada não diz, e muda tudo). **Lista:** posição 1, código do cliente, texto; posição 2, valor total em reais, número. Falta dizer se o valor inclui frete e desconto. **Resposta:** verdadeiro grava, falso recusa; outro tipo é defeito e vai para o registro. **Ninguém respondeu:** grava. **A resposta falhou:** estava em aberto. Para um limite de crédito, a recomendação é não gravar, registrar e devolver "tente de novo" a quem chamou. Quem escreveu só "devolve verdadeiro ou falso" descreveu uma cláusula de cinco.
:::

::: exercicio Abrir ou fechar
Uma regra confere se o endereço de entrega está completo. Em 10% dos pedidos ele não está. Uma entrega com endereço incompleto custa em média R\$ 35. Barrar um pedido bom custa R\$ 8. Durante uma queda do serviço de endereços, vale abrir ou fechar? A partir de que valor de $q$ a resposta muda?
:::
::: solucao
Abrir custa $0{,}10 \times 35 = 3{,}50$ por pedido. Fechar custa $0{,}90 \times 8 = 7{,}20$. Vale abrir. A resposta muda quando $35q = 8(1-q)$, ou seja, $q = 8/43$, cerca de 18,6%. A conta considera só dinheiro médio. Se o endereço incompleto fosse de um remédio, a perda não caberia em uma média, e a decisão também não.
:::

::: exercicio O contrato que mudou sem mudar
O serviço passa a arredondar o valor para baixo antes de comparar com o limite. O esquema publicado é o mesmo. A mudança quebra alguém? Que teste a encontraria?
:::
::: solucao
Quebra o combinado de comportamento: 5000,90 era recusado e passa a ser aceito. Nenhuma comparação de esquemas encontra isso. Encontra um teste de fronteira com 5000, 5000,01 e 5000,99, escrito por quem **usa** o serviço e executado contra a versão nova antes de ela entrar. Repare que o teste do conserto da primeira passada usa 5000 e 5001: com arredondamento para baixo, ele continua passando. É um bom motivo para escolher os casos pela unidade do dado, centavos, e não pelo número redondo.
:::

::: exercicio Nível de qualificação: prove que a repetição é segura
Considere o programa que guarda chave, marca e número na mesma transação do pedido. (a) Prove que, com chamadas uma de cada vez e quedas em qualquer instante, cada chave gera no máximo um pedido. (b) Mostre onde a prova falha se a chave for gravada em uma transação depois. (c) A equipe apaga as chaves com mais de 24 horas. Que hipótese sobre a loja passou a ser necessária?
:::
::: solucao
(a) Afirmação: em todo instante sem transação aberta, existe pedido para a chave $k$ se, e somente se, existe a linha de $k$ na tabela de chaves. No começo as duas não existem. Uma transação que chega ao fim grava as duas; uma que cai antes do fim não grava nenhuma, porque a transação é indivisível. Então a afirmação se mantém. Um segundo pedido com a chave $k$ só seria criado se a consulta não achasse a linha de $k$ havendo já um pedido, o que a afirmação proíbe. $\square$

(b) Entre as duas transações existe um instante com pedido e sem chave. Uma queda ali quebra a afirmação, e a próxima repetição cria o segundo pedido. Gravar a chave **antes** também não resolve: a queda deixa chave sem pedido, e a repetição devolve sucesso para um pedido que não existe.

(c) A loja não pode repetir depois de 24 horas. Isso precisa estar no contrato, porque uma fila parada no fim de semana quebra a hipótese sem que ninguém perceba. Uma defesa a mais é guardar a chave também no próprio pedido, com índice único, enquanto o pedido existir.

**Correção, de 0 a 10.** Quatro pontos para (a), dois deles por enunciar o que se mantém; três para (b), um por ver que a ordem inversa também falha; três para (c), dois por transformar a hipótese em cláusula do contrato.
:::

## Um roteiro de pesquisa que cabe em três semanas
**Pergunta.** Em uma base de extensões de ERP, quantas dizem o que fazem quando falham? **Dado.** Os pontos de entrada da sua empresa, com autorização, ou exemplos públicos em TLPP. **Método.** Duas pessoas classificam cada um, sem conversar: abre, fecha, derruba a operação ou não dá para saber. Meçam a concordância antes de discutir. Depois marquem se o ponto só acrescenta algo ou se autoriza algo. **Hipótese.** A maioria dos que autorizam também abre, porque o modelo copiado abre. **Ameaças.** Exemplo público não é código em produção; um registro de erro pode existir fora da função. **O que faria a hipótese cair.** Proporções parecidas de "fecha" nos dois grupos já seriam surpresa; mais "fecha" entre os que autorizam mostraria que alguém pensou nisso.

# lembrar
## O que está firme, o que foi medido e o que é leitura da aula
**Provado aqui.** Quando abrir custa menos que fechar, em um modelo de custos médios. O teto de gravações de quem disputa a mesma linha. A segurança da repetição, com chamadas uma de cada vez.

**Norma.** O significado de 405, 422 e 503 e a definição de método idempotente. O fim da concessão por senha é uma recomendação de segurança publicada em 2025. O cabeçalho de chave de repetição ainda é rascunho, e vence em 25 de maio de 2027 se não avançar.

**Documentado pela TOTVS, lido em 30 de dezembro de 2026.** Como a rotina acha a função, o que vai em `PARAMIXB`, as anotações, a autenticação e os esquemas de mensagens. São páginas públicas no GitHub e no site de apoio. O TDN, referência oficial, recusa a leitura automática e não foi aberto para esta aula. **Nomes de pontos, posições de listas e rotinas automáticas se confirmam lá, para a sua versão.**

**Medido por outras pessoas.** A dispersão de alterações em um módulo de um ERP universitário brasileiro, os avisos ausentes em APIs REST e a dependência de uma ou duas pessoas em projetos abertos. Nenhum desses estudos olhou o Protheus.

**Leitura da aula.** Os exemplos públicos abrem quando deveriam perguntar, quando o ponto autoriza algo. É um julgamento sobre exemplos, e não sobre o produto nem sobre o que as empresas têm em produção.

## Perguntas em aberto
::: aberto O contrato pode dizer o comportamento, e não só a forma?
As ferramentas comparam campos. Lercher e colegas mostram que poucas equipes tratam mudança de comportamento como quebra e propõem automatizar a análise de impacto [@lercher2024, versão do arXiv, p. 1, 7]. **Como investigar:** pedir a quem usa um serviço que escreva três exemplos de entrada e resposta em que confia, rodá-los a cada versão por seis meses e contar as quebras que o esquema não acusou. **Ameaça:** quem escreve exemplos costuma escrever os que já funcionam.
:::

::: aberto Quem deve isolar a extensão?
Sistemas operacionais mostraram que dá para conter boa parte das falhas de extensões, com custo. Em um ERP, a extensão compartilha a transação de propósito, porque precisa gravar junto. Isolá-la protegeria a rotina e quebraria essa garantia. Não encontramos, nesta busca, estudo que meça essa troca em ERPs. **O que mudaria a conclusão:** uma medição de quantas paradas de rotinas padrão nasceram em extensões.
:::

## Para a segunda-feira
1. Liste os pontos de entrada que **autorizam** alguma coisa. Para cada um, descubra o que ele devolve quando falha.
2. Procure códigos de cliente, de usuário e valores escritos dentro das extensões. Cada um é uma exceção sem dono.
3. Desligue, em homologação, o serviço de que uma regra depende e faça um pedido. Anote o que aconteceu, e mostre a quem responde pela regra.
4. Abra o contrato do seu serviço e veja se ele declara os erros de regra, e não só 200 e 500.
5. Pergunte quem, além da pessoa de sempre, conseguiria compilar uma correção amanhã.

O pedido que entra por este serviço precisa casar com o cliente certo, em [aula:mestreerp]. Se cada documento criado de fora custa licença, a conta está em [aula:licencaindireta].
