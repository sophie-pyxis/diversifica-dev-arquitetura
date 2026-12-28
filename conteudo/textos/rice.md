# ideia
## O exemplo original termina com a ideia menos comprovada em primeiro lugar
O RICE nasceu na Intercom, uma empresa de software de atendimento. Sean McBride publicou a fórmula em janeiro de 2018, com quatro fatores, duas escalas prontas e três projetos de exemplo [@mcbride2018]. Os projetos merecem uma conta que a página não faz.

| Projeto | Alcance | Impacto | Confiança | Esforço | Nota |
|---|---|---|---|---|---|
| 1 | 450 | 3 | 100% | 2 | 675 |
| 2 | 2.000 | 1 | 80% | 4 | 400 |
| 3 | 800 | 2 | 50% | 1 | **800** |

A coluna da nota é nossa; os outros números são da página. O projeto 1 tem medida de alcance, pesquisa de impacto e estimativa da engenharia. O projeto 3 recebeu 50% porque, nas palavras parafraseadas da fonte, alcance e impacto podem ser menores e o esforço pode ser maior. **O projeto 3 ganha.** O fator criado para frear entusiasmo sem prova não impediu que a ideia com menos prova liderasse o exemplo que o apresenta.

```svg alt="Três barras em ordem: projeto 3 com nota 800 e confiança 50%; projeto 1 com 675 e 100%; projeto 2 com 400 e 80%" legenda="Os três projetos da página que apresentou o RICE, com a nota calculada pela aula. A ideia com menos prova fica em primeiro."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">projeto 3</text><rect x="110" y="34" width="216.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="55" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">800</text><text x="334.0" y="55" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">50%</text><text x="20" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">projeto 1</text><rect x="110" y="96" width="182.25" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="117" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">675</text><text x="300.25" y="117" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">100%</text><text x="20" y="178" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">projeto 2</text><rect x="110" y="158" width="108.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="118" y="179" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">400</text><text x="226.0" y="179" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">80%</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">na barra, a nota; ao lado, a confiança</text></svg>
```

Isso não é um erro da fonte, e pode até ser a escolha certa. O projeto 3 é barato, e um mês de trabalho compra a resposta. Mas mostra o tamanho do que um número só deixa de dizer. Quem recebe "800, 675, 400" não tem como saber que o primeiro lugar é uma aposta e o segundo, uma quase certeza.

## O que a nota mede, quando mede alguma coisa
McBride diz o que a conta representa: impacto total por tempo trabalhado [@mcbride2018]. A frase tem um significado exato, desde que duas condições valham.

::: definicao A nota como estimativa de uma razão
Seja $G$ a soma dos efeitos de uma ideia sobre todas as pessoas alcançadas em um período, e $E$ o trabalho necessário. O **valor verdadeiro** da ideia é $V = G/E$, desconhecido. A **nota** é um palpite sobre $V$. A **faixa** descreve o que ainda se considera possível para $V$. A **chance de troca** entre duas ideias é a probabilidade de que a de nota menor tenha o valor verdadeiro maior.
:::

A primeira condição é que o impacto seja a **média entre as pessoas alcançadas**. A soma dos efeitos individuais é igual ao número de pessoas vezes o efeito médio, sempre. Se o impacto anotado for o da cliente mais entusiasmada, a multiplicação perde o sentido. Celina percebeu isso na reunião: "impacto 1 para quem?".

A segunda é que a escala de impacto seja proporcional, de modo que 2 represente o dobro do efeito de 1. A escala vai de 0,25 a 3, e nada na folha garante essa proporção. Voltaremos a isso.

## A confiança tem três leituras, e cada uma é uma conta diferente
O C da sigla parece o fator mais claro e é o mais ambíguo. As fontes não concordam sobre o que ele é.

1. **Força da prova.** Para McBride, é quanto apoio existe para as estimativas, em três degraus: 100%, 80% e 50% [@mcbride2018]. O guia da Atlassian segue a mesma linha e avisa que os números expressam confiança e **não são probabilidades exatas** [@atlassian2026].
2. **Chance de dar certo.** Muita gente lê 50% como "metade das vezes não funciona". É a leitura natural de uma porcentagem, e nesse caso multiplicar dá o valor esperado.
3. **Freio contra a própria empolgação.** O palpite é puxado para baixo porque palpites bons demais costumam ser exagerados. É uma ideia estatística respeitável, com fórmula própria, demonstrada mais adiante.

A escala também muda de autor para autor. No medidor de Itamar Gilad, que usa o ICE com notas de 0 a 10, a opinião da própria equipe somada à dos chefes e à moda do mercado vale **0,1 em 10** [@gilad2026]. Na escala da Intercom, o degrau mais baixo nomeado é 50%, e abaixo dele há só um aviso de aposta arriscada. Entre 0,01 e 0,50 há cinquenta vezes de distância para a mesma falta de prova.

Perguntar à equipe "o que o nosso 50% quer dizer?" costuma render mais que uma rodada inteira de notas.

## Um palpite único tem probabilidade?
Por trás das três leituras há uma pergunta de cem anos. Em 1921, o economista Frank Knight separou **risco** de **incerteza**. No risco, a chance é conhecida, por cálculo ou por contagem de casos parecidos. Na incerteza, não existe base válida para reunir casos: cada decisão de negócio é única demais. O que temos ali é **estimativa**, um julgamento que pode errar sem que saibamos quanto [@knight1921, cap. 7 e 8].

Levado ao pé da letra, isso derrubaria a coluna C. Uma ideia nova nunca foi feita, e "50%" não conta nada. Mas o próprio Knight abre duas portas. A primeira: diante de um caso isolado, quem decide age como se a sua confiança fosse uma fração de acertos, e na prática não faz diferença se o número era mensurável. A segunda é a que interessa a uma equipe. O valor de uma estimativa só pode ser determinado de um jeito, **tabulando os casos**, o que transforma o julgamento em estatística. Entre o seguro de vida e a decisão única há todos os graus intermediários.

A leitura que fazemos para o RICE: o 50% de quem nunca conferiu nada é incerteza vestida de porcentagem. O 50% de quem tem quarenta entregas anotadas, com metade delas dando certo nesse degrau, é risco. A fórmula é a mesma, e o que mudou foi o caderno. A escola da análise de decisão, a de Smith e Winkler, discorda de Knight em um ponto: para ela, toda crença pode ser tratada como probabilidade e corrigida com a experiência. No dia a dia da equipe, as duas escolas pedem o mesmo: **anote e confira**.

## O ICE é parente, e tem duas contas com o mesmo nome
O ICE usa impacto, confiança e facilidade. A criação é atribuída a Sean Ellis, para ordenar experimentos de crescimento [@gilad2026]. Duas diferenças importam.

**Falta o alcance.** O impacto precisa embutir quantas pessoas são atingidas. Quem esquece compara um efeito forte em poucas com um fraco em muitas sem perceber.

**Há duas fórmulas em uso.** Gilad multiplica os três valores. Outras equipes tiram a média. As duas podem inverter a ordem:

| Ideia | Impacto | Confiança | Facilidade | Média | Produto |
|---|---|---|---|---|---|
| Atalho no menu | 9 | 2 | 9 | **6,7** | 162 |
| Busca melhor | 6 | 6 | 6 | 6,0 | **216** |

Na média, um 9 compensa um 2. No produto, um valor baixo derruba tudo. São duas opiniões sobre o que fazer com um ponto fraco, e a escolha costuma ser feita por quem montou a planilha, sem aviso.

## O parente mais velho cuida de vidas
Dividir efeito por custo para escolher sob orçamento curto é muito anterior ao software. A economia da saúde faz isso há décadas com o nome de **análise de custo-efetividade**: quanto custa cada ano de vida ganho, ajustado pela qualidade. A comparação ajuda porque essa área já topou com os problemas que o RICE encontra hoje: como tratar a incerteza, o que fazer com quem é minoria, quando deixar a razão de lado.

No Brasil, a comissão que recomenda tecnologias ao SUS discutiu em 2022 um valor de referência para essa razão. Os membros presentes concordaram, todos, com uma frase que cabe em qualquer planilha de priorização: a razão deve existir como parâmetro, e **não deve ser isolada** dos demais fatores [@conitec2022, p. 7]. Vamos voltar a esse documento quando a questão for quem perde com a nota.

A família tem outros membros neste curso. A matriz de duas perguntas está em [aula:impactoesforco], a divisão pelo custo de esperar em [aula:wsjf], o teste de ordem com notas próximas em [aula:wsjfconta] e a escolha entre métodos em [aula:metodosprio]. Esta aula cuida de uma coisa só: a incerteza que a nota esconde e o que fazer com ela.

# imagine
## O que a neblina ensina e o que ela esconde
A imagem acerta no principal: 47 minutos e "entre meia hora e duas horas" podem vir da mesma guia, com o mesmo conhecimento. A segunda frase informa mais. Acerta também em um ponto que passa despercebido: a guia **sabia** da neblina. Ela não mentiu. Respondeu à pergunta que lhe fizeram.

A imagem engana em três pontos. **A neblina do morro é igual para todos os caminhos.** Entre duas ideias, uma pode estar em céu limpo e a outra no escuro. **O erro da guia vai para os dois lados.** Os erros de quem propõe uma ideia têm lado: alcance e impacto costumam sair altos, e esforço, baixo. **O topo existe.** Uma ideia pode não ter topo nenhum, porque o efeito verdadeiro dela pode ser zero.

