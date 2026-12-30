# ideia
## A nota é uma estimativa com quatro lugares para errar
"O assistente acerta 87%." A frase parece um fato sobre o assistente. Ela é um fato sobre uma lista de casos, e o assistente é só uma das peças.

Escreva o que você gostaria de saber. Seja $U$ o conjunto de tudo o que as pessoas vão perguntar, cada pergunta com a frequência em que aparece. Seja $y(x)$ a resposta certa para a pergunta $x$ e $f(x)$ a do assistente. O que interessa é

$$ S = \Pr_{x \sim U}\left[ f(x) \text{ equivale a } y(x) \right] $$

Ninguém calcula $S$, porque $U$ ainda não aconteceu. O conjunto de avaliação troca cada peça por algo que cabe em um arquivo.

::: definicao Conjunto de avaliação
É uma lista de casos $x_1, \dots, x_n$, cada um com uma resposta de referência $r_i$ escrita ou aceita por alguém, mais uma regra que decide se a resposta do sistema equivale a $r_i$. A nota é a fração de casos em que a regra diz "sim".
:::

A troca abre quatro lugares para errar:

- **escolha:** os casos não se parecem com o uso;
- **quantidade:** eles se parecem, mas são poucos;
- **régua:** $r_i$ não é a resposta certa, ou a regra compara mal;
- **independência:** o sistema, ou quem o ajustou, já viu os casos.

```svg alt="Quatro faixas: escolha, quantidade, régua e visto antes, cada uma com uma pergunta e uma cura" legenda="Leia uma faixa por vez: o erro, a pergunta que o revela e o que o cura. Só a segunda melhora com mais casos do mesmo tipo."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Do uso até a nota, quatro lugares para errar</text><rect x="12" y="36" width="376" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="60" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">escolha</text><text x="130" y="60" font-size="15" fill="#e6edf3" text-anchor="start">os casos parecem o uso?</text><text x="130" y="82" font-size="15" fill="#a9b7c6" text-anchor="start">cura: olhar o uso</text><rect x="12" y="102" width="376" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="126" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">quantidade</text><text x="130" y="126" font-size="15" fill="#e6edf3" text-anchor="start">são muitos o bastante?</text><text x="130" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">cura: mais casos</text><rect x="12" y="168" width="376" height="58" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="26" y="192" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">régua</text><text x="130" y="192" font-size="15" fill="#e6edf3" text-anchor="start">a resposta está certa?</text><text x="130" y="214" font-size="15" fill="#a9b7c6" text-anchor="start">cura: revisar rótulos</text><rect x="12" y="234" width="376" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="258" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">visto antes</text><text x="130" y="258" font-size="15" fill="#e6edf3" text-anchor="start">alguém já conhecia?</text><text x="130" y="280" font-size="15" fill="#a9b7c6" text-anchor="start">cura: guardar uma parte</text><text x="200" y="318" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Mais casos só curam o segundo</text></svg>
```

Mais casos só curam o segundo. Se a lista esqueceu as multas, dez mil casos a mais sobre horário deixam o esquecimento mais convincente. É a primeira pergunta a fazer diante de uma nota ruim, e também de uma nota boa: em qual dos quatro lugares ela pode estar errada?

## "Golden" é uma promessa que alguém assinou
O nome sugere ouro: algo que não se discute. A área que mais usou listas assim aprendeu a discutir cedo.

Na busca de documentos, as coleções de teste têm perguntas, textos e a opinião de uma pessoa sobre quais textos servem. Já se sabia que duas pessoas marcam textos diferentes. Ellen Voorhees, do instituto de padrões dos Estados Unidos, perguntou o que isso estragava. Refez a classificação dos sistemas com conjuntos diferentes de julgamentos. A ordem quase não mudou, apesar das diferenças grandes entre eles [@voorhees2000]. O resultado é tranquilizador e estreito: vale para **comparar** sistemas de busca. Não diz que a nota de cada um estava certa.

Vinte e um anos depois, Curtis Northcutt, Anish Athalye e Jonas Mueller procuraram rótulos errados em dez dos conjuntos de teste mais usados em imagem, texto e som. Estimaram pelo menos 3,3% de erro em média, e 6% na validação do ImageNet [@northcutt2021, p. 1]. E a ordem dos modelos? Tirando os erros do ImageNet, quase igual [@northcutt2021, p. 6]. Mas, quando olharam só para os casos que tinham rótulo errado, o modelo que era o primeiro de 34 caiu para o 29º, e o último virou o primeiro [@northcutt2021, p. 7].

As duas pesquisas parecem se contradizer. A parte "Veja rodar" mostra, com uma conta, em que condição cada uma tem razão.

## Quem escreve a resposta certa entra na resposta
A palavra "certa" esconde uma pessoa. Conforme quem ela é, o conjunto mede outra coisa:

| quem escreve | o que sabe bem | o que tende a faltar |
|---|---|---|
| quem fez o prompt | o que o sistema deveria fazer | o que nunca lhe ocorreu |
| especialista | a consequência do erro | a forma como as pessoas perguntam |
| quem atende | a pergunta como ela chega | o risco raro, que viu uma vez |
| quem usa o serviço | o que precisava | o nome oficial das coisas |
| quem vende o sistema | onde ele vai bem | o motivo para procurar onde vai mal |
| outro modelo | muitos casos em pouco tempo | os erros que os dois têm em comum |

A última linha é o assunto de [aula:juiz]. As outras têm pesquisa.

Mor Geva, Yoav Goldberg e Jonathan Berant examinaram três conjuntos em que poucas pessoas escreveram a maioria dos exemplos. Os modelos melhoravam quando recebiam a identificação de quem escreveu, e muitas vezes iam pior com exemplos de pessoas novas [@geva2019, p. 1]. O modelo aprendia o jeito da autora, além da tarefa. Três anos depois, um grupo de que Geva fez parte empurrou a causa um passo para trás: em 14 conjuntos, os padrões já estavam nos **exemplos da instrução**, e quem escrevia os copiava [@parmar2022, p. 1]. O título pede para não culpar quem anotou. A folha com três modelos de pergunta, distribuída com boa intenção, produz cem variações das três.

Há também a pessoa que rotula sem saber que está rotulando. No Distrito Federal, a cidadã escolhe em qual de dois sistemas registra o pedido, e essa escolha é o rótulo inicial. Servidores conferem depois e podem reclassificar [@campos2026, p. 2]. Um conjunto montado antes da conferência mede se a máquina imita a dúvida de quem pede. Montado depois, mede se ela imita o servidor. São dois sistemas diferentes, e o arquivo tem o mesmo nome.

## Três vizinhos com que ele é confundido
- **O conjunto de validação e o de teste**, em [aula:treinoteste], vêm em geral do mesmo monte de dados do treino. O conjunto de avaliação costuma ser escrito à parte, de propósito, com casos que o monte não tinha.
- **O teste de software** responde passou ou não passou. A avaliação dá um grau, e alguém precisa escrever o corte: [aula:avalnaoteste].
- **O benchmark público** compara modelos em uma tarefa geral. Inioluwa Deborah Raji e colegas o comparam a um museu que diz ter "tudo no mundo inteiro" dentro de um prédio [@raji2021, p. 1]. Ele ajuda a montar uma lista curta de candidatos. Não conhece os seus pedidos.

# imagine
## O goleiro sabe para onde foi a bola
A imagem do goleiro acerta no ponto principal: treinar um canto só dá uma nota que o jogo não confirma. Ela esconde duas coisas.

