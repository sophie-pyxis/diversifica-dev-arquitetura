# ideia
## Toda conta é quantidade vezes preço, e falta uma terceira saída
A primeira passada deu dois caminhos: usar menos e pagar menos por unidade. A lista está certa e incompleta. Quem olha para um servidor pode também **trocá-lo por outra coisa** que faz o mesmo trabalho: uma geração mais nova, outra região, um serviço que cobra por pedido, uma máquina que pode ser retomada pelo fornecedor.

::: definicao Uso, taxa e troca, nesta aula
**Reduzir uso** é consumir menos unidades do mesmo recurso para entregar o mesmo resultado.
**Reduzir taxa** é pagar menos pela mesma unidade do mesmo recurso.
**Trocar** é obter o mesmo resultado com outro recurso, com outra unidade e outro preço.
Nos três casos, "o mesmo resultado" faz parte da definição. Se o serviço ficou mais lento, menos seguro ou menos disponível, o que houve foi um corte, e ele precisa de outro nome.
:::

A última frase é a que mais se perde em relatório. Desligar a cópia de reserva baixa a conta e muda o que se entrega. Pode ser uma boa decisão. Não é otimização.

O texto público da FinOps Foundation sobre utilização pede algo parecido: olhar uso, eficiência e custo juntos, e mudar onde compensa economicamente. Ele admite as duas direções. Às vezes o uso médio **deve** cair, porque o desempenho ou a disponibilidade valem a despesa [@fofuso].

## A economia separou essas ideias em 1957
Michael Farrell queria comparar a eficiência de empresas e percebeu que "eficiente" misturava duas coisas. Uma empresa pode desperdiçar, usando mais insumo do que o necessário para o que produz. Ou pode não desperdiçar nada e escolher a combinação errada de insumos para os preços que existem. Estar livre da primeira falha é a eficiência técnica. Estar livre da segunda ele chamou de eficiência de preço; hoje se diz **alocativa** [@coelli1995].

| Ideia de Farrell | Na nuvem | Pergunta |
|---|---|---|
| eficiência técnica | reduzir uso | dá para entregar isto com menos do mesmo? |
| eficiência alocativa | trocar | dados os preços de hoje, este é o recurso certo? |
| fora do modelo: o preço é dado | reduzir taxa | dá para mudar o preço que me cobram? |

A terceira linha mostra um limite e uma lição. Farrell toma o preço como um fato. Quem negocia desconto age sobre o que ele deixou fixo. E as duas primeiras linhas dizem por que tanta equipe se perde: dá para ter servidores 90% ocupados, sem um centavo de sobra, no tipo errado de servidor. A medição de uso não acusa nada, porque a falha não é de uso.

## As duas economias não são da mesma natureza
Os 180 que o desconto tira e os 400 que o ajuste tira aparecem com a mesma cor no gráfico. Pergunte de onde cada um veio.

| | Reduzir uso | Reduzir taxa |
|---|---|---|
| de onde sai o dinheiro | de máquina que deixa de ser ocupada | da margem do fornecedor, em troca de uma promessa |
| quem precisa agir | muitas pessoas, em muitos sistemas | uma pessoa, uma vez |
| quando aparece | aos poucos | na próxima fatura |
| dá para desfazer | quase sempre, em minutos ou dias | só no fim do prazo |
| volta sozinho? | sim, o uso cresce de novo | não, até vencer |
| baixa energia e emissões? | sim, se a máquina for mesmo liberada | não |
| o que exige saber | por que aquilo tem aquele tamanho | quanto vai durar |

A linha das emissões costuma ser esquecida em relatório de sustentabilidade. Um desconto de 30% não desliga nenhuma máquina. Somar a economia financeira do contrato à conta de carbono é um erro que ninguém percebe, porque os dois números vêm do mesmo slide.

A linha da reversão é a que decide a **ordem**, e o resto desta aula gira em torno dela. O que se desfaz em minutos pode ser tentado com pouca certeza. O que prende por um ano precisa esperar pela informação, ou se limitar à parte em que a informação já existe.

```svg alt="Uma régua horizontal com cinco ações em ordem de quanto tempo levam para desfazer: desligar, ajustar, trocar, prometer um ano e redesenhar" legenda="Da esquerda para a direita, cada ação demora mais para ser desfeita. As da esquerda podem ser tentadas cedo. As da direita pedem que a dúvida já tenha diminuído."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo para desfazer</text><rect x="14" y="164" width="66" height="26" rx="5" fill="#34d399"/><text x="47" y="156" font-size="15" text-anchor="middle" fill="#34d399">minutos</text><text x="47" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">desligar</text><rect x="90" y="156" width="66" height="34" rx="5" fill="#34d399"/><text x="123" y="148" font-size="15" text-anchor="middle" fill="#34d399">minutos</text><text x="123" y="234" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">ajustar</text><rect x="166" y="124" width="66" height="66" rx="5" fill="#6aaeff"/><text x="199" y="116" font-size="15" text-anchor="middle" fill="#6aaeff">dias</text><text x="199" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">trocar</text><rect x="242" y="78" width="66" height="112" rx="5" fill="#facc15"/><text x="275" y="70" font-size="15" text-anchor="middle" fill="#facc15">um ano</text><text x="275" y="234" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">prometer</text><rect x="318" y="50" width="66" height="140" rx="5" fill="#fb8b8b"/><text x="351" y="42" font-size="15" text-anchor="middle" fill="#fb8b8b">nem sempre</text><text x="351" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">redesenhar</text><path d="M12 191H388" stroke="#64748b" stroke-width="2"/><text x="200" y="266" font-size="15" text-anchor="middle" fill="#facc15">pouca certeza serve → exige certeza</text></svg>
```

## Se a sobra é tão visível, por que ninguém a tirou?
Existe uma piada de economistas sobre uma nota de cem no chão: se fosse de verdade, alguém já teria pegado. Quatrocentos por mês em servidores quase vazios parecem essa nota. Vale perguntar por que ela continua ali, porque a resposta decide o que fazer.

**Primeira hipótese: a nota é falsa.** A folga serve para algo que o relatório não vê. Quem cuida do sistema sabe, e ninguém perguntou.

**Segunda: pegar custa mais do que cem.** Ajustar um servidor antigo pode exigir testar, avisar clientes e parar de madrugada. O custo do trabalho não está no relatório de economia, e deveria.

**Terceira: quem vê não ganha nada.** A pessoa que pode reduzir arrisca uma noite ruim, e a economia vai para um número que ela nunca viu. A teoria desse desencontro está em [aula:finops].

**Quarta: ninguém olhou.** Acontece, e é a única hipótese em que um painel resolve sozinho.

As ferramentas de recomendação supõem sempre a quarta. Uma conversa de dez minutos separa as outras três, e o remédio de cada uma é diferente: na primeira, corrija o relatório; na segunda, some o esforço; na terceira, mude quem sente o quê. A frase "o time resiste" costuma ser a primeira ou a segunda hipótese contada por quem não perguntou.

## Vizinhos que ficam com o resto
Como calcular a promessa certa, com o uso oscilando ao longo do dia, é a aula seguinte, [aula:compromisso]. Aqui a promessa entra pelo seu lugar na fila. A conta de dados tem alavancas próprias em [aula:custodados]. A conta que separa crescimento de desperdício está em [aula:finops], e a prova de que houve economia, em [aula:antifinops]. O que não se deve cortar está em [aula:cortar]. E o método para ordenar alavancas fora da nuvem está em [aula:alavancas].

# imagine
## O caminhão ensina a ordem e esconde a estrada
**Onde acerta.** A empresa de mudança não mente. Os 30% existem. O erro está em escolher o tamanho **pelo desconto**, e não pela carga. Em nuvem, a frase equivalente é "já que está com desconto, vamos ficar com o grande".

**Onde engana.** A mudança acontece uma vez, e você vê todas as caixas antes de alugar. Um sistema muda de carga toda semana, e parte dela só aparece em dezembro. Ninguém conhece o caminhão certo olhando a sala em uma terça.

**O que esconde.** O espaço vazio do caminhão não serve para nada. O de um servidor pode ser o lugar reservado para quando o outro quebrar. Vistos de fora, os dois parecem iguais. A pergunta que separa um do outro é "o que acontece no dia ruim?", e a resposta não está na fatura.

# preveja
## Por que 40% e 30% viram 70% na cabeça de tanta gente
O slide de Kenji não é um descuido raro. Haipeng Chen e Akshay Rao estudaram como as pessoas juntam mudanças em porcentagem. Muita gente as soma como números inteiros: dois descontos seguidos de 25% são lidos como 50%, quando o desconto total é de perto de 44% [@chen2007]. Um texto de divulgação da pesquisa conta que o mesmo engano aparece com alta seguida de queda. Subir 40% e cair 30% soa como ganhar 10, e o resultado é perder 2.

Leia de novo a segunda parte com a nuvem na cabeça. "O uso cresceu 40% e conseguimos 30% de desconto" soa como uma conta 10% maior. É uma conta 2% **menor**: $1{,}4 \times 0{,}7 = 0{,}98$. O engano corre para os dois lados. Às vezes infla a promessa, às vezes esconde um bom resultado.

A defesa é trocar a pergunta. Em vez de "quanto economiza?", pergunte **"quanto sobra?"**. Sobras se multiplicam sem armadilha: 0,6 vezes 0,7. Quem escreve a coluna de sobras não erra a soma, porque não há soma.

## O desconto grande chama mais atenção do que a conta pequena
Volte à pergunta da primeira passada. A maioria das pessoas sente que a ordem de Kenji é mais segura. Ela tem três atrativos, e nenhum é o custo do ano.

**Aparece antes.** A fatura de 700 chega em 30 dias. A de 420 leva meses. Quem precisa mostrar resultado no trimestre prefere a primeira.

