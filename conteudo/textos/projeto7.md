# ideia
## A rota é uma promessa, e alguém conta com ela
A primeira passada montou a rota que marca falta. Vista de dentro, ela é uma função. Vista de fora, é um combinado entre pessoas que quase nunca se encontram.

::: definicao Contrato de uma rota
O **contrato** de uma rota junta três coisas: o que ela **exige** de quem chama, o que ela **garante** em troca e o que ela diz quando não cumpre. A garantia só vale para quem respeitou a exigência.
:::

Para `POST /alunas/{nome}/faltas`, o contrato fica assim:

| Quem conta com isso | O que foi prometido | Onde o código cumpre |
|---|---|---|
| Lia, que marca a falta | o mesmo bilhete nunca conta duas vezes | recibo com chave única |
| Joana, que faz o painel | a resposta traz `nome` e `faltas`, com este sentido | formato da resposta |
| a família de Davi | só sai aviso de falta que existe | aviso e falta na mesma transação |
| Otávio, que dirige a escola | o aviso sai depressa | trabalhador da fila |

As três primeiras linhas têm código que as sustenta. A quarta tem um advérbio. "Depressa" não é promessa, porque ninguém consegue dizer quando ela foi quebrada. Quase toda esta aula nasce da distância entre as linhas de cima e a de baixo.

Cleidson de Souza e David Redmiles acompanharam dois times de software e viram as interfaces fazerem três papéis: **contrato**, que deixa cada um trabalhar sem esperar o outro; **meio de conversa**, que dá um assunto concreto aos dois lados; e **fronteira**, que diz do que se fala e do que não se fala [@desouza2009]. Lemos o resumo do estudo. O terceiro papel é o menos lembrado, e é o que dói neste projeto.

## Cinco pessoas em volta da mesma rota
A Escola Jatobá é fictícia, e as pessoas também. Você trabalha ao lado de Marina.

| Quem | O que faz | O que quer deste mês | O que teme |
|---|---|---|---|
| **Marina** | cuida da API, sozinha, 20 horas por semana | entregar algo que não a acorde | virar "a que diz não" |
| **Joana** | mantém o painel, em outro time | mostrar o painel novo na sexta | a API mudar sem aviso, como em agosto |
| **Otávio** | dirige a escola | cumprir o que disse ao conselho de famílias | voltar lá e se desdizer |
| **Selma** | coordena a secretaria, aberta das 6h30 às 22h, e faz o turno da noite | que o telefone toque menos | ligar para uma família com notícia falsa |
| **Lia** | dá aula de ciências | marcar falta em segundos, entre duas turmas | perder a chamada por causa da rede |

Na quinta-feira, 5 de março, Otávio disse ao conselho: "a partir do dia 16, a família é avisada em até dez minutos". Foi aplaudido. Marina soube pela ata.

Antes de julgar, repare na posição dele. Uma mãe contou que só descobriu às 14h que o filho não tinha chegado às 7h. Otávio quis responder a um medo legítimo, e a frase saiu com um número porque frase sem número não acalma ninguém. O que faltou foi uma pergunta de um minuto a quem ia cumprir.

## Estimar, querer e prometer são três verbos
As conversas sobre prazo dão errado porque três frases diferentes usam a mesma data.

::: definicao Estimativa, meta e compromisso
**Estimativa** é o que você acha que vai acontecer, e vem com uma chance. **Meta** é o que alguém gostaria que acontecesse. **Compromisso** é uma palavra dada: diz quem, a quem, o quê, até quando, sob que condição e o que acontece se não der.
:::

"Dia 16" era uma **meta** de Otávio. O conselho ouviu um **compromisso**. E ninguém tinha feito a **estimativa**. A aula [aula:estimativa] separa os três com calma. Aqui eles vão mudar o código.

O que se perde quando a palavra não é cumprida foi medido. Ayelet Gneezy e Nicholas Epley puseram 60 duplas para trabalhar: uma pessoa prometia resolver 10 tabelas para a outra. Por sorteio, entregava 5, 10 ou 15. Em uma escala de 1 a 11, quem recebeu 5 avaliou a experiência em 8,32. Quem recebeu as 10 prometidas, em 9,88. E quem recebeu 15, em 9,77 [@gneezy2014, p. 801]. Quebrar custou. Passar do prometido não rendeu nada que se notasse.

São estudantes, um laboratório e uma tarefa de minutos. Mesmo assim, o achado contraria um conselho popular, o de prometer pouco para depois surpreender. A surpresa pode não ser paga. O conselho que sobra é mais sóbrio: **prometa o que você consegue cumprir, no tamanho em que consegue**.

## O mesmo bilhete, duas vezes: a promessa que dá para provar
A norma do HTTP chama um método de **idempotente** quando o efeito pretendido de vários pedidos idênticos é igual ao de um só. `PUT` e `DELETE` são assim por definição [@rfc9110, seção 9.2.2]. `POST` não é. O cabeçalho `Idempotency-Key`, ainda um rascunho, existe para tornar um `POST` seguro de repetir [@idempotencia2026, p. 3].

Com isso, a promessa a Lia vira um enunciado que se demonstra. Chame de $f$ o total de faltas e de $R$ a tabela de recibos, que liga cada chave a um total. Marcar com a chave $k$ faz o seguinte: se $k$ já está em $R$, devolve $R[k]$; se não está, soma 1 a $f$ e grava $R[k] = f$.

::: teorema Um efeito por chave
Comece com $f_0$ faltas e nenhum recibo. Depois de qualquer sequência de marcações, uma de cada vez, com repetições em qualquer ordem, $f = f_0 + d$, em que $d$ é a quantidade de chaves **diferentes**. E toda repetição de $k$ devolve o mesmo que a primeira.
:::

::: demonstracao
Mostre que $f = f_0 + \lvert R \rvert$ vale sempre. No começo, vale: não há recibos. Se a marcação traz chave repetida, nem $f$ nem $R$ mudam, e a igualdade continua. Se traz chave nova, $f$ e $\lvert R \rvert$ crescem 1 cada, e ela continua. Como cada chave tem no máximo um recibo, $\lvert R \rvert = d$. Para a segunda parte, note que nenhum passo altera um recibo que já existe. Logo, $R[k]$ guarda para sempre o valor da primeira vez.
:::

A prova usou duas hipóteses sem fazer barulho: **uma de cada vez** e **no máximo um recibo por chave**. A primeira passada deixou as duas em aberto, nas perguntas do fim. Elas voltam em "Linha a linha", com duas pessoas apertando o botão juntas.

# imagine
## O balcão acerta no recibo e esconde a fila de gente
A secretaria da primeira passada explica bem três coisas: o crachá vem antes do pedido, o bilhete tem número, e quem telefona é outra pessoa. Ela engana em outras três.

- No balcão, a secretária vê o rosto de quem pede. A API só vê o que está escrito. Se um professor substituto usa o crachá de Lia, o papel diz "Lia".
- No balcão, a bandeja cheia é visível. Uma fila com 160 avisos não ocupa lugar nenhum, e ninguém repara nela.
- A secretaria fecha às 22h, e todo mundo sabe disso. O programa parece não dormir. Por isso muita gente supõe que alguém está olhando.

