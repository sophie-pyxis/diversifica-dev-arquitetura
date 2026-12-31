# ideia
## Os três caminhos são três respostas à mesma pergunta: o que viaja?
Em [aula:oltp] ficou decidido **se** vale separar a análise da operação. Esta aula começa depois do "sim". Réplica, CDC e HTAP parecem três produtos em uma prateleira. São mais bem entendidos como três pontos em que se corta o caminho entre a venda e o relatório.

```svg alt="Três faixas: réplica com as mesmas páginas, cópia por CDC em outro formato e HTAP com os dois formatos" legenda="Compare o que viaja e o que fica. A réplica copia páginas, a captura copia mudanças, e o HTAP esconde uma cópia dentro do produto."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="12" y="14" width="376" height="66" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="40" fill="#6aaeff" font-size="17" text-anchor="start" font-weight="700">Réplica</text><text x="24" y="64" fill="#e6edf3" font-size="15" text-anchor="start">as mesmas páginas, em outra máquina</text><text x="376" y="40" fill="#a9b7c6" font-size="15" text-anchor="end">por linha</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" repeatCount="indefinite" path="M300 62H372"/></circle><rect x="12" y="92" width="376" height="66" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="118" fill="#34d399" font-size="17" text-anchor="start" font-weight="700">Cópia por CDC</text><text x="24" y="142" fill="#e6edf3" font-size="15" text-anchor="start">as mudanças, em outro formato</text><text x="376" y="118" fill="#a9b7c6" font-size="15" text-anchor="end">por coluna</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M300 140H372"/></circle><rect x="12" y="170" width="376" height="66" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="24" y="196" fill="#c084fc" font-size="17" text-anchor="start" font-weight="700">HTAP</text><text x="24" y="220" fill="#e6edf3" font-size="15" text-anchor="start">os dois formatos em um só produto</text><text x="376" y="196" fill="#a9b7c6" font-size="15" text-anchor="end">linha e coluna</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="4s" repeatCount="indefinite" path="M300 218H372"/></circle></svg>
```

::: definicao Três perguntas que descrevem qualquer opção
1. **O que atravessa?** Páginas do banco, mudanças de linhas, ou nada, porque o dado já está lá.
2. **Em que formato chega?** No mesmo da origem, ou em outro, escolhido para somar.
3. **De que instante é a leitura?** Quem garante que tudo o que o relatório lê pertence ao mesmo momento.
:::

A primeira pergunta decide quem sofre com a disputa. A segunda decide o custo da varredura, tratado em [aula:colunar]. A terceira quase nunca entra na comparação, e é a que gera a pior espécie de erro: o número plausível.

## HTAP mudou de sentido, e os autores discordam da fronteira
O termo foi definido pela consultoria Gartner em 2014 como uma arquitetura em que tecnologia de memória permite processar as duas cargas **sobre a mesma cópia em memória**. Em 2018 a mesma consultoria o ampliou, e a memória deixou de ser condição [@zhang2024, seção 2.1]. Quem lê um folheto precisa perguntar qual das duas definições ele usa.

A pesquisa também não fechou a questão. O levantamento de Zhang e colegas só aceita um banco **fortemente acoplado**, com linhas e colunas no mesmo produto, e deixa de fora os arranjos de vários bancos ligados por um processo de carga [@zhang2024, seção 3]. No Google, Yang e colegas construíram o contrário: um sistema separado, que lê o log de bancos transacionais que **não podiam ser alterados** e mantém uma cópia por colunas. Chamaram o resultado de "HTAP como serviço" [@yang2020, p. 3313].

O curioso é que o levantamento inclui esse sistema entre os seus exemplos. Pela descrição técnica, ele é a segunda opção da nossa aula, CDC com cópia colunar. Pelo nome, é a terceira. A conclusão prática é parar de discutir o rótulo e responder às três perguntas.

## Fresco e coerente são coisas diferentes
O atraso de uma cópia tem muitas medidas, comparadas em [aula:replica]. Aqui interessa uma propriedade que nenhuma delas mostra.

::: definicao Corte coerente
Numere as confirmações da origem: $1, 2, 3, \dots$ Uma leitura da cópia é um **corte coerente** se existe um único $p$ tal que cada tabela aparece como estava logo depois da confirmação $p$.
:::

Se cada tabela é carregada no próprio ritmo, uma pode estar na posição 4 e a outra na 2. Cada uma está certa. Juntas, mostram um momento que nunca existiu.

```python rodar
# (posição no log, tabela, pedido, valor)
log = [
    (1, "pedidos", "A", 80),
    (1, "itens", "A", 80),
    (2, "pedidos", "B", 50),
    (2, "itens", "B", 50),
    (3, "pedidos", "C", 70),
    (3, "itens", "C", 70),
    (4, "pedidos", "D", 40),
    (4, "itens", "D", 40),
]


def soma(tabela, ate):
    return sum(valor for posicao, onde, _, valor in log if onde == tabela and posicao <= ate)


chegou = {"pedidos": 4, "itens": 2}
print(
    "cada tabela até onde chegou:",
    soma("pedidos", chegou["pedidos"]),
    "contra",
    soma("itens", chegou["itens"]),
)
corte = min(chegou.values())
print(
    f"as duas até a posição {corte}:",
    soma("pedidos", corte),
    "contra",
    soma("itens", corte),
)
```

```svg alt="Quatro pedidos chegaram e só dois conjuntos de itens; uma linha amarela corta os dois no mesmo ponto" legenda="Cheio é o que chegou, tracejado é o que falta. À direita da linha amarela há pedidos sem itens. À esquerda, tudo combina."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">o que já chegou à cópia</text><text x="12" y="69" fill="#e6edf3" font-size="15" text-anchor="start">pedidos</text><rect x="110" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="138" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="180" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="208" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="250" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="278" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="320" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="348" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">D</text><text x="12" y="129" fill="#e6edf3" font-size="15" text-anchor="start">itens</text><rect x="110" y="104" width="56" height="36" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="138" y="128" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="180" y="104" width="56" height="36" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="208" y="128" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="250" y="104" width="56" height="36" rx="6" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="278" y="128" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="320" y="104" width="56" height="36" rx="6" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="348" y="128" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">D</text><g><path d="M243 36V150" stroke="#facc15" stroke-width="4" stroke-dasharray="7 4"/></g><text x="243" y="172" fill="#facc15" font-size="15" text-anchor="middle">corte: posição 2</text><text x="12" y="202" fill="#fb8b8b" font-size="15" text-anchor="start">sem corte: 240 contra 130</text><text x="12" y="226" fill="#34d399" font-size="15" text-anchor="start">no corte: 130 contra 130</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M110 92H236"/></circle></svg>
```