Esse terceiro ponto é o que mais muda as contas desta aula. Alargar a faixa em volta de 47 minutos nunca inclui a possibilidade de o morro não estar lá.

# preveja
## Especialistas quase não acertam qual ideia vai funcionar
Uma rede de academias dos Estados Unidos testou ao mesmo tempo 54 programas de incentivo com mais de 61 mil pessoas. Depois, os pesquisadores pediram previsões a três grupos que não conheciam o resultado: 301 pessoas de um painel na internet, 156 docentes de saúde pública e 90 profissionais de empresas de ciência do comportamento.

A correlação entre o efeito previsto e o observado foi de **0,02**. Docentes e profissionais, em separado, tiveram correlações ligeiramente negativas, sem significância. As previsões também foram, em média, **9,1 vezes** otimistas demais [@milkman2021, p. 7]. O erro de tamanho incomoda menos que o de ordem. Se todas as notas fossem nove vezes altas demais, a fila continuaria certa. Com correlação perto de zero, a fila é um sorteio com casas decimais.

::: limite Até onde isso vale para um produto
Os programas eram parecidos entre si, e distinguir irmãos é mais difícil que distinguir uma ideia boa de uma absurda. O público é o de uma rede de academias, e as previsões foram feitas por quem não trabalhava lá. O estudo mede a previsão de efeitos pequenos em um comportamento difícil de mudar.
:::

## A maioria das ideias não melhora o que prometeu melhorar
Ron Kohavi e Roger Longbotham resumem anos de experimentos controlados na Microsoft: só **um terço** das ideias testadas melhorou a medida que deveria melhorar. Em produtos já muito ajustados, como o buscador, a proporção é menor [@kohavi2023, p. 3]. Todas essas ideias tinham passado por alguém que acreditava nelas.

A consequência para a planilha é direta. Quem escreve "impacto 1, médio" para dez ideias está dizendo que as dez funcionam. O histórico desse tipo de produto diz que seis ou sete delas vão dar zero ou piorar. O número mais provável do impacto de uma ideia nova, em muitos casos, é **zero**, que não existe na escala.

## A experiência ajuda quando é experiência com o resultado
Stefano DellaVigna e Elizabeth Linos compararam previsões com 126 experimentos. Nos testes feitos por duas equipes de governo nos Estados Unidos, o efeito médio foi de 1,4 ponto percentual. As pessoas que responderam à pesquisa previram, na mediana, 4 pontos. Quem nunca havia feito um experimento de campo previu 5. Quem trabalhava nessas equipes, e via os resultados chegarem, previu **1,95** [@dellavigna2020, p. 20].

O detalhe mais útil vem em seguida. As mesmas equipes, tão boas em prever os próprios resultados, erraram para baixo os resultados publicados em revistas. Cada grupo generaliza o que costuma ver [@dellavigna2020, p. 20-21].

Isso sugere o que treinar. Anos de carreira não melhoram o palpite. Ver o palpite **confrontado com o resultado**, muitas vezes, melhora. Uma equipe que nunca volta para conferir o impacto que previu tem dez anos de tempo de casa e nenhum de experiência em prever.

## O alcance também é um palpite, e costuma sair alto
Alcance parece o fator objetivo, porque vem de um painel. Vale para quem já passa pela tela. Para algo novo, é previsão de demanda, e há dados sobre isso em um setor que mede bem: transporte. Bent Flyvbjerg, Mette Skamris Holm e Søren Buhl reuniram 210 obras de 14 países, o Brasil entre eles. Em nove de cada dez projetos ferroviários, a previsão de passageiros foi maior que o uso real, com excesso médio de **106%**. Nas rodovias, metade dos projetos errou por mais de 20%, para os dois lados. Em trinta anos, a precisão não melhorou [@flyvbjerg2005, p. 3].

O contraste entre trilho e estrada importa. A mesma profissão, com métodos parecidos, erra com lado em um caso e sem lado no outro. Os autores ligam parte da diferença a incentivos: quem precisa que a obra seja aprovada prevê muita gente. Pergunte de cada alcance da folha: **quem deu este número precisava que ele fosse grande?**

O esforço tem o mesmo problema, com sinal trocado, e as faixas dadas por especialistas costumam ser estreitas demais para a confiança que declaram [@jorgensen2004]. Como construir uma faixa honesta é assunto de [aula:faixa].

# rodar
## Faixas que se cobrem não provam empate
Na reunião da Boa Terra, as duas barras se cobriam quase inteiras, e Tomé escreveu "empate, por enquanto". Foi uma boa frase para parar a reunião. Como conclusão, ela pede mais uma conta.

As pontas da barra juntam o pior de tudo com o pior de tudo. Para a nota do aviso chegar a 80, é preciso que o alcance, o impacto **e** o esforço errem ao máximo, todos contra, ao mesmo tempo. Isso é possível e muito raro. A pergunta útil é outra: em quantos dos mundos possíveis o aviso vale mais que o pedido em grupo?

```svg alt="Aviso: pontas de 80 a 1.280 e 90% entre 210 e 643. Grupo: pontas de 33 a 600 e 90% entre 103 e 328. Pontos em 360 e 300" legenda="A parte cheia mostra onde a nota cai em 90% dos sorteios, com a confiança como desconto. As pontas exigem que tudo dê errado, ou certo, ao mesmo tempo."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><path d="M30 24V176" stroke="#334155" stroke-width="1.5"/><text x="30.0" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M138 24V176" stroke="#334155" stroke-width="1.5"/><text x="137.69230769230768" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">400</text><path d="M245 24V176" stroke="#334155" stroke-width="1.5"/><text x="245.3846153846154" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">800</text><path d="M353 24V176" stroke="#334155" stroke-width="1.5"/><text x="353.0769230769231" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">1.200</text><text x="55.53846153846154" y="40" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">aviso</text><rect x="51.53846153846154" y="48" width="323.0769230769231" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2" opacity="1"/><rect x="86.53846153846155" y="52" width="116.57692307692307" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><circle cx="126.9" cy="61" r="6" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="42.88461538461539" y="114" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">grupo</text><rect x="38.88461538461539" y="122" width="152.65384615384616" height="26" rx="4" fill="#3d2738" stroke="#f472b6" stroke-width="2" opacity="1"/><rect x="57.730769230769226" y="126" width="60.57692307692308" height="18" rx="3" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><circle cx="110.8" cy="135" r="6" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">cheio: 90% dos mundos · contorno: as pontas</text></svg>
```

O programa sorteia vinte mil mundos. Em cada um, tira um valor de cada faixa que a equipe anotou, com mais frequência perto do provável, e compara as duas ideias. Ele faz a conta três vezes, uma para cada leitura da confiança. Os sorteios supõem que os fatores erram de forma independente.

```python rodar
import random

AVISO = {
    "r": (600, 900, 1200),
    "i": (0.5, 1, 2),
    "e": (1.5, 2, 3),
}
GRUPO = {"r": (200, 300, 400), "i": (1, 3, 3), "e": (1, 1.5, 3)}


def sorteia(faixa):
    baixo, provavel, alto = faixa
    return random.triangular(baixo, alto, provavel)


def cru(ideia):
    r, i, e = (sorteia(ideia[k]) for k in "rie")
    return r * i / e


def chances(vezes=20_000):
    conta = {
        "desconto fixo": [0, 0],
        "sem confiança": [0, 0],
        "chance de funcionar": [0, 0],
    }
    for _ in range(vezes):
        a, g = cru(AVISO), cru(GRUPO)
        vale_a, vale_g = (
            random.random() < 0.8,
            random.random() < 0.5,
        )
        pares = [
            (a * 0.8, g * 0.5),
            (a, g),
            (a * vale_a, g * vale_g),
        ]
        for nome, (x, y) in zip(conta, pares):
            conta[nome][0] += x > y
            conta[nome][1] += y > x
    return {n: (a / vezes, g / vezes) for n, (a, g) in conta.items()}


random.seed(20)
print(f"{'leitura da confiança':<22} aviso  grupo  empate")
for nome, (a, g) in chances().items():
    print(f"{nome:<22}{a:>6.0%}{g:>7.0%}{abs(1 - a - g):>8.0%}")
```

```svg alt="Três barras. Com desconto fixo, aviso 92% e grupo 8%. Sem confiança, 66% e 34%. Como chance de funcionar, 67%, 23% e 10% em que nenhum funciona" legenda="Em quantos mundos cada ideia vence. As faixas são as mesmas nas três barras; só muda o que a palavra confiança quer dizer."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">desconto fixo</text><rect x="20" y="36" width="328.2" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="184.1" y="57" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">aviso 92%</text><rect x="351.2" y="36" width="25.8" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="364.09999999999997" y="57" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">8%</text><text x="20" y="94" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">sem confiança</text><rect x="20" y="102" width="234.6" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="137.3" y="123" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">aviso 66%</text><rect x="257.6" y="102" width="119.4" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="317.3" y="123" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">grupo 34%</text><text x="20" y="160" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">chance de funcionar</text><rect x="20" y="168" width="238.20000000000002" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="139.10000000000002" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">aviso 67%</text><rect x="261.20000000000005" y="168" width="79.8" height="30" rx="5" fill="#f472b6" stroke="none" stroke-width="2" opacity="1"/><text x="301.1" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">23%</text><rect x="344.00000000000006" y="168" width="33.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="360.50000000000006" y="189" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">10%</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">azul: aviso · rosa: grupo · cinza: nenhum</text></svg>
```

