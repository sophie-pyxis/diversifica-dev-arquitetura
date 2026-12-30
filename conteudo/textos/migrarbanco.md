# ideia
## Migrar é copiar um alvo que se mexe
A primeira passada deu uma receita de quatro passos. Para saber quando ela funciona, e quando ela falha em silêncio, é preciso dizer com cuidado o que cada peça é.

Um banco de dados tem um **estado**: para cada chave, o valor atual, ou nada. Ele também escreve um **log**, a lista das mudanças na ordem em que valeram. Cada linha do log tem uma **posição**, um número que só cresce. Se você pega o estado inicial e aplica as mudanças até a posição $p$, obtém o estado na posição $p$. Vamos chamá-lo de $S_p$.

::: definicao Cópia que alcança a origem, nesta aula
O destino **alcança** a origem na posição $p$ quando o conteúdo dele é exatamente $S_p$: as mesmas chaves, com os mesmos valores, depois da conversão combinada. O **atraso** é a distância entre $p$ e a posição atual da origem.
:::

A definição é da aula, e ela tira três confusões de cena. O destino nunca é "igual à origem": é igual à origem **em uma posição**. "Está sincronizado" quer dizer que o atraso é pequeno, e não diz nada sobre estar certo. E "igual" depende de uma conversão combinada, porque um campo de texto em um banco pode virar um número no outro.

Migrar com o serviço no ar junta três trabalhos com ritmos diferentes. A **carga inicial** lê muita coisa parada. A **captura de mudanças**, conhecida pela sigla inglesa CDC, lê pouca coisa que não para. A **verificação** lê as duas pontas e pergunta se deu certo. Equipes estimam bem o primeiro, esquecem o ritmo do segundo e deixam o terceiro para a semana do corte.

## A pergunta tem quase cinquenta anos
Em 1978, Daniel Rosenkrantz estudou como tirar uma cópia de um banco enquanto as pessoas o usavam. Ele separou os métodos por uma pergunta que ainda serve: a cópia pronta representa o banco como era no começo, no fim ou em algum instante do meio? E achou o número que governa tudo: a razão entre a velocidade de copiar e a velocidade de mudar. Para alguns métodos, ela precisa passar de um [@rosenkrantz1978]. A parte "Veja rodar" faz essa conta, com a mesma conclusão.

A mesma ideia está no backup que você talvez já use. O manual do PostgreSQL diz que o ponto de partida **não precisa** ser uma cópia perfeitamente coerente dos arquivos: qualquer incoerência interna é corrigida quando o log é aplicado por cima [@pgpitr]. Uma migração sem parada é um backup que nunca termina de ser restaurado, até o dia em que alguém passa a usá-lo.

O que mudou desde então foi o tamanho e a mistura. Antes, copiava-se de um banco para outro igual. Hoje a cópia atravessa produtos diferentes, e o log de um não é entendido pelo outro. Por isso surgiram programas que ficam no meio, leem o log, traduzem e gravam. O artigo da DBLog, da Netflix, é de 2020 e trata do problema que sobrou: como fazer a carga inicial e a captura andarem **juntas**, sem trava e sem trocar a ordem dos fatos [@andreakis2020].

## Quatro jeitos de saber o que mudou
A captura pelo log é a preferida, e não é a única. Cada jeito enxerga coisas diferentes, e o que ele não enxerga vira diferença sem aviso.

| De onde vem a notícia da mudança | O que enxerga | O que perde |
|---|---|---|
| Log do banco | Tudo o que foi confirmado, na ordem | Precisa de permissão e de log guardado |
| Tabela de auditoria, preenchida por gatilho | Tudo o que passa pelo gatilho | Soma trabalho a cada gravação |
| A aplicação grava nos dois | O que aquele programa faz | O script da madrugada, a correção à mão, a falha no meio |
| Coluna "alterado em" | Linhas novas e mudadas | Linhas **apagadas** e colunas que alguém esqueceu de atualizar |

A última linha é a mais usada em sistemas pequenos e a mais traiçoeira. Uma linha apagada não tem data de alteração, porque não existe mais. O destino a guarda para sempre.

::: debate Capturar no banco ou na aplicação?
**A Netflix defende o log.** O artigo da DBLog diz que gravar nos dois lados pela aplicação tem limites de viabilidade, robustez e manutenção [@andreakis2020, p. 1].

**A Stripe fez pela aplicação**, com centenas de milhões de assinaturas. O modelo dos dados ia mudar junto, e o log do banco antigo não sabe falar a língua da tabela nova. A equipe passou a gravar nas duas tabelas, copiou o que faltava a partir de um retrato lido fora da produção e comparou as leituras em produção antes de trocar [@xu2017].

**O Notion ficou no meio.** Recusou gravar direto nos dois bancos, porque qualquer falha em um dos lados os separa. Recusou também a replicação do PostgreSQL, que não acompanhava o volume de gravações durante a carga. Escolheu uma tabela de auditoria e um programa que a percorre [@notion2021].

As três escolhas são defensáveis, e o que as separa cabe em uma pergunta: **o formato muda no caminho?** Se não muda, o log é mais completo. Se muda muito, alguém precisa traduzir, e a tradução pode morar no programa do meio ou na aplicação. A segunda opção traz de volta o problema de [aula:duplaescrita], e só vale com uma conferência que nunca desliga.
:::

## Levar tudo antes ou buscar quando alguém pedir
O método desta aula é **ansioso**: copia tudo, espera alcançar e só então troca. Existe uma família oposta, que troca primeiro. O destino começa quase vazio e assume. Quando alguém pede um dado que ainda não chegou, ele é buscado na origem naquele instante. Enquanto isso, o resto é empurrado aos poucos.

A Zephyr, de 2011, é um exemplo da pesquisa. Ela combina as duas fases, puxar sob demanda e empurrar em segundo plano, e os autores mediram o preço no protótipo: nenhuma indisponibilidade, algumas dezenas de operações que falharam e de 10% a 20% de mudança no tempo médio das transações [@elmore2011]. A Stripe usou uma versão modesta da ideia, dentro do método comum: cada assinatura alterada era copiada para a tabela nova naquele momento, e uma carga posterior levou as que ninguém tinha tocado [@xu2017].

| Pergunta | Copiar antes | Buscar quando pedem |
|---|---|---|
| Quando o destino assume | No fim | No começo |
| A prova de igualdade | Antes de alguém depender dela | Depois, com gente usando |
| Desistir no meio | Apaga-se o destino | Os dois lados já têm verdade nova |
| Quem sente a lentidão | A origem, durante a carga | A pessoa que pede um dado frio |
| Combina com | Dados que precisam de prova | Aliviar às pressas uma máquina lotada |

A terceira linha decide para a maioria dos casos de modernização. Na cópia ansiosa, desistir custa o destino, que ninguém usa. Na preguiçosa, a partir do primeiro minuto há gravações que só existem no lado novo. A pesquisa que criou a segunda família resolvia outro problema: mover um cliente entre máquinas **do mesmo sistema**, sem conversão, para distribuir carga. Fora desse contexto, use com cuidado, e saiba que o ponto sem volta passou para o primeiro dia.

## O que fica nas aulas vizinhas
Esta aula leva os dados até o ponto em que o destino está igual, com prova. Decidir **quem manda** em cada fase é [aula:fonteverdade]. A hora de trocar, e de voltar, é [aula:corte]. Mudar a forma da tabela dentro do mesmo banco é [aula:expandir]. Manter os dois lados aceitando gravação é [aula:bidirecional]. A conferência que continua depois é [aula:reconciliar]. Comparar **respostas** em vez de dados é [aula:sombra]. Como o log é lido por dentro está em [aula:cdc].

E há uma prova que não vamos repetir. Uma mudança de banco pode ser desfeita se, e só se, a conversão não confunde duas linhas diferentes: está demonstrado em [aula:reversivel], com o tamanho do bilhete que guarda o que se perderia. Leia aquela aula antes de juntar duas colunas em uma.

# imagine
## O que o caderno mostra e o que esconde
A imagem do caderno acerta no principal: a marca vem **antes**. Quem marca depois não percebe o buraco, porque o caderno copiado parece completo. Ela também mostra que as duas etapas têm naturezas diferentes. Copiar a página é trabalho pesado e parado. Acompanhar o quadro é trabalho leve e sem fim.

Ela engana em quatro pontos.

**A professora só acrescenta.** No quadro, o que foi escrito fica. Em um banco, linhas mudam e somem. Imagine que a professora também apaga e corrige o que já escreveu. Copiar a página e depois acompanhar só as linhas novas deixaria no seu caderno frases que ela retirou.

**Você copia mais depressa do que ela escreve.** Se ela escrevesse mais rápido que você, a segunda etapa não acabaria nunca. A imagem supõe o contrário sem dizer.

**Há um caderno e uma mão.** Em uma migração, dezenas de programas copiam pedaços diferentes ao mesmo tempo, enquanto outro aplica as mudanças. Dois deles podem escrever na mesma linha, e a ordem em que chegam decide o que fica.

**Você consegue conferir olhando.** Duas páginas se comparam em um minuto. Quatrocentos milhões de linhas, não. A conferência vira um projeto com máquina, prazo e dono.

O que a imagem esconde é o melhor argumento a favor dela. Se você perder a marca, pode fazer outra e começar de novo. O caderno da colega continua lá, inteiro. **Enquanto a origem manda, quase todo erro de cópia tem conserto barato.** Essa é a razão para gastar tempo de conferência antes do corte, e não depois.

# preveja
## Cinco previsões que as migrações publicadas desmentem
Você previu `False` para a primeira comparação. Quem dirige uma migração faz previsões com prazo e dinheiro em cima. Estas cinco aparecem em quase toda reunião, e os relatos públicos já responderam.

**"Copiou 99,9999%, falta pouco."** O Discord moveu trilhões de mensagens para outro banco a até 3,2 milhões por segundo. Dias depois, a equipe se reuniu para ver o número chegar a cem, e ele parou em 99,9999%. O programa esgotava o tempo ao ler os últimos pedaços, que guardavam uma quantidade enorme de marcas de mensagens apagadas, nunca limpas. Limpar aquele trecho resolveu em segundos [@ingram2023]. O fim de uma cópia concentra os casos que ninguém previu, porque os fáceis já foram.

**"O último pedaço é proporcional."** No Messenger, 99,9% das contas foram movidas em duas semanas. O 0,1% restante levou **outras duas** [@messenger2018]. Eram contas que não paravam de receber mensagens, e para elas foi preciso construir um segundo método. Reserve no plano um caminho para o que não cabe no método comum.

**"A cópia demora, e depois é rápido alcançar."** Depende de uma divisão, que a próxima parte mostra. A equipe do Notion conta que o gargalo da troca final foi justamente a velocidade de alcançar o que faltava. O serviço ficou alguns minutos fora do ar, e ela acredita que uma semana a mais otimizando esse passo poderia ter evitado a parada [@notion2021].

**"Contamos as linhas, e bateu."** O defeito da primeira passada deixou uma conta errada com a contagem certa. A parte "Linha a linha" compara quatro provas com quatro estragos, e a contagem percebe um deles.

