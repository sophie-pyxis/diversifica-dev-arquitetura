# ideia
## A fotografia é uma regra de leitura, e não uma cópia
A primeira passada falou em tirar uma foto do banco. Nenhum banco copia tudo quando você começa a ler. O que ele faz é dar a cada valor uma data de nascimento e uma data de morte, e guardar na sua transação um número: o instante da foto.

::: definicao Versão e fotografia
Uma **versão** é um valor de uma linha junto com um intervalo $[n, m)$: ela nasce no instante $n$, quando a transação que a gravou é confirmada, e morre no instante $m$, quando outra versão toma o lugar dela ou a linha é apagada. A versão atual tem $m = \infty$.

A **fotografia** no instante $s$ é uma regra: enxergue a versão se $n \le s < m$.
:::

```svg alt="Três faixas de vida, 10, 9 e 8, encostadas uma na outra; uma linha rosa vertical representa a foto e cruza uma faixa só" legenda="Cada faixa é uma versão, do nascimento à morte. A linha rosa é a foto. Onde quer que ela pare, corta uma faixa só, e esse é o valor lido."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><rect x="60" y="58" width="110" height="26" rx="6" fill="#fb8b8b"/><text x="115.0" y="77" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><rect x="170" y="96" width="74" height="26" rx="6" fill="#facc15"/><text x="207.0" y="115" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="244" y="134" width="130" height="26" rx="6" fill="#34d399"/><text x="309.0" y="153" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><text x="12" y="30" fill="#a9b7c6" font-size="15" text-anchor="start">valor da linha ao longo do tempo</text><text x="388" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">instante da confirmação</text><path d="M60 184H380" stroke="#a9b7c6" stroke-width="2"/><path d="M60 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="60" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><path d="M170 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="170" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><path d="M244 178v12" stroke="#a9b7c6" stroke-width="2"/><text x="244" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">6</text><g><path d="M0 44V184" stroke="#f472b6" stroke-width="3" stroke-dasharray="6 4"/><circle cx="0" cy="184" r="7" fill="#f472b6"/><animateMotion dur="7s" repeatCount="indefinite" path="M84 0H350" keyPoints="0;0;0.47;0.47;1;1" keyTimes="0;0.25;0.35;0.6;0.7;1" calcMode="linear"/></g></svg>
```

```python rodar
# (valor, instante em que nasce, instante em que morre)
linha = [(10, 1, 4), (9, 4, 6), (8, 6, None)]


def visiveis(versoes, foto):
    return [
        valor
        for valor, nasce, morre in versoes
        if nasce <= foto and (morre is None or foto < morre)
    ]


for foto in (0, 1, 3, 4, 5, 6, 99):
    print(f"foto no instante {foto:>2}: {visiveis(linha, foto)}")
```

A foto do instante 4 já vê o 9, porque a morte do 10 e o nascimento do 9 são o mesmo instante. Não há momento sem valor nem momento com dois.

::: teorema A foto mostra um estado que existiu
Suponha que as confirmações acontecem uma por vez, nos instantes $1, 2, 3, \dots$, e que cada uma fecha a versão anterior e abre a nova no próprio instante. Então a fotografia em $s$ devolve, para cada linha, exatamente o que o banco continha logo depois da confirmação $s$.
:::
::: demonstracao
Por indução em $s$. Em $s = 0$ não há versão nascida, e o banco está vazio. Suponha que vale para $s - 1$, e olhe uma linha na confirmação $s$.

Se a confirmação $s$ não mexeu nela, nenhum intervalo da linha começa nem termina em $s$. A condição $n \le s < m$ dá o mesmo resultado que $n \le s - 1 < m$, e o valor é o de antes.

Se mexeu, a versão que valia em $s - 1$ ganha $m = s$ e deixa de satisfazer $s < m$. A nova tem $n = s$ e satisfaz. As mais antigas morreram antes. Sobra só a nova, que é o que o banco contém. Se a linha foi apagada, não sobra nenhuma.
:::

O teorema paga a promessa da analogia: o relatório inteiro usa números de **um mesmo instante**, mesmo que leve uma hora. E mostra o preço, que ocupa o resto da aula. A regra só funciona se a versão que valia em $s$ ainda estiver guardada.

## O número da transação não é a hora em que ela terminou
A definição acima ordena por confirmação. Muitos bancos dão o número da transação quando ela **começa** a gravar, e a ordem de término é outra. A transação 14 pode terminar depois da 19. Se a foto guardasse só "vejo tudo abaixo de 20", ela veria uma mudança que ainda pode ser desfeita.

O PostgreSQL resolve isso guardando também a lista de quem estava em andamento. A documentação dá o exemplo `10:20:10,14,15`: a menor transação ainda aberta é a 10, a próxima a ser criada é a 20, e as abertas são 10, 14 e 15 [@pginfo, tabela 9.86].

```python rodar
proximo = 20
abertas = {10, 14, 15}


def pelo_numero(x):
    return x < proximo


def pela_foto(x):
    return x < proximo and x not in abertas


print("transação  pelo número  pela foto")
for x in (9, 10, 12, 14, 19, 20):
    a = "vê" if pelo_numero(x) else "não vê"
    b = "vê" if pela_foto(x) else "não vê"
    print(f"{x:>9}  {a:<11}  {b}")
```

As três linhas em que as colunas discordam são as que evitam ler trabalho inacabado. Repare no tamanho da foto: três números e uma lista de transações abertas. Ela não depende do tamanho do banco. Tirar a foto custa pouco; **mantê-la** é que custa.

## Uma ideia dos anos 1970 que saiu quase de graça
A primeira menção está em uma tese do fim dos anos 1970, e a primeira implementação começou em 1981, no InterBase. O Oracle tem versões desde 1984, o Postgres desde 1985 [@wu2017, p. 781]. A técnica parece cara, mas parte da conta já estava paga: para desfazer uma transação que falhou, o banco precisa guardar os valores de antes. Esses valores são as versões antigas. Böttcher e colegas usam esse argumento até hoje para guardar as versões no próprio registro de desfazer [@bottcher2019, p. 131].

Os primeiros desenhos davam a fotografia só a quem **consultava**. Quem gravava usava travas. Em 1995, Berenson e colegas estenderam a foto também a quem grava, com a regra de que a segunda gravação concorrente sobre a mesma linha é recusada, e deram nome ao conjunto: *snapshot isolation* [@berenson1995, seção 4.2].

## Três palavras que se confundem na reunião
| Palavra | O que é | Pergunta que responde |
|---|---|---|
| **MVCC** | um mecanismo: gravar cria versão nova, e a velha fica | onde estão os valores antigos? |
| **Isolamento por fotografia** | uma promessa sobre o que se lê e quais gravações são recusadas | o que a minha transação vê? |
| **Serializável** | uma promessa mais forte: o resultado é o de alguma fila, uma transação por vez | posso confiar na regra do negócio? |

Ter o mecanismo não dá a promessa. Imagine três transações que rodam **uma depois da outra**. A primeira cria as linhas $x$ e $y$. A segunda muda as duas. A terceira lê a versão velha de $x$ e a nova de $y$. Nada correu em paralelo, e mesmo assim nenhuma fila sobre um banco comum daria essa leitura: ou a terceira vem depois da segunda e vê as duas novas, ou vem antes e vê as duas velhas.

Com várias versões, alguém precisa escolher **qual** ler, e escolher mal estraga até uma execução sem concorrência. Por isso Bernstein e Goodman precisaram de uma teoria própria para a correção de bancos de versões [@bernstein1983]. A comparação certa é com um banco imaginário de cópia única.

O que a foto deixa passar quando duas transações gravam em linhas diferentes, e como o nível serializável apanha isso, está provado em [aula:corrida]. Aqui seguimos outro fio: quem paga pelas versões.