Primeira surpresa: com a confiança tratada como **desconto fixo**, que é o que a planilha faz, o aviso ganha em 92% dos mundos. As barras se cobriam, e mesmo assim não havia empate nenhum. Segunda surpresa: a vantagem vem quase toda da confiança. Sem ela, a chance cai para 66%. Terceira: se a confiança for lida como **chance de a ideia funcionar**, o aviso fica em 67%, o pedido em 23%, e em 10% dos mundos nenhuma das duas serve para nada.

A mesma folha, com os mesmos números, sustenta "quase certo" e "dois em três". A diferença está em uma palavra que ninguém definiu. Isso é incerteza escondida em sentido forte: ela não está no tamanho das faixas, e sim **no significado de uma coluna**.

E qual frase Tomé deveria levar? "O aviso é o favorito, por cerca de dois para um, porque temos mais prova dele e não porque a nota é maior." É mais fraca que o troféu e mais forte que o empate.

## Multiplicar faixas em uma escala que soma
Dá para fazer uma boa parte disso sem computador. O segredo é trocar "mais ou menos" por "vezes ou dividido por".

Diga que cada fator está certo a menos de um multiplicador. "O esforço pode ser uma vez e meia maior ou menor" vira o multiplicador 1,5. Escreva $f_j$ para o multiplicador do fator $j$, de modo que a verdade fique entre o palpite dividido por $f_j$ e o palpite vezes $f_j$ em 90% dos casos.

::: teorema O multiplicador da nota
Se os logaritmos dos erros forem independentes e normais, a nota tem, com a mesma chance de 90%, o multiplicador

$$ F = \exp\left(\sqrt{(\ln f_1)^2 + (\ln f_2)^2 + \dots + (\ln f_n)^2}\right) $$

e $F$ é menor que o produto $f_1 f_2 \cdots f_n$ sempre que houver mais de um fator incerto.
:::

::: demonstracao
O logaritmo da nota é $\ln r + \ln i + \ln c - \ln e$. Subtrair um erro simétrico equivale a somá-lo, de modo que o erro da nota, em logaritmo, é uma soma de erros independentes. A variância da soma é a soma das variâncias. Para uma normal, o meio intervalo de 90% é 1,645 vezes o desvio, e por isso $\ln f_j = 1{,}645\,\sigma_j$. Logo $(\ln F)^2 = 1{,}645^2 \sum \sigma_j^2 = \sum (\ln f_j)^2$. Como todos os $\ln f_j$ são positivos, $\left(\sum \ln f_j\right)^2 = \sum (\ln f_j)^2 + \text{termos positivos}$, e a raiz da soma dos quadrados é menor que a soma. Exponencie. ∎
:::

Suponha alcance com multiplicador 1,25, impacto com 2 e esforço com 1,5. A nota tem multiplicador $F \approx 2{,}3$. O cálculo pelas pontas daria 3,75. **Uma nota 300 quer dizer, com esses erros, "entre 130 e 690".**

A conta mostra também para onde olhar. A parcela de cada fator na incerteza é o quadrado do logaritmo dele. No exemplo, o impacto responde por 69% do total, o esforço por 24% e o alcance por 7%. Discutir se são 900 ou 950 pessoas é trabalhar nos 7%.

## Quantas vezes maior uma nota precisa ser?
Com o multiplicador na mão, a chance de a nota maior estar com a ideia melhor depende só da **razão** entre as notas. Se as duas têm o mesmo multiplicador $F$ e erros independentes:

$$ \Pr(\text{ordem certa}) = \Phi\left(\frac{1{,}645 \cdot \ln(\text{razão})}{\sqrt{2} \cdot \ln F}\right) $$

onde $\Phi$ é a função que dá a área acumulada da curva normal.

| Razão entre as notas | $F = 1{,}5$ | $F = 2$ | $F = 2{,}3$ | $F = 3$ |
|---|---|---|---|---|
| 1,2 | 70% | 62% | 60% | 58% |
| 1,5 | 88% | 75% | 71% | 67% |
| 2 | 98% | 88% | 83% | 77% |
| 3 | quase 100% | 97% | 94% | 88% |
| 5 | quase 100% | quase 100% | 99% | 96% |

360 contra 300 é uma razão de 1,2. Com o multiplicador do exemplo, a ordem está certa em 60% das vezes, pouco melhor que uma moeda. Para chegar a 80%, uma nota precisa ser 1,8 vez a outra. Para 95%, 3,3 vezes.

Daí sai uma regra de bolso que é desta aula e depende das suposições acima: **abaixo do dobro, a nota não ordena; acima do triplo, provavelmente ordena**. Uma lista de vinte ideias quase nunca tem vinte posições. Tem três ou quatro grupos.

Três avisos sobre a tabela. Ela supõe que os palpites não têm lado, e a seção anterior mostrou que têm. Se todos exagerarem na mesma proporção, a ordem não muda; se cada proponente exagerar no próprio projeto, muda. Ela supõe independência, e duas ideias que dependem do mesmo sistema de pagamento erram juntas, o que torna a **comparação** mais firme. E ela não inclui a possibilidade de o efeito ser zero.

## Erros que andam juntos ajudam a comparar e atrapalham a prometer
A independência é a suposição mais frágil das contas acima. As mesmas pessoas estimam as duas ideias, com o mesmo otimismo, sobre o mesmo sistema. Se $\rho$ é a correlação entre os erros das duas notas, em logaritmo, a variância da diferença passa de $2\sigma^2$ para $2\sigma^2(1 - \rho)$. Com $F = 2{,}3$ e uma razão de 1,5 entre as notas:

| Correlação entre os erros | Chance de a ordem estar certa |
|---|---|
| −0,5: uma sobe quando a outra desce | 68% |
| 0: independentes | 71% |
| 0,5: erram em parte juntas | 79% |
| 0,8: quase o mesmo erro | 90% |

Um erro compartilhado some na comparação. Se todos os esforços saem pela metade, a ordem sobrevive. É por isso que faz sentido a **mesma pessoa** estimar o mesmo fator em todas as ideias: o viés dela se cancela. E é por isso que faz estrago cada proponente estimar a própria ideia: os vieses ficam diferentes e nada se cancela.

Para prometer, o efeito é o contrário. O erro comum não se dilui no conjunto: se o alcance de tudo está inflado, o trimestre inteiro rende menos, e somar dez ideias não protege ninguém. A mesma folha pode ordenar bem e prometer mal.

## O valor "provável" do esforço não é o esforço médio
Rui disse: um mês e meio, se tudo ajudar; três, se não ajudar; um, no melhor caso. O provável é 1,5. A média dos três valores é 1,8, porque há mais espaço para dar errado do que para dar certo. Dividir pelo provável infla a nota.

O efeito tem duas camadas. A primeira é a assimetria: com o provável, o pedido em grupo é dividido por 1,5, e com a média, por 1,8. A segunda é que a média de uma razão não é a razão das médias. Para um número positivo e incerto, a média de $1/E$ é sempre maior ou igual a $1/\mathbb{E}[E]$, pela convexidade da função $1/x$. As duas camadas puxam para lados opostos. No sorteio com as faixas de Rui, a média de $1/E$ foi 0,575, contra 0,667 usando o provável e 0,545 usando o inverso da média.

Para a planilha, o conserto é modesto: anote o esforço com as três pontas e use a **média**, e não o provável. Quem quiser rigor usa o sorteio. Quem não quiser fica com um erro de 5%, em vez de 16%.

::: experimento Ache o multiplicador da sua equipe
Pegue dez entregas do último ano com esforço previsto e realizado. Para cada uma, divida o maior número pelo menor. Ordene as dez razões. A nona é uma estimativa grosseira do multiplicador de 90% do seu esforço. Faça o mesmo com o alcance. Para o impacto você provavelmente não terá o realizado, e essa ausência é o achado mais importante do exercício.
:::

# linhas
## Multiplicar pela confiança tem uma justificativa, e ela cobra um preço
Por que um palpite incerto deveria ser reduzido, e não só cercado de uma faixa? A estatística tem uma resposta. Ela começa com uma suposição modesta: antes de olhar para a sua ideia, você já sabe algo sobre ideias em geral.

::: teorema O palpite encolhido
Seja $v$ o valor de uma ideia, tirado de uma população de ideias com média $\mu$ e variância $\tau^2$. Seja $x = v + \varepsilon$ o palpite, com erro de média zero, variância $\sigma^2$ e independente de $v$. Entre todas as correções lineares do palpite, a que erra menos, em média quadrática, é

$$ \hat{v} = w\,x + (1 - w)\,\mu, \qquad w = \frac{\tau^2}{\tau^2 + \sigma^2} $$
:::

::: demonstracao
Escreva a correção como $a + b\,x$. O erro quadrático médio é $\mathbb{E}[(v - a - b x)^2]$. Para $b$ fixo, o melhor $a$ faz o erro ter média zero: $a = \mu - b\mu$, porque $v$ e $x$ têm a mesma média $\mu$. Substituindo, resta minimizar $\mathrm{Var}(v - b x) = \tau^2 - 2b\,\mathrm{Cov}(v, x) + b^2\,\mathrm{Var}(x)$. Como o erro é independente de $v$, $\mathrm{Cov}(v, x) = \tau^2$ e $\mathrm{Var}(x) = \tau^2 + \sigma^2$. A derivada em $b$ zera em $b = \tau^2/(\tau^2 + \sigma^2) = w$. A segunda derivada é positiva, logo é um mínimo. ∎
:::

