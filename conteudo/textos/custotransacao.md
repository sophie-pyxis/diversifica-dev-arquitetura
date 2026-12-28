# ideia
## "Custo de transação" e "custo por transação" são duas ideias
O título desta aula tem um falso amigo. Quem procura "custo de transação" em um livro de economia encontra outra coisa. Ronald Coase, em 1937, usou a expressão para o esforço de fazer negócio: achar com quem, combinar, escrever o contrato, fiscalizar. Oliver Williamson construiu sobre isso uma teoria inteira, que explica por que uma empresa faz algumas coisas dentro de casa e contrata outras [@williamson2009, p. 458]. Essa ideia pertence a [aula:makebuy].

Aqui a transação é a operação que a pessoa do outro lado queria concluir: um pagamento feito, uma consulta marcada, uma certidão emitida. O custo **por** transação é a conta inteira dividida por elas.

::: definicao As duas medidas desta aula
**Custo por transação concluída:** o custo total do serviço em um período, dividido pelo número de operações que chegaram ao resultado pedido no mesmo período.
**Tempo de mudança:** o tempo entre o momento em que se decide alterar o serviço e o momento em que a alteração serve a alguém. O pedaço que vai do código registrado à produção é o que o programa DORA mede.
:::

As duas parecem não ter relação, e por isso costumam morar em relatórios de áreas diferentes. Finanças acompanha a primeira. Tecnologia acompanha a segunda. A arquitetura decide as duas ao mesmo tempo, com o mesmo desenho, e quase nunca é cobrada por nenhuma. Esta aula põe as duas na mesma folha.

## Um governo escreveu a definição, e ela tem três cuidados
O manual de serviços digitais do Reino Unido traz uma das definições públicas mais claras. O custo por transação é o que o governo gasta **cada vez que alguém completa** a tarefa para a qual o serviço existe. A conta soma os gastos de **todos os canais**, inclusive o de ajudar quem não consegue usar a internet, e divide pelo total de transações concluídas [@govukcpt].

Três detalhes desse texto evitam discussões longas.

- **Concluída.** Quem desistiu no meio não entra embaixo da fração. O dinheiro gasto com essa pessoa continua em cima.
- **Todos os canais.** Se o aplicativo empurra gente para o telefone, o telefone está na conta.
- **Doze meses.** Depois do primeiro ano, a medida sai a cada três meses, sempre sobre os doze anteriores. Um dezembro cheio não vira recorde.

O manual manda deixar de fora o custo inicial que pode virar ativo e incluir a sua depreciação. É uma escolha contábil correta, e quem compara duas arquiteturas precisa lembrar dela: o projeto de migração vai aparecer aos poucos, diluído. As regras estão em [aula:capex] e [aula:depreciar].

## Fixo e variável descrevem um contrato, e não a natureza
A primeira passada tratou o custo fixo e o custo por transação como partes dadas da proposta. Vale perguntar de onde vêm.

Um custo é fixo **até certo volume e durante certo prazo**. O aluguel é fixo por um ano. O servidor é fixo até encher. A equipe é fixa até alguém pedir demissão. No longo prazo, tudo varia. Quando um arquiteto escolhe entre comprar capacidade e pagar por uso, ele está escolhendo **quem carrega o risco de o volume não vir**. No preço por uso, o fornecedor mantém a máquina ligada e cobra por esse risco em cada transação. Na capacidade própria, o risco é seu, e a transação sai barata.

Essa leitura muda a frase de Fábio. "Cobramos cinco vezes menos por transação" quer dizer, também, "o risco do volume agora é de vocês".

Para comparar duas arquiteturas sem depender de um volume só, existe um número melhor que o preço unitário. É a **elasticidade do custo**: em quantos por cento o custo total sobe quando o volume sobe 1%.

::: teorema A elasticidade é a parte variável da fatura
Se o custo total é $C(N) = F + vN$, com $F$ fixo e $v$ por transação, a elasticidade do custo no volume $N$ é

$$ \varepsilon(N) = \frac{vN}{F + vN} $$

Ela fica sempre entre 0 e 1, cresce com o volume e é igual à razão entre o custo da próxima transação e o custo médio.
:::

::: demonstracao
A elasticidade é a variação percentual do custo dividida pela do volume, $\frac{dC}{dN}\cdot\frac{N}{C}$. Como $\frac{dC}{dN} = v$, ela vale $\frac{vN}{F+vN}$, que é a parte variável do total. Dividindo em cima e embaixo por $N$, obtém-se $v$ sobre $C/N$: o custo da próxima dividido pelo custo médio. O valor cresce com $N$ porque $1 - \varepsilon = \frac{F}{F+vN}$ diminui.
:::

| Volume por mês | Enxuta | Robusta |
|---|---|---|
| 200.000 | 0,50 | 0,06 |
| 350.000 | 0,64 | 0,10 |
| 500.000 | 0,71 | 0,14 |
| 900.000 | 0,82 | 0,23 |

Leia assim: hoje, dobrar o número de clientes aumentaria a conta da enxuta em 50% e a da robusta em 6%. A mesma tabela lida ao contrário avisa do perigo: se metade dos clientes sair, a enxuta corta 25% da conta, e a robusta, 3%. **Elasticidade baixa é ótima na subida e cruel na descida.**

```svg alt="Barras empilhadas do custo por transação em 200, 500 e 900 mil. Enxuta: 0,20, 0,14 e 0,12, quase tudo por uso. Robusta: 0,32, 0,14 e 0,09, quase tudo fixo" legenda="Azul é o custo fixo dividido pelas transações, e encolhe com o volume. O contorno amarelo é a parte por uso, e não encolhe nunca. A enxuta fica sem azul para diluir, e a robusta ainda tem bastante."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="12" width="14" height="14" rx="3" fill="#6aaeff"/><text x="34" y="25" font-size="15" text-anchor="start" fill="#6aaeff">parte fixa</text><rect x="190" y="12" width="14" height="14" rx="3" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="210" y="25" font-size="15" text-anchor="start" fill="#facc15">por uso</text><rect x="28" y="168" width="44" height="52" fill="#6aaeff"/><rect x="29" y="116" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="50" y="109.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,20</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><rect x="84" y="199" width="44" height="21" fill="#6aaeff"/><rect x="85" y="147" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="106" y="140.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,14</text><text x="106" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><rect x="140" y="208" width="44" height="12" fill="#6aaeff"/><rect x="141" y="156" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="162" y="149.44444444444446" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,12</text><text x="162" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">900</text><text x="106" y="264" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">enxuta</text><rect x="218" y="64" width="44" height="156" fill="#6aaeff"/><rect x="219" y="54" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="240" y="46.6" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,32</text><text x="240" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><rect x="274" y="158" width="44" height="62" fill="#6aaeff"/><rect x="275" y="147" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="296" y="140.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,14</text><text x="296" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><rect x="330" y="185" width="44" height="35" fill="#6aaeff"/><rect x="331" y="175" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="352" y="167.93333333333334" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0,09</text><text x="352" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">900</text><text x="296" y="264" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">robusta</text><path d="M14 220H388" stroke="#64748b" stroke-width="2"/><text x="200" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">milhares de transações por mês</text></svg>
```

## Tempo de mudança tem mais de um começo
O DORA define o tempo de mudança do registro do código até a produção [@dora2025]. A escolha é prática: os dois momentos estão gravados em máquina. O cliente, porém, começa a contar antes.

| Onde o relógio começa | O que inclui | Quem costuma usar |
|---|---|---|
| A necessidade aparece | fila de decisão, prioridade, projeto, código, entrega | quem espera |
| O trabalho começa | projeto, código, revisão, entrega | gestão da equipe |
| O código é registrado | revisão final, teste, entrega | DORA |

Marli disse na reunião que um conserto leva 30 dias para chegar ao cliente. Se a equipe de tecnologia responder "nosso tempo de mudança é de dois dias", as duas podem estar certas. A diferença de 28 dias é fila. Escrever o começo do relógio ao lado do número custa meia linha e evita essa briga. O estudo de uma organização financeira, que você verá em "Quebre de propósito", mostra o que acontece quando o relógio começa tarde.

As medidas do DORA, uma a uma, estão em [aula:dora]. Como aplicá-las a uma plataforma interna, em [aula:metricaplataforma].

## Onde esta aula termina
A escolha da unidade, os custos que entram na conta e a queda natural do custo médio estão em [aula:unitario]. A repartição do custo comum, em [aula:showback]. O dinheiro no tempo, em [aula:vpl]. A opção de adiar ou abandonar, em [aula:opcoes], e o custo de manter dois sistemas durante a troca, em [aula:dualrun]. Como o custo por transação chega ao resultado de um banco, em [aula:bancomargem]. Esta aula faz a ponte: **que desenho de sistema muda essas duas medidas, em quanto, e como mostrar isso a quem decide.**

# imagine
## O que as duas lavanderias mostram e o que elas escondem
**Onde acertam.** A pequena e a grande lavam a mesma camisa. Nenhuma é melhor. A conta depende de quantas pessoas entram, e essa é a pergunta que a reunião sobre tecnologia costuma pular.

**Onde enganam.** A lavanderia grande parece poder atender qualquer número entre dez e mil. Na vida real, a máquina número cinco chega em um caminhão, com instalação, obra e contrato. O custo fixo sobe em **degraus**, e logo depois de cada degrau a lavagem volta a ficar cara. Sistemas também têm degraus: o banco de dados que precisa ser dividido, a segunda região, a equipe de plantão.

**O que escondem.** As duas lavam no mesmo tempo. Ninguém contou quanto demora para a grande passar a aceitar edredom, ou para trocar um sabão que dá alergia. Se a pequena muda em uma tarde e a grande em três meses, o preço da lavagem conta metade da história.

E falta uma pessoa. A freguesa que mora longe, não dirige e só pode vir à noite não aparece em "quantas lavagens por mês". Ela aparece quando a loja da esquina fecha porque a grande lava mais barato.

# preveja
## O preço da etiqueta ganha da conta inteira
Na primeira passada, muita gente responde que a robusta já é a mais barata. O número 0,02 está escrito na proposta, e 0,32 precisa ser calculado. Quem prevê usa o que está à vista.

