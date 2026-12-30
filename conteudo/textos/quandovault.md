# ideia
## A pergunta é sobre três quantidades, e nenhuma é o volume
A discussão "vault ou não" costuma começar pelo tamanho dos dados. É o começo errado. O que o modelo compra é a possibilidade de **acrescentar** sem mexer no que existe. Quanto isso vale depende de três quantidades.

::: definicao As três quantidades da decisão
**Fontes que se sobrepõem** ($S$): quantos sistemas descrevem as mesmas entidades. **Mudança** ($\lambda$): quantas alterações de estrutura chegam por ano, entre fontes novas, colunas novas e relações que mudam. **Prova** ($P$): com que frequência alguém exige saber o que se sabia em uma data, e de qual sistema veio.
:::

Dez terabytes de uma fonte só, estável e sem auditoria não pedem um vault. Cem megabytes vindos de quinze sistemas de clínicas que se contradizem podem pedir. O volume entra depois, como custo.

## Quem usou relata um limiar, e ele não é uma lei
Há poucos estudos de campo, e vale saber o que cada um viu.

| Estudo | Contexto | O que diz sobre quando usar |
|---|---|---|
| Giebler e colegas, 2019 | uma grande indústria, três áreas; a de manufatura tinha mais de 600 sistemas | flexibilidade útil nas três áreas, com cinco problemas que a referência do método não resolvia [@giebler2019, p. 6-10] |
| Vines e Tanasescu, 2024 | oito profissionais, todos com mais de dez anos de experiência | o melhor caso teria por volta de dez sistemas de origem; a camada de relatório continua dimensional [@vines2024, p. 3601-3602] |
| Gribova, 2022 | revisão de 14 artigos | cita Naamane e Jovanovic: ambientes com muita exigência de conformidade e mudança frequente [@gribova2022, p. 7] |
| Arab, 2026 | comparação conceitual, sem medição | nenhum método é ótimo sempre; o vault pede automação e uma camada de consumo por cima [@arab2026, p. 19] |

O número "dez" merece cuidado. Ele vem de oito entrevistas, com gente que trabalha em multinacionais na Romênia e usava o mesmo banco de dados. Os próprios autores declaram a limitação da amostra [@vines2024, p. 3603]. Trate-o como um palpite informado, útil para desconfiar de um projeto com duas fontes, e insuficiente para aprovar um com onze.

A parte curta chegou a quatro, com horas inventadas. A diferença entre quatro e dez não é uma contradição a resolver: o limiar depende dos seus preços, e a parte "Veja rodar" mostra o quanto ele se mexe.

## Vault e auditoria não são sinônimos
O argumento mais repetido a favor do vault é a auditoria. O estudo de Giebler e colegas traz uma tabela comparando o vault com o modelo dimensional e com a terceira forma normal versionada. Na linha "auditabilidade", os **três** recebem "sim" [@giebler2019, p. 12-13]. Uma estrela com histórico tipo 2 ([aula:scd]) também guarda versões. O que diferencia o vault, naquela tabela, são a integração de muitas fontes, a carga em paralelo e a mudança de estrutura.

Isso obriga a refinar a pergunta. Uma auditoria pode pedir quatro coisas, e cada uma tem um custo mínimo próprio.

| O que a auditoria pede | O mínimo que atende |
|---|---|
| O valor publicado em uma data | guardar o relatório publicado |
| O histórico de um atributo | dimensão tipo 2 |
| O que cada sistema enviou, e quando | arquivo bruto imutável, com data e origem |
| O que se sabia, cruzando fontes, em qualquer data e com frequência | vault, ou uma área de histórico equivalente |

Só a última linha pede uma estrutura consultável por fonte e por data. As outras três têm respostas mais baratas. Jovanović e colegas, aliás, tratam o vault como **uma** das formas de fazer uma área de histórico permanente, ao lado do modelo âncora [@jovanovic2012, p. 121].

## O que esta decisão não é
**Não é vault contra estrela.** Quem adota o vault constrói a estrela também, porque a consulta direta é lenta e difícil. A escolha real é entre "bruto e estrela" e "bruto, vault e estrela".

**Não é para a empresa inteira.** O método permite usar o vault em um núcleo e modelos curtos no resto. A pergunta se responde por área.

**Não é definitiva.** Com o dado bruto guardado, a escolha pode ser revista. Essa é a parte mais importante da decisão da Aurora, e "Linha a linha" prova por quê.

# imagine
## O forno explica o custo fixo e esconde a opção
O forno industrial acerta em um ponto: há um custo que se paga antes do primeiro pão, e ele só se dilui com quantidade. A comparação engana em três outros.

**Pão se conta; fonte, não.** Duzentos pães por hora são iguais entre si. Duas fontes podem ser fáceis ou terríveis. Um sistema com chave limpa e documentação custa uma fração de uma planilha mantida por três pessoas. Contar fontes é uma primeira aproximação, e não uma medida.

**O forno não muda de receita sozinho.** Na padaria, o cardápio de amanhã é conhecido. Na integração de dados, a surpresa é o que se compra: o vault é um seguro contra mudanças que ainda não têm nome. Seguro só vale a pena quando o risco existe e a perda é grande.

**Dá para guardar a farinha.** A imagem sugere escolher o forno hoje e viver com ele. Com dados, guardar o ingrediente original custa pouco e mantém as duas portas abertas. Quem guarda a farinha pode assar em casa agora e comprar o forno depois.

# preveja
## A contagem do exemplo é um teto
O código da parte curta supõe que cada fonte fala de todas as entidades. A maioria não fala. O sistema de exames conhece paciente e exame, e nada sabe de convênio. Chame de **cobertura** $c$ a fração das combinações de fonte e entidade que existem de fato. Com $E$ entidades, $R$ relações e $S$ fontes, o número de tabelas é

$$ V(S) = E + R + c \cdot E \cdot S $$

```python rodar
def tabelas(entidades, relacoes, fontes, cobertura):
    satelites = round(entidades * fontes * cobertura)
    return entidades + relacoes + satelites


print("fontes  cobertura 100%  cobertura 40%")
for fontes in (1, 2, 6, 12):
    alta = tabelas(5, 4, fontes, 1.0)
    baixa = tabelas(5, 4, fontes, 0.4)
    print(f"{fontes:>6}  {alta:>14}  {baixa:>13}")
```

Com cobertura de 40%, doze fontes dão 33 tabelas, e não 69. A inclinação da reta é $c \cdot E$: cada fonte nova traz, em média, duas tabelas em vez de cinco. Antes de discutir o modelo, preencha essa matriz de fonte por entidade. Ela cabe em uma folha e costuma mudar a conversa.

