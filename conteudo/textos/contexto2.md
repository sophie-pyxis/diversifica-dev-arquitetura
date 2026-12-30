# ideia
## Dois mapas do mesmo lugar
Um mapa de relevo mostra o terreno. Um mapa de municípios mostra quem governa cada pedaço. Os dois falam do mesmo chão, e ninguém espera que as linhas coincidam sempre. Subdomínio e contexto delimitado têm essa relação.

::: definicao Subdomínio e contexto delimitado
**Subdomínio** é uma parte do problema que uma organização resolve, exista ou não um programa para ela. **Contexto delimitado** é o trecho em que um modelo está definido e vale, em geral um subsistema ou o trabalho de um time [@evans2015, p. 28].
:::

A diferença tem uma consequência que ajuda a testar cada decisão. Subdomínio você *descobre*, conversando com quem trabalha. Contexto você *decide*, e pode mudar [@khononov2021, p. 39-41]. Se a frase começa com "o negócio tem", fala de subdomínio. Se começa com "nós vamos", fala de contexto.

Eric Evans dá nome a duas das três categorias que se usam hoje. O **núcleo** é o que dá valor ao sistema; deve ser pequeno, e o talento mais forte da casa vai para ele [@evans2015, p. 40]. O **genérico** é a parte coesa que não é a razão do projeto; pode vir pronta, e quem trabalha no núcleo não deve ser deslocado para ela [@evans2015, p. 41]. O **apoio** é o que sobra entre os dois. Stefan Kapferer e Olaf Zimmermann, ao transformarem o vocabulário em um modelo formal, registram as três: núcleo, apoio e genérico. E escrevem a relação que mais causa confusão: um contexto pode implementar *partes de um ou de vários* subdomínios [@kapferer2020, p. 301].

Vlad Khononov acrescenta uma régua que as definições acima não trazem: a complexidade. Para ele, núcleo e genérico são difíceis, e o apoio tem pouca regra, quase só cadastro e conferência de entrada [@khononov2021, p. 6-8]. A escala de ciclistas desta aula não cabe aí: não diferencia ninguém e tem regras trabalhosas. A régua transforma o incômodo em pergunta. Se a complicação do apoio traz lucro, ele está virando núcleo. Se não traz, é complicação que a empresa criou sem precisar [@khononov2021, p. 171]. A aula acrescenta uma terceira resposta: a regra pode vir de fora, como uma lei ou um acordo de trabalho. Por isso classificamos pelo que diferencia, e usamos a complexidade como alarme.

## O argumento de Evans é sobre gente, e não sobre módulos
O conselho de investir no núcleo costuma ser repetido como regra de orçamento. O texto original traz um diagnóstico mais fino. Pessoas muito habilidosas são raras e tendem a ir para a infraestrutura técnica ou para problemas bem delimitados, que dá para entender sem conhecer o negócio [@evans2015, p. 40]. Ou seja, sem uma decisão explícita, o talento escorre para longe do núcleo.

A razão para manter essas pessoas fora do genérico também é humana: elas aprenderiam pouco sobre o domínio ali [@evans2015, p. 41]. O núcleo é onde o time acumula conhecimento que ninguém vende. Trabalhar no genérico gasta tempo e *não acumula*.

## Alinhar é um alvo, e a matriz mostra a distância
Ponha os subdomínios nas linhas e os contextos nas colunas. Marque a célula quando o contexto trabalha naquele subdomínio.

```svg alt="Matriz com quatro subdomínios nas linhas e três contextos nas colunas. Rotas está marcada em sistema antigo e em portal. Entregas está em sistema antigo. Fatura está em cobrança. Escala não tem marca nenhuma" legenda="Leia por linha e depois por coluna. O núcleo é decidido em dois lugares, o sistema antigo cuida de dois assuntos, e a escala não tem lugar nenhum. Exemplo inventado para a aula."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="207" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">sistema</text><text x="207" y="44" font-size="15" fill="#6aaeff" text-anchor="middle">antigo</text><text x="277" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">portal</text><text x="347" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">cobrança</text><text x="164" y="87" font-size="15" fill="#facc15" text-anchor="end">rotas (núcleo)</text><rect x="176" y="62" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="207" cy="80" r="8" fill="#34d399"/><rect x="246" y="62" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="277" cy="80" r="8" fill="#34d399"/><rect x="316" y="62" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><text x="164" y="131" font-size="15" fill="#e6edf3" text-anchor="end">entregas</text><rect x="176" y="106" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="207" cy="124" r="8" fill="#34d399"/><rect x="246" y="106" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="106" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><text x="164" y="175" font-size="15" fill="#e6edf3" text-anchor="end">fatura</text><rect x="176" y="150" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="246" y="150" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="150" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="347" cy="168" r="8" fill="#34d399"/><text x="164" y="219" font-size="15" fill="#e6edf3" text-anchor="end">escala</text><rect x="176" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="246" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><path d="M12 106h152M12 150h152" stroke="none"/><rect x="170" y="190" width="214" height="44" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="258" font-size="15" fill="#fb8b8b" text-anchor="middle">escala: nenhum contexto cuida dela</text></svg>
```

Uma marca por linha e por coluna é o alinhamento completo. Os desvios têm nomes práticos:

| O que se vê | O que costuma significar | Pergunta a fazer |
|---|---|---|
| uma coluna com muitas marcas | um sistema antigo que faz de tudo | qual linha é núcleo, e está presa ali? |
| uma linha com muitas marcas | o mesmo assunto decidido em vários lugares | quem tem a palavra final? |
| uma linha sem marca | trabalho feito à mão ou em planilha | isso é escolha ou esquecimento? |
| uma coluna sem marca | software sem um assunto do negócio por trás | por que existe? |

A segunda situação merece cuidado. Dois contextos no mesmo subdomínio podem ser corretos, quando os sentidos diferem de fato. É a pergunta de [aula:linguagem].