::: teorema A tabela mais atrasada manda
Uma cópia recebe as mudanças de cada tabela $i$ em ordem e já tem todas até a posição $p_i$. Ela guarda versões, como em [aula:mvcc]. Então o maior corte coerente que ela consegue servir é $p^* = \min_i p_i$.
:::
::: demonstracao
Em $p^*$, toda tabela tem $p_i \ge p^*$, logo recebeu todas as mudanças até ali. Com as versões guardadas, dá para ler cada uma como estava em $p^*$. É um corte coerente.

Para $p > p^*$, tome a tabela que tem $p_i = p^*$. A cópia não sabe se houve mudança nela entre $p^* + 1$ e $p$. Se houve, a leitura estaria errada. Sem outra informação, não pode prometer.
:::

É a regra do sistema do Google: ele anuncia um instante seguro, e o atraso desse instante é o da partição mais lenta [@yang2020, p. 3323]. A consequência é incômoda. **Pôr mais uma tabela na cópia pode piorar o frescor de todas.** E uma cópia que mostra cada tabela "o mais fresca possível" parece melhor no painel de atraso e é pior de usar.

# imagine
## O que a padaria não conta
A analogia acerta as três saídas e o motivo de cada uma. Ela esconde quatro coisas.

**O balcão guarda as notas até a sala dos fundos ler.** Se a pessoa dos fundos falta, as notas se empilham no balcão. Em um banco, essa pilha é o log, e ela ocupa o disco de quem vende.

**A nota pode chegar duas vezes.** Quem soma precisa saber qual já somou. Um número na nota resolve, desde que alguém o confira.

**O segundo balcão igual não é independente.** Ele copia o primeiro, inclusive a ordem de jogar fora o que já não serve. Se alguém nos fundos ainda está lendo um papel que o balcão da frente mandou descartar, um dos dois cede.

**No balcão reformado, a equipe é a mesma.** Há um lado de vender e um de somar, e a mesma pessoa corre entre os dois. O nome do móvel mudou. A disputa pelas mãos continua.

# preveja
## Quatro apostas sobre as três opções
**"A réplica está em outra máquina, então o relatório não toca no banco dos caixas."** Falsa em um dos ajustes mais usados. A próxima parte mostra o relatório da réplica segurando 200 mil versões no banco principal.

**"Com HTAP, acaba a cópia."** Os quatro tipos de arquitetura do levantamento de Zhang e colegas têm linhas **e** colunas, com alguma sincronização entre elas [@zhang2024, seção 1.1]. A cópia mudou de dono: quem a mantém é o fornecedor. Isso vale dinheiro, e é uma razão honesta para comprar. Não é o mesmo que não existir.

**"Atraso zero é sempre melhor."** Um teste de 2024 comparou cinco sistemas. O que garantia atraso zero perdeu 95% da vazão das transações com análise dentro, com as duas cargas no máximo, porque a leitura espera a cópia ficar em dia [@zhang2024hy, p. 948].

**"HTAP é uma categoria, então os produtos se parecem."** Na tese de Ferreira, na Universidade Federal de Pernambuco, três produtos vendidos como HTAP tinham três arquiteturas diferentes. Na base maior do teste, com tudo em uma tabela larga, dois ficaram mais rápidos do que em estrela, e o terceiro não conseguiu rodar por falta de memória [@ferreira2024, p. 96, 98-99]. Escolher "um HTAP" ainda não é escolher nada.

Um aviso sobre esse último estudo: ele só rodou consultas de análise. Diz como cada produto soma, e não como convive com vendas.

# rodar
## A réplica tem três saídas, e as três cobram
A primeira passada disse que não há saída de graça para a consulta longa na réplica. Dá para ver isso acontecer e dá para provar que não é falta de um ajuste melhor.

Montamos um PostgreSQL 18.7 e uma réplica na mesma máquina. Na réplica, uma consulta de oito segundos lê a tabela `t`, de 10 mil linhas. No principal, 20 atualizações da tabela inteira, cada uma seguida de limpeza. Repetimos com três ajustes. O roteiro não roda na página, porque precisa de dois servidores:

```sql
-- na réplica, um ajuste de cada vez
alter system set max_standby_streaming_delay = '0';   -- 1. cancelar logo
alter system set max_standby_streaming_delay = '-1';  -- 2. esperar sempre
alter system set hot_standby_feedback = on;           -- 3. avisar o principal
```

| Ajuste na réplica | Consulta longa | O que uma consulta nova via, 3 s depois | Versões mortas presas no principal | Páginas da tabela no principal |
|---|---|---|---|---|
| 1. cancelar logo | erro: `canceling statement due to conflict with recovery` | o valor atual, 20 | 0 | 247 |
| 2. esperar sempre | terminou | o valor da primeira volta, 1; faltavam 53 MB de log | 0 | 247 |
| 3. avisar o principal | terminou | o valor atual, 20 | 200.000 | 2.593 |

Na segunda linha, repare em quem paga: **todas as outras pessoas** que leem aquela réplica viam dados velhos por causa de uma consulta. Na terceira, quem paga são os caixas, em outra máquina.

::: teorema Uma réplica de páginas não atende às três pontas
Uma réplica aplica, na ordem, os registros de um principal e não guarda versões próprias. Nenhum ajuste garante ao mesmo tempo, para consultas de qualquer duração: (a) a consulta termina com a resposta certa; (b) o atraso da réplica fica abaixo de um limite $D$; (c) o principal limpa sem consultar a réplica.
:::
::: demonstracao
Suponha (b) e (c). Comece uma consulta na réplica, com a foto $s$, que dure mais do que $D$ e leia por último a linha $x$. Logo depois do começo, o principal muda $x$ e limpa a versão antiga. Por (c), ele faz isso sem saber da consulta. O registro da limpeza vai para a réplica, que por (b) precisa aplicá-lo em até $D$. Quando a consulta chega a $x$, a versão da foto $s$ não existe mais. Ela dá uma resposta errada ou é cancelada, contra (a).
:::

```svg alt="Triângulo com três vértices: consulta longa termina, cópia em dia e primário limpa" legenda="Cada lado do triângulo é um ajuste do PostgreSQL. Ele atende às duas pontas que toca e deixa a terceira de fora."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M200 52L62 200H338Z" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="200" cy="52" r="13" fill="#6aaeff"/><circle cx="62" cy="200" r="13" fill="#34d399"/><circle cx="338" cy="200" r="13" fill="#c084fc"/><text x="200" y="26" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">consulta longa termina</text><text x="12" y="234" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">cópia em dia</text><text x="388" y="234" fill="#c084fc" font-size="16" text-anchor="end" font-weight="700">primário limpa</text><text x="200" y="126" fill="#e6edf3" font-size="15" text-anchor="middle">escolha dois;</text><text x="200" y="148" fill="#e6edf3" font-size="15" text-anchor="middle">o terceiro paga</text><text x="200" y="184" fill="#facc15" font-size="15" text-anchor="middle"></text><circle class="pulso" r="8" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M200 52L338 200H62Z"/></circle></svg>
```

