# ideia
## Autorizar é registrar, e não aprovar
A parte curta disse que a nota só vale depois de autorizada. A norma define a NF-e como documento de existência digital, com validade garantida por duas coisas: a assinatura eletrônica de quem emite e a autorização da administração tributária, dada **antes** do fato que gera o imposto [@sinief0705, cláusula primeira, § 1º].

O que essa autorização garante? Menos do que o nome sugere. A concessão resulta de regras formais e não confirma as informações tributárias da nota [@sinief0705, cláusula quarta, § 3º, I]. O fisco confere a situação de quem emite, a autoria, a integridade, o leiaute e o número [@sinief0705, cláusula sexta]. Uma alíquota errada, em campo bem preenchido, pode passar.

A segunda função é a que mais interessa a quem desenha sistemas. A autorização **identifica de forma única** uma nota pelo conjunto de emitente, número, série e ambiente de autorização [@sinief0705, cláusula quarta, § 3º, II]. Autorizar é, portanto, ocupar um lugar em uma sequência. Quem chega depois com o mesmo lugar é recusado.

::: definicao Chave natural e chave de acesso
A **chave natural** é o que a lei usa para dizer que duas notas são a mesma: estado, emitente, modelo, série e número, dentro de um ambiente de autorização.

A **chave de acesso** é o texto de 44 posições que carrega a chave natural e mais quatro informações: ano e mês da emissão, tipo de emissão, um código numérico de oito posições e um dígito verificador [@moc7, Visão Geral, itens 2.2.6 e 2.2.7].
:::

O código numérico existe por segurança. Todo o resto da chave pode ser deduzido por quem conhece a empresa, e por isso o manual pede que essas oito posições sejam aleatórias [@moc7, Visão Geral, item 2.2.6.1]. Guarde este detalhe. Ele explica a rejeição mais comum do dia que vamos analisar.

## Quatro situações que a tela costuma misturar
"A nota deu problema" pode querer dizer quatro coisas, e cada uma tem dono, prazo e conserto próprios.

| Situação | O que existe no fisco | O que fazer |
|---|---|---|
| Rejeitada | nada: o número continua livre | corrigir a causa e enviar de novo com o mesmo número |
| Autorizada com erro | uma nota válida | carta de correção, cancelamento ou outra nota, conforme o erro |
| Sem resposta | não se sabe | consultar pela chave guardada |
| Emitida em contingência | nada ainda, ou um aviso prévio | transmitir dentro do prazo e acompanhar |

A linha do meio surpreende quem vem de outros sistemas. Depois da autorização, a carta de correção não alcança o que determina o valor do imposto, a troca de remetente ou destinatário nem a data de emissão ou de saída [@sinief0705, cláusula décima quarta-A]. A nota autorizada é um fato publicado. Ela se corrige por **outro fato**, que o manual chama de evento, e não por edição.

Existia uma quinta situação, a denegada, em que o fisco registrava a nota e negava o uso por irregularidade cadastral. Na NF-e, ela virou uma causa de rejeição desde 1º de agosto de 2024 [@sinief0705, cláusula sétima, I, "g" e "h"]. Sistema antigo ainda pode ter esse estado. Leia-o como história, e não como caminho novo.

## Vizinhos que parecem a mesma coisa
- **O DANFE não é a nota.** É o papel que acompanha a carga e facilita a consulta. A nota é o arquivo.
- **Contingência não é rascunho.** A nota em contingência conta como emitida no momento definido pela norma, sob condição: se a autorização não vier, o efeito se desfaz [@sinief0705, cláusula décima primeira, § 12].
- **Reenviar não é emitir em contingência.** Reenviar repete o mesmo pedido ao mesmo lugar. A contingência faz outro pedido, por outra porta.
- **NFC-e é outro modelo.** A nota do consumidor tem número 65, prazos e contingência próprios. Os dados de rejeição que veremos são dela, e avisaremos.

A dúvida sobre um pedido sem resposta, em geral, é o assunto de [aula:falhaparcial]. Aqui ela ganha três elementos que a aula geral não tem: a lei fixa quem pode desempatar, o número é escasso e um caminhão está esperando.

# imagine
## Onde a balsa acerta e o que ela esconde
O rádio acerta no principal: a resposta pode se perder na volta, e quem está no cais não distingue isso de um pedido que nunca chegou.

A história esconde três coisas.

**No cais há uma só capitania.** Na NF-e, o plano para o rádio mudo é chamar **outra** autoridade, que também pode dizer sim. As duas não conversam na hora. A balsa poderia sair com duas liberações.

**A balsa volta, e a mercadoria não.** Se a liberação era errada, a tripulação retorna. A comida entregue no mercado já foi vendida.

**O formulário da balsa não tem dono.** Na empresa tem: alguém responde por cada folha de segurança usada, e essa pessoa quase nunca está no cais às cinco da manhã. A seção "Quebre de propósito" conta essa conversa.

# preveja
## "Sem resposta" costuma ser culpa de quem?
O palpite mais comum é a SEFAZ fora do ar. O manual de boas práticas para emissores de NFC-e, de 2018, sugere olhar para dentro. Ele observa que perto de 70% das empresas não tinham nenhuma emissão em contingência em um dia, ou tinham poucas. E conclui, com a ressalva de que é o que "aparentemente" ocorre, que a maior parte da contingência vinha de como o programa trata falhas de comunicação e da qualidade da conexão [@boas2018, item 15].

É observação de quem opera o serviço, sem método publicado, sobre a nota do consumidor. Mesmo assim, ela muda a primeira pergunta do plantão. Antes de "a SEFAZ caiu?", pergunte "outras empresas estão emitindo?".

## O dia em que a mesma nota foi recusada dezenove vezes
O mesmo manual traz, como exemplo, as 50 rejeições mais frequentes de um único dia, com o número de recusas e o de chaves de acesso diferentes [@boas2018, item 27 e anexo único]. Divida uma coluna pela outra.

::: experimento Quem insiste sem corrigir
Antes de rodar, aposte: qual rejeição lidera, um erro de imposto, um cadastro errado ou uma nota repetida?
```python rodar
rejeicoes = [
    (539, "duplicada, chave diferente", 2_721_610, 143_958),
    (778, "NCM inexistente", 2_172_567, 75_344),
    (204, "duplicada", 1_614_137, 252_662),
    (291, "certificado vencido", 487_647, 22_500),
    (383, "código tributário indevido", 453_302, 43_387),
]
for codigo, nome, vezes, notas in rejeicoes:
    media = vezes / notas
    print(f"{codigo}  {nome:<28}{vezes:>9}{media:>6.0f} por nota")

repetidas = sum(v for c, _, v, _ in rejeicoes if c in (539, 204))
total = sum(v for _, _, v, _ in rejeicoes)
print(f"duplicidade: {100 * repetidas / total:.0f}% destas cinco")
```
:::

A líder é a 539: a nota já existe, **com outra chave de acesso**. Cada chave recusada por esse motivo bateu na porta 19 vezes, em média. A terceira, 204, também é repetição. Juntas, somam 58% das recusas entre as cinco primeiras. O erro que mais ocupa o fisco, neste retrato, é não saber que a nota já foi autorizada. O segundo é não ler a resposta.

A média esconde a distribuição, e a soma é da aula. Um só programa em laço pode ter produzido boa parte do número. Isso reforça o ponto: um laço sem freio é visível para quem está do outro lado.