Agora compare com o RICE. A confiança $C$ multiplica o palpite: $\hat{v} = C\,x$. É o teorema com $w = C$ e $\mu = 0$. **A planilha supõe que a ideia típica não vale nada** e que o palpite deve ser puxado para zero. Diante de uma taxa de acerto de um terço, a suposição é mais sensata do que parece.

O teorema também dá sentido à escala. Resolva $w = C$ para o tamanho do erro:

| Confiança | Erro do palpite em relação à variação entre ideias |
|---|---|
| 100% | nenhum |
| 80% | metade |
| 50% | igual |
| 20% | o dobro |

Dizer "50%" é afirmar que o palpite erra tanto quanto as ideias diferem entre si. Para muitas equipes isso ainda é otimismo.

O preço aparece quando você olha para o que o fator **não** faz. Ele reduz a nota e não alarga nada. Uma ideia com 50% e outra com 100% podem terminar com a mesma nota 300, a primeira podendo ser 0 ou 600 e a segunda quase certa em 300. Se você só pode escolher uma, a diferença entre as duas é toda a decisão. Por isso a faixa precisa andar ao lado da nota, e não dentro dela.

## Encolher igual para todos pune as ideias raras
O teorema usou correções lineares, e elas são as melhores possíveis quando tudo tem a forma da curva normal. Eduardo Azevedo e colegas mostram que a forma da população importa muito. Em buscadores e redes sociais, há sinais de que poucas ideias concentram grande parte do ganho: a distribuição tem **caudas gordas**. Nesse caso, a regra ótima encolhe com força os resultados pequenos e quase não mexe nos muito grandes, porque um resultado enorme é mais provavelmente real do que sorte [@azevedo2019, p. 44].

Eles falam de resultados **medidos** em experimentos, e não de palpites em planilha. A transposição pede cuidado: um palpite enorme não tem a mesma credibilidade que uma medida enorme. O que sobrevive é um alerta sobre o portfólio. Uma fila ordenada por nota com desconto fixo favorece melhorias pequenas e bem conhecidas e empurra para o fim o que ninguém sabe avaliar. Se o ganho do seu produto vem de poucas ideias grandes, essa fila é uma máquina de não encontrá-las.

O remédio não é aumentar a confiança da ideia ousada. É dar a ela **outra fila**, com verba para testar, em que a pergunta não é "quanto rende?" e sim "quanto custa descobrir?".

## Escolher a maior nota garante decepção
Suponha que a sua equipe não exagera. Em média, os palpites acertam. Ainda assim, a ideia escolhida vai render menos que o prometido, por causa da escolha. James Smith e Robert Winkler deram ao efeito o nome de **maldição do otimizador** [@smith2006].

::: teorema A nota campeã promete demais
Sejam $v_1, \dots, v_n$ os valores verdadeiros e $x_1, \dots, x_n$ os palpites, com $\mathbb{E}[x_j \mid v] = v_j$ para todo $j$. Se $k$ é a ideia de maior palpite, então $\mathbb{E}[x_k] \ge \mathbb{E}[v_k]$.
:::

::: demonstracao
Fixe os valores verdadeiros $v$ e chame de $m$ a ideia de maior valor verdadeiro. Como $k$ tem o maior palpite, $x_k \ge x_m$ sempre. Tomando a média, $\mathbb{E}[x_k \mid v] \ge \mathbb{E}[x_m \mid v] = v_m$. Como $m$ tem o maior valor, $v_m \ge v_k$, qualquer que seja $k$, e portanto $v_m \ge \mathbb{E}[v_k \mid v]$. Juntando as duas, $\mathbb{E}[x_k \mid v] \ge \mathbb{E}[v_k \mid v]$. A média sobre $v$ conclui. ∎
:::

O teorema é dos autores citados; esta demonstração curta é da aula. Quanto maior a lista, maior o efeito. No programa, os valores das ideias e os erros dos palpites têm a mesma dispersão, que é o caso de 50% da tabela anterior.

```python rodar
import random


def escolhe(ideias, ruido, vezes=4000):
    prometido = entregue = melhor = 0
    for _ in range(vezes):
        valor = [random.gauss(0, 1) for _ in range(ideias)]
        nota = [v + random.gauss(0, ruido) for v in valor]
        k = nota.index(max(nota))
        prometido += nota[k]
        entregue += valor[k]
        melhor += max(valor)
    return [x / vezes for x in (prometido, entregue, melhor)]


random.seed(11)
print("ideias  prometido  entregue  melhor possível")
for n in (2, 5, 10, 30):
    p, e, m = escolhe(n, 1)
    print(f"{n:>6}{p:>11.1f}{e:>10.1f}{m:>17.1f}")
```

```svg alt="Barras em pares. Com 2 ideias, promete 0,8 e entrega 0,4; com 5, 1,6 e 0,8; com 10, 2,2 e 1,1; com 30, 2,9 e 1,4" legenda="A ideia de maior nota rende metade do que prometeu, e a distância cresce com a lista. Ninguém exagerou: o efeito vem da escolha."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M40 190H384" stroke="#334155" stroke-width="2"/><rect x="52" y="151.6" width="30" height="38.400000000000006" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="67" y="145.6" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,8</text><rect x="86" y="170.8" width="30" height="19.200000000000003" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="101" y="164.8" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,4</text><text x="84" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="136" y="113.19999999999999" width="30" height="76.80000000000001" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="151" y="107.19999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1,6</text><rect x="170" y="151.6" width="30" height="38.400000000000006" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="185" y="145.6" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,8</text><text x="168" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="220" y="84.39999999999999" width="30" height="105.60000000000001" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="235" y="78.39999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2,2</text><rect x="254" y="137.2" width="30" height="52.800000000000004" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="269" y="131.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1,1</text><text x="252" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><rect x="304" y="50.80000000000001" width="30" height="139.2" rx="3" fill="#facc15" stroke="none" stroke-width="2" opacity="1"/><text x="319" y="44.80000000000001" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2,9</text><rect x="338" y="122.80000000000001" width="30" height="67.19999999999999" rx="3" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="353" y="116.80000000000001" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1,4</text><text x="336" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">30</text><text x="210" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">ideias na lista</text><text x="48" y="28" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">prometido</text><text x="48" y="50" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">entregue</text></svg>
```

Com dez ideias, a campeã promete 2,2 e entrega 1,1. A melhor ideia da lista valia 1,5. A escolha pela nota é boa, muito melhor que sortear, que entregaria zero em média. O que está errado é a **promessa**. Repare que o entregue é metade do prometido em todas as linhas: é o encolhimento de 50%, e nesse caso a confiança do RICE faria a correção exata.

Duas consequências práticas. Não leve a nota da vencedora para o orçamento: leve a nota encolhida. E não culpe a equipe quando a vencedora render menos. Se isso acontece em toda rodada, com esforço honesto, é aritmética. Como o mesmo mecanismo afeta estimativas de prazo em concorrências é assunto de [aula:estimativa].

## A dúvida que mais mexe na nota pode não mexer na escolha
O desafio da aula curta pediu para variar um fator do pedido em grupo por vez, e o esforço foi o que mais deslocou a nota. É um bom primeiro passo, com um limite que vale conhecer. Estudar uma dúvida só tem valor se a resposta puder **mudar a decisão**.

A medida disso é o **valor da informação**: quanto o resultado esperado melhora se você souber a resposta antes de escolher. A economia da saúde usa a versão por fator para decidir que pesquisa financiar, e Anna Heath e colegas revisam os métodos de cálculo [@heath2015]. A conta geral de "vale a pena investigar?" está em [aula:cone]; aqui interessa comparar fatores.

O programa usa a leitura da confiança como chance de funcionar. Para cada dúvida, ele separa os mundos pela resposta, escolhe a melhor ideia em cada grupo e compara com escolher uma vez só.

```python rodar
import random

FAIXAS = {
    "alcance do aviso": (600, 900, 1200),
    "impacto do aviso": (0.5, 1, 2),
    "esforço do aviso": (1.5, 2, 3),
    "alcance do grupo": (200, 300, 400),
    "impacto do grupo": (1, 3, 3),
    "esforço do grupo": (1, 1.5, 3),
}
CHANCES = {"o aviso funciona?": 0.8, "o grupo funciona?": 0.5}


def mundo():
    m = {n: random.triangular(b, a, p) for n, (b, p, a) in FAIXAS.items()}
    m |= {n: random.random() < c for n, c in CHANCES.items()}
    a = m["alcance do aviso"] * m["impacto do aviso"]
    g = m["alcance do grupo"] * m["impacto do grupo"]
    a *= m["o aviso funciona?"] / m["esforço do aviso"]
    g *= m["o grupo funciona?"] / m["esforço do grupo"]
    return m, a, g


def sorteia(vezes):
    return [mundo() for _ in range(vezes)]


def ganho(mundos, nome, partes=20):
    fila = sorted(mundos, key=lambda x: x[0][nome])
    corte = [round(k * len(fila) / partes) for k in range(partes + 1)]
    if nome in CHANCES:
        zeros = sum(not x[0][nome] for x in fila)
        corte = [0, zeros, len(fila)]
    total = 0
    for i, f in zip(corte, corte[1:]):
        bloco = fila[i:f]
        total += max(sum(x[k] for x in bloco) for k in (1, 2))
    fixo = max(sum(x[k] for x in fila) for k in (1, 2))
    return (total - fixo) / len(fila)


random.seed(8)
mundos = sorteia(40_000)
print("quanto vale saber, em pontos por pessoa-mês")
for nome in [*FAIXAS, *CHANCES]:
    print(f"  {nome:<20}{abs(round(ganho(mundos, nome))):>5}")
```