## De onde vem a ideia de não fazer tudo em casa
A pergunta "fazer ou contratar?" é mais antiga que o software. A economia das organizações a trata com *custos de transação*: o que se gasta para combinar, medir e cobrar uma troca, além do que se paga pela coisa.

Richard Langlois resume a versão que mais serve a quem projeta sistemas, vinda do trabalho de Carliss Baldwin e Kim Clark. Produzir é uma rede de tarefas que passam material, energia e informação umas às outras. Uma passagem só vira transação quando atravessa a fronteira de um módulo, e aí precisa ser padronizada, contada e compensada. Quando isso custa caro, é melhor que a passagem aconteça do lado de dentro [@langlois2005, p. 17-18].

Troque "passagem" por "dado que o contexto precisa" e o critério vira prático. Mensagens têm uma passagem fina: destinatária, texto, recebido ou não. Dá para contratar. A montagem de rotas troca dezenas de fatos por minuto com o atendimento, a previsão do tempo e o humor do trânsito. Contratar isso exigiria padronizar justamente o que a cooperativa ainda está aprendendo. Essa leitura é da aula, e completa o critério do mercado: além de *existe pronto?*, pergunte *a passagem é fina?*

## Vizinhos que se confundem
**Capacidade de negócio** também descreve o que a organização faz, e serve à conversa com a diretoria. Está em [aula:capacidade]. **Módulo** e **microsserviço** são formas de construir um contexto, e um contexto pode viver em qualquer uma delas: veja [aula:modular] e [aula:micro]. Khononov é mais rígido: cada contexto deveria ser um serviço ou projeto próprio, e os módulos ficam para as divisas de dentro [@khononov2021, p. 41]. **Time** é quem cuida dele. O desenho dos times é assunto de [aula:conway] e [aula:topologies]. A relação entre dois contextos prontos está em [aula:mapa].

# imagine
A escola de samba acerta em separar *importante* de *distintivo*. Sem ônibus não há desfile, e ninguém dá nota ao ônibus. Muita discussão sobre classificação acaba quando alguém diz essa frase.

A comparação esconde duas coisas. A primeira é o tempo. O enredo é outro a cada ano por regra do carnaval. Em uma empresa, ninguém marca a data em que o que era núcleo virou comum, e o time continua polindo um diferencial que as concorrentes já compram pronto.

A segunda é a ligação. O ônibus alugado chega, leva e vai embora. Um produto contratado fica: manda dados, muda de versão, cobra por uso. Quem aluga o genérico ainda precisa construir e cuidar da porta por onde ele entra. Por isso as mensagens da cooperativa ficaram com 10 dias, e não com zero.

# preveja
## Classificar parece objetivo, e não é
As duas perguntas da aula têm cara de teste com gabarito. Evans avisa que não têm. Pessoas diferentes, no mesmo time, escolhem elementos um pouco diferentes quando apontam o núcleo, e *a mesma pessoa* muda de um dia para o outro [@evans2015, p. 43].

Dá para medir esse desencontro. Duas pessoas classificam as mesmas dez partes, separadas. Contar as respostas iguais engana, porque parte das coincidências é acaso. O **kappa de Cohen** desconta o acaso: 1 é acordo total, e 0 é o que se esperaria de quem responde sem olhar, mantendo as proporções de cada uma.

```python rodar
from collections import Counter

ana = "N N A A A G G G G N".split()
rui = "N A A A N G G G A N".split()

iguais = sum(a == r for a, r in zip(ana, rui)) / len(ana)
ca, cr = Counter(ana), Counter(rui)
acaso = sum(ca[t] * cr[t] for t in "NAG") / len(ana) ** 2
print("iguais:", iguais, " por acaso:", round(acaso, 2))
print("kappa:", round((iguais - acaso) / (1 - acaso), 2))
```

Os dados são inventados. Sete respostas iguais em dez soam bem, e o índice cai para 0,55. As três divergências estão entre núcleo e apoio ou entre apoio e genérico, isto é, nas vizinhas. É onde a conversa vale a pena.

## 60, 45 e 50 por cento da mesma coisa
O kappa mede quanto duas pessoas discordam. Ele não diz para que lado cada uma erra, e nesse assunto o lado costuma ser previsível: a gente acha mais importante aquilo de que cuida. A cena é composta e fictícia, com números inventados.

Uma empresa mantém 3.200 elevadores. Mirela, que responde pela arquitetura, precisa propor o que construir e o que comprar. Ela pergunta a três chefias, em separado: "de tudo o que faz um condomínio renovar conosco, quanto vem da sua parte?".

| Parte | Quem responde | Primeira resposta | Depois de escrever o que as outras duas fazem |
|---|---|---|---|
| diagnóstico a distância | Valter | 60% | 45% |
| contratos e cobrança | Celeste | 45% | 35% |
| estoque de peças | Horácio | 50% | 35% |
| **soma** | | **155%** | **115%** |

Ninguém exagerou de propósito. Juliana Schroeder, Eugene Caruso e Nicholas Epley encontraram o mesmo em autoras de artigos e em grupos de estudo: as parcelas que cada pessoa diz ter feito somam mais de 100%, e mais ainda em grupos maiores [@schroeder2016]. Lemos o resumo e a nota da universidade, em que algumas equipes de oito pessoas passaram de 140% [@chicagobooth2015]. A explicação dos autores é quase banal: vejo tudo o que eu fiz, e uma parte do que você fez. Pensar primeiro na contribuição alheia reduz o exagero. Foi o que Mirela pediu na segunda rodada. O estudo trata de trabalho feito em grupo, e a passagem para "que parte é o núcleo" é nossa.

### A etiqueta caiu em cima de seis pessoas
O mapa fica pronto. Diagnóstico: núcleo. Contratos: apoio. Estoque: **genérico, existe pronto**. Tecnicamente, dá para defender cada linha.

Horácio construiu o sistema de estoque há oito anos e chefia as seis pessoas que cuidam dele. A fronteira daquele contexto é também a da chefia dele. No slide, a palavra descreve um pedaço do problema. No corredor, em uma hora, ela quer dizer "vão mandar o pessoal do Horácio embora". Duas pessoas atualizam o currículo na mesma noite, e uma delas é a única que entende a ligação com o fornecedor.