O freio, então, foi criado lá. Pelos critérios preferenciais do manual, mais de 30 rejeições iguais da mesma nota podem deixar o contribuinte até uma hora recebendo a rejeição 656, de consumo indevido, para **todas** as requisições. Depois de 50 bloqueios, o acesso pode ficar suspenso até um contato com o estado [@moc7, Anexo I, item 4.3.1]. A norma permite suspender mesmo quem errou sem intenção [@sinief0705, cláusula décima nona-B].

Traduza para o pátio: uma nota com o código de produto errado, em um laço sem limite, pode parar as outras 39.

## Três palpites para corrigir antes de seguir
**"Se eu consultar e não achar, a nota não foi autorizada."** Não constar **agora** é diferente de nunca vir a constar. O pedido pode estar a caminho.

**"O número novo evita a nota em dobro."** Ele não evita. A próxima seção mostra o que ele compra.

**"Consulto depois, quando der."** Há dois relógios. O cancelamento comum vai até 24 horas depois da autorização, e só se a mercadoria não circulou [@sinief0705, cláusula décima segunda]. E a consulta pela chave tem limite: o manual fala em 180 dias da emissão e prevê recusa para chave com mais de seis meses [@moc7, Visão Geral, item 5.4]. O silêncio tem prazo de validade.

# rodar
## O número novo não evita a nota em dobro: ele dá nome a cada uma
São dois mundos possíveis depois do silêncio: o pedido não chegou, ou chegou e a resposta se perdeu. São três planos: insistir na origem com o 103, mandar o 103 à reserva ou mandar um 104 à reserva. Seis casos cabem em uma tela.

::: experimento Todos os mundos de uma vez
Procure os casos com duas notas na lista. Depois, veja em qual deles dá para dizer "cancele a 103" sem causar confusão.
```python rodar
def autorizar(base, numero):
    if numero in base:
        return "duplicada"
    base.add(numero)
    return "autorizada"


planos = {
    "103 de novo na origem": ("origem", 103),
    "103 na reserva": ("reserva", 103),
    "104 na reserva": ("reserva", 104),
}
for plano, (destino, numero) in planos.items():
    print(plano)
    for chegou in (False, True):
        bases = {"origem": set(), "reserva": set()}
        if chegou:
            autorizar(bases["origem"], 103)
        resposta = autorizar(bases[destino], numero)
        notas = [(quem, n) for quem in bases for n in sorted(bases[quem])]
        mundo = "o 1º pedido chegou" if chegou else "não chegou"
        print(f"  {mundo:<20}{resposta:<12}{notas}")
```
O programa é uma simplificação: cada autoridade recusa número repetido na própria base, e as duas bases não se falam.
:::

**Insistir na origem é seguro.** Uma autoridade só, com memória, recusa a repetição. O defeito desse plano é outro: a origem está muda, e o caminhão não sai.

**O 103 na reserva pode criar duas notas com a mesma chave natural.** Ambas são autorizadas.

**O 104 na reserva também pode criar duas notas.** A diferença é que elas têm nomes diferentes. "Cancele a 103" passa a ser uma frase com um só significado.

::: teorema Nenhum plano imediato é perfeito
Suponha que a origem não responde, que a reserva não consulta a origem e que quem emite só conhece as próprias mensagens. Um plano que sempre entrega uma nota autorizada, nos dois mundos, produz duas notas autorizadas em um deles.
:::
::: demonstracao
Nos dois mundos, quem emite viu exatamente a mesma coisa: enviou o 103 e não recebeu nada. Um plano que depende só do que viu faz, portanto, o mesmo nos dois. No mundo em que o pedido não chegou, a única nota possível vem da reserva, porque a origem não responde. Então o plano pede uma nota à reserva. No outro mundo ele também pede, e a reserva autoriza, porque não sabe da origem. Como a origem já tinha autorizado o 103, ficam duas.
:::

O enunciado e a prova são desta aula, e o argumento é o da indistinguibilidade, que [aula:falhaparcial] desenvolve. A consequência prática é tirar uma meta impossível da mesa. A pergunta deixa de ser "como nunca ter duas?" e vira "como perceber e desfazer a sobra a tempo?".

```svg alt="Duas linhas do tempo. Na de cima, o pedido se perde na ida. Na de baixo, a autorização se perde na volta. O lado do ERP é idêntico nas duas" legenda="Cubra a metade direita com a mão. O que sobra, à esquerda, é tudo o que o ERP enxerga, e é igual nos dois mundos."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="82" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">o que o ERP vê</text><text x="286" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">o que aconteceu</text><path d="M168 10V292" stroke="#475569" stroke-width="2" stroke-dasharray="5 5"/><rect x="12" y="40" width="140" height="104" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="82" y="64" fill="#a9b7c6" font-size="15" text-anchor="middle">mundo 1</text><text x="82" y="94" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">enviei a 103</text><text x="82" y="124" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">… silêncio</text><rect x="284" y="74" width="106" height="40" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="337" y="99" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">base: vazia</text><path d="M180 84H214" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><path d="M212 78L222 84L212 90z" fill="#facc15"/><path d="M229 77l14 14M243 77l-14 14" stroke="#fb8b8b" stroke-width="4"/><text x="180" y="138" fill="#fb8b8b" font-size="15" text-anchor="start">perdeu-se na ida</text><rect x="12" y="172" width="140" height="104" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="82" y="196" fill="#a9b7c6" font-size="15" text-anchor="middle">mundo 2</text><text x="82" y="226" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">enviei a 103</text><text x="82" y="256" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">… silêncio</text><rect x="284" y="206" width="106" height="40" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="337" y="231" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">base: 103</text><path d="M180 214H272" stroke="#facc15" stroke-width="3"/><path d="M270 208L280 214L270 220z" fill="#facc15"/><path d="M280 238H254" stroke="#34d399" stroke-width="3" stroke-dasharray="6 4"/><path d="M256 232L246 238L256 244z" fill="#34d399"/><path d="M223 231l14 14M237 231l-14 14" stroke="#fb8b8b" stroke-width="4"/><text x="180" y="270" fill="#fb8b8b" font-size="15" text-anchor="start">perdeu-se na volta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M180 214H270"/></circle></svg>
```

## Os autores do sistema escreveram isso no manual
A parte mais interessante do manual de contingência é uma confissão de projeto. Ele diz que existe mais de um ambiente de autorização, que é tecnicamente impossível mantê-los sincronizados em tempo real e que, por isso, duas notas com a mesma chave natural podem ser autorizadas, uma em cada ambiente [@moc7, Anexo III, item 2.1.3.6].

A resposta deles teve três partes, e cada uma é uma lição de arquitetura:

1. **Tornar a colisão visível.** O tipo de emissão entrou na chave de acesso. Assim, as duas notas nunca têm a mesma chave de 44 posições, mesmo com o mesmo número.
2. **Aceitar o estado imperfeito.** O manual avisa que "fatalmente ocorrerão erros nos aplicativos" e trata as duas notas como válidas, porque o fisco autorizou ambas.
3. **Dizer quem limpa.** A empresa cancela logo a que não acompanhou a mercadoria.

Essa ordem merece ser copiada. Primeiro, identidade que não se confunde. Depois, um estado intermediário reconhecido. Por fim, um dono para a limpeza. Muito projeto começa pela terceira parte e descobre, na hora do problema, que não consegue distinguir as duas cópias.

