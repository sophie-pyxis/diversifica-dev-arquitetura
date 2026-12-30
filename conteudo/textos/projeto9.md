# ideia
## Uma plataforma é uma promessa de poder refazer a conta
A primeira passada montou três camadas e um portão. Falta dizer, com precisão, o que elas prometem. Sem isso, não há como mexer em nada com segurança: nem no código, nem no gasto, nem no trabalho de quem veio antes.

::: definicao Plataforma, entrada e refazer
Chame de $B_t$ tudo o que chegou à bronze até a noite $t$: um conjunto de linhas com repetição, em que nada é apagado. A **prata** é $P_t = f(B_t)$ e o **ouro** é $G_t = g(P_t)$, em que $f$ e $g$ são consultas. A promessa é: para qualquer noite $t$ ainda guardada, qualquer pessoa autorizada consegue calcular $g(f(B_t))$ de novo e chegar ao mesmo $G_t$.
:::

Três propriedades sustentam a promessa, e cada uma pode ser perdida sem que apareça mensagem de erro.

- **Determinismo.** A mesma entrada dá a mesma saída. A consulta não pode usar a hora do relógio, um sorteio ou uma ordem que muda.
- **Idempotência.** Rodar duas vezes deixa tudo como se tivesse rodado uma. Apagar o ouro e gravar de novo tem essa propriedade. Somar a novidade ao total não tem.
- **Entrada preservada.** A bronze guarda o que chegou. Se alguém a limpar para economizar espaço, a promessa vale só até a data da limpeza.

O Comitê de Basileia, que reúne supervisores de bancos, pede algo parecido em outra língua: os dados de risco devem ser conferidos com as fontes do banco, inclusive com a contabilidade quando couber, e os controles sobre eles devem ser tão fortes quanto os dos dados contábeis [@bcbs2392013, parágrafo 36]. É um texto dirigido a bancos grandes. A maquete usa a ideia, e não cumpre a norma.

## Cinco pessoas em volta do mesmo número
O Banco Alfa é fictício, e as pessoas também. A maquete da primeira passada vai substituir, aos poucos, uma carga que já existe. É aí que o projeto deixa de ser só técnico.

| Quem | O que faz | O que quer | O que teme |
|---|---|---|---|
| **Iara** | é dona da plataforma nova há dois meses; você trabalha ao lado dela | que a maquete vire plataforma | ser lembrada como quem quebrou o número da contabilidade |
| **Otávio** | escreveu a carga antiga há três anos, sozinho, e ainda cuida dela | que ninguém perca o que ela protege | ver o próprio trabalho virar exemplo de desperdício |
| **Benedita** | trabalha na contabilidade e assina o fechamento | um número que feche no dia 1, às 8h | descobrir em público uma diferença que não nasceu com ela |
| **Samir** | cuida dos custos de tecnologia | explicar à diretoria por que a conta subiu | parecer que não controla nada |
| **Joana** | dirige a área de crédito | ver o atraso antes que ele vire perda | ser a última a saber, como aconteceu há dois anos |

Na segunda-feira, Samir manda a Iara um slide para a reunião de quinta, com quarenta pessoas. O título é "Os dez maiores gastos de dados". A primeira linha diz: *carga da carteira de crédito, 19.404 reais por mês, autor: Otávio*. Embaixo, um pedido gentil: "você, que é da área, pode confirmar que dá para otimizar isso?".

A frase parece uma pergunta técnica. Ela é também um convite para julgar um colega diante de quarenta pessoas. Iara lê o código e vê, em cinco minutos, o que Samir suspeitava: a carga apaga o ouro e refaz tudo, com um ano de histórico, de hora em hora.

## O gasto tem três donos, e a fatura conhece um
Guarde a distinção que organiza esta aula. Ela é uma leitura nossa, montada para este caso.

::: definicao Quem pediu, quem fez, quem paga
Todo gasto de dados nasce de um **pedido** ("quero ver de hora em hora"), passa por uma **construção** ("apaga e refaz") e chega a um **orçamento**. São três perguntas, quase sempre com três pessoas diferentes. A fatura e o repositório mostram com nitidez só a segunda: o recurso ligado e o nome de quem o criou.
:::

Quando o nome do autor vai ao lado do valor, a leitura natural é que ele gastou. Antes de aceitar essa leitura, pergunte quem pediu a frequência, quem usa o resultado e o que a construção protege. No Banco Alfa, as três respostas vão mudar a decisão técnica. Como repartir a conta entre áreas é assunto de [aula:showback]. Aqui interessa o passo anterior: mostrar o gasto sem errar o culpado, ou melhor, sem procurar um.

# imagine
## A ponte de verdade já tem gente passando
A maquete acerta em uma coisa importante: ela separa a dúvida sobre o encaixe da dúvida sobre o peso. Regras se discutem barato em cima da mesa.

Ela engana em três pontos.

- **A ponte antiga está em uso.** Otávio não deixou ruínas. Deixou uma ponte que funciona toda noite. Quem constrói a nova ao lado herda a obrigação de saber por que a antiga tem um pilar a mais.
- **Na maquete, o vento não existe.** A origem do banco reenvia arquivos, corrige valores velhos e atrasa. A maquete da primeira passada tem uma carga só.
- **Ninguém cobra pedágio.** Refazer uma tabela de cinco linhas não custa nada. Refazer um ano de histórico vinte e quatro vezes por dia aparece na fatura, com nome ao lado.

O pilar a mais merece uma regra de trabalho: **antes de tirar uma peça que parece sobrar, descubra que noite ruim a colocou ali.** Se ninguém souber, isso não prova que ela sobra. Prova que falta uma pergunta.

# preveja
## "Se todos virem quem gasta mais, todos gastam menos"
É a previsão por trás do slide de Samir, e ela não é absurda. Mostrar informação costuma mudar comportamento. O que falta na previsão é o "para que lado".

Avraham Kluger e Angelo DeNisi juntaram os estudos sobre dar retorno às pessoas. Em média, o desempenho melhora. Em mais de um terço dos casos, piora [@kluger1996]. A explicação que eles propõem é que o efeito enfraquece quando a atenção sai da tarefa e vai para a própria pessoa. Um número com o nome ao lado, em uma tela para quarenta, puxa a atenção exatamente para lá. Lemos o resumo, e a ligação com o slide é nossa.

Dois experimentos de campo chegam mais perto da cena.

**Médicos.** Em um sistema de saúde dos Estados Unidos, 199 médicos de atenção primária foram sorteados por clínica em três grupos. Todos recebiam por e-mail o próprio resultado em cuidados preventivos. Dois grupos recebiam também a comparação com os colegas. Depois de cinco meses, a comparação não melhorou o desempenho de forma que a estatística enxergasse. Ela reduziu a satisfação com o trabalho e aumentou o esgotamento, e o efeito na satisfação ainda aparecia quatro meses depois do fim. No grupo em que as chefias foram treinadas para dar apoio, o dano não apareceu [@reiff2022].

