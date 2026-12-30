# ideia
## Duas divisões da mesma tabela contam histórias opostas
O sensor da primeira passada deu 24 alarmes falsos. A fornecedora escreve no folheto: "só 2,4% de alarme falso". O zelador que sobe a escada diz: "oito em cada dez avisos são falsos". Os dois leram a mesma matriz, e nenhum errou a conta.

$24/990 = 2{,}4\%$ responde: dos dias **secos**, em quantos o sensor apitou? $24/30 = 80\%$ responde: dos **avisos**, quantos eram falsos? As duas frases usam as palavras "alarme falso". O que muda é o número embaixo.

::: definicao Matriz de confusão e as suas quatro leituras
Para $n$ casos com verdade $y$ e aviso $a$, ambos sim ou não, seja $VP$ o total com $y$ e $a$ sim, $FN$ com $y$ sim e $a$ não, $FP$ com $y$ não e $a$ sim, e $VN$ com os dois não.

Dividindo pelas **linhas**, o que aconteceu:

- cobertura: $VP/(VP+FN)$;
- taxa de alarme falso: $FP/(FP+VN)$.

Dividindo pelas **colunas**, o que o sensor disse:

- precisão: $VP/(VP+FP)$;
- parte falsa dos avisos: $FP/(VP+FP)$, que é um menos a precisão.
:::

Quem projeta o sensor costuma pensar em linhas. Quem recebe o aviso vive nas colunas. Takaya Saito e Marc Rehmsmeier trataram desse engano ao comparar gráficos: com casos raros, a leitura intuitiva da taxa de alarme falso é errada, e um gráfico que parece ótimo pode esconder que quase todo aviso é falso [@saito2015, p. 1]. Ao ouvir uma porcentagem sobre alertas, a pergunta é sempre "por cento **de quê**?".

## A matriz tem dois números livres, e toda métrica escolhe como juntá-los
David Hand, Peter Christen e Nishadi Kirielle fazem uma observação que organiza o assunto. São quatro contagens. O total e o número de casos verdadeiros são conhecidos quando o teste começa. Sobram **dois** números livres: quantos dos verdadeiros foram achados e quantos dos outros dispararam o alarme [@hand2020, p. 2]. Uma nota única precisa fundir os dois, e fundir é decidir quanto um vale em relação ao outro.

Quem apresenta "o F1 subiu" fez essa escolha. Em geral, sem saber.

A escolha aparece pouco até em pesquisa. Juri Opitz leu 42 artigos que descrevem competições de classificação de textos, de cinco anos recentes. Em 73,8% não havia argumento para a métrica, ou havia só um "como é padrão". Só 10,9% traziam uma razão sensata [@opitz2024, p. 9]. E a métrica pode mudar quem fica em primeiro.

## Os dois erros chegam a pessoas diferentes
A aula chama os erros de "visita à toa" e "vazamento perdido". Escreva quem sente cada um.

| quando | quem sente primeiro | quem fica sabendo |
|---|---|---|
| alarme falso | o zelador, às três da manhã | o zelador |
| vazamento perdido | a moradora de baixo | o prédio inteiro, dias depois |
| aviso certo | quem mora em cima, que é acordada | quase ninguém |
| silêncio certo | ninguém | ninguém |

A última coluna importa tanto quanto a do meio. O vazamento perdido vira assunto de assembleia. O alarme falso vira cansaço, e cansaço não tem ata. **O erro que ninguém registra parece não existir na hora de decidir o limiar.**

Dois vizinhos ficam de fora. Como um número se torna aviso, e que corte é o mais barato, está em [aula:limiar]. Por que a precisão despenca quando o caso é raro, e como as pessoas erram essa conta, está em [aula:taxabase]. Aqui ficam a tabela, a incerteza dela e a lista de quem paga.

# imagine
## O teto do vizinho cai uma vez; a escada se sobe toda semana
A imagem do sensor acerta em separar as duas histórias. Ela sugere uma ordem de gravidade: um teto caído é pior que uma escada. É verdade para **um** evento de cada.

O sensor produz muitos. Em mil dias, foram 24 subidas e 4 tetos. Quem compara "um teto contra uma escada" compara eventos. Quem decide o limiar compara **contas**: quantas vezes, para quem e com que descanso entre uma e outra.

A imagem também esconde uma pergunta. Como sabemos que foram dez vazamentos? Porque a água apareceu. Um gotejamento atrás do armário, que o sensor não pegou e ninguém viu, não está na matriz. A parte "Quebre de propósito" volta a ele.

# preveja
## "Seis em dez é 60%"
É, nesses dez. Que cobertura o sensor terá nos próximos mil dias? Muita gente responde "perto de 60%, com uns 5 pontos para cada lado". A faixa compatível com seis em dez vai de **31% a 83%**. O mesmo resultado poderia ter vindo de um sensor que perde dois terços dos vazamentos ou de um que perde um em seis.

Os mil dias não ajudam. A cobertura só usa os dias com água, e eles são dez. Para reduzir a margem a 10 pontos para cada lado, seriam cerca de 92 vazamentos, ou 9.200 dias deste prédio: 25 anos. **O tamanho da amostra é o número que está embaixo da divisão, e não o número de linhas do arquivo.**

## "O sensor novo é melhor: 8 contra 6"
A moradora de baixo prefere o sensor novo, e pode ter razão. Os dados dizem pouco. Se os dois foram ligados nos mesmos dias, e o novo pegou os seis do antigo e mais dois, só dois vazamentos separam os sensores. Se fossem igualmente bons, cada um desses dois casos seria uma moeda. A chance de os dois caírem para o mesmo lado, qualquer que seja, é $2 \times (1/2)^2 = 50\%$. O resultado é tão surpreendente quanto cara.

## "Com acerto de 97%, o modelo está quase pronto"
A primeira passada mostrou que nunca avisar acerta 99%. O engano tem versão real. Mayra Campos, em dissertação na Universidade de Brasília, treinou 52 modelos para separar dois tipos de pedido enviados ao governo do Distrito Federal. O tipo raro era 4,73% da base [@campos2026, p. 38]. Três linhas da tabela dela contam a história:

| modelo | acerto geral | cobertura do raro | precisão do raro |
|---|---|---|---|
| detector treinado com o tipo comum | 89,23% | 3,17% | 2,74% |
| detector treinado com o tipo raro | 37,88% | 94,05% | 7,26% |
| modelo de linguagem ajustado | 97,32% | 75,76% | 73,08% |

O primeiro acerta quase nove em dez e praticamente não encontra o que se procurava. O segundo encontra quase tudo e enche a fila: de cada cem avisos, 93 são engano [@campos2026, p. 51]. A autora incluiu a parte falsa dos avisos entre as medidas por um motivo que não é estatístico: há poucos servidores para refazer a classificação [@campos2026, p. 49]. **Ela escolheu a métrica olhando quem trabalha depois do modelo.** É o exemplo a seguir.