## Quanto esperar antes de mudar de porta
A Ipê-Roxo espera três minutos. De onde sai um número assim? Se você soubesse quando o serviço volta, decidiria sem erro: volta logo, espere; demora, mude já. Como não sabe, dá para escolher o limite que protege do pior caso.

Chame de $c$ o custo de cada minuto parado e de $B$ o custo de entrar em contingência: formulário, conferência, limpeza no dia seguinte. Seja $T$ o limite de espera e $v$ o instante em que o serviço voltaria. Seja ainda $b = B/c$, o custo da contingência medido em minutos.

::: teorema Espere até a espera custar o mesmo que a saída
O pior caso, em relação a quem adivinhasse $v$, é
$$ R(T) = 1 + \max\left(\frac{T}{b}, \frac{b}{T}\right) $$
e o menor valor possível é 2, com $T = b$.
:::
::: demonstracao
Quem adivinha paga $\min(v, b)$, em minutos. Se o serviço volta antes do limite, $v \le T$, você paga $v$. A razão $v / \min(v, b)$ é 1 quando $v \le b$ e no máximo $T/b$ depois disso, abaixo de $R(T)$.

Se o serviço volta logo depois do limite, você pagou $T + b$. O adivinho pagaria $\min(T, b)$. Se $T \le b$, a razão é $(T + b)/T = 1 + b/T$. Se $T \ge b$, é $(T + b)/b = 1 + T/b$. Voltas mais tardias não aumentam a razão, porque você já parou de pagar espera. O máximo entre $T/b$ e $b/T$ nunca é menor que 1, e vale 1 só em $T = b$.
:::

::: experimento O limite de três minutos, conferido
O minuto parado custa 120 reais, os 7.200 por hora da aula. Se entrar em contingência custa 360 reais por ocorrência, número inventado, então $b = 3$.
```python rodar
RESERVA = 3
UM_SEGUNDO = 1 / 60


def pior_caso(limite):
    volta = limite + UM_SEGUNDO
    pago = limite + RESERVA
    ideal = min(volta, RESERVA)
    return pago / ideal


print("esperar até   pior caso (vezes o ideal)")
for limite in (0, 1, 2, 3, 5, 10, 30):
    print(f"{limite:>5} min{pior_caso(limite):>14.1f}")
```
:::

O problema é velho conhecido de quem estuda algoritmos que decidem sem ver o futuro. A prova acima é da aula. Use-a com três cuidados.

**Ela protege do pior caso, e não da média.** Com um histórico de quedas, dá para fazer melhor: se quase toda queda passa em um minuto, espere dois.

**O custo do minuto não é constante.** Às 4h50, um minuto não vale nada. Às 5h55, vale a janela inteira de entrega. O limite certo pode encolher ao longo da hora.

**O limite de espera da chamada é outro número.** O manual da NFC-e conta que boa parte das empresas espera de 20 a 50 segundos por resposta, e sugere poucas repetições, por exemplo três [@boas2018, item 28]. Três minutos acomodam algumas dessas tentativas.

## Quatro portas, e o que derruba cada uma
A norma dá a escolha à empresa e não cria hierarquia entre as formas [@moc7, Anexo III, item 2.1]. O quadro abaixo compara pelo que interessa ao desenho: de que cada porta depende. Regras lidas em 30 de dezembro de 2026.

| Porta | Precisa de | Depois |
|---|---|---|
| Esperar | tempo | nada |
| SVC, a reserva | internet, certificado **e** ativação pela SEFAZ de origem | não retransmite à origem |
| EPEC, o aviso prévio | internet e o ambiente nacional | transmite a nota em até 168 horas |
| FS-DA, o formulário de segurança | papel especial em estoque e impressora | transmite a nota em até 168 horas |

A terceira coluna sai do manual [@moc7, Anexo III, item 2] e do prazo da norma [@sinief0705, cláusula décima primeira, § 7º]. A segunda traz a armadilha mais cara. A reserva **não é um serviço que a empresa liga**. O estado precisa ativá-la, e a ativação foi pensada, de início, como ato de uma pessoa, útil sobretudo para paradas longas e previsíveis [@moc7, Anexo III, item 2.1.3.3]. Um desenho que tem só a SVC não tem plano para uma queda curta nem para a própria internet.

O EPEC foi criado em parte para isso: uma rota por outro endereço, com arquivo pequeno, quando a SVC não foi ativada [@nt2014001, item 2]. Desde outubro de 2026, ele não vale para emitentes da Paraíba e do Paraná [@sinief0705, cláusula décima primeira, § 19]. A empresa com filiais em vários estados precisa, portanto, de um plano **por estado**, guardado como dado e com data de vigência, e não como `if` no código. O assunto continua em [aula:ibscbs].

```svg alt="Matriz de três portas por três situações. A SVC abre só se o estado a ativou. O EPEC falha sem internet. O formulário de segurança funciona nas três" legenda="Leia por coluna: escolha a situação e veja que portas continuam abertas. A coluna da internet deixa uma só. O EPEC depende ainda do estado."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="152" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">estado ativou</text><text x="152" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">a SVC</text><text x="252" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">estado</text><text x="252" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">não ativou</text><text x="352" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">empresa sem</text><text x="352" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">internet</text><text x="8" y="85" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">SVC</text><rect x="108" y="56" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text><rect x="208" y="56" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="252" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× não</text><rect x="308" y="56" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="352" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× não</text><text x="8" y="141" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">EPEC</text><rect x="108" y="112" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text><rect x="208" y="112" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="252" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text><rect x="308" y="112" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="352" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× não</text><text x="8" y="197" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Papel FS-DA</text><rect x="108" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text><rect x="208" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="252" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text><rect x="308" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="352" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ sim</text></svg>
```

# linhas
## Guarde a nota antes de enviar, com o código sorteado dentro
A lista do dia começou com 2,7 milhões de recusas por "duplicidade com diferença na chave". Como uma empresa produz a mesma nota com outra chave? O manual descreve a regra: já existe nota com aquela chave natural, e algo mais difere, como o código numérico [@moc7, Anexo I, regra 2B08-10].

O caminho provável é este. O programa monta o arquivo, sorteia o código numérico e envia. O tempo acaba. Alguém clica em "emitir" de novo. O programa **monta outra vez**, sorteia outro código e envia uma nota que, para ele, é a mesma.

::: experimento Montar de novo ou ler do disco
```python rodar
import random


def montar(numero, sorteio):
    return numero, sorteio.randrange(10**8)


def sefaz(base, nota):
    numero, codigo = nota
    if numero not in base:
        base[numero] = codigo
        return "100 autorizada"
    if base[numero] == codigo:
        return "204 duplicada: é a sua nota"
    return "539 duplicada: a chave é outra"


def emitir(guarda_antes, sorteio):
    base, disco = {}, {}
    nota = montar(103, sorteio)
    if guarda_antes:
        disco[103] = nota
    sefaz(base, nota)
    nota = disco.get(103) or montar(103, sorteio)
    return sefaz(base, nota)


sorteio = random.Random(7)
print("monta de novo: ", emitir(False, sorteio))
print("lê do disco:   ", emitir(True, sorteio))
```
O programa é da aula. Ele supõe que o primeiro pedido chegou e que a resposta se perdeu.
:::

