# ideia
## Uma taxa é uma função que, às vezes, não tem resposta
Na matemática da escola, uma função devolve um resultado para cada entrada. A divisão não é assim: para o denominador zero, ela não tem o que devolver. Uma função que só responde a parte das entradas se chama **função parcial**.

::: definicao Taxa de uma campanha
Sejam $i$ o número de inscrições e $v$ o número de visitas, inteiros com $0 \le i \le v$. A taxa é
$$ t(i, v) = \frac{i}{v} \quad \text{quando } v > 0. $$
Quando $v = 0$, a taxa não existe. Fora de $0 \le i \le v$, a pergunta está errada, e não a resposta.
:::

A definição separa três situações, e o projeto dá a cada uma um destino diferente:

| Situação | Exemplo | O que a função faz | O que isso diz a quem chamou |
|---|---|---|---|
| há resposta | 30 em 200 | devolve um número | use |
| ainda não há resposta | 0 em 0 | devolve `None` | espere, ou mostre "sem visitas" |
| a pergunta é impossível | 10 em 4 | provoca `ValueError` | alguém anotou errado: vá ver |

A segunda linha é um estado normal do mundo: o mural foi pendurado hoje. A terceira é um defeito nos dados. Se as duas virassem `None`, um erro de digitação passaria por campanha nova. Se as duas virassem `ValueError`, um mural recém-pendurado derrubaria o relatório inteiro. As aulas [aula:opcional] e [aula:raise] tratam de cada ferramenta. Aqui o que importa é escolher entre elas pela pergunta: **isto pode acontecer em um dia bom?**

## A taxa geral é uma média, desde que os pesos sejam as visitas
A primeira passada mostrou que tirar a média das taxas dá 10% onde a taxa geral é 6,8%. Agora dá para dizer de quanto é o engano, e para que lado, antes de fazer a conta.

A taxa geral também é uma média das taxas. A diferença está em quanto cada campanha pesa. Como $i_k = v_k\, t_k$, somar as inscrições é somar cada taxa multiplicada pelas suas visitas:
$$ T = \frac{\sum_k i_k}{\sum_k v_k} = \frac{\sum_k v_k\, t_k}{\sum_k v_k}. $$

Isso é uma **média ponderada**: cada taxa conta tanto quanto o número de visitas dela. A média comum finge que todos os pesos são iguais.

```svg alt="Duas faixas. Na média das taxas, cartaz e rádio pesam metade cada. Na taxa geral, o cartaz pesa 2 de 11 e o rádio, 9 de 11" legenda="O comprimento é o peso. Embaixo, cada campanha pesa as visitas que teve: 200 e 900 em 1.100."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">quem pesa quanto na conta</text><text x="20" y="64" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">média das taxas</text><rect x="20" y="74" width="180" height="36" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><rect x="200" y="74" width="180" height="36" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="20" y="148" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">taxa geral</text><rect x="20" y="158" width="65" height="36" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><rect x="85" y="158" width="295" height="36" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="110" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">cartaz 1/2</text><text x="290" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">rádio 1/2</text><text x="52" y="181" font-size="15" text-anchor="middle" fill="#e6edf3">2/11</text><text x="232" y="181" font-size="15" text-anchor="middle" fill="#e6edf3">rádio 9/11</text></svg>
```

::: teorema O tamanho exato do engano
Para $n$ campanhas com visitas, sejam $\bar{t}$ a média das taxas, $\bar{v}$ a média das visitas e
$$ c = \frac{1}{n} \sum_k (t_k - \bar{t})(v_k - \bar{v}). $$
Então a taxa geral é $T = \bar{t} + c / \bar{v}$.
:::

::: demonstracao
Abra o produto dentro da soma: $c = \frac{1}{n}\sum_k v_k t_k - \bar{t}\,\bar{v}$, porque os outros termos se cancelam. Logo, $\frac{1}{n}\sum_k v_k t_k = c + \bar{t}\,\bar{v}$. Divida os dois lados por $\bar{v}$, que é positivo. O lado esquerdo vira $\sum_k v_k t_k / \sum_k v_k$, que é $T$. O direito vira $c/\bar{v} + \bar{t}$.
:::

O número $c$ se chama **covariância**. Ele mede se taxa alta anda junto com muita visita. Três consequências saem da fórmula:

- As duas médias coincidem quando $c = 0$. Ter o mesmo número de visitas em todas as campanhas é um caso. Ter a mesma taxa em todas é outro.
- Se as campanhas grandes têm taxa **baixa**, $c$ é negativo, e a média das taxas **exagera**.
- Se as grandes têm taxa **alta**, a média das taxas **esconde** parte do resultado.

O programa confere a igualdade com frações exatas, sem arredondamento. O `assert` do meio é o teorema.

```python rodar
from fractions import Fraction as F


def comparar(campanhas: list[tuple[int, int]]) -> None:
    n = len(campanhas)
    taxas = [F(i, v) for i, v in campanhas]
    visitas = [F(v) for _, v in campanhas]
    media = sum(taxas) / n
    media_v = sum(visitas) / n
    geral = F(sum([i for i, _ in campanhas])) / sum(visitas)
    cov = sum([(t - media) * (v - media_v) for t, v in zip(taxas, visitas)]) / n
    assert geral - media == cov / media_v
    print(
        f"média {float(media):.1%}",
        f"geral {float(geral):.1%}",
        f"diferença {float(cov / media_v):+.1%}",
    )


comparar([(30, 200), (45, 900)])
comparar([(30, 200), (10, 200)])
comparar([(10, 200), (135, 900)])
```

As três listas têm a mesma média das taxas, 10%. As taxas gerais são 6,8%, 10% e 13,2%. Quem recebe só os 10% não tem como saber em qual dos três mundos está.

## Guarde o par, e não a taxa pronta
Repare no que o último parágrafo provou sem alarde: **não existe função que receba as taxas e devolva a taxa geral**. Não falta esperteza. Falta informação.

```python rodar
def taxa(i: int, v: int) -> float:
    return i / v


janeiro = [(30, 200), (45, 900)]
fevereiro = [(30, 200), (10, 200)]
for mes in [janeiro, fevereiro]:
    taxas = [taxa(i, v) for i, v in mes]
    total_i = sum([i for i, _ in mes])
    total_v = sum([v for _, v in mes])
    print(taxas, "->", f"{taxa(total_i, total_v):.1%}")
```