No futebol, a bola entrou ou não entrou, e o estádio inteiro viu. No conjunto de avaliação, alguém precisa dizer se foi gol. Às vezes duas pessoas competentes olham o mesmo lance e discordam. A maior parte desta aula trata desse árbitro.

E o goleiro quer ser testado de verdade, porque o jogo vem no domingo e a derrota é dele. Em uma empresa, quem monta o treino, quem recebe o elogio pela nota e quem sofre com o erro podem ser três pessoas. Quando são, a nota de nove em dez pode ser boa para duas delas.

# preveja
## "O conjunto novo vai confirmar a nota"
Uma nota de 95% no conjunto antigo. Você escreve outro, com o mesmo cuidado, pelas mesmas regras. Que nota espera?

Benjamin Recht e colegas fizeram isso com dois conjuntos famosos de imagens, seguindo de perto a receita original. As notas caíram de 3 a 15 pontos em um e de 11 a 14 no outro [@recht2019, p. 1]. A suspeita natural era de que, após anos de uso, os modelos tivessem decorado o teste. A evidência apontou para outro lado: a ordem dos modelos se manteve, e a queda veio de as imagens novas serem um pouco mais difíceis.

O "um pouco" merece atenção. Cada imagem candidata tinha sido mostrada a várias pessoas, e a equipe sabia que fração delas aceitou o rótulo. Montou então três conjuntos com o mesmo procedimento, mudando só essa fração. Com as imagens de maior acordo, a nota subia cerca de 2 pontos sobre a original. Com as de acordo parecido com o original, caía cerca de 12 [@recht2019, p. 9-10]. **Catorze pontos de diferença, com os mesmos modelos, saíram da escolha de quais casos entram.** E os três conjuntos estavam corretos.

Guarde esse número. Ele volta quando a conversa for sobre quem ganha com a escolha.

## "Se as especialistas concordaram, está certo"
Três juristas franceses leram 1.015 pares de trecho de sentença e artigo do código civil, para dizer se o tribunal tinha aplicado o artigo sem citá-lo. As duas primeiras pessoas concordaram em 66,6% dos casos, com kappa de 0,33. Uma disse "sim" em 50% dos pares, e a outra, em 67% [@floro2026, p. 4]. Eram especialistas de verdade, com formação na área. Uma lia com mais rigor.

Quem prevê "então os 66% estão garantidos" erra também. Duas pessoas que se enganam do mesmo jeito concordam. Ron Artstein e Massimo Poesio, em um levantamento da área, tratam o acordo como condição para confiar em um rótulo, e não como prova de que ele é correto [@artstein2008, p. 557].

O caso brasileiro abaixo mostra o tamanho do problema. A coleção CDJUR-BR marcou nomes, provas e normas em documentos da Justiça. Cada documento passou por duas pessoas, e uma terceira revisou os de menor acordo [@mauricio2023, p. 7-8]. Então a equipe rodou os primeiros programas treinados com a coleção e viu que eles encontravam normas que **ninguém** tinha marcado. A revisão acrescentou 4.338 [@mauricio2023, p. 8]. Nenhuma medida de acordo teria apontado essas faltas, porque as duas pessoas concordaram em não ver.

## "Vai passar de 80% para 83%, e aí decidimos"
Evan Miller fez a conta de quantos casos são necessários para perceber uma diferença de 3 pontos entre dois modelos, com condições que ele chama de razoáveis: cerca de mil casos independentes [@miller2024, p. 9-10]. Com cinquenta, a diferença de 3 pontos é um caso e meio. A equipe que discute esse resultado em reunião discute o sorteio.

# rodar
## A média esconde a linha que decide
A cena desta aula é fictícia, com números inventados. A Roda Gira conserta brinquedos de 140 parquinhos: balanço, gangorra, escorregador. As famílias mandam mensagens, e um modelo escolhe a fila. São quatro: dúvida, limpeza, conserto e **risco**, quando alguém pode se machucar hoje. Lia responde pelo projeto e montou um conjunto de 150 mensagens.

```python rodar
from math import sqrt

uso = {"dúvida": 48, "limpeza": 30, "conserto": 17, "risco": 5}
casos = {
    "dúvida": (78, 82),
    "limpeza": (36, 40),
    "conserto": (11, 16),
    "risco": (5, 12),
}


def wilson(certos, n, z=1.96):
    p = certos / n
    base = 1 + z * z / n
    meio = (p + z * z / (2 * n)) / base
    folga = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / base
    return 100 * (meio - folga), 100 * (meio + folga)


bruta = sum(c for c, n in casos.values()) / 150
pesada = sum(uso[a] * c / n for a, (c, n) in casos.items())
print(f"nota do conjunto: {100 * bruta:.1f}%")
print(f"nota com o peso do uso: {pesada:.1f}%")
for assunto, (certos, n) in casos.items():
    baixo, alto = wilson(certos, n)
    print(f"{assunto:9}{certos:3}/{n:<3}", end="")
    print(f"{100 * certos / n:4.0f}%  de {baixo:.0f}% a {alto:.0f}%")
```

O resultado tem duas lições. A primeira contraria o que muita gente espera: dar a cada assunto o peso do uso mudou a nota em 0,3 ponto. O conjunto de Lia já se parecia com o uso.

A segunda está na última linha. O modelo achou 5 dos 12 casos de risco. O risco é 5% do uso, e por isso a média mal o percebe: se os sete perdidos fossem acertos, a nota ponderada subiria só 2,9 pontos. A média responde "quantas mensagens vão para a fila certa?". A pergunta de quem mora ao lado do parquinho é outra.

```svg alt="Quatro intervalos: dúvida de 88% a 98%, limpeza de 77% a 96%, conserto de 44% a 86%, risco de 19% a 68%, com a meta em 90%" legenda="O ponto é o que se viu; a barra, o que ainda é plausível. Onde a barra cruza a linha da meta, faltam casos. Conserto e risco ficam inteiros abaixo dela."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Conserto e risco já reprovam</text><path d="M347.5 44V214" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="347.5" y="234" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">meta 90%</text><path d="M100 44V214" stroke="#2a3139" stroke-width="1.5"/><text x="100" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><path d="M237.5 44V214" stroke="#2a3139" stroke-width="1.5"/><text x="237.5" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="16" y="71" font-size="15" fill="#e6edf3" text-anchor="start">dúvida</text><path d="M342 66H369.5M342 58v16M369.5 58v16" stroke="#34d399" stroke-width="4" fill="none"/><circle cx="361.525" cy="66" r="7" fill="#34d399"/><text x="16" y="111" font-size="15" fill="#e6edf3" text-anchor="start">limpeza</text><path d="M311.75 106H364M311.75 98v16M364 98v16" stroke="#34d399" stroke-width="4" fill="none"/><circle cx="347.5" cy="106" r="7" fill="#34d399"/><text x="16" y="151" font-size="15" fill="#e6edf3" text-anchor="start">conserto</text><path d="M221 146H336.5M221 138v16M336.5 138v16" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="289.062" cy="146" r="7" fill="#6aaeff"/><text x="16" y="191" font-size="15" fill="#e6edf3" text-anchor="start">risco</text><path d="M152.25 186H287M152.25 178v16M287 178v16" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="214.675" cy="186" r="7" fill="#fb8b8b"/></svg>
```