As duas respostas são recusas, e valem coisas muito diferentes. A 204 confirma que **a sua nota** está lá. A critério do estado, quando o resumo criptográfico do arquivo é igual ao da nota autorizada, a resposta pode até trazer o protocolo de autorização [@moc7, Anexo I, regra 2B08-20]. Repetir o mesmo arquivo vira uma consulta. A 539 deixa você sem a chave da nota que existe: o texto da rejeição prevê mostrá-la, mas a regra é facultativa.

A regra de projeto sai daí, em uma frase: **sorteie, assine e grave antes de transmitir; ao repetir, transmita o que está gravado.** É a mesma ideia de guardar a intenção antes do efeito, que [aula:outbox] desenvolve. A diferença é que aqui o texto exato importa, porque a assinatura e a chave dependem dele.

## O número nasce quando a nota é gravada, e não quando a tela abre
A numeração é sequencial, por estabelecimento e por série [@sinief0705, cláusula terceira, II]. Bancos de dados oferecem contadores prontos, e muitos deles **não devolvem** o número quando a operação é desfeita. Para um código interno, um buraco não incomoda ninguém. Aqui, cada buraco é uma pergunta do fisco.

::: experimento Duas pessoas desistiram da venda
```python rodar
def numera_ao_abrir(vendas):
    proximo, notas = 103, {}
    for venda, desistiu in vendas:
        numero = proximo
        proximo += 1
        if not desistiu:
            notas[numero] = venda
    return notas, proximo


def numera_ao_gravar(vendas):
    proximo, notas = 103, {}
    for venda, desistiu in vendas:
        if desistiu:
            continue
        notas[proximo] = venda
        proximo += 1
    return notas, proximo


vendas = [("V1", False), ("V2", True), ("V3", False), ("V4", True), ("V5", False)]
for regra in (numera_ao_abrir, numera_ao_gravar):
    notas, proximo = regra(vendas)
    buracos = [n for n in range(103, proximo) if n not in notas]
    print(regra.__name__, sorted(notas), "buracos:", buracos)
```
:::

A segunda regra não deixa buraco, e cobra um preço. Dar o número e gravar a nota precisam acontecer na mesma transação, e quem emite pela mesma série espera a vez. É uma fila de um. Para o volume da Ipê-Roxo, a espera é de milésimos. Para centenas de notas por segundo, a saída é abrir **mais séries**, uma por ponto de emissão, cada uma com o seu contador. A norma permite séries, e o estado pode limitar a quantidade [@sinief0705, cláusula terceira, §§ 1º e 2º]. As faixas a partir de 890 têm uso reservado [@moc7, Visão Geral, item 2.2.8].

Nos estados sem inutilização, esta seção ganhou peso. O melhor número perdido é o que não nasceu.

## Inutilizar é fechar a porta para o pedido atrasado
Volte ao 103. A venda saiu com o 104. Você consulta, e a resposta é "não consta na base de dados", rejeição 217 [@moc7, Visão Geral, item 5.4.4]. Acabou?

Ainda não. A consulta fotografa um instante. Se o pedido estava preso em alguma fila no meio do caminho, ele pode chegar um segundo depois e ser autorizado. A empresa teria uma nota válida que ninguém procura mais.

A **inutilização** resolve isso. O contribuinte declara que não usará o número, até o dia 10 do mês seguinte [@sinief0705, cláusula décima quarta]. Dali em diante, o autorizador recusa aquele número, com a rejeição 206 [@nt2023002, p. 9]. Para quem estuda sistemas distribuídos, é uma lápide: um registro que ocupa o lugar para que uma mensagem atrasada não ressuscite o que morreu. Esta leitura é da aula. A norma fala em quebra de sequência, e não em mensagens atrasadas.

```svg alt="Linha do tempo do número 103: envio, consulta que não acha, lápide, e o pedido atrasado que bate na lápide e volta" legenda="Siga o ponto amarelo, que é o pedido atrasado. Sem a lápide do meio, ele chegaria à base e viraria uma nota autorizada."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="40" y="24" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">ERP</text><text x="336" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">base do fisco</text><path d="M40 34V290" stroke="#6aaeff" stroke-width="3"/><path d="M336 34V290" stroke="#34d399" stroke-width="3"/><text x="52" y="56" fill="#e6edf3" font-size="15" text-anchor="start">5h02 envia a 103</text><path d="M40 66H250" stroke="#facc15" stroke-width="3"/><rect x="250" y="54" width="24" height="24" rx="7" fill="#3d3515" stroke="#facc15" stroke-width="2"/><text x="282" y="72" fill="#facc15" font-size="15" text-anchor="start">preso</text><path d="M262 78V236" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="52" y="110" fill="#e6edf3" font-size="15" text-anchor="start">5h31 consulta: não consta</text><path d="M40 120H322" stroke="#6aaeff" stroke-width="3"/><path d="M320 114L330 120L320 126z" fill="#6aaeff"/><text x="52" y="162" fill="#e6edf3" font-size="15" text-anchor="start">5h32 lápide no 103</text><path d="M40 172H314" stroke="#c084fc" stroke-width="3"/><path d="M312 166L322 172L312 178z" fill="#c084fc"/><path d="M322 196V166q0-14 14-14t14 14v30z" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="336" y="186" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">103</text><text x="52" y="268" fill="#fb8b8b" font-size="15" text-anchor="start">5h33 chega: recusado (206)</text><path d="M262 236H308" stroke="#facc15" stroke-width="3"/><path d="M313 229l14 14M327 229l-14 14" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 66H262V236H308"/></circle></svg>
```

::: limite A regra mudou em três estados, e o desenho perdeu a lápide
Desde 1º de novembro de 2026, o pedido de inutilização não se aplica ao Acre, à Bahia e a São Paulo [@sinief0705, cláusula décima quarta, § 6º]. O serviço foi desligado nesses estados em 11 de novembro de 2026 e pode responder com erro 404 ou com a rejeição 998 [@nt2023002, itens 2.5 e 5.1]. Lido em 30 de dezembro de 2026.

Um programa que trata 404 como "fora do ar" pode repetir esse pedido para sempre. E a pergunta "o que impede o 103 de ser autorizado mais tarde?" ficou sem a resposta antiga. Duas coisas reduzem o risco: a mudança para resposta na mesma conexão, vista a seguir, e a recusa de data de emissão atrasada. Para a nota normal, a regra fala em mais de 30 dias, ou outro limite do estado [@nt2025001, regra B09-20]. O procedimento a adotar é decisão de quem responde pelo fiscal.
:::

## O sistema está deixando de prometer resposta para depois
O desenho original aceitava lotes. A empresa mandava, recebia um **recibo** e voltava mais tarde para buscar o resultado. Os estados se comprometiam a processar 95% do volume em até três minutos [@moc7, Visão Geral, item 4.3].

O recibo parece uma boa ideia, e cria mais um lugar para se perder. Agora há dois silêncios: o do envio e o da busca. Em 2025, uma nota técnica tornou obrigatória a resposta na mesma conexão para o lote de uma nota só. Os motivos dados foram menos passos, menos problemas nos programas das empresas e menos contato com o fisco [@nt2025001, item 2.3]. A versão de outubro de 2026 de outra nota técnica prevê o fim do pedido assíncrono, com produção em 5 de abril de 2027, ainda por vir na data desta leitura [@nt2023002, p. 4].