A terceira é a mais cara. **Um serviço ligado a noite toda dá a impressão de que há uma pessoa acordada a noite toda.** Ninguém prometeu isso, e Otávio, sem perceber, já contava com isso.

# preveja
## "Se eu disser não, ele vai ficar com raiva"
Marina leu a ata na sexta-feira cedo. A primeira frase que escreveu, e apagou, foi "claro, a gente dá um jeito". Ela previa um chefe furioso. Previsões assim já foram comparadas com o que acontece.

Julian Givi e Colleen Kirk estudaram convites: almoço, jogo, programa em grupo. Quem ia recusar exagerou o estrago. Imaginou mais raiva e mais afastamento do que a pessoa recusada de fato relatou. Parte do engano vem de supor que o outro só enxerga o "não", quando ele também pensa no que levou à decisão [@givi2024].

Do lado de quem pede, há o espelho. Vanessa Bohns reuniu estudos em que participantes fizeram pedidos a mais de 14 mil desconhecidos. Em média, eles subestimaram em 48% quantas pessoas diriam sim. A explicação dela: quem pede não percebe **como é desconfortável dizer não** [@bohns2016]. Lemos o resumo dos dois.

Junte as duas pontas. Otávio não imagina que o pedido dele aperta. Marina imagina um desastre se recusar. O sim apressado nasce no meio, e nenhum dos dois queria isso.

Há um limite que a aula precisa dizer. Convite para almoço não é ordem de quem assina o seu contrato. Em uma relação de poder, o medo pode estar certo. O estudo autoriza a desconfiar da primeira previsão, e não a ignorar o risco.

## "Pedir mais prazo vai me fazer parecer incapaz"
Ashley Whillans, Jaewon Yoon e Grant Donnelly mediram este medo em cinco estudos, com 4.151 pessoas. Quando o pedido de prazo ficava visível para quem supervisiona, menos gente pedia, e o trabalho saía pior. Quem recebia o pedido, porém, não julgava mal a pessoa. E uma **regra formal** que previa a extensão fez mais gente pedir [@whillans2022].

O último achado interessa a quem desenha processo. Não adianta dizer "pode falar comigo". Escreva no combinado: "se a data for escorregar, avise até quarta; isso é parte do trabalho".

## "A resposta foi 201, então está certo"
Agora uma previsão técnica. Dois celulares mandam o **mesmo** bilhete no mesmo instante, porque a rede piscou. Os dois recebem "Davi tem 5 faltas". Quantas faltas estão no banco?

Quase todo mundo diz 5. Sem uma restrição no banco, a resposta é 6, e **as duas mensagens continuam dizendo 5**. O programa está em "Linha a linha". Guarde a ideia: a resposta conta o que aquela chamada viu, e não o que o banco virou.

## "Se der problema à noite, alguém vê"
Pergunte "quem?". Na Escola Jatobá, a resposta honesta era "Marina, se o celular dela estiver perto". Ninguém pediu isso a ela. Ninguém combinou folga nem pagamento. Os alarmes foram ligados no número dela porque ela era a única pessoa que sabia ligá-los. É assim que muito plantão começa: por falta de decisão.

# rodar
## Dez minutos: a conta que faltou na reunião
A escola tem 14 turmas. As chamadas terminam uma depois da outra, a cada minuto e meio. O serviço que envia mensagens leva 20 segundos por aviso. Em um dia comum faltam 6 pessoas por turma. Em dia de chuva forte, 12. Os números são inventados.

```python rodar
def esperas(turmas, por_turma, enviadores, segundos=20):
    chegam = [t * 90 for t in range(turmas) for _ in range(por_turma)]
    livres = [0] * enviadores
    lista = []
    for chega in chegam:
        quem = livres.index(min(livres))
        fim = max(livres[quem], chega) + segundos
        livres[quem] = fim
        lista.append((fim - chega) / 60)
    return lista


def parte_ate(lista, minutos):
    return sum([t <= minutos for t in lista]) / len(lista)


planos = {
    "dia comum, um enviador": (14, 6, 1),
    "dia de chuva, um enviador": (14, 12, 1),
    "dia de chuva, dois": (14, 12, 2),
}
for nome, plano in planos.items():
    lista = esperas(*plano)
    print(
        f"{nome:25} {len(lista):3} avisos,",
        f"pior {max(lista):4.1f} min,",
        f"{parte_ate(lista, 10):.0%} em 10 min",
    )
```

Em dia comum, a frase de Otávio é verdadeira. Em dia de chuva, três em cada quatro famílias esperam mais do que o prometido, e a última espera mais de meia hora. É exatamente o dia em que a família mais quer saber.

Dá para prever o pior caso sem simular.

::: teorema O piso da última espera
Se $n$ avisos chegam dentro de um intervalo de duração $a$, e $k$ enviadores gastam $s$ em cada um, então algum aviso espera pelo menos $\frac{n\,s}{k} - a$.
:::

::: demonstracao
São $n\,s$ de trabalho para $k$ enviadores. Nenhum deles começa antes do primeiro aviso, então o último envio não termina antes de $n\,s/k$. O aviso que termina por último chegou, no mais tardar, em $a$. A espera dele é a diferença, ou mais.
:::

No dia de chuva, $168 \times 20$ segundos são 56 minutos. As chamadas cabem em 19,5. A conta dá 36,5 minutos, e o programa mostrou o mesmo número. Com dois enviadores, 28 menos 19,5 dá 8,5.

A fórmula muda a conversa. Marina deixa de dizer "não dá" e passa a mostrar uma escolha com preço: um segundo enviador custa uma mensalidade a mais no fornecedor, o ano inteiro, para uns quinze dias de chuva. Ou a promessa muda: "em até dez minutos; em dia de muita falta, em até quarenta". Quem escolhe entre as duas é Otávio, porque o dinheiro e a palavra são da escola. **O trabalho técnico foi tornar a escolha visível.**

## Oito dias: a soma que quase nunca acontece
Faltava a outra parte da frase, "a partir do dia 16". Entre a sexta-feira, 6, e a segunda-feira, 16, há 6 dias de trabalho. Marina listou quatro tarefas, que somam 8 dias. Depois olhou as últimas cinco entregas dela: quanto cada uma levou, dividido pelo que ela tinha estimado.

```python rodar
from itertools import product

tarefas = {
    "sessão por turma": 3,
    "caixa de saída": 2,
    "rota de mudanças": 2,
    "ensaio com a escola": 1,
}
historico = [1.0, 1.0, 1.5, 2.0, 2.5]


def juntar():
    chance = {0.0: 1.0}
    for dias in tarefas.values():
        nova = {}
        pares = product(chance.items(), historico)
        for (soma, p), fator in pares:
            fim = soma + dias * fator
            nova[fim] = nova.get(fim, 0) + p / len(historico)
        chance = nova
    return chance


chance = juntar()


def ate(dia):
    return sum([p for d, p in chance.items() if d <= dia])


print("soma das estimativas:", sum(tarefas.values()), "dias")
for dia in [8, 10, 12, 15, 20]:
    print(f"até {dia:2} dias: {ate(dia):4.0%}")
```