Um segundo erro, mais sutil, atinge quem fez a conta certa: achar que ela respondeu a pergunta. O empate em 500.000 saiu de dois números, a diferença de fixo e a diferença de preço por transação. Os dois são estimativas.

$$ N^* = \frac{F_2 - F_1}{v_1 - v_2} = \frac{40.000}{0{,}08} = 500.000 $$

Suponha que a diferença de fixo e a de preço possam estar erradas em 20%, para cima ou para baixo.

| | Diferença de preço 20% menor | Como na proposta | 20% maior |
|---|---|---|---|
| **Diferença de fixo 20% menor** | 500.000 | 400.000 | 333.000 |
| **Como na proposta** | 625.000 | 500.000 | 417.000 |
| **20% maior** | 750.000 | 600.000 | 500.000 |

O empate pode estar em qualquer lugar entre 333.000 e 750.000. Com a previsão de 350.000 para daqui a um ano, a decisão fica apertada em um canto da tabela e folgada nos outros. Essa é a informação útil: **a escolha resiste a quase todos os erros de 20%, e o canto frágil é aquele em que a diferença de fixo foi exagerada e a de preço por transação, diminuída.** Vá conferir esses dois números antes de discutir os demais. O método geral está em [aula:premissas].

Há um terceiro erro, estudado longe da tecnologia. Stefano DellaVigna e Ulrike Malmendier seguiram 7.752 pessoas em três academias de ginástica dos Estados Unidos. Quem escolhia a mensalidade fixa, de mais de 70 dólares, ia em média 4,3 vezes por mês e pagava mais de 17 dólares por visita. Um carnê de dez visitas saía por 10 dólares cada uma [@dellavigna2006, p. 694]. O grupo discute várias explicações e destaca o excesso de confiança: a pessoa compra a mensalidade de quem ela pretende ser.

Uma empresa não é uma pessoa em janeiro, e o estudo não trata de sistemas. A pergunta viaja bem, porém: **estamos comprando capacidade para o banco que somos ou para o que gostaríamos de ser?** A robusta, com 200.000 transações, é a mensalidade da academia.

## O volume previsto é o número mais otimista da sala
Fábio previu crescimento. Quanto se pode confiar em uma previsão de procura feita por quem quer o projeto? A tecnologia guarda poucos registros disso. Os transportes guardam muitos.

Bent Flyvbjerg, Mette Skamris Holm e Søren Buhl compararam o tráfego previsto com o observado em 210 obras de 14 países. Em nove de cada dez projetos de trilhos, a previsão de passageiros foi alta demais. Sem contar os casos extremos, a procura real ficou, em média, **51% abaixo** do previsto. Nas estradas, metade dos projetos errou por mais de 20%, para um lado ou para o outro. Em trinta anos de dados, as previsões não ficaram melhores [@flyvbjerg2013, p. 3, 7].

Trilhos e estradas erram de modos diferentes, e o grupo atribui parte da diferença à política: a obra de trilhos precisa de um número alto para ser aprovada. Um sistema de pagamentos não é um trem, e a transferência para a tecnologia é desta aula. A semelhança está na estrutura. Quem propõe a arquitetura de custo fixo alto precisa de um volume alto para defendê-la, e ninguém volta cinco anos depois para conferir.

Aplique o corte dos trilhos ao cenário alto do plano comercial: 900.000 viram cerca de 440.000. A robusta, que ganhava com folga, perde por pouco. O teste é grosseiro e leva dez segundos. Um teste melhor usa os dados da casa: **pegue as três últimas previsões da mesma área e veja quanto erraram.** Essa razão vale mais que qualquer método de previsão novo.

## Quando a média do volume é suficiente, e quando ela engana
O volume do ano que vem não é um número. É um leque. Usar a média do leque é um erro?

::: teorema Para comprometer-se de uma vez, a média do volume é suficiente
Se o custo de cada opção é uma reta, $C_i(N) = F_i + v_iN$, e a escolha é feita uma única vez, antes de conhecer $N$, então a opção de menor custo esperado é a de menor custo no volume médio.
:::

::: demonstracao
O custo esperado da opção $i$ é $\mathbb{E}[F_i + v_iN] = F_i + v_i\,\mathbb{E}[N] = C_i(\mathbb{E}[N])$. Comparar os custos esperados é comparar as retas no ponto $\mathbb{E}[N]$.
:::

O resultado tranquiliza e tem duas saídas de emergência. A primeira: ele fala do custo **total**. O custo **por transação** é uma curva, e a média dos custos unitários não é o custo unitário do volume médio. A segunda, mais importante: ele supõe que a escolha é definitiva. Se for possível trocar depois de ver o volume, o leque passa a valer dinheiro.

```python rodar
def mil(x):
    return f"{x:,.0f}".replace(",", ".")


cenarios = [(0.5, 250_000), (0.3, 350_000), (0.2, 900_000)]


def enxuta(n):
    return 20_000 + 0.10 * n


def robusta(n):
    return 60_000 + 0.02 * n


def media(f):
    return sum(p * f(n) for p, n in cenarios)


medio = media(lambda n: n)
print(f"volume médio: {mil(medio)}")
print(f"enxuta para sempre: {mil(media(enxuta))} por mês")
print(f"robusta para sempre: {mil(media(robusta))} por mês")
melhor = media(lambda n: min(enxuta(n), robusta(n)))
print(f"escolher depois de ver: {mil(melhor)} por mês")
troca = media(enxuta) - melhor
print(f"poder trocar vale até {mil(troca)} por mês")
print(f"unitário no volume médio: {enxuta(medio) / medio:.3f}".replace(".", ","))
unitarios = media(lambda n: enxuta(n) / n)
print(f"média dos unitários: {unitarios:.3f}".replace(".", ","))
```

No leque inventado, a enxuta vence na média, e poder trocar vale até 6.400 por mês. É esse valor que paga o trabalho de Davi de "isolar a parte de pagamentos para poder trocá-la". **A modularidade tem preço, e agora tem também um teto para o preço.** Se manter a peça isolada custar 10.000 por mês em equipe e lentidão, o isolamento sai caro neste caso. Se custar 2.000, compensa.

O teto supõe troca sem custo e sem demora. Com os 90.000 de migração e os três meses de espera, a opção vale menos. A aula [aula:opcoes] faz essa conta com calma.

## O número vai cair sozinho, e alguém vai comemorar
Se nada mudar na arquitetura e o volume passar de 200.000 para 350.000, o custo da enxuta desce de 0,20 para 0,157. São 21% de queda, sem que ninguém tenha tomado uma decisão. Antes de aplaudir um custo por transação menor, pergunte **quanto da queda o volume já explicava**. A conta está em [aula:unitario]. Aqui interessa o efeito sobre o arquiteto: em uma empresa que cresce, toda arquitetura parece estar melhorando. Em uma que encolhe, toda arquitetura parece ruim.

# rodar
## Quando trocar, se ninguém sabe se o crescimento continua?
A decisão da primeira passada terminou com uma pergunta difícil: o que acontece se o crescimento parar no mês que vem? A resposta costuma vir em forma de previsão. Existe outra forma, que dispensa a previsão, e vem de um problema clássico da ciência da computação: **alugar ou comprar esquis**.

Você vai esquiar e não sabe por quantos dias. Alugar custa pouco por dia. Comprar custa caro, uma vez. Se soubesse o número de dias, a escolha seria uma conta. Sem saber, qual regra evita o arrependimento? O problema foi estudado a partir dos anos 1980 para decidir o que guardar na memória dos computadores, e voltou para decidir compras de nuvem [@ai2014, p. 1-2].

No caso do banco, "alugar" é continuar na enxuta depois do empate, pagando um excesso por mês. "Comprar" é pagar os 90.000 da migração. A regra é surpreendente de tão curta: **continue até que o excesso acumulado alcance o preço da migração, e então migre.**

::: teorema A regra do excesso acumulado nunca custa mais que o dobro
Suponha que o excesso se acumule aos poucos, que a migração custe $M$ e seja imediata, e que depois dela não haja excesso. Seja $S$ o excesso total que existiria sem migrar, até o volume voltar para baixo do empate ou o serviço ser aposentado. Quem conhecesse o futuro pagaria $\min(S, M)$. A regra paga no máximo $2\min(S,M)$. E nenhuma regra fixa consegue garantir um fator menor que 2.
:::

::: demonstracao
Se $S < M$, a regra nunca migra e paga $S$, que é o mínimo. Se $S \ge M$, ela paga $M$ de excesso e mais $M$ de migração, $2M$ no total, contra $M$ de quem sabia. O fator é no máximo 2.

Para a segunda parte, tome uma regra qualquer que migra quando o excesso acumulado chega a $A$. O pior futuro para ela é o volume voltar para baixo do empate logo depois da migração. Ela terá pago $A + M$. Quem soubesse do futuro pagaria $\min(A, M)$. Se $A \ge M$, a razão é $(A+M)/M \ge 2$. Se $A < M$, é $(A+M)/A > 2$. Uma regra que nunca migra tem razão sem limite, porque $S$ pode crescer para sempre.
:::

```python rodar
MIGRAR = 90_000


def mil(x):
    return f"{x:,.0f}".replace(",", ".")


def excessos(meses):
    return [0.08 * 20_000 * m for m in range(1, meses + 1)]


def pela_regra(meses):
    pago = 0
    for e in excessos(meses):
        pago += e
        if pago >= MIGRAR:
            return pago + MIGRAR
    return pago


print("meses acima | nunca migrar | no empate | regra | ideal")
for meses in (6, 10, 12, 24, 36):
    nunca = sum(excessos(meses))
    regra = pela_regra(meses)
    ideal = min(nunca, MIGRAR)
    print(f"{meses:>11} | {mil(nunca):>12} | {mil(MIGRAR):>9} | {mil(regra):>7} | {mil(ideal):>6}")
```

