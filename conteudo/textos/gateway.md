# ideia
## "Gateway" nomeia três trabalhos, e as fontes não concordam sobre quais
A primeira passada deu ao gateway três tarefas: identificar, limitar e encaminhar. Quem abre a documentação e os artigos encontra listas maiores. A diferença entre elas é o assunto desta aula.

| Quem descreve | O que põe na entrada |
|---|---|
| Taibi, Lenarduzzi e Pahl, 2018 | Rota, chamada a vários serviços, junção dos resultados, uma API sob medida para cada cliente, autenticação e limite [@taibi2018, p. 223] |
| Chris Richardson, lido em 2026 | Rota simples ou chamada a vários serviços; um gateway por tipo de cliente é a variação que ele chama de BFF [@richardson2026] |
| Microsoft, lida em 2026 | Três usos separados: rotear, agregar e descarregar tarefas comuns [@msgateway2026] |
| Thoughtworks, 2015 a 2017 | Autenticação e limite, sim; transformar dados e processar regras, não [@radar2017] |
| NIST, com atualização de 2026 | Depende do arranjo: tudo no centro, parte no centro ou tudo ao lado de cada aplicação [@nist228, p. 31] |

As duas primeiras linhas juntam o que é igual para todos com o que é feito para um cliente. A quarta proíbe a mistura. A quinta não proíbe nada e mostra o preço de cada escolha. Quando alguém disser "isso vai no gateway", pergunte **qual** dos três trabalhos está na mesa: conferir, encaminhar ou montar resposta.

::: definicao Política comum, necessidade do canal e regra do negócio, nesta aula
Uma decisão é **política comum** quando passa por três testes:

1. **Informação.** Dá para decidir com o que veio no pedido e com o que a própria entrada guarda, como chaves e contadores.
2. **Igualdade.** O modo de decidir é o mesmo para todos os serviços. Os valores podem mudar.
3. **Passagem.** Todo caminho que a decisão precisa proteger passa pela entrada.

É **necessidade do canal** quando existe para uma tela ou um tipo de cliente, e ninguém perde dinheiro, direito ou segurança se outro canal fizer diferente. O resto é **regra do negócio**.
:::

A definição é da aula. A política comum vai para o gateway. A necessidade do canal vai para o BFF. A regra do negócio fica no serviço que responde por ela. O desconto da Luz Comum falhou no primeiro teste e no terceiro: dependia de saber quem é cooperado, e o envio por e-mail não passava pela portaria.

## Duas regras de segurança dos anos 1970 puxam para lados opostos
A discussão "conferir em um lugar só ou em cada serviço" é mais velha que os serviços.

Em 1972, James Anderson escreveu para a Força Aérea dos Estados Unidos um plano de segurança para computadores compartilhados. Ele propôs um **monitor de referência**, uma peça que valida todo acesso. E pôs três condições: ninguém consegue adulterá-la, ela é **sempre** chamada, e é pequena o suficiente para ser analisada e testada até dar confiança [@anderson1972, p. 17].

É a melhor defesa do gateway que existe, e também a melhor crítica a ele. Um gateway que alguns caminhos contornam falha na segunda condição. Um gateway com trezentas regras de cinco times falha na terceira.

Três anos depois, Jerome Saltzer e Michael Schroeder listaram oito princípios de proteção. Um deles pede que todo acesso a todo objeto seja conferido. Outro, chamado de **menor mecanismo comum**, pede o contrário do que um gateway é: reduzir ao mínimo o que é compartilhado por todos e do que todos dependem. A razão deles tem dois lados. Uma peça que serve a todos precisa satisfazer todos. E quem tem a própria cópia não é atingido pelo erro da cópia alheia [@saltzer1975].

Os dois textos estão certos ao mesmo tempo. O que se compartilha fica fácil de conferir e perigoso de errar. Daí o tamanho que a aula defende: **o gateway deve ser tão grande quanto a conferência comum exige, e tão pequeno quanto o medo de errar para todos recomenda.**

## Separar o "como" do "quanto"
Existe uma saída para parte do conflito, e ela também é de 1975. A equipe do sistema operacional Hydra separou **mecanismo** de **política**: o núcleo sabia fazer, e programas de fora diziam o que queria ser feito. O resumo do artigo conta que as decisões que restaram no núcleo existiam para arbitrar pedidos em conflito pelos mesmos recursos físicos, e só até garantir justiça entre eles [@levin1975].

Traduzido para a portaria: o gateway sabe contar pedidos, medir tempo e devolver 429. Quantos pedidos cada rota aguenta, quem sabe é o time do serviço. O mecanismo é comum. O número tem dono.

Guarde a última parte da frase deles. O que precisa ficar no centro é aquilo que **disputa o mesmo recurso**. As vagas de conexão do próprio gateway são um recurso assim. Um time não pode escolher sozinho quantas ocupa.

## A economia dos governos faz a mesma pergunta
O que deve ser decidido pelo governo central e o que deve ficar com cada cidade? Wallace Oates respondeu em 1972 com um teorema que ainda organiza a área. Aqui o lemos em Ron Shani e Yaniv Reingewertz, que o retomam: em condições iguais, o governo local atende melhor às preferências do lugar. O centro ganha quando há economia de escala ou quando o que uma cidade faz transborda para as vizinhas. O teorema supõe que o centro ofereça a mesma coisa a todo mundo [@shani2024, p. 4].

Troque cidade por serviço. Identidade tem escala: ninguém quer escrever a conferência de certificado quinze vezes. Ritmo transborda: um serviço que aceita tudo derruba o banco que os outros usam. Prazo de resposta varia muito de um para outro, e um número único serve mal a quase todos. A parte "Veja rodar" transforma isso em uma conta.

## O que fica nas aulas vizinhas
**[aula:bff]** mostra como o servidor de uma tela deixa de repetir regra. **[aula:bff13]** trata do outro motivo para ter um: guardar o token longe do navegador. **[aula:comporapi]** ensina a juntar respostas com prazo e resultado parcial. **[aula:mesh]** decide se vale levar a conferência para o lado de cada serviço.

**[aula:soa]** conta a história do barramento, o antepassado que cresceu demais. **[aula:breaker]** cuida de parar de chamar quem está caído, e **[aula:descarte]** de escolher quem recusar quando falta capacidade.

Esta aula fica com a fronteira: o que entra na portaria, o que não entra e o que acontece quando ela erra.

# imagine
## A portaria não vê a garagem
A imagem acerta em duas coisas. A conferência é igual para todo mundo, e quem está na portaria não resolve o seu assunto.

**Onde engana.** O prédio parece ter uma porta. Prédios têm garagem, escada de serviço e uma janela que alguém deixou aberta para o cabo da internet. Sistemas têm o mesmo: a tarefa da madrugada, o endereço antigo que ninguém desligou, o serviço que chama o vizinho direto. A catraca protege quem passa pela catraca. O resto precisa de fechadura na sala.

**O que esconde.** A portaria lê o crachá do jeito dela, e a sala lê do jeito da sala. Se o crachá diz "3-A" e a portaria entende terceiro andar enquanto a sala entende bloco 3, a pessoa entrou onde não devia sem ninguém mentir. Dois leitores do mesmo pedido são uma fonte real de falha, e a aula volta a eles.

**Quem não aparece.** Quem foi barrado por engano. O crachá venceu ontem, o sistema não reconhece o nome novo, a fila estava grande e a consulta passou. A portaria conta quem entrou. Quase nunca conta quem desistiu na calçada.

# preveja
## "O limite é 100 por minuto, então ninguém passa de 100 por minuto"
A solução do desafio desta aula avisou do defeito: dois pedidos no fim de um minuto e dois no começo do outro passam juntos. O palpite comum é que isso seja um detalhe. É o dobro do limite. A parte "Veja rodar" prova que o dobro é o pior caso, e que trocar de algoritmo sem escolher o tamanho certo devolve o mesmo dobro.

## "Com quatro cópias do gateway, o limite continua valendo"
Continua valendo **qual** limite? Se cada cópia conta sozinha e usa o número inteiro, o parceiro consegue até quatro vezes o combinado. Se cada uma usa um quarto, o parceiro que respeita o combinado é recusado por azar do sorteio. A frase "temos limite de 100" muda de sentido quando a portaria ganha uma segunda catraca.

## "O gateway já conferiu, então o serviço pode confiar"
Murilo Góes de Almeida revisou 24 estudos sobre autenticação e autorização em microsserviços, no mestrado da UnB. O gateway aparece em 14 deles como mecanismo de proteção. Um chega a dizer que o gateway elimina todas as preocupações de segurança, porque toda interação passa por ele [@almeida2022, p. 32, 34 e 36]. Na mesma revisão, quatro estudos citam como problema o **contorno** do gateway [@almeida2022, p. 45].

O NIST, órgão de padrões dos Estados Unidos, escolheu um lado já em 2019. Se o gateway for o único a conferir, qualquer peça bem posicionada na rede interna chama os serviços sem se identificar [@nist204, p. 19]. O mesmo guia pede atenção a uma crença: quem desenvolve não pode ficar com a impressão de que o gateway vai cuidar de toda a segurança [@nist204, p. 15].

A palavra "porque" do estudo otimista é o ponto fraco. "Toda interação passa por ele" não é uma propriedade do gateway. É uma promessa sobre o resto da rede, e alguém precisa cumpri-la.

## "Um porteiro só economiza"
A medicina tem uma longa experiência com porteiros. Em vários países, a pessoa precisa passar por uma médica ou um médico geral antes de chegar à especialista. Shivani Sripa e colegas reuniram 25 estudos sobre esse arranjo. Com o porteiro, houve menos internações, menos uso de especialistas e gasto menor. Os encaminhamentos foram mais adequados. As pessoas ficaram **menos satisfeitas**. Um dos estudos encontrou sobrevida menor entre pacientes com câncer onde havia porteiro, e a revisão levanta dúvidas sobre a precisão dos diagnósticos feitos na entrada [@sripa2019].

A maior parte dos estudos é dos Estados Unidos, quase não há sorteio de participantes, e as autoras e os autores avisam que é difícil atribuir as diferenças só ao porteiro. O estudo do câncer compara países, e países diferem em muita coisa.

A ponte para software é da aula, e vale como pergunta. Todo porteiro erra de dois jeitos: deixa entrar quem não devia e barra quem devia entrar. O primeiro erro vira incidente e relatório. O segundo costuma aparecer como **economia**: menos pedidos, menos carga, gráfico bonito. Se o seu painel mostra quantos 401 e 429 saíram e não mostra quantos eram de gente legítima, você está medindo metade do porteiro.