O programa junta todas as combinações do histórico, sem sorteio. A soma das estimativas, 8 dias, só acontece se **todas** as tarefas correrem como nos melhores casos: 3% das vezes. Para chegar a 82%, são 15 dias, e a data vai para 26 de março.

```svg alt="Barras de chance acumulada por dia de trabalho: 0% no dia 6, 3% no dia 8, 43% no dia 12, 82% no dia 15 e 100% no dia 20" legenda="Cada barra é a chance de terminar até aquele dia de trabalho, com o histórico de Marina. Vermelho é a data prometida sem ela; verde, a partir da que ela aceitou assinar."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M30 200H376" stroke="#33465a" stroke-width="2"/><rect x="21" y="198" width="18" height="2" rx="2" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="45" y="198" width="18" height="2" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="69" y="196" width="18" height="4" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="93" y="188" width="18" height="12" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="117" y="175" width="18" height="25" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="141" y="156" width="18" height="44" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="165" y="135" width="18" height="65" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="189" y="113" width="18" height="87" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="213" y="92" width="18" height="108" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="237" y="77" width="18" height="123" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="261" y="64" width="18" height="136" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="285" y="56" width="18" height="144" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="309" y="52" width="18" height="148" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="333" y="50" width="18" height="150" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="357" y="50" width="18" height="150" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="24" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">chance de estar pronto até o dia</text><text x="30" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="78" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8</text><text x="174" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="246" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="366" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><text x="30" y="182" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0%</text><text x="80" y="186" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3%</text><text x="166" y="127.44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">43%</text><text x="238" y="68.64" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">82%</text><text x="24" y="246" font-size="15" text-anchor="start" fill="#fb8b8b">6: a data dita ao conselho</text><text x="24" y="268" font-size="15" text-anchor="start" fill="#facc15">8: a soma das estimativas</text><text x="24" y="290" font-size="15" text-anchor="start" fill="#34d399">15: a data que Marina ofereceu</text></svg>
```

O modelo tem uma fraqueza que a aula declara: ele trata as tarefas como independentes. Na vida, a semana ruim costuma ser ruim para todas. Isso alarga a distribuição, e torna o 82% otimista. Ainda assim, cinco números do próprio passado valem mais do que uma sensação. Para ir além, veja [aula:previsao] e [aula:probabilidade].

A pressa tem um custo conhecido. Uma revisão de 102 trabalhos sobre pressão de prazo em software cita, entre as causas do prazo irreal, a dificuldade de quem gerencia em **defender uma estimativa conservadora** e a falta de dados de projetos parecidos [@kuutila2020, p. 24]. Marina agora tinha os dados. Faltava a defesa.

## Três respostas para uma promessa que já foi feita
Dizer "eu não prometi isso" seria verdade, e não ajudaria ninguém. A promessa já estava na ata. Marina escreveu três caminhos.

| Caminho | O que protege | O que custa |
|---|---|---|
| **Dizer sim** e trabalhar nos dois fins de semana | a palavra de Otávio, por enquanto | ela dorme pouco e pula o ensaio; se falhar, falha no dia 16, na frente de todos |
| **Dizer 26 de março** e nada antes | a qualidade e o sono | dez dias em que a mãe das 14h continua sem saber |
| **Entregar uma parte no dia 16** e o resto no dia 27 | quem mais precisa, na data | a parte é manual: a secretaria liga para as famílias, com uma lista na tela, por nove dias úteis |

Ela propôs a terceira. A lista na tela é uma tarefa de 2 dias. No pior caso do histórico, 5. Cabe nos 6.

Antes de propor, Marina foi falar com Selma. A solução gastava o tempo dela, e seria fácil anunciá-la na frente do chefe e chamar isso de colaboração. Selma discordou de um ponto: "de manhã são duas pessoas no balcão, e elas não dão conta de 80 ligações. A gente liga para quem falta pela terceira vez no mês, e para as crianças do sexto ano. O resto espera o dia 27". O corte veio de quem faz o trabalho, e ficou melhor do que o de Marina.

A conversa com Otávio durou seis minutos:

"Li a ata. Do jeito que está, no dia 16 a gente falha, e eu quero te mostrar por quê antes disso. A automação fica pronta no dia 26, com uns 80% de chance; no dia 27 ela entra. No dia 16 dá para ter outra coisa: a secretaria liga, em dez minutos, para o sexto ano e para quem já tem duas faltas no mês. Falei com a Selma, e ela topa até o dia 26. Para os dias de chuva, preciso de uma decisão sua sobre o segundo enviador. Prefere contar ao conselho você, ou mando um texto para você ajustar?"

Repare na ordem. O problema vem na primeira frase, sem acusar. Depois a data, com a chance. Depois **o que ele pode ter no dia 16**. A decisão que é dele aparece como dele. E a última pergunta deixa com Otávio o modo de se corrigir em público, que era o medo dele desde o começo.

O preço existiu. Otávio teve de voltar ao conselho, e uma mãe disse "eu sabia". A secretaria fez 60 ligações. E Marina passou a ser cobrada pelo dia 26, agora com a assinatura dela.

# linhas
## Duas pessoas, o mesmo bilhete, o mesmo instante
A prova do começo exigia "uma marcação de cada vez". O programa tira essa garantia. Cada `marcar` lê os recibos, para, deixa a outra entrar e só então grava. O `yield` faz o papel do azar, sempre no mesmo lugar.

```python rodar
import sqlite3
from pathlib import Path


def criar(chave_unica):
    Path("escola.db").unlink(missing_ok=True)
    banco = sqlite3.connect("escola.db")
    unica = "PRIMARY KEY" if chave_unica else ""
    banco.execute("CREATE TABLE aluna (nome, faltas)")
    banco.execute(f"CREATE TABLE recibo (chave {unica}, faltas)")
    banco.execute("INSERT INTO aluna VALUES ('Davi', 4)")
    banco.commit()
    return banco


BUSCA = "SELECT faltas FROM recibo WHERE chave = ?"
SOMA = "UPDATE aluna SET faltas = faltas + 1"
COPIA = "INSERT INTO recibo SELECT ?, faltas FROM aluna"


def marcar(chave):
    banco = sqlite3.connect("escola.db")
    achou = banco.execute(BUSCA, (chave,)).fetchone()
    yield  # a outra pessoa entra aqui
    try:
        if achou is None:
            with banco:
                banco.execute(SOMA)
                banco.execute(COPIA, (chave,))
    except sqlite3.IntegrityError:
        pass  # alguém gravou primeiro
    yield banco.execute(BUSCA, (chave,)).fetchone()[0]
    banco.close()


for unica in [False, True]:
    banco = criar(unica)
    a, b = marcar("b-1"), marcar("b-1")
    next(a), next(b)  # as duas leem: não há recibo
    respostas = next(a), next(b)
    total = banco.execute("SELECT faltas FROM aluna").fetchone()
    print("chave única:", unica, "| respostas:", respostas, "| faltas de Davi:", total[0])
    banco.close()
```