# imagine
## A foto não pesa no bolso, e o quadro é que não pode ser apagado
A analogia acerta no principal: a foto é de um instante, continua coerente e não faz a recepção esperar. Ela engana em três pontos.

**Você não leva a imagem.** Você leva um papel escrito "9h". Quem guarda o que valia às 9h é a recepção. Cada número riscado precisa continuar legível até você devolver o papel, e a pessoa que trabalha no quadro é quem fica sem espaço.

**Um papel segura todos os quadros do prédio.** O banco não sabe quais quadros você ainda vai consultar. Na dúvida, guarda os riscados de todos, também os da sala em que você nunca entrou. A próxima parte mede isso.

**O papel mais velho manda.** Dez pessoas com fotos recentes não incomodam. Uma pessoa que foi almoçar com o papel das 9h no bolso segura a limpeza por todas.

# preveja
## Quatro previsões que falham em um banco de verdade
Para esta parte, rodamos um PostgreSQL 18.7 em uma máquina de mesa, com a limpeza automática desligada para o resultado ser sempre o mesmo. A tabela `t` tem 10 mil linhas em 124 páginas. Uma sessão muda todas as linhas vinte vezes e chama `VACUUM`, a limpeza, depois de cada volta. Outra sessão faz uma destas quatro coisas **antes** e fica parada. Aposte nos números antes de ler a tabela seguinte.

1. Não faz nada.
2. Abre uma transação em `REPEATABLE READ`, lê **outra** tabela, de uma linha só, e para.
3. Abre uma transação em `READ COMMITTED`, lê a outra tabela e para.
4. Abre uma transação em `READ COMMITTED`, **grava** uma linha na outra tabela e para.

O roteiro é este. Ele não roda na página, porque precisa de duas sessões e de um servidor:

```sql
-- sessão A, no caso 2
begin isolation level repeatable read;
select * from u;

-- sessão B, vinte vezes
update t set v = v + 1;
vacuum t;

-- sessão B, no fim
vacuum verbose t;
explain (analyze, buffers) select sum(v) from t;
```

| O que a sessão parada fez | Versões mortas que a limpeza não pôde tirar | Páginas que uma soma visita |
|---|---|---|
| 1. nada | 0 | 247 |
| 2. foto da transação, outra tabela | 200.000 | 2.593 |
| 3. só leu, `READ COMMITTED` | 0 | 247 |
| 4. gravou uma linha em outra tabela | 200.000 | 2.593 |

**"Eu só li outra tabela."** O caso 2 nunca tocou em `t`, e a soma em `t` passou a visitar dez vezes mais páginas. O banco não adivinha o que a transação ainda vai ler.

**"Transação parada sempre atrapalha."** O caso 3 não segurou nada. Em `READ COMMITTED`, cada comando tira a sua foto [@pgiso] e, terminado o comando, não há foto presa. Quem procura culpados só pela lista de transações abertas acusa gente inocente.

**"Só leitura longa segura."** O caso 4 não tem foto nenhuma. Ele segura porque está **em andamento**: toda foto nova precisa anotá-lo na lista, e o que morreu depois dele ainda pode ser visto por alguém.

**"Fechei a transação, então a tabela voltou ao normal."** Fechamos a sessão do caso 2 e limpamos de novo. As 200 mil versões saíram, e a soma continuou visitando 2.593 páginas. O manual explica: a limpeza comum marca o espaço como reutilizável e, quase sempre, não o devolve ao sistema [@pgvacuum, seção 24.1.2]. O inchaço sobrevive à causa.

::: limite O que este experimento não diz
É uma tabela pequena, uma máquina e vinte mudanças de todas as linhas, o que exagera o efeito de propósito. A proporção de dez vezes vale para este roteiro. O que se transporta é a direção e o motivo.
:::

## A foto não é tirada no BEGIN
Outra aposta que falha: abrir a transação, esperar, e achar que a foto é da hora da abertura. No mesmo servidor, abrimos `REPEATABLE READ`, a outra sessão mudou 10 para 9, e só então lemos. Veio 9. O manual diz que a foto é a do primeiro comando que não seja de controle da transação [@pgiso]. O exemplo da aula, com SQLite, faz o mesmo. Se o relatório precisa valer "a partir das 9h", a primeira leitura é que precisa acontecer às 9h.

# rodar
## Quantas versões ficam presas, e quantas precisavam ficar
O exercício da primeira passada mostrou que uma leitura parada impede a limpeza. Falta a conta. Chame de **marca** o instante da foto mais antiga ainda aberta. A limpeza mais comum usa só ela: remove o que morreu até a marca e guarda o resto.

::: teorema Versões presas por uma foto
Uma tabela tem $N$ linhas e recebe $\lambda$ mudanças por segundo, cada uma em uma linha sorteada por igual. Uma foto fica aberta por $T$ segundos, e é a única. Então:
1. a limpeza pela marca guarda $\lambda T$ versões mortas;
2. a foto precisa, em média, de $N\left(1 - (1 - 1/N)^{\lambda T}\right) \approx N\left(1 - e^{-\lambda T/N}\right)$ delas, e nunca de mais do que $N$.
:::
::: demonstracao
Cada mudança mata exatamente uma versão, a que era atual. Toda versão morta depois da foto tem morte maior que a marca, então é guardada. São $\lambda T$.

A foto lê uma versão por linha. Se a linha não mudou, essa versão é a atual e não está morta. Se mudou ao menos uma vez, é a primeira que morreu depois da foto. Logo o número de versões mortas necessárias é o de linhas mudadas ao menos uma vez. Uma linha escapa das $\lambda T$ mudanças com probabilidade $(1 - 1/N)^{\lambda T}$. Some sobre as $N$ linhas e use $1 - 1/N \approx e^{-1/N}$.
:::

A segunda conta tem a mesma forma da que [aula:indice] usa para páginas tocadas. O programa sorteia as mudanças em uma tabela de 10 mil linhas, com 20 por segundo.

```python rodar
import math
import random


def simular(linhas, por_segundo, minutos):
    rng = random.Random(5)
    tocadas, presas, tabela = set(), 0, []
    for minuto in range(1, max(minutos) + 1):
        for _ in range(por_segundo * 60):
            presas += 1
            tocadas.add(rng.randrange(linhas))
        if minuto in minutos:
            vezes = por_segundo * 60 * minuto
            conta = linhas * (1 - math.exp(-vezes / linhas))
            tabela.append((minuto, presas, len(tocadas), conta))
    return tabela


print("minutos  presas  necessárias  fórmula")
for m, presas, uteis, conta in simular(10_000, 20, {1, 5, 10, 20, 40}):
    print(f"{m:>7}{presas:>8}{uteis:>13}{conta:>9.0f}")
```

