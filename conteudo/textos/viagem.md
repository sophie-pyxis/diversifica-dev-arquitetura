# ideia
## Voltar no tempo é ainda não ter jogado fora
A primeira passada mostrou que cada commit deixa uma versão. O log guarda **listas de arquivos**, e a aula [aula:tabelaaberta] explica como ele faz isso. Aqui interessa o que acontece depois: por quanto tempo uma lista antiga continua servindo, e quanto custa fazê-la durar.

::: definicao Vida de um arquivo e versão
Um arquivo de dados entra na tabela na versão $e$ e sai na versão $s$. Se ainda está em uso, $s = \infty$. A **versão** $v$ é o conjunto dos arquivos com $e \le v < s$.

A versão $v$ **abre** se duas condições valem ao mesmo tempo: o log ainda permite montar a lista dela, e todos os arquivos dessa lista ainda estão no disco.
:::

A regra $e \le v < s$ é a mesma que [aula:mvcc] usa para linhas. O que muda é quem decide a hora da faxina. Um banco sabe quais fotografias estão abertas e não apaga o que elas veem. Uma tabela sobre arquivos é lida por programas que ela não conhece. Na falta dessa informação, ela usa um **relógio**: espera um prazo e apaga. Toda a aula nasce dessa troca de conhecimento por tempo.

E são dois relógios, um para cada condição. Na documentação da Databricks, o histórico do log dura 30 dias por padrão, e os arquivos que saíram da tabela podem ser apagados depois de 7 [@databrickshist]. Para voltar um mês, os dois precisam chegar lá. A mesma página avisa de um limite mais novo: em versões recentes do produto, pedir uma versão mais velha que o prazo dos arquivos é recusado, mesmo que eles ainda existam.

## Três gestos que recebem o mesmo nome
**Ler** uma versão antiga não muda nada, e outra pessoa lê a atual no mesmo instante. **Restaurar** grava um commit novo com a lista antiga, e todo mundo passa a ver o passado como presente. **Copiar** leva o conteúdo daquela versão para outra tabela, com vida própria. Os três usam os mesmos arquivos velhos. Só o terceiro deixa de depender deles, se a cópia for dos dados, e não da lista.

## A máquina do tempo de 1987 arquivava em vez de apagar
A ideia tem quase quarenta anos. No projeto POSTGRES, Michael Stonebraker propôs um armazenamento em que nenhum dado é sobrescrito, e uma linguagem em que se pergunta o salário de alguém **em um instante** ou em um intervalo [@stonebraker1987, p. 1 e 4-5].

Repare em duas escolhas daquele texto. A primeira: o processo chamado de aspirador, *vacuum cleaner*, não existia para apagar. Ele levava os registros vencidos do disco caro para um arquivo em disco óptico, e o comando dizia a idade: `vacuum EMP after "30 days"` [@stonebraker1987, p. 7-8]. A segunda: cada tabela recebia, ao ser criada, uma de três etiquetas: sem histórico, histórico pouco usado ou histórico muito usado [@stonebraker1987, p. 6]. Alguém tinha de responder, tabela por tabela, se o passado dela importava.

O recurso não sobreviveu. A documentação do PostgreSQL 6.4 informa que ele deixou de existir na versão 6.2 e dá três motivos: desempenho, espaço ocupado e um arquivo de horários que crescia sem parar. Quem precisasse do passado podia guardá-lo com gatilhos, sem cobrar isso dos outros [@postgres64].

Trinta anos depois a ideia voltou por outra porta. Em armazenamento de objetos, arquivos não são alterados no lugar, então a versão antiga já está lá. Armbrust e colegas dão os motivos de quem usava: cargas que davam errado e precisavam ser desfeitas, e treinos de modelo que precisavam repetir os dados de antes [@armbrust2020, p. 3417]. O nome `VACUUM` ficou, e o sentido mudou. **O de 1987 mudava o passado de lugar; o de hoje o destrói.** E as três etiquetas viraram um número padrão, igual para todas as tabelas. Essa última comparação é desta aula, e a cena de "Quebre de propósito" mostra o que ela custa.

## Vizinhos com que a viagem se confunde
| Mecanismo | Pergunta que responde | O que ele não faz |
|---|---|---|
| Viagem no tempo | o que **a tabela dizia** naquele dia? | durar além do prazo |
| Dimensão com vigência, [aula:scd] | o que **valia no mundo** naquele dia? | desfazer uma carga errada |
| Lançamento com duas datas, [aula:fato] | o que valia, segundo o que sabíamos? | sair de graça: alguém modela isso |
| Cópia de segurança | como refaço tudo se o lugar sumir? | responder rápido a uma pergunta |

A primeira e a segunda linha brigam com frequência. O laboratório mede um poço em janeiro e, em março, corrige a medida. A viagem para fevereiro mostra o valor **errado**, porque era o que a tabela dizia. É ótimo para explicar um relatório antigo, e péssimo para estudar o poço. Quanto à última linha, a própria documentação desaconselha usar o histórico como arquivo de longo prazo [@databrickshist]. Quem apaga a pasta apaga a tabela e todas as versões juntas.

# imagine
## A caixa do coral guarda folhas, e não cadernos
A analogia acerta no essencial: o passado ocupa lugar, tem prazo, e juntar folhas soltas é outro trabalho. Ela engana em três pontos.

**A caixa não tem cópias inteiras.** Uma folha que não mudou desde março serve ao caderno de março e ao de hoje, e existe uma vez só. Por isso o espaço do passado não depende de quantos ensaios houve. Depende de quantas folhas foram **trocadas**.

**Quem esvazia a caixa não vê quem está cantando.** Se alguém ensaia com o caderno de março, a pessoa da limpeza não tem como saber. Ela olha a data e confia que ninguém demora tanto.

**A data é a do dia em que guardaram.** Se o coral muda de sede e refaz as etiquetas, todas passam a dizer o dia da mudança. As folhas continuam certas, e a pergunta "como cantamos em março?" perde a resposta.

# preveja
## A versão mais velha não é a primeira a sumir
Uma tabela recebe três dias de dados, perde o dia 2 e recebe o dia 4. Depois, a limpeza apaga o que saiu da lista, sem prazo nenhum. São cinco versões, de 0 a 4. Antes de rodar, aposte: quais ainda abrem?

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/pocos"


def gravar(dia):
    linha = pa.table({"dia": [dia], "nivel": [dia * 10]})
    write_deltalake(CAMINHO, linha, mode="append")


def abre(versao):
    tabela = DeltaTable(CAMINHO, version=versao)
    try:
        lida = tabela.to_pyarrow_table(engine="datafusion")
        return f"{lida.num_rows} linhas"
    except Exception:
        return "não abre"


for dia in (1, 2, 3):
    gravar(dia)
DeltaTable(CAMINHO).delete("dia = 2")
gravar(4)
DeltaTable(CAMINHO).vacuum(
    retention_hours=0,
    dry_run=False,
    enforce_retention_duration=False,
)
for versao in range(5):
    print("versão", versao, abre(versao))