Na primeira linha está o defeito mais traiçoeiro do projeto. As duas pessoas leram "não há recibo", as duas somaram, e as duas receberam 5. O banco ficou com 6. Nenhum teste que olhe a resposta pega isso, porque **a resposta está certa e o mundo está errado**.

Na segunda linha, a única mudança é `PRIMARY KEY`. A segunda pessoa também soma, mas o recibo repetido é recusado, a transação inteira é desfeita, e a soma vai embora com ela. O `except` procura o recibo de quem chegou primeiro e o devolve. Era a peça que a primeira passada deixou como pergunta.

::: teorema A restrição devolve a ordem
Se a chave do recibo é única no banco, e soma e recibo ficam na mesma transação, o teorema "Um efeito por chave" vale também para marcações simultâneas.
:::

::: demonstracao
Uma transação que falha não deixa rastro, então só contam as que terminaram. Cada uma que terminou gravou um recibo com chave nova, e somou 1. O banco não aceita duas com a mesma chave. Logo, a soma final é $f_0$ mais a quantidade de chaves diferentes, seja qual for a ordem. Quem falhou lê o recibo já gravado, que nunca muda, e devolve o valor da primeira vez.
:::

A regra ficou no banco, e não no cuidado de quem programa, como defende [aula:restricao0]. As várias famílias de corrida estão em [aula:corrida].

Falta uma escolha que é de gente. Recibos não podem ficar para sempre, e o rascunho da norma pede que o prazo de validade seja decidido e **publicado** [@idempotencia2026, p. 4]. Quanto tempo? Marina pensou em 24 horas. Lia contou que, na viagem ao parque, o celular dela ficou sem rede de sexta a segunda. Com 24 horas, a falta marcada na sexta e reenviada na segunda contaria de novo. O prazo ficou em sete dias. Nenhum artigo sabe disso. A professora sabia.

## Um "não" que mudou a tabela de sessões
Na segunda-feira, às 7h10, Otávio escreveu: "Marina, o Ivo está cobrindo a Lia e não consegue marcar. Libera sem login para os substitutos, só até a semana acabar?"

O pedido é razoável do ponto de vista dele. Há 34 crianças na sala e uma chamada parada. Do ponto de vista da API, "sem login" quer dizer que qualquer pessoa na rede da escola marca falta em qualquer aluna, e a família recebe um aviso que ninguém assinou.

A resposta chegou em quatro minutos: "Sem login, não: um aviso falso sairia sem sabermos de quem. O que consigo às 7h25 é uma sessão para o Ivo, só da 7B, que acaba ao meio-dia. O balcão cria. Serve?"

Servia. E deixou à vista um buraco que já existia. A primeira passada admitia que qualquer pessoa com login marcava falta de qualquer aluna. O pedido do substituto fez a sessão ganhar duas colunas, a **turma** e o **fim**.

```python rodar
from datetime import datetime as hora

sessoes = {
    "s-lia": ("Lia", {"7A", "7B"}, hora(2026, 12, 18, 23)),
    "s-ivo": ("Ivo", {"7B"}, hora(2026, 3, 9, 12)),
}


def pode_marcar(codigo, turma, agora):
    if codigo not in sessoes:
        return 401, "entre de novo"
    pessoa, turmas, vence = sessoes[codigo]
    if agora >= vence:
        return 401, "a sessão acabou"
    if turma not in turmas:
        return 403, f"{pessoa} não dá aula na {turma}"
    return 201, f"registrado por {pessoa}"


manha, tarde = hora(2026, 3, 9, 8), hora(2026, 3, 9, 14)
casos = [
    ("", "7B", manha),
    ("s-ivo", "7B", manha),
    ("s-ivo", "7A", manha),
    ("s-ivo", "7B", tarde),
    ("s-lia", "7A", tarde),
]
for codigo, turma, agora in casos:
    print(f"{codigo:6}", turma, f"{agora:%H}h", *pode_marcar(codigo, turma, agora))
```

`401` quer dizer "não sei quem é você". `403` quer dizer "sei, e você não pode". A diferença está em [aula:autorizar]. Aqui vale notar de onde veio o desenho: a melhor proteção do projeto nasceu de um pedido para retirar a proteção, porque alguém respondeu à **necessidade** e não à frase.

O caminho cobra. O balcão gasta dois minutos por substituição, na pior hora do dia. Selma reclamou, com razão. No mês seguinte, a escala de substitutos passou a criar as sessões na véspera, e o balcão ficou com os casos de última hora.

## A recusa, peça por peça

| Peça | Na mensagem de Marina | Se faltar |
|---|---|---|
| o não, inteiro e cedo | "sem login, não" | a pessoa segue planejando com o sim |
| o motivo, em consequência | "um aviso falso sairia sem sabermos de quem" | parece capricho ou regra |
| o que dá para ter, com hora | "às 7h25, uma sessão para o Ivo" | o problema continua com quem pediu |
| os limites da alternativa | "só da 7B, até o meio-dia" | o provisório vira permanente |
| a pergunta | "serve?" | você supõe que entendeu |

Compare com "agora não tenho tempo". Grant Donnelly e colegas estudaram desculpas dadas a convites. Alegar falta de tempo soou menos confiável e afastou mais do que alegar falta de dinheiro, porque tempo parece algo que a pessoa controla. Quem dava a desculpa não previa o estrago [@donnelly2021]. Eram convites, inclusive de casamento, e lemos o resumo. A ponte para o trabalho é da aula: **diga o que o pedido causaria, e não como está a sua agenda**.

Se o motivo for mesmo falta de tempo, mostre o que sairia da fila: "faço hoje, se a caixa de saída ficar para quinta. Qual dos dois?". A escolha volta para quem tem o poder de fazê-la. A aula [aula:dizernao] segue por aí.

## O pedido de Joana, e o que havia embaixo dele
Joana quer mostrar o painel na sexta. Ela pede acesso direto à tabela `aluna`: "a sua rota demora, e eu só leio".

Marina tem um motivo técnico para recusar. Quem lê a tabela passa a depender do nome de cada coluna, e daquele dia em diante nenhuma migração é só dela. O livro de Neal Ford e colegas trata disso como escolha de rigidez do contrato: quanto mais detalhes o outro lado conhece, mais uma mudança se espalha [@ford2022, p. 367]. A aula [aula:bancocomum] mostra aonde esse caminho leva.

Só que a frase "eu só leio" escondia outra. Quando Marina perguntou o que tinha dado errado antes, Joana contou: em agosto, um campo mudou de nome numa terça-feira, e o painel ficou vazio na frente da supervisora. Ela não queria a tabela. Queria **não ser surpreendida de novo**.

São problemas diferentes, com soluções diferentes. Para a demora, uma rota que devolve só o que mudou desde a última leitura. Para a surpresa, um conferidor que compara o contrato antigo com o novo e um exemplo escrito por Joana.

