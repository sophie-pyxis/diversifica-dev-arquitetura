# ideia
## Antes de cortar, pergunte que tipo de corte é este
"O orçamento caiu 20%" parece uma informação completa. Faltam quatro. Uma pessoa que já viveu um corte pergunta por elas antes de tocar em qualquer linha, e a banca percebe a experiência na pergunta.

| Pergunta | Por que muda a resposta |
|---|---|
| É **uma vez** ou **para sempre**? | Uma vez se resolve com adiamento. Para sempre exige parar algo que alguém mantém todo mês |
| É 20% **de quê**? | Do total do ano, do que falta gastar ou só do que é novo? |
| Vale **a partir de quando**? | O que já foi pago não volta, e o corte cai sobre o resto |
| É corte de **dinheiro**, de **gente** ou de **contratação**? | Congelar vagas não devolve dinheiro de contrato, e cortar contrato não libera pessoas |

Se ninguém na sala souber responder, você não para. Diga a suposição e siga: "vou tratar como um corte deste ano, sobre o total, valendo de segunda em diante; se for permanente, a minha resposta muda em um ponto, e eu digo qual".

::: definicao Corte defendido
Uma resposta a uma redução de verba que traz cinco coisas: o que **não encolhe** e por quê; o **peso real** do corte sobre o que pode sair; o que **sai inteiro**, com dono avisado; o que **não muda** no que fica; e a **condição de volta** de cada coisa que saiu.
:::

A definição é desta aula. Repare que "quanto eu economizei" não aparece na lista. A economia foi decidida por outra pessoa. O que se defende é o que resta de pé.

## A conta do peso real cabe em uma linha
No Banco Alameda, 20% do total viraram 50% do que podia sair. A regra geral é curta. Se uma parte $f$ do orçamento não pode ser cortada, um corte de $p$ sobre o total pesa, sobre o resto:

$$ \frac{p}{1-f} $$

Com $p = 0{,}2$ e $f = 0{,}6$, dá $0{,}2/0{,}4 = 0{,}5$.

O calendário piora a conta. Se uma parte $g$ do orçamento já foi gasta no que se podia cortar, o peso passa a $p/(1-f-g)$. Suponha que a notícia chegue em junho, com 120 dos 400 já pagos. O corte continua em 200. Só restam 280. São 71%, e não 50%.

```svg alt="Três barras para o mesmo corte de 200: 20% como anunciado, 50% sobre o que pode sair em janeiro, 71% sobre o que pode sair em junho" legenda="O dinheiro tirado é o mesmo nas três barras. O que encolhe é a parte sobre a qual ele cai. Em junho, 120 dos 400 já tinham sido gastos."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">o mesmo corte de 200</text><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">anunciado</text><rect x="16" y="64" width="88" height="22" rx="4" fill="#94a3b8"/><text x="114.0" y="81" font-size="18" text-anchor="start" fill="#94a3b8" font-weight="700">20%</text><text x="16" y="108" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">sobre o que pode sair, em janeiro</text><rect x="16" y="116" width="220" height="22" rx="4" fill="#facc15"/><text x="246.00000000000003" y="133" font-size="18" text-anchor="start" fill="#facc15" font-weight="700">50%</text><text x="16" y="160" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">o mesmo, em junho</text><rect x="16" y="168" width="312" height="22" rx="4" fill="#fb8b8b"/><text x="338.40000000000003" y="185" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">71%</text></svg>
```

Essa linha explica um desencontro que se repete em toda empresa. Quem anuncia vê 20. Quem executa vive 71. Os dois estão certos, e cada um acha que o outro exagera. Mostrar a divisão é um serviço que uma arquiteta presta aos dois.

## Cortar já foi um campo de estudo, nascido de uma crise
Nos anos 1970, governos que só sabiam crescer precisaram encolher. Pesquisadores perceberam que os manuais tratavam de como **distribuir aumentos**, e que tirar não é o contrário de pôr. Charles Levine escreveu em 1978 que uma organização não pode ser reduzida desfazendo, na ordem inversa, os passos pelos quais cresceu [@raudla2013, p. 8]. As peças passaram a se apoiar umas nas outras.

Isso é uma frase de arquitetura escrita por alguém da administração pública. A entrada comum do Alameda foi construída porque três entregas precisavam dela. Depois de pronta, ela é que passa a sustentar as três. Cortá-la "porque foi a última a entrar" derrubaria o que veio antes.

Aquela literatura deixou uma distinção que organiza a sala até hoje: **corte igual**, a mesma porcentagem para todos, e **corte escolhido**, em que uns perdem mais do que outros [@raudla2013, p. 5]. Marlene, na primeira passada, pediu o primeiro. Joaquim defendeu o segundo. Nenhum dos dois inventou a briga.

## O que fica com as aulas vizinhas
Provar quando o corte igual é o melhor, e o que ele custa, é de [aula:antifinops]. O corte que destrói valor escondido, na cópia, no teste e no registro, é de [aula:cortar]. A ordem dos descontos em uma conta de nuvem é de [aula:alavancas]. Desligar alguém com respeito é de [aula:desligar]. Quando a mudança na sala é de outro tipo, veja [aula:desafio]. Esta aula cuida de uma cena: a notícia chega no meio da sua defesa, e você precisa refazer o plano na frente de quem vai perder.

# imagine
## O coral acerta no ônibus e esquece quem ficou na terceira cidade
A viagem ensina duas coisas. Há custo que não encolhe com menos gente, e há entrega que só existe inteira: ninguém canta em quatro quintos de uma cidade.

Ela engana em três pontos.

**O coral decide sozinho.** Em um banco, quem perde a terceira cidade está sentado na sala, tem chefe e tem memória. A decisão vira relação.

**As cidades não dependem umas das outras.** Tirar a terceira não estraga a primeira. Em um programa, tirar uma peça pode derrubar outra que ninguém mencionou. Você verá isso com o parque.

**A viagem acaba.** O ano que vem do coral começa do zero. O plano cortado carrega as sobras: um contrato assinado, uma tela pela metade, uma equipe que aprendeu a não prometer.

E a comparação esconde uma oferta que alguém sempre faz: "cantamos nas três, sem o ensaio". Soa generoso. É o corte nos testes com outra roupa. A plateia das três cidades paga, e nenhuma delas foi consultada.

# preveja
## Prevemos que dividir por igual é o que se faz quando ninguém escolheu
Há quem ache que o corte igual nasce de preguiça ou de medo. Parte dele nasce de um hábito da cabeça.

David Bardolet, Craig Fox e Dan Lovallo examinaram como empresas com vários negócios dividem o dinheiro. As divisões recebiam quantias mais parecidas entre si do que os resultados justificavam. Em dois experimentos, gestoras e gestores experientes fizeram o mesmo com uma empresa inventada, sem chefe a agradar e sem interesse próprio em jogo. E há um detalhe que diverte e preocupa: a divisão mudava conforme **quantas linhas** a planilha tinha [@bardolet2011].

Ou seja: se o organograma mostra seis frentes, a mão tende a repartir por seis. Junte duas frentes em uma linha só, e o dinheiro delas encolhe. Quem desenha a tabela do corte já influenciou o corte. Lemos só o resumo desse estudo; os números finos ficam de fora.

A prevenção é barata. Monte **três montes**, como Joaquim fez, antes de mostrar qualquer lista. A pergunta "o que não encolhe, o que sustenta, o que pode sair?" quebra a simetria das linhas.

## Prevemos que a frente quase pronta é a mais valiosa
"Falta só 10%." É a frase mais forte de uma reunião de corte. Ela pode estar certa pela razão errada.

Donna Boehne e Paul Paese deram a participantes um projeto imobiliário inventado, com três informações variando: quanto já fora gasto, quanto faltava para acabar e por quanto se venderia. Quem respondia precisava explicar o raciocínio em voz alta. Mesmo assim, quando a obra estava perto do fim, as pessoas costumavam mandar terminar **até quando dava prejuízo**. O dinheiro já gasto, isolado, quase não teve efeito [@boehne2000].

O achado corrige uma ideia popular. O vilão da reunião nem sempre é "já gastamos muito". Pode ser "está quase lá". A diferença importa, porque a proximidade traz também uma informação útil: falta **pouco dinheiro** para ter o benefício inteiro. Então faça a conta que separa as duas coisas. Compare o que **falta gastar** com o que a frente **ainda vai trazer**. A obra a 90% com benefício nenhum continua com benefício nenhum quando chega a 100.