**Depende de uma pessoa.** Assinar é um ato. Reduzir são dezenas de conversas, cada uma com alguém que tem motivo para adiar.

**Tem um número redondo.** Trinta por cento é um título. "Seiscentos atenderiam a demanda, com os picos incluídos" é uma frase com condição.

Por isso a ordem certa quase nunca acontece sozinha. Alguém precisa escrever, ao lado de cada proposta, o custo **do prazo inteiro**.

## Tirar é a ideia que a cabeça esquece de listar
Peça a um grupo sugestões para melhorar um sistema. A lista terá um cache, um painel, uma ferramenta nova. Alguém sugeriu remover algo? Gabrielle Adams e colegas testaram isso em oito experimentos, com construções de brinquedo, textos, desenhos e roteiros de viagem. As pessoas procuravam primeiro o que **acrescentar**, e deixavam passar soluções melhores que consistiam em tirar. Isso acontecia mais quando ninguém lembrava que tirar era permitido, e quando a cabeça já estava ocupada [@adams2021].

O achado foi posto à prova. Uma equipe repetiu duas tarefas com 58 adultos da Suécia e dos Estados Unidos e 58 crianças. Confirmou parte dos resultados e viu a força do efeito mudar com a tarefa e com a cultura [@juvrud2024]. Fica uma tendência, e não uma lei.

Leia a proposta de Kenji com esses olhos. Um contrato é um acréscimo: um documento novo, uma data, uma assinatura. Desligar quatrocentos servidores é uma subtração, e ela não tem cerimônia. Nenhum fornecedor liga para oferecê-la.

O remédio testado é barato: **lembrar em voz alta que tirar vale**. No modelo de proposta de qualquer sistema novo, ponha a linha "o que podemos desligar quando isto entrar?". Na reunião de custos, peça a cada pessoa uma coisa para remover antes de aceitar uma para comprar.

## Uso médio baixo parece sobra
"Quatro em cada dez servidores trabalham quase vazios" soa como um convite. A aula [aula:finops] mostrou medições grandes de máquinas pouco usadas e o cuidado para ler a média. Aqui interessa o passo seguinte, o da previsão: se eu cortar pela metade, o que acontece?

A intuição diz que uma máquina a 20% passará a 40%, e que 40% ainda é folgado. A conta está certa e incompleta. Metade da máquina também leva o dobro do tempo em cada tarefa. A próxima parte mostra que o tempo de resposta, nesse caso, fica quase três vezes maior, com o processador ainda em 40%. Quem prevê olhando a ocupação vai jurar que nada mudou, até a primeira reclamação.

# rodar
## Quando prometer tudo já seria certo
A conversa terminou com a promessa do piso, e o desafio mostrou que ela ganha dos dois extremos: 6.240, contra 6.780 e 8.400. Isso é uma coincidência dos números ou uma regra? Dá para descobrir sem escolher número nenhum.

Chame de $F$ o piso que vai sobreviver, de $S$ a sobra que será eliminada em $\tau$ meses, de $d$ o desconto e de $T$ o prazo da promessa. Na Andorinha, $F = 600$, $S = 400$, $\tau = 3$, $d = 0{,}3$ e $T = 12$.

::: teorema A ordem não depende do tamanho da sobra
Prometer o piso já custa sempre menos do que esperar o ajuste, com diferença de $F\,d\,\tau$. E custa menos do que prometer tudo já se, e somente se, $\tau < (1-d)\,T$.
:::

::: demonstracao
Olhe cada fatia em separado. O piso será usado durante todo o prazo. Prometido já, custa $F(1-d)T$. Esperando, custa $F\tau$ nos primeiros meses e $F(1-d)(T-\tau)$ depois. A diferença é $F\tau - F(1-d)\tau = F\,d\,\tau$, que é positiva.
A sobra $S$ vive $\tau$ meses. A preço cheio, custa $S\tau$. Prometida, custa $S(1-d)T$, porque a promessa é devida até o fim. A preço cheio sai mais barato quando $\tau < (1-d)T$.
:::

Confira com a folha: $600 \times 0{,}3 \times 3 = 540$, a diferença entre 6.780 e 6.240. E $(1-0{,}3) \times 12 = 8{,}4$ meses.

O 8,4 é o número para levar. **Uma fatia de uso merece a promessa quando vai viver mais do que $(1-d)T$.** Repare no que não aparece na regra: o tamanho da sobra, o valor da conta, o nome do sistema. Com o desconto maior, a exigência cai.

| Desconto | Prazo de 1 ano: precisa viver | Prazo de 3 anos: precisa viver |
|---|---|---|
| 20% | 9,6 meses | 28,8 meses |
| 30% | 8,4 meses | 25,2 meses |
| 50% | 6,0 meses | 18,0 meses |
| 72% | 3,4 meses | 10,1 meses |

A última linha usa o desconto máximo que a página da AWS anuncia para seus planos de economia, com compromisso de um ou três anos, lida em 28/12/2026 [@awsplanos]. É um teto de propaganda, e não o desconto que você vai receber.

A tabela também mostra quando Kenji teria razão. Se o ajuste demora nove meses, e não três, prometer tudo custa 8.400, e prometer o piso custa $9 \times 820 + 3 \times 420 = 8.640$. **A ordem certa depende da velocidade de quem ajusta.** Uma equipe que promete reduzir "em breve" há dois anos deveria assinar com base no que faz, e não no que pretende.

Há uma terceira resposta, que a conta não mostra. Se nove meses é o tempo do ajuste, talvez o melhor investimento não seja o desconto. Seja descobrir por que leva nove meses.

## Durante quatro meses, o plano pior parece melhor
Por que a proposta de Kenji convence tanta gente séria? Some o gasto acumulado mês a mês e olhe como quem recebe o relatório.

| Fim do mês | Prometer tudo já, acumulado | Prometer o piso já, acumulado | Quem parece certo |
|---|---|---|---|
| 1 | 700 | 820 | Kenji |
| 3 | 2.100 | 2.460 | Kenji |
| 4 | 2.800 | 2.880 | Kenji |
| 5 | 3.500 | 3.300 | Dalva |
| 12 | 8.400 | 6.240 | Dalva, por 2.160 |

No fechamento do primeiro trimestre, o plano pior está 360 à frente. Quem avalia o resultado em março premia a decisão errada. A virada só chega no quinto mês, quando a conversa já mudou de assunto.

Isso explica um pedaço do desperdício que parece inexplicável. Ninguém errou a conta. **O período de avaliação era mais curto do que o contrato.** A correção é de calendário: todo compromisso entra no relatório com o custo do prazo inteiro, e volta a ser olhado na metade dele, por alguém que não o assinou.

```svg alt="Duas linhas de gasto acumulado em doze meses. A de prometer tudo começa abaixo e termina em 8.400. A de prometer o piso começa acima, cruza entre o quarto e o quinto mês e termina em 6.240" legenda="Gasto acumulado, em doze meses. Quem olha até o quarto mês escolhe a linha vermelha. O contrato dura até o fim do gráfico."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M56 220H376" stroke="#64748b" stroke-width="2"/><path d="M56.0 220.0L82.0 204.9L108.0 189.9L134.0 174.8L160.0 159.8L186.0 144.8L212.0 129.7L238.0 114.7L264.0 99.6L290.0 84.6L316.0 69.5L342.0 54.5L368.0 39.4" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M56.0 220.0L82.0 202.4L108.0 184.7L134.0 167.1L160.0 158.1L186.0 149.1L212.0 140.0L238.0 131.0L264.0 122.0L290.0 112.9L316.0 103.9L342.0 94.9L368.0 85.8" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 4"/><circle cx="167.4" cy="155.5" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><path d="M167.4 145.5V96" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="163.42857142857144" y="72" font-size="15" text-anchor="middle" fill="#facc15">aqui o plano</text><text x="163.42857142857144" y="90" font-size="15" text-anchor="middle" fill="#facc15">melhor passa à frente</text><text x="362" y="34" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">8.400</text><text x="340" y="138" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">6.240</text><text x="300" y="60" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">tudo já</text><text x="300" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">piso já</text><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="212" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="290" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="368" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">meses de contrato</text></svg>
```

E se a empresa crescer? O uso não fica parado em 600. Com 4% de crescimento por mês, os 600 voltam a ser 1.000 em treze meses, e a promessa grande vai se enchendo sozinha. O crescimento aumenta a vida da sobra, e por isso favorece Kenji. Ele deve entrar na conta com uma pergunta firme: esse crescimento está na previsão que a área de vendas assinou, ou apareceu na planilha para justificar o contrato? A previsão com motor de negócio, de [aula:preverc], é o lugar de onde esse número deve sair.

## De quem foi a economia? Depende de quem falou primeiro
A conta caiu de 1.000 para 420. Dalva diz que economizou 400. Kenji diz que o contrato dele, 30% sobre 1.000, vale 300. A soma dá 700, e só 580 saíram da fatura. Alguém está mentindo?

Ninguém. Os dois medem a própria ação como se ela tivesse vindo primeiro. O programa separa a ação de Dalva em duas, desligar 20% e ajustar 25% do resto, e calcula o ganho de cada uma em todas as ordens possíveis.

```python rodar
from itertools import permutations

sobra = {"desligar": 0.80, "ajustar": 0.75, "desconto": 0.70}


def ganhos(ordem, conta=1000):
    """Quanto cada ação tira, nesta ordem."""
    tirou = {}
    for acao in ordem:
        tirou[acao] = conta * (1 - sobra[acao])
        conta *= sobra[acao]
    return tirou


todas = [ganhos(ordem) for ordem in permutations(sobra)]
for acao in sobra:
    valores = [g[acao] for g in todas]
    media = sum(valores) / len(valores)
    print(f"{acao}: de {min(valores):.0f} a {max(valores):.0f}, média {media:.1f}")
print(f"total: {sum(todas[0].values()):.0f} em qualquer ordem")
```

