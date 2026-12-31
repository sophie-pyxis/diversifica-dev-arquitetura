# ideia
## A hora mais nova da tabela pode esconder uma loja parada
A parte curta mediu o frescor pela venda mais nova. É uma boa primeira medida, e tem dois furos que aparecem na primeira semana de uso.

```sql rodar
WITH vendas(loja, hora) AS (
  VALUES ('Centro', TIMESTAMP '2026-03-10 09:40'),
         ('Centro', TIMESTAMP '2026-03-10 09:52'),
         ('Porto', TIMESTAMP '2026-03-07 17:10'),
         ('Farol', TIMESTAMP '2026-03-10 09:31'),
         ('Farol', TIMESTAMP '2062-03-10 09:35')),
relogio AS (SELECT TIMESTAMP '2026-03-10 10:00' AS agora)
SELECT coalesce(loja, 'todas') AS loja,
       max(hora) AS mais_nova,
       date_diff('minute', max(hora), any_value(agora))
         AS idade_min,
       count(*) FILTER (WHERE hora > agora) AS no_futuro
FROM vendas, relogio
GROUP BY GROUPING SETS ((loja), ()) ORDER BY idade_min DESC, 1;
```

O Porto não manda nada há quase três dias. O total diz que está tudo ótimo: a venda mais nova é de 2062. Uma data digitada errada deixou a tabela "fresca" por 36 anos, e o alerta nunca mais tocará.

Sem o erro de 2062, o problema continuaria. O máximo responde "alguém mandou algo há pouco?". Ele fica bom enquanto **uma** loja funcionar.

::: definicao Idade da ponta e idade do corte
Seja $t$ o momento em que alguém lê a tabela.
- A **idade da ponta** é $t$ menos a hora do fato mais novo que está nela.
- O **corte** é o maior instante $c$ tal que todos os fatos ocorridos até $c$ já estão na tabela. A **idade do corte** é $t - c$.
:::

A ponta nunca é mais velha do que o corte, se as datas forem verdadeiras e houver fatos recentes. A ponta serve para saber se algo chegou. O corte serve para somar. "Quanto vendemos até as 9h?" só tem resposta se o corte passou das 9h. E o corte tem um defeito: a tabela não o conhece. Alguém precisa saber que lojas existem e quando cada uma terminou de mandar. Uma aproximação honesta é a **pior** idade entre as lojas esperadas, com a lista vinda de fora.

```svg alt="Três lojas em uma linha do tempo. Centro e Farol chegam perto de agora; Porto parou bem antes. O corte fica no fim do Porto, e a ponta no fim do Centro" legenda="Some só à esquerda da linha verde. A ponta amarela diz que alguma loja mandou algo; não diz qual falta."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="72" y="84" fill="#e6edf3" font-size="15" text-anchor="end">Centro</text><rect x="84" y="64" width="274" height="28" rx="4" fill="#6aaeff"/><text x="72" y="126" fill="#e6edf3" font-size="15" text-anchor="end">Porto</text><rect x="84" y="106" width="112" height="28" rx="4" fill="#f472b6"/><rect x="196" y="106" width="176" height="28" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="72" y="168" fill="#e6edf3" font-size="15" text-anchor="end">Farol</text><rect x="84" y="148" width="258" height="28" rx="4" fill="#6aaeff"/><path d="M196 50V204" stroke="#34d399" stroke-width="2" fill="none"/><path d="M358 50V204" stroke="#facc15" stroke-width="2" fill="none"/><path d="M374 50V190" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="4 4"/><text x="374" y="42" fill="#a9b7c6" font-size="15" text-anchor="middle">agora</text><text x="190" y="224" fill="#34d399" font-size="15" text-anchor="middle">corte: até aqui, todas mandaram</text><text x="392" y="250" fill="#facc15" font-size="15" text-anchor="end">ponta: o fato mais novo</text><text x="138" y="42" fill="#34d399" font-size="15" text-anchor="middle">pode somar</text><text x="280" y="42" fill="#facc15" font-size="15" text-anchor="middle">pode alarmar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M84 78H354"/></circle></svg>
```

Lukasz Golab e Theodore Johnson encontraram essa diferença em armazéns que recebem mais de cem fontes de uma rede de telecomunicações. Eles dão nome às duas bordas de uma tabela: a que tem ou pode ter dados, e a que já não deve mudar, segundo uma expectativa declarada, como "nada chega com mais de 15 minutos de atraso" [@golab2011, p. 117-118]. E mostram que a borda certa depende da pergunta. Um alarme de máquina sobrecarregada pode tocar com o primeiro registro. Uma soma por janela deve esperar a segunda borda [@golab2011, p. 114].

Bouzeghoub já observava, em 2004, que há várias definições de frescor na literatura, conforme a aplicação, e que juntar dados de idades diferentes pode trazer problemas de sentido [@bouzeghoub2004]. Lemos o resumo. A pergunta "qual definição?" vem antes de "qual ferramenta?".

## Três perguntas, e o que cada uma não vê
Os alertas da parte curta são **condições necessárias**. Se um dispara, algo merece um olhar. Se os três calam, sabe-se pouco.

| Alerta | Pega bem | Não vê |
|---|---|---|
| Frescor | carga parada, fonte desligada | uma fonte entre muitas; arquivo de ontem com data de hoje |
| Volume | arquivo cortado, carga repetida | metade a mais de um lado e metade a menos do outro |
| Esquema | coluna que saiu ou mudou de tipo | a mesma coluna com outro significado |

A vantagem deles é outra: são baratos e não exigem conhecer o negócio. Em um estudo com dados reais da Microsoft, os defeitos comuns de cargas repetidas incluem justamente mudança de esquema, vazios que aumentam e mudança de quantidade [@tu2023, p. 1]. O que exige conhecimento do assunto está em [aula:dimensoes].

## Uma meta de frescor pode ser escrita de três jeitos
O manual de confiabilidade do Google lista três formatos comuns: uma parte dos dados processada em até certo tempo; o dado mais velho com no máximo certa idade; a execução terminada com sucesso há no máximo certo tempo [@sreworkbook, seção Data freshness].

Leia como quem conhece a ponta e o corte. O primeiro admite uma cauda. O segundo cuida do que está esperando na fila, e não do que já saiu. O terceiro é a medida que a parte curta mostrou falhar sozinha. Ele não é inútil: responde "o programa rodou?". Em "Preveja" você verá um caso em que essa pergunta é a única que se consegue responder depressa.

## O que fica com as aulas vizinhas
A diferença entre dado recente e dado **a tempo** está em [aula:metricadado]. A meta com tolerância, em [aula:slo]. Parar a esteira quando o alerta toca, em [aula:gate] e [aula:disjuntordados]. O que fazer com uma coluna que mudou, em [aula:evolucao]. O atraso de um fluxo de eventos, em [aula:lag], e a hora de fechar uma janela, em [aula:marca]. Aqui cuidamos do alarme: **que limite pôr, e o que ele deixa passar?**

# imagine
## A prateleira da padaria e quem conhece a terça-feira
**Onde acerta.** O olhar de dez segundos é barato, vem antes de abrir a porta e não substitui a mordida. Quem olha não precisa saber fazer pão.

