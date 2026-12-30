# ideia
## Uma esteira com meta é um combinado sobre quem decide
A primeira passada entregou um programa que publica aos poucos, mede e volta. Agora olhe para ele como quem vai responder por ele às 14h de uma terça-feira. O programa guarda uma decisão que alguém tomou antes: a partir de que medida a versão nova perde o direito de continuar.

::: definicao Regra de onda
Uma **leitura** é o que o painel diz de uma versão em uma janela: quantos pedidos ela atendeu e quantos falharam. Uma **regra de onda** recebe a leitura e devolve uma de três ações: *seguir* para a fatia seguinte, *esperar* na mesma fatia ou *voltar* para a versão anterior. Uma **esteira** é a regra aplicada em sequência, até publicar, voltar ou chamar uma pessoa.
:::

As três ações parecem óbvias. O que quase nunca está escrito são os casos entre elas. O que a regra faz quando a leitura é fraca demais para decidir? E quando não chega leitura nenhuma? Esta aula mostra que os dois casos são os que mais pesam, e que é neles que a conversa entre pessoas fica difícil.

## Dois usos do canário que pedem réguas diferentes
A mesma palavra cobre dois trabalhos.

**Achar um desastre.** Para isso, pouca gente e pouco tempo bastam. O capítulo do Google sobre canários diz que uma avaliação básica não precisa de uma população grande para achar as condições críticas. Diz também que encerrar depois de um punhado de consultas não dá sinal útil quando os pedidos são variados [@canario2018].

**Dar prova de que a versão é boa.** Aqui o tamanho manda. A Uber descreve um sistema que faz as duas coisas com peças separadas: uma vigia a métrica o tempo todo, para parar; outra decide quando aumentar a fatia, conforme a amostra necessária para enxergar um defeito [@zhao2019, p. 1, 2]. O sistema da Microsoft para o Azure separa por tempo. Uma parte rápida olha uma hora antes e depois de cada publicação; uma parte lenta olha trinta dias [@gandalf2020, p. 390]. O motivo está em um exemplo dos autores: uma falha que só apareceu mais de 32 horas depois [@gandalf2020, p. 392].

Quem pede "libera, o canário passou" costuma ter o primeiro uso na mão e o segundo na frase. [aula:gateonda] ensina a escrever os critérios de cada um. Este projeto põe os dois em uma máquina, com gente em volta.

## A terça-feira que esta aula acompanha
O Banco Alameda, que é fictício, tem mil pedidos de extrato por minuto. Todos os números daqui são inventados. Quatro pessoas aparecem.

- **Iara** comanda a publicação, como na primeira passada.
- **Otávio** cuida do produto. Às 14h sai um aviso para 400 mil clientes: "seu extrato agora mostra a tarifa por tipo". Ele prometeu essa data à área que responde a reclamações.
- **Nilo** está de plantão. É quem mais conhece o coletor de métricas, o programa que conta os pedidos de cada versão.
- **Selma** dirige os canais do banco. Ela não acompanha a onda; vai receber a notícia.

Às 13h, a versão nova entra com 5% dos pedidos. Ela tem um defeito que ninguém conhece: falha em um pedido a cada 200, nas contas com muitos lançamentos. Às 13h10, o painel mostra **uma** falha em 500.

```svg alt="Linha do tempo de treze horas a catorze e vinte com oito momentos: começo da onda, pausa, painel que cala, avanço para 25 por cento, publicação para todos, dúvida de Nilo, aviso e volta" legenda="Leia de cima para baixo. Roxo: o painel sem voz. Vermelho: a esteira avançou sem prova. Os 17 minutos entre 13h55 e 14h12 são o assunto da segunda metade da aula."
<svg viewBox="0 0 400 392" font-family="system-ui"><rect width="400" height="392" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A terça-feira, em oito momentos</text><path d="M104 58V366" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="104" cy="62" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="88" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">13h00</text><text x="124" y="67" font-size="15" fill="#e6edf3" text-anchor="start">onda de 5% começa</text><circle cx="104" cy="105" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="88" y="110" font-size="15" fill="#a9b7c6" text-anchor="end">13h10</text><text x="124" y="110" font-size="15" fill="#e6edf3" text-anchor="start">1 falha em 500: pausa</text><circle cx="104" cy="148" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="88" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">13h20</text><text x="124" y="153" font-size="15" fill="#e6edf3" text-anchor="start">coletor reinicia, painel cala</text><circle cx="104" cy="191" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="88" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">13h30</text><text x="124" y="196" font-size="15" fill="#e6edf3" text-anchor="start">lê 0,0 e vai a 25%</text><circle cx="104" cy="234" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="88" y="239" font-size="15" fill="#a9b7c6" text-anchor="end">13h40</text><text x="124" y="239" font-size="15" fill="#e6edf3" text-anchor="start">lê 0,0 e publica a todos</text><circle cx="104" cy="277" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="88" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">13h55</text><text x="124" y="282" font-size="15" fill="#e6edf3" text-anchor="start">Nilo vê a coluna vazia</text><circle cx="104" cy="320" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="88" y="325" font-size="15" fill="#a9b7c6" text-anchor="end">14h12</text><text x="124" y="325" font-size="15" fill="#e6edf3" text-anchor="start">Nilo avisa</text><circle cx="104" cy="363" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="88" y="368" font-size="15" fill="#a9b7c6" text-anchor="end">14h20</text><text x="124" y="368" font-size="15" fill="#e6edf3" text-anchor="start">volta concluída</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M104 62V363"/></circle></svg>
```

Repare no que ainda não aconteceu. Ninguém errou. Há uma medida fraca, uma hora marcada e pessoas que respondem por coisas diferentes. O resto da aula é o que cada uma faz com isso.

# imagine
A sessão para quinze pessoas acerta em uma coisa que a frase "publicar aos poucos" perde: há alguém na sala com autoridade para parar, e todos sabem qual é o sinal.

Ela engana em duas. Quinze pessoas na plateia reagem, e o silêncio delas diz algo. No painel, silêncio pode querer dizer que está tudo bem ou que o microfone caiu. A segunda diferença é que a cena ruim termina quando a cortina fecha. Uma versão com defeito pode ter gravado dados, enviado avisos ou debitado contas, e fechar a cortina não desfaz isso.

A analogia também esconde quem escolheu a hora da estreia. No teatro, quem marca a data e quem segura o texto antigo costumam conversar todo dia. Em uma empresa, podem ser duas diretorias.

# preveja
## A versão sã é parada em uma de cada cinco janelas
No programa da primeira passada, a falha vem em intervalo fixo, para a saída ser sempre igual. Em um serviço de verdade, ela vem por acaso. Antes de rodar, arrisque: uma versão tão boa quanto a antiga, com uma falha a cada 2.000 pedidos, é parada pela regra em que parte das janelas de 500? E uma com uma falha a cada 50 é mandada de volta sempre?