Celeste sugere trocar a palavra. "Põe *estratégico de suporte* e pronto." A sala se acalmaria. O mapa deixaria de dizer o que precisa dizer, e a compra viria em seis meses, sem aviso.

### Uma conversa que mudou a linha, e não o tom
Mirela procura Horácio e começa pelo que não sabe: "o que o seu sistema decide que uma prateleira comprada não decidiria?". Ele não fala de prateleira. Fala da van.

Toda manhã, um cálculo escolhe que peças cada técnico leva. Em 71% dos chamados, a peça certa já estava na van, e o elevador voltou a andar na primeira visita. Antes disso, eram 48%. As cartas de renovação citam exatamente esse ponto.

A pergunta da aula, "clientes ficam por causa disto?", tem resposta com prova, e a resposta parte o sistema de Horácio em dois. **Escolher a carga da van** é núcleo. Contar parafusos na prateleira continua genérico. A primeira classificação estava errada porque seguiu o organograma: um chefe, uma caixa.

Isso não salva tudo, e fingir que salva seria crueldade. Duas das seis pessoas trabalham no cálculo da van. As outras quatro cuidam do que será comprado.

### Três perguntas que não cabem na mesma etiqueta
Mirela separa o que o slide tinha juntado:

1. **O que diferencia a empresa?** Ela responde, com evidência, e o mapa diz isso com todas as letras.
2. **O que se compra e quando?** A decisão é dela com Horácio, que conhece as armadilhas da troca.
3. **O que acontece com as pessoas?** Ela não responde, nem insinua. Leva a pergunta a quem pode, a diretora e a área de pessoas, e **não publica o mapa antes de haver resposta**.

A espera custa cinco semanas. Valter, que precisava da verba, reclama com razão. E a resposta que chega não é a dos sonhos: três das quatro pessoas vão conduzir a troca e depois passam para o diagnóstico, com formação paga; para a quarta, ainda não há lugar definido, e ela fica sabendo disso pela diretora, com data para uma nova conversa.

::: exercicio Antes da reunião
Você vai apresentar um mapa em que o sistema de uma colega aparece como "genérico". Ela não sabe. Você não tem poder sobre o emprego de ninguém. Escreva o que diz a ela, em até seis frases, na véspera.
:::
::: solucao
Uma versão: "Amanhã vou mostrar um mapa em que o controle de estoque aparece como genérico, e eu queria que você soubesse por mim. Genérico quer dizer que há produto pronto que faz isso; não mede a qualidade do que vocês fizeram. A minha recomendação é comprar no ano que vem. Você vê algo que o produto não faria e de que o cliente sentiria falta? Se houver, mudo a linha hoje. Sobre as pessoas da equipe, eu não decido e não sei; perguntei à diretora, e ela fala com vocês até quinta."

**Correção, de 0 a 5.** Conta antes, e por conta própria (1). Explica a palavra sem adoçá-la (1). Diz a recomendação, em vez de deixá-la ser adivinhada (1). Faz uma pergunta capaz de mudar o mapa (1). Separa o que sabe do que não sabe sobre as pessoas, com quem responde e quando (1). Prometer que "ninguém vai perder o emprego" zera o último ponto.
:::

**Um degrau acima.** Uma principal desconfia do mapa cujas caixas coincidem com as chefias, porque ele pode ter sido desenhado pelo organograma. A diretora desta empresa premiou o sistema de estoque três anos seguidos, e pediu o mapa "para saber onde investir" sem dizer o que seria de quem ficasse de fora. As duas mensagens chegaram às mesmas seis pessoas, e a segunda chegou por slide.

## Três palpites que costumam falhar
**"É crítico, então é núcleo."** Um estudo de caso publicado em 2026 acompanhou a escolha de um sistema de pagamentos entre países para uma autoridade monetária. O sistema era essencial à missão e *não* se destinava a diferenciar a organização. A análise estruturada recomendou comprar. O argumento da segurança, que no início parecia pedir construção própria, perdeu força quando ficou claro que as duas opções teriam de cumprir a mesma exigência [@misra2026, p. 6-7]. O caso é relatado por quem propõe a ferramenta de decisão e serve de ilustração, e não de prova.

**"Dá muito trabalho, então é núcleo."** A escala de ciclistas é a parte mais trabalhosa por regra e não traz uma cliente. Esforço mede dificuldade. O núcleo se mede pela falta que faria a quem escolhe você.

**"O que a gente gosta de fazer é núcleo."** É o escorregão que Evans descreve quando diz que o talento gravita para a infraestrutura. Uma pergunta ajuda: se uma concorrente copiasse exatamente essa parte amanhã, quem sairia perdendo?

# rodar
## O que os pesos 7, 2 e 1 supõem sem dizer
A equipe dividiu 100 dias na proporção dos pesos. Parece neutro. Há uma suposição escondida sobre o que cada dia a mais rende.

Suponha que uma parte com valor $v_i$, ao receber $x_i$ dias, renda $v_i x_i^{\beta}$, com $\beta$ entre 0 e 1. O expoente diz quanto o rendimento resiste ao cansaço: perto de 1, cada dia rende quase como o anterior; perto de 0, os primeiros dias trazem quase tudo.

::: teorema Divisão que mais rende
Com $T$ dias e rendimento total $\sum_i v_i x_i^{\beta}$, $0 < \beta < 1$, a melhor divisão é única e dá a cada parte uma fração proporcional a $v_i^{1/(1-\beta)}$.
:::

::: demonstracao
A soma é estritamente côncava, porque cada parcela é, e o conjunto das divisões possíveis é convexo e limitado. Logo existe um máximo, e ele é único. Nenhuma parte fica com zero, porque o ganho do primeiro instante, $v_i \beta x_i^{\beta-1}$, cresce sem limite quando $x_i$ se aproxima de zero.

