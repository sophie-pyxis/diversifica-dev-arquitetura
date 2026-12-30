# ideia
## O BFF é a metade da tela que mora no servidor
A primeira passada disse o que o BFF faz: escolhe campos, junta e arruma. Falta dizer o que ele **é**, e as pessoas que criaram o padrão não responderam todas do mesmo jeito.

Phil Calçado, que trabalhava na SoundCloud quando o nome apareceu, conta que a equipe começou pensando em uma API usada pelo aplicativo. Com o tempo, percebeu outra coisa: o BFF fazia parte do aplicativo [@calcado2015]. A frase muda a conversa. Se ele é parte do aplicativo, então publicar a tela e publicar o BFF são a mesma entrega, e quem cuida de uma cuida do outro.

Compare quatro descrições do mesmo padrão:

| Quem descreve | O que o BFF é | O que isso cobra |
|---|---|---|
| Phil Calçado, 2015 | Parte do aplicativo, que por acaso roda no servidor [@calcado2015] | O time da tela publica e atende os dois |
| Sam Newman, 2015 | Um servidor por experiência, preso de propósito a uma tela [@newman2015] | Decidir o que conta como uma experiência |
| Microsoft, lida em 2026 | Uma camada que trata só do que é específico daquela interface [@msbff] | Tirar dali o que serve a todas |
| SoundCloud, 2021 | Várias portas de entrada dedicadas, com limite de pedidos e autenticação dentro [@soundcloud2021a] | Uma biblioteca comum e um grupo que revisa as mudanças |

As duas primeiras falam de **dono**. A terceira fala de **conteúdo**. A quarta fala de **posição na rede**. Uma equipe pode cumprir uma e falhar nas outras. Um servidor chamado `bff-mobile`, mantido por um time central que atende pedidos em fila, está no lugar certo da rede e não tem nada do que Calçado descreveu.

::: definicao BFF, nesta aula
Um **BFF** é um servidor que cumpre três condições:
1. atende **uma** experiência, isto é, um conjunto de telas que muda junto;
2. muda no ritmo dessa experiência, com quem cuida dela;
3. não é o único lugar onde mora uma decisão que outra experiência também precisa respeitar.
:::

A definição é da aula. A terceira condição é a que a primeira passada defendeu com o frete da Boa Folha. As próximas páginas mostram como reconhecê-la antes que ela falhe.

## Três gavetas: regra comum, regra do canal e apresentação
"Regra de negócio fica no serviço" é um conselho que quase ninguém contesta e quase ninguém consegue aplicar. Todo mundo concorda, e cada pessoa põe a linha em um lugar. O problema é a palavra "regra". Uma definição mais útil olha para o **estrago da diferença**.

::: definicao As três gavetas
Seja $S$ o estado do negócio (o pedido, a cliente, o estoque) e seja $c$ um canal. Uma decisão $f$ responde algo a partir dos dois.
- **Regra comum:** a resposta tem de ser igual em todo canal. Para todo estado $s$ e quaisquer canais $c_1$ e $c_2$, $f(s, c_1) = f(s, c_2)$.
- **Regra do canal:** a resposta muda com o canal porque **o negócio decidiu** que muda. O canal é um dado de entrada da regra.
- **Apresentação:** a resposta pode mudar com o canal sem que ninguém ganhe ou perca dinheiro, direito ou segurança.
:::

As duas primeiras são do serviço. A terceira é do BFF. A do meio é a que mais engana. "Desconto só no aplicativo" parece assunto do aplicativo, porque cita o aplicativo. É uma regra de preço, com o canal como um dos ingredientes. Se ela morar no BFF do celular, o balcão não saberá explicar por que cobra mais, e o relatório financeiro terá de adivinhar.

Para cada decisão, três perguntas em ordem:
1. Se dois canais responderem diferente para a mesma pessoa, alguém pode reclamar com razão? Se não, é apresentação.
2. A diferença foi escolhida por quem responde pelo negócio? Se não foi, a regra é comum, e a diferença é defeito.
3. Se foi escolhida, o serviço recebe o canal e decide.

```svg alt="Primeira pergunta: a diferença prejudica alguém? Se não, vai para o BFF, que apresenta. Se sim, segunda pergunta: o negócio escolheu a diferença? Se não, serviço, regra comum. Se sim, serviço, que recebe o canal" legenda="Desça pelas perguntas. Só um caminho termina no BFF. Os outros dois terminam no serviço, com ou sem o canal como dado de entrada."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="10" y="14" width="230" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="38" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1. A diferença</text><text x="125" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">prejudica alguém?</text><path d="M240 43H281" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290 43l-12 -7v14z" fill="#a9b7c6"/><text x="264" y="33" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="290" y="14" width="100" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="340" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">BFF</text><text x="340" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">apresenta</text><path d="M125 72V111" stroke="#a9b7c6" stroke-width="2.5"/><path d="M125 120l-7 -12h14z" fill="#a9b7c6"/><text x="142" y="101" font-size="15" text-anchor="start" fill="#a9b7c6">sim</text><rect x="10" y="120" width="230" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="144" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2. O negócio</text><text x="125" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">escolheu a diferença?</text><path d="M240 149H281" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290 149l-12 -7v14z" fill="#a9b7c6"/><text x="264" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="290" y="120" width="100" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="340" y="144" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Serviço</text><text x="340" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">regra comum</text><path d="M125 178V217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M125 226l-7 -12h14z" fill="#a9b7c6"/><text x="142" y="207" font-size="15" text-anchor="start" fill="#a9b7c6">sim</text><rect x="10" y="226" width="230" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="125" y="250" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Serviço, com o canal</text><text x="125" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">regra do canal</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.4s" repeatCount="indefinite" path="M125 72V226"/></circle></svg>
```

Aplicadas à farmácia:

| Decisão | Gaveta | Onde mora |
|---|---|---|
| Frete grátis a partir de 100 | Regra comum | Serviço de pedidos |
| 5% de desconto na primeira compra pelo aplicativo | Regra do canal | Serviço de pedidos, que recebe `canal` |
| Mostrar "Pedido 7" ou o número completo | Apresentação | BFF |
| Esconder o nome do remédio na notificação do celular | Regra comum de privacidade | Serviço, que diz se o nome pode aparecer |
| Ordenar a lista de separação pelo corredor da loja | Depende | BFF, se for conforto; serviço, se a ordem evitar troca de remédio |
| Aviso de que o remédio exige receita | Regra comum | Serviço, que devolve a exigência; o texto é da tela |

A quinta linha é a mais instrutiva. A mesma frase cai em gavetas diferentes conforme o motivo. **A gaveta não está no código. Está na consequência.**

O teste funciona também ao contrário. Se alguém disser que o BFF pode **mostrar** uma regra em ação, a resposta é sim: selo, frase, cor, ordem. Mostrar não é **ser** a regra. A tela que escreve "frete grátis" porque o serviço mandou `frete: 0` está mostrando. A que escreve porque comparou o total com 100 virou mais um lugar onde a regra mora.

## Um padrão de 2013 com parentes de 1998
O nome é recente. O problema não é.

Em 1998, Armando Fox, Steven Gribble, Yatin Chawathe e Eric Brewer escreveram que os aparelhos ligados à internet variavam demais em tela, banda e processador. A rede não conseguiria esconder a diferença, e a adaptação teria de acontecer na aplicação. A saída deles foi um intermediário que transformava o conteúdo no caminho, em uso na Universidade da Califórnia em Berkeley desde abril de 1997 [@fox1998]. O argumento de lugar interessa aqui. Pôr a adaptação no meio, e não no servidor de origem, deixava adotar aos poucos e dividir o custo de operar.

Em 2003, o W3C, que cuida dos padrões da web, publicou princípios para páginas que funcionassem em qualquer aparelho. Dois deles formam um degrau. O primeiro pede que seja possível oferecer uma experiência que **funciona**. O outro pede que quem escreve possa oferecer uma experiência bem desenhada para aquele contexto [@w3cdi2003, princípios 3 e 5]. O texto já perguntava onde a adaptação acontece: no servidor, no caminho ou no aparelho.

O BFF respondeu com uma novidade que não é técnica. Nos intermediários de 1998, um programa geral adaptava páginas de qualquer autor. No BFF, a adaptação é escrita à mão, por quem desenha aquela tela. **O que mudou foi o dono.**

A SoundCloud diz ter começado em 2013, ao sair de um modelo em que os próprios aplicativos usavam a mesma API pública oferecida a terceiros [@soundcloud2021a]. Calçado lista três incômodos daquele modelo: a empresa não conseguia oferecer nada só nos próprios aplicativos, uma página de perfil exigia muitas chamadas, e toda mudança precisava ser combinada com todos os clientes [@calcado2015]. Só o segundo é de desempenho. Os outros dois são de negócio e de coordenação.

Isso importa na hora de avaliar um BFF. Quem o adota pela velocidade mede milissegundos. Quem o adota pela autonomia deveria medir quanto tempo uma mudança de tela espera por outra equipe. Muita equipe adota pelo segundo motivo e apresenta o primeiro.

## Vizinhos que parecem BFF
- **Gateway.** Aplica a mesma política a todo pedido: quem é, quanto pode, para onde vai. A divisão completa está em [aula:gateway].
- **Agregador.** Junta respostas de vários serviços, para quem quiser. Pode servir a três telas. Um BFF costuma agregar, e nem todo agregador é BFF. Como juntar com prazo e resposta parcial é assunto de [aula:comporapi].
- **GraphQL.** Uma linguagem em que o cliente diz os campos que quer. Resolve a escolha de campos. Quem decide o frete continua sendo outra pergunta, e a parte "Linha a linha" volta a ela.
- **Servidor que guarda o token.** No navegador, o BFF também evita que a credencial chegue ao código da página. É outro motivo para o mesmo nome, e está em [aula:bff13].
- **Modelo de apresentação.** Martin Fowler descreveu em 2004 um objeto que guarda os dados e o comportamento de uma janela, sem os botões que a desenham [@fowler2004]. Calçado diz que a equipe se viu escrevendo boa parte desse objeto dentro do BFF [@calcado2015]. É o parente mais próximo: a mesma ideia, do outro lado da rede.