A prova mostra também a **saída pela porta**: negar a hipótese. Uma cópia alimentada por mudanças de linhas, e não por páginas, guarda as próprias versões e limpa quando quiser. O sistema do Google mantém dez horas delas [@yang2020, p. 3316]. É uma vantagem do CDC que não aparece na tabela da decisão da aula, e em alguns casos pesa mais do que o formato por coluna.

O manual oferece um consolo sobre o terceiro ajuste: a limpeza fica no máximo tão ruim quanto se a consulta rodasse no principal, e o resto do trabalho dela continua fora de lá [@pgstandby].

## O menor atraso possível não é zero, e tem fórmula
O exercício da primeira passada achou o maior intervalo que cabia em 300 segundos. A pergunta inversa é mais útil na compra: **qual é o menor atraso que este caminho consegue dar?**

::: teorema Menor pior atraso de uma cópia carregada em lotes
A captura leva $c$ segundos. Uma carga começa a cada $I$ segundos e dura $a + \rho I$: uma parte fixa $a$ e uma parte proporcional às mudanças acumuladas. O número $\rho$ é a **ocupação**, o tempo de carga que um segundo de mudanças pede. Uma carga só começa depois que a anterior termina.

Se $\rho \ge 1$, a cópia nunca acompanha. Se $\rho < 1$, o menor pior atraso é
$$ c + \frac{2a}{1 - \rho}, \qquad \text{com } I = \frac{a}{1 - \rho} $$
:::
::: demonstracao
A regra das cargas exige $a + \rho I \le I$, ou $I(1 - \rho) \ge a$. Com $\rho \ge 1$ e $a > 0$ isso é impossível. Com $\rho < 1$, exige $I \ge a/(1 - \rho)$.

No pior caso, a mudança perde uma carga por pouco: espera a captura, um intervalo e a carga seguinte, $c + I + a + \rho I$. Essa soma cresce com $I$, então o mínimo está no menor $I$ permitido. Nele a carga dura exatamente $I$, e a soma vale $c + 2I$.
:::

```python rodar
captura, fixo = 40, 20


def carga(intervalo, ocupacao):
    return fixo + ocupacao * intervalo


print("ocupação  menor intervalo  pior atraso")
for ocupacao in (0, 0.5, 0.8, 0.9, 0.95):
    intervalo = fixo / (1 - ocupacao)
    pior = captura + intervalo + carga(intervalo, ocupacao)
    print(f"{ocupacao:>8.0%}{intervalo:>15.0f} s{pior:>11.0f} s")
```

```svg alt="Curva do menor atraso possível, quase plana até 80% de ocupação e quase vertical depois de 90%" legenda="Para a direita, a carga gasta mais do tempo só para acompanhar as mudanças. A curva cruza o limite entre 80% e 90%."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M56 20V200H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M56 143H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 185L59 185L62 185L66 185L69 185L72 184L75 184L78 184L82 184L85 184L88 184L91 184L94 184L98 184L101 184L104 184L107 183L110 183L114 183L117 183L120 183L123 183L126 183L130 183L133 183L136 182L139 182L142 182L146 182L149 182L152 182L155 181L158 181L162 181L165 181L168 181L171 181L174 180L178 180L181 180L184 180L187 180L190 179L194 179L197 179L200 179L203 178L206 178L210 178L213 178L216 177L219 177L222 177L226 176L229 176L232 176L235 175L238 175L242 174L245 174L248 174L251 173L254 173L258 172L261 171L264 171L267 170L270 170L274 169L277 168L280 167L283 166L286 165L290 164L293 163L296 162L299 161L302 160L306 158L309 156L312 155L315 153L318 150L322 148L325 145L328 142L331 138L334 134L338 129L341 124L344 117L347 108L350 98L354 85L357 67L360 41" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="66" y="135.33333333333334" fill="#facc15" font-size="15" text-anchor="start">limite: 300 s</text><text x="56" y="222" fill="#a9b7c6" font-size="15" text-anchor="start">0%</text><text x="384" y="222" fill="#a9b7c6" font-size="15" text-anchor="end">ocupação: 95%</text><text x="66" y="34" fill="#fb8b8b" font-size="15" text-anchor="start">menor pior atraso possível</text><circle class="pulso" r="7" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M56 185L59 185L62 185L66 185L69 185L72 184L75 184L78 184L82 184L85 184L88 184L91 184L94 184L98 184L101 184L104 184L107 183L110 183L114 183L117 183L120 183L123 183L126 183L130 183L133 183L136 182L139 182L142 182L146 182L149 182L152 182L155 181L158 181L162 181L165 181L168 181L171 181L174 180L178 180L181 180L184 180L187 180L190 179L194 179L197 179L200 179L203 178L206 178L210 178L213 178L216 177L219 177L222 177L226 176L229 176L232 176L235 175L238 175L242 174L245 174L248 174L251 173L254 173L258 172L261 171L264 171L267 170L270 170L274 169L277 168L280 167L283 166L286 165L290 164L293 163L296 162L299 161L302 160L306 158L309 156L312 155L315 153L318 150L322 148L325 145L328 142L331 138L334 134L338 129L341 124L344 117L347 108L350 98L354 85L357 67L360 41"/></circle></svg>
```

O modelo é desta aula, e supõe um ritmo constante de mudanças. Ele diz três coisas que a reunião costuma errar. Uma máquina 10% mais rápida ajuda muito quem está com 90% de ocupação e quase nada quem está com 50%. A parte fixa, como abrir conexão e publicar a tabela, vale em dobro. E perto de 100% a cópia não fica "um pouco atrasada": ela se perde. Sirin e colegas observaram o mesmo em sistemas HTAP: quando as vendas geram dados novos mais depressa do que o sistema os propaga, o tempo das consultas dispara [@sirin2021].

## A foto por duplicação de páginas
Um dos primeiros desenhos de HTAP não copiava nada de propósito. O HyPer, em sua primeira versão, pedia ao sistema operacional uma cópia do processo inteiro. As duas partes dividiam a mesma memória, e só a página em que uma venda gravava era duplicada na hora. A foto ficava pronta em cerca de 10 milissegundos, quase sem depender do tamanho do banco [@kemper2010, p. 9 a 11 do PDF].