## Prevemos que as frentes são independentes
A planilha do corte tem uma linha para cada coisa. Essa forma sugere que se pode apagar qualquer uma.

Pär Carlshamre e colegas olharam cinco produtos de cinco empresas, com vinte pedidos prioritários cada um. Só uns poucos pedidos eram realmente **sozinhos**. E as ligações se concentravam: cerca de 20% dos pedidos respondiam por 75% delas [@carlshamre2001]. São cinco conjuntos de vinte, lidos por nós no resumo. A direção do resultado combina com a experiência: em qualquer lista há duas ou três linhas que seguram as outras, e a tabela não mostra quais.

## Prevemos que o que começa termina
Se todas as frentes continuam "com um pequeno ajuste", todas chegam, um pouco mais tarde. É a promessa do corte igual.

O Tribunal de Contas da União contou 38.412 contratos de obras com dinheiro federal. Destes, 14.403 estavam parados ou inacabados, 37,5% do total. Já tinham consumido perto de R\$ 11 bilhões [@tcu1079, p. 8, 16]. Em Gana, Martin Williams reuniu mais de 14 mil projetos pequenos e estimou que um terço dos que começam nunca acaba [@williams2017].

Obra pública não é programa de computador, e os motivos da parada são muitos: projeto ruim, empresa que desiste, contrapartida que falta. O número serve para uma coisa só. Ele desmente a frase "se começou, um dia termina". Uma frente com 80% da verba pode ser uma frente que nunca abre.

## Prevemos que a sala vai discutir os números
A primeira reação ao anúncio raramente é aritmética. Ivo perguntou: "então o meu projeto acabou?". A pergunta era sobre ele. Uma redução mexe com promessas feitas em público, com vagas, com a posição de cada área diante das outras.

Quem se prepara só para a conta fica sem fala na hora em que a pessoa se cala. Prepare as duas: a folha e a frase para quem perde. A segunda está mais adiante, com nome e exemplo.

# rodar
## O caso: catorze parques e mil a menos
A Fundação Serra Clara é inventada, com todos os seus números. Ela cuida de catorze parques naturais. Iolanda concorre a arquiteta principal e defende o programa digital do ano, de 5.000, em milhares. Na banca estão Sérgio, de finanças; Benedito, que chefia os guarda-parques; e Valquíria, que cuida de quem doa dinheiro à fundação.

No décimo primeiro minuto, Sérgio diz: "o conselho aprovou ontem um corte de 20%".

| Frente | Custo | O que é |
|---|---|---|
| Rádio e resgate | 1.300 | Contrato que não pode ser cortado neste ano |
| Alerta de fogo | 700 | Sustenta a segurança dos catorze parques |
| Cadastro único de trilhas | 600 | Todas as entregas leem dele |
| Reservas pela internet | 900 | O que o público mais pede |
| Sensores de trilha | 650 | Contam gente e avisam de deslizamento |
| Aplicativo com mapa sem sinal | 450 | Mostra trilha fechada; lê os sensores |
| Painel para quem doa | 250 | Lê as reservas |
| Trilhas acessíveis | 150 | Descrição em áudio e aviso de degrau, dentro do aplicativo |

Iolanda pergunta: "é um corte deste ano ou daqui para a frente?". Sérgio: "deste ano. O ano que vem será discutido em agosto". Ela separa os montes no quadro.

"Não encolhe: 1.300. Sustenta: 700 e 600. Sobram 2.400 em entregas, e o corte de 1.000 só pode cair aí. São **42%** do que o público vai ver. Tenho 1.400 para gastar."

Até aqui é a aula curta com outra roupa. Agora aparece o que o Alameda não tinha: as entregas **dependem umas das outras**, e a banca tem uma preferida.

```svg alt="O cadastro alimenta reservas e sensores. Reservas alimentam o painel de quem doa. Sensores alimentam o aplicativo, que carrega as trilhas acessíveis. O ramo da esquerda sai, 1.150; o da direita fica, 1.250" legenda="Leia de cima para baixo. Cada ramo vive ou morre junto. Cortar o aplicativo levaria as trilhas acessíveis, sem que ninguém votasse nelas. Números inventados, em milhares."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">a seta aponta para quem precisa</text><rect x="110" y="40" width="180" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="61" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cadastro único</text><text x="200.0" y="81" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="400">600</text><path d="M150 90L95 107" stroke="#a9bdd3" stroke-width="2.5"/><path d="M95 116l-6 -11h12z" fill="#a9bdd3"/><path d="M250 90L305 107" stroke="#a9bdd3" stroke-width="2.5"/><path d="M305 116l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="118" width="162" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="95.0" y="139" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reservas</text><text x="95.0" y="159" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">900</text><rect x="224" y="118" width="162" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305.0" y="139" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Sensores</text><text x="305.0" y="159" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">650</text><path d="M95 168L95 187" stroke="#a9bdd3" stroke-width="2.5"/><path d="M95 196l-6 -11h12z" fill="#a9bdd3"/><path d="M305 168L305 187" stroke="#a9bdd3" stroke-width="2.5"/><path d="M305 196l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="198" width="162" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="95.0" y="219" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Painel</text><text x="95.0" y="239" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">250</text><rect x="224" y="198" width="76" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="262.0" y="219" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">App</text><text x="262.0" y="239" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">450</text><rect x="312" y="198" width="74" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="349.0" y="219" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Acesso</text><text x="349.0" y="239" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">150</text><path d="M300 223h10" stroke="#a9bdd3" stroke-width="3"/><text x="95" y="274" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">sai: 1.150</text><text x="305" y="274" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">fica: 1.250</text></svg>
```

## A linha de maior nota é a primeira a sair
A equipe tinha dado notas às cinco entregas: reservas 10, sensores 9, aplicativo 6, trilhas acessíveis 5, painel 4. O reflexo é proteger as reservas. O programa testa todas as combinações que respeitam as dependências e mostra, para cada verba, a melhor.

```python rodar
from itertools import combinations

CUSTO = {"reservas": 900, "sensores": 650, "app": 450, "painel": 250, "acesso": 150}
NOTA = {"reservas": 10, "sensores": 9, "app": 6, "painel": 4, "acesso": 5}
PRECISA = {"app": "sensores", "acesso": "app", "painel": "reservas"}


def validas():
    for k in range(len(CUSTO) + 1):
        for grupo in combinations(CUSTO, k):
            if all(PRECISA.get(e, e) in grupo for e in grupo):
                yield (sum(CUSTO[e] for e in grupo), sum(NOTA[e] for e in grupo), grupo)


melhor = -1
for custo, nota, grupo in sorted(validas(), key=lambda g: (g[0], -g[1])):
    if nota > melhor:
        melhor = nota
        print(f"{custo:>5}  nota {nota:>2}  {', '.join(grupo)}")
```

Com 1.400, a melhor combinação custa 1.250 e tem nota 20: sensores, aplicativo e trilhas acessíveis. As reservas, campeãs sozinhas, ficam de fora. Se ficassem, levariam 900, e com os 500 restantes só caberia o painel. Nota 14.

Leia também os degraus. Entre 1.250 e 1.800 nada melhora. Se Sérgio oferecer "mais 100", a resposta honesta é "não mudam nada; prefiro guardá-los para testes". Se perguntar quanto falta para as reservas voltarem sem perder o resto do que ficou, a resposta também está na escada: 2.150, ou seja, 750 a mais.

```svg alt="Uma escada: com 650 a melhor nota é 9, com 900 é 10, com 1.250 é 20, com 1.800 é 23, com 2.150 é 30 e com 2.400 é 34. A linha tracejada em 1.400 cai em um degrau plano" legenda="A altura é a melhor nota que se alcança com aquele dinheiro. O trecho verde é plano: entre 1.250 e 1.800, mais verba não muda nada. Números inventados, em milhares."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">melhor nota para cada verba</text><path d="M40 216H388" stroke="#2a3139" stroke-width="2"/><path d="M40.0 216H131V171H166V166H194V141H215V116H292V101H320V91H341V66H376V46H388" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M236 44V216" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="230.00000000000003" y="58" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">1.400</text><rect x="215" y="111" width="77" height="10" fill="#34d399" opacity=".6"/><text x="243.00000000000003" y="142" font-size="15" text-anchor="start" fill="#34d399" font-weight="400">degrau plano</text><text x="131.0" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">650</text><text x="215.00000000000003" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1.250</text><text x="292.0" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1.800</text><text x="366" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">2.400</text><text x="200" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">verba para entregas</text></svg>
```