```

A maioria das pessoas espera uma linha de corte: daqui para trás, nada. O que aparece é um **buraco**. A versão 0 abre, a 1 e a 2 não, e a 3 abre. A versão 0 só precisa do arquivo do dia 1, que continua em uso até hoje. As versões 1 e 2 precisam do arquivo do dia 2, o único apagado.

Idade não quebra versão. O que quebra é ter dependido de um arquivo que **saiu**.

## Outras três apostas que falham
**"Só acrescento linhas, então o meu passado some em sete dias."** Se nada sai da lista, nada é apagado, e a limpeza não fecha versão nenhuma. O outro relógio continua andando: quando o log antigo é removido, a lista se perde.

**"Compactar não apaga nada, então não mexe no passado."** Não apaga na hora. Mas tira da lista todos os arquivos que juntou, e o prazo de todos eles começa a correr no mesmo minuto. No exemplo acima, compactamos e limpamos outra vez: todas as versões anteriores à compactação pararam de abrir, inclusive a 0. Em uma tabela que só cresce, quem fecha o passado costuma ser a manutenção.

**"Prazo curto só prejudica quem viaja no tempo."** Também atinge quem grava **agora**. Um programa escreve os arquivos primeiro e os anuncia no commit. Enquanto não anuncia, eles são iguais a lixo. A documentação recomenda ao menos 7 dias e cita os trabalhos que duram dias como razão [@databricksvac].

# rodar
## O prazo conta da saída, e não do nascimento
O buraco da parte anterior tem uma regra exata. Suponha que a limpeza passe o tempo todo e apague cada arquivo $R$ dias depois que ele saiu da tabela.

::: teorema Quando uma versão deixa de abrir
Seja $\tau_f$ o dia em que o arquivo $f$ saiu. A versão $v$ abre até o dia
$$ D_v = R + \min_{f \in v} \tau_f $$
em que o mínimo corre sobre os arquivos de $v$ que já saíram. Se nenhum saiu, ela continua abrindo. Em consequência, **toda versão que esteve em vigor em algum momento dos últimos $R$ dias abre**.
:::
::: demonstracao
A versão abre enquanto todos os seus arquivos existem. O arquivo $f$ existe até $\tau_f + R$. O primeiro a sumir decide, e é o de menor $\tau_f$.

Para a consequência, seja $v$ a versão em vigor em um instante $t$, com $t > \text{hoje} - R$. Os arquivos de $v$ estavam todos em uso em $t$. Então cada um saiu depois de $t$, ou não saiu. Logo $\tau_f + R > t + R > \text{hoje}$, e todos existem.
:::

```svg alt="Quatro arquivos como barras ao longo de cinco versões; o do dia 2 foi apagado, e só as versões 1 e 2, que dependiam dele, não abrem" legenda="Leia por coluna. Uma versão abre quando todas as barras que passam por ela existem. O buraco fica no meio, e não no começo."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">Vida de cada arquivo, por versão</text><rect x="156" y="38" width="120" height="152" fill="#fb8b8b" opacity=".16"/><text x="12" y="63" fill="#e6edf3" font-size="15" text-anchor="start">dia 1</text><rect x="98" y="44" width="296" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="12" y="99" fill="#e6edf3" font-size="15" text-anchor="start">dia 2</text><rect x="158" y="80" width="116" height="26" rx="6" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="12" y="135" fill="#e6edf3" font-size="15" text-anchor="start">dia 3</text><rect x="218" y="116" width="176" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="12" y="171" fill="#e6edf3" font-size="15" text-anchor="start">dia 4</text><rect x="338" y="152" width="56" height="26" rx="6" fill="#34d399" opacity=".85"/><text x="216" y="99" fill="#fb8b8b" font-size="15" text-anchor="middle">apagado</text><text x="126" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">0</text><text x="126" y="232" fill="#34d399" font-size="15" text-anchor="middle">abre</text><text x="186" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="186" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">não</text><text x="246" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="246" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">não</text><text x="306" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">3</text><text x="306" y="232" fill="#34d399" font-size="15" text-anchor="middle">abre</text><text x="366" y="210" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">4</text><text x="366" y="232" fill="#34d399" font-size="15" text-anchor="middle">abre</text><text x="12" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">versão</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M96 194H396"/></circle></svg>
```

O teorema separa a **garantia** da **sorte**. A garantia cobre a janela de $R$ dias. Fora dela, uma versão pode abrir porque ninguém trocou os arquivos dela, e deixa de abrir no dia em que alguém trocar. O programa cria 200 tabelas em que correções atingem os dias recentes e confere as duas coisas.

```python rodar
import random

PRAZO = 7


def aberta(versao, vidas, hoje):
    return all(
        saiu is None or saiu + PRAZO > hoje
        for entrou, saiu in vidas
        if entrou <= versao and (saiu is None or versao < saiu)
    )


def sortear(dias, sorte):
    vidas = [[0, None]]
    for dia in range(1, dias + 1):
        if sorte.random() < 0.3:
            vivas = [v for v in vidas if v[1] is None]
            sorte.choice(vivas[-3:])[1] = dia
        vidas.append([dia, None])
    return vidas


def conferir(tabelas, dias, sorte):
    falhas = sobras = buracos = 0
    for _ in range(tabelas):
        vidas = sortear(dias, sorte)
        abre = [aberta(v, vidas, dias) for v in range(dias + 1)]
        falhas += not all(abre[dias - PRAZO :])
        sobras += sum(abre[: dias - PRAZO])
        pares = zip(abre, abre[1:])
        buracos += any(velha and not nova for velha, nova in pares)
    return falhas, sobras, buracos


falhas, sobras, buracos = conferir(200, 40, random.Random(4))
print("tabelas em que a garantia de 7 dias falhou:", falhas)
print("versões mais velhas que ainda abrem, em 6.600:", sobras)
print("tabelas com buraco no passado, em 200:", buracos)
```

A garantia nunca falhou. Quase metade das versões mais velhas ainda abria, e em **todas** as tabelas havia uma versão antiga boa seguida de uma mais nova quebrada. É assim que nasce a frase "ontem eu consegui abrir a de fevereiro". Ela estava certa ontem, e não prometia nada sobre hoje. Agora se entende por que um produto recusa o pedido fora do prazo mesmo quando os arquivos existem [@databrickshist]: uma recusa sempre igual confunde menos do que um acerto por acaso. Essa leitura do motivo é desta aula.

## Um prazo só é seguro para quem é mais rápido do que ele
::: teorema Prazo e duração
Se toda leitura e toda gravação dura menos que $R$, a limpeza não atrapalha nenhuma que comece na versão atual. Se alguma pode durar mais que $R$, há um momento de limpeza que a quebra.
:::
::: demonstracao
Uma leitura começa no dia $t$, na versão atual, e termina antes de $t + R$. Seus arquivos estavam em uso em $t$, então nenhum é apagado antes de $t + R$. Uma gravação cria os arquivos depois de começar e os anuncia antes de completar $R$, e um arquivo sem anúncio só é apagado quando a sua idade passa de $R$.

Na outra direção, tome uma leitura que dura mais que $R$ e deixa um arquivo para o fim. Logo depois do começo, alguém o substitui. Em $R$ dias ele é apagado, e a leitura ainda não chegou nele.
:::

Oh e colegas chamam isso de limite dos formatos abertos: a segurança depende de um prazo, e um trabalho mais longo que o prazo perde os arquivos no meio [@oh2026, p. 6]. Eles propõem devolver à tabela o conhecimento que o banco tem. Quem lê registra uma **sessão** que aponta para a versão, e a sessão expira se o programa parar de dar sinal [@oh2026, p. 7]. É um protótipo, e só protege quem aceita se registrar.

Enquanto isso não chega à sua ferramenta, a regra prática é medir. Ache o trabalho mais longo do mês, inclusive o que roda uma vez por trimestre, e ponha o prazo com folga acima dele. Leia o prazo de 7 dias como uma suposição sobre **você**.

Há mais um detalhe na hora de limpar. No pacote desta aula, o modo comum só olha o que o log conhece. Pusemos na pasta um arquivo solto, como o de uma carga que morreu no meio: o modo comum listou 5 arquivos a apagar, e o completo, 6. O modo leve da Databricks tem o mesmo ponto cego, dito na documentação [@databricksvac]. Quem usa só o leve acumula restos de cargas mortas.

## Compactar tem três preços, e as políticas trocam um pelo outro
Uma tabela recebe um arquivo pequeno por dia, durante um ano. O que se faz com eles?

- **Nunca** juntar: 365 arquivos para abrir.
- Juntar **tudo**, todo dia: um arquivo só.
- **Dobrar**: juntar só arquivos do mesmo tamanho, como quem soma em binário. Dois de 1 viram um de 2, dois de 2 viram um de 4.
- Juntar os pequenos **até um alvo**, aqui de 8 dias, e não tocar mais no que ficou pronto.

O programa conta os arquivos que sobram, o volume reescrito no ano e o volume velho que ainda ocupa o disco com prazo de 30 dias. A unidade é o arquivo de um dia.

```python rodar
def nunca(arquivos):
    return arquivos, 0