## O que se mediu sobre gateways é pouco
O mapeamento de Taibi e colegas encontrou dez trabalhos que implementaram o padrão. As vantagens relatadas são evoluir os serviços sem quebrar clientes e acrescentar funções com facilidade. As desvantagens são gargalo na entrada, mais complexidade, cuidado ao reaproveitar APIs feitas para clientes diferentes e roteamento difícil quando os serviços se multiplicam [@taibi2018, p. 224]. São relatos de quem construiu, e não medidas com grupo de comparação.

André Luiz Lourenço de Andrade montou três arranjos no mestrado da UnB: conferir em cada serviço, conferir no gateway e conferir em um serviço de nuvem. Ele aponta, no gateway, autorização grosseira, ponto único de falha e um salto a mais na rede [@andrade2024, p. 49 e 51]. A ordem de desempenho que o trabalho dá vem de raciocínio sobre saltos de rede, e o texto diz isso [@andrade2024, p. 50].

Não encontramos, nesta busca, estudo que compare a mesma organização com e sem gateway. O que temos são contas que você pode refazer, normas que explicam as trocas e incidentes contados por quem os viveu. A aula usa os três e avisa qual é qual.

# rodar
Os programas desta parte rodam na sua máquina, sem rede, com números inventados. Eles mostram a forma da conta, e não o desempenho de um produto.

## O limite por minuto deixa passar o dobro
O gateway da primeira passada zera a conta de tempos em tempos. Isso se chama **janela fixa**. A outra família de contadores é o **balde de fichas**: cada pedido gasta uma ficha, as fichas voltam em ritmo constante, e o balde tem tamanho máximo.

::: teorema O pior caso de cada contador
Seja $L$ o limite por minuto.

1. Na janela fixa, 60 segundos seguidos podem conter até $2L$ pedidos aceitos, e nunca mais que isso.
2. No balde de tamanho $b$ que repõe $r$ fichas por segundo, um intervalo de $t$ segundos aceita no máximo $b + rt$ pedidos.
:::

::: demonstracao
**Janela fixa.** Um intervalo de 60 segundos toca no máximo dois minutos do relógio. Cada um aceita até $L$, o que dá o teto $2L$. O teto é atingido quando $L$ pedidos chegam no último segundo de um minuto e $L$ no primeiro segundo do seguinte.

**Balde.** No começo do intervalo há no máximo $b$ fichas. Durante ele entram no máximo $rt$. Cada pedido aceito gasta uma, e a conta de fichas não fica negativa. Logo os aceitos não passam de $b + rt$.
:::

```python rodar
LIMITE = 100  # pedidos por minuto


def janela_fixa(pedidos):
    usos, passou = {}, []
    for s in pedidos:
        minuto = s // 60
        if usos.get(minuto, 0) < LIMITE:
            usos[minuto] = usos.get(minuto, 0) + 1
            passou.append(s)
    return passou


def balde(pedidos, tamanho):
    fichas, antes, passou = tamanho, 0, []
    for s in pedidos:
        ganho = (s - antes) * LIMITE / 60
        fichas, antes = min(tamanho, fichas + ganho), s
        if fichas >= 1:
            fichas -= 1
            passou.append(s)
    return passou


def pior_minuto(passou):
    """Maior número de aceitos em 60 segundos seguidos."""
    maior = inicio = 0
    for fim, s in enumerate(passou):
        while passou[inicio] <= s - 60:
            inicio += 1
        maior = max(maior, fim - inicio + 1)
    return maior


rajada = [59] * 300 + [60] * 300
print("janela fixa:  ", pior_minuto(janela_fixa(rajada)))
for tamanho in (10, 50, 100):
    # 120 tentativas por segundo, durante dois minutos
    teimosa = sorted(list(range(120)) * 120)
    pior = pior_minuto(balde(teimosa, tamanho))
    print(f"balde de {tamanho:>3}: ", pior)
```

Olhe a última linha. Um balde de 100 fichas que repõe 100 por minuto deixa passar quase 200, como a janela. Trocar de algoritmo não consertou nada, porque o tamanho do balde ficou igual ao limite. **O balde tem dois números, e os dois são decisões.** O ritmo $r$ diz quanto o serviço aguenta o dia todo. O tamanho $b$ diz qual susto ele aguenta de uma vez. Quem só preenche o primeiro campo aceita o segundo que veio de fábrica.

```svg alt="Linha do tempo com dois minutos; cem pedidos no fim do primeiro e cem no começo do segundo cabem nos mesmos sessenta segundos" legenda="A conta zera na linha tracejada. O colchete amarelo mede um minuto que começa no meio do primeiro: nele cabem os dois blocos."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">dois limites de 100, juntos</text><path d="M20 170H384" stroke="#a9b7c6" stroke-width="2"/><path d="M202 58V182" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="164" y="82" width="34" height="88" rx="3" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="206" y="82" width="34" height="88" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="156" y="110" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">100</text><text x="156" y="130" font-size="15" text-anchor="end" fill="#6aaeff">no fim</text><text x="248" y="110" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">100</text><text x="248" y="130" font-size="15" text-anchor="start" fill="#34d399">no começo</text><text x="100" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">minuto 1</text><text x="304" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">minuto 2</text><path d="M112 206V214H292V206" stroke="#facc15" stroke-width="2.5" fill="none"/><text x="202" y="238" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">60 segundos seguidos: 200</text><text x="202" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">o relógio vira</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 170H384"/></circle></svg>
```

O teto de quem precisa de "no máximo $M$ em qualquer minuto" sai direto da fórmula: escolha $b + 60r \le M$. Se o serviço aguenta 120 por minuto e o combinado é 100, o balde não deve passar de 20.

## Duas catracas não somam um limite
Um gateway sozinho é um ponto único de falha, e a resposta de costume é rodar cópias. Só que a contagem mora em algum lugar. Se cada cópia conta o que ela viu, há duas saídas ruins.

::: teorema O preço de dividir a cota
O limite é $L$ por minuto e há $N$ cópias, que não conversam. Cada pedido cai em uma cópia por sorteio.

1. Se cada cópia aplica $L$, a soma pode chegar a $N L$.
2. Se cada cópia aplica $L/N$, a soma nunca passa de $L$, e uma cliente que envia exatamente $L$ tem recusada, em média, uma parte perto de
$$ \sqrt{\frac{N - 1}{2 \pi L}} . $$
:::

::: demonstracao
A primeira frase e o teto da segunda são somas. Para a parte recusada, seja $X$ o número de pedidos que cai em uma cópia. Ele tem média $L/N$ e variância $L \frac{1}{N}\left(1 - \frac{1}{N}\right) = L(N-1)/N^2$. A cópia recusa o excesso sobre a média. Para $L/N$ grande, $X$ é quase normal, e o excesso médio de uma normal sobre a própria média é $\sigma/\sqrt{2\pi}$. Somando as $N$ cópias:
$$ N \cdot \frac{\sqrt{L(N-1)}}{N \sqrt{2\pi}} = \sqrt{\frac{L(N-1)}{2\pi}} . $$
Divida por $L$.
:::

```python rodar
import random
from math import pi, sqrt

LIMITE = 100


def recusados(copias, minutos=400):
    """Cliente correta: envia 100 e deveria passar inteira."""
    sorteio, fora = random.Random(7), 0
    for _ in range(minutos):
        usos = [0] * copias
        for _ in range(LIMITE):
            usos[sorteio.randrange(copias)] += 1
        fora += sum(max(0, u - LIMITE // copias) for u in usos)
    return fora / (minutos * LIMITE)


print("cópias | dividida recusa | fórmula | cheia aceita")
for n in (1, 2, 4, 10):
    f = sqrt((n - 1) / (2 * pi * LIMITE))
    r = recusados(n)
    print(f"{n:>6} | {r:>15.1%} | {f:>7.1%} | até {n * LIMITE}")
```

Com quatro cópias, uma parceira que cumpre o contrato ao pé da letra recebe 429 em 7% dos pedidos. Ela vai abrir um chamado, e o seu painel vai mostrar que ela "bateu no limite". As duas partes estão certas.

A fórmula diz como melhorar. O erro cai com a raiz de $L$: limites grandes sofrem pouco, limites pequenos sofrem muito. Ela supõe sorteio pedido a pedido. Se a parceira usa uma conexão só, tudo cai na mesma cópia, e ela recebe $L/N$ do combinado.

O problema tem literatura. Roch Guérin provou que dividir um balde em baldes menores, com a mesma soma, sempre aumenta a espera total de quem aguarda ficha, qualquer que seja a chegada e a divisão [@guerin2019, p. 1]. Barath Raghavan e colegas construíram limitadores que conversam para aplicar um limite global, e deixam quem opera escolher entre gastar mais comunicação e ser mais exato [@raghavan2007, p. 337]. É a troca que fica: **contador central, exato e mais uma dependência; contadores separados, independentes e inexatos.** Na dúvida, combine com o parceiro a tolerância, e escreva "100 por minuto, com até 10% de variação" em vez de fingir precisão.

## Um serviço lento ocupa a portaria inteira
O teste de capacidade do gateway costuma medir pedidos por segundo. A falha mais traiçoeira aparece com o **mesmo** número de pedidos. O serviço de faturas passa a responder em 5 segundos. Cada pedido dele fica 5 segundos segurando uma vaga do gateway. O serviço de consumo continua ótimo, e os pedidos dele começam a ser recusados.

::: teorema Vagas comuns, destino comum
O serviço $i$ recebe $\lambda_i$ pedidos por segundo e cada um ocupa uma vaga por $T_i$ segundos. O gateway tem $C$ vagas comuns, não faz fila e recusa a mesma parte $B$ de todos. Seja $A = \sum_i \lambda_i T_i$. Então
$$ B \ge 1 - \frac{C}{A} . $$
:::

::: demonstracao
Pela lei de Little, as vagas ocupadas pelo serviço $i$ são, em média, os pedidos aceitos por segundo vezes o tempo de cada um: $(1 - B)\lambda_i T_i$. A soma é $(1 - B)A$ e não passa de $C$. Isole $B$.
:::

A lei de Little está em [aula:little]. O piso vale para qualquer forma de chegada. Com chegadas de Poisson, a fórmula de Erlang dá o valor exato, e é ela que o programa usa.

```python rodar
def recusa(carga, vagas):
    """Fórmula de Erlang: parte recusada quando não há espera."""
    b = 1.0
    for v in range(1, vagas + 1):
        b = carga * b / (v + carga * b)
    return b


VAGAS = 100
consumo = 200 * 0.05  # 200 pedidos/s de 50 ms
casos = {"dia comum": 0.1, "faturas em 5 s": 5, "prazo de 1 s": 1}
print("situação       | vagas pedidas | consumo recusado")
for nome, tempo in casos.items():
    faturas = 40 * tempo  # 40 pedidos por segundo
    b = recusa(consumo + faturas, VAGAS)
    print(f"{nome:<14} | {consumo + faturas:>13.0f} | {b:.1%}")
print("com 30 vagas só para faturas, que seguem em 5 s:")
print(f"  consumo recusado: {recusa(consumo, 70):.1%}")
print(f"  faturas recusadas: {recusa(200, 30):.0%}")
```