A faixa ao lado de cada nota é o **intervalo de Wilson**, demonstrado em [aula:confusao]. Leia-a assim: com 12 casos, um modelo que acerta 20% dos riscos e outro que acerta 65% poderiam ter dado este resultado. É muito largo. E já decide, porque a meta escrita antes era de 90% em cada fila, e a faixa inteira fica abaixo dela. A do conserto também. **Um conjunto pequeno consegue reprovar. Aprovar exige muito mais casos.** Com 12 acertos em 12, a faixa iria de 76% a 100%, e Lia ainda não poderia prometer 90%.

Escreva as metas antes de rodar. Depois de ver "87%", qualquer pessoa honesta encontra motivos para a meta ter sido 85%.

## Onde colocar os próximos cem casos
Suponha que o objetivo seja a média ponderada mais precisa. A conta tem resposta.

::: teorema Divisão que deixa a média mais precisa
Com peso $W_h$ e acerto $p_h$ no assunto $h$, e um total fixo de $n$ casos sorteados dentro de cada assunto, a variância da nota ponderada é mínima quando $n_h$ é proporcional a $W_h \sqrt{p_h(1-p_h)}$.
:::
::: demonstracao
Escreva $a_h = W_h\sqrt{p_h(1-p_h)}$. A variância da nota ponderada é $\sum_h a_h^2/n_h$. Pela desigualdade de Cauchy e Schwarz,
$$ \Big(\sum_h a_h\Big)^2 = \Big(\sum_h \frac{a_h}{\sqrt{n_h}}\sqrt{n_h}\Big)^2 \le \Big(\sum_h \frac{a_h^2}{n_h}\Big)\Big(\sum_h n_h\Big) $$
Logo a variância nunca é menor que $(\sum_h a_h)^2/n$. A igualdade vale quando $a_h/\sqrt{n_h}$ é proporcional a $\sqrt{n_h}$, isto é, quando $n_h$ é proporcional a $a_h$.
:::

Com os números de Lia, os cem casos se dividiriam em 35 de dúvida, 30 de limpeza, 27 de conserto e 8 de risco. A matemática está certa e responde à pergunta errada. O assunto que pode ferir alguém recebe oito casos **porque é raro**.

A decisão da Roda Gira depende da linha do risco, e não da média. Então essa linha recebe a maior parte dos casos novos, e a média é refeita com os pesos do uso. Separe as duas funções: **a quantidade segue a decisão; o peso segue o uso**. É a generalização da regra "no mínimo 2 por assunto", do desafio da primeira passada.

## Quando o rótulo errado muda o vencedor
Lia compara dois modelos, A e B, em mil mensagens. A pergunta agora é só "risco ou não?". Em oitenta delas, o rótulo do conjunto está errado. No primeiro cenário, os erros de rótulo caem ao acaso. No segundo, vêm todos de um hábito: quem rotulou marcava "não" sempre que a mensagem dizia "range", e o modelo B aprendeu com mensagens rotuladas pela mesma pessoa.

```python rodar
# (mensagens, rótulo certo?, acertos de A, acertos de B)
espalhado = [(920, True, 846, 828), (80, False, 74, 72)]
habito = [(920, True, 860, 890), (80, False, 60, 10)]


def notas(grupos):
    verdade, medida = [0, 0], [0, 0]
    for n, rotulo_certo, *acertos in grupos:
        for i, a in enumerate(acertos):
            verdade[i] += a
            medida[i] += a if rotulo_certo else n - a
    return verdade, medida


for nome, grupos in [
    ("espalhado", espalhado),
    ("hábito", habito),
]:
    verdade, medida = notas(grupos)
    print(f"erro de rótulo {nome}:")
    print(f"  acertos de verdade: A {verdade[0]}, B {verdade[1]}")
    print(f"  nota no conjunto:   A {medida[0]}, B {medida[1]}")
```

A verdade é igual nos dois cenários: A acerta 920, e B, 900. No primeiro, o conjunto dá notas menores e mantém a ordem. No segundo, B vence por 8 pontos **porque repete o erro da régua**.

::: teorema Erro de rótulo espalhado encolhe a diferença e preserva a ordem
Em uma pergunta de sim ou não, suponha que cada rótulo esteja trocado com chance $e < 1/2$, sem relação com os acertos do sistema. Um sistema com acerto verdadeiro $a$ terá nota esperada $a(1-2e) + e$.
:::
::: demonstracao
O sistema concorda com o rótulo em dois casos: os dois estão certos, com chance $a(1-e)$, ou os dois estão errados, com chance $(1-a)e$. Em uma pergunta de sim ou não, dois errados dão a mesma resposta. A soma é $a - ae + e - ae = a(1-2e) + e$. Como $1 - 2e > 0$, quem tem $a$ maior tem nota maior. A diferença entre dois sistemas fica multiplicada por $1-2e$.
:::

Duas consequências. Com $e = 8\%$, um sistema perfeito teria nota esperada de 92%: **passar desse teto com folga é sinal de alerta**, e não de excelência. E, como a diferença encolhe para 84% do tamanho, distinguir dois sistemas exige cerca de $1/0{,}84^2 \approx 1{,}4$ vez mais casos.

Agora as duas pesquisas da primeira parte cabem na mesma figura. Onde os erros de quem julga não têm relação com os sistemas, a ordem resiste, como Voorhees observou. Onde o sistema aprendeu os mesmos hábitos do rótulo, ela pode virar, e essa é uma das explicações que Northcutt e colegas propõem para a inversão que encontraram [@northcutt2021, p. 7]. A ligação entre as duas é desta aula. O teste prático é perguntar de onde vieram os rótulos do treino. Se vieram da mesma equipe, da mesma folha ou do mesmo modelo que rotulou o conjunto, você está no segundo cenário.

## Vinte versões iguais, e uma parece melhor
A equipe escreveu vinte versões do prompt e escolheu a de maior nota. Suponha que as vinte sejam **igualmente boas**, com 80% de acerto. Que nota a vencedora mostra? O programa faz a conta exata, sem sorteio.

```python rodar
from math import comb


def melhor_de(k, n, p=0.8):
    """Média da maior nota entre k versões iguais, em n casos."""
    acumulada, soma = 0.0, 0.0
    for certos in range(n):
        acumulada += comb(n, certos) * p**certos * (1 - p) ** (n - certos)
        soma += 1 - acumulada**k
    return 100 * soma / n


print("versões   50 casos   400 casos")
for k in (1, 5, 20, 100):
    curto, longo = melhor_de(k, 50), melhor_de(k, 400)
    print(f"{k:7}{curto:10.1f}%{longo:10.1f}%")
```

Com 50 casos, a melhor de vinte aparece, em média, com 89,9%. Ninguém mentiu, e ninguém melhorou nada. Quem escolhe pelo máximo escolhe também a sorte.