O desconto vale de 180 a 300 conforme a posição na fila. O total não muda. A média entre as ordens é uma resposta com nome: **valor de Shapley**, da teoria dos jogos cooperativos, usado para dividir um ganho comum pela contribuição média de cada participante. Aqui dá 150 para desligar, 192,5 para ajustar e 237,5 para o desconto. O método do logaritmo, explicado em [aula:finops], chega a 149, 192 e 239, quase o mesmo por outro caminho.

Para que serve isso? Para tirar a briga do caminho. Combine **antes** qual método será usado para repartir o crédito, e pare de discutir. Ou, melhor, não reparta: publique o total, com os dois nomes. O crédito dividido cria um incentivo ruim. Kenji ganha mais se assinar antes de Dalva reduzir, e o relatório o elogiaria por prender o desperdício.

```svg alt="Duas barras que vão de 1.000 a 420. Na de cima, uso tira 400 e preço tira 180. Na de baixo, preço tira 300 e uso tira 280" legenda="As duas barras terminam no mesmo lugar. Só mudou quem foi contado primeiro. Somar os dois maiores pedaços, 400 e 300, dá uma economia que a fatura nunca mostrou."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="46" font-size="15" text-anchor="start" fill="#a9b7c6">uso contado primeiro</text><rect x="20.0" y="56" width="149.2" height="46" rx="4" fill="#475569"/><text x="94.6" y="76" font-size="15" text-anchor="middle" fill="#fff" font-weight="700">fica</text><text x="94.6" y="94" font-size="15" text-anchor="middle" fill="#fff">420</text><rect x="171.2" y="56" width="62.8" height="46" rx="4" fill="#6aaeff"/><text x="202.6" y="76" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">preço</text><text x="202.6" y="94" font-size="15" text-anchor="middle" fill="#14181d">180</text><rect x="236.0" y="56" width="142.0" height="46" rx="4" fill="#34d399"/><text x="307.0" y="76" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">uso</text><text x="307.0" y="94" font-size="15" text-anchor="middle" fill="#14181d">400</text><text x="20" y="136" font-size="15" text-anchor="start" fill="#a9b7c6">preço contado primeiro</text><rect x="20.0" y="146" width="149.2" height="46" rx="4" fill="#475569"/><text x="94.6" y="166" font-size="15" text-anchor="middle" fill="#fff" font-weight="700">fica</text><text x="94.6" y="184" font-size="15" text-anchor="middle" fill="#fff">420</text><rect x="171.2" y="146" width="98.8" height="46" rx="4" fill="#34d399"/><text x="220.6" y="166" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">uso</text><text x="220.6" y="184" font-size="15" text-anchor="middle" fill="#14181d">280</text><rect x="272.0" y="146" width="106.0" height="46" rx="4" fill="#6aaeff"/><text x="325.0" y="166" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">preço</text><text x="325.0" y="184" font-size="15" text-anchor="middle" fill="#14181d">300</text><path d="M170.2 50V106M170.2 140V204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a conta é 420 nos dois casos</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">de 1.000 no começo</text></svg>
```

## Preço menor chama mais uso
O desconto foi assinado. O que as pessoas fazem quando a hora de máquina fica 30% mais barata? Usam mais. Um relatório que antes não compensava passa a compensar. É o **efeito rebote**, estudado há décadas na energia: parte da economia esperada volta como consumo.

A conta depende da elasticidade, que diz quanto o uso responde ao preço. Com elasticidade $\varepsilon$ constante, multiplicar o preço por 0,7 multiplica o gasto por $0{,}7^{\,1-\varepsilon}$.

| Elasticidade | O uso vira | O gasto vira | Economia de verdade |
|---|---|---|---|
| 0 | igual | 70% | 30% |
| 0,5 | 1,20 vez | 84% | 16% |
| 0,94 | 1,40 vez | 98% | 2% |
| 1,2 | 1,53 vez | 107% | nenhuma: gasta-se mais |

Onde a nuvem fica nessa tabela? Um artigo de 2026 reuniu estimativas de outros estudos para máquinas virtuais: 1,2 para o início do mercado, em 2013; de 0,63 a 0,94, em média, por grupo de máquina, em trabalho recente; perto de 0,5 em um terceiro [@elasticidade2026, p. 5]. Li esses números na revisão, e não nos originais. Eles falam do mercado inteiro, onde clientes novos entram quando o preço cai. Dentro de uma empresa, com sistemas já escolhidos, a resposta pode ser bem menor.

Na energia, onde há mais medida, uma revisão conclui que o rebote direto costuma ficar entre 5% e 40%, com a maioria dos estudos de 5% a 25%, e que há pouco apoio para a tese de que a eficiência aumenta o consumo total [@gillingham2016].

O rebote é ruim? Nem sempre. Se a hora mais barata permitiu um relatório que ajuda alguém, a empresa trocou dinheiro por valor. O problema é prometer 30% e entregar 16% sem saber por quê. **Depois de um desconto, vigie a quantidade, e não só a fatura.** A fatura menor é o melhor esconderijo do uso que cresce.

## "Nunca passou de 600" em catorze dias prova menos do que parece
A medição de Dalva cobriu um período. Quanto ela garante sobre os dias que não viu? Há uma conta curta para isso, e ela não supõe nenhuma curva.

::: teorema O que o zero ensina
Se os dias são independentes e cada um tem a mesma chance $q$ de passar do limite, observar $n$ dias sem nenhuma passagem é compatível, com 95% de confiança, com qualquer $q$ até $1 - 0{,}05^{1/n}$, que é perto de $3/n$.
:::

::: demonstracao
A chance de não ver nenhuma passagem em $n$ dias é $(1-q)^n$. Os valores de $q$ que ainda deixam essa chance em pelo menos 5% satisfazem $q \le 1 - 0{,}05^{1/n}$. Como $0{,}05^{1/n} = e^{-3{,}0/n}$, aproximadamente, e $1 - e^{-x}$ é perto de $x$ quando $x$ é pequeno, o limite é perto de $3/n$.
:::

| Dias medidos sem passar do limite | A chance por dia ainda pode ser de até |
|---|---|
| 7 | 35% |
| 14 | 19% |
| 30 | 10% |
| 60 | 5% |
| 90 | 3% |

Duas semanas limpas ainda combinam com um dia ruim por semana. E a conta é generosa, porque supõe dias iguais. O fechamento do mês cai fora de uma janela de catorze dias metade das vezes, e o fim do ano cai fora de quase todas.

A saída raramente é medir por um ano. É **tornar o erro barato**. Reduza em degraus: de 1.000 para 850, uma semana olhando a resposta do serviço, depois 720, depois 600. Cada degrau é uma medição feita com o tamanho novo, que vale mais do que qualquer projeção sobre o antigo. Se a volta leva vinte minutos, a sua certeza pode ser menor. Se leva uma noite, precisa ser maior. O que a medição não prova, a reversão compra.

## Cortar ao meio ou juntar dois: a mesma economia, com esperas diferentes
Dalva quer reduzir 40% dos servidores. Há duas maneiras de tirar metade da capacidade de um serviço que roda a 20% de ocupação. Trocar a máquina por uma com metade da velocidade. Ou juntar dois serviços iguais em uma máquina só. As duas levam a ocupação a 40% e cortam a mesma despesa.

Use o modelo mais simples de fila, com chegadas ao acaso e um atendente. O tempo médio de resposta é o tempo de atender dividido por $1 - \rho$, em que $\rho$ é a ocupação.

| Ocupação antes | Depois | Metade da velocidade: resposta fica | Dois em um: resposta fica |
|---|---|---|---|
| 10% | 20% | 2,3 vezes maior | 1,1 vez |
| 20% | 40% | 2,7 vezes maior | 1,3 vez |
| 30% | 60% | 3,5 vezes maior | 1,8 vez |
| 40% | 80% | 6,0 vezes maior | 3,0 vezes |

::: demonstracao De onde vêm as duas colunas
Antes, a resposta é $s/(1-\rho)$, com $s$ o tempo de atender. Com metade da velocidade, atender leva $2s$ e a ocupação dobra: $2s/(1-2\rho)$. A razão é $2(1-\rho)/(1-2\rho)$. Juntando dois, o tempo de atender continua $s$ e as chegadas dobram: $s/(1-2\rho)$. A razão é $(1-\rho)/(1-2\rho)$, exatamente a metade da outra.
:::

A economia é igual, e a espera é o dobro em uma delas. Juntar tem os seus preços: um serviço pode atrapalhar o outro, uma falha derruba os dois, e quem é dono da máquina fica menos claro. O modelo é o mais simples que existe, e o seu sistema não é uma fila só. A direção vale: **máquina menor também é máquina mais lenta**, e isso não aparece no gráfico de ocupação.

# linhas
## Linha 2: "com os picos incluídos" esconde quatro perguntas
"Medição, com os picos incluídos: 600 atenderiam a demanda." Quase toda a segurança do plano mora nessa linha. Antes de aceitá-la, pergunte.

**Que recurso foi medido?** Processador é o mais visível. A documentação da ferramenta de recomendação da AWS avisa que a memória só é analisada em máquinas com um agente de monitoramento instalado [@awsoptimizer]. Sem ele, a recomendação sai do mesmo jeito, com um dos lados no escuro. Um banco de dados com 12% de processador pode estar com a memória cheia de propósito, porque é ela que evita ler o disco.

**O pico é o quê?** Relatórios costumam mostrar o percentil 95, o valor que só é ultrapassado em 5% do tempo. Em um mês de 720 horas, 5% são **36 horas**. Se forem espalhadas, tudo bem. Se forem a sexta de promoção inteira, você planejou o sistema para funcionar em todos os dias, menos no mais importante.

**De quanto em quanto tempo?** Uma média de cinco minutos apaga um surto de dez segundos, e é no surto que as pessoas esperam. Quanto maior o intervalo, mais folgada a máquina parece.