O serviço saudável perdeu **metade** dos pedidos porque o vizinho ficou lento. Nada nele mudou. O teste de saúde dele está verde.

Os dois consertos agem em lugares diferentes. O **prazo por rota** diminui o tempo de vaga: com 1 segundo, a carga cai de 210 para 50 vagas. Os pedidos de fatura falham assim mesmo, porque o serviço leva 5, e falham depressa e sozinhos. A **reserva de vagas por rota** contém o estrago mesmo sem prazo: 85% das faturas são recusadas e o consumo segue inteiro. Use os dois. O prazo depende de alguém ter escolhido o número certo, e a reserva cobre o dia em que ninguém escolheu.

```svg alt="Duas grades de vagas: à esquerda, faturas ocupa quase tudo e consumo quase some; à direita, faturas fica em uma parte e sobram vagas" legenda="Cada quadrado vale duas vagas. À esquerda, as faturas lentas tomam o que era de todos. À direita, elas param na parte delas, e o consumo segue."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="97" y="28" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">vagas comuns</text><text x="303" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">vagas reservadas</text><path d="M200 14V206" stroke="#475569" stroke-width="1.5" stroke-dasharray="6 5"/><rect x="18" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="108" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="162" y="108" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="224" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="240" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="256" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="272" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="288" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="304" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="320" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="336" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="352" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="368" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="224" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="240" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="256" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="272" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="288" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="304" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="320" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="336" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="352" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="368" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="225" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="225" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="225" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="97" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">cheias</text><text x="303" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">sobra lugar</text><text x="97" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">consumo perde</text><text x="97" y="196" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">53%</text><text x="303" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">consumo perde</text><text x="303" y="196" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">0%</text><rect x="60" y="218" width="13" height="13" rx="2" fill="#fb8b8b"/><text x="80" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">faturas</text><rect x="164" y="218" width="13" height="13" rx="2" fill="#6aaeff"/><text x="184" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">consumo</text><rect x="277" y="219" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="296" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">livre</text></svg>
```

Repare de quem é cada decisão. O time de faturas sabe qual prazo faz sentido. Quantas vagas ele pode ocupar é assunto de todos, porque o recurso é disputado. É a separação da Hydra, com dois números e dois donos.

## Onde pôr cada regra: uma conta com três casas
A intuição de Oates vira um critério. São $n$ serviços, e o melhor valor de uma regra para o serviço $i$ é $x_i$: um prazo, um tamanho máximo, um ritmo. Errar por $e$ custa $a e^2$.

::: teorema Centro, ponta ou centro com valor por rota
Sejam $\sigma^2$ a variância dos $x_i$ e $c$ o custo, por serviço, de manter a própria versão da regra, com os erros e esquecimentos que isso traz. Seja $m$ o custo, por serviço, de informar o próprio valor a uma regra central. Então:

1. o melhor valor único é a média, e o custo por serviço é $a\sigma^2$;
2. o valor único no centro ganha da regra em cada serviço quando $a\sigma^2 < c$;
3. a regra central com valor por rota ganha das duas quando $m < \min(a\sigma^2, c)$.
:::

::: demonstracao
O custo total de um valor único $x$ é $a\sum_i (x - x_i)^2 = a\,n\,(x - \bar{x})^2 + a\,n\,\sigma^2$. O primeiro termo zera em $x = \bar{x}$, e sobra $a\sigma^2$ por serviço. Nas outras duas casas cada serviço usa o próprio $x_i$, não há erro de valor, e o custo é $c$ ou $m$. Compare os três.
:::

O modelo é da aula e tem um defeito de propósito: ignora o que transborda. Se a escolha de um serviço machuca os outros, some esse dano a $c$. Com ele, três famílias aparecem.

| Regra | Os serviços discordam? | Cópias custam caro? | Casa |
|---|---|---|---|
| Conferir certificado e identidade | Não: $\sigma^2$ perto de zero | Muito | Centro, igual para todos |
| Prazo, ritmo, tamanho máximo | Bastante | Sim | Centro, com valor por rota e teto comum |
| Quem pode ver esta fatura | Cada um tem a sua | A regra nem é a mesma | Serviço |

A linha do meio é onde mais se erra. Equipes discutem "no gateway ou no serviço?" e esquecem a terceira casa. Um prazo único de 30 segundos para catorze rotas é a média de números que ninguém queria.

::: limite O que as contas deixam de fora
Chegada constante, uma dependência lenta por vez, custo que cresce com o quadrado do erro. Na vida real, clientes recusados tentam de novo e aumentam $\lambda$ na pior hora. A conta das vagas também supõe que recusar é de graça, e recusar gasta processador. Use os resultados para escolher **onde** medir, e meça.
:::

# linhas
## A linha 6 decide com pouco, e por isso cabe na entrada
`if chave not in limites` precisa de um texto e de uma lista. Não pergunta nada a ninguém. A linha 8 precisa de um contador que o próprio gateway mantém. A linha 11, de um mapa de rotas. As três passam no teste da informação.

Agora tente escrever ali "só a dona da fatura pode vê-la". Falta saber de quem é a fatura 31. Para responder, o gateway teria de consultar o serviço de faturas, ou guardar uma cópia do cadastro dele. Nos dois casos ele passou a depender do negócio. **Quando uma regra pede uma consulta, ela está pedindo para mudar de casa.**

O teste separa casos que parecem iguais:

| Regra | O que precisa saber | Casa |
|---|---|---|
| Recusar chave desconhecida | O pedido e a lista de chaves | Gateway |
| Recusar pedido maior que 1 MB | O pedido | Gateway, com valor por rota |
| Mandar `/faturas` para a versão nova do serviço | O caminho | Gateway, em rota com dono |
| Juntar consumo e fatura na tela inicial | O desenho da tela | BFF do aplicativo |
| Mandar a data por extenso para o celular | A tela | BFF do aplicativo |
| Traduzir o formato antigo do parceiro | O modelo do parceiro | Tradutor à parte, em [aula:acl] |
| Desconto de cooperado | O cadastro | Serviço de faturas |
| No máximo três segundas vias por mês | O histórico da pessoa | Serviço de faturas |

A última linha é a armadilha. Ela fala em "no máximo três", e a mão vai sozinha para o limitador do gateway. O limite do gateway existe para proteger **capacidade**. Este existe por uma decisão da cooperativa, tem exceções e vai mudar em assembleia. Limite de ritmo e limite de direito usam a mesma palavra e têm donos diferentes.

## Quando duas telas pedem coisas diferentes
O mapa desta aula promete separar o gateway do BFF, e o teste do canal faz isso com uma pergunta: **se o aplicativo e o site fizerem diferente, alguém tem razão em reclamar?**

- "O aplicativo mostra três meses de consumo e o site mostra doze." Ninguém reclama. É do canal.
- "O aplicativo aceita o crachá vencido há dez minutos e o site não." Reclama. É política comum.
- "O aplicativo dá 10% de desconto e o site não." Reclama, a menos que o negócio tenha decidido. É do serviço, que recebe o canal como dado.

Os dois se empilham sem conflito. O pedido passa pela conferência comum, chega ao BFF da tela, e o BFF chama os serviços. O que não pode é o BFF virar um segundo gateway, com a própria versão da conferência, nem o gateway virar um BFF de todas as telas. Netflix aparece na literatura como exemplo do segundo caso feito de propósito: o gateway dela rodava código de adaptação escrito para cada cliente [@richardson2026]. É uma escolha possível para quem tem gente para sustentá-la. O nome certo dela é "vários BFFs dentro de uma peça comum", com o risco que isso traz: o erro de um adaptador mora no mesmo processo que atende todos.

Um atalho perigoso merece nome. Quando o gateway começa a juntar respostas, ele precisa decidir o que fazer se uma delas faltar. Mostrar a tela sem o consumo? Devolver erro? Essa resposta é do produto, e já não é política comum. O assunto continua em [aula:comporapi].

## Três jeitos de montar a portaria
O NIST publicou em 2025, e corrigiu em março de 2026, um guia de proteção de APIs que descreve três arranjos. Ele afirma que os três conseguem aplicar todos os controles do guia, e que uma organização pode usar mais de um [@nist228, p. 31]. O que muda é o que cada um cobra.

```svg alt="Três esquemas: no central, uma caixa confere tudo antes dos serviços A e B; no misto, há conferência comum em cima e fina em cada serviço; no distribuído, cada serviço tem a própria conferência" legenda="As caixas azuis são os serviços. Siga onde está a conferência: toda em cima, dividida ou toda ao lado de cada serviço."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="66" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">central</text><rect x="12" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="36" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="72" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="96" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M66 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 70l-6-9h12z" fill="#a9b7c6"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">misto</text><rect x="146" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="170" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="206" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="230" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M200 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 70l-6-9h12z" fill="#a9b7c6"/><text x="334" y="28" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">distribuído</text><rect x="280" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="304" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="340" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="364" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M334 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 70l-6-9h12z" fill="#a9b7c6"/><rect x="18" y="74" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="66" y="102" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">tudo</text><rect x="152" y="74" width="96" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="96" font-size="15" text-anchor="middle" fill="#facc15">comum</text><rect x="286" y="74" width="96" height="28" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="334" y="93" font-size="15" text-anchor="middle" fill="#a9b7c6">só rota</text><path d="M51 120L36 158" stroke="#a9b7c6" stroke-width="2"/><path d="M81 120L96 158" stroke="#a9b7c6" stroke-width="2"/><path d="M185 108L170 132" stroke="#a9b7c6" stroke-width="2"/><path d="M215 108L230 132" stroke="#a9b7c6" stroke-width="2"/><path d="M319 102L304 132" stroke="#a9b7c6" stroke-width="2"/><path d="M349 102L364 132" stroke="#a9b7c6" stroke-width="2"/><rect x="146" y="134" width="48" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="170" y="152" font-size="15" text-anchor="middle" fill="#34d399">fina</text><rect x="206" y="134" width="48" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="230" y="152" font-size="15" text-anchor="middle" fill="#34d399">fina</text><rect x="280" y="134" width="48" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="304" y="152" font-size="15" text-anchor="middle" fill="#c084fc">tudo</text><rect x="340" y="134" width="48" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="364" y="152" font-size="15" text-anchor="middle" fill="#c084fc">tudo</text><text x="66" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">um erro,</text><text x="66" y="250" font-size="15" text-anchor="middle" fill="#fb8b8b">todos param</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">centro</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#34d399">menor</text><text x="334" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">cada time</text><text x="334" y="250" font-size="15" text-anchor="middle" fill="#c084fc">confere</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M66 44V97L36 158"/></circle></svg>
```

