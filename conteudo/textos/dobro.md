# ideia
## "O volume" é uma palavra no singular para várias coisas que crescem em ritmos diferentes
Na primeira passada, dobrar o volume dobrou o uso das quatro peças de Caetano. Isso valia porque o caso foi montado assim: um só tipo de pedido, e todo pedido passando uma vez por cada peça. Fora do exercício, a primeira pergunta é outra. **O que exatamente dobra?**

Para trabalhar com isso, esta parte da aula muda de setor. A rede de laboratórios Cajueiro é fictícia, e todos os números dela são inventados. Ela recebe 3.000 pedidos de exame por dia e vai comprar uma concorrente que recebe outros 3.000. Na seleção para arquiteta principal, a banca entrega uma folha a Ondina e diz: "em seis meses, o volume dobra. O que você faz?".

O total dobra mesmo. As partes, não. A Cajueiro faz 150 biópsias por dia; a concorrente faz 400. A Cajueiro concentra um quarto dos pedidos entre sete e oito da manhã, quando as pessoas chegam em jejum. A concorrente colhe em empresas, ao longo do dia, e só um décimo cai nessa hora. O mesmo anúncio produz quatro crescimentos.

| Peça | O que ela sente | Hoje | Com a compra | Cresce |
|---|---|---|---|---|
| Cadastro | pedidos na hora cheia | 750 | 1.050 | 1,4 vez |
| Aparelhos de análise | exames de rotina por dia | 2.850 | 5.450 | 1,9 vez |
| Envio da noite aos convênios | horas de processamento | 3,2 h | 11,2 h | 3,5 vezes |
| Assinatura do laudo | biópsias por dia | 150 | 550 | 3,7 vezes |

::: definicao Volume, unidade de carga e peça que limita
O **volume** é o número que aparece no anúncio. A **unidade de carga** é aquilo que consome uma peça: pedido na hora cheia, linha gravada, par comparado, lâmina lida. O **uso** é a carga dividida pela capacidade, na mesma unidade e no mesmo período. A **peça que limita** é a de maior uso *depois* do crescimento, e ela pode não ser a de maior uso hoje.
:::

A frase para a banca sai dessa definição: "o total dobra; vou olhar o que cada peça sente". Ela leva cinco segundos e já separa você de quem começa a desenhar servidores.

## Quatro formas de crescer, e só uma delas é a reta
Quando o volume é multiplicado por dois, a carga de uma peça pode fazer quatro coisas.

1. **Dobrar junto.** Um exame a mais ocupa o aparelho por mais um minuto. É o caso da reta, e o mais raro de encontrar puro.
2. **Crescer menos.** O pico novo cai em outra hora, ou o resultado já estava guardado, ou o trabalho vem em lote.
3. **Crescer mais, pela forma do trabalho.** O envio da noite procura pedidos repetidos comparando cada um com todos os outros do lote. Com o dobro de pedidos, há o quádruplo de pares.
4. **Crescer mais, pela mistura.** O dobro do total com o triplo da parte cara. Ninguém mentiu ao dizer "dobrou".

A terceira forma tem uma conta curta. Se um lote tem $n$ itens, o número de pares é $n(n-1)/2$. Para 3.000 pedidos, são 4.498.500; para 6.000, são 17.997.000. A razão fica em 4,0006, e se aproxima de 4 quanto maior for o lote. Vale decorar o resultado: **o que se compara com tudo quadruplica quando o volume dobra**. Reunião entre equipes, conciliação sem chave e busca de duplicatas sem índice moram aqui.

O que acontece quando se dobram as *máquinas*, com a disputa e a conversa entre elas, é outra conta, e está inteira em [aula:escalar].

## A unidade errada já enganou gente séria, com 574 mil laudos
A diferença entre "casos" e "trabalho" parece invenção de professora. Ela foi medida. Michael Bonert e colegas reuniram 574.093 laudos de um laboratório hospitalar em Hamilton, no Canadá, de 2011 a 2019 [@bonert2021].

O número de casos por ano **caiu** 6%, de 66.056 para 61.962. O número de blocos de tecido **subiu** 20%. As unidades de trabalho, em um sistema canadense que pondera a complexidade, subiram 23%. A equipe de patologia passou de 30,42 para 30,77 pessoas em tempo integral: 1% a mais. Se você dividir as unidades pela equipe, encontra 22% a mais de trabalho por pessoa. Essa última conta é da aula.

Quem dirigia o hospital olhando o número de casos via queda e podia concluir que havia folga. Os autores dizem com todas as letras que a contagem de casos e o faturamento enganam, porque a mistura mudou e cada caso ficou mais complexo [@bonert2021].

::: limite O que esse estudo não prova
É um laboratório, em um país, com um sistema de pesos feito por entidades de patologia. Os próprios autores estimam erro de codificação e registros incompletos. E ninguém mediu o cansaço das pessoas: mediu-se o que saiu escrito. Leve a ideia de conferir a unidade, e não o número de 23%.
:::

## Dobrar é uma data, e não um tamanho
"Dobra em seis meses" traz dois números: o fator e o prazo. O fator decide **qual** peça enche. O prazo decide **quando**, e é nele que quase todo mundo se perde.

Suponha um crescimento que se multiplica no mesmo ritmo todo mês, e chame de $T$ o tempo que o volume leva para dobrar. Uma peça com uso $u$ hoje chega ao limite $L$ no tempo

$$ t = T \log_2 \frac{L}{u} $$

::: demonstracao
Depois de um tempo $t$, o uso é $u \cdot 2^{t/T}$, porque a cada período $T$ ele dobra. Queremos $u \cdot 2^{t/T} = L$. Dividindo por $u$ e tirando o logaritmo na base 2, $t/T = \log_2(L/u)$. Multiplique por $T$.
:::

O banco de dados de Caetano está em 60%, e $T$ é de seis meses. Ele chega a 100% em 4,4 meses, e aos 80% da solução curta em 2,5 meses. "Temos seis meses" era a data do dobro, e nunca foi a data do problema.

A fórmula tem um caso que cabe na memória: **quem está em 50% tem um período inteiro; quem está em 70% tem metade dele**. O logaritmo de 2 na base 2 é 1, e o de $1/0{,}7$ é 0,51.

## O que fica com as aulas vizinhas
Esta aula cuida de uma pergunta de banca: chega a notícia do dobro, e você precisa achar a peça, a data e o dado que falta, na frente de pessoas com interesses diferentes. Refazer um plano inteiro quando algo muda na sala é de [aula:desafio]. Cortar é de [aula:corte20], e a exigência nova é de [aula:regranova]. A lei que liga fila, tempo e chegada está em [aula:little]. O gargalo que já existe, e o que fazer com ele, está em [aula:restricao]. O crescimento que uma obra de migração provoca está em [aula:capacidademig], e a estimativa feita sem dado nenhum, em [aula:ordemgrandeza].

E, quando a banca passar das suas respostas, o caminho é o de [aula:aprofundar] e [aula:naosei].

# imagine
## O teatro acerta na porta e esconde quem controla a bilheteria
A comparação do teatro acerta em duas coisas. A porta estreita decide, e o tapete novo do saguão não ajuda ninguém. A média do ano também não diz nada sobre os dez minutos antes do espetáculo.

Ela engana em uma. Uma porta tem largura fixa, e as pessoas têm quase a mesma largura. No laboratório Cajueiro, o "público" novo traz mais gente de cadeira de rodas, mais carrinho de bebê e mais instrumento. Conta igual, passagem diferente. É a mistura, que a imagem do teatro não mostra.

E ela esconde a escolha mais barata. O teatro pode abrir as portas meia hora antes, vender metade dos lugares para outra sessão ou avisar que o balcão entra pela rua de trás. Nada disso alarga a porta. Tudo isso muda a **chegada**. Quem arquiteta sistemas costuma esquecer que a chegada também é uma decisão, tomada por outra pessoa, em outra sala: quem vende, quem define a data da promoção, quem marca o dia de pagamento. Essa pessoa quase nunca é convidada para a conversa sobre capacidade.

# preveja
## Prevemos que o dobro vai demorar
Peça a alguém que imagine um volume que dobra a cada seis meses e diga quanto ele será em três anos. A resposta é 64 vezes. Quase ninguém chega perto.

Martin Schonger e Daniela Sele testaram isso com 459 estudantes de áreas não exatas na Suíça, em março de 2020. O cenário era uma doença com 974 casos que chegaria a cerca de 1 milhão em 30 dias. As pessoas foram sorteadas para ler o mesmo fato de maneiras diferentes [@schonger2020].

| Como o fato foi dito e perguntado | Quem subestimou | Resposta do meio |
|---|---|---|
| "Cresce 26% por dia. Quantos casos em 30 dias?" | 90% | 15.000 |
| "Dobra a cada 3 dias. Quantos casos em 30 dias?" | 67% | 256.000 |
| "Cresce 26% por dia. Em quantos dias chega a 1 milhão?" | 42% | 30 dias |
| "Dobra a cada 3 dias. Em quantos dias chega a 1 milhão?" | 21% | 30 dias |

A curva é a mesma nas quatro linhas. Nas duas de baixo, a resposta do meio é a certa. A primeira perde por um fator de 67.

Repare no que isso faz pela sua resposta na banca. "Vamos ter 4 bilhões de linhas" convida ao erro. **"Dobra a cada seis meses, e batemos no limite em abril"** usa os dois lados bons da tabela: o tempo de dobra e a data. É a fórmula da parte anterior, dita em voz alta.

::: limite Vírus, e não servidores
Os participantes eram estudantes, a pergunta era sobre contágio e não havia prêmio por acertar. O estudo compara formas de dizer, e a passagem para capacidade de sistemas é desta aula. A direção do erro, porém, aparece há décadas em contextos diferentes: a revisão que abre o artigo cita mais de dez trabalhos.
:::

