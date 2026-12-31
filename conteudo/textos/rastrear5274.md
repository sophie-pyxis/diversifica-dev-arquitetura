# ideia
## "Fim a fim" tem duas pontas, e alguém escolheu as duas
A primeira passada sorteou três transações e achou um buraco. O teste funcionou porque havia uma lista escrita antes: aplicativo, pagamentos, fachada, sistema antigo, mensagens. Cinco passos. De onde saiu esse cinco?

A norma pede trilhas do processamento *fim a fim* dos dados e das informações [@cmn4893, art. 3º, § 7º, I]. O texto não diz onde ficam os fins. Uma financeira pode começar no toque do cliente ou no momento em que o pedido chega ao servidor. Pode terminar quando a mensagem sai ou quando a outra instituição confirma. Cada escolha produz uma nota diferente para o mesmo sistema, e nenhuma aparece no relatório.

::: definicao Trilha completa, nesta aula
Dado um caminho esperado, escrito antes, a trilha de uma transação está **completa** quando cada passo tem um registro, cada registro pertence **àquela** transação e a ligação entre dois passos foi gravada por quem conhecia os dois lados.
:::

A definição é nossa e tem três exigências de propósito. A primeira passada examinou a presença, com a T-02, e a identidade, com o registro 881. A terceira é a menos óbvia. Uma ligação pode estar certa por sorte. Quem procurou por valor e horário acertaria metade das vezes no caso do Rui e da Bia, e o acerto não deixaria marca nenhuma que o distinguisse do erro.

Por isso o caminho esperado merece dono, data e assinatura. Ele é a decisão que o teste inteiro toma emprestada.

## Três trabalhos usam a palavra rastrear, e só um deles aceita amostra
Quando a equipe da Umbu disse "já temos rastreamento", falava de uma ferramenta de desempenho. A ferramenta é boa. Ela responde a outra pergunta.

| | Rastreamento de desempenho | Trilha de auditoria | Histórico da mudança |
|---|---|---|---|
| Pergunta | Onde a demora acontece? | O que aconteceu com **esta** transação? | Por que o programa ficou assim? |
| Quem pergunta | Quem opera | Cliente, auditoria, regulador, Justiça | Quem mantém o programa |
| Pode guardar uma parte? | Sim, e costuma ser melhor | Não | Não |
| Vale por quanto tempo? | Dias ou semanas | Anos | A vida do programa |
| Falta de um registro | Ruído | Achado | Dúvida |

O trabalho que tornou o primeiro tipo famoso é um relatório do Google de 2010, sobre um sistema chamado Dapper. Cada pedido ganha um número que viaja com ele pelos serviços, exatamente como a T-01. E, na primeira versão em produção, o sistema guardava em média **um pedido em cada 1.024** [@sigelman2010, p. 7]. Não era economia envergonhada. Em serviços de muito volume, diz o texto, um padrão importante aparece milhares de vezes, e a amostra o mostra [@sigelman2010, p. 7-8].

Transporte a ideia para o dinheiro do Rui. A chance de a transação dele estar guardada seria de uma em mil. O número de rastreio é igual, a tecnologia é igual, e a promessa é oposta. **O rastreamento de desempenho pode esquecer o Rui. A trilha existe para não esquecer.** Antes de aceitar "já temos", pergunte: que fração das transações fica guardada, por quantos dias, e quem pode apagar?

O terceiro trabalho, ligar um programa ao pedido que o criou, é de [aula:rastrearmudanca].

## O parágrafo sétimo pede três coisas, e a mais difícil parece detalhe
Vale abrir o texto [@cmn4893, art. 3º, § 7º]. Os mecanismos devem alcançar **transações e operações** e contemplar, no mínimo, três coisas.

| O que o texto pede | O que ele não diz | Quem decide na casa |
|---|---|---|
| Trilhas do processamento fim a fim, com registros que permitam identificar falhas ou comportamentos atípicos e subsidiar análises | Quais registros, em que passos, com que campos | Arquitetura e segurança |
| Tempo de retenção definido conforme o **tipo** de processamento | Quantos anos | Jurídico e conformidade |
| Guarda segura das trilhas | Que tecnologia | Segurança |

A segunda linha é a que mais se responde errado. "Cinco anos para tudo" não é resposta, porque o texto manda variar por tipo. E "o que couber no disco" também não é. A parte "Linha a linha" monta uma tabela de prazos.

Na primeira linha, repare no final da frase: *subsidiar análises*. Um registro que só uma pessoa consegue ler, em um formato que ela inventou, existe e não subsidia nada. A trilha é escrita para quem não estava lá.

## Achar falhas e corrigi-las são dois verbos, e só um depende de compra
O outro assunto da aula mora no parágrafo seguinte. A avaliação **e a correção** de vulnerabilidades precisam contemplar testes, varreduras, análises, testes de intrusão e *correção tempestiva* [@cmn4893, art. 3º, § 8º]. [aula:cmn5274] mostra que a palavra correção é nova.

Os dois parágrafos parecem não ter nada em comum. Eles têm o mesmo defeito escondido: **o que falta não aparece onde se olha.** A transação sem registro não surge na busca. A falha ainda aberta não entra na média das corrigidas. A máquina que ninguém listou não é varrida. Um teste repetível, nos dois casos, começa por uma lista do que deveria existir e termina contando ausências.

::: definicao Teste repetível, nesta aula
Um procedimento escrito em que outra pessoa, com a mesma lista e o mesmo sorteio, chega ao mesmo resultado. Ele diz de onde vêm os casos, quantos são, o que conta como falha, o que fica de fora e quem é avisado.
:::

## O que fica com as vizinhas
Quantos ambientes olhar e quem fecha cada controle, em [aula:cmn5274]. Se a lista de casos está completa, e quanto vale uma busca que não achou nada, em [aula:controleevidencia]. O selo que mostra se alguém reescreveu o registro, em [aula:crisecyber]. Contas, conexões e certificados, em [aula:acessorede]. A lei de proteção de dados, em [aula:lgpd].

Aqui ficam quatro perguntas: por que a semelhança engana, o que um sorteio pequeno deixa de ver, que idade têm de verdade as falhas abertas, e quem ganha quando um pedaço difícil sai da conta.

# imagine
## A etiqueta da mala acerta no número e esconde quem a colou
**Onde acerta.** A mala tem um número só, do balcão ao desembarque. Quem procura não precisa saber a cor dela. A última leitura diz o trecho em que ela sumiu.

**Onde engana.** No aeroporto, a etiqueta fica colada na mala. Em um sistema, ela é copiada à mão, por assim dizer, de um programa para o outro. Cada cópia pode falhar, e a mala segue viagem do mesmo jeito. É o caso da T-02: chegou, e uma das esteiras não anotou.

**O que esconde.** Às vezes a mala muda de dono no meio do caminho. Outra companhia assume o voo e cola a **própria** etiqueta. Se ninguém anotou os dois números juntos, no balcão da troca, as duas companhias têm registros perfeitos de malas diferentes. É o que acontecia entre a fachada e o sistema de Lúcia. O problema nunca esteve em nenhuma das duas esteiras. Estava no balcão entre elas, que não era de ninguém.

# preveja
## Quatro apostas antes de medir
Escreva um número para cada uma. Depois leia.

**Um programa de prontuário médico registra quem viu e quem mudou os dados de um paciente. Que parte dos testes de registro ele passa?** Jason King e Laurie Williams submeteram quatro sistemas abertos a 30 testes cada um, com a instalação de fábrica. Dos 90 casos que se aplicavam, **61 falharam** [@king2014, slides 8 e 16]. O melhor passou em 17 de 27. O pior, em nenhum de 23. A saúde é um setor com lei própria sobre o assunto, e o que mais faltava era o registro de quem **só olhou**.

**Uma empresa corrige metade dos seus servidores em 56 dias. Quanto leva para chegar a 90%?** Dobrar parece razoável. Platon Kotzias e colegas olharam 28 mil empresas por quase três anos, e a resposta foi **282 dias**, cinco vezes mais [@kotzias2019]. A primeira metade é o que se corrige sozinho. O resto é o que tem dono ausente, sistema antigo ou medo.

**De cada dez falhas abertas em uma empresa, quantas são fechadas em um mês?** Cerca de **uma**, em um levantamento com perto de 300 organizações, e a proporção mudou pouco com o tamanho [@cyentia2019, p. 5, 19]. Foi encomendado por quem vende o produto que gerou os dados.

**Entre 22 organizações de infraestrutura crítica e governo, quantas acompanham todas as falhas publicadas?** **Nenhuma**, no estudo de Stephanie de Smale e colegas, nem mesmo em versão resumida [@desmale2023]. Lemos o resumo. O texto traz uma frase incômoda: nenhuma lembrava de um incidente causado por informação que tivesse deixado passar.

## O que as quatro têm em comum
Quem aposta alto na primeira confia no aviso "registro ativado". Quem aposta baixo na segunda imagina uma fila que anda no mesmo passo até o fim. As duas intuições tratam o **começo** como amostra do todo.