```python rodar
from math import comb


def chance(falhas, pedidos, taxa):
    casos = comb(pedidos, falhas)
    certos = pedidos - falhas
    return casos * taxa**falhas * (1 - taxa) ** certos


PEDIDOS = 500
print("uma falha em   segue   pausa   volta")
for uma_em in (2000, 1000, 300, 200, 100, 50):
    pesos = [chance(k, PEDIDOS, 1 / uma_em) for k in range(8)]
    segue = pesos[0]
    pausa = sum(pesos[1:])
    volta = 1 - segue - pausa
    print(f"{uma_em:12}  {segue:6.1%}  {pausa:6.1%}  {volta:6.1%}")
```

A versão sã é pausada em 22% das janelas. Se a equipe publica todo dia, isso é uma pausa por semana sem motivo. E a versão ruim da primeira passada, que ali voltava sempre, só volta de primeira em 78% das vezes. Nas outras, fica na espera. O acaso não estava no programa curto, e ele muda a conversa inteira.

Leia agora a linha do 200, que é a versão de Otávio. Em 91% das janelas ela pausa, e quase nunca volta sozinha. **A pausa é a resposta mais comum desta esteira**, para versões boas e ruins. É a ação que ninguém ensaiou.

A conta supõe pedidos independentes e uma taxa só. Falhas reais vêm em grupos, porque a mesma pessoa tenta de novo. Isso piora os dois lados: mais pausas por azar e menos informação por falha.

## O alarme do serviço não vê o canário
Outra previsão que costuma falhar: "se der problema, o alarme geral toca". Com 5% na versão que falha uma vez em 50 e o resto na antiga, a taxa do serviço inteiro é $0{,}05 \times 2\% + 0{,}95 \times 0{,}05\% = 0{,}1475\%$. Dividida pelo orçamento de 0,1%, dá velocidade 1,5. O alarme de 14,4 continua calado.

O valor 14,4 também tem dono e contexto. No livro do Google, ele é o ritmo que gasta 2% do orçamento de trinta dias em uma hora, e vem acompanhado de uma janela curta de cinco minutos [@alertslo]. A primeira passada o usou em janelas de dez minutos e em uma fatia do tráfego. É uma escolha da aula, e não uma recomendação do livro. O mesmo capítulo avisa que, com poucos pedidos, uma única falha já produz uma taxa enorme [@alertslo]. A métrica **separada por versão** é o que faz o canário existir. Guarde isso: é a peça que vai cair.

## Quem causou avisa primeiro?
A terceira previsão é sobre gente. Muita gente supõe que quem mexeu em alguma coisa é quem avisa mais rápido, porque sabe onde olhar.

ChongWoo Park testou algo próximo em um experimento da sua tese. Estudantes de administração leram um caso de projeto de tecnologia com problema e disseram se contariam à chefia. Quando a falha era de um fornecedor de fora, a disposição de contar era **maior** do que quando a falha era da própria pessoa. O prazo apertado também empurrou na direção de contar, por um caminho indireto: a pessoa achava mais que aquilo precisava ser relatado [@park2007, p. 72].

É papel e intenção, e não comportamento; o autor diz isso [@park2007, p. 74]. Ainda assim, a leitura útil para uma escala de plantão é incômoda: **quem está mais perto da causa é quem tem mais informação e mais motivo para esperar.** Um processo que depende de essa pessoa vencer o próprio receio foi mal desenhado.

# rodar
## 13h10: uma falha em quinhentos não acusa nem absolve
A esteira pausou. Otávio olha o painel e diz: "uma falha em 500? A versão antiga também falha. Vamos parar o banco por causa de **uma**?".

Iara responde: "eu também não consigo dizer que ela está boa".

Os dois estão certos, e dá para medir quanto. Compare duas histórias. Na primeira, a versão nova é igual à antiga: uma falha em 2.000. Na segunda, é dez vezes pior: uma em 200. Para cada quantidade de falhas, divida a chance de ver aquilo na segunda história pela chance de ver aquilo na primeira. Esse número é a **balança**. Perto de 1, os dados não preferem nenhuma das duas.

```python rodar
SA, RUIM = 1 / 2000, 1 / 200


def balanca(falhas, pedidos):
    certos = pedidos - falhas
    pelo_acerto = (1 - RUIM) / (1 - SA)
    return (RUIM / SA) ** falhas * pelo_acerto**certos


for falhas in range(4):
    print(falhas, "em 500 ->", round(balanca(falhas, 500), 2))


def destino(taxa, minutos, por_minuto=50):
    vivos, ruim, sa = {1: 1.0}, 0.0, 0.0
    for n in range(501, 501 + minutos * por_minuto):
        novos = {}
        for falhas, peso in vivos.items():
            for soma, p in ((1, taxa), (0, 1 - taxa)):
                k, q = falhas + soma, peso * p
                razao = balanca(k, n)
                if razao >= 20:
                    ruim += q
                elif razao <= 1 / 20:
                    sa += q
                else:
                    novos[k] = novos.get(k, 0) + q
        vivos = novos
    return ruim, sa, 1 - ruim - sa


print("espera   versão      volta   segue   sem resposta")
for minutos in (10, 20, 30):
    for nome, taxa in (("sã", SA), ("defeituosa", RUIM)):
        r, s, d = destino(taxa, minutos)
        print(f"{minutos} min   {nome:10}  {r:6.0%}  {s:6.0%}  {d:6.0%}")
```

Uma falha em 500 dá 1,05. **A janela das 13h10 não disse nada.** Nem a favor de Otávio, nem a favor de Iara. Duas falhas já dariam 10, e nenhuma daria 0,1.

A segunda parte do programa responde à pergunta que resolve a conversa: quanto custa saber? Ela deixa a fatia em 5% e pesa cada pedido novo. Com balança em 20, volta; em 1/20, segue. Em mais vinte minutos, uma versão sã é liberada em 71% dos casos, e a defeituosa é apanhada em 85%. Em trinta minutos, são 90% e 92%. A conta soma todos os caminhos possíveis, sem sorteio. A garantia por trás do corte em 20 está demonstrada em [aula:gateonda]: por mais vezes que se olhe, uma versão sã é acusada em no máximo 5% das vezes. A Netflix usa um parente mais geral dessa ideia nos seus canários [@lindon2022, p. 1, 2].