# rodar
## A faixa ao lado do número
O programa calcula duas faixas para as contagens do sensor. A fórmula ingênua é a mais ensinada: o valor, mais ou menos 1,96 vez $\sqrt{p(1-p)/n}$. A outra é a de Edwin Wilson, de 1927 [@wilson1927].

```python rodar
from math import sqrt


def ingenuo(k, n, z=1.96):
    p = k / n
    folga = z * sqrt(p * (1 - p) / n)
    return p - folga, p + folga


def wilson(k, n, z=1.96):
    p, base = k / n, 1 + z * z / n
    meio = (p + z * z / (2 * n)) / base
    dentro = p * (1 - p) / n + z * z / (4 * n * n)
    folga = z * sqrt(dentro) / base
    return max(0, meio - folga), meio + folga


contas = {
    "cobertura": (6, 10),
    "precisão": (6, 30),
    "alarme falso": (24, 990),
    "nenhum erro em 10": (0, 10),
}
for nome, (k, n) in contas.items():
    a, b = ingenuo(k, n)
    c, d = wilson(k, n)
    print(f"{nome} {k}/{n}")
    print(f"  fórmula ingênua: {a:.1%} a {b:.1%}")
    print(f"  Wilson:          {c:.1%} a {d:.1%}")
```

Olhe a última linha. Zero erros em dez, e a fórmula ingênua devolve uma faixa de largura zero: certeza absoluta com dez observações. Wilson diz "até 27,8%".

```svg alt="Três faixas de Wilson: cobertura de 31% a 83%, precisão de 10% a 37%, e zero erros em dez, de 0% a 28%" legenda="O ponto é o que se contou; a barra vai da menor à maior taxa compatível. Na última, o ponto está no zero, e a barra não."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Poucos casos, faixas largas</text><path d="M20 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="20" y="246" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><path d="M190 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="190" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><path d="M360 40V226" stroke="#2a3139" stroke-width="1.5"/><text x="360" y="246" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="20" y="70" font-size="15" fill="#e6edf3" text-anchor="start">cobertura: 6 de 10 vazamentos</text><path d="M126.42 88H302.88M126.42 80v16M302.88 80v16" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="224" cy="88" r="7" fill="#6aaeff"/><text x="312.88" y="94" font-size="15" fill="#6aaeff" text-anchor="start">até 83%</text><text x="20" y="132" font-size="15" fill="#e6edf3" text-anchor="start">precisão: 6 de 30 avisos</text><path d="M52.3 150H146.82M52.3 142v16M146.82 142v16" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="88" cy="150" r="7" fill="#facc15"/><text x="156.82" y="156" font-size="15" fill="#facc15" text-anchor="start">até 37%</text><text x="20" y="194" font-size="15" fill="#e6edf3" text-anchor="start">perdas: 0 de 10, se fosse o caso</text><path d="M20 212H114.52M20 204v16M114.52 204v16" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="20" cy="212" r="7" fill="#fb8b8b"/><text x="124.52" y="218" font-size="15" fill="#fb8b8b" text-anchor="start">até 28%</text></svg>
```

A diferença nasce de uma troca de pergunta. A fórmula ingênua usa o erro-padrão do valor **observado**. Wilson pergunta quais taxas verdadeiras tornariam o observado comum.

::: teorema A faixa de Wilson
Sejam $\hat p = k/n$ e $z > 0$. O conjunto das taxas $p$ que satisfazem $\lvert \hat p - p \rvert \le z\sqrt{p(1-p)/n}$ é o intervalo
$$ \frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}} $$
:::
::: demonstracao
Os dois lados da condição são não negativos. Eleve ao quadrado e junte os termos em $p$:
$$ \Big(1 + \frac{z^2}{n}\Big)p^2 - \Big(2\hat p + \frac{z^2}{n}\Big)p + \hat p^2 \le 0 $$
É uma parábola com a boca para cima, e a desigualdade vale entre as raízes. A metade do discriminante ao quadrado é
$$ \Big(\hat p + \frac{z^2}{2n}\Big)^2 - \Big(1 + \frac{z^2}{n}\Big)\hat p^2 = z^2\Big(\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}\Big) $$
Dividindo por $1 + z^2/n$, saem as duas raízes do enunciado.
:::

Repare no centro. Ele não é $\hat p$: é puxado para 50%, como se alguém tivesse somado cerca de dois acertos e dois erros imaginários. Com $n$ grande, o empurrão some.

## Quantas vezes a faixa contém a verdade?
"95%" é uma promessa sobre o método: em 95 de cada 100 usos, a faixa contém a taxa verdadeira. Dá para conferir sem sorteio. Para uma taxa real $p$ e dez casos, só existem onze resultados possíveis. Some as chances daqueles em que a faixa contém $p$.

```python rodar
from math import comb, sqrt


def faixa(k, n, tipo, z=1.96):
    p = k / n
    if tipo == "ingênua":
        folga = z * sqrt(p * (1 - p) / n)
        return p - folga, p + folga
    base = 1 + z * z / n
    meio = (p + z * z / (2 * n)) / base
    dentro = p * (1 - p) / n + z * z / (4 * n * n)
    folga = z * sqrt(dentro) / base
    return meio - folga, meio + folga


def quantas_contem(p, n, tipo):
    """Chance exata de a faixa conter a taxa verdadeira p."""
    soma = 0
    for k in range(n + 1):
        a, b = faixa(k, n, tipo)
        if a <= p <= b:
            soma += comb(n, k) * p**k * (1 - p) ** (n - k)
    return soma


print("taxa real   ingênua   Wilson    (n = 10)")
for p in (0.5, 0.8, 0.9, 0.95):
    i = quantas_contem(p, 10, "ingênua")
    w = quantas_contem(p, 10, "Wilson")
    print(f"{p:9.0%}{i:10.1%}{w:9.1%}")
```

Com taxa real de 95%, a fórmula ingênua cumpre a promessa em **40%** das vezes. É a situação mais comum em quem avalia um sistema bom com poucos casos. Lawrence Brown, Tony Cai e Anirban DasGupta mostraram que esse comportamento é errático e persiste mais do que se imagina, e que as regras de livro sobre quando a fórmula é segura enganam. Para $n$ pequeno, recomendam a faixa de Wilson ou outra de desempenho parecido [@brown2001].

Wilson também não entrega 95% exatos: na tabela, varia de 91,4% a 97,9%. Com contagens inteiras, nenhum método simples acerta sempre em cheio.