A Umbu cometeu o mesmo deslize com a T-01. A equipe achou os cinco registros em poucos minutos, e Caetano relaxou. A primeira que se examina costuma ser a mais fácil de achar.

# rodar
## Procurar por semelhança tem uma chance de erro que dá para calcular
Alguém ligou a T-02 ao registro 881 porque valor e horário batiam. Havia dois candidatos. Quantos costuma haver?

::: teorema Quantos sósias uma transação tem
Transações com o mesmo valor chegam ao acaso, em média $r$ por janela de busca. A chance de não haver **nenhum** outro registro igual dentro da janela é $e^{-r}$. Quem escolhe um candidato ao acaso acerta com probabilidade
$$ \frac{1 - e^{-r}}{r} $$
:::

::: demonstracao
Chegadas ao acaso, com média $r$, seguem a distribuição de Poisson: a chance de haver $k$ sósias é $e^{-r} r^k / k!$. Com $k = 0$, sai a primeira conta. Com $k$ sósias há $k + 1$ candidatos, e a escolha ao acaso acerta com chance $1/(k+1)$. A média é
$$ \sum_{k \ge 0} \frac{e^{-r} r^k}{k!\,(k+1)} = \frac{e^{-r}}{r} \sum_{k \ge 0} \frac{r^{k+1}}{(k+1)!} = \frac{e^{-r}}{r}\,(e^{r} - 1) $$
que é $(1 - e^{-r})/r$.
:::

A Umbu recebe, em uma hora cheia, 4 transações por segundo. Os relógios dos dois sistemas discordam em até 3 segundos para cada lado, o que dá uma janela de 6. Valores redondos são populares: 5% dos pagamentos são de R\$ 50. Tudo inventado.

```python rodar
from math import exp

POR_SEGUNDO = 4
JANELA = 6

casos = [
    ("R$ 37,90", 0.0002),
    ("R$ 100", 0.02),
    ("R$ 50", 0.05),
]
print("valor      rivais  sem rival  pista certa")
for valor, parte in casos:
    r = POR_SEGUNDO * parte * JANELA
    so = exp(-r)
    certa = (1 - so) / r
    print(f"{valor:<9} {r:>7.3f} {so:>9.0%} {certa:>11.0%}")
```

A segunda coluna é a média de sósias. A terceira, a chance de não haver nenhum. A quarta, a de acertar escolhendo.

O valor quebrado, R\$ 37,90, quase nunca tem sósia. O de R\$ 50 tem companhia em sete de cada dez buscas, e quem escolhe acerta pouco mais da metade. **A pista funciona justamente nos valores que as pessoas menos usam.** Quem testa o método com uma compra de R\$ 37,90 sai convencido de que ele presta.

A conta também diz o que melhora e o que não melhora. Acertar os relógios encolhe a janela e ajuda de verdade: com 1 segundo no lugar de 6, os sósias de R\$ 50 caem de 1,2 para 0,2. Crescer estraga: o dobro de clientes dobra os sósias. Um método que funcionou no ano passado pode ter piorado sem que ninguém mexesse nele.

A hipótese frágil é o acaso das chegadas. Em dia de pagamento, as transações vêm em ondas, e a situação real é pior do que a tabela.

::: debate Reconstruir caminhos pela semelhança é assunto sério
Marcos Aguilera e colegas mostraram, em 2003, como achar o caminho das mensagens em um sistema fechado, só observando horários, sem mudar uma linha dos programas [@aguilera2003]. Para o objetivo deles funcionou bem: descobrir onde a demora se concentra. O próprio artigo põe o limite. As ferramentas não precisam ser infalíveis, porque servem para ajudar gente a investigar [@aguilera2003, p. 4], e não pretendem verificar se o sistema se comportou direito [@aguilera2003, p. 2].

Edmundo de Santana, em dissertação na Universidade Federal de Pernambuco, atacou o mesmo incômodo por outro lado. Programas pequenos escritos em muitas linguagens são difíceis de instrumentar um a um. A proposta põe intermediários na conversa e observa o sistema operacional para ligar as mensagens, sem exigir mudança no programa [@santana2019]. Lemos o resumo. É parente próximo do que a fachada da Umbu faz: **quando um sistema não pode falar, alguém ao lado dele anota.**
:::

## Um buraco é um de quatro defeitos, e a busca comum mostra só um
Dora procura cada número sorteado e marca o que falta. Esse sentido da busca acha buracos. Ele não acha um registro do sistema antigo que **ninguém pediu**. Para isso, é preciso andar também no sentido contrário.

```sql rodar
create table fachada(
  rastreio text, interno int, valor int);
insert into fachada values
  ('T-01', 881, 50), ('T-02', 882, 50),
  ('T-03', 883, 70), ('T-04', 883, 90),
  ('T-05', null, 30), ('T-06', 886, 40);
create table antigo(interno int, valor int);
insert into antigo values
  (881, 50), (882, 50), (883, 70),
  (885, 65), (886, 400);

select 'sem par' as defeito, rastreio as onde
  from fachada where interno is null
union all
select 'par usado duas vezes', interno::text
  from fachada where interno is not null
  group by interno having count(*) > 1
union all
select 'ninguém pediu', a.interno::text
  from antigo a left join fachada f
    on f.interno = a.interno
  where f.interno is null
union all
select 'valor diferente', f.rastreio
  from fachada f join antigo a
    on a.interno = f.interno
  where a.valor <> f.valor
order by defeito, onde;
```

Leia pelo que cada linha pode querer dizer.

| Defeito | A leitura mais inocente | A que não pode ser descartada |
|---|---|---|
| **Sem par** (T-05) | A fachada caiu entre chamar e gravar | Um caminho que não passa pela gravação |
| **Par usado duas vezes** (883) | Uma nova tentativa depois de demora | Uma transação escondida atrás de outra |
| **Ninguém pediu** (885) | Operação feita direto no sistema antigo, por gente autorizada | Dinheiro que saiu sem ordem |
| **Valor diferente** (T-04 e T-06) | Tarifa, ou centavos em unidades trocadas | Valor alterado no caminho |

A terceira linha é a que mais importa em um banco, e o sorteio de Dora **não pode** achá-la. Ela sorteia transações que o aplicativo conhece. Um registro sem ordem não está na lista. O remédio é barato: sorteie metade dos casos do começo do caminho e metade do **fim**, e ande para trás.

O Banco Central relatou, em outubro de 2026, casos em que o problema só apareceu depois da contestação de um participante ou de um usuário. No levantamento dele com 1.365 instituições, 58% declararam conciliar informações para achar operações suspeitas [@ref2026, p. 89]. São respostas das próprias instituições.

## Trinta sorteadas veem o dia e perdem a madrugada
Na decisão da primeira passada, a segunda rodada mirou a madrugada e achou nove buracos em 30. A rodada seguinte, com sorteio comum, deu 30 de 30. As duas estão certas. Quanto do problema um sorteio comum enxerga?

Suponha que 30% das transações da madrugada perdem o par, e nenhuma do dia. O que muda é o tamanho da madrugada.

```python rodar
from math import comb


def achar(n, taxa, k):
    """chance de achar k ou mais buracos em n"""
    menos = sum(comb(n, i) * taxa**i * (1 - taxa) ** (n - i) for i in range(k))
    return 1 - menos


QUEBRA = 0.3
print("madrugada  30 comuns  20 comuns + 10 dela")
for parte in (0.01, 0.04, 0.10):
    comum = achar(30, parte * QUEBRA, 1)
    fora = 1 - achar(20, parte * QUEBRA, 1)
    dela = 1 - achar(10, QUEBRA, 1)
    print(f"{parte:>9.0%} {comum:>10.0%} {1 - fora * dela:>20.0%}")
print("dois ou mais, com 4%:", f"{achar(30, 0.04 * QUEBRA, 2):.0%}")
```

A segunda coluna é a chance de um sorteio comum de 30 achar **algum** buraco. Com a madrugada valendo 4% do movimento, 30%. Em sete de cada dez meses, Dora escreveria "30 de 30" com o defeito inteiro lá dentro. A terceira coluna usa o mesmo trabalho, 30 transações, com 10 delas reservadas para a madrugada. A chance vai a 98%.