A entrada é a mesma lista, `[0.15, 0.05]`, e as respostas certas são duas. Uma função devolve sempre o mesmo resultado para a mesma entrada, então nenhuma acerta os dois meses.

A saída é de projeto. Guarde o par (inscrições, visitas) e calcule a taxa na hora de mostrar. Pares se juntam somando posição a posição, em qualquer ordem e em quantas etapas você quiser. Cartaz com rádio e depois mural dá o mesmo que rádio com mural e depois cartaz. Taxas prontas não se juntam. Essa é a razão técnica de `relatorio` receber pares. Ela volta em escala muito maior quando cada computador soma um pedaço dos dados.

## Este projeto tem gente dentro
O Instituto Maré Clara é fictício, e as quatro pessoas também. Você vai trabalhar ao lado de uma delas.

| Quem | O que faz | O que quer desta semana | O que teme |
|---|---|---|---|
| **Nara** | começou a programar há pouco; escreveu `taxa_geral` | que o relatório funcione | parecer que não serve para a função |
| **Ivone** | voluntária, cuida das contas há anos | número que ela possa assinar | ser ignorada de novo |
| **Wallace** | coordena a divulgação | um número para o conselho, na quinta-feira | voltar atrás no que já anunciou |
| **Rui** | conseguiu o espaço no rádio | que o rádio continue | ver o trabalho dele cortado por uma tabela |

Na segunda-feira, o programa de Nara mostrou 10%. Wallace gostou e pôs "10% de quem nos visita se inscreve" no boletim. Na terça, Ivone escreveu no grupo, na frente de todos:

"Esse 10% está errado. 75 em 1.100 não dá 10 em lugar nenhum. Quem fez isso conferiu?"

Leia de novo com calma. Há **duas** mensagens ali. A primeira é um presente: a conta certa, com os dois números, pronta para virar teste. A segunda, "quem fez isso conferiu?", fala da pessoa. As duas chegam juntas, e quem está começando costuma ouvir a segunda mais alto.

Todos ali têm motivo. Ivone já viu número errado virar prestação de contas, e quem assina é ela. Wallace não mentiu: confiou no programa. Rui, que ainda não falou nada, percebeu que o rádio aparece com 5% e que ninguém disse que ele trouxe 45 das 75 pessoas. Nenhum deles é o vilão da semana.

::: definicao Crítica do trabalho e crítica da pessoa
**Crítica do trabalho** é uma afirmação que se confere sem saber quem fez: "esta função devolve 0,10 para estes dados, e o certo é 75/1100". **Crítica da pessoa** é uma afirmação sobre quem fez: "você não confere". A primeira se responde com uma conta. A segunda, quando precisa de resposta, pede outra conversa, em outro lugar.
:::

Como escrever uma boa crítica é assunto de [aula:sbi], e a conversa difícil está em [aula:feedbackdificil]. Esta aula fica na outra cadeira: a de quem **recebe** a crítica, e a de quem descobre, sem que ninguém peça, que errou.

# imagine
## O pênalti acerta na régua e esconde quem escolheu a conta
A comparação entre Dandara e Lia acerta em duas coisas: total e taxa respondem a perguntas diferentes, e poucos chutes dizem pouco. Ela engana em três.

- No treino, alguém viu cada chute. Na página do instituto, ninguém viu as visitas: um programa contou, e ele conta também a equipe que abriu a página para testar.
- As duas cobraram do mesmo lugar. Quem leu o cartaz na porta da escola e quem ouviu o rádio no ônibus são públicos diferentes.
- Nenhuma jogadora perde o emprego se a taxa dela for a menor da tabela. Rui pode perder o espaço no rádio.

A terceira diferença é a que mais faz falta em aula de programação. Uma tabela de taxas parece neutra, e ela distribui dinheiro, elogio e culpa. Quem escreve a função escolhe quem aparece em cima. Isso não é motivo para mudar o resultado. É motivo para mostrar o par inteiro, 45 em 900, ao lado dos 5%.

# preveja
## Quem errou prevê um tombo maior do que o que vem
Antes de responder a Ivone, Nara ficou vinte minutos com a mensagem aberta. Na cabeça dela, todo mundo já tinha decidido que ela não serve. É uma previsão, e previsões desse tipo foram medidas.

Adam Fetterman e Kai Sassenberg pediram a 281 cientistas que imaginassem uma cena: um resultado publicado não se repete quando outro grupo refaz o estudo. Para uma parte, o resultado era deles. Para outra, de um colega. Em uma escala de 1 a 5, em que o maior é pior, quem se imaginou no lugar de quem errou esperou um dano de 2,87. Quem julgava um colega deu 2,24 [@fetterman2015, tabela 2]. A distância é a parte da vergonha que só existe do lado de dentro.

O mesmo estudo comparou admitir e insistir. Entre os que julgavam um colega, o dano médio foi 2,09 para quem admitiu e 2,38 para quem disse que ainda acreditava no próprio resultado [@fetterman2015, tabela 3].

Dois cuidados. São cenas imaginadas, e não carreiras acompanhadas. E são cientistas, pessoas treinadas para dizer que valorizam a correção. Uma equipe pode reagir pior. O que o número autoriza é modesto: **a sua primeira estimativa do tombo costuma vir inflada**, então não decida nada nos primeiros vinte minutos.

## A mesma confiança que abre a porta também a fecha
Parece óbvio que gente segura recebe melhor uma crítica. Um estudo ouviu 134 pessoas em 17 grupos de conversa, em oito programas de formação em saúde: estudantes, residentes e profissionais. O achado foi um paradoxo. Confiança, experiência e medo de parecer que não sabe apareceram **dos dois lados**: ora ajudavam a pessoa a ouvir, ora a protegiam de ouvir [@eva2011].

Duas falas resumem os extremos. Uma pessoa em formação contou que, quem já se sente ruim, não diz a ninguém que errou, e por isso não recebe ajuda. Um médico experiente contou que, com os anos, admitir que não sabe pesa menos [@eva2011].