## Quantos casos para dizer "menos de 5%"
Um caso especial decide muitas reuniões: não houve nenhum erro.

::: teorema Zero erros não é erro zero
Se foram vistos zero erros em $n$ casos independentes, o limite de cima da faixa de Wilson é $z^2/(n + z^2)$. Para que ele fique em até $u$, é preciso $n \ge z^2(1-u)/u$.
:::
::: demonstracao
Com $\hat p = 0$, a expressão vira $\big(\frac{z^2}{2n} \pm \frac{z^2}{2n}\big)/\big(1 + \frac{z^2}{n}\big)$. O maior valor é $\frac{z^2/n}{1 + z^2/n} = \frac{z^2}{n+z^2}$. Exigir $z^2 \le u(n + z^2)$ dá $n \ge z^2(1-u)/u$.
:::

Com $z = 1{,}96$ e $u = 5\%$, são **73 casos sem nenhum erro**. Outra conta chega a 59: a de quem resolve $0{,}95^n \le 0{,}05$. As duas estão certas. A segunda põe toda a dúvida em um lado só, e a primeira a divide nos dois. Escolha uma antes de contar, e escreva qual.

Dez vazamentos sem perda não autorizam "o sensor não perde vazamentos". Autorizam "perde menos de 28%, por este critério".

::: limite Três coisas que a faixa não cobre
Ela mede só o acaso do sorteio. **Casos que andam juntos**: se os dez vazamentos vieram de um cano velho, são quase um caso só, e a faixa real é mais larga; Miller encontrou margens até três vezes maiores em avaliações com perguntas agrupadas [@miller2024, p. 4]. **Verdade errada**: se alguém anotou "seco" onde havia água, a faixa cerca o número errado; é o assunto de [aula:golden]. **Mudança**: a faixa fala do período medido, e não do inverno que vem.
:::

## O mesmo sensor em outro prédio
A cobertura e a taxa de alarme falso descrevem o sensor. A precisão descreve o sensor **neste prédio**. Se $\pi$ é a parte dos dias com água, a precisão é

$$ \frac{\pi s}{\pi s + (1-\pi) f} $$

com cobertura $s = 0{,}6$ e taxa de alarme falso $f = 24/990$. Mude só $\pi$:

| prédio | dias com água | precisão |
|---|---|---|
| novo | 0,2% | 5% |
| o da aula | 1% | 20% |
| antigo, com encanamento de ferro | 5% | 57% |

O folheto que traz "57% dos avisos são reais" foi medido em algum lugar. Pergunte onde. E desconfie de $s$ também: ele pode mudar de um prédio para outro, porque canos velhos vazam de outro jeito. Essa história está em [aula:taxabase].

# linhas
## A linha 5 depende de um acordo de escrita
O programa escreve `confusion_matrix(real, aviso)`. Na documentação do scikit-learn, as linhas são a verdade e as colunas, a previsão [@sklearn2026]. Outras obras fazem o contrário. Charles Elkan, no artigo que organizou o aprendizado sensível a custo, põe a previsão nas linhas [@elkan2001, p. 1]. Hand e colegas também [@hand2020, p. 1].

Copiar uma matriz de um artigo para uma planilha sem olhar o cabeçalho troca precisão por cobertura, como no erro da primeira passada. O hábito que evita isso é barato: escreva "aconteceu" e "o sensor disse" nas bordas, e confira se a soma da linha "aconteceu" dá os dez vazamentos.

## As linhas 6 e 7, vistas por quem ajusta o sensor
O sensor mede umidade e dá uma nota de 1 a 5. O corte é a nota mínima para apitar. Suponha estes resultados nos mesmos mil dias. Os números são inventados, e o corte 3 é o sensor da aula; o corte 2 é o "sensor novo" do desafio.

| corte | perdidos | falsos | precisão | cobertura | acerto geral | F1 | conta do prédio |
|---|---|---|---|---|---|---|---|
| 5 | 7 | 2 | 60% | 30% | 99,1% | 0,40 | R\$ 14.160 |
| 4 | 5 | 9 | 36% | 50% | 98,6% | 0,42 | R\$ 10.720 |
| 3 | 4 | 24 | 20% | 60% | 97,2% | 0,30 | R\$ 9.920 |
| 2 | 2 | 90 | 8% | 80% | 90,8% | 0,15 | R\$ 11.200 |
| 1 | 0 | 400 | 2% | 100% | 60,0% | 0,05 | R\$ 32.000 |

Cada coluna elege outro vencedor. O acerto geral e a precisão escolhem o corte 5. O F1 escolhe o 4. A cobertura escolhe o 1. A conta do prédio, com R\$ 2.000 por perda e R\$ 80 por visita, escolhe o 3. **Ninguém mediu mal. Cada coluna responde a uma pergunta.**

Uma coisa não depende de opinião. Subir o corte nunca reduz os perdidos nem aumenta os falsos, porque todo dia com nota 5 também passa no corte 4. As duas colunas andam em sentidos opostos. Quem promete melhorar as duas mexendo no corte está enganado; para isso é preciso outro sensor.

## Escolher o F1 é escolher um preço
O F1 é a média harmônica de precisão e cobertura, $F = 2VP/(2VP + FP + FN)$. Ele parece neutro, porque não menciona dinheiro. O preço está dentro.

::: teorema O que o F1 aceita pagar
Um sistema tem $T$ acertos, $N$ avisos no total e $P$ casos verdadeiros. Suponha que baixar o corte acrescente $a$ acertos e $b$ alarmes falsos. O F1 melhora exatamente quando
$$ \frac{a}{a+b} > \frac{F}{2} $$
A conta em dinheiro, com dano $D$ por caso perdido e $C$ por alarme falso, melhora exatamente quando
$$ \frac{a}{a+b} > \frac{C}{C+D} $$
:::
::: demonstracao
Como $VP + FP = N$ e $VP + FN = P$, vale $F = 2T/(N+P)$. O novo valor é $2(T+a)/(N+a+b+P)$. Ele é maior que o antigo quando $(T+a)(N+P) > T(N+P+a+b)$, ou seja, $a(N+P) > T(a+b)$, ou $a/(a+b) > T/(N+P) = F/2$.

Na conta em dinheiro, a mudança evita $aD$ e acrescenta $bC$. Ela compensa quando $aD > bC$. Some $aC$ aos dois lados: $a(C+D) > C(a+b)$.
:::

Zachary Lipton, Charles Elkan e Balakrishnan Narayanaswamy provaram a versão contínua: com probabilidades confiáveis, o corte que maximiza o F1 é a metade do F1 máximo. Eles notam a diferença que importa aqui: no custo, o limite depende só dos danos; no F1, depende do **desempenho do próprio sistema** [@lipton2014, p. 7-8].