Duas ressalvas, ditas por Iolanda antes que a banca as dissesse. As notas são a opinião de uma equipe, e **somar notas** supõe que um 6 e um 5 valem mais do que um 10. Talvez não valham. E o programa não sabe que as reservas trazem dinheiro.

## Sérgio traz o dado que faltava
"As reservas cobram taxa", diz Sérgio. "Eu tinha contado com 90 neste ano e 260 por ano depois."

Iolanda não defende a sua resposta. Refaz a conta. "Com os 90, as reservas custam 810 neste ano. Reservas e sensores dariam 1.460. Passa 60 da verba. E a nota ficaria em 19, praticamente igual. Então o que decide deixa de ser este ano. A pergunta é se o conselho quer 260 por ano a partir do ano que vem, ou trilhas mais seguras já."

Ela olha para Benedito. "Quantos resgates no ano passado foram em trilha que devia estar fechada?"

"Onze", diz ele. "Dois com maca de noite."

"Eu fico com os sensores. Reservas voltam em agosto, com um número que hoje não temos: um piloto em dois parques, dentro da folga de 150, dirá se os 260 são reais."

Repare no que aconteceu. O corte produziu três respostas diferentes em dez minutos: a reflexa (proteger a campeã), a calculada (a de nota 20) e a informada (a mesma escolha, com outro motivo e uma condição de volta). A banca viu as três. A terceira só existiu porque ela perguntou a quem sabia.

## E se o corte fosse para sempre?
Sérgio disse "deste ano". Volte à cena e troque a resposta dele por "daqui para a frente". A lista de Iolanda muda, e por um motivo que não está na tabela.

Cada entrega, depois de pronta, custa para **continuar viva**: suporte, conserto, licença, alguém que atende. Suponha 180 por ano para as reservas, 130 para os sensores e 60 para o aplicativo com as trilhas acessíveis. Em um corte de um ano, esses valores são o problema do ano seguinte. Em um corte permanente, eles disputam o mesmo dinheiro menor, todos os anos.

| Escolha | Custa neste ano | Custa por ano depois | Traz por ano |
|---|---|---|---|
| Sensores, aplicativo e acesso | 1.250 | 190 | Menos resgates, sem taxa |
| Reservas e painel | 1.150 | 180 e um pouco mais | 260 em taxas |

Agora as reservas ganham força: elas se pagam e ainda sobram cerca de 80 por ano. Os sensores pedem 190 de um orçamento que encolheu. Iolanda pode manter a mesma escolha, porque segurança não precisa dar lucro. Mas ela tem de dizer de onde sai o 190. "Eu desligaria os cartazes impressos, que custam 110, e pediria 80 ao fundo de emergência" é uma resposta. "Depois a gente vê" não é.

Por isso a pergunta "uma vez ou para sempre?" vem primeiro. Ela decide se você compara **preços de construir** ou **preços de manter**. Uma candidata que só fala do primeiro mostra que nunca ficou até o segundo ano.

## O item de 150 que ia sumir sem voto
Volte à tabela. As trilhas acessíveis custam 150, a menor linha. Elas rodam **dentro** do aplicativo. Se alguém tivesse cortado o aplicativo, elas cairiam junto, e ninguém na sala teria dito o nome delas.

É assim que os cortes escolhem as pessoas: por arrasto. A frente pequena, de um grupo que não está na mesa, some como efeito colateral de uma decisão sobre outra coisa. Iolanda fez uma pergunta que serve para qualquer lista: "**o que mais desaparece quando esta linha desaparece, e quem usa isso?**".

Benedito acrescentou o que ela não sabia: os avisos de degrau eram usados também por quem guia escolas e por ele mesmo, à noite. A dependência tinha mais gente do que a planilha.

# linhas
## Metade do dinheiro dá metade do valor?
Aqui está a pergunta que decide entre encolher uma frente e tirá-la inteira. Faça-a para cada linha: **com metade da verba, isto entrega mais ou menos do que metade do benefício?**

Um serviço de limpeza de trilha com metade do dinheiro limpa metade das trilhas, talvez mais, porque começa pelas piores. Um sistema de reservas com metade do dinheiro não reserva metade das vagas. Ele não abre. As duas respostas pedem cortes opostos, e isso se prova.

::: teorema Dividir ou concentrar
Há $n$ frentes iguais. Cada uma custa 1 e, com uma fração $x$ do dinheiro, entrega o valor $v(x)$, que nunca diminui, com $v(0)=0$ e $v(1)=1$. A verba paga $s$ frentes, com $s$ inteiro e $s<n$. (1) Se $v(x)\le x$ para todo $x$ entre 0 e 1, pagar $s$ frentes inteiras e nenhuma das outras é o melhor que se pode fazer. (2) Se $v$ é côncava, dividir por igual é o melhor que se pode fazer.
:::

::: demonstracao
(1) Para qualquer divisão $x_1,\dots,x_n$ que caiba na verba, o valor total é $\sum v(x_i)\le\sum x_i\le s$. Pagar $s$ frentes inteiras dá exatamente $s$. Logo, nada supera essa escolha.

(2) Se $v$ é côncava, a média dos valores não passa do valor da média: $\frac{1}{n}\sum v(x_i)\le v\!\left(\frac{1}{n}\sum x_i\right)$. Como $\sum x_i\le s$ e $v$ não diminui, o total é no máximo $n\,v(s/n)$. A divisão igual, $x_i=s/n$, atinge esse valor. $\blacksquare$
:::

A condição (1) cobre o caso do programa que só vale pronto: $v(x)=0$ até o fim, e 1 no fim. A condição (2) cobre o serviço em que os primeiros reais rendem mais.

Na sala, o teorema vira uma troca de frases. Marlene disse "é justo". Joaquim pode perguntar: "a metade desta frente funciona?". Se sim, ela pode encolher, e Marlene tem razão naquela linha. Se não, encolher é pagar por nada. A discussão sai do gosto e vai para cada linha da folha.

Quase todo programa real é uma mistura. As reservas valem só prontas. O número de parques atendidos pode encolher de catorze para seis, e aí **cada parque** é uma frente inteira. Mudar a unidade muda a resposta. É por isso que "fazer menor" às vezes é legítimo: troca-se uma entrega grande e indivisível por outra, com nome próprio e fim claro.

## A lista de cortes se escreve antes do corte
A regra de Joaquim, "as entregas saem de baixo para cima", tinha sido combinada **antes**. Vale perguntar se alguém leva isso a sério fora da sala de aula. A agência espacial americana leva.

O manual de gestão de projetos da NASA manda cada missão manter um **plano de redução de escopo**. Ele descreve cada corte possível, o efeito sobre o critério de sucesso, a economia em dinheiro e em prazo e uma quarta coluna que quase ninguém lembra: a **data-limite** para exercer o corte e ainda colher a economia [@nasapm2024, p. 74]. O manual trata o plano como redução de risco, feita no começo, e não como confissão de fracasso.

Para as missões menores, há um par de palavras que resolve a pergunta "o que não muda". A missão **base** traz tudo o que se quer. A missão **limiar** é o mínimo de ciência que ainda justifica o dinheiro [@nasacsr2017, p. 18]. Um dos itens avaliados na proposta é como ela desce de uma à outra se faltar verba [@nasacsr2017, p. 7]. Quem propõe já chega dizendo onde pode encolher.

O plano da Fundação Serra Clara, escrito desse jeito:

| Corte possível | Economia se decidido em março | Em junho | Em setembro | Efeito no limiar |
|---|---|---|---|---|
| Painel para quem doa | 250 | 250 | 160 | Nenhum |
| Reservas | 900 | 640 | 200 | O público espera; perde-se a taxa |
| Aplicativo e acesso | 600 | 420 | 150 | Aviso de trilha fechada volta ao cartaz |
| Sensores | 650 | 300 | 60 | **Quebra o limiar**: o aviso de deslizamento some |

Os valores são inventados. Leia a linha das reservas: o mesmo corte rende 900 em março e 200 em setembro. **Cortar tarde é cortar pouco.** E a última coluna é a defesa inteira em quatro frases.

O limiar também protege você de si mesma. Se um segundo corte vier e nada couber acima do limiar, a resposta deixa de ser "o que eu tiro?" e passa a ser "este programa ainda deve existir neste ano?". Dizer isso em uma banca exige calma. É a frase de quem não vai aceitar qualquer coisa para continuar.