O estudo também anotou o que fazia a crítica entrar: acreditar que quem fala **viu o trabalho** e que fala **para ajudar**. Quem não tinha visto era descontado. E muita gente dizia querer retorno quando queria, na verdade, ser tranquilizada [@eva2011]. São relatos em grupo, sem medida do que cada um fez depois. Servem para reconhecer o que acontece em você, e não para prever o que vai acontecer.

Faça o teste em Ivone. Ela viu o trabalho? Viu: trouxe os números. Fala para ajudar? O tom deixa dúvida, a conta não. Um jeito honesto de decidir é pesar a parte que se confere.

## Quem revisa espera achar defeitos, e acha outra coisa
Outra previsão comum é a de que ler o código dos outros serve para caçar erro. Alberto Bacchelli e Christian Bird compararam a expectativa com o que acontece, em equipes da Microsoft. Achar defeito era o motivo mais citado: era o primeiro para 44% dos gerentes [@bacchelli2013, p. 5 do arquivo]. Depois eles classificaram 570 comentários reais. Só 14% tratavam de defeito. A categoria mais frequente, com 29%, era melhoria do código: legibilidade, prática, sobra a retirar [@bacchelli2013, p. 7 do arquivo].

Para quem recebe, isso muda a leitura. Um comentário no seu código quase nunca é um veredito. Na maior parte das vezes, alguém está tentando entender, ou propondo outro jeito. A mensagem de Ivone pertence aos 14%, e justamente por isso vale muito.

## O teste não conhece a resposta certa: alguém a pôs lá
A última previsão é técnica. "Se eu tivesse escrito testes, isso não teria acontecido." Talvez sim, talvez não. O teste compara o que a função devolve com um valor esperado, e quem escreve o esperado é uma pessoa. Se Nara tivesse calculado o esperado com a mesma ideia errada, o teste passaria, verde e errado.

A pesquisa chama isso de **problema do oráculo**: dada uma entrada, como distinguir o comportamento correto do incorreto? Um levantamento da área conclui que, quando nenhum método automático é adequado, a fonte final volta a ser gente, com o que ela sabe das expectativas e do assunto [@barr2015]. No Maré Clara, o oráculo se chama Ivone. Ela sabia que 75 em 1.100 não chega perto de 10% antes de existir programa.

Daí uma conclusão que junta os dois eixos desta aula: **afastar quem critica é apagar um oráculo**. Fica mais agradável, e nenhum teste avisa que você perdeu alguma coisa.

# rodar
## A semana inteira cabe em quatro linhas de tela
Antes das pessoas, os números. O programa refaz as três versões da taxa geral que o Maré Clara viu em três dias.

```python rodar
def geral(c: dict[str, tuple[int, int]]) -> float:
    inscricoes = sum([i for i, _ in c.values()])
    visitas = sum([v for _, v in c.values()])
    return inscricoes / visitas


def sem_testes(c: dict[str, tuple[int, int]], testes: dict[str, int]) -> dict:
    return {nome: (i, v - testes.get(nome, 0)) for nome, (i, v) in c.items()}


bruto = {"cartaz": (30, 200), "rádio": (45, 900)}
taxas = [i / v for i, v in bruto.values()]
print(f"segunda: {sum(taxas) / len(taxas):.1%}")
print(f"terça:   {geral(bruto):.1%}")
limpo = sem_testes(bruto, {"rádio": 300})
print(f"quarta:  {geral(limpo):.1%}")
print(f"rádio:   {45 / 900:.1%} -> {45 / 600:.1%}")
```

**Segunda, 10,0%.** É a média das taxas. Está errada, e Wallace a publicou no boletim.

**Terça, 6,8%.** Ivone reclama às nove. Nara leva vinte minutos para respirar e meia hora para consertar. É a taxa geral de verdade, para os dados que ela tinha.

**Quarta, 9,4%.** Ninguém reclamou de nada. Nara abre o registro de visitas para outro assunto e vê o mesmo endereço 300 vezes, em um sábado: era a própria equipe do rádio, testando a página antes de o programa ir ao ar. Aquelas 300 visitas nunca foram de público. Sem elas, o rádio tem 45 em 600, 7,5%, e o geral vai a 75 em 800.

Este segundo erro é dela. Ela sabia dos testes e não descontou. Ninguém percebeu. O conselho se reúne amanhã.

```svg alt="Três barras: segunda 10,0%, feita com a média das taxas; terça 6,8%, depois do aviso de Ivone; quarta 9,4%, depois do aviso de Nara" legenda="A barra tracejada é a conta com método errado. Ela está perto da última por acaso. Entre as duas primeiras, alguém de fora avisou; entre as duas últimas, quem errou avisou."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M20 190H380" stroke="#33465a" stroke-width="2"/><rect x="36" y="60" width="68" height="130" rx="6" fill="#fb8b8b" fill-opacity=".25" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="70" y="52.0" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">10,0%</text><text x="70" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">segunda</text><text x="70" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">programa</text><text x="70" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">média das taxas</text><rect x="166" y="102" width="68" height="88" rx="6" fill="#facc15" fill-opacity=".25" stroke="#facc15" stroke-width="3"/><text x="200" y="93.60000000000001" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">6,8%</text><text x="200" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">terça</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">Ivone avisa</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">soma os totais</text><rect x="296" y="68" width="68" height="122" rx="6" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3"/><text x="330" y="59.8" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">9,4%</text><text x="330" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">quarta</text><text x="330" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">Nara avisa</text><text x="330" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">tira 300 testes</text></svg>
```

Repare na ironia: o número errado de segunda, 10%, está mais perto de 9,4% do que o número "consertado" de terça. Dois erros se compensaram em parte. **Chegar perto não prova que a conta está certa.** Uma pessoa apressada diria "viu, eu tinha razão". A conta de segunda continua errada, e na próxima campanha os erros podem se somar.

## O que Nara pesou na quarta à tarde
Há pelo menos três saídas, e nenhuma é absurda.

| Saída | O que ela protege | O que ela custa |
|---|---|---|
| **Avisar todos hoje**, com o número novo | quem vai decidir amanhã com o dado; a palavra de Nara na próxima vez | ela passa por "a que errou duas vezes na mesma semana"; Wallace troca o número pela segunda vez |
| **Avisar Wallace e Ivone em particular**, e levar ao conselho o número certo com uma nota | a tranquilidade de Nara; o tempo da reunião | Rui não fica sabendo que o rádio foi prejudicado, e ele tem direito a isso |
| **Consertar em silêncio** e explicar se perguntarem | o dia de hoje | quem comparar terça com quinta vai achar que o número foi arrumado para agradar |