| | Central | Misto | Distribuído |
|---|---|---|---|
| Quem confere | Uma peça para todas as APIs | Identidade e ritmo no centro; permissão e formato em cada aplicação | Uma peça ao lado de cada aplicação |
| O melhor | Um lugar para auditar; pouco trabalho para cada time | Tira do centro o que mais quebra; mudanças andam | Um time não derruba o outro |
| O pior | Parada comum, vizinho barulhento, mudança demorada, custo que ninguém sabe repartir | Conferir que todos aplicam a sua parte | Mais conferências, mais trabalho para os times, auditoria espalhada |
| Dá para contornar? | Sim, por dentro da rede | Sim | Bem menos |

A tabela resume as páginas 32 a 38 do guia [@nist228, p. 32 a 38]. Duas observações do texto merecem destaque.

A primeira: em um arranjo central, a mudança demorada costuma ser **efeito** dos cuidados criados para evitar a parada comum [@nist228, p. 33]. O time da portaria não é lento por preguiça. Ele é lento porque um erro dele atinge todos. Cobrar velocidade sem reduzir o alcance do erro é pedir um acidente.

A segunda: contra o contorno, o guia cita duas defesas. Uma é a regra de rede em que o serviço só aceita quem vem do gateway. A outra é uma prova anexada ao pedido, que permite ao serviço confirmar que ele passou pela conferência [@nist228, p. 33]. A segunda é melhor que um cabeçalho com o nome da pessoa. Um cabeçalho qualquer um escreve.

A Luz Comum, com dois serviços, fica no arranjo misto: identidade e ritmo na entrada, permissão da fatura no serviço. O distribuído começa a valer a pena quando os times são muitos, e a peça que o torna administrável é o assunto de [aula:mesh].

Em 1999, Steven Bellovin já tinha proposto essa separação para firewalls: a política continua escrita em um lugar, e quem a aplica é cada ponta [@bellovin1999, p. 37 a 39]. Ele também reconheceu o que a porta única faz bem. Ela protege programas antigos que não sabem se defender. Se a sua empresa tem um sistema de 1998 atrás do gateway, a porta não é preguiça. É o que ele tem.

## O limite do Pix conhece o negócio, e está certo
Há um exemplo brasileiro público que desafia a frase "limite é política comum". O DICT é o diretório de chaves do Pix, no Banco Central. Uma instituição pergunta "de quem é esta chave?" antes de um pagamento. O perigo é alguém perguntar por milhões de telefones para montar uma lista de nomes.

A documentação diz que o controle usa balde de fichas, com uma política por operação. Na consulta de chaves de e-mail e telefone feita em nome de uma pessoa física, o balde tem 100 fichas e repõe 2 por minuto. O que muda tudo é a **regra de contagem** [@bcbdict, seção sobre limitação de requisições]:

- consulta que encontra a chave gasta 1 ficha;
- consulta que **não encontra** gasta 20;
- ordem de pagamento enviada devolve 1 ficha;
- erro do próprio DICT, da família 500, não gasta nada.

O contador da primeira passada olhava só a chegada do pedido. Este olha o **resultado** da resposta e um fato de outro lugar, o pagamento. Quem consulta e paga anda de graça. Quem chuta paga vinte vezes mais.

```python rodar
TAMANHO, REPOE = 100, 2  # pessoa física; fichas por minuto


def dia(custo, volta, por_minuto):
    """Consultas aceitas em 24 h por quem tenta sem parar."""
    fichas, aceitas = TAMANHO, 0
    for minuto in range(1440):
        fichas = min(TAMANHO, fichas + (REPOE if minuto else 0))
        for _ in range(por_minuto):
            if fichas < custo:
                break
            fichas = min(TAMANHO, fichas - custo + volta)
            aceitas += 1
    return aceitas


print("consulta e paga:     ", dia(1, 1, 3))
print("consulta e não paga: ", dia(1, 0, 3))
print("chuta chaves (404):  ", dia(20, 0, 3))
anos = 1_000_000 / (REPOE / 20) / 60 / 24 / 365
print(f"um milhão de chutes: {anos:.0f} anos")
```

O programa simplifica a regra oficial: aqui o pedido só passa se houver fichas para pagá-lo inteiro, e cada consulta conta uma vez. Existe ainda uma segunda política, por instituição, que o programa não mostra.

A pessoa comum nunca vê o limite. Quem chuta consegue 148 tentativas no primeiro dia, e um milhão de chutes por um só usuário levaria 19 anos. Compare com um limite cego de 3 consultas por minuto: ele trataria os dois do mesmo jeito.

A lição para a sua arquitetura tem duas metades. O **mecanismo** é comum: balde, ficha, 429. A **contagem** é regra de segurança do produto, escrita por quem entende de fraude. Um gateway que recebe a contagem como configuração, vinda do dono, continua no lugar dele. Um gateway cuja equipe precisa entender de fraude para mudar um número já saiu.

Olhe também a última regra da lista. Não cobrar ficha quando a culpa é da casa é uma decisão de justiça que cabe em uma linha. Muitos limitadores cobram, e a parceira perde a cota tentando atravessar a **sua** queda.

## Dizer não sem piorar a fila
A primeira passada devolveu `Retry-After`. O RFC 6585 define o 429 e deixa opcional informar quanto esperar [@rfc6585, seção 4]. Um rascunho do IETF, na versão 12 e ainda sem número de RFC em 29 de dezembro de 2026, propõe dizer mais: qual é a política, quanto resta e em quanto tempo a cota volta. Ele traz um aviso para quem lê: a cota mostrada **não é promessa** de serviço, e o servidor pode recusar antes dela acabar [@polli2026, seção 9.3].

O mesmo rascunho lembra que cota tem **unidade**. Ele define três: pedidos, bytes de conteúdo e pedidos simultâneos [@polli2026, seção 2.1.2]. A primeira passada contou pedidos, como quase todo mundo. A conta das vagas mostrou que, para o próprio gateway, o que falta é outra coisa: gente ocupando lugar ao mesmo tempo. Dois parceiros com 100 pedidos por minuto pesam de modos muito diferentes se um pede uma linha e o outro pede um relatório. Escolha a unidade pelo recurso que acaba primeiro. Em modelos de linguagem, a diferença entre um pedido e outro é tão grande que contar pedidos quase não protege, e [aula:gatewayllm] parte daí.

Por que informar bem interessa à arquitetura? Porque quem foi recusado volta. Behrooz Farkiani e colegas estudaram clientes independentes que dividem a mesma cota sem ver uns aos outros. Nas emulações deles, com até 100 clientes, estratégias que usam a resposta do servidor para estimar o congestionamento cortaram os 429 em até 97,3%, comparadas com a espera que dobra a cada tentativa. O preço foi um aumento modesto no tempo para terminar [@farkiani2025]. Lemos o resumo. O número é o melhor caso de uma emulação. A direção é útil: um gateway que informa bem recebe menos pedidos inúteis.

Diferencie também a recusa por **excesso seu** da recusa por **falta minha**. O 429 diz "você passou do combinado". O 503 diz "eu não estou dando conta". Quem mistura os dois faz a parceira caçar um defeito no programa dela durante a sua queda.

## O gateway sabe quem é. Não sabe de quem é
A falha número um da lista de riscos de APIs da OWASP, na edição de 2023, é a autorização quebrada no nível do objeto. A pessoa entra com a conta dela, troca `31` por `32` no endereço e recebe a fatura do vizinho. O texto explica por que a portaria não resolve: a pessoa **deveria** mesmo ter acesso àquela função. A violação está no objeto. E avisa que comparar o identificador do crachá com o do pedido só cobre uma parte pequena dos casos [@owasp2023a].

O guia do NIST de 2019 divide o trabalho por grão. A permissão grossa, "este cliente pode chamar esta função", fica no gateway. A fina, ligada à regra do serviço, fica perto dele ou nele [@nist204, p. 35].

O guia de 2025 complica a história de um jeito útil. Ele admite que o gateway **aplique** permissão por objeto, desde que pergunte a um sistema de autorização se aquela pessoa pode fazer aquilo com aquele recurso, e que as permissões venham descritas por quem fez a API [@nist228, p. 26]. O gateway vira o braço, e a decisão mora em outro lugar. O mesmo texto lembra que, fora do arranjo distribuído, a conferência na borda pode ser contornada [@nist228, p. 26, nota 2]. E descer até o campo da resposta multiplica as consultas, a ponto de só se pagar em situações de alto risco [@nist228, p. 27].

Juntando os dois: aplicar no gateway é uma camada a mais, e não uma licença para tirar a conferência do serviço. Se a tarefa da madrugada chama o serviço por dentro, só a fechadura da sala a alcança.

## O que a portaria entrega para a sala
Se o serviço vai conferir de novo, ele precisa receber **algo que dê para conferir**. Aqui mora uma razão pouco lembrada para as empresas pararem na borda. O aplicativo apresenta um certificado, o parceiro manda uma chave, o sistema interno usa um terceiro formato. Entender todos é difícil para cada time, e muita organização acaba autenticando só no gateway por causa disso, segundo o NIST [@nist228, p. 12].

A saída do guia é a portaria **trocar os crachás**. Seja qual for o documento que a pessoa trouxe, o que segue para dentro é sempre um crachá do mesmo modelo, emitido por um serviço de confiança. A sala aprende a ler um só. O guia pede dois nomes nesse crachá: o da **pessoa** e o do **programa** que chama em nome dela [@nist228, p. 12 a 16].

A distinção resolve a tarefa da madrugada. O envio de faturas da Luz Comum não age por nenhuma pessoa, e a tentação é abrir uma exceção: "se vier do envio, deixa". O guia desaconselha, porque cada caso especial é uma chance de autorização errada. Ele sugere dar ao programa uma conta de serviço, com permissões próprias, que passa pela mesma conferência que todos [@nist228, p. 12 e 13].

Trocar crachás cria um risco novo, que tem nome: o **representante confuso**. A peça que guarda muitas credenciais pode ser enganada e usar, em favor de um, a credencial de outro [@nist228, p. 15]. É a versão digital da portaria que entrega a chave da sala 302 para quem disse com firmeza que trabalha lá. Quanto mais credenciais a peça guarda, maior o prêmio. O guia recomenda dividi-la, de preferência em uma por aplicação. Outra vez o menor mecanismo comum, agora com um motivo concreto.