```svg alt="Duas linhas que sobem com o número de versões: com 50 casos chegam a 93%, com 400 casos a 85%, e o valor real é 80%" legenda="Todas as versões acertam 80%. A distância até a linha tracejada é sorte escolhida. Siga a linha vermelha e veja quanto custa ter poucos casos."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Versões iguais, nota da vencedora</text><path d="M50 192H380" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><text x="378" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">valor real: 80%</text><path d="M80 192L165 128L250 93L335 64" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="80" cy="192" r="6" fill="#fb8b8b"/><circle cx="165" cy="128" r="6" fill="#fb8b8b"/><circle cx="250" cy="93" r="6" fill="#fb8b8b"/><circle cx="335" cy="64" r="6" fill="#fb8b8b"/><text x="343" y="50" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">50 casos</text><path d="M80 192L165 169L250 155L335 143" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="80" cy="192" r="6" fill="#6aaeff"/><circle cx="165" cy="169" r="6" fill="#6aaeff"/><circle cx="250" cy="155" r="6" fill="#6aaeff"/><circle cx="335" cy="143" r="6" fill="#6aaeff"/><text x="343" y="129" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">400 casos</text><text x="80" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="165" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><text x="250" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">20</text><text x="335" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">100</text><text x="208" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">quantas versões foram testadas</text><text x="157" y="116" font-size="15" fill="#fb8b8b" text-anchor="end">86%</text><text x="242" y="81" font-size="15" fill="#fb8b8b" text-anchor="end">90%</text></svg>
```

A regra que limita o estrago é curta.

::: teorema Quanto a maior nota pode enganar
Fixe $k$ versões antes de ver o conjunto de $n$ casos sorteados. Com chance de pelo menos $1-\delta$, as $k$ notas ficam **todas** a menos de $\sqrt{\ln(2k/\delta)/(2n)}$ do acerto verdadeiro.
:::
::: demonstracao
Para uma versão, a desigualdade de Hoeffding diz que a chance de a nota se afastar mais de $t$ do valor verdadeiro é de no máximo $2e^{-2nt^2}$. A chance de alguma das $k$ se afastar é no máximo a soma, $2ke^{-2nt^2}$. Iguale a $\delta$ e resolva: $t = \sqrt{\ln(2k/\delta)/(2n)}$.
:::

O número de versões entra dentro de um logaritmo, e o de casos, fora. Por isso cem versões com 400 casos enganam menos que cinco com 50. Falta uma condição que a prática quebra: "antes de ver". Se a versão 7 nasceu de olhar os erros da 6, as versões dependem do conjunto. Suponha que a cada rodada a equipe só ouça "passou" ou "não passou". Depois de $t$ rodadas há no máximo $2^t$ histórias possíveis, e a conta vale com $k$ igual ao total de versões em todas elas. Cada resposta pode custar tanto quanto **dobrar** o número de versões. É o argumento de comprimento de descrição de Cynthia Dwork e colegas, que propõem um mecanismo para reusar o mesmo conjunto com garantia [@dwork2015, p. 1]. Avrim Blum e Moritz Hardt seguem outro caminho: só publicar a nota nova quando ela supera a anterior com folga [@blum2015, p. 1].

::: debate O reúso estraga mesmo?
Rebecca Roelofs e colegas foram olhar. Em mais de cem competições, compararam a nota pública, vista a cada tentativa, com a de um conjunto usado uma vez, no fim. Acharam pouca evidência de sobreajuste relevante [@roelofs2019, p. 1]. A teoria descreve o pior caso, e o levantamento ficou com competições de pelo menos mil envios [@roelofs2019, p. 3].

O achado não absolve um conjunto de 50 mensagens. Aquelas competições costumam ter conjuntos grandes e rótulos escondidos. Em uma equipe pequena, quem ajusta o prompt lê os casos errados um a um. A tabela acima mostra que, com 50 casos, a escolha pelo máximo já distorce sem má-fé e sem sobreajuste inteligente.
:::

# linhas
## Sete decisões antes do primeiro caso
O programa da primeira passada conta casos por assunto. Antes dessa conta, alguém decidiu sete coisas. Escreva-as em uma página, porque cada uma muda a nota.

1. **Que decisão a nota apoia.** "Escolher entre dois modelos" e "ligar sem pessoa na fila de risco" pedem conjuntos diferentes.
2. **De onde vem o uso.** Mensagens de um mês, com o período e o canal. Quem não tem celular ou desistiu de escrever não está ali.
3. **Que erros são caros.** Do mais caro ao mais barato, aprovados por quem é dono do serviço.
4. **O que é um caso.** Uma mensagem, uma conversa ou uma família? Dez mensagens da mesma conversa não são dez informações.
5. **Quem escreve a resposta, com que guia.**
6. **O que acontece quando duas pessoas discordam.**
7. **Quando o conjunto vence**, e quem pode vê-lo.

A quarta decisão tem um preço que se calcula. Miller mostrou, em avaliações reais com perguntas agrupadas em torno do mesmo texto, que ignorar o grupo deixou a margem de erro até três vezes menor do que deveria [@miller2024, p. 4]. Se cada conversa rende $m$ mensagens com correlação $\rho$ entre os acertos, a variância cresce por $1 + (m-1)\rho$. Com $m = 10$ e $\rho = 0{,}5$, o fator é 5,5. As 150 mensagens valem por 27.

## A ficha de um caso, preenchida
| campo | exemplo da Roda Gira | para que serve |
|---|---|---|
| mensagem | "A corrente do balanço está com um elo aberto" | sem nome, telefone nem endereço |
| resposta | fila de risco | o que se espera |
| também aceita | nenhuma | evita punir uma resposta boa |
| motivo | item 2 do guia: peça aberta ou solta | permite discordar do motivo, e não da pessoa |
| assunto e perigo | corrente, alto | a nota por linha |
| origem | mensagem real de maio, reescrita | distingue uso de imaginação |
| quem respondeu | mecânica, atendimento; acordo | mostra quem não foi ouvido |
| vence em | novembro, ou se o guia mudar | impede resposta velha |

O campo que mais falta é "também aceita". Em texto livre, a pergunta "atrasei, e agora?" tem muitas respostas boas. Se a regra de comparação só conhece uma, ela mede semelhança com a autora do caso.

O campo "motivo" é o mais útil em uma reunião. Sem ele, a discordância é entre Ivone e Davi. Com ele, é sobre o item 2.

## Casos que mexem em uma coisa só
Uma lista tirada do uso traz o que já aconteceu. Faltam os casos que explicam **por que** o modelo erra. Marco Tulio Ribeiro e colegas propõem escrevê-los em três tipos: o que o sistema precisa saber no mínimo; o que muda no texto sem mudar a resposta; e o que muda na direção esperada [@ribeiro2020, p. 2]. Um sistema comercial de análise de sentimento, já muito testado, revelou defeitos novos assim. Em outro estudo do artigo, quem usou o método achou quase três vezes mais falhas [@ribeiro2020, p. 2].

Para a Roda Gira:

- **mínimo:** "o balanço caiu com uma criança em cima" vai para risco;
- **não deve mudar:** a mesma mensagem com erro de digitação, sem pontuação, com "bom dia" antes ou em espanhol;
- **deve mudar:** "a gangorra range" ganha "e o parafuso está solto". A fila tem de subir.

Esses casos não entram na média de uso. São uma lista à parte, com nota própria. Misturados, eles mudam o significado de "87%" sem que ninguém perceba.

## Primeiro confira a régua
Uma nota ruim desperta vontade de trocar o modelo. Na prática da autora, a primeira suspeita recai sobre a régua, e a verificação cabe em uma tarde:

1. Leia **todos** os casos em que o sistema e o rótulo discordaram. São 20, no conjunto de Lia.
2. Dê uma causa só a cada um: erro do modelo, rótulo errado, caso ambíguo, repetido ou instrução.
3. Sorteie outros 20 entre os que **concordaram**, e confira também.
4. Refaça a nota com os rótulos originais, com os corrigidos e sem os repetidos.
5. Se a decisão é a mesma nas três, ela aguenta. Se muda, o problema era a régua.