```svg alt="Uma curva azul do excesso acumulado sobe devagar e cruza a linha tracejada de 90 mil no mês onze. Ali a regra migra, o custo salta 90 mil e depois fica plano" legenda="Siga a curva azul: é o que custa ficar, somado. Quando ela encontra o preço de migrar, pague uma vez e pare de perder. A conta final é cerca do dobro da ideal, e não cresce mais."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M58 206H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="211.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M58 134H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M58 62H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="67.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="58" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="136" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="214" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="292" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="370" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="214" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">meses acima do empate</text><path d="M58 141H376" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="66" y="160.2" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">migração: 90</text><path d="M58 206.0L84 204.8L110 202.5L136 199.1L162 194.5L188 188.7L214 181.8L240 173.7L266 164.5L292 154.2L318 142.6L344 130.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M344 130.0V65.2H376" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle cx="344" cy="130.0" r="7" fill="#e6edf3"/><text x="332" y="83.60000000000001" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">regra: paga 90</text><text x="332" y="102.60000000000001" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">e para</text><text x="306" y="199" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">excesso acumulado</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M58 206.0L84 204.8L110 202.5L136 199.1L162 194.5L188 188.7L214 181.8L240 173.7L266 164.5L292 154.2L318 142.6L344 130.0"/></circle><text x="14" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">milhares</text></svg>
```

Leia a tabela por linhas. A primeira coluna diz por quantos meses o volume fica acima do empate, subindo 20.000 a cada mês. Se forem seis, migrar no empate joga fora 56.400. Se forem 24, nunca migrar custa 480.000. A regra nunca é a melhor escolha e nunca é um desastre: fica em 195.600 no pior caso. O fator passa um pouco de 2 porque o excesso chega em parcelas mensais, e a última parcela ultrapassa o limite.

Então a regra é melhor que a previsão de Fábio? Depende do que se sabe.

- **Se há um contrato assinado que garante o volume**, use a conta comum e migre antes do empate.
- **Se só existe esperança**, a regra protege dos dois arrependimentos.
- **Se há uma previsão razoável**, combine: comece a preparar quando a previsão manda, e só assine quando o excesso acumulado passar de uma parte do preço, um terço, por exemplo.

::: limite O que a regra ignora
A migração leva três meses, e o excesso corre durante a obra. O volume pode **cair** depois da troca, e então a robusta custa mais, sem volta. O risco técnico de migrar com mais clientes não está na conta. E a regra compara o seu bolso com o de um adivinho, e não com o de um concorrente. Use-a como alarme, e não como piloto automático.
:::

## Por que o grande sai mais barato mesmo sem desconto
A robusta custa menos por transação porque alguém negociou assim. Há uma causa mais funda, que aparece em qualquer sistema que atende chegadas irregulares.

Imagine servidores que processam 10 pagamentos por segundo cada um. Os pagamentos chegam ao acaso, e o banco promete que a espera média ficará em até 10 milésimos de segundo. Quantos servidores são necessários? Dá para calcular com a fórmula de filas de Erlang. A última coluna mostra quantos servidores são usados para cada mil pagamentos por segundo.

```python rodar
def servidores(por_segundo, cada_um=10, espera_max=0.010):
    carga = por_segundo / cada_um
    c = int(carga) + 1
    while True:
        termo = soma = 1.0
        for k in range(1, c):
            termo *= carga / k
            soma += termo
        topo = termo * carga / c * c / (c - carga)
        espera = topo / (soma + topo) / (c * cada_um - por_segundo)
        if espera <= espera_max:
            return c
        c += 1


print("pagamentos/s | servidores | ocupação | por mil/s")
for n in (50, 100, 200, 400, 800, 1600):
    c = servidores(n)
    print(f"{n:>12} | {c:>10} | {n / (10 * c):>8.0%} | {1000 * c / n:>9.0f}")
```

O pequeno trabalha com 62% de ocupação e o grande com 96%, com a mesma promessa ao cliente. Quem é pequeno precisa de folga proporcionalmente maior, porque dois pagamentos ao mesmo tempo já formam fila. No grande, os azares se compensam. **Parte do custo por transação é o preço da irregularidade, e ele cai com o tamanho.**

Duas conclusões de arquitetura saem daí. Dividir um sistema em vinte peças, cada uma com a sua folga, desfaz esse ganho: vinte pequenos no lugar de um grande. E a proposta de pagar por uso é, em parte, a compra da irregularidade dos outros: o fornecedor junta milhares de clientes pequenos e trabalha com a ocupação do grande. O número 96% vem com um aviso. Um sistema tão cheio não tem de onde tirar fôlego quando uma máquina cai. O assunto continua em [aula:littleproc].

## A reta da robusta tem degraus
O gráfico da primeira passada desenha a robusta como uma linha lisa até 900.000. Raramente é assim. Suponha que cada bloco de 60.000 fixos aguente 400.000 transações, e que depois disso seja preciso comprar outro. Os números são inventados.

| Volume | Enxuta, total | Robusta com degraus, total | Quem ganha |
|---|---|---|---|
| 200.000 | 40.000 | 64.000 | enxuta |
| 399.000 | 59.900 | 67.980 | enxuta |
| 401.000 | 60.100 | 128.020 | enxuta, por menos da metade |
| 500.000 | 70.000 | 130.000 | enxuta |
| 800.000 | 100.000 | 136.000 | enxuta |
| 900.000 | 110.000 | 198.000 | enxuta |

Com esse tamanho de bloco, a robusta **não ganha em volume nenhum da tabela**, e o empate de 500.000 desaparece. A causa está no preço do bloco: 60.000 divididos por 400.000 dão 0,15 por transação, mais que os 0,10 da enxuta, antes de somar os 0,02. Um bloco que aguentasse 1.000.000 devolveria a vitória à robusta.

A pergunta que faltou à reunião cabe em uma linha: **até que volume os 60.000 aguentam, e o que acontece no dia seguinte?** Peça a resposta por escrito, com o tempo de resposta prometido nesse volume. Se a proposta só traz o preço e não traz a capacidade, ela trouxe metade da conta.

## Cada entrega também tem um custo fixo
O tempo de mudança entra na mesma matemática. Colocar uma versão no ar custa quase igual com uma alteração ou com dez: a reunião, o teste manual, a madrugada, o plano de volta. É um custo fixo **por entrega**. Quando ele é alto, a equipe junta alterações para dividi-lo. Enquanto junta, as que já estão prontas esperam.

Chame de $K$ o custo de uma entrega, de $T$ o intervalo entre entregas, em meses, e de $V$ o valor mensal das alterações que ficam prontas por mês. Uma alteração espera em média meio intervalo.

$$ \text{custo por mês}(T) = \frac{K}{T} + \frac{V\,T}{2} $$

::: teorema O intervalo ideal cresce com a raiz do custo de entregar
O custo é mínimo em $T^* = \sqrt{2K/V}$. Para reduzir o intervalo ideal à metade, é preciso reduzir o custo de cada entrega a um quarto.
:::

::: demonstracao
A derivada é $-K/T^2 + V/2$, que se anula em $T^2 = 2K/V$. A segunda derivada, $2K/T^3$, é positiva, então o ponto é mínimo. Trocar $K$ por $K/4$ divide a raiz por 2.
:::

A conta é parente da do tamanho de lote em uma fábrica, assunto do artigo clássico de Ford Harris, republicado em 1990 [@harris1990]. No desafio da primeira passada, ficam prontas 4 alterações por mês, cada uma rendendo 3.000 por mês, logo $V = 12.000$.

| Custo de cada entrega | Intervalo ideal | Espera média de uma alteração pronta |
|---|---|---|
| 6.000 | 30 dias | 15 dias |
| 1.500 | 15 dias | 7,5 dias |
| 60 | 3 dias | 1,5 dia |

A tabela desmonta uma acusação comum. Uma equipe que entrega uma vez por mês pode estar fazendo exatamente o que o seu custo de entrega manda. **Pedir que ela entregue mais, sem baratear a entrega, aumenta a conta.** O que muda o tempo é o que muda $K$: teste automático, publicação sem parada, volta rápida, peças que podem ser trocadas sozinhas. Todas são decisões de arquitetura.

# linhas
## Linha 1: o volume é uma mistura, e a mistura decide
"200.000 transações por mês" soma pagamento de padaria às oito da manhã com folha de salário no quinto dia útil. As duas propostas veem coisas diferentes nesse número.

O preço por uso vê o **total**. A capacidade fixa vê o **pico**. Um serviço com 200.000 transações espalhadas pelo mês cabe em pouco. O mesmo total concentrado em duas tardes exige dez vezes mais máquina. Por isso, antes de comparar propostas, peça a razão entre o pico e a média. Quanto maior ela for, mais o pagamento por uso ganha, mesmo com um preço unitário alto.

::: teorema A capacidade própria vence quando a ocupação média passa da razão entre os preços
Manter pronta uma unidade de capacidade durante o mês custa $c$. Comprar a mesma unidade avulsa, só quando ela é usada, custaria $u$ se o uso durasse o mês inteiro. A capacidade própria precisa cobrir o pico. Se a ocupação média, ou seja, o uso médio dividido pelo pico, é $r$, então a própria custa menos exatamente quando $r > c/u$.
:::

::: demonstracao
Seja $P > 0$ o pico. A capacidade própria custa $cP$, usada ou não. O uso médio é $rP$, e comprá-lo avulso custa $u\,rP$. A própria vence quando $cP < u\,rP$. Dividindo por $uP$, que é positivo, isso equivale a $r > c/u$.
:::

Se o avulso custa três vezes a capacidade contratada, a própria só compensa com ocupação média acima de 33%. O pico vira um número que cabe na folha. Existe também a saída do meio, que é contratar a base e comprar avulso o topo. Ela tem conta própria em [aula:compromisso].

Um relato publicado mostra o caso extremo. Gojko Adzic e Robert Chatley descrevem uma rede social de Londres cujo tráfego chegava a 70 vezes o normal quando uma pessoa famosa publicava. A empresa mantinha máquinas quase paradas para aguentar o susto. Ao passar a pagar por execução, a estimativa da equipe foi de mais de 95% de redução. No outro caso do artigo, uma ferramenta de mapas mentais, o número de usuários subiu cerca de 50% e a conta caiu quase 50%, uma economia de 66% por usuário [@adzic2017].

O teorema explica a rede social. Com picos de 70 vezes o normal, e tráfego normal no resto do tempo, a ocupação de uma capacidade feita para o pico fica perto de 1,4%. O avulso poderia custar dezenas de vezes mais por unidade e ainda venceria. Essa conta é da aula, e não do artigo.