# imagine
## A bandeja engana em dois pontos
A cozinha do hospital acerta no essencial: uma receita, várias bandejas, e ninguém mexe no sal depois.

Ela engana quando sugere que quem monta a bandeja não decide nada importante. No hospital de verdade, há uma pergunta antes da bandeja: **esta pessoa pode comer isto?** A resposta depende da ficha, e não do recipiente. Em um sistema, essa pergunta se chama autorização. Quando ela fica com quem monta a bandeja, cada andar do hospital passa a ter a própria opinião sobre alergia. Foi o risco que apareceu em um dos casos desta aula, com músicas que ainda não tinham sido lançadas.

Ela engana de novo no tempo. A panela é uma só e está ali. Dois BFFs que perguntam ao mesmo serviço em horários diferentes podem receber respostas diferentes, as duas certas. A sopa do meio-dia e a das seis saíram da mesma receita, e alguém pode ter trocado a receita às três. A igualdade entre canais precisa de um dono **e** de um momento.

A imagem também esconde quem paga o carrinho. Cada bandeja nova é um servidor a mais, com publicação, alarme e plantão. Em um hospital, ninguém cria um andar para servir um único prato.

# preveja
## "Dois times independentes não erram no mesmo lugar"
Quando alguém descobre a regra copiada, surge uma defesa: são dois times bons, e se os dois números batem, o número deve estar certo. É uma previsão sobre erros independentes. Ela foi testada nos anos 1980, com outro propósito.

Na época, sistemas críticos usavam várias versões do mesmo programa, escritas por equipes separadas, e um votador ficava com a resposta da maioria. A técnica supõe que as equipes falhem em situações diferentes. John Knight e Nancy Leveson reuniram 27 versões, feitas em duas universidades a partir da mesma especificação, e aplicaram um milhão de testes. Cada programa era muito confiável sozinho. Mesmo assim, os casos em que mais de um falhava junto foram bem mais numerosos do que a independência permitia [@knight1986].

Lemos o resumo do artigo. Dele a aula tira duas consequências, que são leitura nossa. A primeira: dois BFFs que concordam não provam que a regra está certa, porque a frase ambígua que enganou um time também engana o outro. A segunda é pior. Os sistemas daquela pesquisa tinham um votador. **Dois BFFs com a mesma regra são duas versões sem votador.** Quando discordam, ninguém é avisado. Quem descobre é a cliente.

## "Um pedido barato e um caro cobrem a regra"
Na farmácia, o teste com 80 e 130 passou e o erro estava em 100. A intuição de testar "um de cada tipo" tem nome, particionamento por equivalência, e já foi medida contra a alternativa.

Stuart Reid comparou três técnicas em um sistema de aviação de cerca de 20 mil linhas: um valor de cada grupo, valores na fronteira entre grupos e valores sorteados. A análise de fronteira foi a mais eficaz, e nenhuma das outras chegou à metade da eficácia dela. Oito valores sorteados por módulo igualavam o teste de um valor por grupo. Para igualar o de fronteira seriam precisos perto de 50 mil [@reid1997].

É um sistema só, em uma linguagem só, dos anos 1990. A ordem entre as técnicas é o que se aproveita. E ela combina com o tipo de defeito desta aula: quando duas pessoas leem "acima de" e "a partir de", elas concordam em todo lugar **menos** na fronteira.

## "Se a tela não deixa, então não pode"
O terceiro palpite é o de quem confia no próprio aplicativo. A tela só mostra as contas da pessoa, logo ninguém transfere para outra.

Abner Mendoza e Guofei Gu examinaram 10 mil aplicativos Android gratuitos e populares. Procuravam validações que existiam no aplicativo e faltavam no servidor. Encontraram lógica problemática nos serviços usados por mais de 4 mil deles [@mendoza2018, p. 756]. Um dos casos é de um grande banco dos Estados Unidos. O aplicativo só permitia transferir entre contas ligadas, mostradas em uma lista. Um dos autores testou com duas contas suas que não estavam ligadas, e a transferência aconteceu. Nem o aplicativo nem o site ofereciam aquilo [@mendoza2018, p. 767].

O estudo fala de aplicativo e servidor, e não de BFF. A lição passa inteira. O BFF está mais perto da tela do que do dado, e tudo o que ele esconde continua existindo atrás dele. **Esconder é apresentação. Impedir é regra.**

# rodar
Os cinco programas abaixo usam a farmácia da primeira passada. Rodam na sua máquina, sem rede. Os tempos e as chances são inventados, e servem para ver a forma da conta.

## Cada cópia da regra é uma chance de esquecer
Suponha que o limite do frete muda de tempos em tempos. Cada BFF que copiou a regra precisa ser alterado. Cada alteração tem uma pequena chance de não acontecer: o time estava de férias, o recado se perdeu, alguém achou que não valia para o totem. O programa calcula a chance de **algumas** cópias mudarem e outras não.

```python rodar
def desencontro(copias, esquece):
    """Chance de a mudança chegar a umas cópias e a outras não."""
    todas = (1 - esquece) ** copias
    nenhuma = esquece**copias
    return 1 - todas - nenhuma


print("cópias  uma mudança  dez mudanças")
for copias in [1, 2, 3, 6, 12]:
    uma = desencontro(copias, 0.05)
    dez = 1 - (1 - uma) ** 10
    print(f"{copias:6} {uma:12.1%} {dez:13.1%}")
```

Seja $p$ a chance de esquecer uma cópia e $n$ o número de cópias. Os canais ficam iguais em dois casos: todas mudaram, ou nenhuma mudou. O resto é desencontro:

$$ D(n) = 1 - (1 - p)^n - p^n $$

Com $n = 1$, a conta dá zero para qualquer $p$. Uma cópia só pode estar errada, e nunca **desencontrada**. Esse é o ganho exato de um dono único: ele não garante a regra certa, garante a mesma regra.

Com duas cópias e 5% de esquecimento, uma mudança em dez já separa os canais. Depois de dez mudanças sem conserto, a chance de ter havido ao menos um desencontro passa de 60%. O cálculo supõe esquecimentos independentes e uma chance fixa. Na vida real, um bom aviso de mudança derruba $p$, e uma reorganização o faz subir.

## A fronteira é onde os canais brigam
Este programa compara os dois BFFs com defeito em **todos** os valores de 1 a 200, e depois pergunta quanto tempo levaria para achar o erro sorteando.

```python rodar
from math import ceil, log


def celular(total):
    return total + (0 if total > 100 else 12)


def balcao(total):
    return total + (0 if total >= 100 else 12)


valores = range(1, 201)
brigam = [t for t in valores if celular(t) != balcao(t)]
print("discordam em:", brigam)

erra = 1 - len(brigam) / len(valores)
for testes in [2, 20, 200]:
    print(f"{testes:3} sorteados: acham em {1 - erra**testes:.0%}")
print("para achar em 95%:", ceil(log(0.05) / log(erra)))
print("na fronteira: 99, 100 e 101 acham em três testes")


def com_desconto(centavos):
    """Cobra 93% e arredonda para o centavo mais próximo."""
    return (centavos * 93 + 50) // 100


def comparar(ate):
    difere = maior = 0
    for a in range(1, ate + 1):
        for b in range(1, ate + 1):
            por_item = com_desconto(a) + com_desconto(b)
            no_total = com_desconto(a + b)
            difere += por_item != no_total
            maior = max(maior, abs(por_item - no_total))
    return difere / ate**2, maior


parte, maior = comparar(200)
print(f"arredondar antes ou depois: {parte:.0%} diferem,", end=" ")
print(f"até {maior} centavo")
```

Um valor em duzentos. Vinte testes sorteados quase nunca passam por ele. Três testes escolhidos na fronteira passam sempre. É o resultado de Reid em miniatura, montado para dar certo: aqui sabíamos onde estava a fronteira. **Se você tem as duas implementações na mão, nem precisa saber.** Compare as respostas em todos os valores, ou em uma amostra grande que inclua as fronteiras de cada regra. Quem discorda se denuncia. A técnica se chama teste diferencial, e serve muito bem para o dia em que uma regra copiada vai voltar para o serviço.

A segunda metade mostra um desencontro sem leitura errada. Os dois times escreveram "7% de desconto, arredondado para o centavo". Um arredondou cada item. O outro arredondou a soma. Em um quarto dos pares de preços o total difere em um centavo. Ninguém errou a regra: a regra é que estava incompleta. **Arredondamento faz parte da decisão**, e quem devolve dinheiro pronto evita a pergunta.

## O que se ganha na viagem
A razão técnica do BFF é a distância. O celular está longe do servidor, e os servidores estão perto uns dos outros. O programa compara uma tela que precisa de 1, 2 ou 4 etapas em sequência, em três redes.

```python rodar
SERVICO, DENTRO, MONTAR = 20, 2, 5


def sem_bff(etapas, rede):
    return etapas * (rede + SERVICO)


def com_bff(etapas, rede):
    return rede + MONTAR + etapas * (DENTRO + SERVICO)


print("etapas  rede  direto  com BFF")
for etapas in [1, 2, 4]:
    for rede in [10, 100, 400]:
        d, b = sem_bff(etapas, rede), com_bff(etapas, rede)
        print(f"{etapas:6} {rede:5} {d:7} {b:8}")
```