**Os picos caem juntos?** Dois serviços com pico de 80, um de dia e outro de madrugada, cabem em pouco mais de 80. Com pico na mesma hora, precisam de 160. Somar os picos de cada um superestima; somar as médias subestima. Some as **curvas**, hora por hora, e tire o pico da soma.

O passado ajuda a responder. Eli Cortez e colegas mostraram que o comportamento de máquinas virtuais no Azure era bastante consistente ao longo do tempo, visto por cliente, e que um sistema previa a faixa de uso médio de processador de uma máquina nova com 81% de acerto [@cortez2017]. Oitenta e um é muito para quem administra milhões de máquinas e pode errar uma em cinco. Para o seu sistema de pagamento, uma em cinco não é um bom começo de conversa. Use o histórico para escolher **por onde começar**, e não para dispensar o teste.

## A folga que paga o dia ruim tem fórmula
Parte dos 400 que sobram pode ser seguro contra falha. Quanto seguro é preciso? Suponha $n$ máquinas iguais dividindo o trabalho, e que você queira aguentar a perda de uma sem passar de um teto de ocupação $u$.

::: teorema Ocupação máxima com uma perda
Se o trabalho de $n$ máquinas precisa caber em $n-1$ sem passar do teto $u$, a ocupação normal de cada uma não pode exceder $u\,(n-1)/n$.
:::

::: demonstracao
Com ocupação $\rho$, o trabalho total é $n\rho$. Depois da perda, cada uma das $n-1$ restantes recebe $n\rho/(n-1)$. Exigir que isso seja no máximo $u$ dá $\rho \le u(n-1)/n$.
:::

| Máquinas | Ocupação máxima, com teto de 80% |
|---|---|
| 2 | 40% |
| 3 | 53% |
| 4 | 60% |
| 10 | 72% |

Um par de máquinas a 40% cada não tem sobra nenhuma. Um relatório automático diria que as duas estão 60% ociosas. A tabela sugere um caminho melhor do que cortar: **quatro máquinas pequenas a 60% em vez de duas grandes a 40%**. O trabalho é o mesmo, o seguro é o mesmo, e a capacidade paga cai um terço. É uma troca, e não uma redução de uso, e só vale se o sistema souber dividir o trabalho.

## Linha 3: o desconto tem pelo menos quatro formatos
"Oferta: 30% de desconto sobre um valor mensal prometido por um ano." É um formato entre vários, e cada um pede uma contrapartida diferente.

| Formato | O que você entrega | O que acontece se errar |
|---|---|---|
| promessa de uso ou de gasto | certeza | paga pelo vazio |
| capacidade que pode ser retomada | o direito de não ser interrompida | o trabalho recomeça |
| faixa de volume | concentração em um fornecedor | perde força para sair |
| negociação de contrato | tempo, volume, às vezes publicidade | depende da letra miúda |

A segunda linha é a menos entendida. O fornecedor aluga barato a capacidade que está sobrando e avisa que pode pedi-la de volta. A página da AWS diz que a disponibilidade varia bastante de um momento para outro e que a interrupção é sempre possível [@awsspot]. Quão mais barato? Paulo Henrique Silva, na UFPE, analisou 14,8 milhões de registros de preço em três fornecedores, ao longo de doze meses, e encontrou preços até 90% menores do que os normais em certas regiões e tipos [@silva2025]. "Até" descreve o melhor caso. Gustavo Portella, na UnB, mediu em uso: uma aplicação que comparava sequências do vírus da covid-19 rodou, em média, a 40% do preço normal, mantendo a máquina por oito horas [@portella2021].

Quando a interrupção estraga a economia? Suponha que uma tarefa leve $H$ horas, que as interrupções cheguem ao acaso, $\lambda$ por hora, e que ela recomece do zero a cada vez.

::: teorema O custo de recomeçar
O tempo médio até concluir é $\dfrac{e^{\lambda H} - 1}{\lambda}$. Com preço igual a uma fração $s$ do normal, a economia existe enquanto $s\,\dfrac{e^{\lambda H}-1}{\lambda H} < 1$.
:::

::: demonstracao
Seja $m$ o tempo médio. A tarefa termina sem interrupção com chance $e^{-\lambda H}$. O tempo gasto em cada tentativa é o menor entre $H$ e a hora da interrupção, com média $(1 - e^{-\lambda H})/\lambda$. Se foi interrompida, recomeça: $m = \frac{1-e^{-\lambda H}}{\lambda} + (1-e^{-\lambda H})\,m$. Isole $m$: $m\,e^{-\lambda H} = \frac{1-e^{-\lambda H}}{\lambda}$, e multiplique por $e^{\lambda H}$. O custo relativo é $s\,m/H$.
:::

Com preço de 30% do normal:

| Interrupções esperadas durante a tarefa | Custo final, em relação ao normal |
|---|---|
| 0,1 | 32% |
| 0,5 | 39% |
| 1 | 52% |
| 2 | 96% |
| 3 | 191% |

Um desconto de 70% desaparece quando a tarefa é interrompida duas vezes, em média. O remédio é salvar o andamento. Uma tarefa de dez horas, com uma interrupção esperada a cada dez, custa 52% sem salvar e 32% salvando de hora em hora, antes de contar o tempo de salvar. **O desconto pertence a quem preparou o sistema para ser interrompido.** Sem esse trabalho, ele é uma aposta. É por isso que reduzir taxa e mudar arquitetura nem sempre são assuntos separados.

## Linha 4: a letra miúda transforma informação em dinheiro
"O prometido é cobrado mesmo sem uso." Essa frase dá um preço para a ignorância. Volte à decisão de Luzia. Um sistema que usa 200 talvez saia em seis meses. Prometer 600 custa 5.040 no ano em qualquer caso. Prometer 400 custa 4.560 se ele sair e 5.760 se ficar.

Qual é a chance de saída que torna as duas iguais? Seja $p$ essa chance: $4.560\,p + 5.760\,(1-p) = 5.040$, e $p = 0{,}6$. Abaixo de 60%, prometa 600. Acima, prometa 400. Ninguém precisa saber a chance exata. Precisa saber **de que lado de 60% ela está**, e essa é uma conversa de cinco minutos com quem cuida do sistema.

Quanto vale perguntar? Se alguém soubesse hoje a resposta, escolheria 4.560 ou 5.040, conforme o caso. Com chance de 60%, a média seria $0{,}6 \times 4.560 + 0{,}4 \times 5.040 = 4.752$. A melhor escolha sem saber custa 5.040. A diferença, **288 por ano, é o máximo que vale pagar pela resposta**, em tempo de gente ou em espera. Agora se entende por que "esperar seis meses" perde nos dois futuros: ela compra a informação por mais do que ela vale.

Isso dá uma regra para comitês. Antes de adiar uma decisão "para ter mais dados", calcule quanto os dados podem mudar o resultado. Se for menos do que o custo de esperar, decida hoje.

## Linhas 5 e 6: a fila das cinco ações
As duas ordens da folha são um caso de uma fila maior. O critério não é o tamanho da economia. É a relação entre o que se arrisca e o que já se sabe.

| Ordem | Ação | O que precisa saber | Se der errado |
|---|---|---|---|
| 1 | desligar o que não tem uso nem dono | se alguém reclama | religa em minutos |
| 2 | prometer o piso certo | o que vai viver mais que $(1-d)T$ | paga pelo vazio até o fim |
| 3 | ajustar o tamanho | picos, memória, falha | volta ao tamanho antigo |
| 4 | trocar o tipo | desempenho por unidade de trabalho | volta, com esforço |
| 5 | redesenhar | se o sistema vai existir em dois anos | meses de trabalho |

O passo 2 aparece antes do 3, e isso parece contrariar o título da primeira passada. Não contraria. O que vem antes do ajuste é a promessa **do piso**, a parte que o ajuste não alcança. A promessa do resto vem depois. A ordem vale por fatia, e não por conta inteira.

Dois casos invertem a fila. Se há uma migração aprovada, com data e dinheiro, o passo 5 já aconteceu no papel, e os passos 3 e 4 no sistema antigo podem não se pagar. E, se o serviço está caindo, nenhum deles vem primeiro.

## Trocar pede uma conta por trabalho, e não por hora
Suponha uma máquina antiga a 1,00 por hora, que atende mil pedidos por segundo, e uma nova a 0,90, que atende 1.200. Pela tabela de preços, a nova é 10% mais barata. Por trabalho feito:

| | Preço por hora | Pedidos por segundo | Preço por mil |
|---|---|---|---|
| antiga | 1,00 | 1.000 | 1,00 |
| nova | 0,90 | 1.200 | 0,75 |

A economia é de 25%. O caso contrário existe: uma máquina 20% mais barata e 30% mais lenta sai mais cara. São números inventados, e a lição é que **a tabela de preços não contém a resposta**. Ela só aparece quando se mede o seu programa nas duas. Uma hora de teste de cada lado costuma resolver.

A troca é a eficiência alocativa de Farrell na prática, e tem uma ligação com a linha 4: uma promessa presa a um tipo de máquina transforma toda geração nova em um problema. Ao assinar, pergunte o que acontece se você mudar de tipo no meio.

## Pagar por pedido ou pagar pela máquina ligada
A troca mais comum hoje é outra: sair de uma máquina que fica ligada e passar para um serviço que cobra por uso. Zero pedidos, zero conta. Quando compensa?

Seja $M$ o custo mensal da máquina e $c$ o preço por mil pedidos no outro serviço. Os dois empatam em $M/c$ milhares de pedidos por mês. Com números inventados, uma máquina de 100 e um serviço a 0,25 por mil empatam em 400 mil pedidos. Abaixo disso, pague por pedido. Acima, fique com a máquina.