**"Os dados antigos estão bons."** Na Secretaria da Fazenda de Pernambuco, a troca do sistema que controla mercadorias em trânsito tinha oito meses para mover os dados. Levou dezoito [@mendonca2009, p. 101]. Uma parte importante do atraso veio de corrigir a **origem**. Em certo período, uma regra do negócio tinha mudado o significado de algumas colunas, e ninguém tinha registrado quando [@mendonca2009, p. 106]. A cópia seria fiel e errada ao mesmo tempo.

## O erro de raciocínio por trás das cinco
As cinco têm a mesma forma: usam a **média** para prever o **fim**. A velocidade média, a linha média, a conta média. Uma migração termina quando a última linha chega, e a última linha é diferente das outras. Ela é a maior, a mais antiga, a mais mexida ou a que tem um caractere que ninguém usa mais.

Um remédio barato é procurar as piores linhas **antes** de começar. Peça ao banco as dez maiores, as dez mais alteradas por hora, as dez mais antigas, e as que têm campo vazio onde não devia. Migre essas quarenta primeiro, em um ensaio. Se elas passarem, a média vai passar.

# rodar
## O mesmo desenho, com dois bancos de verdade
O programa da primeira passada usou dicionários. Este usa dois arquivos de banco SQLite, que ele mesmo cria na pasta em que roda, e faz a captura do jeito que o Notion fez: três gatilhos na origem anotam cada inclusão, mudança e exclusão em uma tabela de auditoria. A cópia anda em lotes de cem linhas. Entre um lote e outro, o serviço continua: um saldo muda, uma conta é apagada, outra nasce.

```python rodar
import sqlite3


def anotar(acao, linha):
    return f"""create trigger t_{acao} after {acao} on conta
    begin insert into log(id, saldo) values ({linha}); end;"""


def criar():
    o = sqlite3.connect("origem.db")
    o.execute("create table conta(id integer primary key, saldo)")
    o.executemany(
        "insert into conta values (?, 100)",
        [(n,) for n in range(1, 1001)],
    )
    o.execute("""create table log(posicao integer primary key,
                                  id, saldo)""")
    o.execute(anotar("insert", "new.id, new.saldo"))
    o.execute(anotar("update", "new.id, new.saldo"))
    o.execute(anotar("delete", "old.id, null"))
    d = sqlite3.connect("destino.db")
    d.execute("create table conta(id integer primary key, saldo)")
    return o, d


def movimento(o, vez):
    o.execute(
        "update conta set saldo = saldo - 30 where id = ?",
        (vez * 7 + 1,),
    )
    o.execute("delete from conta where id = ?", (vez * 90 + 5,))
    o.execute("insert into conta values (?, 20)", (2000 + vez,))


def copiar(o, d, lote=100):
    ultimo, vez = 0, 0
    while linhas := o.execute(
        "select * from conta where id > ? order by id limit ?",
        (ultimo, lote),
    ).fetchall():
        d.executemany("insert into conta values (?, ?)", linhas)
        ultimo, vez = linhas[-1][0], vez + 1
        if vez <= 10:
            movimento(o, vez)


def aplicar(o, d, marca):
    for _, id, saldo in o.execute(
        "select * from log where posicao > ? order by posicao",
        (marca,),
    ):
        d.execute("delete from conta where id = ?", (id,))
        if saldo is not None:
            d.execute("insert into conta values (?, ?)", (id, saldo))


def diferentes(o, d):
    ler = "select * from conta"
    sobra = set(o.execute(ler)) ^ set(d.execute(ler))
    return len({id for id, _ in sobra})


origem, destino = criar()
(marca,) = origem.execute("select coalesce(max(posicao), 0) from log").fetchone()
copiar(origem, destino)
print("contas diferentes após copiar:", diferentes(origem, destino))
aplicar(origem, destino, marca)
print("depois do log:", diferentes(origem, destino))
aplicar(origem, destino, marca)
print("aplicando tudo outra vez:", diferentes(origem, destino))
```

Vinte contas saem diferentes da cópia. Dez têm saldo velho. As outras dez são contas **apagadas** na origem que continuam vivas no destino. Depois de aplicar o log desde a marca, nenhuma. Aplicar tudo uma segunda vez não estraga nada, porque cada linha do log traz o valor final.

Experimente três estragos, um por vez. Mova a leitura da marca para depois da cópia. Retire o gatilho de exclusão. Troque o valor final por uma diferença, como "tira 30". Em nenhum dos três aparece mensagem de erro.

## A conta que decide se a cópia alcança
Copiar leva tempo, e durante esse tempo a fila de mudanças cresce. Depois, o destino precisa aplicar a fila **e** o que continua chegando.

::: teorema Quando a cópia alcança
A carga inicial leva um tempo $T$. A origem grava, em média, $w$ mudanças por segundo, e o destino consegue aplicar $a$ por segundo. Nada é aplicado durante a carga. Se $a > w$, a fila acaba $\dfrac{wT}{a-w}$ depois do fim da carga, e o total desde a marca é $\dfrac{aT}{a-w}$. Se $a \le w$ e $w > 0$, a fila não acaba nunca.
:::

::: demonstracao
No fim da carga há $wT$ mudanças na fila. A partir daí, a cada segundo chegam $w$ e saem $a$, então a fila muda à razão de $w - a$. Se $a > w$, ela diminui $a-w$ por segundo e chega a zero em $wT/(a-w)$. Somando $T$, o total é $T\,\frac{(a-w)+w}{a-w} = \frac{aT}{a-w}$. Se $a \le w$, a fila não diminui e continua com pelo menos $wT > 0$.
:::

É a razão que Rosenkrantz identificou em 1978, com outra roupa [@rosenkrantz1978]. O Cartório Digital tem 400 milhões de linhas, copia 20 mil por segundo e recebe 800 mudanças por segundo, números inventados. A carga leva 5 horas e 33 minutos.

| O destino aplica, por segundo | Tempo para alcançar, depois da carga | Total desde a marca |
|---|---|---|
| 800 | Nunca | Nunca |
| 1.000 | 22 h 13 min | 27 h 47 min |
| 1.600 | 5 h 33 min | 11 h 7 min |
| 4.000 | 1 h 23 min | 6 h 57 min |

Olhe a segunda linha. O destino é 25% mais rápido do que a origem, o que parece uma boa folga, e a espera é **quatro vezes** a carga. A folga que importa é a diferença $a - w$, e não a razão.

A última coluna tem outro uso: é o tempo mínimo que o log precisa ficar guardado. Se a origem apaga o log com um dia de idade, a segunda linha perde mudanças e a migração recomeça. A documentação do serviço de migração da AWS diz que 24 horas costumam bastar [@awsdmscdc]. Costumam. Faça a sua conta e dobre.

```svg alt="Linha do tempo da fila de mudanças: na marca ela é zero, sobe durante a carga, desce enquanto o destino aplica e chega a zero quando ele alcança a origem" legenda="A subida dura o tempo da carga e tem a inclinação do que a origem grava. A descida tem a inclinação da diferença entre aplicar e gravar. Se as duas velocidades são iguais, a segunda reta fica deitada e nunca toca o chão."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M36 40V196H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M50 196L170 76L300 196Z" fill="#6aaeff" opacity=".22"/><path d="M50 196L170 76L300 196H384" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M50 58V196M300 110V196" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M170 76V196" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><text x="56" y="54" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">marca</text><text x="306" y="104" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">alcançou</text><text x="176" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">maior fila</text><text x="110" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">carga</text><text x="235" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">aplica a fila</text><text x="345" y="218" font-size="15" text-anchor="middle" fill="#34d399">em dia</text><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">mudanças esperando</text><text x="212" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 196L170 76L300 196H384"/></circle></svg>
```

## A média esconde o horário
O cartório não grava 800 por segundo o dia inteiro. Suponha 3.000 no horário comercial e 400 no resto. A média é 1.375. O programa começa à meia-noite, copia por seis horas e mostra a fila no fim de cada dia, para três velocidades.

```python rodar
def dia(aplica, fila, copiando):
    for hora in range(24):
        escreve = 3000 if 9 <= hora < 18 else 400
        saida = 0 if hora < copiando else aplica
        fila = max(0, fila + (escreve - saida) * 3600)
    return fila


print("mudanças na fila à meia-noite, em milhões")
for aplica in (1300, 1500, 4000):
    fila, linha = 0, []
    for n in range(5):
        fila = dia(aplica, fila, copiando=6 if n == 0 else 0)
        linha.append(round(fila / 1e6, 1))
    print(f"aplica {aplica}/s:", linha)
```

Com 1.300 por segundo, abaixo da média, a fila cresce 6,5 milhões por dia. É o tipo de problema que não assusta: a cada manhã o painel mostra a fila descendo, e ela nunca desce até o fim. Com 1.500, acima da média por pouco, a meia-noite sempre encontra 24,8 milhões esperando, que acabam perto das seis da manhã. A cópia alcança, por poucas horas, uma vez por dia. **O corte só cabe naquele intervalo.** Com 4.000, acompanha até o pico.

Desenhe o seu gráfico de fila por hora antes de marcar a data do corte. Uma migração que alcança às seis da manhã não pode ser cortada às seis da tarde.

Três medidas aumentam $a$ sem comprar máquina. Aplicar mudanças de **chaves diferentes em paralelo**, mantendo a ordem dentro de cada chave. Juntar várias mudanças da mesma linha e gravar a última. Criar os índices do destino depois da carga, e não antes. A primeira tem prova na próxima parte.

## O que os relatos publicados mostram, lado a lado
Os números abaixo vêm de quem fez o trabalho. Servem para calibrar expectativa, e não para comparar equipes: volume, formato e risco são diferentes.

| Caso | O que moveu | Quanto levou | Parada para trocar |
|---|---|---|---|
| Notion, 2021 | Um banco PostgreSQL repartido em 480 partes, em 32 bancos | Carga de cerca de 3 dias, com 96 processadores | Alguns minutos [@notion2021] |
| Discord, 2022 | Trilhões de mensagens | Previsão de 3 meses; com programa próprio, 9 dias | Nenhuma relatada [@ingram2023] |
| Messenger, 2018 | Mais de 1 bilhão de contas, petabytes | 4 semanas, metade delas para 0,1% das contas | Nenhuma relatada [@messenger2018] |
| Facebook, 2016 e 2017 | Dezenas de milhares de conjuntos de réplicas | Cerca de um ano, a 200 a 300 GB por hora em cada conjunto | Troca de réplica [@matsunobu2020, p. 3225-3226] |
| Shopify, até 2018 | Mais de 70 TB entre partes do mesmo sistema | Muitas mudanças pequenas, uma loja por vez | Segundos por loja [@wu2018] |
| GitHub, 2021 | 130 tabelas das mais usadas | Réplica preparada antes | Dezenas de milissegundos, com alguns erros [@maurer2021] |
| Fazenda de Pernambuco, 2008 | 129 milhões de linhas, de mainframe para banco novo | 18 meses de projeto; 2 dias por mês de dados | Troca de sistema em agosto [@mendonca2009, p. 101, 109 e 114] |

Faça a conta do Discord: 3,2 milhões por segundo, por nove dias, são 2,5 trilhões. O número publicado fecha, se a velocidade máxima tiver durado quase o tempo todo.