A fórmula também mostra o que ela ignora. Satélites podem ser divididos por velocidade de mudança e por sensibilidade, o que aumenta a conta. Relações trazidas por várias fontes ganham satélites próprios. E vinte tabelas geradas pelo mesmo molde não custam vinte vezes uma tabela.

## As estimativas costumam errar para o mesmo lado
Uma estimativa de horas é uma previsão, e há dados sobre como ela erra. Moløkken e Jørgensen reuniram os levantamentos disponíveis até 2003: de 60% a 80% dos projetos de software passaram do esforço ou do prazo previsto, e o estouro médio ficou entre 30% e 40% [@molokken2004, p. 1 do PDF]. Os mesmos autores desconfiam de números maiores, como os 89% de uma consultoria muito citada.

A consequência para a decisão é pouco intuitiva. Se as duas alternativas estourassem na mesma proporção, o ponto de virada não mudaria: multiplicar os dois lados por 1,35 preserva a igualdade. O que muda a decisão é o estouro **desigual**. E há motivo para esperar desigualdade: uma equipe conhece melhor uma técnica do que a outra. Os entrevistados de Vines e Tanasescu relatam atrasos por subestimar o período de testes e dificuldades por falta de conhecimento do método [@vines2024, p. 3602]. Quem nunca fez um vault tende a errar mais na estimativa dele.

## Mais fontes vão chegar?
"O negócio muda o tempo todo" é o argumento padrão a favor da flexibilidade. Com que frequência a estrutura de um banco muda de verdade? Vassiliadis estudou o histórico de esquemas em projetos de código aberto. Dos 327 repositórios copiados, 70% mostraram nenhuma mudança ou mudança muito pequena ao longo da vida [@vassiliadis2021, p. 6 do PDF]. Em um estudo anterior, com oito bancos, ele e Zarras deram nome à tendência: gravitação para a rigidez. Quem desenvolve evita mudar tabelas porque o código em volta quebra [@vassiliadis2017, p. 2 do PDF].

::: limite O que esses números não dizem
São bancos de aplicações de código aberto, e não fontes corporativas de um data warehouse. Um banco integrado recebe a mudança de **todas** as suas fontes: com 12 fontes, cada uma com 10% de chance de mudar no mês, a chance de ao menos uma mudar é $1 - 0{,}9^{12}$, ou 72%. A estabilidade de cada parte convive com a instabilidade do conjunto.
:::

O exercício útil é olhar para trás. Quantas fontes entraram nos últimos três anos? Quantas mudaram de estrutura? Uma equipe que responde "uma e nenhuma" está comprando um seguro contra algo que não aconteceu.

# rodar
## O ponto de virada tem fórmula, e ela é instável
Chame de $F_v$ e $F_e$ os custos iniciais do vault e da estrela, e de $m_v$ e $m_e$ os custos por fonte. Os dois custos se igualam em

$$ S^* = \frac{F_v - F_e}{m_e - m_v} $$

Com os números inventados da parte curta, $S^* = (300 - 100)/(70 - 20) = 4$. Veja o que acontece quando só um dos quatro números muda, o custo por fonte do vault:

| Custo por fonte no vault | Ponto de virada |
|---|---|
| 20 h | 4,0 fontes |
| 30 h | 5,0 |
| 40 h | 6,7 |
| 50 h | 10,0 |
| 60 h | 20,0 |
| 70 h ou mais | nunca |

A diferença entre os dois custos por fonte está no denominador. Quando eles se aproximam, o ponto de virada foge para longe. É por isso que o gerador de código decide a questão: sem ele, o custo por fonte do vault sobe em direção ao da estrela, e a vantagem some. A diferença entre "quatro fontes" e "dez fontes" cabe em um erro de 30 horas na estimativa.

```svg alt="Curva do ponto de virada conforme o custo por fonte do vault: 4 fontes com 20 horas, 5 com 30, 6,7 com 40, 10 com 50 e 20 com 60" legenda="Na horizontal, o custo por fonte do vault. Na vertical, a partir de quantas fontes ele compensa. Quanto mais perto do custo da estrela, 70 horas, mais a curva dispara."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 30V215H385" fill="none" stroke="#64748b" stroke-width="2.5"/><path d="M76.8 182.7L79.6 182.4L82.4 182.1L85.2 181.7L88.0 181.4L90.8 181.1L93.6 180.7L96.4 180.4L99.2 180.0L102.0 179.6L104.8 179.3L107.6 178.9L110.4 178.5L113.2 178.1L116.0 177.7L118.8 177.2L121.6 176.8L124.4 176.4L127.2 175.9L130.0 175.5L132.8 175.0L135.6 174.5L138.4 174.0L141.2 173.5L144.0 173.0L146.8 172.5L149.6 171.9L152.4 171.4L155.2 170.8L158.0 170.2L160.8 169.6L163.6 169.0L166.4 168.3L169.2 167.7L172.0 167.0L174.8 166.3L177.6 165.6L180.4 164.9L183.2 164.1L186.0 163.3L188.8 162.5L191.6 161.7L194.4 160.8L197.2 159.9L200.0 159.0L202.8 158.1L205.6 157.1L208.4 156.1L211.2 155.0L214.0 153.9L216.8 152.8L219.6 151.6L222.4 150.4L225.2 149.1L228.0 147.8L230.8 146.4L233.6 145.0L236.4 143.5L239.2 142.0L242.0 140.3L244.8 138.6L247.6 136.9L250.4 135.0L253.2 133.0L256.0 131.0L258.8 128.8L261.6 126.6L264.4 124.2L267.2 121.7L270.0 119.0L272.8 116.2L275.6 113.2L278.4 110.0L281.2 106.6L284.0 103.0L286.8 99.1L289.6 95.0L292.4 90.6L295.2 85.8L298.0 80.6L300.8 75.0L303.6 68.9L306.4 62.3L309.2 55.0L312.0 47.0L314.8 38.2" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M368.0 30V215" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="360.0" y="204" fill="#fb8b8b" font-size="15" text-anchor="end">custo da estrela</text><circle cx="88.0" cy="181.4" r="7" fill="#facc15"/><text x="78.0" y="171.4" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">4</text><circle cx="200.0" cy="159.0" r="7" fill="#facc15"/><text x="190.0" y="149.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">6,7</text><circle cx="256.0" cy="131.0" r="7" fill="#facc15"/><text x="246.0" y="121.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">10</text><circle cx="312.0" cy="47.0" r="7" fill="#facc15"/><text x="302.0" y="37.0" fill="#facc15" font-size="16" text-anchor="end" font-weight="700">20</text><text x="88.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">20 h</text><text x="200.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">40 h</text><text x="312.0" y="235" fill="#a9b7c6" font-size="15" text-anchor="middle">60 h</text><text x="222" y="258" fill="#e6edf3" font-size="15" text-anchor="middle">custo por fonte do vault</text><text x="66" y="22" fill="#e6edf3" font-size="15" text-anchor="start">ponto de virada, em fontes</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M76.8 182.7L93.6 180.7L110.4 178.5L127.2 175.9L144.0 173.0L160.8 169.6L177.6 165.6L194.4 160.8L211.2 155.0L228.0 147.8L244.8 138.6L261.6 126.6L278.4 110.0L295.2 85.8L312.0 47.0"/></circle></svg>
```