```svg alt="Uma reta vermelha sobe até 48 mil versões em 40 minutos; uma curva verde se aproxima de 10 mil e para" legenda="As duas começam juntas. A reta cresce enquanto a foto estiver aberta. A curva para no número de linhas da tabela, 10 mil."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><path d="M52 20V196H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 196L372 36" stroke="#fb8b8b" stroke-width="4"/><polyline points="52,196.0 60,192.2 68,188.9 76,185.9 84,183.3 92,181.0 100,178.9 108,177.1 116,175.4 124,174.0 132,172.7 140,171.6 148,170.6 156,169.7 164,168.9 172,168.2 180,167.6 188,167.0 196,166.5 204,166.1 212,165.7 220,165.3 228,165.0 236,164.8 244,164.5 252,164.3 260,164.1 268,164.0 276,163.8 284,163.7 292,163.6 300,163.5 308,163.4 316,163.3 324,163.2 332,163.2 340,163.1 348,163.1 356,163.0 364,163.0 372,162.9" fill="none" stroke="#34d399" stroke-width="4"/><text x="196" y="68" fill="#fb8b8b" font-size="15" text-anchor="end">presas pela marca</text><text x="372" y="150" fill="#34d399" font-size="15" text-anchor="end">de fato necessárias</text><text x="372" y="218" fill="#a9b7c6" font-size="15" text-anchor="end">40 minutos</text><text x="56" y="218" fill="#a9b7c6" font-size="15" text-anchor="start">0</text><text x="366" y="30" fill="#fb8b8b" font-size="15" text-anchor="end">48.000</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M52 196L372 36"/></circle><circle class="pulso" r="6" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M52,196.0L60,192.2L68,188.9L76,185.9L84,183.3L92,181.0L100,178.9L108,177.1L116,175.4L124,174.0L132,172.7L140,171.6L148,170.6L156,169.7L164,168.9L172,168.2L180,167.6L188,167.0L196,166.5L204,166.1L212,165.7L220,165.3L228,165.0L236,164.8L244,164.5L252,164.3L260,164.1L268,164.0L276,163.8L284,163.7L292,163.6L300,163.5L308,163.4L316,163.3L324,163.2L332,163.2L340,163.1L348,163.1L356,163.0L364,163.0L372,162.9"/></circle></svg>
```

Em 40 minutos, quatro de cada cinco versões presas não servem a ninguém. No experimento do PostgreSQL a proporção foi pior: 200 mil presas para 10 mil necessárias. Tabelas pequenas e muito mudadas, como um saldo, uma fila ou um contador, são onde a diferença dói mais.

## A leitura longa alonga a si mesma
Há um segundo efeito. Quem tem foto velha precisa andar pela cadeia de versões até achar a sua, e a cadeia cresce enquanto ele anda. Böttcher e colegas chamam isso de ciclo vicioso e o mediram em um banco em memória com carga mista: em poucos minutos, com um só processo gravando e um só consultando, as duas vazões caíram a quase zero [@bottcher2019, p. 129-130].

::: teorema Duração de uma leitura que anda pela cadeia
Sozinha, a leitura levaria $W$ segundos. Cada versão a mais no caminho custa o mesmo que ler uma linha, vezes $\kappa$. Ninguém tira versões do meio da cadeia. Então ela dura
$$ T = \frac{e^{\beta W} - 1}{\beta}, \qquad \beta = \frac{\kappa \lambda}{N} $$
:::
::: demonstracao
Passados $t$ segundos, cada linha ganhou em média $\lambda t / N$ versões, e lê-la custa $1 + \beta t$ vezes o normal. Seja $w$ o trabalho já feito, medido em segundos de leitura sozinha. Então $dt = (1 + \beta t)\, dw$. Separando as variáveis, $\int_0^T \frac{dt}{1 + \beta t} = \int_0^W dw$, ou $\frac{1}{\beta}\ln(1 + \beta T) = W$. Isole $T$.
:::

Com 200 mudanças por segundo, 10 mil linhas e $\kappa = 1$:

```python rodar
import math


def duracao(trabalho, beta):
    return (math.exp(beta * trabalho) - 1) / beta


beta = 200 / 10_000
print("trabalho sozinha   com a cadeia crescendo   vezes")
for trabalho in (30, 60, 120, 240):
    total = duracao(trabalho, beta)
    print(f"{trabalho:>14} s{total:>22.0f} s{total / trabalho:>10.1f}")
```

Oito vezes mais trabalho virou quase 150 vezes mais tempo. O modelo e a prova são desta aula, e há duas simplificações que pesam: as mudanças se espalham por igual, e a cadeia começa na versão mais nova. O valor dele é qualitativo. O tempo cresce como exponencial do tamanho da leitura, e por isso **dividir uma leitura longa rende mais do que acelerá-la um pouco**. Só que dividir tem um preço que a próxima parte cobra.

## O que se ganha em troca
Depois de tanta conta de custo, convém lembrar por que quase todo banco novo escolhe versões. Larson e colegas compararam três motores em memória com 24 transações simultâneas. Uma única leitura longa derrubou em 75% as gravações do motor de versão única com travas, e em 5% as dos motores com versões. Com metade das transações sendo leituras longas, os de versões gravavam 80 vezes mais [@larson2011, seção 5.2.2]. No caso sem leitura longa, o motor de versão única era o mais rápido. Versões custam sempre um pouco, para evitar um desastre às vezes.

# linhas
## Uma página do PostgreSQL, com as três versões à vista
No SQLite do exemplo, as versões novas vão para o arquivo `WAL`, e a foto é uma posição nele. No PostgreSQL elas ficam na própria tabela, com o nascimento e a morte escritos no cabeçalho de cada uma. No nosso servidor, a linha nasceu com 10 vagas, um leitor abriu sua foto, e outra sessão gravou 9 e depois 8. A extensão `pageinspect` mostra a página crua:

| Lugar | `t_xmin`, quem criou | `t_xmax`, quem matou | `t_ctid`, onde está a seguinte | Valor |
|---|---|---|---|---|
| 1 | 754 | 755 | lugar 2 | 10 |
| 2 | 755 | 756 | lugar 3 | 9 |
| 3 | 756 | 0 | ela mesma | 8 |

Um `UPDATE` não alterou nada no lugar: escreveu o valor novo adiante e carimbou a morte no antigo. O leitor, cuja foto diz que a próxima transação seria a 755, lê o lugar 1. Uma sessão nova lê o lugar 3. O lugar 2 não serve a **ninguém**: nenhuma foto aberta cai entre a 755 e a 756. Mesmo assim, a limpeza do experimento anterior guardou 190 mil versões como essa.

## Onde pôr a versão velha é a decisão que separa os bancos
Wu e colegas organizam os bancos de versões em quatro escolhas: o protocolo de concorrência, onde guardar as versões, como limpar e como os índices apontam para elas [@wu2017, p. 781]. A segunda é a que mais aparece no dia a dia.

| Onde fica a velha | Exemplos do estudo | Quem ganha | Quem paga |
|---|---|---|---|
| na própria tabela, com a linha inteira | Postgres, Hekaton, MemSQL | a varredura, que encontra tudo junto | quem grava, que copia todas as colunas, e a tabela, que incha |
| em uma área à parte, só com o que mudou | Oracle, MySQL, HyPer | quem lê o valor atual, e a tabela, que fica enxuta | quem tem foto velha, que refaz o caminho coluna a coluna |
| em uma segunda tabela, com a linha inteira | SAP HANA | os índices, que não mudam | a cópia para a outra tabela |

```svg alt="À esquerda, três versões na mesma página da tabela; à direita, a tabela só tem a atual e as antigas ficam em outra área" legenda="Vermelho é versão velha. À esquerda ela ocupa lugar na tabela e pesa em toda varredura. À direita ela sai do caminho, e quem tem foto velha paga a caminhada."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="100" y="26" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">versões na tabela</text><text x="300" y="26" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">versões à parte</text><rect x="16" y="40" width="168" height="128" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="30" y="52" width="140" height="28" rx="5" fill="#fb8b8b"/><text x="100" y="71" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><rect x="30" y="90" width="140" height="28" rx="5" fill="#fb8b8b"/><text x="100" y="109" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="30" y="128" width="140" height="28" rx="5" fill="#34d399"/><text x="100" y="147" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><rect x="216" y="40" width="168" height="50" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="230" y="51" width="140" height="28" rx="5" fill="#34d399"/><text x="300" y="70" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">8</text><rect x="216" y="112" width="168" height="56" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="228" y="126" width="68" height="28" rx="5" fill="#fb8b8b"/><text x="262" y="145" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">9</text><rect x="304" y="126" width="68" height="28" rx="5" fill="#fb8b8b"/><text x="338" y="145" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">10</text><text x="100" y="192" fill="#a9b7c6" font-size="15" text-anchor="middle">toda leitura passa por elas</text><text x="300" y="192" fill="#a9b7c6" font-size="15" text-anchor="middle">só a foto velha vai lá</text><text x="300" y="106" fill="#a9b7c6" font-size="15" text-anchor="middle">área das antigas</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M176 66V142"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M376 64V140H234"/></circle></svg>
```