Duas leituras. A **parada** quase não depende do volume. Ela depende do tamanho da fila no instante da troca e do que se verifica com o serviço parado. A pesquisa acadêmica chegou ao mesmo ponto: a Albatross, de 2011, feita para bancos com disco compartilhado, copia o estado em rodadas enquanto o serviço continua e só para na última. A indisponibilidade medida chegou a 300 milissegundos, no melhor caso [@das2011]. E a **duração** depende do que ninguém põe no título: corrigir a origem, tratar as exceções, esperar os sistemas vizinhos.

## A cópia que recomeça do zero talvez não acabe
Uma cópia longa encontra quedas: a rede pisca, uma máquina reinicia, um processo esgota a memória. Se ela não guarda onde parou, cada queda joga tudo fora. O efeito é muito maior do que a intuição sugere.

::: teorema O preço de não guardar o progresso
As quedas acontecem ao acaso, em média uma a cada $1/\lambda$ horas. Uma cópia de $T$ horas que recomeça do zero a cada queda leva, em média, $\dfrac{e^{\lambda T}-1}{\lambda}$ horas. Dividida em $n$ partes que guardam o progresso, leva $n\,\dfrac{e^{\lambda T/n}-1}{\lambda}$.
:::

::: demonstracao
Seja $E$ a espera média. A primeira queda chega no instante $X$, com densidade $\lambda e^{-\lambda x}$. Se $X \ge T$, a cópia acabou em $T$. Se $X = x < T$, perderam-se $x$ horas e tudo recomeça. Logo
$$ E = T e^{-\lambda T} + \int_0^T (x + E)\,\lambda e^{-\lambda x}\,dx. $$
A integral de $x\lambda e^{-\lambda x}$ vale $\frac{1 - e^{-\lambda T}}{\lambda} - T e^{-\lambda T}$, e a parte com $E$ vale $E(1 - e^{-\lambda T})$. Os dois termos com $T e^{-\lambda T}$ se cancelam, e sobra $E e^{-\lambda T} = \frac{1 - e^{-\lambda T}}{\lambda}$. Multiplicando por $e^{\lambda T}$, vem o resultado. Cada parte é uma cópia de $T/n$ horas, e as médias se somam.
:::

Uma cópia de 60 horas, com uma queda por dia em média, levaria **268 horas** sem guardar o progresso: onze dias. Dividida em 60 partes de uma hora, leva 61 horas e 16 minutos. O programa que o Discord escreveu guardava, em um arquivo SQLite local, quais trechos já tinha copiado [@ingram2023]. A DBLog guarda a última chave de cada lote terminado, para pausar e continuar [@andreakis2020, p. 3].

Retomar tem um cuidado. O lote que estava em andamento na hora da queda pode ter sido gravado pela metade. Grave de um jeito que aceite repetição: "ponha este valor nesta chave", e não "acrescente esta linha". É a mesma regra do log, pelo mesmo motivo.

## Uma cópia grande ou um milhão de cópias pequenas
A tabela mistura dois desenhos. Notion e Discord trataram o banco como uma coisa só. Messenger e Shopify migraram **por unidade**: uma conta, uma loja. A segunda forma tem uma vantagem que os números de parada não mostram. Cada unidade tem a sua marca, o seu log e a sua prova, e um erro atinge uma unidade.

O Messenger descreve o mecanismo com clareza. Cada conta está em um de três estados parados: não migrada, gravando nos dois, pronta. Entre eles há um estado de passagem. Ao começar, o programa anota a última posição da conta no sistema antigo. Ao terminar a cópia, olha de novo. Se a posição **não mudou**, ninguém escreveu durante a cópia, e a conta avança. Se mudou, ele apaga o que copiou e tenta outra hora [@messenger2018].

É um método mais simples do que o desta aula, porque dispensa o log: troca a captura por insistência. Funciona quando a maioria das unidades fica quieta por alguns segundos. Foi o caso de 99,9% delas. Para as outras, que nunca param, a equipe construiu o caminho completo: um retrato em um instante marcado, uma área intermediária e uma fila que guardava as mensagens até a cópia acabar [@messenger2018].

O desenho por unidade cobra duas coisas. Alguém precisa saber, a cada pedido, **onde mora** aquela conta, e esse registro vira uma peça crítica. E é preciso um inventário no fim: o Messenger rodou um processo só para confirmar que toda conta existente no banco velho tinha sido migrada. Sem ele, a conta esquecida só aparece quando a pessoa volta de férias. Quais unidades vão primeiro é assunto de [aula:coorte].

## Copiar sem atrapalhar quem está usando
A carga inicial compete com clientes pelo mesmo disco. A equipe do Messenger descreve o dilema: ler depressa demais derrubaria o desempenho e causaria erros para as pessoas [@messenger2018]. Três freios são comuns. Copiar em **lotes pequenos**, por ordem da chave, com pausa entre eles. Ler de uma **réplica**, desde que se saiba em que posição ela está. E **medir a origem**, com uma regra escrita: se o tempo de resposta passar de tanto, a cópia para sozinha.

Rebecca Taft, em tese de doutorado no MIT, usa essa ideia como definição. O tempo de mover o banco inteiro é, para ela, o menor tempo em que a mudança **não** tem efeito perceptível nas consultas, e não o tempo que a máquina aguentaria [@taft2017, p. 79]. A tese trabalhou com dados reais de uma varejista brasileira, a B2W, cuja carga no pico do dia é cerca de dez vezes a da madrugada [@taft2017, p. 24]. Em uma empresa assim, a mesma cópia pode ser invisível às três da manhã e desastrosa às oito da noite.

# linhas
## Por que a marca vem antes: a prova
O passo a passo disse que a linha 4 é a mais importante. Agora dá para provar, e a prova mostra também o que mais precisa ser verdade.

::: teorema A marca antes, o log depois
Suponha que:
1. cada mudança confirmada na origem aparece no log uma vez, com a chave e o **valor final** (ou "apagada"), na ordem em que valeu;
2. a marca $m$ foi anotada antes da primeira leitura da cópia;
3. a cópia leu toda chave que existia em $m$ e continuava existindo, cada uma em algum instante entre $m$ e o fim da cópia, vendo só dados confirmados;
4. depois da cópia, o destino aplicou, em ordem, todas as mudanças de $m$ até uma posição $p$, posterior à última leitura.

Então o destino contém exatamente $S_p$.
:::

::: demonstracao
Tome uma chave $k$ qualquer. Há dois casos.

**Alguma mudança de $k$ aparece no log entre $m$ e $p$.** Seja a última delas. Ela deixa no destino o valor final que traz, ou apaga a chave, não importa o que a cópia tenha gravado. Nenhuma mudança posterior de $k$ existe até $p$. Portanto o destino tem para $k$ o mesmo que $S_p$.

**Nenhuma mudança de $k$ aparece entre $m$ e $p$.** Então $k$ tem o mesmo valor em todas as posições desse intervalo, inclusive no instante em que a cópia a leu. A cópia gravou esse valor, e nada o alterou. Se $k$ não existia, a cópia não a viu e o log não a criou.

Nos dois casos, o destino e $S_p$ concordam em $k$. Como $k$ era qualquer uma, concordam em tudo.
:::

A prova usa cada hipótese uma vez, e por isso ela funciona como lista de verificação. Tire a primeira, com um gatilho que não cobre exclusões, e as chaves apagadas caem no segundo caso sem merecer. Tire a segunda, e uma mudança feita antes da marca não aparece no intervalo: é o defeito da primeira passada. Tire a quarta parando cedo, e o destino mistura instantes.

Essa última observação merece uma frase própria. **Antes de alcançar $p$, o destino pode conter uma combinação que nunca existiu na origem.** A conta A como era às nove, e a conta B como era às onze. Ninguém deve consultar o destino nesse período, nem conferir totais, nem ligar uma regra que amarre duas tabelas. É por isso que ferramentas pedem para retirar as chaves estrangeiras antes [@ghostferry].

Três consequências saem de graça da mesma prova:

- **Repetir não estraga.** Aplicar de novo desde $m$, ou desde qualquer posição anterior, leva ao mesmo resultado. O manual do PostgreSQL avisa que, depois de uma queda, o fluxo pode voltar a uma posição anterior e mandar mudanças repetidas [@pglogical]. Com valor final, isso é inofensivo.
- **A ordem só importa dentro de cada chave.** A prova olha uma chave por vez. Dez processos podem aplicar o log ao mesmo tempo, se cada chave for sempre do mesmo processo.
- **A cópia pode ser bagunçada.** Lotes fora de ordem, lidos em instantes diferentes, em paralelo. Tudo serve, desde que nenhum fique sem ler e o log venha depois.

## Quando a cópia e o log andam juntos, nasce uma linha fantasma
O teorema exige que o log seja aplicado **depois** da cópia. Em um banco grande, isso faz a fila crescer por dias. A solução natural é aplicar o log enquanto se copia. E aí aparece um defeito raro e silencioso.

Acompanhe uma única conta. O programa de cópia lê o saldo 100. Na origem, o saldo muda para 70, e depois a conta é apagada. O programa que segue o log aplica as duas mudanças no destino: grava 70 e apaga. Só então o programa de cópia, que tinha parado um instante, grava o 100 que trazia na mão. A conta apagada **ressuscita** no destino, e nenhuma mudança futura vai corrigi-la.

```svg alt="Quatro linhas do tempo: a cópia lê 100; a origem muda para 70 e apaga; o log repete os dois no destino, que fica vazio; por último a cópia grava 100, e a conta volta" legenda="O tempo corre para a direita. A cópia leu cedo e gravou tarde. Entre os dois pontos dela, o log já tinha feito o trabalho certo."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="8" y="57" font-size="15" text-anchor="start" fill="#a9b7c6">Origem</text><path d="M74 52H392" stroke="#334155" stroke-width="3"/><circle cx="150" cy="52" r="8" fill="#facc15"/><text x="150" y="38" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">70</text><circle cx="224" cy="52" r="8" fill="#fb8b8b"/><text x="224" y="38" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">apaga</text><text x="8" y="113" font-size="15" text-anchor="start" fill="#a9b7c6">Cópia</text><path d="M74 108H392" stroke="#334155" stroke-width="3"/><circle cx="104" cy="108" r="8" fill="#6aaeff"/><text x="104" y="94" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">lê 100</text><circle cx="356" cy="108" r="8" fill="#fb8b8b"/><text x="356" y="94" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">grava</text><text x="8" y="169" font-size="15" text-anchor="start" fill="#a9b7c6">Log</text><path d="M74 164H392" stroke="#334155" stroke-width="3"/><circle cx="250" cy="164" r="8" fill="#facc15"/><text x="250" y="150" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">70</text><circle cx="302" cy="164" r="8" fill="#fb8b8b"/><text x="302" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">apaga</text><text x="8" y="225" font-size="15" text-anchor="start" fill="#a9b7c6">Destino</text><path d="M74 220H392" stroke="#334155" stroke-width="3"/><circle cx="302" cy="220" r="8" fill="#34d399"/><text x="302" y="206" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">vazio</text><circle cx="356" cy="220" r="8" fill="#fb8b8b"/><text x="356" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">100</text><path d="M302 116V206" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4" opacity="0"/><path d="M356 118V182" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">a conta apagada voltou</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M104 108H356V220"/></circle></svg>
```