def tudo(arquivos):
    total = sum(arquivos)
    return [total], total if len(arquivos) > 1 else 0


def dobrar(arquivos):
    novo, pilha = arquivos[-1], arquivos[:-1]
    inicio = novo
    while pilha and pilha[-1] == novo:
        novo += pilha.pop()
    return pilha + [novo], novo if novo > inicio else 0


def ate_oito(arquivos):
    soltos = sum(a for a in arquivos if a < 8)
    if soltos < 8:
        return arquivos, 0
    return [a for a in arquivos if a >= 8] + [soltos], soltos


def simular(politica, dias, prazo):
    arquivos, por_dia = [], []
    for _ in range(dias):
        arquivos, reescrito = politica(arquivos + [1])
        por_dia.append(reescrito)
    return len(arquivos), sum(por_dia), sum(por_dia[-prazo:])


print("política  arquivos  reescrito  velhos no disco")
for politica in (nunca, tudo, dobrar, ate_oito):
    a, r, v = simular(politica, 365, 30)
    print(f"{politica.__name__:<9}{a:>9}{r:>11}{v:>17}")
```

```svg alt="Quatro políticas de compactação em um gráfico: quanto menos arquivos sobram, mais volume foi reescrito" legenda="Cada ponto é uma política, com o número de arquivos que sobram. As escalas crescem por multiplicação. Descer custa mais arquivos; ir para a esquerda custa reescrita."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M50 28V214H388" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="58" y="26" fill="#a9b7c6" font-size="15" text-anchor="start">reescrito no ano</text><text x="388" y="236" fill="#a9b7c6" font-size="15" text-anchor="end">arquivos no fim do ano</text><path d="M64 44 L152 123 L256 152 L354 204" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5" fill="none"/><circle cx="64" cy="44" r="9" fill="#fb8b8b"/><text x="80.0" y="49.0" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">tudo: 1</text><circle cx="152" cy="123" r="9" fill="#6aaeff"/><text x="168.07106546703258" y="116.88057685856174" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">dobrar: 6</text><circle cx="256" cy="152" r="9" fill="#34d399"/><text x="272.2892219277828" y="146.4203118936793" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">até 8: 50</text><circle cx="354" cy="204" r="9" fill="#c084fc"/><text x="338.0" y="209.0" fill="#c084fc" font-size="16" text-anchor="end" font-weight="700">nunca: 365</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M64 44 L152 123 L256 152 L354 204"/></circle></svg>
```

::: teorema O preço de juntar
Chegam $n$ arquivos de tamanho 1.
1. Juntar tudo a cada chegada reescreve $\frac{n(n+1)}{2} - 1$.
2. Dobrar deixa no máximo $\log_2 n + 1$ arquivos, e cada linha é reescrita no máximo $\log_2 n$ vezes.
3. Juntar até o alvo $A$ reescreve cada linha uma vez, e deixa cerca de $n/A$ arquivos.
:::
::: demonstracao
**(1)** Na chegada $t \ge 2$, o arquivo novo contém os $t$ dias. A soma $2 + 3 + \dots + n$ dá o resultado.

**(2)** Depois de $t$ chegadas, os tamanhos são potências de 2 distintas que somam $t$: é a escrita de $t$ em binário, com no máximo $\log_2 t + 1$ algarismos. Cada vez que uma linha é reescrita, o arquivo dela ao menos dobra. Ele começa em 1 e nunca passa de $n$, então dobra no máximo $\log_2 n$ vezes.

**(3)** Um arquivo que chegou ao alvo não é mais tocado, e os soltos só são juntados quando completam $A$.
:::

O item 2 é a transformação binária que Bentley e Saxe estudaram em 1980. Mathieu e colegas a retomam para os sistemas atuais e lembram que a troca entre quantos pedaços se lê e quanto se reescreve é a melhor possível, a menos de termos pequenos [@mathieu2024, p. 2]. O mesmo artigo mostra que uma política padrão de um sistema muito usado, o Bigtable, pode reescrever um volume **quadrático** mesmo com chegadas regulares [@mathieu2024, p. 6]. É a segunda linha da nossa tabela, em produção.

O custo no modelo deles é ler e reescrever. Falta a última coluna, porque eles não supõem que o velho fique guardado. Com viagem no tempo, **cada volume reescrito é pago outra vez, em disco, durante todo o prazo**. Juntar tudo por dia, com 30 dias de histórico, guarda 10.515 unidades velhas para uma tabela de 365. São 29 cópias da tabela inteira, todas com o mesmo conteúdo.

A quarta política é a que mais se parece com os produtos. O `OPTIMIZE` original mirava arquivos de 1 GB [@armbrust2020, p. 3418], e rodar de novo não acha o que juntar. De onde vem o tamanho do alvo é assunto de [aula:particao]. Se juntar compensa no seu caso é conta de [aula:numlake], e a resposta às vezes é não.

# linhas
## Linha 11: pedir um número e pedir uma data não são o mesmo pedido
`version=1` aponta para um commit. Uma data precisa ser traduzida: vale o último commit feito até aquele momento. A tradução depende de saber a que horas cada commit aconteceu, e essa hora pode estar em dois lugares.

Sem um recurso próprio, o Delta usa a hora de modificação do arquivo do log. Com o recurso *in-commit timestamps*, a hora vai escrita dentro do commit, sempre crescente [@deltaprotocolo, seção In-Commit Timestamps]. A diferença aparece no dia em que alguém copia a pasta para outro lugar.

```python rodar
from datetime import datetime


def versao_em(commits, pedido):
    antes = [v for v, hora in commits if hora <= pedido]
    return max(antes) if antes else "nenhuma"


def dia(d, h=0):
    return datetime(2026, 3, d, h)


original = [(0, dia(2, 8)), (1, dia(9, 8)), (2, dia(16, 8))]
copiado = [(v, dia(20, 10)) for v, _ in original]
pedido = dia(10)
print("log original:", versao_em(original, pedido))
print("log copiado, hora do arquivo:", versao_em(copiado, pedido))
print("dia 9, sem hora:", versao_em(original, dia(9)))
```

As três versões estão intactas. A pergunta "como estava no dia 10?" é que ficou sem resposta, porque todos os arquivos do log nasceram de novo no dia 20. A documentação descreve o mesmo defeito e recomenda o recurso para quem copia ou replica tabelas [@databrickshist].

A última linha traz outro cuidado. Quem pede "dia 9" pode receber a versão da véspera, porque o commit do dia 9 foi às 8h, e a data sem hora quer dizer meia-noite. Some a isso o fuso de quem pergunta. **Em relatório, guarde o número da versão, e não a data.** O número não muda com cópia, fuso nem relógio.

## Linha 9: juntar arquivos enquanto os outros trabalham
Compactar lê uma lista de arquivos, escreve o arquivo maior e pede ao log a troca. Entre a leitura e o pedido, a tabela andou. O que acontece depende do que mudou.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/amostras"


def gravar(poco):
    write_deltalake(CAMINHO, pa.table({"poco": [poco]}), mode="append")


def compactar(tabela):
    try:
        feito = tabela.optimize.compact()
        return f"juntou {feito['numFilesRemoved']} arquivos"
    except Exception as erro:
        return type(erro).__name__


for poco in range(6):
    gravar(poco)

tabela = DeltaTable(CAMINHO)
gravar(6)
print("chegou linha nova:", compactar(tabela))

for poco in range(7, 10):
    gravar(poco)
tabela = DeltaTable(CAMINHO)
DeltaTable(CAMINHO).delete("poco = 8")
print("apagaram uma linha:", compactar(tabela))
print("de novo, da versão atual:", compactar(DeltaTable(CAMINHO)))
```