No máximo, um pouco de tempo não pode render mais em outro lugar. Então todos os ganhos marginais são iguais a um mesmo número $\lambda$: $v_i \beta x_i^{\beta-1} = \lambda$. Isolando, $x_i = (\beta v_i/\lambda)^{1/(1-\beta)}$. O fator $(\beta/\lambda)^{1/(1-\beta)}$ é igual para todas as partes, e sobra a proporção $v_i^{1/(1-\beta)}$.
:::

```python rodar
def dividir(valores, beta, dias=100):
    # retorno de cada parte: valor * dias ** beta, com beta entre 0 e 1
    forca = {n: v ** (1 / (1 - beta)) for n, v in valores.items()}
    total = sum(forca.values())
    return {n: dias * f / total for n, f in forca.items()}


valores = {"rotas": 7, "escala": 2, "mensagens": 1}
print("beta   rotas  escala  mensagens")
for beta in (0.0001, 0.3, 0.5, 0.8):
    d = dividir(valores, beta)
    print(f"{beta:4.1f}  {d['rotas']:6.1f}  {d['escala']:6.1f}  {d['mensagens']:9.1f}")
print("se o valor das rotas for 5, e não 7, com beta 0.5:")
print("  rotas", round(dividir({"rotas": 5, "escala": 2, "mensagens": 1}, 0.5)["rotas"], 1))
```

```svg alt="Quatro barras de 100 dias. Com beta 0, rotas recebem 70 dias; com 0,3, 81; com 0,5, 91; com 0,8, quase todos os 100" legenda="Cada barra são os mesmos 100 dias. De cima para baixo, os dias rendem por mais tempo, e a melhor divisão se concentra nas rotas."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6">β: quanto cada dia a mais ainda rende</text><text x="50" y="65" font-size="16" fill="#e6edf3" text-anchor="end">0</text><rect x="62.0" y="44" width="182.0" height="30" fill="#facc15"/><rect x="244.0" y="44" width="52.0" height="30" fill="#6aaeff"/><rect x="296.0" y="44" width="26.0" height="30" fill="#94a3b8"/><text x="72" y="65" font-size="16" fill="#0f1419" font-weight="700">70</text><text x="50" y="107" font-size="16" fill="#e6edf3" text-anchor="end">0,3</text><rect x="62.0" y="86" width="211.6" height="30" fill="#facc15"/><rect x="273.6" y="86" width="35.4" height="30" fill="#6aaeff"/><rect x="309.0" y="86" width="13.0" height="30" fill="#94a3b8"/><text x="72" y="107" font-size="16" fill="#0f1419" font-weight="700">81</text><text x="50" y="149" font-size="16" fill="#e6edf3" text-anchor="end">0,5</text><rect x="62.0" y="128" width="235.8" height="30" fill="#facc15"/><rect x="297.8" y="128" width="19.2" height="30" fill="#6aaeff"/><rect x="317.1" y="128" width="4.9" height="30" fill="#94a3b8"/><text x="72" y="149" font-size="16" fill="#0f1419" font-weight="700">91</text><text x="50" y="191" font-size="16" fill="#e6edf3" text-anchor="end">0,8</text><rect x="62.0" y="170" width="259.5" height="30" fill="#facc15"/><text x="72" y="191" font-size="16" fill="#0f1419" font-weight="700">100</text><rect x="62" y="226" width="14" height="14" fill="#facc15"/><text x="82" y="239" font-size="15" fill="#e6edf3">rotas</text><rect x="170" y="226" width="14" height="14" fill="#6aaeff"/><text x="190" y="239" font-size="15" fill="#e6edf3">escala</text><rect x="270" y="226" width="14" height="14" fill="#94a3b8"/><text x="290" y="239" font-size="15" fill="#e6edf3">mensagens</text></svg>
```

Com $\beta$ perto de zero, o resultado é 70, 20 e 10. **Dividir na proporção do valor é a melhor escolha só quando os rendimentos caem muito rápido.** Se eles caem devagar, a conta manda concentrar bem mais. Com $\beta = 0{,}5$, o núcleo levaria 91 dias.

## O que fazer com um modelo que não se pode calibrar
Ninguém conhece o $\beta$ da própria empresa. O modelo serve para outras três coisas.

**Mostrar a direção do erro.** A divisão proporcional, que soa ousada para quem vinha dividindo por pedidos, é a mais *tímida* desta família. Erra-se mais por espalhar do que por concentrar, enquanto os pesos estiverem certos.

**Mostrar o que é robusto.** Trocar o valor das rotas de 7 para 5, com $\beta = 0{,}5$, muda a parte delas de 91 para 83 dias. A ordem não muda, e a decisão também não. Uma discussão longa entre 7 e 5 não paga o tempo que gasta.

**Mostrar o que ficou de fora.** O modelo trata as partes como independentes. A cooperativa sem mensagens para, por melhor que seja a rota. Partes essenciais têm um *mínimo* antes de qualquer proporção, e esse mínimo é o que os 10 dias das mensagens pagam. Um exercício adiante faz essa conta.

## Classificar na dúvida: qual dos dois erros dói mais
Às vezes ninguém sabe se uma parte é núcleo. Esperar a certeza também custa. Dá para decidir comparando os dois erros possíveis.

Se você constrói algo que era genérico, perde $W$: o tempo que um produto pronto teria poupado. Se você compra algo que era núcleo, perde $L$: o diferencial que não cresceu, mais o custo de sair do produto depois. Seja $q$ a chance de a parte ser núcleo. Construir perde em média $(1-q)\,W$, e comprar perde $q\,L$. Construir é melhor quando

$$ q > \frac{W}{W + L} $$

Se errar comprando custa quatro vezes mais que errar construindo, o limite é $1/5$: uma suspeita de 20% já justifica construir. Se comprar é reversível em poucas semanas, $L$ cai, o limite sobe, e o certo é comprar e aprender.