## As melhores listas não se encaixam uma na outra
Volte à escada do programa e imagine que o corte tivesse sido de 10%. Sobrariam 1.900 para entregas. A melhor combinação é outra: reservas, sensores e painel, com nota 23. O aplicativo e as trilhas acessíveis ficariam de fora.

Agora venha um segundo corte, e a verba desça para 1.400. A melhor lista passa a ser sensores, aplicativo e trilhas acessíveis. Para chegar nela, seria preciso **desfazer** as reservas já começadas e **ressuscitar** o que se tinha acabado de cancelar. No papel, cada resposta é a melhor. Em sequência, elas destroem o que a anterior construiu.

A saída é trocar um pouco de nota por **encaixe**. Combine uma ordem única, em que cada corte maior só acrescenta saídas à lista do corte menor. Nos parques: saem primeiro reservas e painel, depois o par aplicativo e acesso, por último os sensores. Compare:

| Verba para entregas | Melhor possível | Com a ordem única |
|---|---|---|
| 2.400 | 34 | 34 |
| 1.900 | 23 | 20 |
| 1.400 | 20 | 20 |
| 900 | 10 | 9 |

A ordem única perde três pontos em um caso e um ponto em outro. Em troca, nenhum corte obriga a desfazer. Quando alguém da banca disser "com 1.900 dava para fazer melhor", você já tem a resposta: "dava, se eu tivesse certeza de que não vem outro".

## Cortar 200 não rende 200
A planilha do Alameda tira 220 e chega aos 200 pedidos, com 20 de sobra. Isso supõe que cada real cortado vira um real economizado. O tribunal de contas britânico mediu programas de economia de governos anteriores e encontrou outra coisa: em média, **20% da economia bruta prometida não aparece** [@nao2012, p. 7].

Para onde ela vai? Encerrar custa. A empresa contratada cobra os dias já trabalhados. A equipe leva semanas para mudar de lugar. Um sistema desligado precisa de alguém para guardar os dados. No Reino Unido de 2010 e 2011, só as indenizações de quem saiu do serviço público custaram 406 milhões de libras no primeiro ano [@nao2012, p. 6].

Aplique a média ao Alameda, sabendo que ela vem de outro lugar e de outro tipo de gasto. Cortar 220 renderia 176. **Faltariam 24.** A folga de 20 para testes evapora, e ainda se abre um buraco. Para ter 200 no bolso com essa perda, seria preciso cortar $200/0{,}8=250$.

Na banca, isso cabe em uma frase que quase ninguém diz: "os 220 são no papel; nesta semana eu confirmo o custo de encerrar cada uma, e só libero os 20 de folga depois disso". Nos parques, Iolanda tem a mesma pressa a segurar. Os 150 do piloto esperam a conta do encerramento das reservas.

E desconfie da economia que só volta depois. Os departamentos britânicos cortaram 35% do investimento em informática em um ano, e o próprio relatório duvida que o nível se mantivesse, porque dependiam dela para trabalhar melhor [@nao2012, p. 6]. Parte do corte de hoje é a conta do ano que vem, com outro nome.

## O texto da lei brasileira conhece os três montes
Em um órgão público, parte da folha de Joaquim já vem escrita. A Lei de Responsabilidade Fiscal diz que, se a receita ameaça não chegar, os Poderes limitam os gastos em até trinta dias, pelos critérios da lei de diretrizes. E lista o que **não** pode ser limitado: as obrigações constitucionais e legais, entre elas a dívida, e outras ressalvas [@lrf2000, art. 9º]. É o primeiro monte.

O mesmo artigo cuida da volta: se a receita se recupera, as dotações cortadas são recompostas **na proporção das reduções** [@lrf2000, art. 9º, § 1º]. É uma condição de volta automática. Ivo gostaria de ter uma.

Outro artigo parece escrito para a cena do Alameda. A lei orçamentária só inclui **projeto novo** depois de atendidos os que estão em andamento e as despesas de conservação [@lrf2000, art. 45]. Terminar e manter, antes de começar. Uma representação julgada pelo Tribunal de Contas apontou indícios de repasse a projetos novos com os antigos sem atendimento, em desacordo com esse artigo [@tcu1079, p. 31]. A regra existe porque começar rende anúncio, e terminar rende menos.

Empresa privada não segue essa lei. Ela pode copiar a ideia de graça: **nada novo entra enquanto algo começado estiver sem verba para acabar**. Isto é leitura da aula, e não conselho jurídico.

## Testes, medição e volta: por que são os primeiros a tentar sair
Marlene perguntou se dava para economizar nos testes. A pergunta é natural, porque testes têm três defeitos em uma reunião de corte. Não aparecem em foto. Não têm um grupo de clientes que os defenda. E o prejuízo de tirá-los chega **depois** de quem os tirou já ter prestado contas.

Joaquim respondeu com o destino da folga. Há uma forma ainda mais curta: diga quem vai achar o defeito. "Com testes, quem acha é a nossa equipe, em abril. Sem testes, quem acha é a cliente, em julho." A escolha passa a ter duas pessoas.

O mesmo vale para a linha de base. Ela parece um luxo de quem gosta de relatório. Sem ela, em dezembro ninguém poderá mostrar que a entrega que sobrou funcionou. E o próximo corte vai encontrar você sem prova. A medição é o que defende o programa na **próxima** reunião.

O estudo do corte por dentro, com a conta do que cada proteção evita, está em [aula:cortar].

## "É justo" quer dizer três coisas
Marlene pediu 20% de cada um "porque é justo". Joaquim não respondeu "não é". Ele perguntou de quê. Foi esperto, porque a palavra esconde pelo menos três ideias que brigam entre si.

- **Partes iguais.** Todos perdem 20%. É a justiça de quem divide uma conta de restaurante. Ela protege quem não tem voz para argumentar, e isso é uma qualidade de verdade.
- **Conforme o que cada um suporta.** Perde menos quem quebra com menos. O alerta de fogo com 80% da verba deixa um parque sem ninguém. O painel com 80% só atrasa.
- **Conforme quem depende.** Perde menos a frente que atende quem não tem outra saída. As trilhas acessíveis são pequenas, e para algumas pessoas não existe a trilha ao lado.

As três são defensáveis. O que não se defende é trocar de ideia de justiça no meio da folha, usando partes iguais para a frente do outro e necessidade para a sua. A banca percebe isso antes de você.

Diga qual das três está usando. "Estou cortando pelo que cada frente suporta, e uso quem depende dela para desempatar." Alguém pode discordar do critério. Será uma discussão muito melhor do que a de quem gosta de quem. Quando duas áreas brigam por causa disso, a conversa inteira está em [aula:conflitoareas].

## Quem está na sala, e o que cada pessoa ouviu
Voltemos aos parques. O corte é um número. As perdas têm nome.

| Quem | O que perde ou teme | O que uma boa resposta lhe dá |
|---|---|---|
| **Sérgio**, finanças | Prometeu ao conselho que os 1.000 sairiam | Uma lista que soma, com data. E nenhum "vamos ver" |
| **Valquíria**, doações | O painel era a sua promessa a três doadores | Saber hoje, por você, e uma alternativa: um relatório por mês, feito à mão |
| **Benedito**, guarda-parques | Teme que "digital" ganhe dele pela segunda vez | Que a pergunta dos resgates pesou na escolha |
| **Joana**, das reservas, que não está ali | Já anunciou a novidade a seis prefeituras | Uma ligação antes da ata |
| **A cidade pequena ao lado do parque** | Vive de visitante; contava com as reservas | Uma data para a decisão, e não uma promessa |
| **Quem não enxerga o degrau** | Quase perdeu 150 por arrasto | Alguém que disse o nome da linha |

Valquíria é o ponto delicado. O painel tem a menor nota e foi o primeiro a sair, e ela está na banca. Três caminhos, com preço.

- **Tirar e não comentar.** A conta fecha. Ela vai perceber sozinha, e vai concluir que você não viu ou que não teve coragem. As duas leituras custam.
- **Manter o painel para agradar.** Ele exige as reservas. São 1.150 por uma escolha de nota 14. Benedito perde os sensores, e a banca aprende como se muda a sua opinião.
- **Dizer em voz alta e oferecer o que cabe.** "O painel sai, e eu sei que ele sustentava uma promessa sua. Com dois dias de trabalho, consigo um relatório mensal para os três doadores. O que eu não consigo é pagar 250 e as reservas para isso." O preço: ela pode ficar contrariada na sua frente.