A conta tem três armadilhas. **O crescimento cruza a linha sem avisar**: um serviço que nasce com 100 mil pedidos e dobra a cada semestre passa do ponto em um ano. Anote o ponto de empate e a data em que a previsão o alcança. **O padrão importa mais do que o total**: 400 mil pedidos espalhados pelo mês cabem em uma máquina, e os mesmos 400 mil em duas horas, não. E **o trabalho da equipe mudou de lugar**: quem deixou de cuidar da máquina passou a cuidar de limites, filas e tempos de espera do serviço.

A máquina também tem uma folga que o outro serviço não cobra e não oferece. Ligada e paga, ela aceita uma tarefa a mais de graça.

## Até onde ir: o último corte que vale a pena
Dá para otimizar para sempre. Sempre existe mais um disco, mais uma versão antiga, mais um servidor 5% grande demais. A fila precisa de um ponto de parada, e ele sai de quatro números: a economia por mês $s$, a parte que costuma se realizar $r$, os meses de vida que restam ao sistema $h$ e o esforço $e$, em dinheiro. A ação vale enquanto $r\,s\,h > e$.

O número que mais se esquece é $h$. Um ajuste que poupa 50 por mês, com realização de 60%, em um sistema que morre em oito meses, vale $0{,}6 \times 50 \times 8 = 240$. Se custa um dia de duas pessoas, já não compensa. O mesmo ajuste em um sistema que vai viver cinco anos vale 1.800.

Existe ainda um custo que nenhuma linha da ficha mostra: o que essas pessoas deixaram de fazer. Um time que passou o trimestre economizando 3% pode ter adiado o recurso que traria clientes. Quando a lista chega às ações pequenas, a pergunta deixa de ser "isto se paga?" e vira "isto é o melhor uso desta semana?". Parar com sobra conhecida e escrita é uma decisão respeitável. Vale mais do que perseguir zero desperdício, que não existe.

## A mesma fila serve para licenças de programa
Boa parte da conta de tecnologia nem é de máquina. É de assinatura por pessoa. As três saídas continuam valendo, com outros nomes.

| Saída | Em servidores | Em assinaturas |
|---|---|---|
| uso | desligar o que ninguém chama | recolher a licença de quem não entra há 90 dias |
| troca | outro tipo de máquina | plano mais simples para quem só lê |
| taxa | promessa por um ano | desconto na renovação, por volume |

A armadilha da ordem é a mesma. Quem renova por três anos antes de recolher as licenças paradas paga pelo vazio com desconto. E aparece um cuidado que o servidor não pedia: a lista de quem não entra há 90 dias é uma lista de **pessoas**. Pode incluir alguém em licença-maternidade, afastado por doença ou em férias. Pergunte à equipe, em vez de cortar pela lista, e não a use para avaliar ninguém. As métricas próprias desse mercado estão em [aula:saas].

## A mesma ordem, antes de assinar: um contrato público brasileiro
A regra "primeiro o uso, depois o preço" vale também para quem ainda não gastou nada. Em 2023 e 2024, o Tribunal de Contas da União acompanhou uma compra conjunta de nuvem e apontou a falta de memória de cálculo das quantidades. Ao refazer a conta, um dos órgãos reduziu a sua parte de 164 para 84 milhões de reais [@tcu2024].

Negociar 10% de desconto sobre os 164 pareceria uma vitória, e valeria 16 milhões. Rever a quantidade tirou 80. A proporção é a da Andorinha, em outra escala. A ressalva também: orçamento é teto, e não se sabe quanto teria sido gasto. Para quem trabalha com licitação, a consequência é concreta: a planilha de quantidades merece mais horas do que a pesquisa de preços. O enquadramento legal é assunto para a área de contratações, e não para esta aula.

## Como pedir a redução a quem cuida do sistema
O relatório chega ao time com uma lista: "37 máquinas superdimensionadas, economia de 400". Quase sempre, a resposta é silêncio. O pedido tem três defeitos. Acusa, não traz o risco e não oferece saída. Compare com este, inventado:

"Dalva, a sua equipe conhece o motivo de cada tamanho, e eu não. Separei as cinco máquinas com maior sobra aparente. De quais eu não devo encostar, e por quê? Para as outras, proponho um degrau de 15% em uma, na terça, com volta em vinte minutos. Eu acompanho com vocês. A economia aparece no painel com o nome do time."

O pedido começa pelo que a outra pessoa sabe. Reduz 37 a cinco. Divide o risco, no gesto de acompanhar. E devolve o crédito. O "por quê" das máquinas intocáveis vira documentação, e no próximo trimestre ninguém pergunta de novo.

Se a resposta for "não temos tempo", trate como informação verdadeira. A escolha volta para quem decide prioridades: tirar algo da agenda, ou aceitar a sobra por escrito.

## A ficha de uma economia proposta
Preenchida para o ajuste da Andorinha. Cabe em meia página e viaja com o pedido.

| Campo | Preenchido |
|---|---|
| Ação e tipo | reduzir servidores de 1.000 para 600; uso |
| O que continua igual para quem usa | resposta em até 300 ms no pico; aguenta perder uma máquina |
| Medido como | processador e memória, 60 dias, de minuto em minuto, com a última promoção |
| O que não foi medido | fechamento de ano |
| Economia planejada, sobre o que restar | 400 por mês, antes do desconto |
| Quanto se realizou nas últimas três | 60% do planejado |
| Economia esperada | 240 por mês |
| Esforço | três semanas de duas pessoas |
| Como desfazer, em quanto tempo | voltar ao tamanho anterior, 20 minutos |
| Quem sente se der errado, e quem decidiu | motoristas no aplicativo; Dalva |
| Quando olhar de novo | 30 dias depois, com quantidade e fatura |

O campo do realizado é o que mais muda a conversa, e o próximo trecho explica por quê. Se a sua empresa não tem esse número, o primeiro trabalho é produzi-lo.

# quebre
## Depois de multiplicar certo, ainda falta descontar a realidade
Kenji corrigiu o slide de 70% para 58%. O número agora está bem calculado. Vai acontecer? A pesquisa sobre economia de energia tem uma resposta desconfortável, porque lá alguém mediu.

Nos Estados Unidos, um programa público reforma casas de famílias de baixa renda para gastar menos energia. Engenheiras e engenheiros calculam a economia antes. Meredith Fowlie, Michael Greenstone e Catherine Wolfram acompanharam cerca de 30 mil famílias de Michigan, com sorteio de quem receberia incentivo para participar. A economia projetada passou do triplo da que aconteceu [@fowlie2018]. Em dinheiro, os modelos previam mais de 9 mil dólares por casa ao longo da vida das melhorias. Vieram uns 2.400, para um custo de 4.580 [@jpal].

Não foi azar de um lugar. Um estudo de Illinois encontrou 51% do projetado e reuniu outros: 38% em Michigan, 58% em Wisconsin, 73% em Massachusetts [@christensen2023, p. 2]. E decompôs a diferença. Até 41% vinha de modelos otimistas. Outros 43% variavam com a **qualidade de quem executou**. O rebote explicava 6%.

Uma parte da distância pode ser também efeito de escolha, que a próxima seção explica. A nuvem não é uma casa. O paralelo está no mecanismo: a economia é calculada por um modelo, antes, por alguém que não vai medir depois. Traduza as três causas.

| Na reforma | Na nuvem, por analogia desta aula |
|---|---|
| o modelo superestimava o isolamento da parede | a ferramenta recomenda o tamanho sem ver a memória |
| a execução variava de equipe para equipe | um time ajusta 30 máquinas, outro ajusta 4 e para |
| as pessoas aqueciam mais | o time usa a folga para rodar outra coisa |

**Prometa o planejado vezes o seu histórico de realização.** Se as últimas ações entregaram 60%, os 400 de Dalva viram 240 na planilha da direção, e os 400 continuam como meta do time. A primeira vez dói. Na segunda, a sua palavra vale mais do que a do colega que promete o dobro.

```svg alt="Quatro barras de economia realizada em relação à projetada: 38%, 51%, 58% e 73%, contra uma linha em 100%" legenda="Cada barra é um programa de reforma de casas nos Estados Unidos. A linha em 100 é o que os modelos prometiam. Nenhum chegou lá. São casas, e não servidores."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">Michigan</text><rect x="20" y="37" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="37" width="114" height="18" rx="4" fill="#6aaeff"/><text x="332" y="52" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">38%</text><text x="20" y="78" font-size="15" text-anchor="start" fill="#e6edf3">Illinois</text><rect x="20" y="85" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="85" width="153" height="18" rx="4" fill="#6aaeff"/><text x="332" y="100" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">51%</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">Wisconsin</text><rect x="20" y="133" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="133" width="174" height="18" rx="4" fill="#6aaeff"/><text x="332" y="148" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">58%</text><text x="20" y="174" font-size="15" text-anchor="start" fill="#e6edf3">Massachusetts</text><rect x="20" y="181" width="300" height="18" rx="4" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="181" width="219" height="18" rx="4" fill="#6aaeff"/><text x="332" y="196" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">73%</text><path d="M320 14V222" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="318" y="240" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">prometido: 100%</text></svg>
```

## A lista das maiores economias decepciona mesmo sem otimismo
Suponha uma ferramenta honesta. Ela erra para cima e para baixo na mesma medida, sem viés nenhum. Você pega a lista de recomendações, ordena pela economia e começa pelas maiores. Ainda assim, o resultado virá menor do que o previsto. James Smith e Robert Winkler deram nome ao fenômeno: a **maldição de quem otimiza**. A decepção não vem da estimativa. Vem da escolha [@smith2006].

O mecanismo cabe em uma frase. Quem está no topo da lista está ali, em parte, porque a estimativa errou para cima.

Veja o tamanho. Imagine máquinas que poupariam, todas, exatamente 100, e uma ferramenta cujo erro tem desvio de 40. O topo da lista mostrará:

| Máquinas na lista | Economia que a primeira promete, em média | Economia verdadeira |
|---|---|---|
| 5 | 147 | 100 |
| 10 | 162 | 100 |
| 20 | 175 | 100 |
| 50 | 190 | 100 |

Quanto maior a lista, maior a decepção, com a mesma ferramenta. Uma empresa com cinquenta candidatas e uma com cinco chegarão a conclusões opostas sobre a qualidade dela.

Smith e Winkler recomendam corrigir a estimativa antes de ordenar, com um ceticismo disciplinado: puxe cada número para a média do grupo, e puxe mais quando a estimativa for mais incerta. Em uma versão simples, desta aula:

$$ \text{corrigida} = \text{média} + k\,(\text{estimada} - \text{média}), \qquad k = \frac{\text{variação verdadeira}}{\text{variação verdadeira} + \text{variação do erro}} $$

As variações são variâncias. Se as economias verdadeiras têm desvio 30 e o erro tem desvio 40, então $k = 900/(900+1.600) = 0{,}36$. Uma recomendação de 175, em um grupo de média 100, vira $100 + 0{,}36 \times 75 = 127$. É essa que vai para o plano.

Se você não conhece as variações, há um atalho que usa o que já foi feito: a taxa de realização das ações anteriores, **medida nas que estavam no topo**. Ela já contém a maldição, o otimismo e a execução, os três juntos.

## Uma economia de 25% que era da regra de cobrança
Uma dissertação da UnB propôs um sistema que liga e desliga máquinas conforme a previsão da carga. O resumo anuncia: tempo de resposta até 70% menor e custo cerca de 25% menor do que o mecanismo comum da nuvem [@cavalcante2020]. As tabelas contam uma história mais interessante [@cavalcante2020, p. 73].

| Experimento | Cobrança por **minuto**: comum | proposto | Cobrança por **hora**: comum | proposto |
|---|---|---|---|---|
| 1 | 51 | 55 | 240 | 120 |
| 2 | 91 | 137 | 360 | 300 |
| 3 | 170 | 256 | 420 | 300 |

Medido em minutos de máquina, o sistema novo **usou mais** nos três experimentos, até 51% mais. Na cobrança por hora cheia, custou menos nos três. Como? O mecanismo comum ligava e desligava máquinas depressa, e cada uma pagava a hora inteira por poucos minutos. O proposto mantinha as máquinas ligadas por mais tempo e aproveitava as horas já pagas. O autor diz isso com clareza e avisa que uma mudança na regra de cobrança exigiria adaptar a solução.

O caso prova uma coisa que a teoria só sugere: **uso e taxa não são dois botões independentes**. A regra de cobrança decide qual comportamento é econômico. Quando ela muda, a otimização de ontem vira o desperdício de hoje. Por isso, anote ao lado de cada ajuste a regra que o justificava. E leia a tabela, e não só o resumo.

## Processador baixo, no meio de uma queda
Em 4 de janeiro de 2021, o serviço de mensagens Slack ficou fora do ar no primeiro dia útil do ano. O relato público da engenharia da empresa traz um detalhe precioso para esta aula. Um problema de rede fez os programas dos servidores web esperarem mais pelas respostas. Quem espera não calcula, e o uso de processador **caiu**. O sistema automático leu a queda como sobra e começou a **desligar servidores** [@slack2021].

Logo depois, outro indicador, o de trabalhadores ocupados, subiu e pediu mais máquinas. A empresa tentou acrescentar 1.200 servidores em catorze minutos e esbarrou em outros limites. A redução automática não causou a queda: ela veio da rede do fornecedor, saturada na volta das férias. Piorou um dia que já era ruim, inclusive porque derrubou máquinas em que as pessoas investigavam o problema.

A frase para guardar: **processador baixo significa que a máquina não está calculando. Não significa que ninguém precisa dela.** Antes de reduzir por ocupação, ponha ao lado uma medida do que ela entrega: tempo de resposta, fila, trabalhadores ocupados. O relato é da própria empresa, que tem interesse em como a história é contada, e ainda assim expõe erros de configuração dela.

## A lista ordenada pela melhor razão põe a pior em primeiro
Toda planilha de otimização tem uma coluna que divide: economia por hora de esforço, porcentagem de redução, retorno sobre o investimento. Ordena-se por ela e começa-se de cima. Simon Taylor mostrou que uma versão famosa desse gesto está errada.

Governos ordenam ações contra emissões por **custo por tonelada evitada**. Quando a ação custa dinheiro, funciona: menor custo por tonelada é melhor. Quando a ação **dá lucro**, a razão enlouquece. Suponha duas ações de FinOps que economizam, cada uma, 100 por mês. A primeira evita 10 quilos de carbono, e a segunda, 100. O "custo por quilo" da primeira é −10, e o da segunda, −1. O menor número vence, e a lista põe em primeiro a ação que evita **dez vezes menos**. Taylor prova que nenhuma outra fórmula de nota única conserta isso para ações lucrativas, e propõe comparar pelos dois critérios sem fundi-los [@taylor2012].

A versão cotidiana é a porcentagem. "Reduzimos 90% do custo de testes" ganha de "reduzimos 15% do banco". Se testes custam 20 e o banco 900, a primeira vale 18 e a segunda, 135. **Ordene pelo valor que sobra depois do esforço, e mostre os outros critérios em colunas separadas.** Uma ação que perde em tudo para outra sai da lista. Entre as que restam, a escolha é de pessoas.

## A medicina também tenta parar de fazer o que não serve
Desligar o que não ajuda tem um parente bem estudado. Hospitais tentam há anos abandonar exames e remédios de pouco valor, e a área ganhou o nome de **desimplementação**. Ela tem dois achados que servem a quem quer reduzir servidores.

O primeiro é sobre como se consegue. Uma revisão de onze ensaios sorteados, sobre prescrição inadequada em hospitais, encontrou sete com resultado positivo. O recurso mais comum e mais eficaz foi o **aviso no momento da decisão**: na hora de prescrever, a tela lembra. Reuniões e materiais educativos tiveram resultado variado. A relutância em aceitar a recomendação apareceu entre as barreiras [@dunsmore2023]. A tradução é direta, ainda que por analogia: a sugestão de um tamanho menor rende mais na tela em que a pessoa escolhe a máquina do que em uma palestra de conscientização. O assunto continua em [aula:custocodigo].

O segundo é um aviso sobre o relatório. Outra revisão examinou 227 ensaios desse tipo. Só 8% informavam quanto custou o esforço de abandonar a prática. Só 19% informavam o efeito no gasto; entre esses, ele caiu em 63%, ficou igual em 33% e subiu em 5% [@falkenbach2023]. Mesmo onde se sorteia e se mede com cuidado, o custo de parar costuma ficar fora da conta. No seu relatório de economia, em que linha está o tempo das pessoas que reduziram?

Há uma diferença que pesa a favor da nuvem. Um remédio suspenso pode fazer falta a alguém de um jeito que não se desfaz. Um servidor religa.

## O desconto que cria uso para se justificar
A primeira passada avisou que a promessa vazia é cobrada. Existe um segundo efeito, mais discreto. Com a promessa assinada, usar mais parece grátis. A autoridade britânica de concorrência registrou, em 2025, o que uma pesquisa qualitativa ouviu de clientes: empresas que usavam certos serviços de nuvem sem necessidade do negócio, **só para cumprir a meta de gasto**, e outras que migravam mais sistemas do que precisariam pelo mesmo motivo [@cmacsa, p. 3]. São relatos de alguns clientes, e o documento não diz quantos.

O indicador de aproveitamento da promessa chega a 100% e fica verde. Ele não distingue uso que serve de uso que enche. A pergunta que distingue é: "se esta promessa vencesse amanhã, eu ligaria isto de novo?".

## O caso em que a máquina ajusta melhor do que as pessoas
Os exemplos anteriores podem dar a impressão de que ajustar tamanho é perigoso. O maior caso publicado diz o contrário. O Google descreveu em 2020 um sistema que define sozinho os limites de processador e memória de cada tarefa. Tarefas ajustadas por ele tinham, em média, 23% de folga, contra 46% das ajustadas à mão. E o número de tarefas gravemente atingidas por falta de memória caiu dez vezes [@rzadca2020]. **Menos folga e menos falha, ao mesmo tempo.**

Como? Pessoas pedem folga uma vez, com medo, e nunca mais olham. O sistema olha o tempo todo. Leia também o que o próprio texto avisa. Conseguir a adoção deu trabalho: foi preciso mostrar as recomendações antes de aplicá-las, migrar algumas categorias automaticamente e deixar times usarem regras próprias. A comparação principal é entre tarefas que usavam o sistema e tarefas que não usavam, e quem não usa pode ser diferente. E os autores trabalham na empresa que descrevem.

As condições importam mais do que os números. Há medição fina, há como desfazer em segundos, e há milhares de tarefas, de modo que um erro em uma não é notícia. Um sistema único, com medição de cinco minutos e um banco de dados que leva uma hora para reiniciar, não tem nenhuma das três.

## Quem paga pela economia
**Quem espera.** Uma resposta que vai de 100 para 270 milissegundos não aparece na fatura. Aparece para quem tem celular antigo e internet ruim, que já esperava mais do que os outros.

**Quem está de plantão.** Sem folga, um problema que se absorvia sozinho vira um telefonema. Conte as chamadas antes e depois do ajuste, e trate um aumento como custo.

**Quem fica com o contrato.** A pessoa que assinou três anos muda de emprego no segundo. O desconto entra no currículo dela, e a promessa vazia, no orçamento de quem ficou. Registre as premissas com a assinatura.

**Quem não tem como negociar.** O desconto por volume favorece quem já é grande. Uma cooperativa pequena paga a tabela cheia, e para ela reduzir uso é quase a única alavanca. Boa parte dos conselhos sobre taxa foi escrita para outro tamanho de empresa.