Um teste cabe em cinco minutos. Peça ao time do serviço: "mostre como você sabe quem chamou". Se a resposta for "vem um cabeçalho com o nome", pergunte quem mais consegue escrever esse cabeçalho.

## O salto a mais pesa pouco na porta e muito no corredor
O gateway acrescenta uma parada no caminho. Quanto isso custa? As fontes parecem se contradizer. Richardson considera o custo insignificante para a maior parte das aplicações [@richardson2026]. Andrade considera problemático fazer as chamadas **entre serviços** passarem por ele [@andrade2024, p. 49].

Os dois falam de lugares diferentes, e uma conta com números inventados mostra. A parada custa 2 milissegundos. Uma tela que leva 200 e passa uma vez pela porta fica 1% mais lenta. Ninguém nota. Agora a tela dispara 30 chamadas internas, uma depois da outra, e cada uma volta à portaria. São 60 milissegundos, 30% a mais, e 30 vezes mais trabalho para a peça de que todos dependem.

O tempo é a parte menor. Se a conversa interna passa pela porta da rua, a queda da porta para também o que acontecia dentro de casa. **Tráfego de fora entra pela portaria. Conversa de corredor pede conferência na sala**, e a forma de fazê-la sem repetir código é o tema de [aula:mesh]. Antes de decidir por milissegundos, meça os seus, e olhe os pedidos mais lentos, e não a média. O motivo está em [aula:cauda].

## Dois leitores do mesmo pedido
Toda conferência na entrada supõe que o gateway e o serviço **entendem a mesma coisa** ao ler o pedido. Essa hipótese falha mais do que parece.

```python rodar
from posixpath import normpath
from urllib.parse import unquote


def portaria(caminho):
    """Regra do gateway: o texto não pode começar assim."""
    return not caminho.startswith("/interno")


def servico(caminho):
    """O serviço decodifica e arruma antes de procurar."""
    return normpath(unquote(caminho)).replace("//", "/")


pedidos = [
    "/faturas/31",
    "/interno/ajustes",
    "//interno/ajustes",
    "/faturas/../interno/ajustes",
    "/%69nterno/ajustes",
]
print("a portaria   | o serviço abre")
for p in pedidos:
    passou = "deixa passar" if portaria(p) else "barra"
    print(f"{passou:<12} | {servico(p) if portaria(p) else '-'}")
corrigida = [portaria(servico(p)) for p in pedidos]
print("lendo igual, passam:", sum(corrigida), "de", len(pedidos))
```

A regra da portaria é "não começa com `/interno`". O serviço, antes de procurar a página, decodifica `%69` como `i` e resolve o `..`. São cinco escritas para dois endereços. A portaria barrou uma, e três chegaram à sala interna. Nenhuma das duas peças está com defeito, olhada sozinha.

```svg alt="O mesmo endereço escrito com código é lido de dois jeitos: a portaria não reconhece a área interna e deixa passar; o serviço decodifica e abre a área interna" legenda="O texto de cima é um só. A portaria compara letras, e o serviço traduz %69 para i antes de procurar."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><rect x="60" y="14" width="280" height="40" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="40" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">/%69nterno/ajustes</text><path d="M130 58L106.0 85.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M100 92L110.1 88.9L101.8 81.6z" fill="#a9b7c6"/><path d="M270 58L294.0 85.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M300 92L298.2 81.6L289.9 88.9z" fill="#a9b7c6"/><rect x="14" y="96" width="168" height="96" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="98" y="120" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">portaria lê</text><text x="98" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">“começa com /%69”</text><text x="98" y="174" font-size="15" text-anchor="middle" fill="#34d399">pode passar</text><rect x="218" y="96" width="168" height="96" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="302" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">serviço lê</text><text x="302" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">“/interno”</text><text x="302" y="174" font-size="15" text-anchor="middle" fill="#fb8b8b">abre a sala</text><path d="M184 144L207.0 144.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M216 144L207.0 138.5L207.0 149.5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M184 144L216 144"/></circle><text x="200" y="222" font-size="15" text-anchor="middle" fill="#facc15">ninguém mentiu, e a regra falhou</text></svg>
```

O fenômeno foi medido em escala. Seyed Ali Akhavani e colegas procuraram diferenças de leitura entre filtros de segurança e programas da web, sem esconder o ataque, mexendo só na embalagem do pedido. Confirmaram 1.207 desvios em cinco filtros conhecidos, de grandes fornecedores. Também observaram que mais de 90% dos sites examinados aceitam dois formatos de formulário como equivalentes [@akhavani2025]. A saída que propõem é uma peça que só deixa passar pedido escrito de acordo com a norma.

A norma do HTTP/1.1 trata do caso mais grave, em que os dois lados discordam sobre **onde um pedido termina**. Quando a mensagem traz dois campos de tamanho que se contradizem, ela deve ser tratada como erro. Se o intermediário resolver encaminhar, precisa antes retirar o campo que perdeu [@rfc9112, seção 6.3].

O conserto do programa segue a mesma ideia: arrumar primeiro, conferir depois, e **encaminhar a forma arrumada**. Encaminhar o texto original depois de conferir a versão arrumada recria o problema. A regra curta: ninguém confere uma coisa e entrega outra.

## Rota também tem dono
A linha 2 da primeira passada é um dicionário que qualquer pessoa edita. Com quinze times, a pergunta vira política: quem pode publicar um caminho, e quem impede que um time tome o caminho do outro?

O projeto Gateway API, do Kubernetes, responde com três objetos e três papéis. Quem cuida da infraestrutura define a classe do gateway. Quem opera o conjunto cria o gateway. Quem desenvolve a aplicação escreve as **rotas**. Para uma rota de um espaço se ligar ao gateway de outro, a pessoa dona do gateway precisa permitir de modo explícito. O projeto chama isso de aperto de mão [@k8sgw2026].

A mesma página conta uma falha que vale conhecer. Dois times podem pedir o mesmo nome de site, e o costume é ganhar quem criou a rota primeiro. Se o dono da rota mais antiga **acrescenta** depois o nome que era do outro, ele leva o tráfego, porque a data de criação dele é menor [@k8sgw2026]. Ninguém invadiu nada. A regra de desempate olhava a idade da rota, e não a do pedido. A recomendação é amarrar cada nome ao espaço que pode usá-lo.

Sirva-se do desenho mesmo sem Kubernetes: um arquivo de rotas por time, um dono por prefixo, um teste automático que recusa prefixo repetido e um teto comum que nenhum time altera sozinho. É a "terceira casa" do teorema em forma de pasta no Git.

## Regras do gateway que uma máquina pode vigiar
Configuração é texto, e texto se testa. As cinco verificações abaixo rodam antes da publicação e guardam o que a aula decidiu. A escolha é da aula; o jeito de escrever regras assim está em [aula:cincofitness].

1. **Toda rota tem dono, prazo e parte das vagas.** Falta um campo, a mudança não passa.
2. **A soma das reservas cabe nas vagas.** Se cada time pede 40 e há cinco, alguém prometeu 200 lugares em um cinema de 100.
3. **Nenhum prefixo é de dois times.** E nenhuma rota aceita "qualquer coisa" sem uma exceção com data.
4. **Nenhuma regra cita palavra do negócio.** Uma lista curta, como desconto, plano, fatura vencida, acende um aviso. Aviso, e não proibição: o nome da rota pode ter a palavra.
5. **O serviço recusa quem chega sem prova de identidade.** Este teste chama o serviço **por dentro**, sem passar pelo gateway. É o único dos cinco que olha a garagem.

A quarta verificação erra para os dois lados, e serve para puxar conversa. A quinta é a que mais encontra surpresa, porque testa a hipótese que todo o resto dá como certa.

## A portaria serve também para mudar de endereço
Há um uso do gateway que não aparece nas três tarefas e pesa na decisão. Como o cliente conhece um endereço só, a rota permite trocar quem responde sem que ele perceba. É assim que se retira um sistema antigo aos poucos, desviando um caminho de cada vez. O plano dessa retirada está em [aula:strangler], e o risco de a fachada virar parte permanente da obra, em [aula:fachada].

Duas cautelas ficam aqui. O gateway encaminha pelo que vê no pedido: caminho, chave, cabeçalho. Se o desvio depender de saber se **aquela conta** já foi migrada, volta a consulta ao negócio, e a decisão pede uma peça própria, com data para sumir. E uma rota que manda parte do tráfego para a versão nova precisa mandar a **mesma pessoa** sempre para o mesmo lado. Senão ela vê a fatura mudar a cada atualização da tela.

# quebre
## A conferência de cota que derrubou dezenas de produtos
Em 12 de junho de 2025, dezenas de produtos do Google Cloud começaram a responder com erro. O relato público da empresa descreve a peça que falhou, e ela é uma velha conhecida desta aula. Todo pedido às APIs da casa passa por uma camada que confere autorização, política e **cota**. O programa central dessa conferência leu uma política com campos em branco e caiu. Subiu, leu de novo e caiu de novo [@googlecloud2025].

O relato permite separar quatro decisões, e nenhuma delas é "alguém digitou errado":

1. **O código tinha chegado com cuidado, e sem ser exercitado.** A versão nova foi instalada região por região duas semanas antes. O trecho defeituoso só rodava com um tipo de política que ainda não existia. A instalação gradual não testou nada.
2. **O dado não teve o mesmo cuidado.** A política foi copiada para o mundo todo em segundos, porque cota é global.
3. **Não havia chave para ligar aos poucos** aquele trecho.
4. **A volta foi mais lenta que o conserto.** O desligamento de emergência terminou de ser aplicado em cerca de 40 minutos. Em uma região grande, as cópias que reiniciavam juntas sobrecarregaram o banco de que dependiam, e ali a recuperação completa levou até 2 horas e 40 minutos.

Há um detalhe amargo. A página que avisa os clientes também estava fora, pelo mesmo motivo, e o primeiro aviso saiu cerca de uma hora depois. Quando a portaria fecha, confira se o telefone da portaria não fica do lado de dentro.

## A mudança pequena que vai para todo lugar em segundos
Seis meses depois, em 5 de dezembro de 2025, a Cloudflare teve um incidente de cerca de 25 minutos que atingiu perto de 28% do tráfego que ela serve [@cloudflare2025dez]. A equipe estava fazendo duas mudanças para proteger clientes. A primeira seguia o processo gradual. A segunda, desligar uma ferramenta interna de teste, foi pelo sistema de configuração global, que não tem etapas. Ela encontrou um erro que estava quieto no código havia anos.