No teste deles, os quatro desenhos foram postos **dentro do mesmo protótipo** em memória. Com 40 núcleos no TPC-C, a configuração de Postgres e a de Hekaton tiveram a pior vazão, por causa das versões na tabela em ordem da mais velha para a mais nova. A de Oracle e MySQL ficou entre as melhores. Na leitura de varredura a ordem se inverteu: a área à parte teve a pior demora, e as outras duas ficaram de 25% a 47% abaixo dela [@wu2017, p. 790-791].

::: debate O desenho do PostgreSQL é um erro?
**Sim**, escreveram em 2023 pesquisadores de Carnegie Mellon ligados a uma empresa que vendia ajuste automático de bancos: ninguém deveria começar hoje um banco com versões inteiras na tabela. Eles listam quatro problemas: cópia de colunas que não mudaram, inchaço, manutenção de índices e uma limpeza difícil de ajustar. No mesmo texto, dizem que ele continua sendo o banco preferido deles [@pavlo2023].

**Depende do que você lê**, responde o experimento do próprio grupo: a mesma escolha que perde na vazão ganha na varredura. E o PostgreSQL tem defesas que o protótipo simplifica. Se a mudança não toca coluna indexada e cabe na mesma página, ele não cria entrada de índice e limpa os restos durante leituras comuns. O nome é HOT [@pghot]. Nos clientes daquela empresa, cerca de 46% das mudanças se beneficiavam disso [@pavlo2023].

Não se escolhe um banco por esse item sozinho. Ele diz **o que vigiar** no banco que você já tem: tabela inchada de um lado, área de versões cheia do outro. Kim e colegas verificaram que tanto o MySQL quanto o PostgreSQL continuavam vulneráveis a transações longas em 2020 [@kim2020].
:::

## Que versão pode ir embora sem ninguém notar
Uma limpeza está certa se nenhuma leitura, de agora ou do futuro, muda por causa dela. Isso dá para provar.

::: teorema Faxina segura e faxina exata
Seja $A$ o conjunto dos instantes das fotos abertas, e $a = \min A$. Toda foto futura terá instante maior ou igual ao da última confirmação.
1. Remover toda versão com morte $m \le a$ não muda leitura nenhuma.
2. Remover toda versão morta cujo intervalo $[n, m)$ não contém nenhum elemento de $A$ também não muda leitura nenhuma. Depois disso sobram, por linha, no máximo $|A|$ versões mortas.
3. Se o banco não sabe quais linhas cada transação ainda vai ler, nenhuma faxina correta remove mais do que a segunda.
:::
::: demonstracao
**(1)** Uma foto aberta $s$ tem $s \ge a \ge m$, e uma futura também, já que a versão morreu em uma confirmação que já ocorreu. A regra exige $s < m$. Ninguém a enxerga.

**(2)** Nenhuma foto aberta está no intervalo, por hipótese. Uma foto futura tem $s \ge m$, porque $m$ já ocorreu. Ninguém a enxerga. Para a contagem, os intervalos de uma mesma linha não se sobrepõem, então cada elemento de $A$ está em no máximo um deles.

**(3)** Tome uma versão morta cujo intervalo contém $s \in A$. A transação dona de $s$ pode ler essa linha no próximo comando, e o valor certo é o dessa versão. Sem ela, a resposta estaria errada. Quem remove precisa saber que essa leitura não virá.
:::

```svg alt="Sete versões em cadeia; a foto precisa da segunda; a marca guarda seis versões velhas e a faxina exata guarda uma" legenda="Amarelo é o que a foto ainda lê; vermelho é o que ninguém mais vai ler. A marca só olha a idade, e por isso guarda as cinco do meio."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">versões da mesma linha, da mais velha à atual</text><rect x="14" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="35" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v1</text><path d="M56 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="69" y="44" width="42" height="34" rx="6" fill="#facc15"/><text x="90" y="67" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">v2</text><path d="M111 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="124" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="145" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v3</text><path d="M166 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="179" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="200" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v4</text><path d="M221 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="234" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="255" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v5</text><path d="M276 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="289" y="44" width="42" height="34" rx="6" fill="#64748b"/><text x="310" y="67" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">v6</text><path d="M331 61h13" stroke="#a9b7c6" stroke-width="2"/><rect x="344" y="44" width="42" height="34" rx="6" fill="#34d399"/><text x="365" y="67" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">v7</text><text x="12" y="112" fill="#facc15" font-size="15" text-anchor="start">a foto lê esta</text><text x="388" y="112" fill="#34d399" font-size="15" text-anchor="end">a atual</text><text x="12" y="146" fill="#e6edf3" font-size="15" text-anchor="start">Pela marca: guarda tudo o que veio depois</text><rect x="14" y="156" width="24" height="18" rx="4" fill="#facc15"/><rect x="44" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="74" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="104" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="134" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><rect x="164" y="156" width="24" height="18" rx="4" fill="#fb8b8b"/><text x="200" y="171" fill="#a9b7c6" font-size="15" text-anchor="start">5 inúteis</text><text x="12" y="204" fill="#e6edf3" font-size="15" text-anchor="start">Exata: guarda só a que a foto lê</text><rect x="14" y="214" width="24" height="18" rx="4" fill="#facc15"/><text x="48" y="229" fill="#a9b7c6" font-size="15" text-anchor="start">além da atual</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M365 38H90"/></circle></svg>
```

O programa sorteia 300 linhas com 31 versões cada e três fotos por linha. Ele aplica as duas faxinas e compara cada leitura com a original, incluindo duas fotos futuras.

```python rodar
import random


def ler(versoes, foto):
    return [v for v, nasce, morre in versoes if nasce <= foto < morre]


def pela_marca(versoes, fotos):
    antiga = min(fotos)
    return [x for x in versoes if x[2] > antiga]


def exata(versoes, fotos):
    return [x for x in versoes if x[2] == INF or any(x[1] <= foto < x[2] for foto in fotos)]


INF = float("inf")


def experimentar():
    rng = random.Random(11)
    sobra = {"marca": 0, "exata": 0}
    total = trocas = 0
    for _ in range(300):
        cortes = sorted(rng.sample(range(1, 200), 30))
        versoes = [(n, a, b) for n, (a, b) in enumerate(zip([0] + cortes, cortes + [INF]))]
        fotos = rng.sample(range(200), 3)
        total += len(versoes)
        for nome, regra in (
            ("marca", pela_marca),
            ("exata", exata),
        ):
            guardadas = regra(versoes, fotos)
            sobra[nome] += len(guardadas)
            for foto in fotos + [200, 500]:
                trocas += ler(versoes, foto) != ler(guardadas, foto)
    return sobra, total, trocas


sobra, total, trocas = experimentar()
print("leituras que mudaram:", trocas)
print("versões antes da faxina:", total)
print("depois, pela marca:", sobra["marca"])
print("depois, exata:", sobra["exata"])
```

Nenhuma leitura mudou, e a exata guardou um sexto do que a marca guardou. O teto do teorema, três mortas mais a atual, daria 1.200.