A fórmula muda a pergunta da reunião. Em vez de "é núcleo ou não é?", que ninguém sabe, pergunte **"quanto custa voltar atrás em cada caso?"**, que dá para estimar. E mostra um terceiro caminho: gastar pouco para reduzir $L$, mantendo o produto comprado atrás de uma tradução sua. A porta de saída faz parte da compra.

::: limite Forma funcional não é descoberta
A escolha de $v x^{\beta}$ é conveniente, e não medida. Outra curva daria outra divisão. O que se sustenta é qualitativo: a regra proporcional contém uma hipótese, e quem a usa deveria saber qual é.
:::

# linhas
## A primeira pergunta pede prova, e existe um jeito barato de consegui-la
"Clientes contam que ficaram por causa das rotas" é a primeira linha do caso porque é uma evidência de fora. Sem ela, a classificação vira votação. Mas há também uma evidência de dentro, que quase todo time já tem e não usa: o registro do próprio trabalho.

Christina Schimpfle, em uma dissertação na Universidade Técnica de Munique, acompanhou três equipes de uma seguradora grande. Cada história de usuário, que é um pedido pequeno descrito do ponto de vista de quem usa, foi ligada a um subdomínio. O resultado para 425 histórias [@schimpfle2017, p. 103]:

| Situação | Parte das histórias |
|---|---|
| cabe em um subdomínio, sem dúvida | cerca de 58% |
| é de desenho de tela ou técnica, sem assunto do negócio | cerca de 35% |
| toca mais de um subdomínio | cerca de 4% |
| não cabe em nenhum | cerca de 3% |

Tire as histórias técnicas e de tela, e perto de nove em cada dez das restantes couberam em um só subdomínio (58 de 65 pontos; a conta é desta aula). É um resultado animador para o mapa deles. As duas últimas linhas são as mais úteis: os 4% apontam fronteiras a revisar, e os 3% apontam um subdomínio que falta. De fato, um foi acrescentado e outro foi redefinido [@schimpfle2017, p. 103-104].

O preço também aparece. Quem decide sobre a organização gostou de ter os números. As pessoas dos times disseram que ainda não tinham tirado proveito deles [@schimpfle2017, p. 107]. E é um estudo em uma empresa, com três equipes e pouco tempo de acompanhamento [@schimpfle2017, p. 119].

::: experimento Meça o seu mapa em uma tarde
Pegue os últimos 50 pedidos concluídos do seu time. Ao lado de cada um, escreva um subdomínio, "técnico", "mais de um" ou "nenhum". Peça a outra pessoa que faça o mesmo, sem ver o seu, e calcule o kappa. Compare a fatia do núcleo com o que a estratégia diz.
:::

## Escrever o núcleo em uma página
A classificação que não é escrita se desfaz na primeira semana corrida. Evans propõe dois instrumentos baratos. O primeiro é a **declaração de visão do domínio**: cerca de uma página sobre o núcleo e o valor que ele traz, ignorando o que não distingue este modelo dos outros, escrita cedo e revista quando se aprende algo novo [@evans2015, p. 42]. O segundo é destacar no próprio material de trabalho quais elementos são do núcleo, porque quem precisa filtrar isso de cabeça gasta a atenção que faria falta no projeto [@evans2015, p. 43].

Um teste para a página, sugestão desta aula: troque o nome da organização pelo de uma concorrente. Se o texto continuar verdadeiro, ele descreve o setor, e não o núcleo. "Entregamos com rapidez e qualidade" não passa. "Juntamos entregas de clientes diferentes na mesma subida de morro, sem atrasar nenhuma" passa, e ainda diz ao time o que medir.

O núcleo também pode não ser software. Khononov avisa que a vantagem pode estar no trabalho das pessoas, e nesse caso o sistema que as ajuda não é núcleo [@khononov2021, p. 5-6]. Em uma escola de música, o que traz alunas é o jeito de ensinar. O programa que guarda partituras é apoio, e a página do núcleo fala de aula.

## Onde passar a linha: contar o que atravessa
A segunda metade da aula é a fronteira. Um bom contexto deixa dentro dele o que muda junto. Dá para olhar isso com uma lista de mudanças passadas e os termos que cada uma tocou. O programa tenta todas as divisões possíveis de seis termos e conta quantas mudanças atravessam uma fronteira.

```python rodar
from itertools import combinations

mudancas = [
    ({"rota", "parada"}, 9),
    ({"parada", "ciclista"}, 3),
    ({"turno", "ciclista"}, 6),
    ({"fatura", "cliente"}, 7),
    ({"rota", "cliente"}, 2),
    ({"fatura", "rota"}, 1),
]
termos = sorted(set().union(*(m for m, _ in mudancas)))


def particoes(itens):
    if not itens:
        yield []
        return
    primeiro, resto = itens[0], itens[1:]
    for k in range(len(resto) + 1):
        for junto in combinations(resto, k):
            sobra = [x for x in resto if x not in junto]
            for outra in particoes(sobra):
                yield [{primeiro, *junto}] + outra


def atravessam(p):
    return sum(vezes for m, vezes in mudancas if not any(m <= grupo for grupo in p))


todas = list(particoes(termos))
print(len(todas), "divisões possíveis de", len(termos), "termos")


def melhor_ate(maximo):
    cabem = [p for p in todas if max(map(len, p)) <= maximo]
    return min(cabem, key=lambda p: (atravessam(p), len(p)))


for maximo in (6, 3, 2, 1):
    melhor = melhor_ate(maximo)
    print(f"até {maximo} por contexto: {atravessam(melhor):2} de 28 atravessam", end="  ")
    print(" | ".join("+".join(sorted(g)) for g in melhor))
```

Repare em três coisas. São 203 divisões para só seis termos, e com dez já seriam 115.975. Um contexto por termo faz toda mudança atravessar: é o erro de "cada tabela vira um contexto", agora com número. E a primeira linha é uma armadilha. O melhor placar de todos, zero, vem de não dividir nada.

::: teorema Contar travessias nunca pede para dividir
Juntar dois contextos nunca aumenta o número de mudanças que atravessam fronteiras. Portanto, medido só por esse número, um contexto único é sempre um dos melhores resultados.
:::