### Os interesses, antes da resposta
**Otávio** tem uma promessa com hora. Se o aviso sair às 14h e o extrato novo não estiver lá, a central recebe ligações de quem procurou e não achou. Ele também se lembra das pausas anteriores, e uma em cada cinco foi à toa. A impaciência dele é, em parte, **uma informação correta sobre a esteira**.

**Iara** responde pela meta. Ela sabe que a pausa é fraca, mas foi ela quem a escreveu. Se passar por cima na primeira vez que incomoda, a regra deixa de existir.

| caminho | a favor | o que se perde |
|---|---|---|
| seguir para 25% agora | a data de Otávio; a prova chega cinco vezes mais rápido | se a versão for a ruim, cada minuto passa de 50 para 250 pessoas expostas |
| ficar em 5% até 13h40 e decidir pela balança | cada lado sabe o que o fará mudar de ideia | meia hora de folga, e uma chance de 4% a 8% de chegar lá sem resposta |
| voltar já | nenhuma pessoa a mais | um dia; e a equipe aprende que pausa quer dizer derrota |

As duas primeiras se defendem. Acelerar com 250 pessoas por minuto pode ser a melhor escolha em um serviço que só lê dados e volta em segundos. Iara escolhe a segunda porque a volta do banco leva oito minutos, e meia hora ainda cabe antes das 14h.

O que faz a conversa andar é a frase dela: "Otávio, você tem razão sobre a falha. Ela não prova nada. Preciso de meia hora para ela provar. Se às 13h40 a balança não tiver decidido, você consegue passar o aviso para as 15h?". Ele liga para quem envia. Consegue.

Note o preço. O aviso das 15h pega gente saindo do trabalho, e a central precisará de duas pessoas a mais no fim da tarde. Otávio paga essa conta, e Iara diz isso em voz alta para Selma, para que não pareça atraso dele.

A pesquisa sobre pressa em software sustenta os dois lados da mesa. Miikka Kuutila e colegas reuniram 102 artigos. A maioria dos estudos de boa qualidade relata **mais** produtividade e **menos** qualidade sob pressão de tempo [@kuutila2020, p. 1]. Pressa funciona, no curto prazo. A conta aparece em revisão e teste pulados. E os autores lembram que resultados sem efeito podem ter ficado sem publicação [@kuutila2020, p. 48].

## 13h20: o conserto que calou o painel
Enquanto a balança anda, Nilo cumpre uma tarefa da lista: reinicia o coletor de métricas, que está usando memória demais. O coletor volta sem a etiqueta da versão nova. Os pedidos dela deixam de ser contados.

O painel passa a mostrar **versão nova: 0,0**. A linha da primeira passada explica por quê: `c["falhas"] / max(c["total"], 1)`. O `max` foi posto ali para evitar a divisão por zero. Com zero pedidos contados, a conta dá zero falha. **O silêncio ficou igual à saúde.**

Às 13h30 a esteira lê 0,0 e segue para 25%. Às 13h40 lê 0,0 de novo e publica para todos. Iara vê os zeros e lê o que esperava ler: decidiu a favor de Otávio. O aviso sai às 14h.

Às 13h55, Nilo repara que o painel não mostra *quantos* pedidos a versão nova atendeu. Ele pensa: "será que fui eu?". Decide confirmar antes de falar. Avisa às 14h12. A volta termina às 14h20.

## Quanto custou cada demora
```python rodar
UMA_EM = 200
POR_MINUTO = 1000


def falhas(trechos):
    pedidos = sum(m * POR_MINUTO * f / 100 for m, f in trechos)
    return pedidos / UMA_EM


# (minutos, fatia em %)
aconteceu = [(30, 5), (10, 25), (40, 100)]
avisou_antes = [(30, 5), (10, 25), (23, 100)]
silencio_para = [(30, 5)]
print("como aconteceu:", falhas(aconteceu))
print("com o aviso às 13h55:", falhas(avisou_antes))
print("se o silêncio parasse a onda:", falhas(silencio_para))
```

Foram 220 pedidos com erro. Se Nilo tivesse falado às 13h55, seriam 135. Se a esteira tratasse o silêncio como motivo para esperar, seriam 7 ou 8.

```svg alt="Três barras: 220 falhas como aconteceu, 135 com o aviso às 13h55 e 7,5 se o silêncio pausasse a onda" legenda="O pedaço que o receio custou vai da primeira à segunda barra. O pedaço que a regra custou vai da primeira à terceira."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Pedidos com erro, em três versões</text><text x="20" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">como aconteceu</text><rect x="20" y="72" width="300" height="26" rx="4" fill="#fb8b8b"/><text x="328.0" y="91" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">220</text><text x="20" y="128" font-size="15" fill="#a9b7c6" text-anchor="start">aviso às 13h55</text><rect x="20" y="136" width="184" height="26" rx="4" fill="#facc15"/><text x="212.0909090909091" y="155" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">135</text><text x="20" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">silêncio pausa a onda</text><rect x="20" y="200" width="10" height="26" rx="4" fill="#34d399"/><text x="38.22727272727273" y="219" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7,5</text></svg>
```

Leia as duas diferenças juntas. Os 17 minutos de receio custaram 85 falhas. A regra que confundiu silêncio com saúde custou mais de 200, e estava escrita havia meses, com o nome de ninguém. Na reunião de amanhã, só uma das duas tem rosto.

# linhas
## A esteira precisa de uma quarta leitura: a que não chegou
O conserto não é trocar o `max`. É admitir que faltava um valor na conta.

::: definicao Leitura muda
Uma leitura é **muda** quando o painel contou muito menos pedidos do que a fatia deveria receber. Com 10 mil pedidos na janela e 5% na versão nova, esperam-se perto de 500. Se vieram zero, ou 40, a leitura não diz que a versão está boa. Diz que ninguém está olhando.
:::

A versão antiga da regra tratava a muda como boa. A nova a trata como fraca: espera, e chama uma pessoa se a paciência acabar.