```svg alt="Barras da chance de achar o defeito. Sorteio comum de 30: 9, 30 e 60 por cento, conforme a madrugada vale 1, 4 ou 10 por cento. Com dez reservadas à madrugada: 97 a 98 por cento nos três casos" legenda="Azul: 30 sorteadas do bolo todo. Verde: 20 do bolo e 10 da madrugada. O trabalho é o mesmo. O que mudou foi decidir, antes, onde o raro mora."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">chance de achar o defeito</text><path d="M30 220H385" stroke="#a9b7c6" stroke-width="2"/><rect x="52" y="205.6" width="38" height="14.4" rx="4" fill="#6aaeff"/><text x="71" y="197.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9%</text><rect x="98" y="64.79999999999998" width="38" height="155.20000000000002" rx="4" fill="#34d399"/><text x="117" y="56.79999999999998" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">97%</text><text x="94" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">1%</text><rect x="168" y="172.0" width="38" height="48.0" rx="4" fill="#6aaeff"/><text x="187" y="164.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">30%</text><rect x="214" y="63.19999999999999" width="38" height="156.8" rx="4" fill="#34d399"/><text x="233" y="55.19999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><text x="210" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">4%</text><rect x="284" y="124.0" width="38" height="96.0" rx="4" fill="#6aaeff"/><text x="303" y="116.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><rect x="330" y="63.19999999999999" width="38" height="156.8" rx="4" fill="#34d399"/><text x="349" y="55.19999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><text x="326" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">10%</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">parte da madrugada no movimento</text><circle cx="38" cy="290" r="7" fill="#6aaeff"/><text x="52" y="295" font-size="15" fill="#6aaeff" text-anchor="start">30 comuns</text><circle cx="172" cy="290" r="7" fill="#34d399"/><text x="186" y="295" font-size="15" fill="#34d399" text-anchor="start">20 comuns + 10 dela</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M187 172V62"/></circle></svg>
```

A última linha da saída conta uma coisa sobre o caso. Achar **dois** buracos em um sorteio comum, com essas proporções, acontece em 5% das vezes. A Umbu teve sorte. Quando um teste fraco acha algo, isso é um motivo para olhar mais, e não para calcular porcentagem.

O preço da reserva é que a amostra deixa de ser um retrato do total. Nove buracos em 30, na madrugada, não querem dizer que 30% das trilhas falham. Relate as duas partes separadas, cada uma com o seu total. A regra que propomos: **sorteie para medir e reserve para achar**, e nunca some os dois números.

Que grupos reservar? Os que são raros e diferentes: estorno, valor alto, primeira transação de um cliente, virada de mês, a hora em que algo reinicia. Pergunte a quem opera. Lúcia sabia do reinício das 2h. Ninguém tinha perguntado a ela.

## O par que não foi gravado hoje não se grava amanhã
Quanto tempo o defeito da madrugada vive até alguém notá-lo? Se cada rodada mensal o acha com chance $p$, o número médio de rodadas até o achado é $1/p$. Com 30%, são 3,3 meses. Com 98%, um mês, praticamente.

A diferença tem peso, porque a perda não volta. A fachada só conhece os dois números no instante da chamada. Depois, resta procurar por semelhança. Com 3.600 transações sem par por mês, o sorteio comum deixa passar, em média, umas 12 mil antes do primeiro sinal. São 12 mil histórias que ninguém vai conseguir contar com certeza, e que a norma manda conseguir contar.

Isso muda a pergunta para "por que esperar o sorteio?". A linha **sem par** da consulta acima pode rodar toda manhã, sobre todas as transações, sem custo que se note. Ela teria mostrado a madrugada no primeiro dia. O sorteio continua necessário para o que a máquina não vê: o registro que existe e está ilegível, a hora trocada, o passo que falta no próprio caminho esperado. **Conte tudo o que dá para contar por programa, e guarde o sorteio para o que exige uma pessoa olhando.** Quem usa o sorteio para as duas coisas gasta Dora no trabalho da máquina.

## Duas pessoas, a mesma amostra, e quase o mesmo resultado
Chamamos o teste de repetível. Dá para conferir. Dora e um colega examinam as mesmas 30 transações, sem conversar. Cada um marca três buracos. Em dois eles concordam. Dora marcou uma que o colega achou completa, e ele marcou outra que ela aceitou.

Concordaram em 28 de 30, ou 93%. Parece ótimo. Só que duas pessoas que marcassem três buracos **ao acaso** também concordariam muito, porque quase tudo é completo. A chance de as duas dizerem "buraco" seria $0{,}1 \times 0{,}1$, e a de as duas dizerem "completa", $0{,}9 \times 0{,}9$. Soma, 82%.

O que interessa é quanto a concordância passou do acaso, sobre quanto poderia passar:
$$ \frac{0{,}933 - 0{,}82}{1 - 0{,}82} \approx 0{,}63 $$

Essa medida se chama **kappa**. Um vale concordância perfeita, e zero, o acaso. Com 0,63, o teste ainda depende de quem o faz. **Quando o defeito é raro, a porcentagem de acordo elogia qualquer dupla.**

O valor da conta está na conversa que ela abre. Por que as duas divergiram? Na T-114, o registro da fachada existia com a hora trocada. Dora não aceitou; o colega aceitou. A definição não dizia o que fazer com hora errada. Acrescentaram uma linha, "hora fora da ordem possível conta como buraco", e repetiram com outras 30. Faça isso uma vez, no começo, e de novo quando trocar a pessoa.

## A idade das falhas corrigidas mente por omissão
A equipe de segurança mostra um número bom: "metade das falhas corrigidas levou até 10 dias". Está certo. E as que não foram corrigidas?

::: teorema Olhar só para as fechadas encurta o prazo
Seja $T$ o tempo até corrigir uma falha e $C$ o tempo durante o qual ela foi observada, sem relação um com o outro. Só entra na conta a falha com $T \le C$. Então, para todo prazo $t$,
$$ \Pr[T \le t \mid T \le C] \;\ge\; \Pr[T \le t] $$
A fatia "resolvida em até $t$" nunca parece menor do que é, e a mediana nunca parece maior.
:::

::: demonstracao
Fixe $C = c$ e chame de $F$ a função $F(x) = \Pr[T \le x]$. Os dois acontecimentos, $T \le t$ e $T \le c$, valem juntos quando $T \le \min(t, c)$, com chance $\min(F(t), F(c))$. Como $F(t)$ e $F(c)$ ficam entre 0 e 1, esse mínimo é pelo menos o produto $F(t)F(c)$. Tirando a média sobre $C$, $\Pr[T \le t,\ T \le C] \ge \Pr[T \le t]\,\Pr[T \le C]$. Divida por $\Pr[T \le C]$.
:::

O conserto vem da medicina, que tem o mesmo problema com pacientes ainda em tratamento. Em vez de jogar fora quem não terminou, conte cada caso **enquanto ele esteve em observação**. A cada dia em que algo foi corrigido, pergunte: das que ainda estavam abertas, que parte se fechou hoje?

```python rodar
from statistics import median

# (dias, corrigida?)
falhas = [
    (3, 1),
    (5, 1),
    (8, 1),
    (12, 1),
    (20, 1),
    (35, 1),
    (10, 0),
    (30, 0),
    (60, 0),
    (75, 0),
    (90, 0),
    (120, 0),
]


def sobrevida(dados):
    vivas, saida = 1.0, []
    for dia in sorted({d for d, fim in dados if fim}):
        risco = sum(d >= dia for d, _ in dados)
        fim = sum(d == dia and f for d, f in dados)
        vivas *= 1 - fim / risco
        saida.append((dia, vivas))
    return saida


fechadas = [d for d, fim in falhas if fim]
print("mediana das corrigidas:", median(fechadas), "dias")
for dia, vivas in sobrevida(falhas):
    print(f"ainda aberta no dia {dia:>2}: {vivas:.0%}")
limpas = [f for f in falhas if f[1]]
print("se as abertas somem da lista:", f"{sobrevida(limpas)[2][1]:.0%} no dia 8")
```

São doze falhas inventadas, seis corrigidas e seis abertas. A mediana das corrigidas é 10 dias. Com as abertas na conta, a fatia ainda aberta só cai abaixo da metade no dia **35**. A última linha repete o cálculo depois de apagar as abertas: metade some já no dia 8. **A mesma equipe, no mesmo mês, leva 8, 10 ou 35 dias, conforme quem entra na lista.**

```svg alt="Duas escadas que descem. A de todas as falhas passa pela metade no dia 35; a que ignora as abertas passa no dia 8" legenda="Eixo de baixo: dias. Altura: parte ainda aberta. A escada verde usa as doze falhas; a vermelha, só as seis corrigidas. A linha tracejada é a metade."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">parte ainda aberta</text><path d="M50 46V230H385" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 140H385" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="44" y="55" font-size="14" fill="#a9b7c6" text-anchor="end">100%</text><text x="44" y="145" font-size="14" fill="#facc15" text-anchor="end">50%</text><path d="M50 50H74V80.0H90V110.0H114V140.0H146V170.0H210V200.0H330V230.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M50 50H74V65.0H90V80.0H114V95.0H146V111.9H210V128.8H330V149.0H378" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="240" y="88" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">as doze</text><text x="222" y="172" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">só as corrigidas</text><circle cx="114" cy="140" r="6" fill="#fb8b8b"/><circle cx="330" cy="140" r="6" fill="#34d399"/><text x="114" y="252" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">dia 8</text><text x="330" y="252" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">dia 35</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 50H74V65.0H90V80.0H114V95.0H146V111.9H210V128.8H330V149.0H378"/></circle></svg>
```