## Em vez de um número, uma proporção de cenários
Já que ninguém conhece os quatro custos, pergunte em quantos cenários plausíveis o vault ganha. O programa multiplica cada estimativa por 0,7, 1, 1,4 ou 1,9, em todas as 256 combinações. Os fatores são escolha da aula: um pouco de folga para baixo e mais para cima, porque estouro é mais comum que economia.

```python rodar
from itertools import product

FATORES = (0.7, 1.0, 1.4, 1.9)


def vault_ganha(fontes, erros):
    a, b, c, d = erros
    vault = 300 * a + 20 * b * fontes
    estrela = 100 * c + 70 * d * fontes
    return vault < estrela


def parcela(fontes):
    casos = list(product(FATORES, repeat=4))
    ganhos = sum(vault_ganha(fontes, erros) for erros in casos)
    return ganhos / len(casos)


for fontes in (1, 2, 3, 4, 6, 8, 12):
    parte = f"{parcela(fontes):.0%}"
    print(f"{fontes:>2} fontes: vault em {parte} dos casos")
```

Leia o resultado como um mapa, e não como probabilidade: os cenários não são igualmente prováveis no mundo. O mapa tem três regiões. Com uma ou duas fontes, o vault perde em pelo menos três quartos dos cenários. Com oito ou mais, ganha em pelo menos três quartos. Entre três e seis, a conta de horas **não decide**, e insistir nela com mais casas decimais é perda de tempo. Ali decidem a prova exigida, a equipe e a chance de crescer.

A faixa do meio explica por que times competentes discordam. Eles não estão fazendo contas erradas. Estão em uma região em que a conta não tem resposta.

## O custo de perguntar cresce com o tamanho da pergunta
A parte curta contou 10 junções para três entidades e duas fontes. A regra geral, para um caminho com $q$ entidades e $s$ satélites em cada uma, é: $q$ hubs, $q - 1$ links e $q \cdot s$ satélites, o que dá $q + (q - 1) + qs - 1 = q(s + 2) - 2$ junções.

```python rodar
def juncoes(entidades, satelites, com_hub=True):
    hubs = entidades if com_hub else 0
    links = entidades - 1
    return hubs + links + entidades * satelites - 1


print("entidades  2 satélites  sem passar no hub  estrela")
for q in (2, 3, 5):
    print(f"{q:>9}  {juncoes(q, 2):>11}", f"{juncoes(q, 2, False):>18}  {q:>7}")
```

A terceira coluna mostra uma economia que o exemplo não usou. O link e o satélite já guardam a chave por hash. Se a consulta não precisa do código de negócio, pode pular o hub, e o total cai para $q(s + 1) - 2$. Mesmo assim, a estrela pede $q$ junções. Nenhum atalho muda a ordem de grandeza.

Isso vira tempo? Em um experimento de mestrado com treze consultas em um portátil, o vault foi um pouco mais lento que a estrela com armazenamento por linhas, e várias vezes mais lento com armazenamento por colunas. A aula [aula:tresmod] refaz essas contas e critica o experimento. Os entrevistados de Vines e Tanasescu chamam o desempenho de gargalo e recomendam a camada dimensional para relatório [@vines2024, p. 3602].

## O espaço também entra
O mesmo experimento dá uma medida de armazenamento. Com os mesmos dados, a estrela ocupou cerca de 4,5 GB e o vault, cerca de 13 GB, com 18,5 milhões de linhas contra 6,2 milhões [@schiller2016, p. 59-60]. São 2,9 vezes mais espaço, sem nenhum histórico: só chaves, datas e origem repetidas. É um caso, com tabela de fatos enorme em relação às dimensões. O armazenamento costuma ser a parte barata da conta. Ler esse espaço todo dia não é.

# linhas
## Guardar o bruto mantém a porta do vault aberta
A Aurora escolheu guardar o dado como chegou e publicar uma estrela. A justificativa costuma ser dita em uma frase: "se precisarmos, fazemos o vault depois". Isso é verdade? Sob que condições?

::: teorema O vault pode ser refeito a partir do bruto
Suponha que o arquivo bruto guarda **todas** as entregas, sem alteração, cada uma com data de chegada, fonte e conteúdo. Então o vault que teria sido construído dia a dia pode ser reconstruído por inteiro, em qualquer momento, e sai igual.
:::
::: demonstracao
A carga do vault é um programa que lê uma entrega por vez, com sua data e sua fonte, e altera hubs, links e satélites. O resultado depende só do estado inicial, vazio, e da sequência de entregas. O arquivo contém a sequência completa e a data de cada entrega. Executar o mesmo programa sobre ela passa pelos mesmos estados e chega ao mesmo resultado.
:::

```python rodar
from collections import defaultdict

ENTREGAS = [
    ("01/03", "agenda", {"paciente": "P1", "plano": "A"}),
    ("01/03", "exames", {"paciente": "P1", "alergia": "não"}),
    ("09/03", "agenda", {"paciente": "P1", "plano": "B"}),
    ("12/03", "agenda", {"paciente": "P1", "plano": "B"}),
    ("12/03", "agenda", {"paciente": "P2", "plano": "A"}),
]


def montar_vault(entregas):
    hub, satelites = {}, defaultdict(list)
    for dia, fonte, linha in entregas:
        chave = linha["paciente"]
        hub.setdefault(chave, (dia, fonte))
        dados = {c: v for c, v in linha.items() if c != "paciente"}
        versoes = satelites[(fonte, chave)]
        if not versoes or versoes[-1][1] != dados:
            versoes.append((dia, dados))
    return hub, satelites


hub, satelites = montar_vault(ENTREGAS)
print("hub:", hub)
for chave, versoes in sorted(satelites.items()):
    print(chave, versoes)
```