São duas empresas que deram certo com a mudança, uma delas ligada a um dos autores, e os 95% são estimativa de quem fez o trabalho. O artigo mostra o que é possível quando o pico manda. Ele não diz o que acontece com um tráfego grande e constante.

## Linhas 2 e 3: a mesma aplicação, nove contas
Um segundo estudo permite ver as duas retas com números reais. Juan Mera Menéndez e colegas, da Universidade de Oviedo, montaram **nove versões** da mesma aplicação pequena de comércio e calcularam o custo mensal de cada uma para cerca de 13 milhões de requisições. Sem contar banco de dados externo, a versão com cluster próprio custou 92 euros por mês, a com contêineres gerenciados, 55,80, e a que cobra por execução, 17,70 [@menendez2023, p. 7].

Parece encerrar a conversa a favor do pagamento por uso. Faça agora a pergunta de Davi: em que volume isso vira? A versão por execução custa cerca de 1,36 euro por milhão de requisições. Se o cluster de 92 euros desse conta de mais tráfego sem crescer, as duas se igualariam perto de 68 milhões por mês. **Essa extrapolação é da aula**, supõe preço constante e um cluster com folga, e os autores não a fazem.

O mesmo estudo traz a coluna que falta nas propostas comerciais. As versões também foram testadas sob carga, e a ordem mudou conforme o banco de dados e o número de usuários. Algumas das mais baratas responderam em segundos, e não em milissegundos, nos testes de esforço [@menendez2023, p. 8]. Custo por transação sem tempo de resposta ao lado compara produtos diferentes.

::: limite Preço de nuvem envelhece
Os valores são de 2023, em uma região, com uma aplicação de demonstração. Mario Villamizar e colegas fizeram comparação parecida em 2017, com preços de então; a primeira passada já avisava que só um resumo foi lido. Use esses estudos pelo **método**, que é montar a mesma coisa de jeitos diferentes e medir, e refaça a conta com a tabela de preços do dia.
:::

### A mudança também tem fatura
Falta uma parcela que nenhuma das duas retas mostra: o preço de chegar até elas. Pierangelo Rosati e colegas estimaram a conta de uma empresa pequena de software que refez o seu sistema de documentos para a nuvem. Construir a versão nova custaria 168.647 euros. As máquinas, somadas por três anos e com 240 clientes no fim, custariam 129.701 euros [@rosati2018, p. 371-372]. **A obra saiu mais cara que três anos de máquina.** E o cálculo deixa de fora o trabalho de levar os clientes de um sistema para o outro [@rosati2018, p. 370].

Divida pelos documentos, que são a transação ali. O artigo prevê cerca de 176 mil por cliente por ano, e 80 clientes novos a cada ano. Em três anos, são perto de 84,5 milhões de documentos. Só com as máquinas, cada um custa 0,15 centavo de euro. Com a obra dentro, 0,35 centavo, mais que o dobro. A divisão é desta aula e supõe cada cliente presente o ano inteiro.

É uma estimativa, de uma empresa, feita por quem estuda o assunto junto com ela. O método serve para qualquer proposta: escreva o custo por transação **com e sem** a mudança, e diga em quantos anos a dividiu.

## O que a pesquisa em pagamentos encontrou sobre escala
O banco da história é fictício. A pergunta dele, quanto cai o custo quando o volume dobra, foi medida em sistemas de pagamento de verdade.

| Estudo | O que mediu | Elasticidade do custo | Dobrar o volume aumenta o custo em |
|---|---|---|---|
| Beijnen (2007), oito processadoras europeias, 1990 a 2005 | custo de operar | 0,22 a 0,25 | 16% a 19% |
| Banco Central do Brasil (2007), bancos brasileiros, 2005 | custo bancário, pagamento eletrônico | 0,49 a 0,58 | depende do resto do banco |

Beijnen escreve que dobrar o volume elevaria o custo entre 20% e 25% [@beijnen2007, p. 30]. A última coluna usa a elasticidade estimada na dissertação, com a conta exata, $2^{0{,}22} \approx 1{,}16$ e $2^{0{,}25} \approx 1{,}19$; a diferença é de arredondamento, e a mensagem é a mesma. Volte à primeira tabela da aula: uma elasticidade perto de 0,2 é a de uma **robusta** com volume alto. Processar pagamento é um negócio de custo fixo.

Um estudo do Federal Reserve sobre três serviços eletrônicos dos anos 1990 também encontrou ganhos de escala consideráveis. E acrescentou uma causa que ninguém deve esquecer: parte da queda veio do **avanço da técnica** ao longo da década, que barateou tudo, com ou sem volume [@adams2002, p. 1]. A dissertação de Beijnen põe um tamanho nisso: entre as processadoras europeias, a técnica baixou o custo de 5% a 8% **por ano** [@beijnen2007, p. 27]. Em cinco anos, com o volume parado, isso daria uma queda de 23% a 34%. Quem compara o custo de hoje com o de cinco anos atrás e agradece à nova arquitetura pode estar agradecendo ao calendário.

A nota técnica brasileira é preciosa por outro motivo: ela mostra a incerteza. Usando os custos internos dos bancos, estimou em R\$ 1,46 o custo de mais um pagamento eletrônico e em R\$ 3,11 o de um pagamento em papel, em valores de 2005 [@bcb2007, p. 11]. O eletrônico custaria menos da metade. O intervalo da própria nota, porém, vai de 0,82 a 2,10 para o eletrônico e de 0,79 a 5,43 para o papel. **As duas faixas se cruzam.** A direção combina com a literatura internacional que a nota revisa. O número exato, "metade", não aguenta ser citado sem a faixa.

Repare ainda no que foi estimado: o custo que **mais um** pagamento acrescenta, e não a conta inteira dividida por todos. São as duas pontas do teorema da elasticidade. Quando alguém disser "um pagamento custa tanto", pergunte qual das duas é.

## Linha 4: o cenário alto serve para testar, e o baixo também
O plano comercial trouxe 900.000. Ninguém trouxe 100.000. A assimetria é comum: quem pede o investimento apresenta o futuro em que ele se paga.

O outro lado tem um caso no próprio setor. Na Holanda, entre 2002 e 2009, as pessoas passaram a usar menos dinheiro vivo e mais cartão. O custo por pagamento com cartão de débito caiu de 0,49 para 0,33 euro. O do dinheiro vivo **subiu** de 0,30 para 0,39, embora o custo total do dinheiro tenha caído [@schmiedel2012, p. 38]. Os cofres, os carros-fortes e os caixas continuaram lá, divididos por menos gente.

É o destino de todo sistema que está sendo substituído. O antigo fica com o custo fixo e perde o volume, e o seu custo por transação explode bem quando a direção quer provar que a migração economiza. Duas contas evitam a ilusão. Some os dois sistemas durante a troca. E compare o custo **total** antes e depois, e não o unitário de cada um. O assunto é de [aula:dualrun].

## Linha 5: a frase verdadeira que não responde
"Cobramos cinco vezes menos por transação" é verdade e trata de uma parcela. Fábio não mentiu. Ele leu o preço, e Neusa leu a fatura. Quatro frases do mesmo tipo aparecem em quase toda comparação de arquitetura.

| Frase | O que é verdade | A pergunta que falta |
|---|---|---|
| "Só paga o que usa" | não há mínimo mensal | e o que se usa sem perceber, como registros, rede e testes? |
| "Escala sozinho" | a capacidade cresce sem pedido | até que limite, e quem recebe a conta de um ataque? |
| "É código aberto, não custa nada" | não há licença | quantas pessoas cuidam dele às três da manhã? |
| "A equipe já existe" | não haverá contratação | o que ela deixa de fazer? |

A última coluna tem um item em comum: **gente**. Na maior parte das propostas, o custo das pessoas fica fora porque "não muda". Muda. Uma arquitetura com mais peças pede mais plantão. O valor entra como custo fixo, e entra nos dois lados.

## O tempo em dinheiro: três jeitos de não se enganar
O desafio da primeira passada converteu 20 dias em 8.000 por mês. A conta é correta e depende da suposição que ela mesma declara: cada alteração rende 3.000. Quanto essa suposição aguenta?

**Primeiro jeito: conte as alterações que não rendem nada.** Ron Kohavi e colegas, da Microsoft, relatam que só **um terço** das ideias testadas ali melhorou a medida que pretendia melhorar, e que em produtos maduros a parte é menor ainda [@kohavi2013, p. 3]. São ideias em que alguém acreditou o suficiente para construir. Aplicado ao desafio, um terço de 8.000 dá 2.667. Descontados os 5.000 da automação, o saldo deixa de ser 3.000 positivos e passa a ser **2.333 negativos**.

**Segundo jeito: veja se o valor está espalhado ou concentrado.** Eduardo Azevedo e colegas estudaram os experimentos do buscador da Microsoft. As 2% melhores ideias responderam por 74,8% de todo o ganho [@azevedo2019, p. 5]. Quando é assim, "cada mudança rende 3.000" descreve mal o mundo: quase todas rendem perto de zero, e uma rende por todas. A consequência é interessante para o arquiteto. O valor da entrega rápida deixa de ser "receber antes" e passa a ser **testar mais ideias** até achar a rara.

**Terceiro jeito: separe o que tem prazo.** Um conserto de segurança, uma exigência do regulador, a tabela de tributos do ano novo. Aqui o tempo não rende: ele evita. Kevin Hendricks e Vinod Singhal mediram algo parente disso. O anúncio de atraso no lançamento de um produto derrubou o valor de mercado das empresas em 5,25%, em média, em uma amostra de 101 [@hendricks1997]. Lemos o resumo; são anúncios públicos de empresas com ações em bolsa, e não consertos semanais. Serve de lembrete de que atraso prometido e não cumprido tem um preço próprio.