```svg alt="Quatro leituras à esquerda ligadas a ações à direita: boa segue, fraca espera, ruim volta, muda espera; uma linha tracejada liga muda a segue" legenda="A linha tracejada é o defeito da regra antiga. Duas leituras diferentes pedem a mesma espera, por motivos diferentes: a fraca pede tempo, e a muda pede alguém."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="90" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle">leitura</text><text x="300" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle">ação</text><rect x="30" y="44" width="120" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="90" y="71" font-size="17" fill="#e6edf3" text-anchor="middle">boa</text><path d="M152 65H226" stroke="#34d399" stroke-width="2.5"/><path d="M224 58l12 7-12 7z" fill="#34d399"/><rect x="240" y="44" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="71" font-size="17" fill="#e6edf3" text-anchor="middle">segue</text><rect x="30" y="106" width="120" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="90" y="133" font-size="17" fill="#e6edf3" text-anchor="middle">fraca</text><path d="M152 127H226" stroke="#facc15" stroke-width="2.5"/><path d="M224 120l12 7-12 7z" fill="#facc15"/><rect x="240" y="106" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="133" font-size="17" fill="#e6edf3" text-anchor="middle">espera</text><rect x="30" y="168" width="120" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="90" y="195" font-size="17" fill="#e6edf3" text-anchor="middle">ruim</text><path d="M152 189H226" stroke="#fb8b8b" stroke-width="2.5"/><path d="M224 182l12 7-12 7z" fill="#fb8b8b"/><rect x="240" y="168" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="195" font-size="17" fill="#e6edf3" text-anchor="middle">volta</text><rect x="30" y="230" width="120" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="90" y="257" font-size="17" fill="#e6edf3" text-anchor="middle">muda</text><path d="M152 251H226" stroke="#c084fc" stroke-width="2.5"/><path d="M224 244l12 7-12 7z" fill="#c084fc"/><rect x="240" y="230" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="257" font-size="17" fill="#e6edf3" text-anchor="middle">espera</text><path d="M152 257C190 257 186 78 226 70" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M222 63l14 5-11 9z" fill="#fb8b8b"/><text x="200" y="291" font-size="15" fill="#fb8b8b" text-anchor="middle">tracejado: o que o max(total, 1) fazia</text></svg>
```

Será que isso resolve em **todas** as ordens em que as leituras podem chegar? Com quatro leituras possíveis e três ondas, dá para verificar uma por uma.

```python rodar
from itertools import product

LEITURAS = ("boa", "fraca", "ruim", "muda")
ONDAS, PACIENCIA = 3, 2


def antiga(leitura):
    como_zero = {"muda": "boa"}
    leitura = como_zero.get(leitura, leitura)
    acoes = {"boa": "segue", "ruim": "volta"}
    return acoes.get(leitura, "espera")


def nova(leitura):
    acoes = {"boa": "segue", "ruim": "volta"}
    return acoes.get(leitura, "espera")


def esteira(regra, historia):
    onda, esperas, provas = 0, 0, []
    for leitura in historia:
        acao = regra(leitura)
        if acao == "volta":
            return "voltou", provas
        if acao == "espera":
            esperas += 1
            if esperas > PACIENCIA:
                return "chamou pessoa", provas
            continue
        provas.append(leitura)
        onda, esperas = onda + 1, 0
        if onda == ONDAS:
            return "publicou", provas
    return "em andamento", provas


def examinar(regra):
    fins, ruins = {}, []
    for tamanho in range(1, 7):
        for historia in product(LEITURAS, repeat=tamanho):
            fim, provas = esteira(regra, historia)
            if tamanho == 6:
                fins[fim] = fins.get(fim, 0) + 1
            if fim == "publicou" and set(provas) != {"boa"}:
                ruins.append(historia)
    return dict(sorted(fins.items())), ruins


for nome, regra in (("antiga", antiga), ("nova", nova)):
    fins, ruins = examinar(regra)
    print(nome, fins)
    print("  publicou sem prova:", len(ruins), ruins[:1])
```

A regra antiga publica sem prova em 1.295 das histórias de até seis leituras, e o programa mostra a menor: duas ondas boas e uma muda. Uma equipe que testasse "tudo bom", "tudo ruim" e "tudo fraco" nunca a veria. A regra nova não publica sem prova em nenhuma. O preço está ao lado: entre as histórias de seis leituras, ela chama uma pessoa em 800, e a antiga, em 130. Alguém vai receber essas chamadas. Voltaremos a isso.

O programa examinou histórias de até seis leituras. A demonstração vale para qualquer tamanho.

::: teorema Sem prova não há publicação
Seja uma esteira com $K$ ondas e paciência $P$, que segue só com leitura boa, volta com leitura ruim, espera com fraca ou muda e chama uma pessoa na espera de número $P+1$ da mesma onda. Então: (a) se ela publica, cada uma das $K$ ondas teve uma leitura boa, e nenhuma leitura ruim chegou antes; (b) toda história termina em no máximo $K(P+1)$ leituras.
:::

::: demonstracao
**(a)** Afirme que, enquanto a esteira anda, o número de ondas vencidas é igual ao número de leituras boas recebidas. No começo, os dois são zero. Uma leitura boa soma um aos dois. Uma fraca ou muda não muda nenhum. Uma ruim encerra a esteira sem publicar. Logo a igualdade se mantém a cada passo. Publicar exige $K$ ondas vencidas, portanto $K$ leituras boas, uma em cada onda. E, se uma ruim tivesse chegado, a esteira já teria parado.

**(b)** Em uma onda cabem no máximo $P$ esperas antes de uma leitura que a encerre: a boa, a ruim ou a espera de número $P+1$, que chama uma pessoa. São no máximo $P+1$ leituras por onda, e $K$ ondas.
:::

Com três ondas e paciência dois, são no máximo nove leituras, ou uma hora e meia. É um número que Otávio pode usar para marcar a hora do aviso.

::: limite O que a prova supõe
Que a leitura "boa" mereça o nome, isto é, que haja pedidos suficientes para ela pesar, como na balança da seção "Veja rodar". Que o contador de pedidos esperados não passe pelo mesmo coletor que pode calar. E que o relógio da esteira continue batendo: se ela mesma parar, nenhuma leitura chega, nem a muda.
:::

A segunda suposição é a mais fácil de violar. No incidente de junho de 2025, o Google Cloud contou que demorou cerca de uma hora para publicar o primeiro aviso, porque o painel de estado também dependia do que tinha caído. E que clientes com monitoramento ali dentro ficaram sem sinal [@gcp2025].

## A volta é um segundo programa, com os seus próprios defeitos
A seção de consertar para a frente ou voltar, em [aula:esteira], trata dos dados: a versão antiga precisa ler o que a nova gravou. Falta outro lado. **A volta é uma mudança**, e merece as mesmas perguntas da ida.

O caso mais caro que conhecemos está em uma ordem da comissão de valores dos Estados Unidos, a SEC, contra a corretora Knight. O código novo foi posto em oito servidores ao longo de alguns dias. Uma pessoa deixou de copiá-lo para um deles, e ninguém conferiu. O código novo também reaproveitava uma chave antiga, que em outra época ligava uma função aposentada [@sec2013, p. 5, 6]. No dia 1º de agosto de 2012, o oitavo servidor acordou essa função e começou a enviar ordens sem parar.

Então veio a volta. Sem saber a causa, a equipe tirou o código novo dos sete servidores em que ele estava **certo**. A chave continuou ligada, e os sete passaram a fazer o que o oitavo fazia [@sec2013, p. 8]. Em cerca de 45 minutos, foram mais de 4 milhões de execuções e uma perda acima de 460 milhões de dólares [@sec2013, p. 2].