A terceira é a mais tentadora porque o número novo é **melhor** para todos. Por isso mesmo ela é a mais perigosa: uma correção que favorece quem a faz, e que ninguém anunciou, parece manipulação mesmo quando é honesta.

Nara escolheu a primeira, com uma etapa antes: ligou para Wallace e para Rui dez minutos antes de escrever no grupo. Eles seriam os mais atingidos, e ninguém gosta de saber por mensagem coletiva o que muda no próprio trabalho. A melhor saída também teve custo. Wallace ficou irritado, e estava no direito dele. A reunião de quinta perdeu um quarto de hora com a taxa, e o assunto da sala nova ficou para o mês seguinte.

Não há garantia de que esse caminho sempre termine bem. O que a pesquisa diz sobre ele, e o que ela não diz, vem na próxima parte.

## O cartaz ganhou mesmo? Quanto a taxa balança
Com 15% contra 5%, Rui tem razão em perguntar se é sorte. Uma taxa medida em poucas visitas balança muito. Uma faixa de valores plausíveis ajuda a ver quanto.

::: definicao Intervalo de Wilson
Para $i$ inscrições em $v$ visitas, $p = i/v$ e $z = 1{,}96$, a faixa vai de $C - R$ a $C + R$, com
$$ C = \frac{p + \frac{z^2}{2v}}{1 + \frac{z^2}{v}}, \qquad R = \frac{z}{1 + \frac{z^2}{v}} \sqrt{\frac{p(1-p)}{v} + \frac{z^2}{4v^2}}. $$
Ela junta as taxas reais que o resultado observado não desmente, em um teste com 5% de erro. O manual de estatística do NIST, instituto de medidas dos Estados Unidos, registra quem a recomenda e lembra uma vantagem sobre a conta mais conhecida: o limite de baixo nunca fica negativo [@nist2026].
:::

```python rodar
from math import comb, sqrt


def faixa(i: int, v: int, z: float = 1.96) -> tuple:
    p = i / v
    baixo = 1 + z * z / v
    centro = p + z * z / (2 * v)
    raio = z * sqrt(p * (1 - p) / v + z * z / (4 * v * v))
    return (centro - raio) / baixo, (centro + raio) / baixo


casos = {"cartaz": (30, 200), "rádio": (45, 900), "folheto": (1, 2)}
for nome, (i, v) in casos.items():
    a, b = faixa(i, v)
    print(f"{nome:8} {i / v:6.1%}  de {a:.1%} a {b:.1%}")


def chance_de(k: int, n: int, p: float) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


sorte = 1 - chance_de(0, 20, 0.05) - chance_de(1, 20, 0.05)
print(f"20 visitas, taxa real 5%: {sorte:.0%} de chance")
print("de mostrar 10% ou mais")
```

As faixas do cartaz e do rádio não se tocam: a sorte de amostra pequena explica mal uma diferença desse tamanho. Com o rádio corrigido, 45 em 600, a faixa dele vai de 5,7% a 9,9%, e continua abaixo da do cartaz. A ordem fica. O que muda é o tamanho da distância, e isso interessa a Rui.

O folheto, com 1 em 2, tem uma faixa de 9,5% a 90,5%. Isso quase não é informação. E a última linha mostra o risco de premiar os pequenos: um lugar com 20 visitas e taxa real de 5% mostra 10% ou mais em cerca de uma vez a cada quatro, por sorte. Em uma tabela com muitos lugares pequenos, o topo tende a ser ocupado por eles, e o fundo também.

A faixa responde a uma pergunta só: a do acaso. Ela supõe que cada visita é uma pessoa nova, que decide sem combinar com as outras. As 300 visitas da equipe quebravam justamente isso, e nenhuma fórmula avisou. E ela não diz **por que** o cartaz tem taxa maior. Para isso, seria preciso um experimento planejado, como a primeira passada lembra. As armadilhas de comparar grupos misturados estão em [aula:lermetrica].

# linhas
## A mensagem de Ivone, separada em quatro pedaços
Quem recebe uma crítica dura faz melhor negócio lendo como quem lê uma mensagem de erro: de trás para a frente, à procura do dado.

| Pedaço | O que é | Dá para conferir? | O que fazer com ele |
|---|---|---|---|
| "75 em 1.100" | os dados que ela usou | sim | comparar com os seus |
| "não dá 10" | a afirmação | sim | refazer a conta à mão |
| "esse 10% está errado" | a conclusão | sim, depois dos dois acima | aceitar ou contestar com número |
| "quem fez isso conferiu?" | uma pergunta sobre a pessoa | só você sabe | responder em uma frase, sem defesa |

A resposta que Nara mandou, quarenta minutos depois:

"Ivone, você está certa. A função tirou a média das taxas, e o certo é dividir o total: 75 em 1.100, 6,8%. Eu conferi que o programa rodava e não conferi a conta. Já consertei e pus o seu exemplo como teste, com o seu nome no comentário. Wallace, o boletim saiu com 10%: o texto corrigido está logo abaixo, se quiser usar."

Ela diz quem está certo antes de explicar. Responde à pergunta incômoda com um fato, "não conferi a conta", sem adjetivo sobre si mesma. Mostra o conserto. E cuida de quem ficou com o problema na mão, que é Wallace. Note também o que falta: "desculpa, sou péssima nisso", que obriga os outros a consolar, e "mas ninguém me avisou que era para somar", que começa outra briga.

## Da crítica ao teste, em quatro passos
A crítica de Ivone tem a forma exata de um teste: entrada conhecida, resultado esperado. Transformá-la em teste é o melhor agradecimento, porque a partir dali o programa lembra dela para sempre.

1. **Anotar antes de responder.** Copie o dado e a afirmação para fora da conversa. A frase que dói fica onde está.
2. **Fazer falhar.** Escreva o teste com a conta à mão, `75 / 1100`, e rode contra o código **atual**. Ele precisa falhar. Se passar, a crítica fala de outra coisa, e você acaba de descobrir isso sem discutir com ninguém.
3. **Consertar e ver passar.** Só mude o necessário.
4. **Mostrar os dois.** "Este teste falhava ontem e passa hoje" encerra o assunto melhor do que "agora está certo, confia".