O preço está no tamanho da página, de 4 kB: mudar 100 bytes copia 4.096. Quantas páginas acabam copiadas? A conta é a mesma das linhas mudadas em [aula:mvcc].

```python rodar
import math

paginas, pagina, mudanca = 1_000_000, 4096, 100
print("mudanças     páginas copiadas  bytes por byte mudado")
for mudancas in (10_000, 100_000, 1_000_000, 5_000_000):
    copiadas = paginas * (1 - math.exp(-mudancas / paginas))
    vezes = copiadas * pagina / (mudancas * mudanca)
    print(f"{mudancas:>9}{copiadas / paginas:>19.1%}{vezes:>21.0f}")
```

Com poucas mudanças, cada byte mudado custa 41 copiados. Com muitas, as mudanças caem em páginas já copiadas, e o preço por byte baixa, mas quase toda a memória está em dobro. Raza e colegas mediram a troca com 16 consultas iguais: se cada consulta quer dados novos, a duplicação de páginas ganha nas consultas e tira vazão das vendas; se várias dividem a mesma foto, compensa transferir as mudanças de uma vez [@raza2020, p. 1-2]. A própria pergunta "quantos relatórios cabem na mesma foto?" já orienta a escolha.

# linhas
## Quatro sistemas lidos por dentro
As fichas de produto dizem "tempo real". Os artigos dos próprios autores dizem mais, e são citáveis. Todos os números desta tabela foram medidos por quem construiu o sistema.

| Sistema | O que viaja | Como a leitura fica coerente | Efeito medido na operação | Atraso medido |
|---|---|---|---|---|
| TiDB [@huang2020, p. 3077, 3081-3082] | o log de replicação, para nós que o convertem em colunas | a réplica pergunta ao líder até onde precisa ir e espera chegar lá | até 10% menos transações | na base maior, de 85% a mais de 99% das mudanças visíveis em menos de 1 segundo |
| F1 Lightning [@yang2020, p. 3316, 3323-3324] | mudanças capturadas do banco de origem | um instante seguro, igual para todas as partições | não informado nas partes lidas | mostrado em gráfico; escolhem disponibilidade antes de frescor |
| PolarDB-IMCI [@wang2023, p. 1-2] | o próprio log de recuperação, reaproveitado | repete o log em nós só de leitura | menos de 5% | menos de 5 ms no comum, menos de 30 ms em carga pesada |
| Colibri [@schmidt2024, p. 3290] | nada: linhas quentes e colunas frias no mesmo motor | a do próprio banco | até 10 vezes mais desempenho em carga mista | não se aplica |

Repare que o segundo sistema acelerou as consultas de porte médio em quase 12 vezes, em tempo de processador na fonte de dados [@yang2020, p. 3324], sem alterar o banco de origem. É o resultado mais próximo do que a rede de farmácias da aula procura.

Não ordene a tabela por atraso. Os testes usam cargas, tamanhos e máquinas diferentes, e "atraso" não é medido no mesmo ponto em todos.

## Reservar ou dividir: a forma da disputa
O HTAP costuma ser vendido com a frase "sem interferência". A pergunta certa é o que acontece quando as duas cargas querem a máquina inteira.

::: teorema Reserva fixa contra divisão na hora
Sozinha, uma máquina faz no máximo $V$ vendas por segundo ou $R$ relatórios por hora, e o trabalho se soma. Dividindo na hora, os pares possíveis $(v, r)$ são os que cumprem $v/V + r/R \le 1$. Reservando uma fração $\alpha$ para as vendas, são os que cumprem $v \le \alpha V$ e $r \le (1 - \alpha)R$. Todo par possível com reserva é possível sem ela, e os dois limites se tocam em um ponto só.
:::
::: demonstracao
Se $v \le \alpha V$ e $r \le (1-\alpha) R$, então $v/V + r/R \le \alpha + (1 - \alpha) = 1$. A igualdade pede as duas ao mesmo tempo: $v = \alpha V$ e $r = (1 - \alpha)R$.
:::

```svg alt="Reta que liga o máximo de relatórios ao máximo de vendas e, dentro dela, um retângulo que é metade de cada" legenda="A reta é a máquina compartilhada; o ponto amarelo mostra que uma carga cresce à custa da outra. O retângulo é menor, mas cada lado dele é garantido."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M50 20V200H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 40L364 200" stroke="#c084fc" stroke-width="4"/><rect x="50" y="120" width="157" height="80" rx="2" fill="#6aaeff" opacity=".35"/><path d="M50 120H207V200" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="226" y="84" fill="#c084fc" font-size="15" text-anchor="start">tudo dividido na hora</text><text x="62" y="166" fill="#6aaeff" font-size="15" text-anchor="start">metade</text><text x="62" y="186" fill="#6aaeff" font-size="15" text-anchor="start">reservada</text><text x="384" y="222" fill="#a9b7c6" font-size="15" text-anchor="end">vendas por segundo</text><text x="58" y="32" fill="#a9b7c6" font-size="15" text-anchor="start">relatórios por hora</text><circle class="pulso" r="7" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M50 40L364 200L50 40"/></circle></svg>
```

Dividir na hora nunca é pior **no total**. O que a reserva compra é outra coisa: com ela, as vendas não caem quando alguém roda dez relatórios. Sem ela, caem até zero, se ninguém limitar. É a mesma garantia que [aula:oltp] calculou como capacidade ociosa.

Milkai e colegas transformaram esse desenho em medida: rodam o sistema com várias misturas e traçam a **fronteira de vazão** [@milkai2022]. Uma curva encostada na moldura do gráfico quer dizer que as cargas mal se veem. Uma curva abaixo da diagonal quer dizer que elas se atrapalham **além** da divisão justa [@zhang2024, seção 5.4]. O modelo acima não explica esse caso, porque supõe que o trabalho só se soma. Na prática as cargas também disputam memória rápida: Sirin e colegas mediram queda de até 42% nas transações só por dividir a máquina [@sirin2021]. **Peça a curva ao fornecedor, e não dois números de pico.**

## Repetir sem somar duas vezes
Depois de uma queda, o leitor do log pode receber de novo mudanças que já aplicou. O manual do PostgreSQL diz que a posição do leitor só é gravada de tempos em tempos, e que evitar o efeito da repetição é tarefa de quem recebe; sugere guardar a última posição vista [@pglogical].