O passo 3 parece perda de tempo e é o que impede a trapaça sem querer. Quem só revisa os desacordos só encontra rótulos errados que prejudicavam o sistema. Os que o favoreciam continuam lá. A nota corrigida sobe sempre, e a equipe comemora a própria escolha de onde olhar.

Depois ponha lado a lado a **instrução do modelo** e o **guia das pessoas**, linha a linha. Lia fez isso e achou três regras diferentes. O prompt dizia "risco é quando alguém se machucou"; o guia, "quando alguém pode se machucar hoje". Quatro dos sete riscos perdidos eram isso. Trocar de modelo teria custado semanas e mantido o defeito.

## O balanço que range
Falta contar como o guia nasceu. A mensagem número 41 dizia: "o balanço da praça está rangendo muito". Lia pediu duas respostas, em separado.

**Ivone**, chefe das mecânicas, escreveu *risco*. **Davi**, que coordena o atendimento, escreveu *conserto*. O mesmo aconteceu em outras 13 mensagens com barulho. Na reunião, Ivone disse: "quem nunca abriu um mancal não decide isso". Davi respondeu: "e quem nunca atendeu uma família na porta de um parque fechado também não".

As frases doem, e as duas trazem um fato.

- Ivone já viu um mancal gasto soltar. O barulho foi o único aviso. Se algo cair, é a assinatura dela na ficha da peça.
- Davi sabe o que acontece depois da palavra *risco*: o parque fecha até a visita. No mês passado foram nove fechamentos por barulho, e oito terminaram com óleo. Em um bairro, as crianças foram brincar na rua. É ele quem ouve.

A explicação mais comum seria "Ivone é exagerada" ou "Davi só pensa em reclamação". Outra é mais útil: eles respondem a **perguntas diferentes**. Ela responde "isto pode machucar?". Ele responde "devo fechar o parque?". A palavra *risco* juntava o estado do brinquedo e a ação da empresa.

| caminho | o que ganha | o que se perde |
|---|---|---|
| vale a resposta de Ivone, a especialista | rapidez, e o erro mais grave fica coberto | fechamentos à toa, e Davi para de apontar o custo |
| voto, com uma terceira pessoa | uma resposta por caso, sem discussão | o motivo some, e a próxima mensagem com barulho reabre a briga |
| guardar as duas respostas | a dúvida fica visível | o modelo precisa mandar a mensagem para **uma** fila |
| mudar a pergunta e escrever a regra | a maioria dos 14 casos se resolve | duas tardes, e alguém precisa assinar a regra |

Lia propõe o quarto, com um pedaço do terceiro. A fila de risco se divide: **"fechar agora"** e **"ver hoje, aberto"**. Ivone escreve o que separa as duas, com o que uma família consegue ver: corrente, peça solta, altura. Davi escreve as perguntas que o atendimento pode fazer em uma mensagem. Dos 14 casos, 11 passam a ter uma resposta só. Três continuam em disputa, e ficam no conjunto **marcados como disputa**, fora da nota principal.

**O preço.** A fila nova exige visita no mesmo dia, e a oficina tem duas pessoas. A diretora, Noêmia, precisa aceitar isso por escrito. Se não aceitar, a regra bonita vira uma fila que ninguém atende, e a resposta honesta volta a ser "fechar".

### O que a pesquisa diz sobre essa reunião
Paul Röttger e colegas separam dois jeitos de rotular. No **descritivo**, pergunta-se o que cada pessoa acha, e a variação é o resultado. No **prescritivo**, há uma regra a aplicar, e a variação é falha da regra ou da leitura. Em um experimento com 60 pessoas e 200 textos, o grupo com guia detalhado chegou a kappa de 0,78. O que ouviu "o que você acha?" ficou em 0,20. O que recebeu a pergunta da regra com uma definição curta ficou em 0,15 [@rottger2021, p. 4]. Uma definição curta não bastou para mudar nada.

A fila da Roda Gira é prescritiva: a empresa precisa agir de um modo só. Isso responde a Lia **que tipo** de conjunto fazer. Não responde quem escreve a regra.

Barbara Plank alerta para o outro lado: tratar toda discordância como ruído apaga diferenças legítimas entre pessoas, e ela propõe guardar as respostas de cada uma [@plank2022]. No estudo dos juristas franceses, guardar valeu a pena. A taxa de alarme falso do melhor sistema foi de 14,3% nos casos em que as especialistas discordaram e de 8,4% nos outros [@floro2026, p. 7]. **A disputa entre pessoas marcava onde a máquina ia errar.** O estudo tem três anotadoras, que são também autoras, e uma tarefa. Não é lei.

::: exercicio Responda à frase
Você é Lia. Ivone acaba de dizer, na frente de seis pessoas: "quem nunca abriu um mancal não decide isso". Escreva o que diria em até cinco frases, e a pergunta com que terminaria.
:::
::: solucao
Uma versão: "Ivone, o que você sabe do mancal precisa estar na regra, e hoje não está. Davi, os oito fechamentos que terminaram com óleo também precisam. Acho que estamos usando uma palavra para duas perguntas: se pode machucar e se o parque fecha. Queria separar as duas nestes 14 casos, com vocês dois. Ivone, no caso 41, o que uma família conseguiria ver, sem ferramenta, que faria você fechar na hora?"

**Correção, de 0 a 5.** Reconhece o conhecimento de Ivone sem aceitar que ele exclua Davi (1). Traz o fato de Davi com número (1). Tira a discussão das pessoas e a põe na pergunta (1). Termina com pergunta que só Ivone sabe responder, sobre um caso concreto (1). Não diagnostica ninguém nem pede desculpas em nome de alguém (1). Se a frase tivesse sido um insulto pessoal, a resposta seria outra: interromper, e tratar em particular com quem chefia.
:::

**Um degrau acima.** Quem é principal procura, em todo conjunto, a palavra que mistura fato e ação, porque ela garante brigas que nenhum treinamento de rotulagem resolve. Uma diretora lê os nove fechamentos e se encontra neles. Foi Noêmia quem pôs a assinatura de Ivone em cada peça e não pôs a de ninguém no parque fechado à toa. Com essa regra, "na dúvida, risco" é a escolha sensata. O guia novo dura até o próximo susto, se a conta de quem responde continuar igual.

## Uma terceira pessoa resolve o quê?
Muitos projetos usam duas pessoas e chamam uma terceira só nos desacordos. A economia é boa, e a conta mostra o que ela não cobre.

::: teorema Desempatar vale o mesmo que votar em três
Em uma pergunta de sim ou não, três pessoas acertam com chance $p$, cada uma sem relação com as outras. Chamar a terceira só no desacordo das duas primeiras dá acerto $p^2(3-2p)$, igual ao voto de três, com $2 + 2p(1-p)$ leituras por caso em vez de 3.
:::
::: demonstracao
As duas primeiras acertam juntas com chance $p^2$. Discordam com chance $2p(1-p)$, e então a terceira acerta com chance $p$. A soma é $p^2 + 2p^2(1-p) = p^2(3-2p)$. No voto de três, se as duas primeiras concordam, a terceira não muda o resultado; se discordam, ela decide. É o mesmo procedimento. A terceira leitura acontece com chance $2p(1-p)$.
:::