| pergunta para a volta | o que respondia o projeto do extrato |
|---|---|
| Para qual versão exata, pelo resumo da imagem? | para a anterior guardada, e não para `estavel` |
| O que mais mudou junto: chave, configuração, tabela? | nada; o serviço só lê |
| Quanto tempo leva, medido em ensaio? | oito minutos, medidos em um dia calmo |
| Como se sabe que ela funcionou? | a contagem de pedidos da versão nova cai a zero **e** a da antiga sobe |
| Quem pode apertar sem pedir? | quem está no comando; ninguém precisa de autorização para voltar |

A quarta linha usa a lição do painel mudo: "zero pedidos na versão nova" só é boa notícia quando a outra coluna cresceu.

## Cinco por cento de quê?
O balanceador da aula escolhe pelo número do pedido. Em um extrato, isso faz a mesma pessoa ver a versão nova, a antiga e a nova de novo. O usual é escolher pela conta, para cada pessoa ficar do mesmo lado.

Isso cria outro problema. O defeito daquela terça-feira atingia contas com muitos lançamentos. Suponha 30 dessas contas ativas em uma janela. Com 5% das contas no canário, a chance de nenhuma delas estar lá é $0{,}95^{30} \approx 21\%$. Uma janela em cada cinco teria leitura perfeita, porque a versão nova não encontrou quem ela estraga.

Foi assim, em outra escala, no Google. A mudança que derrubou serviços em 12 de junho de 2025 tinha passado pela publicação por regiões. Mas o trecho com defeito só rodava com um tipo de regra que ainda não existia, e a publicação inteira passou sem o exercitar [@gcp2025]. **Onda protege contra o que ela encontra.** Antes de escolher a fatia, liste os tipos de caso que você teme e pergunte quantos de cada um aparecem na primeira janela. Se a resposta for "quase nenhum", garanta alguns de propósito, por exemplo com contas de teste.

# quebre
## Três empresas em que a onda não protegeu
Os relatos são das próprias empresas ou de quem as fiscaliza. Contam o que foi investigado e admitido, e não tudo o que aconteceu.

| caso | havia onda? | por onde o defeito passou |
|---|---|---|
| Google Cloud, 2025 | sim, para o programa | o trecho nunca rodou durante a onda; o dado que o acordou se espalhou pelo mundo em segundos [@gcp2025] |
| Cloudflare, 2019 | sim, para programas; não para regras de proteção | o procedimento permitia mandar regras ao mundo todo de uma vez, mesmo sem emergência [@cloudflare2019] |
| Knight, 2012 | sim, em servidores sucessivos | faltou um servidor, e nada conferia o conjunto [@sec2013, p. 6] |

Nos três existia uma prática boa com uma exceção ao lado. A exceção da Cloudflare tinha razão de ser: regras contra ataques precisam chegar depressa. O relato diz que, até a publicação, cada passo foi feito como mandava o procedimento, e lista o próprio procedimento entre as causas [@cloudflare2019]. Essa é a pergunta para a sua esteira: **que tipo de mudança entra sem passar pela onda, e quem decidiu isso?** Configuração, regra, dado de referência e conserto urgente são os suspeitos de sempre.

Há um detalhe da Knight que liga este assunto ao próximo. Antes da abertura do mercado, um sistema interno mandou 97 mensagens automáticas a um grupo de funcionários, com a pista do erro. Elas não tinham sido feitas como alarme, e em geral ninguém as lia [@sec2013, p. 6]. A má notícia chegou cedo. Não havia quem fosse encarregado de ouvi-la.

## 13h55: a má notícia tem 17 minutos de atraso
Volte a Nilo. Ele viu a coluna vazia e pensou que tinha sido ele. Precisava reiniciar o coletor; estava na lista; ninguém disse que havia uma onda andando. Na semana anterior, alguém perguntou em público "quem mexeu nisso?" por muito menos.

O que ele fez nesses 17 minutos? Procurou no registro a hora do reinício, tentou devolver a etiqueta, escreveu duas mensagens e apagou. Nada disso é descaso. Ele queria chegar com o problema e a solução.

O instinto tem fundamento. Leslie John, Hayley Blunden e Heidi Liu fizeram onze experimentos e viram que quem recebe uma má notícia gosta menos de quem a traz, mesmo quando a pessoa não tem culpa. O efeito diminui quando fica clara a boa intenção do mensageiro [@john2019]. [aula:mamensageiro] trata disso a fundo. Aqui interessa a versão de plantão: **avisar custa a quem avisa, e o benefício vai para gente que nunca saberá o nome dele.**

O aviso das 14h12 dizia: "acho que o coletor pode ter um problema, estou vendo". Iara levou três minutos para entender que aquilo pedia ação. Compare com uma forma que cabe em um minuto e não exige certeza:

- **O que vejo:** "o painel não conta pedidos da versão nova desde 13h20."
- **O que isso muda:** "os zeros das 13h30 e das 13h40 não valem. Publicamos sem prova."
- **O que não sei:** "se a versão está ruim."
- **O que peço, até quando:** "Iara, proponho voltar agora. Decide em dois minutos?"
- **De onde vem:** "reiniciei o coletor às 13h20; pode ter relação."

A última linha é a mais cara de escrever, e está no fim de propósito. Ela ajuda quem investiga. Não é uma confissão, e o aviso não pode esperar por ela.

A resposta de quem ouve decide se haverá um próximo aviso. Iara escreveu: "voltando agora. Obrigada, isso era o que faltava saber. Fica comigo na linha?". Nenhuma pergunta sobre o reinício.

## A diretora pergunta o nome
Na quarta-feira, Selma lê o resumo: 220 clientes com erro, um aviso que prometia o que não estava no ar por parte do tempo, a central cheia. Pergunta a Iara: "quem reiniciou o coletor?".

Não suponha crueldade. Selma vai a uma reunião em que lhe perguntarão a mesma coisa. Um nome parece uma resposta, e "foi o sistema" soa como fuga. Otávio discorda da ideia de não dizer: "se eu erro uma data, meu nome aparece. Por que aqui ninguém tem nome?". **A objeção dele é boa**, e muita análise dita sem culpados merece ouvi-la.

| resposta de Iara | a favor | o que se perde |
|---|---|---|
| "Foi o Nilo; já conversamos" | rápida, e Selma tem o que dizer | da próxima vez, o reinício não será contado; e o `max` continua lá |
| "Não apontamos pessoas aqui" | protege Nilo hoje | Selma fica sem resposta e desconfia; Otávio vê dois pesos |
| "Quem estava de plantão reiniciou, como mandava a lista. Cinco coisas permitiram que isso virasse 220 erros. Cada conserto tem dono e data" | responde, e põe nome no que ainda vai acontecer | exige o trabalho de achar as cinco; Selma pode insistir |