O programa testa todas as ordens possíveis desses passos. Ele não simula pressa nem sorteio: enumera.

```python rodar
from itertools import permutations

PASSOS = ["muda", "apaga", "lê", "grava", "aplica1", "aplica2"]
ANTES = [
    ("muda", "apaga"),
    ("lê", "grava"),
    ("muda", "aplica1"),
    ("apaga", "aplica2"),
    ("aplica1", "aplica2"),
]


def possivel(ordem):
    return all(ordem.index(a) < ordem.index(b) for a, b in ANTES)


def travado(ordem):
    entre = ordem[ordem.index("lê") : ordem.index("grava")]
    return not {"muda", "apaga"} & set(entre)


def rodar(ordem):
    origem, destino, lida = 100, None, None
    for passo in ordem:
        if passo == "muda":
            origem = 70
        elif passo == "apaga":
            origem = None
        elif passo == "lê":
            lida = origem
        elif passo == "grava" and lida is not None:
            destino = lida
        elif passo == "aplica1":
            destino = 70
        elif passo == "aplica2":
            destino = None
    return destino == origem


def contar(regra):
    ordens = [o for o in permutations(PASSOS) if possivel(o) and regra(o)]
    return len(ordens), sum(not rodar(o) for o in ordens)


def com_marcas(ordem):
    origem, log, pedaco = 100, [], None
    for passo in ordem:
        if passo == "lê":
            pedaco = origem
        else:
            origem = {"muda": 70, "apaga": None}.get(passo, origem)
            log.append(passo)
    destino, janela = None, False
    for passo in log:
        if passo == "baixa":
            janela = True
        elif passo == "alta" and pedaco is not None:
            destino = pedaco
        elif passo in ("muda", "apaga"):
            destino = 70 if passo == "muda" else None
            pedaco = None if janela else pedaco
        janela = janela and passo != "alta"
    return destino == origem


def contar_marcas():
    ordem_certa = [
        ("muda", "apaga"),
        ("baixa", "lê"),
        ("lê", "alta"),
    ]
    ordens = [
        o
        for o in permutations(["muda", "apaga", "baixa", "lê", "alta"])
        if all(o.index(a) < o.index(b) for a, b in ordem_certa)
    ]
    return len(ordens), sum(not com_marcas(o) for o in ordens)


print("sem cuidado: ordens e erros", contar(lambda o: True))
print("com trava: ordens e erros", contar(travado))
print("com marcas: ordens e erros", contar_marcas())
```

Sem cuidado, 5 das 30 ordens terminam erradas. Em produção, elas são muito mais raras, porque a pausa precisa cair no pedaço certo. Com bilhões de linhas, o raro acontece algumas vezes, e ninguém fica sabendo.

A primeira proteção é a **trava**: quem copia segura a linha na origem entre ler e gravar, e nenhuma mudança se mete no meio. A Ghostferry, ferramenta da Shopify, fazia assim. Os autores modelaram o algoritmo em uma linguagem de especificação antes de escrever o programa, e o modelo encontrou um erro de ordem que corromperia dados em casos raros [@wu2018]. Eles mesmos avisam que examinar um modelo pequeno não prova que o programa está correto [@ghostferry]. O preço da trava é conhecido: quem usa o serviço espera.

A segunda proteção é comparar **versões**. Cada linha traz um número que só cresce, e ninguém grava uma versão por cima de outra mais nova. O Notion fez assim: a carga pulava as linhas que já tinham atualização mais recente, e por isso a carga e o programa que alcançava podiam rodar em qualquer ordem [@notion2021]. Funciona, com uma condição que costuma ser esquecida. Uma linha apagada não tem versão, porque não há linha. Se o destino a remove de verdade, o lote atrasado encontra um espaço vazio, conclui que não há nada mais novo e grava o fantasma. É preciso guardar uma **lápide**: a chave, a versão da exclusão e a marca de que morreu. As lápides ficam até a carga inteira acabar.

## As duas marcas que dispensam a trava
A DBLog, da Netflix, resolve sem travar e sem lápide. Para cada lote, ela grava na origem uma linha especial, a **marca baixa**. Lê o lote. Grava outra, a **marca alta**. As duas aparecem no log, no meio das mudanças comuns. O programa que lê o log presta atenção no trecho entre elas, e retira do lote toda chave que mudou ali. Quando a marca alta passa, grava o que sobrou do lote e segue em frente [@andreakis2020, p. 3-4].

::: teorema O lote entre duas marcas não atropela ninguém
Seja um lote lido em um instante entre a marca baixa, na posição $b$, e a marca alta, na posição $h$, vendo só dados confirmados. O destino aplica o log em ordem. Ao chegar a $h$, grava as linhas do lote cujas chaves **não** mudaram entre $b$ e $h$. Então, para cada chave gravada, o destino fica com o valor de $S_h$.
:::

::: demonstracao
Seja $k$ uma chave do lote que não mudou entre $b$ e $h$. O valor dela é o mesmo em todo esse trecho. A leitura caiu dentro dele, então trouxe esse valor, que é o de $S_h$. O destino o grava logo depois de aplicar tudo até $h$, e antes de aplicar qualquer coisa posterior. Portanto nenhum valor mais novo é coberto.

As chaves retiradas do lote mudaram entre $b$ e $h$. O log já deixou nelas o valor da última mudança até $h$, que também é o de $S_h$.
:::

O leitor do log não sabe em que posição exata o lote foi lido. O truque é que **não precisa saber**: precisa de um intervalo que com certeza a contém. A última linha do programa confere todas as ordens, e nenhuma falha. O Debezium, que é aberto, usa a mesma ideia nas cargas incrementais, em blocos de 1.024 linhas por padrão [@debezium].

A vantagem prática é grande. A carga pode parar e continuar no dia seguinte. Uma tabela pode ser recarregada sozinha se algo deu errado. E o log nunca acumula, o que tira de cena a fila de vários dias.

## Quando a linha muda de forma no caminho
Até aqui o destino recebia a mesma linha. Quase nenhuma migração é assim: um campo se divide, um código muda, dois cadastros se juntam. Em que casos a prova continua valendo?

Chame de $f$ a conversão. Se ela olha **uma linha por vez** e não depende de mais nada, tudo continua. Converter o que a cópia leu e converter cada mudança do log dá o mesmo que converter o estado final, porque a prova já tratava cada chave em separado. O destino termina em $f(S_p)$. É o caso de trocar o formato de uma data ou separar o primeiro nome.

Se a conversão **junta linhas**, a prova quebra. Suponha que o banco velho tem dois cadastros da mesma pessoa, e o novo terá um, com o telefone mais recente. Chega no log: "o cadastro 7 foi apagado". O que o destino faz? Apagar a pessoa está errado, porque o cadastro 12 ainda existe. Não fazer nada pode deixar o telefone do 7, que não vale mais. O valor final da linha nova não está na mudança. Está na mudança **e** no outro cadastro.

::: exemplo Três saídas para conversões que juntam
**Reler.** Ao receber a mudança, o programa busca na origem todas as linhas que formam aquela pessoa e refaz a linha inteira. Não guarda nada a mais no destino, e está correto se a leitura for posterior à mudança. Custa uma consulta a mais na origem por mudança.

**Levar cru e converter lá.** O destino guarda uma cópia fiel das duas linhas e monta a terceira a partir delas. Custa espaço. É a mais fácil de conferir, porque há um ponto do caminho em que os dois lados são comparáveis linha a linha.

**Juntar antes, na origem.** Os cadastros repetidos são resolvidos no sistema velho, com gente olhando. A cópia volta a ser de uma linha para uma linha.
:::

A terceira parece a pior, porque mexe em um sistema que vai morrer. Stefan Strobl, depois de dez anos de casos, argumenta o contrário: recusar qualquer mudança no legado é problemático e até perigoso para o esforço todo, e cada lacuna preenchida no sistema velho simplifica e acelera a migração [@strobl2019, p. 81-82]. A equipe de Pernambuco chegou à mesma escolha sozinha. Corrigiu os dados na fonte, para não encher os programas de conversão de exceções, e escreveu 32 programas só para isso [@mendonca2009, p. 106].

Se a junção perde informação, a volta depois do corte também se perde. A conta do que guardar para poder desfazer está em [aula:reversivel].

## Quatro provas de igualdade, e o que cada uma deixa passar
A cópia está pronta. Falta mostrar que está certa. O programa estraga uma tabela de quatro maneiras e pergunta quem percebe.

```python rodar
from hashlib import sha256


def resumo(linha):
    texto = repr(linha).encode()
    return int(sha256(texto).hexdigest()[:16], 16)


def provas(tabela):
    linhas = list(tabela.items())
    return {
        "contagem": len(linhas),
        "soma": sum(saldo for _, saldo in linhas),
        "resumo": sum(map(resumo, linhas)) % 2**64,
    }


def criar():
    certa = {n: 100 + n for n in range(1, 1001)}
    sem_a_7 = {k: v for k, v in certa.items() if k != 7}
    return certa, {
        "linha perdida": sem_a_7,
        "valor velho": certa | {7: 1},
        "erros que se anulam": certa | {7: 112, 8: 103},
        "saldos trocados": certa | {7: 108, 8: 107},
    }


certa, danos = criar()
base = provas(certa)
for nome, tabela in danos.items():
    obtida = provas(tabela)
    acham = [p for p in base if base[p] != obtida[p]]
    print(f"{nome}: quem percebe {acham}")
```

A contagem percebe um estrago em quatro. A soma percebe dois. O **resumo** percebe todos, porque depende da chave e do valor de cada linha. A troca de saldos entre duas contas é o caso que separa as provas: a contagem é a mesma, a soma é a mesma, a lista de saldos é a mesma, e duas pessoas estão com o dinheiro uma da outra.

O resumo pode falhar por coincidência. Se ele tem 64 bits e se comporta como um sorteio, a chance de uma faixa estragada ter o mesmo resumo da certa é de $2^{-64}$. Conferindo 40 mil faixas por dia durante 90 dias, a chance de alguma coincidência não passa de 2 em 10 trilhões. Preocupe-se com outras coisas. Duas delas são mais prováveis: a linha apresentada de um jeito diferente nos dois bancos, como `10.0` e `10.00`, que acusa erro onde não há; e a coluna que ficou **de fora** do resumo, que esconde erro onde há.

## O que "igual" quer dizer quando os bancos são diferentes
Antes de calcular o resumo, os dois lados precisam escrever a linha **do mesmo jeito**. Chame isso de forma comum: um texto único para cada linha, produzido por uma regra que os dois bancos conseguem seguir. Sem ela, a prova acusa milhões de diferenças que não existem, e a equipe aprende a ignorá-la.

| O dado | Parece diferente e é igual | Parece igual e é diferente |
|---|---|---|
| Número | `10.0` e `10.00` | Um valor cortado na terceira casa |
| Texto | `Ana` e `Ana ` com espaço no fim | Um acento trocado por sinal parecido |
| Data e hora | `09:00-03:00` e `12:00Z` | `09:00` sem dizer o fuso |
| Vazio | Texto vazio e nulo, em alguns bancos | "Não informado" e "informado como zero" |
| Decimal guardado como número aproximado | `0.1` e `0.1000000000000000055` | Dois valores que a conta futura vai separar |