Aplique ao prédio. Descer do corte 4 para o 3 acrescenta 1 achado e 15 visitas: $1/16 = 6{,}3\%$. O F1 exige mais que $0{,}417/2 = 20{,}8\%$ e recusa. O dinheiro exige mais que $80/2080 = 3{,}8\%$ e aceita. Descer para o 2 acrescenta 2 achados e 66 visitas: $2/68 = 2{,}9\%$. O dinheiro também recusa.

Traduza os 20,8% em preço: quem maximiza o F1 neste prédio age como se um vazamento perdido valesse menos de quatro visitas à toa. O prédio disse que vale 25. A métrica decidiu por ele, em silêncio, por um fator maior que seis.

::: debate F1, correlação de Matthews ou nenhuma das duas?
Davide Chicco e Giuseppe Jurman defendem a correlação de Matthews, que só é alta quando as quatro contagens vão bem; lemos essa posição pela dissertação de Gabriel Ferreira, porque o artigo não abriu [@ferreira2022, cap. 3]. Hand e colegas não gostam da média harmônica, que não se lê como probabilidade, e propõem $F/(2-F)$: dos casos que eram verdade **ou** foram avisados, a parte acertada [@hand2020, p. 3]. No prédio, com o corte 3, são 6 em 34. Ferreira simulou doze medidas, em dois tipos de modelo e vários graus de raridade, e concluiu que a recomendação muda com o grau, e que usar uma medida só pode enviesar a escolha [@ferreira2022, p. 59].

No nosso exemplo, a correlação de Matthews escolheria o corte 5. As três posições discutem a melhor forma de resumir **sem** saber os danos. Quando você consegue perguntar o dano a alguém, pergunte.
:::

## A conta em dinheiro também tem faixa
A tabela diz que o corte 3 vence o 4 por R\$ 800. Olhe de onde sai essa vitória. Os dois cortes só discordam nos dias de nota 3: em mil dias, 16, sendo 1 vazamento e 15 secos. O corte 3 compensa se essa faixa trouxer mais de $15 \times 80/2000 = 0{,}6$ vazamento a cada mil dias.

Trouxe 1. A faixa de Wilson para 1 em 1.000 vai de 0,2 a 5,6 por mil. Ela contém 0,6. **Os dados preferem o corte 3 e não conseguem afastar o 4.** O mesmo vale para o corte 2, que precisaria de 2,6 vazamentos a mais por mil dias e trouxe 2, com faixa de 0,5 a 7,3.

Comparar cortes pela parte em que eles discordam mostra quanto a decisão depende de um único dia. Três atitudes são honestas diante disso: decidir pelo melhor palpite e marcar a data de rever; juntar os dados de vários prédios parecidos; ou dizer que, na dúvida, o prédio prefere errar para o lado de quem perde o teto. A terceira é uma escolha de valor, e pode estar certa. Só não pode ser apresentada como resultado do cálculo.

## Cada pessoa tem o seu corte ideal
A coluna "conta do prédio" soma os danos como se saíssem do mesmo bolso. Separe-os. Dos R\$ 2.000 de um vazamento perdido, a seguradora paga R\$ 1.200, e a vizinha de baixo, R\$ 800. Dos R\$ 80 de uma visita à toa, R\$ 30 são do condomínio, e R\$ 50 são a noite do zelador, que hoje **não é paga**. A fornecedora gasta R\$ 15 com a ligação de reclamação de cada alarme falso, fora dessa conta. E não paga nada por um vazamento perdido.

```python rodar
# corte: (vazamentos perdidos, alarmes falsos) em 1.000 dias
cortes = {
    5: (7, 2),
    4: (5, 9),
    3: (4, 24),
    2: (2, 90),
    1: (0, 400),
}
# quem paga: (por vazamento perdido, por alarme falso), em reais
paga = {
    "vizinha de baixo": (800, 0),
    "seguradora": (1200, 0),
    "zelador": (0, 50),
    "condomínio": (0, 30),
    "fornecedora": (0, 15),
}


def melhor_corte(perda, falso):
    conta = {c: fn * perda + fp * falso for c, (fn, fp) in cortes.items()}
    return min(conta, key=conta.get)


for quem, (perda, falso) in paga.items():
    print(f"{quem:17} prefere o corte {melhor_corte(perda, falso)}")
print("a conta do prédio prefere", melhor_corte(2000, 80))
print("com multa de R$ 375 por perda:", melhor_corte(375, 15))
```

```svg alt="Uma linha com os cortes de 5 a 1. Zelador, condomínio e fornecedora querem o 5; vizinha e seguradora querem o 1; o corte 3 tem a menor soma" legenda="À esquerda, quem só sente o alarme falso. À direita, quem só sente a perda. O círculo verde é o corte que ninguém pediria sozinho."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Cada um puxa o corte para o seu lado</text><path d="M34 128H366" stroke="#a9b7c6" stroke-width="4"/><circle cx="360" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="360" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><circle cx="280" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="280" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="200" cy="128" r="17" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="200" y="134" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><circle cx="120" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="120" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><circle cx="40" cy="128" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="134" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">5</text><text x="24" y="54" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">querem o corte 5</text><text x="24" y="75" font-size="15" fill="#e6edf3" text-anchor="start">zelador, condomínio</text><text x="24" y="96" font-size="15" fill="#e6edf3" text-anchor="start">e fornecedora</text><text x="376" y="54" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">querem o corte 1</text><text x="376" y="75" font-size="15" fill="#e6edf3" text-anchor="end">vizinha e seguradora</text><text x="200" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">corte 3: menor conta somada</text><text x="24" y="204" font-size="15" fill="#a9b7c6" text-anchor="start">apita menos</text><text x="376" y="204" font-size="15" fill="#a9b7c6" text-anchor="end">apita mais</text></svg>
```

Ninguém prefere o corte 3, que é o melhor para o conjunto. Quem só sente a perda quer que o sensor apite por tudo. Quem só sente o alarme quer silêncio. Não há má-fé em lugar nenhum. **O limiar é uma decisão sobre quem carrega o peso**, e quem controla o botão decide por todos.

Há uma saída que não depende de boa vontade. Se a fornecedora pagar R\$ 375 por vazamento perdido, a preferência dela passa a ser o corte 3. O valor sai da razão entre os danos: $15 \times 2000/80 = 375$. Multiplicar os dois custos pelo mesmo número não muda decisão nenhuma, como Elkan observa para qualquer matriz de custos [@elkan2001, p. 1-2]. A multa não precisa ser do tamanho do teto. Precisa ter a **proporção** certa.