O passo 2 protege os dois lados. Se Ivone tiver razão, o teste vermelho mostra isso sem que Nara precise se declarar culpada. Se Ivone estiver enganada, o teste verde mostra isso sem que Nara precise dizer que ela não entendeu. A máquina não fica ofendida, e o assunto volta a ser a conta. É o ciclo de [aula:tdd] usado como conversa.

O esperado tem de vir de fora do código. Escreva `75 / 1100`, ou melhor ainda, a conta que Ivone fez no papel. Nunca copie o que o programa mostrou.

## O aviso do próprio erro, peça por peça
Na quarta, ninguém tinha reclamado. Este foi o texto de Nara no grupo, depois das duas ligações:

"**A taxa geral que passei ontem, 6,8%, está errada. A certa é 9,4%.** Contei 300 visitas de teste do dia 14, feitas por nós, como se fossem de público. O rádio sobe de 5% para 7,5%. A ordem não muda: cartaz, depois rádio. O número de ontem foi para o rascunho do conselho e para mais nenhum lugar, até onde sei. Já corrigi o cálculo, e agora o relatório desconta o que estiver na lista de testes. Falta uma coisa: não sei se houve teste também na página do cartaz. Confirmo até as 18h. Quem usou os 6,8% em outro lugar, me avise, por favor."

| Peça | No texto | Se faltar |
|---|---|---|
| o certo e o errado, na primeira frase | 6,8% e 9,4% | cada um termina de ler com um número diferente |
| a causa, em uma frase | contei as visitas de teste | parece que o número mudou sozinho |
| quem é atingido | o rádio | Rui descobre pela tabela |
| o que **não** muda | a ordem | as pessoas refazem decisões à toa |
| por onde o número errado andou | rascunho do conselho | ele volta daqui a um mês |
| o que mudou no processo | a lista de testes | vai acontecer de novo |
| o que ainda não se sabe, com hora | a página do cartaz, 18h | a terceira correção vira escândalo |

A última linha é a mais difícil de escrever e a que mais compra confiança. Quem corrige na pressa tende a garantir que "agora está tudo certo". Nara não sabia, e disse que não sabia. Para corrigir número que já circulou longe, com registro e data, veja [aula:corrigirfonte] e [aula:posmortemdado].

## O que se sabe sobre contar antes
A pesquisa tem três peças que apontam para o mesmo lado. Nenhuma trata de iniciantes em programação, e a ponte é da aula.

**Nos tribunais simulados**, contar o próprio ponto fraco antes que o outro lado conte tem até nome, algo como "roubar o trovão". Em experimentos com júri simulado, a revelação antecipada diminuiu o estrago. Ela funcionou mesmo quando a pessoa **não** tentou diminuir a importância do fato, e pareceu agir porque os jurados mudaram o sentido que davam à informação [@dolnik2003].

**Na ciência**, uma equipe seguiu os artigos anteriores de autores que tiveram um trabalho retirado. Quando o erro foi apontado por outros, os trabalhos antigos perderam em média 6,9% das citações por ano. Quando os próprios autores avisaram, não apareceu perda que a estatística enxergasse [@lu2013]. O artigo errado caiu nos dois casos. Avisar não salva o que estava errado. Salva o resto.

**Em cinco experimentos com 2.420 pessoas**, cientistas que admitiram estar errados foram vistos como mais confiáveis do que os que se recusaram ou não comentaram [@evans2025].

E há quem tenha ouvido os que passaram por isso. Mohammad Hosseini e colegas entrevistaram 14 cientistas que pediram para corrigir ou retirar um artigo por engano honesto. Quase todos contaram noites ruins e medo pela carreira. Todos relataram depois que o medo não se confirmou, e alguns receberam elogios [@hosseini2017, p. 12 e 13 do arquivo]. Um deles resumiu o motivo de avisar em uma frase que vale para o relatório de Nara: é melhor contar do que ser descoberto [@hosseini2017, tabela 1].

```svg alt="Comparação: quando outra pessoa apontou o erro, os trabalhos anteriores perderam 6,9% das citações por ano; quando os autores avisaram, não houve perda detectada" legenda="A barra vai para a esquerda quando se perde. Números de Lu e colegas, 2013. O desenho mostra uma associação: quem avisa pode diferir em outras coisas de quem não avisa."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M200 80V122M200 164V204" stroke="#33465a" stroke-width="2"/><text x="200" y="30" font-size="16" text-anchor="middle" fill="#a9b7c6">trabalhos anteriores: citações por ano</text><text x="20" y="72" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">outra pessoa apontou o erro</text><rect x="62" y="84" width="138" height="34" rx="5" fill="#fb8b8b" fill-opacity=".3" stroke="#fb8b8b" stroke-width="3"/><text x="212" y="107" font-size="20" text-anchor="start" fill="#fb8b8b" font-weight="700">−6,9%</text><text x="20" y="154" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">os próprios autores avisaram</text><circle cx="200" cy="184" r="9" fill="#34d399"/><text x="218" y="189" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">sem perda detectada</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">o artigo errado caiu nos dois casos</text></svg>
```

## Um degrau acima
Quem é **principal** leria a mesma semana e perguntaria pelo sistema: por que um número sai do computador de uma pessoa para o boletim sem outra conferir? A resposta dela seria uma regra curta, como "número público tem dois nomes embaixo: quem calculou e quem conferiu", e o convite para Ivone ser o segundo nome, em vez de ser a pessoa que reclama depois.

Quem é **diretora** olharia para a primeira reação da sala. Se Nara for punida pela mensagem de quarta, a organização aprende em um dia que o jeito certo é consertar em silêncio. Ela agradeceria o aviso em público, antes de discutir o número, e assumiria com o conselho a parte que é dela: ter publicado um dado sem conferência.

# quebre
## Dois testes verdes, e a conta continua errada
A primeira passada pegou a média das taxas com um teste que tinha a resposta pronta. E quando ninguém sabe a resposta? Ainda dá para testar **relações**: o que precisa acontecer com o resultado quando a entrada muda de um jeito conhecido. O nome técnico é teste metamórfico, uma das saídas que o levantamento sobre oráculos descreve [@barr2015].