A lição não é que síncrono seja melhor. [aula:sincassinc] trata dessa escolha. O que se vê aqui é um serviço nacional trocando **vazão por clareza**: cada resposta encerra o assunto, e a fila volta para dentro da empresa, que é onde o desenho da Ipê-Roxo a colocou.

## Fechar a sequência: um destino por número
A fila de emissão serve para não travar o pátio. O controle da sequência serve para dormir tranquilo. A pergunta diária é: algum número emitido está sem destino?

::: experimento O quadro das nove da manhã
O campo de horas conta desde a autorização. Compare Minas e São Paulo na nota 104, e procure a nota que já perdeu o prazo comum.
```python rodar
SEM_INUTILIZACAO = {"AC", "BA", "SP"}


def destino(nota, uf):
    situacao, coberta_por, horas = nota
    if situacao == "autorizada" and coberta_por is None:
        return "ok"
    if situacao == "autorizada":
        if horas <= 24:
            return f"cancelar (coberta pela {coberta_por})"
        return "fora das 24 h: levar ao fiscal"
    if situacao == "não consta":
        if uf in SEM_INUTILIZACAO:
            return "guardar a prova da consulta"
        return "pedir inutilização até o dia 10"
    return "consultar pela chave guardada"


notas = {
    101: ("autorizada", None, 5),
    102: ("autorizada", 106, 5),
    103: ("autorizada", 107, 30),
    104: ("não consta", 108, 5),
    105: ("sem resposta", 109, 5),
}
for uf in ("MG", "SP"):
    print(uf)
    for numero, nota in notas.items():
        print("  ", numero, destino(nota, uf))
```
Os dados são fictícios, e as saídas são rótulos da aula. Cada empresa confirma o procedimento com quem responde pelo fiscal.
:::

A 103 é a linha mais cara. Ela foi autorizada, a venda saiu com a 107, e passaram 30 horas. O cancelamento comum acabou. O estado pode aceitar um pedido fora do prazo, em casos excepcionais [@sinief0705, cláusula décima segunda, parágrafo único]. Poder não é dever. O custo de não consultar cedo aparece aqui: uma venda com dois débitos de imposto e uma conversa com a secretaria de fazenda.

Existe também um prazo de 168 horas para cancelar por substituição, criado para a nota que faz o papel de nota do consumidor. A redação que lemos vale a partir de 5 de maio de 2027 [@sinief0705, cláusula décima segunda-A]. Não o aplique à venda da Ipê-Roxo, que é entre empresas e com transporte.

## O dígito verificador, visto pelo resto da divisão
O desafio da aula mostrou que trocar `A` por `6` mantém o CNPJ válido. É azar daquele exemplo? Não. Dá para dizer quais trocas passam.

::: teorema As trocas invisíveis
Considere um código cuja verificação é a soma $\sum_i p_i\, x_i$ módulo 11, com pesos $p_i$ entre 2 e 9. Trocar um só caractere, de valor $a$ para valor $b$, deixa a soma igual se, e só se, $a - b$ é múltiplo de 11.
:::
::: demonstracao
A soma muda em $p_i (a - b)$. Como 11 é primo e $p_i$ está entre 2 e 9, 11 não divide $p_i$. Logo 11 divide o produto só quando divide $a - b$.
:::

Entre os dez algarismos, a maior diferença é 9: nenhuma troca passa pela soma. Com letras, os valores vão até 42, e aparecem pares a distância 11, 22 e 33.

::: experimento Quantos pares são invisíveis
```python rodar
import string

valor = {c: ord(c) - 48 for c in string.digits + string.ascii_uppercase}


def cegos(simbolos):
    pares = [(a, b) for a in simbolos for b in simbolos if a < b]
    iguais = [a + b for a, b in pares if (valor[a] - valor[b]) % 11 == 0]
    return len(iguais), len(pares), iguais


for nome, simbolos in (("números", string.digits), ("com letras", list(valor))):
    ruins, todos, lista = cegos(simbolos)
    print(f"{nome}: {ruins} de {todos} trocas passam ({100 * ruins / todos:.1f}%)")
print("trocas com o A:", [p for p in lista if "A" in p])
for a, b in ("0O", "1I", "8B", "5S", "2Z", "6G"):
    pega = (valor[a] - valor[b]) % 11 != 0
    print(a, b, "a soma muda" if pega else "a soma não muda")
```
:::

São 43 pares em 630. A boa notícia está nas últimas linhas: as confusões de quem copia à mão, como `0` e `O`, `1` e `I`, `8` e `B`, mudam a soma. O defeito mora em pares que não se parecem, como `A` e `W`. Isso sugere que o risco maior não está na pessoa que digita, e sim no programa que troca letras por engano.

Há uma segunda brecha. Os restos 0 e 1 viram o mesmo dígito, 0. Uma troca que leva o resto de 0 para 1, ou o contrário, também passa naquele dígito. Se todos os restos fossem igualmente prováveis, isso ocorreria em 2 de cada 110 trocas que mudam a soma. No CNPJ, o segundo dígito dá outra chance de pegar. A chave de acesso tem um dígito só para 43 posições [@ntconjunta2025, item 5].

Quanto isso importa depende dos erros que as pessoas cometem. A tese de Verhoeff, publicada em 1969, analisou pares de códigos certos e errados de centrais de pagamento holandesas. Entre os 12.112 pares com seis algarismos, 78,9% diferiam em uma posição só [@verhoeff1969, p. 14]. Trocas de vizinhos foram 1.237 [@verhoeff1969, p. 16], cerca de 10% pela nossa conta. É gente copiando números à mão ou à máquina, nos anos 1960. A proporção pode ser outra em uma tela com preenchimento automático.

::: debate As letras que podem confundir
A nota técnica conjunta dos documentos fiscais diz que `I`, `O`, `U`, `Q` e `F` não deveriam ser aceitas no CNPJ. E acrescenta que o pedido foi feito à Receita e **precisa ser confirmado** [@ntconjunta2025, item 4]. As perguntas e respostas da Receita falam em qualquer uma das 26 letras [@receitacnpj, pergunta 1].

São dois documentos oficiais, e o segundo é de quem gera o número. Recusar essas letras no seu cadastro seria transformar um pedido em regra. Aceite as 26 e deixe a consulta ao cadastro decidir.
:::

O código de barras do DANFE também mudou. O padrão antigo codifica pares de algarismos e não aceita letras. A nota conjunta sugere alternar para outro conjunto de caracteres quando houver letra, o que alarga a figura [@ntconjunta2025, item 6]. O leitor do depósito entra na lista de lugares a testar, ao lado do banco de dados.

# quebre
## O plano B caiu na mesma enchente
Em maio de 2024, a chuva alagou Porto Alegre. A cidade abriga o centro de dados que opera a SEFAZ Virtual do Rio Grande do Sul, a SVRS, usada por vários estados para autorizar documentos.

Duas secretarias contaram o episódio, cada uma do seu lugar.

A de **Santa Catarina**, usuária da SVRS, publicou no dia 6 que a reserva nacional, a SVC-AN, tinha sido ativada por causa de instabilidades. O aviso dizia também que o ambiente normal continuava operante, para quem não tivesse problema [@sefsc2024].

A da **Bahia** publicou no dia 8 que houve ação de emergência, com a passagem de alguns serviços para um ambiente de nuvem, e lentidão já normalizada. Explicou ainda que a sua NF-e é autorizada pelo próprio fisco baiano, e que a dependência estava em outros documentos, como a nota do consumidor [@sefazba2024].