A coluna da esquerda gera alarme falso. A da direita é pior: passa em silêncio se a forma comum for generosa demais. Se a regra apaga espaços, ela esconde o cadastro em que o espaço importava. Se arredonda, esconde o centavo.

Uma disciplina resolve quase tudo. **Escreva a forma comum antes de ver as diferenças**, campo por campo, com quem entende do negócio. Quando uma diferença aparecer e alguém propuser afrouxar a regra, trate como mudança de contrato: motivo, nome e data. É a mesma cautela que [aula:sombra] pede para a folga da comparação.

## Achar três linhas sem ler todas pela rede
Trazer 400 milhões de linhas de cada lado para comparar em um terceiro lugar é caro. Calcule o resumo **dentro** de cada banco, por faixa de chaves, e traga só os resumos. Leia linha a linha apenas as faixas que discordam. O exemplo roda no DuckDB: duas linhas com saldo errado, uma que faltou e uma que só existe no destino.

```sql rodar
create table origem as
  select range as id, 100 + range % 50 as saldo
  from range(1, 100001);
create table destino as
  select id, case when id in (31007, 31008) then 0 else saldo end
    as saldo
  from origem where id <> 74500;
insert into destino values (100500, 20);

with linhas as (
  select 'o' as lado, id, saldo from origem
  union all
  select 'd', id, saldo from destino
), numeros as (
  select lado, id // 1000 as faixa,
         ('0x' || substr(md5(id || ':' || saldo), 1, 12))::bigint
           as numero
  from linhas
)
select faixa,
       count(*) filter (where lado = 'o') as na_origem,
       count(*) filter (where lado = 'd') as no_destino
from numeros
group by faixa
having sum(numero) filter (where lado = 'o')
  is distinct from sum(numero) filter (where lado = 'd')
order by faixa;
```

Três faixas entre 101. A faixa 31 tem a mesma quantidade dos dois lados e saldos errados. A 74 perdeu uma linha. A 100 tem uma a mais no destino, que uma busca feita só a partir da origem nunca acharia.

No cartório, com faixas de 10 mil linhas, são 40 mil resumos de cada lado, o que cabe em menos de um megabyte. Se 40 linhas estão erradas, no pior caso em 40 faixas diferentes, relê-se 400 mil linhas, 0,1% do total. Faixas menores releem menos e trazem mais resumos. Pesquisadores levaram a ideia ao limite: David Eppstein e colegas mostraram como duas máquinas descobrem o que difere entre dois conjuntos trocando dados na proporção **da diferença**, e não do tamanho deles [@eppstein2011]. Para uma migração, as faixas costumam ser suficientes, e qualquer pessoa consegue explicar o resultado.

```svg alt="Doze faixas na origem e doze no destino; três não combinam; uma delas é aberta e mostra as linhas 31007 e 31008 com saldo zero no destino" legenda="As faixas verdes não são lidas de novo. De cada faixa vermelha, leem-se as linhas dos dois lados. Aqui, a contagem da faixa aberta é igual, e dois saldos estão errados."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">um resumo por faixa</text><text x="8" y="63" font-size="15" text-anchor="start" fill="#a9b7c6">origem</text><rect x="70" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="96" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="122" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="148" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="174" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="200" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="226" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="252" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="278" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="304" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="330" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="356" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="8" y="107" font-size="15" text-anchor="start" fill="#a9b7c6">destino</text><rect x="70" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="96" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="122" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="148" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M153 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><rect x="174" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="200" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="226" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="252" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M257 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><rect x="278" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="304" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="330" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="356" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M361 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M158 118V143" stroke="#facc15" stroke-width="2.5"/><path d="M158 152l-6 -9h12z" fill="#facc15"/><rect x="70" y="154" width="250" height="96" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="86" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">31006</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#34d399">106</text><text x="280" y="180" font-size="15" text-anchor="middle" fill="#34d399">106</text><text x="86" y="207" font-size="15" text-anchor="start" fill="#a9b7c6">31007</text><text x="200" y="207" font-size="15" text-anchor="middle" fill="#fb8b8b">107</text><text x="280" y="207" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="86" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">31008</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b">108</text><text x="280" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="195" y="276" font-size="15" text-anchor="middle" fill="#facc15">só esta faixa é lida linha a linha</text></svg>
```

## Comparar enquanto tudo se mexe
Falta o mais delicado. Os dois bancos continuam mudando durante a conferência, e o destino está sempre um pouco atrás. Uma comparação ingênua encontra diferenças que não são erro.

O Facebook usou a saída mais limpa, porque os dois lados entendiam a mesma posição: abria uma leitura congelada em cada um, no mesmo ponto do log, e comparava contagem e resumo [@matsunobu2020, p. 3225]. Entre produtos diferentes, isso raramente existe. Mas as duas marcas servem outra vez, e a consequência é da aula. Leia a faixa na origem entre duas marcas. Quando o destino terminar de aplicar a marca alta, leia a mesma faixa nele. Pelo teorema, toda chave que **não** mudou entre as marcas precisa estar igual. Se não está, é erro de verdade, e não atraso. As que mudaram ficam para a próxima rodada.

Resta um incômodo. Uma linha que muda o tempo todo sempre cai entre as marcas e nunca é julgada. O serviço da AWS documenta exatamente isso: linhas modificadas continuamente ficam **suspensas**, sem validação [@awsdmsval]. São as contas mais movimentadas, as que mais importam. Para elas, o único jeito é parar a escrita por um instante, e o corte é uma boa ocasião.

## Uma amostra acha o erro comum e perde o raro
Quando ler tudo é caro demais, equipes sorteiam. O Notion sorteou pontos do espaço de chaves e comparou trechos contíguos a partir deles, porque a leitura completa seria proibitiva [@notion2021]. O Discord comparou uma parte pequena das leituras [@ingram2023].

Faça a conta antes de aceitar. Com 40 linhas erradas em 400 milhões, uma amostra de um milhão de linhas tem 90% de chance de **não** encontrar nenhuma. Para ter 95% de chance de achar ao menos uma, são necessários 30 milhões. É a regra do três, demonstrada em [aula:sombra], vista pelo outro lado.

A amostra serve para descobrir um erro **sistemático**, como uma conversão que estraga uma data em cada vinte. Ela não serve para afirmar que nenhuma linha se perdeu. Se o seu relatório precisa dessa frase, leia tudo, uma vez, por faixas.

# quebre
## A ferramenta de segurança que derruba a origem
A marca no lugar errado estraga o destino, que ninguém usa ainda. O próximo defeito estraga a **origem**, que todo mundo usa.

Para que o log não suma antes de ser lido, o PostgreSQL permite reservar uma posição, chamada *slot*. Enquanto ela existir, o banco guarda tudo o que veio depois. O manual avisa que a reserva não sabe se há alguém lendo: ela segura o log mesmo sem nenhuma conexão, e em casos extremos isso pode levar o banco a se desligar [@pglogical]. Por padrão, não há limite para quanto log ela retém [@pgwal].

Imagine a sexta-feira. O programa de migração cai às seis da tarde. O serviço continua, saudável, gravando. O log cresce o fim de semana inteiro. No domingo à noite, o disco da **produção** enche. A migração, que ainda não servia a ninguém, parou a empresa.

Três proteções, e as três são configuração. Um limite para o log retido, sabendo que ultrapassá-lo invalida a cópia e obriga a recomeçar: é a troca certa, porque recomeçar é barato e parar a origem não é. Um alarme sobre o **tamanho retido**, na mão de quem cuida da produção, e não só da equipe de migração. E a remoção da reserva no dia em que o projeto acaba ou é cancelado.

## O que não viaja no log
Uma réplica lógica entrega linhas. Um banco tem mais do que linhas, e a lista do que fica para trás está nos manuais, em seções que poucos leem.

| O que fica | O que acontece depois do corte | O que fazer |
|---|---|---|
| Mudança de estrutura | A replicação para com erro, ou a coluna nova não chega | Congelar a estrutura, ou mudar primeiro no destino |
| Contador que gera números | A primeira conta nova pede um número já usado | Avançar o contador no destino, com folga |
| Objetos grandes, em alguns bancos | O documento não abre | Copiar por fora, com conferência própria |
| Gatilhos do destino | Não disparam na cópia, ou disparam em dobro | Decidir um a um e escrever a decisão |
| Tabela sem chave | A validação não a examina | Criar uma chave antes |
| Ordem do alfabeto diferente | Faixas de texto não se alinham, e a validação falha | Comparar por uma ordem fixa |
| Colunas mascaradas | A validação as ignora | Conferir a regra de máscara à parte |

As três primeiras linhas estão nas restrições da replicação do PostgreSQL [@pgrestr]. As três últimas, nas limitações da validação do serviço da AWS, que também para de validar quando passa de 10 mil falhas [@awsdmsval]. Faça a sua lista a partir do manual **dos seus** dois bancos, na versão que você usa. As listas mudam: a versão 19 do PostgreSQL trouxe um comando para acertar os contadores que as anteriores não tinham [@pgrestr].

O contador é o mais cruel. Tudo confere na véspera, porque o contador não é uma linha. O corte dá certo. A primeira pessoa a abrir uma conta recebe um erro, e a equipe olha para o lugar errado durante uma hora.

## O motivo de apagar também não viaja
No Cartório Digital, um registro sai do banco de ativos por duas razões. Ou foi **baixado**, e uma rotina o copiou antes para o banco de arquivo. Ou foi **eliminado**, porque a pessoa pediu e a lei mandava atender. No log do banco de ativos, as duas saídas aparecem iguais: a chave tal foi apagada.

O destino precisa distinguir. Se tratar tudo como eliminação, apaga a história do cartório. Se tratar tudo como arquivo, guarda o dado de quem pediu para sair.

| Caminho | O que resolve | O que deixa passar |
|---|---|---|
| Copiar o arquivo uma vez, no começo | A história até hoje | Tudo o que for baixado depois da cópia |
| Ignorar as exclusões dos ativos | Ninguém some por engano | A eliminação pedida nunca chega ao destino |
| Recopiar o arquivo à mão, todo mês | Quase tudo | Até um mês de erro, e a semana em que alguém esquece |
| Capturar mudanças nos dois bancos | Os dois motivos, por dedução | Mais uma captura para vigiar |

A quarta permite uma regra curta: **está no arquivo, foi baixado; não está em nenhum, foi eliminado.** Falta um cuidado com o tempo. As duas capturas andam em velocidades diferentes, e a exclusão pode chegar antes da cópia que a precedeu. Só decida depois que a captura do arquivo tiver passado do instante em que o registro saiu dos ativos. Até lá, o destino marca "saiu, motivo pendente".

E a regra **deduz**, não prova. Uma rotina que apagou sem copiar produz o mesmo sinal de uma eliminação. Por isso o Cartório Digital compara com o livro de pedidos. Em um mês inventado, houve 4.100 saídas: 4.076 estavam no arquivo e 24 não. O livro tinha 22 pedidos. As duas que sobraram eram falha da rotina, e ninguém as teria visto. A eliminação confirmada precisa alcançar também o destino e as cópias, com as exceções que a lei lista [@lgpd, art. 15 e 16].