Iara escolhe a terceira. O texto conta **o que foi feito, em que ordem e com que informação**, pelo papel de cada um. Os nomes aparecem nos consertos:

1. A regra lia ausência de dados como saúde. *Conserto: leitura muda espera. Dona: Iara, sexta-feira.*
2. O painel mostrava taxa sem contagem. *Dono: Caio, quarta.*
3. Era possível reiniciar o coletor durante uma onda. *Dono: Nilo, dia 20.*
4. O aviso a clientes tinha hora fixa, e não condição. *Dono: Otávio, próxima campanha.*
5. O plantão das últimas semanas ficou com uma pessoa. *Dona: Iara, com a área de pessoas, até o dia 15.*

Otávio lê o item 4 e diz: "esse é meu". Foi a resposta à pergunta dele. Responder pelo futuro também é responder.

### O que a pesquisa sustenta, e até onde
**O resultado contamina o julgamento.** William Lea e colegas mostraram três casos de hospital a 212 pessoas, com a mesma história e finais sorteados. Quanto pior o final, mais responsável pareceu quem estava envolvido, e mais gente escolheu punição [@lea2025]. O efeito é modesto: de 2,99 a 3,25 em uma escala de 5. Quem tinha experiência em segurança mostrou o mesmo viés, em grau menor. Se a versão nova estivesse sã naquela terça-feira, ninguém perguntaria quem reiniciou o coletor.

**A prática tem defesa de quem a usa.** O Google escreve que uma análise sem culpados procura as causas que contribuíram, sem acusar pessoa ou time, e supõe boa intenção com a informação disponível [@googlepm]. É o relato de uma empresa sobre si.

**A prova de que funciona ainda é fraca.** Uma revisão de 2026 reuniu 36 intervenções de cultura justa em serviços de saúde. Relata benefícios e pede definições mais claras e melhores métodos para implantar [@brown2026]. São programas com muitas peças ao mesmo tempo. Não encontramos, nesta busca, um experimento que sorteie equipes de tecnologia entre análises com e sem nome.

**Há um limite que a expressão "sem culpados" esconde.** Esconder um registro, sabotar, assediar ou repetir de propósito o que foi combinado parar não são assunto de análise de incidente. Têm canal próprio, com direito de defesa: gestão, área de pessoas, canal de denúncia. Misturar os dois estraga ambos. [aula:aposincidente] discute essa fronteira.

## O plantão que prepara o próximo incidente
Falta o item 5. O programa mostra as últimas oito semanas.

```python rodar
from collections import Counter

semanas = ["Nilo", "Bia", "Nilo", "Rute", "Nilo", "Caio", "Nilo", "Edu"]
acordou = {1: 2, 3: 1, 5: 3, 6: 1, 7: 2}

turnos = Counter(semanas)
noites = Counter()
for semana, vezes in acordou.items():
    noites[semanas[semana - 1]] += vezes
for pessoa, quantos in turnos.most_common():
    print(f"{pessoa}: semanas {quantos}, noites {noites[pessoa]}")
print(f"fatia de Nilo nas noites: {noites['Nilo'] / noites.total():.0%}")
```

Cinco pessoas, e Nilo com metade das semanas e oito das nove noites interrompidas. Ninguém planejou. Cada chamado sobre o coletor ia para quem resolvia em oito minutos, e a escala foi atrás dos chamados.

O que se sabe sobre isso é mais estreito do que parece. Uma revisão achou oito estudos sobre plantão em casa e sono: a quantidade de sono piora, e a qualidade piora na maioria deles. Quase nenhum separou noites com e sem chamado [@hall2017, p. 1]. Em um levantamento holandês com 157 pessoas, o cansaço andou junto com a **experiência** do plantão, em especial a tensão de não saber se o telefone toca, e não com a quantidade de horas [@ziebertz2015]. É uma fotografia de um momento, com respostas das próprias pessoas; não prova causa. Mas muda o alvo: dividir as semanas ajuda, e reduzir os chamados à toa ajuda também.

Lembre o preço da regra nova: ela chama mais gente. Se cada leitura muda acordar alguém às 3h, trocamos um defeito por outro. Por isso as ondas só andam em horário de trabalho, e a leitura muda de madrugada espera a manhã **com a versão antiga no ar**.

**A escolha de Iara.** Se Nilo sair da escala por dois meses, os problemas do coletor passarão de 8 para uns 20 minutos, até os outros aprenderem. Com a versão ruim no ar para todos, são 12 minutos a mais, ou 60 falhas em um dia como aquele. Mantê-lo é mais seguro **esta semana** e mais arriscado em todas as outras. Ela deixa Nilo com uma semana em cada cinco, como os outros, põe Bia e Rute ao lado dele nos chamados do coletor e avisa Selma por escrito: "por dois meses, consertos mais lentos aqui. Em troca, três pessoas saberão fazer".

Quanto ao limite, o Google recomenda no máximo 25% do tempo em plantão e trata a compensação como parte da escala [@googleoncall]. É a regra de uma empresa enorme. [aula:capreal] refaz a conta para times pequenos. Pagamento de sobreaviso, descanso e jornada seguem a lei e o contrato. No Brasil, a Súmula 428 do Tribunal Superior do Trabalho diz que levar o celular, sozinho, não caracteriza sobreaviso, e que estar em escala, à espera do chamado durante o descanso, caracteriza [@tst428]. Bráulio de Matos conclui, em dissertação na UFRGS, que essa figura não dá conta sozinha do trabalho conectado de hoje [@matos2018]. Para o seu caso, fale com a área de pessoas ou com quem advoga.

::: limite O que estas pesquisas não dizem
Quase todas vêm de hospitais, de simulações no papel ou de empresas enormes que falam de si. Nenhuma mediu uma esteira pausada com um diretor na sala. A leitura que as junta é desta aula. Use-a para fazer perguntas melhores ao seu time, e não para vencer uma discussão.
:::