Três lições, e a leitura é da aula.

**A reserva precisa morar em outro lugar.** A regra reparte os estados entre duas reservas, para que uma autorize pela outra. Quem usa a SVRS no dia a dia não tem a SVRS como reserva [@moc7, Anexo III, item 2.1.3.1]. Em 2024, a reserva dos catarinenses era a nacional, e foi ela que abriu. Se as duas portas ficassem no mesmo prédio, a conta de disponibilidade seria ficção. Com 99,9% em cada uma e falhas independentes, as duas caem juntas em 0,0001% do tempo. No mesmo prédio alagado, caem juntas em 100% das enchentes.

**Um mesmo estado tem portas diferentes por documento.** A empresa baiana que perguntou "a SEFAZ está fora?" precisava responder com outra pergunta: para qual modelo de nota?

**O endereço fixo quebrou o plano dos outros.** A orientação às empresas foi conferir se a rede só liberava os números de rede dos centros de dados antigos. Eles mudaram com a ida para a nuvem, e o nome do serviço continuou igual [@sefazba2024]. Muita proteção de rede é escrita por número. A regra que protege nos dias normais fecha a saída de emergência no dia ruim. Teste a contingência com a regra de rede ligada, e não na máquina de quem programa.

Os avisos são dos próprios órgãos. Não encontramos, nesta busca, um relatório independente com horas de parada nem o número de notas afetadas.

## A chave da gaveta às cinco da manhã
A regra técnica da Ipê-Roxo ficou pronta em maio: três minutos sem resposta, contingência. Em agosto, Jandira voltou a esperar 50 minutos com os caminhões carregados. O programa ofereceu o formulário de segurança. O formulário estava em uma gaveta trancada, e a chave estava com Otávio, do fiscal, que chega às oito.

Ninguém tinha sido negligente. Otávio trancou a gaveta depois de julho. Naquele mês, a expedição usou contingência 22 vezes. Ele conferiu uma por uma: em 19, outras empresas do estado emitiam normalmente. Era a rede do galpão. Cada uso lhe custou uma tarde, entre transmitir, consultar, cancelar e explicar.

::: exemplo O que cada pessoa defende, dito por ela
**Jandira:** "Eu tenho uma hora, e iogurte não espera reunião. Se eu ligo às cinco e ele não atende, quem decide sou eu, e depois a culpa é minha."

**Otávio:** "Quem assina a resposta ao fisco sou eu. A contingência é para problema técnico. Se virar botão de pressa, um dia vão me perguntar por que tivemos 22 problemas em um mês."

**Celina, da operação, que chefia os dois:** "Eu só soube da gaveta quando o cliente ligou."
:::

Os números são inventados. A tensão não é. A regra dizia **quando** entrar em contingência e calava sobre **quem** pode decidir. O silêncio foi preenchido por um cadeado.

O que a pesquisa ajuda a ver? Koppel e colegas estudaram, em cinco hospitais, a conferência de remédios por código de barras. O resumo relata 15 tipos de contorno e 31 tipos de causa [@koppel2008]. Quem contornava não era um grupo de gente desatenta: o ambiente de trabalho produzia o contorno. Hospital não é galpão, e lemos só o resumo. Ele serve para levantar uma suspeita: 19 usos indevidos em um mês contam mais sobre a rede do galpão do que sobre Jandira. O manual dos emissores aponta na mesma direção, como vimos.

Celina tinha três saídas razoáveis.

Podia deixar a decisão **só com Otávio**, com plantão às cinco. Protege a regra e põe uma pessoa acordada 22 vezes por mês, para dizer sim quase sempre. Podia deixar **só com Jandira**. Protege a janela e joga nela uma responsabilidade fiscal que ela não pediu nem foi preparada para assumir. Podia escrever antes a condição e **separar decidir de conferir**. Ela escolheu a terceira.

::: exemplo O cartão colado na expedição
**Pode abrir contingência sem ligar para ninguém:** quem comanda o turno, se a nota passou de três minutos sem resposta **e** a consulta de situação do serviço, feita pela rede de celular, também falhou ou apontou parada.

**Precisa ligar para o fiscal:** se o celular mostra o serviço normal. Nesse caso, o problema é nosso, e a primeira tentativa é emitir pelo celular.

**Fica registrado sozinho:** hora, número sem resposta, número novo, resultado do teste, nome de quem decidiu.

**Até as nove:** Otávio confere cada caso. Uso errado de boa-fé vira conserto de rede ou de cartão, e não advertência.

**Todo mês:** Celina recebe quantas vezes, por qual causa, e o que foi consertado.
:::

A escolha tem preço. Otávio perdeu o veto prévio e vai limpar usos errados que o telefone teria evitado. Jandira ganhou autonomia e ganhou também um registro com o nome dela. Celina assumiu a parte mais cara, que é a rede do galpão, e deixou de poder dizer que não sabia.

Repare no que faz o cartão funcionar: o teste por um **segundo caminho**. Sem ele, a regra pediria a Jandira que adivinhasse de quem é a falha. Com ele, a discussão sobre confiança vira uma pergunta que se responde em 20 segundos. É desenho técnico resolvendo uma parte da briga. A outra parte, quem responde pelo quê, só se resolve por escrito. Uma conversa como essa tem roteiro em [aula:dizernao], e a dúvida que ninguém quer assumir aparece em [aula:falhaparcial].

**Um degrau acima.** Quem dirige olharia para o orçamento. A rede do galpão apareceu três vezes na lista de pedidos e perdeu para projetos com retorno visível. O custo dela estava escondido nas tardes de Otávio e no estômago de Jandira. Enquanto a diretoria cobrar de um a entrega e do outro a multa, sem que ninguém responda pela causa comum, os dois vão brigar por uma chave. O número que falta no painel é "contingências por causa interna". Ele pertence a quem pode pagar o conserto.

## Quando a contingência vira o normal
A opção "emitir sempre em contingência" foi recusada na decisão da aula. Vale ver por que ela seduz. Ela funciona: nenhum caminhão espera, e a rejeição só aparece à noite.

O problema é o que se perde na passagem. Uma rejeição antes da saída custa uma correção. Depois da saída, a nota precisa manter número e série, e não pode mudar o que determina o imposto, quem compra nem as datas [@sinief0705, cláusula décima primeira, § 8º]. O erro ficou preso na mercadoria entregue. E, se o destinatário não conseguir confirmar a autorização depois das 168 horas, é ele quem deve avisar o fisco [@sinief0705, cláusula décima primeira, § 10]. A empresa transferiu a sua dúvida para o cliente.

Um sinal serve de alarme: a fração de notas em contingência ao longo dos meses. Se ela sobe sem queda pública do serviço, o plano B está escondendo um defeito do plano A.

## O certificado vence em um dia qualquer
A quarta rejeição daquele dia de 2018 era a 291, por validade do certificado de assinatura: 487 mil recusas, em 22,5 mil chaves [@boas2018, anexo único]. É a falha mais previsível da lista. A data de vencimento está escrita dentro do próprio certificado, e o manual recomenda avisar com um mês de antecedência [@boas2018, item 8].

Por que ela aparece tanto? O conselho técnico já existe. O que costuma faltar é um dono. O certificado foi comprado pela contabilidade, instalado pela TI e está em nome de um diretor. O aviso vai para o e-mail de quem saiu da empresa.