::: demonstracao
Uma mudança não atravessa quando todos os seus termos estão em um mesmo contexto. Se dois contextos se juntam, quem estava em um só continua em um só. Então nenhuma mudança passa a atravessar, e algumas podem deixar de atravessar. Juntando até sobrar um contexto, o número só cai ou fica igual, e termina em zero.
:::

A consequência é metodológica. Toda ferramenta que sugere fronteiras precisa de uma **segunda força** que puxe para o lado da divisão: um limite de tamanho, um custo de entender, um time que não cabe mais. Pergunte sempre qual é a dela.

Uma versão simples dessa força: suponha que entender um contexto custe em proporção aos pares de termos que ele tem, $k s^2$ para $s$ termos, e que cada mudança que atravessa custe $c$. Juntar dois contextos de tamanhos $a$ e $b$, com $x$ mudanças entre eles, poupa $c\,x$ e acrescenta $k(a+b)^2 - k a^2 - k b^2 = 2kab$. Vale juntar quando

$$ c\,x > 2\,k\,a\,b $$

A fórmula é um modelo, e as constantes ninguém sabe de cor. O formato dela ensina: contextos pequenos se juntam com pouca conversa entre eles, e contextos grandes só se juntam com muita. O número de travessias que justifica uma fusão cresce com o *produto* dos tamanhos.

## Quatro provas para uma fronteira
1. **Palavra.** Cada termo importante tem um só sentido do lado de dentro.
2. **Dono.** Uma pessoa ou um time responde pela definição e pode dizer não. Um time pode cuidar de vários contextos; dois times não dividem um [@khononov2021, p. 42].
3. **Mudança.** A maior parte dos pedidos cabe inteira em um contexto.
4. **Dado.** Uma regra que precisa valer sempre não depende de gravar em dois contextos ao mesmo tempo. O limite de cada gravação é assunto de [aula:agregado].

As provas podem discordar. Quando a palavra pede para separar e a mudança pede para juntar, comece junto, com dois módulos internos e nomes próprios. Dividir depois é mais barato do que juntar o que já tem dois bancos. Khononov diz onde isso pesa mais: em volta do núcleo, a parte que mais muda e que menos se conhece no começo. Um contexto largo deixa errar a divisa por dentro, onde o conserto custa menos [@khononov2021, p. 160-161]. É conselho de experiência, sem medição no livro.

A origem do mapa também importa. Eduardo Luiz Gomes, em dissertação na UFRN, parte de modelos dos processos de negócio e não do sistema existente. O motivo: mapas tirados do código ou da experiência do time podem não espelhar a realidade da organização. A técnica foi desenvolvida com processos reais da secretaria de mobilidade urbana de Natal [@gomes2020].

# quebre
## Um estudo que diz que funciona, lido com calma
"Domain-driven design acha o tamanho certo do serviço?" Hulya Vural e Murat Koyuncu testaram a pergunta com dois sistemas de exemplo já desenhados assim. Para cada um, criaram uma versão mais dividida e outra menos dividida, e mediram três coisas: acoplamento que chega, acoplamento que sai e coesão. Nos dois, o desenho original ficou em primeiro [@vural2021, p. 32729-32730].

Os números do segundo sistema estão publicados, e dá para refazer o raciocínio [@vural2021, p. 32728]. O artigo põe cada medida em uma escala de 0 a 1, entre a pior e a melhor das três versões, e depois combina as medidas com pesos iguais. O programa faz uma versão simplificada, com média simples.

```python rodar
medidas = {
    "mais dividido": (7.84, 110.8, 1.234),
    "original": (7.45, 107.5, 1.265),
    "menos dividido": (7.50, 114.1, 1.266),
}
colunas = list(zip(*medidas.values()))


def nota(valores):
    partes = []
    for i, (v, coluna) in enumerate(zip(valores, colunas)):
        posicao = (v - min(coluna)) / (max(coluna) - min(coluna))
        partes.append(posicao if i == 2 else 1 - posicao)
    return sum(partes) / 3


for nome, valores in medidas.items():
    print(f"{nome:15} nota {nota(valores):.2f}")
for nome, coluna in zip(("chega", "sai", "coesão"), colunas):
    print(f"{nome:7} maior e menor diferem {100 * (max(coluna) / min(coluna) - 1):.1f}%")
```

A ordem é a mesma do artigo. Agora leia as três últimas linhas. Nas medidas originais, a pior e a melhor versão diferem entre 2,6% e 6,1%. A escala de 0 a 1 transforma essas diferenças pequenas em 0,17 contra 0,99. **Com três versões, sempre haverá um 0 e um 1, mesmo que as três sejam quase iguais.**

Há outros limites, e parte deles é dos próprios autores: são dois exemplos, insuficientes para uma regra geral; a análise estática não enxerga dependências por eventos [@vural2021, p. 32730-32731]. Some-se que os dois sistemas são exemplos didáticos, bem cuidados de propósito. O estudo mostra que o desenho original não era ruim por essas medidas. Ele não mostra que o método encontra a melhor fronteira.

## O que se sabe sobre o efeito na prática
Ozan Özkan, Önder Babur e Mark van den Brand refizeram uma parte de um produto real com domain-driven design e perguntaram às pessoas o que acharam. A nota de aceitação foi 84 em 100, e as entrevistas falam de código mais fácil de entender e testar [@ozkan2023, p. 25-27]. O relato é cuidadoso com os próprios limites: o grupo era pequeno, e o que se mediu foi a *percepção* de quem desenvolve [@ozkan2023, p. 31]. Um dos autores trabalhava em tempo integral no produto [@ozkan2023, p. 8]. Eles também recomendam pesar tamanho do código, experiência e orçamento antes de começar, porque a carga de aprender é alta [@ozkan2023, p. 30].

Na revisão de 36 estudos do mesmo grupo, o núcleo quase não aparece. Poucos trabalhos o citam de forma explícita, quase sempre para falar de prioridade [@ozkan2025, p. 31]. Vale guardar: **a parte mais recomendada desta aula, investir no núcleo, é a menos estudada.** Ela se apoia em experiência e em argumento econômico, e não em medição.