**Motoristas de caminhão.** Uma empresa de transporte sorteou, por unidade, se cada motorista veria só o próprio desempenho ou também o dos outros. Mostrar o dos outros funcionou melhor onde a cultura era individual. Onde a empresa já tinha pregado trabalho em equipe, funcionou **pior** [@blader2019]. O comunicado da universidade acrescenta um detalhe útil: quando a lista trazia o número de matrícula no lugar do nome, quase não houve reação [@nyustern2015].

Os três não dizem "esconda o gasto". Dizem que a comparação pública de pessoas é uma intervenção com efeito colateral, e que ele depende do que a chefia já disse sobre o time. Médicos e motoristas não são engenheiros de dados. O efeito do preço mostrado sem ranking é outro assunto, com evidência própria, em [aula:showback].

## "Quem escreveu isso não sabia o que estava fazendo"
É a previsão de quem abre código antigo. Ela tem dois ingredientes estudados.

O primeiro é **julgar a decisão pelo fim da história**. Em uma repetição registrada com 692 pessoas, a mesma decisão médica recebeu nota pior quando o paciente terminou mal [@aiyer2023]. Hoje se sabe que a frequência ficou cara. Quem ligou a frequência, em uma sexta-feira de crise, não tinha essa coluna.

O segundo é **explicar o próprio ato pela situação e o alheio pelo caráter**. Vale a pena conhecer a surpresa desse caso. A ideia é famosa, e uma metanálise de 173 estudos encontrou uma assimetria quase nula na média. Ela aparecia em condições específicas, entre elas quando o fato era negativo [@malle2006]. Um gasto alto apontado em reunião é um fato negativo. Portanto, o cuidado cabe aqui, e a lei geral não.

## "As consultas caras são raras e estranhas"
A terceira previsão é técnica. Quem procura desperdício imagina um monstro: uma consulta enorme, escrita uma vez por alguém distraído. Uma análise da frota do Amazon Redshift, um banco analítico em nuvem, mostra outro retrato. Cerca de 80% das consultas eram repetições, e as que passavam de uma hora se repetiam quase sempre, em praticamente todos os agrupamentos de máquinas [@vanrenen2024, p. 3700 e 3701]. O estudo é feito por gente da própria empresa, com dados que ela não pode abrir por inteiro.

A consequência prática é grande. Se o caro é o que se repete, a primeira pergunta deixa de ser "como deixo isto mais rápido?" e passa a ser "**quantas vezes isto precisa rodar?**". Uma se responde lendo código. A outra se responde conversando com quem pediu.

# rodar
## A maior economia não está no código de ninguém
Iara começa pela conta, com três jeitos de montar o mesmo ouro. Os números são inventados para a aula: a origem entrega um arquivo por dia; ler um arquivo custa sete centavos de real; ligar a máquina custa o mesmo que ler vinte arquivos.

```python rodar
LIGAR, PRECO = 20, 0.07


def por_mes(vezes_por_dia, arquivos):
    """Ligar a máquina custa o mesmo que ler 20 arquivos."""
    return 30 * vezes_por_dia * (LIGAR + arquivos) * PRECO


def reais(valor):
    return f"{valor:9,.0f}".replace(",", ".")


for anos in (1, 3):
    dias = 365 * anos
    tudo_domingo = 30 / 7 * (LIGAR + dias) * PRECO
    seis_noites = por_mes(6 / 7, 5)
    print(f"histórico de {anos} ano(s), reais por mês")
    print(f"  tudo, de hora em hora {reais(por_mes(24, dias))}")
    print(f"  tudo, uma vez à noite {reais(por_mes(1, dias))}")
    print(f"  janela de 5 + domingo {reais(seis_noites + tudo_domingo)}")
```

Leia as duas primeiras linhas antes da terceira. Rodar uma vez por noite, **com o código de Otávio do jeito que está**, leva a conta de 19.404 para 809 reais. São 96% a menos. A janela, que é a otimização elegante e a que Iara estava com vontade de escrever, tira mais 648 reais por mês.

Agora some o que a fatura não mostra. Se a janela custar duas semanas de trabalho, a 6 mil reais por semana em valores inventados, ela se paga em 12.000 ÷ 648 ≈ 18,5 meses. Com três anos de histórico, a diferença mensal sobe para 1.962 reais, e o mesmo trabalho se paga em seis meses. Portanto, a resposta honesta é "ainda não", com um gatilho escrito: rever quando o histórico passar de dois anos, ou quando a carga da noite não terminar a tempo do fechamento.

```svg alt="Barras de custo mensal: de hora em hora, 19.404 reais; uma vez por noite, 809; janela, 160. A diferença entre a primeira e a segunda pertence ao pedido; entre a segunda e a terceira, à construção" legenda="Compare os dois recuos. O grande veio de quem pediu a frequência, e o pequeno, de como o código foi escrito. Valores inventados, com um ano de histórico."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#e6edf3" font-weight="700">tudo, de hora em hora</text><rect x="16" y="38" width="290" height="30" rx="4" fill="#fb8b8b"/><text x="314" y="59" font-size="16" fill="#fb8b8b" font-weight="700">19.404</text><text x="16" y="112" font-size="15" fill="#e6edf3" font-weight="700">tudo, uma vez por noite</text><rect x="16" y="122" width="12" height="30" rx="3" fill="#facc15"/><text x="38" y="143" font-size="16" fill="#facc15" font-weight="700">809</text><path d="M306 76V137H100" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M92 137l12-6v12z" fill="#6aaeff"/><text x="306" y="158" font-size="15" fill="#6aaeff" text-anchor="end">o pedido: 18.595</text><text x="16" y="196" font-size="15" fill="#e6edf3" font-weight="700">janela de 5 e domingo</text><rect x="16" y="206" width="3" height="30" fill="#34d399"/><text x="38" y="227" font-size="16" fill="#34d399" font-weight="700">160</text><text x="100" y="227" font-size="15" fill="#c084fc">a construção: 648</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">reais por mês, valores inventados</text></svg>
```

Repare em quem aparece em cada barra. A diferença entre a primeira e a segunda pertence ao **pedido**. A diferença entre a segunda e a terceira pertence à **construção**. O slide de Samir punha o valor inteiro ao lado do nome de Otávio, que responde pela menor parte.

## Ninguém pediu para desligar
Iara pergunta a Samir quem pediu a carga de hora em hora. Ele não sabe. Ela procura a mudança no histórico do repositório e acha uma linha de dois anos atrás, em uma sexta-feira às 19h40, com o comentário "a pedido da diretoria, durante a crise de atrasos".

Ela conversa com Joana. A diretora se lembra bem: por seis semanas, o atraso cresceu dia a dia, e ela descobriu pelo jornal o que devia ter descoberto pelo painel. Pediu a atualização de hora em hora. A crise passou. "Eu achei que vocês tinham voltado ao normal."

Ninguém errou. Joana pediu o que precisava. Otávio atendeu em uma sexta à noite. Faltou uma frase no pedido: **até quando**. Todo pedido de frescor deveria nascer com data para acabar, porque ligar tem um dono, e desligar não costuma ter.

Quanto se usa hoje? Iara conta as aberturas do painel por **hora do dia**, sem olhar quem abriu: quase todas às 8h e às 14h. A escolha da coluna importa. Contar por pessoa responderia à mesma pergunta e criaria um registro de quem trabalha quando, que ninguém pediu e que assusta com razão.