## Quem mexeu no corte?
Em março, a fornecedora do Edifício Jequitibá mandou um e-mail: "atualizamos o sistema e reduzimos os alarmes falsos em 62%". É verdade: de 24 para 9. O corte passou de 3 para 4, à distância. O e-mail não falava dos perdidos. Dois meses depois, a água atravessou o teto de Yara, no terceiro andar.

Na reunião, Yara diz: "vocês desligaram o alarme para ninguém ter trabalho". Edmilson, o zelador, responde: "a senhora não sobe escada às três da manhã". Nair, a síndica, só soube do corte ali. Otto, do suporte da fornecedora, está por telefone.

O que cada um defende, dito com generosidade:

- **Yara** perdeu o quarto por três semanas. Ela tem razão em uma coisa que ninguém confirmou: a mudança troca escadas por tetos.
- **Edmilson** subiu 24 vezes à toa em menos de três anos, sem receber pela noite e sem que alguém registrasse. Quando os alarmes caíram, ele dormiu. Não foi ele quem mudou nada.
- **Otto** atendia reclamações de alarme falso toda semana. De vazamento perdido, não chegava nenhuma: quem perde o teto reclama com a síndica. Pelo que ele via, o corte 4 era uma melhora.
- **Nair** responde pelo prédio e pela taxa mensal. Descobriu em público que uma decisão dela tinha sido tomada por outra pessoa.

Repare no que os dados **não** dizem. Quatro perdidos antes, cinco depois, em dez: a diferença é um caso, e a faixa de cada um é enorme. Ninguém pode provar que o teto de Yara caiu por causa do corte sem olhar a nota daquele dia. O que se pode afirmar é a direção: subir o corte só pode manter ou aumentar as perdas.

| saída | o que ganha | o que se perde |
|---|---|---|
| voltar ao corte 3 hoje, e pronto | a menor conta para o prédio | Edmilson volta a pagar com as noites, e o assunto volta em seis meses |
| ficar no corte 4 | silêncio, e a fornecedora contente | o próximo teto, de alguém que não foi consultado |
| voltar ao 3 e mudar quem paga | a decisão passa a ter dono | a taxa sobe, e a assembleia pode recusar |

A terceira tem quatro partes. A noite do zelador passa a ser paga; por 24 subidas, são R\$ 1.200 em mil dias. A **conta total não muda**: o dinheiro sai da noite dele e entra na taxa de todos. O aviso toca primeiro no apartamento de cima, e o zelador sobe se ninguém responder em dez minutos. O corte só muda com aviso escrito das duas contagens, perdidos e falsos, e com o sim de Nair. E a multa por perda entra no contrato.

**O preço.** Nair precisa pedir mais dinheiro e explicar por quê, a pessoas que nunca subiram a escada nem perderam o teto. Dez minutos de espera são dez minutos de água. E, se a assembleia disser não, a escolha honesta é escrever na ata quem ficou com o custo. Sobre o que a lei exige para trabalho à noite, quem responde é a pessoa que cuida da folha, e não esta aula.

### O que a pesquisa diz sobre essa sala
**O limiar revela um peso.** Andrew Vickers e Elena Elkin partem disso para avaliar modelos em saúde: a chance a partir da qual alguém aceitaria o tratamento diz quanto essa pessoa pesa um dano contra o outro [@vickers2006]. Se cada um na sala tem um peso, pedir "o corte certo" a uma técnica é pedir que ela arbitre em segredo.

**Alarme falso muda quem o ouve, às vezes.** James Bliss, Richard Gilson e John Deaton puseram 138 estudantes em uma tarefa difícil, com alarmes que eram verdadeiros em 25%, 50% ou 75% das vezes. Cerca de 90% deles responderam na mesma proporção em que o alarme costumava estar certo [@bliss1995]. Se valesse para escadas, um sensor com 20% de precisão ensinaria alguém a subir uma vez em cinco.

Christopher Wickens e colegas procuraram o mesmo efeito em controladores de tráfego aéreo em serviço, com 495 alertas reais, 45% deles falsos. Não encontraram. Onde havia mais alerta falso, havia mais alertas sem resposta, e nada indicava que fossem os verdadeiros [@wickens2009]. São profissionais com o radar na frente, que podem conferir o alerta com os próprios olhos. O zelador só tem o apito. A comparação é desta aula: **o alarme falso ensina a ignorar principalmente quem não tem outro jeito de conferir.**

::: exercicio A primeira fala de Nair
Escreva o que Nair diz depois das duas frases, em até cinco frases. Ela precisa responder a Yara, a Edmilson e a Otto sem escolher um culpado.
:::
::: solucao
Uma versão: "Yara, o corte mudou em março, eu não sabia, e devia saber; a responsabilidade de decidir isso é minha. Edmilson, você subiu 24 vezes à toa sem receber, e isso também passou por mim. Otto, preciso da nota do sensor no dia da água e das duas contagens, perdidos e falsos, nos cortes 3 e 4. Até a assembleia, voltamos ao corte 3, e a noite do Edmilson passa a ser paga já. Trago as três opções com o custo de cada uma, e quem paga, por escrito."

**Correção, de 0 a 5.** Assume a parte dela sem se castigar (1). Trata a noite do zelador como custo, com número (1). Pede o dado que falta, as duas contagens, e não uma opinião (1). Diz o que vale até decidir (1). Não promete que o corte 3 teria salvado o teto (1). Se ela não pode autorizar o pagamento sozinha, a frase honesta é "vou pedir a autorização hoje".
:::

**Um degrau acima.** Quem é principal procura, em todo sistema que avisa, quem consegue mudar o corte e se essa pessoa sente os dois erros. Uma diretora da fornecedora olharia para dentro: ela mede o suporte pelo número de reclamações, e só um dos dois erros reclama com o suporte. Otto fez o que o painel dela pedia. Enquanto o painel for esse, a próxima atualização também vai "reduzir alarmes".

# quebre
## A casa da matriz que ninguém visitou
Trocar os argumentos deixa uma pista: 24 perdidos onde só havia dez. Há um defeito sem pista.

Quando o sensor apita, alguém sobe e descobre a verdade. Quando ele fica quieto, ninguém sobe. Os 4 perdidos só são conhecidos **porque o teto caiu**. As 966 casas "secas" são, na maior parte, casas não visitadas.

Suponha que Nair mande olhar 100 dias quietos sorteados, com um medidor de parede, e ache 1 vazamento lento. Um em cem, aplicado a 970 dias quietos, dá 9,7 vazamentos, e não 4. A cobertura estimada cai de 60% para $6/(6 + 9{,}7) = 38\%$.