Vá atrás desse detalhe nos números dos outros. No estudo de Kotzias, o tempo de correção dos programas de escritório **exclui** as máquinas que nunca corrigiram, e o texto diz isso com clareza [@kotzias2019]. Entre os servidores, 1,5 milhão, em 11.905 empresas, não recebeu atualização nenhuma durante o período [@kotzias2019]. O relatório da Cyentia usa a conta que inclui as abertas, e chegou a uma vida mediana de 100 dias [@cyentia2019, p. 7].

## Fechar uma em dez mantém um estoque de nove meses
Quem fecha 10% das falhas abertas por mês está melhorando ou piorando? Depende de quantas chegam, e o ponto em que a fila se acalma tem fórmula.

::: teorema O estoque em que a fila para de crescer
A cada mês chegam $E$ falhas novas e a equipe fecha uma fração $f$ de tudo o que está aberto, contando as que chegaram. O estoque tende a
$$ S = E\,\frac{1-f}{f} $$
qualquer que seja o ponto de partida.
:::

::: demonstracao
Se há $S_n$ abertas no fim do mês $n$, no fim do seguinte há $S_{n+1} = (1-f)(S_n + E)$. O ponto fixo resolve $S = (1-f)(S + E)$, isto é, $fS = (1-f)E$. A distância até ele encolhe a cada mês: $S_{n+1} - S = (1-f)(S_n - S)$. Como $0 < 1-f < 1$, ela vai a zero.
:::

| Fração fechada por mês | Estoque que resta | Em palavras |
|---|---|---|
| 10% | $9E$ | Nove meses de chegadas |
| 25% | $3E$ | Três meses |
| 50% | $E$ | Um mês |

A fração de 10% é a do levantamento, e a de 25% é parecida com a das organizações de melhor desempenho nele [@cyentia2019, p. 19-20]. Repare no que a fórmula não contém: **esforço heroico**. Um mutirão derruba o estoque e não muda $f$. Meses depois, a fila voltou quase ao mesmo tamanho. Só mexem no resultado as duas letras: chegar menos, com menos programas e versões para cuidar, ou fechar uma parte maior, com correção automática e janela frequente.

E a fórmula avisa sobre a promessa. Com um estoque permanente, "correção tempestiva de tudo" não está na mesa. Está na mesa **escolher o que fica**, e dizer. A parte seguinte trata da escolha.

# linhas
## A ficha do número de rastreio cabe em oito linhas
A decisão da Umbu foi criar o número na entrada e guardar o par na fachada. Uma decisão assim quebra nos detalhes que ninguém escreveu. Esta é a ficha, com conteúdo fictício.

| Campo | O que foi escrito | O erro que evita |
|---|---|---|
| Onde nasce | No servidor que recebe o pedido, antes de qualquer regra | O aplicativo inventa um número, e dois celulares inventam o mesmo |
| Que cara tem | Sorteado, longo, sem data, conta nem nome | O número vira dado pessoal e não pode aparecer em lugar nenhum |
| Quem copia | Todo programa, para o seguinte e para o próprio registro | Um passo guarda e não repassa |
| Quem traduz | A fachada grava o par **antes** de chamar o sistema antigo e confirma depois | A chamada dá certo, a gravação falha, e nasce um registro sem ordem |
| Nova tentativa | Mesmo número de rastreio, com contador ao lado | Duas tentativas viram duas transações |
| Hora | Uma só referência, em UTC, com o fuso escrito | "2h" quer dizer três horas diferentes |
| Se faltar | Não inventa. Grava "sem número" e avisa | O buraco ganha um número falso e some |
| Dono | Caetano. Substituta: Lúcia | A tabela fica órfã no dia em que ele muda de equipe |

A quarta linha resolve um caso que passa despercebido. Gravar **depois** de chamar deixa uma fresta: se a fachada cair no meio, o dinheiro andou e o par não existe. Gravar antes deixa a fresta oposta, um par sem transação. A segunda é inofensiva e fácil de achar pelo teste de volta. Quando não dá para fechar as duas frestas, escolha qual você consegue ver. O problema geral tem aula própria, [aula:duplaescrita].

A sexta linha tem amparo. O guia do NIST sobre registros dá um exemplo de relógios desencontrados: o registro sugere que A veio 45 segundos antes de B, e na verdade A veio dois minutos depois [@kent2006, p. 2-9]. O Manual de Segurança do SFN, no volume do Pix, manda registrar data e hora em UTC [@manualseg2026, p. 41]. Um banco com duas pontas em fusos diferentes, ou que passou por mudança de horário, descobre isso no pior dia.

## Quanto tempo guardar depende do que a linha prova
A norma pede prazo por tipo de processamento e deixa o número com a casa [@cmn4893, art. 3º, § 7º, II]. Outros textos trazem números. Montamos a tabela com o que lemos em 30 de dezembro de 2026.

| O que é guardado | Prazo escrito | Onde está |
|---|---|---|
| Registros das operações feitas pelo cliente | Pelo menos 10 anos, a partir do primeiro dia do ano seguinte | [@circ3978, art. 67, III] |
| Mensagens trocadas com o canal do Pix, com a assinatura | 10 anos | [@manualseg2026, p. 41] |
| Consultas ao diretório de chaves do Pix | 2 anos | [@manualseg2026, p. 42] |
| Resultados de teste de intrusão e plano de correção | 5 anos, da data do teste | [@cmn4893, art. 23, X] |
| Dados e registros dos mecanismos de acompanhamento e controle | 5 anos, da implantação do mecanismo | [@cmn4893, art. 23, VIII] |
| Trilha interna entre a fachada e o sistema antigo | **Nenhum número** | A casa define |

```svg alt="Barras de prazo de guarda: operações e mensagens do Pix, 10 anos; teste de intrusão, 5; consulta de chave, 2; trilha interna, com ponto de interrogação" legenda="Cada barra é um prazo escrito em uma norma. A última, tracejada, é a que a casa precisa definir. O par entre os dois números tem de durar tanto quanto a barra mais longa que ele liga."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">por quanto tempo guardar</text><text x="20" y="60" font-size="15" fill="#e6edf3" text-anchor="start">operações do cliente</text><rect x="20" y="68" width="280" height="18" rx="5" fill="#6aaeff"/><text x="308" y="83" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">10 anos</text><text x="20" y="114" font-size="15" fill="#e6edf3" text-anchor="start">mensagens do Pix</text><rect x="20" y="122" width="280" height="18" rx="5" fill="#6aaeff"/><text x="308" y="137" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">10 anos</text><text x="20" y="168" font-size="15" fill="#e6edf3" text-anchor="start">teste de intrusão</text><rect x="20" y="176" width="140" height="18" rx="5" fill="#c084fc"/><text x="168" y="191" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">5 anos</text><text x="20" y="222" font-size="15" fill="#e6edf3" text-anchor="start">consulta de chave Pix</text><rect x="20" y="230" width="56" height="18" rx="5" fill="#34d399"/><text x="84" y="245" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2 anos</text><text x="20" y="276" font-size="15" fill="#e6edf3" text-anchor="start">par da fachada com o antigo</text><rect x="20" y="284" width="280" height="20" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="312" y="300" font-size="20" fill="#facc15" text-anchor="start" font-weight="700">?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M26 294H294"/></circle></svg>
```

A última linha é a do buraco da Umbu, e a resposta sai das outras. **O par vale enquanto valer aquilo que ele liga.** De que serve guardar a operação por dez anos e apagar em dois a única tabela que diz qual registro do sistema antigo corresponde a ela? O mesmo raciocínio pega os certificados: o manual manda guardar os já desativados, para conferir assinaturas antigas, e proíbe guardar chaves privadas para histórico [@manualseg2026, p. 41].

Existe um limite do outro lado. A lei de dados pessoais manda eliminar os dados ao fim do tratamento e admite conservar para cumprir obrigação legal ou regulatória [@lgpd2018, art. 16, I]. "Vai que um dia precisa" não está na lista. Cada linha com nome de pessoa precisa apontar a obrigação que a sustenta, e o que sobrar tem data para sair. O advogado da casa confirma a lista, porque esta não é completa.

Falta um caso que a tabela não mostra. O guia do NIST separa **reter** de **preservar**: reter é guardar por rotina, e preservar é segurar registros que seriam descartados, porque interessam a uma investigação [@kent2006, p. 3-3]. O programa que apaga o que venceu não sabe que existe uma investigação. Alguém precisa poder dizer "pare de apagar isto", e outra pessoa precisa conseguir fazê-lo em menos de uma hora. Teste os dois. Em muita casa, a ordem existe e o botão não.

::: limite A quem estes prazos se aplicam
A Resolução 4.893 não alcança todas as instituições; as de pagamento e outras seguem a Resolução BCB 85. O volume do Pix vale para quem participa do Pix. A Circular 3.978 trata de prevenção à lavagem de dinheiro. Confira a sua lista, e a redação do dia.
:::