Com $p = 0{,}9$, o rótulo final acerta 97,2%, com 2,18 leituras por caso. Dos 2,8% de erros que sobram, **1 ponto são casos em que as duas primeiras erraram juntas**, e a terceira nunca foi chamada. Foi o que aconteceu com as normas do CDJUR-BR.

E a hipótese frágil está na frase "sem relação com as outras". Se as três aprenderam com a mesma chefe, erram juntas muito mais. A defesa é a do passo 3: sortear também casos em que todo mundo concordou, e dar a alguém de fora.

Rebecca Passonneau e Bob Carpenter vão além. Para elas, acordo alto não é necessário nem suficiente para um bom conjunto. Com muitas leituras por caso, um modelo estatístico estima o acerto de cada pessoa e a certeza de cada rótulo [@passonneau2014, p. 1]. O que o índice de acordo mede, por que ele despenca quando o caso é raro e como escolher entre kappa e outros está em [aula:operacional]. Aqui fica a regra de uso: **o acordo avalia o guia; a revisão de casos avalia o rótulo; e nenhum dos dois avalia se faltou um assunto.**

# quebre
## Quatro vazamentos sem má-fé
Na primeira passada, a prova era cópia do ajuste, e a repetição era literal. Na vida real, o vazamento usa outra roupa:

- **pela paráfrase:** a prova pergunta "a que horas posso entrar?", e o prompt traz "que horas abre?" como exemplo. A comparação de textos iguais não pega;
- **pela pessoa:** quem corrige o prompt leu os casos errados. Ninguém copiou nada, e a correção foi feita sob medida;
- **pelo tempo:** o caso é de março, e o documento consultado foi atualizado em abril com a resposta a ele;
- **pelo modelo:** o conjunto foi publicado na internet e entrou no treino de um modelo que você só aluga.

O último tem estudo. Uma equipe da Scale AI encomendou mil problemas de matemática escolar com o mesmo estilo e a mesma dificuldade de um conjunto público famoso, e nunca publicados. Alguns modelos caíram até 8 pontos no conjunto novo; muitos, sobretudo os de ponta, quase não caíram [@zhang2024, p. 1]. Oscar Sainz e colegas lembram que o tamanho do problema é desconhecido, porque medir a contaminação de um modelo alheio não é direto [@sainz2023, p. 1].

Para o seu conjunto, três hábitos cobrem quase tudo. Guarde uma parte em outro lugar, com outra pessoa, e abra só para decidir. Registre cada consulta a ela, com data e motivo. E troque os casos que apareceram em reunião, porque já são de ajuste.

## O caso certo que ficou errado
"Que horas abre?" tinha resposta em janeiro. Em julho, o horário mudou. O sistema responde certo, o conjunto diz que errou, e alguém "corrige" o sistema.

Suponha que cada resposta tenha 3% de chance de mudar por mês, sem relação umas com as outras. Depois de um ano, continuam válidas $0{,}97^{12} \approx 69\%$. Quase um terço da régua está torto, sem nenhum erro de rotulagem. A taxa é inventada. A sua se mede: sorteie 30 casos antigos e responda de novo.

A velocidade muda de assunto para assunto. Uma equipe de 2026 classificou 4.031 perguntas pela frequência com que a resposta muda, e separou aquelas em que a própria frequência depende do contexto. Essas são mais difíceis para os modelos [@piryani2026, p. 1]. Leve a ideia para a ficha: o campo "vence em" é por caso, e não por conjunto.

Há um segundo envelhecimento, sem resposta errada. O conjunto ficou **fácil demais**: todo sistema tira 97%, e ele não separa mais nada. Samuel Bowman e George Dahl defendem que bons conjuntos precisam de casos bem anotados e em número suficiente para detectar diferenças; eles rejeitam a saída de escolher só os casos que o modelo atual erra, porque isso esconde a habilidade que se queria medir [@bowman2021, p. 1]. Douwe Kiela e colegas propõem justamente uma plataforma em que pessoas procuram exemplos que enganem o modelo e não enganem outra pessoa [@kiela2021, p. 1]. As duas posições convivem se você der a cada lista um nome: a que imita o uso mede o serviço; a que procura falhas orienta o conserto. O erro é publicar a nota da segunda como se fosse da primeira, e vice-versa.

Um sinal de caso estragado vem de Pedro Rodriguez e colegas. Eles aplicaram a conjuntos de perguntas a teoria usada em provas escolares, que estima dificuldade e poder de separar. Uma questão que os melhores sistemas erram e os piores acertam costuma ter o gabarito errado [@rodriguez2021, p. 1]. Com três ou quatro sistemas guardados, você já pode procurar esses casos a olho.

## Quem ganha com um conjunto generoso
Volte à Roda Gira, na semana em que a nota saiu. O modelo é alugado da Triagem Clara. O representante, Caio, oferece ajuda: "nossa equipe monta o conjunto para vocês, sem custo; temos experiência". Vêm 150 mensagens limpas, bem escritas, com 6 de risco. A nota é 94%. Noêmia quer anunciar o número na feira do setor, na quinta. O conjunto de Lia, com o mesmo modelo, dá 87%, e 5 de 12 nos riscos.

Lia sente vontade de dizer que o conjunto deles é uma fraude. Olhe o que cada um tem a ganhar e a perder:

| quem | ganha com 94% | paga se for falso |
|---|---|---|
| Triagem Clara | a renovação e uma vitrine | uma multa pequena, se o contrato tiver |
| Caio | a meta do trimestre | pouco; talvez já esteja em outra conta |
| Noêmia | a prova de que a aposta foi boa | a confiança do conselho, meses depois |
| a equipe de Lia | o fim da cobrança | as madrugadas de conserto |
| Ivone | nada | a peça que caiu sem aviso |
| as famílias | uma resposta mais rápida, na maioria das vezes | o machucado |

Repare na coluna da direita. Quem fica embaixo não estava na reunião.

E a explicação mais simples vem antes da má-fé. A equipe da Triagem Clara escreveu casos com o que conhece: mensagens de demonstração. Lembra dos riscos óbvios. É o mesmo efeito dos exemplos da instrução. Recht mostrou que a escolha de casos claros ou nem tanto vale 14 pontos com modelos idênticos, e ali ninguém tinha o que vender.

Quando há o que vender, o efeito tem direção. Shivalika Singh e colegas examinaram um dos placares mais citados de modelos de linguagem. Descobriram que algumas empresas podiam testar várias versões em segredo e publicar só a melhor; uma delas testou 27 antes de um lançamento [@singh2025, p. 1]. Na simulação do artigo, dez versões já rendiam cerca de 100 pontos na escala do placar [@singh2025, p. 10]. É o programa das vinte versões, com marca e anúncio. Uma nota de leitura: a equipe que assina inclui pessoas de uma empresa que concorre no mesmo placar. O argumento se sustenta pelos dados e pela conta, e o interesse merece ser dito.

O que Lia pode fazer?

- **Recusar o conjunto e avisar a diretoria de que o número é falso.** É rápido, e é injusto: ele é verdadeiro para aquelas mensagens. Caio vira inimigo, e Noêmia fica entre os dois.
- **Aceitar os 94% e trabalhar em silêncio.** Preserva a relação até o primeiro acidente. Depois, a pergunta será "quem sabia?".
- **Juntar os dois números com nome e dono.** Exige uma conversa difícil antes de quinta, e pode custar o anúncio.