```svg alt="Mil dias se dividem em 30 avisos, todos visitados, e 970 silêncios, quase nenhum visitado; só 4 perdas são conhecidas" legenda="A caixa tracejada é a parte que ninguém conferiu. As taxas que usam essa caixa são suposições até alguém visitar uma amostra."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A matriz só conhece o que alguém foi olhar</text><rect x="130" y="38" width="140" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">1.000 dias</text><path d="M160 74L96 98M240 74L300 98" stroke="#a9b7c6" stroke-width="2"/><rect x="12" y="98" width="170" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="97" y="123" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">30 avisos</text><text x="97" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">todos visitados</text><rect x="196" y="98" width="192" height="62" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="292" y="123" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">970 silêncios</text><text x="292" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">quase nenhum visitado</text><text x="97" y="190" font-size="15" fill="#facc15" text-anchor="middle">6 com água</text><text x="97" y="211" font-size="15" fill="#facc15" text-anchor="middle">24 secos</text><text x="292" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">4 conhecidos: o teto caiu</text><text x="292" y="211" font-size="15" fill="#fb8b8b" text-anchor="middle">e os outros?</text></svg>
```

E a incerteza é maior ainda. Um em cem tem faixa de Wilson de 0,2% a 5,5%. Isso dá entre 2 e 53 vazamentos silenciosos, e uma cobertura entre 10% e 77%. A amostra não resolveu a dúvida. Mostrou o tamanho dela.

Colin Begg e Robert Greenes descreveram o problema em exames, em 1983: avaliar só quem teve o resultado confirmado pode distorcer muito as taxas, e a correção exige supor **como** os casos foram escolhidos para confirmação [@begg1983]. Vale para fraude, em que só se investiga o que foi marcado; para contratação, em que só se conhece o desempenho de quem entrou; e para mensagens urgentes, em que a perdida só aparece se alguém reclamar.

A regra prática: **todo sistema que avisa precisa de um orçamento para olhar o silêncio.** Sorteie, por mês, alguns casos em que ele não disse nada. Sem isso, a cobertura do relatório é um teto otimista.

## Um erro pequeno na verdade estraga a linha rara
A coluna "aconteceu" também é preenchida por alguém. Suponha que, em 1% dos dias secos, quem anotou confundiu condensação com vazamento. Um por cento parece pouco. São 9,9 dias, quase o mesmo tanto dos dez vazamentos verdadeiros.

O sensor continua igual. Ele apita nesses dias falsos com a mesma chance dos outros dias secos, 2,4%. A cobertura medida passa a ser $(6 + 0{,}24)/(10 + 9{,}9) = 31\%$. O relatório diz que o sensor piorou pela metade, e quem piorou foi a caneta.

::: teorema O rótulo errado pesa conforme a raridade
Sejam $\pi$ a frequência do caso, $s$ a cobertura e $f$ a taxa de alarme falso. Se uma fração $e$ dos negativos é anotada como positiva, sem relação com o aviso, a cobertura medida é
$$ \frac{\pi s + (1-\pi) e f}{\pi + (1-\pi) e} $$
:::
::: demonstracao
Entre os casos anotados como positivos há dois grupos: os verdadeiros, em proporção $\pi$, avisados com chance $s$; e os trocados, em proporção $(1-\pi)e$, avisados com chance $f$. A cobertura medida é a parte avisada desse total.
:::

É uma média entre $s$ e $f$, e o peso de $f$ cresce quando $\pi$ é pequeno. Por isso o mesmo descuido de anotação é inofensivo em um problema equilibrado e devastador em um caso raro. Antes de culpar o sensor, releia **todos** os positivos: são poucos, e são eles que decidem.

## Uma cidade paga pelo alarme sem dono
Em Chicago, sensores nos postes avisam a polícia quando ouvem o que parece um tiro. O órgão de controle da prefeitura analisou 50.176 alertas confirmados pela empresa, de janeiro de 2020 a maio de 2021. Em 9,1% deles, a resposta da polícia encontrou evidência de crime com arma [@oig2021, p. 3].

Leia com os cuidados desta aula. **O denominador:** 16,6% dos alertas não tinham o desfecho registrado. Contando só os registrados, são 10,9% [@oig2021, p. 14]. **A verdade:** "não achou evidência" não é o mesmo que "não houve tiro"; alguém pode ter atirado e ido embora. Os 9,1% são a parte **confirmada**, e a precisão real fica em algum lugar acima. **A casa vazia:** o relatório não tem como dizer quantos tiros o sistema não ouviu.

E quem paga? O órgão leu 72 registros de abordagem ligados ao assunto. Em 10, os policiais citavam a frequência de alertas na região como um dos motivos da abordagem ou da conduta, e não um alerta específico [@oig2021, p. 19]. Um alarme falso isolado custa uma viagem. Somados e sem conferência, os alarmes viram **uma característica do bairro**, e quem mora ali carrega o custo. São poucos registros, escolhidos por palavra-chave, e o relatório não os generaliza. Mesmo assim, eles mostram um caminho que nenhuma matriz registra: o erro que alimenta a decisão seguinte.

## Uma cidade muda o corte às claras
Os bombeiros de Londres tinham o problema de Edmilson em escala. De abril de 2022 a março de 2023, foram a 47.000 alarmes falsos. Dos avisos vindos de alarmes automáticos, 98% eram falsos na chegada, e cerca de meio por cento virava incêndio registrado [@lfb2024doc, p. 3 do arquivo]. O custo não era só tempo: entre abril de 2022 e outubro de 2023, os carros se envolveram em 127 colisões a caminho desses avisos [@lfb2024doc, p. 5 do arquivo].

Desde 29 de outubro de 2024, eles não vão mais, durante o dia, a alarmes automáticos na maioria dos prédios comerciais, a menos que uma pessoa ligue confirmando [@lfb2024]. É uma mudança de corte: exige-se um segundo sinal.

O que torna o caso útil é o modo:

- **O corte não é o mesmo para todos.** Casas, escolas, hospitais e lares de idosos continuam atendidos sempre, e à noite todos os prédios são [@lfb2024]. Onde a perda recai sobre quem está dormindo ou não consegue sair, aceita-se mais alarme falso.
- **Houve consulta.** Foram 261 respostas. Metade disse não ter preocupação, e quase um terço disse ter [@lfb2024doc, p. 4 do arquivo].
- **A objeção ficou escrita.** Alguém da corporação respondeu que, na maioria dos alarmes que atende, os funcionários do prédio não sabem lidar com a situação sozinhos. A resposta oficial foi que o treinamento é obrigação de quem administra o prédio [@lfb2024doc, p. 39 do arquivo].

As duas frases podem ser verdadeiras. O custo mudou de mãos: saiu do bombeiro e foi para a recepção. Quem aprovou o disse em público, com número, exceção e responsável. **Não elimina a injustiça possível. Permite discuti-la.** O documento foi escrito por quem propunha a mudança, e não encontramos, nesta busca, uma avaliação independente do resultado.