**Onde engana.** A pessoa da padaria sabe que terça tem feira na rua e que na véspera do feriado o pedido dobra. O alerta não sabe. Ele compara a prateleira de hoje com as outras terças e chama a feira de defeito. O olho humano traz anos de contexto que ninguém escreveu, e um limite de três desvios não traz nenhum.

**O que esconde.** Se há trinta pães às sete da manhã, talvez o forno tenha quebrado. Talvez o bairro tenha perdido a linha de ônibus, e a padeira, que notou a semana fraca, tenha assado menos de propósito. Nos dois casos a prateleira está igual. **Pouco pão é um fato sobre a prateleira. O motivo mora fora dela.** A cena de "Quebre de propósito" é sobre confundir as duas coisas.

# preveja
## "Carregamos de quatro em quatro horas, então o dado tem no máximo quatro horas"
Um laticínio coleta os registros das fazendas a cada 4 horas, e a coleta leva 20 minutos. Uma transformação roda uma vez por dia, à meia-noite, por 40 minutos. O painel é atualizado de hora em hora, em 5 minutos. Qual a pior idade que alguém verá na tela? E se a coleta passar a ser de hora em hora?

```python rodar
def visivel(agora, etapas):
    corte = agora
    for intervalo, duracao in reversed(etapas):
        corte = (corte - duracao) // intervalo * intervalo
    return corte


def pior(etapas):
    return max(m - visivel(m, etapas) for m in range(2880, 5760))


hoje = [(240, 20), (1440, 40), (60, 5)]
planos = {
    "hoje": hoje,
    "coleta a cada 1 h": [(60, 20)] + hoje[1:],
    "transformação a cada 4 h": [hoje[0], (240, 40), hoje[2]],
}
for nome, etapas in planos.items():
    print(f"{nome:25} pior idade {pior(etapas) / 60:.1f} h")
```

Vinte e nove horas. Quadruplicar o número de coletas tirou três. Mudar a etapa do meio tirou vinte.

::: teorema O relógio de cada etapa se soma
Uma cadeia tem $n$ etapas. A etapa $i$ começa a cada $I_i$, leva $d_i$ e lê o que a anterior já publicou quando ela começa. A idade do que aparece no fim é menor que
$$ \sum_{i=1}^{n} (I_i + d_i) $$
:::

::: demonstracao
Comece pelo fim, no instante $t$. A última execução terminada da etapa $n$ começou depois de $t - d_n - I_n$: se tivesse começado antes, a execução seguinte, $I_n$ depois, também já teria terminado. Ela leu o que a etapa $n - 1$ havia publicado naquele começo. Repita o argumento a partir dali. Cada etapa recua menos de $I_i + d_i$. Depois de $n$ recuos, chega-se ao instante em que a primeira etapa leu a origem.
:::

A soma dá 30 horas e 5 minutos. O programa achou um pouco menos porque os horários se encaixam. Duas consequências. Se os 1.440 minutos do meio não mudam, nenhuma compra na ponta importa. E um limite de alerta menor que essa soma vai tocar com tudo funcionando. A saída que não depende de correr é a etapa seguinte começar **quando a anterior termina**, assunto de [aula:agendadado].

## "Trinta horas sem venda: quebrou"
Um cinema de bairro fecha às segundas. Uma loja de material de mergulho vende três peças por dia. Em fonte movimentada, o silêncio denuncia a falha depressa. Em fonte quieta, ele é o normal.

Dá para calcular quanto silêncio é suspeito. Suponha que os fatos cheguem ao acaso, em média $\lambda$ por hora. A chance de não ver nenhum em $h$ horas é $e^{-\lambda h}$. Para que um silêncio normal passe do limite só uma vez em mil, é preciso
$$ h = \frac{\ln 1000}{\lambda} \approx \frac{6{,}9}{\lambda} $$

| Fonte | Fatos por hora | Limite de silêncio |
|---|---|---|
| Caixa de supermercado | 60 | 7 minutos |
| Farmácia pequena | 2 | 3 horas e meia |
| Material de mergulho | 0,125 | 55 horas |

A última linha é ruim, e nenhum ajuste a melhora. Com três vendas por dia, quem só olha as vendas leva mais de dois dias para desconfiar, ou aceita alarmes falsos. **O limite está na fonte, e não na ferramenta.**

A saída é mudar de testemunha. Vigie duas coisas, com dois limites:

| Pergunta | O que medir | Limite para a loja de mergulho |
|---|---|---|
| O programa está vivo? | hora da última execução que terminou bem | curto: um ciclo e uma folga |
| O mundo está calado demais? | idade da venda mais nova | longo: 55 horas de loja aberta |

A primeira é justamente a medida que a parte curta condenou quando usada sozinha. Junto com a segunda, ela faz o que a venda não consegue. Resta um buraco: a execução que termina bem e lê uma pasta vazia, todos os dias. Para fechá-lo, peça à origem que mande um **sinal de vida**, uma linha de teste com hora, que percorre o mesmo caminho das vendas. [aula:replica] usa a mesma ideia em bancos.

O modelo supõe um ritmo constante, e o comércio tem horário. Conte só as horas em que a loja está aberta. Na segunda-feira do cinema, o relógio do silêncio para.

# rodar
## Três desvios com quatro semanas não são três desvios
O desafio da parte curta troca a faixa fixa por "três desvios-padrão". A regra costuma vir com um número: com dados em forma de sino, um valor normal só passa de três desvios uma vez em 370. Isso vale quando se **conhece** a média e o desvio. Você tem quatro terças.

```python rodar
from random import Random
from statistics import mean, stdev

sorte = Random(3)


def falsos(semanas, vezes=6000):
    toques = 0
    for _ in range(vezes):
        passado = [sorte.gauss(200, 10) for _ in range(semanas)]
        hoje = sorte.gauss(200, 10)
        toques += abs(hoje - mean(passado)) > 3 * stdev(passado)
    return toques / vezes


for semanas in (4, 8, 26):
    print(
        f"{semanas:3} semanas: {falsos(semanas):.1%}",
        "de alarmes falsos",
    )
```

Com quatro semanas, o alarme toca à toa em 7,6% das vezes, vinte e oito vezes mais do que a promessa. Com oito, 2,5%. Nada estava errado nos dados: todos saíram do mesmo sorteio.

::: teorema A conta certa usa a distribuição de Student
Se os $n$ valores do passado e o de hoje são independentes, normais, com a mesma média e o mesmo desvio, então
$$ \frac{x - \bar{x}}{s\sqrt{1 + 1/n}} $$
segue a distribuição $t$ com $n - 1$ graus de liberdade. O alarme de $k$ desvios toca à toa quando o módulo dessa razão passa de $k/\sqrt{1 + 1/n}$.
:::

::: demonstracao
A diferença $x - \bar{x}$ é normal, com média zero e variância $\sigma^2 + \sigma^2/n = \sigma^2(1 + 1/n)$. O desvio $s$ é independente de $\bar{x}$ e de $x$, e $(n-1)s^2/\sigma^2$ tem distribuição qui-quadrado com $n - 1$ graus. A razão entre uma normal padrão e a raiz de uma qui-quadrado dividida pelos seus graus é, por definição, a $t$.
:::