A entrega de 12 de março da paciente P1 não gerou versão, porque nada mudou. O programa descobriu isso sozinho, lendo o histórico. A prova é curta, e as **hipóteses** é que dão trabalho:
- **Todas as entregas.** Se a origem envia só o estado do dia e uma carga falhou, aquele dia não volta.
- **Sem alteração.** Quem "corrige" um arquivo bruto destrói a prova. Correção é entrega nova.
- **Com data de chegada e fonte.** Um arquivo sem esses dois campos é um monte de dados sem história.
- **Legível.** Um formato que ninguém mais abre, ou uma coluna cujo significado se perdeu, conta como ausente. Guarde o esquema junto.

O caminho contrário não existe. De uma estrela com atributos sobrescritos, não se recupera o que cada fonte disse. Por isso a terceira opção da Aurora, "só a estrela", foi recusada: ela é a única que fecha uma porta.

```svg alt="Das fontes, o dado vai para o bruto. Do bruto saem duas setas cheias: para a estrela e para o vault. Da estrela para o bruto há uma seta cortada" legenda="Siga as setas. A partir do bruto dá para refazer a estrela e o vault. A partir da estrela não dá para voltar."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="10" y="96" width="92" height="54" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="56.0" y="129.0" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">fontes</text><rect x="150" y="86" width="100" height="74" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="120.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">bruto</text><text x="200.0" y="141.0" fill="#e6edf3" font-size="15" text-anchor="middle">completo</text><rect x="296" y="24" width="94" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="343.0" y="57.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">estrela</text><rect x="296" y="170" width="94" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="343.0" y="203.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">vault</text><path d="M103 123H146" stroke="#a9b7c6" stroke-width="3"/><path d="M251 108L292 60" stroke="#6aaeff" stroke-width="3"/><path d="M251 140L292 190" stroke="#34d399" stroke-width="3"/><path d="M137 116l10 7l-10 7" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M281 63l12-4l0 12" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M292 179l1 13l-12 -4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M193 73l7 10l7-10" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M296 38H200V82" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M230 28l20 20M250 28l-20 20" stroke="#fb8b8b" stroke-width="4"/><text x="120" y="44" fill="#fb8b8b" font-size="15" text-anchor="middle">não dá</text><text x="120" y="64" fill="#fb8b8b" font-size="15" text-anchor="middle">para voltar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M103 123H146"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M251 108L292 60"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M251 140L292 190"/></circle><text x="200" y="248" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">quem guarda o bruto pode mudar de ideia</text></svg>
```

## Quando esperar vale mais do que acertar
Com o bruto guardado, começar pela estrela é uma aposta com saída. Quanto vale a saída? Use as horas inventadas da parte curta. Hoje há duas fontes. Com chance $p$, chegarão $k$ fontes novas.

- Começar pelo vault custa 340 horas, mais $20k$ se as fontes chegarem.
- Começar pela estrela custa 240. Se as fontes chegarem, há duas saídas: estender a estrela, por $70k$, ou trocar para o vault, por $T$ horas. Escolhe-se a menor.

Começar pelo vault compensa quando $340 + 20kp < 240 + p \cdot \min(70k, T)$, ou seja, quando

$$ p > \frac{100}{\min(70k, T) - 20k} $$

e nunca compensa se o denominador for menor ou igual a 100.

```python rodar
def chance_minima(novas, troca):
    alem_da_estrela = min(70 * novas, troca)
    ganho = alem_da_estrela - 20 * novas
    return 100 / ganho if ganho > 100 else None


print("fontes novas  trocar custa  comece pelo vault se")
for novas in (2, 4, 10):
    for troca in (250, 400, 700):
        p = chance_minima(novas, troca)
        texto = "nunca" if p is None else f"chance > {p:.0%}"
        print(f"{novas:>12}  {troca:>10} h  {texto}")
```

Três leituras saem da tabela. Com duas fontes novas, nem a certeza de crescer justifica começar pelo vault. Com quatro, a chance precisa passar da metade, e o custo da troca quase não importa, porque estender a estrela sai mais barato que trocar. Só com dez fontes novas **e** uma troca cara é que uma chance pequena, de 20%, já justifica o vault hoje.

O modelo deixa três coisas de fora. Trocar mais tarde pega o sistema em uso, com pessoas dependendo dele, e isso custa além das horas. Esperar traz informação: em um ano, a equipe conhece as fontes e erra menos. E, em dez semanas, a Aurora precisa de um painel. O primeiro fator puxa para o vault, e os outros dois puxam para esperar. A ideia geral, de ajustar o rigor da decisão ao custo de voltar atrás, está em [aula:reversivel].

## Tabela gerada não custa o mesmo que tabela escrita
O vault tem muitas tabelas e poucos **moldes**. Todo hub se carrega do mesmo modo, e o mesmo vale para links e satélites. Se $a$ é o custo de construir e testar um molde e $b$ o de configurar cada tabela, o total é $3a + bV$ com gerador. Sem gerador, é $dV$, em que $d$ é o custo de escrever e testar uma carga à mão. O gerador compensa quando $V > 3a/(d - b)$.

Com números inventados, $a = 40$, $b = 1$ e $d = 7$ horas, o limite é de 20 tabelas. A Aurora, com 19, ficaria na fronteira. Com uma ferramenta pronta, $a$ cai e vira preço de licença e tempo de aprendizado.

Que evidência há de que a automação funciona? Oliveira, em uma dissertação no ISCTE, em Lisboa, construiu com uma ferramenta de automação um repositório em terceira forma normal e cinco áreas dimensionais em oito semanas, com uma pessoa [@oliveira2019, p. 64]. O resultado impressiona e prova menos do que parece. A própria autora anota que não houve um projeto igual, feito à mão, para comparar, e que a pesquisa de opinião teve 19 respostas [@oliveira2019, p. 67]. E um detalhe interessa a esta aula: com automação, uma pessoa entregou estrela e repositório **sem** vault. A ferramenta baixa o custo de todos os modelos, e não só o do vault.

A automação também tem fronteira. Krneta e colegas, que propõem um algoritmo para derivar áreas dimensionais de um vault, reconhecem que definir medidas e dimensões exige a participação de quem usa [@krneta2016, p. 475]. O molde escreve a carga. Ele não descobre a chave de negócio nem o significado de "paciente ativo".

## Entre os dois extremos há quatro paradas
A discussão costuma opor vault e estrela, e deixa de fora os modelos do meio. Eles merecem uma linha cada, porque às vezes são a resposta.