```svg alt="Barras de tempo em rede de 400 ms. Uma etapa: 420 direto e 427 com BFF. Duas: 840 e 449. Quatro: 1.680 e 493" legenda="A barra vermelha cresce com as etapas; a verde quase não sai do lugar. Com uma etapa, o BFF perde por pouco. Tempos inventados, os mesmos do programa."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">rede de 400 ms, em milissegundos</text><text x="12" y="76" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1 etapa</text><rect x="100" y="48" width="50.0" height="18" rx="4" fill="#fb8b8b"/><text x="158" y="63" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">420</text><rect x="100" y="72" width="50.8" height="18" rx="4" fill="#34d399"/><text x="158.833" y="87" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">427</text><text x="12" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 etapas</text><rect x="100" y="114" width="100.0" height="18" rx="4" fill="#fb8b8b"/><text x="208" y="129" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">840</text><rect x="100" y="138" width="53.5" height="18" rx="4" fill="#34d399"/><text x="161.452" y="153" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">449</text><text x="12" y="208" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 etapas</text><rect x="100" y="180" width="200.0" height="18" rx="4" fill="#fb8b8b"/><text x="308" y="195" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1.680</text><rect x="100" y="204" width="58.7" height="18" rx="4" fill="#34d399"/><text x="166.69" y="219" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">493</text><rect x="60" y="244" width="14" height="14" fill="#fb8b8b"/><text x="82" y="256" font-size="15" text-anchor="start" fill="#fb8b8b">direto</text><rect x="200" y="244" width="14" height="14" fill="#34d399"/><text x="222" y="256" font-size="15" text-anchor="start" fill="#34d399">com BFF</text></svg>
```

Leia primeiro a linha de uma etapa. O BFF **perde** em qualquer rede: ele acrescenta um salto e não economiza nenhum. A partir de duas etapas, a rede lenta passa a decidir. Com quatro etapas e rede de 400 ms, a espera cai de 1.680 para 493 ms.

A conta por trás é curta. Seja $e$ o número de etapas, $R$ a ida e volta do celular, $r$ a de dentro e $m$ o trabalho de montar. O tempo do serviço aparece dos dois lados e some. O BFF ganha quando

$$ (e - 1)\,R > m + e\,r. $$

Duas consequências. Com $e = 1$, o lado esquerdo é zero: **para uma tela que faz uma chamada só, nunca é a velocidade que justifica o BFF.** E o que conta é etapa, não chamada. Dez pedidos disparados juntos são uma etapa. Antes de criar um servidor, veja se a tela não está esperando em fila por costume.

Isso foi medido fora do papel. Na dissertação de mestrado defendida em Lund, na Suécia, Samer Alkhodary montou três BFFs para o aplicativo de uma empresa de análise de dados e comparou com a solução em uso, 300 repetições por caso. Para montar o histórico de um alerta, em rede boa, a média caiu de cerca de 1.463 para 443 milissegundos. Em 3G simulado, de 4.319 para 1.152 com o BFF em REST [@alkhodary2022, p. 75-76]. Na tela que precisava de um pedido só, não apareceu diferença relevante entre os caminhos [@alkhodary2022, p. 48].

::: limite Por que não prometer "três vezes mais rápido"
O próprio autor explica de onde vem parte do ganho. A solução antiga fazia $2N + 1$ pedidos, com $N$ avaliações por alerta, e abria uma conexão nova, com novo aperto de mão de segurança, em cada um [@alkhodary2022, p. 47]. Reaproveitar a conexão e disparar pedidos juntos talvez tirasse uma fatia da vantagem sem servidor nenhum. O estudo não mediu essa alternativa. É uma empresa, uma tela e um autor. A direção é confiável. O tamanho é daquele caso.
:::

## Um preço lido em dois momentos
Agora com um dono só. A regra mora no serviço, os BFFs não copiam nada, e a cliente ainda assim vê um valor e paga outro.

```python rodar
regra = {"versao": 1, "limite": 100, "frete": 12}
cotacoes = {}


def calcular(total):
    frete = 0 if total >= regra["limite"] else regra["frete"]
    return {"pagar": total + frete, "regra": regra["versao"]}


def cotar(numero, total):
    cotacoes[numero] = calcular(total) | {"vale_ate": 15}
    return cotacoes[numero]


def cobrar(numero, total, minuto):
    c = cotacoes.get(numero)
    if c and minuto <= c["vale_ate"]:
        return c["pagar"], f"regra {c['regra']}, cotada"
    novo = calcular(total)
    return novo["pagar"], f"regra {novo['regra']}, recalculada"


print("minuto 0, tela:", cotar(7, 120)["pagar"])
regra.update(versao=2, limite=150)
print("minuto 5, sem cotação:", calcular(120)["pagar"])
print("minuto 5, com cotação:", *cobrar(7, 120, 5))
print("minuto 20, cotação vencida:", *cobrar(7, 120, 20))
```

Entre a tela e a cobrança passaram cinco minutos, e o limite do frete mudou de 100 para 150. Sem cotação, a compra de 120 foi mostrada por 120 e seria cobrada por 132. As duas respostas saíram do mesmo serviço e estavam certas no seu minuto.

A **cotação** resolve com três coisas: um número, a versão da regra usada e um prazo. Dentro do prazo, vale o que foi mostrado. Depois dele, o serviço recalcula, e a tela precisa avisar. Repare em quem decide o prazo. Quinze minutos é regra de negócio: diz por quanto tempo a empresa sustenta um preço. Um BFF que guarda o valor em memória "para ficar mais rápido" está escolhendo esse prazo sem saber.

## Um fiscal que procura dinheiro dentro do BFF
A primeira passada sugeriu procurar números de regra durante a revisão. Um programa pequeno pode fazer a primeira triagem.

```python rodar
import ast

bff = """
def tela(p):
    grande = p["total"] >= 100
    curto = len(p["nome"]) > 20
    return {"selo": grande, "nome": p["nome"][:20]}

def outra(p):
    return min(p["total"] // 100, 1)
"""
DINHEIRO = {"total", "frete", "desconto", "limite"}


def campos(no):
    return {n.value for n in ast.walk(no) if isinstance(n, ast.Constant) and n.value in DINHEIRO}


def numeros(no):
    return [n.value for n in ast.walk(no) if isinstance(n, ast.Constant) and type(n.value) is int]


def procurar(texto, tipos):
    for no in ast.walk(ast.parse(texto)):
        if isinstance(no, tipos) and campos(no) and numeros(no):
            print(f"  linha {no.lineno}: {ast.unparse(no)}")


print("só comparações:")
procurar(bff, ast.Compare)
print("comparações e contas:")
procurar(bff, (ast.Compare, ast.BinOp))
```

A primeira busca só olha comparações. Ela acha `total >= 100` e ignora `len(nome) > 20`, que é tamanho de texto. Perde a segunda função, que faz a mesma pergunta com uma divisão. Incluir contas pega as duas.

O fiscal continua cego para muita coisa: um limite guardado em variável com outro nome, uma tabela em arquivo de configuração, um `if canal == "app"` que muda o preço. E ele acusa inocentes. `total / 100` pode ser a conversão de centavos para exibir. Trate cada achado como uma pergunta para a revisão, e não como reprovação automática. Como fazer de uma regra dessas uma verificação da esteira, com exceções escritas, é assunto de [aula:fitness] e de [aula:cincofitness].

# linhas
## O que se pode provar sobre um dono único
"Um dono, uma leitura da regra" é uma frase de fé até alguém escrever as condições. Elas são poucas, e cada uma tem uma maneira conhecida de falhar.

::: teorema Concordância por construção
Seja $D$ o serviço dono, que a partir do estado $s$ e da versão $v$ da regra calcula $D(s, v)$. Suponha que cada BFF $i$ mostre $g_i(D(s, v))$, e que o valor a pagar apareça na resposta do serviço como um campo $\text{pagar}$. Se
1. todos os BFFs leram o mesmo $s$ e a mesma $v$, e
2. cada $g_i$ copia $\text{pagar}$ sem alterar,

então todos os canais mostram o mesmo valor a pagar, quaisquer que sejam os outros campos que cada um escolheu.
:::

::: demonstracao
Pela condição 1, existe uma única resposta $x = D(s, v)$, e todos partem dela. Pela condição 2, o valor mostrado pelo canal $i$ é o campo $\text{pagar}$ de $x$. O lado direito não depende de $i$. Logo o valor é o mesmo para todo $i$. $\blacksquare$
:::

A prova é curta de propósito. O interesse está em quebrar cada hipótese:

- **Sem a condição 1, no tempo.** Os dois canais leram em minutos diferentes, e a regra mudou no meio. Foi o programa da cotação.
- **Sem a condição 1, no estado.** Um BFF guardou a resposta em memória e o outro leu na hora. A HTTP permite dizer por quanto tempo uma resposta vale. Newman lembra que a validade de uma resposta montada tem de ser tão curta quanto a da peça mais perecível dentro dela [@newman2015].
- **Sem a condição 2, por conta.** Um BFF recebeu `total` e `frete` e somou. Hoje a soma está certa.

```svg alt="O serviço diz pagar 100. O celular e o balcão copiam 100. O totem refaz a conta, 88 mais 12, e também chega a 100" legenda="Seta cheia é cópia; seta tracejada é conta refeita. Os três concordam hoje, e só dois têm garantia de concordar amanhã."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="125" y="14" width="150" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="44" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">pagar: 100</text><rect x="14" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="64" y="153" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">celular</text><text x="64" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><rect x="150" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="153" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">balcão</text><text x="200" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><rect x="286" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="336" y="153" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">totem</text><text x="336" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">88 + 12</text><path d="M160 64L72 119M200 64V119" stroke="#34d399" stroke-width="2.5"/><path d="M64 129l3 -14 9 10zM200 129l-7 -12h14z" fill="#34d399"/><path d="M240 64L328 119" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M336 129l-12 -4 9 -10z" fill="#fb8b8b"/><text x="64" y="96" font-size="15" text-anchor="middle" fill="#34d399">copia</text><text x="340" y="96" font-size="15" text-anchor="middle" fill="#fb8b8b">refaz</text><text x="14" y="216" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Hoje os três dizem 100.</text><text x="14" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">Se a regra mudar, só os dois primeiros</text><text x="14" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">acompanham. O totem fica com a antiga.</text></svg>
```

O terceiro item está no código da primeira passada, na linha 8: `p["total"] + p["frete"]`. O comentário ao lado diz que somar dois números prontos é apresentação. Ele tem razão **enquanto a regra for uma soma**. No dia em que surgir um cupom que vale sobre o total com frete, ou um imposto, a soma do BFF passa a ser uma cópia velha da regra. O celular cobraria um valor, e o balcão mostraria itens e frete que não fecham com ele. Por isso o serviço maduro devolve `pagar` pronto, e a soma some do BFF. Vale a regra prática: **se o resultado é dinheiro que alguém vai pagar, o BFF não faz nem conta de somar.**