Não era a primeira vez. Em 2 de julho de 2019, uma regra nova do filtro da mesma empresa usou uma expressão que consumia processador demais, e o tráfego caiu no mundo inteiro. O processo permitia, de propósito, publicar regras em todos os lugares de uma vez, para reagir depressa a ataques. Todo outro programa da casa subia em etapas [@cloudflare2019]. O caso de 18 de novembro de 2025, da mesma família, está em [aula:explicito] e [aula:primeirahora].

A pressa tem motivo legítimo: um ataque não espera. O que os casos mostram é que o **caminho rápido** acaba usado para o que não tinha pressa. A ferramenta de teste podia esperar.

A conta ajuda a conversa. O tempo perdido esperado em um ano é
$$ \text{mudanças} \times \text{chance de ser ruim} \times \text{parte atingida} \times \text{duração} . $$
Suponha 100 mudanças por ano, 1% ruins, e 40 minutos até desfazer. Tudo de uma vez: 40 minutos por ano. É três quartos do que um serviço de 99,99% pode ficar fora, que são 53 minutos [@treynor2017, p. 54]. Agora comece por 1% do tráfego, durante 10 minutos, e suponha que essa etapa pegue 8 em cada 10 mudanças ruins. Dá $0{,}8 \times 0{,}01 \times 10 + 0{,}2 \times 40 \approx 8{,}1$ minutos. Quase todo o resto vem das duas que escaparam. **O valor da etapa está em perceber, e não em ir devagar.** Uma etapa sem ninguém olhando repete o erro do Google: devagar e cega.

Os números são inventados. A ordem de grandeza da causa tem base. No Facebook, em três meses de incidentes graves, 16% estavam ligados a configuração, e em 22% desses a configuração era válida e **revelou** um defeito do código [@tang2015, p. 339]. Entre as paradas públicas de 32 serviços com causa conhecida, a configuração responde por 10%. Em 355 das 597, a causa nem foi divulgada [@gunawi2016, p. 6].

## Mais cópias não compram isto
"Rode várias cópias em zonas diferentes" é o conselho certo contra a queda de uma máquina. Ele não protege contra o que atinge todas as cópias ao mesmo tempo, e a configuração é o exemplo perfeito.

Separe o tempo fora do ar em duas partes. A parte $q$ é própria de cada cópia: disco, máquina, zona. A parte $k$ é comum: configuração, certificado que vence, versão do programa. Se as falhas próprias são independentes e as cópias são $N$, o gateway todo fica fora perto de
$$ k + q^N . $$

Ponha $q = 1\%$ e $k = 0{,}05\%$. Com uma cópia, 1,05%. Com duas, 0,06%. Com três, 0,0501%. Com dez, os mesmos 0,05%. A segunda cópia vale muito. Da terceira em diante, você paga por capacidade, e não por disponibilidade. O número que resta é a parte comum: perto de 4 horas e 20 minutos por ano. Ela só cai de três jeitos: publicar em etapas, manter grupos de cópias que **não** recebem a mesma mudança no mesmo dia, ou tirar coisas do gateway.

A regra do nove a mais, do Google, aperta o cerco. Uma dependência crítica deve ser dez vezes mais confiável que quem a usa [@treynor2017, p. 52]. O gateway é dependência crítica de **todas** as rotas. Se um único serviço atrás dele promete 99,99%, o gateway precisaria de 99,999%, que são cerca de 5 minutos por ano. É muito para uma equipe pequena sustentar, na leitura da aula. Vale mais dizer a verdade ao serviço e ajustar a promessa dele, assunto de [aula:sla].

## Quando a conferência quebra, abre ou fecha?
O gateway não conseguiu consultar a cota. Deixa passar ou recusa? O Google prometeu separar as funções da peça e fazê-la **falhar aberta**: se uma conferência quebra, os pedidos continuam sendo atendidos [@googlecloud2025]. Saltzer e Schroeder ensinam o oposto. O padrão deve ser negar, porque um erro que nega aparece logo e um erro que permite pode passar despercebido [@saltzer1975].

Os dois têm razão, em conferências diferentes. A pergunta que decide é o que custa mais caro **enquanto a conferência está cega**.

| Conferência | Sem ela, por 30 minutos | Ao falhar |
|---|---|---|
| Quem é você | Qualquer um entra | Fecha |
| Este endereço é interno | Qualquer um entra | Fecha |
| Cota do parceiro | Alguém passa do combinado | Abre, com um teto grosseiro local |
| Registro do acesso | Falta uma linha no relatório | Depende: por conforto, abre; por obrigação legal, pergunte ao jurídico |
| Filtro contra ataque conhecido | Volta o risco de antes do filtro | Escolha antes, por rota |

A coluna da direita precisa estar escrita **antes** do dia ruim. Quem não escolhe também escolheu: vale o que a biblioteca faz quando recebe um erro, e ninguém na sala sabe o que é.

## A porta que ninguém usava
Entre 17 e 20 de setembro de 2022, dados de clientes da operadora australiana Optus foram acessados por alguém de fora. O regulador do setor levou a empresa à Justiça. Segundo a imprensa especializada que leu a petição, a acusação é a seguinte. Havia um controle de acesso na API, enfraquecido por um erro de código. A empresa percebeu o erro cerca de três anos depois e o corrigiu **no site principal**. O mesmo defeito continuou em outro endereço, exposto à internet e sem uso havia muito tempo [@itnews2024].

São alegações em um processo. A empresa confirmou a vulnerabilidade, disse que se defenderia e que corrigiria o registro onde fosse preciso. Não lemos a petição nem a decisão.

O mecanismo, porém, é a segunda condição de Anderson: *sempre chamada*. Uma conferência correta em uma porta não diz nada sobre a porta ao lado. O inventário de entradas é parte do gateway. Uma rota sem tráfego há 90 dias deveria ter data para sair, e um conserto de segurança deveria terminar com a pergunta "onde mais isto existe?".

## O gateway que quer ajudar demais
De 2015 a 2017, o radar da Thoughtworks manteve os gateways ambiciosos no anel de cautela. A queixa era que produtos em disputa por clientes somavam funções até o gateway virar um lugar difícil de testar e de publicar, com transformação de dados e regras longe de quem conhece o assunto [@radar2017]. É a mesma doença do barramento, contada em [aula:soa].

Existe discordância séria. O guia do NIST recomenda validar o **conteúdo** dos campos, e dá como exemplo "o valor deve ser positivo e menor que 2 milhões". Diz que o gateway pode fazer isso, a partir da descrição que cada API publica, e argumenta que é mais seguro que deixar cada aplicação improvisar [@nist228, p. 26].

Quem está certo sobre os 2 milhões? Depende de quem escreveu o número. Se ele vem do contrato publicado pelo time do serviço, e o serviço confere também, o gateway está aplicando uma cópia **com origem**. Se alguém digitou o número na tela do gateway, nasceu uma regra órfã, e no dia em que o teto subir para 3 milhões o aplicativo vai recusar o que o e-mail aceita. O teste da aula: **apague a regra do gateway. O sistema fica errado ou só mais lento e mais exposto?** Se fica errado, a regra não era do gateway.

## O registro da portaria sabe demais
Registrar cada pedido é uma das tarefas que mais combinam com a entrada. Também é a que mais acumula dado pessoal sem ninguém ter decidido.

No Brasil, há uma obrigação e um limite. O Marco Civil da Internet manda a empresa que oferece uma aplicação de forma organizada, profissional e com fins econômicos guardar os **registros de acesso** por 6 meses, sob sigilo e em ambiente controlado [@marcocivil2014, art. 15]. A mesma lei define o que é esse registro: a data e a hora de uso da aplicação a partir de um endereço IP [@marcocivil2014, art. 5º, VIII].

Compare com o que um gateway grava de fábrica: o caminho inteiro, com tudo o que vem depois do `?`, e às vezes cabeçalhos e corpo. Um endereço como `/faturas?cpf=...` põe o documento da pessoa em um arquivo que a equipe toda consulta. A norma do HTTP avisa que endereços são feitos para ser compartilhados e aparecem em telas e registros, e por isso não são lugar para dado sensível [@rfc9110, seção 17.9].

Três decisões cabem em uma reunião: que campos gravar, quem lê e em que dia apagar. O dado que o negócio exige por outra lei fica no serviço, com o dono dele. O que a lei de proteção de dados cobra de quem trata esse registro está em [aula:lgpd], e o enquadramento do seu caso é trabalho para o jurídico. O texto que lemos é o da publicação original; confira a redação vigente.

## A fila da portaria
Todo pedido de mudança passa pelo time central. Ele resolve 20 por semana e recebe 18. Parece folgado. Em uma fila simples, com chegadas e durações variáveis, a espera média é $1/(\mu - \lambda)$, ou seja, meia semana: 2 dias e meio de trabalho para uma linha de rota. Com 19 por semana, a espera dobra para 5 dias.

Agora dê a cada time o arquivo das próprias rotas, com teste automático, e deixe para o centro as 4 mudanças que mexem no que é comum. A espera dessas cai para $1/16$ de semana, menos de meio dia. Ninguém trabalhou mais rápido. O que saiu da fila foi o que não precisava estar nela. A fórmula e as hipóteses estão em [aula:littleproc].

O sinal que antecede o problema é social. Os times começam a pedir "uma rota genérica, que aceite tudo depois de `/v1/`", para não voltar à fila. A rota genérica apaga a portaria sem desligá-la.

## Onze dias de espera, trinta e cinco minutos de trabalho
A fórmula mostra o tamanho da fila. Falta ver por que gente sensata a constrói. A rede de postos de combustível desta cena, com pessoas e números, não existe.

O pedido 311 tem uma linha: "publicar `/abastecimentos` para o cartão de frota". Este é o histórico dele, em dias úteis.

| Dia | O que aconteceu | Mãos no pedido |
|---|---|---|
| 0 | Salete, do cartão de frota, abre o pedido | 5 min |
| 4 | A equipe da portaria lê e pergunta: "qual o prazo, e quem chama?" | 5 min |
| 5 | Salete responde | 5 min |
| 9 | Alguém escreve a rota, outra pessoa revisa | 20 min |
| 11 | A rota sai, na janela semanal | 0 |

São 35 minutos de trabalho em 88 horas de expediente. Salete já contou isso a quem quisesse ouvir. A portaria, com três pessoas, atende onze equipes. O apelido dela nos corredores é "o cartório".

### O que o apelido não conta
Nicanor coordena a portaria e conhece o apelido. Em agosto, uma equipe pediu pressa, ele atendeu, e a rota nova engoliu o caminho das bombas. Por 40 minutos, ninguém pagou no cartão em posto nenhum. O relatório trouxe o nome dele. O nome de quem pediu pressa ficou em uma nota de rodapé. Desde então, todo pedido passa por ele. Para Salete, isso é apego ao controle. Visto da cadeira dele, é a única defesa de quem paga sozinho pelo erro dos onze.