## Um dos passos mora em outra empresa
O caminho da Umbu tem cinco sistemas, e o das mensagens é de um fornecedor. O registro dele fica com ele. A trilha é da Umbu, e um quinto dela depende de um contrato.

Faça ao fornecedor o mesmo pedido que Dora fez à fachada. Mande três números de rastreio, em um dia qualquer, e meça: em quanto tempo os registros chegam, em que formato, com que hora. A primeira resposta costuma ensinar mais do que o contrato. "Só guardamos 30 dias" aparece aí. "Isso precisa de um chamado pago" também.

Três frases do contrato decidem se o teste funciona no dia ruim: por quanto tempo ele guarda, em quanto tempo entrega e **o que acontece com os registros quando o contrato acaba**. No levantamento do Banco Central, 56% das instituições declararam acompanhar periodicamente se o serviço cumpre o combinado, e 47%, ter procedimentos para encerrar a relação [@ref2026, p. 86]. A redação das cláusulas é assunto de [aula:contratonuvem]. Aqui o ponto é mais curto: um passo da trilha que você nunca pediu para ver ainda não é um passo. É uma suposição com nome de empresa.

## Cinco incisos, cinco perguntas que não se substituem
O § 8º lista cinco coisas, e a pressa junta tudo em "a varredura" [@cmn4893, art. 3º, § 8º].

| Inciso | O que pede | A pergunta | O que ela não responde |
|---|---|---|---|
| I | Testes e análises periódicos nos sistemas | Este programa tem uma falha conhecida? | Se há programas que ninguém listou |
| II | Varredura atrás de **dispositivos indevidamente conectados** à rede | Há algo ligado aqui que não é nosso? | Se os nossos estão corrigidos |
| III | Análise dos recursos tecnológicos | O conjunto está fraco em algum ponto? | Se alguém consegue explorar isso |
| IV | Teste de intrusão | Uma pessoa entra? Até onde? | Tudo o que ela não tentou |
| V | Correção tempestiva | O que fizemos com as respostas? | Se as perguntas eram boas |

O inciso II é o que mais some. Ele não trata de versão de programa. Fala de um aparelho plugado sem autorização que possa conversar com o lado de fora: um roteador que alguém trouxe para melhorar o sinal da sala, um computador de fornecedor esquecido em uma tomada. A ferramenta que procura versões vulneráveis passa por ele sem dizer nada, porque ele não está na lista de máquinas a examinar.

O teste repetível para esse inciso tem quatro passos. Peça a lista de aparelhos autorizados. Peça, a **outra** fonte, a lista de aparelhos vistos na rede. Compare nos dois sentidos. E, em um dia combinado com a segurança, plugue um aparelho de teste e meça quanto tempo leva para alguém ligar. Essa medida cabe em uma linha: "aparelho estranho notado em 3 horas e 10 minutos".

## 93% no prazo, de que lista?
Uma equipe relata: "93% das falhas críticas corrigidas no prazo". A frase tem três denominadores escondidos, um dentro do outro.

Suponha 1.000 servidores ligados. A lista de equipamentos conhece 850. A varredura consegue entrar em 680 deles; nos outros, olha só de fora, porque a senha de leitura expirou. As falhas contadas são as achadas nesses 680. Corrigir 93% **do que se viu** diz algo sobre 68% da casa. Dos outros 320 servidores não se sabe se estão bem. Os números são inventados.

O defeito é do mesmo tipo do sorteio de Dora, que partia do aplicativo. O remédio também: três colunas, lado a lado, em todo relatório.

| Coluna | Na conta acima | Quem melhora |
|---|---|---|
| Quantos existem, por uma fonte independente | 1.000, pela rede | Infraestrutura |
| Quantos foram examinados por dentro | 680 | Segurança |
| Do que se achou, quanto foi corrigido no prazo | 93% | Quem cuida de cada sistema |

As duas primeiras colunas quase nunca têm dono, e por isso ficam de fora. Repare também em quem é premiado sem elas. A equipe que renova a senha de leitura e passa a examinar 900 servidores vê o número de falhas **subir**. Se o painel só mostra falhas, cuidar melhor parece piorar.

## Quando o remendo não pode ser aplicado
O sistema de Lúcia roda sobre um programa que o fabricante deixou de atender. Não há correção para instalar. "Tempestiva" quer dizer o quê?

Há quatro respostas honestas, e "aceitamos o risco" é a última.

1. **Tirar do caminho.** Desligue a função vulnerável, se ninguém a usa. Pergunte antes: metade das funções antigas tem um usuário que só aparece no fim do mês.
2. **Pôr alguém na frente.** Uma camada que só deixa passar o que a casa conhece. A fachada já existe e pode ganhar esse papel.
3. **Vigiar de perto.** Um aviso específico para o sinal daquela falha, com alguém do outro lado às 3h.
4. **Aceitar, por escrito, com fim.** Quem aceita precisa ter autoridade sobre a perda possível, e a data de revisão chega sozinha à agenda.

As três primeiras reduzem a chance ou o estrago, e nenhuma corrige. O registro deve dizer isso com essas palavras, para que a linha não vire verde. A quinta resposta é aposentar o sistema, e a conta de quanto uma data de aposentadoria escorrega está em [aula:cmn5274].

## O número de dias é da casa, e a troca por trás dele foi medida
A Umbu escolheu 7, 30 e 90 dias, com 7 para o que já é explorado. De onde podem sair números assim?

Jay Jacobs e colegas juntaram cerca de 76 mil falhas publicadas entre 2009 e 2018 e marcaram as que foram exploradas de verdade: 5,5% [@jacobs2020, p. 7]. Depois testaram regras. Cada regra tem duas notas. **Cobertura**: das exploradas, quantas a regra mandou corrigir. **Eficiência**: das que mandou corrigir, quantas eram exploradas.

| Regra | Manda corrigir | Cobertura | Eficiência |
|---|---|---|---|
| Nota de gravidade 9 ou mais | 11.477 | 48,7% | 17,8% |
| 7 ou mais | 34.530 | 74,3% | 9,0% |
| 4 ou mais | 71.908 | 98,5% | 5,7% |
| Modelo estatístico do estudo | 11.153 | 50,2% | 18,8% |

Leia a primeira e a segunda linha juntas. Triplicar o trabalho leva a cobertura de metade para três quartos. A terceira linha é quase "corrigir tudo", e a eficiência dela é quase a do acaso. E a primeira linha deixa **metade das exploradas de fora**, entre elas as médias, como a V-2 da Umbu.

O modelo do estudo ganhou por pouco da regra da nota, e quem assina escreve que as diferenças não são dramáticas [@jacobs2020, p. 7]. A utilidade maior é outra: dar nome às duas metades de uma briga antiga. Quem pede "corrijam tudo" fala de cobertura. Quem pede "parem de me mandar lixo" fala de eficiência. As duas pessoas têm razão, e a regra escolhida diz quanto de cada uma a casa comprou.

::: limite O que "explorada" quer dizer ali
São sinais recolhidos por empresas de segurança, e ataque que ninguém viu conta como inexistente. O estudo separa a ameaça geral do risco de uma empresa específica [@jacobs2020, p. 5]. E um dos parceiros vendia priorização de falhas.
:::

O governo dos Estados Unidos andou nessa direção em junho de 2026. A diretiva que rege as agências federais passou a ordenar as correções por quatro fatores: o quanto o equipamento está exposto, se a falha já é explorada, se a exploração pode ser automática e o tamanho do estrago. Em certos casos, manda também verificar **se alguém entrou antes do remendo** [@cisa2604]. Lemos o anúncio oficial, porque a página da diretiva recusou a leitura automática. Vale para agências americanas, e a ideia do último item serve a qualquer casa: corrigir fecha a porta e não diz quem já passou.

Para escrever o seu prazo, quatro linhas já permitem discutir: **o número, o motivo dele, quem pode aceitar um atraso e até quando**. "7 dias porque nosso canal fica na internet e a equipe consegue publicar duas vezes por semana" é defensável. "7 dias porque é o padrão de mercado" pede a pergunta: qual mercado?

# quebre
## A trilha que não vigiava quem podia tudo
O sistema Horizon, usado nas agências do correio britânico, aparece em [aula:conflitonumero] pelo lado das pessoas acusadas. Aqui interessa uma parte técnica do julgamento de 2019, porque ela descreve uma trilha com um buraco no lugar mais caro.

A empresa fornecedora mantinha uma equipe de suporte com acesso aos dados das agências. A regra interna era boa. Quem dava suporte teria permissão de ler. Um poder maior, com nome próprio, só seria emprestado por pouco tempo, com autorização da segurança, em emergência. Uma anotação de 2011, da própria fornecedora, dizia que era uma violação de segurança se qualquer escrita na base não ficasse auditada, e que cada uso do poder maior deveria ter os registros da sessão anexados [@batesapp2019, § 421-422].