O teorema também diz o que não garante. Se $D$ estiver errado, todos os canais mostram o mesmo valor errado. Um dono troca o desencontro por um erro uniforme. É mais fácil de achar, de explicar e de consertar. E alcança todo mundo ao mesmo tempo.

## O contrato que tira a regra da tela
Muita regra vai parar no BFF por um motivo honesto: o serviço devolveu pouco. A tela precisa escrever "Faltam 20 para o frete grátis", o serviço só devolve `frete: 12`, e alguém resolve no caminho. A saída é devolver a **decisão e os motivos dela**. Este exemplo é para leitura, e não é executado:

```json
{
  "pagar": 9200,
  "moeda": "BRL",
  "frete": { "valor": 1200, "motivo": "abaixo_do_limite", "falta": 2000 },
  "avisos": ["exige_receita"],
  "pode": ["pagar", "retirar_na_loja"],
  "cotacao": { "id": "c-7", "regra": "frete-v2", "vale_ate": "2026-12-29T15:15:00Z" }
}
```

Leia campo por campo, pelo erro que cada um evita:
- `pagar` em centavos inteiros: ninguém arredonda de novo.
- `motivo`: a tela escolhe a frase sem deduzir a causa. O código é estável, e o texto muda à vontade.
- `falta`: o número que o totem da primeira passada precisava.
- `pode`: as ações permitidas para esta pessoa, agora. A tela mostra ou esconde botões sem conhecer a política. O serviço confere de novo quando o pedido chega.
- `cotacao`: o número, a versão e o prazo.

Há um limite. Se o serviço começar a devolver `"texto": "Faltam só R\$ 20!"`, ele invadiu a tela. A frase curta do celular não cabe no totem nem na leitura em voz alta. **Códigos e números descem. Frases nascem na borda.**

Como evitar que o serviço mude o campo e quebre um BFF em silêncio? Ian Robinson propôs em 2006 que cada consumidor escreva o que espera do fornecedor, e que a soma dessas expectativas diga o que o fornecedor pode mudar sem quebrar ninguém [@robinson2006]. Para BFFs, o desenho encaixa bem: há poucos consumidores, todos conhecidos, todos da casa. Cada um publica um teste com os campos que usa, e o serviço roda esses testes antes de publicar.

## Repetir a regra na tela para avisar antes
Há um pedido que parece derrubar tudo o que esta aula disse. A pessoa digita a quantidade, e a tela precisa avisar **na hora** que o limite é de três caixas. Perguntar ao serviço a cada tecla é lento. O balcão tem um pedido parecido: a internet caiu, e a fila continua ali. Os dois querem uma cópia da regra perto da pessoa.

A saída começa por separar duas coisas que a conversa costuma misturar: **definir** a regra e **conferir** a regra. Definir é dizer qual é o limite e como ele se lê. Conferir é olhar um pedido e compará-lo com o limite. A distinção é da aula, e ela desfaz boa parte da briga. **Uma regra pode ser conferida em vários lugares. O que ela não pode é ser definida em vários lugares.**

Quando uma conferência antecipada é segura? Chame de $A$ o conjunto dos pedidos que o serviço aceita e de $T$ o conjunto dos que a tela deixa passar.

::: teorema Aviso antecipado que não tira direito de ninguém
Suponha que todo pedido que passa pela tela ainda seja julgado pelo serviço. Então:
1. nenhum pedido fora de $A$ é efetivado, qualquer que seja $T$;
2. ninguém perde um pedido válido por causa da tela se, e somente se, $A \subseteq T$.
:::

::: demonstracao
Um pedido é efetivado quando passa pela tela **e** pelo serviço, isto é, quando pertence a $T \cap A$. Esse conjunto está contido em $A$, o que prova o item 1. Os pedidos válidos que a tela barrou são os de $A \setminus T$. Esse conjunto é vazio exatamente quando $A \subseteq T$, o que prova o item 2. $\blacksquare$
:::

O enunciado é da aula, e a consequência prática cabe em uma frase: **a cópia na tela pode ser mais frouxa do que a regra, e nunca mais apertada.** Se for frouxa, alguém recebe a recusa um segundo depois. Se for apertada, alguém ouve um "não" que o serviço nunca disse, e ninguém registra. No dia em que o limite subir de três para quatro caixas, a tela antiga vira a apertada.

Três cuidados decorrem daí:
- **Peça os números da conferência ao serviço.** Ele devolve `maximo: 3` junto com o produto, e a tela compara. A interpretação também precisa vir clara: `maximo` inclui o três.
- **Na dúvida, deixe passar.** Se a tela não conseguiu ler o limite, ela não inventa um.
- **Registre as recusas da tela.** Sem isso, o erro do lado apertado é invisível.

O balcão sem internet é um caso mais duro, porque ali a resposta local **vale**: a cliente paga e vai embora. O serviço não julga depois. Ele recebe um fato. O negócio precisa então decidir, antes da queda, o que pode ser vendido sem consulta, com que preço e até que valor. A Boa Folha poderia escolher vender soro e gaze com a tabela da manhã e não vender remédio controlado. É uma regra do canal, escrita por quem responde pelo negócio e assinada com a versão da tabela usada. O BFF não tem papel aqui, porque a rede até ele também caiu. O que se perde e o que se ganha quando duas partes seguem trabalhando sem se falar é o assunto de [aula:cap].

## Três jeitos de não repetir, e o que cada um deixa aberto
Descoberta a regra repetida, há três destinos possíveis.

| Destino | Quando a regra nova passa a valer | O que pode dar errado |
|---|---|---|
| Biblioteca comum | Quando o último BFF publicar com a versão nova | Versões diferentes ao mesmo tempo |
| Serviço dono | Quando o serviço publicar | Mais uma chamada, mais um plantão, falha comum a todos |
| Configuração lida por todos | Quando o último BFF reler o valor | O valor é comum e a **interpretação** dele continua copiada |

A terceira linha merece cuidado porque parece a mais barata. Guardar `limite = 100` em um lugar só não resolve o defeito da primeira passada. Os dois times leram o mesmo 100. Um escreveu `>` e o outro `>=`. **Centralizar o número não centraliza a regra.**

A SoundCloud considerou a biblioteca e a recusou para a regra de playlists. O motivo publicado: versões diferentes poderiam estar em uso em cada serviço, com dependências em conflito [@soundcloud2021b]. A mesma empresa usa biblioteca para outra coisa. As capacidades de borda dos BFFs, como limite de pedidos e tratamento de cabeçalhos, vêm de uma biblioteca interna cujas versões chegam a todos eles em horas, de forma quase automática [@soundcloud2021a].

As duas decisões combinam. A diferença está no custo de passar algumas horas com duas versões no ar. Para um cabeçalho, quase nada. Para a pergunta "esta pessoa pode ouvir esta música?", é um vazamento. Isso dá um critério: seja $h$ o número de horas entre o primeiro e o último BFF atualizados. **Se duas respostas diferentes durante $h$ horas forem aceitáveis, biblioteca serve. Se não forem, serviço.**

## Quantos BFFs
A frase que Newman atribui a Stewart Gleadow, que por sua vez creditou Calçado e outro colega, é "uma experiência, um BFF" [@newman2015]. Ela responde transferindo a pergunta: o que é uma experiência?

Newman descreve dois modelos que viu. Em um, cada tipo de cliente tem o seu, e Android e iOS ficam separados. No outro, usado pela SoundCloud, os dois dividem um, porque são a mesma classe de tela: o aplicativo de quem ouve. O aplicativo de quem publica música tinha outro. Ele prefere o primeiro, aceita o segundo quando o mesmo time cuida dos dois aplicativos, e registra que gente da própria SoundCloud disse que talvez reconsiderasse [@newman2015]. Um colega dele sugere seguir a divisão dos times. Newman responde que times mudam mais depressa do que sistemas [@newman2015]. As duas observações são verdadeiras, e a tensão não se resolve por princípio. O fundo dela, a relação entre times e fronteiras, está em [aula:conway].

O que dá para fazer é medir. Pegue as mudanças dos últimos três meses em duas telas e conte:

| Medida | Como obter | Sinal de juntar | Sinal de separar |
|---|---|---|---|
| Campos em comum | Campos usados pelas duas, divididos pelos usados por qualquer uma | Acima de 80% | Abaixo de 40% |
| Mudança conjunta | Mudanças que mexeram nas duas, divididas pelo total | Quase todas | Quase nenhuma |
| Espera | Dias que uma tela esperou a outra para publicar | Zero | Mais de alguns dias |
| Horário de risco | A queda de uma pode derrubar a outra em um momento ruim? | Não importa | Importa |

Os cortes de 80% e 40% são da aula, para começar a conversa. Não vêm de estudo. As quatro medidas também servem para desfazer: dois BFFs que passaram três meses mudando juntos, com quase os mesmos campos, são um só servidor com duas contas de plantão.

E há um piso. A SoundCloud conta que a falta de um recurso na plataforma empurrava para a criação de mais BFFs: sem um jeito de dizer "este parceiro só acessa estes endereços", ficava tentador criar um servidor inteiro para ele [@soundcloud2021a]. Quando o motivo de um BFF novo é permissão, limite ou registro, falta uma função no gateway. Sobra um servidor.

## Duas telas, um servidor, e a tabela que dá razão às duas
As quatro medidas acima podem discordar entre si, e aí cada lado cita a sua. É o que acontece em uma rede fictícia de lavanderias, com pessoas e números inventados. O mesmo BFF serve o aplicativo e o painel que fica dentro da loja.

| Medida, em três meses | Resultado | Quem a cita |
|---|---|---|
| Campos em comum | 83% | Alzira, do aplicativo: "é um servidor só" |
| Mudança conjunta | 3 de 46 entregas, ou 7% | Custódio, do painel: "são dois" |
| Espera para publicar | 1 dia para o aplicativo, 12 para o painel | Ninguém, até a reunião |