## Quando não usar esta fila
- **O serviço está instável.** Primeiro ele precisa funcionar. Reduzir tamanho em um sistema que cai mistura duas causas e atrasa as duas soluções.
- **A economia inteira cabe em um dia de trabalho.** Desligue o que está sem dono e pare aí.
- **O sistema acaba em poucos meses.** Não ajuste, não prometa e não troque. Marque a data de desligar.
- **Ninguém mede o que o serviço entrega.** Sem isso você não saberá se otimizou ou se cortou. Meça por duas semanas antes.

# agora
## Um plano de quatro semanas
| Semana | O que fazer | O que mostrar no fim |
|---|---|---|
| 1 | listar o que não tem dono nem uso; avisar; desligar sem apagar | quantos reclamaram, e de quê |
| 2 | achar o piso: o que vai viver mais que $(1-d)T$, com o nome de quem confirma | uma lista curta, com datas de fim de vida |
| 3 | levar o piso a quem negocia; escolher cinco máquinas para o primeiro degrau | proposta com custo do prazo inteiro |
| 4 | dar o primeiro degrau em uma; medir resposta e quantidade; escrever a ficha | planejado e realizado, lado a lado |

Na quinta semana, você terá o número mais valioso da lista: a sua própria taxa de realização. Com um caso só, ela é um palpite. Com dez, é um argumento.

**Desligar sem apagar** é o detalhe que torna a semana 1 segura. Pare a máquina, guarde o disco, espere trinta dias. O disco parado continua custando um pouco, e é o preço do arrependimento.

## A planilha de sobras
Ela troca a coluna que engana por uma que se multiplica. Cinco ações da Andorinha, com números inventados, na ordem em que serão feitas:

| Ação | Tipo | O que sobra | Conta depois | Prazo para desfazer |
|---|---|---|---|---|
| desligar o que não tem dono | uso | 0,95 | 950 | minutos |
| ajustar tamanhos | uso | 0,80 | 760 | vinte minutos |
| desligar testes à noite | uso | 0,90 | 684 | minutos |
| trocar a geração das máquinas | troca | 0,92 | 629 | dias |
| prometer o que restou de certo | taxa | 0,85 | 535 | um ano |

Quem somasse as porcentagens anunciaria 58%: 5, 20, 10, 8 e 15. A conta caiu 46,5%. A última coluna faz o trabalho da ordem: quanto mais para baixo, mais difícil voltar atrás. A sobra do contrato é 0,85, e não 0,70, porque o desconto de 30% incide só sobre metade do que restou, a parte certa.

Acrescente uma coluna quando a ação terminar: **a sobra medida**. Ela costuma ficar mais perto de 1 do que a planejada. A diferença entre as duas colunas, acumulada por um ano, é a sua taxa de realização.

## A reunião em que Kenji e Dalva param de disputar
O diálogo é inventado.

**Kenji:** "O fornecedor segura os 30% até sexta."
**Dalva:** "Até sexta eu não tenho os 600 prontos."
**Rogério:** "Não precisam estar prontos. Precisam ser certos. Quais, Dalva, ainda existem daqui a nove meses, aconteça o que acontecer?"
**Dalva:** "O banco, o rastreamento e a emissão de notas. Dá 480. Os outros 120 eu acredito, mas não juro."
**Kenji:** "Então assino 480 na sexta. E os 120?"
**Rogério:** "São 36 por mês de desconto que deixamos na mesa se ela estiver certa, e um ano de promessa vazia se estiver errada. Voltamos aos 120 em sessenta dias."
**Luzia:** "E o que eu digo à diretoria?"
**Rogério:** "Que a conta cai em duas etapas. A primeira tem data. A segunda tem faixa."

Repare na pergunta que destravou: "o que ainda existe daqui a nove meses?". Ela é a regra do $(1-d)T$ em português, com o 8,4 arredondado. Repare também que a certeza de Dalva não era uma só. Havia 480 sem dúvida e 120 com dúvida, e a planilha dizia 600.

Os 36 por mês são 30% de 120, ou 432 no ano. É esse o preço da dúvida, e vale comparar com o que se perderia se os 120 sumissem em três meses. O exercício 2 faz essa conta.

## Se você é a equipe inteira
Muita gente lê esta aula sem ter Kenji, Rogério nem Luzia. Uma pessoa cuida do sistema, da conta e do contrato, entre outras coisas. A fila encolhe para três gestos, uma vez por trimestre.

1. **Desligue o que você não reconhece.** Pare, anote, espere trinta dias.
2. **Pergunte o que ainda existirá daqui a nove meses.** Se a resposta for "quase tudo" e a conta doer, assine um ano sobre metade. Metade é um chute prudente, e não uma fórmula.
3. **Diminua uma máquina, a que menos assusta.** Olhe por uma semana.

Deixe o resto. Com uma conta pequena, a sua hora vale mais do que a sobra. O erro mais caro nesse tamanho não é o servidor grande demais: é o contrato de três anos assinado em um dia de susto com a fatura.

## Exercícios, do balcão à banca
::: exercicio 1. Uso, taxa, troca ou corte?
Classifique e diga o que falta perguntar. (a) Passar os testes para máquinas que podem ser retomadas. (b) Reduzir a guarda de registros de 90 para 30 dias. (c) Renegociar o contrato de suporte. (d) Mudar relatórios da tarde para a madrugada, na mesma máquina, e desligar a segunda.
:::
::: solucao
(a) Troca: o mesmo tipo de máquina, com outra garantia. Falta saber se o teste recomeça ou continua.
(b) Corte: quem investiga um incidente antigo perde algo. Falta saber quem usa os dias 31 a 90, e se há prazo legal.
(c) Taxa, se o suporte for o mesmo. Se caiu de nível, é corte com nome de desconto.
(d) Uso: o mesmo trabalho com uma máquina a menos. Falta saber se alguém espera o relatório às 17h.
:::

::: exercicio 2. Os 120 de Dalva
O desconto é de 30% por um ano. (a) Quanto se perde no ano por não prometer os 120, se eles ficarem? (b) E quanto se perde por prometê-los, se sumirem no fim do terceiro mês? (c) Com que chance de ficarem vale prometer? (d) Rogério propõe decidir em sessenta dias. Quanto custa essa espera, se os 120 ficarem?
:::
::: solucao
(a) $120 \times 0{,}3 \times 12 = 432$.
(b) Prometidos, custam $120 \times 0{,}7 \times 12 = 1.008$. A preço cheio por três meses, 360. Perdem-se 648.
(c) Prometer ganha 432 com chance $p$ e perde 648 com chance $1-p$. O equilíbrio é $p = 648/(432+648) = 0{,}6$. Acima de 60%, prometa.
(d) Dois meses sem desconto: $2 \times 36 = 72$. É barato, se em sessenta dias a dúvida diminuir de verdade. Se ninguém fizer nada nesse tempo, são 72 jogados fora.
:::

::: exercicio 3. Folga ou sobra?
Três máquinas dividem um serviço, cada uma a 45% de processador no pico. O teto aceitável é 75%. O time quer aguentar a perda de uma. (a) Há sobra? (b) Quanto o tráfego pode crescer sem mexer em nada? (c) Um relatório propõe passar para duas máquinas do mesmo tamanho. O que acontece no dia da falha?
:::
::: solucao
(a) O limite é $0{,}75 \times 2/3 = 50\%$. Há 5 pontos, ou 10% da ocupação permitida.
(b) $50/45 = 1{,}11$: cerca de 11%.
(c) O trabalho total é $3 \times 45 = 135\%$ de uma máquina. Com duas, 67,5% cada. Se uma cai, a outra recebe 135%, mais do que consegue. O serviço para no dia em que a folga ia servir. A economia de um terço é real, e o relatório a mostra sem dizer o que ela comprava.
:::

::: exercicio 4. Prova de que o crédito somado passa do total
Duas ações deixam sobras $a$ e $b$, entre 0 e 1, sobre uma conta $C$. Mostre que a soma das economias declaradas, cada uma medida sobre $C$, sempre supera a economia total, e calcule o excesso.
:::
::: solucao
Declaradas: $C(1-a) + C(1-b)$. Total: $C(1 - ab)$. A diferença é $C(2 - a - b - 1 + ab) = C(1-a)(1-b)$, que é positiva quando as duas ações economizam algo.
O excesso é o produto das duas economias. Com 40% e 30%, é 12% de $C$: exatamente a distância entre os 70% do slide e os 58% verdadeiros. Ele cresce quando as duas ações são grandes, e é pequeno quando uma delas é modesta. Por isso o erro passa despercebido por anos e aparece no ano da grande meta.
:::

::: exercicio 5. A máquina barata que recomeça
Um processamento leva 6 horas. A máquina que pode ser retomada custa 25% do preço normal, e há em média uma interrupção a cada 4 horas. (a) Vale sem salvar o andamento? (b) E salvando a cada hora, com 5% de tempo a mais para salvar? (c) Se o resultado precisa sair até as 8h, o que muda?
:::
::: solucao
(a) $\lambda H = 1{,}5$. O fator é $(e^{1{,}5} - 1)/1{,}5 = 2{,}32$, e o custo é $0{,}25 \times 2{,}32 = 58\%$ do normal. Vale, em média.
(b) Cada trecho tem $\lambda c = 0{,}25$, com fator $(e^{0{,}25}-1)/0{,}25 = 1{,}136$. O custo é $0{,}25 \times 1{,}136 \times 1{,}05 = 30\%$.
(c) A média deixa de ser a medida certa. Sem salvar, a tarefa leva em média quase 14 horas, e às vezes muito mais. Salvando, perto de 7. Com prazo, salve o andamento e deixe uma máquina normal pronta para assumir a partir de certa hora. O preço dessa reserva entra na conta.
:::