Para $n = 4$, a conta exata dá 7,5%; para 8, 2,5%; para 26, 0,7%. O sorteio confirma. São dois erros somados: a média é um palpite, e o desvio é um palpite pior.

A engenharia da qualidade conhece isso há décadas. Quesenberry calculou, em 1993, que uma carta de controle de valores individuais precisa de cerca de **300 valores** para se comportar como se os limites fossem conhecidos [@quesenberry1993]. Lemos o resumo. No Brasil, a dissertação de Bruna de Oliveira, na UFSCar, chega a um ponto parecido em outro tipo de carta: quando o desvio é estimado, a própria taxa de alarme falso vira um número sorteado, porque depende da amostra que coube a cada um [@oliveira2020, p. 32]. São precisas muitas amostras grandes para que a carta funcione bem, e isso é inviável em muitos lugares [@oliveira2020, p. 63].

Trezentas terças são quase seis anos. Ninguém vai esperar. O que dá para fazer:

- **Comece largo e aperte.** Com quatro semanas, o limite que cumpre a promessa de uma em 370 é de dez desvios. Quase nada o alcança, e é bom saber disso.
- **Empreste força de tabelas parecidas.** Vinte lojas do mesmo tamanho dizem mais sobre a variação do que quatro terças de uma só.
- **Diga a idade do limite.** "Calculado com 8 semanas" ao lado do alerta muda a leitura de quem o recebe.

## Um feriado no passado cega o alarme
Agora o erro contrário. Entre as oito terças há um feriado, com 40 vendas. Hoje chegaram 130, e algo quebrou de verdade.

```python rodar
from statistics import mean, median, stdev

limpo = [200, 210, 190, 200, 205, 195, 198, 202]
com_feriado = limpo[:-1] + [40]
for nome, passado in (
    ("limpo", limpo),
    ("com feriado", com_feriado),
):
    d = (130 - mean(passado)) / stdev(passado)
    centro = median(passado)
    mad = median(abs(x - centro) for x in passado)
    r = (130 - centro) / (1.4826 * mad)
    print(f"{nome:12} média e desvio: {d:6.1f}   mediana: {r:6.1f}")
```

Com o passado limpo, 130 está a 11,5 desvios. Com o feriado dentro, está a 0,9: normal. Um único dia estranho inflou o desvio e baixou a média. A coluna da direita usa a **mediana** e a mediana das distâncias até ela, e continua gritando. O fator 1,4826 põe essa medida na escala do desvio-padrão quando os dados têm forma de sino.

A mediana aguenta até perto da metade de valores estranhos. O preço: ela usa menos da informação, e com poucos dados iguais a distância mediana pode dar zero, e a divisão quebra. A outra saída é marcar o feriado em um calendário. É a melhor, e pede alguém que mantenha o calendário.

## Quanto tempo o alarme leva para aprender a desgraça
Faixas calculadas com o passado recente têm um vício. Se a queda continua, ela vira passado.

```python rodar
passado = [655, 655, 655, 655]
for semana in range(1, 6):
    media = sum(passado[-4:]) / 4
    razao = 412 / media
    aviso = "ALERTA" if razao < 0.7 else "normal"
    print(
        f"semana {semana}: esperado {media:.0f},",
        f"razão {razao:.2f}, {aviso}",
    )
    passado.append(412)
```

```svg alt="Cinco semanas. O que chega é sempre 412. O limite começa em 459, desce para 416, 373, 331 e 288, e passa por baixo de 412 na terceira semana" legenda="O dado não melhorou: o limite desceu até ele. Vermelho é alerta, cinza é silêncio."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="24" fill="#facc15" font-size="15" text-anchor="start">limite: 0,7 do esperado</text><text x="380" y="24" fill="#6aaeff" font-size="15" text-anchor="end">chegou: 412</text><path d="M30 97H384" stroke="#6aaeff" stroke-width="2" fill="none"/><rect x="28" y="97" width="52" height="113" fill="#7f1d1d" opacity="0.75"/><text x="54" y="202" fill="#e6edf3" font-size="15" text-anchor="middle">alerta</text><text x="54" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><rect x="102" y="97" width="52" height="113" fill="#7f1d1d" opacity="0.75"/><text x="128" y="202" fill="#e6edf3" font-size="15" text-anchor="middle">alerta</text><text x="128" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><rect x="176" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="202" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">calado</text><text x="202" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><rect x="250" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="276" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">calado</text><text x="276" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><rect x="324" y="97" width="52" height="113" fill="#334155" opacity="0.75"/><text x="350" y="202" fill="#a9b7c6" font-size="15" text-anchor="middle">calado</text><text x="350" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><path d="M54 64L128 94L202 124L276 153L350 183" stroke="#facc15" stroke-width="2" fill="none"/><circle cx="54" cy="64" r="5" fill="#facc15"/><circle cx="128" cy="94" r="5" fill="#facc15"/><circle cx="202" cy="124" r="5" fill="#facc15"/><circle cx="276" cy="153" r="5" fill="#facc15"/><circle cx="350" cy="183" r="5" fill="#facc15"/><text x="200" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">semana</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54 64L128 94L202 124L276 153L350 183"/></circle></svg>
```

Duas semanas de aviso, e silêncio. A partir da terceira, 412 está dentro do esperado, porque o esperado se mudou para 412. **Todo alerta que aprende com o passado recente tem prazo de validade.** Se ninguém agir até lá, o defeito passa a ser a definição de normal.

Três defesas: congele a faixa enquanto o alerta estiver aberto; compare também com o mesmo mês do ano anterior; e mostre o tempo desde o primeiro aviso, e não só o estado de hoje. Este programa reaparece em "Quebre de propósito", com nome e endereço.

## Onde gastar quinze cargas por hora
Você pode fazer 15 cargas por hora, divididas entre três tabelas que mudam em ritmos muito diferentes. A intuição manda carregar mais a que muda mais. Meça cada tabela pela fração do tempo em que a cópia está igual à origem, uma das medidas de frescor do estudo de Cho e Garcia-Molina sobre cópias de páginas da web [@cho2003].

```python rodar
from math import exp


def frescor(mudancas, cargas):
    r = mudancas / cargas
    return (1 - exp(-r)) / r


muda = {"vagas": 24, "preços": 6, "endereços": 0.2}
total = 15
planos = {
    "iguais": {t: total / 3 for t in muda},
    "proporcionais": {t: total * m / sum(muda.values()) for t, m in muda.items()},
    "poupa a mais agitada": {
        "vagas": 3,
        "preços": 10,
        "endereços": 2,
    },
}
for nome, plano in planos.items():
    f = [frescor(muda[t], plano[t]) for t in muda]
    print(
        f"{nome:21}",
        *(f"{x:.0%}" for x in f),
        f"média {sum(f) / 3:.0%}",
    )
```

A divisão proporcional foi a **pior**. Todas ficam com 43%. Dividir por igual dá 59%.

::: teorema Repartir em proporção às mudanças nunca vence repartir por igual
Cada tabela $i$ muda ao acaso, $\lambda_i$ vezes por hora, e é copiada em intervalos regulares, $f_i$ vezes por hora. O frescor médio de uma tabela é $F(r) = (1 - e^{-r})/r$, com $r = \lambda_i/f_i$. Com o mesmo total de cópias, a média de $F$ na divisão proporcional é menor ou igual à da divisão igual.
:::

