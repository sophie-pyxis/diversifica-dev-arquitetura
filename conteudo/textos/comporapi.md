# ideia
## Compor é fazer uma junção sem banco para ajudar
Quando os três dados moravam em um banco só, a tela inicial era uma consulta. O banco escolhia a ordem de leitura, garantia que tudo era do mesmo instante e, se algo falhasse, devolvia um erro só. Com três serviços, esse trabalho não sumiu. Mudou de lugar, e quase sempre sem ninguém anunciar.

::: definicao Composição de resposta, nesta aula
Uma tela pede uma função $Q$ de dados que pertencem a serviços distintos $S_1, \dots, S_n$. O **compositor** chama os donos, junta o que voltou e devolve $Q$ ou uma parte dela. Ele não guarda os dados e não decide regra de negócio dos donos. Quem o projeta assina três contratos:

1. **Prazo:** até quando ele espera.
2. **Falta:** o que devolve quando algo não veio, e como diz isso.
3. **Instante:** de que momento são os dados que ele junta.
:::

A primeira passada tratou dos dois primeiros. O terceiro ficou em uma frase, "os três valores podem ser de instantes um pouco diferentes", e ele é o que mais surpreende em produção.

Chris Richardson, que deu nome ao padrão, o descreve em duas linhas: um compositor chama os serviços donos e faz a junção em memória. Aponta como vantagem ser um modo direto de consultar e, como desvantagem, que algumas consultas juntariam conjuntos grandes na memória [@richardson]. O tamanho é um limite real. Esta aula defende que há outros dois, menos citados: **certas perguntas não têm resposta parcial que preste**, e **certas somas não têm instante**.

## A resposta parcial tem um vocabulário, e ele cabe em uma tabela
Engenheiros de banco de dados tomaram essa decisão a sério antes dos microsserviços. Willis Lang, Rimma Nehme, Eric Robinson e Jeffrey Naughton partiram de um incômodo prático: clientes de nuvem que repartiam a tabela em centenas ou milhares de bancos e queriam consultar o conjunto. Mesmo com 99,9% de funcionamento em cada um, uma consulta sobre mil pedaços quase sempre encontraria algum fora do ar [@lang2014, p. 1]. Eles propõem que, em alguns casos, é melhor devolver e **explicar** o resultado parcial do que tentar evitá-lo.

Para explicar, separam duas perguntas [@lang2014, p. 2-3]:

- **Quantas linhas?** O resultado pode estar completo, ter linhas a **menos**, ter linhas a **mais** ou as duas coisas. As linhas a mais eles chamam de fantasmas.
- **Os valores estão certos?** Um valor lido do dono é confiável. Um valor **calculado** sobre dado incompleto deixa de ser.

Aplique à tela do Banco Alameda no dia em que investimentos não chegou:

| O que a tela mostra | Linhas | Valores |
|---|---|---|
| Lista de contas e cartões | A menos: faltam os fundos | Certos |
| "Seu total: 840" | Uma, como sempre | **Errado** |
| "Você ainda não investe. Comece hoje!" | **A mais**: a oferta não devia existir | Certo, e fora de lugar |

A primeira linha é a resposta parcial honesta. A segunda é o defeito que a primeira passada consertou. A terceira é a mais traiçoeira: ninguém somou nada, nenhum valor está errado, e a tela diz a quem tem 5.000 investidos que não tem nada. O erro nasceu de uma pergunta com "não" dentro. Volto a ela com uma prova.

## "Não sei", "não tem" e "não se aplica" são três respostas
O campo vazio carrega pelo menos três sentidos. A pessoa tem fundos e não conseguimos ler. A pessoa não tem fundos. A conta é do tipo que não permite fundos. O programa que devolve `null` para os três jogou fora a informação que a tela precisava.

A discussão é antiga. Maristela Ribas Biazzi dedicou a ela a sua dissertação de mestrado na Universidade de São Paulo, em 1993: uma resenha das formas de representar valores vazios no modelo relacional, de consultá-los e de interpretar fatos negativos, com a proposta de um sistema que os trate corretamente [@biazzi1993].

A área da saúde teve de resolver isso em norma, porque ali o erro machuca. O padrão HL7 FHIR, usado para trocar prontuários, tem uma lista de motivos para uma lista vir vazia. Entre eles: nada conhecido, não perguntado, retido por privacidade, indisponível e ainda não iniciado. A definição do primeiro é exemplar. "Nada conhecido" é uma afirmação positiva, feita por alguém depois de investigar, e **não** a posição padrão de um computador que não tem a informação [@fhir2023]. Troque "computador" por "compositor" e a frase serve de regra para qualquer tela.

Leonid Libkin, da Universidade de Edimburgo, deu à questão um critério que serve direto para telas. Uma resposta pode errar de dois modos. Pode **esconder parte da verdade**, deixando de fora algo que era certo. Ou pode **afirmar o que não é certo**. Ele toma partido: a segunda é pior, é uma mentira, enquanto a primeira omite [@libkin2016, p. 2-3]. E mostra que a SQL, com a sua lógica de três valores, comete as duas. O conserto que ele propõe é levar o "desconhecido" até o fim da conta, em vez de transformá-lo em "falso" no meio do caminho [@libkin2016, p. 3].

É a regra desta aula. **O desconhecido precisa atravessar o compositor inteiro e chegar à tela com o seu nome.** Todo `or 0`, todo `or []` e todo `false` por padrão é um ponto em que ele vira afirmação.

```svg alt="Três estados distintos levam a três frases: não tem leva a comece a investir; não sei leva a indisponível agora; não se aplica não mostra nada. Embaixo, zero ou null para os três faz a tela escolher uma frase ao acaso" legenda="Em cima, cada estado tem a sua frase. Embaixo, o que acontece quando os três chegam iguais."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="10" y="14" width="186" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="103" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">não tem</text><text x="103" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">ninguém investe aqui</text><path d="M196 43H217" stroke="#34d399" stroke-width="2.5"/><path d="M226 43l-12 -7v14z" fill="#34d399"/><text x="234" y="48" font-size="15" text-anchor="start" fill="#e6edf3">“Comece a investir”</text><rect x="10" y="90" width="186" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="103" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">não sei</text><text x="103" y="134" font-size="15" text-anchor="middle" fill="#a9b7c6">o serviço não respondeu</text><path d="M196 119H217" stroke="#facc15" stroke-width="2.5"/><path d="M226 119l-12 -7v14z" fill="#facc15"/><text x="234" y="124" font-size="15" text-anchor="start" fill="#e6edf3">“Indisponível agora”</text><rect x="10" y="166" width="186" height="58" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="103" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">não se aplica</text><text x="103" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">conta sem essa opção</text><path d="M196 195H217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M226 195l-12 -7v14z" fill="#a9b7c6"/><text x="234" y="200" font-size="15" text-anchor="start" fill="#e6edf3">(nada aparece)</text><path d="M10 246H390" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="10" y="260" width="186" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="103" y="284" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0 ou null</text><text x="103" y="304" font-size="15" text-anchor="middle" fill="#a9b7c6">para os três</text><path d="M196 289H217" stroke="#fb8b8b" stroke-width="2.5"/><path d="M226 289l-12 -7v14z" fill="#fb8b8b"/><text x="234" y="284" font-size="15" text-anchor="start" fill="#fb8b8b">a tela escolhe</text><text x="234" y="304" font-size="15" text-anchor="start" fill="#fb8b8b">uma frase ao acaso</text></svg>
```

## Quem compôs antes, e o que resolveu
Três linhagens chegaram ao mesmo lugar.

**Consulta sobre a internet.** Em 2002, Vijayshankar Raman e Joseph Hellerstein quiseram juntar fontes de velocidades muito diferentes em uma consulta só. Em vez de esperar a linha completa, o sistema deles entregava a linha com alguns campos preenchidos e completava depois [@raman2002, p. 1]. Uma decisão deles merece ser copiada: o que já foi mostrado nunca precisa ser **retirado** depois [@raman2002, p. 4]. A tela só ganha informação.

**Composição de serviços web.** Na década de 2000, a pesquisa brasileira se dedicou bastante ao tema. Bruno Kuehne, na USP de São Carlos, construiu em 2015 um sistema para comparar abordagens de composição automática. Um dos resultados é que o tipo de carga pesa na escolha: a melhor abordagem em uma situação não é a melhor em outra [@kuehne2015]. A escolha automática de serviços pouco pegou na indústria, e essa observação continua valendo.

**Busca de dados em grandes sites.** Simon Marlow e colegas descreveram em 2014 a biblioteca que o Facebook usava para regras que leem de muitas fontes. O programa é escrito como se fosse sequencial, e a biblioteca junta pedidos à mesma fonte, faz em paralelo o que não depende de nada e guarda o que já leu [@marlow2014, p. 1]. O dado guardado traz um ganho além da velocidade: duas partes da tela que pedem o mesmo saldo recebem o **mesmo** saldo.

## Vizinhas que dividem o assunto
**[aula:bancoserv]** explica por que os dados estão separados. **[aula:bff]** e **[aula:gateway]** discutem onde o compositor mora. **[aula:cauda]** calcula o que acontece com a lentidão quando as chamadas crescem, e **[aula:breaker]** protege contra a dependência doente. **[aula:descarte]** decide o que apagar sob carga. **[aula:leituramodelo]** mantém a cópia pronta que substitui a composição quando ela deixa de servir.

Esta aula fica com a junção em si: a ordem, o orçamento de tempo, o que ainda se pode afirmar quando falta uma parte e de que instante é o resultado.

# imagine
## O que o jornal acerta e onde ele engana
**Onde acerta.** A decisão sobre a previsão do tempo foi tomada antes das cinco. Se fosse tomada às cinco, com a gráfica esperando, alguém inventaria "sol". O espaço reservado também é parte da decisão: o leitor sabe o que falta porque o buraco tem o tamanho e o título da matéria.

**Onde engana.** O jornal só sai uma vez. A tela pode completar a parte atrasada dois segundos depois. Isso é um recurso e um risco: o leitor não vê a página mudar enquanto lê, e a pessoa no aplicativo vê o botão descer no instante em que ia tocá-lo.

**O que esconde.** As matérias do jornal não conversam. O saldo e o investimento conversam: o mesmo dinheiro pode sair de um e entrar no outro enquanto o compositor lê os dois. No jornal, seria a mesma pessoa aparecer na foto da página 2 e na da página 5, em lugares diferentes, à mesma hora.

**Quem não aparece.** Alguém no jornal precisa saber que a previsão falhou **de novo**, pela quarta vez no mês. Se o aviso só existe para o leitor, a redação se acostuma com o buraco.

# preveja
## "Em paralelo, conta a mais lenta" só vale quando ninguém espera ninguém
A pergunta da primeira passada tinha as três chamadas saindo juntas. A tela seguinte do Banco Alameda não tem essa sorte. Saldo e cartão precisam do número do cliente, que vem do perfil. As ofertas dependem do limite do cartão.

Antes de olhar, escolha: a tela leva 260, 430 ou 700 milissegundos?