Linhas novas não atrapalham: a troca só fala de arquivos antigos. Uma linha apagada atrapalha, porque um dos arquivos que a compactação leu já não vale. Se o pacote aceitasse a troca, a linha apagada **voltaria** dentro do arquivo grande. Ele recusa, e o trabalho feito vai para o lixo. O caminho é recomeçar da versão atual. O mecanismo que detecta isso é de [aula:tabelaaberta].

Quem perde a corrida costuma ser o trabalho maior. Gruenheid e colegas testaram duas formas de juntar arquivos com gravações ao mesmo tempo. Com a tabela inteira como unidade, 44 compactações entraram em conflito em quatro das horas do teste. Com unidades menores, nenhuma [@gruenheid2025, p. 9]. É uma carga sintética, e a soma das 44 é desta aula. A direção é geral: **junte partes que ninguém está mudando**, como dias já fechados, e em pedaços.

## Corrigir uma linha em cem mil troca mais da metade dos arquivos
O custo do passado depende da fração $w$ dos **arquivos** trocada por dia, e não da fração das linhas. As duas podem ser muito diferentes. Se cada linha é corrigida com probabilidade $q$, sem depender das outras, um arquivo de $m$ linhas escapa com probabilidade $(1-q)^m$. Então $w = 1 - (1-q)^m$. É a conta de páginas tocadas de [aula:mvcc], agora com arquivos de cem mil linhas.

```python rodar
LINHAS = 100_000  # em cada arquivo


def espalhadas(uma_em):
    return 1 - (1 - 1 / uma_em) ** LINHAS


print("corrigida uma em  arquivos trocados  tabelas em 30 dias")
for uma_em in (10_000_000, 1_000_000, 100_000, 10_000):
    w = espalhadas(uma_em)
    print(f"{uma_em:>16}{w:>19.0%}{1 + 30 * w:>20.1f}")
```

A coluna da direita supõe que cada correção regrava o arquivo e que o histórico dura 30 dias. Com uma linha corrigida em cada cem mil, espalhadas, 63% dos arquivos são regravados por dia, e a tabela com o seu passado ocupa quase vinte vezes o tamanho dela. As mesmas correções, vizinhas umas das outras, trocariam um arquivo em cem mil.

Daí saem duas alavancas. A primeira é a ordem: agrupar o que muda junto, tema de [aula:particao]. A segunda é não regravar. Um **vetor de exclusão** é um arquivo pequeno que lista as linhas que deixaram de valer. O arquivo grande fica no lugar, e quem lê desconta. A conta não some, e muda de hora: a leitura paga um pouco sempre, e a compactação paga a reescrita depois. Para quem pediu para ser apagado, há uma consequência séria. A linha "apagada" continua dentro do arquivo **atual**, e a documentação pede um passo próprio de reescrita antes da limpeza [@databricksvac].

## Nem toda versão merece o mesmo prazo
Um prazo único trata a versão que fechou o balanço igual à que durou quatro minutos na madrugada. A alternativa é guardar uma janela curta para tudo e, além dela, poucas versões escolhidas: os **marcos**.

::: teorema Quanto custam os marcos
A cada dia, cada arquivo é trocado com probabilidade $w$, sem depender dos outros. Guarda-se uma janela de $p$ dias e $K$ marcos, de $\Delta$ em $\Delta$ dias, o mais novo no começo da janela. O espaço esperado, em tamanhos da tabela, é
$$ 1 + w\,p + (K-1)\left(1 - (1-w)^{\Delta}\right) $$
Guardar tudo pelo mesmo período custa $1 + w\,\big(p + (K-1)\Delta\big)$, que nunca é menor.
:::
::: demonstracao
Conte por lugar da tabela, onde os arquivos se sucedem. Há 1 arquivo atual. Na janela, há $w\,p$ trocas em média, e cada uma deixa um arquivo velho guardado. O marco mais novo usa arquivos que ou estão em uso ou saíram dentro da janela, e não custa nada.

Tome um marco anterior. O arquivo dele só acrescenta espaço se não for o mesmo do marco seguinte, isto é, se houve alguma troca nos $\Delta$ dias entre os dois. Isso tem probabilidade $1 - (1-w)^{\Delta}$. Some os $K - 1$.

Guardar tudo retém cada troca do período, $w$ por dia. A comparação segue de $1 - (1-w)^{\Delta} \le w\Delta$, que é a chance de **alguma** troca limitada pela soma das chances.
:::

```python rodar
import random

JANELA, MARCOS, PASSO = 7, 12, 30


def formula(w):
    continuo = 1 + w * (JANELA + (MARCOS - 1) * PASSO)
    por_marco = 1 - (1 - w) ** PASSO
    return continuo, 1 + w * JANELA + (MARCOS - 1) * por_marco


def medir(w, sorte, arquivos=400):
    hoje = MARCOS * PASSO + JANELA
    datas = [hoje - JANELA - PASSO * i for i in range(MARCOS)]
    guardados = 0
    for _ in range(arquivos):
        nasceu = 0
        for dia in range(1, hoje + 1):
            if sorte.random() < w:
                recente = dia > hoje - JANELA
                marcado = any(nasceu <= m < dia for m in datas)
                guardados += recente or marcado
                nasceu = dia
    return 1 + guardados / arquivos


print("troca/dia  tudo  com marcos  simulado")
for w in (0.001, 0.01, 0.1):
    tudo, marcos = formula(w)
    s = medir(w, random.Random(8))
    print(f"{w:>9.1%}{tudo:>6.1f}{marcos:>12.1f}{s:>10.1f}")
```