Se a exata é tão melhor, por que não é a regra? Porque ela precisa comparar cada versão com todas as fotos abertas, enquanto a marca compara dois números. O SAP HANA combina os dois caminhos [@lee2016]. No Brasil, Oliveira levou a fotografia para outro lugar: manter coerentes as memórias locais de vários servidores de um repositório distribuído, sem travar quem só lê [@oliveira2017]. O Steam, de Böttcher e colegas, faz a exata no momento em que a cadeia cresceria, com a cadeia já travada para a gravação, e assim limita o comprimento ao número de transações ativas [@bottcher2019, p. 130 e 134]. Na teoria, Ben-David e colegas obtiveram custo constante por versão, em média, guardando no máximo um múltiplo constante das versões necessárias, mais uma parcela que depende do número de processos [@bendavid2021, p. 2-3].

O item 3 traz uma ideia de projeto. **Dizer ao banco o que você não vai ler vale espaço.** O HANA usa isso quando conhece de antemão as tabelas de uma transação [@bottcher2019, p. 131].

## O contador dá a volta, e o passado vira futuro
No PostgreSQL, o número da transação que vai em cada versão tem 32 bits. São pouco mais de 4 bilhões de números, e depois do último vem o começo. A comparação "nasceu antes" é feita em círculo: para cada número, metade dos outros está no passado, e metade, no futuro [@pgvacuum, seção 24.1.5].

```python rodar
VOLTA = 2**32


def veio_antes(a, b):
    return 0 < (b - a) % VOLTA < 2**31


nasceu = 4_294_967_000
for passaram in (1, 500, 2_147_483_647, 2_147_483_648):
    agora = (nasceu + passaram) % VOLTA
    print(
        f"{passaram:>13} transações depois, número {agora:>10}:",
        "no passado" if veio_antes(nasceu, agora) else "NO FUTURO",
    )
for por_segundo in (100, 1000, 5000):
    dias = 2**31 / por_segundo / 86_400
    print(f"{por_segundo} por segundo: {dias:.1f} dias")
```

```svg alt="Um círculo com todos os números de transação; na metade seguinte ao nascimento a linha é vista como passado, e na outra metade como futuro" legenda="O ponto branco é o contador, que gira no sentido do relógio. Na primeira metade da volta, a linha está no passado e aparece. Passada a metade, o mesmo número parece estar adiante."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><circle cx="130" cy="120" r="82" fill="none" stroke="#64748b" stroke-width="10"/><path d="M130 38A82 82 0 0 0 130 202" fill="none" stroke="#fb8b8b" stroke-width="12"/><path d="M130 38A82 82 0 0 1 130 202" fill="none" stroke="#34d399" stroke-width="12"/><circle cx="130" cy="38" r="10" fill="#facc15"/><text x="130" y="20" fill="#facc15" font-size="15" text-anchor="middle">a linha nasceu aqui</text><text x="130" y="116" fill="#e6edf3" font-size="22" text-anchor="middle" font-weight="700">2³²</text><text x="130" y="138" fill="#a9b7c6" font-size="15" text-anchor="middle">números</text><rect x="240" y="58" width="14" height="14" rx="3" fill="#34d399"/><text x="262" y="71" fill="#34d399" font-size="15" text-anchor="start">a linha é passado</text><text x="240" y="92" fill="#a9b7c6" font-size="15" text-anchor="start">por 2 bilhões deles</text><rect x="240" y="124" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="262" y="137" fill="#fb8b8b" font-size="15" text-anchor="start">a linha é futuro</text><text x="240" y="158" fill="#a9b7c6" font-size="15" text-anchor="start">e some da leitura</text><circle class="pulso" r="7" fill="#e6edf3"><animateMotion dur="8s" repeatCount="indefinite" path="M130 38A82 82 0 0 1 130 202A82 82 0 0 1 130 38"/></circle></svg>
```

A mudança de "no passado" para "no futuro" acontece em uma única transação. Uma linha que ninguém tocou some das leituras, embora continue no disco. Para impedir isso, a limpeza **congela** as versões antigas: põe nelas uma marca que quer dizer "passado, sempre". Por isso toda tabela precisa ser limpa ao menos uma vez a cada 2 bilhões de transações, mesmo a que nunca muda.

E por isso a transação esquecida é perigosa de outro jeito. O que ela segura não é só espaço: é o congelamento. O manual da versão 19 diz que o banco avisa quando faltam 100 milhões de transações, e que, faltando 3 milhões, recusa toda transação que precise de número novo. As leituras continuam. A lista de providências começa por encerrar transações preparadas, transações longas e réplicas abandonadas, **antes** de limpar [@pgvacuum, seção 24.1.5]. Limpar com a marca parada não adianta.

## Mesma mensagem, duas causas
A aula avisou que `database is locked` pode querer dizer "foto velha". O nome técnico do erro separa os casos, e o conserto de cada um é diferente.

```python rodar
import sqlite3


def abrir(espera):
    return sqlite3.connect("clinica.db", isolation_level=None, timeout=espera)


escrita, leitura = abrir(0), abrir(0)
escrita.execute("PRAGMA journal_mode = WAL")
escrita.execute("CREATE TABLE vagas (livres INTEGER)")
escrita.execute("INSERT INTO vagas VALUES (10)")


def tentar(caso):
    try:
        leitura.execute("UPDATE vagas SET livres = 9")
    except sqlite3.OperationalError as erro:
        print(f"{caso}: {erro} | {erro.sqlite_errorname}")


escrita.execute("BEGIN IMMEDIATE")
tentar("alguém está gravando")
escrita.execute("COMMIT")
leitura.execute("BEGIN")
leitura.execute("SELECT livres FROM vagas").fetchone()
escrita.execute("UPDATE vagas SET livres = 8")
tentar("a foto ficou velha")
```

No primeiro caso, esperar resolve: a outra gravação vai acabar. No segundo, esperar não adianta nada. A foto só envelhece, e é preciso largá-la e recomeçar [@sqliteiso]. Um programa que trata os dois com "tente de novo em um segundo" fica preso no segundo para sempre.

O PostgreSQL tem a mesma divisão. No nosso servidor, com a linha mudada de 10 para 8 por outra sessão, `REPEATABLE READ` respondeu `could not serialize access due to concurrent update`. Em `READ COMMITTED`, o `UPDATE ... SET livres = livres - 1` aceitou e gravou 7, porque releu a linha atual. As duas respostas são corretas para promessas diferentes. A lógica do segundo caso está em [aula:corrida].

# quebre
## Partir a leitura rasga a fotografia
O conselho mais repetido contra a leitura longa é dividi-la. Ele funciona, e tem um custo que costuma aparecer meses depois, como diferença de centavos em uma conferência. Cada pedaço tira a sua foto, e entre uma e outra o mundo anda.

São dois postos de saúde, com 60 e 40 doses de vacina. Entre a contagem de um e a do outro, 30 doses vão do Norte para o Sul. Nenhuma foi aplicada e nenhuma sumiu.

```python rodar
import sqlite3


def abrir():
    return sqlite3.connect("postos.db", isolation_level=None)


grava, le = abrir(), abrir()
grava.execute("PRAGMA journal_mode = WAL")
grava.execute("CREATE TABLE vacina (posto TEXT, doses INTEGER)")


def contar(posto):
    return le.execute("SELECT doses FROM vacina WHERE posto = ?", (posto,)).fetchone()[0]


def relatorio(uma_foto):
    grava.execute("DELETE FROM vacina")
    grava.execute("INSERT INTO vacina VALUES ('Norte', 60), ('Sul', 40)")
    if uma_foto:
        le.execute("BEGIN")
    norte = contar("Norte")
    grava.execute("BEGIN")
    grava.execute("UPDATE vacina SET doses = doses - 30 WHERE posto = 'Norte'")
    grava.execute("UPDATE vacina SET doses = doses + 30 WHERE posto = 'Sul'")
    grava.execute("COMMIT")
    sul = contar("Sul")
    if uma_foto:
        le.execute("COMMIT")
    return norte, sul, norte + sul


print("uma foto só: ", relatorio(True))
print("em dois pedaços:", relatorio(False))
```