## Quando dá para andar só com a novidade
Antes de recusar a janela, Iara quer entender o que ela arrisca. A pergunta tem uma teoria por trás, a da **manutenção incremental**: em vez de recalcular a consulta inteira, calcular só o que mudou no resultado.

Trate a tabela como um conjunto com contagem: cada linha tem um número de cópias, e somar duas tabelas soma as contagens. Uma consulta $Q$ é **linear** quando $Q(B + \Delta) = Q(B) + Q(\Delta)$. Para consultas assim, a versão incremental é a própria consulta aplicada à novidade [@budiu2023, seção 1].

- **Soma por segmento é linear.** O total de ontem mais o total do arquivo de hoje dá o total de hoje. O trabalho é proporcional ao arquivo, e não ao histórico.
- **Tirar repetidas não é.** Chame de $D$ a consulta que deixa uma cópia de cada linha e tome uma tabela com uma só linha $x$. Chega um arquivo com a mesma linha. Então $D(x + x) = x$, mas $D(x) + D(x) = 2x$. A igualdade falha com o menor exemplo possível.

O contrato `c3` da primeira passada é esse exemplo. A linha 16 do programa, com o `DISTINCT`, é o ponto em que a maquete deixa de poder andar só com a novidade. Para continuar incremental, ela teria de lembrar o que já viu, e essa memória tem de ser guardada, conferida e apagada por alguém.

Os sistemas comerciais fazem esse trabalho. Um artigo de 2026, escrito pela Databricks, descreve o mecanismo que decide, a cada atualização, entre recalcular tudo e aplicar a diferença. Em um teste padronizado de carga, com oito tabelas, a forma incremental ganhou em seis [@yadav2026, p. 11 do arquivo]. Duas em oito ficaram melhor, ou no mesmo lugar, refazendo tudo. É pesquisa do fornecedor sobre o próprio produto, e mesmo assim ela guarda a lição: **"apaga e refaz" é uma opção de projeto, e às vezes é a certa**.

## O "pior da semana" é, em parte, um sorteio
Samir quer um ranking semanal. Suponha doze cargas que gastam, em média, o mesmo. O gasto medido oscila: um arquivo maior, uma máquina lenta, uma repetição. Com que frequência a primeira colocada desta semana é a primeira da próxima?

```python rodar
import random


def semana(sorte, verdade, ruido):
    """Gasto medido: o valor de sempre vezes o acaso da semana."""
    return [v * sorte.lognormvariate(0, ruido) for v in verdade]


def repete(verdade, ruido, semanas=4000):
    sorte = random.Random(9)
    piores = []
    for _ in range(semanas):
        medido = semana(sorte, verdade, ruido)
        piores.append(medido.index(max(medido)))
    pares = zip(piores, piores[1:])
    return sum(a == b for a, b in pares) / (semanas - 1)


iguais = [100.0] * 12
parecidos = [100.0 + 3 * i for i in range(12)]
um_caro = [100.0] * 11 + [300.0]
print("o pior desta semana é o pior da próxima?")
for nome, verdade in [
    ("12 iguais", iguais),
    ("12 parecidos", parecidos),
    ("um caro mesmo", um_caro),
]:
    print(f"{nome:14} {repete(verdade, 0.3):.0%}")
```

Se as doze são iguais, a resposta exata é uma em doze, 8,3%. A prova cabe em uma frase: as semanas são independentes, e, seja qual for a pior desta semana, a chance de ela ser a pior da próxima é a mesma das outras onze. Com cargas parecidas, o quadro mal muda. Só quando uma é mesmo três vezes mais cara o ranking aponta para o mesmo lugar toda semana. E, nesse caso, ninguém precisava de um ranking semanal para descobrir.

Um quadro que troca o nome no topo por acaso faz alguém passar vergonha por acaso. Na semana seguinte, essa pessoa "melhora", também por acaso, e a chefia conclui que a vergonha funciona. O modelo supõe semanas independentes; cargas de verdade têm tendência, e por isso a saída é mostrar a faixa de várias semanas no lugar de uma posição.

# linhas
## A cerca que Otávio pôs, e a noite em que ela nasceu
Iara tem o suficiente para responder a Samir. Falta falar com Otávio. Ela pode fazer isso de três maneiras.

| Caminho | O que ganha | O que custa |
|---|---|---|
| Confirmar o slide e mandar a proposta de mudança | rapidez; Samir fica com um aliado | Otávio descobre na quinta, diante de quarenta pessoas, e o que ele sabe não chega a tempo |
| Mudar o horário sem avisar, porque é uma linha | a economia começa hoje | se algo falhar às 3h, quem acorda é ele, sem saber o que mudou |
| Falar com ele antes, com a conta na mão, e pedir a Samir que segure o slide | a história da carga entra na decisão | um dia e meio; Samir fica sem o número redondo; Otávio pode discordar |

Ela escolhe a terceira e escreve:

"Otávio, o Samir me perguntou se dá para baratear a carga da carteira. Li o código e vi que ele refaz tudo a cada rodada. Imagino que tenha um motivo, e queria saber qual antes de responder. O maior peso na conta é a frequência, e isso não parece ter nascido com você. Tem meia hora hoje?"

A mensagem conta quem perguntou, diz o que ela viu sem adjetivo, supõe um motivo e já separa o pedido da construção. Ela não elogia por estratégia.

A resposta vem em dez minutos: "Tem motivo. Em março de há três anos a origem mandou o mesmo arquivo duas vezes. O total da carteira dobrou por dois dias, e a Benedita soube pela diretoria. Desde então eu apago e refaço. Se você somar só a novidade, aquilo volta".

É a idempotência, descrita por quem pagou por ela. **O código que parecia ingênuo era uma cicatriz.** E a frase "a Benedita soube pela diretoria" explica por que o assunto ainda é sensível para duas pessoas.

## A linha 16 guarda a mesma cicatriz
O `DISTINCT` da maquete resolve o arquivo repetido, mas só a repetição exata. Otávio aponta o caso que a maquete não vê: a origem às vezes corrige um valor **de uma data antiga**. Chega hoje uma linha que muda o dia 6. E Benedita, chamada para a conversa, completa: a renegociação judicial pode chegar com quarenta dias de atraso.

Agora a janela pode ser avaliada com a pergunta certa. Quando refazer só os últimos dias dá o mesmo resultado que refazer tudo?

::: teorema Quando a janela está certa
Cada linha tem uma data de referência $r$ e uma data de chegada $a \ge r$. O ouro correto do dia $r$ na noite $t$ é $G_t(r)$, a soma dos valores com aquela referência que chegaram até $t$. O procedimento de janela $k$ refaz, em cada noite $t$, os dias $r > t - k$, lendo só os arquivos que chegaram depois de $t-k$, e deixa os outros como estavam. O resultado é correto em toda noite e todo dia **se e somente se**, para cada $r$, a soma do que chegou de $r+k$ em diante é zero em todo instante. Em particular, ele é correto se nenhuma linha atrasa $k$ dias ou mais.
:::