| Alternativa | O que guarda do passado | O que custa | Quando olhar para ela |
|---|---|---|---|
| Bruto e estrela | tudo no bruto, versões na dimensão | responder a perguntas raras exige programar | poucas fontes, equipe pequena |
| Terceira forma normal com versões | cada mudança, em tabelas de cabeça e de versão | muda a estrutura quando a origem muda | poucas fontes ricas em relações |
| Versões da própria tabela aberta | retratos da tabela inteira ([aula:viagem]) | dura só o prazo de retenção | desfazer um erro recente |
| Vault só no núcleo disputado | tudo, por fonte, no que interessa | duas técnicas na mesma casa | duas ou três entidades vindas de muitas fontes |
| Vault completo | tudo, por fonte | tabelas, moldes e equipe | muitas fontes, mudança e prova frequentes |

A segunda linha é a que mais se esquece. Giebler e colegas a compararam com o vault: ela também não depende do caso de uso e também permite auditoria, mas sofre com mudança de estrutura e com a dependência entre cargas [@giebler2019, p. 12-13]. Se as fontes são duas e estáveis, essas duas fraquezas quase não aparecem.

A terceira engana. Uma tabela aberta permite ler o estado de ontem, e há quem conclua que o histórico está resolvido. Ela guarda retratos por um prazo, para operar, e a limpeza periódica os apaga. Serve para corrigir um acidente da semana, e não para responder a uma auditoria de três anos atrás.

A quarta costuma ser a melhor resposta para uma empresa grande com um só ponto de conflito. Se paciente e convênio vêm de nove sistemas e todo o resto vem de um, o vault de duas entidades tem 2 hubs, 1 link e até 18 satélites. O resto segue pelo caminho curto. O custo é manter dois jeitos de fazer, e exige escrever em uma frase qual critério manda uma entidade para um lado ou para o outro.

## Como as empresas escolhem de fato
Até aqui, a decisão foi tratada como conta. Ariyachandra investigou, em tese de doutorado, como ela acontece. Ouviu especialistas e depois analisou 384 respostas de empresas que já tinham um data warehouse, distribuídas entre três arquiteturas: áreas independentes, barramento de Kimball e repositório central [@ariyachandra2004, p. 163 e 238].

Os fatores com maior poder de previsão foram três: ver o data warehouse como infraestrutura estratégica, a capacidade percebida da equipe e a disponibilidade de recursos [@ariyachandra2004, p. 213]. Nenhum é uma propriedade dos dados.

E o resultado? As áreas independentes ficaram abaixo das outras em qualidade e benefício. Entre barramento e repositório central, **não houve diferença significativa** de sucesso, embora o repositório tenha custado mais e demorado mais [@ariyachandra2004, p. 233-236]. A autora oferece uma explicação: as duas arquiteturas foram copiando ideias uma da outra até ficarem parecidas.

Para a nossa decisão, o estudo sugere duas coisas e não prova nenhuma, porque é de 2004 e não inclui o vault. A primeira: entre duas arquiteturas que integram os dados com disciplina, a escolha pode importar menos do que a existência da disciplina. A segunda: se a equipe é o que prevê a escolha, convém perguntar por ela em voz alta. As respostas foram dadas de memória, por quem participou da escolha, o que favorece avaliações generosas [@ariyachandra2004, p. 234].

## A norma pede o resultado, e quase ninguém chegou lá
Os princípios de Basileia para dados de risco pedem arquitetura que sustente a agregação em tempos normais e de crise, e dados conciliados com as fontes [@bcbs239]. Não citam modelo de tabela. Pedem até algo que o vault, sozinho, não dá: um dicionário de conceitos, para que o dado tenha a mesma definição no banco todo, e o esforço por uma fonte de referência para cada tipo de risco [@bcbs239, parágrafos 36 e 37]. O vault guarda o que cada sistema disse. Decidir quem tem razão é outra etapa. Quem diz "o regulador exige Data Vault" está vendendo algo.

O relatório de acompanhamento de 2023 mostra onde está a dificuldade. De 31 bancos de importância global, **dois** cumpriam por completo todos os princípios, e nenhum princípio era cumprido por todos [@bcbs559, p. 3]. Entre os obstáculos, os supervisores apontam sistemas antigos, falta de um vocabulário comum e linhagem incompleta, além de conselhos que não dão orçamento nem atenção ao tema [@bcbs559, p. 5]. Um modelo com origem em cada linha ajuda na linhagem. Vocabulário comum e atenção do conselho não vêm em nenhum modelo.

# quebre
## Seis maneiras de um vault dar errado, com o sinal de cada uma
| O que acontece | Sinal que aparece cedo | O que fazer |
|---|---|---|
| Vault sem estrela, com o BI ligado nele | painéis com mais de cinco junções | publicar a camada dimensional antes do terceiro painel |
| Hub por sistema, e não por conceito | dois hubs de paciente | voltar ao negócio e definir a chave |
| Regra de negócio em toda parte | o mesmo cálculo em duas cargas | separar o bruto do calculado, com dono |
| Moldes que ninguém entende | uma só pessoa consegue mudar uma carga | parar de criar tabelas e formar a equipe |
| Vault de uma fonte só | todos os satélites vêm do mesmo sistema | congelar o vault e servir a partir do bruto |
| Custo já gasto como argumento | "agora que começamos..." | refazer a conta só com o que falta gastar |

O segundo e o terceiro sinais têm base em campo. No estudo de Giebler e colegas, os problemas não cobertos pela referência do método foram cinco: códigos ambíguos entre fontes, regras que não eram claramente técnicas nem de negócio (conversão de moeda, por exemplo), dados de sensores em volume, papéis em uma relação (endereço de cobrança e de entrega) e onde guardar o resultado de análises [@giebler2019, p. 9-10]. Os autores concluem que o modelo serve, **desde que** a empresa escreva as próprias regras complementares [@giebler2019, p. 11]. Uma equipe de duas pessoas precisa pôr esse trabalho na conta.

O último sinal é o mais comum e o mais humano. As 300 horas já gastas não voltam, e não entram na decisão de hoje. O que entra é: quanto falta para o vault ser útil, contra quanto falta para a alternativa ser útil, partindo do que existe agora.

## Sair de um vault também é um projeto
Quem herdou um vault que não se paga tem três saídas, em ordem crescente de custo.