```svg alt="Trinta doses vão do posto Norte para o Sul entre duas leituras; o relatório em pedaços soma 130 e o de uma foto soma 100" legenda="As 30 doses que viajam foram contadas duas vezes. Nenhuma das leituras está errada; elas são de instantes diferentes."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="100" y="26" fill="#6aaeff" font-size="15" text-anchor="middle">posto Norte</text><text x="300" y="26" fill="#c084fc" font-size="15" text-anchor="middle">posto Sul</text><rect x="20" y="38" width="160" height="64" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="220" y="38" width="160" height="64" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="100" y="66" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">60 → 30</text><text x="300" y="66" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">40 → 70</text><text x="100" y="90" fill="#facc15" font-size="15" text-anchor="middle">lido antes: 60</text><text x="300" y="90" fill="#facc15" font-size="15" text-anchor="middle">lido depois: 70</text><path d="M182 70h34" stroke="#a9b7c6" stroke-width="2"/><path d="M212 64l8 6-8 6z" fill="#a9b7c6"/><g><rect x="-13" y="-10" width="26" height="20" rx="4" fill="#34d399"/><text x="0" y="6" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">30</text><animateMotion dur="4s" repeatCount="indefinite" path="M182 40C192 18 210 18 220 40"/></g><rect x="20" y="122" width="360" height="34" rx="6" fill="#fb8b8b" opacity=".3"/><text x="200" y="145" fill="#e6edf3" font-size="16" text-anchor="middle">dois pedaços: 60 + 70 = 130</text><rect x="20" y="164" width="360" height="34" rx="6" fill="#34d399" opacity=".3"/><text x="200" y="187" fill="#e6edf3" font-size="16" text-anchor="middle">uma foto: 60 + 40 = 100</text></svg>
```

O total de 130 nunca existiu. Se as doses viajassem no sentido contrário, o relatório daria 70, e alguém procuraria as 30 que faltam.

::: teorema Quando dá para dividir sem rasgar
Um relatório soma parcelas $f_1 + \dots + f_k$, e a parcela $f_i$ é lida na foto $s_i$, com $s_1 \le \dots \le s_k$. Se, para todo $i$, as linhas que $f_i$ lê não mudam entre $s_i$ e $s_k$, o total é o mesmo que uma foto única em $s_k$ daria.
:::
::: demonstracao
Se nenhuma linha lida por $f_i$ muda entre $s_i$ e $s_k$, cada uma delas tem a mesma versão visível nas duas fotos. Logo $f_i$ dá o mesmo valor em $s_i$ e em $s_k$. Some.
:::

A condição é sobre o **negócio**, e não sobre o banco. Um mês fechado, em que lançamento novo entra com data de hoje, pode ser lido em pedaços. Um saldo, um estoque ou uma fila, não. Cerone e Gotsman resolveram a versão geral do problema: dado o conjunto dos programas que rodam, eles verificam quais transações podem ser picadas, em um banco com fotografia, sem criar comportamento novo [@cerone2018, p. 2-3].

| Como encurtar | Mantém uma foto só? | O que cobra |
|---|---|---|
| dividir por período fechado | sim, se fechado for fechado mesmo | alguém que garanta o fechamento |
| dividir saldos por região | não | totais que não batem |
| guardar um resumo pronto e ler o resumo | sim, a do resumo | trabalho a cada carga, e a idade do resumo |
| levar a leitura para outra cópia | sim, a da cópia | o que [aula:htap] calcula |
| acelerar a consulta com índice ou menos colunas | sim | cada gravação, ou uma mudança no relatório |

## Duas paradas que começaram no contador
**Fevereiro de 2019.** Um serviço de envio de mensagens parou de gravar em um de seus bancos PostgreSQL às 5h35 de um dia e só voltou às 22h09 do dia seguinte, mais de 40 horas depois. O contador tinha chegado ao limite, e o banco se fechou para não perder dados. A estimativa mais alta para a limpeza terminar foi de 40 dias. A saída foi esvaziar duas tabelas grandes de que o serviço podia prescindir; a limpeza acabou cerca de uma hora depois [@mandrill2019].

O relato, escrito pela própria empresa, traz dois detalhes que nenhum manual traz. Em **novembro**, a equipe tinha visto os números chegarem à metade do limite. Concluiu que não era urgente e abriu um chamado para melhorar o monitoramento, que ficou na fila. E o primeiro erro, na madrugada, foi encoberto por exceções de outros sistemas: a investigação começou mais de seis horas depois.

**Julho de 2015.** Um serviço de registro de erros ficou fora do ar durante a maior parte de um dia de trabalho pelo mesmo motivo. Também ali a saída foi descartar uma tabela enorme e pouco usada [@sentry2015].

São dois relatos de quem viveu o problema, e não uma amostra. O que eles têm em comum vale como lista de conferência: muita gravação, uma limpeza que não acompanhava, nenhum alarme sobre a **distância até o limite**, e uma tabela dispensável que ocupava o caminho. O manual atual já não pede para derrubar o servidor, como se fazia na época [@pgvacuum, seção 24.1.5].

## Quem pode derrubar a consulta de quem
A marca é um recurso comum. Uma foto a segura para todos, e quem segura costuma ser a última pessoa a saber. O banco de alimentos, as pessoas e os números desta cena são fictícios.

Na sexta, às 5h20, quatorze caminhões esperam na doca. Rui procura cada cesta no sistema, e a busca, que levava menos de um segundo, leva seis. Nair está de plantão e acha uma sessão aberta desde as 16h da véspera. Encerra. A doca só melhora de verdade às 9h, depois de uma reorganização da tabela.

Às 8h chega Celina. O relatório do trimestre, que a fundação financiadora espera até o meio-dia, estava naquela sessão. "Cinco horas de consulta, e alguém derrubou sem me avisar." Nair responde: "A sua consulta parou o banco inteiro". As duas frases são verdadeiras até onde cada uma enxerga.

### O que o registro mostrou
A consulta de Celina tinha **terminado às 21h10**. O resultado estava na tela dela, sem salvar. A ferramenta de análise abre uma transação ao conectar e só a fecha quando a janela fecha. Durante oito horas, a sessão não leu nada. Segurou a marca enquanto dormia.

Ninguém tinha escolhido isso. Celina não sabia que a transação existia. Nair não sabia que o trabalho já estava pronto e podia ser salvo com um telefonema. E a regra da casa, "não rodar nada pesado em horário de doca", tinha sido cumprida: às 16h não havia caminhão.

### Um limite para dormir, outro para trabalhar
| Regra | Quem fica protegido | Quem paga |
|---|---|---|
| Teto de 5 minutos para todos | a doca | Celina: o relatório do trimestre fica impossível |
| Ninguém é encerrado sem telefonema | Celina | Rui e quatorze motoristas, enquanto Nair procura o número dela |
| Dez minutos para sessão **parada**, seis horas para consulta **trabalhando**, tudo fechado às 4h30 | os dois | Celina muda o jeito de salvar, e o relatório precisa caber na janela |
| Uma cópia só para relatórios | os dois | dinheiro que a casa hoje põe em comida |

Ficou a terceira. O PostgreSQL separa os dois limites: `idle_in_transaction_session_timeout` encerra quem dorme com a transação aberta, e `statement_timeout` interrompe o comando que passou do tempo [@pgclient]. Testamos o primeiro no nosso servidor com um segundo de limite, e a sessão parada foi encerrada.

O preço apareceu na semana seguinte. O relatório já levava cinco horas e ia crescer. Celina propôs dividi-lo, e Nair, que na véspera pedia exatamente isso, foi quem segurou: as doações do trimestre fechado podiam ser lidas mês a mês, mas o **estoque de cestas** precisava de uma foto só. Dividido por galpão, ele contaria duas vezes o que estivesse em um caminhão entre dois galpões. Ficaram duas consultas, uma longa em pedaços e uma curta inteira.