Repare também que **nenhuma das quatro portas ajuda por inteiro**. A reserva e o aviso prévio pedem assinatura. O formulário de segurança deixa o caminhão sair, mas a nota terá de ser assinada e transmitida dentro do prazo. Um certificado vencido transforma um problema de cinco minutos em uma corrida contra 168 horas. Ponha a data no mesmo painel das contingências, com duas pessoas avisadas, e ensaie a troca.

## O arquivo guardado não é o PDF
Um erro silencioso aparece meses depois. A empresa guarda a imagem do DANFE e descarta o arquivo. A norma pede o arquivo digital, sob guarda do emitente, pelo prazo da legislação, disponível quando o fisco pedir. O destinatário também precisa conferir a validade e a autorização [@sinief0705, cláusula décima]. Guarde junto a resposta da autorização: sem ela, o arquivo prova a intenção de emitir, e não a emissão autorizada. Essa última frase é conselho da aula.

# agora
## Exercícios, do reconhecimento ao desenho
::: exercicio 1. Que situação é esta?
Classifique e diga a próxima ação: (a) o ERP recebeu a rejeição 539, e a tela mostra "erro 539, tente de novo"; (b) a nota 210 foi autorizada com o endereço certo e o preço errado, e o caminhão ainda está no pátio, duas horas depois; (c) a nota 211 foi impressa em formulário de segurança ontem às 5h20, e o serviço voltou às 7h.
:::
::: solucao
(a) A nota já existe com outra chave. Tentar de novo produz a mesma recusa e conta para o bloqueio por consumo indevido. A ação é achar a chave da nota existente, na mensagem ou no registro local, e consultar. Troque também o texto da tela.

(b) É uma nota válida com erro no valor. A carta de correção não alcança preço. Dentro de 24 horas e sem circulação da mercadoria, o caminho comum é pedir o cancelamento e emitir outra. Quem responde pelo fiscal confirma.

(c) A norma manda transmitir **imediatamente** após o fim do problema, com teto de 168 horas contadas da emissão. O teto é 5h20 do sétimo dia seguinte, e a obrigação começou às 7h. Quem agenda para o sexto dia lê o teto como se fosse a regra.
:::

::: exercicio 2. O limite certo de espera
Uma floricultura atacadista perde 40 reais por minuto parada. Entrar em contingência custa 600 reais, porque um fornecedor cobra por ocorrência. (a) Qual limite protege do pior caso? (b) Quanto ela paga, no pior caso, e quanto pagaria quem adivinhasse? (c) O histórico mostra que, de 50 quedas, 46 duraram até 4 minutos e as outras passaram de duas horas. O limite muda?
:::
::: solucao
(a) $b = 600/40 = 15$ minutos.

(b) Se o serviço volta logo depois de 15 minutos, ela pagou $15 \times 40 + 600 = 1.200$ reais. Quem adivinhasse pagaria 600.

(c) Muda, se o histórico for confiável. Compare um limite de 4 com um de 15 minutos. Nas 46 quedas curtas, os dois pagam só a espera, igual. Nas 4 longas, o primeiro paga $160 + 600 = 760$, e o segundo, 1.200. O limite de 4 vence neste histórico. A ameaça é a amostra: 50 quedas passadas não prometem que a próxima terá o mesmo feitio, e o limite de 15 é a proteção de quem não confia nelas.
:::

::: exercicio 3. A prova da troca de vizinhos
Mostre que trocar de lugar dois caracteres vizinhos de um CNPJ muda a soma de verificação, a menos que os valores deles difiram por múltiplo de 11. Use os pesos 2, 3, ..., 9, 2, 3, ...
:::
::: solucao
Sejam $x$ e $y$ os valores, com pesos $p$ e $q$. A soma muda de $p x + q y$ para $p y + q x$. A diferença é $(p - q)(x - y)$. Pesos vizinhos diferem em 1 ou, na volta do 9 para o 2, em 7. Nenhum dos dois é múltiplo de 11. Como 11 é primo, a soma só fica igual, módulo 11, se 11 dividir $x - y$.

Falta uma ressalva: a soma muda, e mesmo assim o dígito pode ficar igual quando os restos são 0 e 1.
:::

::: exercicio 4. Escreva o plano por estado
A Ipê-Roxo abriu filiais em Minas Gerais, em São Paulo e no Paraná. Escreva uma tabela de dados, sem código, que permita ao programa saber, em qualquer data, que porta tentar e o que fazer com o número que não foi autorizado.
:::
::: solucao
Uma linha por estado, regra e vigência: `estado`, `regra`, `valor`, `vale de`, `vale até`, `fonte`, `lido em`, `quem confirmou`. Exemplos, com o que esta aula leu em 30 de dezembro de 2026:

| estado | regra | valor | vale de |
|---|---|---|---|
| MG | reserva | SVC-AN | conferir ato |
| SP | reserva | SVC-AN | conferir ato |
| PR | reserva | SVC-RS | conferir ato |
| PR | aceita EPEC | não | 01/10/2026 |
| SP | aceita inutilização | não | 01/11/2026 |

O manual que reparte as reservas é de 2020 e cita um ato de 2012 [@moc7, Anexo III, item 2.1.3.1]. Por isso a data está em aberto: alguém precisa conferir se a divisão continua igual. Uma resposta sem coluna de fonte e de quem confirmou perde metade do valor.
:::

::: exercicio 5. Responda a Otávio em voz alta
Você é a pessoa de arquitetura. Otávio diz: "Vocês programaram um botão que me dá trabalho e me expõe." Responda em até um minuto, sem prometer o que não controla.
:::
::: solucao
Uma resposta possível: "Você tem razão em duas coisas. O botão saiu sem dizer quem decide, e a limpeza caiu inteira no seu colo. Dos 22 casos, 19 foram a nossa rede, e isso é meu para consertar, com prazo que eu trago na quinta. Até lá, proponho o teste pelo celular antes do botão e o registro pronto às nove. O que você precisa ver nesse registro para responder ao fisco com calma?"

Dê de 0 a 5, um ponto por item: reconhece o que é verdade na queixa; separa o fato, 19 de 22, do julgamento; assume o que é seu, com data; não promete zero uso errado; termina com uma pergunta que Otávio sabe responder melhor do que você.
:::

## Um caso de qualificação: a manhã das duas notas
A Cerâmica Pau-Ferro, fictícia, fica em Minas Gerais. Às 5h02, o ERP envia a nota 880, de 48 mil reais. Sem resposta. Às 5h06, com a SVC ativa, envia a 881 para a mesma venda. Autorizada. O caminhão sai às 5h20 com o DANFE da 881.

Às 5h31, o serviço normal volta. O programa consulta a 880: "não consta". Às 5h32, pede a inutilização. A resposta é uma rejeição, e o texto diz que o número já foi usado. Às 5h40, alguém consulta de novo: a 880 está **autorizada, às 5h31min50s**.

Às 9h, três propostas estão na mesa. O fiscal quer cancelar a 880. A TI quer "corrigir o banco" e marcar a 880 como inutilizada. A área comercial sugere aproveitar a 880 para a próxima venda do mesmo cliente, no mesmo valor.

Escreva a decisão: o que aconteceu, o que fazer hoje, o que mudar no desenho e o que você não sabe.