# agora
## Exercícios
::: exercicio 1. Quem paga a pausa?
O time quer trocar a regra: pausar só com velocidade acima de 2, em vez de 1. A janela tem 500 pedidos. (a) Quantas falhas passam a ser toleradas? (b) A versão sã, com uma falha a cada 2.000, pausa em que parte das janelas? (c) E a defeituosa, com uma a cada 200, **deixa** de pausar em que parte? (d) Quem ganha e quem perde com a troca?
:::
::: solucao
(a) Velocidade 2 é uma falha em 500, então uma falha é tolerada, e duas pausam. (b) A chance de duas ou mais falhas com taxa 1/2.000 é $1 - 0{,}9995^{500} - 500 \times 0{,}0005 \times 0{,}9995^{499} \approx 2{,}6\%$. Antes eram 22%. (c) A chance de zero ou uma falha com taxa 1/200 é $0{,}995^{500} + 500 \times 0{,}005 \times 0{,}995^{499} \approx 28{,}7\%$. Antes eram 8%. (d) Ganha quem tem data: as pausas à toa quase somem. Perde quem usa o extrato quando a versão é ruim: a chance de ela passar à fatia de 25% mais que triplica. A regra não ficou melhor nem pior. O custo mudou de pessoa, e essa pessoa não estava na reunião.
:::

::: exercicio 2. Quatro leituras
A fatia é 5% de 10 mil pedidos. Classifique cada leitura em boa, fraca, ruim ou muda, com a balança de 20 e 1/20: (a) 510 pedidos, 0 falhas; (b) 35 pedidos, 0 falhas; (c) 1.600 pedidos acumulados, 1 falha; (d) 480 pedidos, 4 falhas.
:::
::: solucao
(a) **Fraca.** A balança dá perto de 0,1, e 1/20 é 0,05. Zero falha em 510 ainda é pouco. (b) **Muda.** Esperavam-se 500. Que haja zero falha não importa. (c) A balança é $10 \times (0{,}995/0{,}9995)^{1599} \approx 0{,}007$: **boa**. Uma falha não impede a prova, quando há pedidos suficientes. (d) **Ruim.** A balança passa de 1.000. Se você marcou (b) como boa, releia o que aconteceu às 13h30.
:::

::: exercicio 3. Ache a menor história ruim
Um colega propõe: "duas leituras mudas seguidas valem uma boa, porque o coletor sempre cai, e não dá para parar o banco por isso". Com três ondas, dê a menor história em que essa regra publica sem prova nenhuma. Depois responda ao colega em duas frases.
:::
::: solucao
Seis leituras mudas: cada par vence uma onda, e a versão chega a todos sem que um só pedido dela tenha sido contado. A regra é pior que a antiga em um sentido: agora o descuido está escrito. Ao colega: "você tem razão de que o coletor cai demais, e isso trava todo mundo. Vamos consertar o coletor e, até lá, contar os pedidos também no balanceador, para a onda não depender dele". A primeira frase reconhece o problema real, e a segunda oferece uma saída que não gasta a segurança de quem usa.
:::

::: exercicio 4. Fatia para quem importa
Há 30 contas do tipo frágil ativas por janela, e a escolha é por conta. Que fatia garante 95% de chance de pelo menos uma delas estar no canário? Diga também por que isso ainda é pouco.
:::
::: solucao
Queremos $1 - (1-f)^{30} \ge 0{,}95$, ou $f \ge 1 - 0{,}05^{1/30} \approx 9{,}5\%$. Com 5%, a chance é 79%. É pouco porque **estar** no canário não é **falhar** no canário: se o defeito aparece em uma parte dos acessos daquela conta, uma conta pode passar limpa. A saída mais barata costuma ser incluir de propósito algumas contas de teste do tipo frágil, e não aumentar a fatia para todo mundo.
:::

::: exercicio 5. Escreva o aviso (resposta escrita)
Você está de plantão. Às 16h05, percebe que a cópia de segurança da noite está vazia há três dias, e que foi você quem mudou o caminho da pasta. Não sabe se houve perda. Escreva a mensagem ao canal do time, em até 80 palavras.
:::
::: solucao
Uma versão: "A cópia de segurança da noite está vazia desde segunda-feira. Hoje, se perdermos o banco, voltamos a três dias atrás. Ainda não sei se algo precisou dela nesse período. Proponho rodar uma cópia manual agora; leva 40 minutos e deixa a consulta lenta. Marta, posso começar? Preciso da resposta até 16h15. Contexto: mudei o caminho da pasta na segunda. Aviso de novo às 16h50, com o que eu tiver."

**Correção, de 0 a 5.** O fato e o que ele muda vêm na primeira ou na segunda frase (1). Separa o que se sabe do que não se sabe (1). Pede uma decisão a uma pessoa, com hora (1). Dá a pista da causa em uma linha, sem se punir e sem esconder (1). Marca o próximo aviso (1). Perde um ponto quem começa por desculpas: o time precisa agir antes de consolar.
:::

::: exercicio 6. Responda em voz alta (resposta falada)
Grave até 90 segundos. Você é Iara. Selma pergunta "quem foi?", e Otávio, ao lado, diz: "quando é comigo, tem nome". Responda aos dois.
:::
::: solucao
Um caminho: "Selma, quem estava de plantão reiniciou o coletor, como a lista mandava. Se eu puser outra pessoa ali amanhã, acontece de novo, porque a esteira lia falta de dado como saúde. Isso já tem conserto, e a dona sou eu, até sexta. Otávio, você tem razão: aqui também tem nome. Ele está em cada conserto, com data. O que eu não vou fazer é pôr um nome na causa, porque a causa são cinco coisas. Se você encontrar uma sexta que dependa de alguém ter agido de má-fé, isso não é desta reunião, e eu levo ao canal certo hoje. Selma, para a sua reunião das 15h, a frase é: 220 clientes afetados, uma hora e vinte, um conserto na sexta que impede a repetição."

**Correção, de 0 a 5.** Responde à pergunta com o que foi feito e pelo papel, sem fugir (1). Mostra que trocar a pessoa não muda o resultado (1). Reconhece a parte justa da objeção de Otávio (1). Dá dono e data ao que vem (1). Entrega a Selma algo que ela possa repetir acima (1). Tire um ponto por ironia ou por jargão. Se a resposta diz "a culpa é de todos", tire dois: é outra forma de não dizer nada.
:::

::: exercicio 7. O serviço que quase ninguém usa (nível de qualificação)
Uma área do banco emite cartas de crédito: 300 pedidos por dia. Um erro custa, em média, um dia de trabalho de duas pessoas, e o cliente é uma empresa. A diretora do produto quer a versão nova em cinco dias, por causa de um contrato. O chefe da operação quer "canário de um mês". Proponha a entrega, com números, e diga o que faria você mudar de ideia.
:::
::: solucao
**A conta que derruba os dois.** Para distinguir uma falha em 2.000 de uma em 200, a balança precisa de cerca de 660 pedidos **sem falha nenhuma**, e de mais se houver alguma. Com 25% do tráfego são 75 pedidos por dia: nove dias no melhor caso. Em cinco dias, com 375 pedidos, o silêncio não prova. Um mês, com 2.250, provaria, e custaria o contrato.