```python rodar
def quebras(antes, depois):
    lista = []
    for campo, tipo in antes["devolve"].items():
        novo = depois["devolve"].get(campo)
        if novo is None:
            lista.append(f"sumiu da resposta: {campo}")
        elif novo != tipo:
            lista.append(f"mudou de tipo: {campo}")
    for campo in sorted(depois["exige"] - antes["exige"]):
        lista.append(f"passou a ser exigido: {campo}")
    return lista


hoje = {"exige": {"chave"}, "devolve": {"nome": "texto", "faltas": "inteiro"}}
soma = {"exige": {"chave"}, "devolve": hoje["devolve"] | {"justificadas": "inteiro"}}
troca = {"exige": {"chave", "turma"}, "devolve": {"nome": "texto", "total": "inteiro"}}
print("somar um campo:", quebras(hoje, soma))
print("renomear:", quebras(hoje, troca))

registros = ["falta", "falta", "justificada", "falta", "falta"]


def versao_1(r):
    return {"nome": "Davi", "faltas": len(r)}


def versao_2(r):
    return {"nome": "Davi", "faltas": r.count("falta")}


def exemplo_da_joana(versao):
    return versao(registros)["faltas"] == 5


print("forma igual:", quebras(hoje, hoje) == [])
for versao in [versao_1, versao_2]:
    print("exemplo da Joana:", versao.__name__, exemplo_da_joana(versao))
```

Somar um campo passa. Renomear e exigir algo novo aparecem na lista. As regras completas estão em [aula:versaoapi].

As últimas três linhas são as mais importantes. Na versão 2, Marina passou a contar só as faltas **sem justificativa**. O campo tem o mesmo nome e o mesmo tipo. O conferidor de formato aprova. E o painel de Joana passa a mostrar outro número, com cara de certo. Só o exemplo dela percebe, porque ele guarda o **sentido**: "com cinco registros, sendo um justificado, eu espero 5".

O exemplo de Joana mora na suíte de testes de Marina. Isso tem um preço que as duas discutiram. A partir de agora, um teste escrito por outra pessoa pode barrar uma entrega de Marina na segunda-feira. Elas combinaram a saída: se o exemplo ficar vermelho, Marina avisa e espera um dia; sem resposta, publica o sentido novo em um campo novo e mantém o antigo por um mês. Quem paga pela mudança deixa de ser quem descobre por último.

A sexta-feira também teve um custo. A rota nova só ficou pronta na segunda, e Joana mostrou o painel com os dados da véspera, e a data escrita no rodapé.

**Um degrau acima.** Quem é **principal** repara que Marina recebeu três pedidos em uma semana, e que os três chegaram por mensagem, a uma pessoa só. Ela não pediria mais firmeza a Marina. Criaria uma entrada única para pedidos à API, com quem decide a ordem. Quem é **diretora** olharia para a ata. Uma promessa pública sobre um sistema foi feita sem perguntar a quem o mantém, e isso vai se repetir enquanto prometer for grátis para quem promete. A regra dela seria curta: "data em reunião com famílias só com o nome de quem vai cumprir ao lado".

# quebre
## 96 toques entre as dez da noite e as seis da manhã
Quarta-feira, 8 de abril. Os avisos automáticos funcionam há duas semanas. A escola tem duas turmas à noite. Às 19h, o fornecedor de mensagens cai. Às 19h10 entram nove avisos na fila. O trabalhador tenta de novo a cada cinco minutos, e cada falha toca o celular de Marina, porque foi assim que ela configurou em um domingo de março.

```python rodar
def relogio(minuto):
    return f"{minuto // 60 % 24:02}:{minuto % 60:02}"


cai, volta = 19 * 60, 30 * 60 + 5  # 19:00 a 6:05
tentativas = range(19 * 60 + 10, volta, 5)  # uma a cada 5 min


def noturno(minuto):
    return 22 * 60 <= minuto < 30 * 60


def cada_falha():
    return list(tentativas)


def aviso_velho(limite=10):
    return [tentativas[0] + limite]


def quem_pode_agir(limite=10):
    primeiro = tentativas[0] + limite
    return [primeiro if not noturno(primeiro) else 30 * 60]


def na_cama(toques):
    return sum([noturno(t) for t in toques])


regras = {
    "cada falha toca": (cada_falha(), "Marina"),
    "um aviso velho": (aviso_velho(), "Marina"),
    "quem pode agir": (quem_pode_agir(), "Selma, no turno"),
}
for nome, (toques, quem) in regras.items():
    print(
        f"{nome:16} toques: {len(toques):3}",
        f"de 22h às 6h: {na_cama(toques):2}",
        f"primeiro: {relogio(toques[0])} para {quem}",
    )
```

A primeira regra tocou 131 vezes, e 96 delas entre 22h e 6h. Marina não podia fazer nada: o defeito era no fornecedor. No terceiro toque ela silenciou o aparelho. Se às 3h o banco de dados tivesse parado, ela não saberia. **O alarme inútil não só cansa: ele desliga o útil.**