::: solucao
**O que aconteceu.** O pedido da 880 estava em trânsito. A consulta das 5h31 disse a verdade daquele instante. A nota foi autorizada segundos depois, e o pedido de inutilização perdeu a corrida.

**Hoje.** A 880 está autorizada e não acompanhou mercadoria. O manual manda cancelar a nota que não acobertou o trânsito, e a norma dá 24 horas a partir da autorização. O prazo comum termina às 5h31min50s do dia seguinte. Cancelar hoje, com a consulta das 5h31, a da 5h40 e a 881 no processo.

**O que recusar.** Marcar no banco algo diferente do que o fisco registra cria uma divergência que só aparecerá na escrituração. Aproveitar a 880 em outra venda descreve uma operação com data, hora e talvez itens que não são os dela. É a proposta mais grave das três, e merece um não claro, explicado sem acusar quem a fez.

**O desenho.** Depois de "não consta", esperar um intervalo e consultar outra vez antes de encerrar o número. Tratar a rejeição da inutilização como **pista de que a nota existe**, e consultar na hora. Alarme às 12 horas para nota coberta e ainda autorizada.

**O que não se sabe.** Quanto tempo um pedido pode ficar em trânsito. Sem esse limite, nenhuma espera é garantia: ela só reduz o risco. Em São Paulo, Bahia e Acre, sem inutilização, a segunda consulta deixa de ser cuidado extra e vira a única defesa automática. O caso é fictício. O texto exato da rejeição e o procedimento devem ser confirmados.

**Critérios, até 10.** Linha do tempo com a corrida explicada: 3. Prazo certo, contado da autorização: 2. Recusa fundamentada das duas propostas: 2. Mudança de desenho que trata a rejeição como informação: 2. Dúvida declarada: 1. Quem escreve "a SEFAZ errou" perde os três primeiros.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que parte das contingências de uma empresa tem causa interna?

**Dado.** O registro próprio de emissão de seis meses: hora do envio, hora da resposta, motivo de contingência. E a situação do serviço, consultada a cada poucos minutos por um segundo caminho de rede, respeitando o intervalo mínimo que o manual pede.

**Método.** Para cada contingência, verificar se o segundo caminho também falhava na janela de cinco minutos. Dois avaliadores classificam os casos duvidosos sem ver o turno nem o nome de quem emitiu. Relatar a proporção com intervalo de confiança.

**Ameaças.** O segundo caminho pode ter a própria falha. Uma empresa só não representa as outras. E medir muda o comportamento: se a equipe souber que "causa interna" vira cobrança, vai registrar de outro jeito. Combine antes que o dado não será usado para avaliar pessoas.

# lembrar
## Por que o fisco quis estar no meio da venda
Um sistema que para caminhões às cinco da manhã precisa de um bom motivo. A pesquisa mostra que ele existe, e que o tamanho do efeito depende do lugar.

**Peru.** Bellon e colegas usaram a entrada em etapas da nota eletrônica, com dados fiscais de mais de 53 mil empresas. Vendas, compras e imposto declarados subiram mais de 5% no primeiro ano, com efeito concentrado em empresas pequenas e setores de menor cumprimento. O dinheiro recolhido não subiu junto: créditos acumulados compensaram parte. E mais empresas saíram do mercado depois do anúncio, o que pode ser fuga da fiscalização ou custo de adaptação que elas não podiam pagar [@bellon2022].

**São Paulo.** Naritomi estudou o programa que premia quem pede a nota fiscal. A receita declarada pelo varejo cresceu ao menos 21% em quatro anos, na comparação com o atacado [@naritomi2019, p. 3033]. O mecanismo ali é o consumidor como testemunha, e não a autorização antes da saída.

**Ceará.** Duas dissertações olharam para a NF-e nos primeiros anos. Barbosa comparou setores obrigados e não obrigados e encontrou arrecadação maior nos primeiros. Ela avisa que faltaram outras variáveis e que a política explica só parte do aumento [@barbosa2011, p. 55-56]. Sousa descreveu a mudança por dentro da secretaria: a fiscalização passou a olhar mais o presente, a distância, com conferência eletrônica no lugar da manual [@sousa2010, p. 115-117].

**Estados brasileiros.** Conceição associou a adoção a um aumento médio de 9,05% na arrecadação de ICMS, com dados de 2008 a 2016, segundo o resumo [@conceicao2019].

Nenhum desses estudos mede o seu galpão. Eles medem declaração e arrecadação. O custo de esperar, de guardar formulário e de limpar números ficou fora da conta, e é o que esta aula trata. Bellon e colegas ajudam a não ser ingênuo dos dois lados: a nota eletrônica barateou a emissão e, ao mesmo tempo, algumas empresas não sobreviveram a ela.

## O que está firme e o que é escolha
| Afirmação | De onde vem |
|---|---|
| Autorização não confirma o imposto | norma, lida em 30/12/2026 |
| Duas autoridades sem conversa podem autorizar duas notas | prova da aula e reconhecimento no manual |
| A rejeição por duplicidade liderou um dia de NFC-e | exemplo oficial de 2018, um dia, sem método |
| Esperar até custar o mesmo que a saída limita o prejuízo a duas vezes | prova da aula, custo constante |
| Grave antes de transmitir | recomendação da aula, apoiada nas regras 204 e 539 |
| Três minutos na Ipê-Roxo | escolha, com números inventados |

Das 17 obras desta aula, 2 foram lidas só no resumo, e as demais na íntegra ou nas partes indicadas. As regras de contingência, os códigos de rejeição e as datas **envelhecem depressa**. Só a nota técnica dos novos tributos teve pelo menos três versões em dezembro de 2026, na lista que consultamos. Antes de programar, abra o portal, anote a versão e peça a confirmação de quem responde pelo fiscal. Esta aula não é orientação tributária.

## Perguntas em aberto
**A lápide perdida.** O que os estados sem inutilização recomendam para o pedido que pode chegar atrasado? Não encontramos resposta escrita. Um pedido formal de esclarecimento, com o cenário da Cerâmica Pau-Ferro, seria um bom começo.

**Quanto custa o silêncio?** Os estudos medem o ganho do fisco. Nenhum dos que lemos mede minutos parados por nota, por porte de empresa. Um registro de emissão de várias empresas, com participação voluntária, permitiria começar. A ameaça é a seleção: quem aceita participar tende a ser quem já mede.

**O fim do recibo reduz as notas em dobro?** A mudança prevista para abril de 2027 cria um antes e um depois. Comparar a taxa das rejeições 204 e 539 nos dois períodos é viável para um estado, que tem os dados. A dificuldade será separar esse efeito do das mudanças da reforma tributária, no mesmo ano.

## O que faria esta aula mudar de conselho
Se a reserva passasse a consultar a origem antes de autorizar, o número novo deixaria de ser necessário. Se a consulta de situação dissesse "não consta **e não será aceita**", a segunda espera acabaria. E, se um estudo mostrasse que a maior parte das paradas vem do serviço público, e não da empresa, o cartão da expedição perderia a sua primeira pergunta.

## Quatro frases para levar
- Autorizar é ocupar um lugar na sequência, e não receber um elogio.
- O número novo não evita a segunda nota: ele permite saber qual delas cancelar.
- Grave antes de enviar, e repita o que foi gravado.
- A regra diz quando mudar de porta; alguém ainda precisa dizer quem tem a chave.