::: demonstracao
Logo após uma cópia, a chance de ela ainda estar igual depois de um tempo $u$ é $e^{-\lambda u}$. A média em um intervalo de tamanho $1/f$ é $f\int_0^{1/f} e^{-\lambda u}\,du = (1 - e^{-r})/r$.

Trocando a variável, $F(r) = \int_0^1 e^{-rs}\,ds$. Cada $e^{-rs}$ é convexa em $r$, e a integral de funções convexas é convexa.

Na divisão proporcional, todas as tabelas têm o mesmo $r$, que é a mudança média dividida pelo número médio de cópias, $\bar{\lambda}/\bar{f}$. O frescor de todas é $F(\bar{\lambda}/\bar{f})$. Na divisão igual, a tabela $i$ tem $r_i = \lambda_i/\bar{f}$, e a média desses $r_i$ é a mesma $\bar{\lambda}/\bar{f}$. Pela desigualdade de Jensen, a média de $F(r_i)$ é maior ou igual a $F$ da média.
:::

O motivo cabe em uma frase: a tabela que muda 24 vezes por hora estará velha quase sempre, e as cópias gastas com ela fazem falta nas outras. A terceira divisão tira cópias da mais agitada e chega a 61%.

::: limite Antes de tirar cargas da tabela mais agitada
A medida trata "igual" e "diferente" como tudo ou nada, e dá o mesmo valor a todas as tabelas. Se a de vagas decide consultas e a de endereços não decide nada, a média das três é a pergunta errada. Outra medida possível é o **atraso** médio, que cresce enquanto a cópia não vem. Ponha pesos, ou uma idade máxima por tabela, e refaça a conta.
:::

# linhas
## Linhas 3 a 5: subtrair horas pede um relógio só
"Agora menos a hora da venda" parece a parte tranquila. Duas armadilhas moram nela.

A primeira é misturar fusos. Se a loja grava 9h40 no horário de Brasília e o servidor pensa em horário universal, a venda parece ter três horas a mais. A tabela inteira fica atrasada, todos os dias, na mesma medida. Um atraso **constante e redondo** é quase sempre fuso.

A segunda aparece uma vez por ano, onde existe horário de verão. Em Lisboa, na madrugada de 29 de março de 2026, o relógio pula da 1h para as 2h.

```python rodar
from datetime import datetime
from zoneinfo import ZoneInfo

lisboa, utc = ZoneInfo("Europe/Lisbon"), ZoneInfo("UTC")
venda = datetime(2026, 3, 29, 0, 30, tzinfo=lisboa)
agora = datetime(2026, 3, 29, 3, 30, tzinfo=lisboa)
parede = agora.replace(tzinfo=None) - venda.replace(tzinfo=None)
de_fato = agora.astimezone(utc) - venda.astimezone(utc)
print("pelo relógio da parede:", parede)
print("tempo que passou:", de_fato)
```

A parede diz três horas, e passaram duas. Com um limite de duas horas e meia, o alerta tocaria à toa nessa noite. No outono acontece o contrário: o relógio volta, uma hora se repete, e um atraso real pode passar. Repare que as duas datas do programa **têm fuso**, e mesmo assim só a conversão para o horário universal dá a resposta certa.

A regra para guardar instantes é usar horário universal. A regra para **agendar** é outra: a carga que precisa estar pronta às 8h das pessoas deve ser marcada no fuso delas. Senão, em metade do ano, o relatório das 8h chega às 9h.

## Linha 4, outra vez: qual coluna é a hora do fato?
Toda tabela de vendas tem mais de uma hora. A parte curta avisou para usar a do fato. Na prática, a coluna mais à mão é a da carga, e até os manuais a usam. A página do dbt sobre origens, lida em 30 de dezembro de 2026, traz como exemplo de coluna para medir frescor `_etl_loaded_at`, cujo nome quer dizer "carregado em" [@dbtorigens, seção Source data freshness]. Quem copia o exemplo mede se a carga rodou.

Pode ser o que você quer. Só não chame de frescor do dado. Uma forma de não se enganar é escrever o nome inteiro no painel:

| Coluna | O que a idade dela quer dizer |
|---|---|
| hora da venda | há quanto tempo aconteceu o último fato que conhecemos |
| hora do registro na origem | há quanto tempo a origem anotou algo |
| hora da carga | há quanto tempo o nosso programa gravou |

As três diferenças entre elas localizam o atraso. Venda recente e carga velha: o problema é nosso. Carga recente e venda velha: o problema está antes de nós, ou ninguém comprou.

## Linhas 6 e 7: a mesma faixa é frouxa para uma tabela e histérica para outra
A faixa de 0,7 a 1,3 serve para uma tabela com 200 linhas. Servirá para uma com dez? Suponha que os fatos cheguem ao acaso, sem defeito nenhum, e conte em quantos dias a razão sai da faixa.

```python rodar
from math import exp, lgamma, log


def fora(media):
    dentro = 0.0
    for k in range(round(media * 2) + 40):
        if 0.7 * media <= k <= 1.3 * media:
            dentro += exp(k * log(media) - media - lgamma(k + 1))
    return 1 - dentro


for media in (10, 50, 200, 1000):
    print(
        f"{media:5} linhas por dia: {fora(media):.2%}",
        "de alarmes falsos",
    )
```

```svg alt="Quatro tabelas. O balanço normal vai de 0,05 a 1,95 com dez linhas, de 0,58 a 1,42 com cinquenta, de 0,79 a 1,21 com duzentas e quase nada com dez mil. A faixa fixa é a mesma em todas" legenda="Onde a barra sai da faixa verde, há alarme falso. Onde ela é um risco no meio, há defeito que passa calado."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="16" y="92" width="368" height="53" fill="#123a2e"/><path d="M16 118H384" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="4 4"/><rect x="52" y="35" width="28" height="167" rx="4" fill="#6aaeff"/><text x="66" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">10</text><rect x="142" y="81" width="28" height="75" rx="4" fill="#6aaeff"/><text x="156" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">50</text><rect x="232" y="99" width="28" height="37" rx="4" fill="#6aaeff"/><text x="246" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">200</text><rect x="322" y="115" width="28" height="5" rx="4" fill="#6aaeff"/><text x="336" y="228" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">10.000</text><text x="200" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">linhas por dia</text><text x="110" y="276" fill="#34d399" font-size="15" text-anchor="middle">■ a faixa de 0,7 a 1,3</text><text x="306" y="276" fill="#6aaeff" font-size="15" text-anchor="middle">■ o acaso, três desvios</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M66 39V197"/></circle></svg>
```

Com dez linhas por dia, um dia normal em cada quatro dispara o alerta. Com 200, quase nunca. A causa cabe em uma conta. Em contagens ao acaso, o desvio é a raiz da média, $\sqrt{\mu}$. Dividido pela média, vira $1/\sqrt{\mu}$: 32% para dez linhas, 7% para duzentas, 1% para dez mil. **A faixa em porcentagem precisa encolher quando a tabela cresce.** Para a de dez mil, perder 20% das linhas é um desastre, e 0,8 está dentro da faixa.