## Três matrizes que enganam sem erro de conta
- **A média de grupos diferentes.** Um corte só, dois prédios: no novo, quase todo aviso é falso; no antigo, muitos vazamentos passam. A matriz somada parece razoável, e nenhum dos dois é atendido. Faça uma por grupo. O que fazer quando os grupos são de pessoas está em [aula:justica].
- **A classe que some.** Com cinco categorias, a matriz tem 25 casas. A média pelo total de casos é dominada pela categoria comum; a média por categoria dá o mesmo peso à rara. Opitz mostra que o próprio nome "macro F1" cobre fórmulas diferentes, e que uma equipe já foi prejudicada por usar a outra [@opitz2024, p. 9]. Escreva a fórmula. Melhor ainda: mostre a matriz, e leia as casas fora da diagonal, que dizem **qual** categoria é tomada por qual.
- **O conjunto equilibrado de propósito.** Para treinar, alguém montou metade vazamento e metade seco. Nele, a precisão do sensor seria $0{,}6/(0{,}6 + 0{,}024) = 96\%$. No prédio, é 20%. Um conjunto equilibrado serve para estimar cobertura. A precisão precisa voltar à proporção do uso, pela fórmula de "Veja rodar".

# agora
## Exercícios, da tabela à demonstração
::: exercicio 1. Por cento de quê?
Um filtro leu 5.000 mensagens. Eram 200 golpes. Ele marcou 260 mensagens, e 150 eram golpe. (a) Monte a matriz. (b) Calcule cobertura, precisão, taxa de alarme falso e parte falsa dos avisos. (c) Escreva uma frase para quem atende a fila e outra para quem recebe mensagens.
:::
::: solucao
(a) $VP = 150$, $FN = 50$, $FP = 110$, $VN = 4.690$. (b) Cobertura $150/200 = 75\%$; precisão $150/260 = 58\%$; taxa de alarme falso $110/4.800 = 2{,}3\%$; parte falsa dos avisos $110/260 = 42\%$. (c) Para a fila: "de cada dez mensagens que você abrir, cerca de quatro não são golpe". Para quem recebe: "um em cada quatro golpes ainda chega até você; continue desconfiando". A taxa de 2,3% não aparece em nenhuma das duas, porque não responde à pergunta de ninguém ali.
:::

::: exercicio 2. A promessa do fornecedor
O contrato promete "cobertura de 90%". No primeiro trimestre, o sistema achou 11 de 14 casos, 79%. (a) A promessa foi quebrada? (b) E se tivesse achado 110 de 140? (c) O que você escreveria no contrato no lugar dessa frase?
:::
::: solucao
(a) A faixa de Wilson para 11 em 14 vai de cerca de 52% a 92%. Ela contém 90%: os dados não provam a quebra, e também não a afastam. (b) Para 110 em 140, vai de 71% a 85%. Fica toda abaixo de 90%. (c) Algo que se possa verificar: "a cada semestre, sorteiam-se casos até reunir 100 verdadeiros; se o limite de cima da faixa de 95% ficar abaixo de 90%, a multa se aplica". E quem sorteia não pode ser quem vende.
:::

::: exercicio 3. O corte que cada um quer
No prédio de "Linha a linha", a seguradora propõe pagar as noites do zelador se o corte passar para 2. (a) Quanto ela economiza em mil dias, em relação ao corte 3? (b) Quanto paga pelas noites? (c) O acordo interessa a ela? E ao condomínio?
:::
::: solucao
(a) Os perdidos caem de 4 para 2, e ela poupa duas vezes R\$ 1.200, ou R\$ 2.400. (b) São 90 visitas à toa a R\$ 50: R\$ 4.500. (c) Para ela, não: gasta R\$ 4.500 para poupar R\$ 2.400. Poderia oferecer até R\$ 2.400. O condomínio veria os R\$ 30 por visita subirem de R\$ 720 para R\$ 2.700. A vizinha pouparia R\$ 1.600. Somando tudo, o corte 2 custa R\$ 1.280 a mais que o 3. Nenhuma redistribuição torna vantajoso para todos um corte que piora a soma.
:::

::: exercicio 4. Demonstração: a precisão não cabe em dois números sem o terceiro
Mostre que, para qualquer cobertura $s$ e taxa de alarme falso $f$, ambas entre 0 e 1 e sem incluir os extremos, a precisão pode assumir **qualquer** valor entre 0 e 1, conforme a frequência $\pi$.
:::
::: solucao
Escreva a precisão como razão entre avisos certos e falsos: $\frac{q}{1-q} = \frac{\pi}{1-\pi}\cdot\frac{s}{f}$. Fixe um alvo $q$ entre 0 e 1. Como $s/f$ é positivo, a equação pede $\frac{\pi}{1-\pi} = \frac{q}{1-q}\cdot\frac{f}{s}$, um número positivo. A função $\pi/(1-\pi)$ cresce de 0 a infinito quando $\pi$ vai de 0 a 1, e assim existe um único $\pi$ que serve. Consequência: um folheto com cobertura e taxa de alarme falso, e sem a frequência do seu caso, não diz **nada** sobre quantos avisos serão verdadeiros.
:::

::: exercicio 5. Quando o silêncio é barato de olhar
Você pode visitar 60 dias quietos sorteados. Não acha nenhum vazamento. (a) Qual é o limite de cima, por Wilson? (b) O que isso diz sobre a cobertura, com 6 vazamentos achados e 970 dias quietos? (c) Sua conclusão para a reunião, em uma frase.
:::
::: solucao
(a) $3{,}84/(60 + 3{,}84) = 6\%$. (b) Até $0{,}06 \times 970 \approx 58$ vazamentos silenciosos seriam compatíveis, e a cobertura poderia ser tão baixa quanto $6/64 = 9\%$. (c) "Olhamos 60 dias e não achamos nada, o que é bom sinal; é pouco para afirmar que o sensor pega quase tudo, e com 300 visitas poderíamos dizer bem mais." A conta usa só o sorteio; os 4 tetos que caíram já garantem que o número não é zero.
:::

## Um caso de qualificação
::: exercicio Três propostas para a mesma fila
Uma cooperativa de entregas usa um alerta de "endereço suspeito", que segura o pacote até alguém ligar. Dados de um mês, 20.000 pacotes:

- 400 alertas; 60 eram endereços errados de verdade;
- 25 pacotes sem alerta voltaram por endereço errado;
- um pacote segurado à toa atrasa um dia; um que volta custa R\$ 45 e três dias;
- cada ligação leva 6 minutos, e duas pessoas fazem todas;
- um terço dos alertas vem de um bairro com ruas sem placa, onde ficam 8% das entregas;
- a proposta A sobe o corte: 150 alertas, 40 certos. A proposta B desce: 1.100 alertas, 75 certos. A proposta C mantém o corte e manda uma mensagem automática antes da ligação;
- a diretora quer "o maior F1".