Três relações que a taxa geral tem de respeitar:

- **fica entre** a menor e a maior taxa;
- **dobrar tudo**, inscrições e visitas, não muda o resultado;
- **repartir** uma campanha em duas metades iguais não muda o resultado.

```python rodar
Lista = list[tuple[int, int]]


def media_das_taxas(c: Lista) -> float:
    return sum([i / v for i, v in c]) / len(c)


def taxa_geral(c: Lista) -> float:
    return sum([i for i, _ in c]) / sum([v for _, v in c])


def igual(a: float, b: float) -> bool:
    return abs(a - b) < 1e-12


def fica_entre(f) -> bool:
    c = [(30, 200), (45, 900)]
    return 45 / 900 <= f(c) <= 30 / 200


def dobrar_tudo(f) -> bool:
    return igual(f([(30, 200), (45, 900)]), f([(60, 400), (90, 1800)]))


def repartir(f) -> bool:
    inteira = [(30, 200), (45, 900)]
    partida = [(15, 100), (15, 100), (45, 900)]
    return igual(f(inteira), f(partida))


for regra in [fica_entre, dobrar_tudo, repartir]:
    print(f"{regra.__name__:12}", "média:", regra(media_das_taxas), "| geral:", regra(taxa_geral))
```

As duas primeiras são verdadeiras e inúteis contra este defeito: a média das taxas também as respeita. A terceira o derruba. Se o cartaz de 200 visitas virar dois cartazes de 100, o mundo não mudou, e a média das taxas pula de 10% para 11,7%, porque o cartaz passou a votar duas vezes.

::: teorema Só os totais importam
Se uma campanha $(i, v)$ é trocada por $(i', v')$ e $(i'', v'')$ com $i' + i'' = i$ e $v' + v'' = v$, a taxa geral não muda. A média das taxas pode mudar.
:::

::: demonstracao
A taxa geral só usa $\sum i$ e $\sum v$, e a troca preserva as duas somas. Para a média, um contraexemplo resolve, e o programa acima traz um: $(0{,}15 + 0{,}15 + 0{,}05)/3 \approx 0{,}117$, e não $0{,}10$.
:::

A lição vai além desta função. **Um teste que passa só informa se ele tinha chance de falhar.** Antes de confiar em um teste, rode-o contra a versão errada de propósito. Se ele continuar verde, você escreveu um enfeite. Ferramentas que sorteiam centenas de entradas e conferem propriedades existem desde o fim dos anos 1990, e o artigo que apresentou a mais influente já avisava de armadilhas no uso [@claessen2000]. Sortear mais casos não conserta uma propriedade fraca.

## O `assert` que protege pode ser desligado
O projeto usa `assert` nos testes e `raise` na porta de entrada, e a escolha não é de gosto. O manual da linguagem diz que um `assert` equivale a perguntar antes se a variável interna `__debug__` é verdadeira, e que ela é falsa quando se pede otimização com a opção `-O` [@pyassert]. Nesse modo, nenhum `assert` roda.

Em um teste, tudo bem: ninguém roda testes assim. Na entrada de `taxa`, seria um buraco: com `assert inscricoes <= visitas`, o programa que recusava 10 em 4 passaria a responder 250%. Regra que protege dado de verdade usa `if` e `raise`.

## A mesma conta, com um país no lugar do cartaz
Trocar o peso de uma média já mexeu com um debate mundial. Em 2010, dois economistas publicaram que países com dívida pública acima de 90% do produto encolhiam, em média, 0,1% ao ano. Em 2013, três pesquisadores de outra universidade receberam deles a planilha de trabalho e refizeram a conta: 2,2% de crescimento [@herndon2013].

Uma das causas era uma fórmula que deixava cinco países de fora. Outra era o peso: a conta tirava a média de cada país e depois a média das médias. Um país com 19 anos na faixa valia tanto quanto outro com um único ano, e esse ano era de queda de 7,6% [@herndon2013, p. 6 a 8 da versão de trabalho]. É o cartaz e o rádio, em outra escala. A aula [aula:planilha] mede quanto cada causa pesou.

Aqui interessa também o lado humano. Os críticos registraram no artigo a gentileza do envio. Sem esse gesto de quem ia ser criticado, seria muito mais difícil achar o erro. E uma parte continua em discussão legítima: dar o mesmo peso a cada país pode ser defendido, para que um só, com muitos anos, não domine a média. O que não se defende é fazer isso **sem dizer**. Em uma frase: erro de fórmula se conserta; escolha de peso se declara.

## O que esses estudos não garantem
A parte anterior animou. Agora a outra metade.

- **Só ouvimos quem avisou.** Os 14 entrevistados são pessoas que já tinham decidido contar e aceitaram falar. Os próprios autores dizem que o grupo se escolheu sozinho e que não dá para generalizar. Dos 35 convidados, 19 nem responderam [@hosseini2017, p. 5 e 14 do arquivo]. Quem avisou e se deu mal pode estar entre eles.
- **Avisar era o plano; perder o artigo, não.** Só 3 dos 14 queriam ou aceitavam a retirada desde o começo. Os outros pediram uma correção, e a revista decidiu mais [@hosseini2017, p. 5 do arquivo]. Quem avisa perde parte do controle sobre o que vem depois.
- **O cargo muda o preço.** Os três entrevistados com mais carreira e nome contaram uma conversa cordial com as revistas. Os outros, respostas curtas e demoradas [@hosseini2017, p. 12 do arquivo]. Uma pessoa recém-chegada, com contrato curto, corre um risco que a diretora não corre, e um conselho que esconde isso é injusto.
- **Contar antes, como truque, falha.** No júri simulado, a vantagem sumiu quando o outro lado avisou aos jurados que aquilo era uma tática [@dolnik2003]. O efeito depende de não ser um efeito calculado. Avise porque a decisão de alguém depende do número.
- **O mensageiro paga um pouco.** Em onze experimentos, as pessoas gostaram menos de quem trazia má notícia, mesmo sem culpa nenhuma. O desgosto diminuiu quando ficava claro que a pessoa queria o bem de quem ouvia [@john2019]. Wallace irritado não quer dizer que Nara errou ao avisar.
- **Pedir crítica não é receita de desempenho.** Uma metanálise sobre quem procura retorno encontrou ligação pequena com o desempenho [@anseel2013]. Vale pedir para achar o erro cedo, e não porque isso promove alguém.