```python rodar
eventos = [
    (1, "centro", 5),
    (2, "norte", 3),
    (3, "centro", 2),
    (4, "norte", 4),
    (5, "centro", 1),
]


def somar_direto(copia, evento):
    _, loja, vendidos = evento
    copia[loja] = copia.get(loja, 0) + vendidos


def somar_com_posicao(copia, evento):
    posicao = evento[0]
    if posicao > copia.get("posição", 0):
        somar_direto(copia, evento)
        copia["posição"] = posicao


for nome, aplicar in (
    ("direto", somar_direto),
    ("com posição", somar_com_posicao),
):
    copia = {}
    for evento in eventos[:4]:
        aplicar(copia, evento)
    for evento in eventos[2:]:  # caiu e voltou da posição 3
        aplicar(copia, evento)
    print(f"{nome:<12} centro {copia['centro']}  norte {copia['norte']}")
print("certo        centro 8  norte 7")
```

::: teorema Guardar a posição elimina a repetição
A cópia guarda, **na mesma transação** em que aplica um evento, a posição dele. Ela ignora todo evento com posição menor ou igual à guardada. O leitor sempre recomeça de um ponto já aplicado ou do seguinte, e entrega em ordem. Então a cópia termina no mesmo estado que teria sem queda nenhuma.
:::
::: demonstracao
Vale sempre que o estado da cópia é o resultado de aplicar uma vez cada evento até a posição guardada $p$. No começo, $p = 0$ e nada foi aplicado. Um evento com posição até $p$ é ignorado, e nada muda. O primeiro com posição maior é o seguinte a $p$, porque o leitor não pula eventos: ele é aplicado e $p$ avança, juntos. Se a máquina cai no meio, a transação desfaz os dois. Em qualquer momento a propriedade continua verdadeira.
:::

As palavras "na mesma transação" são a parte que falha na prática. Gravar a soma em um sistema e a posição em outro reabre o buraco entre os dois. Como capturar as mudanças e o que fazer com exclusões é assunto de [aula:cdc].

## O log que espera por quem não vem
O preço mais perigoso do CDC está no banco de origem. O PostgreSQL guarda um marcador por leitor, e não apaga log que o leitor ainda não confirmou, **mesmo sem ninguém conectado** [@pglogical]. No nosso servidor, criamos um marcador e não lemos nada. Depois de 5, 10, 15 e 20 atualizações da tabela de 10 mil linhas, ele segurava 28, 60, 92 e 124 MB.

```svg alt="O disco do banco dos caixas se enche de log enquanto o leitor da cópia está parado; uma linha amarela marca o teto" legenda="O log cresce porque o leitor não o leu. O teto decide quem perde: sem ele, o banco dos caixas para; com ele, a cópia precisa ser refeita."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="12" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">disco dos caixas</text><rect x="20" y="40" width="120" height="150" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect class="move" x="24" y="90" width="112" height="96" rx="4" fill="#fb8b8b" opacity=".75"><animate attributeName="height" values="6;96;142;142;6" dur="8s" repeatCount="indefinite"/><animate attributeName="y" values="180;90;44;44;180" dur="8s" repeatCount="indefinite"/></rect><text x="80" y="136" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">log</text><path d="M144 72H236" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 5"/><text x="190" y="62" fill="#a9b7c6" font-size="15" text-anchor="middle">parado</text><rect x="244" y="40" width="136" height="64" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="312" y="78" fill="#34d399" font-size="15" text-anchor="middle">leitor da cópia</text><path d="M14 66H146" stroke="#facc15" stroke-width="3"/><text x="160" y="132" fill="#facc15" font-size="15" text-anchor="start">teto do log</text><text x="160" y="156" fill="#e6edf3" font-size="15" text-anchor="start">abaixo: a cópia espera</text><text x="160" y="176" fill="#e6edf3" font-size="15" text-anchor="start">acima: a cópia morre</text></svg>
```

O tempo até encher é uma divisão: espaço livre sobre a taxa de log. O que exige uma decisão é o que fazer antes disso. O parâmetro `max_slot_wal_keep_size` põe um teto, e o padrão é **sem teto**. Acima dele, o log é descartado, e a cópia pode não conseguir continuar [@pgreplica]. São duas perdas de tamanhos muito diferentes:

| Sem teto | Com teto |
|---|---|
| a cópia nunca perde mudança | a cópia pode morrer e precisar de carga completa |
| o banco de origem para quando o disco enche | o banco de origem não para por causa da cópia |
| o pior caso é de quem vende | o pior caso é de quem analisa |

O padrão do produto escolheu proteger a cópia. Quase nenhuma empresa escolheria isso se a pergunta fosse feita em voz alta.

# quebre
## O número que se perdeu na citação
Em um levantamento da área, lê-se que o TiDB leva **até** 1.000 milissegundos para levar as mudanças à cópia [@zhang2024, seção 2.2]. A aula [aula:oltp] repete a frase com a fonte. Fomos ao artigo original.

A tabela 4 dele mostra a distribuição. Com a base de 100 armazéns e 32 clientes de análise, 84,82% das mudanças ficaram visíveis em menos de 1 segundo com 64 clientes de venda, e 87,17% com 1.024 [@huang2020, p. 3082]. **Entre 13% e 15% demoraram mais do que isso.** O segundo não é o teto. É um ponto da distribuição, e a cauda ficou de fora.

Ninguém mentiu. Um resumo trocou "a maioria em menos de 1 segundo" por "até 1 segundo", e a segunda forma é a que entra em contrato. Se o painel da farmácia tivesse limite de 1 segundo, uma em cada sete mudanças chegaria tarde. Antes de comparar sistemas por frescor, peça o percentil que interessa à decisão, e com quantas consultas rodando ao mesmo tempo.

## O vencedor muda com o tamanho da base
O HyBench, de 2024, roda a mesma carga em cinco sistemas: um PostgreSQL comum com réplica por linha e quatro produtos HTAP. Ele junta vazão de vendas, de análises, de operações mistas e frescor em uma nota só [@zhang2024hy, p. 939, 948-949].