Na prática, até 2012, **toda a equipe** tinha o poder maior, o tempo inteiro [@batesapp2019, § 419, 423]. Os peritos dos dois lados concordaram que essas pessoas podiam fazer o que quisessem no sistema [@batesapp2019, § 423]. E o chamado interno que tratava da correção trazia a frase: o cliente não está ciente deste problema nem da mudança [@batesapp2019, § 420].

Três coisas saem daí para a sua trilha.

**A regra de registrar existia, e era cumprida por quem ela deveria vigiar.** Anexar o registro da sessão dependia de quem usou a sessão.

**O desvio foi descrito com precisão e guardado em um chamado.** Quem precisava saber, o cliente, não foi avisado. Um achado de trilha tem destinatário, ou é um diário.

**A pergunta certa não é "vocês têm trilha?".** É: *a ação da pessoa mais poderosa daqui deixa rastro em um lugar que ela não alcança?* Peça para ver a de ontem.

::: limite O que esta leitura não prova
Lemos o anexo técnico da sentença, nos parágrafos 419 a 423, e não os autos. O juiz conclui que as permissões largas pioravam a solidez do sistema. Não afirma, ali, quantas vezes foram usadas para alterar contas; critica a fornecedora por não ter investigado isso [@batesapp2019, § 423].
:::

## Ver também é um acontecimento
Volte aos quatro prontuários de King e Williams. Os motivos das falhas são instrutivos [@king2014, slides 9 a 14].

Um dos sistemas gravava as alterações e, por padrão, não gravava as **consultas**. Outro registrava uma mudança como se fosse uma inclusão. Um terceiro gravava o acesso sem dizer se a pessoa criou, mudou ou apagou. Nenhum dos quatro anotava quando alguém abria **o próprio registro**. E ligar o que faltava trazia o defeito contrário: abrir o resumo de um paciente gerava 80 linhas em dois segundos.

O engano por trás é comum. A equipe registra o que o **programa** faz, porque é o que ela vê. A trilha precisa registrar o que a **pessoa** fez. "Oitenta consultas ao banco" e "Marta abriu a ficha do Rui" são o mesmo instante. Só a segunda frase responde a uma reclamação.

A recomendação da dupla é testar de fora, sem olhar o código: faça a ação como usuária e depois procure a linha [@king2014, slide 15]. É o teste de Dora, aplicado antes de o sistema ir ao ar. São estudos de 2012 a 2014, com quatro programas em instalação de fábrica. As versões de hoje podem ser melhores, e o método continua servindo.

Cuidado com o que vai na linha. Um dos sistemas gravava o comando inteiro, com o nome da alergia do paciente dentro [@king2014, slide 13]. **A trilha que copia o dado protegido vira o segundo lugar de onde ele vaza**, em geral com menos tranca que o primeiro.

## Uma trilha perfeita de uma transação fraudulenta
O Banco Central contou 99 incidentes cibernéticos até setembro de 2026, contra 76 em todo o ano de 2025; 68 dos 99 eram fraude [@ref2026, p. 85]. O próprio relatório avisa que parte do aumento vem de se enxergar melhor.

O detalhe que interessa à trilha está duas páginas adiante. Em vários casos, as operações foram enviadas por contas, certificados ou serviços **previamente autorizados**, com cara de transação legítima, e isso dificultou perceber a tempo [@ref2026, p. 87]. Imagine Dora sorteando uma delas. Cinco registros de cinco. O número confere, o valor confere, a hora confere. Trilha completa.

A trilha responde *o que aconteceu e por onde passou*. Ela não responde *quem quis isso*. A diferença muda o que se grava. Ao lado do número de rastreio, a Umbu passou a guardar quatro campos em cada passo de entrada: a conta que pediu, o certificado ou a chave que assinou, o endereço de origem e a regra que autorizou. Com eles, a pergunta seguinte tem resposta em minutos: "que outras transações entraram com este mesmo certificado, desta mesma origem, nesta madrugada?".

É a ligação que a norma faz em outro parágrafo, quando pede que o monitoramento do uso de certificados inclua os mecanismos de rastreabilidade [@cmn4893, art. 3º, § 12, I]. Um buraco na trilha impede de contar a história. Uma trilha sem autoria conta a história errada com todos os detalhes.

## O remendo estava pronto, e a reunião não
Por que uma correção disponível demora? A resposta que ocorre primeiro é descuido. Nesara Dissanayake e colegas acompanharam por mais de um ano duas organizações australianas, uma agência pública de saúde e a empresa que corrigia os 1.500 servidores dela. Assistiram a 66 reuniões e leram a planilha de tarefas [@dissanayake2022, p. 5-8].

Das 232 tarefas encerradas, 132 atrasaram, ou 57% [@dissanayake2022, p. 8]. A causa mais frequente foi **coordenação**, com 24,9% das ocorrências [@dissanayake2022, p. 12]: a tarefa de um depende da resposta de outro. Mais da metade dos atrasos caiu na hora de instalar, e não na de achar.

É um caso só, dois parceiros, um setor. O desenho dele permite ver o que uma estatística de dias esconde. Se a demora mora na agenda entre equipes, **comprar uma varredura melhor aumenta a fila e não a vazão**. A conta do estoque, em "Veja acontecer", diz a mesma coisa em uma letra: subiu o $E$, e o $f$ ficou igual.

## A madrugada saiu do denominador
Dora termina a rodada extra na quinta-feira. Nove buracos em 30, todos entre 2h e 3h. Pelo volume da Umbu, são cerca de 3.600 transações sem par por mês, em 300 mil. O comitê se reúne na segunda. A meta escrita no começo do ano é "95% das trilhas completas", e ela entra na avaliação de quatro pessoas.

Marisa dirige as operações. Ela liga na sexta.

"Entre duas e três é janela de manutenção. Sempre foi. Se o sistema está reiniciando, a transação daquela hora não é processamento normal. Tira do escopo, põe no rodapé, e a gente mostra 28 de 28."

Antes de responder, vale ouvir o que há de certo ali. A janela existe de verdade. A madrugada é 4% do movimento. Consertar pede dois meses de Caetano e de Lúcia, os mesmos dois meses que estavam prometidos a um projeto que o conselho acompanha. E Marisa já viu um número ruim, sem contexto, virar demissão de quem não tinha culpa.

Caetano, copiado na conversa, sente alívio, e um incômodo que demora a virar frase: a folha de pagamento de três empresas entra às 2h10. "Janela de manutenção" é o nome que a equipe dá àquela hora. Para quem recebe salário, é a hora do salário.

Lúcia escreve só isto: "O reinício é às 2h porque em 2016 me pediram para não atrapalhar ninguém. Posso mudar. Nunca me perguntaram."

### Três jeitos de contar a mesma madrugada
**Dentro da conta.** Dora relata 28 de 30 no sorteio comum e 21 de 30 na madrugada. É o retrato mais fiel. A meta pode cair, e Marisa ouvirá a pergunta na frente do conselho, sem ter tido uma semana para pensar nela.

**No rodapé.** 28 de 28, com uma nota em letra pequena. Ninguém mentiu. No ano que vem, o rodapé some, porque rodapé some, e a madrugada deixa de existir para o teste.

**Fora da conta, com nome.** A exclusão vira uma linha da tabela: o que saiu, por quê, quantas transações, quem autorizou, até quando. É o que Dora propõe. Custa a ela a boa vontade de Marisa por algumas semanas, e deixa os 3.600 casos abertos por mais um mês.

Marisa recusa a primeira versão da linha, que trazia o nome dela. Aceita a segunda, com o cargo e a data: "excluída até 28 de fevereiro, por decisão da diretoria de operações; motivo: reinício às 2h; efeito: 3.600 transações por mês sem par; proposta em estudo: mover o reinício". A meta aparece cumprida **com** a linha embaixo. Na reunião, a primeira pergunta do conselho é sobre a linha.

Lúcia muda o reinício para as 4h na semana seguinte. Leva uma tarde. Não resolve tudo: as transações das 4h são 200 por mês, e o par delas ainda falta. A linha diminui e continua na tabela.

### O que a pesquisa diz sobre deixar casos de fora
O sistema de saúde inglês paga clínicas por metas e permite **excluir** pacientes da conta, com motivo registrado. Existe por uma boa razão: não punir a clínica porque alguém recusou o tratamento. Tim Doran e colegas examinaram 8.229 clínicas no ano de 2008 a 2009. A exclusão mediana foi baixa, 2,7%. O motivo mais frequente era de organização, com 40,6%, e a recusa da pessoa vinha depois, com 30,1% [@doran2012, resumo].

O achado que serve a Dora está em outra linha. Clínicas que não tinham alcançado o máximo em um indicador excluíram mais no ano seguinte, com taxa 2,3 pontos acima das outras. Foi o fator de maior peso entre os examinados [@doran2012]. Quem assina não acusa. Diz que isso levanta a possibilidade de jogo com a regra, e que há explicações honestas, como passar a identificar melhor quem deveria ficar de fora [@doran2012].