No papel, estava resolvido. O banco de arquivo, porém, tem dona. Rute cuida dele há onze anos e respondeu ao pedido em uma linha: "Captura no meu banco, não. O log vai crescer e encher o disco".

Caio, que recomenda a solução e não chefia ninguém ali, ouviu a frase de dois jeitos. O primeiro é técnico, e **ela está certa**: uma captura parada segura o log e pode derrubar a origem, como esta parte da aula já mostrou. O segundo é uma hipótese. Até ontem ninguém mexia naquele banco sem falar com ela, e um programa de outra equipe lendo o log muda isso. Hipótese se pergunta, e não se anuncia. Ele perguntou: "Além do disco, o que mais te preocupa?". Rute respondeu: "Que daqui a um mês o alarme toque às três da manhã, e o telefone seja o meu".

Havia duas respostas razoáveis. Subir o assunto para a diretoria, que mandaria ligar a captura, com o prazo salvo e uma pessoa contrariada na ponta que mais importa. Ou aceitar as condições dela e perder duas semanas. Caio aceitou, e o acordo coube em três linhas:

- o log retido tem teto, e ao chegar nele a captura cai sozinha, sem levar o banco junto;
- Rute pode desligar a captura sem pedir licença, e avisa depois;
- o alarme toca na equipe da migração.

O preço apareceu na segunda linha. Se ela desligar, o arquivo precisa ser recopiado desde o começo. O projeto aceitou esse risco por escrito.

Jeffrey Ford, Laurie Ford e Angelo D'Amelio criticam a visão em que a resistência mora só em quem recebe a mudança. Para eles, quem propõe também a produz, com o que faz e com o que deixa de fazer, e ela pode ser um recurso [@ford2008]. É um artigo teórico, do qual lemos o resumo, e não uma prova de que toda objeção melhora o projeto. Algumas só atrasam. O teste prático é perguntar que condição faria a pessoa dizer sim. Quem tem uma objeção técnica costuma responder com um número ou um limite.

::: exercicio Responda a Rute
Ela escreveu: "Captura no meu banco, não. O log vai crescer e encher o disco". Escreva a resposta em até seis linhas, antes de qualquer reunião.
:::

::: solucao
"Rute, você tem razão sobre o log: uma captura parada o segura. Preciso saber quais registros foram baixados e quais foram eliminados, e hoje só o seu banco diz isso. Posso propor um teto para o log, com a captura caindo antes de o disco sofrer? Que limite você poria? E quem deve ser chamado se algo parar? Se nenhum limite servir, me diga, e eu levo o plano com a recópia mensal e o erro que ela traz."

**Critérios.** Reconhece a parte certa com o motivo, e não com um elogio? Diz para que precisa do dado? Pede a ela um número, e não uma permissão genérica? Mostra o plano se a resposta continuar não? Evita dizer que ela tem medo de perder o controle? Quem copiou a diretoria na primeira resposta perde o ponto principal.
:::

Quem é principal faria outra pergunta: por que o sistema de origem não grava o motivo? Uma coluna "saiu por" custaria pouco no próximo sistema e pouparia a dedução. Quem dirige olharia para Rute como a única pessoa que conhece aquele banco e trataria disso antes do corte.

## Noventa e nove vírgula noventa e sete por cento
O caso de Pernambuco merece voltar, porque foi contado por dentro, com os defeitos. A migração moveu 99,97% dos dados. Os 0,03% que faltaram eram quase 40 mil linhas, e a causa foi encontrada: falhas no **sincronismo de inclusões e exclusões**, o programa que levava as mudanças feitas durante a cópia. Os gestores decidiram aceitar e resolver depois da implantação [@mendonca2009, p. 112].

O autor tem um bom argumento a favor do resultado. Nos projetos anteriores da mesma casa, em média 3,7% dos dados eram rejeitados [@mendonca2009, p. 115]. Comparado com a história, foi um salto. O mesmo texto registra a lição sobre o que quase deu errado: o sincronismo tinha sido subestimado no planejamento, precisou de 108 programas e não pôde ser bem testado, porque o ambiente de teste tinha poucos dados [@mendonca2009, p. 108-109].

A frase "99,97%" pede três perguntas antes do aplauso. **Quais** linhas faltaram: espalhadas, ou todas de um mês, de um contribuinte, de um tipo? **Quem** é afetado, e saberá? E o que está escrito sobre o **prazo** do conserto, com dono? Aceitar uma diferença conhecida pode ser a decisão certa. Aceitá-la sem lista de linhas é outra coisa.

## A cópia perfeita e o banco parado
Em abril de 2018, o banco britânico TSB levou cerca de 5,2 milhões de clientes para uma plataforma nova, quase tudo em um fim de semana. O regulador registra que a migração **dos dados** foi bem-sucedida. E registra, na mesma frase, que clientes ficaram sem acesso ao banco pela internet, pelo celular, por telefone e nas agências, com alguns problemas que duraram meses [@pra2022, p. 9 e 17].

O TSB errou em muitas frentes, e elas pertencem a [aula:bigbang]. Aqui interessa uma só: "os dados estão certos" e "o serviço funciona" são afirmações independentes. A verificação desta aula prova a primeira. O banco novo ainda precisa responder às consultas de verdade, no volume de verdade, com os índices que tem. Isso se testa com leituras reais repetidas no destino, que é a técnica de [aula:sombra], **antes** do corte.

O artigo do Facebook mostra a diferença na prática. Com os dados conferidos, a repetição de consultas reais ainda encontrou buscas que devolviam **menos linhas** do que deviam, por um defeito em um filtro do motor novo [@matsunobu2020, p. 3225]. As linhas estavam lá. A pergunta não as encontrava.

## Quem copia não deve ser quem confere
Suponha que a pessoa que escreveu a conversão entendeu mal uma data: achou que estava no horário de Brasília, e estava no horário universal. Ela escreve também o programa de conferência, com a mesma ideia na cabeça. Os dois erram três horas para o mesmo lado, e a conferência aprova.

O Notion percebeu isso e separou os papéis: a lógica de migração e a de verificação foram escritas por pessoas diferentes, porque a mesma pessoa tenderia a repetir o mesmo erro nas duas etapas [@notion2021]. É uma medida de custo quase zero, e a única desta aula que não aparece em nenhuma ferramenta.

A separação ajuda e não garante. Pessoas que leem a mesma especificação errada erram juntas, e a evidência está em [aula:sombra]. O complemento é conferir contra algo de **fora**: o total que a contabilidade fechou no mês, o extrato que o cliente tem em casa, o relatório já entregue ao órgão. Em Pernambuco, a aceitação exigia que os extratos dos contribuintes saíssem iguais nos dois sistemas em pelo menos 24 meses fechados [@mendonca2009, p. 83]. Esse número não veio do programa de cópia.

## Mil trezentas e doze diferenças, e Bento leu o próprio nome
Às 8h02 de uma quinta-feira, catorze pessoas do Cartório Digital recebem a mesma mensagem: "Conferência da madrugada: 1.312 faixas com diferença". Quem mandou foi Luísa, que escreve a prova. Às 8h05, Heloísa, a diretora, responde a todos: "Bento, o que houve?".

Bento escreveu a cópia. Ele soube do problema junto com a diretora, com a pergunta já feita.

Às 9h30, os dois sabem o que aconteceu. Das 1.312 faixas, 1.290 têm um espaço no fim do tipo de documento. A regra combinada mandava ignorá-lo, e a prova de Luísa esqueceu uma coluna. As outras 22 são erro de Bento: um valor cortado na terceira casa. **Os dois erraram**, e por uma hora e meia só um deles teve o nome na conversa.

### Por que ela não avisou antes
Bento pergunta isso no corredor, com a voz baixa de quem está bravo. A resposta de Luísa é boa. A aula acabou de dizer que quem copia não deve ser quem confere. Se ela mostra a lista a Bento primeiro, e a diferença some antes de alguém ver, quem acreditará no zero do mês que vem? Já aconteceu com ela, em outro projeto: avisou por gentileza, e o relatório saiu limpo.

Bento também tem razão. Ele reconheceria o espaço em dez minutos. Trabalha de madrugada há três semanas e aceita ouvir que errou. O que o fere é descobrir na frente da chefe, sem ter tido tempo de olhar.

A briga vem do desenho. A separação de papéis disse **quem escreve** a prova. Esqueceu de dizer quem recebe o resultado, a que horas e com que palavras.

Xihui Zhang e colegas chamam o teste de trabalho de natureza adversária, porque alguém julga o que o outro fez. No modelo que testaram, os julgamentos nascidos do conflito, sobre a tarefa **e sobre as pessoas**, pesam contra a avaliação da qualidade do programa e a satisfação com o trabalho [@zhang2013]. Lemos só o resumo, e o estudo fala de quem programa e de quem testa, e não de migração de banco. Ele ajuda a escolher onde mexer: na forma do aviso, já que o julgamento faz parte do serviço.

### O acordo de sexta-feira
Eles recusam dois caminhos. Continuar como está protege a prova e ensina Bento a temer as 8 horas. Mostrar a ele primeiro, em segredo, protege Bento e tira o valor da prova.

Fica um terceiro. O resultado é **gravado às 6h**, com hora, em um lugar que nenhum dos dois consegue alterar. Os dois o recebem no mesmo minuto. Às 10h, a mensagem vai para todos, com o número da madrugada intacto e uma coluna nova:

| De onde veio | Faixas | O que se fará |
|---|---|---|
| Da prova | 1.290 | Luísa acrescenta a coluna que faltou à forma comum |
| Da cópia | 22 | Bento corrige o corte e recopia as 22 |
| Da origem | 0 | |
| Ainda não sabemos | 0 | |

Bento pode explicar uma linha, e não pode apagá-la. Se os dois discordarem da classificação, fica "ainda não sabemos". E há uma exceção, para não esconder o que é grave: diferença em saldo ou em nome de titular vai para todos às 6h, com ou sem explicação.

**O preço.** A diretoria passa a saber quatro horas depois do resultado, e duas mais tarde do que antes. Um dia, uma dessas manhãs vai custar caro. E Luísa teve de assinar 1.290 linhas em que o erro era dela, diante das mesmas catorze pessoas.

::: exercicio O aviso das 8 horas
Você confere o trabalho de um colega e achou 40 diferenças. Ainda não sabe a causa de nenhuma. Escreva a mensagem ao grupo, em até quatro frases, e o que combina com o colega antes de mandá-la.
:::
::: solucao
Ao colega: "O resultado saiu às 6h e está gravado: 40 diferenças. Mando ao grupo às 10h, com o que tivermos descoberto até lá. O número não muda". Ao grupo: "A conferência das 6h achou 40 faixas com diferença. Ainda não sabemos se a causa está na cópia, na prova ou na origem. Nenhuma envolve saldo. Voltamos às 16h com a causa de cada uma ou com a lista do que falta entender".