```python rodar
partes = {
    "perfil": (80, []),
    "saldo": (120, ["perfil"]),
    "cartão": (260, ["perfil"]),
    "ofertas": (90, ["cartão"]),
    "investimentos": (150, []),
}


def fim(nome):
    ms, antes = partes[nome]
    return ms + max((fim(a) for a in antes), default=0)


def caminho(nome):
    antes = partes[nome][1]
    if not antes:
        return [nome]
    return caminho(max(antes, key=fim)) + [nome]


print("soma de tudo:", sum(ms for ms, _ in partes.values()))
print("chamada mais lenta:", max(ms for ms, _ in partes.values()))
ultimo = max(partes, key=fim)
print("espera real:", fim(ultimo), "por", caminho(ultimo))
print("até 400 ms:", [p for p in partes if fim(p) <= 400])
```

São **430**. A soma daria 700, e a chamada mais lenta, 260. As duas intuições erram. O que conta é o **caminho crítico**: a sequência mais longa de chamadas em que cada uma espera a anterior. Aqui, perfil, cartão e ofertas. Investimentos, com 150 ms, não está nele, e acelerá-lo não muda nada.

```svg alt="Barras no tempo. Perfil vai de 0 a 80, cartão de 80 a 340 e ofertas de 340 a 430, formando o caminho crítico. Saldo termina em 200 e investimentos em 150. A linha do prazo está em 400" legenda="As barras amarelas esperam uma pela outra e decidem a espera. As azuis têm folga e podem atrasar um pouco sem mudar a espera."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="116" y="57" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">perfil</text><rect x="126" y="40" width="47" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="93" font-size="15" text-anchor="end" fill="#e6edf3">saldo</text><rect x="173" y="76" width="70" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="116" y="129" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">cartão</text><rect x="173" y="112" width="151" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="165" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">ofertas</text><rect x="324" y="148" width="52" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="201" font-size="15" text-anchor="end" fill="#e6edf3">investimentos</text><rect x="126" y="184" width="87" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M359 30V224" stroke="#fb8b8b" stroke-width="3"/><text x="352.558" y="24" font-size="15" text-anchor="end" fill="#fb8b8b">prazo: 400 ms</text><text x="380" y="252" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">430</text><text x="126" y="252" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><rect x="14" y="266" width="20" height="14" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="42" y="279" font-size="15" text-anchor="start" fill="#facc15">caminho crítico</text><rect x="196" y="266" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="224" y="279" font-size="15" text-anchor="start" fill="#6aaeff">tem folga</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M126 51H173V123H324V159H376"/></circle></svg>
```

Com prazo de 400, as ofertas ficam de fora, embora a chamada delas leve só 90. Elas pagam pelo lugar na fila. Três consertos possíveis, do mais barato ao mais caro: mandar o número do cliente já na entrada, e o perfil sai do caminho; pedir ao serviço de cartão que devolva o limite junto com outra resposta; ou aceitar que ofertas cheguem depois.

Nas empresas grandes, o caminho não é óbvio nem para quem construiu. Michael Chow e colegas o reconstruíram no Facebook a partir dos registros que já existiam, sem instrumentar tudo de novo. Viram que o equilíbrio entre servidor, rede e aparelho varia muito de pedido para pedido, e que em alguns o servidor tem folga de sobra: atrasá-lo quase não muda a espera da pessoa. Em outros, cada milissegundo do servidor aparece inteiro [@chow2014, p. 3]. **Antes de acelerar um serviço, veja se ele está no caminho.**

## "Cada um cumpre a meta, então a tela cumpre"
Esta previsão erra com números oficiais. No Open Finance brasileiro, um aplicativo pode, com o consentimento da pessoa, mostrar em uma tela só os saldos que ela tem em vários bancos. O Banco Central publica o que cada banco deve entregar. No Manual de APIs, versão 7.0, os endereços de alta frequência precisam responder em até 1.500 ms em 95% das vezes, a cada dia. A disponibilidade longa deve ser de 99,5%, em média móvel de 90 dias [@bcb615, p. 11-12 e 14].

Suponha que todos cumpram **exatamente** a meta e que as lentidões sejam independentes. Quantas telas ficam prontas em 1,5 segundo?

```python rodar
print("bancos  todos em 1,5 s  todos no ar")
for n in (1, 3, 5, 10):
    rapido, no_ar = 0.95**n, 0.995**n
    print(f"{n:6}  {rapido:13.0%}  {no_ar:11.1%}")
```

Com cinco bancos, **uma em cada quatro telas** espera mais do que 1,5 segundo, sem ninguém descumprir a regra. Com dez, quatro em cada dez. A conta é da aula. A hipótese de independência é discutível, e na prática muitos bancos respondem bem abaixo da meta. A direção não muda: a meta de cada parte não é a meta do todo. A aula [aula:cauda] mostra que p99 cada parte precisaria ter.

O manual também fixa em **quinze segundos** o tempo máximo de espera de quem consulta [@bcb615, p. 15]. É um limite técnico entre instituições. Quem copiar os quinze segundos para a tela vai deixar a pessoa olhando para uma roda girando por causa do banco mais lento dela. O prazo da tela é outro número, e é seu.

## "Três partes de 99%, independentes"
O desafio da primeira passada multiplicou as disponibilidades e avisou que a conta supõe falhas independentes. Quanto muda se não forem?

As três chamadas passam pelo mesmo login. Se ele cai, caem as três. Com o login funcionando 99,9% do tempo, a tela que exige só o saldo fica em $0{,}999 \times 0{,}999 = 99{,}8\%$. São 86 minutos fora por mês, e não 43. **Metade da indisponibilidade da tela vem de uma peça que não aparece na lista de partes.** Os limites que valem para qualquer dependência estão demonstrados em [aula:sincassinc].

A documentação da AWS chama o produto de estimativa grosseira pela razão oposta: dependências costumam superar o que prometem [@awsdep]. As duas ressalvas empurram para lados contrários, e a saída é a mesma. Use a conta para comparar desenhos, e meça a tela para saber o número.

## "Quanto mais rápido, melhor" esquece o que a pessoa veio fazer
A quarta previsão comum é que a pessoa quer a tela inteira o quanto antes. Fiona Nah estudou quanto tempo as pessoas toleram esperar por uma página ao buscar informação e chegou perto de 2 segundos, com mais paciência quando algo mostra que o trabalho anda [@nah2004]. O número é antigo, vem de um resumo que lemos, e a segunda metade é a que serve aqui. A composição tem uma vantagem que a consulta única não tinha: pode mostrar **alguma coisa certa** antes de ter tudo.

Só que "alguma coisa" não é qualquer coisa. Quem abre o aplicativo na fila do mercado quer saber se há saldo. Se o saldo chega em 120 ms, a tarefa dela acabou, e os outros 280 são de graça. Se as ofertas chegam primeiro, ela olha para um anúncio enquanto a fila anda. Antes de discutir milissegundos, escreva a ordem em que as partes **servem**. Ela raramente é a ordem em que ficam prontas, e às vezes o melhor a fazer com a parte mais rápida é segurá-la.

# rodar
## O prazo é um horário, e cada chamada recebe o que sobrou dele
"Prazo de 400 ms" parece um número a configurar em cada chamada. Configurado assim, ele se multiplica. Veja a mesma cadeia com as duas interpretações: o servidor da tela trabalha 60 ms e chama o cartão; o cartão espera 150 na fila, trabalha 40 e chama limites; limites precisa de 300.

```python rodar
def tela(prazo, etapas, fixo=None):
    agora = 0
    for nome, trabalho, espera_fila in etapas:
        resta = prazo - agora
        limite = resta if fixo is None else fixo
        inicio = agora + espera_fila
        fim = min(inicio + trabalho, agora + limite)
        inutil = max(0, fim - max(inicio, prazo))
        nota = f", {inutil} ms inúteis" if inutil else ""
        print(f"  {nome}: limite {limite}, para em {fim}{nota}")
        agora = min(fim, inicio + trabalho)


etapas = [("BFF", 60, 0), ("cartão", 40, 150), ("limites", 300, 50)]
print("cada um com limite próprio de 500 ms:")
tela(400, etapas, fixo=500)
print("cada um recebe o que resta de 400 ms:")
tela(400, etapas)
```

No primeiro bloco, cada um usa o próprio limite de 500. Nenhum estoura, e o serviço de limites trabalha até o milissegundo 600. A pessoa recebeu a tela aos 400. **Duzentos milissegundos de máquina produziram uma resposta que ninguém leu.** No segundo, cada um recebe o que resta, e limites para aos 400.

```svg alt="Dois cenários. Com limite fixo, o serviço de limites trabalha de 300 a 600 ms, e os 200 depois da linha do prazo são inúteis. Repassando o que resta, ele para em 400" legenda="Azul é trabalho antes do prazo. Vermelho é trabalho depois que a pessoa já recebeu a tela."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">limite fixo de 500 ms em cada um</text><text x="76" y="53" font-size="15" text-anchor="end" fill="#a9b7c6">BFF</text><rect x="84" y="36" width="30" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="83" font-size="15" text-anchor="end" fill="#a9b7c6">cartão</text><rect x="189" y="66" width="20" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="113" font-size="15" text-anchor="end" fill="#a9b7c6">limites</text><rect x="234" y="96" width="50" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="284" y="96" width="100" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="113" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">inútil</text><path d="M284 32V130" stroke="#facc15" stroke-width="3"/><text x="14" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">repassa o que resta</text><text x="76" y="195" font-size="15" text-anchor="end" fill="#a9b7c6">BFF</text><rect x="84" y="178" width="30" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">cartão</text><rect x="189" y="208" width="20" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="255" font-size="15" text-anchor="end" fill="#a9b7c6">limites</text><rect x="234" y="238" width="50" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M284 174V272" stroke="#facc15" stroke-width="3"/><text x="388" y="292" font-size="15" text-anchor="end" fill="#facc15">400 ms: a tela já saiu</text></svg>
```

A documentação do gRPC separa as duas ideias. Um **prazo** é um instante do relógio; um **limite de tempo** é uma duração. Quem recebe um pedido e faz outro deve repassar o prazo original. E, como os relógios de duas máquinas não concordam, o que viaja na rede é a duração que falta, já descontado o que passou [@grpc]. O mesmo guia avisa que, por padrão, não há prazo nenhum: sem configurar, uma chamada pode esperar para sempre [@grpc].

::: teorema Com repasse, ninguém trabalha depois do fim
Uma tela tem prazo $D$, contado da chegada do pedido. Cada serviço, ao chamar outro no instante $t$, passa o limite $D - t$, e todo serviço para ao esgotar o seu limite. Desprezando o tempo de rede, nenhum serviço da árvore trabalha neste pedido depois de $D$, seja qual for a profundidade.
:::

::: demonstracao
Por indução na profundidade. A raiz para em $D$ por definição. Suponha que um serviço na profundidade $k$ pare até $D$. Se ele chama outro no instante $t \le D$, passa $D - t$. O chamado começa a contar em $t$ e para até $t + (D - t) = D$. Logo a profundidade $k + 1$ também para até $D$. $\blacksquare$
:::