## Também dá para corrigir em uma frase, segundo três estudos feitos no calor da hora
Joris Lammers e colegas encontraram a mesma subestimação nos Estados Unidos, na segunda quinzena de março de 2020. Quem estimava os casos dos últimos cinco dias desenhava quase uma reta, e errava o crescimento em 45,7% para baixo [@lammers2020].

Depois eles testaram dois consertos. Um era um aviso de três frases sobre o erro. O outro pedia a estimativa em degraus: quanto será daqui a três dias, depois a seis, a nove. Os dois diminuíram o erro. Os autores reconhecem que isso contraria boa parte da literatura anterior, em que ensinar ajudava pouco, e oferecem uma explicação: o assunto estava em todos os jornais [@lammers2020].

Use o degrau no quadro. Em vez de escrever "2^6 = 64", escreva a sequência: 2, 4, 8, 16, 32, 64. A sala acompanha, e o susto vem no quarto número.

## Prevemos que o ritmo de ontem é o de amanhã
O Pix é um bom exemplo, porque os dados são públicos. Em novembro de 2021, foram 1,23 bilhão de transações; em novembro de 2026, 8,02 bilhões [@bcb2026]. A coluna da direita é conta da aula: em quanto tempo o volume dobraria se o ritmo daquele ano continuasse.

| Novembro de | Transações | Cresceu em um ano | Dobraria em |
|---|---|---|---|
| 2022 | 2,50 bilhões | 104% | 12 meses |
| 2023 | 4,21 bilhões | 69% | 16 meses |
| 2024 | 5,79 bilhões | 38% | 26 meses |
| 2025 | 7,16 bilhões | 24% | 39 meses |
| 2026 | 8,02 bilhões | 12% | 74 meses |

Quem ouviu "o Pix dobra todo ano" em 2022 ouviu uma verdade. Quem repetiu a frase em 2025 errou por um fator de três no prazo, com a mesma convicção. E o crescimento nunca parou: em 2026 entraram mais transações novas por mês do que o Pix inteiro tinha em meados de 2021. **A porcentagem cai enquanto o acréscimo continua grande.** Por isso um tempo de dobra precisa de data, como leite precisa de validade.

## Prevemos que quem conhece o negócio acerta o próprio crescimento
Nicholas Bloom, Mihai Codreanu e Robert Fletcher pediram a 7.463 empreendedores dos Estados Unidos que previssem as vendas da própria empresa nos três meses seguintes, com prêmio por acerto, e conferiram com os dados do sistema de pagamentos. Só 13% chegaram a menos de 10% do valor real. Repetir as vendas do trimestre anterior acertaria 15% das vezes [@bloom2022, p. 1 e 3].

O detalhe mais útil é o **tipo** de erro. Do erro total, 92,7% era ruído, para cima e para baixo, e 7,3% era otimismo. Pagar mais pelo acerto diminuiu o otimismo e não mexeu no ruído. Mostrar às pessoas os próprios números do passado diminuiu o ruído [@bloom2022, p. 1 e 4]. Antes dessa ajuda, só um terço sabia dizer quanto tinha faturado.

Outra equipe, com quase mil empresas de Utah, encontrou um otimismo que parece pequeno e não é: 5% a mais do que o real no mês seguinte. Composto por um ano, dá 80%. Mostrar às pessoas os erros passados não resolveu, porque elas passaram a culpar fatores externos [@yang2022, p. 2-3].

Os dois estudos concordam em algo que serve para a sala: **quem diz "dobra" pode estar errando de boa-fé, para qualquer lado**. A pergunta certa é "quanto foi nos últimos três trimestres?", e ela não acusa ninguém.

## Prevemos que o pico cresce como o total
Em março de 2020, milhões de pessoas foram trabalhar e estudar em casa em poucos dias. Anja Feldmann e colegas mediram o tráfego em um provedor e em três pontos de troca da Europa e dos Estados Unidos. O volume subiu mais de 20% em semanas. A rede aguentou, e a razão está no resumo do artigo: a maior parte do aumento caiu **fora** da hora de pico tradicional [@feldmann2020, p. 1-3]. Os dias úteis passaram a ter cara de fim de semana.

Na mesma rede, no mesmo mês, a fatia das ferramentas de conferência e de acesso remoto ao trabalho cresceu mais de 200%, e o tráfego de uma rede universitária caiu até 55% [@feldmann2020, p. 3]. Um só acontecimento, três direções. Quem dimensionasse tudo por "a internet cresceu 20%" compraria onde sobrava e faltaria na ferramenta de reunião.

O contrário também existe, e a aula curta já avisou: um dia de pagamento pode dobrar o total e triplicar o pico. Total e pico são dois números. Peça os dois.

## Prevemos que a lentidão avisa com antecedência
Com um atendente só e chegadas ao acaso, a demora multiplica por 2,5 entre 50% e 80% de uso, e por mais 5 entre 80% e 96%. Quem acompanha só a demora vê uma linha calma por meses e um precipício em três semanas. O uso, medido no pico, anda na frente. A forma dessa curva e as provas estão em [aula:little]. O que nos interessa é a consequência para a fala: não prometa que "a gente vai perceber".

# rodar
## Doze minutos na Cajueiro: a banca espera um servidor, e a conta aponta uma pessoa
Na sala estão três avaliadores. Quirina dirige a tecnologia. Baltazar dirige as operações. Leôncio conduziu a compra da concorrente, e foi dele a frase "o volume dobra". Ondina é a candidata. A banca, a empresa e os números são fictícios.

**Baltazar:** "O volume dobra em seis meses. O que você faz?"

**Ondina:** "Antes, uma pergunta. Dobra o quê: pedidos por dia, pedidos na hora cheia ou trabalho?" *Ela não desenhou nada. A pergunta tem três respostas possíveis, e isso ajuda quem não pensou nela.*

**Leôncio:** "Pedidos. São 3.000 deles e 3.000 nossos."

**Ondina:** "E quantos são biópsia?" *Escolheu a linha em que a resposta mais mudaria a conta.*

**Quirina** abre o anexo. "Quatrocentos lá. Cento e cinquenta aqui."

**Ondina:** "Então o total dobra e a biópsia cresce 3,7 vezes. Quem assina o laudo de biópsia?"

**Baltazar:** "Quatro patologistas. Dão conta de 180 por dia."

**Ondina** escreve na lousa: *150 ÷ 180 = 83%. 550 ÷ 180 = 306%.* "O cadastro chega a 88% e aguenta. Os aparelhos ficam em 68%. A assinatura passa do limite antes de tudo. Se a concorrente entrar em seis ondas iguais, isso acontece por volta do **dia 14**."

**Leôncio:** "A assinatura não é problema de arquitetura."

**Ondina:** "O sistema que distribui os laudos é. E o prazo que vocês prometem aos convênios passa por ele. Posso mostrar o que eu mudaria no sistema e o que eu levaria para vocês três decidirem."

Baltazar se inclina para a frente. Foi a primeira vez que ele fez isso.

O programa abaixo refaz a conta e acrescenta a data. Ele supõe que a carga nova chega aos poucos, em linha reta, ao longo de 180 dias.

```python rodar
MESES = 6
HOJE = {"rotina": 2850, "biopsia": 150}
NOVA = {"rotina": 2600, "biopsia": 400}


def noite(pedidos):
    x = pedidos / 3000
    return 0.8 * x + 2.4 * x * x


def cargas(m):
    parte = m / MESES
    rotina = HOJE["rotina"] + NOVA["rotina"] * parte
    biopsia = HOJE["biopsia"] + NOVA["biopsia"] * parte
    novos = 3000 * parte
    return {
        "cadastro na hora cheia": (750 + 0.10 * novos, 1200),
        "aparelhos": (rotina, 8000),
        "envio da noite, em horas": (noite(3000 + novos), 8),
        "assinatura de biópsias": (biopsia, 180),
    }


def mes_do_limite(peca):
    for dia in range(MESES * 30 + 1):
        carga, teto = cargas(dia / 30)[peca]
        if carga > teto:
            return f"dia {dia}"
    return "não passa"


for peca in cargas(0):
    antes, teto = cargas(0)[peca]
    depois, _ = cargas(MESES)[peca]
    print(f"{peca}: cresce {depois / antes:.2f} vez")
    print(f"   uso {antes / teto:.0%} -> {depois / teto:.0%},", f"limite: {mes_do_limite(peca)}")
```

A segunda peça a passar do limite nem estava na conversa. O envio da noite tem uma janela de oito horas e hoje usa pouco mais de três. A parte que compara pares quadruplica, e a janela estoura perto do dia 121. Ninguém o citou porque ele está em 40%, e 40% parece folga.

```svg alt="Quatro barras com o crescimento de cada peça: cadastro 1,4 vez, aparelhos 1,9, envio da noite 3,5 e assinatura 3,7. Uma linha branca marca o dobro anunciado" legenda="Leia uma peça por vez. A barra é quanto a carga dela cresce, e a linha branca é o dobro do anúncio. À direita, o uso antes e depois, e o dia em que passa do limite. Nenhuma barra termina na linha."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">o anúncio: 2 vezes</text><text x="14" y="58" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">cadastro</text><text x="386" y="58" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">62% → 88%</text><rect x="14" y="66" width="92.4" height="20" rx="4" fill="#34d399"/><text x="98.4" y="82" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">1,4x</text><text x="386" y="82" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">cabe</text><text x="14" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">aparelhos</text><text x="386" y="116" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">36% → 68%</text><rect x="14" y="124" width="126.1" height="20" rx="4" fill="#34d399"/><text x="132.06" y="140" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">1,9x</text><text x="386" y="140" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">cabe</text><text x="14" y="174" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">envio da noite</text><text x="386" y="174" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">40% → 140%</text><rect x="14" y="182" width="231.0" height="20" rx="4" fill="#facc15"/><text x="237" y="198" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">3,5x</text><text x="386" y="198" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">dia 121</text><text x="14" y="232" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">assinatura</text><text x="386" y="232" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">83% → 306%</text><rect x="14" y="240" width="242.2" height="20" rx="4" fill="#fb8b8b"/><text x="248.22" y="256" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">3,7x</text><text x="386" y="256" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">dia 14</text><path d="M146 60V92" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 118V150" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 176V208" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 234V266" stroke="#e6edf3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M146 36V268"/></circle></svg>
```