A terceira é a melhor na maioria das salas, e não por gentileza. Ela trata a perda como **fato**, e a pessoa como adulta. Também mostra à banca o que você faria com qualquer outra Valquíria.

Uma leitura generosa ajuda a dizer isso bem. Ela não quer um enfeite. Doadores perguntam para onde foi o dinheiro, e ela é quem responde. O painel era a maneira dela de não ficar sem resposta.

## A conversa com quem perde, antes da ata
Ivo ouviu do próprio Joaquim, na sala. É o mínimo. Quando houver tempo entre a decisão e o anúncio, use-o para uma conversa de dez minutos. Quatro partes:

1. **O fato, na primeira frase.** "As reservas não entram neste ano." Se você começar pelo contexto, a pessoa vai passar cinco minutos tentando adivinhar.
2. **O critério, em uma frase.** "Com 1.400, sensores e aplicativo juntos evitam resgates, e as reservas sozinhas não deixavam espaço para eles." Se o critério só soa bem quando ela não está, reveja o critério.
3. **O que você ainda não sabe.** "Não sei se agosto traz verba. Não vou dizer que traz."
4. **O que volta e quando.** "O piloto em dois parques é seu, se você quiser. Se ele mostrar os 260, eu levo o número ao conselho com o seu nome."

Duas frases para evitar. "Foi uma decisão difícil" fala de você. "É só um adiamento" pode ser mentira, e ela vai cobrar.

Joana pode responder: "vocês sempre cortam a minha área". Talvez seja verdade. Confira antes de negar. Se três cortes seguidos caíram no mesmo lugar, a informação interessa a Sérgio, e a melhor coisa que você pode fazer por ela é levar o histórico, e não consolá-la.

## O dinheiro que volta também é um teste
Perto do fim, Sérgio solta: "e se eu conseguir 100 de volta para você?". Parece um presente. É uma das melhores perguntas que uma banca pode fazer sobre um corte, porque revela se a pessoa tem uma ordem ou um desejo.

A resposta apressada agradece e reabre o painel. São 250; 100 não pagam. A resposta de quem olhou a escada: "Com 100 a mais, nenhuma entrega volta. Eu usaria o dinheiro no que a economia prometida costuma falhar em cobrir, que é encerrar bem o que parou. Se não for preciso, ele volta para você em outubro".

Devolver dinheiro é raro em uma reunião de orçamento. Faça só se for verdade, e escreva a data. Quem devolve uma vez é ouvido na próxima vez que pedir. Quem gasta o que não precisava ensina Sérgio a não oferecer.

E se ele oferecer 750? Aí a escada diz que tudo menos o painel cabe. A pergunta certa volta a ser dele: "vem de onde?". Se os 750 saírem de outra área que também foi cortada, há outra Iolanda, em outra sala, perdendo uma entrega por causa da sua boa apresentação. Uma principal pergunta. Uma diretora liga para ela.

## Sessenta segundos, três vezes
**A primeira versão**, que quase todo mundo dá: "Eu repriorizaria o backlog junto com as áreas, buscaria eficiência operacional, renegociaria com fornecedores e manteria o foco no que gera valor." *Nenhuma palavra está errada. Nenhuma decide.*

**A segunda**, de quem fez a conta: "O corte de 1.000 cai sobre 2.400, porque 2.600 são contrato e base. São 42% das entregas. Fico com sensores, aplicativo e trilhas acessíveis, que custam 1.250. Reservas e painel saem." *Decide. Falta gente e falta volta.*

**A terceira**, para a banca: "O corte pesa 42% sobre o que o público vê. Mantenho sensores, aplicativo e trilhas acessíveis, que só valem juntos e inteiros. Reservas e painel saem, e eu ligo hoje para as duas pessoas que os prometeram. Não mexo em teste, medição nem no resgate. A folga de 150 paga um piloto das reservas em dois parques. Se ele confirmar 260 por ano, eu peço a volta em agosto. Se vier um segundo corte, o que está abaixo dos sensores não para de pé, e eu recomendaria pausar o programa em vez de fingir que ele continua."

A última frase é a que as pessoas têm medo de dizer. Ela mostra que você tem um piso.

## O que dizer quando não se sabe
- **Não sei se o contrato pode ser reduzido.** "Trato como fixo até alguém abrir a cláusula. Se puder cair 150, o crédito volta. Quem tem o contrato?"
- **Não sei o valor de cada frente.** "As notas que tenho são da equipe. Se a diretoria tiver receita por frente, eu refaço em cinco minutos, e talvez mude de escolha."
- **Não sei se haverá outro corte.** "Então deixo escrita a ordem do próximo. Prefiro discutir isso hoje, sem pressa, do que em junho."
- **Não sei quanto já foi gasto.** "O corte pesa 50% se nada foi gasto, e 71% se foram 120. Preciso desse número antes de prometer a primeira data."

Todas têm a mesma forma: o que falta, quem tem, o que muda.

## A mesma notícia para uma vaga de diretoria
**A principal** recebe o corte e mostra o melhor uso do que restou. **A diretora** participa da pergunta anterior: este corte, deste tamanho, neste lugar?

Se a vaga fosse de diretoria, Iolanda começaria em outro ponto. "Eu volto ao conselho com três níveis, e não com um. Com menos 10%, esperam as reservas e o painel, e sobram 650 para mais parques com sensor. Com menos 20%, esperam os mesmos dois, e a sobra cai para 150. Com menos 30%, cabe uma entrega só, o programa fica abaixo do mínimo que o justifica, e eu recomendaria parar. Se o conselho escolher 20%, a decisão é dele e eu a executo sem reclamar pelos corredores. Mas ele vai escolher sabendo o que compra."

Repare que isto não é resistência. Mostrar níveis dá ao conselho o que ele raramente tem: o preço de cada degrau. Nos Estados Unidos, depois do corte automático de 2013, o vice-secretário de Defesa mandou preparar opções 10% abaixo do pedido já para o ano seguinte, para poder escolher melhor se acontecesse de novo [@gao2014].

| | Principal | Diretora |
|---|---|---|
| Aceita como dado | O tamanho do corte | Quase nada, até perguntar |
| Mostra | O melhor uso de 1.400 | O que se compra com 10, 20 e 30 |
| Conversa com | Quem perde a entrega | Quem perde a entrega, quem perde a equipe e quem decidiu |
| Responde por | A ordem das saídas | As pessoas sem função em julho |
| Risco típico | Ser técnica demais para a dor | Prometer que "ninguém será afetado" |

A quarta linha merece uma pausa. Quando a frente de reservas sai, há uma equipe que trabalhava nela. Uma principal pergunta: "para onde vai essa gente?". Uma diretora **já responde**: quem muda de projeto, quem fica sem lugar, quando saberão, por quem. Se a resposta envolver demissão, isso tem lei, sindicato em alguns casos e cuidado próprio, e não se improvisa em uma banca. Diga: "antes de falar de pessoas, eu preciso do RH e do jurídico na mesma mesa". O tema está em [aula:desligar].

# quebre
## O corte igual de um governo inteiro
Em 1º de março de 2013, os Estados Unidos cancelaram 85,3 bilhões de dólares do orçamento federal quase sem escolha: em cada órgão, a porcentagem valia por igual para os seus programas, projetos e atividades. Era um mecanismo automático para conter o déficit, e não uma decisão de gestão. O tribunal de contas do país foi ver o que aconteceu em 23 órgãos [@gao2014].

- **A regra caiu sobre linhas, e não sobre prioridades.** Órgãos cujo orçamento era dividido em linhas estreitas tinham pouca margem para proteger o essencial. Os que tinham linhas largas remanejaram.
- **Os cortes quietos vieram primeiro.** Dezenove órgãos seguraram contratações. Dezenove reduziram treinamento. Dezesseis encolheram ou adiaram contratos e repasses de atividades centrais. Sete puseram mais de 770 mil pessoas em licença sem salário, de um a sete dias.
- **Cortou-se quem trazia dinheiro.** O Tesouro estimava recolher cerca de quatro dólares para cada dólar gasto com a receita federal na fiscalização. A porcentagem igual atingiu também essa conta. O relatório adverte que o retorno do último dólar pode ser menor do que a média, e que é difícil isolar o efeito.
- **Parte da economia era adiamento.** A Defesa empurrou manutenção para os anos seguintes, com o receio de pagar mais caro depois.
- **Faltou memória.** Os princípios da vez anterior, nos anos 1990, não tinham sido bem registrados. Quem executou em 2013 não pôde aprender com eles.