Uma faixa que acompanha o tamanho é $\mu \pm 3\sqrt{\mu}$: de 1 a 19 para dez linhas, e de 9.700 a 10.300 para dez mil. Trate-a como **piso** da folga. Vendas reais variam mais do que o acaso puro, porque chove, há promoção e o salário cai no dia 5. Tu e colegas olharam o problema de outro lado: para cargas que variam muito, a contagem de linhas é um mau vigia, e outra medida da mesma tabela serve melhor [@tu2023, p. 2].

Para a tabela pequena, some dias. Dez linhas por dia são 70 por semana, e uma semana ruim aparece com mais clareza do que uma terça ruim.

## Linhas 8 e 12: comparar nomes é o começo
A lista de colunas em ordem alfabética pega a que sumiu e a que chegou. Falta o tipo. E falta decidir o que é mudança: uma coluna **nova** quase nunca quebra quem lê pelo nome, e uma coluna que **sai** quase sempre quebra alguém. Um alerta que grita igual nos dois casos ensina a equipe a não ler. O que fazer em cada caso, e a mudança que nenhuma lista de colunas vê, estão em [aula:evolucao].

Um cuidado é só do alarme. Guarde a lista **combinada** à mão, com data e autor, e não a de ontem. Quem compara com ontem avisa uma vez, no dia da mudança. No dia seguinte, ontem já está errado, e o silêncio volta. É o mesmo vício da faixa que aprende.

## Linhas 10 e 11: quantos alarmes a sua equipe consegue ouvir
Suponha 150 tabelas, com os três alertas, conferidas uma vez por dia. São 450 conferências. Com 1% de alarme falso em cada, são 4,5 por dia, sem nada quebrado.

Agora suponha que, em um dia comum, três conferências tenham um defeito real, e que os alertas peguem dois. Chegam 6,5 avisos, e dois importam: **três em cada dez**. Quem recebe isso por um mês aprende que o aviso costuma ser nada, e está certo.

Para melhorar a proporção, há três alavancas, na ordem em que custam menos. **Agrupar**: se a origem parou, mande um aviso com as 12 tabelas dela, e não 36. **Apertar a pergunta**: 0,2% de alarme falso no lugar de 1% leva a menos de um por dia. **Vigiar menos**: a tabela que ninguém usa não precisa de alerta. A equipe da Meta que abandonou o primeiro sistema de avisos por excesso de alarmes falsos está em [aula:sdcontrato].

Há uma ideia comum que convém pôr em dúvida: a de que as pessoas "se acostumam" com o tempo. Jessica Ancker e colegas acompanharam 112 profissionais de atenção primária, de 2010 a 2013, que recebiam lembretes no prontuário eletrônico. A aceitação caía 30% a cada lembrete a mais na mesma consulta, e 10% quando a parte de lembretes repetidos subia cinco pontos. Lembretes **novos**, porém, não perderam força com o passar do tempo [@ancker2017]. O próprio artigo cita outro estudo em que a resposta caiu semana a semana. É saúde, em consultas, e não uma tela de dados. A pista útil: **repetição e acúmulo** cansam mais do que idade. Um aviso por problema, e não um por dia.

# quebre
## Dois caminhos, dois atrasos, e ninguém comparando
O monitor da parte curta media a hora do programa. Veja o que acontece quando ninguém mede hora nenhuma na saída.

A bolsa de Nova York mandava preços por dois tipos de caminho. Um era pago, direto para clientes. O outro ia para a fita pública, que todos leem. A regra proíbe entregar primeiro ao cliente. Em 2012, a agência reguladora concluiu que isso tinha acontecido, em momentos diferentes, entre 2008 e 2011 [@sec2012, p. 3].

Uma das causas era um defeito no programa que alimentava a fita, visível quando o volume subia. Em 6 de maio de 2010, dia de uma queda brusca do mercado, parte dos servidores ainda rodava a versão defeituosa. Em dois períodos de cinco minutos, o atraso médio neles foi de cerca de 3,7 e 5,3 segundos. Nos caminhos pagos, menos de 2 e de 16 milésimos [@sec2012, p. 7].

Leia com o vocabulário da aula. O frescor existia, em dois lugares, com valores muito diferentes. O que faltava era **alguém comparar**. A ordem diz que nem as áreas de negócio nem a de conformidade acompanhavam de forma sistemática a velocidade de um caminho contra a do outro. E as horas de saída de cada mensagem eram gravadas e, em geral, apagadas depois de três dias, para liberar disco. Isso dificultou saber quando houve atraso e de quanto [@sec2012, p. 8].

::: limite O que não se deve concluir
A própria ordem afirma que esses atrasos começaram depois da queda e **não a causaram** [@sec2012, p. 7]. Ela é um acordo entre a agência e a bolsa, e conta o caso pelo olhar de quem fiscaliza. Só alguns períodos foram examinados, porque os registros não existiam mais.
:::

Duas lições de baixo custo. Quando o mesmo dado sai por duas portas, compare as portas. E guarde as horas de passagem por mais tempo do que parece preciso: elas são pequenas, e só se tornam importantes depois.

## O valor estranho era a notícia
Existe uma história famosa sobre alertas de dados: um satélite teria visto o buraco na camada de ozônio, e o programa teria jogado os números fora, por serem baixos demais. Ela circula em livros. Vale conferir com quem estava lá, lembrando que quem estava lá também tem um lado.

Bhartia e McPeters, da equipe da NASA, contam assim. O programa calculava o ozônio a partir de perfis conhecidos, de 200 a 650 unidades. O que caía muito fora dessa faixa não podia ser calculado com segurança, e era **marcado**. Quando os dados da primavera de 1983 na Antártida foram processados, isso causou uma grande rejeição ali. Segundo eles, a equipe notou o problema em horas e o analisou em dias [@bhartia2018, p. 339].

O atraso veio de outros lugares. O processamento corria quase nove meses atrás do tempo real, e os dados de outubro de 1983 só foram processados em junho de 1984 [@bhartia2018, p. 336]. A estação de solo usada para conferir mostrava valores que discordavam do satélite, e que depois foram retirados [@bhartia2018, p. 337-338]. Uma equipe britânica publicou primeiro, em maio de 1985.

As duas versões ensinam a mesma coisa, e a segunda ensina mais. A faixa "de 200 a 650" foi escrita com o mundo que se conhecia. **Um alerta de faixa diz que o valor não cabe no que já vimos. Ele não diz se o errado é o valor ou o que já vimos.** O que salvou foi haver gente que olhava as rejeições. Quantas linhas a sua regra marcou ontem, e quem leu?

## O almoço que não apareceu
A rede de restaurantes populares de Porto Velame, as pessoas e os números são fictícios.

São seis unidades, com almoço a preço baixo. Tainá cuida dos dados. Quando a contagem de uma unidade sai da faixa, o painel da secretaria repete o último valor aceito, com um asterisco, até alguém conferir. A regra é dela, e nasceu bem: no ano anterior, um arquivo cortado fez a unidade do Cais aparecer com zero almoços, e a notícia correu.

Em uma terça de maio, o Cais mandou 412. O normal era 655. A razão, 0,63, disparou o alerta de volume. O painel mostrou 655*.