```svg alt="Doze círculos, quatro cheios em verde e oito com contorno vermelho. Abaixo, duas barras de ganho mensal, 8.000 se todas rendem e 2.667 se um terço rende, com uma linha no custo de 5.000" legenda="Em cima, a proporção relatada por Kohavi e colegas. Embaixo, o desafio da primeira passada refeito. A linha tracejada é o custo de automatizar: a primeira barra passa dela, a segunda não chega."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><circle cx="24" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="55" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="86" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="117" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="148" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="179" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="210" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="241" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="272" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="303" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="334" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="365" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">doze ideias em que alguém acreditou</text><text x="200" y="90" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">quatro melhoraram o que pretendiam</text><path d="M20 108H380" stroke="#334155" stroke-width="2"/><text x="14" y="144" font-size="15" text-anchor="start" fill="#e6edf3">as doze rendem</text><rect x="136" y="124" width="180" height="28" rx="5" fill="#6aaeff"/><text x="324.0" y="144" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">8.000</text><text x="14" y="188" font-size="15" text-anchor="start" fill="#e6edf3">um terço rende</text><rect x="136" y="168" width="60" height="28" rx="5" fill="#34d399"/><text x="166.00375" y="188" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">2.667</text><path d="M248 116V212" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="248.5" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">custo de automatizar: 5.000</text></svg>
```

::: exemplo A mesma automação, com as contas refeitas
Suponha que, das 4 alterações do mês, uma seja obrigatória, com multa de 9.000 por mês de atraso, e que, das outras três, uma renda 3.000 e duas não rendam nada. Vinte dias antes valem $9.000 \times 20/30 = 6.000$ na obrigatória e $3.000 \times 20/30 = 2.000$ na que rende. São 8.000, o mesmo total da primeira passada, com outra explicação. Quem defende a automação deveria levar esta versão: ela diz **de onde** vem o valor e o que o faria desaparecer. Os números são inventados.
:::

## Que decisão mexe em que número
Com as fórmulas na mão, dá para ligar escolhas de desenho às quatro quantidades desta aula: o fixo ($F$), o variável ($v$), o custo de entregar ($K$) e o custo de sair. O quadro é da aula. Ele resume mecanismos, e os sinais podem mudar no seu caso.

| Decisão | Fixo | Variável | Custo de entregar | Custo de sair |
|---|---|---|---|---|
| Guardar respostas repetidas em memória | sobe pouco | cai | sobe pouco | igual |
| Pôr uma fila entre receber e processar | sobe pouco | cai, por aproveitar melhor a máquina | sobe pouco | igual |
| Pagar por execução | cai | sobe | cai no começo | sobe, com serviços do fornecedor |
| Separar em serviços | sobe | sobe, pela conversa na rede | cai, se cada equipe publica sozinha | cai por peça |
| Segunda região ativa | quase dobra | sobe pouco | sobe | igual |
| Teste e publicação automáticos | sobe | igual | cai muito | igual |
| Isolar a peça atrás de um contrato | sobe pouco | igual | cai na peça | cai |

Três leituras. Nenhuma linha melhora as quatro colunas, e quem apresenta uma arquitetura sem coluna que piora ainda não terminou de olhar. A linha dos serviços separados só paga se a coluna da entrega cair de verdade, o que exige equipes que possam publicar sem pedir licença; se todas continuam entregando juntas na última sexta-feira, a empresa comprou os custos e recusou o ganho. E a última linha é a mais barata de todas. Foi a que Davi pediu.

Guarde uma cópia do quadro com setas do seu sistema, preenchida por três pessoas de áreas diferentes, em separado. As células em que elas discordam são as que merecem medição.

## A folha que junta as duas medidas
Davi levou para a segunda reunião uma folha só. Ela cabe em uma página, e cada linha responde a uma pergunta que alguém fez.

| Linha | Enxuta | Robusta |
|---|---|---|
| Custo por mês em 200, 350 e 900 mil | 40.000, 55.000, 110.000 | 64.000, 67.000, 78.000 |
| Por transação concluída, hoje | 0,20 | 0,32 |
| Se o volume cair pela metade | conta cai 25% | conta cai 3% |
| Empate, com erro de 20% nos dois números | entre 333 e 750 mil | |
| Tempo de mudança, do pedido ao cliente | 12 dias | 9 dias |
| Custo de cada entrega | 400 | 900 |
| Resposta no pico, 95% das vezes | 0,8 s | 0,4 s |
| Quem atende de madrugada | fornecedor, com multa | equipe própria, 4 pessoas em rodízio |
| Para sair | 3 meses, 90.000 | 7 meses, sem estimativa |

As linhas de tempo, entrega, resposta e saída são inventadas para mostrar o formato. A última é a mais importante e a que as propostas não trazem. Sem ela, a comparação supõe que a escolha dura para sempre.

# quebre
## A tentativa repetida estraga três contas de uma vez
O erro de abril merece ser aberto, porque ele é comum e porque engana em mais de um lugar.

**Embaixo da fração.** Se cada tentativa tem chance $p$ de dar certo e a pessoa insiste até conseguir, são necessárias em média $1/p$ tentativas por pagamento. O custo por pagamento concluído é, então, o custo por tentativa dividido pela taxa de sucesso:

$$ \frac{\text{custo}}{\text{concluídos}} = \frac{\text{custo}}{\text{tentativas}} \times \frac{1}{p} $$

Em abril, $0{,}10 \div 0{,}571 = 0{,}175$. É a mesma conta do conserto, por outro caminho. A fórmula ensina uma regra de painel: **custo por tentativa e taxa de sucesso só fazem sentido multiplicados.** Separados, um sobe enquanto o outro desce, e cada área mostra o que lhe convém.

**Em cima da fração.** No exemplo, o gasto ficou em 14.000. No preço por uso, as 40.000 tentativas a mais viram fatura. O fornecedor cobra igual pela que deu certo e pela que falhou. Em um contrato assim, um defeito do sistema aumenta a receita de quem o vende. Peça que o contrato diga o que é cobrado quando a falha é do fornecedor.

**No próprio serviço.** As tentativas repetidas são carga. Elas podem ser a razão de o sistema continuar caído depois que a causa original passou.

Esse terceiro efeito tem nome e estudo. Nathan Bronson e colegas o chamam de **falha metaestável**: o sistema entra em sobrecarga por um motivo passageiro e não sai mais, porque a própria sobrecarga se alimenta [@bronson2021]. Lexiang Huang e colegas procuraram casos em centenas de relatórios públicos de incidentes e acharam 21, em empresas grandes e pequenas (a introdução fala em 22). Em mais da metade, o que sustentava a falha era a política de tentar de novo [@huang2022, p. 75].

São relatórios escritos pelas próprias empresas, e o grupo escolheu os que pareciam ter esse padrão. Logo, "mais da metade" descreve as falhas metaestáveis encontradas, e não os incidentes em geral. O recado para esta aula continua firme. O sistema que opera no limite tem o menor custo por transação do gráfico e está a um susto de distância do pior dia do ano. Como tentar de novo sem piorar é assunto de [aula:retry] e [aula:backoff].

::: exemplo O que o painel de abril deveria ter mostrado
| | Março | Abril |
|---|---|---|
| Pessoas que tentaram pagar | 92.000 | 95.000 |
| Pagamentos concluídos | 90.000 | 80.000 |
| Pessoas que desistiram | 2.000 | 15.000 |
| Tentativas por pagamento concluído | 1,1 | 1,75 |
| Custo por concluído | 0,156 | 0,175 |

A primeira e a terceira linhas são acrescentadas aqui, com números inventados. O custo por concluído subiu 12,5%. As desistências subiram mais de sete vezes. **O indicador desta aula, mesmo calculado do jeito certo, ainda conta a parte menor da história.**
:::

## Uma empresa trocou o variável pelo fixo e publicou a conta
Quase nunca se vê a conta real de quem mudou de um modelo para o outro. A Dropbox publicou a dela em 2018, no prospecto da venda de ações na bolsa dos Estados Unidos. Ela guardava a maior parte dos arquivos das pessoas em um fornecedor de nuvem e passou a guardá-los em equipamento próprio, em espaço alugado.

De 2015 para 2016, o gasto com o fornecedor caiu 92,5 milhões de dólares. Os gastos com depreciação, instalações e suporte do equipamento próprio **subiram** 53,0 milhões. O saldo foi uma redução de 39,5 milhões na infraestrutura. No ano seguinte, a infraestrutura caiu mais 35,1 milhões [@dropbox2018, p. 76-79].

```svg alt="Três barras penduradas. O gasto com o fornecedor de nuvem caiu 92,5 milhões, o gasto com equipamento próprio subiu 53,0 e o saldo caiu 39,5" legenda="Leia da esquerda para a direita. A primeira barra desce, a segunda sobe parte do caminho de volta, e a terceira mostra o que sobrou. A manchete costuma ser a primeira; a decisão se faz com a terceira. Dados do prospecto da empresa."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">milhões de dólares, de 2015 a 2016</text><path d="M20 58H380" stroke="#64748b" stroke-width="2"/><rect x="44" y="58" width="76" height="139" rx="4" fill="#34d399"/><text x="82" y="133.375" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">−92,5</text><text x="82" y="222" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">fornecedor</text><path d="M120 197H162" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><rect x="162" y="117" width="76" height="80" rx="4" fill="#fb8b8b"/><text x="200" y="163.0" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">+53,0</text><text x="200" y="222" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">próprio</text><path d="M238 117H280" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><rect x="280" y="58" width="76" height="59" rx="4" fill="#facc15"/><text x="318" y="93.625" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">−39,5</text><text x="318" y="222" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">saldo</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">saiu variável, entrou fixo</text></svg>
```

É a passagem da enxuta para a robusta, com nota fiscal. Quatro detalhes do mesmo documento temperam o entusiasmo.

1. **O volume já estava lá.** A empresa declarava mais de 500 milhões de contas registradas. Ela estava muito à direita do ponto de empate.
2. **Houve período dobrado.** Durante a mudança, os dados ficaram copiados nos dois lugares, e a empresa pagou pelos dois.
3. **A margem subiu por outros motivos também.** De 2016 para 2017 ela foi de 54% para 67%, e o documento cita primeiro o aumento de 31% da receita.
4. **Quem conta é quem vende.** O texto foi feito para investidores. É auditado e tem peso legal, e escolhe o que destacar.

O documento não diz quantas pessoas construíram o sistema próprio nem o que deixaram de construir. Para uma empresa com um centésimo do volume, copiar a decisão seria comprar a máquina número cinco para lavar dez camisas.

## Uma organização financeira transformou o tempo de mudança em medalha
O DORA afirma que as suas medidas predizem um desempenho melhor da organização e que, na maioria das equipes, rapidez e estabilidade andam juntas [@dora2025]. A página resume uma pesquisa feita com profissionais, em que cada pessoa descreve a própria equipe. O que acontece quando uma empresa mede pelos próprios registros e põe a medida em jogo?