```svg alt="Três linhas do tempo entre 19h e 6h: a primeira tem 131 toques em sequência; as outras duas, um toque cada, às 19h20" legenda="Cada traço é um toque. A faixa azul é a noite, das 22h às 6h. As duas regras de baixo tocam na mesma hora; muda a pessoa, e só uma delas consegue telefonar para a família."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="116" y="40" width="244" height="196" fill="#6aaeff" fill-opacity=".10"/><text x="237.5" y="30" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">22h às 6h</text><text x="24" y="66" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">cada falha toca: 131</text><path d="M24 100H376" stroke="#33465a" stroke-width="2"/><path d="M29.1 78V100M31.6 78V100M34.2 78V100M36.7 78V100M39.2 78V100M41.8 78V100M44.3 78V100M46.9 78V100M49.4 78V100M52.0 78V100M54.5 78V100M57.0 78V100M59.6 78V100M62.1 78V100M64.7 78V100M67.2 78V100M69.8 78V100M72.3 78V100M74.8 78V100M77.4 78V100M79.9 78V100M82.5 78V100M85.0 78V100M87.5 78V100M90.1 78V100M92.6 78V100M95.2 78V100M97.7 78V100M100.2 78V100M102.8 78V100M105.3 78V100M107.9 78V100M110.4 78V100M113.0 78V100M115.5 78V100M118.0 78V100M120.6 78V100M123.1 78V100M125.7 78V100M128.2 78V100M130.8 78V100M133.3 78V100M135.8 78V100M138.4 78V100M140.9 78V100M143.5 78V100M146.0 78V100M148.5 78V100M151.1 78V100M153.6 78V100M156.2 78V100M158.7 78V100M161.2 78V100M163.8 78V100M166.3 78V100M168.9 78V100M171.4 78V100M174.0 78V100M176.5 78V100M179.0 78V100M181.6 78V100M184.1 78V100M186.7 78V100M189.2 78V100M191.8 78V100M194.3 78V100M196.8 78V100M199.4 78V100M201.9 78V100M204.5 78V100M207.0 78V100M209.5 78V100M212.1 78V100M214.6 78V100M217.2 78V100M219.7 78V100M222.2 78V100M224.8 78V100M227.3 78V100M229.9 78V100M232.4 78V100M235.0 78V100M237.5 78V100M240.0 78V100M242.6 78V100M245.1 78V100M247.7 78V100M250.2 78V100M252.8 78V100M255.3 78V100M257.8 78V100M260.4 78V100M262.9 78V100M265.5 78V100M268.0 78V100M270.5 78V100M273.1 78V100M275.6 78V100M278.2 78V100M280.7 78V100M283.2 78V100M285.8 78V100M288.3 78V100M290.9 78V100M293.4 78V100M296.0 78V100M298.5 78V100M301.0 78V100M303.6 78V100M306.1 78V100M308.7 78V100M311.2 78V100M313.8 78V100M316.3 78V100M318.8 78V100M321.4 78V100M323.9 78V100M326.5 78V100M329.0 78V100M331.5 78V100M334.1 78V100M336.6 78V100M339.2 78V100M341.7 78V100M344.2 78V100M346.8 78V100M349.3 78V100M351.9 78V100M354.4 78V100M357.0 78V100M359.5 78V100" stroke="#fb8b8b" stroke-width="1.5"/><text x="24" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">um aviso velho: 1, para Marina</text><path d="M24 162H376" stroke="#33465a" stroke-width="2"/><path d="M34.2 140V162" stroke="#facc15" stroke-width="5"/><text x="24" y="190" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">quem pode agir: 1, para Selma</text><path d="M24 224H376" stroke="#33465a" stroke-width="2"/><path d="M34.2 202V224" stroke="#34d399" stroke-width="5"/><text x="34" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">19h</text><text x="115.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">22h</text><text x="237.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">2h</text><text x="359.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">6h</text></svg>
```

A segunda regra toca uma vez, quando o aviso mais antigo completa dez minutos. É um bom alarme técnico, porque mede o que a família sente e não o que o programa tentou. Só que ele toca para Marina, às 19h20, e Marina continua sem ter o que fazer.

A terceira muda a pergunta. Em vez de "o que falhou?", ela pergunta **"quem consegue ajudar esta família agora?"**.

## Quem discordou, e o que mudou por isso
A primeira ideia de Marina era outra: guardar os avisos da noite e mandar às 6h30. Ninguém acorda, e nada se perde. Tecnicamente, estava pronta.

Selma foi contra. "Na turma da noite tem menino de 16 anos. A mãe do Caíque sai do trabalho às 22h. Se ele não chegou às 19h, ela precisa saber às 19h30, com a rua ainda cheia. Às 6h30 não é aviso, é notícia."

A frase derrubou um desenho que passava em todos os testes. O que Marina chamava de "atraso tolerável" era tolerável **para o sistema**. O combinado final tem três linhas:

1. Aviso parado há dez minutos, com a secretaria aberta: os nomes aparecem na tela do balcão, com o telefone. Quem está no turno liga e marca "avisei", e o programa não envia de novo.
2. Depois das 22h: não há chamada nova, então não há aviso novo. O que restou espera até 6h30, e ninguém é acordado.
3. O celular de Marina não toca à noite. De manhã, ela lê o resumo do que falhou.

A escolha tem um custo que os três assinaram. Entre 22h e 6h30, um defeito sério no banco fica sem ninguém. Se o disco encher à meia-noite, a escola abre sem chamada, e Lia volta ao papel por uma manhã. Otávio leu isso em voz alta e disse: "aceito". Foi a primeira vez que alguém com poder para aceitar o risco o aceitou de propósito. Antes, quem o carregava era Marina, sem saber.

## Alarme bom: o que se mediu e o que se recomenda
Tianyi Yang e colegas analisaram mais de 4 milhões de alertas de uma grande nuvem, em dois anos, e ouviram 18 pessoas de plantão. Em uma única manhã de crise, das 7h ao meio-dia, foram 2.751 alertas, vindos de 200 regras. Quase todo mundo ouvido, 94,4%, concordou que os repetidos atrapalham [@yang2022, p. 5-6]. E 77,8% disseram que o roteiro escrito para responder ao alerta ajuda pouco [@yang2022, p. 6]. É uma empresa só, e são 18 pessoas.

O livro de operação do Google recomenda que todo alerta que chama alguém peça uma ação, e que alertas da mesma causa sejam juntados até ficar perto de um por incidente [@sreplantao]. É a experiência de quem escreve, e não um experimento. A regra de Marina errava as duas: 131 toques, um incidente, nenhuma ação possível.

## O que se sabe sobre ficar de plantão
Aqui a pesquisa é mais fraca do que a certeza das pessoas, e vale dizer.

- **O sono piora, provavelmente.** Uma revisão de 2017 achou oito estudos sobre plantão em casa. O sono ficou mais curto e, na maioria, pior. Quase todos os estudos receberam nota fraca de qualidade, e nenhum separou noites com chamada de noites sem [@hall2017, p. 15 e 18 do manuscrito].
- **A evidência antiga vem de poucas profissões.** A revisão de 2004 reuniu 16 estudos, em grande parte com médicos de família, e pediu desenhos melhores [@nicol2004].
- **O que pesa pode ser a espera.** Entre 157 pessoas de várias profissões nos Países Baixos, a **quantidade** de horas e de chamadas não se ligou ao cansaço. O estresse de não saber se vai ser chamada, sim [@ziebertz2015]. Os dados são de um momento só, e quem já está cansada pode sentir mais a espera.
- **Estar disponível não é folga.** Um estudo seguiu 132 pessoas por quatro dias com obrigação de estar disponível e quatro sem. Nos dias com, o humor pela manhã foi pior, e a sensação de controlar o próprio tempo livre explicava parte disso [@dettmers2016].
- **No Brasil,** Rafael Antunes entrevistou 30 policiais de um batalhão do Paraná. Escala que muda em cima da hora e chance de acionamento transformam a folga em "tempo condicionado" [@antunes2026, resumo]. O trabalho deles é muito diferente do de Marina. O mecanismo, a semana organizada em torno de um talvez, é parecido.

Os estudos ainda não resolvem o quanto importa ser chamada. Dois deles apontam para o mesmo lugar: pesa **não saber**. Regra clara e escala previsível atacam isso. Para um serviço pequeno, isso sugere escrever quem está de plantão, até que horas e, principalmente, quando **ninguém** está.

## Três pessoas não cobrem todas as noites
Quando Otávio perguntou "e se a gente quiser 24 horas?", Marina levou uma conta. O mesmo livro do Google limita o plantão a 25% do tempo e, com duas pessoas por vez, chega a um mínimo de oito por time [@sreplantao]. A escola tem uma. Mesmo com três, cada uma passaria uma semana em cada três com o celular na mão.