O aplicativo tem cinco pessoas e traz 86% dos pedidos. O painel tem duas. O servidor nasceu com o aplicativo, e quem aprova mudança nele é a equipe de Alzira. Ela nunca recusou nada a Custódio. A mudança dele espera a vez, depois das de quem publica todo dia.

### O telefone de Janete
A mudança parada desta vez é curta: aceitar pedido **sem** número de telefone. O BFF exige o campo, porque no aplicativo ele sempre existe. No painel, há quem não tenha celular, quem o tenha perdido e quem não queira dar o número.

Janete atende no balcão da loja do centro. Para a roupa não ficar parada, ela digita o próprio telefone. No mês passado foram 61 pedidos. Os 61 avisos de "sua roupa está pronta" chegaram a ela, que ligava para quem tinha deixado algum recado e esperava os outros aparecerem.

Nos números do aplicativo, está tudo bem. Nos do painel também: 61 pedidos completos, todos com telefone.

### Três jeitos de ser justo com a mesma fila
Alzira explica a ordem da fila sem maldade: "a gente atende primeiro o que alcança mais gente". Custódio responde: "quem usa o painel não tem outra porta". Os dois estão falando de justiça.

O psicólogo Morton Deutsch deu nome a essa divergência em 1975. Dividir conforme a contribuição, dividir por igual e dividir conforme a necessidade são critérios diferentes, e as condições do grupo favorecem um ou outro [@deutsch1975]. É um trabalho de teoria, com hipóteses, e dele lemos o resumo. Ele não diz qual critério é o certo aqui. Ajuda a perceber que a discussão sobre campos em comum era, por baixo, outra discussão.

Ponha os três na fila de revisão. Pela **contribuição**, o painel traz 14% dos pedidos e teria um dia de revisão a cada sete, o que já seria melhor do que hoje. Por **igualdade**, as duas equipes se alternam. Por **necessidade**, passa na frente o que impede alguém de ser atendido, venha de que tela vier.

### O que cada um pagou
Custódio queria um servidor só dele. Fez a conta do plantão e recuou: com duas pessoas, cada uma ficaria de sobreaviso 26 semanas por ano. Alzira queria manter tudo como estava, e não conseguiu explicar os 61 avisos.

Ficou um servidor, com uma pasta do painel. Custódio publica o que está nela sem pedir licença, e a exigência do telefone sai na mesma semana. O que é comum continua com revisão das duas equipes, pela regra da necessidade primeiro. Em troca, o painel entra no plantão. Com sete pessoas na escala, são cerca de sete semanas por ano para cada uma; as cinco do aplicativo faziam dez.

Alzira cede uma garantia: um erro da pasta vizinha pode derrubar o aplicativo dela. Custódio e a colega perdem noites que eram deles, e vão precisar de um mês de treino antes da primeira. Combinam o sinal de que não deu certo: duas quedas do aplicativo causadas pelo painel em um trimestre, e separam os servidores.

::: exercicio Escreva a regra antes do próximo pedido
Duas equipes dividem uma fila de revisão, e nenhuma sabe o que vai pedir na semana que vem. Escreva a regra de ordem, em até quatro frases, de modo que você a aceitasse nos dois lugares.
:::
::: solucao
Uma versão: "Passa na frente a mudança sem a qual alguém não consegue ser atendido, e quem pede diz quem é essa pessoa e quantas são por semana. Entre as outras, as duas equipes se alternam. Nenhuma mudança espera mais de três dias úteis por revisão; passou disso, quem pediu chama as duas lideranças na mesma tarde. A lista e os dias de espera de cada tela ficam à vista, e a regra é revista em 1º de setembro."

**Correção, de 0 a 5.** Diz qual critério vem primeiro, e não "conforme a prioridade" (2). Exige prova curta de quem alega necessidade, para a exceção não virar atalho (1). Põe um teto de espera e o que acontece quando ele estoura (1). Mede a espera dos dois lados (1). Se a sua regra só funciona quando a outra equipe é menor do que a sua, releia-a trocando os nomes.
:::

**Um degrau acima.** Uma principal desconfia de medida que cada lado cita pela metade, e pergunta pela linha que ninguém leu. Donato, o diretor, pôs duas telas em um servidor "para economizar" e não disse quem decidiria a ordem. Todo mês ele parabeniza o aplicativo pelos 86%. Parte desse número vem de um painel que recusa quem não tem telefone. O investimento segue o canal que cresce, e o canal cresce porque o investimento o segue.

## O campo que a tela esconde e a resposta entrega
Um BFF preguiçoso repassa a resposta inteira do serviço e deixa a tela escolher. Funciona, e entrega à pessoa o que a tela não mostra. A OWASP, a organização que mantém a lista de riscos de segurança em APIs, trata disso no terceiro item da edição de 2023: uma API é vulnerável quando expõe propriedades sensíveis que aquela pessoa não deveria ler, e olhar a resposta costuma ser suficiente para achá-las [@owasp2023].

Na Boa Folha, `servico_pedido` poderia devolver o custo de compra do remédio e o telefone do entregador. O celular não mostra nenhum dos dois. Se o BFF repassar tudo, quem abrir as ferramentas do navegador lê.

Dois cuidados, em lugares diferentes:
- **No BFF, liste o que sai.** Monte a resposta campo a campo, como fazem as funções da primeira passada, em vez de copiar e apagar. O campo novo que o serviço criar amanhã fica de fora até alguém pedir.
- **No serviço, não confie no BFF.** O serviço precisa saber **para quem** é o dado, e não só qual servidor pediu. Se ele entrega tudo ao BFF e o BFF filtra, a permissão mora no BFF. Se houver três deles, mora em três lugares.

O segundo cuidado é o que separa os casos reais que vêm a seguir. Sobre o token e a sessão entre navegador e BFF, veja [aula:bff13].

## GraphQL dispensa o BFF?
A documentação da Microsoft diz que, com GraphQL, o mecanismo de consulta elimina a necessidade de uma camada BFF separada, já que o cliente pede os dados que quer [@msbff]. A afirmação está certa sobre metade do trabalho.

Comece pelo que foi medido. Gleison Brito, Thais Mombach e Marco Tulio Valente, da Universidade Federal de Minas Gerais, migraram sete programas que usavam APIs REST. O tamanho das respostas despencou: na mediana, de 93,5 campos para 5,5. Já o número de chamadas quase não mudou, de 29 para 24 [@brito2019, p. 1]. Quem adota GraphQL para **fazer menos viagens** pode se decepcionar. Quem adota para **trazer menos campos** encontra o que procura.

O esforço também foi medido. Em um experimento controlado com 22 estudantes, a mediana para escrever uma consulta foi de 6 minutos em GraphQL e 9 em REST. O ganho se concentrou nas consultas com muitos parâmetros [@brito2020, p. 1-2]. São estudantes, em uma API só, a do GitHub.

A conta que chega depois é a do servidor. Quando o cliente escreve a consulta, ele também escolhe quanto trabalho dá. Alan Cha e colegas lembram que uma consulta curta pode pedir uma quantidade enorme de dados, e propõem calcular o custo antes de executar [@cha2020]. Um BFF tem custo previsível: as perguntas são as que o time escreveu.

A revisão de Antonio Quiña-Mera e colegas, com 84 estudos primários, conclui que a adoção cresce e que falta quantidade e rigor na evidência colhida em empresas [@quina2023]. Portanto, desconfie de números fortes dos dois lados.

E o frete? Um esquema GraphQL responde quais campos existem. Alguém ainda escreve a função que calcula `frete`. Se ela ficar na camada GraphQL, a regra saiu de vários BFFs e foi para um só. É melhor do que antes, e ainda é a borda. A Zalando percebeu isso e adotou como princípio que a camada não tem regra de negócio [@zalando2021]. **A tecnologia de consulta decide como os campos são escolhidos. A pergunta desta aula é quem calcula o valor deles.**

# quebre
## A etiqueta e o caixa: o desencontro mais antigo do comércio
Antes de haver aplicativo, a mesma loja já tinha dois canais com o mesmo preço copiado: a etiqueta na prateleira e o caixa. Vale olhar para ele, porque alguém mediu.

Richard Clodfelter reuniu quatro anos de relatórios de fiscais de pesos e medidas de nove estados americanos, em lojas que usavam leitor de código de barras. Em 3,86% das conferências o preço cobrado não era o anunciado. O erro ia para os dois lados: 2,21% a menos e 1,65% a mais. E caiu ao longo dos quatro anos [@clodfelter2004]. Lemos o resumo.

Dois detalhes ajudam quem tem BFFs. O primeiro: o erro quase simétrico combina com descuido de atualização, e não com intenção. Esta leitura é da aula. O segundo: ele diminuiu enquanto havia fiscais olhando. Uma cópia que ninguém confere não tem motivo para melhorar.

Quem pesquisa serviços deu um nome ao que se perde. Rui Sousa e Chris Voss argumentam que a qualidade de um serviço com vários canais não é a soma da qualidade de cada um. Existe um componente próprio, a **qualidade de integração**, formada em todos os contatos da pessoa com a empresa [@sousa2006]. O aplicativo pode ser ótimo, o balcão pode ser ótimo, e a experiência ser ruim porque os dois não se conhecem. Nenhum time de tela mede isso. Os dois painéis estão verdes.

## SoundCloud: do padrão inventado ao padrão corrigido
A empresa que deu nome ao BFF publicou em 2021 três textos sobre o que veio depois. São o relato mais útil que achamos, porque quem conta tem todo motivo para defender o padrão e, ainda assim, o critica.

**O ponto de partida.** Dezenas de BFFs, centenas de milhões de pedidos por hora. Cada tipo de cliente com a sua API, e várias publicações por dia [@soundcloud2021a].

**O que deu errado.** As entidades centrais, faixa e playlist, foram divididas em vários microsserviços pequenos. Nenhum deles sabia sozinho se uma pessoa podia ouvir uma faixa. A decisão só podia ser tomada onde as partes se encontravam, e esse lugar era o BFF. Com poucos BFFs e uma regra curta, ninguém se preocupou. A regra cresceu, os BFFs também, e as implementações começaram a divergir [@soundcloud2021a]. O pior cenário tinha nome: vazar para o público faixas privadas ou ainda não lançadas [@soundcloud2021b].