::: experimento Troque a hipótese e veja a ordem mudar
Copie o programa e mude uma linha por vez. Primeiro, ponha 50 biópsias na concorrente em vez de 400: a assinatura ainda passa do limite, só que no dia 109. Depois, volte a 400 e troque `0.10` por `0.25`: o cadastro termina em 125% e passa a ter data. Por fim, troque `2.4 * x * x` por `2.4 * x`: o envio da noite deixa de estourar. Cada troca corresponde a uma pergunta que você faria na sala.
:::

## O resto da conversa mede se a pessoa ouve
A banca não parou no gargalo. Pararia se Ondina tivesse dito "contratem mais patologistas" e sentado.

**Quirina:** "Você nem falou do banco de dados."

**Ondina:** "Não tenho o uso dele no pico. Sem isso, eu estaria adivinhando. É o primeiro número que eu pediria segunda-feira. O que sei é que ele não está na folha, e estranhei."

**Quirina:** "Está em 55%."

**Ondina:** "Medido como?"

**Quirina** sorri. "Média do dia."

Repare na ordem. Ela disse o que não sabia, disse que notou a ausência, recebeu um número e perguntou de onde ele veio. A pergunta "medido como?" foi feita à diretora de tecnologia, diante de dois colegas dela, em duas palavras e sem ironia. Muita gente competente engole essa pergunta para não parecer hostil. Depois, na reunião de avaliação, foi a fala que Quirina citou.

**Baltazar:** "E se os 3.000 deles forem 2.000?"

**Ondina:** "A biópsia cai para uns 267 novos por dia, se a mistura for a mesma. Dá 417, e o limite é 180. A data anda alguns dias e a peça não muda." *Ela testou a própria resposta contra o erro mais provável do número. A decisão aguentou.*

Esse é o teste mais barato da aula. **Divida o crescimento anunciado por dois e refaça a conta.** Se a primeira peça continua a mesma, você pode discutir a previsão com calma, porque a decisão de hoje não depende dela. Se a peça muda, a previsão virou o assunto principal, e convém pedir o dado antes de comprar qualquer coisa.

## O dado que falta tem preço, e dá para dizer quanto vale
A aula curta mandou pedir o dado e avisou que a medida pode virar adiamento. Falta o critério que separa uma coisa da outra.

Volte a Caetano. A equipe dele estima que 70% dos pedidos só leem. Se a parte de leitura for de 30%, as réplicas não resolvem. Suponha estes custos, em milhares de reais, todos inventados: as réplicas custam 40; o banco maior, 90; medir por duas semanas, 6; e montar as réplicas, descobrir que não serviram e trocar tudo às pressas custa o banco maior e mais 30 de remendo. Chame de $q$ a chance de a estimativa estar errada desse jeito.

```python rodar
REPLICAS, MAIOR, MEDIR, REMENDO = 40, 90, 6, 30


def custos(q):
    """q: chance de a leitura ser só 30% dos pedidos"""
    agir = REPLICAS + q * (MAIOR + REMENDO)
    medir = MEDIR + (1 - q) * REPLICAS + q * MAIOR
    return agir, MAIOR, medir


print("chance | réplicas já | banco maior | medir antes")
for q in (0.05, 0.10, 0.20, 0.40, 0.80):
    a, b, c = custos(q)
    print(f"{q:5.0%}  | {a:8.0f}    | {b:7.0f}     | {c:7.0f}")

print(f"medir ganha de agir acima de {MEDIR / (REMENDO + REPLICAS):.1%}")
```

Medir ganha quando $6 + 40(1-q) + 90q < 40 + 120q$. Os dois lados têm $q$. Passando tudo para um lado, sobra $6 < 70q$, ou seja, $q$ acima de 8,6%.

Leia assim: **se você tem mais de 91% de certeza de que a estimativa de 70% está certa, siga; se não tem, meça**. Uma estimativa que ninguém mediu raramente merece essa confiança. Repare também na linha de 80%: ali, quase com certeza a leitura é baixa, e a diferença entre medir e ir direto ao banco maior some. Quando você já sabe a resposta, medir vira cerimônia.

A conta deixou de fora o tempo. Duas semanas de medição são duas semanas a menos de folga. No caso de Caetano, com dobra em seis meses e 60% de uso, os 80% chegam em 2,5 meses. Medir gasta um quinto disso. Se restassem três semanas, a escolha seria outra: comprar tempo com o banco maior e medir com ele ligado.

# linhas
## Linha 1: "120 agora, 240 depois" esconde três perguntas
**Pico de quê?** Por minuto, por hora ou por dia dá números diferentes, e a escolha da janela é assunto de [aula:ordemgrandeza]. Peça o pico no menor intervalo em que alguém espera.

**Que tipo de crescimento?** As duas pessoas do Google que escreveram um guia de capacidade para a revista da Usenix separam dois. O **orgânico** é o das pessoas que vão chegando. O **inorgânico** vem de um ato da empresa: função nova, campanha, compra [@torres2020, p. 50 e 53]. Os dois podem somar o dobro. Só o primeiro obedece a uma curva. O segundo tem data, dono e, às vezes, contrato, e chega em degrau.

**Que forma até lá?** Caetano recebeu dois pontos e ligou os dois. Veja o que muda para o banco de dados dele, de 60% a 120% em seis meses, conforme a linha entre os pontos.

| Forma do crescimento | Chega a 80% | Chega a 100% |
|---|---|---|
| Em degrau, no último dia | no dia da virada | no dia da virada |
| Em linha reta | mês 2,0 | mês 4,0 |
| Multiplicando no mesmo ritmo | mês 2,5 | mês 4,4 |
| Em degrau, no primeiro dia | já passou | já passou |

O mesmo anúncio dá desde "hoje" até "daqui a seis meses". Por isso a compra de uma empresa pede uma frase que quase ninguém diz: **"em quantas ondas ela entra, e quem decide a ordem?"**. Mudar a ordem das ondas custa uma reunião. Dobrar uma peça custa um projeto.

## Linhas 2 a 5: a capacidade foi medida com o movimento de ontem
"Aguenta 200 por segundo" parece uma propriedade do banco de dados, como a altura de uma mesa. É o resultado de um ensaio, com uma certa mistura de pedidos, feito por um certo programa. Três coisas podem ter envelhecido ali.

- **A mistura.** Se a nova carteira consulta doze meses de extrato em vez de um, cada pedido pesa mais. O teto em pedidos por segundo desce sem ninguém tocar na máquina.
- **O tamanho dos dados.** O dobro de clientes também dobra a tabela. Uma consulta com índice mal sente. Uma que varre tudo sente o dobro, e a carga sobe quatro vezes: duas vezes mais consultas, cada uma lendo duas vezes mais.
- **O jeito de medir.** Bianca Schroeder, Adam Wierman e Mor Harchol-Balter mostraram que muitos geradores de teste só mandam um pedido novo depois que o anterior volta. O público de verdade não espera. Com a mesma carga, o tempo médio de resposta do sistema aberto pode passar o do fechado por **dez vezes ou mais** [@schroeder2006, p. 1-2]. O detalhe técnico está em [aula:capacidademig].

Uma pergunta cobre as três: "quando foi esse teste, com que tipo de pedido, e quem disparava os pedidos?". Quem não souber responder não fez nada errado. Só deixou de poder usar o número como teto.

## Linha 5: "o sistema central aguenta 500", e é dele que todo mundo tem medo
O sistema central fica em 48%, e a reunião costuma gastar vinte minutos com ele. Há uma razão honesta para isso. Ele é antigo, poucas pessoas o conhecem, e o último incidente feio foi ali. O medo guarda memória.

Não diga "vocês estão com medo da peça errada". Diga: "no pico novo ele fica em 48%, com o teste de março. O que faria esse 48 ser falso?". Se alguém trouxer um motivo, você aprendeu algo que a folha não tinha. Se ninguém trouxer, a sala atravessou o medo sozinha.

## Linha 6: "todo pedido passa pelas quatro peças" quase nunca é verdade
A linha supõe **uma** passagem por peça. Conte as passagens. Se abrir a tela do extrato faz três consultas ao banco de dados, cada pedido vale três ali, e os 240 por segundo viram 720.

$$ U_i = \frac{X \cdot V_i}{C_i} $$

$X$ é a quantidade de pedidos por segundo que entra, $V_i$ é quantas vezes cada um visita a peça $i$, e $C_i$ é a capacidade dela em visitas por segundo. O volume mexe em $X$. Quem escreve o programa mexe em $V_i$, e aí mora uma saída que não aparece na lista de compras: **passar menos vezes**. Juntar três consultas em uma tem, nessa peça, o efeito de triplicar a máquina.

A fórmula explica também por que uma peça com folga some do mapa. No GitHub, em 2026, a direção de tecnologia descreveu o crescimento assim: uma única proposta de mudança passa por armazenamento, permissões, busca, notificações, tarefas de fundo, cópias rápidas e bancos de dados [@github2026a]. O $X$ é um só. Os $V_i$ são muitos, e alguns ninguém contou.

## A solução pediu um alerta em 70%, e a conta diz que ele pode ser tarde
A aula curta sugeriu avisar quando o banco passar de 70%, com dez pontos até a meta de 80%. Dez pontos parecem muito. Quanto tempo eles valem?

Com dobra em seis meses, ir de 70% a 80% leva 1,2 mês. Se a réplica demora dois meses entre pedir, comprar, instalar e ensaiar, o alerta toca quando já não dá tempo. O alerta certo sai da mesma fórmula, lida ao contrário. Se a ampliação demora $D$ e a meta é $L$, o aviso precisa tocar em