::: demonstracao
**Os arquivos lidos são suficientes para os dias refeitos.** Se $r > t-k$, toda linha com referência $r$ chegou em $a \ge r > t-k$, e portanto está em um arquivo lido. Logo, enquanto o dia está na janela, o valor gravado é $G_t(r)$.

**O que acontece quando o dia sai da janela.** O dia $r$ é refeito pela última vez na noite $r+k-1$. Dali em diante o valor fica parado em $G_{r+k-1}(r)$. Para $t \ge r+k$, a diferença para o correto é
$$ G_t(r) - G_{r+k-1}(r) = \sum_{\substack{\text{linhas com referência } r \\ r+k \,\le\, a \,\le\, t}} \text{valor}. $$
O procedimento está certo exatamente quando essa soma é zero para todo $r$ e todo $t \ge r+k$. Se nenhuma linha tem $a - r \ge k$, a soma é vazia.
:::

O programa confere a conta com uma origem inventada. Quase tudo chega em até 4 dias. A cada nove dias chega uma correção com 12 dias de atraso.

```python rodar
HOJE = 40


def arquivo(dia):
    """O que chegou no dia: pares (dia de referência, valor)."""
    atrasos = [0, 0, 1, 2, 4] + ([12] if dia % 9 == 0 else [])
    return [(dia - a, 100 + 10 * i + dia) for i, a in enumerate(atrasos) if dia > a]


def montar(hoje, desde):
    """Refaz os dias de referência a partir de `desde`."""
    soma = {ref: 0 for ref in range(desde, hoje + 1)}
    for dia in range(desde, hoje + 1):
        for ref, valor in arquivo(dia):
            if ref >= desde:
                soma[ref] += valor
    return soma, hoje - desde + 1


def noites(janela):
    ouro, lidos = {}, 0
    for hoje in range(1, HOJE + 1):
        novo, n = montar(hoje, max(1, hoje - janela + 1))
        ouro.update(novo)
        lidos += n
    return ouro, lidos


certo, tudo = noites(HOJE)
print(f"refaz tudo: {tudo} arquivos lidos em {HOJE} noites")
for janela in (1, 3, 5, 13):
    ouro, lidos = noites(janela)
    errados = [d for d in certo if ouro[d] != certo[d]]
    print(f"janela {janela:2}: {lidos:3} lidos,", f"{len(errados):2} dias errados", errados[:4])
```

A janela de 5 parece ótima: lê menos de um quarto dos arquivos e erra só três dias em quarenta. Esses três são exatamente as correções atrasadas, 6, 15 e 24. E a janela de 13 acerta tudo, como o teorema previa para atrasos de até 12.

O que decide o tamanho da janela, então, é um fato sobre o mundo, que não está no código. Benedita o conhecia. **Se Iara tivesse medido os atrasos de um mês tranquilo, teria escolhido 5, com um gráfico bonito e um erro garantido.**

```svg alt="Dezesseis dias em fila. Os cinco últimos estão na janela e são refeitos. Uma correção chega hoje e aponta para um dia doze posições atrás, fora da janela, que fica errado" legenda="Verde: dias refeitos esta noite. O arquivo de hoje traz uma linha do dia vermelho, que a janela não refaz. O erro fica lá até a carga completa de domingo."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><rect x="16" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="39" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="62" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="85" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="108" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="131" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="154" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="177" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="200" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="223" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="246" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="269" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="292" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="315" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="338" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="361" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="85" y="70" width="19" height="34" rx="3" fill="#43222a" stroke="#fb8b8b" stroke-width="3"/><path d="M370 66C340 14 130 14 95 58" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M95 68l-5-13 11 1z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M370 66C340 14 130 14 95 58"/></circle><text x="230" y="22" font-size="15" text-anchor="middle" fill="#facc15">correção com 12 dias de atraso</text><text x="95" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">fica errado</text><path d="M269 116H380" stroke="#34d399" stroke-width="3"/><text x="324" y="136" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">janela de 5</text><text x="380" y="160" font-size="15" text-anchor="end" fill="#e6edf3">hoje</text><text x="200" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">cada caixa é um dia de referência</text></svg>
```

## No Spark, a linha 16 também é a que mais viaja
A maquete roda em uma máquina. Quando o volume pedir um cluster, a regra em SQL se aproveita, e o custo muda de lugar. O que pesa passa a ser o que atravessa a rede no reagrupamento, assunto de [aula:shuffle]. Dá para prever quem viaja sem ligar um cluster.

Sejam $n$ linhas em $p$ partições, e $s$ segmentos. Na soma por segmento, cada partição soma primeiro o que tem e manda no máximo uma linha por segmento. Viajam no máximo $p \cdot s$ linhas, por maior que seja $n$. No `DISTINCT` de linhas inteiras, cada partição só elimina as repetidas que estão com ela. Se quase nada se repete, viajam quase todas as $n$.

Com 100 milhões de linhas, 200 partições e 2 segmentos, a soma manda até 400 linhas, e o `DISTINCT`, perto de 100 milhões. A proteção de Otávio é, também no Spark, a parte cara. O caminho barato existe: identificar o **arquivo** repetido antes de ler as linhas, comparando uma assinatura do conteúdo. Mas isso só pega o arquivo inteiro repetido, e não a linha repetida dentro de um arquivo novo. A economia muda qual erro você aceita deixar passar, e por isso a pergunta volta a ser de Otávio e Benedita: "a origem já repetiu linhas soltas?".

## Linha 20: publicar mais vezes custa dinheiro e revela gente
Joana aceita voltar à noite. Mas pergunta: "e se eu quiser de quinze em quinze minutos em uma nova crise?". O dinheiro é metade da resposta. A outra metade é a proteção de "no mínimo três contratos por grupo", do desafio da primeira passada. Ela protege **uma** publicação. Veja duas seguidas.

```python rodar
def publicar(carteira, minimo=3):
    grupos = {}
    for contrato, (segmento, saldo) in carteira.items():
        grupos.setdefault(segmento, []).append(saldo)
    return {s: (len(v), sum(v)) for s, v in grupos.items() if len(v) >= minimo}


carteira = {
    "c1": ("barco", 900),
    "c2": ("barco", 400),
    "c3": ("barco", 250),
    "c4": ("barco", 700),
    "c5": ("casa", 500),
    "c6": ("casa", 300),
    "c7": ("casa", 800),
}
as_10h = publicar(carteira)
del carteira["c4"]
as_10h15 = publicar(carteira)

print("10h00:", as_10h)
print("10h15:", as_10h15)
for segmento in as_10h:
    n1, t1 = as_10h[segmento]
    n2, t2 = as_10h15[segmento]
    if n1 - n2 == 1:
        print(f"quem saiu de {segmento} devia {t1 - t2}")
```