Repare na sequência. Ninguém decidiu pôr autorização no BFF. **Ela foi empurrada para lá quando os serviços ficaram pequenos demais para responder à pergunta inteira.** O defeito apareceu na borda, e a causa estava embaixo.

**O conserto.** Uma camada nova entre os BFFs e os serviços pequenos. Cada entidade central ganhou um serviço que junta as partes, aplica a autorização e devolve o conjunto. O de faixas começou em 2019. Quando chegou a vez das playlists, em 2020, a equipe tinha duas saídas: copiar a lógica de outro BFF para o novo, ou criar o serviço. Criou o serviço [@soundcloud2021b].

**O preço.** Mais um serviço para publicar e atender, e mais uma viagem de rede em cada pedido. A migração dos BFFs demorou mais do que escrever o serviço: foram mais de 50 endereços, um por um, com as respostas antiga e nova comparadas lado a lado [@soundcloud2021b].

**O efeito colateral.** O serviço novo passou a buscar tudo para todos, e os BFFs não precisavam de tudo. A resposta foi deixar cada um dizer que parte quer. Depois, a mesma faixa passou a servir a dois negócios, o de quem ouve e o de quem publica música. A equipe preferiu um serviço para cada domínio e escreveu que aceita certa duplicação em troca de autonomia [@soundcloud2021c].

```svg alt="Quatro fases de cima para baixo: uma API para todos, os times esperam; um BFF por tela, a regra diverge; um serviço por entidade, busca demais; um serviço por negócio, alguma repetição" legenda="Cada quadrado é um lugar onde a decisão mora. O número de lugares vai e volta; o critério da divisão muda de tela para negócio. Desenho da aula, a partir dos três relatos da empresa."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="51" y="25" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="35" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Uma API para todos</text><text x="134" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">os times esperam</text><path d="M66 60V83" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 92l-7 -12h14z" fill="#a9b7c6"/><rect x="17" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="51" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="85" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="113" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Um BFF por tela</text><text x="134" y="134" font-size="15" text-anchor="start" fill="#fb8b8b">a regra diverge</text><path d="M66 138V161" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 170l-7 -12h14z" fill="#a9b7c6"/><rect x="51" y="181" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="191" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Um serviço por entidade</text><text x="134" y="212" font-size="15" text-anchor="start" fill="#facc15">busca demais</text><path d="M66 216V239" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 248l-7 -12h14z" fill="#a9b7c6"/><rect x="34" y="259" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="68" y="259" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="269" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Um serviço por negócio</text><text x="134" y="290" font-size="15" text-anchor="start" fill="#34d399">alguma repetição</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M66 58V260"/></circle></svg>
```

O desenho é um pêndulo. Um lugar só trava os times. Muitos lugares divergem. Um lugar só, de novo, trava. Muitos, agora separados por **negócio** e não por tela. O que melhora a cada volta é o critério da separação.

::: limite O que esses textos não provam
São relatos da própria empresa. Não trazem quantos desencontros havia antes, nem quantos restaram. O sucesso é declarado na forma de "bem recebido". Servem para entender o mecanismo, e não para prever o ganho na sua casa.
:::

## Zalando: a mesma doença, outro remédio
A Zalando, loja europeia de moda, adotou microsserviços em 2015 e criou muitos BFFs, vários deles por página: detalhe do produto na web, lista de desejos na web, lista de desejos no aplicativo. O texto da empresa lista o resultado: esforço repetido, segurança tratada em pedaços e experiência diferente em cada plataforma. O exemplo é um prazo de entrega de 5 a 9 de fevereiro no aplicativo e de 1 a 3 de fevereiro no computador, para o mesmo artigo. Quem assina o texto avisa que o exemplo é hipotético, e que defeitos desse tipo aconteceram [@zalando2021].

O remédio foi o inverso do BFF por tela: **um** servidor GraphQL para todas as telas, em produção desde o fim de 2018. Em fevereiro de 2021, ele atendia mais de 80% dos casos da web e 50% dos do aplicativo, com mais de 12 domínios em um repositório compartilhado [@zalando2021].

A empresa também conta o que passou a vigiar. Uma peça que todos usam pode virar um componente grande demais, e a queda dela atinge todo mundo. Contra o segundo risco, a mesma aplicação é publicada em separado para a web e para o aplicativo [@zalando2021]. Olhe de novo: um código, duas publicações. A separação por experiência voltou, no lugar em que ela protege.

| | SoundCloud | Zalando |
|---|---|---|
| Sintoma | Autorização divergente entre BFFs | Regra e prazo divergentes entre BFFs |
| O que ficou na borda | Vários BFFs, mais finos | Um servidor de consulta |
| Onde foi parar a regra | Serviço por entidade, depois por domínio | Serviços dos domínios; a camada comum não tem regra |
| Quem altera a borda | Todos contribuem, um grupo revisa | Mais de 150 pessoas, com princípios de contribuição |
| Risco novo declarado | Serviço que busca demais | Componente grande demais |

As duas discordam sobre **quantos** servidores de borda ter. Concordam sobre a regra: ela desceu. Quando duas empresas chegam ao mesmo ponto por caminhos opostos, o ponto merece mais confiança do que qualquer um dos caminhos. A escolha entre um e vários depende de quanto as telas diferem e de quem consegue cuidar de uma peça compartilhada.

## Copiar código é tão ruim assim?
Newman diz que fica relativamente tranquilo com código repetido **entre** serviços, porque o remédio, extrair o comum, costuma amarrar os serviços uns aos outros. A regra de bolso dele é extrair na terceira vez [@newman2015]. A pesquisa sobre cópias de código tem dois lados, e os dois ajudam.

**O lado do perigo.** Elmar Juergens e colegas examinaram cinco sistemas, três deles comerciais e um aberto, e conversaram com quem os mantinha. Metade dos grupos de cópias, 52%, tinha diferenças entre as cópias. Dessas diferenças, 28% não eram de propósito. E, entre as que não eram de propósito, **metade** era defeito [@juergens2009, p. 8].

**O lado da defesa.** Cory Kapser e Michael Godfrey classificaram cópias em dois programas abertos e julgaram boas até 71% delas, em uma das amostras. Em outra, 33% [@kapser2008, p. 35]. Eles descrevem um tipo de cópia que se parece com um BFF: a que serve de ponto de partida para algo que vai evoluir por conta própria [@kapser2008, p. 6]. O julgamento foi feito por uma pessoa só, um dos autores [@kapser2008, p. 39].

Os números parecem brigar e respondem a perguntas diferentes. O primeiro estudo pergunta o que acontece quando cópias **que deveriam ser iguais** se separam. O segundo pergunta se toda cópia deveria ser igual. Junte os dois e aparece a regra desta aula. A montagem da tela é uma cópia que nasceu para divergir. O frete é uma cópia que não pode.

Em microsserviços, a evidência é menor. Ran Mo e colegas examinaram oito projetos e encontraram cópias dentro de serviços e **entre** serviços, com mudanças feitas em conjunto [@mo2021]. Lemos o resumo. A discussão geral sobre extrair cedo ou tarde está em [aula:abstracao].

## O que a lei brasileira diz quando os canais discordam
Para a Boa Folha, o desencontro não é só constrangimento.

A Lei nº 10.962, de 2004, trata das formas de afixar preço. O artigo 5º diz que, havendo divergência de preços para o mesmo produto entre os sistemas de informação de preços usados pelo estabelecimento, o consumidor paga o menor [@lei10962, art. 5º]. O Código de Defesa do Consumidor diz que a informação suficientemente precisa, veiculada por qualquer meio, obriga quem a veicula e integra o contrato [@cdc1990, art. 30]. Se o fornecedor se recusa a cumprir, o consumidor pode exigir o cumprimento [@cdc1990, art. 35].

Traduzindo para engenharia: **quando dois canais discordam, o mais barato tende a valer.** O erro deixa de ser neutro. Todo desencontro custa para o lado da empresa, e isso muda a conta de quanto vale evitá-lo.

Há limite. Em 2020, a Terceira Turma do Superior Tribunal de Justiça julgou o caso de um casal que reservou passagens para Amsterdã por cerca de R\$ 1 mil, por falha no carregamento de preços. O tribunal entendeu que o erro era grosseiro, que nada havia sido cobrado e que o aviso veio em dois dias. As empresas não precisaram emitir os bilhetes. A indenização de R\$ 2 mil por danos morais, fixada antes, foi mantida [@stj2020]. Um frete de 12 cobrado a mais não tem a cara de um erro grosseiro.

Um cuidado de leitura: a lei de 2004 fala de sistemas usados **pelo estabelecimento**. Se ela alcança a diferença entre o aplicativo e o balcão da mesma rede, ou se vale para o frete, que não é o preço do produto, é pergunta para quem advoga. Esta aula não é aconselhamento jurídico. A pergunta chega mais bem feita quando você já sabe em quantos lugares o preço é calculado.

## Quando a diferença é de propósito, alguém fica de fora
"5% de desconto no aplicativo" é uma regra do canal, legítima e comum. A arquitetura correta a põe no serviço, com o canal como dado de entrada. Isso resolve a coerência. Não responde quem perde.

O Cetic.br, que pesquisa o uso da internet no Brasil, publicou em dezembro de 2025 que 65% das pessoas usuárias de internet acessam só pelo celular. Entre quem tem renda familiar de até um salário mínimo, são 85%. Acima de dez salários, 21% [@cetic2025]. Se a versão completa do serviço existe na web e a do celular é a reduzida, quem recebe menos é quem tem menos. Se o desconto é do aplicativo e a pessoa compra no balcão porque não usa celular, ela paga mais pelo mesmo remédio.

O BFF torna essa desigualdade fácil de construir sem ninguém notar. Cada time escolhe os campos da própria tela, e "não cabe" vira decisão de um time só. Três perguntas para a revisão:
1. Que informação ou direito existe em um canal e falta no outro? Quem decidiu?
2. O aviso de risco, a letra legível e o caminho para reclamar estão em todos?
3. Quem usa leitor de tela ou o totem recebe a mesma oferta?