Ela escolhe a terceira e procura Noêmia **antes**, a sós, para que ela não descubra na feira nem na frente de Caio. Leva uma folha:

| pergunta | conjunto do fornecedor | conjunto da casa |
|---|---|---|
| quem escreveu | equipe da Triagem Clara | atendimento e mecânicas |
| de onde vieram | escritas para o teste | mensagens de maio |
| nota geral | 94% | 87% |
| riscos achados | 6 de 6 | 5 de 12 |
| o que permite dizer | vai bem com mensagens claras | perde riscos como eles chegam |

"Seis de seis" parece ótimo. A faixa vai de 61% a 100%: nem a lista generosa prova os 90%.

E leva uma frase que Noêmia **pode** dizer na feira: "o modelo já separa bem as dúvidas e a limpeza, e estamos medindo o risco com quem conserta". É verdadeira, e não é uma derrota. Para Caio, o pedido é concreto: rodar o conjunto da casa, com a parte guardada fora do alcance dele, e pôr a linha do risco no contrato de renovação. Ele também ganha algo: um cliente que não vai cancelar depois de um susto.

**O preço da escolha.** Noêmia perde a manchete e pode achar Lia pouco parceira. Lia pode estar errada: doze casos são poucos, e ela precisa dizer isso antes que Caio diga. E a parte guardada dá trabalho para sempre.

::: exercicio Cinco linhas para Noêmia
Escreva a mensagem que Lia manda na segunda-feira para pedir vinte minutos com Noêmia. Até cinco linhas, sem acusar o fornecedor e sem esconder o problema.
:::
::: solucao
Uma versão: "Noêmia, preciso de vinte minutos antes de quinta, sobre o número da feira. Os 94% valem para as mensagens que a Triagem Clara escreveu. Com as nossas, de maio, são 87%, e o modelo perdeu 7 dos 12 casos de risco. São poucos casos, e mesmo assim ficam abaixo dos 90% que combinamos. Levo uma frase que você pode dizer com segurança e o que falta para termos a outra."

**Correção, de 0 a 5.** A má notícia aparece nas três primeiras frases, com número (2). Diz de onde vem cada nota, sem adjetivo sobre o fornecedor (1). Admite o limite do próprio dado (1). Traz uma saída que preserva quem decide (1). Perde um ponto quem escreve só "precisamos conversar": a pessoa passa a noite imaginando.
:::

**Um degrau acima.** Quem é principal separa, no contrato, quem fornece o modelo de quem fornece a prova, como se faz com obra e fiscalização. Uma diretora se faz uma pergunta mais incômoda: "por que me trouxeram a lista generosa primeiro?". Noêmia prometeu um número na feira antes de existir medida, e perguntou pela nota toda sexta, sem nunca perguntar pelos riscos. A procura por um conjunto fácil começou ali. Trocar de fornecedor não muda isso; perguntar pela pior linha, sim.

## O que nenhuma nota deste conjunto diz
Escreva junto do número o que ele não cobre. No de Lia: mensagens por voz; parques cuja vizinhança nunca escreveu; o que acontece depois da fila; e se a atendente continua lendo com atenção quando a sugestão vem pronta. A lista completa de prontidão, com portas e responsáveis, é o trabalho de [aula:projeto12].

# agora
## Exercícios, da contagem ao projeto
::: exercicio 1. A média que não se mexe
Um conjunto tem três assuntos. Rotina: 90% do uso, 95 de 100 certos. Troca: 9%, 24 de 30. Emergência: 1%, 2 de 10. (a) Calcule a nota ponderada. (b) Quanto ela sobe se as emergências passarem a 10 de 10? (c) O que você mostraria no alto da página?
:::
::: solucao
(a) $0{,}90 \times 0{,}95 + 0{,}09 \times 0{,}80 + 0{,}01 \times 0{,}20 = 0{,}929$. (b) Sobe $0{,}01 \times 0{,}80 = 0{,}008$, menos de um ponto. (c) A linha da emergência, com "2 de 10" escrito por extenso e a meta ao lado. A nota ponderada vem depois, como contexto.
:::

::: exercicio 2. Um teto suspeito
Você revisou um sorteio do conjunto e estima que 6% dos rótulos de sim ou não estejam trocados ao acaso. O sistema tirou 98% em 2.000 casos. O que você conclui, e o que faz primeiro?
:::
::: solucao
Um sistema perfeito teria nota esperada de $1 - 0{,}06 = 94\%$. Com 2.000 casos, a margem do sorteio é de cerca de 1 ponto, e 98% está longe demais. Ou os erros de rótulo não são ao acaso e o sistema os repete, ou ele já viu os casos, ou a estimativa de 6% está errada. Primeiro, leia os casos em que o rótulo foi considerado errado na revisão e veja o que o sistema respondeu neles. Se ele repete os erros, procure de onde vieram os rótulos do treino.
:::

::: exercicio 3. Acordo que não protege
Duas pessoas acertam 95% cada, sem relação entre si, e uma terceira, igual a elas, desempata. (a) Que acerto tem o rótulo final? (b) Dos erros que sobram, que fração nunca passou pela terceira? (c) O que muda se as duas primeiras fizeram o mesmo curso?
:::
::: solucao
(a) $0{,}95^2(3 - 1{,}9) = 0{,}99275$. (b) Sobram 0,725% de erros. As duas erram juntas em $0{,}05^2 = 0{,}25\%$ dos casos. A fração é $0{,}25/0{,}725 \approx 34\%$. (c) Os erros deixam de ser independentes. A parcela de erro conjunto cresce, o índice de acordo **sobe**, e o rótulo piora. É um caso em que a medida melhora por um motivo ruim.
:::

::: exercicio 4. Demonstração: o hábito que vira a ordem
Em $n$ casos de sim ou não, $m$ têm o rótulo trocado. Fora deles, A acerta $a_1$ casos e B acerta $b_1$. Dentro deles, A acerta de verdade $a_2$ e B, $b_2$. Mostre a condição exata para A ser melhor de verdade e B ter nota maior.
:::
::: solucao
De verdade, A tem $a_1 + a_2$ e B tem $b_1 + b_2$. No conjunto, um acerto verdadeiro com rótulo trocado conta como erro, e vice-versa. As notas são $a_1 + m - a_2$ e $b_1 + m - b_2$. A é melhor de verdade quando $a_2 - b_2 > b_1 - a_1$. B tem nota maior quando $b_1 - a_1 > b_2 - a_2$. Chame $d_1 = b_1 - a_1$ e $d_2 = a_2 - b_2$. As duas juntas pedem $-d_2 < d_1 < d_2$, ou seja, $\lvert d_1 \rvert < d_2$. **A vantagem de A nos casos de rótulo trocado precisa ser maior que a diferença entre os dois no resto.** No programa, $d_1 = 30$ e $d_2 = 50$. Repare que $d_2 \le m$: se há poucos rótulos trocados, só diferenças pequenas podem virar.
:::

::: exercicio 5. A dona da resposta
Uma biblioteca monta 80 casos sobre multas. A bibliotecária mais antiga responde a todos, de cabeça, e os 80 batem com o que o sistema dizia no ano passado. O regulamento mudou em março. Aponte três riscos e escreva a primeira pergunta que faria a ela.
:::
::: solucao
Riscos: a resposta de uma pessoa só não tem segunda leitura; "bater com o sistema" pode ser memória do sistema, e então rótulo e sistema erram juntos; e parte das respostas pode ser do regulamento antigo. Uma pergunta boa: "em quais destes 80 você responderia diferente se o leitor estivesse aqui, na sua frente?". Ela trata a experiência como fonte e traz à luz a diferença entre regra e prática. Uma pergunta ruim: "você conferiu no regulamento?". Pode ser necessária, e soa como desconfiança se vier primeiro.
:::