## Máquinas que propõem fronteiras
Miguel Levezinho, em dissertação no Instituto Superior Técnico de Lisboa, usou uma ferramenta que agrupa entidades pelo modo como o código as acessa. Em um sistema real de questionários, com 46 entidades, ela gerou cerca de 2.000 divisões candidatas. A escolhida tinha quatro grupos, e um deles ficou com **27 das 46 entidades**, com a coesão mais baixa de todos (0,212). O autor lê isso como sinal de emaranhado: aquelas entidades são difíceis de separar sem complicar tudo [@levezinho2024, p. 58-59].

Repare no que a máquina achou e no que ela não achou. Achou onde *está* o nó. Não disse o que o negócio quer daquele nó, nem se ele é núcleo. Na UNISINOS, Diego Pereira da Rocha comparou, em oito cenários, a divisão de uma técnica semiautomática com a de uma pessoa especialista na aplicação, e relata semelhanças e diferenças entre as duas [@rocha2018].

Modelos de linguagem erram para o outro lado. No estudo de Tobias Eisenreich e colegas, os três modelos testados sugeriram contextos *menores* do que os que a empresa usava. Uma das pessoas entrevistadas perguntou qual seria o sentido de separar duas partes que dependem uma da outra. Às vezes a sugestão agradou. Os autores suspeitam do próprio pedido, que mandava questionar contextos grandes e nunca juntar os pequenos [@eisenreich2026, p. 5-7]. É o teorema da parte anterior visto do avesso: quem só recebe a força de dividir, divide demais.

## Comprar também dá errado
Kai Petersen e colegas reuniram 22 casos de empresas que escolheram entre fazer, comprar, usar código aberto ou terceirizar. A decisão final foi vista como ruim em nove casos, como boa em sete e como nem uma coisa nem outra nos demais [@petersen2018]. Não é um sorteio de casos, e percepção não é resultado. Mesmo assim, tira a graça da frase "genérico, compra e pronto".

Uma das razões pode ser o que ficou fora da conversa. Rob Kusters e colegas partiram de 26 critérios da literatura e entrevistaram profissionais de uma única empresa. Apareceram mais nove, entre eles a experiência da casa com o componente e a compatibilidade com o que já existe. Os autores concluem que a lista ainda não está completa [@kusters2016, p. 584-586]. Em um levantamento com 188 respostas, Markus Borg e colegas encontraram decisões dominadas pelo julgamento de especialistas, com a adequação funcional servindo de primeiro filtro [@borg2019].

::: exemplo Quatro custos que a etiqueta "comprar" esconde
Usando a divisão de Langlois entre custos fixos, custos que dependem do tempo e custos por troca [@langlois2005, p. 7-8], a cooperativa pode listar o que paga além da mensalidade das mensagens (a aplicação é da aula):

- **uma vez:** escolher, negociar, escrever a ligação e a tradução;
- **por mês:** acompanhar versões, renovar contrato, manter alguém que entenda do produto;
- **por mensagem:** tarifa, conferência de falhas, atendimento de quem não recebeu;
- **na saída:** exportar o histórico e reescrever a ligação para outra empresa.
:::

# agora
::: exercicio Classifique e diga o que mudaria de ideia
Uma livraria de bairro com loja na internet lista: (a) indicar livros a partir de uma conversa com a leitora; (b) emitir nota fiscal; (c) controlar a troca de livros usados, com regras próprias; (d) receber pagamento. Classifique e, para cada um, escreva um fato que faria você mudar a resposta.
:::
::: solucao
(a) Núcleo, *se* as pessoas voltam por isso. Mudaria se uma pesquisa mostrasse que voltam pela distância de casa.

(b) Genérico. Mudaria se a livraria passasse a vender a emissão para outras lojas.

(c) Apoio: tem regra própria, e não há produto que sirva. Mudaria para núcleo se a troca virasse o motivo da visita, e para genérico se surgisse um produto que aceitasse as regras.

(d) Genérico. É essencial e igual para todo mundo. Mudaria muito pouco.

Se você não achou o fato que mudaria a resposta, é provável que esteja defendendo um gosto.
:::

::: exercicio Leia a matriz
Três subdomínios e três contextos. Matrículas aparece em "sistema antigo" e em "portal". Notas aparece em "sistema antigo". Bolsas não aparece em nenhum. "Relatórios" é um contexto sem linha marcada. Diga o que investigar primeiro.
:::
::: solucao
Comece por matrículas, com dois donos possíveis: se os dois gravam, há duas verdades, e o dano é diário. Pergunte quem decide quando discordam.

Depois, bolsas. Alguém faz isso à mão. Se a escola é procurada pelas bolsas, o núcleo está em uma planilha.

"Relatórios" talvez não seja um contexto. Sem modelo nem regra próprios, é uma leitura dos outros. O sistema antigo com duas marcas é o caso mais comum e o menos urgente, a não ser que uma das linhas seja núcleo.
:::

::: exercicio A conta com mínimo
No modelo de rendimento $v x^{\beta}$, com $\beta = 0{,}5$, valores 7, 2 e 1 e 100 dias, as mensagens precisam de *pelo menos* 10 dias, ou nada funciona. Qual é a melhor divisão?
:::
::: solucao
Sem o mínimo, as mensagens teriam 1,9 dia, abaixo do exigido. Como a soma é côncava, a melhor divisão com a restrição põe as mensagens exatamente no mínimo, 10. Sobram 90 dias para as outras duas, na proporção $7^2 : 2^2 = 49 : 4$.

Rotas: $90 \cdot 49/53 \approx 83{,}2$ dias. Escala: $90 \cdot 4/53 \approx 6{,}8$ dias. O mínimo do genérico foi pago quase todo pelo núcleo, que perdeu 7,5 dias, contra 0,6 da escala. Quem negocia mínimos está, na prática, negociando com o núcleo.
:::