$$ A = L \cdot 2^{-D/T} $$

```python rodar
from math import log2


def meses_ate(uso, limite, dobra_em):
    return dobra_em * log2(limite / uso)


def alerta(limite, demora, dobra_em):
    return limite * 2 ** (-demora / dobra_em)


print("uso hoje | chega a 80% | chega a 100%")
for uso in (0.50, 0.60, 0.70):
    a = meses_ate(uso, 0.80, 6)
    b = meses_ate(uso, 1.00, 6)
    print(f"  {uso:.0%}    |  {a:.1f} meses  |  {b:.1f} meses")

print("a ampliação demora | alerta em")
for demora in (1, 2, 3):
    print(f"  {demora} mês(es)        | {alerta(0.80, demora, 6):.0%}")
```

O 70% da solução vale para quem amplia em cinco semanas. Com dois meses, o alerta vai para 63%. Com três, para 57%, e o banco de Caetano, em 60%, **já deveria estar tocando**.

Essa é a frase mais útil da aula para levar a uma reunião de orçamento: "o alerta depende de quanto demoramos para agir". Diminuir a demora de três meses para um compra catorze pontos de uso. Muitas vezes o que demora é a aprovação, e ela sai mais barata que uma máquina.

```svg alt="Curva do uso que sobe de 50% a 100% em seis meses. A meta de 80% é cruzada no mês 4,1; um alerta em 70% toca no mês 2,9; um em 63%, no mês 2,1" legenda="Siga a curva azul. A ampliação leva dois meses. O ponto verde fica dois meses antes da meta. O vermelho, pouco mais de um, e a máquina nova chega depois do problema."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 226H386M56 226V22" stroke="#94a3b8" stroke-width="2"/><text x="50" y="231" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">50%</text><text x="50" y="193" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">60%</text><text x="50" y="155" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">70%</text><text x="50" y="117" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">80%</text><text x="50" y="79" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">90%</text><text x="50" y="41" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100%</text><path d="M56 112.0H386" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="384" y="104" font-size="15" text-anchor="end" fill="#facc15" font-weight="400">meta 80%</text><path d="M56.0 226.0L61.4 223.8L66.8 221.6L72.2 219.3L77.6 217.0L83.0 214.7L88.4 212.4L93.8 210.0L99.2 207.6L104.6 205.2L110.0 202.7L115.4 200.3L120.8 197.7L126.2 195.2L131.6 192.6L137.0 190.1L142.4 187.4L147.8 184.8L153.2 182.1L158.6 179.4L164.0 176.6L169.4 173.8L174.8 171.0L180.2 168.2L185.6 165.3L191.0 162.4L196.4 159.4L201.8 156.5L207.2 153.4L212.6 150.4L218.0 147.3L223.4 144.2L228.8 141.0L234.2 137.8L239.6 134.6L245.0 131.3L250.4 128.0L255.8 124.7L261.2 121.3L266.6 117.9L272.0 114.4L277.4 110.9L282.8 107.3L288.2 103.8L293.6 100.1L299.0 96.5L304.4 92.7L309.8 89.0L315.2 85.2L320.6 81.3L326.0 77.5L331.4 73.5L336.8 69.5L342.2 65.5L347.6 61.4L353.0 57.3L358.4 53.2L363.8 48.9L369.2 44.7L374.6 40.4L380.0 36.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="275.7" cy="112.0" r="7" fill="#facc15"/><circle cx="213.3" cy="150.0" r="7" fill="#fb8b8b"/><circle cx="167.7" cy="174.7" r="7" fill="#34d399"/><text x="225.278" y="168" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">70%: tarde</text><text x="179.695" y="190.7" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">63%: a tempo</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M56.0 226.0L61.4 223.8L66.8 221.6L72.2 219.3L77.6 217.0L83.0 214.7L88.4 212.4L93.8 210.0L99.2 207.6L104.6 205.2L110.0 202.7L115.4 200.3L120.8 197.7L126.2 195.2L131.6 192.6L137.0 190.1L142.4 187.4L147.8 184.8L153.2 182.1L158.6 179.4L164.0 176.6L169.4 173.8L174.8 171.0L180.2 168.2L185.6 165.3L191.0 162.4L196.4 159.4L201.8 156.5L207.2 153.4L212.6 150.4L218.0 147.3L223.4 144.2L228.8 141.0L234.2 137.8L239.6 134.6L245.0 131.3L250.4 128.0L255.8 124.7L261.2 121.3L266.6 117.9L272.0 114.4L277.4 110.9L282.8 107.3L288.2 103.8L293.6 100.1L299.0 96.5L304.4 92.7L309.8 89.0L315.2 85.2L320.6 81.3L326.0 77.5L331.4 73.5L336.8 69.5L342.2 65.5L347.6 61.4L353.0 57.3L358.4 53.2L363.8 48.9L369.2 44.7L374.6 40.4L380.0 36.0"/></circle><text x="56" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">0</text><text x="110" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1</text><text x="164" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">2</text><text x="218" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">3</text><text x="272" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">4</text><text x="326" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">5</text><text x="380" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">6</text><text x="220" y="268" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">meses, com dobra em seis</text></svg>
```

## Dobrar as máquinas não devolve o dia de ontem: a fila fica menor
Vilma queria dobrar tudo. Há um motivo técnico para respeitá-la. Se dois bancos iguais atendem **uma fila só**, com o dobro de chegadas, a demora não volta a ser a mesma: ela melhora.

::: teorema Dobro de chegadas, dobro de atendentes, menos espera
Com chegadas ao acaso e atendimento de duração média $S$ em distribuição exponencial, o tempo de resposta com um atendente é $S/(1-u)$. Com dois atendentes iguais, fila única e o dobro de chegadas, o uso $u$ é o mesmo, e o tempo é $S/(1-u^2)$.
:::

::: demonstracao
Conte quantos pedidos há no sistema com dois atendentes. De 0 para 1, as chegadas entram no ritmo $\lambda$ e um atendente libera no ritmo $1/S$. A razão entre as chances de haver 1 e 0 pedidos é $\lambda S = 2u$. Daí em diante os dois trabalham, e cada razão é $\lambda S/2 = u$. As chances são $p_0$, $2u\,p_0$, $2u^2 p_0$, e assim por diante. A soma vale 1, o que dá $p_0 = (1-u)/(1+u)$. O número médio é $\sum_n n \cdot 2u^n p_0 = 2u\,p_0/(1-u)^2 = 2u/(1-u^2)$. Pela lei de Little, o tempo é esse número dividido por $\lambda = 2u/S$, e sobra $S/(1-u^2)$.
:::

Com 5 milissegundos e 60% de uso, a demora sai de 12,5 para 7,8. Então Vilma está certa? Em parte. A conta exige que qualquer dos dois possa atender qualquer pedido, e isso vale para leitura em cópias e não vale para gravação. Exige que os dois não conversem, e bancos conversam. Quanto isso custa está em [aula:escalar]. E ela só fala de uma peça: dobrar as outras três continua pagando folga.

## Quanta folga comprar quando ninguém sabe se o dobro vem
A formação de quem trabalha com sistemas ensina a evitar a falta. A de quem cuida do dinheiro ensina a evitar a sobra. As duas têm razão, e existe uma conta que põe as duas na mesma linha.

Chame de $c_f$ o custo de faltar uma unidade de capacidade e de $c_s$ o de sobrar uma. Comece com pouco e pergunte, a cada unidade, se vale comprar mais uma. Ela ajuda se a procura $D$ passar do que você já tem, $k$. Senão, sobra.

$$ c_f \Pr[D > k] > c_s \Pr[D \le k] \quad\Longleftrightarrow\quad \Pr[D \le k] < \frac{c_f}{c_f + c_s} $$

Compre enquanto a desigualdade valer. Pare no primeiro $k$ em que a chance de dar conta alcança a fração da direita.

::: exemplo Três futuros e uma fração
A procura pode ficar em 1,3 vez (chance de 30%), em 2 vezes (50%) ou em 3 vezes (20%). As chances acumuladas são 30%, 80% e 100%.

Se faltar custa **quatro** vezes mais que sobrar, a fração é $4/5 = 80\%$, e você compra para 2 vezes. Se faltar custa **nove** vezes mais, a fração é 90%, e compra para 3. Se sobrar é que custa quatro vezes mais, a fração é 20%, e você fica em 1,3.
:::

```svg alt="Três degraus com a chance acumulada de dar conta: 30% ao comprar 1,3 vez, 80% ao comprar 2 vezes e 100% ao comprar 3. Linhas em 20% e 90%" legenda="Escolha uma linha tracejada e ande para a direita até bater em um degrau. A verde, em que sobrar custa quatro vezes mais, para em 1,3. A vermelha só para em 3."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M56 210H386M56 210V30" stroke="#94a3b8" stroke-width="2"/><rect x="78" y="159.0" width="74" height="51.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="115" y="201" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">30%</text><text x="115" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">1,3x</text><rect x="182" y="74.0" width="74" height="136.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="219" y="120" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">80%</text><text x="219" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">2x</text><rect x="286" y="40.0" width="74" height="170.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="323" y="120" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">100%</text><text x="323" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">3x</text><path d="M56 176.0H386" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="50" y="181" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">20%</text><path d="M56 57.0H386" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="50" y="62" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">90%</text><text x="62" y="49" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">faltar custa nove vezes mais</text><text x="220" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">quanto comprar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M60 57.0H286V204"/></circle></svg>
```

O número que decide não está no gráfico de tráfego. Está na razão entre dois custos que pertencem a pessoas diferentes. Uma máquina parada dói nas finanças todo mês. Um laudo de câncer atrasado dói em uma família, uma vez, e não aparece em painel nenhum. Diga isso em voz alta e a discussão sobre "exagero da engenharia" muda de assunto.