Escreva a recomendação em uma página. Diga o que os dados não permitem afirmar.
:::
::: solucao
**As contas.** Hoje: 60 certos, 340 falsos, 25 perdidos; cobertura de $60/85 = 71\%$, com faixa de 60% a 79%; precisão de 15%; $F1 = 0{,}25$. Em A: 110 falsos, 45 perdidos, $F1 = 0{,}34$. Em B: 1.025 falsos, 10 perdidos, $F1 = 0{,}13$. O F1 escolhe A.

**O que o F1 esconde.** Compare hoje com A. Cada devolução que o corte de hoje evita a mais custa $230/20 = 11{,}5$ pacotes atrasados e mais de uma hora de ligação. Uma devolução custa R\$ 45 e três dias. Por essa conta, A é melhor, e o F1 acertou por um motivo que não conhece. Se a devolução custasse R\$ 300, ele escolheria A do mesmo jeito, e poderia estar errado. Em B, são 70 horas a mais de ligação para evitar 15 devoluções, ou R\$ 675: difícil de defender.

**O que falta saber.** Os 25 perdidos são os que **voltaram**. Um pacote entregue ao vizinho errado e nunca devolvido não aparece. Um sorteio de entregas sem alerta diria quantos são. As contagens de A e B vieram dos mesmos pacotes ou de outro mês? Se de outro, a comparação mistura as duas coisas.

**O bairro.** Um terço dos alertas em 8% das entregas dá uma taxa de alerta mais de quatro vezes maior que a média. Pode haver mais erro de verdade ali, ou o sistema pode tratar "rua sem placa" como suspeita. Uma matriz só desse bairro responde. Se a precisão ali for menor, moradoras esperam mais por um defeito do cadastro da cidade.

**Recomendação defensável:** A, com um sorteio mensal de entregas sem alerta para descobrir o que se perdeu. Outra, também defensável: C por um mês, com o corte de hoje, porque a mensagem barateia o alarme falso e isso muda a conta; meça quantas pessoas respondem em cada bairro.

**À diretora.** "O F1 aponta a proposta A, e age como se um pacote perdido valesse uns cinco alarmes falsos. Quanto vale para nós? Com a sua resposta, a conta escolhe, e continua valendo se o preço da devolução mudar."

**Critérios, de 0 a 10.** Monta as três matrizes sem erro (2). Dá a faixa da cobertura (1). Traduz o F1 em preço ou diz que ele esconde um (2). Percebe que os perdidos conhecidos são só os que voltaram (2). Abre a matriz do bairro e diz quem espera (2). Responde à diretora com uma pergunta que ela sabe responder (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** A mesma matriz leva a decisões diferentes conforme a frase usada para "alarme falso"?

**Método.** Sorteie 120 pessoas em três grupos. Todas veem o mesmo sensor. O primeiro grupo lê "2,4% de alarme falso"; o segundo, "8 em cada 10 avisos são falsos"; o terceiro, a matriz com as quatro contagens. Pergunte se instalariam o sensor e quantas visitas à toa esperam em mil dias. Registre as perguntas antes de começar.

**Ameaça à validade.** Imaginar um sensor não é subir a escada. Repita com um grupo que atende alertas no trabalho. E 40 pessoas por grupo só enxergam diferenças grandes: calcule antes qual é a menor que você conseguiria ver.

# lembrar
## O que está firme e o que não está
| afirmação | força | por quê |
|---|---|---|
| subir o corte nunca reduz os perdidos | demonstrada | os avisos do corte alto estão contidos nos do baixo |
| a fórmula ingênua falha com poucos casos | demonstrada | a conta exata está nesta aula |
| toda nota única embute um preço | demonstrada para F1 e custo | as duas desigualdades têm a mesma forma |
| muito alarme falso faz a pessoa ignorar o verdadeiro | depende | visto com estudantes em laboratório; não visto em controladores aéreos |
| sem olhar o silêncio, a cobertura engana | alta | descrita desde 1983; o tamanho muda em cada caso |

## Três perguntas em aberto
::: aberto Quando o alarme falso ensina a ignorar?
Bliss e Wickens chegaram a respostas opostas em situações diferentes. A hipótese desta aula é que pesa poder conferir por outro meio. **Como investigar:** em um mesmo serviço, dar a metade das pessoas uma forma rápida de conferir, por sorteio, e comparar as respostas aos alertas verdadeiros. **Ameaça:** alertas verdadeiros são raros, e o estudo pode terminar com uma dúzia.
:::
::: aberto Como somar danos de pessoas diferentes?
Dinheiro soma teto com noite mal dormida e dá um número. A soma aceita que alguém perca sempre, desde que outra pessoa ganhe mais. Não encontramos, nesta busca, uma regra aceita para escolher o limiar quando quem paga e quem decide são diferentes. **Como investigar:** comparar limiares escolhidos por um grupo com todos os afetados com os escolhidos só por quem opera. **Ameaça:** quem aceita participar costuma ser quem já tinha voz.
:::
::: aberto Quantos silêncios conferir por mês?
Conferir o silêncio custa, e a informação cai com o tempo. **Como investigar:** simular, com as suas taxas, quanto a faixa da cobertura encolhe por visita. **Ameaça:** a conta supõe sorteio, e visita marcada com quem está em casa não é sorteio.
:::

## O que faria esta aula mudar de conselho
- Evidência de que grupos treinados leem precisão e cobertura sem confundir os denominadores. As frases com contagens inteiras deixariam de ser tão necessárias.
- Uma avaliação independente em Londres que mostrasse mais danos em prédios comerciais depois da mudança. O exemplo continuaria bom em transparência e ruim em resultado, e os dois ensinam.

## Para a segunda-feira
1. Pegue um alerta que você recebe. Escreva as quatro contagens. Se faltar uma, descubra qual.
2. Ponha a faixa ao lado de cada taxa, e o número de baixo da divisão ao lado da faixa.
3. Faça a lista de quem paga cada erro. Marque quem não está na sala.
4. Descubra quem consegue mudar o corte, e se é preciso avisar alguém.
5. Pergunte quando foi a última vez que alguém olhou um caso em que o sistema ficou quieto.
6. Troque "alarme falso de 2%" por "de cada dez avisos, tantos são falsos".

Quando não usar: se cada caso é único e o dano é irreparável, a matriz descreve o passado e não autoriza a próxima decisão. Ali a conversa é sobre não automatizar. A lista de prontidão de um fluxo inteiro está em [aula:projeto12].