**Uma proposta defensável.** Trocar o tipo de prova. (1) Repetir na versão nova os pedidos dos últimos três meses, perto de 27 mil, sem efeito para fora, e comparar resposta com resposta: isso cobre diferença de resultado em tipos de pedido que já existiram. (2) Pôr no ar para a própria equipe e duas empresas avisadas, por três dias, com uma pessoa conferindo cada carta antes do envio. (3) Abrir para todas no quinto dia, com a conferência mantida para pedidos acima de um valor e para tipos sem exemplo no passado. (4) Escrever que, com 300 pedidos por dia, o alarme de velocidade não serve: uma única falha já toca. Trocar por investigar **cada** falha.

O capítulo do Google sobre alertas sugere caminhos do mesmo tipo para serviço de pouco tráfego, como gerar tráfego artificial ou juntar serviços pequenos para medir [@alertslo].

**Outra resposta defensável.** Recusar os cinco dias e propor nove, com a conta na mesa, se não houver como repetir pedidos antigos sem efeito externo.

**Correção.** Mostra por que a taxa não decide com esse volume (2). Troca a prova, em vez de só negociar o prazo (2). Diz o que cada prova não cobre (2). Trata a pessoa que confere como custo real, e pergunta quem ela é e o que deixa de fazer (1). Dá a cada chefe uma frase que ele possa aceitar (1). Diz o que mudaria a decisão, por exemplo descobrir que repetir um pedido antigo dispara uma cobrança (2).
:::

## Um estudo pequeno, com gente de verdade
**Pergunta.** Pedir o aviso de um quase-acidente com um modelo de cinco linhas, em que a causa vem por último e é opcional, aumenta o número de avisos e encurta a demora?

**Método.** Convide de 10 a 20 times de uma organização. Sorteie a ordem em que cada um passa a usar o modelo, um grupo a cada três semanas; assim todos recebem, e a comparação existe. Meça avisos por semana e, quando houver registro automático, os minutos entre o primeiro sinal e o aviso.

**O dado que evita o engano.** Mais avisos podem ser mais problemas ou menos medo. Compare com uma contagem que não depende da vontade de ninguém, como quedas vistas por máquina.

**Ameaças.** Quem se voluntaria já fala mais. O incidente grave no meio do estudo muda tudo. E o registro de quem avisou pode virar cobrança: guarde por time, com consentimento, e combine antes quem **não** terá acesso.

# lembrar
## Discussões que continuam
::: debate A volta deve ser automática?
**A favor:** a máquina não teme desagradar um diretor, e decide às 13h30 o que uma pessoa adiaria. O sistema do Azure para a publicação sozinho e abre um chamado com as evidências para o time dono [@gandalf2020, p. 390]. **Contra:** a volta é uma mudança, e a Knight mostra o que ela faz quando a causa é outra. **Onde as posições se encontram:** automatize a volta quando ela foi ensaiada, só mexe em código e a leitura não é muda. Nos outros casos, a máquina para a onda, e uma pessoa escolhe. O relato do Azure traz 92,4% de precisão em uma das camadas [@gandalf2020, p. 389]: mesmo ali, alguns alarmes foram falsos, e quem os atende precisa saber disso.
:::

::: debate Simplicidade ou rigor na régua?
O capítulo do Google recomenda o modelo mais simples que atenda ao objetivo e avisa que perseguir a correção técnica costuma levar a investimento demais em modelagem [@canario2018]. A equipe da Netflix responde que testes comuns consultados várias vezes produzem alarmes demais, e que isso cansa quem publica [@lindon2022, p. 2]. Têm razão em condições diferentes. Um serviço que publica uma vez por semana vive bem com duas contagens lado a lado. Um que publica vinte vezes por dia paga cada alarme falso com a confiança do time.
:::

::: aberto Quanto custa uma pausa à toa
A literatura mede bem o defeito que passou. Sobre a pausa sem motivo, não encontramos nesta busca uma medida aceita que inclua a confiança perdida na regra. *Como investigar:* registrar cada pausa, a balança naquele instante e o que a pessoa fez, e ver se a chance de alguém passar por cima cresce com as pausas falsas das semanas anteriores. *Ameaça:* quem passa por cima raramente anota.
:::

::: aberto Análise sem culpados muda o próximo incidente?
Há defesa, relatos e uma revisão que pede métodos melhores [@brown2026]. Falta separar a prática do resto: times que analisam assim costumam ter também mais gente, mais tempo e melhor chefia. *Como investigar:* a entrada sorteada por time, como no roteiro acima. *Dado que faria esta aula mudar de conselho:* times com o nome na causa avisando **mais cedo** que os outros.
:::

## Um degrau acima
**Quem é principal** não discute a terça-feira. Procura nas outras esteiras da casa o mesmo `max`, isto é, todo lugar em que a falta de dado se disfarça de número bom. E pergunta quantas promessas com hora marcada dependem de uma onda que ninguém avisou.

**Quem dirige** lê a distribuição. A data dava crédito a Otávio; a pausa dava trabalho a Iara; o reinício dava risco a Nilo; e a regra errada não era meta de ninguém. Selma tem uma alavanca que nenhum dos três tem: **a primeira pergunta dela na quarta-feira**. "Quem foi?" ensina a organização inteira a esperar 17 minutos. "O que faria isso aparecer às 13h30?" ensina outra coisa. E ela decide se o plantão de cinco pessoas é capacidade ou esperança.

## Para a segunda-feira
1. Desligue o coletor em um ambiente de teste e olhe o painel. Ele diz "não sei" ou diz "zero"?
2. Escreva ao lado de cada taxa a contagem que a sustenta.
3. Ensaie a volta em horário calmo. Anote os minutos e o que você teve de perguntar a alguém.
4. Faça a lista das mudanças que entram sem passar pela onda. Mostre a quem decidiu isso.
5. Conte as noites interrompidas por pessoa nos últimos dois meses, com o acordo delas. Se uma tem mais da metade, comece por aí.
6. Combine a frase que quem comanda dirá ao ouvir uma má notícia. Ensaiar parece bobo até o dia em que não é.

## O que dizer na apresentação do projeto
"Minha esteira publica em três ondas e volta em oito minutos. Demonstrei que ela não publica sem uma leitura boa em cada onda, desde que a contagem de pedidos venha de fora do coletor. Ela pausa versões sãs em 22% das primeiras janelas, e aceitei esse preço porque a dúvida se resolve em meia hora. O que eu não provei é que as contas mais frágeis aparecem na primeira onda; por isso incluí contas de teste." Uma banca de principal costuma apertar exatamente no que você **não** provou. Chegue antes dela.