**A resposta honesta para uma equipe pequena costuma ser prometer menos horas, e não dividir mais noites.** A alternativa é contratar um serviço que responda à noite, com o preço à vista.

No Brasil, há também a lei. A CLT criou o sobreaviso para ferroviários, pago a um terço do salário normal, em escalas de até 24 horas [@clt, art. 244, § 2º]. O TST estendeu a ideia: quem é escalado para esperar um chamado pelo celular, no descanso, está de sobreaviso; ter um celular da empresa, sozinho, não é suficiente [@tst428]. Contrato e categoria mudam a resposta. Isto não é orientação jurídica: leve o combinado a quem cuida de contratos **antes** da primeira noite. O modelo de uma página está em [aula:heroi].

## O aviso que pode sair duas vezes
A primeira passada avisou: se o trabalhador cair depois de enviar e antes de marcar, o aviso sai de novo. Martin Kleppmann usa exatamente o caso da mensagem de correio para mostrar que não há conserto só deste lado: o serviço de envio não participa da sua transação [@kleppmann2017, p. 361]. A demonstração e os remédios estão em [aula:outbox] e em [aula:duplaescrita].

O que esta aula acrescenta é a tela de Selma. Quando ela liga e aperta "avisei", nasce uma segunda via de aviso, e o fornecedor pode voltar no meio da ligação. A mãe do Caíque recebe a ligação e, dois minutos depois, a mensagem. As opções eram travar o envio enquanto alguém liga, com risco de a trava ficar presa e ninguém avisar, ou aceitar a repetição. Selma escolheu a repetição, e mudou o texto da mensagem: "Se a escola já ligou, é o mesmo aviso". Uma frase resolveu o que uma trava complicaria.

## Quando este conselho falha
- **Quando o "não" é punido.** As mensagens de Marina supõem um diretor que ouve. Se dizer a verdade sobre o prazo traz ameaça, registre por escrito, com data, e procure apoio e o canal que a organização tem. Técnica de conversa não corrige abuso de poder.
- **Quando a data é da lei.** Prazo legal não se negocia com quem pede. O que se negocia é o que entra nele, e cedo.
- **Quando a alternativa vira hábito.** A sessão provisória, a ligação manual e o campo antigo mantido "por um mês" acumulam. Cada um nasceu com data de fim. Alguém precisa ser cobrado por ela.
- **Quando a pesquisa é de laboratório.** Promessas de dez tabelas e convites para almoço são parentes distantes de um contrato de trabalho. Use os estudos para desconfiar da sua primeira previsão, e o histórico do seu time para decidir.

# agora
## Exercícios
::: exercicio 1. Pode repetir?
Diga se repetir o mesmo pedido muda o efeito, e o que fazer: (a) `PUT /alunas/Davi/telefone` com o número novo; (b) `POST /avisos/7/reenviar`; (c) `DELETE /sessoes/s-ivo`; (d) `POST /alunas/Davi/faltas` sem a chave.
:::

::: solucao
(a) Não muda: gravar o mesmo telefone duas vezes deixa o mesmo telefone. Cuidado com outro caso: se alguém gravou um número diferente **no meio**, a repetição atrasada apaga o novo. Idempotente não quer dizer imune à ordem. (b) Muda: a família recebe outra mensagem. Exija uma chave. (c) O efeito é o mesmo, a sessão não existe. O código pode ser 204 na primeira e 404 na segunda; a definição fala do efeito, e não da resposta. (d) Muda. Recuse sem a chave, como a aula faz.
:::

::: exercicio 2. A chave que nasce na hora errada
Um colega gera a chave **dentro** da função que envia, e essa função é chamada de novo quando a rede falha. O que o teorema diz sobre $f$? Onde a chave deveria nascer?
:::

::: solucao
Cada tentativa traz uma chave diferente. Então $d$ é o número de tentativas, e $f = f_0 + d$ conta todas. O teorema continua verdadeiro, e a promessa a Lia foi quebrada: ele garante um efeito por **chave**, e não por intenção. A chave nasce no gesto da pessoa, ao apertar o botão, e é guardada no aparelho até chegar a resposta.
:::

::: exercicio 3. Quantos enviadores
Em dia de chuva são 168 avisos, 20 segundos cada, com chamadas em 19,5 minutos. A escola quer a última espera em no máximo 5 minutos. Use o teorema para achar o mínimo de enviadores. Ele garante que esse número é suficiente?
:::

::: solucao
É preciso $\frac{168 \times 20}{60\,k} - 19{,}5 \le 5$, ou seja, $56/k \le 24{,}5$, e $k \ge 2{,}29$. São 3. O teorema dá um piso: com 2 é **impossível**, seja qual for a organização da fila. Com 3 ele não proíbe, e também não garante. Simulando com três, a pior espera é de 80 segundos, e a promessa cabe com folga.
:::

::: exercicio 4. O sentido que mudou de lugar
O campo `faltas` continua inteiro. Dê duas mudanças que o conferidor de formato aprova e que enganam o painel, além da que a aula mostrou. Escreva, para uma delas, o exemplo que Joana deveria entregar.
:::

::: solucao
Contar por **aula** em vez de por dia: quem falta a uma manhã de cinco aulas passa de 1 para 5. Zerar no começo do **bimestre** em vez de no começo do ano. Exemplo para a primeira: "com uma manhã inteira de ausência, cinco aulas no mesmo dia, espero 1". Um bom exemplo traz os dados de entrada, o número esperado e uma frase dizendo por quê.
:::

::: exercicio 5. Resposta escrita: dizer não
Rosana, coordenadora, escreve na véspera de uma visita da secretaria de educação: "Preciso que a API mande para o meu e-mail, todo dia, a lista de quem faltou, com o telefone da família e o motivo. É para hoje." O motivo pode conter informação de saúde. Responda em até 90 palavras.
:::

::: solucao
Uma resposta possível: "Rosana, a lista com motivo e telefone eu não mando por e-mail: ela fica copiada em caixas que a gente não controla, e o motivo pode falar da saúde de uma criança. Para a visita de amanhã, consigo hoje às 17h uma tela com o total de faltas por turma e por dia. Se você precisa ligar para as famílias, a secretaria já tem os contatos. Para que você vai usar a lista? Se for outra coisa, penso com você."

**Correção, de 0 a 5.** O não aparece na primeira frase, sem "infelizmente talvez" (1). O motivo é uma consequência para alguém, e não uma regra sem dono (1). Há alternativa com hora (1). Pergunta para que serve (1). Respeita quem pede: nada de aula de lei, nada de ironia (1). Dar 2, no máximo, a quem disse sim e pretende resolver o e-mail depois.
:::

::: exercicio 6. Resposta falada: a data escorregou
É dia 20. A caixa de saída levou 4 dias em vez de 2, e a chance de cumprir o dia 26 caiu para menos da metade. Grave até 60 segundos para Otávio.
:::