## Quando a crítica está errada, ou vem para ferir
Receber bem não é concordar. Se a conta de Ivone estivesse errada, a resposta teria a mesma forma: "refiz com os seus números e cheguei a 6,8%; onde a sua conta difere?". A pergunta final é sincera, porque às vezes os dois partiram de dados diferentes, e isso é uma descoberta.

E há limite. Uma pergunta ríspida em um dia ruim se resolve com "me chama antes, da próxima vez, que eu resolvo mais rápido". Humilhação repetida, apelido, ameaça ou comentário sobre quem você é não são crítica de trabalho, e não cabe a você aguentar para provar que sabe ouvir. Guarde as mensagens com data e procure o canal que a organização tem para isso. A aula [aula:assedio] explica os caminhos.

O aviso público também tem exceção. Se o seu erro expôs dado pessoal, senha ou uma falha de segurança, **não** escreva os detalhes no grupo: avise na hora, em particular, quem cuida de segurança ou de privacidade, e siga a orientação. Rapidez continua valendo. O que muda é o endereço.

# agora
## Exercícios
::: exercicio 1. Número, espera ou recusa
Diga o destino de cada par (inscrições, visitas) na função `taxa`, e o que a equipe deve fazer: (0, 40); (0, 0); (12, 11); (7, 7).
:::

::: solucao
(0, 40) devolve 0,0: houve público e ninguém se inscreveu, e isso merece conversa. (0, 0) devolve `None`: espere. (12, 11) provoca `ValueError`. Uma causa possível é a pessoa que se inscreveu por telefone sem abrir a página; então o erro está na definição da taxa, e não na digitação. (7, 7) devolve 1,0: é permitido, e com sete visitas quase não informa. Quem respondeu "erro" para (7, 7) confundiu raro com impossível.
:::

::: exercicio 2. Para que lado a média engana
Sem calcular a taxa geral, diga se a média das taxas exagera, esconde ou acerta: (a) taxas 20% e 4%, com 50 e 5.000 visitas; (b) taxas 20% e 4%, com 5.000 e 50; (c) taxas 8% e 8%, com 3 e 900. Depois confira (a).
:::

::: solucao
(a) A campanha grande tem taxa baixa, a covariância é negativa, a média exagera: diz 12%, e a taxa geral é $(10 + 200)/5050 \approx 4{,}2\%$. (b) É o contrário: esconde. (c) Taxas iguais, covariância zero: acerta, e o tamanho não importa.
:::

::: exercicio 3. A taxa geral nunca sai da faixa
Prove que a taxa geral fica entre a menor e a maior taxa. Depois explique por que um teste com essa propriedade não pegou o defeito de Nara.
:::

::: solucao
Seja $m$ a menor taxa e $M$ a maior. Para toda campanha, $m\, v_k \le i_k \le M\, v_k$, porque $i_k = t_k v_k$ e $v_k > 0$. Some as desigualdades: $m \sum v_k \le \sum i_k \le M \sum v_k$. Divida por $\sum v_k > 0$. O teste não pega o defeito porque a média comum também é uma média ponderada, com pesos iguais, e o mesmo argumento vale para ela. A propriedade é verdadeira para as duas contas, então não separa uma da outra.
:::

::: exercicio 4. Resposta escrita: a crítica ríspida
Você mostrou o relatório `sem visitas no fim`. Um colega escreve no grupo, com oito pessoas lendo: "Pra que mostrar campanha sem visita? Só confunde. Parece que ninguém pensou em quem vai ler." Escreva a sua resposta em até 80 palavras. Você acha que ele tem razão em parte.
:::

::: solucao
Uma resposta possível: "Faz sentido, a tabela tem de servir a quem lê. Deixei as sem visita no fim porque o mural acabou de ser posto, e sumir com ele faria parecer que foi esquecido. Posso separar em uma linha só, 'ainda sem visitas: mural', em vez de misturar com as taxas. Isso resolve a confusão que você viu, ou é outra coisa?"

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| separa conteúdo e tom | responde ao tom | ignora o tom, sem usar o conteúdo | usa o que há de certo e deixa o tom de lado |
| concorda com precisão | "tá bom, tiro" ou "não tem nada de errado" | concorda ou discorda em geral | diz com que parte concorda e por quê |
| dá o motivo do que fez | não dá | dá como defesa | dá como informação, em uma frase |
| propõe algo verificável | não | promessa vaga | mudança concreta |
| devolve a palavra | encerra | "ok?" | pergunta que o outro pode responder com um exemplo |

De 8 a 10, a conversa melhora. Zero em qualquer das duas primeiras linhas pede reescrita, mesmo com soma alta.
:::

::: exercicio 5. Resposta falada: avisar antes
Às 16h você percebe que a função que entregou ontem trata "visitas" e "visitantes" como a mesma coisa. A taxa de uma campanha está inflada, e você ainda não sabe quanto. A pessoa que usa o número apresenta às 17h30. Grave um áudio de até 60 segundos para ela.
:::

::: solucao
Uma versão que funciona: "Oi, Wallace. Não use a taxa do folheto hoje. Eu misturei visitas com visitantes, e ela está maior do que devia; ainda não sei quanto. As outras três eu conferi agora e estão certas. Às 17h te mando o número, ou te digo que não deu tempo. Se precisar falar antes, diga que o folheto está em conferência. O erro foi meu, na função."

Critérios: a primeira frase diz **o que fazer**, e não como você se sente; separa o que está certo do que não está; diz a incerteza sem inventar tamanho; dá uma hora e o que acontece se ela falhar; oferece uma frase pronta para usar diante dos outros; assume em poucas palavras. Perde pontos quem começa por "então, aconteceu uma coisa chata", quem gasta mais de um terço do tempo em desculpas e quem espera ter o número final para ligar.
:::

::: exercicio 6. Qualificação: a sala Jequitibá
Caso fictício. Um cinema de bairro recebe verba da prefeitura se tiver "ocupação média das sessões" de 40% ou mais. Amara fez o relatório e informou 50%. A verba foi renovada. Três semanas depois, ela refaz a conta para o painel da porta e não chega ao mesmo número.