```svg alt="Três grupos de barras; a réplica é a mais alta no tamanho 1 e fica abaixo no 10 e no 100" legenda="Amarelo é uma réplica comum de PostgreSQL. Ela vence na base pequena e perde quando os dados crescem. No tamanho 100, um dos produtos não tem resultado."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="12" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">nota geral, dentro de cada tamanho</text><rect x="18" y="52.0" width="18" height="120.0" rx="3" fill="#facc15"/><rect x="40" y="131.125" width="18" height="40.875" rx="3" fill="#6aaeff"/><rect x="62" y="96.625" width="18" height="75.375" rx="3" fill="#34d399"/><rect x="84" y="72.25" width="18" height="99.75" rx="3" fill="#c084fc"/><rect x="106" y="97.0" width="18" height="75.0" rx="3" fill="#fb8b8b"/><text x="72" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">tamanho 1</text><rect x="146" y="89.56708407871199" width="18" height="82.43291592128801" rx="3" fill="#facc15"/><rect x="168" y="89.35241502683364" width="18" height="82.64758497316636" rx="3" fill="#6aaeff"/><rect x="190" y="52.0" width="18" height="120.0" rx="3" fill="#34d399"/><rect x="212" y="102.87656529516994" width="18" height="69.12343470483006" rx="3" fill="#c084fc"/><rect x="234" y="79.04830053667263" width="18" height="92.95169946332737" rx="3" fill="#fb8b8b"/><text x="200" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">tamanho 10</text><rect x="274" y="138.46288209606988" width="18" height="33.53711790393013" rx="3" fill="#facc15"/><rect x="296" y="143.70305676855895" width="18" height="28.29694323144105" rx="3" fill="#6aaeff"/><rect x="318" y="52.0" width="18" height="120.0" rx="3" fill="#34d399"/><rect x="340" y="139.64192139737992" width="18" height="32.35807860262008" rx="3" fill="#c084fc"/><text x="328" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">tamanho 100</text><rect x="12" y="208" width="14" height="14" rx="3" fill="#facc15"/><text x="32" y="221" fill="#facc15" font-size="15" text-anchor="start">réplica por linha</text><rect x="200" y="208" width="14" height="14" rx="3" fill="#6aaeff"/><rect x="222" y="208" width="14" height="14" rx="3" fill="#34d399"/><rect x="244" y="208" width="14" height="14" rx="3" fill="#c084fc"/><rect x="266" y="208" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="294" y="221" fill="#a9b7c6" font-size="15" text-anchor="start">quatro HTAP</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M27 44L155 44L283 126"/></circle></svg>
```

| Tamanho da base | Nota da réplica comum | Melhor HTAP | Colocação da réplica |
|---|---|---|---|
| 1 | 320 | 266 | 1º de 5 |
| 10 | 384 | 559 | 4º de 5 |
| 100 | 256 | 916 | 2º de 4 |

Na base pequena, a opção mais modesta venceu as quatro especializadas. É a evidência que faltava à condição da aula: "se o volume for pequeno, uma réplica resolve". Na base grande, um dos produtos fez mais de três vezes a nota dela.

::: limite Por que não decidir com esta tabela
A nota única mistura quatro medidas com um peso que os autores escolheram. As diferenças do meio da tabela são pequenas: no tamanho 10, a réplica fez 384 e o terceiro colocado, 385. E os quatro produtos aparecem como A1 a A4, sem nome.

O motivo do anonimato ensina algo sobre compras. Os autores explicam que as licenças desses produtos **proíbem publicar resultados de teste** sem autorização do fabricante [@zhang2024hy, p. 946]. Se o seu contrato tem essa cláusula, você pode medir e decidir, mas talvez não possa contar. Pergunte ao jurídico antes de prometer um relatório público.
:::

## Quem escolhe os pesos escolhe o vencedor
A aula trouxe uma matriz de decisão em que o CDC ganha. Voltemos à reunião da rede Boa Rua em que ela foi feita. As pessoas e os números continuam fictícios.

As notas já estavam no quadro, e as três pessoas concordavam com elas. Faltavam os pesos. Samara, que cuida dos dados, propôs varredura com peso 3. Dalva responde pelos caixas e achou que custo e operação valiam mais: a madrugada de quem opera não aparecia em lugar nenhum. Ivo, do planejamento, pôs peso 3 no atraso. Cada um apresentou a sua conta.

```python rodar
from collections import Counter
from itertools import product

criterios = ("varredura", "atraso", "custo", "operação")
notas = {
    "réplica": (1, 4, 4, 3),
    "CDC": (4, 3, 3, 2),
    "HTAP": (3, 4, 1, 3),
}


def total(opcao, pesos):
    return sum(n * p for n, p in zip(notas[opcao], pesos))


def ganha(pesos):
    pontos = {opcao: total(opcao, pesos) for opcao in notas}
    melhor = max(pontos.values())
    donos = [o for o in pontos if pontos[o] == melhor]
    return donos[0] if len(donos) == 1 else "empate"


def contar():
    return Counter(ganha(p) for p in product((1, 2, 3), repeat=4))


for quem, pesos in (
    ("Samara", (3, 1, 2, 1)),
    ("Dalva", (1, 1, 3, 2)),
    ("Ivo", (2, 3, 1, 3)),
):
    pontos = [total(o, pesos) for o in notas]
    print(f"{quem:<7}{pesos}  {pontos}  ganha: {ganha(pesos)}")
print(contar().most_common())
```

Cada pessoa, com pesos que defenderia em público, chegou à opção que já preferia. Nas 81 combinações de pesos de 1 a 3, a réplica ganha 35, o CDC, 30, e o HTAP, 4. Uma matriz assim não decide. Ela veste uma preferência com aritmética.

### O que cada um não tinha dito
**Samara** ganharia uma equipe com a cópia por CDC. Não era o motivo dela, mas era um interesse, e ela foi a primeira a dizer: "a opção que eu defendo aumenta a minha área; levem isso em conta".

**Dalva** tinha feito a conta do log. São 2 GB por hora e 60 GB livres. Se o leitor da cópia parar na sexta às 18h, os caixas param na virada de sábado para domingo. A cópia é de Samara; o plantão seria dela.

**Ivo** tinha um caso concreto. Na semana anterior, uma loja tinha ficado sem insulina por três horas porque o pedido de reposição olhava um estoque velho. Para ele, "tempo real" queria dizer isso.

### Restrição não se compra com ponto
A primeira saída foi notar um erro de método. Na soma, uma nota 4 em custo compensa uma nota 1 em varredura. Mas a réplica **não consegue** somar três anos dentro do prazo, e nenhum desconto muda isso. O programa da aula fazia o certo: eliminava por restrição, uma de cada vez. Peso só serve para escolher entre as que passaram. O assunto geral está em [aula:ponderar].

A segunda saída foi perguntar a Ivo que decisão mudaria com um segundo de atraso. O painel dos três anos, nenhuma: ele é lido na segunda-feira. O pedido de insulina, sim, e ele não é análise. É **uma** loja, **um** produto, uma busca por chave, que o banco dos caixas responde sem esforço. A necessidade dele era real e estava presa à opção errada.

### O que ficou combinado, e quem perdeu o quê
Escolheram o CDC. O log do banco dos caixas ganhou teto de 40 GB. Se o leitor parar, há 20 horas para consertá-lo; depois disso, a cópia morre, e não os caixas. Refazê-la leva nove horas, e o plantão dessa madrugada é da equipe de Samara, por escrito. A tela de reposição passou a consultar o estoque direto na origem, só por loja e produto.