O que o caso não prova: que um corte escolhido teria sido melhor. O relatório ouviu os próprios órgãos, que têm interesse em mostrar dano, e não há um governo gêmeo para comparar. E houve remédio: o Congresso devolveu margem a alguns, e muitos usaram sobras de anos anteriores, que não se repetem.

Para a banca, guarde dois pontos. O corte igual depende de como as **linhas** foram desenhadas. E a lista do que se aprendeu precisa ficar escrita, porque haverá outra vez.

## Quando ninguém escolhe, escolhe quem está no balcão
Se a chefia corta a verba e não diz o que parar, o trabalho não diminui sozinho. Alguém vai decidir. Riin Savi estudou essa descida na Estônia depois de 2008, em uma tese de doutorado na Universidade de Tecnologia de Tallinn.

Os cortes foram iguais, e a crise não. Na inspeção do trabalho, as disputas subiram 40%; no seguro social, quase nada mudou. As duas perderam a mesma fatia de custeio [@savi2015, p. 17]. Em geral, não veio instrução sobre que serviço reduzir. No fundo de desemprego, as chefias de equipe combinaram entre si um atendimento expresso: de trinta minutos por pessoa para **dez** [@savi2015, p. 21-22]. Outras equipes passaram a dar menos informação ou a atender primeiro quem parecia mais promissor [@savi2015, p. 24-25].

Ninguém no topo escreveu "atenderemos em dez minutos". Mesmo assim, foi essa a política. A autora chama de delegação ao balcão o que aconteceu com a parte difícil da escolha.

A tradução para sistemas é direta. Um corte sem lista de paradas vira: menos revisão de código, chamado fechado sem resposta, alerta silenciado, documentação que não se atualiza. Cada um decide sozinho, com boa intenção, e a soma não aparece em lugar nenhum. Por isso a resposta madura traz uma lista de **parar**, com as mesmas letras da lista de **manter**.

O limite: é um país pequeno, em uma crise violenta, contado por entrevistas e documentos. Não mede quanto a qualidade caiu.

No Brasil, Leonardo Vieira perguntou a quem administra o orçamento da Polícia Federal onde os cortes caíam. As operações eram protegidas, por escolha das chefias. Pagavam os contratos, as obras e a emissão de passaportes [@vieira2025, p. 45-47]. Aqui houve escolha, e ela parece defensável. Ainda assim, alguém ficou na fila do passaporte sem saber que era o corte. São respostas de quem decide, e não de quem espera. A lição para a sala é a mesma: **diga quem vai esperar mais, e avise a pessoa**.

## Os que gritam e os que se calam
David Scharfstein e Jeremy Stein construíram um modelo de empresa em que chefes de divisão gastam energia para aumentar o próprio poder de barganha. A presidência, para acalmá-los, dá mais verba às divisões **fracas**, e o resultado se parece com uma repartição igual, paga pelas fortes [@scharfstein2000]. É um modelo matemático, e lemos o resumo. Ele não prova que a sua empresa funciona assim. Dá nome a uma suspeita: a verba pode seguir o barulho.

Contra isso, a melhor arma é a que Joaquim usou, e ela funciona antes da reunião: **combinar a ordem quando ninguém sabe quem vai perder**. Depois do anúncio, todo critério novo parece feito para salvar alguém. Inclusive o seu.

E se a ordem não foi combinada? Diga isso. "Não temos uma ordem acertada antes. Vou propor um critério e aplicá-lo sem exceção, inclusive à frente que eu defendi há dez minutos." Depois aplique. Se a sua preferida cair, a sala vai acreditar no resto.

## Sete respostas que perdem a banca
| A resposta | O problema |
|---|---|
| "Faço o mesmo com menos" | Então os 200 sobravam antes? Alguém vai perguntar |
| "Corto a consultoria" | Quanto é? Se forem 30 de 1.000, faltam 970 |
| "Uso inteligência artificial para compensar" | Pode ajudar um dia. Hoje custa, e não cabe na conta deste ano |
| "Mantenho tudo e estendo o prazo" | Mais tempo com a mesma equipe custa mais, e não menos |
| "Corto o que tem menor retorno" | Diga qual, com o número e o nome de quem perde |
| "Preciso de duas semanas para analisar" | Peça, e diga já o que faria hoje se não tivesse as duas semanas. Análise sem posição parece fuga, e a sala vai preencher o silêncio com o corte igual |
| "Não aceito cortar" | Pode ser certo no conselho. Aqui a decisão já foi tomada |

Sobre a primeira: às vezes ela é verdade. Se havia gordura, reconheça-a com data e conta: "achei 60 em licenças sem uso no mês passado, e eles entram antes de qualquer entrega". É diferente de prometer que existe. Onde procurar está em [aula:alavancas].

## Quando tirar inteiro é a escolha errada
A aula defendeu tirar entregas inteiras. Há quatro situações em que isso falha.

**O valor vem aos pedaços.** Em suporte, limpeza de dados e visitas a clientes, a metade vale quase metade ou mais. O teorema manda dividir.

**O corte é raso.** Uma redução de 3% pode sair de compras adiadas e vagas que demoram a preencher. Montar três montes para isso gasta mais reunião do que dinheiro. Quando o corte raso e igual é razoável está em [aula:antifinops].

**A frente que sai leva o conhecimento.** Se a única pessoa que entende o crédito trabalha na frente adiada, "adiar" pode significar perder. Manter uma pessoa por meio período custa pouco e guarda a volta.

**A entrega que fica é a preferida de quem corta.** Terminar uma só coisa concentra o risco. Se ela falhar, o ano inteiro falhou. Uma principal diz isso, e guarda parte da folga para a pior hipótese.

## O segundo corte, e o hábito que ele ensina
Suponha que venha mais um corte de 10% no Alameda. São 100 a mais, 300 no total, contra 400. Sobram 100 para entregas, e a conta digital custa 180. Não cabe. A própria aula curta avisa: a pergunta passa a ser se vale abrir a entrada comum agora.

Há um dano que não está na conta. Quem entregou uma lista honesta no primeiro corte e foi cortado de novo aprende a **esconder folga**. No terceiro ano, toda estimativa vem com 20% de gordura, e o conselho, que desconfia, corta 20% por garantia. Os dois lados ficaram racionais, e ninguém mais sabe quanto custa nada.

A saída é um combinado, e uma candidata a principal pode propô-lo: "quem mostrar a folga guarda metade dela para testes; quem esconder perde a prioridade da volta". É uma proposta da aula. Não conhecemos um estudo que a teste.

## Quem perde quando o corte é bem defendido
Uma boa defesa do corte tem um efeito colateral: ela torna o corte aceitável. O conselho sai satisfeito. "Viu? Dava." No ano seguinte, a base é 4.000.

Por isso a resposta precisa deixar visível **o que se perdeu**, com a mesma clareza do que se manteve. Não é queixa. É contabilidade. "Com este corte, a fundação deixa de receber 260 por ano em taxas e seis prefeituras esperam mais um verão." Quem corta merece saber o que comprou. Quem perdeu merece que alguém diga.

# agora
## A folha de corte, para preencher em dez minutos
| Campo | A pergunta | No Alameda |
|---|---|---|
| Tipo | Uma vez ou para sempre? De quê? Desde quando? | Deste ano, do total, desde segunda |
| Não encolhe | Que papel me obriga? | Contrato: 300 |
| Sustenta | O que cai se isto cair? | Linha de base e entrada: 300 |
| Pode sair | O que sobra | 400 |
| Peso real | Corte ÷ o que pode sair | 200 ÷ 400 = 50% |
| Metade serve? | Com metade da verba, há mais da metade do valor? | Não, nas três |
| Arrasto | O que mais some, e quem usa? | Com o crédito, a utilidade do painel |
| Sai | Inteiro, com dono avisado | Painel e crédito |
| Fica igual | Teste, medida e critério de volta | Os três |
| Volta | Condição, data e quem pede | 150 do contrato antigo |
| Piso | Abaixo de que ponto eu recomendo parar? | Sem nenhuma entrega inteira |

A última linha quase nunca é preenchida. Preencha-a primeiro. Quem não sabe onde está o piso descobre no meio de uma frase, na frente de todos.