Tainá pediu o arquivo de novo. Veio igual. Escreveu para Dirce, que coordena a unidade, e recebeu uma linha: "O número está certo. Venha ver a porta". Com cinco outros chamados abertos, Tainá anotou "aguardando" e seguiu.

No sexto dia, quem telefonou foi Benício, assessor da secretaria. A reunião do orçamento seria dali a três dias. "Deixa segurado. Número sob suspeita não se publica." Não havia nada de sujo no pedido. Dois anos antes, uma queda falsa tinha custado dois cargos de cozinha, e ninguém os devolveu quando o erro foi achado.

Tainá foi à porta no oitavo dia. Desde o começo do mês, a entrada pedia um cadastro com comprovante de endereço. A ordem tinha vindo da própria secretaria. Dirce mostrou o caderno da cozinha: a comida preparada havia caído na mesma proporção. Duas testemunhas que não conversam, a catraca e a panela, diziam 412.

**Não faltava dado. Faltava gente.** Quem dorme na rua ou mora de favor não tem comprovante.

```svg alt="O painel repete 655 com asterisco. A catraca conta 412 e a cozinha caiu na mesma proporção. O alerta diz só que está diferente" legenda="A catraca e a cozinha não copiam uma da outra. Quando as duas concordam contra o painel, procure o que mudou no mundo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="70" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">o painel</text><text x="70" y="72" fill="#fb8b8b" font-size="20" text-anchor="middle" font-weight="700">655*</text><rect x="140" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="200" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">a catraca</text><text x="200" y="72" fill="#34d399" font-size="20" text-anchor="middle" font-weight="700">412</text><rect x="270" y="16" width="120" height="74" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="330" y="42" fill="#e6edf3" font-size="15" text-anchor="middle">a cozinha</text><text x="330" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">cai igual</text><rect x="90" y="122" width="220" height="56" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="145" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">alerta:</text><text x="200" y="167" fill="#e6edf3" font-size="15" text-anchor="middle">“está diferente”</text><path d="M200 92V120" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="20" y="208" width="150" height="40" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="95" y="234" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">defeito?</text><rect x="230" y="208" width="150" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="305" y="234" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">mudança?</text><path d="M150 180L110 206" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M250 180L290 206" stroke="#a9b7c6" stroke-width="2" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 92V122V178L290 206"/></circle></svg>
```

Naquele momento, o painel havia mostrado nove dias de almoços que ninguém comeu: 243 por dia, 2.187 ao todo. E a conta da seção anterior corria contra eles. Como a faixa usa as quatro últimas terças, duas semanas de números aceitos seriam suficientes para 412 virar o normal, e o alerta se calar com a porta ainda fechada.

### O que cada um tinha a perder
**Dirce** cumpria uma ordem que via funcionar mal, e tinha dito isso em uma linha só, por mensagem. **Benício** queria proteger as cozinheiras de um corte por engano. Se o número fosse verdadeiro, o corte ficaria mais provável, e ele não via como contar as duas coisas em cinco minutos de reunião. **Tainá** tinha uma regra feita para erro de arquivo, que agora escondia uma decisão da secretaria. Admitir isso era admitir que o painel mentiu com asterisco.

Ela escreveu três saídas:

| Saída | O que protege | O que custa |
|---|---|---|
| Manter 655* até depois da reunião | As cozinheiras, por três dias | A secretaria decide com um número que Tainá sabe ser falso |
| Publicar 412, sem comentário | A verdade do número | Quem lê conclui que o bairro precisa menos do serviço |
| Publicar 412, com a conferência e a mudança da porta na mesma linha | O número e o motivo provável | Expõe a ordem da secretaria na frente de quem a assinou |

Foi a terceira. A linha dizia: "Cais: 412 por dia desde 5 de maio, contra 655. Conferido com a cozinha. A queda começou no dia em que passou a valer o comprovante de endereço. Não sabemos quantas pessoas deixaram de vir por isso". Tainá mandou a Benício na véspera, com um telefonema antes. **Ninguém deve descobrir em público o que você já sabia em particular.**

O preço veio. Benício ficou duas semanas sem responder a ela. A ampliação da cozinha do Cais, que estava na pauta, foi adiada. A exigência do comprovante caiu em junho, e em julho a unidade servia 590, e não 655: parte das pessoas não voltou. E Tainá teve de escrever, no histórico do painel, que os nove dias com asterisco estavam errados.

A regra mudou em três pontos. O valor repetido dura **no máximo um dia**; depois, o painel mostra o que chegou, com a marca "não conferido". Todo alerta de volume pede uma segunda contagem, que não venha do mesmo sistema. E a mensagem ao responsável deixou de ser "arquivo com problema?" para ser "o que mudou aí?".

### A pergunta que supõe a resposta
Repare no primeiro pedido de Tainá: "mande o arquivo de novo". Ele já decidia que o defeito era do arquivo. O alerta diz "está diferente", e a cabeça completa com "está errado". O caso do satélite tem a mesma forma. Também ali foi preciso uma segunda medida, de outro lugar, para decidir entre instrumento e mundo, e foi a **falta** dela que custou meses.

O contrário também existe, e é mais comum do que a cena sugere. Na maioria dos dias, 63% das linhas é um arquivo cortado mesmo. A regra de segurar o número não era tola: nasceu para não repetir o vexame do ano anterior. O erro estava em não ter prazo.

::: exercicio A mensagem da véspera
Você cuida dos dados de uma rede de creches. A presença em uma unidade caiu de 90 para 58, e o alerta segurou o número. A diretora da unidade confirma: a obra na rua fechou a parada de ônibus. O coordenador da rede apresenta amanhã e pede para "não mexer nisso agora". Escreva a mensagem a ele, em até sete frases, e diga o que você publica.
:::

::: solucao
Uma versão: "Rogério, a presença na unidade Jatobá é 58, e não 90. Conferi com a lista de merenda, que caiu igual. A diretora liga a queda ao fechamento da parada de ônibus, no dia 3; é a explicação mais provável, e ainda não a provamos. Sei que a apresentação é amanhã, e por isso escrevo hoje. Se o 90 aparecer, alguém pode concluir que a unidade vai bem, e a obra dura mais dois meses. Proponho a linha: 'Jatobá: 58, conferido; parada de ônibus fechada desde o dia 3'. Posso estar ao telefone às 8h para ajudar com a resposta." Publica-se 58, com a nota.

**Correção, de 0 a 5.** Diz o número certo na primeira frase (1). Mostra a segunda testemunha (1). Separa o que foi conferido do que é provável (1). Reconhece o problema dele e avisa antes da reunião (1). Publica o número com o motivo, sem esperar a permissão para corrigir algo que sabe ser falso (1).
:::

**Um degrau acima.** Quem é especialista desenha o alerta para perguntar "o que mudou?", e dá prazo a todo número segurado. Quem dirige lê o episódio de outro jeito: a secretaria tomou uma decisão na porta de um restaurante e só soube do efeito porque uma analista de dados foi até lá. Ninguém tinha combinado que número observar depois da mudança. E o medo de Benício tinha uma causa que não era dele: ali, um número ruim costumava virar corte antes de virar pergunta. Enquanto for assim, sempre haverá alguém pedindo um asterisco.