::: exercicio Kappa à mão
Duas pessoas classificam 20 partes. Concordam em 4 como núcleo, 5 como apoio e 6 como genérico. Em 3 partes, a primeira diz núcleo e a segunda diz apoio. Em 2, a primeira diz apoio e a segunda diz genérico. Calcule o kappa. O que o padrão das divergências sugere?
:::
::: solucao
Iguais: 15 de 20, ou 0,75. Totais da primeira: 7 núcleo, 7 apoio, 6 genérico. Da segunda: 4, 8 e 8. Acaso: $(7 \cdot 4 + 7 \cdot 8 + 6 \cdot 8)/400 = 132/400 = 0{,}33$. Kappa: $(0{,}75 - 0{,}33)/(1 - 0{,}33) \approx 0{,}63$.

As divergências têm direção: a primeira sempre classifica um degrau acima da segunda. Não é ruído. As duas usam réguas diferentes para "diferencia". Combinar um exemplo de cada degrau resolve mais do que discutir as cinco partes.
:::

::: exercicio Nível de qualificação
Uma ferramenta divide um sistema minimizando $c \cdot X + k \sum_j s_j^2$, em que $X$ é o número de mudanças que atravessam fronteiras e $s_j$ é o tamanho do contexto $j$. (a) Mostre que, se $c/k$ for grande o bastante e toda dupla de termos aparecer junta em alguma mudança, o ótimo é um contexto. (b) Mostre que, se $c/k$ for pequeno o bastante, o ótimo é um contexto por termo. (c) O que isso diz sobre a "divisão ótima" que a ferramenta entrega?
:::
::: solucao
Seja $n$ o número de termos.

(a) Com um contexto, o custo é $k n^2$. Qualquer outra divisão separa ao menos uma dupla, e a mudança que contém essa dupla atravessa, logo $X \ge 1$ e o custo é maior que $c$. Se $c \ge k n^2$, o contexto único ganha.

(b) Com um contexto por termo, o custo é $cX_1 + kn$, com $X_1 \le M$, o total de mudanças. Qualquer outra divisão tem um contexto com pelo menos dois termos. Tamanhos inteiros que somam $n$, com algum maior que 1, têm $\sum s_j^2 \ge n + 2$, porque $s^2 - s \ge 2$ quando $s \ge 2$. Seu custo é pelo menos $k(n+2)$. Se $cM < 2k$, ou seja, $c/k < 2/M$, a divisão máxima ganha.

(c) Entre os dois extremos, a resposta depende da razão $c/k$, que alguém escolheu. A ferramenta otimiza, e a decisão estava no parâmetro. Peça para ver a divisão com $c/k$ dobrado e com $c/k$ pela metade: as fronteiras que resistem às duas mudanças são as que merecem confiança.
:::

## Um roteiro de pesquisa que cabe em dois meses
**Pergunta.** O tempo gasto acompanha a classificação declarada?

**Método.** Em três times, peça a cada pessoa, separada, a classificação das partes do sistema. Calcule o kappa. Depois classifique os pedidos concluídos nos últimos seis meses, com duas avaliadoras, e compare a fatia de cada tipo com a que a liderança diz investir.

**Ameaças à validade.** Pedido concluído não mede horas. Os times que aceitam participar podem ser os que já se organizam bem. E "núcleo" soa como elogio: registre as classificações antes de explicar o que cada uma implica.

# lembrar
::: debate A fronteira do software deve seguir a dos times?
A hipótese do espelho diz que os laços entre pessoas tendem a corresponder às dependências técnicas do trabalho. Lyra Colfer e Carliss Baldwin revisaram 142 estudos. Em empresas e setores, o espelho é comum, sem ser universal. Em projetos abertos e colaborativos, quase todos de software, os estudos *não* sustentaram a hipótese [@colfer2016].

O achado mais útil para esta aula é o do meio. Em setores com tecnologia em movimento, elas consideram que o espelho parcial tende a ser melhor: a fronteira do que se *sabe* fica mais larga do que a fronteira do que se *faz* [@colfer2016]. Em termos de contexto, contratar as mensagens não dispensa a cooperativa de ter alguém que entenda de mensagens. Quem compra sem entender não sabe quando o fornecedor errou.
:::

::: aberto Quanto rende investir no núcleo?
A revisão de Özkan e colegas pede que pesquisas futuras olhem mais para os padrões estratégicos, entre eles o núcleo, que apareceram pouco nos estudos [@ozkan2025, p. 47].

**Como investigar.** Pergunta: times que gastam uma fatia maior no que declararam núcleo entregam mais do que clientes valorizam? Dado: pedidos classificados às cegas, como no roteiro acima, e uma medida de fora, como permanência de clientes. Método: acompanhar vários produtos por um ano ou mais e comparar cada um consigo mesmo quando a fatia muda. Ameaça: empresas que vão bem têm folga para investir no núcleo, e a seta pode apontar para o outro lado.

**O que mudaria a conclusão desta aula.** Se a fatia do núcleo não tivesse relação com nada que clientes percebem, a classificação continuaria útil para decidir compras, e o conselho sobre onde pôr as pessoas perderia a base.
:::

::: aberto Quando o núcleo deixa de ser núcleo?
A classificação tem prazo de validade, e não encontramos nesta busca um estudo que meça quanto ele dura. Um sinal barato, sugestão desta aula: uma vez por semestre, refaça a segunda pergunta para as partes do núcleo. *Existe pronto, e serve?* Se a resposta mudou para sim, o diferencial virou mercadoria. A evolução dos componentes ao longo do tempo é o assunto de [aula:wardley].

O caminho contrário tem outro sintoma. Khononov nota que o apoio que vira núcleo costuma doer primeiro no código: as regras novas deixam de caber no desenho simples [@khononov2021, p. 171, 173].

**Como investigar.** Reunir decisões datadas de várias empresas, com a classificação da época, e marcar quando surgiu o primeiro produto pronto equivalente. Ameaça: só empresas que sobreviveram guardam o registro.
:::