## Treine o segundo minuto, e não o primeiro
O primeiro minuto da resposta se decora. O que separa as candidatas é o que vem depois. Peça a alguém que leia estas réplicas em ordem sorteada, e responda a cada uma em trinta segundos.

1. "Corte 20% de cada um e pronto. Não temos tempo." *Mostre uma linha que não funciona com 80%.*
2. "E se eu te der 100 de volta?" *Diga o que muda. Pode ser nada.*
3. "O diretor de crédito vai ligar para mim hoje à noite." *Conte o que já combinou com ele, ou o que vai combinar antes da noite.*
4. "Você está cortando logo a parte que o presidente anunciou." *Pergunte o que ele anunciou: a data ou a coisa.*
5. "Tire os testes, depois a gente vê." *Diga quem vai achar o defeito.*
6. "Dá para fazer tudo com uma equipe mais barata?" *Custo de troca, prazo de aprendizado, e quem sai.*
7. "Você cortaria a si mesma?" *É uma provocação honesta. Se a sua função for coordenar cinco entregas e restar uma, diga o que ela passa a ser.*

A sétima costuma deixar um silêncio. Uma resposta possível: "Se sobrar uma entrega só, uma arquiteta em tempo integral é demais para ela. Eu dividiria o meu tempo com outro programa e diria isso na mesma reunião".

## Exercícios
::: exercicio Básico: o peso real
Uma editora tem 600 para o ano, em milhares. Os direitos autorais já contratados somam 210. A gráfica mínima custa 90. O corte é de 15%. (a) Qual é o peso sobre o que pode sair? (b) E se a notícia chegar quando 100 do que podia sair já foram gastos? (c) Escreva a frase que você diria a quem anunciou o corte.
:::

::: solucao
(a) O corte é de 90. O que pode sair é $600-210-90=300$. O peso é $90/300=30\%$. (b) Restam 200, e o peso sobe para 45%. (c) "Os 15% caem sobre uma parte do orçamento que é metade dele. Para os livros novos, é um corte de 30% hoje, e de 45% se decidirmos em julho. Posso trazer a lista até sexta?" A frase boa mostra a conta, não reclama e traz uma data.
:::

::: exercicio Básico: metade serve?
Para cada frente, diga se a metade da verba dá mais ou menos da metade do valor, e por quê: (a) atendimento por telefone; (b) troca de um sistema de folha de pagamento; (c) limpeza de cadastros duplicados; (d) curso para gerentes, em turmas de vinte.
:::

::: solucao
(a) Provavelmente mais da metade: atende-se primeiro o que é urgente. Há um ponto em que a fila explode, e aí muda. (b) Nada. Folha pela metade é folha nenhuma. (c) Mais da metade: os cadastros mais usados vêm primeiro. (d) Depende da unidade. Meia turma vale menos; **metade das turmas**, inteiras, vale cerca de metade. O exercício (d) é o que ensina: antes de decidir, escolha a unidade certa.
:::

::: exercicio Intermediário: a dependência escondida
Uma associação de rádios comunitárias tem três entregas: transmissão pela internet (300, nota 8), arquivo de programas antigos (200, nota 6) e legendas automáticas (100, nota 5), que só funcionam sobre o arquivo. Sobraram 350. (a) Qual é a melhor combinação? (b) O presidente diz: "a transmissão tem a maior nota, é ela que fica". Responda em duas frases. (c) Quem perderia as legendas sem que ninguém percebesse?
:::

::: solucao
(a) Transmissão sozinha: 300, nota 8. Arquivo e legendas: 300, nota 11. A segunda. (b) "Sozinha, ela é a maior. Com os mesmos 300, arquivo e legendas entregam duas coisas que se completam, e somam 11 pelas notas da própria equipe; se a transmissão trouxer anunciante, me diga quanto, porque isso não está na nota." (c) Ouvintes com deficiência auditiva, e quem escuta em lugar barulhento. Como a linha depende do arquivo, escolher a transmissão apagaria as legendas sem que alguém votasse contra elas.
:::

::: exercicio Intermediário: duas frases difíceis
Você vai adiar a frente de Rafael, que ele prometeu ao próprio time na semana passada. (a) Escreva a primeira frase da conversa. (b) Ele responde: "a frente da Lúcia dá menos resultado e ficou". Escreva a sua resposta, sabendo que a frente da Lúcia ficou porque sustenta outras duas.
:::

::: solucao
(a) "Rafael, a sua frente não entra neste ano, e eu quis lhe dizer antes da reunião das três." (b) "Sozinha, ela dá menos, sim. Ela ficou porque outras duas param sem ela. Posso lhe mostrar o desenho, e, se você achar uma ligação errada, eu refaço a lista hoje."

**Critério, de 0 a 5.** Fato na primeira frase (1). Sem "infelizmente" que ocupe o lugar do fato (1). Reconhece o que é verdade no que ele disse (1). Critério que valeria para qualquer frente (1). Deixa uma porta real, com condição, e não uma consolação (1). Quem fala mal da frente de Lúcia para agradar perde dois pontos.
:::

::: exercicio Avançado: a ordem única tem um preço máximo?
Seja $V(B)$ o melhor valor possível com verba $B$, e $U(B)$ o valor obtido seguindo uma ordem única de prioridades, parando na primeira que não couber. (a) Mostre com um exemplo de duas frentes que $U(B)$ pode ser uma fração tão pequena quanto se queira de $V(B)$. (b) Que condição simples sobre o tamanho das frentes limita a perda, quando a ordem é por valor dividido por custo e não há dependências?
:::

::: solucao
(a) Frente 1: custo 1, valor 2. Frente 2: custo $M$, valor $M$, com $M$ grande. A ordem por valor sobre custo põe a 1 primeiro. Com verba $B=M$, a ordem paga a 1, e a 2 não cabe em $M-1$. Então $U=2$ e $V=M$. A razão $2/M$ fica tão pequena quanto se queira. (b) Que cada frente custe no máximo uma fração $\varepsilon$ da verba. Na ordem por razão, o valor até a primeira frente que não coube, **contando-a inteira**, é pelo menos $V(B)$, porque preencher a verba com as melhores razões, permitindo fração, é o melhor caso possível. A frente que não coube tem razão no máximo igual à média das anteriores. Pagas as anteriores, gastou-se pelo menos $(1-\varepsilon)B$, e o que falta vale no máximo $\varepsilon B$ vezes essa razão média. Logo $U\ge(1-\varepsilon)V$. Em português: **a ordem única é boa quando as frentes são pequenas diante da verba**. É mais um motivo para quebrar entregas grandes em unidades que valem sozinhas. Com dependências, a garantia cai, e a combinação precisa ser testada, como fez o programa.
:::

## Uma questão de qualificação: o arquivo público de um estado
::: exercicio Trinta anos de papéis, 20% a menos e três versões da verdade
O arquivo público de um estado tem 4.000 para um programa de dois anos, em milhares. No fim do primeiro semestre, já gastou 700 e recebe a notícia: o total cai 20%.

- Aluguel do prédio e segurança: 900 no programa inteiro; 225 já pagos.
- Restauro de documentos atingidos por água: 600; 150 pagos. A restauradora-chefe diz: "o que não for tratado neste ano se perde".
- Sistema de catálogo: 700; 175 pagos. Tudo o que é digital depende dele.
- Digitalização de registros de nascimento: 800; 100 pagos. A corregedoria usa esses registros para corrigir documentos de pessoas.
- Sala de consulta nova: 600; 50 pagos. O secretário anunciou a inauguração.
- Portal de pesquisa: 400; nada pago. Usa o catálogo e as imagens.

O setor de finanças diz que o corte é "de 20% do que falta". O gabinete diz "20% de tudo". A sala nova tem uma multa de rescisão que ninguém sabe informar.

(1) Calcule o corte nas duas leituras. (2) Proponha o que fica, em até meia página. (3) O que você faz com a sala nova? (4) Quem não está na reunião e precisa entrar na resposta? (5) Diga em sessenta segundos, como diretora.
:::

::: solucao
**(1)** Faltam gastar $4.000-700=3.300$. "De tudo" são 800. "Do que falta" são 660. A diferença, 140, paga um mês de muita gente. A primeira coisa a fazer é pedir a regra por escrito.

**Os montes, no que falta.** Aluguel: 675, fixo. Catálogo: 525, sustenta. Sobram restauro 450, digitalização 700, sala 550 e portal 400, que somam 2.100. O corte pesa $800/2.100=38\%$ ou $660/2.100=31\%$.