| Sessões | Quantas | Lugares em cada | Pessoas |
|---|---|---|---|
| dias de semana, pagas | 14 | 100 | 400 |
| dias de semana, gratuitas para escolas | 6 | 100 | 480, sem ingresso vendido |
| fim de semana | 4 | 100 | 320 |

O sistema só conhece ingresso vendido. Amara tinha calculado 20% nos dias de semana e 80% no fim de semana, e tirado a média. **Zuleica**, da programação, diz que as escolas são o motivo de o cinema existir, e que duas pessoas perdem o trabalho sem a verba. **Davi**, das finanças, lembra que há auditoria em três meses e sugere "deixar quieto, porque o número pode até estar certo". A diretora, que assinou, não sabe de nada. O que Amara faz, com que números e em que ordem?
:::

::: solucao
**Os números.** Há pelo menos quatro contas, e três têm defesa.

| Conta | Resultado |
|---|---|
| média de 20% e 80%, a que foi informada | 50% |
| ingressos vendidos sobre todos os lugares: 720 em 2.400 | 30% |
| só sessões pagas: 720 em 1.800 | 40% |
| todas as pessoas sentadas: 1.200 em 2.400 | 50% |

A primeira é indefensável como método, porque dá a 4 sessões o peso de 20. As outras três respondem a perguntas diferentes: quanto se vende, quanto rende a sessão paga, quanta gente ocupa a sala. A última chega aos mesmos 50% por outro caminho, e é aí que mora a armadilha: o número informado **pode** estar certo por acaso, com um método errado e um critério que ninguém declarou.

**A decisão.** Qualquer resposta boa tem estes pontos: (1) a diretora sabe hoje, antes de qualquer conta final, porque é ela quem assinou; (2) a definição de "ocupação" não é escolhida por quem ganha com ela: pergunta-se à prefeitura, por escrito, mostrando as três contas; (3) a lista das sessões de escolas é reunida como prova, porque hoje o sistema não a tem; (4) o relatório corrigido sai pelo canal oficial, e quem entende do contrato é consultado antes. Isso não é orientação jurídica: verba pública tem regra própria, e a pessoa habilitada precisa entrar.

**Respostas defensáveis que diferem.** Avisar a prefeitura no mesmo dia, sem números fechados, ou em três dias, com as três contas e a prova. A primeira ganha em franqueza e arrisca suspender a verba por um engano que talvez não mude nada. A segunda ganha em clareza e arrisca parecer demora. As duas servem, se a data estiver escrita e a diretora concordar.

**O que perde pontos.** Levar só a conta que dá 50%, com a frase "o número estava certo". Tratar Davi como desonesto: ele teme pela auditoria, e avisar antes dela é a melhor defesa que ele tem. Tratar Zuleica como sentimental: ela trouxe o dado que muda a conta. Amara chamar a si de culpada em cada parágrafo, porque o assunto vira ela.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Em turmas de programação, a pessoa que erra prevê uma reação pior do que a que os colegas teriam? **Método.** Escreva seis cenas curtas de erro em código, três avisadas pela própria pessoa e três descobertas por outra. Sorteie quem lê "foi você" e quem lê "foi um colega". Peça uma nota de 1 a 5 para competência, confiança e vontade de trabalhar junto. **Tamanho.** Com 60 pessoas por grupo, só diferenças de tamanho médio aparecem com segurança; diga isso antes de coletar. **Ameaças.** Cena imaginada não é cena vivida; quem aceita participar pode ser quem já fala bem de erro; e colegas de turma avaliam para agradar a quem pergunta. **Ética.** Nada de nomes nem de erros reais da turma, e a participação não vale nota.

# lembrar
## O que ainda está em aberto
::: aberto Admitir ajuda quando a decisão é de verdade?
Quase tudo o que se mediu usa cenas imaginadas, júri simulado ou cientistas. Falta seguir pessoas em início de carreira, em equipes comuns, com salário em jogo. **Como investigar:** acompanhar, com consentimento, correções registradas em projetos por um ano, comparando as avisadas pela autora e as achadas por outra pessoa. **Dado:** quem revisou, quem recebeu a tarefa seguinte, quem saiu. **Ameaça:** quem avisa pode ser quem já se sente seguro, e aí a segurança explica as duas coisas. **O que mudaria esta aula:** ver que quem está no começo paga mais por avisar, mesmo com chefias que dizem o contrário.
:::

::: aberto Quantos erros ninguém conta?
Em uma pesquisa anônima com 316 cientistas, 44% disseram ter perdido a confiança em pelo menos um achado próprio. Em 17% dos casos relatados isso era público. O motivo mais citado para não contar foi não ter certeza suficiente, 68% [@rohrer2021]. A amostra se escolheu sozinha, e a taxa real é desconhecida. Em equipes de software, não encontramos nesta busca uma medida equivalente. O motivo dos 68% sugere um remédio barato: aceitar o aviso com dúvida, "acho que errei, confirmo às 18h", em vez de só o aviso com prova.
:::

::: aberto De onde vem a resposta esperada
O problema do oráculo não tem solução geral: relações, especificações e versões antigas ajudam, e no fim resta o julgamento de alguém [@barr2015]. Uma pergunta prática está à espera de quem a estude com iniciantes: escrever o esperado **com a pessoa que usa o número**, no papel, acha mais defeitos do que escrever sozinha? Mendonça mostrou, com estudantes de Campina Grande, que conversar com um "cliente" até fechar entradas e saídas ajuda a documentar o que o programa deve fazer [@mendonca2010, resumo]. A aula [aula:projeto4] conta esse estudo.
:::

## Para a segunda-feira
- Antes de mostrar uma taxa, mostre o par: 45 em 900.
- Antes de confiar em um teste, veja-o falhar uma vez.
- Diante de uma crítica dura, copie o dado, refaça a conta e só então responda.
- Ao achar um erro seu, avise com quatro coisas: o certo, quem é atingido, o que não muda e quando você volta com o resto.
- Diante do aviso de outra pessoa, agradeça **antes** de perguntar como aconteceu. É nesse segundo que se decide se haverá um próximo aviso.