1. **Congelar.** Nenhuma tabela nova. As fontes novas vão para o bruto e a estrela, e o que existe continua carregando. Custa pouco e já interrompe o crescimento.
2. **Esvaziar por cima.** A estrela passa a ler do bruto, uma dimensão por vez, com as duas versões rodando em paralelo até os totais baterem. O vault perde leitores até não ter nenhum.
3. **Guardar e desligar.** Exporte os satélites para o arquivo bruto, com data e origem, e apague as cargas. O histórico fica, a manutenção acaba.

O passo que não se pode pular é verificar se o bruto cobre o período do vault. Em muitos projetos, o vault foi criado antes de haver bruto, e ele é a única cópia do passado. Nesse caso, os satélites **são** o arquivo, e apagá-los é o erro sem volta.

## Quem anunciou o vault precisa de uma porta para sair
As três saídas acima são técnicas. Quase sempre há uma quarta dificuldade: alguém prometeu o vault em público. A cena é composta e fictícia, com números inventados.

Uma concessionária administra quatro rodovias com pedágio. Há 14 meses, na reunião anual, o diretor Gilberto anunciou "um vault que vai responder a qualquer pergunta sobre qualquer dia". Eram três fontes. Continuam sendo três. Ninguém perguntou ainda o que se sabia em uma data. Nilo, que cuida dos painéis, espera há cinco meses pelos números de fluxo das praças.

Anahí liderou a construção. Ela refaz a conta, como manda a tabela, **só com o que falta gastar**:

| Caminho | Horas que faltam | Quando Nilo recebe |
|---|---|---|
| Terminar o vault e fazer a estrela em cima | 900 | em sete meses |
| Congelar o vault (120) e fazer a estrela a partir do bruto (260) | 380 | em três meses |

As 2.900 horas já gastas não estão na tabela, e é a primeira coisa que Gilberto nota. "Então jogamos fora 14 meses?"

### Os três têm o que perder
**Gilberto** deu a palavra. Se o vault parar, a próxima promessa dele valerá menos, inclusive a verba que ele defende para a equipe. **Anahí** aprendeu o método à noite, por conta própria, e o projeto é a prova de que sabe. Foi ela quem trouxe a conta que o encerra, o que pede coragem e quase nunca é notado. **Nilo** tem razão no prazo, e fala dele com uma ironia que fecha a conversa.

Repare na objeção de Gilberto depois da pausa: "e se comprarem outra concessionária?". Pode ser um argumento técnico, e a parte "Linha a linha" ensina a tratá-lo: com que chance, e quantas fontes? Pode ser também um jeito de não dizer "eu prometi". Não é preciso adivinhar. Responda à pergunta técnica com seriedade e abra espaço para a outra.

### A pesquisa não está toda do mesmo lado
Roth, Robbert e Straus reuniram 98 medidas e concluíram que o efeito do gasto passado existe, com tamanho que depende do tipo de decisão [@roth2014]. Lemos o resumo.

"Leve ao comitê" também não resolve sozinho. No Brasil, Paraboni e colegas deram cinco situações a 190 estudantes, que responderam sozinhos, em duplas ou em trios. Uma delas: pôr mais 3 milhões de reais em um projeto que já custou 15, quando outra empresa já anuncia um modelo mais moderno. Continuariam 76,5% das pessoas sozinhas, 90% das duplas e quase todos os trios. O conjunto dos testes não permitiu dizer que grupos decidem melhor nem pior [@paraboni2019, seções 4 e 5]. São estudantes, dinheiro imaginário e grupos pequenos, limites que os autores declaram.

Do outro lado, McAfee, Mialon e Mialon sustentam que levar em conta o que já se gastou pode ser **racional**, por três motivos: o gasto traz informação, desistir afeta a reputação, e há limites de tempo e de dinheiro [@mcafee2010]. Também lemos só o resumo. É um argumento teórico, e ajuda aqui. A reputação de Gilberto é um custo real. O erro seria deixá-la agir escondida, vestida de "e se comprarem outra concessionária?".

### Uma linha a mais na tabela
Anahí acrescenta a linha que faltava: "custo de voltar atrás em público". E propõe congelar, com três condições escritas:

1. o vault reabre se uma quarta fonte for contratada ou se duas auditorias pedirem o que se sabia em uma data;
2. as cargas atuais seguem vivas, porque o bruto só existe há oito meses, e o vault é a única cópia dos seis meses anteriores;
3. Gilberto conta a mudança na próxima reunião, com o que se aprendeu.

O preço existe. Dois jeitos de fazer convivem por mais de um ano, e o vault parado ainda pede 18 horas por mês. Se a compra acontecer em janeiro, terão perdido tempo. Anahí deixa de ter o projeto pelo qual era conhecida, e alguém precisa conversar com ela sobre o próximo.

::: exercicio Escreva a fala de quem prometeu
Escreva o que Gilberto dirá na reunião, em até seis frases. Ele não pode fingir que o plano sempre foi este, nem transformar a fala em um pedido de desculpas sem conteúdo.
:::
::: solucao
Uma versão: "No ano passado, anunciei um vault para responder a qualquer pergunta sobre qualquer dia. Eu esperava mais fontes e mais auditorias, e elas não vieram. Continuar custaria 900 horas; parar aqui e publicar os painéis custa 380. Vamos parar de ampliar o vault, manter o que ele guarda e entregar o fluxo das praças em três meses. A Anahí fez a conta que mudou a minha decisão. Se uma quarta fonte entrar, eu trago este assunto de volta."

**Correção, de 0 a 5.** Diz o que foi prometido e que a decisão mudou (1). Diz o que era esperado e não aconteceu, sem culpar a equipe (1). Mostra a conta com o que falta, e não com o que já foi (1). Dá crédito a quem trouxe a má notícia (1). Diz o sinal que reabre o assunto (1). Perde ponto quem escreve "como sempre planejamos".
:::

**Um degrau acima.** Uma principal teria escrito a condição de saída no dia do anúncio, quando ela não custava orgulho a ninguém. Uma diretora repara no que a própria reunião anual premia. Se só aparecem ali promessas sem data de revisão, toda revisão parecerá recuo, e a próxima Anahí guardará a conta na gaveta.

## O bruto também falha
A alternativa recomendada nesta aula tem os seus modos de falhar, e seria desonesto calar.

**O arquivo que ninguém lê.** Guardar tudo sem catálogo produz um depósito. Se responder a uma pergunta de auditoria leva três semanas de programação, a prova existe em teoria. Teste: uma vez por trimestre, escolha uma data e um paciente e cronometre a resposta.