Sem repasse, com limite fixo $L$ em cada nível, o último de uma cadeia de profundidade $k$ pode trabalhar até perto de $kL$. No programa, dois níveis abaixo da tela já foram suficientes para passar de 400.

A rede quebra a hipótese de leve. Com 10 ms de ida, o chamado para 10 ms depois do que devia. A correção usual é reservar uma folga: passe $D - t$ menos o tempo de voltar e montar a tela. O livro de confiabilidade do Google acrescenta um hábito: verificar **antes de cada etapa** se o tempo que resta ainda dá para ela, e desistir logo se não der [@ulrich2016]. Limites tinha 150 ms e precisava de 300. Podia ter recusado no começo.

## Cancelar é uma mensagem, e alguém precisa ouvir
Parar de esperar não faz o outro parar. O compositor precisa **avisar**, e o serviço precisa estar escrito para reagir. O programa abaixo mostra os dois lados. O serviço de investimentos nunca fica pronto; quando o saldo chega, o compositor corta o resto.

```python rodar
import asyncio


async def servico(nome, pronto, valor):
    try:
        await pronto.wait()
        return valor
    except asyncio.CancelledError:
        print(f"  {nome}: recebeu o cancelamento e parou")
        raise


async def main():
    ja, nunca = asyncio.Event(), asyncio.Event()
    ja.set()
    tarefas = {
        "saldo": asyncio.create_task(servico("saldo", ja, 840)),
        "investimentos": asyncio.create_task(servico("investimentos", nunca, 5000)),
    }
    prontas, atrasadas = await asyncio.wait(tarefas.values(), return_when=asyncio.FIRST_COMPLETED)
    for t in atrasadas:
        t.cancel()
    await asyncio.gather(*atrasadas, return_exceptions=True)
    for nome, t in tarefas.items():
        estado = "não chegou" if t.cancelled() else t.result()
        print(nome, "=", estado)


asyncio.run(main())
```

Um aviso sobre o que é simulado: aqui o corte acontece quando a primeira parte chega, e não quando um relógio toca, para que a saída seja igual em qualquer máquina. O mecanismo é o mesmo.

A linha que importa é a do `raise` no serviço. Ele tratou o cancelamento e o passou adiante. Um serviço que engole o aviso continua trabalhando. No gRPC, o servidor cancela a chamada sozinho quando o prazo passa, e o guia lembra que **o programa** é responsável por interromper o que ele mesmo disparou [@grpc].

O aviso também pode não chegar. A rede que atrasou a resposta atrasa o cancelamento. Por isso o prazo viaja junto com o pedido: ele funciona mesmo se o aviso se perder. Cancelamento economiza. Prazo garante.

::: limite Só leituras
Tudo aqui supõe que as chamadas **leem**. Cancelar uma gravação deixa a dúvida clássica: foi ou não foi? Uma tela que mistura leitura com gravação, como registrar "visto pela última vez", precisa separar as duas. O estado desconhecido é o assunto de [aula:falhaparcial].
:::

## Trinta linhas, trinta chamadas
A forma mais comum de composição lenta não é uma dependência doente. É um laço. A tela mostra 30 compras, e para cada uma alguém busca o nome da loja. É o que se chama de problema N+1: uma chamada para a lista e N para os detalhes.

```python rodar
from math import ceil

linhas, ida_volta, por_item = 30, 20, 1


def mostrar(nome, chamadas, ms):
    print(f"{nome}: {chamadas} chamadas, {ms} ms", end="")
    print(f", {chamadas * 50} por segundo no serviço")


print("30 compras na tela, 50 telas por segundo")
mostrar("uma por vez", linhas, linhas * (ida_volta + por_item))
rodadas = ceil(linhas / 10)
mostrar("dez por vez", linhas, rodadas * (ida_volta + por_item))
mostrar("em lote", 1, ida_volta + linhas * por_item)
```

Uma por vez, a tela leva 630 ms. Em paralelo, dez por vez, cai para 63, e aqui muita gente para, satisfeita. Olhe a última coluna. **O serviço de lojas recebe 1.500 pedidos por segundo nos dois casos.** O paralelo escondeu a carga de quem espera e a manteve em quem atende. O lote leva 50 ms e derruba a carga para 50 pedidos por segundo.

Para o lote existir, o dono precisa oferecer: "dê-me os nomes destas 30 lojas". É um pedido de contrato, e não de esforço. Com ele vem uma decisão nova: se a loja 17 não existe, o lote inteiro falha ou volta com 29? Volta com 29 e **diz** qual faltou. A biblioteca do Facebook junta os pedidos sozinha e guarda o que já leu, então a mesma loja em cinco compras é buscada uma vez [@marlow2014, p. 1]. Sem biblioteca, o compositor faz o mesmo em duas linhas: junte os códigos em um conjunto antes de pedir.

O lote tem teto. Mil códigos em um pedido são uma consulta pesada com cara de leve. Ponha um máximo e divida o resto.

## Cabe uma segunda tentativa?
Repetir a chamada que falhou parece um remédio barato. Dentro de um prazo, ela disputa tempo com tudo o mais. Três perguntas decidem.

**Sobra tempo?** Se a primeira tentativa consumiu 300 dos 400 ms, a segunda tem 100. Se o serviço leva 260 em um dia normal, repetir é gastar carga por nada. A regra: só repita quando o que resta é maior do que um tempo **típico** da resposta, e não do que o melhor.

**A falha foi rápida?** Uma conexão recusada em 5 ms deixa quase o prazo inteiro. Uma espera que esgotou o limite não deixa nada, e ainda sugere que o outro lado está sobrecarregado. Repita a primeira, não a segunda.

**Quem mais está repetindo?** Se o aplicativo, o compositor e o serviço tentam três vezes cada um, uma abertura de tela pode virar $3 \times 3 \times 3 = 27$ chamadas no último. Escolha **um** nível. Para uma parte opcional, o melhor número costuma ser zero: mostre a falta, e deixe a pessoa puxar a tela quando quiser. A conta completa está em [aula:catalogopadroes].

## Quantas chamadas ficam abertas ao mesmo tempo
O paralelo baixa a espera da pessoa e sobe outro número: o de chamadas abertas. A lei de Little, de [aula:little], dá a conta: chamadas abertas são as que chegam por segundo vezes o tempo que cada uma dura.

A tela inicial recebe 50 aberturas por segundo. Em um dia bom, saldo dura 120 ms, cartão 260 e investimentos 150. São $50 \times (0{,}12 + 0{,}26 + 0{,}15) = 26{,}5$ chamadas abertas, em média. No dia em que investimentos trava, cada chamada dele dura o prazo inteiro, 400 ms. A média sobe para $50 \times (0{,}12 + 0{,}26 + 0{,}40) = 39$. É um aumento que a máquina aguenta, **por causa do prazo**. Com os quinze segundos de limite do exemplo dos bancos, seriam $50 \times (0{,}12 + 0{,}26 + 15) = 769$. As conexões acabam, e o saldo, que estava ótimo, não consegue sair.

Uma parte opcional sem prazo curto não é opcional. Ela leva as obrigatórias junto. Além do prazo, reserve um número máximo de chamadas para cada dono, para que a fila de um não ocupe o lugar dos outros. O mecanismo e as fórmulas estão em [aula:breaker].

## O envelope: cada parte volta com o seu estado
Tudo o que foi dito até aqui precisa caber na resposta que o compositor devolve. Uma lista `faltou`, como a da primeira passada, resolve o caso pequeno. Com mais partes, vale um envelope igual para todas. O exemplo abaixo é para leitura, não foi executado.

```json
{
  "pedido": "a91f",
  "partes": {
    "saldo": {"estado": "ok", "valor": 840, "em": "10:00:00"},
    "cartao": {"estado": "nao_existe"},
    "investimentos": {"estado": "atrasou", "ultimo": 5000,
                      "em": "08:12:00"},
    "ofertas": {"estado": "nao_autorizado"}
  },
  "total": {"estado": "indisponivel", "falta": ["investimentos"]}
}
```

Quatro escolhas estão ali.

- **O estado tem nome.** `nao_existe` e `atrasou` levam a telas opostas: "peça o seu cartão" e "não conseguimos ver agora". Um `null` serviria aos dois e não serviria a ninguém.
- **A hora acompanha o valor.** Sem ela, ninguém percebe que as partes são de instantes distintos.
- **O total também tem estado.** Quem decide que ele não pode ser calculado é o compositor, que sabe o que faltou, e não cada tela por conta própria. Se o aplicativo recebe só as partes, um dia alguém soma.
- **`nao_autorizado` não é falha.** Repetir a chamada não resolve, e mostrá-la como defeito confunde. Também é preciso cuidado para não revelar que existe algo ali.

O que o programa que recebe deve fazer com um estado que ele não conhece? Tratar como "atrasou": não mostrar, não somar, não concluir. É a mesma regra do desconhecido, aplicada ao futuro.

# linhas
## O que ainda se pode afirmar quando falta uma parte
A tela tem metade dos cartões. O que dela é verdade? Faça duas perguntas à mesma falta.

```python rodar
contas = {"Ana": 840, "Bia": 120, "Caio": 60}
cartoes_todos = {"Ana", "Caio"}
cartoes_vistos = {"Ana"}


def relatorio(nome, cartoes):
    com = sorted(p for p in contas if p in cartoes)
    sem = sorted(p for p in contas if p not in cartoes)
    parte = len(com) / len(contas)
    print(f"{nome}: com {com}, sem {sem}, {parte:.0%}")


relatorio("tudo respondeu", cartoes_todos)
relatorio("metade dos cartões", cartoes_vistos)
```

Com metade dos dados, a lista de quem **tem** cartão ficou curta e certa: Ana tem mesmo. A lista de quem **não tem** ficou errada: Caio entrou nela por engano. E a porcentagem não está curta nem longa, está sem sentido. A mesma falta produziu uma omissão, uma mentira e um número solto.

::: teorema Perguntas que só crescem são seguras
Chame de **monótona** uma consulta $Q$ em que mais dado nunca retira resposta: se $D' \subseteq D$, então $Q(D') \subseteq Q(D)$. Se $Q$ é monótona e o compositor só recebeu $D' \subseteq D$, todo item que ela devolve está na resposta completa. Se $Q$ não é monótona, existem $D' \subseteq D$ em que ela devolve um item falso.
:::