```svg alt="Em cima, uma faixa contínua de um ano; embaixo, uma janela de sete dias com doze marcos mensais espaçados" legenda="A faixa de cima guarda cada troca. A de baixo guarda uma fotografia por mês e os últimos dias inteiros, por um terço do espaço."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Guardar tudo por um ano</text><rect x="20" y="36" width="360" height="40" rx="6" fill="#fb8b8b" opacity=".75"/><text x="200" y="62" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">34,7 tabelas</text><text x="12" y="112" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Janela de 7 dias e 12 marcos</text><path d="M20 152H380" stroke="#a9b7c6" stroke-width="3"/><rect x="336" y="126" width="44" height="52" rx="6" fill="#34d399" opacity=".85"/><g><path d="M336 126V178" stroke="#facc15" stroke-width="4"/><circle cx="336" cy="126" r="6" fill="#facc15"/></g><g><path d="M308 126V178" stroke="#facc15" stroke-width="4"/><circle cx="308" cy="126" r="6" fill="#facc15"/></g><g><path d="M279 126V178" stroke="#facc15" stroke-width="4"/><circle cx="279" cy="126" r="6" fill="#facc15"/></g><g><path d="M250 126V178" stroke="#facc15" stroke-width="4"/><circle cx="250" cy="126" r="6" fill="#facc15"/></g><g><path d="M222 126V178" stroke="#facc15" stroke-width="4"/><circle cx="222" cy="126" r="6" fill="#facc15"/></g><g><path d="M194 126V178" stroke="#facc15" stroke-width="4"/><circle cx="194" cy="126" r="6" fill="#facc15"/></g><g><path d="M165 126V178" stroke="#facc15" stroke-width="4"/><circle cx="165" cy="126" r="6" fill="#facc15"/></g><g><path d="M136 126V178" stroke="#facc15" stroke-width="4"/><circle cx="136" cy="126" r="6" fill="#facc15"/></g><g><path d="M108 126V178" stroke="#facc15" stroke-width="4"/><circle cx="108" cy="126" r="6" fill="#facc15"/></g><g><path d="M80 126V178" stroke="#facc15" stroke-width="4"/><circle cx="80" cy="126" r="6" fill="#facc15"/></g><g><path d="M51 126V178" stroke="#facc15" stroke-width="4"/><circle cx="51" cy="126" r="6" fill="#facc15"/></g><g><path d="M22 126V178" stroke="#facc15" stroke-width="4"/><circle cx="22" cy="126" r="6" fill="#facc15"/></g><text x="20" y="204" fill="#facc15" font-size="15" text-anchor="start">um marco por mês</text><text x="380" y="204" fill="#34d399" font-size="15" text-anchor="end">7 dias</text><text x="200" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">12,2 tabelas, com 10% de troca ao dia</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M20 152H380"/></circle></svg>
```

São doze marcos mensais, contra guardar o ano inteiro. Se a tabela quase não troca arquivos, os dois custam o mesmo, e a escolha fina é trabalho sem prêmio. Se 10% trocam por dia, os marcos custam um terço. O motivo está na fórmula: cada marco custa no máximo **uma** tabela, por mais que ela tenha mudado no caminho.

Os formatos tratam isso de jeitos diferentes. O Iceberg tem etiquetas gravadas na própria tabela: um nome aponta para uma versão e carrega o próprio prazo de validade [@icebergspec, seções Snapshot References e Snapshot Retention Policy]. O pacote desta aula aceita a lista na hora de limpar:

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/boletim"
for mes in range(1, 7):
    dados = pa.table({"poco": [17], "valor": [mes * 10]})
    write_deltalake(CAMINHO, dados, mode="overwrite")


def abrem():
    boas = []
    for v in range(DeltaTable(CAMINHO).version() + 1):
        tabela = DeltaTable(CAMINHO, version=v)
        try:
            tabela.to_pyarrow_table(engine="datafusion")
            boas.append(v)
        except Exception:
            pass
    return boas


print("antes:", abrem())
apagados = DeltaTable(CAMINHO).vacuum(
    retention_hours=0,
    enforce_retention_duration=False,
    dry_run=False,
    keep_versions=[0, 3],
)
print("arquivos apagados:", len(apagados))
print("depois:", abrem())
```

As versões 0 e 3 sobreviveram, e as que não estavam na lista fecharam. A 5 era a atual, e a 6 e a 7 são registros da própria limpeza. Há duas armadilhas. A lista não fica escrita na tabela: a próxima pessoa que limpar sem ela apaga os marcos. E o log tem o seu prazo. Em outro teste, guardamos os arquivos e deixamos o pacote remover o log vencido; as versões antigas passaram a responder que não existem. Os dados estavam no disco, sem ninguém que soubesse quais eram.

Por isso, para um prazo de anos, **copie os dados do marco para uma tabela própria**. Custa mais espaço e não depende de ninguém lembrar.

## Repetir o número de ontem pede mais do que a versão
Fixar a versão é condição necessária para refazer um relatório. Não é suficiente. Faltam:

- **a versão de todas as tabelas lidas.** Vendas na versão 40 e preços na versão de hoje dão um terceiro número, que nunca foi publicado. É o corte coerente de [aula:htap];
- **o programa e os seus parâmetros**, na versão que rodou;
- **as bibliotecas**, porque um arredondamento muda entre duas edições;
- **o que não vem da tabela**: a data de hoje dentro da consulta, um sorteio sem semente, um empate resolvido pela ordem dos arquivos. Compactar muda essa ordem.

João Felipe Pimentel e colegas, na Universidade Federal Fluminense, tentaram executar de novo mais de 860 mil cadernos de análise publicados: 24,11% terminaram, e 4,03% deram o mesmo resultado [@pimentel2019, p. 1]. As causas mais comuns eram dependências ausentes, estado escondido e dados inacessíveis [@pimentel2019, p. 8]. São cadernos públicos, muitos sem intenção de durar. Ainda assim, só a terceira causa se resolve com viagem no tempo.

Existe também a pergunta do esquema. A versão antiga abre com as colunas **daquele dia**. Um programa de hoje que pede uma coluna criada na semana passada falha no passado. Renata Galante tratou desse encontro em 2003, em sua tese na Universidade Federal do Rio Grande do Sul: um modelo em que a história dos dados e a história do esquema são guardadas juntas, com consultas que atravessam versões [@galante2003]. Lemos o resumo. A lição prática cabe em uma linha: ao gravar o número da versão, grave também o código que a leu.

# quebre
## Restaurar conserta a tabela, e não quem já leu
O desafio da primeira passada restaurou a versão boa. A tabela ficou certa. Agora ponha um segundo programa na cena: ele acompanha o log e soma o que chega de novo.

```python rodar
import json
from pathlib import Path

import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/caixa"


def novidades(versao):
    log = Path(CAMINHO, "_delta_log", f"{versao:020}.json")
    acoes = [json.loads(x) for x in log.read_text().splitlines()]
    return sum(
        json.loads(a["add"]["stats"])["numRecords"]
        for a in acoes
        if "add" in a and a["add"]["dataChange"]
    )


for valor in (50, 30, 20):
    dados = pa.table({"valor": [valor]})
    write_deltalake(CAMINHO, dados, mode="append")
DeltaTable(CAMINHO).optimize.compact()
DeltaTable(CAMINHO).restore(1)
print("versão  operação  linhas vistas como novas")
historia = reversed(list(DeltaTable(CAMINHO).history()))
for versao, feito in enumerate(historia):
    print(f"{versao:>6}  {feito['operation']:<9}{novidades(versao):>3}")
```

Três linhas entraram, uma por vez. A compactação não trouxe nada novo, e o log diz isso com um campo, `dataChange` falso, que existe para que leitores a ignorem [@deltaprotocolo, seção Add File and Remove File]. A restauração para a versão 1 trouxe **duas** linhas marcadas como novas. Quem soma pelo log conta cinco linhas. A tabela tem duas.

A documentação avisa que restaurar altera dados e pode duplicá-los em quem lê em fluxo [@databrickshist]. Antes de restaurar uma tabela que outros consomem, responda por escrito: quem já leu a versão ruim, o que cada um gravou com ela, e como cada um volta. O refazer sem duplicar está em [aula:backfill].

Se o erro atingiu poucas linhas, há um caminho mais estreito: corrigir só elas, juntando a tabela atual com a versão antiga. É o uso que os autores do Delta mostram [@armbrust2020, p. 3417]. Ele preserva o que entrou de bom depois do erro, e a restauração joga isso fora.

## Apagar o dado deixa o nome no log
Uma pessoa pede para sair da tabela. Apagamos a linha e limpamos os arquivos, sem prazo.

```python rodar
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/pessoas"