Callum Peacock e Tim Storer acompanharam 1.074 projetos em uma área de uma grande organização financeira. As medidas viraram indicadores de desempenho, com medalhas de bronze a platina. As notas subiram. A subida, porém, começou por volta de outubro de 2023, e o programa foi lançado em janeiro de 2024 [@peacock2026, p. 755]. Dos vinte projetos vistos de perto, vários melhoraram no início e depois pararam ou pioraram [@peacock2026, p. 756]. Entre as 17 respostas de quem programa, há elogio à colaboração. Há também quem conte que, perto da revisão, a ordem era aumentar os números na superfície, antes de qualquer outro trabalho [@peacock2026, p. 757].

Um detalhe de definição vale o caso inteiro. A organização contava o tempo **a partir do momento em que o trabalho começa**, e não do pedido. Um pedido parado três meses na fila não estragava a nota de ninguém.

::: limite O que o estudo permite dizer
Não há grupo de controle, um dos autores é do setor bancário, a falha era declarada pelas próprias equipes e só 17 pessoas responderam. O artigo chama a atribuição de causa de tentativa. Ele não mostra que o DORA está errado. Mostra que "melhorou o tempo de mudança" e "o cliente recebeu antes" podem se separar, e que o começo do relógio é uma decisão com consequências.
:::

A consequência para a folha de Davi é clara. O tempo de mudança entra como **meio**, ligado a alterações com nome e valor. Solto, vira medalha. O mecanismo dessa distorção é assunto de [aula:goodhart].

## Automatizar a entrega acelera a entrega?
O desafio da primeira passada deu como certo que a automação leva de 30 para 10 dias. João Helis Bernardo, Uirá Kulesza e colegas, com base na Universidade Federal do Rio Grande do Norte, foram conferir. Analisaram 162.653 contribuições em 87 projetos de código aberto, antes e depois de adotarem um serviço de integração contínua. Em 72 projetos o tempo de entrega mudou de modo detectável. Deles, só 37, ou **51,3%**, passaram a entregar mais depressa [@bernardo2023, p. 12-13]. É quase cara ou coroa.

O ganho estava em outro lugar. As equipes relataram mais confiança e decisões melhores sobre o que aceitar, sem perda de qualidade [@bernardo2023, p. 1]. A leitura desta aula: automatizar o teste encurta uma etapa, e o tempo total é decidido pela **fila** que vem depois. Se a publicação continua marcada para a última sexta-feira do mês, o teste mais rápido só faz a alteração esperar mais cedo.

Projetos abertos têm voluntários e não têm cliente esperando com contrato. Em uma empresa, o efeito pode ser maior ou menor. Antes de prometer 10 dias, desenhe o caminho de três alterações recentes, com datas, e veja onde elas ficaram paradas.

## A arquitetura pesa no tempo? As melhores pistas
A ligação que dá título à aula, entre desenho e resultado, é defendida em muitos livros e medida em poucos estudos. Cinco merecem lugar.

Daniel Sturtevant, em tese de doutorado no MIT, estudou oito versões do produto de uma empresa de software. Comparou partes do código muito emaranhadas com partes bem separadas. As diferenças de complexidade acompanharam quedas de 50% na produtividade, o triplo de defeitos por tamanho e saída de pessoas dez vezes maior [@sturtevant2013, p. 9]. É o número mais citado do assunto, e vem de **uma** empresa. A parte sobre saída de pessoas é a mais frágil, como mostra [aula:coesao].

Bhuwan Paudel e colegas foram a outra empresa perguntar se a dívida técnica aumenta o tempo para resolver um pedido. Em dois componentes, sim. Em dois, quase nada. Em dois, a relação foi **contrária**. A dívida explicava de 5% a 41% da variação, conforme o componente [@paudel2024]. O resto vinha de tamanho da alteração, número de equipes, donos do código.

Diogo Faustino e colegas acompanharam a separação de um sistema único em módulos e depois em serviços. O desempenho piorou de modo relevante, e parte das funções precisou ser reescrita para conversar menos pela rede [@faustino2022, p. 11-12]. Uma das telas, com poucos dados, foi de 17 para 438 milésimos de segundo [@faustino2022, p. 7]. Separar para mudar mais depressa pode deixar cada transação mais lenta e mais cara.

O caso brasileiro conta o lado bom. A dissertação de Yan Justino, na Universidade Federal do Rio Grande do Norte, descreve a troca do sistema que atende contribuintes na Secretaria de Tributação do estado, de um bloco único para serviços. De junho a dezembro de 2017, as requisições foram de 197 mil para 4,4 milhões por mês, e as pessoas usuárias, de 939 para 14.519. A resposta média continuou perto de 200 milésimos de segundo [@justino2018, p. 73-74].

Quem conta é quem fez o projeto, e o resultado é bom mesmo assim. Agora aplique a folha desta aula. As requisições por pessoa subiram de 210 para 306 por mês. Cada pessoa passou a resolver mais coisas, ou cada coisa passou a exigir mais chamadas? Os números publicados não respondem. O capítulo de avaliação não traz quantos pedidos foram concluídos, quanto custa um mês nem quanto demora uma alteração. O valor em dinheiro que aparece, a queda de R\$ 107 mil para R\$ 19,6 mil, é o preço que uma ferramenta atribui a consertar o código [@justino2018, p. 71-72]. Ele mede trabalho futuro evitado, e não dinheiro que deixou de sair.

Por fim, um freio para quem trabalha com desenho. Elvan Kula e colegas estudaram atrasos em 185 equipes de um banco holandês, o ING. Pelo resumo, os fatores que as pessoas consideram mais importantes para o prazo são o detalhamento do pedido, a dependência entre tarefas, o alinhamento e a política da organização [@kula2022]. A arquitetura aparece aí de lado, nas dependências. **Um sistema bem separado não entrega depressa um pedido que ninguém sabe explicar.**

| Afirmação | O que a pesquisa sustenta |
|---|---|
| Emaranhado custa produtividade | sim, em um caso muito bem medido |
| Dívida técnica atrasa a entrega | às vezes; depende do componente |
| Microsserviços entregam mais rápido | não encontramos, nesta busca, medida que generalize |
| Microsserviços custam menos por transação | o contrário aparece em casos medidos |

Um arquiteto honesto apresenta a escolha como aposta com sinais, e combina antes que sinal o faria voltar atrás.

## Barato para quem?
O custo por transação tem um dono, e o que sai da conta dele pode entrar na de outra pessoa.

O relatório britânico de 2012 que defendeu os serviços digitais trazia uma comparação famosa: para alguns serviços, a transação digital custava cerca de 20 vezes menos que a por telefone, 30 vezes menos que a por correio e 50 vezes menos que a presencial [@gds2012]. A comparação é entre **quem usa cada canal hoje**. Casos difíceis vão ao balcão porque são difíceis. Levar para o aplicativo a pessoa que perdeu os documentos não a transforma em uma transação de poucos centavos. O próprio relatório avisa que os ganhos não descontam o investimento de transição.

No Brasil, Fábio Santos estudou o INSS Digital em dissertação na Fundação Getulio Vargas. Lemos o resumo. Ele sugere que a lógica de reduzir custos prevaleceu nas decisões e que isso intensificou a exclusão digital de pessoas idosas. O próprio autor limita o alcance: uma região só, poucas entrevistas e a forma de um caso de ensino [@santos2025]. Falta, ali e aqui, o número que decidiria a discussão: quanto custa a cada pessoa conseguir o benefício.

Esse número tem método. O governo federal publica um modelo para levantar o custo de **quem usa** o serviço: deslocamento, taxas, tempo de espera e de atendimento [@govbrcusto]. É a outra metade da fração.

::: exemplo A média melhora, e quinze pessoas pioram
Números inventados. Emitir uma certidão no balcão custa 12 ao órgão e 40 a quem pede, entre ônibus e manhã perdida. No aplicativo, custa 2 ao órgão. De cada cem pessoas, 85 conseguem sozinhas e gastam 3. As outras 15 pagam alguém para ajudar e gastam 55.

Antes, as cem custavam $100 \times (12 + 40) = 5.200$. Depois, $85 \times 5 + 15 \times 57 = 1.280$. O total cai 75%, e o custo do órgão cai 83%. Mesmo assim, quinze pessoas passaram de 40 para 55. Manter um balcão para elas custaria $15 \times 12 = 180$, e o total seria de $85 \times 5 + 15 \times 52 = 1.205$, **menor** que os 1.280. Aqui o desenho mais justo também é o mais barato. Há uma condição, que é o assunto da aula: o balcão só custa 12 por pessoa se dividir o seu custo fixo com outros serviços. Sozinho, para quinze pessoas, a conta é outra.
:::

O Pix mostra o outro lado. Um estudo do Banco de Compensações Internacionais registra que aceitar Pix custava aos lojistas, em média, 0,22% do valor, contra 2,2% do cartão de crédito no Brasil [@duarte2022, p. 7]. O custo por transação que caiu foi o **do lojista**. Para isso, a regra proibiu tarifa de intercâmbio entre as instituições e limitou a cobrança do Banco Central ao ressarcimento do custo [@bcbvoto2020, p. 2]. Aqui a arquitetura foi a menor parte da história. A decisão de quem paga veio antes.

Três perguntas para a sua folha:

- **Que trabalho passou para o cliente?** Digitar, fotografar, esperar na fila do robô. O tempo dele não aparece em lugar nenhum.
- **Quem deixou de conseguir?** Uma pessoa idosa que desistiu melhora a média: era cara. O manual britânico inclui o custo de ajudar essa pessoa justamente para que ela não suma da conta.
- **Quem segura a madrugada?** Uma arquitetura barata com plantão não pago é uma arquitetura cara, com a conta escondida no sono de alguém.

::: debate Reduzir o custo por transação é bom objetivo de arquitetura?
**A favor.** É concreto, compara opções, conversa com finanças e revela desperdício que ninguém via.

**Contra.** Empurra para o limite da capacidade, premia tirar do ar o que é caro e difícil, e pode ser reduzido piorando o serviço.