Há um segundo motivo, que Nicanor só admite a Corina, da própria equipe. Ele pediu duas contratações para o ano que vem, e a justificativa é o tamanho da fila. Se a fila encolher, o pedido encolhe junto.

Corina faz o que ninguém tinha feito: lê os 132 pedidos do trimestre. Em 96, a mudança só tocava o serviço de quem pediu. Quem sabia a resposta era a equipe que esperava. Os outros 36 mexiam em algo comum, como identidade, vagas ou um nome disputado. Nesses, a portaria sabia mais.

### Quando o porteiro ajuda, e quando atrasa
Michael Tushman e Ralph Katz estudaram "porteiros" de outra espécie: pessoas que traziam informação de fora para grupos de pesquisa e desenvolvimento, em uma única organização. Compararam projetos com e sem elas. O intermediário ajudava quando a tarefa era local, cheia de vocabulário próprio da casa. Quando a tarefa falava uma língua universal, o contato direto funcionava melhor [@tushman1980]. Lemos o resumo. A ponte para rotas é da aula, e combina com a contagem de Corina: vale a pena um intermediário onde ele traduz algo que o outro lado não sabe.

Sobre aprovação de mudanças, o programa de pesquisa DORA relata que a revisão feita por gente de fora da equipe aparece junto de entrega pior, sem evidência de menos falhas [@dora2026]. São associações tiradas de questionários, e quem publica também recomenda um jeito de trabalhar. O achado enfraquece a frase "é lento, mas é seguro". Não prova que tirar a revisão deixe tudo igual na rede de Nicanor.

### Duas saídas, e as duas doem
**Contratar duas pessoas.** Alivia em uns quatro meses, e um par de olhos só continua vendo tudo. A causa da fila fica onde está.

**Devolver os 96.** Cada equipe escreve as próprias rotas, e um teste automático recusa prefixo repetido, rota sem dono e prazo acima do teto. A portaria fica com os 36 e promete resposta em dois dias. O preço: construir os testes toma cinco semanas das mesmas três pessoas, e nesse período a espera sobe para uns 15 dias. Depois, alguma rota ruim vai passar, e quem acorda é a equipe que a escreveu. Salete queria rapidez. Vai receber também um telefone.

Nicanor escolhe a segunda, com quatro equipes primeiro. E refaz o pedido de contratação: uma pessoa, em vez de duas, para cuidar dos testes. É um pedido mais fraco e mais verdadeiro.

::: exercicio Avise que vai piorar
Escreva a mensagem de Nicanor às onze equipes, em até seis frases. A espera sobe de 11 para 15 dias durante cinco semanas, e a culpa que cabe a cada um não precisa aparecer.
:::
::: solucao
Uma versão: "Dos 132 pedidos do trimestre, 96 só mexiam no serviço de quem pediu, e vocês esperaram 11 dias por algo que sabiam melhor do que nós. A partir de 5 de maio, quatro equipes escreverão as próprias rotas, com um teste no lugar da nossa leitura. Para construir isso, a espera sobe para uns 15 dias até lá. Pedido que protege cliente ou dinheiro fura a fila: escrevam 'urgente' e o motivo. Junto com a rota vem o alarme dela, e eu queria ouvir agora quem não tem como atendê-lo. Na sexta, às 10h, mostro os 36 casos que continuam conosco e por quê."

**Correção, de 0 a 5.** Diz que vai piorar, com número e data de fim (2). Mostra a contagem que justifica a mudança (1). Conta o que as equipes ganham **e** o que passam a carregar (1). Abre um caminho para o urgente ou para quem não consegue (1). Perde um ponto quem usa agosto para se defender.
:::

**Um degrau acima.** Uma principal separa os pedidos por uma pergunta: quem já sabia a resposta? Radamés, o diretor, tem mais a rever. Depois de agosto ele quis saber "quem deixou passar?", e a meta que deu à portaria foi "nenhum incidente". Foi atendido. No relatório anual, a linha dos incidentes traz um zero, e nenhuma linha conta os dias. Ele comprou cautela, e a conta chegou às onze equipes sem o nome dele.

## Quem fica do lado de fora
O limite por endereço de internet parece neutro. Ele trata como uma pessoa só todo mundo que sai pela mesma conexão: a escola, a biblioteca, o posto de saúde, o bairro atendido por um provedor pequeno. Quem tem conexão própria nunca vê o 429. Quem divide a conexão vê, e lê na tela que **ela** está abusando.

O mesmo vale para o parceiro pequeno, sem equipe para escrever um cliente que lê cabeçalhos e espera a vez. E para quem usa um leitor de tela ou um navegador antigo que o filtro confunde com robô. São inferências da aula, e não resultados de estudo. Dá para conferir no seu sistema: separe os 401, 403 e 429 por tipo de cliente e por rede, e procure grupos em que a recusa é muito maior. Limite por pessoa identificada, sempre que houver uma. E escreva, na mensagem de recusa, um caminho com gente do outro lado.

## Quando não ter um gateway
- **Um serviço, um cliente.** Uma biblioteca ou o próprio servidor resolve.
- **Conversa só por dentro, entre serviços de um time.** O salto a mais custa e não protege ninguém novo.
- **Ninguém para cuidar dele de madrugada.** Ele está no caminho de tudo. Precisa de um nome na escala.
- **A esperança de que ele substitua a conferência no serviço.** Aí ele piora a segurança, porque convida a retirar a fechadura.

::: limite De onde vêm estes casos
Google e Cloudflare contaram os próprios incidentes, com interesse em mostrar controle. O caso Optus chega pela imprensa e por uma parte do processo. Os três explicam **como** a falha acontece. Nenhum diz com que frequência, nem quantas vezes um gateway evitou algo pior. Esse segundo número não costuma ser publicado.
:::

# agora
## Quarenta e cinco minutos com a configuração do gateway aberta
Chame quem cuida do gateway, quem cuida de um serviço e quem atende o cliente. Abram a configuração de verdade.

1. **Listem as regras** de uma rota movimentada. Todas, inclusive as que ninguém lembra de ter escrito.
2. **Apliquem os três testes** a cada uma: informação, igualdade, passagem. Marquem a casa certa.
3. **Escrevam o dono do número.** Quem pode mudar este prazo sem pedir licença?
4. **Procurem a garagem.** De onde se chega ao serviço sem passar pelo gateway?
5. **Preencham "abre ou fecha"** para cada conferência.
6. **Perguntem até onde vai uma mudança** nos primeiros 10 minutos, e quem olharia.
7. **Peçam ao atendimento** três casos de gente barrada por engano no último mês.

O resultado cabe em uma ficha por rota, guardada ao lado da configuração:

| Campo | Exemplo da Luz Comum, fictícia |
|---|---|
| Rota e dono | `/faturas`, time de faturas |
| Quem pode chamar | Aplicativo e parceiro, com chave |
| Ritmo e susto | Parceiro: 100 por minuto, balde de 20 |
| Prazo e vagas | 1 segundo; até 30 das 100 vagas |
| Se a conferência falhar | Identidade fecha; cota abre com teto local |
| O que o serviço confere de novo | Se a fatura é daquela pessoa |
| Quem chama por dentro | Envio de e-mails, com identidade própria |
| Revisão | Rota sem uso por 90 dias sai |

## Exercícios
::: exercicio 1. Qual é a casa?
Diga se cada regra vai para o gateway, o BFF ou o serviço, e qual teste decidiu: (a) recusar pedido sem certificado; (b) esconder o gráfico quando a tela é estreita; (c) bloquear a segunda via para quem já pediu três no mês; (d) prazo de 2 segundos para `/consumo`; (e) mostrar o valor com vírgula no Brasil; (f) impedir que o parceiro veja o nome de cooperados.
:::

::: solucao
(a) Gateway. O pedido traz tudo o que é preciso, e vale para todos.

(b) BFF, ou a própria tela. Existe por causa do canal.

(c) Serviço. Depende do histórico da pessoa: falha no teste da informação.

(d) Gateway, com valor escolhido pelo time de consumo e um teto comum.

(e) Tela ou BFF. É apresentação. O serviço manda o número e a moeda.

(f) Serviço, que recebe quem está perguntando e decide o que devolve. Se só o gateway cortar o campo, qualquer caminho interno que atenda o parceiro o entrega. O gateway pode cortar **também**, como segunda camada.
:::

::: exercicio 2. O tamanho do susto
Um serviço aguenta no máximo 80 pedidos em quaisquer 60 segundos. O contrato com o parceiro é de 60 por minuto. (a) Uma janela fixa de 60 serve? (b) Que balde serve? (c) E se o contrato fosse de 75?
:::

::: solucao
(a) Não. O pior caso é 120.

(b) $b + 60 \le 80$, então $b \le 20$, com reposição de 1 por segundo.

(c) $b \le 5$. O parceiro teria de espalhar bem os pedidos, porque seis de uma vez já esbarram. Conte isso a ele antes de assinar. Um contrato de 75 com balde de 5 parece mais generoso que o de 60 com balde de 20, e para quem envia em rajada é pior.
:::

::: exercicio 3. Quem ocupou as vagas?
O gateway tem 80 vagas. A busca recebe 100 pedidos por segundo de 0,1 segundo. O relatório recebe 5 por segundo e passou a levar 30 segundos. (a) Qual é o piso da recusa? (b) Que prazo para o relatório mantém o uso total em metade das vagas? (c) O relatório precisa mesmo de 30 segundos. O que você propõe?
:::

::: solucao
(a) $A = 10 + 150 = 160$, e $1 - 80/160 = 50\%$ para todos, busca incluída.

(b) $10 + 5T \le 40$, logo $T \le 6$ segundos.

(c) Um prazo de 6 segundos mataria todo relatório. Ele não deveria segurar uma vaga: aceite o pedido, devolva um recibo com endereço e avise quando terminar. É a decisão de [aula:sincassinc]. Enquanto isso não fica pronto, reserve um número pequeno de vagas para a rota.
:::

::: exercicio 4. A parceira que jura estar certa
O limite é de 1.000 por minuto, dividido por igual entre 5 cópias. A parceira envia exatamente 1.000. (a) Que parte é recusada com sorteio pedido a pedido? (b) E se ela usar uma única conexão, presa a uma cópia? (c) O que escrever no contrato?
:::

::: solucao
(a) $\sqrt{4/(2\pi \cdot 1000)} \approx 2{,}5\%$.

(b) Aquela cópia aceita 200. São recusados 800, ou 80%.