As duas tabelas cumprem a regra, e a diferença entre elas mostra o saldo de uma pessoa. O fenômeno se chama ataque por diferença. A teoria geral é dura: Irit Dinur e Kobbi Nissim mostraram que respostas quase exatas a somas demais permitem reconstruir quase toda a base, e que evitar isso exige um ruído que cresce com o tamanho dela [@dinur2003]. Lemos o resumo. Para a maquete, a lição é mais modesta. **Quanto mais fresco o painel, menos gente muda entre duas fotos, e mais cada mudança aponta para alguém.** Um contrato que ainda leva a uma pessoa continua protegido pela lei [@lgpd2018, arts. 5º e 12], e quem define a proteção é a área de privacidade, e não Iara.

O desenho muda por causa disso. O painel de crise mostra variação em faixas ("subiu entre 1% e 2%") no lugar do total ao centavo. Joana precisa de direção, e não do saldo.

## O arquivo certo no lugar errado também custa
Uma parte da conta é mesmo da construção. O log do Delta guarda o menor e o maior valor de cada coluna em cada arquivo, e o motor pula o arquivo que não pode conter o que se procura. Veja quantos arquivos cada pergunta toca.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

for dia in range(1, 4):
    lote = pa.table(
        {
            "chegou": [dia] * 3,
            "contrato": [f"c{n}" for n in (1, 5, 9)],
            "saldo": [100 * dia, 50, 10 + dia],
        }
    )
    write_deltalake("lago/bronze", lote, mode="append")


def tocados(tabela, coluna, valor):
    acoes = pa.table(tabela.get_add_actions(flatten=True))
    pares = zip(acoes[f"min.{coluna}"].to_pylist(), acoes[f"max.{coluna}"].to_pylist())
    return sum(menor <= valor <= maior for menor, maior in pares)


def linhas(tabela):
    lidas = tabela.to_pyarrow_table(engine="datafusion")
    return sorted(map(str, lidas.to_pylist()))


def retrato(nome):
    tabela = DeltaTable("lago/bronze")
    print(
        nome,
        len(tabela.file_uris()),
        "arquivos;",
        "dia 3 toca",
        tocados(tabela, "chegou", 3),
        "e c5 toca",
        tocados(tabela, "contrato", "c5"),
    )
    return tabela


tabela = retrato("como chegou:")
antes = linhas(tabela)
tabela.optimize.compact()
tabela = retrato("compactada: ")
depois = linhas(tabela)
print("mesmo conteúdo?", antes == depois, "| versão", tabela.version())
```

Como cada arquivo é um dia de chegada, procurar por dia toca um arquivo. Procurar por contrato toca todos, porque todos vão de `c1` a `c9`. Juntar os três em um ajudou a segunda pergunta e tirou da primeira a chance de pular. Os criadores do Delta descrevem o mesmo compromisso: com uma ordem única, a busca pela primeira coluna lê quase nada, e a busca pelas outras não ganha [@armbrust2020, p. 3421]. O arranjo em si é assunto de [aula:layout].

O que interessa ao projeto está na última linha. Compactar **mexe em todos os arquivos** e não pode mudar nenhum dado. O programa confere isso comparando todas as linhas, em ordem e com as repetições. Em uma tabela grande, o mesmo teste se escreve com `EXCEPT ALL` nas duas direções, como no portão da próxima parte. É a prova que Iara vai levar a Otávio em qualquer mudança: "este é o seu resultado, linha por linha, antes e depois".

## A evidência também tem prazo de validade
O desafio da primeira passada gravou, ao lado do ouro, a versão da prata, as linhas lidas e a diferença. Isso permite refazer a conta "enquanto essa versão existir". Complete a promessa com quatro itens: a versão da **bronze**, a versão do **código**, os **parâmetros** (90 dias, mínimo de 3) e **quem aceitou** a diferença, se houve alguma.

O último item é o que costuma faltar. Uma tolerância aceita às 7h50 do dia 1 por "a equipe" não foi aceita por ninguém. Com nome, Benedita sabe a quem perguntar em junho, e a pessoa sabe que será perguntada.

E alguém precisa decidir até quando guardar. Apagar versões antigas economiza armazenamento e, a partir daquele dia, transforma a conta refeita em conta lembrada. O equilíbrio com o direito de apagar dados pessoais está em [aula:vacuum].

## O quadro que Samir pôde mostrar
Na quarta-feira, Iara e Samir refazem o slide. Ele não é inimigo do time. Precisa explicar uma conta que subiu, e o ranking era a ferramenta que tinha à mão. A versão nova dá a ele algo melhor: uma decisão.

| No slide de segunda | No quadro de quarta | Por que mudou |
|---|---|---|
| autor: Otávio | produto: carteira de crédito; frequência pedida pela Diretoria de Crédito | a linha aponta para quem pode decidir |
| 19.404 reais | 19.404 hoje; 809 com uma rodada por noite | o número vem com a saída ao lado |
| "maior gasto" | faixa das últimas oito semanas | a posição de uma semana é, em parte, acaso |
| (nada) | **o que protege**: arquivo repetido e correção atrasada, escrito por Otávio | quem corta sabe o que está cortando |
| (nada) | visto pelo responsável em: terça-feira | ninguém descobre na reunião |

Duas coisas que o quadro não faz. Ele não esconde o valor: quarenta pessoas viram 19.404 reais. E não protege ninguém de uma conversa difícil. Se alguém recebesse o pedido de desligar e não desligasse, a conversa existiria, em particular e com a pessoa. O quadro só se recusa a **insinuar** essa conversa em público.

## O que ficou decidido, e o preço
1. A carga roda uma vez por noite, inteira, com o código de Otávio. Ele e Iara assinam a mudança do horário.
2. Existe um **modo crise**: Joana liga, a carga passa a rodar de hora em hora e desliga sozinha em cinco dias. Cada dia custa cerca de 647 reais, e o valor aparece na tela antes de ligar.
3. No dia 1, a carga roda às 5h, e o portão compara com a contabilidade antes das 8h. Se não bater, Benedita é avisada antes da diretoria.
4. A janela fica desenhada e recusada por enquanto, com o gatilho escrito.

**O que se perdeu.** Joana perdeu a sensação de painel vivo, e em uma crise nova vai enxergar a primeira noite com horas de atraso. Iara perdeu o projeto de que mais gostaria: a janela renderia uma boa apresentação. Samir perdeu o slide de efeito. E a economia de 648 reais por mês ficou na mesa, de propósito.

O crédito também se decide. O relato da economia diz: "18.595 reais por mês, com a revisão do pedido por Joana, o levantamento de Samir, a regra de proteção de Otávio e a conta de Iara". É verdade, e na próxima vez os quatro atendem o telefone.

## O que a pesquisa diz sobre criticar o trabalho de alguém
Três achados ajudam, e nenhum trata de custo de dados.

**A crítica dói mais quando a ideia virou parte da pessoa.** Quatro estudos de Carsten De Dreu e Daan van Knippenberg encontraram que valorizamos mais um argumento quando ele é nosso, e que a oposição a ele desperta defesa: comunicação competitiva, retaliação, visão pior do outro. O efeito diminuía quando a pessoa sabia que teria de explicar **como** chegou à posição [@dedreu2005]. Pedir a Otávio que escreva "o que protege" usa esse mecanismo a favor de todos: ele presta contas do raciocínio, e não de si.

**Crítica vaga e áspera custa a relação.** Em um questionário com 93 profissionais de software, mais da metade tinha recebido no último ano uma crítica negativa sem especificar o problema, e quase um quarto, uma crítica rude. As pessoas não concordam entre si: parte prefere a frase seca, porque é mais rápida de entender. Na amostra, as mulheres acharam a crítica destrutiva menos adequada e ficaram menos dispostas a continuar trabalhando com quem a fez [@gunawardena2022, p. 1, 15 e 16]. São cenas imaginadas e uma amostra pequena. A conclusão prática não depende de gênero: "isto refaz tudo a cada hora" é específico; "isto é um absurdo de caro" não é.

**A maior parte das revisões não machuca ninguém.** No Google, 57% das pessoas relataram alguma experiência negativa com revisão de código ao menos uma vez por trimestre, e a queixa mais comum era a **demora** [@egelman2020, p. 4 e 7 do arquivo]. O atrito entre pessoas existia e era raro. Vale lembrar isso antes de escrever quatro parágrafos de cuidado para dizer que falta um índice. O excesso de luvas também sugere que há algo terrível dentro da caixa.

## Um degrau acima
Quem é **principal** vê que o mesmo caso vai se repetir com outra carga. A regra que ela propõe cabe em uma linha do formulário: todo pedido de frescor acima de uma vez por dia tem nome, motivo e data para acabar. E ela pede que o relatório de custo seja organizado por decisão, e não por autor.

Quem é **diretora** nota que Otávio cuidou sozinho, por três anos, do número que sustenta a área dela, e que só apareceu em um slide quando ficou caro. O risco maior não estava na fatura. Estava em uma pessoa só. Ela também se pergunta quantos outros pedidos urgentes dela continuam ligados, porque ninguém se sente à vontade para dizer a uma diretora: "ainda precisa?".

# quebre
## Um portão que só olha o total deixa quase tudo passar
O portão da primeira passada compara um número com outro. Ele pegou a linha repetida. Veja um erro que ele não pega: o contrato `c3` mudou de segmento por engano, na passagem para a prata.

```python rodar
import duckdb