**Correção, de 0 a 5.** O número sai inteiro (1). A causa aparece como desconhecida, sem nome de pessoa (1). A prova entra na lista de suspeitos (1). O colega sabe antes, e não ganha o poder de alterar (1). Há hora para voltar e um limite para o que não espera (1).
:::

**Um degrau acima.** Quem é principal desenha o caminho do resultado junto com a separação de papéis: autoria, hora, destinatários e exceção. Uma diretora olha para as próprias quatro palavras. Heloísa perguntou "Bento, o que houve?" por hábito, a primeira pessoa que lhe veio à cabeça. E tinha escrito na meta do projeto "zero diferenças", o que faz de cada achado de Luísa uma má notícia. Ela troca a meta por outra: toda diferença explicada em dois dias.

## Derrube a migração de propósito
O teorema fala de uma execução sem acidentes. A sua vai ter acidentes, e a hora de conhecê-los é antes. A equipe do Facebook incluiu na lista de testes derrubar de propósito réplicas e servidores principais com o motor novo, para verificar que se recuperavam [@matsunobu2017]. A do GitHub relata que só depois de preparar e exercitar o roteiro descobriu que ele cabia em dezenas de milissegundos [@maurer2021].

Um ensaio que vale tem quatro quedas, uma por vez: o programa de cópia no meio de um lote, o programa que segue o log, a rede entre os dois lados e o banco de destino. Depois de cada uma, retome e passe a conferência completa. Se o resumo por faixa fecha após as quatro, a retomada funciona. Se só foi testado o caminho feliz, o que se sabe é que o caminho feliz existe.

O ensaio também mede. Anote a velocidade da cópia, a da aplicação e o tamanho da fila, e troque os números do plano, que eram palpites, pelos medidos. E guarde um pouco de humildade. Depois de anos de preparo, os autores do artigo do Facebook escreveram que promover o motor novo a principal ainda exigiu um salto de fé de que todos os problemas tinham sido achados [@matsunobu2020, p. 3226]. Eles mantiveram réplicas do motor antigo por meses.

## Um visitante no destino
A demonstração supõe que só a cópia escreve no destino. Em projetos reais, alguém "aproveita" o banco novo: um relatório que grava uma tabela auxiliar, um teste que esqueceu dados, um serviço configurado cedo demais.

Um resumo conferido ontem não protege contra a gravação de hoje. A Ghostferry trata isso como um problema separado e tem uma peça só para ele: acompanha o log **do destino** e para tudo se aparecer uma escrita que não traz a assinatura da ferramenta [@ghostferry]. Sem ferramenta, a versão simples é boa: até o corte, uma única credencial tem permissão de gravar no destino.

## A janela da madrugada tem gente dentro
A origem está livre à noite, então a cópia roda à noite. Em Pernambuco, os programas de extração começavam às 17 horas e eram interrompidos às 7 da manhã, todos os dias, e a equipe adaptou os próprios horários a isso. O projeto passou de oito para dezoito meses, com pessoas divididas entre a migração e o trabalho de sempre, o que o autor aponta como uma das causas do atraso [@mendonca2009, p. 101 e 110].

O custo aparece também na qualidade. A decisão mais delicada do projeto, aceitar ou não uma diferença, costuma cair no fim de uma madrugada, com pouca gente e muita vontade de terminar. Três medidas simples ajudam. Faça a cópia **parar e retomar sozinha**, para que ninguém precise vigiá-la. Leve a decisão sobre diferenças para o horário comercial, por regra escrita. E conte as horas noturnas no custo do projeto, porque elas são trabalho, e não dedicação.

## Duas cópias das pessoas
Durante a migração, os dados de cada cliente moram em dois lugares, e às vezes em um terceiro, a fila. Isso traz obrigações que costumam aparecer tarde. Se alguém pede a exclusão dos próprios dados, ela precisa chegar às três cópias, e a fila guarda o valor antigo até ser limpa. Se o banco novo está em outro país, há regras de transferência internacional. E o banco **velho**, depois do corte, precisa de uma data para deixar de existir: a lei brasileira manda eliminar o dado quando a finalidade termina, salvo as exceções que ela lista [@lgpd, art. 15, 16 e 33].

A conversa sobre a cópia, o prazo e o registro está em [aula:sombra] e vale inteira aqui. A diferença é de escala: na sombra copia-se um pedido, e na migração copia-se todo mundo.

## Quando o dado é um livro público
O Cartório Digital da primeira passada tem um problema que uma loja não tem. O registro de um imóvel não é só o estado atual. A história de como ele chegou ali vale tanto quanto o valor de hoje, e às vezes é a única prova que uma família possui.

A norma brasileira para cartórios mudou em 2026 e trata disso. O Provimento 213 do Conselho Nacional de Justiça exige que atos e livros eletrônicos mantenham histórico verificável de versões, registro comprovável de integridade e trilha que não se possa alterar sem deixar marca. Exige também trilhas de auditoria com pessoa, data e hora até o segundo [@cnj213, art. 10 e 12].

Compare com o método desta aula. O log leva **valores finais**. Se uma linha mudou nove vezes durante a carga e o programa grava só a última, o destino tem o valor certo e perdeu oito versões. As tabelas de auditoria do sistema velho não são "dados antigos sem uso": são parte do acervo. E o horário gravado no destino precisa ser o do fato, e não o da cópia.

A mesma norma traz uma ideia que serve a qualquer empresa. Ela define portabilidade e reversibilidade, manda que o contrato com o fornecedor garanta as duas e pede a **comprovação de um teste de extração integral** do acervo, sem depender da boa vontade de quem fornece [@cnj213, art. 2º, 13 e 15]. Traduzindo: prove que você consegue sair, antes de precisar. Uma migração que começa com esse teste feito economiza o mês em que se descobre que o log do banco é "um serviço à parte". O texto citado é o compilado com as mudanças de julho de 2026; confira a versão vigente com quem responde pela área jurídica.

## Quando não fazer assim
O método desta aula é caro. Dispense-o quando uma destas for verdade:

- **O serviço pode parar o bastante.** Se a cópia leva duas horas e há uma janela de seis, pare, copie, confira, religue. Menos peças, menos defeitos, e a comparação é entre dois bancos quietos.
- **O banco de destino é o mesmo produto.** A réplica nativa já resolve carga, captura e posição. Foi o que o GitHub usou para trocar 130 tabelas de lugar [@maurer2021].
- **Os dados podem ser refeitos.** Um índice de busca, um painel, um cache. Reconstruir a partir da fonte é mais seguro do que migrar.
- **Só o recente importa.** Se ninguém consulta o que tem mais de cinco anos, mova o recente e arquive o resto. O Discord considerou essa divisão e desistiu quando conseguiu copiar tudo depressa [@ingram2023].

::: limite O que a evidência desta aula não alcança
Os sete casos da tabela foram publicados pelas próprias equipes, depois do sucesso, e o de Pernambuco foi escrito por quem propôs o método. O relatório do regulador sobre o TSB é independente e trata de um fracasso. Não encontramos, nesta busca, um levantamento que diga que fração das migrações perde linhas sem perceber. Por definição, quem não percebeu não publicou.
:::

# agora
## O plano da cópia, em uma página
Este é o plano do Cartório Digital, preenchido. Tudo é inventado. A coluna da direita é a que muda de projeto para projeto.

| Campo | Preenchimento |
|---|---|
| O que move | 38 tabelas, 400 milhões de linhas. Fica fora: o índice de busca, que será refeito |
| "Igual" quer dizer | Mesmas chaves; textos sem espaço no fim; datas no horário universal; valores com duas casas |
| De onde vem a mudança | Log do banco, valor final por linha |
| O que o log não traz | Contadores, 2 tabelas sem chave, imagens de documentos. Um dono para cada |
| Velocidades medidas | Copia 20 mil/s à noite; origem grava 1.375/s em média e 3.000/s no pico; destino aplica 4.000/s |
| Tempo até alcançar | Cerca de 9 horas, com carga à noite. Log guardado por 72 horas |
| Freio | A cópia para se a resposta da origem passar de 80 ms por 5 minutos |
| Limite do log retido | 200 GB. Se passar, a cópia é perdida e recomeça. Alarme em 100 GB, para o plantão da produção |
| Provas | Contagem e resumo por faixa de 10 mil, todo dia, entre duas marcas; soma por mês fechado contra a contabilidade |
| Quem escreve a cópia | Bento |
| Quem escreve a prova | Luísa, a partir da especificação, sem ler o programa de Bento |
| Quem grava no destino | Uma credencial só, até o corte |
| Pronto quer dizer | 7 dias seguidos sem diferença entre as marcas, um fechamento de mês incluído, consultas reais repetidas no destino |
| Se der errado antes do corte | Apagar o destino e recomeçar da marca nova. Ninguém é afetado |
| Banco velho | Somente leitura por 90 dias; eliminado em data marcada, com registro |

A linha mais útil para quem aprova o orçamento é "pronto quer dizer". Sem ela, a migração termina quando alguém se cansa.

## Seis perguntas para segunda-feira
1. Onde está escrito o instante, ou a posição, em que a cópia começou?
2. O destino aplica mudanças mais depressa do que a origem as produz, **no dia inteiro**? Mostre o gráfico da fila.
3. Se o programa de migração morrer na sexta à noite, o que enche primeiro, e quem é avisado?
4. Uma linha apagada na origem some do destino? Mostre uma.
5. Quem escreveu a conferência, e o que ela **não** confere?
6. O que acontece com o primeiro cadastro novo depois da troca? Alguém testou?

A quarta pergunta leva cinco minutos e reprova mais projetos do que as outras cinco.

## Exercícios
::: exercicio 1. A fila do posto de saúde
Um sistema de agendamento tem 60 milhões de linhas. A cópia lê 5 mil por segundo. A origem grava 300 por segundo e o destino aplica 500. Quanto tempo desde a marca até alcançar? Por quanto tempo o log precisa ficar guardado?
:::

::: solucao
A carga leva $60.000.000/5.000 = 12.000$ segundos, 3 h 20 min. O total é $aT/(a-w) = 500 \cdot 12.000/200 = 30.000$ segundos, 8 h 20 min. O log precisa durar pelo menos isso, e o dobro é prudente. Aumentar a velocidade de aplicação para 900 derruba o total para 5 horas. Dobrar a velocidade da cópia derruba para 4 h 10 min. As duas mexem no resultado; a primeira também ajuda depois, a segunda não.
:::

::: exercicio 2. O gatilho que faltou
A equipe usa a coluna "alterado em" para achar o que mudou. A cada noite, copia as linhas com data maior que a da última rodada. Diga dois tipos de diferença que essa rotina nunca corrige e uma prova que os encontra.
:::

::: solucao
As linhas **apagadas** na origem continuam no destino, porque não há data para ler. As linhas mudadas por um programa que não atualiza a coluna também passam. Há um terceiro, mais raro: uma gravação demorada que recebe a data no começo e só é confirmada depois que a rotina passou. O resumo por faixa, nos dois sentidos, encontra os três. A contagem encontra parte do primeiro e nada dos outros.
:::

::: exercicio 3. Sete dias de suspensas
A conferência entre marcas mostra 0 diferenças e 212 linhas sempre "em mudança", nunca julgadas, durante sete dias. O que são, e o que você faz?
:::