### Regra imposta e regra combinada
Elinor Ostrom listou o que havia em comum nos grupos que cuidavam bem de um recurso compartilhado por muito tempo. Dois itens servem aqui: quem é afetado participa da regra, e a sanção começa leve e só cresce com a repetição [@ostrom2009, p. 422]. Em um experimento que ela descreve, participantes que puderam conversar e **decidir** ter um sistema de multas chegaram a 90% do ganho máximo, já descontadas as multas. Quando a multa vinha pronta, sem conversa, o grupo gastou tanto em punir que o resultado líquido caiu [@ostrom2009, p. 424-425].

É um jogo de laboratório, com fichas, e a passagem para um banco de dados é desta aula. A parte aplicável é modesta. Celina e Nair escreveram a regra juntas, com três degraus: aviso na tela aos dez minutos de sessão parada, encerramento aos quinze e, se acontecer três vezes no mês, uma conversa sobre a ferramenta, e não sobre a pessoa.

Há o limite. Às 5h20, com a doca parada, Nair **deve** encerrar sem consultar ninguém, e a regra diz isso. O que ela passa a dever é uma mensagem no mesmo minuto, com a hora, o motivo e o que dá para recuperar.

::: exercicio Dois números para a mesma pergunta
O relatório de Celina diz 1.240 cestas. O painel da doca diz 1.180. A diretora escreve às duas: "qual está certo?". A foto do relatório é de quinta às 16h; o painel é de sexta às 7h30; quatro caminhões saíram entre um e outro, com 15 cestas cada. Escreva a resposta única que as duas assinam, em até cinco frases, e a linha que passa a ficar no topo do relatório.
:::
::: solucao
Uma versão: "Os dois. Eram 1.240 cestas na quinta às 16h, e são 1.180 na sexta às 7h30; a diferença são as 60 que saíram em quatro caminhões. Para prestar contas do trimestre, use 1.240. Para decidir quantos caminhões carregar hoje, use 1.180. A partir de hoje, todo relatório diz a hora da foto." No topo: "Posição do estoque em 17 de dezembro, 16h00. Movimentos posteriores não entram."

**Correção, de 0 a 5.** Dá o instante de cada número (1). Fecha a conta da diferença, $1.240 - 60 = 1.180$ (1). Diz qual número serve a qual decisão (1). Não trata nenhuma das áreas como quem errou (1). A linha do topo traz a hora da **foto**, e não a de impressão (1). Se a conta não fechasse, a resposta certa seria "ainda não sabemos", com um prazo.
:::

**Um degrau acima.** Quem é especialista olha para a ferramenta: um padrão que abre transação sem avisar vai repetir a cena com outra pessoa, e o conserto é na configuração de todos. Uma principal publica a idade da foto mais antiga em um painel que as duas áreas veem. Uma diretora encontra a própria assinatura: ela aceitou da fundação um prazo de três dias, sem perguntar quanto tempo o relatório leva. A madrugada da doca pagou por essa resposta.

## O que estes estudos não garantem
**São protótipos em memória.** Wu, Larson e Böttcher mediram motores que cabem na memória. Em disco, a versão velha custa leituras lentas, e a proporção muda. Freitag e colegas partem do ponto oposto: como a grande maioria das transações grava pouco, dá para deixar quase todas as versões só na memória, mesmo em um banco de disco [@freitag2022, p. 2799].

**O autor da comparação costuma ser autor de um concorrente.** O Steam foi comparado com reimplementações dos outros coletores, feitas pelo grupo do Steam [@bottcher2019, p. 135]. É a forma justa de isolar uma variável, e também deixa escolhas nas mãos de quem quer ganhar. Wei e colegas, de outro grupo, repetiram parte da comparação e concluíram que nenhuma técnica vence sempre em tempo e em espaço [@wei2022, p. 2].

**Nomes de produto envelhecem.** O protótipo de Wu imitou os bancos de 2016. Antes de repetir "o banco tal faz assim", confira o manual da sua versão.

# agora
## Exercícios, da página à prova
::: exercicio Quem pode sair
Uma linha tem as versões A, nascida em 1 e morta em 3; B, de 3 a 6; C, de 6 a 8; D, de 8 a 12; e E, atual desde 12. Há duas fotos abertas, nos instantes 5 e 9. O que a faxina pela marca remove? E a exata?
:::
::: solucao
A marca é 5. Morreu até 5 só a versão A. Ficam B, C, D e E.

A exata pergunta quem alguma foto lê. O 5 cai em B, e o 9 cai em D. Ela remove A **e C**, que está entre as duas fotos. Ficam três versões: duas necessárias e a atual, dentro do teto do teorema.
:::

::: exercicio Quanto tempo até encher o disco
Um banco recebe 300 mudanças por segundo. Cada versão morta ocupa 2.000 bytes, somando tabela e índices. Há 5 bilhões de bytes livres. Um relatório de 3 horas vai começar, com uma foto só. Cabe? Em que momento você precisa ser avisada?
:::
::: solucao
São $300 \cdot 2.000 = 600.000$ bytes por segundo. O disco dura $5 \cdot 10^9 / 600.000 \approx 8.333$ segundos, ou 2 horas e 19 minutos. Não cabe: o relatório pediria 6,48 bilhões de bytes.

O aviso útil vem antes da metade do caminho, com tempo para decidir. Um alarme sobre a **idade da foto mais antiga**, em 30 minutos, chega com menos de 1,1 bilhão de bytes gastos. Um alarme sobre disco a 90% da capacidade pode chegar com poucos minutos de sobra. E encerrar o relatório para o crescimento sem devolver o espaço ao sistema.
:::

::: exercicio Qual limite para qual sessão
Escolha, para cada caso, um limite para sessão parada em transação, um limite por comando, os dois ou nenhum: (a) o aplicativo do caixa; (b) a ferramenta de análise de uma pessoa; (c) a cópia de segurança noturna, que abre uma foto e lê tudo; (d) o programa que faz a limpeza.
:::
::: solucao
(a) Os dois, curtos. Nenhuma tela de caixa espera um minuto, e uma transação parada ali é defeito.
(b) Os dois, com valores bem diferentes: minutos para parada, horas para comando, conforme a janela combinada.
(c) Nenhum limite por comando, que mataria a cópia no fim. O controle é o horário e um alarme de duração. Ela segura a marca enquanto roda, e isso entra na conta do disco.
(d) Nenhum. Interromper a limpeza desperdiça o que ela já fez e empurra o problema.

O manual desaconselha pôr o limite por comando na configuração geral, porque ele atinge todas as sessões, inclusive (c) e (d) [@pgclient]. Defina por usuário ou por aplicação.
:::

::: exercicio Dá para dividir?
Diga se cada relatório pode ser lido em pedaços, cada um com a sua foto: (a) vendas por mês, do ano passado, em um sistema que lança correção com data de hoje; (b) o mesmo, em um sistema que altera a venda original; (c) quantas pessoas estão internadas, por ala; (d) o maior pedido já feito, por loja, em um sistema que nunca altera nem apaga pedido.
:::
::: solucao
(a) Pode. As linhas do ano passado não mudam mais.
(b) Não com segurança. Uma correção entre dois pedaços muda uma linha já lida, e o total mistura dois instantes. Ou o período é fechado de verdade, ou se lê com uma foto só.
(c) Não. Quem muda de ala entre os pedaços é contado duas vezes ou nenhuma.
(d) Cuidado. As linhas lidas não mudam, mas chegam novas. O resultado é correto para cada loja no instante **dela**. Para comparar lojas, fixe um corte: pedidos até ontem à meia-noite. Com o corte, a condição do teorema vale.
:::