A conta também tem um ponto cego: ela supõe **uma** compra. Se dá para comprar em três vezes, a melhor resposta costuma ser comprar pouco agora e marcar a data da próxima decisão. Essa data é $T \log_2(L/u)$ menos a demora da ampliação. O valor de poder esperar está em [aula:opcoes].

## A frase que Caetano deveria trazer pronta
A resposta de um minuto, escrita e contada. Compare com a da aula curta: as contas são as mesmas, e entraram a data e o "medido como".

*"O banco de dados é o primeiro a encher. Hoje ele está em 60% no pico, medido no teste de março. Se o volume dobra em seis meses e cresce aos poucos, ele passa de 80% entre o segundo e o terceiro mês, e não no sexto. Eu poria duas réplicas só de leitura, com alguns segundos de atraso no extrato, e o saldo da hora de pagar fica no principal. Isso depende de um número que não temos: a equipe estima que 70% dos pedidos só leem. Peço duas semanas para medir. Se der menos da metade, troco a réplica por um banco maior. E queria saber de quem veio o seis meses."*

São cinco compromissos em menos de um minuto: a peça, a data, a ação com o preço, o dado com o prazo e o que muda. A última frase é a que as pessoas esquecem, e a próxima parte explica por que ela merece cuidado.

## Quatro respostas para a mesma pergunta, da fraca à que contrata
A grade abaixo é da aula, e não de uma empresa. Serve para você se ouvir.

| Nível | O que a pessoa diz | O que a banca conclui |
|---|---|---|
| Fraca | "A gente põe em nuvem e escala automaticamente" | Não sabe o que está atrás |
| Média | "O banco é sempre o gargalo; poria um cache" | Tem repertório, e não olhou este caso |
| Boa | "O banco vai a 120%. Réplica, com atraso de segundos. Falta medir a leitura" | Calcula, escolhe, sabe o que não sabe |
| Muito boa | A anterior, mais: "passa de 80% no terceiro mês; o alerta precisa tocar já; e quem decide a ordem das ondas?" | Pensa no tempo e nas pessoas, e devolve a escolha a quem é dono dela |

Entre a média e a boa há uma conta. Entre a boa e a muito boa há uma pergunta feita a outra pessoa. É por isso que estudar mais tecnologia leva muita gente até o terceiro degrau e não passa dele.

## Quatro dados, nesta ordem
A aula curta lista três dados para pedir. Se a banca der tempo para só um, qual?

1. **O uso de cada peça hoje, no pico.** Sem ele, não existe conta. É o que mais falta, porque quase todo painel mostra média.
2. **De onde vem o crescimento.** Clientes novos parecidos com os atuais multiplicam tudo por igual. Uma carteira diferente muda a mistura. Os mesmos clientes consultando mais mudam só a leitura.
3. **A forma até lá.** Ondas, rampa ou degrau, e quem decide.
4. **Quanto demora ampliar cada peça.** É o número que transforma uso em alerta, e costuma depender de compras, e não de engenharia.

Um padrão ajuda a escolher: peça primeiro o dado que **mudaria a peça**, depois o que mudaria a data, e por último o que mudaria o tamanho. Foi o que Ondina fez com "quantos são biópsia?".

Georgios Andreadis e colegas, em Delft e Amsterdã, entrevistaram oito pessoas que planejam capacidade em nuvens comerciais e científicas. A maioria descreveu um processo cheio de palpite e de leitura visual de painéis, e nenhuma usava ferramenta própria para isso. Entre as histórias de fracasso, uma se repetia: errar a **proporção** entre recursos, de modo que um acabava muito antes dos outros [@andreadis2021, p. 4 e 20]. São oito entrevistas, com gente escolhida pelos próprios autores. Mesmo assim, o erro que elas contam é o desta aula: acertar o total e errar a mistura.

# quebre
## "Dobra a cada cem dias": o dobro que ajudou a derrubar um setor
No fim dos anos 1990, repetia-se nos Estados Unidos que o tráfego da internet dobrava a cada cem dias. A frase estava em relatório do governo, em revista de negócios, em plano de empresa. Dobrar a cada cem dias é multiplicar por 12,5 em um ano. Andrew Odlyzko, que mediu o tráfego com os dados que conseguiu juntar, encontrou outra coisa: ele dobrava mais ou menos **uma vez por ano** desde 1997 [@odlyzko2003, p. 1-4].

Os dois ritmos parecem primos no primeiro trimestre. Em três anos, um multiplica por 8. O outro, por quase 2.000.

```svg alt="Barras em três anos. Dobrando a cada cem dias: 13, 158 e 1.978 vezes. Dobrando a cada ano: 2, 4 e 8 vezes" legenda="Compare as duas cores em cada ano. A altura conta quantas vezes o volume dobrou, e não o volume: em escala comum, a barra azul do terceiro ano sumiria."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">dobra a cada cem dias</text><text x="14" y="48" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">dobra a cada ano</text><rect x="36" y="170.9" width="32" height="51.1" rx="4" fill="#fb8b8b"/><rect x="74" y="208.0" width="32" height="14.0" rx="4" fill="#6aaeff"/><text x="52" y="162.901" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">13x</text><text x="90" y="200" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2x</text><text x="70" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">1 ano</text><rect x="152" y="119.8" width="32" height="102.2" rx="4" fill="#fb8b8b"/><rect x="190" y="194.0" width="32" height="28.0" rx="4" fill="#6aaeff"/><text x="168" y="111.801" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">158x</text><text x="206" y="186" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">4x</text><text x="186" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">2 anos</text><rect x="268" y="68.7" width="32" height="153.3" rx="4" fill="#fb8b8b"/><rect x="306" y="180.0" width="32" height="42.0" rx="4" fill="#6aaeff"/><text x="284" y="60.7017" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1.978x</text><text x="322" y="172" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">8x</text><text x="302" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">3 anos</text><path d="M14 222H386" stroke="#94a3b8" stroke-width="2"/></svg>
```

O caso ensina porque a frase não era uma mentira inventada do nada. Em 1995 e 1996, o tráfego cresceu mesmo naquele ritmo, partindo de quase nada. A internet mudou de ritmo, e a frase não. O relatório do governo, de 1998, citava um documento de 1997, que mostrava dados até o fim de 1996 [@odlyzko2003, p. 5]. Outra parte da confusão era de unidade: muitas das declarações da maior operadora falavam em **capacidade instalada**, e foram repetidas como **tráfego** [@odlyzko2003, p. 6].

Gregory Sidak, ao estudar o colapso, acrescenta quem ganhava. A empresa que mais repetia o número era quase a única que podia conferi-lo, porque os dados eram segredo comercial. Segundo ele, as rivais investiram bilhões em rede confiando nela [@sidak2003, p. 228-230]. Um setor inteiro comprou capacidade para um crescimento que existia no comunicado de uma concorrente.

Quem perdeu? Odlyzko fala de perdas financeiras enormes e de vidas profissionais desfeitas, e de fortuna para alguns [@odlyzko2003, p. 5]. A escolha técnica estava correta para o número recebido. Ninguém perguntou com que data ele tinha sido medido.

::: limite O que discutir nesse caso
Sidak conta, em nota, que empresas do setor o contrataram para analisar a fraude e o autorizaram a usar o material. Outras causas pesaram: crédito fácil, regra mal desenhada, fraude contábil. Odlyzko diz que o número foi parte da bolha, e não a sua causa única. As próprias estimativas dele têm faixas largas: 80 a 140 mil terabytes por mês em 2002.
:::

**A pergunta que teria valido bilhões** cabe em qualquer sala: "dobrou quando, medido onde, e o que exatamente foi contado?".

## Perguntar de onde veio o número é um ato político
Volte à Cajueiro. Leôncio disse "o volume dobra". A compra foi conduzida por ele, e o conselho a aprovou com base nesse dobro. Se o número for menor, a compra saiu cara. Ondina ainda não sabe disso. Ela vai perguntar "de onde vem o 3.000?" na frente dos colegas dele.

O que está em jogo para cada pessoa, dito com generosidade:

| Pessoa | O que ela protege | O que a pergunta pode custar a ela |
|---|---|---|
| Leôncio, da compra | A palavra que deu ao conselho | Parecer que exagerou |
| Quirina, da tecnologia | Uma verba que o dobro ajuda a pedir | Perder o melhor argumento do ano |
| Baltazar, das operações | A equipe que vai receber o trabalho | Ouvir que falta gente e ser cobrado por não ter avisado |
| Ondina, candidata | A vaga | Parecer desconfiada antes de ser contratada |

Quirina e Leôncio torcem pelo dobro por motivos diferentes. Baltazar torce contra. Ninguém está mentindo. É a situação comum em que **o número é útil demais para ser examinado**.

O problema tem pesquisa. Özalp Özer, Yanchong Zheng e Kay-Yut Chen montaram um jogo em laboratório: uma empresa conhece a demanda, outra decide quanta capacidade construir, e a primeira tem interesse em exagerar, porque não paga pela sobra. A teoria dizia que ninguém acreditaria em ninguém. As pessoas cooperaram mais do que isso, e a confiança apareceu em graus, em vez de tudo ou nada [@ozer2011]. Lemos só o resumo. A leitura para a sala é da aula: exagero é o esperado quando quem prevê não paga pela sobra, e boa parte das pessoas ainda assim fala perto da verdade.

O caso mais bem medido vem dos transportes. Bent Flyvbjerg e colegas compararam a demanda prevista com a real em 210 obras de 14 países, o Brasil entre eles. Em trilhos, nove em cada dez previsões eram altas demais, e a média superestimava em 106%: na prática, veio menos da metade das pessoas. Em estradas, o erro ia para os dois lados, e metade das obras errou por mais de 20% [@flyvbjerg2005, p. 3-9]. A explicação dos autores para a diferença é a disputa por verba: os projetos de trilho competiam mais por dinheiro, e a previsão era parte da competição [@flyvbjerg2005, p. 13-15].