Os princípios do W3C de 2003 já tratavam do caso em que o aparelho não dá conta: se a experiência não pode ser oferecida ali, a pessoa deve receber uma mensagem que explique [@w3cdi2003, princípio 4]. Uma tela que omite um direito em silêncio é pior do que uma tela limitada que avisa.

Um serviço que devolve `pode` e `avisos` ajuda aqui também. O time da tela pode mudar a forma do aviso. Não pode esquecer que ele existe.

## Quem atende o BFF às três da manhã
"O time da tela cuida do próprio BFF" é a frase que dá sentido ao padrão. Ela também é uma promessa sobre pessoas, e promessas assim merecem exame.

A dissertação de mestrado de Richard Trebichavský, defendida na Universidade de Aalborg, na Dinamarca, faz a objeção com clareza. Quem se especializou em telas usa outras linguagens e outras ferramentas. Não se deve esperar muito da qualidade do código de servidor de quem tem pouca experiência com ele, e um laço que chama serviços sem parar pode esgotar os recursos de todos. A saída sugerida é o time de servidores oferecer uma biblioteca que já resolva autenticação e registro [@trebichavsky2021, p. 45]. É um argumento, e não uma medição: o trabalho não comparou times.

Duas respostas são possíveis. A primeira é que a objeção descreve um treino que falta, e não um limite das pessoas. Quem escreve um aplicativo de celular já lida com rede ruim, versões antigas em uso e estado que muda no meio. O que costuma faltar é o plantão, o alarme e o costume de pôr limite nas chamadas. A segunda resposta é a da SoundCloud: qualquer time contribui, e um grupo central revisa [@soundcloud2021a]. Ela protege a qualidade e devolve um pouco da fila que o BFF veio eliminar.

A outra discussão é sobre **o que** mora ali. Autenticação, limite de pedidos e registro ficam dentro do BFF ou em uma camada antes dele?

| Quem | Posição | Argumento |
|---|---|---|
| Sam Newman, 2015 | Dividido | Uma camada antes evita repetir, e acrescenta demora e mais uma peça para montar em teste [@newman2015] |
| SoundCloud, 2021 | Dentro, por biblioteca | Cada BFF é uma porta de entrada completa, e uma falha não derruba as outras [@soundcloud2021a] |
| Pascal Vahldiek, 2022 | Dentro | Descreve o BFF com as mesmas funções de um gateway, separado por tipo de cliente [@vahldiek2022, p. 24-25] |
| Microsoft, lida em 2026 | Fora | O BFF trata só do que é específico da interface [@msbff] |

As posições não se contradizem tanto quanto parece. Newman e a Microsoft pensam em quem tem um gateway para usar. A SoundCloud tem dezenas de BFFs, uma plataforma própria e atualização quase automática da biblioteca. Sem essa atualização, a mesma escolha deixaria versões diferentes de uma verificação de segurança no ar. **A pergunta que decide é quanto tempo a sua empresa leva para trocar uma biblioteca em todos os BFFs.** Se são horas, dentro funciona. Se são meses, ponha antes.

A dissertação de Vahldiek, feita na Universidade de Erlangen-Nuremberg, traz também uma observação do lado oposto. Em uma das duas entrevistas do estudo de caso, em uma empresa só, a pessoa explica por que manteve a interface em uma peça: havia um time, e dividir em vários projetos custaria mais do que renderia [@vahldiek2022, p. 15]. A frase fala de interface, e não de BFF. A leitura desta aula é que o raciocínio vale igual: servidores separados para um time só são separação sem ninguém do outro lado.

## O BFF que quer fazer tudo pela tela
A SoundCloud registra uma tentação vizinha. Já que o BFF é a metade de trás do cliente, por que não empurrar para lá o trabalho pesado? Um exemplo deles é a paginação: em vez de a tela pedir página por página, o BFF busca todas e devolve a coleção inteira. Em casos pequenos, fica mais rápido. Em coleções grandes, vieram tempos esgotados e rajadas de pedidos capazes de derrubar o sistema [@soundcloud2021a].

A conta é direta. Uma coleção de 5.000 itens, em páginas de 50, são 100 chamadas. Se a tela pede por página, elas acontecem conforme a pessoa rola, e a maioria nunca acontece. Se o BFF pede tudo, cada abertura de tela vira 100 chamadas em um instante. Com 200 pessoas abrindo a tela no mesmo segundo, são 20 mil.

**O BFF barateia a viagem do cliente. Não barateia o trabalho de quem está atrás.** E, como fica perto dos serviços e longe da pessoa, consegue disparar pedidos muito mais depressa do que qualquer celular. Um BFF precisa de teto de itens, de prazo e de limite de pedidos simultâneos. Os mecanismos estão em [aula:breaker].

## Quando não criar um BFF
- **Há uma tela só.** O serviço responde no formato dela. A dissertação de Lund não viu ganho de tempo quando a tela fazia um pedido só [@alkhodary2022, p. 48].
- **As telas pedem quase o mesmo.** A documentação da Microsoft lista os dois primeiros casos entre aqueles em que o padrão pode não servir [@msbff].
- **O time da tela não vai operar o servidor.** Sem alguém de plantão, o BFF vira peça de outro time. A fila que se queria evitar volta.
- **O motivo é permissão, limite ou registro.** É trabalho do gateway.
- **O serviço é que está devolvendo pouco.** Peça o campo antes de criar um servidor para deduzi-lo.

Holger Harms, Collin Rogowski e Luigi Lo Iacono compararam, em 2017, formas de ligar telas a microsserviços, com protótipos da mesma aplicação avaliados por um modelo de qualidade. O resultado publicado é um guia de escolha, e não um vencedor [@harms2017]. Lemos o resumo. É o tipo de resposta que combina com o assunto.

# agora
## Exercícios
::: exercicio 1. Ponha na gaveta
Classifique cada decisão da Boa Folha como regra comum, regra do canal ou apresentação, e diga onde ela mora: (a) mostrar o preço por comprimido ao lado do preço da caixa; (b) limitar a três caixas a venda de um remédio controlado; (c) permitir retirada na loja só para pedidos feitos até as 18h; (d) no aplicativo, permitir repetir a última compra com um toque; (e) arredondar para cima, na tela do totem, o tempo de espera estimado.
:::
::: solucao
**(a)** O cálculo é regra comum: se o balcão disser outro valor por comprimido, há reclamação justa. Mostrar ou não é apresentação. O serviço devolve o número. Em certos produtos a informação é exigida por lei, e aí nem mostrar é livre. **(b)** Regra comum, e de segurança. Mora no serviço, que recusa o pedido mesmo que a tela falhe. **(c)** Regra comum. A tela pode esconder a opção às 18h01, e o serviço decide pelo relógio dele. **(d)** O botão é apresentação. A compra que ele dispara passa por todas as regras de novo: preço atual, receita, limite. Repetir não quer dizer reaproveitar a resposta antiga. **(e)** Depende da consequência. Se é gentileza, apresentação. Se alguém decide ir embora ou tomar um remédio com base no número, o critério de arredondar é comum. Em (a) e (d), a mesma funcionalidade tem uma parte em cada gaveta. É o caso normal.
:::

::: exercicio 2. A conta da viagem
Uma tela do aplicativo faz três chamadas em sequência. A ida e volta do celular é de 80 ms. Cada serviço demora 30 ms. Dentro da rede, a ida e volta é de 2 ms, e o BFF gasta 6 ms montando a resposta. (a) Compare os dois caminhos. (b) Um colega propõe não criar o BFF e disparar as três chamadas juntas. Quanto tempo leva, e quando isso é possível? (c) Qual é a menor rede em que o BFF ganha da versão em sequência?
:::
::: solucao
**(a)** Direto: $3 \times (80 + 30) = 330$ ms. Com BFF: $80 + 6 + 3 \times (2 + 30) = 182$ ms. **(b)** Juntas, são uma etapa: $80 + 30 = 110$ ms, melhor do que o BFF em sequência. Só é possível se nenhuma chamada precisar da resposta de outra. Vale tentar antes de criar um servidor. Se o BFF também disparar as três juntas, gasta $80 + 6 + 2 + 30 = 118$ ms: 8 a mais do que o celular sozinho, em troca de menos campos e menos conexões. **(c)** Pela desigualdade, $(3 - 1) R > 6 + 3 \times 2$, logo $R > 6$ ms. Em sequência, o BFF ganha em quase qualquer rede móvel.
:::

::: exercicio 3. Leia o desencontro
Um cliente mostra duas telas do mesmo pedido. O aplicativo diz "Total 118,50" e o site, "Total 118,49". Dê três hipóteses compatíveis com o que esta aula ensinou, e diga que dado confirma ou derruba cada uma.
:::
::: solucao
**Arredondamento em pontos diferentes.** Um arredonda por item, o outro na soma. Confirma-se recalculando os dois jeitos com os itens do pedido. Se nenhum der 118,49, caiu. **Versões da regra.** Os BFFs usam uma biblioteca em versões diferentes. Confirma-se pela versão publicada em cada um. **Momentos diferentes.** O preço ou o desconto mudou entre as duas leituras. Confirma-se pelo horário das telas e pelo registro de mudanças da regra. Uma diferença de um centavo favorece a primeira. É palpite, e não prova: comece pelo teste mais barato, que é recalcular.
:::

::: exercicio 4. Quebre o teorema
Dê um exemplo em que as duas condições do teorema valem, todos os canais mostram o mesmo `pagar`, e ainda assim a cliente é enganada pela diferença entre canais.
:::
::: solucao
O teorema fala de um campo. Suponha que o serviço devolva `pagar: 92,00` e `avisos: ["preço válido só para retirada"]`. Os dois canais copiam `pagar`. O site mostra o aviso e o aplicativo o descarta, porque "não cabia". O número é igual, e a **promessa** é diferente. O conserto é ampliar o que tem de ser preservado: além de copiar `pagar`, nenhuma tela pode omitir um item de `avisos`. Isso dá um teste: para cada resposta com aviso, a tela montada contém algum texto ligado àquele código.
:::