A lição não é proibir exclusão. É que **excluir precisa deixar mais rastro do que incluir**: motivo, quantidade, autor, validade. Sem os quatro, ninguém distingue a exclusão justa da conveniente, nem quem a fez.

A transferência de clínicas para uma financeira é nossa.

::: debate Um degrau acima
**Como principal**, Dora perceberia que a briga nasceu meses antes, quando alguém escreveu "95% das trilhas" sem dizer *de quais*. Ela pediria que toda meta viesse com o denominador na mesma frase e com uma lista de exclusões que expira. E teria procurado Marisa na quinta, antes do comitê, com a pergunta "o que eu preciso saber sobre as 2h?".

**Quem dirige** lê outra coisa. A meta estava na avaliação de quatro pessoas, e uma delas tinha poder para definir o que contava. O conselho que cobra porcentagem ensina a escolher o denominador. E Lúcia sabia a causa havia dez anos. Uma diretora que quer a resposta barata pergunta, em voz alta e sem punir: "que regra antiga a gente obedece sem saber por quê?".
:::

## O rastro que protege também mostra a pessoa
A trilha completa de um pagamento é, vista de outro ângulo, o dia de alguém: onde comprou, a que horas acordou, para quem mandou dinheiro. E é também o dia de quem trabalha: quantas fichas Marta abriu, quanto demorou em cada uma.

Uma trilha criada para achar buracos escorrega para medir pessoas sem que ninguém decida isso. Três travas ajudam. Escreva **para que** a trilha serve, e trate outro uso como um pedido novo. Dê acesso à trilha por número de transação, e não por nome de pessoa, a quem só investiga falhas. E registre quem consultou a trilha, que é o acesso que os quatro prontuários esqueciam.

Se alguém pedir a trilha para avaliar o desempenho de uma equipe, o caminho é conversar com jurídico, gestão de pessoas e a própria equipe, **antes** da primeira consulta.

## Quando este teste não é o próximo passo
- **Sem caminho esperado escrito.** Sortear antes de listar os passos mede a memória de quem procura.
- **No meio de um incidente.** Aí o que vale é preservar e decidir, como em [aula:crisecyber].
- **Quando a transação é uma só e já está em disputa.** Isso é investigação de um caso, com jurídico, e não teste de controle.
- **Para comparar equipes.** O sistema antigo perde sempre, e Lúcia aprende a falar menos.

# agora
## Meia manhã para o primeiro teste
Você precisa de duas pessoas, uma lista e nenhuma ferramenta nova.

1. **Escolha um tipo de transação.** Um só. O mais comum, e não o mais importante.
2. **Escreva o caminho esperado** com quem opera cada passo. Pergunte onde começa e onde acaba. Anote quem discordou.
3. **Pergunte onde mora o raro.** Reinício, estorno, virada de mês, operação feita à mão. Reserve um terço da amostra para dois desses lugares.
4. **Sorteie na frente de alguém**, a partir de uma lista completa. Metade do começo do caminho, metade do fim.
5. **Marque o tempo** de cada busca. "Achamos em quatro horas" é um achado, mesmo que a trilha esteja completa.
6. **Relate em três números separados**: o sorteio comum, os reservados e o que ficou fora, com motivo e validade.
7. **Abra um item com dono** para cada buraco, e marque a próxima rodada antes de sair da sala.

O passo 5 costuma surpreender. Uma trilha que existe e leva dois dias para ser montada não ajuda quem está no telefone com o cliente.

::: exemplo A folha da Umbu, depois da segunda rodada
"**Transação:** transferência saindo da conta. **Caminho esperado:** versão 3, assinada por Caetano e Lúcia. **Sorteio comum:** 28 de 30. **Reservadas, 2h às 3h:** 21 de 30. **De trás para a frente:** 10 de 10. **Fora da conta:** nada. **Tempo mediano para montar uma trilha:** 9 minutos; a pior, 52. **Aberto:** gravar o par antes da chamada, Caetano, 31 de janeiro. **Próxima:** 26 de janeiro, sorteio por Dora."
:::

## Exercícios
::: exercicio 1. Qual dos três rastreamentos?
Para cada pedido, diga se ele pede rastreamento de desempenho, trilha de auditoria ou histórico da mudança. (a) "Por que os pagamentos ficaram lentos às 18h?" (b) "Quem mudou a regra de tarifa, e a pedido de quem?" (c) "O cliente diz que não fez esta transferência." (d) "Que fração das transferências passa por mais de uma tentativa?"
:::
::: solucao
(a) Desempenho; uma amostra serve. (b) Histórico da mudança. (c) Trilha de auditoria; a transação específica precisa estar lá. (d) As duas primeiras podem responder. Uma amostra dá a fração, com margem de erro. A trilha dá o número exato e custa mais para consultar. Quem respondeu "trilha" para tudo está pagando guarda de anos por uma pergunta de semanas.
:::

::: exercicio 2. O dobro de clientes
A Umbu dobra o movimento e, no mesmo mês, acerta os relógios: a janela de busca cai de 6 para 2 segundos. Para pagamentos de R\$ 50, 5% do total, quantos sósias há em média, antes e depois? Procurar por semelhança ficou melhor?
:::
::: solucao
Antes: $4 \times 0{,}05 \times 6 = 1{,}2$. Depois: $8 \times 0{,}05 \times 2 = 0{,}8$. Melhorou, e a chance de não ter nenhum sósia foi de 30% para $e^{-0{,}8} \approx 45\%$. Mais da metade das buscas ainda encontra companhia. O método segue servindo de pista. Uma resposta completa nota que o ganho veio do relógio e que o crescimento já comeu parte dele.
:::

::: exercicio 3. A média que melhorou
Em novembro, a mediana das falhas corrigidas era 25 dias. Em dezembro, 9 dias. A equipe comemora. Escreva duas histórias diferentes compatíveis com os números, uma boa e uma ruim, e a pergunta que as separa.
:::
::: solucao
Boa: a correção automática entrou, e tudo passou a andar mais depressa. Ruim: em dezembro a equipe só tocou nas falhas novas e fáceis, e as velhas ficaram paradas; a mediana das corrigidas caiu **porque** o difícil saiu da conta. A pergunta: *quantas estavam abertas no fim de cada mês, e qual a idade delas?* Vale um ponto extra para quem pede a escada de "Veja acontecer", com as abertas dentro.
:::

::: exercicio 4. O estoque da casa
Chegam 40 falhas por mês e a equipe fecha 20% das abertas. (a) Em que estoque a fila se acalma? (b) Um mutirão fecha 100 em um fim de semana. Onde estará a fila um ano depois? (c) Aposentar um sistema corta as chegadas para 30. E agora?
:::
::: solucao
(a) $40 \times 0{,}8 / 0{,}2 = 160$. (b) No mesmo lugar, quase: a distância até 160 encolhe por $0{,}8$ a cada mês, e $0{,}8^{12} \approx 0{,}07$. Das 100 fechadas, a vantagem que resta é de 7. (c) $30 \times 4 = 120$, e fica assim. Desligar um sistema rendeu 40 falhas a menos, para sempre; o mutirão rendeu 7, por um ano. O mutirão ainda pode valer, se as 100 forem as mais perigosas. A fórmula conta falhas, e não perigo.
:::

::: exercicio 5. Responda a Marisa
Escreva a resposta de Dora à ligação de sexta-feira, em até seis linhas, para ser dita ao telefone. Depois troque com alguém e corrija com a régua, de 0 a 5.
:::
::: solucao
Um ponto para cada item: (1) reconhece uma razão verdadeira de Marisa, com o fato, e não com elogio; (2) diz o que está em jogo na madrugada, na língua de quem é afetado; (3) recusa o rodapé com motivo; (4) oferece a exclusão com autor, quantidade e validade; (5) pergunta algo que Marisa sabe e Dora não.

Uma resposta que vale 5: "Você tem razão que a janela existe, e que ninguém reservou gente para isso. Às 2h10 entra a folha de três empresas; se um salário sumir ali, hoje não consigo dizer onde parou. Rodapé eu não assino, porque no ano que vem ele some. Consigo pôr fora da meta, em uma linha com a diretoria, os 3.600 casos e 28 de fevereiro. O que o conselho já ouviu sobre essa janela?"

Perde ponto quem acusa ("você quer esconder") e quem cede sem dizer o preço.
:::

::: exercicio 6. Até quando guardar o par?
A tabela de pares da Umbu liga transferências comuns, transferências por Pix e consultas de saldo. Alguém propõe apagar tudo o que tiver mais de cinco anos, "porque a resolução fala em cinco". Responda em um parágrafo, com o prazo que você proporia para cada tipo.
:::
::: solucao
Os cinco anos da resolução são de outros documentos, como o resultado do teste de intrusão. Para trilhas, ela manda definir o prazo conforme o tipo de processamento. Transferência é operação, com registro de pelo menos dez anos a partir do ano seguinte; o par acompanha. No Pix, as mensagens com o canal também têm dez anos. A consulta de saldo não move dinheiro: não achamos número escrito, e um prazo curto, decidido com o jurídico e com motivo anotado, protege melhor a pessoa. Resposta forte lembra de excluir da limpeza o que estiver em investigação.
:::