def onde(nome):
    dados = sum(
        nome in str(pq.read_table(p)["nome"].to_pylist()) for p in Path(CAMINHO).glob("*.parquet")
    )
    log = sum(nome in p.read_text() for p in Path(CAMINHO, "_delta_log").glob("*.json"))
    return f"{dados} arquivo(s) de dados, {log} do log"


for nome in ("Iara", "Bento"):
    dados = pa.table({"nome": [nome], "poco": [17]})
    write_deltalake(CAMINHO, dados, mode="append")
print("no começo:  ", onde("Iara"))
DeltaTable(CAMINHO).delete("nome = 'Iara'")
print("após apagar:", onde("Iara"))
DeltaTable(CAMINHO).vacuum(
    retention_hours=0,
    enforce_retention_duration=False,
    dry_run=False,
)
print("após limpar:", onde("Iara"))
```

Nenhum arquivo de dados tem mais o nome de Iara. Dois arquivos do log têm. O primeiro guardou o menor e o maior valor de cada coluna, para acelerar leituras, e o nome estava lá. O segundo guardou a **ordem de apagar**, com o nome escrito no filtro. O log só se limpa pelo próprio relógio.

Guardar o passado e apagar uma pessoa são ordens contrárias, dadas à mesma tabela por gente com boas razões. Como atender à segunda de verdade é assunto de [aula:apagardelta]. Aqui fica a parte que cabe a quem escolhe prazos: **cada dia a mais de histórico é um dia a mais de espera para quem pediu para sair**, e cada marco é uma cópia do nome.

## A limpeza que apagou 112.697 pessoas certas
Em 9 de janeiro de 2021, uma rotina de limpeza rodou no computador nacional da polícia britânica. A lei mandava apagar registros de casos sem prosseguimento. A rotina apagou também os de 112.697 pessoas que deviam ficar, e 26.329 registros de DNA em um sistema vizinho [@homeoffice2021, p. 4].

O relatório da revisão independente conta o que veio antes. A mudança tinha sido pedida em 2007, começou a ser feita em 2019, foi instalada em fevereiro de 2020 e só rodou em novembro, marcando o que seria apagado em janeiro [@homeoffice2021, p. 4]. A causa direta foi um erro no código. As causas de fundo, segundo a revisão, eram outras: requisitos incompletos, testes que não cobriam os sistemas ligados e uma equipe tão antiga e unida que o trabalho dela era aceito em vez de conferido [@homeoffice2021, p. 5].

Três detalhes servem a quem limpa tabelas.

1. **Quem percebeu foi o vizinho.** Sem o alerta das equipes de digitais e de DNA, a revisão diz não saber quando o erro teria sido notado [@homeoffice2021, p. 4].
2. **Havia volta.** Todos os registros puderam ser restaurados, em um trabalho de quinze semanas [@homeoffice2021, p. 4]. Uma limpeza sem prazo de arrependimento não teria essas semanas.
3. **Faltava um freio.** Entre as recomendações está a suspensão automática de um processo conforme limites, como um teto para o número de exclusões [@homeoffice2021, p. 13].

O terceiro item é barato em uma tabela. `dry_run=True` devolve a lista do que sairia. Compare o tamanho dela com o das últimas semanas, e pare se passar do dobro. O número "dobro" é uma sugestão da aula: escolha o seu olhando o histórico.

## A limpeza que todo mundo aprovou
O consórcio de análise de água, as pessoas e os números desta cena são fictícios.

Em novembro, Everaldo, que cuida da plataforma, escreveu no canal: "Vou ligar a limpeza das tabelas. A conta de armazenamento cai 95%." Oito pessoas reagiram com um polegar, entre elas Noêmia, que assina os boletins do laboratório. Ele ligou com o prazo que a ferramenta trazia, 7 dias. A conta foi de R\$ 7.440 para R\$ 408 por mês, e a diretora, Valquíria, elogiou em reunião.

Em 12 de março, uma prefeitura contestou o boletim de janeiro. O papel dizia 11 para o poço 17. A tabela dizia 9. Noêmia foi abrir a versão de janeiro e recebeu um erro.

"Você apagou a minha prova", ela disse. "Eu avisei em novembro, e você aprovou", ele respondeu. O registro do canal dava razão a ele. Só que, para Noêmia, *limpeza* era tirar lixo, e ninguém pergunta se o lixo faz falta. A mensagem trazia o ganho com número e não trazia a perda. **Everaldo também não sabia da perda.** Para ele, histórico era uma sobra que a tabela juntava. Os dois tinham aprovado palavras diferentes.

E o valor certo era o 9: o aparelho tinha sido recalibrado, e o laboratório corrigiu a medida em fevereiro. Noêmia tinha feito um bom trabalho e não conseguia mostrar.

### Um padrão é uma decisão sem assinatura
Quem escolheu 7 dias? Ninguém do consórcio. Jon Jachimowicz e colegas juntaram 58 conjuntos de dados, com mais de 73 mil participantes, sobre opções que já vêm marcadas. Marcar de antemão aumentou a escolha dela em 27 pontos percentuais, em média, nos estudos de sim ou não. O efeito variou muito, e foi maior quando a opção parecia uma **recomendação** de quem a desenhou, ou parecia ser o estado normal das coisas [@jachimowicz2019, seção General discussion].

São decisões de consumo, saúde e meio ambiente, e nenhum estudo trata de prazos de tabela. A ponte é nossa. Um número que vem da ferramenta parece ao mesmo tempo recomendação e normalidade. A própria documentação explica o 7 pela duração dos trabalhos em andamento [@databricksvac], e não pela necessidade de alguém provar um boletim.

### Três pedidos legítimos para a mesma tabela
Na reunião entrou uma terceira voz. Tainá responde pelos dados pessoais. A tabela traz o nome e o telefone de quem mora ao lado do poço, e duas famílias tinham pedido para sair. "Se vocês guardarem um ano, eu passo um ano dizendo a essas famílias que ainda não."

A tabela tem 2 TB e troca 10% dos arquivos por dia. O preço, inventado, é de R\$ 120 por TB ao mês.

```python rodar
TB, TROCA, PRECO = 2, 0.1, 120


def mensal(copias):
    return copias * TB * PRECO


opcoes = {
    "sem limpeza, 300 dias": 1 + TROCA * 300,
    "90 dias para tudo": 1 + TROCA * 90,
    "7 dias e 3 marcos": 1 + TROCA * 7 + 2 * (1 - 0.9**30),
    "7 dias": 1 + TROCA * 7,
}
for nome, copias in opcoes.items():
    print(f"{nome:<22}{copias:>5.1f} tabelas  R$ {mensal(copias):>5.0f}")