(c) O número combinado, como ele é contado, a folga esperada e o comportamento da conexão. Ou um contador comum, se o parceiro não puder tolerar os 2,5%. Ele cobra uma consulta a mais por pedido e uma peça a mais que pode cair.
:::

::: exercicio 5. Prove quando os dois leitores concordam
Seja $g$ a função com que o gateway arruma um pedido $x$, e $s$ a função com que o serviço lê o que recebe. O gateway aplica uma regra $P$ a $g(x)$ e encaminha $g(x)$. (a) Mostre que, se $s(y) = y$ para todo $y$ que sai de $g$, o serviço só abre o que $P$ aprovou. (b) Dê um exemplo em que a condição falha mesmo com as duas funções iguais.
:::

::: solucao
(a) O serviço recebe $y = g(x)$ e abre $s(y) = y$. A regra foi aplicada a esse mesmo $y$. Logo o que se abre é o que foi aprovado.

(b) Seja $g = s$ a decodificação feita **uma vez**, e $x$ = `/%2569nterno`. Decodificar uma vez dá `/%69nterno`, e a regra aprova, porque o texto não começa com `/interno`. O serviço decodifica de novo e abre `/interno`. A condição pede que arrumar o que já está arrumado não mude nada, e aqui muda. Duas saídas: recusar pedidos que ainda contenham `%` depois de arrumados, ou decodificar em um lado só.
:::

## Um caso de qualificação: catorze serviços e uma proposta radical
::: exercicio Decida com fatos que puxam para lados diferentes
A Luz Comum cresceu. São 14 serviços, 5 times, um aplicativo, um site e 3 parceiros. Todos os números são inventados. Você recebeu sete fatos.

1. Mudar uma rota leva 9 dias úteis. O time do gateway diz que o trabalho em si leva 2 horas.
2. No ano passado houve três paradas gerais. Duas vieram de configuração do gateway publicada em todas as cópias ao mesmo tempo, de 35 e 50 minutos. A terceira foi do provedor de nuvem.
3. Uma auditoria achou 2 serviços que respondem por dentro sem perguntar quem chama.
4. O time do aplicativo quer que o gateway junte seis chamadas da tela inicial. Diz que é "mais rápido no gateway".
5. O maior parceiro reclama de 429 em cerca de 7% dos pedidos e jura que respeita o limite de 100 por minuto. O gateway roda 4 cópias.
6. O jurídico exige um registro único de quem acessou dados de consumo.
7. A diretoria propõe acabar com o gateway e deixar cada serviço se proteger, "como as empresas grandes fazem".

Proponha uma decisão, diga o que faria no primeiro mês e o que faria você mudar de ideia.
:::

::: solucao
**O que os fatos dizem quando lidos juntos.** O fato 1 é uma fila: 2 horas de trabalho e 9 dias de espera. Mais gente ajuda pouco enquanto toda rota passar pelo centro. O fato 2 soma 85 minutos no ano, acima dos 53 que uma meta de 99,99% permitiria. O problema comum às duas paradas é o **alcance** da publicação, e não a existência do gateway. O fato 5 tem uma explicação sem culpados: cota dividida por quatro, sorteio, e a fórmula dá 6,9% para quem envia os 100. Antes de responder ao parceiro, confira como as cópias contam.

**Uma decisão defensável: arranjo misto, com o gateway menor.** Ficam no centro identidade, ritmo, registro e o teto de vagas. Vão para os times as rotas e os prazos, em arquivos com dono e teste automático. A permissão sobre cada fatura fica no serviço. A tela inicial ganha um BFF do time do aplicativo: juntar seis chamadas é necessidade de uma tela, e o ganho de velocidade vem de juntar **perto dos serviços**, o que um BFF também faz.

**Por que recusar a proposta 7 agora.** O arranjo distribuído resolve o alcance do erro e a fila. Ele cobra que 5 times cuidem de 14 conferências e que alguém prove que todas estão ligadas. O fato 3 mostra que duas nem existem. O fato 6 fica mais difícil. Uma empresa que esquece 2 em 14 com um lugar central esqueceria mais com catorze. A proposta pode voltar quando houver uma plataforma que instale a conferência igual em todos.

**O primeiro mês, em ordem de risco.** Primeiro, os 2 serviços abertos: eles passam a exigir identidade. Segundo, publicação em etapas, começando por uma cópia, com alguém olhando e volta automática. Terceiro, os arquivos de rota por time. Quarto, o acerto da contagem com o parceiro.

**Outra decisão defensável** é ter dois gateways, um para parceiros e outro para os canais da casa. Ela corta o alcance pela metade e separa quem pode atrasar quem. Custa manter duas configurações iguais na parte comum, e é preciso mostrar como evitar que se afastem.

**O que faria mudar de ideia.** Se, depois das etapas, as paradas por configuração continuarem. Se o registro único puder ser montado a partir dos serviços. Se os times passarem de 15.

**Critérios de correção.** (a) Reconhece a fila no fato 1. (b) Atribui o fato 2 ao alcance da publicação. (c) Calcula os 6,9% ou pergunta como as cópias contam, antes de culpar o parceiro. (d) Trata o fato 3 como o mais urgente. (e) Separa a tela inicial da política comum. (f) Não responde ao fato 7 com autoridade ("empresas grandes") nem com medo, e diz em que condição ele seria a escolha certa. (g) Diz o que mede para saber se funcionou. Quem propõe apagar ou manter o gateway sem tocar em (b) e (d) não passa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Com que frequência a regra do negócio vaza para a configuração do gateway, e o vazamento cresce com a idade do repositório?

**Método.** Escolha de 40 a 60 repositórios públicos com configuração de gateway e histórico de pelo menos dois anos. Para cada regra, duas pessoas aplicam os três testes desta aula sem ver a resposta uma da outra. Meça a concordância antes de discutir os casos em que divergem. Se ela for baixa, a primeira descoberta é que os testes são ambíguos, e isso já é um resultado.

**Análise.** A parte de regras de negócio por repositório, ao longo do tempo, com um modelo que trate cada repositório como um grupo.

**Ameaças.** Repositório público é diferente do que as empresas usam. Exemplos de tutorial inflam a amostra: defina antes como excluí-los. O nome da rota engana quem classifica. E a definição é desta aula, de modo que o estudo testa a definição junto com o fenômeno.

**O que mudaria.** Se o vazamento for raro, o alerta contra gateways ambiciosos envelheceu, e o esforço deve ir para o alcance das mudanças.

# lembrar
## O que está firme, o que é costume e o que é aposta
**Demonstrado.** A janela fixa deixa passar até o dobro. O balde aceita no máximo o tamanho mais a reposição. Dividir a cota entre cópias recusa quem cumpre o combinado. Vagas comuns espalham a lentidão de um para todos. São resultados de modelos simples, e valem dentro das hipóteses.

**Documentado, com limites.** Uma mudança de configuração na entrada, publicada em todo lugar de uma vez, derrubou serviços enormes mais de uma vez. Filtros e programas leem o mesmo pedido de modos diferentes, e isso foi confirmado mais de mil vezes em laboratório.

**Costume.** "O gateway cuida da segurança." "Microsserviço precisa de gateway." "Regra nenhuma no gateway." As três frases cortam a conversa onde ela deveria começar.

## O debate: conferir no centro ou em cada ponta?
::: debate Duas heranças que ainda disputam o desenho
**No centro.** Anderson pede uma peça pequena que ninguém contorna e que se possa testar [@anderson1972, p. 17]. O guia do NIST reconhece no arranjo central um ponto único de aplicação, simples de vigiar e auditar [@nist228, p. 32].

**Em cada ponta.** Saltzer e Schroeder pedem o mínimo de mecanismo comum [@saltzer1975]. Bellovin propõe escrever a política em um lugar e aplicá-la em cada máquina, porque a porta única supõe que todos do lado de dentro merecem confiança [@bellovin1999, p. 37]. Andrade chega perto disso ao apontar que a conferência no serviço permite regras mais finas e isola melhor as quedas [@andrade2024, p. 51].

**Em que condição cada lado tem razão.** O centro ganha com poucos serviços, times pequenos, sistemas antigos que não se defendem e obrigação de mostrar um registro. A ponta ganha com muitos times, tráfego interno intenso e uma plataforma que instala a conferência igual em todos. Sem essa plataforma, "cada um confere" costuma querer dizer que alguns esqueceram. A posição desta aula: **conferência grossa no centro, conferência fina no serviço, números com dono, e o menor alcance possível para cada mudança.**
:::

## Problemas em aberto
::: aberto Fazer todos lerem o mesmo pedido
Akhavani e colegas trabalharam com HTTP/1.1 e deixam para pesquisa futura o HTTP/2 e outros conjuntos de programas [@akhavani2025]. **Como investigar:** gerar pares de peças reais, gateway e serviço, e procurar pedidos que os dois aceitam e entendem de modo diferente. **Dado:** versões públicas dos programas mais usados. **Ameaça:** o que aparece em laboratório depende da configuração, e a configuração real raramente é a de fábrica.
:::

::: aberto Provar que a conferência espalhada está ligada
O NIST registra que auditar o arranjo distribuído pode ser difícil, porque a aplicação da regra está em todas as cópias [@nist228, p. 38]. **Como investigar:** semear, em um sistema de teste, serviços sem conferência, e medir quanto tempo cada método de auditoria leva para achá-los. **Ameaça:** quem semeia sabe onde procurar. Outra equipe precisa fazer a busca.
:::

::: aberto Medir quem foi barrado sem merecer
Não encontramos nesta busca estudo que estime a parte de recusas injustas em gateways de produção, nem como ela se reparte entre grupos de clientes. **Como investigar:** sortear recusas, procurar a pessoa ou o parceiro e perguntar o que tentava fazer. **Ameaça:** quem desistiu não responde, e o registro das recusas pode guardar dado pessoal demais. Peça aprovação ética.
:::

## Leve isto para a segunda-feira
1. Escolha uma rota e aplique os três testes às regras dela.
2. Dê um dono a cada número: prazo, ritmo, tamanho do balde, vagas.
3. Descubra se existe um caminho até o serviço que não passa pelo gateway.
4. Mande a próxima mudança para uma cópia só, com alguém olhando.
5. Escreva "abre" ou "fecha" ao lado de cada conferência.
6. Conte as recusas de gente legítima, e não só as recusas.
7. Quando pedirem para juntar respostas no gateway, ofereça um BFF com dono.

**O que mudaria esta aula.** Um estudo que comparasse organizações antes e depois de mudar o arranjo. Ou a evidência de que regras geradas a partir do contrato do serviço ficam no gateway durante anos sem se afastar da origem. Até lá, a portaria confere crachá, encaminha e registra. Quem resolve o assunto é a sala.