duckdb.sql("""CREATE TABLE origem AS FROM (VALUES
    ('c1','casa',500), ('c2','carro',200),
    ('c3','casa',300), ('c4','carro',100))
    AS t(contrato, segmento, saldo)""")
duckdb.sql("""CREATE TABLE prata AS FROM (VALUES
    ('c1','casa',500), ('c2','carro',200),
    ('c3','carro',300), ('c4','carro',100))
    AS t(contrato, segmento, saldo)""")


def difere(colunas):
    chave = f"SELECT {colunas}, sum(saldo) AS s FROM"
    fim = "GROUP BY ALL" if colunas != "'tudo'" else ""
    a, b = f"{chave} origem {fim}", f"{chave} prata {fim}"
    return duckdb.sql(f"""
        ({a} EXCEPT ALL {b}) UNION ALL
        ({b} EXCEPT ALL {a}) ORDER BY ALL""").fetchall()


print("total:   ", difere("'tudo'"))
print("segmento:", difere("segmento"))
print("contrato:", difere("contrato, segmento"))
```

O total bate, os segmentos não. Quanto cada portão enxerga pode ser contado.

::: teorema O que cada portão não vê
Sejam $n$ contratos e um vetor $e = (e_1, \dots, e_n)$ com o erro de saldo de cada um. O portão do total aprova quando $\sum e_i = 0$. Os erros invisíveis formam um espaço de dimensão $n-1$. O portão por segmento, com $s$ segmentos fixos e não vazios, aprova quando a soma é zero em cada um, e deixa invisível um espaço de dimensão $n-s$. O portão por contrato só aprova $e = 0$.
:::

::: demonstracao
Cada condição "a soma deste grupo é zero" é uma equação linear. Grupos que não têm contrato em comum dão equações independentes, porque cada uma usa variáveis que as outras não usam. Com $s$ equações independentes em $n$ variáveis, a dimensão do conjunto de soluções é $n - s$. O total é o caso $s = 1$. O portão por contrato é o caso $s = n$, e sobra o zero.
:::

Com mil contratos e dois segmentos, o portão do total deixa invisíveis 999 direções de erro, e o do segmento, 998. A melhora parece ridícula em dimensões e é grande na prática, porque os erros **não** se espalham por igual. Trocar segmento, perder um arquivo e repetir uma linha são defeitos comuns, e dois deles aparecem no segmento. O teorema conta o que é possível. Escolher o portão pede saber o que é provável.

Por que não conferir sempre por contrato? Porque a contabilidade não tem os contratos na mesma forma: Benedita trabalha com contas e segmentos. Um portão compara dois lados, e o detalhe possível é o do lado mais grosso. Combinar com ela o nível da comparação foi uma negociação, e não uma escolha de Iara.

Há um detalhe sobre pessoas neste teorema. Quando o portão por segmento parou a carga pela primeira vez, a diferença estava do lado da **contabilidade**, que tinha classificado um lote à mão. Iara ligou para Benedita antes de escrever no canal. Um portão não diz quem errou. Diz que dois lados discordam, e a mensagem automática deve repetir exatamente isso: "risco e contabilidade diferem em 300 no segmento casa".

## O teste que aprova o programa errado
Iara vai mexer no código, e Otávio pergunta: "o seu teste pega o quê?". É a melhor pergunta da semana. Um jeito de responder é estragar o programa de propósito e ver se o teste percebe. A técnica se chama teste de mutação: cada versão estragada é um mutante, e um bom conjunto de dados "mata" todos.

João Batista de Souza Neto estudou, em tese na Universidade Federal do Rio Grande do Norte, que mutantes fazem sentido em programas Spark, e construiu uma ferramenta para aplicá-los [@souzaneto2020]. O artigo que saiu daí traz uma classificação de defeitos em que aparecem os nossos: filtro errado, agregação errada, tratamento errado de dados repetidos [@souzaneto2021, p. 20]. Aqui, quatro mutantes à mão.

```python rodar
import duckdb

CERTO = """SELECT segmento, sum(saldo)::INT AS total,
    sum(CASE WHEN atraso > 90 THEN saldo ELSE 0 END)::INT
    AS vencido FROM (SELECT DISTINCT * FROM t)
    GROUP BY segmento ORDER BY segmento"""
MUTANTES = {
    "sem DISTINCT": ("SELECT DISTINCT *", "SELECT *"),
    ">= no lugar de >": ("atraso > 90", "atraso >= 90"),
    "vencido em dobro": ("ELSE 0 END", "ELSE saldo END"),
    "contrato fora": ("DISTINCT * FROM t", "DISTINCT * FROM t WHERE saldo > 0"),
}
BASES = {
    "pobre": [("c1", "casa", 500, 0), ("c2", "casa", 300, 120)],
    "com armadilha": [
        ("c1", "casa", 500, 0),
        ("c2", "casa", 300, 120),
        ("c2", "casa", 300, 120),
        ("c3", "casa", 70, 90),
        ("c4", "casa", -40, 95),
    ],
}

con = duckdb.connect()