Dalva aceitou mais uma dependência no banco que protege. Samara aceitou um plantão que não tinha. E Ivo ficou sem o painel de um segundo, que tinha prometido à diretoria; Samara foi com ele dar a notícia, com a tela de reposição pronta para mostrar.

### Fixar o critério antes muda o resultado?
Eric Uhlmann e Geoffrey Cohen pediram a pessoas que avaliassem candidaturas a um cargo de chefia na polícia. Elas não viam as qualificações de modo diferente conforme o gênero da pessoa. Mudavam **a importância** de cada qualificação, a favor de quem preferiam. No terceiro experimento, com 117 visitantes de uma praia e de uma feira, metade declarou os critérios antes de conhecer a candidatura. Sem essa declaração, os homens avaliaram melhor o candidato homem; com ela, a diferença sumiu [@uhlmann2005, p. 478].

São decisões de papel sobre contratação, com amostras pequenas, e a passagem para bancos de dados é desta aula. A cena usa o mecanismo, e não o tamanho do efeito. Quem viu as notas antes de escolher os pesos já não consegue escolher como se não tivesse visto. Repare também em um achado do primeiro experimento: quem mais se dizia objetivo foi quem mais ajustou o critério [@uhlmann2005, p. 476-477]. Declarar-se neutra não protege ninguém.

::: exercicio Os pesos chegaram depois
Em outra empresa, a comparação de três fornecedores já tem notas. Seu gerente escreve: "ajustei os pesos, agora o fornecedor B ficou na frente; pode fechar a apresentação". Você não sabe por que ele mudou. Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Recebi, Heitor. Com os pesos que combinamos em 3 de novembro, o A fica na frente; com os novos, o B. O que você viu que faz o prazo valer mais agora? Se for um fato novo, eu escrevo o motivo e a data na primeira página, e a mudança fica bem defendida. Se for preferência, sugiro mostrar as duas contas e dizer qual recomendamos. Consigo fechar hoje nos dois casos."

**Correção, de 0 a 5.** Mostra que a mudança de peso trocou o vencedor (1). Pergunta o motivo sem supor má-fé (2). Propõe registrar o motivo e a data (1). Oferece um caminho que não esconde a primeira conta (1). Trocar a planilha em silêncio zera a questão, e acusar o gerente na resposta também.
:::

**Um degrau acima.** Quem é especialista separa restrição de preferência antes de qualquer nota. Uma principal pede os pesos **por escrito, antes das notas**, a quem vai viver com o resultado, e mostra quantas combinações trocariam o vencedor. Uma diretora repara no que a reunião revelou sobre ela: pediu "tempo real" sem dizer para qual decisão, e três áreas passaram um mês preenchendo a palavra com o que cada uma precisava.

# agora
## Exercícios, da conta à banca
::: exercicio Que cópia é esta?
Responda às três perguntas da definição para cada arranjo: (a) uma réplica de PostgreSQL usada por um painel; (b) um arquivo com todos os pedidos, gerado à noite; (c) um banco que guarda cada tabela em linhas e, em outros nós, em colunas, alimentados pelo mesmo log.
:::
::: solucao
(a) Viajam páginas, pelo log. Chegam no mesmo formato. A leitura é de um estado que existiu, porque o log é aplicado em ordem, com atraso que depende do ajuste.
(b) Viaja a tabela inteira. O formato é o que quem gera escolher. O instante é o da foto usada na geração, **se** o arquivo inteiro sair de uma foto só. Dois arquivos, de duas fotos, não combinam entre si.
(c) Viajam mudanças, dentro do produto. Chegam em colunas. O instante depende de a leitura esperar ou não os nós de colunas: pergunte ao manual.
:::

::: exercicio Cabe em dois minutos?
Uma cópia tem captura de 15 segundos, parte fixa da carga de 12 segundos e ocupação de 70%. O limite é de 120 segundos. (a) Cabe? (b) No fim do mês, as mudanças aumentam 30%. Cabe ainda? (c) O que rende mais no fim do mês: cortar a parte fixa pela metade ou trocar a máquina por outra 20% mais rápida na parte proporcional?
:::
::: solucao
(a) $15 + 2 \cdot 12/(1 - 0{,}7) = 15 + 80 = 95$ segundos. Cabe, com intervalo de 40 segundos.
(b) A ocupação sobe para $0{,}7 \cdot 1{,}3 = 0{,}91$. O menor pior atraso passa a $15 + 24/0{,}09 \approx 282$ segundos. Não cabe. Um aumento de 30% nas mudanças triplicou o atraso.
(c) Parte fixa de 6: $15 + 12/0{,}09 \approx 148$ segundos. Máquina 20% mais rápida: a ocupação cai para $0{,}91/1{,}2 \approx 0{,}758$, e o atraso, para $15 + 24/0{,}242 \approx 114$ segundos. A máquina rende mais aqui, e só ela cabe no limite. Com ocupação baixa, a resposta se inverte.
:::

::: exercicio Teto do log
O banco de origem gera 1,5 GB de log por hora em dia comum e 4 GB por hora no pico de promoção. Há 90 GB livres, e a política da casa proíbe usar mais de 70% deles com a cópia. A equipe da cópia atende das 8h às 20h, de segunda a sexta. Que teto você põe? O que acontece se o leitor parar em uma sexta às 20h?
:::
::: solucao
O teto máximo é $0{,}7 \cdot 90 = 63$ GB. Em ritmo comum, isso dura 42 horas; no pico, 15 horas e 45 minutos.

De sexta às 20h a segunda às 8h são 60 horas. Mesmo em ritmo comum o teto estoura no domingo às 14h, e a cópia precisa ser refeita. Há três respostas honestas: alguém de plantão no sábado, com alarme em 20 GB; aceitar por escrito a recarga na segunda, com o painel fora do ar por algumas horas; ou mais disco. Pôr o teto em 90 GB só transfere o risco, em silêncio, para quem vende.
:::

::: exercicio O painel que não fecha
Um painel mostra a venda do dia e a quantidade de itens. De vez em quando há venda sem item. A equipe conferiu: cada tabela da cópia está no máximo 20 segundos atrasada. Explique a causa e dê dois consertos, com o preço de cada um.
:::
::: solucao
As tabelas estão em posições diferentes do log. A venda chegou à posição 900 e os itens à 870, por exemplo. O atraso de cada uma está no limite, e o corte não é coerente.

**Conserto 1:** publicar uma posição única, a menor entre as tabelas, e ler todas até ela. Preço: o painel fica com o atraso da mais lenta, e a cópia precisa guardar versões ou publicar as duas tabelas juntas. **Conserto 2:** juntar venda e itens na mesma carga e na mesma transação de gravação. Preço: a carga fica maior, e a parte fixa pode dobrar o intervalo mínimo.