**(2) Uma proposta defensável.** Ficam restauro (450), porque a perda é **irreversível**, e digitalização (700), porque há pessoas esperando um documento. Somam 1.150. Na leitura dura, restam $2.100-800=1.300$, e sobram 150. O portal sai. Ele depende do catálogo e das imagens, e ganha com a espera. **Outra defensável:** digitalizar metade dos livros, os mais pedidos pela corregedoria, porque aqui a metade **serve**, e usar até 500 para concluir uma versão modesta da sala. O teorema apoia dividir a digitalização e não apoia dividir o restauro de um mesmo documento.

**(3) A sala.** Não prometa nada antes de saber a multa. Se ela passar de 550, terminar pode ser mais barato do que parar. Se for pequena, a sala sai. E o anúncio do secretário é um fato a tratar, e não um critério: ofereça a ele outra data pública, como a entrega dos primeiros registros corrigidos.

**(4)** As pessoas com erro na certidão, que não sabem que dependem de uma digitalização. A restauradora-chefe, cuja frase precisa de prova: que documentos, em quanto tempo. A empresa da sala. As equipes contratadas por frente.

**(5) Como diretora:** "Vou tratar como 800 até ter a regra por escrito. Ninguém vai perder um documento que não se refaz: o restauro fica. Quem espera a certidão corrigida também não espera mais um ano. A sala para hoje, por quinze dias, até eu saber a multa, e eu mesma digo isso ao secretário antes do fim da tarde. O portal fica para o próximo programa. Se vier outro corte, a digitalização encolhe por livros, e não por qualidade. E eu quero saber por que descobrimos a multa só agora."

**Critério, de 0 a 5.** Nota que há duas leituras e pede a regra (1). Separa o que falta gastar do total (1). Usa irreversível, ou metade serve, como critério, e não só o valor (1). Trata a sala com a multa desconhecida, sem cravar (1). Traz alguém de fora da sala, com a frase da diretora mudando de verdade (1).
:::

## Um estudo que cabe em um semestre
**Pergunta.** Depois de um corte, equipes que receberam uma lista escrita do que **parar** protegem mais os testes do que equipes que receberam só o novo valor?

**Método.** Em uma organização com vários times que sofreram o mesmo corte, comparar os que receberam a lista e os que não receberam. Medir, seis meses antes e seis depois, o tempo de revisão, a parte do trabalho dedicada a testes e os defeitos que chegaram ao cliente. Entrevistar duas pessoas por time sobre o que deixaram de fazer.

**Ameaças.** Chefias mais organizadas escrevem listas e também cuidam melhor dos testes. Se possível, sorteie quais times recebem a lista. Defeitos demoram a aparecer; seis meses podem ser poucos.

**O que mudaria a aula.** Se os dois grupos cortarem os mesmos testes, a lista de parar é um conforto, e não uma proteção.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Apoio |
|---|---|
| O corte pesa $p/(1-f)$ sobre o que pode sair | Aritmética |
| Se a metade vale menos do que metade, concentre; se os primeiros reais rendem mais, divida | Provado aqui, para frentes iguais |
| A ordem única pode custar muito quando as frentes são grandes | Provado no exercício avançado |
| Tendemos a repartir por igual entre as linhas que a tabela mostra | Medido em empresas e em dois experimentos [@bardolet2011]; lemos o resumo |
| Estar perto do fim pesa mais do que o dinheiro já gasto | Um experimento com projeto inventado [@boehne2000]; lemos o resumo |
| O que começa pode não terminar | Contado em obras públicas do Brasil [@tcu1079] e de Gana [@williams2017]; transportar para programas é da aula |
| Sem lista do que parar, quem decide é o balcão | Um estudo de caso na Estônia [@savi2015] |
| Uma boa resposta de corte melhora a nota da banca | **Aposta.** Não encontramos teste disso |

Até onde lemos: das 15 obras desta aula, cinco foram lidas só no resumo. Nelas, usamos só o que o resumo afirma, e nenhuma sustenta sozinha um conselho. Dos relatórios e manuais longos, lemos as páginas indicadas na lista.

## Três discussões que continuam
::: debate Igual para todos ou escolhido?
**Igual.** Decide depressa, evita apontar vítimas e parece justo. Os autores que o defendem nos anos 1980 lembram que há razão nisso [@raudla2013, p. 7].

**Escolhido.** Protege o que importa. Pune menos quem já era eficiente [@raudla2013, p. 8]. A auditoria britânica avisa que fatiar por igual pode custar mais no fim, ou empurrar o custo para outro lugar [@nao2010, p. 3].

**Em que condição.** O tamanho separa os dois, e o caso real mistura. A revisão dos estudos não encontrou um vencedor nos governos que observou: muitos usaram os dois ao mesmo tempo [@raudla2013, p. 9-10]. Para uma banca, o par é bom: "igual nas compras pequenas, escolhido nas entregas".
:::

::: debate Avisar cedo ou esperar a decisão?
**Cedo.** Quem vai perder ouve de você, e não do corredor. E pode corrigir um dado, como Benedito fez.

**Depois.** Um aviso sobre algo incerto espalha medo por semanas, e a pessoa pode sair antes. Os melhores costumam ter para onde ir, como a literatura dos cortes repete [@raudla2013, p. 32].

**O critério da aula.** Avise quando a pessoa puder **mudar a decisão ou o seu próprio plano**. Se não puder nenhuma das duas coisas ainda, diga quando saberá. "Na quinta, às dez, eu lhe digo, mesmo que a resposta seja que ainda não sei."
:::

::: debate O corte obriga a inovar?
**Sim, às vezes.** A falta de verba força perguntas que ninguém fazia, como "quem lê este relatório?".

**Raramente, no susto.** Refazer um processo costuma pedir gasto antes, e o corte tira justamente essa verba. O guia britânico reconhece os dois lados: a mudança profunda economiza mais e custa para começar [@nao2010, p. 3].

**O que dizer na banca.** "Neste ano eu corto. Para o próximo, proponho uma mudança que custa 80 e economiza 200, e digo em que mês ela se paga." Promessa de inovação sem a conta é a resposta mais comum e a mais fraca.
:::

## Problemas em aberto, e como investigar cada um
**Quanto a tabela decide?** O efeito do número de linhas foi visto em divisões de empresas [@bardolet2011]. Em cortes de programas de tecnologia, não encontramos medida. *Método:* a mesma verba e o mesmo corte, com as frentes agrupadas de duas maneiras, sorteadas entre participantes. *Ameaça:* estudantes sem nada a perder decidem de outro jeito.

**Quanto da economia prometida aparece?** O tribunal britânico cita a média de 20% de perda em programas de governo [@nao2012, p. 7] e não a separa por tipo de corte. Em programas de tecnologia, não encontramos número. *Método:* comparar, em cortes de dois anos atrás, a economia anunciada com o gasto que de fato desapareceu. *Ameaça:* o gasto reaparece em outra conta.

**O que os cortes repetidos ensinam?** A aula supôs que a honestidade no primeiro corte é castigada no segundo. *Método:* acompanhar por cinco anos a folga declarada nas estimativas de áreas cortadas uma, duas e três vezes. *Ameaça:* folga escondida é, por definição, difícil de medir.

**Listas de redução feitas antes são usadas?** A exigência existe na área espacial [@nasapm2024]. Falta saber com que frequência o corte real segue a lista. *Método:* comparar planos e desfechos em projetos encerrados. *Ameaça:* os documentos públicos podem ter sido escritos depois.

## Leve isto para a segunda-feira
1. Pegue o orçamento do seu programa e separe os três montes. Calcule quanto um corte de 20% pesaria **hoje**, com o que já foi gasto.
2. Para cada entrega, responda por escrito: metade serve?
3. Escreva a ordem de saída e mostre a quem perderia primeiro. Peça que aponte uma dependência errada.
4. Acrescente uma coluna com a data em que cada corte deixa de economizar.
5. Ache a menor linha da folha e pergunte quem a usa.

## O que faria esta aula mudar de conselho
Se um estudo com comparação mostrasse que entregas reduzidas a 80% costumam funcionar com 80% do valor, o corte igual ganharia força também para programas. Se a sua organização cumpre sempre o que promete para "o próximo orçamento", adiar fica muito mais barato do que a aula supõe. E se o corte vier com uma demissão já decidida, a primeira conversa não é sobre entregas. É sobre as pessoas, com quem tem mandato para isso.