Saber o esforço do pedido em grupo, a dúvida que mais mexia na nota, vale **zero**: seja qual for a resposta, o aviso continua à frente na média. O mesmo ocorre com os outros cinco fatores. O que tem valor é saber **se o aviso funciona**, ou seja, a pergunta incômoda sobre a favorita.

O número confere à mão. O aviso, se funciona, vale 494 em média; com 80% de chance, 396. O pedido vale 201. Sabendo antes: em 80% dos casos o aviso funciona e você colhe 494; nos outros 20%, você muda para o pedido e colhe 201. Dá 436, ou 40 a mais.

A intuição por trás disso cabe em uma frase. **Teste primeiro aquilo que, se for falso, faria você mudar de ideia.** Quase sempre é uma suposição sobre a líder, e quase sempre a equipe prefere estudar a segunda colocada, porque ninguém gosta de pôr a favorita em risco.

Há uma condição escondida: os valores zero dependem das faixas anotadas. Se Rui descobrisse que o pedido leva duas semanas, e não um mês, fora da faixa, a conta mudaria. O valor da informação protege contra o que você sabe que não sabe, e não contra faixas estreitas demais.

## Quem escolhe a escala escolhe o vencedor
A escala de impacto é uma sequência de palavras com números ao lado: enorme 3, alto 2, médio 1, baixo 0,5, mínimo 0,25. As palavras têm ordem. Os números afirmam mais: que enorme vale três médios e doze mínimos. De onde vem o doze?

Se ninguém mediu, os números são **rótulos em ordem**, e multiplicar rótulos em ordem não tem significado garantido. Michael Krisper reúne vinte e quatro problemas desse tipo em matrizes de risco, entre eles a compressão de faixas muito diferentes no mesmo degrau e a perda da incerteza original [@krisper2021, p. 1].

Dá para inverter uma decisão com uma linha de texto. A ideia X alcança 100 pessoas com impacto enorme. A ideia Y alcança 350 com impacto médio. Mesmo esforço, mesma confiança. Com enorme igual a 3, Y ganha por 350 a 300. Se a equipe tivesse combinado que enorme vale 5, X ganharia por 500 a 350. Nenhuma ideia mudou.

::: exemplo A escala com âncora
Troque a palavra por um fato observável. Para a Boa Terra, "impacto" poderia ser **horas poupadas por pessoa no trimestre**: mínimo, 15 minutos; médio, 1 hora; enorme, 3 horas ou uma carga de café salva. Agora 3 é o triplo de 1 porque três horas são o triplo de uma. Quem discorda pode medir. E uma ideia que salva a safra de poucas pessoas aparece como o que é: um efeito fora da escala, que merece ser discutido em separado.
:::

Cada degrau da escala multiplica a nota por 1,5 ou por 2. Duas pessoas que discordam em um degrau produzem notas que diferem em até o dobro, e já vimos que abaixo do dobro a nota não ordena. **Um degrau de discordância é um empate.**

## A matriz GUT tem o mesmo problema, com menos degraus
No Brasil, a multiplicação de notas mais comum pode ser outra. No levantamento de Ais, a matriz GUT foi citada nove vezes, contra uma do RICE [@ais2025, p. 72]. Ela dá de 1 a 5 a gravidade, urgência e tendência, e multiplica as três.

Conte o que sai da multiplicação. Há $5^3 = 125$ combinações possíveis de notas, e elas produzem só **30 valores diferentes**. O valor 20, por exemplo, vem de nove combinações, como (5, 4, 1), (5, 1, 4) e (2, 2, 5). A primeira é um problema gravíssimo e urgente que não piora. A terceira é um problema leve, sem pressa, que cresce depressa. A planilha as declara iguais.

Os valores também não se espalham por igual. Entre 100 e 125 não há nada, embora um único degrau separe (5, 5, 4) de (5, 5, 5). Entre 1 e 6 há seis valores seguidos. Uma diferença de 25 pontos no alto da escala vale o mesmo degrau que uma de 1 ponto embaixo.

A defesa é a mesma do RICE: olhe os três números antes do produto, use o produto para formar grupos e trate como empate o que fica a um degrau de distância. Se uma das três notas é 5, discuta a ideia mesmo que o produto seja baixo.

## Juntar os palpites de várias pessoas
Três pessoas estimam o impacto: 1, 2 e 8. Qual número vai para a folha? A média é 3,7, puxada pelo 8. O do meio é 2. A média geométrica, que é a raiz cúbica do produto, é 2,5.

Como a nota é um produto, os erros se comportam em proporção, e faz sentido tratar "metade" e "dobro" como erros de mesmo tamanho. A **média geométrica** faz isso. A média comum trata 8 como muito mais longe de 2 do que 1, quando em proporção os dois estão a quatro e a duas vezes de distância. A escolha é nossa, pela coerência com a conta de multiplicadores, e não vem de um estudo que as comparasse nesse uso.

Mais importante que a fórmula é **o que se faz com o 8**. Antes de fundi-lo com os outros, pergunte o que a pessoa sabe. No caso da Boa Terra, o 8 seria Celina pensando em quem seca café ao ar livre. O valor dela não é ruído: é uma informação sobre um grupo. A saída certa é dividir o alcance em dois públicos, com impactos diferentes, e somar:

| Público | Alcance | Impacto | Produto |
|---|---|---|---|
| Seca ao ar livre | 200 | 3 | 600 |
| Tem estufa | 700 | 0,5 | 350 |
| Total | 900 | média de 1,06 | 950 |

O impacto médio ficou quase igual ao 1 que Tomé havia usado. A nota não mudou, e a **ideia** mudou: o aviso deveria ser feito primeiro para as duzentas pessoas que secam café ao ar livre, com linguagem para elas. A divisão rendeu mais que qualquer média. Os números são inventados.

## A folha que mostra o que sabe
A tabela abaixo é a planilha de sempre com cinco colunas a mais. Os números são os da Boa Terra, inventados.

| Campo | Aviso de chuva | Pedido em grupo |
|---|---|---|
| Alcance, pessoas por trimestre | 600 a 1.200, provável 900 | 200 a 400, provável 300 |
| De onde veio | Painel de uso de setembro | Conversa com três fazendas |
| Impacto, com unidade | Média entre as alcançadas: 0,5 a 2 | 1 a 3 |
| Quem pode discordar | Celina: depende de estufa | Celina |
| Esforço, pessoas-mês | 1,5 a 3 | 1 a 3, se o pagamento ajudar |
| Chance de funcionar | 80%: aviso parecido já é usado por rádio | 50%: ninguém testou |
| Nota provável | 360 | 300 |
| Faixa de 90% | 210 a 640 | 100 a 330 |
| Se for falso, mudo de ideia | "As pessoas leem o aviso a tempo" | "O pagamento aceita dividir" |
| O que não cabe na nota | Chuvas em dois meses | Nada registrado |

A faixa de 90% foi obtida por sorteio, com a confiança como desconto fixo. As duas últimas linhas são as que mais vezes mudam uma decisão, e nenhuma delas é um número.

# quebre
## Não encontramos quem tenha testado o RICE
Seria natural abrir esta parte com o resultado do experimento que comparou equipes com e sem RICE. Não o encontramos. A busca em bases de artigos, teses brasileiras e repositórios trouxe guias de empresas e nenhuma avaliação controlada do método. Isso não prova que ela não exista.

O que existe ajuda a medir a distância entre conversa e uso. Em dissertação de 2025 na Universidade Tecnológica Federal do Paraná, Renato Ais perguntou a 57 profissionais de software quais técnicas usavam para priorizar. O MoSCoW apareceu 23 vezes. RICE, WSJF e Kano apareceram **uma vez cada**. Nove pessoas disseram não usar técnica nenhuma [@ais2025, p. 72-73]. A amostra é pequena e não foi sorteada, de modo que o número não vale para o país. Vale como freio: a fama de uma sigla em textos de produto diz pouco sobre as mesas de trabalho.

Sem avaliação direta, resta examinar as peças. É o que fizemos até aqui e o que segue.

## Tratar a incerteza muda o plano, ao menos no computador
Olawole Oni, em tese de doutorado na University College London, perguntou se considerar a incerteza leva a planos de entrega melhores do que ignorá-la. Ele comparou cinco métodos em 32 problemas, tirados de oito listas de trabalho. O método que usa faixas para esforço e valor produziu conjuntos de planos melhores que os dois métodos de número único em 96% e 97% das 960 execuções. A medida combinada de qualidade ficou 17% e 18% maior, com variação de 3% a 42% entre os problemas [@oni2020, p. 93, 99].

Leia com a pergunta certa: **melhor segundo quem?** Os planos foram avaliados pelo próprio modelo de incerteza do método vencedor. Quatro das oito listas eram sintéticas, com esforço e valor sorteados. O autor avisa que os resultados podem não se estender além dos 32 problemas [@oni2020, p. 106]. A tese mostra que, **se** as faixas descrevem o mundo, ignorá-las custa caro. Ela não testa se pessoas de verdade produzem faixas que descrevem o mundo.

## O número anotado perde força depois que o trabalho começa
Richard Berntsson Svensson e Richard Torkar examinaram o que de fato pesou em 32.139 decisões sobre 11.110 requisitos, em um projeto já terminado. Antes do planejamento da iteração, um valor de negócio alto influenciava a decisão. **Depois, não influenciava mais.** O número de clientes importantes que pediram algo não teve efeito em etapa nenhuma [@svensson2021, p. 1].