Esconder as vendas sem item na consulta faz o sintoma sumir e deixa o total errado.
:::

::: exercicio Nível de qualificação: duas réplicas resolvem?
Uma equipe propõe duas réplicas de páginas: uma com `hot_standby_feedback` ligado, para relatórios longos, e outra que cancela logo, para telas.
1. A proposta contorna o teorema das três pontas?
2. Qual das duas pode assumir o lugar do principal em uma falha, e por quê?
3. Seja $\lambda$ o número de mudanças por segundo e $L$ a duração do relatório mais longo. Escreva quantas versões mortas a proposta segura no principal e compare com rodar o relatório lá.
4. Mostre uma terceira arquitetura que atende (a), (b) e (c), e diga qual hipótese do teorema ela nega.
:::
::: solucao
**1.** Não. O teorema vale para cada réplica. A primeira abre mão de (c): o principal espera por ela. A segunda abre mão de (a). A proposta separa **quem** sofre cada perda, o que é útil, e não elimina nenhuma.

**2.** A segunda. Ela está em dia, porque nada adia a aplicação. A primeira também aplica sem adiar enquanto o aviso funciona, mas leva a carga dos relatórios no momento da falha.

**3.** Com limpeza pela marca, $\lambda L$ versões, como provado em [aula:mvcc]. É o mesmo número que o relatório seguraria no principal. O que muda é o resto: processador, memória e leituras de disco saem de lá.

**4.** Uma cópia alimentada por mudanças de linhas, com versões próprias. Ela nega a hipótese de que a réplica aplica a limpeza do principal. A leitura longa segura versões **na cópia** (a), as mudanças continuam a ser aplicadas (b), e o principal limpa sem saber de nada (c). O custo novo: o log precisa esperar pelo leitor, e o disco do principal volta à conta por outra porta.

**Correção, de 0 a 10.** Item 1: 2 pontos. Item 2: 2. Item 3: 3, com a comparação. Item 4: 3, um deles por lembrar o log.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Qual é a distribuição do atraso da sua cópia, e ela muda com o número de consultas simultâneas?

**Dado.** Uma linha de pulso gravada na origem a cada segundo, como em [aula:replica], e a hora em que ela fica visível na cópia. Guarde também quantas consultas rodavam e quanto log faltava.

**Método.** Trace a curva inteira, e não a média. Compare as horas com poucas e com muitas consultas, no mesmo dia da semana. Em seguida, mude só o intervalo das cargas em dias sorteados, e veja se o menor atraso segue a fórmula da aula.

**Ameaças à validade.** O pulso mede uma tabela só; a sua consulta lê várias. Hora cheia tem mais vendas **e** mais consultas. Relógios de duas máquinas discordam, o que pesa se o atraso for de milissegundos.

**O que mudaria sua opinião.** Se o atraso não depender das consultas, a disputa não está na cópia, e comprar máquina para ela não ajuda.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado, dentro do modelo.** Uma réplica de páginas não atende ao mesmo tempo a consulta longa, a cópia em dia e a limpeza livre no principal. Uma cópia em lotes tem um menor atraso, que explode perto de 100% de ocupação. A tabela mais atrasada decide o corte coerente.
- **Medido por nós, em PostgreSQL 18.7.** Os três ajustes da réplica cobraram de três pessoas diferentes. Um marcador sem leitor segurou 124 MB em 20 atualizações.
- **Medido por quem construiu.** Perdas de 5% a 10% nas vendas com cópias separadas. Leia sempre com a cauda.
- **Escolha.** O teto do log, o percentil prometido, quem fica de plantão, e os pesos, antes das notas.

Até onde lemos: das 15 obras desta aula, 2 foram lidas só no resumo, e a nota de cada uma diz isso.

::: debate Um sistema só ou um sistema composto?
**Um só**, defendem Schmidt e colegas: levar dados de um lado a outro atrasa a informação, e um motor com linhas quentes e colunas frias pode servir às duas cargas mesmo quando os dados não cabem na memória [@schmidt2024, p. 3290].

**Composto**, respondem Yang e colegas com um caso real: havia vários bancos transacionais em uso, e trocá-los todos não era opção. A cópia separada permitiu que cada equipe cuidasse do seu sistema [@yang2020, p. 3313, 3316]. Eles mesmos dizem que um sistema novo, começando do zero, provavelmente ganharia com um desenho mais acoplado [@yang2020, p. 3314].

As duas posições respondem a perguntas diferentes: o que construir, e o que fazer com o que já existe. A tese de Ferreira chega ao mesmo ponto: o banco único é boa escolha para quem começa, e a troca de sistemas antigos traz um esforço que o teste não mede [@ferreira2024, p. 97].
:::

## Problemas em aberto
::: aberto Escalonar pelas três coisas de uma vez
O levantamento de 2024 aponta que os métodos conhecidos ajustam recursos pela carga ou pelo frescor, e que falta um que considere carga, recursos e frescor juntos [@zhang2024, seção 6]. Raza e colegas deram um passo: trocam o modo de funcionar conforme o que cada consulta exige, com ganho de até 50% nas análises em relação a esquemas fixos [@raza2020, p. 1].

**Pergunta:** quem define o frescor de que cada consulta precisa? **Método:** pedir a declaração a quem consulta e comparar com a decisão tomada depois. **Ameaça:** todos pedem o máximo quando pedir é grátis. **Mudaria a conclusão:** se as pessoas declarassem limites folgados, um escalonador por regras seria suficiente.
:::
::: aberto Um teste que mostre a cauda e a coerência
Os testes recentes medem frescor com um número por consulta ou uma média [@zhang2024, seções 5.4 e 5.5]. **Pergunta:** quantas leituras de um sistema misturam instantes diferentes? **Dado:** uma carga em que duas tabelas sempre têm a mesma soma, como pedidos e itens. **Método:** contar as leituras em que as somas divergem. **Ameaça:** sistemas que esperam a cópia nunca falham e parecem perfeitos; meça também a espera.
:::

## O que levar para segunda-feira
Um cartão com seis linhas, para preencher antes de ouvir qualquer fornecedor: a decisão que o dado serve; o atraso aceito, com percentil; o que a consulta varre; quem perde se a cópia parar; o teto do log; e os pesos, assinados. Se a primeira linha ficar em branco, a compra pode esperar.

Para continuar, leia o artigo do F1 Lightning, que é o mais franco sobre compromissos, e as seções 2 e 6 do levantamento de Zhang e colegas. Depois monte uma réplica na sua máquina e repita o experimento das três saídas.