Ponha esse achado ao lado do de Bloom, que viu quase só ruído. Os dois podem estar certos. **Com pouco em disputa, o erro vai para todo lado. Quando a previsão serve para ganhar a verba, ele escolhe um lado.** A união das duas coisas é nossa. Ela dá uma pergunta prática: o que acontece com quem fez a previsão, se ela falhar?

### Três jeitos de perguntar, e o preço de cada um
**"Esse número está inflado?"** Pode ser verdade. Obriga Leôncio a se defender, e a sala passa a discutir a honra dele.

**Não perguntar, e resolver depois.** Preserva o clima. Se o dobro não vier, o desenho leva a culpa. E a banca anota que ela não notou.

**"Refiz a conta com metade do crescimento e a assinatura continua sendo a primeira a encher. Então o plano aguenta o número errado. Para acertar a data, eu queria os pedidos deles, mês a mês, do último ano. Quem tem isso?"** Aqui a pergunta vem depois de uma prova de que a resposta não vai derrubar ninguém. Leôncio pode dizer "eu trago" sem perder nada.

A terceira é a melhor, e também cobra. Ondina abriu mão de dizer em voz alta que desconfia. Se o histórico mostrar que a concorrente encolheu, ela terá sabido cedo e falado baixo, e alguém pode cobrar isso dela.

::: exercicio Reescreva sem acusar e sem esconder
Em uma entrevista, o diretor comercial diz: "vamos triplicar em um ano, o mercado inteiro sabe". Você acha improvável. Escreva a sua fala, em até quatro frases.
:::
::: solucao
Uma versão: "Triplicar em um ano é dobrar a cada sete meses e meio, mais ou menos. Vou desenhar para isso, e dizer o que muda se for só o dobro. Quanto vocês cresceram nos últimos quatro trimestres? Com esse histórico, eu digo o que comprar agora e o que deixar para decidir em junho."

A conta: $12 \div \log_2 3 \approx 7{,}6$ meses.

**Correção, de 0 a 5.** Converte o anúncio em tempo de dobra ou em data (1). Pede um dado passado e nomeia qual (1). Mostra o que faz se o número for menor (1). Não chama a pessoa de exagerada, nem por ironia (1). Não finge concordar (1). Se a fala só tem elogio e pergunta, sem conta nenhuma, dê no máximo 2.
:::

**Um degrau acima.** A principal confere a origem do número. Quem dirige olha para si: "o que eu fiz com a última pessoa que me trouxe uma previsão baixa?". Se ela perdeu a verba, os próximos números já chegam altos, e a culpa disso não é de quem prevê.

## Quatro pessoas prudentes também fabricam um dobro
O número de Leôncio veio de fora. Existe outro que nasce dentro de casa, e ninguém o inventou. A área comercial prevê 1.000 pedidos e informa 1.200, por segurança. O produto recebe 1.200 e pede capacidade para 1.440. A engenharia acrescenta seus 20%, e a infraestrutura, os dela. A conta final:

$$ 1{,}2^4 = 2{,}07 $$

**Quatro folgas de 20% fazem um dobro.** Cada pessoa agiu com cuidado e contaria isso com orgulho. Ninguém na cadeia sabe que o número já vinha engordado, porque a folga viaja sem etiqueta.

Um relato de setembro de 2026, escrito por quem trabalhou nesse processo em uma grande empresa de tecnologia não identificada, descreve o mesmo: reservas razoáveis em cada equipe, somadas em centenas delas, inflavam a procura sem que se pudesse rastrear onde [@leaddev2026]. É a experiência de uma pessoa, sem número publicado. O mecanismo, porém, tem estudo antigo.

Hau Lee, V. Padmanabhan e Seungjin Whang explicaram em 1997 por que os pedidos ficam mais exagerados a cada elo de uma cadeia de fornecimento, mesmo quando todo mundo é racional. Uma das quatro causas que eles apontam aparece quando falta produto: se o fornecedor divide o pouco que tem na proporção do que cada um pediu, pede-se mais do que se precisa. Quando a falta acaba, os pedidos somem [@lee1997]. Troque "produto" por "capacidade" e você tem a semana seguinte ao anúncio de um corte.

Repare no que isso faz com a boa intenção de Ondina. Se ela disser em uma reunião "a assinatura vai faltar", cada posto de coleta passa a marcar biópsia como urgente. A falta anunciada **cria** procura. Por isso a regra de quem espera precisa sair junto com a notícia, e não uma semana depois.

Três hábitos ajudam, e os três são desta aula. Peça o número **sem folga** e a folga em outra coluna, com nome. Ponha uma folga só, no fim, escolhida por quem paga. E, quando alguém trouxer um número menor que o do ano passado, agradeça em voz alta e não corte a verba na mesma reunião.

## Quando a peça que limita tem nome e sobrenome
"O limite é a assinatura" quer dizer Firmino, Ivone, Custódio e Marta, os quatro patologistas. A frase técnica cai sobre pessoas.

Baltazar reage como muita gente reagiria: "o Firmino sempre foi lento". Ondina tem três saídas.

**Aceitar a deixa.** "É uma questão de produtividade." Ganha Baltazar e perde os quatro. E está errada: com 83% de uso, a equipe não está lenta. Está quase cheia.

**Desviar.** "Isso é com vocês, eu cuido do sistema." É educado, e abandona a conta que ela mesma fez.

**Trocar a pergunta, com o número na mão.** "Quatro pessoas a 83% não têm folga para 3,7 vezes, trabalhem como trabalharem. Antes de falar de velocidade, eu olharia o que passa pela mão delas sem precisar. Quanto tempo do dia é laudo, e quanto é procurar lâmina, digitar e responder telefone?"

A terceira custa. Baltazar foi contrariado diante de dois colegas. E Ondina se comprometeu com uma medida do trabalho dos outros, que pode virar vigilância se ninguém disser para que serve. Quem mede avisa antes, mede a tarefa e não a pessoa, e mostra o resultado primeiro a quem foi medido. [aula:restricao] trata da restrição que é gente.

Aqui existe um limite que nenhum desenho atravessa. No Brasil, o laudo de anatomia patológica é ato privativo de médico, e a assinatura precisa ser de quem fez o exame; ninguém pode entregar laudo assinado por quem não participou [@cfm2017, art. 10]. A distância é permitida: a telepatologia tem regra própria, com médico especialista responsável e consentimento do paciente [@cfm2019, art. 1 a 4]. Portanto, "automatizar a assinatura" está fora da mesa. "Distribuir lâminas digitais para especialistas de outras cidades" está dentro. Lemos esses artigos em 30 de dezembro de 2026; antes de decidir, confirme a redação vigente com o jurídico.

::: exercicio A frase que ninguém preparou
A banca pergunta: "então a solução é contratar oito médicos?". Você não sabe quanto custa, nem se existem. Responda em até cinco frases.
:::
::: solucao
Uma versão: "Pela conta, faltam 370 biópsias por dia, o que dá mais de oito pessoas no ritmo de hoje. Não sei se dá para contratar isso em seis meses, e desconfio que não. Eu dividiria em três: tirar da mão deles o que não é laudo, ler a distância com parceiros e atrasar a onda que traz mais biópsia. Quem sabe dizer o tempo de contratação é a direção médica, e eu perguntaria a ela antes de prometer. Se nada disso couber, a data da compra precisa mudar, e isso é decisão de vocês."

A conta: $550 - 180 = 370$; no ritmo de $180 \div 4 = 45$ por pessoa, são $8{,}2$ pessoas.

**Correção, de 0 a 5.** Faz a conta e não a esconde (1). Diz o que não sabe e quem sabe (1). Oferece mais de um caminho, e um deles mexe na chegada (1). Devolve à direção a escolha que é dela (1). Não trata as pessoas como peça lenta (1).
:::

**Um degrau acima.** Quem lidera a arquitetura nota que a peça já estava em 83% **antes** do anúncio. Quem dirige pergunta como quatro pessoas chegaram a esse ponto sem que ninguém levasse isso ao conselho que aprovou a compra. Talvez alguém tenha levado.

## Aumentar a peça também aumenta a procura
Suponha que tudo dê certo e o laudo passe de dez dias para dois. O que acontece com os pedidos de biópsia? Provavelmente sobem. O médico que evitava pedir porque demorava volta a pedir.

Gilles Duranton e Matthew Turner mediram isso onde havia dados de sobra: as rodovias interestaduais de áreas metropolitanas dos Estados Unidos, em 1983, 1993 e 2003. Uma área com 10% mais faixas tinha perto de **10% mais quilômetros rodados**; a estimativa preferida deles é de 1,03 para 1 [@duranton2011, p. 35]. A estrada nova enche. O congestionamento volta ao que era. Eles usaram mapas antigos de ferrovias e de expedições para separar causa de coincidência, porque estrada também se constrói onde já há trânsito.

Um laboratório não é uma rodovia, e dado em computador menos ainda. Há casos em que a procura não reage: ninguém faz mais exame porque o sistema do convênio ficou rápido. Use o estudo para uma pergunta: **"esta espera está segurando alguém?"**. Se estiver, o dobro que você planejou é o piso.

Isso também muda quem precisa estar na sala. Se a procura reage à velocidade, a pessoa que responde pela conta do convênio tem de saber antes, e não pela fatura.

## GitHub, 2026: um plano de dez vezes que ficou pequeno em quatro meses
Em outubro de 2025, o GitHub começou a executar um plano para ter dez vezes mais capacidade. Em fevereiro de 2026, a empresa concluiu que precisava desenhar para trinta vezes. O motivo dado foi o uso de agentes de programação, que acelerou a partir da segunda metade de dezembro [@github2026a].

Em 17 de agosto, o serviço ficou 7 horas e 47 minutos com problemas. O tráfego chegou a um novo pico, e uma peça de infraestrutura em um dos centros de dados não acompanhou. A empresa diz que nenhuma mudança de código causou a parada: faltou capacidade em uma peça antes que a procura chegasse. De abril até ali, os registros de código por mês tinham ido de 1,4 para 2,9 bilhões [@github2026b]. **O volume dobrou em quatro meses.**