## Uma questão de qualificação: a rede de laboratórios Umbu
::: exercicio 6. Quatro vantagens e um prazo
A rede fictícia Umbu faz exames em doze cidades. Os dados são inventados e se contradizem de propósito.

- A conta de nuvem é de 200 mil por mês: 120 mil em servidores, 50 mil em bancos de dados, 30 mil em guarda de arquivos. Tudo a preço cheio.
- Uma ferramenta aponta 45% de sobra nos servidores, ou 54 mil. Ela usou processador médio de 14 dias. A memória não é monitorada.
- No ano passado, a equipe previu 20 mil por mês de economia e mediu 9 mil. Duas quedas aconteceram nas semanas seguintes à redução.
- O fornecedor oferece 35% de desconto por três anos sobre 120 mil, válido por dez dias. A oferta de um ano, a 25%, não tem prazo.
- Uma migração para uma plataforma gerenciada tiraria 30% dos servidores em nove meses. Foi aprovada pelo comitê técnico. O dinheiro dela não está no orçamento.
- A diretora de sustentabilidade quer anunciar o desconto como redução de emissões.
- O diretor financeiro pediu 25% a menos até dezembro.

Escreva a recomendação em uma página: o que assinar, o que reduzir e em que ordem, quanto prometer ao diretor financeiro, e o que recusar.
:::
::: solucao
**Quanto a redução deve render.** A equipe realizou 45% do previsto. Os 54 mil viram perto de 24 mil. E há uma dúvida maior: sem memória, com média de catorze dias, a lista serve para escolher por onde começar.

**O que vive o bastante.** Para um ano a 25%, a fatia precisa viver $(1-0{,}25) \times 12 = 9$ meses. Para três anos a 35%, $0{,}65 \times 36 = 23{,}4$ meses. Se toda a sobra apontada sair, restam 66 mil. Se depois a migração levar 30% disso, restam 46 mil. Esse é o piso no pior caso.

**Resposta defensável A: cautela.** Assinar um ano sobre 46 mil. Economia: 11,5 mil por mês, já na próxima fatura. Os 20 mil seguintes podem sumir em nove meses, exatamente o ponto em que prometer ou não dá no mesmo. Sem dinheiro para a migração, esperar pela decisão do orçamento é razoável.

**Resposta defensável B: a migração não vai acontecer no prazo.** Projeto aprovado sem verba costuma atrasar. Assinar um ano sobre 66 mil: 16,5 mil por mês. Quem defende B precisa dizer por escrito o que o faria se arrepender.

**A oferta de dez dias.** Três anos sobre 120 mil custam 78 mil por mês. Se o uso cair a 46 mil, a rede pagará 32 mil por mês a mais do que a preço cheio. O prazo curto é uma técnica de venda. Vale pedir por escrito a mesma taxa para um valor menor.

**O que prometer ao diretor financeiro.** Ele pediu 25%, ou 50 mil. O que se sustenta: 11,5 mil certos do contrato, mais algo perto de 24 mil do ajuste, chegando aos poucos. As duas parcelas não se sobrepõem, porque o contrato cobre só o piso. São cerca de 35 mil, ou 18%, até dezembro, com faixa de 12% a 25%. Bancos de dados e arquivos são 80 mil que ninguém olhou, e podem fechar a diferença. Diga isso, e não 25%.

**O que recusar.** Chamar o desconto de redução de emissões: nenhuma máquina foi desligada. A redução de uso pode ser anunciada, depois de medida.

**As quedas do ano passado.** Vieram depois da redução, e isso não prova que vieram dela. Investigar custa pouco e muda o tamanho do primeiro degrau. Exames têm pacientes esperando. Nada de primeiro degrau no sistema que libera resultado.

| Critério | Pontos |
|---|---|
| aplica a taxa de realização aos 54 mil | 2 |
| encontra o piso e o liga ao prazo de cada oferta | 2 |
| recusa os três anos sobre 120 mil, com conta | 1 |
| nota a memória ausente e a janela curta | 1 |
| promete menos de 25%, com faixa e motivo | 1 |
| separa desconto de emissão | 1 |
| trata as quedas como pergunta, e protege o sistema crítico | 1 |
| aponta os 80 mil fora da lista | 1 |

Perde pontos quem soma 45% e 35%, quem assina para não perder o prazo e quem ignora a migração sem dizer.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que fração da economia recomendada por uma ferramenta de ajuste de tamanho aparece na fatura seis meses depois?

**Método.** Com autorização de duas ou três empresas, colete todas as recomendações de um mês. Registre a economia prevista de cada uma **antes** de qualquer ação. Sorteie metade para agir já e metade para esperar três meses. Compare gasto e quantidade por serviço nos dois grupos.

**Medida.** A razão entre realizado e previsto, com a distribuição inteira, e não só a média. Anote também o motivo de cada recomendação recusada: é o dado que ninguém publica.

**Ameaças à validade.** Quem espera pode agir por conta própria. Serviços crescem durante o estudo, e por isso se mede por unidade de trabalho. As empresas que aceitam participar tendem a ser as organizadas. E recomendações do mesmo sistema não são independentes: sorteie por sistema, e não por máquina.

**Ética.** Nenhum serviço de saúde, pagamento ou emergência entra no sorteio. Quem cuida do sistema pode recusar sem justificar à chefia.

# lembrar
## O debate: comece pelo preço ou pelo uso?
::: debate A favor de começar pelo preço
Um contrato leva dias e atinge a conta inteira. Reduzir uso depende de dezenas de pessoas ocupadas e entrega metade do prometido. Cada mês sem desconto sobre o que certamente fica é dinheiro perdido, e a conta desta aula confirma: $F\,d\,\tau$ é sempre positivo. Quem insiste em "arrumar a casa antes" costuma ficar anos sem arrumar e sem desconto.
:::

::: debate A favor de começar pelo uso
O desconto acalma. Depois dele, a fatura cai, a pressão some, e a sobra fica protegida por contrato. O uso é a única parte que baixa a conta e as emissões, e a única que ensina algo sobre os sistemas. Quem começa pelo preço raramente volta.
:::

A posição desta aula: os dois lados defendem a sua fatia. **O piso pertence ao primeiro argumento e o resto pertence ao segundo.** O erro comum é tratar a conta como um bloco. E o aviso do segundo lado merece uma providência: assine o piso no mesmo documento em que a redução do resto ganha dono e data.

## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Economias em sequência se multiplicam | aritmética |
| Prometer o piso já ganha de esperar | provado, se o piso for mesmo piso |
| Prometer tudo ganha se o ajuste demorar mais que $(1-d)T$ | provado, sem contar crescimento nem troca de preço |
| Máquina menor responde mais devagar | provado no modelo de uma fila; no seu sistema, meça |
| A economia realizada fica abaixo da projetada | medido em casas, em vários programas; em nuvem, por analogia |
| Desconto aumenta o uso | provável; estimativas para o mercado variam de 0,5 a 1,2 |
| Ajuste automático reduz folga e falha | relato de uma empresa muito grande |
| Existe um percentual típico de economia | não encontramos medida independente nesta busca |

A última linha pede atenção. Relatórios de fornecedores e consultorias falam em 20%, 30%, 40%. Quem publica vende o serviço de achar a sobra, e o número costuma ser o previsto.

## O que ainda está em aberto
::: aberto Quanto da economia recomendada se realiza?
**Por que está aberto.** Na energia, foram necessários programas com milhares de casas e décadas de suspeita até medir a distância entre projetado e realizado [@fowlie2018; @christensen2023]. Em nuvem, não encontramos estudo equivalente nesta busca.
**Como investigar.** O projeto da seção anterior.
**O que mudaria a conclusão.** Se a realização for perto de 100%, o desconto que esta aula aplica às promessas é pessimismo, e deve sair.
:::

::: aberto Qual é o rebote dentro de uma empresa?
**Por que está aberto.** As estimativas reunidas em 2026 são de mercado, para grupos de máquinas virtuais, e os próprios autores avisam que não valem para computação em geral [@elasticidade2026, p. 5].
**Como investigar.** Muitos contratos começam em uma data que os times desconhecem. Compare a quantidade usada antes e depois, em times que veem o preço e em times que não veem.
**Ameaça.** O contrato costuma ser assinado quando a empresa já espera crescer.
:::

::: aberto Ordenar ações quando elas interferem umas nas outras
**Por que está aberto.** Taylor resolve o caso de ações independentes e lucrativas, e a sua saída por comparação dupla não dá uma ordem completa [@taylor2012]. Em nuvem, ajustar muda o que vale prometer, e trocar muda o que vale ajustar.
**Como investigar.** Formular a fila como um problema de decisão em etapas, com a incerteza sobre cada economia, e comparar com a fila de cinco passos desta aula em contas reais.
**Ameaça.** O modelo exige probabilidades que as empresas não têm. Teste se a ordem muda quando elas estão erradas.
:::

## O que mudaria a conclusão desta aula
Se os fornecedores passassem a permitir desfazer promessas sem custo, a linha 4 sumiria, e assinar tudo seria o primeiro passo natural. Se o ajuste de tamanho virasse automático e instantâneo, $\tau$ seria quase zero, e o piso já seria o uso. As duas mudanças andam em alguma medida, e em velocidades diferentes conforme o serviço. Confira a letra miúda na data em que for assinar.

## Leve isto para segunda-feira
- **Quando mostrarem uma soma de porcentagens:** "quanto sobra depois das duas?".
- **Quando oferecerem um desconto:** "que parte disto ainda existe daqui a $(1-d)T$ meses?".
- **Quando um relatório disser 'ocioso':** "o que acontece no dia em que a outra cair?".
- **Quando prometerem uma economia:** "quanto se realizou nas últimas três?".
- **Quando pedirem mais tempo para decidir:** "o que vamos saber depois, e quanto isso pode mudar?".

Kenji tinha o desconto certo, e Dalva, a medição certa. Faltava a pergunta que põe os dois na mesma fila: o que fica?