::: solucao
São linhas tão movimentadas que toda leitura cai em cima de uma mudança: contas de grande movimento, contadores, linhas usadas como fila. Não são prova de erro nem de acerto. Diminua a faixa e a distância entre as marcas, para que o intervalo dure milésimos. As que sobrarem, confira uma a uma no corte, com a escrita parada, porque 212 linhas se comparam em um segundo. E descubra por que mudam tanto: às vezes uma delas é um defeito antigo da aplicação.
:::

::: exercicio 4. Prove que a ordem entre chaves não importa
Dois processos aplicam o log. Um cuida das chaves pares, o outro, das ímpares, cada um na ordem do log. Mostre que, quando os dois terminam em $p$, o resultado é o mesmo de um processo só. Depois diga o que se perde no meio do caminho.
:::

::: solucao
Cada mudança mexe em uma chave só e grava um valor final. O valor de uma chave no fim é o da última mudança **daquela chave** aplicada. Cada processo aplica as mudanças das suas chaves na ordem do log, então a última aplicada em cada chave é a última do log. O outro processo não toca nela. Logo todas as chaves terminam com o valor de $S_p$.

No meio do caminho, perde-se a coerência entre chaves. Uma transferência que tira da conta 2 e põe na conta 3 pode aparecer pela metade no destino por alguns segundos. Quem lê o destino antes do fim precisa saber disso. Regras do banco que amarrem as duas linhas podem recusar a gravação, e é por isso que costumam ficar desligadas até a cópia alcançar.
:::

::: exercicio 5. A soma que engana duas vezes
Mostre que contagem e soma iguais, faixa por faixa, ainda permitem erro, por menor que seja a faixa, desde que ela tenha duas linhas. Em que caso a soma é suficiente?
:::

::: solucao
Em uma faixa com as chaves 1 e 2, valores $x$ e $y$ diferentes, troque os dois. A contagem é 2 e a soma é $x + y$ nos dois lados. O erro existe e as provas não o veem. O argumento serve para qualquer faixa com duas linhas de valores diferentes.

Com faixas de **uma** linha, contagem e soma iguais significam que a chave existe e que o valor é o mesmo: a soma é o próprio valor. É a comparação linha a linha. O resumo existe para dar a uma faixa grande quase o mesmo poder.
:::

::: exercicio 6. Quantos pedaços?
Uma cópia de 20 horas sofre, em média, uma queda a cada 10 horas. Compare recomeçar do zero com dividir em 40 partes. Se guardar o progresso custa 30 segundos por parte, 400 partes são melhores do que 40?
:::

::: solucao
Do zero, a média é $(e^{2} - 1)/0{,}1 = 63{,}9$ horas. Com 40 partes de meia hora, $40\,(e^{0{,}05}-1)/0{,}1 = 20{,}5$ horas, mais 20 minutos para guardar o progresso: 20,8 horas. Com 400 partes, a perda por queda quase some, 20,05 horas, e guardar custa 3 h 20 min: 23,4 horas. Pior.

Existe um tamanho bom no meio, e ele depende das duas medidas. A lição prática é que sair de uma parte para algumas dezenas ganha quase tudo, e que refinar além disso só compensa se guardar o progresso for muito barato.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 7. Questão de qualificação: o prontuário de Vila Nova
A rede de saúde de Vila Nova, fictícia, tem 22 unidades e um banco de prontuários com 180 milhões de linhas. O fornecedor atual encerra o suporte em 75 dias. Você decide o plano.

**Os fatos.** A cópia de teste leva 9 horas. O log do banco antigo dura 12 horas e só o fornecedor pode mudar isso, em 30 dias. A origem grava pouco à noite e muito das 7 às 19 horas; na média do dia o destino aplica 20% mais do que ela grava. O serviço pode parar no domingo, das 0 às 5 horas; as urgências usam papel nesse período. No ensaio, contagem e soma bateram. O resumo mostrou diferença em 0,2% das faixas, todas com registros de antes de 2011. Quem sabe ler esses registros é uma enfermeira aposentada, disposta a ajudar por duas semanas. A tabela de alergias não tem chave.

Decida o caminho, a ordem dos próximos dez dias e o que faria você parar.
:::

::: solucao
**O que os números proíbem.** Copiar tudo com o log de hoje: desde a marca até alcançar, com folga de 20%, são $1{,}2/0{,}2 = 6$ vezes a carga, 54 horas, se a média valer. O log dura 12. Parar tudo no domingo também não cabe: 9 horas não entram em 5.

**O que não espera.** A tabela de **alergias**. Ela não tem chave, então nenhuma validação automática a examina, e é a que pode matar alguém. Dar a ela uma chave, copiar à parte e conferir por inteiro, com gente da enfermagem. Os registros de antes de 2011: o resumo está dizendo que a conversão os lê de outro jeito. Contagem e soma não viram. As duas semanas da enfermeira começam amanhã, e não depois do plano.

**Caminhos defensáveis.**

*Dividir por idade.* Copiar antes, com calma, tudo o que não muda mais, como atendimentos encerrados há mais de dois anos, conferindo com resumo. Sobra uma parte menor e viva, que talvez caiba nas 5 horas de domingo. É o caminho que depende menos do fornecedor. Exige uma regra confiável para "não muda mais", e um registro reaberto a quebra.

*Pedir o log de 72 horas* hoje e fazer a cópia contínua a partir do dia 30. Sobram 45 dias, com dois fechamentos de mês. Depende de um fornecedor que está saindo.

*Capturar por auditoria própria*, com gatilhos no banco antigo, sem esperar ninguém. Soma trabalho a cada gravação de um sistema de saúde em horário de pico, e precisa de ensaio de carga antes.

**O que faria parar.** Uma diferença sem explicação em alergia, medicação ou identificação do paciente. Fila que não zera por três noites. A conversão dos registros antigos sem alguém que confirme.

**Critérios de correção.** Calculou o tempo de alcançar e viu que o log não cobre? Priorizou a tabela sem chave pelo dano, e não pelo tamanho? Leu os 0,2% como problema de significado, e não de cópia? Usou a pessoa que tem o conhecimento enquanto ela está disponível? Deixou um plano para as urgências durante a parada? Disse o que a faria mudar? Um plano que migra tudo e deixa alergias "para validar depois" não passa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que fração dos defeitos de migração cada tipo de prova encontra?

**Material.** Três bases abertas com mais de um milhão de linhas e dois bancos gratuitos de produtos diferentes. Um catálogo de vinte defeitos, tirados de relatos públicos e das limitações dos manuais: exclusão perdida, fuso trocado, espaço no fim do texto, casa decimal cortada, linha fantasma, faixa pulada na retomada.

**Método.** Injete um defeito por vez, em proporções de uma linha em mil, em cem mil e em um milhão. Aplique contagem, soma, amostra, resumo por faixa e repetição de consultas. Registre quem percebeu, quanto tempo levou e quanto leu. Outra pessoa escolhe os defeitos sem contar a quem escreve as provas.

**O que publicar.** A tabela defeito por prova, os programas e os casos em que a prova acusou erro onde não havia.

**Ameaças.** O catálogo vem do que alguém percebeu. Defeitos nunca percebidos não estão nele. Três bases não representam sistemas de trinta anos, e os alarmes falsos dependem muito do par de produtos.

# lembrar
## O que está firme e o que é aposta
**Está firme**, porque foi demonstrado: com a marca antes, valores finais e o log aplicado em ordem até depois da última leitura, o destino é exatamente a origem em uma posição. A cópia só alcança se o destino aplica mais do que a origem grava, e o tempo depende da **diferença** entre os dois. Duas marcas em volta de cada lote evitam a linha fantasma sem trava. Cada demonstração vale para o modelo escrito, e um programa pode desobedecer ao modelo.

**Está bem documentado**: a parada pode ficar em segundos mesmo com volumes enormes, o fim da cópia concentra os casos difíceis, e os manuais listam o que as ferramentas não levam nem conferem.

**É aposta**: a data. Os relatos públicos falam de semanas e de anos, e a diferença quase nunca foi o volume.

## O que ainda se discute
::: debate Zero parada vale o que custa?
**A favor.** Um serviço de mensagens, uma loja ou um hospital não têm hora em que ninguém usa. Parar transfere o custo do projeto para quem está do outro lado.

**Contra.** Cada peça que evita a parada pode falhar em silêncio, e a parada anunciada falha à vista de todos. O Notion aceitou alguns minutos. A equipe do GitHub aceitou que alguns pedidos dessem erro por dezenas de milissegundos, no horário mais calmo [@maurer2021]. A pesquisa acadêmica trata a indisponibilidade como **um** custo entre quatro, junto com pedidos que falham, lentidão e dados transferidos a mais [@das2011, p. 498].

**Onde cada lado tem razão**, na leitura da aula: a pergunta é quanto custa um minuto parado **avisado**, comparado com o risco de uma diferença não percebida. Para um cartório que fecha à noite, dez minutos anunciados compram uma comparação completa com tudo quieto. Para uma emergência médica, não.
:::

## Problemas em aberto
::: aberto Provar o programa, e não o modelo
**Pergunta.** Como ter certeza de que a ferramenta obedece ao algoritmo demonstrado? A Shopify modelou o algoritmo e diz com clareza que isso não prova o programa [@ghostferry]. **Método.** Gerar execuções reais com quedas e pausas forçadas, registrar cada passo e conferir contra o modelo, automaticamente. **Ameaça.** O registro dos passos pode esconder a corrida que se procura.
:::

::: aberto Capturar mudanças onde não há uma ordem única
**Pergunta.** As provas desta aula supõem um log só, em ordem. Bancos em que vários servidores aceitam gravação ao mesmo tempo não têm isso, e os autores da DBLog deixam esses casos como próximo passo [@andreakis2020, p. 6]. **Método.** Definir o que "alcançar" quer dizer sem ordem total e testar com um banco aberto desse tipo. **Mudaria a conclusão:** uma definição fraca o bastante para ser possível e forte o bastante para servir a um extrato.
:::

::: aberto Saber quantas migrações perdem dados
**Pergunta.** Com que frequência uma diferença só aparece meses depois do corte? **Método.** Auditorias de sistemas públicos migrados, comparando arquivos antigos preservados com o banco atual, por amostra e por faixa. **Dado.** Órgãos que guardam os arquivos por obrigação legal. **Ameaça.** Só participa quem confia no próprio resultado.
:::

## O que faria esta aula mudar de conselho
Se os bancos passassem a oferecer, entre produtos diferentes, uma leitura congelada na mesma posição, metade da parte "Linha a linha" viraria história. E se um levantamento independente mostrasse que paradas curtas e avisadas produzem menos dano do que cópias contínuas, com medida nos dois lados, a primeira opção para sistemas médios passaria a ser parar.

## Se você guardar quatro frases
1. Marque a posição **antes**. Entre repetir e perder, escolha repetir.
2. A cópia alcança pela diferença entre o que o destino aplica e o que a origem grava, no dia inteiro. Desenhe a fila por hora.
3. Contagem e soma acham o que sumiu. Só o resumo por chave acha o que trocou de lugar.
4. Enquanto a origem manda, errar é barato: apague e recomece. Gaste a prova **antes** do corte, escrita por outra pessoa.