def rodar(consulta, linhas):
    con.execute("CREATE OR REPLACE TABLE t(contrato TEXT, segmento TEXT, saldo INT, atraso INT)")
    con.executemany("INSERT INTO t VALUES (?, ?, ?, ?)", linhas)
    return con.sql(consulta).fetchall()


for base, linhas in BASES.items():
    certo = rodar(CERTO, linhas)
    vivos = [
        nome
        for nome, (de, para) in MUTANTES.items()
        if rodar(CERTO.replace(de, para), linhas) == certo
    ]
    print(f"{base}: {len(vivos)} de 4 passam sem ser vistos")
    print("  ", vivos)
```

A base pobre é a que a maioria de nós escreve primeiro: dois contratos comportados. Três defeitos passam por ela. A segunda tem quatro armadilhas, e cada uma nasceu de uma conversa: a linha repetida veio de Otávio, o atraso de exatamente 90 dias veio de Joana, o saldo negativo veio de Benedita, que conhece os estornos.

**Um conjunto de teste guarda o que as pessoas sabem.** Se a única autora dos testes é quem escreveu o código, eles guardam só o que ela já tinha imaginado.

## Quando a boa intenção estraga
Quatro modos de falhar que o cuidado desta aula pode produzir.

- **O aviso prévio vira pedido de licença.** Falar antes com Otávio é justo. Dar a ele um veto sobre a conta do banco inteiro não é. O recado precisa dizer o que está aberto (o como) e o que não está (a conta precisa cair).
- **O nome some e ninguém decide.** Tirar o autor do quadro sem pôr um responsável troca a vergonha pelo abandono. A linha tem de apontar para quem pode decidir.
- **"O que protege" vira desculpa eterna.** Uma proteção também envelhece. A cada seis meses, Otávio e Iara perguntam se a origem ainda reenvia arquivos.
- **A economia vira meta.** Se Samir passar a ser medido por reais cortados, alguém vai desligar a carga do fechamento em um mês calmo. [aula:antifinops] mostra o fim dessa história.

E há o caso em que a explicação generosa está errada. Às vezes alguém foi avisado, tinha como mudar e não mudou. A conversa então é outra, em particular, com fatos e data, e [aula:conversadificil] trata dela. Comece pela explicação mais simples porque ela costuma ser a certa e porque errar para o outro lado custa mais. Não a mantenha contra os fatos.

## O que esses estudos não garantem
Nenhum estudo citado aqui mediu equipes de dados diante de um relatório de custo. Não encontramos um nesta busca. A ponte entre médicos, motoristas, revisores de código e Otávio é da aula. O experimento com médicos parou depois de cinco meses por causa da pandemia, e os próprios autores não previam o efeito negativo [@reiff2022]. O dos caminhoneiros é de uma empresa só. E as conclusões mais seguras são as que dizem o que **não** esperar: que mostrar nomes em ordem de gasto seja uma medida neutra.

# agora
## Exercícios
::: exercicio 1. Qual das duas economias?
Uma carga roda a cada 30 minutos e lê 80 arquivos. Use os preços da aula: 7 centavos por arquivo, e ligar custa como 20. Calcule o custo por mês hoje, com uma rodada a cada 6 horas, e com o código lendo 8 arquivos na frequência de hoje. Qual mudança vem primeiro?
:::

::: solucao
Hoje: $30 \times 48 \times 100 \times 0{,}07 = 10.080$ reais. A cada 6 horas: $30 \times 4 \times 100 \times 0{,}07 = 840$. Mesma frequência, com 8 arquivos: $30 \times 48 \times 28 \times 0{,}07 = 2.822{,}40$. A frequência economiza mais e não exige reescrever nada. Ela exige outra coisa: achar quem pediu os 30 minutos. Se a resposta for "um alarme de fraude depende disso", a segunda mudança passa à frente, embora economize menos.
:::

::: exercicio 2. Linear ou não?
Diga quais consultas podem ser atualizadas só com o arquivo novo, e o que precisa ser guardado nas outras: (a) quantidade de contratos por segmento, sem repetição na entrada; (b) média do saldo; (c) maior saldo; (d) quantos contratos **distintos**.
:::

::: solucao
(a) Linear: some. (b) A média não é linear, mas soma e quantidade são; guarde o par e divida no fim. (c) O maior aceita novidades sem reler nada, enquanto ninguém apaga nem corrige; se o maior for corrigido para baixo, é preciso conhecer o segundo, e o histórico volta a ser lido. (d) Exige lembrar todos os códigos já vistos, ou aceitar uma contagem aproximada. A pergunta de projeto é a mesma em todas: quem cuida dessa memória?
:::

::: exercicio 3. A janela com correção que se anula
Mostre, com três linhas, que a janela de $k$ dias pode acertar mesmo quando chegam linhas com atraso maior que $k$. Depois explique por que não se deve contar com isso.
:::

::: solucao
Tome $k = 3$. O dia 1 recebe 100 na data certa. No dia 10 chegam, juntas, uma linha de +40 e outra de −40 com referência 1. A soma do que chegou de $r + k$ em diante é zero em todo instante, e o teorema diz que o valor parado, 100, continua certo. Se as duas chegassem em dias diferentes, ele ficaria errado entre um e outro. Não conte com isso, porque o teste passaria por uma coincidência da origem, e não por uma propriedade do programa.
:::

::: exercicio 4. Resposta escrita: a primeira mensagem
Você cuida dos custos de dados. A tabela de uma colega, Dalva, lê o histórico inteiro a cada consulta, e a sua chefia pediu "uma solução até sexta". Dalva ainda não sabe. Escreva a primeira mensagem, em até seis frases.
:::

::: solucao
Uma versão: "Dalva, me pediram para olhar o gasto da tabela de entregas, e a resposta é para sexta. Vi que as consultas leem o histórico inteiro, uns 400 arquivos por vez. Antes de propor algo, queria saber por que ela ficou assim e quem depende dela hoje. Que a conta precisa cair já está decidido; o jeito está aberto, e você conhece a tabela. Podemos olhar juntas amanhã de manhã? Se não der, me diga quem mais conhece, e eu te mostro o que descobrir antes de mandar."

**Correção, de 0 a 5.** Diz quem pediu e o prazo, sem esconder (1). Descreve o fato com número e sem adjetivo (1). Pergunta pelo motivo e pelos usuários (1). Separa o que está decidido do que está aberto (1). Garante que ela verá antes dos outros (1). Perde um ponto quem elogia por estratégia ou quem escreve "não é culpa sua", porque a frase traz a culpa para a conversa.
:::

::: exercicio 5. Resposta falada: o pedido do ranking
Na sua reunião com a diretoria, alguém diz: "quero ver a lista de quem gasta mais, com nome. Transparência é um valor nosso". Responda em até 60 segundos.
:::

::: solucao
Uma versão: "Os valores vão estar todos na tela, sem corte. Proponho que cada linha tenha o produto e quem decide a frequência, em vez do nome de quem escreveu o código. No maior caso, 96% do gasto veio de um pedido urgente de dois anos atrás, e não do programa. Com o nome do autor, a gente teria cobrado a pessoa errada. E ranking semanal troca de primeiro lugar por acaso quando os valores são parecidos. Se houver alguém que foi avisado e não agiu, eu trago o caso para você em particular. Posso mostrar as duas primeiras linhas desse jeito agora?"

**Correção, de 0 a 5.** Concorda com o valor da transparência e mantém os números (1). Oferece uma alternativa pronta, e não só um não (1). Usa um fato do caso (1). Diz o que acontece quando há mesmo responsabilidade individual (1). Termina com um pedido que dá para responder na hora (1). Quem responde com três estudos e nenhuma proposta fica com no máximo 2.
:::

::: exercicio 6. Do outro lado da mesa
Agora o código é seu. Uma pessoa recém-chegada escreve no canal do time: "achei uma query absurda na carga de vendas, quem fez isso?". Foi você, há um ano, e havia motivo. Responda no canal, em até quatro frases.
:::

::: solucao
Uma versão: "Fui eu, em janeiro do ano passado. Ela relê tudo porque a origem mandava correções sem avisar; o caso está neste registro. Não sei se ainda manda, e vale conferir antes de mudar. Se quiser, olhamos juntos à tarde, e a mudança pode ser sua."

**Correção, de 0 a 5.** Assume a autoria sem se desculpar além do fato (1). Traz o motivo com prova (1). Admite que o motivo pode ter vencido (2). Abre espaço para a outra pessoa fazer (1). Responder ao "absurda" custa um ponto: o canal inteiro passa a acompanhar a briga e esquece a carga. Se o tom se repetir, a conversa é em particular.
:::

::: exercicio 7. Qualificação: a rede de bibliotecas
Caso fictício. Uma rede de 60 bibliotecas monta à noite uma tabela de empréstimos. A conta é de 9.000 reais por mês e vai subir. Há quatro fatos em conflito.

- **Lázaro**, dono da carga, diz que refaz tudo porque bibliotecas do interior mandam arquivos com até 25 dias de atraso, quando a internet cai.
- **Priscila**, das finanças, mediu os atrasos de outubro: 99,8% chegaram em até 3 dias. Ela propõe janela de 3 e quer apresentar a economia de 7.000 reais na semana que vem.
- As seis bibliotecas que atrasam são as que mais dependem do repasse por empréstimo registrado. O repasse é calculado no dia 5.
- **Odete**, que coordena a rede, disse em uma reunião que "Lázaro sempre tem um motivo para não mudar".

Proponha o desenho, o que levar a cada pessoa, e o que dizer a Odete.
:::

::: solucao
**O desenho.** A janela de 3 erra justamente onde o erro tira dinheiro de quem tem menos. A frase "99,8%" mede linhas, e o dano se mede em repasse. Há pelo menos três desenhos defensáveis: (a) janela de 3 toda noite e carga completa no dia 4, antes do repasse; (b) janela de 26 toda noite, que pelo teorema acerta atrasos de até 25; (c) por chegada: refazer só os dias que receberam linha nova, seja qual for o atraso. O (c) é o mais preciso e o que tem mais código novo para cuidar. O (a) é o mais barato de construir e deixa números errados entre o dia 5 e o dia 4 seguinte para quem atrasa: precisa de um aviso na tela. Qualquer um serve se vier com a conta e com a prova de igualdade contra a carga completa por um mês.

**As pessoas.** A Lázaro: a pergunta sobre os 25 dias, e a autoria da regra no registro. A Priscila: a tabela por biblioteca, antes da apresentação, para que ela não anuncie 7.000 reais que não vão existir; e uma parte da economia que é certa. Às seis bibliotecas: alguém pergunta se elas sabem que o arquivo atrasa e o que isso custa a elas. Elas não estavam em nenhuma reunião.

**Odete.** Não defenda o caráter de Lázaro nem concorde com a frase. Leve o fato: "desta vez o motivo dele são seis bibliotecas que perderiam repasse. O que ele não fez foi escrever isso em lugar nenhum, e eu também não achei". A frase corrige a injustiça e nomeia uma falha real.

**Correção, de 0 a 5.** Percebe que a média esconde as seis bibliotecas (1). Propõe um desenho com custo e risco ditos (1). Dá um jeito de provar a igualdade (1). Avisa Priscila antes da apresentação, sem expô-la (1). Responde a Odete com fato, sem bajular nem atacar ninguém (1).
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** O mesmo relatório de custo provoca propostas diferentes quando a linha traz o nome de quem escreveu ou o produto e quem decide? **Método.** Escreva um relatório fictício de seis cargas e sorteie duas versões entre pessoas que trabalham com dados. Peça três propostas de economia e a primeira mensagem que cada uma enviaria. **Medida.** Conte quantas propostas mexem no código e quantas mexem no pedido; duas pessoas, sem saber a versão, classificam as mensagens. **Tamanho.** Com 60 pessoas por versão, uma diferença de 30 para 55% aparece com boa chance; diferenças de 10 pontos, não. **Ameaças.** Cena imaginada; quem aceita participar pode já se interessar pelo tema; o avaliador pode reconhecer a versão pelo texto. **Ética.** Nada de relatórios reais, nem de nomes parecidos com os da equipe.

# lembrar
## O que ainda está em aberto
::: aberto Mostrar custo em equipes de dados
Sabemos algo sobre médicos, motoristas e consumo de energia. Não encontramos, nesta busca, um experimento com equipes de engenharia de dados que separe três coisas: ver o valor, ver o próprio nome e ver a posição entre colegas. **Como investigar:** sortear times, com consentimento, entre um relatório por produto e outro por autor, e medir gasto, pedidos de ajuda e saídas da equipe por seis meses. **Ameaça:** times conversam, e quem não recebeu a lista fica sabendo dela. **O que mudaria esta aula:** ver que o nome do autor reduz o gasto sem custo para as pessoas e sem esconder riscos.
:::

::: aberto Escolher sozinho entre refazer e atualizar
A manutenção incremental tem teoria geral [@budiu2023]. A escolha entre ela e o recálculo ainda é uma estimativa de custo que erra: na avaliação do fornecedor, o mecanismo escolheu bem em sete de oito tabelas [@yadav2026, p. 11 do arquivo]. E nenhum modelo desses inclui o que esta aula somou à mão: quantas pessoas sabem manter cada versão às 3h da manhã.
:::

::: aberto Privacidade em painéis que se atualizam
O mínimo por grupo protege uma foto. Para uma sequência de fotos, a teoria diz que é preciso acrescentar ruído ou limitar perguntas [@dinur2003]. Quanto ruído uma diretora de crédito aceita antes de deixar de confiar no painel é uma pergunta sobre pessoas que ainda precisa de estudo.
:::

## Para a segunda-feira
- Diante de um gasto alto, pergunte nesta ordem: quem pediu, quem usa, o que protege, quem construiu.
- Antes de otimizar o código de alguém, faça a conta com o código intacto e outra frequência.
- Todo pedido de frescor nasce com motivo e data para acabar.
- Ache o motivo da peça que parece sobrar. Se já venceu, retire-a com quem a colocou.
- Mude uma carga com prova de igualdade nas duas direções, contando repetições.
- Mostre o valor inteiro, com a saída ao lado, e nunca deixe alguém descobrir o próprio nome na tela.