## Um caso de qualificação: três relatórios sobre o mesmo mês
A Cooperativa Mandacaru, de crédito e fictícia, recebe três relatórios na mesma manhã.

**Auditoria interna.** "Sorteamos 40 transações do aplicativo. 40 trilhas completas."

**Atendimento.** "Onze clientes reclamaram de débito que não reconhecem. Em sete, achamos a transação no sistema antigo e **nenhum** número de rastreio."

**Segurança.** "93% das falhas críticas corrigidas no prazo de 7 dias. Restam 3 abertas, todas no servidor que liga a cooperativa ao sistema antigo, há 210 dias. Aceitas como risco em maio."

A diretora pergunta: "A auditoria diz que está tudo certo. O que está errado com os outros dois?"

1. Os três podem ser verdadeiros ao mesmo tempo? Mostre como.
2. Que teste você faz hoje, antes de qualquer reunião?
3. O número de 93% deve mudar? Como?
4. O que você diz à diretora em um minuto?
5. Que decisão não é sua?

::: solucao
**(1)** Podem. A auditoria sorteou a partir do aplicativo; transação que nasce no sistema antigo nunca entra no sorteio. Os sete casos são do tipo "ninguém pediu". O achado da segurança diz por onde alguém **poderia** ter entrado; não prova que entrou.

**(2)** O teste de volta, já: pegue os registros do sistema antigo de um dia e procure o par de cada um. Se houver milhares sem par, é provável um caminho legítimo que ninguém listou, como tarifa ou ajuste. Se houver sete, a hipótese de fraude sobe. Antes disso, **preserve** os registros do servidor.

**(3)** O 93% está certo para o que mede. Falta dizer, na mesma linha: três abertas há 210 dias, no ponto mais exposto, com aceite de maio. Pergunte se o aceite tinha prazo e se quem aceitou sabia das reclamações. Aceite dado sem um fato que hoje existe precisa ser refeito.

**(4)** "Os três estão certos e olham para lados diferentes. Há dinheiro saindo sem ordem registrada em pelo menos sete casos, e uma falha antiga no caminho. Não sei ainda se uma coisa causou a outra. Em quatro horas eu digo quantos casos são. Até lá, recomendo tratar como incidente."

**(5)** Declarar crise, avisar o Banco Central, avisar clientes e desligar o servidor têm donos designados. O seu papel é levar o fato a eles na mesma hora.

**Critérios de correção.** Excelente: vê que a origem do sorteio explica a contradição, propõe o teste de volta com as duas interpretações do resultado e preserva a prova. Bom: percebe que os relatórios têm escopos diferentes e investiga, sem o sentido contrário. Insuficiente: escolhe em qual relatório acreditar, ou conclui que houve invasão. Uma resposta defensável pode começar por desligar o servidor, se disser quem autoriza e o que se perde de prova.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Excluir casos de um teste de controle por escrito, com autor e validade, muda quantos casos são excluídos?

**Desenho.** Vinte a trinta equipes de uma ou mais organizações, sorteadas em dois grupos. As duas relatam o mesmo indicador por quatro meses. Em uma, a exclusão é uma nota livre. Na outra, uma linha com motivo, quantidade, autor e data de fim.

**Dado.** Quantidade excluída por mês; quantas exclusões chegam ao fim; o que uma auditoria cega acha entre os excluídos.

**Ameaças.** As equipes conversam entre si. Saber do estudo muda o comportamento. E excluir **menos** pode ser pior, se as pessoas deixarem de excluir o que era justo; por isso a auditoria cega. Com trinta equipes, só um efeito grande aparece.

**Cuidado.** O resultado individual não vai para a avaliação de ninguém, e isso está assinado antes de começar.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Por quê |
|---|---|---|
| A norma pede trilha fim a fim, prazo por tipo e guarda segura, e não traz número de dias para corrigir | Firme | Texto lido em 30 de dezembro de 2026 |
| Procurar por semelhança erra mais nos valores populares e piora com o crescimento | Provado, com chegadas ao acaso | Chegadas em onda pioram o quadro |
| Olhar só as falhas corrigidas encurta o prazo | Provado, se o tempo de observação não depende do tempo de correção | Se dependem, o tamanho do erro muda |
| Fechar uma fração fixa mantém um estoque fixo | Provado no modelo | Chegadas e equipe reais variam |
| Registros de sistemas prontos costumam omitir a consulta | Observado em quatro programas de saúde, até 2014 | Não é medida do setor financeiro |
| Corrigir pela nota de gravidade gasta muito com o que ninguém explora | Bem apoiado | "Explorado" depende de quem observa |
| Exclusão com autor e validade reduz o jogo com a meta | **Aposta da aula** | Apoiada em raciocínio, sem experimento |

**Até onde lemos.** Dos estudos citados, a dissertação de Pernambuco, a tese do Ceará e o artigo de Delft foram lidos no resumo. O de King e Williams, nos slides da própria dupla. Os números sobre bancos brasileiros são declarações das instituições.

## O que está em disputa
::: debate Guardar tudo ou guardar o que se sabe usar?
**Guarde tudo.** Ninguém sabe hoje a pergunta de amanhã. O armazenamento ficou barato, e o registro que não existe não se compra depois. No Dapper, o custo que mais pesou foi o da coleta em um sistema em produção, e a saída foi a amostra [@sigelman2010]. Para trilha de dinheiro, a amostra não é opção.

**Guarde o que tem uso escrito.** Cada linha com nome de pessoa é um risco e pede motivo na lei [@lgpd2018, art. 16]. Um depósito enorme e ilegível dá a sensação de controle, e a consulta demora dias. Oitenta linhas por clique escondem melhor do que nenhuma.

**A nossa posição.** Dos fatos sobre a transação, tudo, pelo prazo mais longo que ela exige. Do detalhe técnico, pouco e por pouco tempo. E uma prova trimestral de que alguém consegue ler o que está lá.
:::

::: debate Corrigir pela nota, pela previsão ou pelo que já aconteceu?
A nota de gravidade é pública e estável, e manda corrigir muito. A previsão estatística acerta mais com menos trabalho, e precisa ser refeita e explicada. Francisco da Ponte, em tese na Universidade Federal do Ceará, argumenta que usar uma medida só exagera o risco, e propõe treinar um modelo com o julgamento de especialistas da própria organização, explicando depois cada recomendação [@ponte2023]. A lista do que já é explorado é a mais certeira e chega **tarde**, por definição: alguém foi a primeira vítima.

As três se combinam. O desacordo de verdade é sobre quem responde quando a regra deixa passar. "O modelo mandou esperar" não é uma pessoa.
:::

## Perguntas abertas, e como investigar cada uma
**Quanto de uma trilha real está certo?** Achamos medidas de presença e quase nenhuma de identidade, isto é, de registros ligados à transação errada. Método: plantar transações conhecidas em um ambiente de teste, com tentativas repetidas e quedas, e comparar o caminho montado com o verdadeiro. Ameaça: o ambiente de teste não tem a hora do salário.

**Quem acompanha menos falhas fica pior?** No estudo de Delft, reduzir o que se lê em até 95% pareceu racional, porque ninguém lembrava de incidente causado por isso [@desmale2023]. Memória é prova fraca: a organização pode não saber por onde entraram. Método: cruzar, por alguns anos, o que cada uma deixou de ler com a causa apurada dos incidentes. Ameaça: quem lê menos também investiga menos.

**A coordenação encolhe?** Se um quarto das causas de atraso é espera entre equipes [@dissanayake2022, p. 12], uma janela fixa combinada por trimestre deveria encurtar a fila. É testável com um antes e depois em duas áreas, uma de cada vez.

## O que faria esta aula mudar de conselho
Se o Banco Central publicar requisitos técnicos sobre trilhas ou prazos de correção, como o artigo 24 permite [@cmn4893, art. 24, V], os números da casa cedem lugar aos dele. Se um estudo com instituições financeiras mostrar que as trilhas ligadas por semelhança erram pouco na prática, a tabela de pares perde parte do valor. E se a exclusão com autor e validade se mostrar só mais uma formalidade, a linha de Dora precisa de outro desenho.

## Leve isto para segunda-feira
- Quem escreveu o caminho esperado, e onde ele começa?
- O sorteio parte só do começo? O que ninguém pediu e mesmo assim aconteceu?
- Quais são os três lugares raros, e quantas da amostra são deles?
- As falhas **abertas** têm que idade?
- O que está fora da conta, por ordem de quem, até quando?
- A ação da pessoa mais poderosa daqui, ontem, está escrita em um lugar que ela não alcança?