::: solucao
"Otávio, o dia 26 ficou improvável, e estou avisando hoje para dar tempo de escolher. Uma parte demorou o dobro. Tenho dois caminhos: automatizar só o sexto e o sétimo ano no dia 27, e o resto no dia 6 de abril; ou tudo no dia 6. Eu prefiro o primeiro, porque a secretaria descansa antes. Já falei com a Selma, e ela aguenta mais uma semana, não mais do que isso. Você me responde até segunda ao meio-dia?"

**Correção, de 0 a 5.** A notícia vem na primeira frase (1). Avisa com antecedência útil e diz que é por isso (1). Traz pelo menos dois caminhos com data, e uma preferência (1). Conta quem mais foi atingido e o limite dessa pessoa (1). Pede uma decisão com hora (1). Tire um ponto se mais de um terço do tempo for desculpa ou história da causa.
:::

::: exercicio 7. O combinado da noite
Escreva, em até dez linhas, o combinado de plantão de um time de três pessoas que cuida do sistema de marcação de consultas de uma clínica. A clínica abre das 7h às 19h.
:::

::: solucao
Um exemplo: "1. De segunda a sexta, das 6h30 às 19h30, uma pessoa por semana responde em 15 minutos: escala no mural, publicada um mês antes. 2. À noite e no fim de semana ninguém está de plantão, e a tela do sistema diz isso. 3. Toca o telefone só se a clínica não conseguir marcar **e** a pessoa puder agir. 4. Se o fornecedor caiu, a recepção usa a folha de papel, que fica na gaveta. 5. Trocar de semana é livre, com aviso no grupo. 6. Quem foi chamada fora da hora folga no dia seguinte, e o caso é revisto na mesma semana. 7. A direção aceitou o risco da noite em 3 de abril, e revê em outubro."

**Correção, de 0 a 5.** Diz quando ninguém está, e quem usa o sistema sabe (1). Cada chamada tem uma ação possível (1). Há caminho sem sistema (1). Compensação e previsibilidade escritas (1). Uma pessoa com poder aceitou o risco, com data (1).
:::

::: exercicio 8. Qualificação: a promessa herdada
Caso fictício. Você assume a API de uma rede de 12 escolas. No contrato, assinado por quem já saiu, está escrito: "disponível 24 horas, avisos em até 5 minutos". O time tem 4 pessoas. Os dados do último mês:

| Medida | Valor |
|---|---|
| avisos dentro de 5 minutos | 91% |
| avisos atrasados que eram de dia de chuva | 7 em cada 10 |
| chamadas no celular entre 22h e 6h | 34 |
| chamadas em que alguém pôde fazer algo | 3 |
| pedidos de cancelamento por causa de atraso | 0 |

**Bento**, do comercial, diz que mexer no contrato "abre a porta para o cliente ir embora". **Noemi**, do time, já avisou que não fica de plantão em abril. A diretora quer uma proposta em uma página. O que você propõe, com que números, e quem você ouve antes?
:::

::: solucao
**O que os números dizem.** De 34 chamadas noturnas, 31 não permitiam ação: 91% de ruído. Cortá-las não piora nada para as escolas e devolve noites a quatro pessoas. O atraso se concentra nos picos, o que aponta para mais enviadores, e não para mais plantão. E o zero da última linha é ambíguo. Pode ser que ninguém se importe, ou que ninguém tenha notado que tinha direito a algo.

**Uma proposta defensável.** Nesta semana, alarme só quando há ação. Em um mês, enviadores extras nos dias de chuva, com o custo escrito. No contrato, trocar "24 horas" pelo horário das escolas e "até 5 minutos" por uma meta com percentual, como 98% por mês, com o que acontece se não for cumprida. Oferecer às escolas algo em troca: a tela de contatos para quando o envio falha. Antes, ouvir Noemi, duas escolas e Bento, nessa ordem. Noemi primeiro porque a noite é dela.

**Outra, também defensável.** Manter o contrato e comprar um serviço de atendimento noturno. Custa mais, protege a venda e só faz sentido se alguma escola usa o sistema à noite. Pergunte antes de comprar.

**O que divide a banca.** Contar às escolas que a promessa vinha sendo quebrada em 9% dos avisos. Calar é arriscado: o dado existe, e o contrato também. Contar sem ter o conserto assusta. A melhor resposta conta, com data para o conserto, e consulta quem cuida de contratos antes de escrever.

**Correção, de 0 a 5.** Separa ruído de atraso, com a conta (1). A proposta muda técnica **e** contrato (1). Trata o zero como dúvida, e não como prova (1). Leva a sério o medo de Bento e o limite de Noemi, sem chamar ninguém de obstáculo (1). Diz quem decide e quem aceita o risco (1).
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Mostrar a distribuição do próprio histórico muda a data que a pessoa promete? **Método.** Peça a 30 pessoas de times de software três estimativas para tarefas reais da semana. Para metade, sorteada, mostre antes a razão entre o real e o estimado das últimas cinco tarefas dela. **Medida.** A parte das tarefas entregue até a data dita, e quantos dias de folga a pessoa pediu. **Ameaças.** Quem sabe que está sendo medido corre mais; tarefas mudam de tamanho no caminho; e trinta pessoas só mostram diferenças grandes. **Ética.** O histórico de cada uma fica com ela, e nada vai para a chefia.

# lembrar
## O que ainda está em aberto
::: aberto O que custa um "não" no trabalho?
Os estudos citados mediram convites e pedidos entre desconhecidos, ou prazos em cenas controladas [@givi2024; @whillans2022]. Não encontramos, nesta busca, um que acompanhasse recusas de pedidos técnicos em times de software e o que veio depois para quem recusou. **Como investigar:** ler, com consentimento, pedidos registrados durante seis meses, marcar aceitos, recusados e recusados com alternativa, e comparar a colaboração seguinte. **Ameaça:** quem recusa pode já ser quem tem mais poder. **O que mudaria esta aula:** ver que a alternativa não protege quem está no começo da carreira.
:::

::: aberto Espera ou chamada: o que cansa no plantão?
A revisão de 2017 pediu estudos que separassem noites com e sem chamada, com sono medido por aparelho [@hall2017, p. 18 do manuscrito]. A resposta muda o desenho. Se o problema é a chamada, reduza alarmes. Se é a espera, reduza **noites de plantão**, mesmo silenciosas.
:::

::: aberto Dá para conferir o sentido de um campo sem ninguém?
Conferidores comparam nome, tipo e obrigatoriedade. A mudança de sentido passou por todos nesta aula, e só um exemplo humano a pegou. Quanto desse trabalho uma ferramenta consegue propor, a partir do uso real do campo, é uma pergunta que vale um projeto.
:::

## Para a segunda-feira
- Procure um advérbio nas suas promessas, "rápido", "sempre", "logo", e troque por um número com condição.
- Divida o real pelo estimado das suas últimas cinco tarefas. Leve isso à próxima conversa de prazo.
- Diante de um pedido que você vai recusar, responda à necessidade: o não, a consequência, o que dá para ter e a que horas.
- Conte os alarmes do mês em que alguém pôde fazer algo. Desligue os outros.
- Escreva em uma linha quando **ninguém** está de plantão, e peça que alguém com poder para isso aceite.