**A dimensão que perde versões.** A estrela com histórico tipo 2 só guarda o que a carga viu. Se um atributo mudou duas vezes entre duas cargas, a versão do meio não existe em lugar nenhum. O vault tem exatamente o mesmo limite, porque também depende da entrega. Quem precisa de cada mudança precisa ler o log do banco de origem ([aula:cdc]).

**A regra que mudou.** Refazer a estrela do ano passado com a regra de hoje dá um número diferente do que foi publicado. Guarde a versão da regra junto com o resultado. O bruto permite recalcular, e não diz qual cálculo foi usado.

**A pessoa que pede para sair.** Imutável e "apague os meus dados" se contradizem. A saída usual é cifrar os dados de cada pessoa com uma chave própria e destruir a chave. Isso vale para o bruto e para o vault, e precisa ser desenhado antes.

## O que há de fraco na evidência a favor e contra
**Quem escreve.** O método tem livro, certificação e consultoria. Os autores do método são a fonte de muitas das afirmações sobre as vantagens dele. Gribova, que revisou só artigos, anota a escassez de pesquisa e de pontos de vista [@gribova2022, p. 12].

**Quem responde.** As entrevistas de Vines e Tanasescu foram com pessoas que **usaram** o vault. Quem avaliou e desistiu não está na amostra. É um viés de sobrevivência, e ele favorece o método.

**O que se compara.** Não encontramos nesta busca um estudo que construísse o mesmo data warehouse com e sem vault e medisse esforço ao longo de anos. É a comparação que resolveria a questão, e ela é cara. Os experimentos existentes medem tempo de consulta, que é a parte em que já se sabia que o vault perde.

**O que se conta contra.** As críticas também são frágeis. "É complexo demais" costuma vir de quem viu um projeto mal conduzido. Um projeto ruim com vault não prova que a estrela teria ido melhor com a mesma equipe e o mesmo prazo.

::: limite Onde esta aula se apoia em opinião
A recomendação "bruto e estrela para começar" combina uma prova (o vault pode ser refeito), um modelo com horas inventadas e o julgamento da autora sobre equipes pequenas. A prova é sólida, o modelo depende dos seus números, e o julgamento pode estar errado no seu caso.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio A matriz de fontes
Uma escola tem quatro entidades (aluno, professor, turma e disciplina), três relações e três sistemas. O de matrícula fala de aluno, turma e disciplina. O de folha fala de professor. O de notas fala de aluno e disciplina. Quantos satélites o vault teria? E pela fórmula do teto?
:::
::: solucao
Somando a matriz: 3 + 1 + 2 = 6 satélites. O teto seria $4 \cdot 3 = 12$. A cobertura é de 50%. O vault teria $4 + 3 + 6 = 13$ tabelas, e não 19.
:::

::: exercicio O ponto de virada da sua equipe
Uma equipe estima: vault com 200 horas iniciais e 45 por fonte; estrela com 80 iniciais e 60 por fonte. Ache o ponto de virada. Depois suponha que a equipe subestime em 40% o custo por fonte do vault. O que acontece?
:::
::: solucao
$S^* = (200 - 80)/(60 - 45) = 8$ fontes. Com 40% a mais, o custo por fonte do vault vai a 63 horas, maior que o da estrela. O denominador fica negativo, e o ponto de virada deixa de existir: a estrela é mais barata para qualquer número de fontes. Uma estimativa que muda de "oito" para "nunca" com um erro comum não deveria decidir nada sozinha.
:::

::: exercicio Quatro pedidos de auditoria
Diga o mínimo que atende cada pedido. (a) "Mostre o relatório que vocês enviaram em 30 de junho." (b) "Que endereço esta paciente tinha em maio?" (c) "Prove que o laboratório mandou este resultado no dia 12." (d) "Toda semana, para qualquer data, compare o que os oito sistemas diziam sobre o convênio."
:::
::: solucao
(a) O arquivo do relatório publicado, guardado com data. (b) Uma dimensão com histórico tipo 2. (c) A entrega bruta do dia 12, sem alteração, com origem e data. (d) Aqui o pedido é frequente, cruza oito fontes e aceita qualquer data. É o caso em que o vault, ou um histórico equivalente por fonte, tende a se pagar.
:::

::: exercicio Comece agora ou espere
Uma equipe tem duas fontes. Os custos são os da aula, e a troca posterior custaria 500 horas. A direção diz que há 40% de chance de comprar uma rede que traria oito fontes. Comece pelo vault? E se a troca custasse 700 horas?
:::
::: solucao
Com $k = 8$, estender a estrela custa $70 \cdot 8 = 560$ horas. Com troca a 500, a menor saída é 500. O ganho é $500 - 160 = 340$, e o limite, $100/340 = 29\%$. Como 40% passa de 29%, o modelo recomenda o vault. Com troca a 700, a menor saída passa a ser estender, 560; o ganho é 400 e o limite, 25%. A recomendação se mantém. Repare que ela se apoia em um número, 40%, que saiu de uma conversa. Antes de gastar 100 horas a mais, vale perguntar o que se saberá daqui a dois meses.
:::

::: exercicio Ache o furo na garantia
Uma equipe diz: "guardamos o bruto, podemos refazer tudo". A origem envia, toda noite, o estado atual dos contratos. Na semana passada a carga falhou por três noites. Além disso, um analista corrigiu à mão um arquivo com datas trocadas. Quais hipóteses do teorema foram quebradas, e o que ainda dá para afirmar?
:::
::: solucao
Duas. "Todas as entregas" falhou: três retratos não existem, e uma mudança que surgiu e sumiu naqueles dias é invisível. "Sem alteração" também: o arquivo corrigido já não prova o que a origem enviou. Ainda dá para afirmar o estado em todas as outras noites, e que qualquer mudança que persistiu foi vista na primeira carga seguinte, com data atrasada em até três dias. Medidas: pedir à origem o reenvio com a data original, se ela a tiver; bloquear escrita na pasta; registrar a correção como entrega nova.
:::

::: exercicio Uma regra de arrependimento
Quando ninguém aceita dar uma probabilidade, um critério é o **arrependimento**: em cada futuro, a diferença entre o custo da sua escolha e o da melhor escolha possível. Com $k = 10$ e troca a 400 horas, calcule o arrependimento máximo de começar pelo vault e de começar pela estrela. Mostre depois para quais valores do custo de troca $T$ o critério muda de escolha, supondo $T \le 700$.
:::
::: solucao
Se as fontes não vierem, o vault custa 340 e a estrela, 240. O arrependimento do vault é 100, e o da estrela, 0. Se vierem, o vault custa $340 + 200 = 540$, e a estrela, $240 + 400 = 640$. O arrependimento do vault é 0, e o da estrela, 100. Os máximos são iguais, 100 e 100: o critério fica indiferente.