::: exercicio 5. Mude de lugar sem parar a loja
Três BFFs calculam o frete, cada um do seu jeito. Escreva o plano para levar a regra ao serviço sem mudar preço de surpresa.
:::
::: solucao
1. **Ache a regra verdadeira.** Rode as três versões sobre todos os totais de uma faixa que inclua as fronteiras, e liste onde discordam. Cada discordância é uma pergunta para quem responde pelo preço, e não para quem programa. A resposta fica escrita.
2. **Publique o serviço** com a regra decidida e a versão dela na resposta. Ninguém usa ainda.
3. **Compare calado.** Cada BFF continua cobrando pelo jeito antigo, chama o serviço em paralelo e registra a diferença. A SoundCloud comparou as respostas antiga e nova endereço por endereço, e essa parte levou mais tempo do que escrever o serviço [@soundcloud2021b].
4. **Vire um BFF por vez**, começando pelo de menor movimento, com um jeito de voltar.
5. **Apague a regra antiga** no mesmo dia em que o último virar, e ligue o fiscal na esteira.
A etapa mais esquecida é a primeira. Sem ela, o serviço novo vira a quarta versão. O caminho geral de comparar em paralelo está em [aula:sombra].
:::

## Um caso de qualificação
::: exercicio 6. A rede de clínicas que não sabe se junta ou separa
A Vereda, rede fictícia de clínicas populares, tem quatro BFFs: aplicativo da paciente, site, recepção e totem. São 22 pessoas em três times: um cuida do aplicativo e do site, outro da recepção e do totem, e o terceiro, dos serviços. Em três meses:
- aplicativo e site mudaram juntos em 41 de 48 entregas e têm 88% dos campos em comum;
- recepção e totem mudaram juntos em 6 de 37 entregas e têm 35% em comum;
- a regra de remarcação ("até 24 horas antes, sem custo") existe nos quatro, e o totem aceita remarcar com 23 horas e 40 minutos, porque arredonda para hora cheia;
- o time dos serviços leva em média 12 dias para entregar um campo novo;
- o diretor propõe "um GraphQL para todos", citando uma empresa europeia;
- a plataforma tem uma pessoa e meia para cuidar de publicação e alarmes.

Recomende o que fazer nos próximos três meses, o que deixar para depois e o que mudaria a sua recomendação.
:::
::: solucao
Não há resposta única. Esta é uma defensável.

**Agora: tirar a regra de remarcação dos quatro.** É a única coisa urgente. O totem dá um direito que a recepção nega, e quem está no balcão ouve a reclamação. O serviço passa a devolver `pode_remarcar`, `custo` e `motivo`. Antes, alguém responsável pelo negócio decide se 23h40 vale. A resposta pode ser que o totem é que está certo.

**Agora: juntar aplicativo e site em um BFF.** Mudam juntos em 85% das entregas, têm quase os mesmos campos e o mesmo time. A separação só rende um plantão a mais. Publicar a mesma aplicação duas vezes, uma para cada canal, mantém o isolamento de falha se ele for necessário.

**Manter recepção e totem separados.** Mudam juntos em 16% das entregas, e a tarefa é outra. O mesmo time cuida dos dois, o que pesa a favor de juntar. A diferença de campos pesa mais.

**Tratar os 12 dias como causa.** Se um campo novo demora tanto, os times de tela vão deduzir o que falta dentro do BFF. A regra volta para lá em seis meses. Uma saída é deixar o time da tela propor a mudança no serviço, com revisão de quem é dono dele.

**Deixar o GraphQL para depois.** Ele escolheria campos, e o problema da Vereda é regra repetida. Uma peça única para todos também pede gente para cuidar, e há uma pessoa e meia. A empresa europeia tinha mais de 150 contribuidores treinados [@zalando2021].

**O que mudaria a recomendação:** o time do aplicativo e do site ser dividido em dois; o totem passar a ser usado por pacientes em casa; o serviço passar a responder em dois dias; surgir uma quinta tela com campos muito diferentes.

**Critérios de correção.** Separa regra de quantidade de servidores (2 pontos). Pede a decisão de negócio antes de escrever o código da remarcação (2). Usa os números de mudança conjunta, e não só os campos (1). Trata a demora do serviço como causa (2). Recusa ou aceita o GraphQL com argumento ligado aos dados do caso (1). Diz o que faria mudar de ideia (1). Lembra quem perde se nada for feito (1). Quem propõe quatro BFFs iguais ou um só para tudo pode tirar nota alta, desde que responda aos números contrários.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** BFFs com dono na equipe da tela acumulam menos regra comum do que BFFs mantidos por um time central?

**Por que vale.** Os relatos dizem que a regra foi parar na borda porque os serviços eram pequenos. Outra explicação possível é a demora do time dos serviços. Não encontramos nesta busca um estudo que compare as duas.

**Método.** Em uma empresa com ao menos seis BFFs, liste as decisões de cada um e classifique com as três gavetas. Duas pessoas classificam sem conversar, e você relata a concordância entre elas. Para cada BFF, anote quem é dono, quantos serviços ele chama e a mediana de dias que um campo novo leva. Compare as contagens por mil linhas.

**Dado.** Código e histórico de mudanças. Uma hora de conversa por time.

**Ameaças.** Seis casos não sustentam teste estatístico: trate como estudo de caso. BFFs mais velhos têm mais regra por serem velhos, então registre a idade. Quem classifica conhece os times e pode proteger o próprio: troque os avaliadores. E uma empresa é uma empresa.

# lembrar
## O que está firme e o que é aposta
**Demonstrado nesta aula.** Com um dono, a mesma leitura e telas que copiam sem alterar, os canais mostram o mesmo valor. Uma tela de uma etapa não fica mais rápida com BFF. Com mais de uma cópia, há chance de desencontro a cada mudança.

**Medido por outras pessoas, com alcance limitado.** Cópias de código divergem com frequência, e uma parte das divergências sem intenção é defeito [@juergens2009]. Valores de fronteira acham mais erros do que valores típicos [@reid1997]. Em um caso, o BFF derrubou a latência de uma tela com muitas chamadas [@alkhodary2022]. Pedir só os campos necessários encolhe muito a resposta [@brito2019].

**Relatado por empresas, sem medida de antes e depois.** Que tirar a regra dos BFFs melhorou a vida dos times na SoundCloud. Que um servidor só melhorou a coerência na Zalando.

**Aposta.** Que ter BFF aumenta a autonomia. É o motivo principal da adoção e aparece em todos os relatos. Não encontramos nesta busca um estudo que meça o tempo de espera antes e depois. A própria SoundCloud chama de ilusão a ideia de autonomia completa para quem faz a tela, porque o BFF fica no encontro de dois mundos [@soundcloud2021a].

## O debate que continua
**Um ou vários?** Newman e a primeira SoundCloud: um por experiência. A Zalando e quem defende um grafo único: um para todos, sem regra dentro. O que decide não é gosto. É quanto as telas diferem e quantas pessoas conseguem cuidar de uma peça comum. Com poucas telas parecidas, os dois lados recomendam a mesma coisa sem perceber.

**O BFF é API ou é aplicativo?** Se é aplicativo, documentar e versionar para terceiros é desperdício. Se é API, alguém de fora vai usá-la. O perigo mora no meio: o BFF interno que um parceiro começou a chamar e que já não pode mudar com a tela.

**Com agentes de software usando os sistemas, cada um é uma experiência nova?** Um programa que compra em nome de uma pessoa não precisa de tela, e precisa de tudo o que a tela dizia em imagem: o aviso, o prazo, o motivo da recusa. A nossa aposta é que serviços que devolvem `pode`, `motivo` e `avisos` estarão mais preparados do que os que devolvem números soltos. É opinião da aula, sem estudo por trás.

## Problemas em aberto
::: aberto Quanto custa o desencontro
A revisão sobre GraphQL pede mais estudos em empresas, com mais rigor [@quina2023]. O mesmo vale para a coerência entre canais. **Pergunta:** que fração dos chamados de atendimento nasce de dois canais dizendo coisas diferentes? **Método:** classificar seis meses de chamados, com dois avaliadores. **Ameaça:** quem percebe a diferença e paga calado não abre chamado, então o número é um piso.
:::
::: aberto Achar a regra copiada quando o código é diferente
As cópias entre BFFs raramente são textuais: linguagens diferentes, nomes diferentes. Amr Abdelfattah e colegas tratam a busca por comportamento repetido em microsserviços como um problema com poucas soluções dedicadas [@abdelfattah2023, p. 1-2]. **Pergunta:** comparar respostas, em vez de código, acha mais regras repetidas? **Método:** gerar pedidos, enviá-los a dois BFFs e procurar campos que variam juntos. **Ameaça:** dois campos podem concordar por acaso em toda a amostra.
:::

## Na segunda-feira
1. Escolha **uma** regra que envolva dinheiro ou permissão. Procure em quantos lugares ela está escrita.
2. Se forem dois ou mais, rode as versões lado a lado, com os valores da fronteira. Anote onde discordam.
3. Leve as discordâncias a quem responde pelo negócio. Saia com uma frase sem ambiguidade: "a partir de 100, inclusive, sem contar o frete".
4. Peça ao serviço o resultado **e** o motivo.
5. Tire da tela a última conta que envolve dinheiro, mesmo que seja uma soma.
6. Escreva na descrição do BFF: de quem é, que experiência atende e o que não pode morar ali.

## O que faria esta aula mudar de opinião
Um estudo com várias empresas que mostrasse BFFs cheios de regra, com donos claros e testes comuns, sem mais desencontros do que os outros. Aí o problema seria a falta de conferência, e não o lugar. Também mudaria se uma forma barata de provar que duas implementações respondem igual virasse rotina na esteira. Copiar deixaria de ser arriscado, e a autonomia ganharia o argumento. Por enquanto, a cópia que ninguém compara continua sendo o caminho mais curto para cobrar 112 de quem deve 100.