Três coisas servem para a sua resposta.

- **O plano existia, e era enorme.** Foram mais de 3 milhões de núcleos acrescentados desde a primavera do hemisfério norte. O dobro encontrou a peça que ninguém tinha posto na lista.
- **A volta piorou.** Erros em um serviço dispararam repetições automáticas nos programas dos clientes, e foi preciso conter isso antes de religar [@github2026b]. O mecanismo está em [aula:cascata].
- **O que mudou depois foi pequeno e chato.** A empresa passou a revisar os alertas de menor prioridade, em busca de peças que cairiam em um pico repentino. É a lista de Ondina, feita depois.

É a empresa contando a própria falha, sem auditoria de fora. Ela tem interesse em atribuir a queda ao sucesso do produto. Os fatos de data e duração são conferíveis; a explicação completa, não.

## O dobro pedido três dias antes
Em 2013, a 72 horas da estreia do site de seguros de saúde do governo dos Estados Unidos, a agência responsável pediu à empresa contratada que **dobrasse a capacidade**. Vieram cinco vezes mais pessoas do que o previsto. E, segundo o depoimento da inspetoria ao Senado, os problemas iam além da capacidade: a porta de entrada do site e defeitos no programa derrubavam quem passava [@senado2016].

Leia as três frases juntas. Dobrar não cobria o quíntuplo. Dobrar não consertava o defeito. E o pedido de dobrar, naquele momento, foi o jeito que as pessoas acharam de agir sem dizer "não está pronto". Pedir máquina é a forma mais aceitável de dar uma má notícia pela metade. Se a sua resposta para tudo é "dobrar", verifique o que você está evitando dizer.

## Quem fica de fora quando não cabe todo mundo
Entre o dia 14 e o dia em que a solução fica pronta, a Cajueiro não dará conta. Alguém vai esperar. Se ninguém decidir quem, a fila decide, e a fila comum é injusta de um jeito específico: atende quem chegou antes, e chega antes quem mora perto.

Ondina pode trazer as opções em vez da resposta.

| Regra | Quem ganha | Quem perde | Quem precisa concordar |
|---|---|---|---|
| Ordem de chegada | Quem colhe cedo, perto da sede | Postos do interior, com transporte às dez | Ninguém, e por isso ela vence por inércia |
| Suspeita de câncer primeiro | Quem tem mais a perder com a demora | Quem tem um caso leve, por semanas | Direção médica |
| Contrato com multa primeiro | O caixa da empresa | Paciente particular sem contrato | Diretoria, em ata |
| Segurar a compra da onda grande | A equipe e os pacientes atuais | O plano de Leôncio | Conselho |

A terceira linha é legal, comum e difícil de dizer em voz alta. É por isso que ela precisa estar na tabela. A arquiteta não escolhe a linha. Ela **impede que a escolha seja feita pelo padrão do sistema**, que alguém digitou às pressas dois anos atrás.

## A mesma pergunta em uma sala de diretoria
Imagine que a vaga fosse para dirigir as operações e a tecnologia da Cajueiro. A banca faz a mesma pergunta: "o volume dobra em seis meses, o que você faz?". A resposta de Ondina continuaria certa e soaria pequena.

| Tema | Resposta de principal | Resposta de diretora |
|---|---|---|
| O limite | "A assinatura passa do teto no dia 14" | "Compramos um problema que ninguém pôs no preço. Vou ao conselho com ele antes da primeira onda" |
| O número | "Quero o histórico mês a mês" | "Quero saber o que acontece com quem trouxe esse número se ele falhar" |
| As pessoas | "Tirar da mão delas o que não é laudo" | "Falo com os quatro nesta semana, antes que saibam por um slide. E digo o que ainda não sei" |
| O dinheiro | "Isto custa X e resolve até tal uso" | "Tenho três datas para gastar, e só a primeira precisa ser aprovada hoje" |
| O que não fazer | "Não mexo no cadastro" | "Suspendo a promessa de prazo para convênio novo, e assumo a conversa com o comercial" |

A principal mostra que sabe achar a peça. A diretora mostra que sabe **mudar a chegada, distribuir o custo e responder por quem perde**. O erro comum de quem vai de uma vaga para a outra é levar mais detalhe técnico para provar que ainda sabe. A sala já supõe que sabe. O que ela quer ouvir é quem você chamaria, o que você pararia e o que diria aos quatro patologistas.

E há a frase que soa bem nas duas salas, porque é verdadeira nas duas: "não sei o custo da contratação, e vou descobrir com a direção médica até quinta. O que já sei é que a data atual não fecha".

## Quando esta aula atrapalha
- **O uso está em 10%.** O dobro leva a 20%. Dez minutos de conta são dez minutos perdidos. Diga "cabe" e siga.
- **Ampliar é instantâneo e barato.** Em um serviço que cresce sozinho e cobra por uso, a pergunta vira custo, e a aula é [aula:custo60]. Confira antes o que está atrás dele: quase sempre há uma peça que não cresce sozinha.
- **O anúncio é um teste de calma.** Às vezes a banca só quer ver se você pergunta antes de desenhar. Uma conta de trinta segundos resolve, e a palestra sobre logaritmos perde a sala.
- **A empresa pode não existir em seis meses.** Para quem está começando, gastar com o dobro que talvez venha é pior do que ficar lento no dia em que ele vier.

# agora
## A folha de meia página que você preenche antes de opinar
Leve em branco para o treino e preencha em cinco minutos. A do laboratório Cajueiro serve de exemplo.

| Campo | Na Cajueiro |
|---|---|
| O que dobra, na palavra de quem anunciou | "Pedidos por dia", de 3.000 para 6.000 |
| Quem anunciou, e quando mediu | Leôncio; número do contrato, sem data |
| Forma até lá, e quem decide | Seis ondas iguais; o conselho |
| Primeira peça a encher, com uso e dia | Assinatura, 83% hoje, dia 14 |
| Segunda peça | Envio da noite, dia 121 |
| Refeita com metade do crescimento | A assinatura continua a primeira |
| Uma ação que muda a peça | Tirar das patologistas e dos patologistas o que não é laudo |
| Uma ação que muda a chegada | Deixar a onda com mais biópsia por último |
| O dado que mais mudaria a resposta | Biópsias por mês, no último ano, nas duas empresas |
| Quem perde enquanto não fica pronto | Paciente do interior, pela fila comum |

A linha "refeita com metade" é a que mais economiza discussão. A última é a que mais gente deixa em branco.

## Exercícios
::: exercicio 1. Três peças, um anúncio
Um serviço de aluguel de bicicletas vai de 40 para 80 retiradas por minuto na hora cheia. O aplicativo aguenta 300. A liberação da trava aguenta 100. A cobrança aguenta 60, e só dois terços das retiradas geram cobrança. Quem enche primeiro?
:::
::: solucao
Aplicativo: $80 \div 300 = 27\%$. Trava: $80 \div 100 = 80\%$. Cobrança: dois terços de 80 são 53,3, e $53{,}3 \div 60 = 89\%$. A cobrança enche primeiro, sem passar do limite. Quem esqueceu os dois terços encontra 133% e compra o que não precisa. O fator de visitas também **diminui** a carga.
:::

::: exercicio 2. A data
O uso é de 45%, a meta é de 75%, e o volume dobra a cada 9 meses. Em quantos meses a meta é atingida? A ampliação demora 4 meses. Em que uso o alerta deve tocar?
:::
::: solucao
$9 \times \log_2(75/45) = 9 \times 0{,}737 = 6{,}6$ meses. O alerta: $75\% \times 2^{-4/9} = 55\%$. Confira: de 55% a 75% são $9 \times \log_2(75/55) \approx 4$ meses.
:::

::: exercicio 3. A peça que quadruplica
Um processo noturno leva 1 hora na parte que cresce em linha reta e 1 hora na parte que compara pares. A janela é de 7 horas. Quantas vezes o volume pode crescer antes de estourar? E se alguém eliminar a comparação de pares, trocando-a por outra hora em linha reta?
:::
::: solucao
Com fator $x$, o tempo é $x + x^2$. Igualando a 7, $x = (-1 + \sqrt{29})/2 \approx 2{,}19$. O próximo dobro cabe, com 6 horas, e o seguinte pediria 20. Sem os pares, o tempo é $2x$, e o limite sobe para 3,5 vezes. Mudar a forma do crescimento valeu mais que dobrar a máquina: com o dobro de velocidade e os pares, o limite seria $x + x^2 = 14$, ou $x \approx 3{,}27$.
:::

::: exercicio 4. A resposta falada, em noventa segundos
Grave a sua resposta para "o volume dobra em um ano, o que quebra?", usando um sistema que você conhece. Não use dado sigiloso de empresa nenhuma: troque os nomes e as proporções. Depois ouça com a grade.
:::
::: solucao
**Correção, de 0 a 5.** Pergunta o que dobra, ou declara a hipótese (1). Nomeia uma peça, com o uso de hoje e o do dobro (1). Dá uma data diferente da data do dobro, ou explica por que é a mesma (1). Diz um preço da ação proposta (1). Pede um dado e diz o que muda com ele (1).

Perca um ponto se listar mais de três peças sem ordem, e um se disser "escala automaticamente" sem dizer o que está atrás.
:::

## Um caso de qualificação: a serra, o feriado e o parceiro novo
**Os dados.** A Serra Azul é uma empresa fictícia de ônibus entre cidades. Hoje é 1º de junho.