É um projeto de uma empresa, e o estudo é observacional. O retrato, porém, é familiar. A nota decide quem entra na conversa, e a partir dali mandam a dependência, a pessoa disponível e o que já está pela metade. Se é assim na sua equipe, gastar três rodadas refinando a nota é aperfeiçoar a parte que pesa menos.

## A ideia que ficou seis meses no fim da fila
Em 2012, uma pessoa que trabalhava no Bing, o buscador da Microsoft, sugeriu mudar a forma dos títulos dos anúncios: juntar ao título a primeira linha do texto. Era uma entre centenas de sugestões. **Recebeu prioridade baixa e ficou mais de seis meses parada**, até que um desenvolvedor resolveu tentar, porque o código era curto. Poucas horas depois do início do teste, um alerta avisou que a receita estava alta demais para ser verdade. Era verdade: 12% a mais, na época mais de 100 milhões de dólares por ano nos Estados Unidos, sem piora relevante nas medidas de experiência de uso. O teste foi repetido várias vezes [@kohavi2020, p. 3].

O caso é contado por quem dirigia a plataforma de experimentos, e serve à tese dele. Os autores mesmos avisam que algo desse tamanho acontece uma vez em alguns anos, em mais de dez mil experimentos anuais [@kohavi2020, p. 5]. Não é, portanto, um argumento para fazer todas as ideias do fim da fila.

O que ele mostra, na nossa leitura, é **qual coluna falhou**. O esforço era mínimo, e o alcance de um buscador é conhecido. O erro estava no impacto, e uma nota baixa de confiança teria empurrado a ideia ainda mais para baixo. Pelo relato, ninguém achava que seria grande. A incerteza que mais custou não estava anotada em lugar nenhum, porque ninguém a sentia.

Duas regras saem daí. Ideias com alcance grande e esforço de poucos dias merecem teste **mesmo com impacto baixo na folha**, porque o impacto é o fator que se erra mais. E a fila precisa de uma válvula: uma pequena parte da capacidade que qualquer pessoa pode usar para tentar algo que a nota recusou.

## Dois erros, e a planilha só registra um
Escolher por nota pode errar de dois jeitos: **fazer o que não rende** e **recusar o que renderia**. O primeiro erro deixa rastro. Há código, custo, uma tela que ninguém abre. O segundo não deixa nada. A ideia recusada nunca é medida, e a equipe nunca fica sabendo.

Essa diferença distorce o aprendizado. Quem revisa só o que entregou conclui, com razão, que exagera no impacto, e passa a cortar mais. Ninguém traz a conta das recusas injustas. Com o tempo, a régua sobe em um lado só.

Para enxergar o segundo erro é preciso **fazer de propósito** algumas ideias de nota baixa, escolhidas por sorteio e pequenas. O custo aparece, e o benefício é saber quanto vale a sua régua. Sem isso, a frase "a nossa priorização funciona" quer dizer que as coisas feitas foram feitas.

## O primeiro número dito em voz alta puxa os outros
Um projeto entra na planilha com "impacto 3" já preenchido por quem o propôs. O grupo discute e fecha em 2. Parece um acordo. Martin Shepperd, Carolyn Mair e Magne Jørgensen mediram esse tipo de puxão com 410 profissionais de software. Um valor inicial alto ou baixo, sem relação com o caso, deslocou muito as estimativas: o tamanho do efeito foi 1,19 em desvios padrão. Uma oficina sobre vieses o reduziu para 0,72, **sem eliminá-lo** [@shepperd2018, p. 1].

Duas providências custam pouco. Cada pessoa escreve seus palpites **sozinha, antes** de ver os dos outros. E a planilha chega vazia à reunião. A divergência entre os palpites separados é informação de graça: ela é a primeira versão da faixa. Quando a média substitui a lista de palpites, essa informação vai para o lixo.

## A confiança vira moeda de troca
Imagine que a nota decide verba. Quem propõe descobre em duas rodadas que alcance e esforço são conferidos e que confiança não é. A partir daí, 80% vira o mínimo educado, e 50% passa a significar "não gosto desta ideia".

O fenômeno mais geral, em que uma medida perde valor quando vira meta, está em [aula:goodhart]. O detalhe do RICE é que o fator mais exposto à manipulação é justamente o que deveria registrar a honestidade do resto. Duas defesas ajudam. **Prenda cada degrau a uma prova**: 80% exige um protótipo usado por pessoas de fora; 100% exige medida do efeito. É o que o medidor de Gilad faz, com uma lista de tipos de evidência [@gilad2026]. E **deixe a confiança para outra pessoa**, que não propôs nem vai construir.

## A nota soma pessoas, e a soma esconde quem fica de fora
Alcance vezes impacto dá o mesmo peso a cada pessoa. É uma posição moral, e uma posição antiga: a soma total importa, e a distribuição, não. A economia da saúde a adotou por conveniência e passou a revê-la. Richard Cookson e colegas descrevem dois caminhos para quem usa custo-efetividade: mostrar **quem ganha e quem perde**, e mostrar **quanto do total se abre mão** por uma distribuição mais justa. Eles insistem em que a análise informa a decisão e não a toma [@cookson2017, p. 206-207].

A planilha de produto tem o problema em versão aguda. Uma melhoria para quem usa leitor de tela tem alcance pequeno por definição. Em uma lista ordenada por nota, ela perde para a troca de cor do botão **para sempre**, trimestre após trimestre, sem que ninguém tenha decidido excluir ninguém.

Para sítios da internet mantidos por empresas com sede ou representação no Brasil, a acessibilidade é obrigação legal [@lbi2015, art. 63]. O item sai da fila e entra na lista do que será feito. A lei resolve esse caso, e a questão mais ampla continua: e as minorias que a lei não nomeia?

O documento brasileiro de saúde citado no começo mostra um desenho possível. A referência é de um PIB por habitante para cada ano de vida ajustado. Em situações escritas de antemão, como doença que atinge crianças, doença grave, doença rara e doença de populações pobres com poucas alternativas, aceita-se pagar **até três vezes mais** [@conitec2022, p. 11-14]. Há crítica a essa regra, e ela trata de vidas, e não de telas. O que se aproveita é a forma: a exceção foi definida **antes** de o caso chegar, com um motivo e um limite, e à vista de todos.

Escreva a sua: "melhorias que removem um impedimento de uso valem o triplo do alcance contado". O número é um juízo de valor. O alcance puro também era.

## A nota esquece o que não rende
McBride encerra a página com o aviso de que a nota não é regra rígida, e cita dependências e recursos sem os quais certos clientes não compram [@mcbride2018]. A Atlassian lista acessibilidade, prazos e trabalho obrigatório entre o que pode pesar mais que a nota, e observa que ideias pequenas de nota alta podem expulsar o trabalho de confiabilidade [@atlassian2026].

O segundo aviso merece explicação. A nota divide por esforço, e o esforço mínimo é um piso de meio mês. Ideias minúsculas ficam com denominador minúsculo e sobem. Uma equipe que só atende o topo da lista pode passar um ano entregando coisas de meio mês, cada uma justificada, enquanto o banco de dados envelhece. Cada decisão foi ótima, e o conjunto foi ruim. A saída é reservar capacidade por **tipo de trabalho** antes de ordenar dentro de cada tipo; as divisões possíveis estão em [aula:investir].

## Dividir pelo esforço só é ótimo quando o trabalho pode ser fatiado
A ordem por "ganho por mês de trabalho" tem uma garantia matemática, e ela vem com uma condição: que se possa fazer **um pedaço** de uma ideia e colher o pedaço correspondente do ganho. Nesse caso, encher a capacidade começando pela maior razão é o melhor plano. Meia rampa, porém, não ajuda ninguém.

Com ideias inteiras, a ordem pode falhar. A capacidade é de 5 pessoas-mês. A ideia P rende 300 e custa 2, razão de 150. As ideias Q e R rendem 350 cada e custam 2,5, razão de 140. Pela nota, P entra primeiro, depois cabe Q, e sobra meio mês: ganho de 650. O melhor plano é Q e R, com 700, e **deixa de fora a primeira da lista**.

A perda aqui foi de 7%, menor que o erro de qualquer fator. Por isso a questão raramente merece um algoritmo. Ela merece uma olhada no fim: com a capacidade quase cheia, compare o plano da lista com dois ou três planos que usem melhor a sobra. O tratamento do conjunto, com dependências, fica em [aula:portfolio].

::: debate Vale a pena dar nota a palpites?
**Sim, porque a alternativa é pior.** Este é o argumento de McBride: escolher um número de impacto parece pouco científico, e o que existe no lugar é um emaranhado de intuições [@mcbride2018]. A nota obriga a falar de alcance e de esforço, e expõe a ideia de estimação de quem manda.

**Não, porque os números emprestam certeza ao que não a tem.** É a crítica de Krisper às escalas em ordem: melhor descrever faixas e probabilidades do que multiplicar degraus [@krisper2021, p. 1]. Se a previsão de especialistas mal se correlaciona com o resultado, como nas academias [@milkman2021], a nota ordena ruído.

**Depende do que se faz com ela.** Como filtro grosseiro, em que diferenças de três vezes mandam e as de 20% são ignoradas, a nota funciona com erros grandes. Como ordem de execução, linha por linha, não.