::: exercicio O calendário do contador
Um PostgreSQL gasta 1.200 números de transação por segundo, o dia inteiro. Uma sessão esquecida segura o congelamento a partir de agora, quando o banco acabou de congelar tudo. Em quanto tempo ele recusa gravações? Quanto antes chega o primeiro aviso do banco?
:::
::: solucao
O limite está a $2^{31} = 2.147.483.648$ transações. A recusa vem quando faltam 3 milhões: $(2.147.483.648 - 3.000.000)/1.200 \approx 1.787.070$ segundos, ou 20,7 dias.

O aviso vem quando faltam 100 milhões. Entre ele e a recusa passam $97.000.000 / 1.200 \approx 80.833$ segundos, 22 horas e 27 minutos. Se o aviso sai em um registro que ninguém lê de sexta para sábado, o sábado termina sem gravação. Vigie a idade com `age(datfrozenxid)` e marque o seu próprio alarme muito antes.
:::

::: exercicio Nível de qualificação: o preço de não saber
Um coletor só conhece a marca $a$. Outro conhece o conjunto $A$ das fotos.
1. Mostre que a razão entre o que os dois guardam, em versões mortas, pode ser tão grande quanto se queira, com uma tabela de uma linha só.
2. Uma proposta: atrasar cada leitura até 10 segundos, para que todas as que chegam nesse intervalo tirem a mesma foto. Se as leituras duram $D$ segundos e chegam o tempo todo, quantas fotos distintas ficam abertas? O que isso faz com cada coletor?
3. O que o banco poderia pedir ao programa para guardar menos do que o segundo coletor?
:::
::: solucao
**1.** Uma foto em $s$ e, depois dela, $k$ mudanças na mesma linha. Morrem $k$ versões, todas depois de $s$. A marca guarda $k$. A exata guarda uma, a que valia em $s$. A razão é $k$, sem limite.

**2.** As fotos nascem de 10 em 10 segundos e cada grupo dura $D$. Ficam abertas cerca de $D/10 + 1$ fotos distintas, em vez de uma por leitura. O coletor exato melhora: o teto por linha é $|A|$. O coletor pela marca **não ganha nada**, porque a marca depende da mais velha, e a idade dela continua sendo $D$. Pior, atrasar o início da leitura soma até 10 segundos de espera. Böttcher e colegas testaram a ideia no coletor exato deles e acharam ganho de poucos por cento, com leituras mais demoradas [@bottcher2019, p. 137].

**3.** Pelo item 3 do teorema, só com informação sobre as leituras futuras: a lista de tabelas que a transação vai usar, ou a promessa de que ela é de um comando só. É o que `READ COMMITTED` dá de graça, porque a foto acaba com o comando.

**Correção, de 0 a 10.** Item 1: 3 pontos, com o exemplo e a razão. Item 2: 4 pontos, sendo 2 por notar que a marca não melhora. Item 3: 3 pontos, 1 deles por ligar a resposta à demonstração.
:::

## Um roteiro de pesquisa que cabe em três semanas
**Pergunta.** No banco que você cuida, quem segura a limpeza: consulta trabalhando, sessão dormindo, cópia de segurança ou réplica?

**Dado.** De minuto em minuto, guarde a idade da foto mais antiga (`age(backend_xmin)` e `age(backend_xid)`), o estado da sessão e o nome da aplicação, em `pg_stat_activity`, e a idade segurada por réplicas, em `pg_replication_slots`. Guarde também as versões mortas por tabela. Não guarde o texto das consultas sem autorização, porque ele pode trazer dado pessoal.

**Método.** Atribua cada minuto a quem segurava a marca. Some por causa. Depois mude **uma** regra, como o limite de sessão parada, em dias sorteados, e compare.

**Ameaças à validade.** Fim de mês traz relatório e gravação juntos. Uma amostra por minuto perde transações curtas, o que aqui é aceitável. E quem sabe que está sendo medido fecha a janela: avise a todos, desde o início, que o alvo é a ferramenta, e não a pessoa.

**O que mudaria sua opinião.** Se a maior parte do tempo vier de consultas trabalhando, limite de sessão parada não resolve, e o assunto passa a ser tirar a leitura dali, em [aula:htap].

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado, dentro do modelo.** Cada foto mostra um estado que existiu. Remover o que morreu até a foto mais antiga é seguro. A limpeza exata guarda, por linha, no máximo uma versão morta por foto aberta, e sem saber as leituras futuras não dá para guardar menos.
- **Medido por outros, em memória.** Uma leitura longa derruba muito mais as gravações de um motor de versão única do que as de um motor com versões. Com carga mista e limpeza pela marca, as duas vazões podem cair a quase zero.
- **Medido por nós, em um PostgreSQL 18.7.** Uma sessão parada que leu outra tabela segurou 200 mil versões. O espaço não voltou depois que ela saiu.
- **Escolha.** Onde guardar as versões, quanto tempo uma sessão pode dormir, quem encerra quem, e o que fica escrito no topo do relatório.

Até onde lemos: das 23 obras desta aula, 4 foram lidas só no resumo, e a nota de cada uma diz isso.

## Problemas em aberto
::: aberto Limpar pelo meio em um banco que já existe
O PostgreSQL teve um meio de limitar o dano: uma opção que permitia remover versões ainda visíveis a fotos velhas, fazendo a leitura falhar com "foto antiga demais". Ela saiu na versão 17, e as notas dizem que pode voltar se aparecer uma implementação melhor [@pg17]. Kim e colegas mostraram um protótipo que continua limpando com transações longas, integrado ao MySQL 8.0 e ao PostgreSQL 12 [@kim2020].

**Pergunta:** quanto custa a limpeza exata em disco, com índices, para quem não tem leitura longa nenhuma? **Método:** a mesma carga com e sem uma foto velha, medindo gravação e leitura. **Ameaça:** cargas de teste mudam linhas por sorteio igual, e as reais têm linhas quentes. **Mudaria a conclusão:** um custo mensurável no caso comum explicaria por que os bancos não a adotaram.
:::
::: aberto Espaço garantido e velocidade ao mesmo tempo
Wei e colegas chegaram a coletores com garantia forte de espaço e vazão próxima à dos mais rápidos, e concluíram que o resultado ainda depende da carga [@wei2022, p. 1-2]. As estruturas do estudo são uma árvore e uma tabela de espalhamento em memória. **Pergunta:** a garantia sobrevive a índices secundários e a versões que vão para o disco? **Dado:** uma carga pública que misture gravação curta e leitura longa. **Ameaça:** medir só a média de espaço, e não o pior momento.
:::
::: aberto Quando picar uma transação sem mudar o que ela diz
A análise de Cerone e Gotsman decide sobre um conjunto **conhecido** de programas [@cerone2018, p. 3]. Em uma empresa, ferramentas de análise mandam consultas que ninguém listou. **Pergunta:** dá para avisar, na hora, que dois pedaços de um relatório leram uma linha que mudou entre eles? **Método:** comparar a foto do primeiro pedaço com o nascimento das versões lidas. **Mudaria a conclusão:** se os relatórios reais quase nunca cruzarem uma mudança, a divisão é menos arriscada do que esta aula sugere.
:::

## O que levar para segunda-feira
Quatro perguntas ao banco: qual é a idade da foto mais antiga agora, quem a segura, o que ele está fazendo e a que distância está o limite do contador. E uma pergunta a cada relatório: **de que horas é este número?**

Para continuar, leia o estudo de Böttcher e colegas pelas figuras das duas primeiras páginas, depois o de Wu e colegas, com atenção ao que muda entre vazão e varredura. Para a teoria, o caminho começa no artigo de Bernstein e Goodman.