```

| Saída | Quem fica melhor | Quem paga |
|---|---|---|
| 90 dias para tudo | Noêmia, por três meses | a conta sobe seis vezes, e as famílias esperam 90 dias |
| 7 dias e um marco por boletim | Noêmia, por um terço do preço | as famílias continuam nos marcos, com nome e telefone |
| 7 dias, e o boletim passa a gravar as linhas que usou, sem nome | Noêmia, por anos; as famílias | Everaldo e Noêmia, duas semanas de trabalho; e perguntas novas ao passado ficam sem resposta |

Ficou a terceira. Cada boletim grava, em uma tabela pequena, o código do poço, o valor, a data da medida e o número da versão lida. O prazo geral continuou em 7 dias. A diferença é que agora alguém o **escolheu**, e a linha diz quem e por quê.

O preço não foi só a quinzena. Em junho, uma pesquisadora perguntou como a turbidez aparecia em março, antes da correção. Turbidez não entrava nos boletins, e a resposta foi "não guardamos". Noêmia se lembrou da reunião: tinha concordado com isso. E o boletim de janeiro foi defendido com o caderno do aparelho, em papel, porque a prova digital não voltou.

::: exercicio Reescreva o aviso de novembro
Escreva a mensagem que Everaldo deveria ter mandado, em até oito linhas. Ele ainda não sabe quem usa o histórico.
:::
::: solucao
Uma versão: "As tabelas guardam hoje todas as versões antigas, e isso custa R\$ 7.440 por mês. Proponho apagar o que saiu da tabela há mais de 7 dias: a conta cai para R\$ 408. **O que se perde:** depois disso, ninguém consegue mais ver como a tabela estava há um mês, nem refazer um relatório antigo com os dados daquele dia. Não sei quem depende disso. Se você assina relatório, responde a auditoria ou compara resultados antigos, me responda até o dia 20 com o nome da tabela. Falo pessoalmente com o laboratório e com o financeiro. Tabela sem resposta entra no dia 21, com 30 dias no primeiro mês e 7 depois."

**Correção, de 0 a 5.** Diz a perda em palavras de quem usa, sem "retenção" nem "VACUUM" (2). Dá o ganho com número (1). Procura quem provavelmente depende, em vez de esperar o canal (1). Começa por um passo que se desfaz, como um prazo maior no início (1). Uma mensagem que só acrescenta "alguma objeção?" fica com 1.
:::

**Um degrau acima.** Quem é especialista guarda uma regra: aviso de limpeza sem a frase "o que se perde é" não foi avisado. Uma principal devolve às tabelas as três etiquetas de 1987 e pergunta, na criação, quem vai precisar do passado e por quanto tempo. Uma diretora se reconhece no elogio. Valquíria premiou em público uma economia de 95% e não perguntou o que havia nos 95. Depois disso, a próxima pessoa que visse uma perda teria de estragar uma boa notícia da chefia.

## O que estas contas não garantem
**Troca sorteada.** O teorema dos marcos supõe que todo arquivo tem a mesma chance de mudar. Em tabelas reais, os dias recentes mudam muito, e os antigos, quase nada. Então o custo de guardar cai, e as versões antigas abrem com mais frequência do que a garantia promete.

**Um caso não mede frequência.** O relatório britânico descreve um sistema dos anos 1970, e não uma tabela aberta. Ele ensina por onde uma limpeza falha, e não quantas falham.

**Números de produto mudam.** Os padrões de 7 e 30 dias foram lidos em 30 de dezembro de 2026. O comportamento dos nossos programas é o do pacote `deltalake` 1.7.0.

# agora
## Exercícios, da caixa de folhas à banca
::: exercicio Que versões abrem?
O prazo é de 10 dias, e hoje é o dia 40. A tabela teve um commit por dia. O arquivo A entrou no dia 0 e continua em uso. O B entrou no dia 5 e saiu no dia 12. O C entrou no dia 12 e saiu no dia 33. O D entrou no dia 33 e continua. O log está inteiro. Quais versões abrem?
:::
::: solucao
Apagado é quem saiu até o dia 30: só o B. Quebram as versões que o usam, da 5 à 11. A C saiu há 7 dias e ainda existe.

Abrem as versões de 0 a 4, que só precisam de A, e todas de 12 em diante. A garantia de 10 dias cobria apenas as versões em vigor desde o dia 30. As outras abrem por sorte: no dia 43, as versões de 12 a 32 deixam de abrir.
:::

::: exercicio O preço de seis meses
Uma tabela de 5 TB troca 4% dos arquivos por dia. Compare: 7 dias para tudo; 180 dias para tudo; e 7 dias com marcos mensais que cubram seis meses, ou seja, 7 marcos. Em TB.
:::
::: solucao
Sete dias: $1 + 0{,}04 \cdot 7 = 1{,}28$, ou 6,4 TB. Cento e oitenta dias: $1 + 7{,}2 = 8{,}2$, ou 41 TB. Com marcos: cada um além do primeiro custa $1 - 0{,}96^{30} \approx 0{,}706$. São seis: $1{,}28 + 4{,}24 = 5{,}52$, ou 27,6 TB.

Os marcos poupam um terço, e não quase tudo, porque com 4% ao dia uma tabela já é quase outra depois de um mês. Antes de pagar 21 TB por seis fotos, pergunte quais colunas alguém vai olhar. Uma cópia de três colunas pode custar cem vezes menos.
:::

::: exercicio O que mudou entre dois relatórios
A tabela tem a versão que o relatório usou e a atual. Mostre, poço por poço, o que entrou, o que saiu e o que mudou de valor.
:::
::: solucao
```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

CAMINHO = "lago/pocos"


def gravar(pocos, valores):
    dados = pa.table({"poco": pocos, "valor": valores})
    write_deltalake(CAMINHO, dados, mode="overwrite")


def ler(versao):
    tabela = DeltaTable(CAMINHO, version=versao)
    return tabela.to_pyarrow_table(engine="datafusion")


gravar([15, 16, 17], [7, 8, 11])
gravar([15, 17, 18], [7, 9, 6])
antes, agora = ler(0), ler(1)
linhas = duckdb.sql("""
    SELECT poco, a.valor AS era, b.valor AS ficou
    FROM antes AS a FULL JOIN agora AS b USING (poco)
    WHERE a.valor IS DISTINCT FROM b.valor
    ORDER BY poco""").fetchall()
for linha in linhas:
    print(linha)