No caso geral, se as fontes vierem, a estrela custa $240 + T$ e o vault, 540. O arrependimento da estrela é $\max(0,\ T - 300)$, e o do vault, se não vierem, é sempre 100. O critério escolhe a estrela quando $T < 400$ e o vault quando $T > 400$. Ele é prudente e ignora a probabilidade: trata como igualmente preocupantes um futuro provável e um improvável. Use-o quando a chance é de fato desconhecida, e não quando ela é desconfortável de estimar.
:::

::: exercicio Quanto vale uma previsão melhor
Suponha que, por 30 horas de investigação, a equipe descubra com certeza se as dez fontes virão. A troca custa 700 horas, e hoje a equipe acredita em 30% de chance. Vale a pena investigar? Escreva a condição geral em $p$.
:::
::: solucao
Sem investigar, compare os custos esperados. Vault: $340 + 0{,}3 \cdot 200 = 400$. Estrela: $240 + 0{,}3 \cdot 700 = 450$. A melhor escolha é o vault, com 400.

Sabendo antes: se as fontes vierem, escolhe-se o vault, 540; senão, a estrela, 240. O custo esperado é $0{,}3 \cdot 540 + 0{,}7 \cdot 240 = 330$. A informação economiza 70 horas e custa 30. Vale.

No caso geral, sem informação o custo é $\min(340 + 200p,\ 240 + 700p)$, e com informação é $240 + 300p$. O valor da informação é $\min(100 - 100p,\ 400p)$. Ele cresce até o ponto em que as duas escolhas empatam, $p = 0{,}2$, onde vale 80 horas, e cai depois. Investigar por 30 horas compensa quando $400p > 30$ e $100 - 100p > 30$, isto é, para $p$ entre 7,5% e 70%. A lição é geral: a informação vale mais quando você está em dúvida, e pouco quando a resposta já é quase certa.
:::

## Um roteiro para decidir em uma tarde
1. Preencha a matriz de fonte por entidade e calcule a cobertura.
2. Liste os pedidos de prova dos últimos dois anos e classifique cada um na tabela da parte "A ideia".
3. Conte as fontes que entraram e as mudanças de estrutura dos últimos três anos.
4. Estime os quatro custos e varie cada um em 40%. Se a escolha muda, a conta não decide.
5. Pergunte quem, pelo nome, sabe manter cada alternativa quando a pessoa principal sair.
6. Escreva a decisão, o motivo da recusa das outras e o sinal que a reabre. A aula [aula:adr] mostra o formato.

## Uma pesquisa pequena e viável
A pergunta: **quanto esforço uma fonte nova custa, com e sem vault?** Escolha dois projetos de código aberto ou internos, um com vault e outro com estrela sobre bruto. No histórico do repositório, separe as alterações ligadas à entrada de cada fonte. Para cada uma, conte arquivos **criados** e arquivos **modificados**, e os dias entre a primeira e a última alteração. A previsão do método é clara e pode falhar: no vault, os modificados devem ficar perto de zero, e na estrela devem crescer com o número de fontes já presentes. Ameaças: equipes diferentes, fontes de dificuldade diferente e poucos casos. Com duas dezenas de fontes dá para descrever, e não para generalizar.

# lembrar
## O que sustenta cada parte da decisão
| Afirmação | Apoio |
|---|---|
| O vault pode ser refeito a partir do bruto completo | prova, com quatro hipóteses |
| O ponto de virada é instável quando os custos por fonte se aproximam | conta |
| Dez fontes é o caso típico para o vault | opinião de oito pessoas entrevistadas |
| Barramento e repositório central não diferem em sucesso | pesquisa com 384 respostas, de 2004, por autoavaliação |
| Automação reduz o esforço | um caso sem comparação e 19 respostas |
| Vault ocupa mais espaço | um experimento: 2,9 vezes, sem histórico |
| A maior parte dos esquemas de código aberto muda pouco | medida em 327 repositórios |

## Perguntas em aberto e como atacá-las
::: aberto O vault reduz mesmo o custo de mudar?
É a promessa central, e a evidência é de relatos. Gribova encontrou a afirmação repetida em vários artigos e registrou que o preço dela é a complexidade [@gribova2022, p. 11]. **Método:** acompanhar por um ano a entrada de fontes em projetos dos dois tipos. **Dado:** alterações no repositório e horas registradas. **Ameaça:** quem escolhe o vault espera mais mudança e se prepara melhor para ela. **O que mudaria a conclusão:** se o esforço por fonte na estrela sobre bruto não crescer com o número de fontes, o principal argumento a favor do vault perde força.
:::

::: aberto A automação muda a escolha ou só a velocidade?
Se gerar código ficou barato para qualquer modelo, a vantagem do vault, ter poucos moldes, pode encolher. **Método:** construir o mesmo caso com as duas estruturas e o mesmo gerador, por equipes sorteadas. Oliveira propõe uma comparação desse tipo entre automação e desenvolvimento à mão [@oliveira2019, p. 68]. **Ameaça:** efeito de aprendizado entre a primeira e a segunda construção. **O que mudaria a conclusão:** tempos parecidos na construção e diferentes na manutenção, ou o contrário.
:::

::: aberto Modelos de linguagem que leem o modelo
Quando quem consulta é um programa que escreve SQL, a dificuldade de um esquema com muitas junções muda de natureza. Não encontramos, nesta busca, estudo que comparasse os dois modelos nesse uso. **Método:** as mesmas 50 perguntas, com resposta conferida, sobre a estrela e sobre o vault. **Ameaça:** nomes de tabelas ajudam mais do que a estrutura. **O que mudaria a conclusão:** acerto igual nos dois, que enfraqueceria o argumento da camada dimensional como interface.
:::

## O que faria mudar de ideia
Uma boa decisão traz a condição que a derruba. Para a Aurora, "bruto e estrela" cai se a quarta fonte entrar, se uma auditoria real levar mais de alguns dias para ser respondida ou se a equipe ganhar gerador e experiência. Para quem já tem um vault, a decisão cai se, em dois anos, nenhuma fonte entrou e nenhuma pergunta sobre o passado foi feita. Nos dois casos, o sinal é observável, e alguém precisa ser responsável por olhar.

Para ver os três modelos responderem às mesmas perguntas, siga para [aula:tresmod]. Para a carga e a consulta do vault, volte a [aula:vault2].