**Onde cada um tem razão.** Serve muito bem para **comparar** desenhos antes de escolher e para descobrir quando reabrir a escolha. Serve mal como meta permanente de uma equipe. Para isso, precisa andar com três companheiros na mesma linha: taxa de sucesso, tempo de resposta no pico e desistências.
:::

# agora
## Quatro perguntas antes de abrir a planilha
O desafio da primeira passada fez uma conta de uma linha. Na segunda-feira, a dificuldade estará antes dela. Leve estas perguntas para a primeira conversa, nesta ordem.

1. **"O que é uma transação concluída, e quem diz que concluiu?"** Escreva a frase do ponto de vista do cliente. "O boleto foi pago e o comprovante chegou" é diferente de "o servidor respondeu 200".
2. **"Que volume temos, que volume esperamos e qual seria um ano ruim?"** Exija os três. Se faltar o ruim, escreva você: metade do atual.
3. **"Qual foi a última alteração que chegou tarde, e quanto custou?"** Uma alteração com data e consequência vale mais que a média de cem.
4. **"Se escolhermos errado, quanto tempo e dinheiro custa sair?"** A resposta costuma decidir mais do que o preço.

## Cinco dias para montar a folha
Os tempos são sugestão da aula, para uma pessoa com acesso às faturas.

- **Dia 1.** Junte doze meses de fatura e de volume concluído. Faça um ponto por mês, com o volume no eixo de baixo e o custo no de cima. Se os pontos formarem quase uma reta, a inclinação é o custo variável, e onde ela corta o eixo está o fixo. Cuidado: se o volume quase não mudou no ano, a reta não ensina nada.
- **Dia 2.** Separe o que é gente. Pergunte quem fica de plantão e quem perde a manhã depois.
- **Dia 3.** Desenhe o caminho das três últimas alterações, do pedido ao cliente, com datas. Marque a maior espera.
- **Dia 4.** Monte as duas retas, ache o empate e refaça com 20% de erro em cada diferença.
- **Dia 5.** Escreva a decisão, o gatilho de revisão e quem vai olhar o gatilho. Um gatilho sem dono é um enfeite.

## O gatilho de revisão, escrito para funcionar
"Revisar em 400.000 transações", como Fábio pediu, é um bom começo. Quatro acréscimos o tornam difícil de esquecer.

| Parte | Exemplo preenchido |
|---|---|
| O que se mede | pagamentos concluídos por mês, média de três meses |
| O valor | 400.000, **ou** excesso acumulado de 30.000 na fatura |
| Por que esse valor | a migração leva 3 meses, e o empate está em 500.000 |
| Quem olha, e onde | Neusa, no fechamento do mês |
| O que acontece | reunião de uma hora, com esta folha, em até dez dias |
| O que cancela o gatilho | volume caindo por três meses seguidos |

A média de três meses evita que um dezembro dispare o alarme. O segundo valor usa a regra do excesso acumulado, com um terço do preço da migração. A última linha é a mais esquecida: um gatilho também precisa saber quando não vale mais.

## Como contar isso em cinco minutos
A folha pronta ainda precisa de uma conversa. Esta é a que Davi teve com Neusa e com a diretora, na segunda reunião.

"Hoje cada pagamento concluído nos custa 20 centavos na enxuta e 32 na robusta", ele começou. Um número por opção, e a unidade dita em voz alta.

"E se crescermos?", perguntou a diretora. "A partir de 500.000 por mês, a robusta ganha. Com os erros normais de estimativa, esse ponto pode estar entre 333 e 750 mil. Esperamos 350."

"Então por que não decidir já pela que ganha depois?" "Porque pagaríamos 24.000 a mais por mês, a partir de agora, por um volume que ainda não existe. Preferimos gastar uma parte disso para conseguir trocar."

Neusa perguntou o que faria a equipe mudar de ideia. Davi mostrou o gatilho, com o nome dela ao lado. "E os 30 dias da Marli?", ela lembrou. "Dezoito desses dias são do sistema antigo, difícil de testar, e somem com qualquer uma das duas. Os outros doze são espera pela data de publicação. Automatizar a entrega é outro projeto, custa 5.000 por mês e só se paga se as alterações que estão esperando renderem o que imaginamos."

Repare no que ele não fez. Não disse "escalável" nem "robusto". Não apresentou o cenário de 900.000 como destino. E separou dois problemas que a reunião tratava como um: **a troca de sistema não esvazia a fila.** Falar com cada público tem aula própria, [aula:audiencia].

## Quando não usar
- **Volume pequeno e estável.** Se a fatura toda custa menos que a reunião, escolha a opção mais simples de operar.
- **Serviço que não pode falhar.** Em um sistema de emergência, o custo por chamada baixo é sinal de pouca folga. Decida pela disponibilidade e aceite a conta.
- **Produto que ainda procura cliente.** Com vinte usuários, o custo por transação é enorme e não quer dizer nada. O que importa é mudar depressa.
- **Operações muito diferentes no mesmo denominador.** Um pagamento e um financiamento não se somam. Separe, ou use peso, como mostra [aula:unitario].

## Exercícios, do básico à qualificação

::: exercicio 1. Ache o empate e a elasticidade
Uma biblioteca digital recebe duas propostas para enviar livros: 3.000 fixos por mês mais 0,50 por envio, ou 9.000 fixos mais 0,20. Hoje são 12.000 envios. Ache o empate, o custo por envio das duas hoje e quanto a conta de cada uma sobe se os envios dobrarem.
:::

::: solucao
Empate: $(9.000 - 3.000)/(0{,}50 - 0{,}20) = 20.000$ envios. Hoje, a primeira custa $3.000 + 6.000 = 9.000$, ou 0,75 por envio. A segunda, $9.000 + 2.400 = 11.400$, ou 0,95. Com 24.000 envios, a primeira passa a 15.000, alta de 67%, e a segunda a 13.800, alta de 21%. As altas são as elasticidades de hoje: $6.000/9.000$ e $2.400/11.400$. Como o custo é uma reta, dobrar o volume soma de novo a parte variável inteira.
:::

::: exercicio 2. A queda que não é mérito
O custo por transação de um serviço com 20.000 fixos e 0,10 por transação caiu de 0,20 para 0,15 em um ano. O volume passou de 200.000 para 350.000. A equipe quer o crédito. Quanto ela merece?
:::

::: solucao
O volume sozinho levaria o custo a $20.000/350.000 + 0{,}10 = 0{,}157$. A queda total foi de 0,05; o volume explica 0,043. Sobram 0,007 por transação, que em 350.000 dão perto de 2.500 por mês. É um mérito real e pequeno, e merece ser dito com esse tamanho. Dizer "reduzimos 25%" atribui à equipe o trabalho dos clientes.
:::

::: exercicio 3. Prove
Mostre que, com custo $F + vN$, o custo por transação **nunca** chega a $v$, por maior que seja o volume. O que isso diz sobre a promessa "em escala, o fixo desaparece"?
:::

::: solucao
O custo por transação é $F/N + v$. Como $F > 0$ e $N$ é finito, $F/N > 0$, logo o valor é sempre maior que $v$. Ele se aproxima de $v$ quando $N$ cresce, sem alcançar. O fixo não desaparece: fica diluído. E a promessa supõe que $F$ não muda, quando na prática ele sobe em degraus. Cada degrau empurra a curva para cima, e o custo por transação de uma empresa em crescimento desenha uma serra, e não uma descida lisa.
:::

::: exercicio 4. O contrato que cobra a falha
Um serviço cobra 0,04 por tentativa, tenha ela sucesso ou não. A taxa de sucesso é de 95% nos meses bons e de 60% em um mês ruim. Nos dois casos, 100.000 pagamentos são concluídos por mês. Quanto muda a fatura? Que cláusula você pediria?
:::

::: solucao
São necessárias $100.000/0{,}95 \approx 105.263$ tentativas no mês bom e $100.000/0{,}60 \approx 166.667$ no ruim. A fatura vai de 4.211 a 6.667, alta de 58%, com o mesmo resultado para o cliente. A conta supõe que todos insistem até conseguir, o que é otimista.

Cláusula possível: tentativas que falham por erro do fornecedor não são cobradas, com a definição de erro escrita e medida por um registro que as duas partes enxergam. Outra: teto de cobrança por pagamento concluído. Peça ao jurídico a redação. As cláusulas em geral estão em [aula:sla] e [aula:clausulas].
:::

::: exercicio 5. O preço de entregar
Uma equipe entrega uma vez por mês. Cada entrega custa 8.000 em testes manuais e plantão. As alterações que ficam prontas em um mês rendem, juntas, 4.000 por mês. A diretora quer entregas semanais. Ache o intervalo ideal hoje, o custo de atender a diretora sem mudar nada e a que valor o custo por entrega precisa cair para que a semana seja o ideal.
:::

::: solucao
Hoje: $T^* = \sqrt{2 \times 8.000/4.000} = 2$ meses. A equipe já entrega **mais** do que o custo recomenda. O custo mensal com uma entrega por mês é $8.000 + 2.000 = 10.000$. Com entregas semanais, tomando a semana como um quarto de mês, é $32.000 + 500 = 32.500$. Para que $T^* = 1/4$, é preciso $K = V T^2/2 = 4.000 \times 0{,}0625/2 = 125$.

O número 125 responde à diretora melhor do que um "não dá": a semana é possível se a entrega deixar de ser um evento. A pergunta passa a ser quanto custa chegar a 125, e essa é uma pergunta de arquitetura. Falta também o que o modelo ignora: entregas menores erram menos ou são mais fáceis de desfazer, o que favorece a diretora.
:::

## Um caso de qualificação: a central que funciona e custa caro
::: exercicio 6. A rede Boa Consulta
Boa Consulta, fictícia, marca consultas em 40 clínicas populares. O sistema atual é próprio, com dois servidores e uma equipe de três pessoas. Uma fornecedora oferece um serviço por uso. A diretora financeira pede uma recomendação de duas páginas até sexta-feira. Os fatos, inventados:

- **Hoje:** 48.000 por mês, quase tudo fixo, incluindo 36.000 de pessoas. São 60.000 consultas marcadas por mês, 0,80 cada.
- **Proposta:** 0,35 por **chamada** ao serviço, sem fixo. Cada consulta marcada usa em média 1,8 chamada quando tudo vai bem.
- **Transição:** 120.000, quatro meses. A fornecedora diz que "a equipe pode ser realocada".
- **Volume:** o comercial prevê dobrar em dois anos. No ano passado previu 50% e o crescimento foi de 12%.
- **Tempo de mudança:** 6 dias hoje. Na fornecedora, pedidos entram em uma fila trimestral.
- **Usuários:** 22% das consultas são marcadas por telefone por pessoas que não usam o aplicativo. A proposta não cobre telefone.
- **Regra nova:** em oito meses, uma norma exigirá confirmar a identidade de outro jeito.

Escreva a resposta. Trate destes pontos: (1) o custo comparável por consulta; (2) o empate e a sua fragilidade; (3) o que o tempo de mudança faz com a decisão; (4) quem fica de fora; (5) a recomendação, com gatilho.
:::

::: solucao Uma resposta defensável, comentada
**(1) O comparável.** O preço por uso é de $0{,}35 \times 1{,}8 = 0{,}63$ por consulta marcada, e não 0,35. Mas ele só cobre 78% das consultas. As 13.200 por telefone continuam precisando de sistema e de gente. Suponha que o telefone exija 20.000 por mês dos custos atuais. A conta nova seria $46.800 \times 0{,}63 + 20.000 = 49.484$, contra 48.000 hoje. **Não há economia no volume atual.** A premissa dos 20.000 precisa ser verificada, e ela decide o resultado.

**(2) O empate.** Cada consulta a mais custa quase nada hoje e 0,49 em média na proposta ($0{,}78 \times 0{,}63$). Crescer **piora** a proposta. O empate existe para baixo: a proposta só ganharia com menos de 57.000 consultas, perto do volume de hoje. Isso inverte o argumento comercial, que usa o crescimento a favor. A previsão de dobrar perde força diante do histórico, e nem é necessária: com 12% ou com 100%, a conclusão é a mesma. A multiplicação por 1,8 supõe que tudo vai bem. Em um dia de falha, chamadas repetidas viram fatura.

**(3) O tempo.** A regra nova chega em oito meses. A transição consome quatro. A fila é trimestral. Um atraso em qualquer ponto deixa 40 clínicas fora da norma. Os 6 dias de hoje são o ativo que ninguém pôs na planilha. A proposta troca um tempo de mudança conhecido por outro que depende de terceiros, logo antes de uma mudança obrigatória.

**(4) Quem fica de fora.** O telefone não é um resto. São 13.200 consultas por mês, provavelmente de quem mais precisa. "Realocar a equipe" também precisa de nomes: três pessoas que conhecem o sistema são a razão dos 6 dias.

**(5) Recomendação.** Ficar com o sistema próprio por doze meses e cumprir a norma nele. Usar o período para reduzir a dependência das três pessoas, que é o risco verdadeiro da opção. Pedir à fornecedora uma proposta que cobre por consulta concluída, inclua o telefone e se comprometa com prazo para exigências legais. **Gatilho:** reabrir se uma das três pessoas sair, se o custo fixo precisar subir mais de 10.000 por mês ou se vier a nova proposta. **Preço da recomendação:** continuar pagando 48.000 e carregar o risco da equipe pequena.

**Outra resposta também se sustenta:** migrar só depois da norma, começando por cinco clínicas, para medir a verdadeira razão de chamadas por consulta. É preferível se já houver sinal de que alguém da equipe vai sair. O que não se sustenta é comparar 0,35 com 0,80.

**O que mudaria a conclusão.** O custo real do atendimento por telefone. Uma cobrança por consulta concluída perto de 0,40. A saída de uma pessoa da equipe antes da norma.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Unidade | Compara 0,35 com 0,80 | Converte chamadas em consultas | Inclui o telefone e declara a premissa que decide |
| Crescimento | "Vamos dobrar, então migrar" | Desconfia da previsão | Mostra que crescer piora a proposta |
| Tempo | Ignora | Cita os 6 dias | Liga a fila trimestral à norma, com datas |
| Pessoas | "Realocar" | Cita a equipe | Trata as três pessoas como risco e como ativo, e não esquece quem liga |
| Decisão | Sem condição | Dá um gatilho | Diz o preço da própria recomendação |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando uma equipe diz que uma mudança de arquitetura reduziu o custo por transação, quanto da redução continua depois de descontar o volume e a queda geral dos preços?

**Método.** Estudo de casos múltiplos com decomposição. Reúna de 8 a 12 mudanças já feitas, em pelo menos quatro organizações. Para cada uma, obtenha doze meses antes e doze depois.

**Dado.** Fatura mensal por serviço, transações concluídas, tabela de preços da época e a apresentação em que a economia foi anunciada.

**Análise.** Estime a parte fixa e a variável antes da mudança. Projete o custo que o sistema antigo teria com o volume novo e os preços novos. A diferença para o custo observado é o efeito da mudança. Compare com o que foi anunciado.

**Ameaças à validade.** Só se conhece a mudança que alguém quis contar, e as que deram errado somem. O volume pode ter crescido **por causa** da mudança. Reclassificar um gasto de uma conta para outra parece economia. E doze meses antes com volume parado não permitem separar o fixo do variável.

**Ética.** Faturas e contratos podem ser sigilosos. Combine por escrito o que será publicado e mostre os resultados às equipes antes.

# lembrar
## O que está em disputa hoje
**Pagar por uso ou ter capacidade própria.** A discussão costuma virar torcida. Os casos desta aula apontam para o mesmo lugar por caminhos opostos: uma rede social pequena, com picos enormes, economizou ao pagar por uso; uma empresa com centenas de milhões de contas economizou ao deixar de pagar. As duas estavam certas, em lados diferentes do ponto de empate. O que falta à discussão pública são os casos do meio e os que não deram certo, porque quase ninguém publica um arrependimento.

**Velocidade paga?** O DORA diz que o desempenho de entrega prediz o desempenho da organização [@dora2025]. O estudo de Peacock e Storer mostra a medida subindo antes do programa que deveria movê-la [@peacock2026, p. 755]. O de Bernardo e colegas mostra uma prática de velocidade que acelerou cerca de metade dos projetos em que algo mudou [@bernardo2023, p. 12-13]. A leitura da aula: a velocidade paga quando existe algo esperando que vale a pena, e o trabalho de quem lidera é saber o que está na fila.

**O custo certo é o médio ou o da próxima?** Para decidir se um serviço se sustenta, o médio. Para decidir se vale aceitar mais um cliente, o da próxima. A nota do Banco Central estima o segundo; o painel da empresa mostra o primeiro. Muita discussão entre finanças e tecnologia acaba quando cada lado diz qual está usando.

**Quando a transação é uma tarefa feita por inteligência artificial.** Um assistente que resolve um pedido faz várias chamadas a um modelo, erra, tenta de novo e às vezes passa a conversa para uma pessoa. Quase todo o custo é variável, e a taxa de sucesso muda de semana para semana. A fórmula da tentativa repetida serve sem alteração: custo por tentativa dividido pela parte resolvida, mais o custo de quem termina o serviço quando a máquina desiste. O preço por chamada caindo pela metade não ajuda se a parte resolvida cair junto. Esta leitura é da aula; a medição de qualidade desses sistemas começa em [aula:avalnaoteste].

## Três perguntas abertas e como investigar cada uma
::: aberto A arquitetura causa a diferença de produtividade?
**Por que está aberta:** Sturtevant encontrou diferenças grandes em uma empresa [@sturtevant2013, p. 9]; Paudel e colegas encontraram resultados que mudam de sinal de um componente para outro [@paudel2024].
**Método:** acompanhar componentes que foram reorganizados, comparando-os com componentes parecidos que não foram, antes e depois.
**Dado:** tempo do pedido à entrega, defeitos e pessoas envolvidas, por componente e por mês.
**Ameaça:** as equipes reorganizam o que mais incomoda, e o que mais incomoda melhoraria um pouco de qualquer jeito.
**O que mudaria a conclusão:** se os componentes parecidos melhorarem igual, a causa era outra, como gente nova ou menos pedidos.
:::

::: aberto Como evitar que um sistema barato seja um sistema frágil?
**Por que está aberta:** Bronson e colegas tratam como problema em aberto a construção de sistemas que resistam a falhas metaestáveis ainda desconhecidas [@bronson2021]. A teoria está chegando: Peter Alvaro e colegas calculam o tempo de recuperação a partir de um modelo e relatam que ele cresce depressa perto da região de perigo [@alvaro2025, p. 1]. Ali Farahbakhsh e colegas contestam a própria definição, porque há falhas desse tipo sem sobrecarga [@farahbakhsh2026, p. 1]. Nenhum dos dois põe o custo por transação na conta.
**Método:** testes de sobrecarga controlados, em ambiente separado, com níveis crescentes de ocupação.
**Dado:** volume em que o sistema deixa de se recuperar sozinho, e o custo por transação nesse ponto.
**Ameaça:** o ambiente de teste não tem a variedade de clientes do real.
**O que mudaria a conclusão:** se o ponto sem volta ficar sempre longe do ponto de custo mínimo, a tensão entre os dois é menor do que esta aula supõe.
:::

::: aberto Quanto vale poder trocar uma peça?
**Por que está aberta:** esta aula calculou um teto com três cenários inventados. Não encontramos, nesta busca, empresas que tenham medido depois se a opção de trocar foi usada.
**Método:** levantar registros de decisão de cinco anos atrás que citem "facilitar a troca futura" e ver o que aconteceu.
**Dado:** custo de manter a separação, trocas feitas, trocas adiadas.
**Ameaça:** quem não trocou pode ter tido sorte, e não erro.
**O que mudaria a conclusão:** se quase nenhuma opção for usada, a modularidade precisa ser justificada pela mudança do dia a dia, e não pela grande troca.
:::

## Leve isto para a segunda-feira
Escolha um serviço e escreva cinco linhas:

1. O que o cliente considera concluído.
2. O custo total do mês dividido por isso, em três volumes: metade, o de hoje e o dobro.
3. A última alteração que chegou tarde, com a data do pedido e a data em que serviu a alguém.
4. O volume em que você mudaria de ideia, com 20% de erro para cada lado.
5. Quem vai olhar esse volume, e em que dia do mês.

Se uma linha ficar em branco, você achou o próximo trabalho. A mais reveladora costuma ser a quinta.