```
`FULL JOIN` guarda quem só existe em um dos lados, e `IS DISTINCT FROM` compara sem tropeçar no vazio. O poço 16 saiu, o 17 mudou de 11 para 9, e o 18 entrou. O 15 não aparece, porque ficou igual. Esta consulta, com o número das duas versões, é a melhor primeira página para uma contestação. Ela depende de a versão antiga ainda abrir.
:::

::: exercicio O trabalho de nove dias
Uma recarga completa leva nove dias, escreve arquivos o tempo todo e faz um commit só, no fim. O prazo é de 7 dias, e a limpeza completa roda toda madrugada. (a) O que acontece? (b) E se a limpeza for do tipo leve, que só olha o log? (c) Dê dois consertos e diga o preço de cada um.
:::
::: solucao
(a) No oitavo dia, os arquivos do primeiro passam de 7 dias sem anúncio. São apagados. No nono, o commit anuncia arquivos que não existem mais, e as leituras quebram.

(b) A limpeza leve não conhece os arquivos novos e os poupa. O perigo muda de lado: se a recarga **ler** uma versão da tabela que alguém substituiu no meio, os arquivos antigos estão no log e podem sumir.

(c) Aumentar o prazo da tabela para 14 dias: paga mais disco para tudo, sempre. Dividir a recarga em commits menores, um por mês de dado: nenhum arquivo espera mais que horas, e quem lê no meio vê a tabela pela metade. Para isso, grave em uma tabela à parte e troque no fim. Suspender a limpeza durante a recarga também serve, com alguém responsável por religá-la.
:::

::: exercicio Compactar sem atropelar
Uma tabela recebe 96 cargas por dia, cada uma com um arquivo de 4 MB, no dia corrente. Correções apagam linhas dos últimos três dias. O alvo é de 128 MB. Desenhe a rotina de compactação e estime quantos arquivos por dia sobram.
:::
::: solucao
O dia soma 384 MB: três arquivos de 128 MB no lugar de 96. Compacte **um dia por vez**, só dias com quatro ou mais de idade, uma vez por madrugada. Ninguém mexe neles, então o conflito visto na aula não ocorre, e cada linha é reescrita uma vez.

O preço: os quatro dias recentes somam 384 arquivos pequenos. Se as telas leem justamente esses dias, junte também o dia de ontem, e aceite refazer a tentativa quando uma correção chegar no meio. Compactar o dia corrente a cada carga seria a política "tudo": reescreveria $2 + 3 + \dots + 96 = 4.655$ arquivos para guardar 96.
:::

::: exercicio Nível de qualificação: escolher os marcos
Cada arquivo de uma tabela tem um intervalo de vida $[e, s)$, e um arquivo que saiu nunca volta. Guardar um conjunto $S$ de versões custa $c(S)$, o tamanho da união dos arquivos delas.
1. Mostre que $c(S \cup \{v\}) - c(S)$ nunca aumenta quando se acrescentam versões a $S$. O que isso diz sobre comprar marcos um por um?
2. Com $S = \{v_1 < \dots < v_K\}$, mostre que $c(S) = |v_1| + \sum_{i=2}^{K} |v_i \setminus v_{i-1}|$.
3. Use o item 2 para achar, em tempo polinomial, os $K$ marcos mais baratos que incluem a primeira e a última versão.
4. Qual operação desta aula quebra a hipótese, e o que muda?
:::
::: solucao
**1.** O acréscimo é o tamanho dos arquivos de $v$ que não estão na união de $S$. Se $S \subseteq S'$, a união de $S'$ contém a de $S$, então sobram menos arquivos de $v$ fora dela. O custo de cada marco cai conforme já há vizinhos guardados. Cobrar de cada área o preço do marco dela sozinha cobra mais do que o total custa.

**2.** Um arquivo de $v_i$ ausente de $v_{i-1}$ também está ausente de todos os anteriores. Ele tem $s > v_i$. Se estivesse em $v_j$, com $j < i - 1$, teria $e \le v_j < v_{i-1} < s$, e estaria em $v_{i-1}$. Logo cada arquivo é contado uma vez, no primeiro marco em que aparece.

**3.** Seja $m(k, j)$ o menor custo de $k$ marcos que terminam em $j$. Então $m(1, 1) = |v_1|$ e $m(k, j) = \min_{i < j}\, m(k-1, i) + |v_j \setminus v_i|$. Há $Kn$ estados e $n$ opções em cada um: $O(Kn^2)$, depois de calcular as diferenças.

**4.** Restaurar. O arquivo sai e volta, e a vida dele deixa de ser um intervalo. O item 2 passa a contar duas vezes quem voltou, e o resultado vira um limite superior. O item 1 continua válido, porque só fala de união. Bhattacherjee e colegas estudam o problema geral, com ramos e com versões guardadas como diferença. A maioria das variantes é NP-difícil [@bhattacherjee2015, p. 1347].

**Correção, de 0 a 10.** Item 1: 2 pontos, com a consequência. Item 2: 3, um deles por usar o intervalo. Item 3: 3. Item 4: 2.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Até que idade as pessoas da sua organização de fato voltam no tempo, e quanto se paga além disso?

**Dado.** O registro de consultas, com a tabela, a versão ou a data pedida e a idade dela naquele momento. De cada tabela, o tamanho atual e o do que já saiu da lista. Não guarde o texto das consultas sem autorização.

**Método.** Trace a curva das idades pedidas. Marque o prazo atual sobre ela. Depois, entreviste quem fez os três pedidos mais antigos e quem assina relatórios que nunca apareceram na lista.

**Ameaças à validade.** Quem precisou e não conseguiu não aparece como pedido: procure também os erros. Um trimestre não vê a auditoria anual. E a ausência de pedidos pode querer dizer que ninguém sabe que o recurso existe.

**O que mudaria sua opinião.** Se todos os pedidos têm menos de dois dias, a janela curta é defensável, e o assunto passa a ser o relatório assinado, que pede tabela própria.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado, dentro do modelo.** Toda versão em vigor nos últimos $R$ dias abre. Fora disso, ela dura até o primeiro dos seus arquivos sumir. Juntar tudo a cada carga reescreve um volume quadrático. Um marco custa no máximo uma tabela.
- **Visto no nosso programa, com `deltalake` 1.7.0.** Uma versão antiga abre e a seguinte não. A compactação perde para quem apagou uma linha. Restaurar faz linhas velhas parecerem novas. O log guarda o nome de quem foi apagado.
- **Medido por outros.** Compactar em unidades menores evitou os conflitos em uma carga sintética. Opções marcadas de antemão puxam a escolha, com efeito muito variável.
- **Escolha.** O prazo de cada tabela, os marcos, quem é avisado, e o que a organização aceita esquecer.

Até onde lemos: das 15 obras desta aula, uma foi lida só no resumo, e a nota dela diz isso.

::: debate A tabela deve ser o arquivo da organização?
**Sim, por desenho**, era a aposta de Stonebraker: quando a aplicação precisa de história, faz mais sentido o banco cuidar disso do que cada programa por si [@stonebraker1987, p. 18].

**Não**, responde a documentação atual: o histórico não deve servir de arquivo de longo prazo [@databrickshist]. E a equipe do PostgreSQL retirou o recurso porque o custo caía sobre todos, enquanto poucos usavam [@postgres64].

Os dois lados aceitam a mesma premissa, a de que alguém precisa pagar. Em 1987, a etiqueta por tabela decidia quem. O que a nossa cena sugere é um meio-termo: a tabela cuida do **arrependimento**, que se mede em dias, e um registro próprio cuida da **prova**, que se mede em anos.
:::

## Problemas em aberto
::: aberto Limpar sabendo quem está lendo
Oh e colegas mostram um catálogo que conta referências entre tabelas, cópias e sessões, e só apaga o que ninguém alcança [@oh2026, p. 6-7]. Eles reconhecem que o catálogo não consegue impedir um motor de continuar lendo depois de perder a referência [@oh2026, p. 7]. **Pergunta:** que parte dos leitores reais aceitaria se registrar? **Método:** comparar, em um mês, os acessos vistos no armazenamento com os vistos no catálogo. **Ameaça:** quem lê por fora é quem menos aparece. **Mudaria a conclusão:** se quase todos passassem pelo catálogo, o prazo poderia cair de dias para minutos.
:::
::: aberto Juntar arquivos pensando no que ficará guardado
As políticas estudadas por Mathieu e colegas equilibram leitura e reescrita [@mathieu2024, p. 4]. Nas partes que lemos, o espaço das versões velhas não entra na conta. **Pergunta:** com um prazo $p$, qual política minimiza leitura, reescrita e espaço velho ao mesmo tempo? **Método:** somar um termo proporcional ao volume reescrito nos últimos $p$ dias e comparar as quatro políticas da aula. **Ameaça:** chegadas de tamanhos iguais favorecem a que dobra.
:::
::: aberto Versões que chegam sem parar
Bhattacherjee e colegas resolvem o caso em que todas as versões já são conhecidas, e deixam para depois o caso em que elas chegam uma a uma [@bhattacherjee2015, p. 1347]. **Pergunta:** quando promover a versão de hoje a marco, sem saber se alguém vai pedi-la? **Dado:** a curva de idades do roteiro acima. **Mudaria a conclusão:** se os pedidos antigos caírem sempre em fechamentos de mês, uma regra de calendário vence qualquer algoritmo.
:::

## O que levar para segunda-feira
Quatro perguntas para cada tabela importante: quem assina algo com base nela? Qual é o trabalho mais longo que a lê ou grava? Quem pode pedir para sair dela? E **quem escolheu o prazo atual?** Se a última resposta for "veio assim", você achou uma decisão à espera de dono.

Para continuar, leia o artigo de Stonebraker, que é curto e cheio de escolhas ditas em voz alta, e depois as seis primeiras páginas de Mathieu e colegas. A aula [aula:lakehouse] retoma a pergunta que ficou de fora: o que acontece quando a mudança precisa valer em duas tabelas ao mesmo tempo.