## Quando não alertar
- **Ninguém age.** Se a resposta ao aviso é "amanhã eu vejo", mande um resumo por semana.
- **A fonte ainda está nascendo.** Nas primeiras semanas, registre e não avise. O passado ainda não existe.
- **O dia é sabidamente outro.** Feriado, inventário, greve anunciada. Marque antes, com prazo, e com o nome de quem marcou.
- **O dado é usado uma vez por mês.** Confira na véspera do uso.

# agora
## Três alertas para uma tabela sua, em uma tarde
1. **Quem usa, e quando.** Escreva a hora em que o dado velho atrapalha. É daí que sai o limite, e não do relógio da carga.
2. **Some a cadeia.** Para cada etapa, o intervalo mais a duração. Se a soma passa do limite do passo 1, nenhum alerta conserta: a cadeia precisa mudar.
3. **Liste as fontes esperadas.** À mão, com nome. Meça a idade de cada uma e mostre a pior.
4. **Escolha a faixa pelo tamanho.** Comece com $\mu \pm 3\sqrt{\mu}$ e alargue com o que o histórico mostrar. Marque os feriados.
5. **Grave o esquema combinado**, com data e autor.
6. **Escreva a mensagem.** O que mudou, desde quando, quem é afetado, qual a segunda contagem a olhar.
7. **Teste o alarme.** Pare a carga de propósito em um ambiente de ensaio. Alarme que nunca tocou não foi testado.

O passo 6 leva mais tempo do que os outros, e é o que as pessoas vão ler às 6h.

## Exercícios, do alerta à prova
::: exercicio 1. Qual dos três toca?
Diga que alerta da parte curta dispara, se algum: (a) a carga roda e lê o arquivo de ontem, com 200 linhas; (b) o arquivo de hoje chega duas vezes; (c) a coluna `valor` passa de reais para centavos; (d) uma das dez lojas para de mandar, e ela faz 8% das vendas; (e) alguém grava uma venda com data de 2062.
:::

::: solucao
(a) Frescor, porque a venda mais nova é de ontem. (b) Volume, pelo lado de cima: razão 2. (c) Nenhum. O nome e o tipo são iguais, e a quantidade também. (d) Nenhum: a razão é 0,92 e as outras lojas mantêm a ponta nova. Só a idade por loja mostra. (e) Nenhum, e pior: o alerta de frescor fica cego até 2062. Conte as datas no futuro.
:::

::: exercicio 2. A promessa do painel
Uma coleta roda a cada 30 minutos e leva 10. A limpeza roda a cada 60 e leva 15. O painel se atualiza a cada 15 e leva 5. (a) Qual o limite para a pior idade? (b) A diretoria pede "no máximo uma hora". Que mudança única mais ajuda? (c) Ela é suficiente?
:::

::: solucao
(a) $40 + 75 + 20 = 135$ minutos. (b) Mexer na limpeza, que responde por 75. Se ela passar a rodar a cada 15 minutos, com a mesma duração, a parcela cai para 30, e a soma, para 90. (c) Não. Falta encadear: se a limpeza começar quando a coleta termina e o painel quando a limpeza termina, os intervalos de 60 e 15 deixam de contar, e a soma vira $30 + 10 + 15 + 5 = 60$. Chega ao limite sem folga nenhuma. A resposta honesta à diretoria é "uma hora quando tudo corre bem", ou uma coleta mais frequente.
:::

::: exercicio 3. O silêncio da livraria
Uma livraria aberta 10 horas por dia vende, em média, 4 livros por hora. (a) Que limite de silêncio, em horas de loja aberta, toca à toa uma vez em mil? (b) Às segundas, ela vende 1 por hora. O que acontece com o limite de (a)? (c) O sistema caiu às 11h de uma segunda. Que sinal avisaria antes?
:::

::: solucao
(a) $6{,}9/4 \approx 1{,}7$ hora. (b) Em uma segunda normal, a chance de 1,7 hora sem venda é $e^{-1{,}7} \approx 18\%$. O alerta tocaria à toa várias vezes no dia. Ele precisa de um limite por dia da semana: 6,9 horas às segundas. (c) Com 6,9 horas de espera, só perto da hora de fechar. A última execução que terminou bem, ou uma linha de teste a cada 15 minutos, avisa em meia hora.
:::

::: exercicio 4. A faixa que cresce com a tabela
Uma tabela tem 2.500 linhas por dia, e a variação é só a do acaso. (a) Que faixa cobre três desvios? (b) Quantas linhas podem faltar sem que a regra de 0,7 a 1,3 perceba? (c) Seu histórico mostra desvio de 150, e não de 50. Que faixa você usa, e o que esse 150 lhe conta?
:::

::: solucao
(a) $\sqrt{2500} = 50$. De 2.350 a 2.650. (b) Até 750. (c) De 2.050 a 2.950, pelo histórico. O desvio triplo do acaso diz que há causas dentro dele: dia da semana, promoção, clima. Separe por dia da semana e refaça. Se o desvio cair para perto de 50, você ganhou um alarme três vezes mais sensível sem comprar nada.
:::

::: exercicio 5. Demonstre: uma só fonte viva esconde todas
Uma tabela recebe de $n$ fontes, e cada uma para com probabilidade $p$ em um dia, sem relação com as outras. O alerta usa a venda mais nova da tabela inteira. (a) Com que probabilidade há alguma fonte parada e o alerta fica calado? (b) Calcule para $n = 20$ e $p = 0{,}01$. (c) O que acontece quando $n$ cresce?
:::

::: solucao
(a) O alerta só toca se **todas** pararem, com probabilidade $p^n$. Alguma parou com probabilidade $1 - (1-p)^n$. Há fonte parada e silêncio em $1 - (1-p)^n - p^n$.

(b) $1 - 0{,}99^{20} - 0{,}01^{20} \approx 18{,}2\%$. Quase um dia em cada cinco.

(c) O primeiro termo faz a chance ir a 1, e $p^n$ vai a zero. Quanto mais fontes a tabela junta, mais provável que uma esteja parada, e menos provável que a ponta conte. **Juntar fontes piora o alerta de ponta nos dois sentidos.** Se as paradas vierem de uma causa comum, a conta muda, e o alerta melhora: nesse caso, todas param juntas.
:::

## Um caso de qualificação: a serra e a sirene
::: exercicio 6. Quarenta medidores de chuva
A Defesa Civil fictícia de Serra do Caju recebe dados de 40 medidores de chuva. Se chover muito em pouco tempo, uma sirene avisa dois bairros de encosta. A decisão precisa de dado com no máximo **30 minutos**. Fatos inventados:

1. Para poupar bateria, o medidor só transmite **quando chove**.
2. A transmissão sai a cada 15 minutos e leva 2. A junção dos dados roda a cada 30 e leva 3. A tela se atualiza a cada 10 e leva 1.
3. O alerta "medidor sem dado há 24 horas" tocava para 35 dos 40 em dias secos. Foi desligado em junho.
4. Seis medidores não mandam nada há 40 dias. É a estação seca.
5. Uma moradora, dona Lurdes, anota a chuva em um copo graduado e telefona quando passa de um risco.
6. O coordenador quer mostrar ao prefeito um número: "98% dos medidores no ar".

Escreva um parecer de até duas páginas: o que se sabe sobre os seis; se a cadeia cumpre os 30 minutos; os alertas que você poria; o que dizer ao prefeito; e o que faria antes da primeira chuva.
:::