::: demonstracao
A primeira parte é a definição: cada item de $Q(D')$ está em $Q(D)$. Para a segunda, se $Q$ não é monótona, a definição falha em algum par $D' \subseteq D$. Então existe um item em $Q(D')$ que não está em $Q(D)$. Se for esse o par que o compositor viveu, ele mostra esse item, e o item é falso. $\blacksquare$
:::

Lang e colegas chegam ao mesmo lugar pela via dos operadores: a diferença entre conjuntos, com o segundo lado incompleto, gera linhas fantasmas [@lang2014, p. 3]. O teorema traduz isso em uma regra de revisão. **Procure as palavras "não", "nenhum", "só", "todos", "primeiro" e "média".** Elas costumam marcar perguntas que não aguentam falta.

| A tela quer dizer | Com uma parte ausente | Escreva |
|---|---|---|
| "Você tem estes cartões" | Verdade, talvez curta | "Estes, e pode haver outros" |
| "Você tem 3 contas" | Pelo menos 3 | "3 contas encontradas" |
| "Total: 840", só com valores positivos | Pelo menos 840 | "Saldo: 840. Falta investimentos" |
| "Total", com dívidas no meio | Nada garantido | Nenhum total |
| "Você não tem dívidas" | Pode ser falso | Nada |
| "Sua média de gastos" | Sem sentido | Nada |
| "Sua maior despesa" | Pelo menos esta | "Maior entre as que vimos" |

A quarta linha merece pausa. Um total parcial é um **piso** enquanto todas as partes são positivas. Se o cartão, que é dívida, faltar, a tela mostra mais dinheiro do que a pessoa tem. Ela gasta com base nisso. É o caso em que a falta custa caro, e o motivo de separar o que se tem do que se deve antes de somar.

## Por onde começar a junção
Até aqui, cada parte da tela era de uma pessoa só. Outras perguntas atravessam listas: quem mora em Vila Nova **e** tem fatura atrasada? Um serviço sabe os endereços, outro sabe as faturas. O compositor pega a lista de um e pergunta ao outro, em lotes. Por qual começa?

```python rodar
from math import ceil

LOTE = 100


def custo(nome, primeira_lista, ficam):
    chamadas = 1 + ceil(primeira_lista / LOTE)
    print(f"{nome}: viajam {primeira_lista} códigos", end="")
    print(f", {chamadas} chamadas, sobram {ficam}")


moram_na_cidade = 40_000
com_atraso = 900
nos_dois = 60
print("quem mora em Vila Nova e tem fatura atrasada?")
custo("começar pela cidade ", moram_na_cidade, nos_dois)
custo("começar pelo atraso ", com_atraso, nos_dois)
```

A resposta é a mesma, e o trabalho difere em 40 vezes. A regra é começar pela condição que **deixa menos gente**, e mandar ao outro serviço só os códigos que restaram. Os bancos distribuídos estudam essa técnica há mais de quarenta anos, com o nome de semijunção. Philip Bernstein e Dah-Ming Chiu trataram dela em um artigo de 1981 [@bernstein1981]. Dentro de um banco, o otimizador escolhe a ordem olhando estatísticas. Entre serviços, ninguém escolhe. A ordem é a que o primeiro programador escreveu, e ela continua lá quando a cidade cresce.

Três cuidados. O tamanho das listas muda com o tempo, então registre-o. Uma lista de códigos que viaja é um dado que viaja: mandar "clientes com atraso" ao serviço de endereços conta a ele quem está devendo. E 900 códigos ainda são dez chamadas, com dez chances de falta, em uma pergunta que **não** tolera falta. Se ela alimenta uma carta de cobrança, tire-a da composição.

## A falta não é sorteada
A tela de uma pessoa perdeu uma parte. Agora some as telas de todo mundo, em um painel que responde "quantos fundos os clientes têm, em média?". O painel ignora quem não respondeu a tempo. Parece razoável: uns faltam, outros não, e na média dá na mesma.

Daria, se a falta fosse sorteio. Só que o serviço de fundos demora mais para quem tem mais fundos.

```python rodar
fundos = [0, 0, 1, 1, 2, 2, 3, 5, 8, 18]


def tempo(qtd):
    return 100 + 60 * qtd


def painel(prazo):
    vieram = [q for q in fundos if tempo(q) <= prazo]
    media = sum(vieram) / len(vieram)
    return len(vieram), media


print(f"média verdadeira: {sum(fundos) / len(fundos):.1f} fundos")
for prazo in (200, 400, 700, 1200):
    n, media = painel(prazo)
    print(f"prazo {prazo}: {n} de 10 responderam, média {media:.1f}")
```

A média verdadeira é 4. Com prazo de 400 ms, oito de dez responderam, uma taxa que muita gente acharia boa, e a média calculada foi 1,8, menos da metade. **O prazo escolheu quem entra na conta, e deixou de fora quem tem mais.** Aumentar o prazo melhora devagar, porque quem falta é sempre o extremo.

Donald Rubin pôs em 1976 a pergunta que falta fazer: o motivo de um dado estar ausente tem relação com o valor dele [@rubin1976]? Se tem, ignorar os ausentes entorta o resultado, e mais dados do mesmo tipo não consertam. Em sistemas, a relação é a regra. Contas grandes são lentas. Clientes antigos têm histórico longo. Regiões com rede ruim perdem mais pedidos.

Duas defesas. Nunca calcule estatística de negócio a partir de respostas compostas com prazo: vá à fonte ou à plataforma de dados. E, quando a composição alimentar um painel, publique ao lado quantos ficaram de fora **e quem são**. "8 de 10" soa melhor do que "faltam os dois maiores".

## Os seis últimos lançamentos de três serviços
O extrato unificado parece mais inocente. Cada serviço devolve os seus lançamentos por data, e a tela mostra os seis mais recentes. Para economizar, alguém pede dois de cada.

```python rodar
fontes = {
    "conta": [28, 27, 26, 25, 24, 3],
    "cartão": [23, 22, 21, 20, 2],
    "investimentos": [19, 1],
}


def ultimos(k, por_fonte):
    juntos = []
    for dias in fontes.values():
        juntos += dias[:por_fonte]
    return sorted(juntos, reverse=True)[:k]


print("certo:          ", ultimos(6, 99))
print("2 de cada fonte:", ultimos(6, 2))
print("6 de cada fonte:", ultimos(6, 6))
```

Pedir dois de cada mostrou o dia 1 e escondeu os dias 26, 25 e 24. A tela está cheia, ordenada e errada. Nenhum teste com dados bem distribuídos pega isso.

::: teorema Quanto pedir de cada um
Para obter os $k$ primeiros da união de várias listas ordenadas pela **mesma** chave, é suficiente juntar os $k$ primeiros de cada lista. E pedir menos que $k$ a alguma lista pode falhar.
:::

::: demonstracao
**É suficiente.** Seja $x$ um dos $k$ primeiros da união, vindo da lista $L$. Se $x$ não estivesse entre os $k$ primeiros de $L$, haveria pelo menos $k$ itens de $L$ à frente dele. Eles também estão na união, e $x$ não estaria entre os $k$ primeiros. Contradição.

**É preciso.** Se todos os $k$ primeiros da união vierem de $L$, pedir $j < k$ a $L$ perde $k - j$ deles. $\blacksquare$
:::

O preço cresce com a página. Para a segunda página de seis, são doze de cada; para a décima, sessenta. A saída é um marcador: "a partir do dia 23, os próximos seis", em lugar de "pule seis". Cada serviço continua de onde parou.

A coisa muda de figura quando a ordem depende de **dois** serviços: ordenar fundos por uma nota que soma rendimento, de um, com risco, de outro. Aí os $k$ melhores de cada lista não são suficientes, porque o campeão da soma pode ser o sétimo nas duas. Ronald Fagin, Amnon Lotem e Moni Naor resolveram esse problema em 2001. O algoritmo desce as listas em paralelo, busca a nota que falta de cada item visto e para quando o pior dos $k$ guardados já é tão bom quanto o melhor que ainda poderia aparecer. Eles provam que nenhum algoritmo correto do mesmo tipo faz muito menos acessos, em nenhuma base [@fagin2002, p. 1]. O método exige que o dono ofereça duas portas: a lista em ordem e a busca por código. Se ele só oferece uma, a composição não é o lugar para essa pergunta.

E a falta de uma lista? Com a mesma chave, a página parcial é de novo uma omissão, e "últimos lançamentos" vira afirmação falsa. Diga de quais serviços são.

## A soma de dois instantes não é o saldo de nenhum
O saldo é lido às 10h em ponto. Os investimentos, um instante depois. Entre os dois, a pessoa aplicou 500.

```python rodar
def ler(ordem, minuto_da_transferencia):
    saldos = {"conta": 840, "investimentos": 5000}
    visto = {}
    for minuto, parte in enumerate(ordem):
        if minuto == minuto_da_transferencia:
            saldos["conta"] -= 500
            saldos["investimentos"] += 500
        visto[parte] = saldos[parte]
    return visto, sum(visto.values())


print("verdade: 5840 antes e depois")
print("conta primeiro:", *ler(["conta", "investimentos"], 1))
print("conta por último:", *ler(["investimentos", "conta"], 1))
print("sem transferência:", *ler(["conta", "investimentos"], 9))
```

A pessoa tem 5.840 antes, durante e depois. A tela mostrou 6.340 em uma ordem e 5.340 na outra. Nenhum serviço errou, nenhuma chamada falhou, nenhuma parte faltou. **É uma resposta completa e falsa**, e a única das três faltas que não deixa rastro.

::: teorema O erro é o que atravessou a fronteira
Sejam $B(t)$ e $I(t)$ os saldos de duas contas cuja soma só muda por transferências entre elas, feitas em um passo só. Se o compositor lê $B$ em $t_1$ e $I$ em $t_2 > t_1$, a soma lida difere da verdadeira exatamente pelo valor líquido transferido de $B$ para $I$ entre $t_1$ e $t_2$.
:::

::: demonstracao
Seja $\Delta$ o valor líquido transferido de $B$ para $I$ em $(t_1, t_2]$. Então $I(t_2) = I(t_1) + \Delta$. A soma lida é $B(t_1) + I(t_1) + \Delta$. A verdadeira é $B(t_1) + I(t_1)$, constante por hipótese. A diferença é $\Delta$. $\blacksquare$
:::

O teorema diz três coisas úteis. Se nada atravessou, a soma está certa, e isso é quase sempre: a janela entre as leituras costuma ter milissegundos. O erro cresce com a **distância entre as leituras**, e não com a idade delas. Dois saldos de ontem, lidos do mesmo instante, somam certo. E a distância real é maior do que parece: se um dos serviços guarda respostas por 60 segundos, $t_2 - t_1$ pode chegar a 60 segundos.

Na vida real falta uma hipótese. A transferência entre dois serviços quase nunca é um passo só: sai de um, viaja, entra no outro. Durante a viagem, a soma cai de verdade, para qualquer observador. O remédio é contar o que está em trânsito como uma parte da tela, "500 a caminho". É o mesmo dinheiro que o contador chama de valores em trânsito, e ele é visível em uma [aula:saga] bem desenhada.

```svg alt="Duas linhas do tempo. A conta tem 840 e passa a 340; os fundos têm 5.000 e passam a 5.500. O compositor lê a conta antes da transferência e os fundos depois, e soma 6.340" legenda="Os círculos são as duas leituras. A transferência passou entre elas, e o mesmo dinheiro foi contado duas vezes."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M90 60H386" stroke="#6aaeff" stroke-width="4"/><path d="M90 160H386" stroke="#34d399" stroke-width="4"/><text x="80" y="58" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">conta</text><text x="80" y="158" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">fundos</text><text x="150" y="42" font-size="15" text-anchor="middle" fill="#6aaeff">840</text><text x="316" y="42" font-size="15" text-anchor="middle" fill="#6aaeff">340</text><text x="150" y="194" font-size="15" text-anchor="middle" fill="#34d399">5.000</text><text x="316" y="194" font-size="15" text-anchor="middle" fill="#34d399">5.500</text><path d="M230 60V148" stroke="#facc15" stroke-width="3"/><path d="M230 158l-7 -13h14z" fill="#facc15"/><text x="240" y="114" font-size="15" text-anchor="start" fill="#facc15">500 passam</text><circle cx="150" cy="60" r="13" fill="#e6edf3"/><text x="150" y="65" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="316" cy="160" r="13" fill="#e6edf3"/><text x="316" y="165" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><text x="14" y="226" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Lê 1, depois 2: 840 + 5.500 = 6.340</text><text x="14" y="250" font-size="16" text-anchor="start" fill="#e6edf3">Verdade, o tempo todo: 5.840</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M230 60V150"/></circle></svg>
```

O que fazer, do mais barato ao mais caro:

1. **Não somar.** Mostrar cada parte com a sua hora. Duas verdades separadas são melhores que uma soma falsa.
2. **Ler do mesmo instante.** Cada dono aceita a pergunta "como estava às 10h?". Exige guardar versões. Dan Ports e colegas construíram um cache nessa linha: tudo o que uma transação lê reflete um mesmo retrato do banco, um pouco antigo e coerente, com um limite de idade escolhido por quem pede. Um site de leilões ganhou até 5,2 vezes em vazão, só um pouco menos do que com um cache sem a garantia [@ports2010, p. 1-3].
3. **Ter um dono da soma.** Um serviço que recebe os fatos e mantém o total, como em [aula:leituramodelo]. Ali estão também a definição de página coerente e a leitura na posição comum.

Troque a ordem das palavras da reunião. Em vez de "queremos o dado em tempo real", pergunte: "preferem fresco ou coerente?". Para conferir se o depósito caiu, fresco. Para o total que vai a um contrato, coerente.

## Quanto esperar por uma parte opcional
De onde vem o 400? Em geral, de um número redondo. Existe uma conta. Esperar mais traz a parte com mais frequência e faz **todo mundo** esperar mais. Dê à parte um valor, dê à espera um preço, e o melhor prazo aparece.

O programa usa dez tempos de resposta medidos (inventados) e um preço de 1 ponto por 100 ms de espera.

```python rodar
tempos = [90, 110, 130, 150, 180, 240, 320, 480, 900, 2500]


def saldo(prazo, valor, por_100ms):
    chegou = sum(t <= prazo for t in tempos) / len(tempos)
    espera = sum(min(t, prazo) for t in tempos) / len(tempos)
    return valor * chegou - por_100ms * espera / 100


for valor in (2, 5, 20):
    melhor = max([0] + tempos, key=lambda p: saldo(p, valor, 1))
    print(f"parte vale {valor}: melhor prazo {melhor} ms")
    for p in (240, 480, 2500):
        print(f"   com {p} ms: {saldo(p, valor, 1):.1f}")
```

Uma parte que vale 5 pontos merece até 480 ms. Uma que vale 20 merece esperar até o fim. E a que vale 2 tem prazo **zero**: não vale nem a espera de 90 ms do caso mais rápido. Prazo zero quer dizer tirá-la do caminho da tela. Carregue depois, ou não carregue.

A regra por trás: vale estender o prazo de $d$ para $d'$ enquanto o ganho $v \cdot \Pr[d < T \le d']$ superar o preço da espera extra, que só é paga por quem ainda está esperando. O último trecho desta lista, de 900 a 2.500 ms, compra 10% das respostas ao preço de até 1.600 ms. Só uma parte muito valiosa justifica.

Os valores são julgamento, e esse é o ponto. A conta obriga a dizer, antes, que as ofertas valem menos do que o cartão. Sem ela, todas as partes têm o mesmo prazo, e a parte de quem está mais acima no organograma vira obrigatória.

## "Opcional" é um termo da ficha, e alguém o ouve como veredito
A conta acima obriga a dizer que uma parte vale menos do que outra. Quem cuida daquela parte também escuta. A cena é composta e fictícia, com números inventados.

Uma empresa de bicicletas compartilhadas vai refazer a tela "liberar bicicleta". Ela junta três serviços: Estações diz quantas bicicletas há ali, Conta confere o crédito, e Rotas sugere o caminho. Laís, que desenha o compositor, leva a ficha pronta à reunião. Na linha de Rotas está escrito "opcional".

Benício coordena Rotas, com cinco pessoas. "Opcional é o que se corta quando falta dinheiro", diz. "Rotas é o coração do produto." Laís responde com o número que trouxe. A tela abre 62 mil vezes por dia útil, e Rotas não responde em 1,3% delas. Se fosse obrigatória, 806 aberturas por dia terminariam com alguém a pé, ao lado de uma bicicleta livre. Benício repete que Rotas importa. Laís repete o número. Odete, a diretora, encerra: "depois vocês se acertam".

Os dois falavam de coisas diferentes, e cada um tinha razão na sua. Laís descrevia uma manhã de falha. Benício pensava no orçamento: no ano anterior, uma área que Odete chamou de "acessória" perdeu duas vagas. Ninguém tinha dito que a palavra da ficha não servia para aquilo.

### O fato que não apareceu na reunião
No dia seguinte, Laís foi procurá-lo sem a ficha. Fez outra pergunta: "quando Rotas não responde, qual é a pior coisa que pode acontecer com quem pedala?".

A resposta veio na hora. Há quatro trechos fechados por obra, e 2,1% das viagens passariam por um deles. O aviso sai de Rotas. Sem ele, cerca de 17 daquelas 806 pessoas seguiriam para um trecho fechado.

"Por que você não disse isso ontem?" "Você estava provando que eu não faço falta. Ia parecer desculpa."

Corinne Bendersky e Nicholas Hays estudaram esse tipo de disputa, em que se discute a posição de cada um no grupo, e não a tarefa. Ela prejudicou o desempenho dos grupos e atrapalhou a troca de informação mais do que outros tipos de conflito [@bendersky2012]. Lemos o resumo. São grupos de trabalho, e não donos de serviços; a leitura da cena por esse estudo é da aula. Cuidado também com o uso contrário. Quem insiste nem sempre disputa lugar. Às vezes "isto é importante" quer dizer só isso, e faltou alguém perguntar "importante para quem, e em que hora?".

### Partir a parte
Obrigatória, Rotas protege 17 pessoas e deixa 806 sem bicicleta. Opcional, como na ficha, faz o inverso. Laís propõe separar o que estava junto. O **desenho do caminho** passa a ser dispensável para abrir a tela, com prazo curto. O **aviso de trecho fechado** viaja na resposta de Estações, que já é obrigatória e guarda uma cópia da lista, renovada a cada hora.

O arranjo cobra de todos. Estações ganha um dado que não é dela e mais uma rotina para vigiar. Um trecho fechado agora pode levar até uma hora para aparecer. Benício deixa de ser o único caminho do aviso, e diz que isso o incomoda. Laís perde a ficha de uma palavra só: a coluna "obrigatória?" vira "a tela abre sem ela?".

Mudar a palavra não resolve o medo do corte. Isso só Odete podia responder, e Laís pediu por escrito: "a ficha da tela não será usada para decidir verba". Odete aceitou com uma ressalva honesta. A verba de todas as áreas seria revista em março, por outros critérios, e ela não prometia o resultado.

::: exercicio Conte que a tela vai abrir sem ele
Um colega cuida de uma parte que não vai mais segurar a tela. Escreva a pergunta que você faria antes de decidir e, depois, a mensagem, em até seis frases.
:::
::: solucao
**A pergunta:** "quando a sua parte falta, qual é a pior coisa que acontece com quem está usando?".

**Uma versão da mensagem:** "Benício, a tela vai abrir mesmo quando Rotas não responder: hoje seriam 806 aberturas travadas por dia. Você me contou dos trechos fechados, e por isso o aviso passa a ir junto de Estações, com Rotas escrita como origem. Isto decide o que fazer em uma falha, e não o valor da área. Verba é com a Odete, e já perguntei a ela. O que ainda não vi?"

**Correção, de 0 a 5.** A pergunta vem antes e pode mudar o desenho (2). A mensagem mostra o efeito em quem usa, sem comparar áreas (1). Separa falha de valor e não promete o que você não decide (1). Dá crédito pelo que a pessoa contou (1). "Sua área continua muito importante", sem mais nada, não pontua.
:::

**Um degrau acima.** Uma principal lê cada coluna da ficha perguntando quem pode usá-la contra quem, e resolve isso antes da reunião. Odete precisa reconhecer a parte dela. Foi a palavra "acessória", seguida de duas vagas a menos, que ensinou a empresa a ler criticidade como ameaça. Desde então, todo dono de serviço tem um bom motivo para pedir "obrigatória", e as telas ficam um pouco mais frágeis a cada pedido atendido.

## Quando a conta vira para a cópia pronta
A primeira passada recusou a cópia com tudo junto e disse que ela vence com oito serviços. De onde vem o ponto de virada? Conte o trabalho por segundo.

Uma tela com $n$ partes, aberta $V$ vezes por segundo, gera $nV$ chamadas. Uma cópia pronta gera $V$ leituras e recebe $E$ mudanças por segundo, somadas de todos os donos. A cópia trabalha menos quando
$$ nV > V + E, \quad \text{ou seja,} \quad E < (n - 1)V . $$

Com 3 partes e 50 aberturas por segundo, a cópia ganha se houver menos de 100 mudanças por segundo. Um banco com muitas compras passa disso, e a composição faz sentido. Com 8 partes, o limite sobe para 350. **O que decide é quantas vezes o dado é lido para cada vez que muda**, e o número de partes multiplica essa razão.

A conta mede carga e deixa três coisas de fora. A cópia traz uma projeção para operar, com as horas que [aula:poliglota] ensina a contar. A composição traz a multiplicação das disponibilidades. E a cópia responde a perguntas que a composição não aguenta: a lista de quem **não** tem cartão, a ordenação por dois donos, a soma em um instante. Muitas vezes é esse terceiro motivo, e não a carga, que obriga a mudar.

## Mostrar o último valor que se viu
Entre "não chegou" e o número certo há uma terceira opção: o último valor conhecido. "Investimentos: 5.000, às 8h12." É honesto se três coisas vierem juntas.

1. **A hora do dado**, e não a hora da tela. Elas são diferentes, e a segunda engana.
2. **Um limite de idade** decidido por parte. Um saldo de ontem ajuda quem quer uma ideia. Uma cotação de ontem pode levar a uma ordem errada.
3. **Uma lista do que não se faz com ele.** Mostrar, sim. Somar com partes frescas, não: pelo teorema dos instantes, a distância entre as leituras passa a ser de horas. Aprovar um crédito, não.

Quem pode mudar o valor também importa. Para um fundo que só rende no fim do dia, 8h12 vale tanto quanto agora. Para uma conta com cartão de débito, um minuto já é muito. A pergunta a fazer ao dono do dado é "com que frequência isto muda, e quem sofre se eu mostrar o anterior?". O caminho técnico, com cópia, atraso e posição, está em [aula:leituramodelo] e [aula:lerescrita].

## Cada parte opcional multiplica as telas
Tornar uma parte opcional custou uma palavra no código. O preço aparece em outro lugar: no número de telas que podem existir.

::: teorema Crescimento das telas
Com $n$ partes, cada uma podendo estar em $s$ estados, existem $s^n$ telas distintas.
:::

::: demonstracao
Cada parte escolhe um dos $s$ estados sem depender das outras. O número de combinações é o produto $s \times s \times \dots \times s$, com $n$ fatores. $\blacksquare$
:::

Com quatro partes e três estados (veio, atrasou, não existe), são 81 telas. Ninguém desenha 81. Duas saídas se somam.

A primeira é de desenho: **fazer cada parte falhar no próprio quadro**. Se o cartão ausente só muda o quadro do cartão, há 4 partes vezes 3 estados, 12 desenhos, e as combinações saem de graça. As 81 voltam quando um quadro depende do outro: um total, uma frase como "você tem tudo em dia", um botão que só aparece se três partes vieram. Cada dependência dessas precisa de motivo.

A segunda é de teste. Defeitos de combinação costumam aparecer quando **dois** estados se encontram. Cobrir todo par é muito menos do que cobrir tudo.

```python rodar
from itertools import combinations, product

estados = ("veio", "atrasou", "não existe")
partes = ("cartão", "fundos", "ofertas", "seguro")
todas = list(product(estados, repeat=len(partes)))


def pares(tela):
    return set(combinations(enumerate(tela), 2))


faltam = set().union(*(pares(t) for t in todas))
escolhidas = []
while faltam:
    melhor = max(todas, key=lambda t: len(pares(t) & faltam))
    escolhidas.append(melhor)
    faltam -= pares(melhor)
print("telas possíveis:", len(todas))
print("telas que cobrem todo par de estados:", len(escolhidas))
for t in escolhidas[:3]:
    print("  ", dict(zip(partes, t)))
```

O programa escolhe, a cada passo, a tela que cobre mais pares ainda não vistos. **Nove testes no lugar de 81.** Menos que nove é impossível: duas partes com três estados formam nove pares, e cada tela cobre um deles. O método não garante achar um defeito que só apareça com três estados juntos. É um bom começo para a esteira, e as telas mais prováveis entram à parte.

# quebre
## O dia em que contas apareceram com zero
Em 2 de outubro de 2024, clientes do Bank of America abriram o aplicativo e viram saldo zero. Os relatos em um site que coleta queixas passaram de 20 mil no pico [@ktvu2024]. Uma pessoa escreveu que cinco contas, somando mais de 20 mil dólares, mostravam zero. Outra contou que a dívida aparecia direitinho [@abc72024]. O banco reconheceu que alguns clientes tinham problema para ver contas e saldos, disse que o caso estava em grande parte resolvido e **não explicou a causa** [@abc72024].

Não sabemos se foi um `or 0`. Não dá para atribuir o incidente ao defeito desta aula, e esta aula não o faz. O que se pode usar é o efeito. Para outro cliente, no mesmo dia, a mensagem dizia que o saldo podia estar temporariamente indisponível [@abc72024]. As duas telas descrevem a mesma falta. Uma pessoa esperou. A outra achou que tinha sido roubada.

O detalhe da dívida mostra o pior arranjo: a parte que assusta chegou, a que tranquiliza não. Um resultado parcial não é neutro. Ele conta uma história, e a história depende de **qual** parte faltou.

## A alternativa que derrubou o que funcionava
Diante de uma falta, há uma tentação mais esperta que o zero: buscar o dado por outro caminho. Jacob Gabrielson conta o que isso custou à Amazon por volta de 2001. A página de produto mostrava o prazo de entrega, lido de um cache em cada servidor. Se o cache falhasse, o servidor consultava o banco direto. Funcionou por meses. Um dia, os caches falharam quase juntos, todos os servidores foram ao banco, o banco travou, e o site inteiro saiu do ar. O mesmo banco servia os centros de distribuição, que pararam no mundo todo [@gabrielson2019].

A falha original era uma frase a menos na página. **O plano B transformou uma parte ausente em nenhuma parte presente.** O argumento do autor contra planos B distribuídos tem quatro pontos: são difíceis de testar, podem falhar também, costumam piorar o incidente e guardam defeitos que só aparecem meses depois [@gabrielson2019].

Compare com a omissão. Deixar de mostrar o prazo de entrega não exige nada de ninguém. Não gera carga, não tem código raro, não falha. Entre os remédios para uma parte opcional, **mostrar que falta é o único que fica mais leve quando tudo fica pesado**. Por isso ele vem antes do plano B, e não depois. O último valor conhecido é um meio-termo seguro só se já estiver à mão, sem pedir a ninguém.

## Uma descrição de capítulo parou os audiolivros
O erro também acontece no sentido oposto: tratar como indispensável o que não é. Christopher Meiklejohn reconstruiu, na tese de doutorado que defendeu na Carnegie Mellon em 2024, um incidente que a própria Audible contou em público. Para tocar um audiolivro, o sistema buscava o áudio e também os metadados, com as informações dos capítulos. O código supunha que, se o áudio existe, os metadados existem. Um dia, para um livro popular, os metadados não estavam lá. A causa disso não foi divulgada [@meiklejohn2024, p. 28-29].

O serviço devolveu um erro genérico. O aplicativo entendeu que era passageiro e repetiu. Quando desistiu, a pessoa tocou de novo. As repetições de muita gente, por um pedido que nunca daria certo, esgotaram a capacidade e derrubaram o aplicativo [@meiklejohn2024, p. 29].

**O áudio estava disponível o tempo todo.** Faltava o nome dos capítulos. Três decisões desta aula teriam mudado a história, na nossa leitura: marcar os metadados como opcionais, dizer "não existe" em vez de "falhou" e não repetir o que não é passageiro.

A tese traz ainda uma definição mais fina do que a da primeira passada. Uma dependência é obrigatória ou opcional em **um lugar da chamada, com aqueles argumentos**, e não por natureza do serviço [@meiklejohn2024, p. 26]. O cartão é opcional na tela inicial e obrigatório na tela "pagar fatura". Uma lista única de "serviços críticos" não serve para compor.

## O campo obrigatório que apaga a tela
Quem compõe com GraphQL recebe o resultado parcial de fábrica. A especificação de setembro de 2025 diz que, se um campo falha, a resposta traz `null` no lugar dele e uma lista de erros com o caminho de cada um [@graphql2025, seção 7]. É o envelope da parte anterior, quase pronto.

Há uma armadilha na palavra "obrigatório". Se o esquema declara que um campo **nunca** é nulo e ele falha, o erro sobe para o objeto que o contém. Se esse também não pode ser nulo, sobe mais [@graphql2025, seção 6.4.4]. O programa imita só essa regra.

```python rodar
def montar(tipo, dado):
    if tipo == "valor":
        return dado
    saida = {}
    for campo, (sub, obrigatorio) in tipo.items():
        valor = montar(sub, dado[campo])
        if valor is None and obrigatorio:
            return None
        saida[campo] = valor
    return saida


dado = {"saldo": 840, "fundos": {"total": None, "nome": "Alameda"}}
folha = "valor"
fundos = {"total": (folha, True), "nome": (folha, True)}

for marca in (False, True):
    tela = {"saldo": (folha, True), "fundos": (fundos, marca)}
    print(f"fundos obrigatório = {marca}:", montar(tela, dado))
```

O dado que falta é o mesmo: o total dos fundos. Com o objeto `fundos` opcional, a tela perde os fundos e guarda o saldo. Com `fundos` obrigatório, a tela inteira vira nada. O saldo, que estava certo, sumiu junto.

Repare também no primeiro caso: o nome do fundo, que tinha chegado, desapareceu por causa do total. **"Nunca é nulo" no esquema quer dizer "sem isto, apague quem está em volta".** A pessoa que escreve o esquema costuma pensar em outra coisa: "no banco, esta coluna é obrigatória". São perguntas diferentes. Um dado pode existir sempre e nem sempre chegar. Em um campo que vem de outro serviço, a marca de obrigatório é a decisão da primeira passada, saldo sim, cartão não, e deve ser tomada com o negócio.

## Uma resposta que diz 200 e chegou pela metade
A tela saiu com duas das três partes. Que código o compositor devolve? Quase sempre 200, de sucesso. O 206, "conteúdo parcial", parece feito para isso e não é: a norma da HTTP o reserva para quem pediu um intervalo de bytes de um arquivo [@rfc9110, seção 15.3.7].

Usar 200 é defensável, porque a composição funcionou como projetada. Três consequências precisam ser tratadas.

- **O cache guarda o buraco.** Uma tela sem investimentos, guardada por cinco minutos, mostra a falta por cinco minutos depois que o serviço voltou. Resposta parcial não se guarda, ou se guarda por segundos.
- **O alarme não toca.** Se o painel conta erros 500, um serviço opcional morto há três dias aparece como 100% de sucesso. Armando Fox e Eric Brewer deram nome às duas medidas em 1999: **rendimento** é a chance de o pedido ser respondido; **colheita** é a fração dos dados que entrou na resposta [@foxbrewer1999]. Quem só mede rendimento vê a tela inicial perfeita. Meça a colheita por parte: em que fração das telas o cartão veio?
- **Outro programa acredita.** Um robô que lê a tela para gerar um relatório não vê o aviso cinza no canto. O estado precisa estar no dado.

Com a colheita medida, "opcional" ganha um limite. Combine um número com o dono da parte: investimentos pode faltar em até 1% das telas do mês. Acima disso, o serviço está quebrado, mesmo com a tela no ar. Sem esse número, tornar uma parte opcional é um jeito educado de parar de cuidar dela.

## O compositor pergunta demais
Toda abertura de tela vira uma chamada em cada dono. Para dentro da empresa, isso é carga. Para fora, pode ser **proibido**. O manual do Open Finance limita quantas vezes por mês uma instituição pode consultar os dados de cada cliente. Para saldo e limites da conta, são 420 chamadas ao mês, e o que passar disso é recusado com o código 423 [@bcb615, p. 11].

Faça a conta: 420 por mês de 30 dias são **14 por dia**. Uma pessoa ansiosa, que puxa a tela para atualizar no dia do salário, gasta isso em uma manhã. Um aplicativo que consulta a cada abertura vai mostrar buracos no fim do mês, justamente para quem mais usa.

A composição pura não serve aqui. O desenho que cabe guarda cada resposta com a hora, mostra "às 9h40" e só pergunta de novo quando a pessoa pede ou quando o dado passou da idade combinada. O limite de quem fornece **escolheu a arquitetura**. Procure o limite antes de desenhar, porque ele raramente aparece na documentação da tela.

## A parte que chega depois, e quem não a vê
Preencher a tela aos poucos parece resolver tudo: o saldo aparece já, investimentos entra quando vier. Três cuidados.

**Nada do que apareceu se move.** Reserve o espaço de cada parte com o tamanho dela. Um botão que desce no instante do toque leva a pessoa para outro lugar, e em um banco esse lugar pode ser "confirmar".

**Quem usa leitor de tela precisa saber que mudou.** As diretrizes de acessibilidade pedem que mensagens de estado possam ser anunciadas por tecnologia assistiva sem tirar o foco de onde a pessoa está [@wcag413]. "Investimentos indisponível agora" é uma mensagem assim. Se ela só existe como um quadro cinza, parte das pessoas recebe a tela incompleta **sem** o aviso, que é a versão mentirosa.

**A falta precisa parecer falta.** Hayeong Song e Danielle Szafir testaram, com pessoas recrutadas pela internet, formas de preencher e de mostrar dados ausentes em gráficos de linha e de barra. A forma escolhida pode mudar o que a pessoa pensa da qualidade do dado e a confiança na própria conclusão [@song2019]. Lemos o resumo. Para a tela do banco, a direção é clara: um traço ligando dois meses com o mês do meio ausente, sem marca, convida a uma certeza que o dado não dá.

**Mostrar o trabalho ajuda, e pode ser abusado.** Ryan Buell e Michael Norton fizeram cinco experimentos com sites simulados de viagem e de namoro. Quando o site mostrava o esforço que fazia, as pessoas chegavam a preferir esperar mais a receber na hora o mesmo resultado [@buell2011]. "Consultando 5 bancos: 3 responderam" informa e acalma. A mesma técnica com uma barra falsa, que anda sem nada acontecer, usa o achado contra a pessoa. A linha é nítida: mostre só etapas que existem.

No Brasil, há um dever geral por trás. O Código de Defesa do Consumidor lista entre os direitos básicos a informação adequada e clara sobre produtos e serviços, com especificação correta de quantidade [@cdc1990, art. 6º, III]. Um saldo zero para quem tem dinheiro não parece caber aí. O enquadramento de um caso é trabalho para uma pessoa advogada.

## Quem tem a chave de todas as portas
O compositor fala com saldo, cartão, investimentos e seguro. Se cada serviço confia nele de olhos fechados, ele vira o lugar mais valioso do banco para um invasor, e um defeito de código nele mostra o saldo de uma pessoa a outra.

O remédio é passar adiante a identidade de **quem pediu**, e cada dono conferir se aquela pessoa pode ver aquele dado. O compositor junta o que ela já podia ver separado. Ele não ganha poder nenhum por juntar. E há um efeito que aparece só na soma: duas informações inofensivas, lado a lado, podem revelar uma terceira. Bairro em um serviço, profissão em outro e horário de compras em um terceiro descrevem alguém. Antes de juntar para uma tela interna, pergunte se quem vai olhar precisa do conjunto.

# agora
## A ficha da tela
Preencha antes de escrever código, com quem responde pelo negócio na sala. O exemplo é a tela inicial do Banco Alameda.

| Parte | Dono | Obrigatória? | Prazo | Se faltar, a tela diz | Aceita valor antigo? | Falta aceitável |
|---|---|---|---|---|---|---|
| Saldo | Contas | Sim | 400 ms | A tela não abre; oferece tentar de novo | Não | 0,1% |
| Cartão | Cartões | Não | 400 ms | "Fatura indisponível agora" | Até 1 hora, com a hora | 1% |
| Investimentos | Fundos | Não | 400 ms | "Indisponível. Último valor às 8h12" | Até 1 dia, com a hora | 2% |
| Total | Compositor | Não | depende | Não aparece | Nunca | acompanha as partes |
| Ofertas | Marketing | Não | zero | Nada | Não se aplica | qualquer |

Três colunas costumam faltar nas fichas que se veem por aí. A do que a tela **diz**, porque alguém sempre acha que é detalhe de texto. A do total, porque ninguém é dono dele. E a última, que transforma "opcional" em compromisso.

## O que pedir a cada dono
A composição boa depende de coisas que só o dono pode oferecer. Leve esta lista à conversa, e peça só o que a sua tela usa.

| Peça | Para quê | Sem isso |
|---|---|---|
| Consulta em lote, com a lista do que faltou | Trocar N chamadas por uma | A carga dele cresce com as linhas da sua tela |
| Respeito ao prazo que chega no pedido | Não trabalhar à toa | Trabalho sem leitor, no pior dia |
| "Não existe" diferente de "falhou" | Escolher a frase certa | Repetição do que nunca vai dar certo |
| A hora do dado em cada resposta | Mostrar a idade e recusar somas | Partes de instantes distintos sem ninguém saber |
| Marcador de página estável | Extrato unificado | Itens pulados e repetidos |
| Leitura "como estava em" | Somar com segurança | Só resta não somar |
| O limite de chamadas, por escrito | Desenhar com cópia desde o início | Descoberta no fim do mês |

As quatro primeiras são baratas. A sexta é cara, porque obriga a guardar versões, e só se pede quando há uma soma que importa. Ofereça algo em troca: o compositor promete o número máximo de chamadas por segundo e avisa antes de uma campanha.

## Quatro testes que cabem em uma tarde
Uma tela composta costuma ter teste para o dia em que tudo responde. A tese de Meiklejohn chama de latente o defeito que já está no código e só aparece quando uma dependência falha, muitas vezes já em produção [@meiklejohn2024, p. 29]. Quatro testes o trazem para antes.

1. **Uma parte de cada vez.** Para cada parte opcional, faça a chamada falhar e confira duas coisas: as outras continuam na tela, e a frase da falta é a da ficha.
2. **A lenta, e não a morta.** Faça a parte responder depois do prazo. É um caminho diferente do erro imediato, e é onde o prazo esquecido aparece. Na reconstrução do serviço de vídeo, um dos defeitos semeados é exatamente este: um serviço espera 10 segundos por outro, enquanto quem o chamou desiste em 1 [@meiklejohn2024, p. 43].
3. **A vazia de verdade.** Uma pessoa que não tem cartão, com o serviço no ar. A tela precisa ser diferente da do primeiro teste. Se forem iguais, o "não sei" e o "não tem" viraram a mesma coisa em algum ponto.
4. **Tudo opcional fora.** Com as três partes opcionais ausentes, a tela ainda serve para alguma coisa? Se a resposta for não, uma delas é obrigatória, e ninguém tinha notado.

## Exercícios
::: exercicio 1. O caminho
Uma tela chama A (100 ms), B (200, depois de A), C (150), D (120, depois de B e de C) e E (300). (a) Quanto a tela espera? (b) Qual é o caminho crítico? (c) Acelerar B para 100 ms ajuda quanto? (d) Com prazo de 350 ms, o que fica de fora?
:::
::: solucao
(a) A termina em 100, B em 300, C em 150, D em 420, E em 300. A espera é **420**. (b) A, B, D. (c) B passaria a terminar em 200 e D em 320. A espera cai para 320, um ganho de 100. Se B caísse para zero, D terminaria em 270, porque ainda espera C até 150 e A até 100, e a espera passaria a ser 300, de E: o caminho crítico muda de dono. (d) Só D.
:::

::: exercicio 2. O orçamento
Prazo de tela: 600 ms. O compositor gasta 50 ms antes de chamar e precisa de 30 para montar no fim. A rede leva 15 ms em cada sentido. Que limite ele deve passar ao serviço chamado?
:::
::: solucao
A resposta precisa estar de volta em $600 - 30 = 570$. Ela sai do serviço 15 ms antes, em 555. O pedido sai em 50 e chega em 65. O serviço tem $555 - 65 = 490$ **ms**. Passar 600, o prazo cheio, daria a ele 110 ms de trabalho sem leitor. Passar 550 (600 menos 50) ainda daria 60.
:::

::: exercicio 3. O que ainda é verdade?
O serviço de dívidas não respondeu. Classifique cada frase como segura, segura com ressalva ou proibida: (a) "Você tem 2 contas"; (b) "Seu patrimônio: 12.000"; (c) "Você está em dia"; (d) "Sua conta com maior saldo é a poupança"; (e) "Você gastou menos que no mês passado", com o cartão deste mês ausente.
:::
::: solucao
(a) **Segura**, porque contas vieram inteiras. (b) **Proibida.** Patrimônio subtrai dívidas; sem elas, o número nem é um piso. (c) **Proibida.** É um "não há atraso", e a fonte que poderia negar está fora. (d) **Segura**: só usa contas. (e) **Proibida.** Compara um total incompleto com um completo, e a falta empurra sempre para o mesmo lado, o da boa notícia. É o erro mais comum desta lista em painéis de verdade.
:::

::: exercicio 4. A segunda página
Quatro serviços devolvem avisos por data. A tela mostra 10 por página. (a) Quantos pedir de cada um para montar a página 1? E a página 5, com "pule 40"? (b) Qual é o total de itens lidos na página 5? (c) O que muda com marcador por data? (d) O que pode dar errado se dois avisos têm a mesma data e hora?
:::
::: solucao
(a) 10 de cada na primeira. Na quinta, 50 de cada. (b) 200 itens lidos para mostrar 10. (c) Pede-se a cada um "10 anteriores a esta data": 40 lidos, em qualquer página. (d) Se a página termina entre dois avisos de mesma data, "anteriores a" pula o segundo, e "anteriores ou iguais" repete o primeiro. O marcador precisa de desempate, como data mais código do serviço mais número do aviso.
:::

::: exercicio 5. Quanto dinheiro atravessa
O compositor lê a conta agora, e o serviço de investimentos responde com um valor guardado há até 90 segundos. Em um dia de pagamento, uma cliente aplica 300 a cada 10 minutos, por 1 hora. (a) Qual é o erro máximo da soma? (b) Qual é a chance de uma tela aberta ao acaso nessa hora mostrar soma errada, se o valor guardado tem sempre 90 segundos? (c) Mostrar "às 10h02" ao lado de investimentos corrige a soma?
:::
::: solucao
(a) Em 90 segundos cabe no máximo uma aplicação. O erro é de **300**, para menos: o dinheiro já saiu da conta e ainda não aparece no investimento guardado. (b) Cada aplicação estraga as telas abertas nos 90 segundos seguintes. São 90 em cada 600 segundos, **15%**. (c) Não. A hora avisa que a **parte** é antiga. A soma continua sendo de dois instantes. Ou se lê a conta também como estava às 10h02, ou não se soma.
:::

::: exercicio 6. Prove a regra da ordem
Duas contas trocam dinheiro só no sentido de $B$ para $I$. Mostre que ler $B$ primeiro nunca mostra uma soma menor que a verdadeira, e que ler $I$ primeiro nunca mostra uma maior. Qual ordem você escolheria para uma tela que diz "disponível para gastar"?
:::
::: solucao
Lendo $B$ em $t_1$ e $I$ em $t_2 > t_1$, o teorema dá erro igual a $\Delta$, o valor que foi de $B$ para $I$ no intervalo. Como só há transferências nesse sentido, $\Delta \ge 0$, e a soma lida é maior ou igual à verdadeira. Lendo $I$ primeiro, em $t_1$, e $B$ em $t_2$: $B(t_2) = B(t_1) - \Delta$. A soma lida é $I(t_1) + B(t_1) - \Delta$, menor ou igual à verdadeira. $\blacksquare$

Para "disponível para gastar", prefira errar para menos: leia $I$ primeiro. A pessoa que acha que tem 500 a menos adia uma compra. A que acha que tem 500 a mais pode entrar no cheque especial. A ordem só ajuda enquanto o dinheiro anda em um sentido. Com os dois, o erro pode ir para qualquer lado.
:::

## Um caso de qualificação
::: exercicio 7. O painel do posto de saúde
A Secretaria de Saúde de Vila Nova, fictícia, quer uma tela para a enfermagem na triagem: identificação, alergias, remédios em uso, últimas consultas e vacinas. São cinco serviços de três fornecedores.

Os fatos:
- Alergias responde em 80 ms e fica fora do ar 2 horas por mês. Remédios em uso vem de um sistema estadual, com 95% das respostas em até 3 segundos.
- A coordenação quer a tela em 1 segundo. A enfermagem diz que "tela pela metade é pior que papel".
- O fornecedor da tela propõe mostrar "Nenhuma alergia registrada" quando o serviço não responde, "para não assustar".
- A direção sugere copiar tudo para um banco próprio toda noite.
- A triagem atende 40 pessoas por hora e não pode parar.

Escreva a recomendação em uma página.
:::
::: solucao
Não há resposta única. Uma boa resposta passa por aqui.

**A frase do fornecedor é o centro do caso.** "Nenhuma alergia registrada" é uma afirmação com "não" dentro, feita sem a fonte. Pode levar alguém a receber o remédio errado. A tela precisa de três estados visíveis e bem diferentes: a lista de alergias; "o serviço respondeu e não há registro"; "**não foi possível consultar** alergias: pergunte à pessoa". O terceiro traz uma ação, e não só um aviso.

**Obrigatória não quer dizer "bloqueia a tela".** Se alergias está fora por duas horas, impedir a triagem prejudica 80 pessoas. A resposta útil separa dois sentidos: obrigatória **para abrir** (só a identificação) e obrigatória **para decidir** (alergias, antes de administrar um remédio). O bloqueio vai para o segundo ponto.

**Remédios em uso não cabe em 1 segundo.** 5% das vezes passa de 3. Dois caminhos: carregar depois, com o espaço reservado e aviso, ou guardar a última resposta com a hora. A pessoa que chega costuma ter ficha; a consulta pode ser disparada **na recepção**, minutos antes da triagem. Mudar o momento da chamada resolve mais do que acelerar.

**A cópia noturna** traz um atraso de até um dia em um dado que muda na consulta de hoje, e cria um segundo lugar com dados de saúde, com o dever de protegê-lo. Pode servir para vacinas e consultas antigas. Não para alergias registradas hoje de manhã.

**Ouvir a enfermagem.** "Pior que papel" é um dado. Pergunte qual parte ausente já causou erro e observe um turno antes de decidir a ordem dos quadros.

**Critérios de correção.** Vale mais: recusar a frase do fornecedor com o motivo certo (3 pontos); separar obrigatória para abrir e para decidir (2); dar prazo, texto e idade máxima a cada parte (2); propor a chamada antecipada ou outra mudança de momento (1); medir a colheita por parte, com limite e dono (1); dizer o que precisa de validação clínica e jurídica (1). Perde pontos quem resolve tudo com "mais disponibilidade".
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Que fração das telas da sua organização sai incompleta, e alguém percebe?

**Método.** Escolha uma tela que junte três ou mais serviços. Durante duas semanas, registre para cada abertura quais partes vieram e quanto levaram. Depois, desligue uma parte opcional em um ambiente de teste e mostre a tela a oito pessoas, em duas versões: com o aviso de falta e com o espaço vazio. Peça que contem o que veem.

**Dado.** A colheita por parte, por hora do dia, e as descrições das pessoas.

**O que o resultado permite.** Comparar o que o painel de erros dizia com o que saiu de fato, e saber se o aviso é entendido como falta ou como "não tenho".

**Ameaças à validade.** Oito pessoas mostram problemas, e não proporções. Colegas de trabalho conhecem o sistema e adivinham. E quem sabe que está em teste lê avisos com mais atenção do que no ônibus.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| Com o prazo repassado, ninguém trabalha depois do fim, fora o tempo de rede | Provado nesta aula |
| Perguntas monótonas omitem; as outras podem mentir | Provado nesta aula; Lang e colegas chegam lá por operador [@lang2014] |
| Para os $k$ primeiros, peça $k$ de cada um | Provado nesta aula |
| O erro da soma é o que atravessou entre as leituras | Provado nesta aula, para transferências de um passo |
| Afirmar o falso é pior do que omitir o verdadeiro | Posição de Libkin, que esta aula adota [@libkin2016] |
| Avisar a falta é melhor do que escondê-la | Opinião da aula, apoiada em casos; não encontramos experimento direto em telas de serviço |
| Planos B costumam piorar incidentes | Experiência relatada por uma empresa [@gabrielson2019] |

## Onde compor: quatro lugares, quatro donos
| Lugar | Ganha | Custa |
|---|---|---|
| No aparelho da pessoa | Cada parte aparece quando chega; nenhuma peça nova | Muitas viagens em rede ruim; o endereço de cada serviço fica exposto |
| No servidor da tela, [aula:bff] | Conhece a tela e decide a falta com ela | Mais um serviço para operar |
| Na porta de entrada, [aula:gateway] | Um lugar só | Regra de tela em peça de todos; o time da porta vira fila |
| Em um serviço com cópia, [aula:leituramodelo] | Uma leitura, com um instante conhecido | Atraso e mais uma projeção para cuidar |

A escolha segue a pergunta "quem sabe o que fazer quando falta uma parte?". Costuma ser o time da tela. Por isso o segundo lugar é o ponto de partida mais comum, e o quarto é o destino quando as partes passam de meia dúzia, quando a pergunta tem "não", "todos" ou ordenação por vários donos, ou quando a soma precisa de um instante.

## O debate de hoje: padrão conservador ou estado explícito?
**Marlow e colegas** descrevem uma prática comum no Facebook: quando a fonte falha, quem programa escolhe entre falhar a conta inteira ou pôr no lugar um **valor padrão conservador** [@marlow2014, p. 9]. **Libkin** levaria o desconhecido até o fim [@libkin2016]. **Gabrielson** desconfia de qualquer desvio pouco usado [@gabrielson2019].

**Meiklejohn** escreve que, para o cliente, é sempre preferível receber uma resposta um pouco incorreta ou incompleta a receber um erro, porque ele pode ir ao concorrente [@meiklejohn2024, p. 33]. O exemplo dele é a página inicial de um serviço de vídeo, que mostra recomendações gerais quando as pessoais não vêm.

"Incompleta" e "incorreta" estão juntas nessa frase, e o critério de Libkin as separa. Para filmes, a diferença é pequena: uma recomendação trocada não engana ninguém sobre a própria vida. Para saldo, alergia e dívida, é toda a questão.

As quatro posições respondem a situações diferentes. O sistema de Marlow identifica conteúdo e age sobre ele. Uma regra precisa responder sim ou não, na hora, e "conservador" tem sentido claro: na dúvida, não bloqueie. A tela do banco não age. Ela informa, e quem decide é a pessoa. Para ela, um padrão conservador é uma informação inventada com boa intenção.

A regra que a aula tira do encontro: **quando a saída é uma ação, defina o padrão com quem responde por ela. Quando a saída é uma informação, mostre o estado.** Muitas telas fazem as duas coisas, e aí o mesmo dado ausente precisa de dois tratamentos.

## A composição sem tela
Um assistente de inteligência artificial que consulta cinco serviços e escreve um parágrafo também é um compositor. Os três contratos valem, e o segundo fica mais difícil. Na tela, o quadro vazio denuncia a falta. Em um texto corrido, a frase sobre investimentos some, e ninguém nota a ausência de uma frase.

Daí uma exigência prática, que é opinião desta aula: a ferramenta que o assistente chama deve devolver o estado com nome, "não foi possível consultar", e nunca uma lista vazia. E a resposta final deve listar o que foi consultado e o que não veio. Não encontramos nesta busca uma medida de com que frequência assistentes tratam uma falha de ferramenta como ausência do dado. É uma boa pesquisa.

## Problemas em aberto
::: aberto Dizer automaticamente o que sobrou de verdadeiro
Lang e colegas classificam o resultado de uma consulta dentro de um banco, onde o sistema vê os operadores [@lang2014, p. 3-4]. Entre serviços, a junção é código comum, e ninguém vê nada. **Pergunta:** dá para marcar cada campo da resposta como certo, piso ou sem sentido a partir do código do compositor? **Método:** anotar os tipos com o estado e propagar pelas operações. **Ameaça:** marcar tudo como incerto é correto e inútil.
:::
::: aberto Um instante para muitos donos
Ports e colegas mostraram leituras coerentes com um cache e um banco só [@ports2010]. Com muitos serviços, cada um com o seu produto, faltam versões guardadas e um relógio comum. **Pergunta:** qual é a menor concessão que cada dono precisa fazer para uma tela ler do mesmo instante? **Ameaça:** a solução pode custar mais do que a cópia pronta que ela evita.
:::
::: aberto Quando a falta engana
Song e Szafir oferecem orientação preliminar para gráficos [@song2019]. **Pergunta:** em telas de dinheiro e de saúde, que forma de aviso faz a pessoa concluir "não sei" em vez de "não tenho"? **Método:** experimento com tarefas de decisão e faltas sorteadas. **Ameaça:** em laboratório, ninguém tem medo de ter perdido o salário.
:::

## O que levar para a segunda-feira
1. Escolha uma tela composta e procure `or 0`, `or []`, `?? 0` e `catch` vazio no código que junta. Cada um é um "não sei" virando afirmação.
2. Para cada parte, escreva: obrigatória para abrir, para decidir ou nenhuma das duas.
3. Descubra se o prazo é repassado ou se cada nível tem o seu.
4. Conte as chamadas de uma abertura. Se o número muda com a quantidade de linhas, há um laço para trocar por lote.
5. Risque da tela as frases com "não", "todos" e "média" que dependem de uma parte opcional, ou esconda-as quando ela faltar.
6. Ponha a colheita de cada parte no painel, com um limite e um dono.
7. Desligue uma parte opcional no ambiente de teste e olhe a tela com alguém que não a construiu.

## O que faria esta aula mudar de opinião
Um experimento com pessoas de verdade mostrando que o aviso de falta assusta mais e ajuda menos do que o último valor sem aviso obrigaria a rever o conselho central. Também mudaria se surgisse, a preço baixo, uma forma de ler vários donos no mesmo instante. Metade desta aula viraria história.

Até lá, o jornal da vila continua ensinando. Ele fecha na hora, deixa o espaço, diz o que falta. E nunca imprime zero grau.