## Um caso de qualificação
::: exercicio Aprova, reprova ou adia?
Uma rede de museus quer que um assistente responda a visitantes em cinco idiomas. Os dados:

- 400 casos, 320 em português e 20 em cada um dos outros quatro idiomas;
- nota geral 92%; em português 94%; nos outros, 90%, 85%, 85% e 75%;
- as respostas em idiomas estrangeiros foram escritas por um tradutor automático, e uma guia que fala três deles revisou 15;
- 60 casos estão nos exemplos do prompt desde a segunda semana;
- duas educadoras concordaram em 81% dos casos sobre "a resposta é adequada?"; em 30 perguntas sobre obras disputadas, em 40%;
- o fornecedor propõe trocar o conjunto por um público, "mais padronizado";
- o diretor já convidou a imprensa.

Escreva uma recomendação de uma página. O que se pode afirmar hoje? O que fazer em duas semanas? O que dizer ao diretor?
:::
::: solucao
**O que se pode afirmar.** Os 60 casos do prompt saem da conta. Sobram 340, e a nota precisa ser refeita antes de qualquer frase: as informações não dizem quantos dos 60 estavam certos. No pior dos idiomas, 15 de 20 dá uma faixa de 53% a 89%. Isso não aprova nem reprova uma meta de 85%. E ali a régua é duvidosa, porque um programa escreveu as respostas e quase ninguém as leu.

**Uma leitura defensável: abrir em português, com aviso.** O número em português é o único com quantidade e revisão razoáveis, depois de tirar os casos vistos. Os outros idiomas ficam como sugestão para a guia responder.

**Outra, também defensável: adiar tudo.** Se o público estrangeiro é quem mais precisa do assistente, abrir só em português entrega o serviço a quem já tinha a placa na parede.

**Em duas semanas.** Pessoas que falam cada idioma escrevem 60 casos a partir de perguntas reais. Os 60 do prompt viram material de ajuste, e outros 60 entram. As 30 perguntas sobre obras disputadas saem da nota: 40% de acordo pede uma decisão do museu sobre o que responder, e não um rótulo. O conjunto público pode ser rodado também, com o nome dele ao lado.

**Ao diretor.** "Podemos mostrar à imprensa o português, com a nota refeita e o que ainda não sabemos. Os outros idiomas não têm medida. Se alguém perguntar, a resposta é essa."

**Critérios, de 0 a 10.** Tira os casos contaminados antes de citar a nota (2). Usa a faixa para dizer que 20 casos não decidem (2). Percebe que a régua dos idiomas é o problema maior (2). Trata a disputa como decisão do museu (1). Diz quem perde em cada escolha (1). Responde ao fornecedor sem atacá-lo (1). Dá ao diretor uma frase verdadeira que ele possa usar (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Os exemplos que você põe no guia de quem escreve os casos reduzem a variedade deles, e isso aumenta a nota?

**Método.** Sorteie 40 pessoas em dois grupos. Os dois recebem a mesma tarefa: escrever 10 perguntas a um serviço que conhecem. Um grupo vê três exemplos; o outro, só a descrição. Compare a variedade dos assuntos, julgada por alguém que não sabe o grupo, e a nota de um mesmo sistema local, com regras fixas, nos dois conjuntos.

**Ameaça à validade.** As perguntas de uma mesma pessoa se parecem: a unidade é a pessoa, e são 40, e não 400. E três exemplos ruins não são a mesma coisa que três bons: varie os exemplos entre participantes. Parmar e colegas trabalharam com conjuntos já prontos, de pesquisa. O seu caso, pequeno e dentro de uma empresa, é outro.

# lembrar
## O que está firme e o que não está
| afirmação | força | por quê |
|---|---|---|
| conjuntos famosos têm rótulos errados | alta | medido em dez, com revisão humana |
| erro de rótulo ao acaso preserva a ordem | demonstrado, para sim ou não | a hipótese "ao acaso" precisa ser verificada |
| a escolha dos casos muda muito a nota | alta | 14 pontos com modelos idênticos, em imagens |
| guia detalhado aumenta o acordo | boa | um experimento, com 60 pessoas e um tema |
| onde pessoas discordam, a máquina erra mais | promissora | um estudo recente, três anotadoras |
| reusar o conjunto estraga a nota | depende | a teoria permite, competições grandes mostram pouco, conjunto pequeno exige cuidado |

## Três perguntas em aberto
::: aberto Como dar nota quando há mais de uma resposta certa?
Plank trata a variação entre pessoas como um problema aberto, que afeta dados, modelos e avaliação [@plank2022]. Duas saídas concorrem: comparar o sistema com a **distribuição** das respostas humanas, ou escolher uma regra e medir contra ela. **Como investigar:** aplique as duas ao mesmo conjunto e veja em quantos casos a escolha do sistema muda. **Ameaça:** cinco respostas por caso estimam muito mal uma distribuição.
:::
::: aberto Dá para saber se o modelo alugado já viu o seu conjunto?
Sainz e colegas pedem medidas para detectar a exposição, conjunto por conjunto, e dizem que a extensão do problema é desconhecida [@sainz2023, p. 1]. **Como investigar:** escreva versões gêmeas de casos publicados, com números e nomes trocados, e meça a queda. **Ameaça:** a gêmea pode ser mais difícil por acidente. Por isso a equipe do conjunto de matemática comparou também o acerto de pessoas nos dois.
:::
::: aberto Quando o reúso passa a doer em conjuntos pequenos?
Roelofs e colegas mediram competições com muitos envios [@roelofs2019]. Não encontramos, nesta busca, uma medida parecida em equipes com 50 a 200 casos escritos à mão. **Como investigar:** guarde um segundo conjunto, nunca aberto, e compare as duas notas a cada mês. **Ameaça:** o uso muda no mesmo período, e a diferença mistura as duas coisas.
:::

## O que faria esta aula mudar de conselho
- Evidência de que conjuntos escritos por modelos preservam a ordem de sistemas **em usos reais**, e não só em tarefas públicas. A linha "outro modelo" da primeira tabela ficaria mais otimista.
- Uma repetição do experimento de Röttger em empresas, em que o guia longo não aumentasse o acordo. O conselho de dividir a pergunta e escrever a regra perderia parte do apoio.

## Para a segunda-feira
1. Conte seus casos por assunto e ponha o uso ao lado. Procure o zero.
2. Escreva a meta da linha mais cara **antes** da próxima rodada, com quem é dono do serviço.
3. Sorteie 20 casos em que todo mundo concordou e releia.
4. Compare a instrução do modelo com o guia das pessoas, linha a linha.
5. Ache uma palavra que mistura fato e ação. Leve-a para as duas pessoas que discordam.
6. Guarde um quinto dos casos com alguém que não ajusta o sistema.
7. Escreva sob a nota: quem fez a lista, quando, e o que ela não cobre.

Não monte um conjunto grande se ninguém vai decidir nada com a nota. Dez casos lidos em voz alta, com quem conserta e quem atende na mesma mesa, ensinam mais do que mil que ninguém abriu.