- Na véspera de feriado, ela vende 90 passagens por minuto. A média do ano é 12.
- O meio de pagamento é contratado para 150 por minuto. Mudar o contrato leva três meses.
- O banco de dados que segura a poltrona faz 1.000 operações por minuto, segundo um teste de um ano e meio atrás, com cem usuários simulados que esperavam cada resposta.
- Cada venda de hoje faz três buscas de poltrona e uma reserva.
- Jurema, do comercial, diz: "em 1º de outubro entra um parceiro, e as vendas dobram". O feriado seguinte é dia 12 de outubro.
- Quem compra pelo parceiro faz oito buscas antes de cada compra. O dado é do próprio parceiro.
- Wagner, das finanças, diz: "crescemos 25% ao ano, e não 100%". Os quatro últimos trimestres foram 5%, 6%, 5% e 7%.

**As perguntas.** (a) Quem tem razão, Jurema ou Wagner? (b) Que peças passam do limite, e quando? (c) O que você decide até o fim de junho? (d) O que dirá a Jurema, que já anunciou a data ao parceiro?

::: solucao Uma resposta defensável, com as contas
**(a)** Os dois. O histórico composto dá $1{,}05 \times 1{,}06 \times 1{,}05 \times 1{,}07 = 1{,}25$. Wagner fala do crescimento orgânico; Jurema, de um degrau. Eles se somam. Quem escolhe um dos dois perde metade da resposta.

**(b)** Pagamento: $90 \div 150 = 60\%$ hoje, e $180 \div 150 = 120\%$ no feriado. Banco de poltronas: hoje, $90 \times 4 = 360$ operações, 36%. As compras do parceiro valem nove cada uma, e somam $90 \times 9 = 810$. O total é 1.170, ou 117%. Quem dobrou os 36% previu 72% e dormiu tranquilo. As duas peças passam no mesmo dia, 11 de outubro, em degrau. E os 1.000 vieram de um teste que esperava as respostas: trate-os como teto otimista.

**(c)** O pagamento manda no calendário. Três meses antes de 1º de outubro é **1º de julho**. O pedido sai em junho, antes de qualquer certeza sobre o parceiro. Para o banco de dados, a saída barata é passar menos vezes: guardar o resultado da busca do parceiro por um minuto. Se quatro em cada cinco buscas forem atendidas assim, cada compra passa a valer $1{,}6 + 1 = 2{,}6$ operações, e o total fica em $360 + 234 = 594$, ou 59%. O preço é alguém ver uma poltrona livre que acabou de ser vendida, e só descobrir na reserva. O teste precisa ser refeito em agosto, com chegadas que não esperam.

**(d)** "Dá para entrar em outubro, e eu preciso de duas coisas até dia 20: o histórico de compras deles por minuto em véspera de feriado e a sua assinatura no pedido ao meio de pagamento. Se um dos dois atrasar, a data segura é 13 de outubro, depois do feriado. Prefiro que você saiba hoje."

**Outra resposta que também defende bem:** entrar em 13 de outubro desde já, com o feriado seguinte como estreia grande. Perde o maior fim de semana do trimestre e tira o risco das duas peças de uma vez. É melhor se a multa por fila no feriado for alta ou se o parceiro não entregar o histórico.

**Correção, de 0 a 10.** Junta os dois crescimentos em vez de eleger um (2). Usa o pico (1). Calcula as visitas do parceiro separadas (2). Desconfia do teste antigo e diz por quê (1). Chega a 1º de julho (2). Fala com Jurema sem culpá-la e sem esconder a condição (1). Diz o que faria mudar de ideia (1).
:::

## Uma pesquisa pequena que cabe em três meses
**Pergunta.** Quem recebe um anúncio de crescimento escolhe a peça certa com mais frequência quando ele vem como data do que quando vem como fator?

**Método.** Um experimento com 120 pessoas que trabalham com sistemas, sorteadas em quatro grupos. Todas leem o mesmo caso, com cinco peças. O crescimento vem como "dobra em seis meses" ou "cada peça chega ao limite em...", e a mistura muda ou não muda. **Medidas:** a peça escolhida, a data estimada e o dado pedido. **Análise:** proporção de acertos por grupo, com intervalo, e uma regressão com anos de experiência.

**Ameaças à validade.** Ler um caso no papel é mais calmo que ouvir uma banca. Quem aceita participar pode gostar de conta. O grupo que recebe datas recebe parte da conta pronta, e por isso uma quinta condição, com as datas embaralhadas, ajuda a separar clareza de resposta entregue. Registre a análise antes de ver os dados.

## A mensagem do dia seguinte, quando a conta saiu errada
Você saiu da sala, refez a divisão no ônibus e viu que trocou o uso de duas peças. Mande a correção no mesmo dia, em quatro linhas:

*"Obrigada pela conversa. Refiz a conta do caso e corrijo um ponto: a peça que enche primeiro é a cobrança, com 89%, e não a trava, com 80%. A ação que propus mudaria: eu começaria pelo contrato de cobrança, que demora mais. O resto fica como falei."*

Ela diz o erro, o número certo e **o que muda na decisão**. Não pede desculpas três vezes, nem anexa um estudo de dez páginas. Há um preço: talvez ninguém tivesse notado. Se a troca não muda nada do que você propôs, uma linha é suficiente, e o silêncio também é aceitável. Se muda, mande. [aula:corrigirfonte] trata do hábito, e a decisão de falar é a mesma que você tomaria no trabalho.

## Para a segunda-feira
1. Escolha um serviço seu e escreva o uso **no pico** de cada peça. Se só existir média, esse é o achado.
2. Para a peça mais cheia, pergunte quanto demora ampliá-la, do pedido até funcionar.
3. Calcule o alerta com $L \cdot 2^{-D/T}$ e compare com o que está configurado.
4. Procure o trabalho noturno que compara tudo com tudo.
5. Pergunte a quem vende quais datas do próximo semestre ninguém contou para a tecnologia.

# lembrar
## O que está firme, o que se discute e o que é da aula
**Está provado.** A data do limite com crescimento em ritmo constante, a conta dos pares e a comparação entre um e dois atendentes, dentro das hipóteses escritas ao lado de cada uma.

**Está medido, com limite.** Muita gente subestima o crescimento que se multiplica, e dizer o tempo de dobra e a data diminui o erro. Previsões de demanda erram muito; em trilhos, erraram quase sempre para cima. A contagem de casos escondeu mais de 20% de trabalho em um laboratório. O tráfego total e o do pico cresceram de formas diferentes em 2020.

**É relato de quem viveu.** O que o GitHub conta sobre as próprias quedas e as entrevistas de Andreadis e colegas.

**É da aula.** A união entre os estudos de Bloom e de Flyvbjerg, o teste de dividir o crescimento por dois, a ordem dos quatro dados, os custos do exemplo de Caetano e a tabela da diretora. Nenhum foi testado como receita.

**Até onde lemos.** Das 24 obras citadas nesta aula, duas foram lidas só no resumo: a de Özer e colegas e a de Lee e colegas. Das outras, lemos partes ou o texto inteiro, e cada referência diz o quê.

## Três discussões que continuam
**Planejar ou reagir?** A equipe do Google que escreveu sobre planejamento por intenção chama o plano tradicional de quebradiço: qualquer mudança pequena o derruba, e refazê-lo consome gente. A proposta é declarar o que o serviço precisa garantir e deixar um programa distribuir os recursos [@google2016]. A crítica é boa para quem tem milhares de serviços e máquinas intercambiáveis. Ela não resolve a peça que não se compra em uma tarde: o contrato de pagamento, a licença, a patologista. Quanto mais lenta a ampliação, mais vale prever.

**Errar para mais ou para menos?** David Maia, em dissertação na Universidade Federal de Campina Grande, simulou empresas de comércio eletrônico que reservam máquinas para um ano. A estratégia de comprar com muita sobra deu o pior resultado das quatro, em geral. Entre os dois métodos que ele propôs, um ia melhor quando a previsão era alta demais, e o outro quando era baixa demais [@maia2012, p. 83-87]. A conclusão útil é que **vale conhecer o lado para o qual a sua empresa costuma errar** antes de escolher o método. São simulações, com preços de nuvem de 2012 e até cem clientes. Em saúde ou segurança, a conta teria outro termo: o dano a quem não foi atendido.

**Capacidade extra é desperdício ou seguro?** As pessoas ouvidas por Andreadis e colegas se queixavam de sistemas subutilizados, e uma das causas era pôr a redução do risco em primeiro lugar [@andreadis2021, p. 20]. Quem paga a sobra é um setor, e quem paga a falta é outro. Enquanto for assim, a discussão sobre "folga ideal" será uma discussão sobre quem leva a culpa. Trazer as duas contas para a mesma pessoa muda mais do que qualquer fórmula.

## Perguntas em aberto e como investigar
**Com que frequência a primeira peça a encher é uma que ninguém listou?** *Como investigar:* reunir relatos públicos de incidentes de capacidade e marcar se a peça aparecia em plano anterior. *Ameaça:* a empresa que publica escolhe o que conta.

**Quem prevê a demanda melhora quando também responde pela sobra?** *Como investigar:* comparar previsões e valores reais antes e depois de uma mudança na cobrança interna. *Ameaça:* a mudança costuma vir junto de uma crise.

**O que a equipe que limita sente quando vira número em um slide?** *Como investigar:* entrevistas com quem foi chamado de gargalo, meses depois. Nesta busca, não encontramos estudo que tratasse disso em tecnologia.

## O que faria esta aula mudar de conselho
Se um experimento com profissionais mostrasse que dizer a data piora a escolha da peça, a fala sugerida cairia. Se a maioria dos crescimentos anunciados chegasse em degrau, a fórmula do logaritmo perderia o lugar para um calendário. E, se ampliar qualquer peça passasse a levar minutos, sobraria a parte mais difícil: a mistura e quem fica de fora.

## Leve isto
- "Dobra o quê? Medido onde? Quando?"
- Cada peça tem o seu fator. O anúncio só traz um.
- A data do problema vem antes da data do dobro: $T \log_2(L/u)$.
- Refaça com metade do crescimento antes de discutir a previsão.
- Alerta é meta menos demora.
- Se a peça que limita é gente, fale com ela antes do slide.
- Em uma vaga de diretoria, responda também por quem espera.