::: solucao Uma resposta defensável, comentada
**Os seis.** Nada se sabe. Silêncio quer dizer "não choveu" ou "quebrou", e o medidor foi projetado para que as duas coisas pareçam iguais. O mesmo vale para os outros 34. O defeito está no desenho do aparelho, e não no limite de 24 horas.

**A cadeia.** $17 + 33 + 11 = 61$ minutos no pior caso, o dobro do permitido. A junção responde por mais da metade. Se ela rodar assim que chega uma transmissão, e a tela logo depois, a soma cai para $15 + 2 + 3 + 1 = 21$. Cabe, com nove minutos de folga.

**Os alertas.** *Vida:* cada medidor manda uma linha por dia, "estou aqui, chuva zero, bateria tal". Um dia sem ela chama uma visita. Custa um pouco de bateria, e é a despesa que mais vale na lista. *Na chuva:* se um medidor registra chuva forte e os dois vizinhos estão mudos, avise. *Cadeia:* hora da última junção que terminou bem, com limite de 10 minutos. Nada de alerta de volume: na seca a contagem é zero, e na tempestade é enorme.

**O prefeito.** "98% no ar" não tem base: ninguém mediu isso, e o alerta que mediria foi desligado. No lugar: "não sabemos quantos dos 40 funcionam. Vamos visitar todos até tal data, começando pelos que atendem os dois bairros da sirene". É pior de ouvir e é o que permite pedir a verba.

**Antes da chuva.** Visitar os seis e os das encostas, com água e um copo: despejar e ver se a tela muda, medindo os minutos. Testar a sirene. E combinar com dona Lurdes: ela é uma segunda testemunha, com telefone direto e alguém escalado para atender. Reconheça o trabalho dela, e não faça dela a única defesa de um bairro.

**Mudaria de ideia** se a linha diária acabasse com a bateria antes do fim da estação. Então valeria trocar a bateria por ronda, a cada mês.

**Outra resposta que se sustenta:** enquanto os medidores não forem conferidos, tocar a sirene por previsão do tempo. Haverá alarmes falsos, e o parecer precisa dizer quantos se aceitam e quem explica aos bairros.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Silêncio | Declara os seis quebrados, ou bons | Diz que não se sabe | Mostra que vale para os 40 |
| Cadeia | Olha só os 15 minutos | Soma 61 | Acha a etapa e refaz a conta |
| Alertas | Religa o de 24 horas | Pede sinal de vida | Cruza vizinhos durante a chuva |
| O número | Repete 98% | Recusa | Escreve a frase que o substitui |
| Pessoas | Ignora dona Lurdes | Agradece | Dá a ela um papel com limite |

## Uma pesquisa que cabe em dois meses
**Pergunta.** Quantos alertas de volume são defeito do dado, e quantos são mudança no mundo?

**Método.** Registre todo alerta de volume por oito semanas. Para cada um, procure uma segunda contagem, de outro sistema, e classifique: defeito, mudança real, alarme falso, sem conclusão. Duas pessoas classificam sem se falar.

**Dado.** A parte de cada tipo, com intervalo; o tempo até a classificação; e a primeira frase escrita por quem atendeu.

**Ameaças.** Nem todo dado tem segunda contagem, e os que têm podem ser os mais bem cuidados. A classificação pode seguir o que é mais cômodo. Oito semanas não veem o ano.

**O que mudaria.** Se quase nada for mudança real, a regra de segurar o número por mais tempo ganha força.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Em uma cadeia, intervalos e durações se somam no pior caso | provado nesta aula |
| Três desvios com quatro semanas tocam à toa em 7,5% das vezes | provado para dados normais e independentes, e simulado |
| Repartir cargas em proporção às mudanças não vence a divisão igual | provado, para a fração de tempo em dia e pesos iguais |
| Uma carta de controle individual pede cerca de 300 valores | calculado por Quesenberry [@quesenberry1993] |
| Lembretes repetidos e acumulados são menos aceitos | medido em 112 profissionais de saúde [@ancker2017] |
| O alerta deve perguntar "o que mudou?" | escolha da aula |

**Até onde lemos.** Das 11 obras desta aula, três foram lidas só no resumo: Bouzeghoub, Cho e Garcia-Molina, e Quesenberry. O texto diz delas só o que o resumo diz. As contas que apoiam os argumentos centrais foram refeitas aqui.

::: debate Limite escrito à mão ou aprendido?
**Aprendido.** Tu e colegas programam os limites a partir do histórico de cada carga e, em dados da Microsoft, acertam mais do que as configurações fixas de ferramentas conhecidas, que deixavam passar muitos defeitos [@tu2023, p. 8-9]. São os autores avaliando o próprio método. Com milhares de tabelas, ninguém escreve limites um a um.

**À mão.** O limite de frescor vem de uma decisão, "às 6h o forno acende", e nenhum histórico a conhece. E o limite aprendido aceita a queda que dura, como no Cais.

**A posição da aula.** Aprenda a faixa de volume, com o passado congelado enquanto houver alerta aberto. Escreva à mão o limite de frescor e o esquema. A quantidade é um hábito da fonte. O prazo e o formato são um acordo entre pessoas.
:::

## Perguntas em aberto
::: aberto Um limite que saiba distinguir defeito de mundo
Os métodos que lemos aprendem o que é diferente, e não por quê. **Como investigar:** juntar a cada alerta uma segunda fonte barata, como a venda do caixa ou a folha da cozinha, e medir quanto a dupla acerta a causa. **Ameaça:** a segunda fonte pode copiar a primeira, e concordar por isso.
:::

::: aberto Que idade mostrar a quem lê?
Bouzeghoub apontou problemas de pesquisa em aberto na avaliação do frescor já em 2004 [@bouzeghoub2004]. Uma pergunta continua na mesa de quem faz painel: com dez fontes de idades diferentes, mostra-se a pior, a média ou as dez? **Como investigar:** a mesma decisão, três telas sorteadas, e contar erros. **Ameaça:** em um teste as pessoas olham o rótulo com mais atenção do que em uma terça-feira.
:::

::: aberto Alarmes novos cansam ou não?
O estudo de Ancker não achou perda de força com o tempo, e cita outro que achou [@ancker2017]. **Como investigar** em dados: seguir alertas novos por seis meses, contando quantos são abertos em uma hora. **Ameaça:** a equipe melhora a tabela, os alertas rareiam, e a resposta muda por isso.
:::

## O que faria esta aula mudar de conselho
- Fontes que mandassem sinal de vida por padrão: o alerta de silêncio perderia a razão de ser.
- Evidência de que limites largos deixam passar mais dano do que os alarmes falsos causam.
- Um método que separasse defeito de mudança real sem perguntar a ninguém.

## Para a segunda-feira
1. De todas as fontes desta tabela, qual é a mais velha agora?
2. Há alguma data no futuro?
3. Qual é a soma dos intervalos e das durações, da origem à tela?
4. Se o número está segurado, desde quando, e quem está esperando?
5. Quem, fora do sistema, poderia dizer que o número estranho está certo?

A frase para guardar: o alarme sabe que algo está diferente. Se está errado, alguém precisa ir até a porta olhar.