A posição desta aula é a terceira, com um acréscimo: o melhor produto de uma rodada de RICE é a lista das discordâncias. Se a reunião terminou com notas e sem uma pergunta nova, ela falhou.
:::

## Um teste barato vale mais que uma casa decimal
As partes anteriores podem dar a impressão de que o remédio para a incerteza é modelar melhor. Na maioria das vezes, o remédio é **perguntar ao mundo**. Kohavi e Longbotham sustentam que somos ruins em avaliar ideias, e que esse é o maior motivo para testar [@kohavi2023, p. 3-4]. Milkman e colegas tiram a mesma lição das academias: se prever é tão difícil, teste muitas ideias ao mesmo tempo [@milkman2021, p. 7-8].

O exemplo de Gilad, inventado por ele, mostra a dinâmica. Um robô de conversa, querido por todos, sobe e desce na lista à medida que chegam estimativas, pesquisa e entrevistas. No teste com 200 clientes, 167 ligam o recurso, e duas semanas depois restam 24 [@gilad2026]. Nenhuma conta de planilha teria trazido os 24.

Há um porém para quem não tem milhões de usuários. A Boa Terra alcança 900 pessoas, e um experimento controlado com esse público só enxerga efeitos grandes. Nesse caso, o teste barato tem outra forma: fazer o aviso **à mão** por duas semanas, com uma pessoa enviando mensagens a trinta fazendas, e contar quantas mudaram o que iam fazer. É pequeno, sem sorteio e com viés. Ainda assim, responde à pergunta que o programa apontou como a única que valia alguma coisa: o aviso funciona?

# agora
## Exercícios, da conta à decisão
::: exercicio 1. A nota e a unidade
Uma escola avalia três ideias. **Lembrete de reunião:** alcança 240 famílias por mês, impacto 0,5, confiança 80%, esforço 1 pessoa-mês. **Boletim em áudio:** alcança 90 famílias por bimestre, impacto 2, confiança 50%, esforço 1,5. **Mural digital:** alcança 1.200 famílias por ano, impacto 0,25, confiança 100%, esforço 0,5. Ponha tudo por bimestre e calcule as notas. O que precisa ser verdade para a conversão ser válida?
:::

::: solucao
Por bimestre: lembrete, 480; boletim, 90; mural, 200. As notas: $480 \times 0{,}5 \times 0{,}8 / 1 = 192$; $90 \times 2 \times 0{,}5 / 1{,}5 = 60$; $200 \times 0{,}25 \times 1 / 0{,}5 = 100$.

A conversão supõe que cada mês traz famílias diferentes. Se são as mesmas 240 todo mês, o alcance do bimestre continua 240, e a nota do lembrete cai para 96, abaixo do mural. A pergunta a fazer é se a coluna conta **pessoas** ou **vezes**. As duas servem, desde que o impacto seja medido do mesmo jeito: por pessoa ou por vez.
:::

::: exercicio 2. O multiplicador de uma nota
Alcance com multiplicador 1,5, impacto com 2 e esforço com 1,5. Duas ideias têm notas 640 e 360. Calcule $F$ e a chance de a ordem estar certa, com erros independentes.
:::

::: solucao
$\ln 1{,}5 = 0{,}405$ e $\ln 2 = 0{,}693$. A soma dos quadrados é $0{,}164 + 0{,}480 + 0{,}164 = 0{,}809$, com raiz 0,900. Logo $F = e^{0{,}900} \approx 2{,}46$.

A razão é 1,78, com logaritmo 0,575. A chance é $\Phi(1{,}645 \times 0{,}575 / (1{,}414 \times 0{,}900)) = \Phi(0{,}744) \approx 0{,}77$. Perto de três em quatro. Serve para escolher se a escolha puder ser desfeita, e é pouco para um contrato de três anos.
:::

::: exercicio 3. Duas fórmulas para o ICE
Construa duas ideias com notas de 1 a 10 em que a média prefira uma e o produto prefira a outra. Depois prove que, se duas ideias têm a mesma média, o produto prefere a de valores mais parecidos entre si, no caso de dois fatores.
:::

::: solucao
Um exemplo: (10, 1, 10) tem média 7 e produto 100; (6, 6, 6) tem média 6 e produto 216.

Para a prova, sejam os fatores $a$ e $b$ com $a + b = 2m$ fixo. Escreva $a = m + d$ e $b = m - d$. O produto é $m^2 - d^2$, máximo quando $d = 0$ e menor quanto maior a distância entre os dois. ∎ O produto castiga o desequilíbrio, e a média não o vê. Se um fator próximo de zero deve matar a ideia, como confiança nenhuma ou alcance nenhum, o produto é coerente com isso.
:::

::: exercicio 4. A maldição com dados reais
Sua equipe registrou, para 24 entregas, a nota prevista e o resultado medido na mesma unidade. A média das notas foi 100 e a dos resultados, 60. Entre as seis entregas de maior nota, a média prevista foi 180 e a realizada, 80. O que é exagero geral, o que é maldição da escolha e que correção você aplicaria a uma nova nota de 200?
:::

::: solucao
O exagero geral aparece no conjunto todo, sem escolha: 60 para cada 100 previstos. Aplicado às seis primeiras, ele daria $180 \times 0{,}6 = 108$. O realizado foi 80. A diferença de 28 é o que sobra para a escolha: as seis estão no topo em parte porque seus palpites erraram para cima.

Uma correção linear passa pelos dois pontos conhecidos: nota 100 corresponde a 60, e nota 180, a 80. A inclinação é $20/80 = 0{,}25$. Para 200: $60 + 0{,}25 \times 100 = 85$. É o teorema do encolhimento com $w = 0{,}25$ e sem puxar para zero. São 24 pontos e uma reta tirada de duas médias: use como ordem de grandeza e refaça quando houver mais entregas. Uma conta melhor ajusta a reta às 24.
:::

::: exercicio 5. Onde gastar a semana de estudo
A ideia A vale 200 se funcionar e zero se não funcionar, com 50% de chance. A ideia B vale 80 com certeza. Só uma cabe. (a) Qual você escolhe sem mais informação? (b) Quanto vale saber se A funciona? (c) Um teste custa 25 e acerta sempre: compensa? (d) E se o teste acerta em 80% das vezes, nos dois sentidos?
:::

::: solucao
(a) A, com valor esperado 100 contra 80.

(b) Sabendo: metade das vezes A funciona e rende 200; na outra metade você muda para B e colhe 80. A média é 140. O valor da informação é 40.

(c) Sim, sobra 15. O valor vem todo da metade em que você **desiste** de A.

(d) O teste diz "funciona" em metade das vezes. Quando diz, a chance de A funcionar é 0,8, e A vale 160. Quando diz "não funciona", a chance é 0,2, A vale 40, e você escolhe B, 80. A média é $0{,}5 \times 160 + 0{,}5 \times 80 = 120$. O teste vale 20 e custa 25: **não compensa**. Um teste um pouco pior derrubou metade do valor. A qualidade do teste entra na conta tanto quanto o preço.
:::

## Um caso de qualificação: quatro ideias para o ônibus
::: exercicio 6. A planilha da Linha Viva
O caso é fictício, com números inventados. O aplicativo Linha Viva informa horários de ônibus. A equipe tem **8 pessoas-mês** neste trimestre. A planilha chegou assim:

| Ideia | Alcance por trimestre | Impacto | Confiança | Esforço | Nota |
|---|---|---|---|---|---|
| Tema escuro | 30.000 | 0,25 | 100% | 1 | 7.500 |
| Aviso de lotação | 25.000 | 1 | 80% | 4 | 5.000 |
| Pagar pelo aplicativo | 20.000 | 1 | 50% | 8 | 1.250 |
| Rota acessível | 1.200 | 3 | 80% | 3 | 960 |

Quatro informações chegam depois.

1. Nas últimas 12 entregas, o alcance realizado foi, na mediana, 40% do previsto, variando de 10% a 120%. O esforço realizado foi, na mediana, 1,6 vez o previsto.
2. A analista jurídica lembra que o sítio do aplicativo está sujeito à obrigação de acessibilidade, e que há uma reclamação formal aberta.
3. A engenheira diz que 8 pessoas-mês para o pagamento é "se o banco liberar o acesso no primeiro mês". O banco ainda não respondeu.
4. O aviso de lotação depende de um dado que a empresa de ônibus fornece em 30% das linhas.

Diga o que fazer com as 8 pessoas-mês. Mostre o que cada informação muda na planilha, o que ela não muda, e o que precisaria ser verdade para a sua decisão estar errada.
:::

::: solucao Uma resposta defensável, comentada
**Decisão: rota acessível (3), tema escuro (1) e um teste do aviso de lotação nas linhas que já têm o dado (até 2). Reserva de 2 para o estouro.**

**A obrigação sai da fila.** A rota acessível é a última por nota, e a nota não é a pergunta certa. Há uma exigência legal e uma reclamação aberta. Peça à área jurídica o prazo e o alcance exato da obrigação, porque o que a lei cobre pode ser diferente da rota acessível como a equipe a desenhou.

**O histórico muda a promessa, e não a ordem.** Se todas as ideias entregarem 40% do alcance com 1,6 vez o esforço, todas as notas são multiplicadas por $0{,}4/1{,}6 = 0{,}25$. A ordem fica igual, e o compromisso com a direção cai a um quarto. O que ameaça a ordem é a **variação**, de 10% a 120%: um multiplicador grande. Entre tema escuro e aviso de lotação, a razão é 1,5, e abaixo do dobro a nota não ordena.

**O estouro muda o que cabe.** Com 1,6 vez, 3 + 1 viram 6,4 pessoas-mês. Sobra 1,6 para o teste, e não 4 para o aviso inteiro. Uma decisão que usasse as 8 pelo valor previsto estouraria na metade das vezes, ou mais.

**O dado da empresa derruba o alcance do aviso.** Com 30% das linhas, 25.000 vira perto de 7.500, se as linhas forem parecidas, e a nota cai para 1.500. A confiança de 80% não tinha como avisar disso. O teste responde se o aviso muda o comportamento de quem o vê, e isso é argumento para pedir o dado das outras linhas.

**O pagamento espera uma resposta, e não uma nota.** A dúvida é de sim ou não, e quem a resolve é o banco. O próximo passo é um e-mail com prazo. Pôr 8 pessoas-mês agora é apostar o trimestre em uma condição que ninguém controla.

**Resposta alternativa defensável:** rota acessível e aviso de lotação nas linhas com dado, sem o tema escuro, para concentrar a equipe em duas frentes. **Resposta fraca:** seguir a planilha de cima para baixo, ou recalcular as quatro notas com duas casas decimais e parar aí.

**O que mostraria que a decisão está errada.** A obrigação legal já estar cumprida de outra forma; o banco confirmar o acesso nesta semana; o tema escuro reduzir reclamações de leitura, o que o tiraria da classe de impacto mínimo.
:::

| Critério de correção | Peso |
|---|---|
| Retira a obrigação da disputa e pede a confirmação do que ela cobre | 25% |
| Usa o histórico para promessa e capacidade, e percebe que ele não reordena | 25% |
| Corrige o alcance do aviso e propõe um teste em vez de tudo ou nada | 20% |
| Separa dúvida que se estuda de dúvida que se pergunta | 15% |
| Diz o que mostraria que a decisão está errada | 15% |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pedir faixa e fonte para cada fator muda a ordem das ideias e melhora a previsão, em comparação com pedir um número?

**Por que vale.** Não encontramos avaliação controlada do RICE. A pergunta é pequena o bastante para uma turma ou uma empresa responder.

**Método.** Reúna 20 funcionalidades já lançadas por um produto, com uso e esforço conhecidos e guardados em segredo. Participantes sorteados em dois grupos dão notas às mesmas 20, com a mesma ficha de descrição. Um grupo usa a planilha comum. O outro preenche baixo, provável e alto, com a origem de cada valor.

**Medidas.** A principal é a correlação de ordem entre a nota e o valor realizado, por participante. A segunda é a proporção de valores realizados que caem dentro das faixas. A terceira é o tempo gasto, porque uma melhora pequena pelo dobro do tempo pode não valer.

**Ameaças à validade.** Só há resultado para o que foi lançado, e as ideias recusadas ficaram fora; quem conhece o produto pode lembrar do resultado; e "valor realizado" medido por uso não é o mesmo que benefício. **Tamanho.** Com vinte ideias, a correlação de cada pessoa é muito instável. O que dá força ao estudo é o número de participantes: calcule-o antes, com um piloto de dez.

**O que cada resultado significaria.** Se as faixas não melhorarem a ordem, ainda podem melhorar a decisão, ao mostrar empates. Se a correlação for perto de zero nos dois grupos, o problema está nos palpites, e nenhuma planilha resolve.

# lembrar
## O que está em disputa hoje
**A confiança deve entrar na nota ou ficar ao lado dela?** Dentro, ela funciona como encolhimento, e o teorema desta aula mostra quando isso está certo. Ao lado, ela preserva a diferença entre uma ideia certa e uma aposta de mesma nota. As fontes de prática põem dentro. A nossa sugestão é usar as duas coisas: encolher para prometer, e mostrar a faixa para escolher.

**Encolher tudo ou proteger os extremos?** Se os ganhos vêm de muitas melhorias parecidas, o desconto forte é bom. Se vêm de poucas ideias enormes, ele as elimina. Azevedo e colegas sugerem que descobrir em qual dos casos a empresa está seja uma das primeiras perguntas [@azevedo2019, p. 45]. A maioria das equipes nunca guardou os dados que a responderiam.

**Vale a pena prever, se dá para testar?** A resposta depende do preço do teste. Quem tem milhões de visitas testa quase tudo. Quem atende novecentas pessoas precisa prever mais, e prever melhor.

## Três perguntas abertas e como investigar cada uma
::: aberto Notas de prioridade preveem o valor entregue?
Não encontramos estudo que acompanhasse notas de RICE até o resultado.

**Método.** Uma empresa guarda, por um ano, cada nota no dia em que foi dada, incluindo a das ideias recusadas, e mede o resultado das entregues com um critério fixado antes. **Análise.** Correlação de ordem, calibração da confiança e a parte da previsão que vem de cada fator. **Ameaça.** Só há resultado do que foi feito, e o que foi feito tinha nota alta. Reserve um décimo da capacidade para ideias sorteadas da lista: é o único jeito de saber como estavam as outras.
:::

::: aberto A confiança declarada quer dizer alguma coisa?
Se 80% e 50% carregam informação, as ideias com 80% devem acertar mais.

**Método.** Separe entregas passadas por degrau de confiança e compare a distância entre previsto e realizado em cada degrau. Quarenta entregas já mostram se o padrão existe. **Resultado incômodo e provável.** Os degraus não se distinguem. **O que fazer então.** Trocar a porcentagem por uma lista de provas e medir de novo. **Ameaça.** Ideias de confiança alta podem ser também as menores e mais parecidas com o que já existe.
:::

::: aberto Quanto muda a fila quando a equidade entra na conta?
A economia da saúde tem métodos para mostrar quem ganha com cada opção [@cookson2017]. Em produtos digitais não encontramos aplicação publicada.

**Método.** Refaça a priorização de um trimestre passado de três jeitos: alcance puro, alcance com peso para quem hoje está impedido de usar, e exceções escritas de antemão. Compare as filas e mostre-as às pessoas afetadas. **Ameaça.** O peso pode virar enfeite se quem o define é o mesmo grupo de sempre. A pergunta "quem deu o peso?" faz parte do resultado.
:::

## O que faria esta aula mudar de conclusão
Se um acompanhamento sério mostrasse que as notas ordenam bem o valor entregue, com diferenças de 20% distinguindo ideias, a regra do dobro cairia, e a nota mereceria mais respeito do que recebe aqui. Se equipes que registram faixas tomassem decisões piores ou muito mais lentas que as outras, a recomendação de mostrar a incerteza teria de ser repensada. E se os degraus de confiança se mostrassem calibrados sem nenhuma lista de provas, a crítica à coluna C perderia a força.

## Uma rodada de cinquenta minutos
O roteiro reúne as defesas desta aula em uma reunião de tamanho comum. Serve para até oito ideias e até seis pessoas.

**Na véspera.** Cada pessoa recebe a ficha de cada ideia, com o alcance já preenchido a partir de dados e a fonte ao lado. Escreve, sozinha, impacto com unidade e esforço em três pontas. Quem propôs uma ideia não dá nota de confiança a ela.

**Minutos 0 a 5.** Leiam em voz alta o que a coluna C quer dizer e o que não vai a voto: lei, contrato, segurança.

**Minutos 5 a 25.** Mostrem os palpites lado a lado, sem nomes. Conversem só sobre as linhas em que o maior é mais que o dobro do menor. A pergunta é "o que você sabe que eu não sei?". Se a divergência vier de públicos diferentes, dividam a linha.

**Minutos 25 a 35.** Calculem notas e faixas. Formem grupos com o critério do dobro. Costumam sair três.

**Minutos 35 a 45.** No grupo de cima, cada ideia recebe uma frase: "desistiríamos dela se descobríssemos que...". Escolham o teste mais barato para a favorita.

**Minutos 45 a 50.** Escrevam a decisão, o motivo que não é a nota e a data de conferir. Guardem a planilha.

O roteiro é proposta da aula, montada com as peças que os estudos sustentam, e não foi avaliado como conjunto. A parte com melhor apoio é a dos palpites escritos em separado. Se o tempo apertar, cortem o cálculo antes de cortar a conversa sobre as divergências.

## Leve isto para a segunda-feira
1. **Defina a coluna C em uma frase**, escrita no topo da planilha: prova, chance ou freio. As três são aceitáveis; a mistura não é.
2. **Peça os palpites em separado**, antes da reunião, e mostre os três valores: menor, do meio e maior.
3. **Agrupe em vez de ordenar.** Notas a menos de duas vezes de distância vão para o mesmo grupo. Dentro do grupo, decida por prazo, dependência ou facilidade de desfazer.
4. **Escreva a suposição que faria você desistir da favorita** e procure o teste mais barato para ela.
5. **Guarde a planilha** com data. Daqui a seis meses, preencha a coluna do que aconteceu. É essa coluna, e não a fórmula, que melhora a próxima.

A primeira linha leva cinco minutos e a quinta leva seis meses. Se só couber uma, faça a quinta.

## Quando não usar
Não use para o que é obrigatório por lei, por contrato ou por segurança: isso se faz. Não use para comparar coisas de naturezas diferentes, como uma correção de falha e uma aposta de produto. Não use quando há duas ideias e uma conversa de vinte minutos resolve. Não use quando a espera custa caro e desigual, caso em que a pergunta é a de [aula:atrasocusto]. E não use para encerrar uma briga entre áreas: quem perde vai discutir os números, porque a nota deu a eles um lugar para esconder a discordância.
