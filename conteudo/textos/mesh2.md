# ideia
## Cada princípio conserta um estrago feito pelo anterior
Os quatro princípios costumam aparecer em uma lista, como quem recita as estações do ano. No texto de Zhamak Dehghani eles formam uma corrente. O segundo existe por causa do que o primeiro provoca, e assim por diante [@dehghani2020].

Comece pela dor. Um time central recebe pedidos de toda a organização e não conhece o assunto de ninguém. A primeira resposta é a **posse por domínio**: quem entende de matrícula cuida dos dados de matrícula. Resolve a distância entre o dado e quem o entende. Cria outra coisa. Agora há muitos lugares guardando dados, cada um pensando em si, e a própria autora avisa que o problema antigo dos silos ficaria pior.

Daí o segundo, o **dado como produto**. A área passa a ter clientes, e responde por eles. Resolve o isolamento. Só que publicar bem dá trabalho: armazenar, transformar, documentar, vigiar. São habilidades especializadas, difíceis de repetir em cada área, diz ela.

Vem então a **plataforma de autosserviço**, que faz uma vez o que todas repetiriam. Resolve o custo. E deixa um problema final: muitos produtos bem-feitos que não se encaixam. A **governança federada e computacional** combina o que precisa ser igual e entrega a execução à plataforma.

```svg alt="Quatro caixas ligadas por setas. Posse conserta a distância e cria silos. Produto conserta os silos e cria custo. Plataforma conserta o custo e cria peças que não se encaixam. Regras consertam o encaixe" legenda="Leia de cima para baixo. À esquerda, o princípio. À direita, o estrago que ele deixa para o seguinte. Pare em qualquer degrau e você fica com o estrago daquele degrau."
<svg viewBox="0 0 400 342" font-family="system-ui"><rect width="400" height="342" fill="#0f1419"/><rect x="12" y="12" width="132" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="78" y="48" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">posse</text><text x="162" y="38" font-size="15" text-anchor="start" fill="#e6edf3">conserta: a distância</text><text x="162" y="62" font-size="15" text-anchor="start" fill="#fb8b8b">deixa: silos</text><path d="M78 74V88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 97l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="98" width="132" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="78" y="134" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">produto</text><text x="162" y="124" font-size="15" text-anchor="start" fill="#e6edf3">conserta: os silos</text><text x="162" y="148" font-size="15" text-anchor="start" fill="#fb8b8b">deixa: custo em cada área</text><path d="M78 160V174" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 183l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="184" width="132" height="60" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="78" y="220" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">plataforma</text><text x="162" y="210" font-size="15" text-anchor="start" fill="#e6edf3">conserta: o custo</text><text x="162" y="234" font-size="15" text-anchor="start" fill="#fb8b8b">deixa: peças que não encaixam</text><path d="M78 246V260" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 269l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="270" width="132" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="78" y="306" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">regras</text><text x="162" y="296" font-size="15" text-anchor="start" fill="#e6edf3">conserta: o encaixe</text><text x="162" y="320" font-size="15" text-anchor="start" fill="#fb8b8b">deixa: quem escreve a regra?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M78 74V266"/></circle></svg>
```

A corrente explica por que "faltando um, os outros perdem força", a frase com que esta aula abriu. Ela também entrega um teste. Se alguém propõe adotar só o começo, pergunte pelo estrago que ficará sem conserto, e quem vai conviver com ele.

::: definicao Data mesh, nesta aula
Um arranjo de **responsabilidades** sobre dados de análise em que quem conhece o assunto publica e responde pelo dado, trata as outras áreas como clientes, usa uma plataforma comum para não construir tudo sozinho e segue poucas regras combinadas por todos e aplicadas pela máquina. É um jeito de organizar gente e decisão. Nenhum programa o entrega pronto.
:::

A palavra "análise" restringe bastante. Dehghani separa os dados que fazem o serviço funcionar, como a matrícula que acabou de ser digitada, dos dados que contam a história do serviço ao longo do tempo. A proposta trata dos segundos e recomenda manter as duas preocupações separadas por enquanto [@dehghani2020].

## "Necessários e suficientes" é uma aposta, e dá para discutir com ela
A autora escreveu que pretendia que os quatro fossem, em conjunto, necessários e suficientes [@dehghani2020]. A expressão vem da lógica e promete duas coisas bem fortes.

- **Necessários:** se faltar um, a promessa de crescer com qualidade não se cumpre.
- **Suficientes:** se os quatro estiverem lá, ela se cumpre, sem precisar de um quinto.

Repare no verbo: *pretendia*. É a intenção de quem desenhou, e não o resultado de um estudo. Para derrubar a primeira metade, serviria uma organização que cresceu bem sem um dos quatro. Para derrubar a segunda, uma que tinha os quatro e emperrou por outro motivo, como falta de gente ou uma direção que mudou de ideia.

Quem foi a campo encontrou respostas que não combinam entre si.

| Fonte | O que diz sobre os quatro juntos | De onde fala |
|---|---|---|
| Dehghani, 2020 | Necessários e suficientes em conjunto, por intenção | Autora da proposta, então em uma consultoria [@dehghani2020] |
| Bode e colegas, 2024 | As pessoas entrevistadas dão importância à combinação. Obrigadas a escolher, põem posse e produto na frente | 15 entrevistas [@bode2024, p. 8] |
| Winter e Hackl, 2025 | Todas adotam os princípios, de modos e em graus diferentes | Dez grandes organizações suíças [@winter2025, p. 1] |
| Blohm e colegas, 2024 | Produto, malha e *data fabric* podem existir separados; o potencial inteiro viria da combinação | Artigo conceitual, sem medição [@blohm2024, p. 645] |
| Goedegebuure e colegas, 2024 | Há organizações para as quais a malha não serve | 114 textos de praticantes [@goedegebuure2024, p. 17] |

Winter e Hackl trazem ainda uma observação que esfria os dois lados. Eles registram que faltam implantações de fato da malha, e que por isso a análise precisa ir mais fundo [@winter2025, p. 12]. Se quase ninguém tem os quatro por inteiro, quase ninguém testou se eles bastam.

A posição desta aula: trate os quatro como **complementares**, palavra que tem sentido preciso e que vamos pôr em números na seção "Veja acontecer". Complementar é menos do que necessário. Dá para ter parte e colher algo. O que muda é quanto cada parte rende sem as outras.

## Descentralizar uma coisa costuma exigir centralizar outra
"Data mesh é descentralizar os dados." A frase está metade certa. Robert Winter e Tobias Hackl propõem desenhar a questão em dois eixos: **quem escreve a regra** e **quem a executa** [@winter2025, p. 10]. Cada organização é um ponto nesse mapa, e pode andar em direções diferentes em cada eixo.

```svg alt="Mapa com dois eixos. Na horizontal, quem executa, do centro às áreas. Na vertical, quem escreve a regra, das áreas ao centro. O armazém clássico fica onde tudo é central; a malha, onde a regra é comum e a execução é das áreas; ilhas, onde tudo é de cada área" legenda="A malha anda para a direita e continua em cima. Quem anda para a direita e desce ao mesmo tempo chega às ilhas. Desenho da aula, com os eixos de Winter e Hackl."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="64" y="20" width="160" height="110" fill="#17202c" stroke="#3b4a5c"/><rect x="224" y="20" width="160" height="110" fill="#173a30" stroke="#34d399" stroke-width="3"/><rect x="64" y="130" width="160" height="110" fill="#17202c" stroke="#3b4a5c"/><rect x="224" y="130" width="160" height="110" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="144" y="62" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">armazém</text><text x="144" y="84" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">clássico</text><text x="304" y="54" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">malha</text><text x="304" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">regra comum,</text><text x="304" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">mão das áreas</text><text x="144" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">raro: o centro</text><text x="144" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">executa regras</text><text x="144" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">de cada área</text><text x="304" y="180" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">ilhas</text><text x="304" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">cada um por si</text><text x="144" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">o centro</text><text x="304" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">as áreas</text><text x="224" y="284" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">quem executa</text><text x="32" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">centro</text><text x="32" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">áreas</text><text x="8" y="14" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">quem escreve a regra</text><path d="M186 116H252" stroke="#facc15" stroke-width="3" fill="none"/><path d="M262 116l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M186 116H254"/></circle></svg>
```

Pelos autores, uma malha feita como no livro fica no canto em que a execução é das áreas e a regra é central ou combinada [@winter2025, p. 12]. Quem descentraliza as duas não chega à malha. Chega ao arquipélago de onde muita empresa tenta sair.

Eles visitaram dez grandes organizações suíças, entre bancos, seguradoras, indústria e energia. O achado contraria o slogan: a governança vinha ficando **mais** central, e a posse, na maior parte, continuava onde estava, conforme a regulação e o contexto de cada uma [@winter2025, p. 1]. A teoria de repartir decisões entre o centro e as áreas está em [aula:federar], e não vamos refazê-la aqui.

## O que ela promete e o que fica com os vizinhos
| Pergunta | Onde está |
|---|---|
| A organização tem as condições para os quatro princípios? | Esta aula |
| O que faz de um conjunto de dados um produto? | [aula:dataproduct] |
| Que regras a plataforma aplica, e como, em trinta domínios? | [aula:sdlake] |
| Que tipo de time cuida da plataforma? | [aula:topologies] |
| Quem responde pelo uso, pelo produto e pela fila? | [aula:donosdados3] |
| Por que os sistemas acabam com a forma dos times? | [aula:conway] |

Dois vizinhos geram confusão o tempo todo. O **lakehouse** é um jeito de guardar e processar, e pode servir a um time central ou a trinta áreas. O **data fabric** aposta em automatizar a integração a partir das descrições dos dados. Blohm e colegas resumem a diferença de ênfase: o segundo cuida do fornecimento, o produto cuida do consumo, e a malha tenta ligar as duas pontas com regras de organização [@blohm2024, p. 647]. Nenhum exclui os outros.

E há uma origem que ajuda a entender o vocabulário. No livro que Dehghani assina com Neal Ford, Mark Richards e Pramod Sadalage, a malha aparece como parente dos microsserviços, aplicada a dados de análise [@ford2021, p. 389]. Quem já dividiu sistemas em serviços reconhece o ganho e a conta: cada pedaço anda sozinho, e juntar os pedaços vira trabalho de alguém.

# imagine
## A horta acerta na água e esconde quem paga a conta dela
**Onde acerta.** Cada família conhece o seu canteiro. A água, as ferramentas e as três regras são comuns, e sem elas cada uma cavaria um poço. É a corrente dos princípios em miniatura.

**Onde engana.** O tomate de um canteiro não precisa combinar com a couve do outro. Dados precisam. O valor de saber quem está matriculado aparece quando se junta com quem pegou o ônibus. Em uma horta, um vizinho descuidado estraga pouco do seu. Em uma malha, um número de estudante mal escrito estraga a conta de todos, em silêncio.

**O que esconde.** Alguém paga a conta de água todo mês, e essa pessoa não planta nada. Na reunião da horta, as famílias mostram os tomates. Ninguém mostra o cano. Guarde essa imagem para quando a plataforma disputar dinheiro com um projeto que dá foto. A história também não conta o que acontece com o jardineiro que cuidava de tudo antes de os canteiros serem divididos.

# preveja
## "A fila para de crescer, então o problema acabou"
A primeira passada fez a conta do ritmo: com matrícula e transporte fora, chegam 11 pedidos e o centro atende 15. A fila deixa de crescer. Falta uma pergunta que quase todo plano esquece. **E os pedidos que já estão parados?**

Em quatro meses de espera pela decisão, ficaram 36 para trás. A folga nova é de $15 - 11 = 4$ por mês. A fila antiga leva $36 / 4 = 9$ meses para sumir. A secretária, que aprovou um teste de seis meses, vai olhar no fim e ver gente ainda esperando.

Agora ponha o preço que a decisão mesma declarou: metade do tempo de uma pessoa para apoiar as duas áreas. Suponha que o time tenha cinco pessoas e que cada uma resolva três pedidos por mês. Meia pessoa é um pedido e meio. A capacidade cai para 13,5, a folga para 2,5, e a fila antiga leva mais de 14 meses.

```svg alt="Gráfico da fila parada ao longo de quinze meses, partindo de 36. Sem descontar o apoio, chega a zero no mês 9. Com o apoio às áreas, chega a zero depois do mês 14. Uma linha vertical marca o fim do teste, no mês 6, com 12 e 21 pedidos ainda parados" legenda="A linha tracejada é o fim do teste. Compare onde as duas retas estão naquele dia. O plano está funcionando nas duas, e nenhuma chegou a zero. Conta da aula, com números inventados."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M48 30V216H382" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="40" y="221" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="40" y="163.4" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="40" y="105.8" font-size="15" text-anchor="end" fill="#a9b7c6">24</text><text x="40" y="48.2" font-size="15" text-anchor="end" fill="#a9b7c6">36</text><text x="48" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="112.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="177" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="241.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="306" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="370.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><path d="M177 34V216" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="185" y="46" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">fim do teste</text><path d="M48 43.2L241.5 216" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M48 43.2L357.6 216" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><circle cx="177" cy="158.4" r="6" fill="#6aaeff"/><circle cx="177" cy="115.2" r="6" fill="#fb8b8b"/><text x="167" y="176.4" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">12</text><text x="189" y="109.2" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">21</text><text x="215" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">meses</text><path d="M20 278H48" stroke="#6aaeff" stroke-width="4"/><text x="56" y="283" font-size="15" text-anchor="start" fill="#6aaeff">sem descontar o apoio</text><path d="M20 302H48" stroke="#fb8b8b" stroke-width="4"/><text x="56" y="307" font-size="15" text-anchor="start" fill="#fb8b8b">com meia pessoa no apoio</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">pedidos parados</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M48 43.2L357.6 216"/></circle></svg>
```

Nada disso condena a escolha. Muda o que se promete. "Em seis meses, a fila terá caído de 36 para cerca de 21, e as duas áreas estarão andando" é uma frase que sobrevive à reunião de balanço. "Vamos acabar com a fila" não sobrevive.

## "Metade do desenho dá metade do resultado"
Um orçamento apertado sugere fazer dois princípios agora e dois depois. A intuição é de proporção: metade do gasto, metade do ganho. Para coisas que se completam, a proporção falha. Um pé de sapato custa metade do par e não leva você a metade do caminho.

Isso não quer dizer "tudo ou nada". Quer dizer que o valor de cada parte depende das que já estão lá, e que a ordem importa. É o assunto da próxima seção, e a briga da seção sobre o que dá errado.

## "Quem mais quer a posse deve recebê-la primeiro"
Aline, da frequência, estava pronta para começar no dia seguinte. A vontade conta, e nem sempre ela nasce nas áreas: nas empresas jovens do estudo de Bode e colegas, a mudança costumava ser puxada de cima, com apoio forte da direção [@bode2024, p. 15].

Só que a vontade tem motivos, e vale perguntar quais. Às vezes a área quer a posse porque espera três semanas por um relatório. Às vezes quer porque aquele dado **mede a própria área**, e quem o publica decide o que aparece. A segunda razão pode conviver com a primeira, na mesma pessoa honesta. Volte a isto quando conhecer Zulmira.

## "Depois de adotar, a governança encolhe"
Se as áreas cuidam dos próprios dados, o centro deveria diminuir. As dez organizações suíças andavam para o outro lado, com regra mais central [@winter2025, p. 1]. Faz sentido quando se pensa no encaixe: quanto mais mãos publicam, mais importa que todas escrevam o número do estudante do mesmo jeito. O que encolhe é o centro que **faz**. O centro que **combina** cresce, pelo menos por um tempo.

# rodar
## Dezesseis combinações, e quase todas dão prejuízo
Quatro princípios, cada um presente ou ausente, formam $2^4 = 16$ combinações. Vamos dar horas a todas elas. Os números são inventados; o que interessa é a forma da conta.

Conte o saldo de horas por mês. Sozinho, cada princípio custa mais do que devolve.

| Princípio sozinho | Saldo mensal | Por quê |
|---|---|---|
| Posse | −8 por área | A área aprende e monta tudo por conta própria |
| Produto | −6 por área | Documentar, prometer e responder a clientes |
| Regras | −4 por área | Reuniões e conferência feita à mão |
| Plataforma | −40, uma vez só | Construir e manter, sirva ela a uma área ou a dez |

Agora os pares. Quando dois princípios se encontram, um deixa o outro mais barato ou mais útil.

| Par | Ganho por área | O que acontece |
|---|---|---|
| Posse e plataforma | +18 | A área para de construir encanamento |
| Produto e regras | +10 | Os produtos se juntam |
| Produto e plataforma | +8 | Publicar leva um dia |
| Posse e produto | +6 | Quem conhece o assunto escreve a descrição |
| Regras e plataforma | +6 | A máquina confere no lugar da reunião |
| Posse e regras | +2 | Menos dúvida sobre quem decide |

O saldo de um conjunto é a soma dos sozinhos com a soma dos pares presentes. O programa calcula os dezesseis, para duas áreas.

```python rodar
from itertools import combinations

SO = {"posse": -8, "produto": -6, "regras": -4}
PAR = {
    ("posse", "plataforma"): 18,
    ("produto", "regras"): 10,
    ("produto", "plataforma"): 8,
    ("posse", "produto"): 6,
    ("regras", "plataforma"): 6,
    ("posse", "regras"): 2,
}
TODOS = ("posse", "produto", "regras", "plataforma")


def saldo(grupo, areas):
    total = -40 if "plataforma" in grupo else 0
    total += areas * sum(SO.get(p, 0) for p in grupo)
    for (a, b), ganho in PAR.items():
        if a in grupo and b in grupo:
            total += areas * ganho
    return total


linhas = []
for k in range(5):
    for grupo in combinations(TODOS, k):
        linhas.append((saldo(grupo, 2), " + ".join(grupo)))
for valor, nome in sorted(linhas, reverse=True):
    print(f"{valor:+4d}  {nome or 'nada'}")
```

Uma única combinação fica acima de zero: a dos quatro. Dez ficam abaixo de −10, e entre elas está "posse + regras", com −20, que é a preferida de quem quer mudar o organograma sem gastar em tecnologia. Guarde esse par.

Um detalhe honesto está no meio da lista. "Produto + regras", sem posse nas áreas e sem plataforma, empata em zero, igual a não fazer nada. É o time central que passa a prometer e a padronizar melhor. Com outros números, bem plausíveis, ele ficaria positivo, e seria o conselho certo para muita organização.

## Quem só aceita o que já se paga nunca sai do lugar
Imagine uma diretora prudente. A regra dela: "só aprovo um princípio de cada vez, e só se o saldo melhorar no trimestre". Os quatro sozinhos são negativos. Ela recusa os quatro, com razão em cada recusa, e fica em zero para sempre. A combinação de +24 está ali, e nenhum caminho de passos lucrativos chega até ela.

::: teorema Ganhos que só se somam criam um vale na entrada
Suponha que todo par de princípios tenha ganho maior ou igual a zero. (a) Quanto mais princípios já existem, maior ou igual é o ganho de acrescentar mais um. (b) Se cada um sozinho dá prejuízo e o conjunto completo dá lucro, todo caminho do vazio ao completo passa por um saldo negativo.
:::

::: demonstracao
(a) Acrescentar o princípio $x$ a um conjunto $S$ rende $a_x + \sum_{y \in S} b_{xy}$, em que $a_x$ é o saldo de $x$ sozinho e $b_{xy} \ge 0$ é o ganho do par. Se $S$ cresce, a soma ganha parcelas que não são negativas. (b) O primeiro passo de qualquer caminho leva do vazio, com saldo zero, a um conjunto de um princípio só, que por hipótese é negativo.
:::

A demonstração é curta e o recado é prático. **O vale existe em qualquer ordem. O que se escolhe é a profundidade dele.** Com duas áreas e estes números, começar pela plataforma leva o saldo a −40 antes de melhorar. Começar por regras, seguir com produto e posse e deixar a plataforma por último nunca passa de −8.

```svg alt="Dois caminhos do zero ao saldo de mais 24. O que começa pela plataforma desce a menos 40, depois menos 20 e menos 4. O que começa pelas regras desce a menos 8, volta a zero duas vezes e sobe a 24" legenda="Os dois caminhos chegam ao mesmo lugar. O de baixo pede que alguém defenda, por meses, um gasto de 40 horas sem resultado. Números inventados."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M48 86H384" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="91" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="42" y="38.2" font-size="15" text-anchor="end" fill="#a9b7c6">+24</text><text x="42" y="179" font-size="15" text-anchor="end" fill="#a9b7c6">−40</text><path d="M56 86L134 174L212 130L290 94.8L368 33.2" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><path d="M56 86L134 103.6L212 86L290 86L368 33.2" stroke="#34d399" stroke-width="3.5" fill="none"/><circle cx="56" cy="86" r="5" fill="#fb8b8b"/><circle cx="134" cy="174" r="5" fill="#fb8b8b"/><circle cx="212" cy="130" r="5" fill="#fb8b8b"/><circle cx="290" cy="94.8" r="5" fill="#fb8b8b"/><circle cx="368" cy="33.2" r="5" fill="#fb8b8b"/><circle cx="56" cy="86" r="5" fill="#34d399"/><circle cx="134" cy="103.6" r="5" fill="#34d399"/><circle cx="212" cy="86" r="5" fill="#34d399"/><circle cx="290" cy="86" r="5" fill="#34d399"/><circle cx="368" cy="33.2" r="5" fill="#34d399"/><text x="146" y="182" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">−40</text><text x="132" y="76" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">−8</text><text x="224" y="146" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">−20</text><text x="56" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="212" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="290" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="368" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="212" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">princípios já adotados</text><path d="M14 250H40" stroke="#34d399" stroke-width="4"/><text x="48" y="255" font-size="15" text-anchor="start" fill="#34d399">regras, produto, posse, plataforma</text><path d="M14 274H40" stroke="#fb8b8b" stroke-width="4"/><text x="48" y="279" font-size="15" text-anchor="start" fill="#fb8b8b">plataforma, posse, produto, regras</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 86L134 174L212 130L290 94.8L368 33.2"/></circle></svg>
```

Isso combina com uma observação de quem vende e implanta a ideia. Em um balanço de 2026, a consultoria onde o termo nasceu lista entre os erros comuns construir a plataforma perfeita antes de provar qualquer valor [@thoughtworks2026]. É opinião de quem tem interesse no assunto, e vai na mesma direção da conta.

::: limite O que estes números não autorizam
As horas foram inventadas, e a ordem melhor muda com elas. Se a plataforma poupar só 6 horas por área em vez de 18, o saldo dos quatro com duas áreas cai de +24 para zero. O modelo olha só pares, ignora o tempo de aprender e supõe que os ganhos são iguais em todas as áreas. Ele serve para obrigar a reunião a dizer **de onde** viria cada ganho. Não serve para prever o seu.
:::

## Fundo em poucas áreas ganha de raso em todas
Com os mesmos números, compare quatro propostas para a prefeitura.

| Proposta | Conta | Saldo |
|---|---|---|
| Posse e regras, nas quatro áreas | $4 \times (-8 - 4 + 2)$ | −40 |
| Os quatro princípios, em uma área | $32 - 40$ | −8 |
| Os quatro princípios, em duas áreas | $2 \times 32 - 40$ | +24 |
| Os quatro, nas quatro áreas, sendo que duas não têm ninguém de dados | $2 \times 32 + 2 \times 0 - 40$ | +24 |

O 32 é o que cada área rende com os quatro presentes: −18 dos princípios sozinhos e +50 dos seis pares. Na última linha, supus que assumir a posse sem ninguém de dados custa 40 horas em vez de 8, entre aprender, errar e pedir socorro. As duas áreas despreparadas passam a render zero. A prefeitura faria o dobro da mudança para chegar ao mesmo lugar.

A conclusão da primeira passada sai reforçada por outro caminho: **largura sem profundidade custa mais do que nada**. Ela depende de a plataforma ser um gasto que não cresce com as áreas. A pergunta seguinte, sobre quantas áreas justificam construir uma, está em [aula:topologies] e em [aula:sdlake].

::: experimento Refaça com os seus pares
Pegue as duas tabelas e apague os números. Com três pessoas da sua organização, preencha em separado, só com −, 0, + ou ++. Compare. Onde as folhas divergem, vocês têm uma conversa por fazer. O par em que mais gente escreve zero é o que o projeto está supondo sem provar.
:::

# linhas
## O que muda de mãos quando a posse muda
"A matrícula assume os próprios dados." A frase cabe em uma ata e esconde seis transferências. Se a ata não disser quais aconteceram, cada lado vai supor a que lhe convém.

| O que passa para a área | Sinal de que passou | Se ficar para trás |
|---|---|---|
| O dado de análise, com a história dele | O endereço do dado é da área | A área é dona de uma cópia |
| A descrição | Quem escreve o que "matriculado" quer dizer é a matrícula | O significado mora em quem não o conhece |
| O programa que transforma | A área muda e publica sem pedir | Toda correção volta para a fila |
| A resposta a quem usa | O telefone que toca é o de Davi | Noemi continua atendendo |
| O tempo de quem faz | Algo saiu da lista de Davi | A posse é trabalho de sábado |
| O direito de dizer não | Davi já recusou um pedido | A área virou balcão |

O texto original fala dos três primeiros: dado, descrição e processamento andam juntos com o domínio [@dehghani2020]. Os três últimos são desta aula, e são os que a organização esquece. Entre as pessoas que Bode e colegas ouviram, algumas contaram que publicar para os outros era visto como trabalho a mais, sem nada em troca [@bode2024, p. 11]. Quem não tira nada da lista de Davi está pedindo exatamente isso.

## Domínio não é departamento
Ao dividir a posse, a tentação é copiar o organograma. Funciona às vezes. Duas perguntas mostram quando não.

**De onde este dado vem?** O livro de Ford e colegas separa três tipos de produto na malha: o que fica **junto da origem** e expõe o que uma área faz; o que **agrega** dados de várias fontes; e o que é feito **sob medida** para um uso [@ford2021, p. 391-392]. A lista de matriculados é do primeiro tipo. "Estudantes em risco de abandono", que junta matrícula, frequência e transporte, é do segundo. Ninguém nasce dono dele. Se a decisão ficar implícita, o time central herda todos os agregados e volta a ser o armazém, com outro nome.

**Quem entende o sistema?** Há times que não se alinham a negócio nenhum, como o que mantém o grande sistema de gestão. As pessoas capazes de tirar dados dali são poucas, e espalhá-las pelas áreas deixa cada área com um pedaço de pessoa. Escreva a exceção em vez de fingir que ela não existe: "o dado do sistema de gestão é extraído pelo centro; o significado é de cada área".

A consultoria que popularizou o termo descreve o falso domínio com precisão: a área de tecnologia rebatiza as próprias equipes com o nome dos sistemas, e nenhuma pessoa de negócio entra [@thoughtworks2026]. O teste cabe em uma pergunta: **se o nome do domínio é o nome de um programa, quem do negócio responde por ele?**

## A plataforma existe quando Davi publica sem conhecer ninguém
Dehghani descreve a plataforma em planos, conforme quem a usa. Um plano cuida da infraestrutura. Outro é a porta de quem desenvolve o produto, que declara o que quer sem montar as peças. Um terceiro olha a malha inteira: procurar um produto, ver de onde ele vem [@dehghani2020].

O tamanho disso assusta. Tom van Eijk e colegas catalogaram as decisões de desenho de uma plataforma assim, a partir de 43 textos da indústria e seis entrevistas. Só para a camada mais baixa, a tabela tem dezenas de peças, de conectores a verificadores de qualidade [@eijk2024, p. 1 e 5]. Ninguém constrói tudo isso para duas áreas em seis meses, e não precisa.

A prefeitura precisa de um caminho completo e estreito. Quatro verbos servem de roteiro.

| Verbo | Mínimo para Davi e Tomás | Pode esperar |
|---|---|---|
| **Publicar** | Um modelo pronto, que se copia e se preenche | Vários formatos |
| **Conferir** | As três regras, na hora de publicar | Regras por área |
| **Achar** | Uma página com os produtos e quem responde | Busca esperta |
| **Voltar atrás** | Desfazer a última publicação | Histórico completo |

O quarto verbo é o que dá coragem. Quem sabe que consegue desfazer publica na quinta-feira. Quem não sabe espera pela Noemi. Como medir se a plataforma já funciona, pela autonomia de quem usa, está em [aula:plataformatime].

## O quarto princípio troca o que se conta como sucesso
No texto de Dehghani há uma tabela que compara a governança antiga com a nova. Duas linhas merecem demora [@dehghani2020].

Uma fala do **papel**. O grupo central deixava de garantir a qualidade e passa a definir **o que conta** como qualidade. A área mede. A plataforma vigia.

A outra fala da **medida**. O sucesso deixava de ser o volume de tabelas governadas. Passa a ser o número de ligações entre produtos, isto é, quanto um dado é usado por quem não o fez. É uma troca funda. Um painel que mostra "214 produtos publicados" mede o costume antigo com o vocabulário novo. O que interessa é quantos deles alguém de outra área abriu esta semana, e para quê.

Quais regras cabem na máquina e quais continuam pedindo uma pessoa é o assunto de [aula:normacodigo] e de [aula:sdlake]. Aqui fica o aviso de um caso real. No órgão norueguês de trabalho e bem-estar, a equipe de pesquisa apontou um atrito entre a ideia de abrir os produtos a todos, para descobrir usos novos, e a lei europeia de proteção de dados, que pede o mínimo de dado e uma finalidade declarada [@vestues2022, p. 13]. A brasileira tem princípios parecidos, tratados em [aula:lgpd]. "Dado ao alcance de todos" é uma frase de apresentação. O quarto princípio existe também para que ela não seja levada ao pé da letra.

## Uma folha de provas, em vez de uma nota de maturidade
O objetivo desta aula é verificar condições. Nota de 1 a 5 não verifica nada, porque cada pessoa dá a nota que o seu humor sugere. A folha pede um **fato** por princípio, e mostra o disfarce mais comum.

| Princípio | Fato que convence | Disfarce comum | Pergunta |
|---|---|---|---|
| Posse | Uma mudança publicada pela área, sem pedir a ninguém, no último mês | Nome no organograma | O que saiu da lista desta pessoa? |
| Produto | Alguém de fora usou, reclamou e foi respondido | Tabela rebatizada | Quando um cliente mudou o produto? |
| Plataforma | Uma pessoa nova publicou no primeiro dia, só com a página | Um contrato de software assinado | Quem ela teve de chamar? |
| Regras | Uma publicação recusada pela máquina, com o motivo | Um documento de quarenta páginas | Mostre a última recusa |

A última linha surpreende. Regra que nunca recusou nada pode ser sinal de áreas excelentes, e costuma ser sinal de que não está ligada. Peça para ver.

Preenchida para Vila Aurora, antes do teste, a folha diria: posse, nenhum fato; produto, nenhum; plataforma, nenhum; regras, três frases na ata. Não é vergonha. É a linha de partida, com data, para comparar daqui a seis meses.

## Três perguntas antes da folha: precisa, consegue, está pronta?
Antes de medir condições, há uma ordem, proposta por esta aula: primeiro a **necessidade**, depois a **capacidade** de mudar, por fim o **preparo**. Ela protege de um erro caro, que é preparar com capricho uma mudança desnecessária. O conselho de Bode e colegas vai na mesma direção: examinar a fundo o arranjo atual, os seus defeitos e o tamanho da organização antes de decidir [@bode2024, p. 13]. Algumas das pessoas entrevistadas contaram o contrário: empresas que olhavam para a malha por moda [@bode2024, p. 10].

Para a necessidade, a revisão de Goedegebuure e colegas oferece um bom avesso. Os textos da indústria reconhecem quatro situações em que a malha pode não servir [@goedegebuure2024, p. 17]:

- a organização não tem times de várias especialidades ligados a áreas de negócio;
- a governança de dados é imatura, sem nenhuma conferência automática;
- não há quem saiba construir a plataforma;
- são poucas as fontes e poucos os usos.

Leia de novo olhando para Vila Aurora. Ela falha em pelo menos duas. É por isso que a decisão da primeira passada foi de duas áreas e seis meses, e não um programa. E é por isso que a recusa também precisa ser uma resposta possível.

## Vinte e cinco anos antes, uma linha de aço já tinha feito esta pergunta
Se os princípios se completam, por que as organizações adotam pedaços? Casey Ichniowski e Kathryn Shaw fizeram a pergunta sobre outra coisa, em um lugar em que dava para medir. Visitaram linhas de acabamento de aço quase idênticas nos Estados Unidos e estudaram práticas de trabalho: equipes, treinamento, pagamento ligado à qualidade, rodízio, estabilidade no emprego [@ichniowski1995, p. 3-4].

A semelhança entre as linhas é o que dá força ao estudo. O produto e a máquina são os mesmos. O que muda é como as pessoas trabalham. A medida também é limpa: a parte do tempo programado em que a linha de fato roda.

| Conjunto de práticas | Tempo rodando, aproximado | Parte das 36 linhas em 1992 |
|---|---|---|
| Nenhuma das novas | 88% | 17% |
| Conversa regular e equipes no papel | 90,5% | 42% |
| Muitas, mas não todas | 91,6% | 31% |
| Todas | 94,2% | 11% |

Os números estão nas páginas 14 a 18 do artigo [@ichniowski1995, p. 14-18]. Cada degrau vale alguma coisa. O degrau inteiro vale mais. E só uma em cada nove linhas tinha chegado lá.

```svg alt="Barras com a parte das 36 linhas em cada conjunto de práticas: nenhuma, 17 por cento, 88 por cento do tempo rodando; poucas, 42 e 90,5; muitas, 31 e 91,6; todas, 11 e 94,2" legenda="Barras: quantas linhas estão em cada degrau. À direita: quanto a linha roda. O melhor degrau é o menos povoado. Dados de Ichniowski e Shaw, 1995."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">práticas</text><text x="96" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">parte das linhas</text><text x="388" y="24" font-size="15" text-anchor="end" fill="#a9b7c6">tempo rodando</text><text x="12" y="62" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">nenhuma</text><rect x="96" y="44" width="68" height="26" rx="5" fill="#a9b7c6"/><text x="172" y="63" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">17%</text><text x="388" y="63" font-size="16" text-anchor="end" fill="#a9b7c6" font-weight="700">88%</text><text x="12" y="108" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">poucas</text><rect x="96" y="90" width="168" height="26" rx="5" fill="#6aaeff"/><text x="272" y="109" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">42%</text><text x="388" y="109" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">90,5%</text><text x="12" y="154" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">muitas</text><rect x="96" y="136" width="124" height="26" rx="5" fill="#c084fc"/><text x="228" y="155" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">31%</text><text x="388" y="155" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">91,6%</text><text x="12" y="200" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">todas</text><rect x="96" y="182" width="44" height="26" rx="5" fill="#34d399"/><text x="148" y="201" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">11%</text><text x="388" y="201" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">94,2%</text></svg>
```

Por que as outras não copiaram? As linhas **novas** já nasciam com quase tudo. As **antigas** quase nunca saltavam. Mudavam uma coisa ou outra na margem, viam pouco efeito, e isso desanimava o resto [@ichniowski1995, p. 31 e 48]. É o vale da seção anterior, visto em uma fábrica. Entre as poucas antigas que saltaram, um gerente citou três coisas que tinham acontecido juntas: parte da usina fechada, chefias e lideranças sindicais novas, e um programa de participação [@ichniowski1995, p. 53].

Duas consequências para dados, por analogia desta aula. Uma área nova, ou um serviço que está sendo refeito, é um começo muito melhor do que a área mais antiga e mais queixosa. E um piloto que adota só uma prática e "não mostrou resultado" não provou que a ideia é ruim.

::: limite Associação, e em outro mundo
O estudo compara fábricas; ninguém sorteou práticas. Susan Athey e Scott Stern mostraram, em um trabalho de 1998 publicado em revista em 2026, que as comparações mais usadas para provar que práticas se completam podem enganar: algo que não se vê, como uma boa chefia, faz a organização adotar tudo **e** ir bem [@athey2026]. Lemos o resumo. E aço não é dado. Não encontramos, nesta busca, estudo que meça as combinações dos quatro princípios do data mesh.
:::

## A merenda foi para os municípios, e a água quase não foi
O Brasil tem uma experiência enorme de entregar responsabilidade a quem está perto. Depois de 1988, a União quis passar a gestão de várias políticas sociais para estados e municípios, que eram autônomos e podiam dizer não. Marta Arretche acompanhou cinco dessas políticas em seis estados e perguntou por que umas foram longe e outras empacaram [@arretche1999].

A merenda escolar foi para o outro lado por inteiro. Custava pouco para instalar e manter, e o programa federal vinha com um desenho que tornava a adesão vantajosa. O saneamento quase não saiu do lugar. O serviço era caro, as companhias estaduais defendiam os contratos, e nenhum programa ajudava o município a assumir [@arretche1999].

A explicação dela troca a pergunta "eles têm capacidade?" por outra, melhor. A área faz uma **conta**: o que ganho, o que gasto, o que herdo. A capacidade pesa, e muito. Só que o seu peso depende do tamanho da encomenda e da ajuda que vem junto. Uma boa política de indução compensa parte da falta de estrutura. E retirar o centro de cena, esperando que as áreas assumam por gosto, não funciona [@arretche1999].

Traga para Vila Aurora. "A merenda não tem ninguém de dados" foi o motivo da recusa. É um retrato de hoje, e não um destino. A pergunta de Arretche seria: que encomenda, com que ajuda, a merenda aceitaria **por interesse próprio**? Talvez publicar uma tabela só, com o modelo pronto da plataforma e meia pessoa emprestada por três meses. Municípios não são departamentos, e uma secretária pode mandar onde a União precisava convencer. Mandar obtém um nome na folha. O dado cuidado, esse precisa da conta fechar para quem cuida.

## A cláusula das férias de Tomás
"Se a vaga ficar sem ninguém, a posse volta ao time central." A frase é boa e tem um buraco: ela trata de demissão, e o caso comum é a ausência. Suponha 22 dias úteis de férias e mais 8 de licenças e cursos, em um ano de 250. Com uma pessoa só, o dado do transporte fica sem quem o entenda em $30/250 = 12\%$ dos dias. Com duas que se ausentam de modo independente, as duas faltam juntas em $0{,}12^2 = 1{,}4\%$.

A segunda pessoa não precisa ser de dados o dia inteiro. Precisa saber fazer três coisas: desfazer uma publicação, avisar quem usa e dizer se um número está absurdo. Uma cláusula completa ficaria assim.

::: exemplo A volta da posse, escrita antes de precisar dela
**Ausência de até 10 dias úteis.** Rita, da operação do transporte, cobre as três tarefas. Nenhuma mudança é publicada. **Mais de 10 dias, ou a saída de Tomás.** A posse volta ao time central em 5 dias úteis, com a descrição e o programa juntos. **Enquanto estiver no centro.** Só correção de erro; pedido novo espera. **Para voltar à área.** Duas pessoas, e uma publicação feita por cada uma. **Ensaio.** Em maio, Tomás passa uma semana sem responder sobre dados, de propósito. O que Rita não conseguir fazer vira a lista de junho.
:::

O ensaio é o pedaço mais barato e o mais recusado. Parece desconfiança. Diga o que ele é: o jeito de Tomás tirar férias sem levar o telefone.

# quebre
## Quem conta as histórias de sucesso também vende o mapa
Antes dos casos, uma conferência que vale para esta aula inteira. A maior parte do que se sabe sobre data mesh foi escrita por quem tem algo a ganhar com ele, e isso não torna nada falso. Torna necessário perguntar.

| Fonte usada aqui | Interesse a declarar |
|---|---|
| Dehghani, 2020 | Trabalhava na consultoria que implantava a ideia [@dehghani2020] |
| Bode e colegas, 2024 | Parte dos autores é de uma empresa de tecnologia e serviços; as pessoas entrevistadas trabalham na área [@bode2024, p. 1 e 7] |
| Thoughtworks, 2026 | Vende a implantação [@thoughtworks2026] |
| Goedegebuure e colegas, 2024 | Universidade, resumindo 114 textos de praticantes [@goedegebuure2024, p. 1] |
| Winter e Hackl, 2025 | Universidade; empresas escolhidas pelo acesso que os autores tinham [@winter2025, p. 9] |

Falta na lista a organização que tentou e desistiu. Procuramos e não encontramos um estudo revisado sobre isso. A própria Thoughtworks fala em um cemitério silencioso de projetos parados [@thoughtworks2026]. Cemitério silencioso é a definição do viés: quem morreu não dá entrevista.

## Dez empresas suíças e uma seta que não aponta para onde se diz
O estudo de Winter e Hackl é um bom treino de leitura, porque o resumo e a conclusão puxam em sentidos um pouco diferentes. O resumo diz que a governança fica mais central e que a posse, na maior parte, não mudou [@winter2025, p. 1]. A conclusão diz ter achado uma tendência em direção à malha, ou, pelo menos, nenhuma na direção oposta [@winter2025, p. 12].

Os dois cabem, com esforço. Na visão dos autores, a malha tem governança central ou combinada, então centralizar regra aproxima dela. Mas pense em uma empresa que só apertou a regra e deixou a posse igual. Um jornal diria "adota data mesh". Quem trabalha lá diria "agora tem mais formulário".

Há ainda uma escolha de medida. Os autores posicionaram as empresas em parte pela tecnologia, tratando o armazém como mais central e o *data lake* como mais descentralizado [@winter2025, p. 10]. Um lago de dados pode ser cuidado por cinco pessoas em uma sala. E nem todas as empresas contaram o que pretendiam fazer [@winter2025, p. 12]. O estudo é útil justamente por mostrar isso tudo. Leve dele a pergunta dos dois eixos, e não a palavra "tendência".

## A indústria que começou pelos casos e voltou para a fundação
Philipp Kernstock e colegas entrevistaram 25 pessoas sobre uma indústria alemã, chamada de Alpha no estudo [@kernstock2024, p. 5-6]. Outras partes do caso estão em [aula:federar]. Aqui interessa a **ordem** em que as coisas aconteceram.

Em 2018 nasceu uma unidade autônoma, para dar uma estrutura única aos dados de produto. O mandato foi crescendo até ela puxar a adoção da malha. Ela ganhou o apoio da direção com um único caso de uso de muito peso e o manteve com entregas seguidas. Só depois de priorizar casos isolados o grupo mudou o rumo, para montar processos, tecnologias e regras que valessem para todos [@kernstock2024, p. 10-11]. No ano da pesquisa, 2023, esse trabalho de base ainda estava em curso.

E o artigo apresenta esses passos como fatores de sucesso de uma mudança que ele descreve no meio do caminho. O que o caso mostra com clareza é outra coisa: começar por um caso de uso compra apoio, e a conta da fundação chega depois, quando o entusiasmo já é outro. Se você escolher essa ordem, diga à direção, no primeiro dia, que haverá uma segunda fase sem fotos.

## Áreas que não conversam fazem a mesma tabela
A posse distribuída tem um defeito próprio, que nenhuma das quatro caixas conserta sozinha. Cayo de Oliveira, em dissertação na Universidade Federal de Pernambuco, parte dele: a autonomia de cada domínio aumenta o risco de surgirem tabelas de estrutura parecida em lugares diferentes. Ele propõe tratar tabelas como desenhos de ligações e procurar cópias por comparação entre esses desenhos, com uma pessoa conferindo os achados [@oliveira2025]. Lemos o resumo.

Os textos da indústria reconhecem o mesmo custo, com outros nomes: dado repetido, esforço repetido e mais complexidade para coordenar [@goedegebuure2024, p. 16]. A prefeitura não precisa de um algoritmo. Com duas áreas, uma conversa de quinze minutos por mês resolve: "o que cada uma vai publicar, e a outra já tem?". Com trinta, a conversa não cabe, e a ferramenta começa a valer.

Um segundo trabalho brasileiro mostra onde estamos. Lucas Gomes, em monografia de especialização na USP, desenhou a passagem de um sistema de saúde do modelo central para a malha e concluiu que os problemas do centro ficam menores [@gomes2025, p. 49 e 52]. A comparação foi feita entre dois **desenhos**, com casos contados pelas próprias empresas. O autor tem o cuidado de dizer que a proposta não serve para toda a saúde. Falta, por aqui, quem volte dois anos depois para contar pessoas, filas e erros.

## A diretoria aprovou metade do desenho
Quinta-feira, quarta pauta do dia, na Águas do Vale, companhia de saneamento fictícia. Quitéria, principal de arquitetura, tem doze minutos. Ela pediu os quatro princípios para duas áreas. Sai com isto na ata:

"Aprovadas a posse por área e as regras comuns, para toda a companhia, a partir de março. Plataforma e produto serão reavaliados no próximo orçamento."

No corredor, Nair, a diretora digital, está radiante. "Conseguimos! Posso anunciar no conselho dia 14." Quitéria pensa no par que dava −40.

Ninguém naquela sala agiu mal. Vale ouvir cada um.

**Virgílio, de finanças**, aprovou o que não tinha linha de custo e adiou o que tinha. Há quatro anos ele assinou uma "plataforma única" que custou três vezes o previsto e hoje serve a uma área. A pergunta dele era razoável: "por que esta seria diferente?". Quitéria respondeu com um desenho. Ele queria um limite de prejuízo.

**Nair** é a patrocinadora. Sem ela, o assunto não teria chegado à diretoria. Ela precisa mostrar alguma coisa ao conselho em março, e "para toda a companhia" soa melhor que "em duas áreas".

**Abelardo** coordena as sete pessoas do time central de dados. Ele não falou na reunião. À noite, mandou uma mensagem de uma linha: "quantos de nós saem em março?".

**Zulmira**, da área de perdas, foi a mais entusiasmada. Quer a posse já. O dado dela diz quanta água tratada some antes de chegar às casas. É também o número pelo qual a área dela é cobrada, com bônus. Ela conhece o assunto melhor que qualquer pessoa da companhia. E, em março, passaria a decidir sozinha o que conta como perda.

```svg alt="A decisão da ata no centro, com quatro pessoas em volta. Virgílio teme outra plataforma sem fim. Nair precisa de um anúncio em março. Abelardo quer saber do time de sete pessoas. Zulmira quer publicar o número que mede a própria área" legenda="Leia o que cada pessoa protege. Nenhum dos quatro motivos aparece na ata, e os quatro vão decidir o que acontece em abril."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M98 62L200 142" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><path d="M302 62L200 142" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M98 218L200 142" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><path d="M302 218L200 142" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="8" y="12" width="180" height="84" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="98" y="36" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Virgílio</text><text x="98" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">outra plataforma</text><text x="98" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">sem fim, não</text><rect x="212" y="12" width="180" height="84" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="302" y="36" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">Nair</text><text x="302" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">um anúncio</text><text x="302" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">até dia 14</text><rect x="8" y="168" width="180" height="84" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="98" y="192" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">Abelardo</text><text x="98" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">sete pessoas:</text><text x="98" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">quem sai?</text><rect x="212" y="168" width="180" height="84" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="302" y="192" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Zulmira</text><text x="302" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">o número que</text><text x="302" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">mede a sua área</text><rect x="96" y="112" width="208" height="42" rx="8" fill="#f3ead2"/><text x="200" y="139" font-size="16" text-anchor="middle" fill="#1d2630" font-weight="700">ata: posse + regras</text></svg>
```

**O que a pesquisa oferece.** Duas ideias, com limites. Da consultoria e das entrevistas vem o conselho de começar onde há dinheiro e com ganhos pequenos, baratos e visíveis [@bode2024, p. 13]. Ele dá razão a Nair, e é conselho de 15 entrevistas. Das usinas de aço vem uma explicação para a mensagem de Abelardo. Em uma linha que já tinha vivido demissões, as equipes de participação ganharam dos operários um apelido, um trocadilho com a sigla que as acusava de existir para cortar horas de trabalho. A desconfiança enfraquecia a prática. Em outra usina, nem a garantia de emprego escrita em contrato convencia [@ichniowski1995, p. 51]. São relatos de gerentes, de outra indústria e de outra época. A pergunta que eles deixam serve: **o que este time já viu acontecer da última vez que ouviu a palavra "autonomia"?**

O mesmo estudo traz uma tentação. Entre as linhas antigas, a ameaça de fechamento apareceu ligada à mudança. Alguém pode concluir que convém assustar as pessoas. O dado é uma associação em poucas linhas, e o mesmo texto mostra o medo destruindo a confiança de que a mudança precisava. Assustar é uma escolha moral, e não uma técnica.

**As saídas que Quitéria pesou.**

*Aceitar a metade* e contar com o orçamento do ano que vem. Mantém Nair feliz e o assunto vivo. Em abril, vinte áreas recebem um título e uma reunião a mais. Em junho, alguém dirá que data mesh não funciona, com uma prova na mão.

*Recusar a metade* e devolver a ata. É coerente com a conta. Custa a patrocinadora, que já ligou para dois conselheiros, e talvez dois anos até haver outra chance.

*Trocar largura por profundidade.* Os quatro princípios, em uma área só, com um teto de gasto que Virgílio possa suportar se der errado.

Ela escolheu a terceira, e foi a Virgílio antes de ir a Nair, porque era ele quem tinha dito não. Levou uma folha: "Uma área, a de leitura de hidrômetros. Seis meses. Plataforma mínima, com quatro funções. Se em três meses uma pessoa da área não publicar sozinha, paramos, e a perda é esta aqui". O valor estava escrito. Ele leu duas vezes e perguntou quem assinava a parada. "Eu", disse ela.

A Nair ela deu outra frase para o dia 14: "em seis meses, vocês verão uma leitura de hidrômetro corrigida pela própria área, no mesmo dia". É menor. Nair não gostou, e disse. Refez o discurso e, desde então, Quitéria sabe das reuniões um pouco mais tarde.

A Abelardo ela respondeu na mesma noite. "Ninguém sai em março. Dois de vocês passam a fazer a plataforma. Os outros atendem a fila, que leva pelo menos nove meses. O que vem depois disso eu não sei, e quando souber você ouve antes da ata." A última frase era verdadeira e incômoda. Ele agradeceu a primeira.

Com Zulmira foi pior. Quitéria propôs que a posse do dado de perdas esperasse e que a **definição** de perda ficasse com um grupo de três áreas, com regulação no meio. "Você acha que eu mexeria no número?" "Não. Acho que, no dia em que ele melhorar, ninguém vai acreditar, e você não terá como provar." Zulmira parou de responder às mensagens por um mês. Pode ter sido injusto com ela. Ela era a pessoa mais preparada da companhia, e ficou de fora por causa da cadeira em que estava sentada. O risco de a medida virar alvo está em [aula:goodhart].

::: exercicio A ata que aprovou metade
A sua diretoria aprovou a parte barata da sua proposta e adiou a que a sustentava. Escreva: (a) em duas frases, o que acontece em seis meses se nada mudar, sem usar "fracasso"; (b) a contraproposta menor, com teto de prejuízo, sinal de parada e nome de quem para; (c) a mensagem ao time que teme perder gente; (d) uma objeção da pessoa das finanças que você acha **justa**, e o que mudou na proposta por causa dela.
:::

::: solucao
(a) "Vinte áreas terão um nome na folha e nenhuma ferramenta. Os pedidos continuarão chegando ao mesmo time, agora com uma reunião a mais." (b) "Uma área, seis meses, 900 horas no total. Se até o terceiro mês ninguém da área publicar sem ajuda, paramos, e quem decide a parada sou eu." (c) "Até setembro ninguém muda de time. Depois disso há uma decisão que ainda não foi tomada. Vou contar a vocês antes de ela ir para a ata, e quero saber que trabalho vocês não querem perder." (d) "A última plataforma triplicou de custo. Por isso o teto está escrito, e a segunda área só entra com decisão nova."

**Correção, de 0 a 5.** Descreve a consequência com fatos observáveis, sem ameaça (1). A contraproposta corta largura e mantém os princípios que se sustentam (1). O sinal de parada é medível e tem dono (1). A mensagem ao time diz o que é certo **e** o que ainda não se sabe (1). A objeção é apresentada na força dela, e mudou alguma coisa de verdade (1).
:::

**Um degrau acima.** Quem é principal aprende a não levar à mesa uma proposta que se possa cortar ao meio sem que ninguém perceba. Se as quatro partes se sustentam, elas pedem uma linha só no orçamento, com um preço e um nome. E quem dirige tem uma leitura menos confortável. Virgílio usa um formulário que aprova item por item, e esse formulário, sozinho, transformou um conjunto em um cardápio. Nair prometeu ao conselho antes de perguntar o que caberia em março. E nenhum dos dois reparou que Abelardo saiu sem dizer uma palavra. A pergunta dele só chegou porque Quitéria tinha o hábito de responder à noite, o que é pouco para uma companhia de mil pessoas.

## Quem perde quando os dados são divididos
**A área pequena.** A merenda tem três pedidos por mês e nenhuma pessoa de dados. Quando as áreas fortes assumem os seus dados e o centro vira plataforma, ela pode acabar atendida pelo que sobrou. Ponha no acordo quem responde pelas áreas que não entraram.

**Quem precisava ver o conjunto.** No caso norueguês, as pessoas que produziam estatística para o país temiam perder a visão de vários domínios de uma vez [@vestues2022, p. 12]. A dúvida delas não era apego: alguém tem de responder pelas perguntas que atravessam as áreas.

**Quem está nos dados.** Uma lista de estudantes em um lugar tem uma porta. Em quatro lugares, tem quatro. Uma família que pede para corrigir o endereço precisa que as quatro saibam. Escreva, na posse de cada área, quem propaga a correção, e veja [aula:titular].

**Quem fica entre as duas coisas.** Tomás responde ao transporte, usa a plataforma do centro e atende a secretaria. Três chefias conversam sobre ele. Se as prioridades se chocarem, é ele quem escolhe no escuro. Combine antes quem desempata.

## Quando não fazer
- **Um time central atende bem, com espera curta.** Nomeie donas para os significados e siga. É "produto + regras" sem o resto, e naquela conta empatava.
- **O problema é o dado errado na origem.** Se a secretaria da escola digita sem conferir, distribuir a análise não conserta o cadastro.
- **A organização vai mudar de forma em meses.** Dividir a posse por áreas que serão fundidas em julho é fazer duas mudanças para ficar com uma.
- **A intenção é cortar pessoas.** Chame pelo nome. Usar a palavra autonomia para isso estraga a ideia por anos, e as pessoas percebem antes da segunda reunião.

# agora
## Seis meses, com uma prova em cada mês
O teste de Vila Aurora tem prazo e falta-lhe um roteiro. Este é uma proposta da aula. Cada mês termina com um **fato que se mostra**, e não com uma etapa cumprida.

| Mês | O que se faz | Prova no fim do mês | Se a prova não vier |
|---|---|---|---|
| 1 | As três regras, escritas pelas quatro áreas. Triagem dos 36 pedidos parados | Uma folha assinada; a lista dos pedidos que ainda interessam | Não comece a plataforma |
| 2 | Matrícula publica uma tabela com o modelo provisório, com alguém do centro ao lado | O transporte usa a tabela e reclama de algo | A tabela não tinha cliente: troque |
| 3 | A plataforma confere a regra do número do estudante | Uma recusa automática, consertada pela área | Adie o transporte |
| 4 | Transporte publica. O centro só responde perguntas | Uma publicação sem ninguém do centro na sala | Pare e pergunte o que travou |
| 5 | Ensaio das férias de Tomás | A lista do que Rita não conseguiu fazer | A posse não está pronta para sair |
| 6 | Balanço com as quatro áreas, inclusive as duas de fora | Fila, erros, horas gastas e um caso contado por quem usou | O resultado é voltar, e está previsto |

O mês 1 parece lento e costuma ser o mais rentável. Ligar para as 36 pessoas que esperam derruba uma parte da fila sem que ninguém escreva uma linha: há pedido cuja reunião já passou. O mês 3 vem antes do 4 de propósito. Se a segunda área entrar antes de a máquina conferir a regra, o número do estudante vai sair escrito de dois jeitos, como na história da primeira passada.

## Quatro sinais de que o armazém está voltando
A posse escorrega de volta ao centro sem que ninguém decida. Os sinais são pequenos.

- **"Faz para mim só desta vez."** O centro corrige um dado da área porque é mais rápido. Na terceira vez, ele é o dono.
- **A exceção com nome.** Uma tabela "temporária" no centro junta duas áreas. Seis meses depois, a diretoria decide com ela, e ninguém responde por ela.
- **A regra que cresce.** Eram três. Agora são dezenove, e publicar pede um especialista em regras.
- **A pergunta que não muda de endereço.** Quem usa ainda liga para Noemi. Ela atende por gentileza.

Nenhum pede bronca. Peça uma data: "este conserto volta para a matrícula na sexta". Se a sexta passa duas vezes, a pergunta é por que a área não consegue, e a resposta quase sempre é tempo ou ferramenta. E, em alguns casos, a resposta certa é deixar no centro de propósito e escrever isso.

## Exercícios, do sintoma ao parecer
::: exercicio 1. Que princípio está faltando?
Leia o sintoma e diga que princípio falta ou está fraco, e qual seria o fato que o confirmaria. (a) "Cada área publica, e cada uma montou o próprio jeito de guardar senha." (b) "Temos 80 tabelas publicadas, e ninguém de fora usa." (c) "Juntamos as vendas com as entregas, e um terço não encontra par." (d) "A plataforma é ótima. Todos os pedidos continuam indo para o time central."
:::

::: solucao
(a) Plataforma. Confirma-se perguntando a duas áreas quantas horas gastaram com senha no mês. (b) Produto: publicou-se sem cliente. Confirma-se com o registro de acesso e uma pergunta por tabela, "quem pediu?". (c) Regras: falta identificador comum. Confirma-se olhando dez casos sem par, porque pode ser também erro de digitação na origem. (d) Posse: as áreas têm a ferramenta e não têm o encargo, ou não têm tempo. Confirma-se procurando o que saiu da lista de alguém.

Em (d), "falta treinamento" é uma resposta comum. Pode ser verdade, e quase sempre vem depois da outra.
:::

::: exercicio 2. O que prometer em seis meses
Um time central atende 40 pedidos por mês. Chegam 52, e há 90 parados. Duas áreas assumirão 18 pedidos por mês, e apoiá-las tira do centro a capacidade de 4. (a) Em quanto tempo a fila antiga some? (b) Quantos estarão parados no fim do sexto mês? (c) As áreas só ficam prontas no terceiro mês. Refaça (b).
:::

::: solucao
(a) Chegam $52 - 18 = 34$, e o centro atende $40 - 4 = 36$. A folga é 2 por mês, e os 90 levam 45 meses. (b) $90 - 6 \times 2 = 78$.

(c) Nos dois primeiros meses, o centro já apoia e ainda recebe tudo: atende 36, chegam 52, e a fila cresce 16 por mês. São $90 + 32 = 122$. Do terceiro ao sexto, quatro meses de folga 2: $122 - 8 = 114$. A fila **piora** no período do teste, com o plano dando certo. Quem não disser isso antes vai ouvir em julho. Vale perguntar também quantos dos 90 ainda interessam a alguém: uma ligação por pedido costuma ser o conserto mais rápido.
:::

::: exercicio 3. O par que carrega o projeto
Com as tabelas da seção "Veja acontecer", uma área: os quatro princípios rendem 32 antes de pagar a plataforma. (a) Com quantas áreas o conjunto passa a dar lucro? (b) O ganho do par posse e plataforma cai de 18 para 10. E agora? (c) Que medida, feita em um mês, diria se o ganho é 18 ou 10?
:::

::: solucao
(a) $32n > 40$ exige $n \ge 2$. (b) Cada área rende 24. Com uma, $24 - 40 = -16$. Com duas, $48 - 40 = 8$. Continua positivo, com folga bem menor. (c) Pedir a uma pessoa da área que publique o mesmo dado duas vezes, sem a plataforma e com ela, e anotar as horas. A segunda vez se beneficia do que ela aprendeu na primeira. Para reduzir o efeito, duas pessoas fazem em ordens trocadas.
:::

::: exercicio 4. Demonstre: juntar os melhores continua ótimo
Suponha que todos os pares tenham ganho maior ou igual a zero e que $A$ e $B$ sejam dois conjuntos de princípios com o **maior** saldo possível, $M$. Mostre que $A \cup B$ e $A \cap B$ também têm saldo $M$. O que isso diz a duas pessoas que defendem combinações diferentes, ambas ótimas?
:::

::: solucao
Escreva $v(S) = \sum_{x \in S} a_x + \sum_{\{x,y\} \subseteq S} b_{xy}$. Compare $v(A \cup B) + v(A \cap B)$ com $v(A) + v(B)$. Os termos $a_x$ aparecem o mesmo número de vezes dos dois lados. Um par contido em $A$ ou em $B$ também: se está só em um deles, aparece uma vez de cada lado; se está nos dois, está em $A \cap B$, e aparece duas vezes de cada lado. Sobram os pares com um elemento só em $A$ e outro só em $B$. Eles aparecem em $A \cup B$ e em mais nenhum. Como têm ganho $\ge 0$,

$$ v(A \cup B) + v(A \cap B) \ge v(A) + v(B) = 2M $$

Nenhum dos dois termos da esquerda passa de $M$. Logo, os dois valem $M$. $\blacksquare$

Para as duas pessoas: se os ganhos forem mesmo só positivos, juntar as propostas não estraga nada. Se, na prática, juntar parece piorar, algum par tem ganho **negativo**, e a conversa deve procurar qual. "Posse nas áreas" e "um time central que aprova cada mudança" é um candidato frequente.
:::

::: exercicio 5. Prove ou derrube
"Um estudo mostrou que as empresas com os quatro princípios vão melhor que as que têm um ou dois. Logo, os princípios se completam." Dê três explicações que produzem o mesmo resultado sem que nenhum princípio ajude o outro.
:::

::: solucao
**Boa direção.** Uma chefia competente adota tudo e também faz o resto bem. **Dinheiro.** Quem tem recursos sobrando consegue os quatro e consegue resultados. **Sobrevivência.** Quem ia mal abandonou no segundo princípio e saiu da amostra dos quatro. Uma quarta: os efeitos podem apenas se **somar**. Se cada um rende 5 por conta própria, quem tem quatro rende 20, e não há complementaridade nenhuma.

Para testar o completar-se, é preciso ver se o ganho de acrescentar um princípio é **maior** onde os outros já existem, comparando áreas parecidas ou a mesma área em datas diferentes. É o problema que Athey e Stern tratam em geral [@athey2026].
:::

## Um caso de qualificação: a Federação de Cooperativas do Cerrado
::: exercicio 6. Data mesh em doze cooperativas
A Federação, fictícia, reúne 12 cooperativas agrícolas autônomas. Um time central de 6 pessoas mantém o armazém de dados. A presidência leu sobre data mesh e quer "adotar os quatro princípios até dezembro". Fatos, todos inventados:

1. Chegam 60 pedidos por mês, e o time atende 48. Metade dos pedidos vem de 3 cooperativas grandes.
2. As 3 grandes têm, somadas, 7 pessoas de dados. As outras 9 têm uma, no total.
3. Uma análise de 40 erros mostrou: 22 vinham do cadastro de produtores, digitado de modos diferentes; 11, de regra de negócio mal entendida pelo centro; 7, de falha técnica.
4. O estatuto dá a cada cooperativa a propriedade dos seus dados. Duas delas se recusam a compartilhar preços.
5. O armazém vence contrato em dez meses. O fornecedor oferece um pacote com o nome "Mesh Completo".
6. O coordenador do time central pediu demissão ao saber do plano. Fica até o fim do mês que vem.
7. As cooperativas pagam a Federação por cabeça de associado, e não por uso.

Escreva um parecer de até duas páginas à presidência: o que fazer primeiro, o que não fazer, com que prova, o que diria às nove pequenas, e quando rever.
:::

::: solucao Uma resposta defensável, comentada
**O problema tem três partes, e a malha cuida de uma.** Dos 40 erros, 22 nascem no cadastro. Distribuir a análise não os toca. Eles pedem uma regra comum e um conserto na digitação, com ou sem malha. Os 11 de regra mal entendida são o argumento a favor da posse nas cooperativas. Os 7 técnicos são do centro.

**Primeiro, o que já é urgente.** O coordenador sai em semanas. Antes de qualquer desenho, registrar o que só ele sabe e perguntar o que o faria ficar. Um plano que perde a pessoa central no primeiro dia já mostrou um defeito: ela soube pela notícia.

**Depois, a regra.** Um identificador único de produtor e o modo de digitar o cadastro, decididos pelas 12, com as nove pequenas na mesa. Ataca 22 dos 40 erros e vale para qualquer arquitetura.

**Então, um piloto fundo.** Uma ou duas das três grandes, com os quatro princípios, por seis meses. As três grandes pedem 30 dos 60. Se duas delas levarem 20, chegam 40 para uma capacidade de 48, menos o apoio. A fila antiga cai devagar: diga o número.

**O que não fazer.** Assinar o "Mesh Completo" por causa do vencimento. Uma extensão curta do contrato atual custa menos do que escolher às pressas. E o pacote entrega, no melhor caso, um princípio de quatro. Também não anunciar "até dezembro".

**Às nove pequenas.** "O centro continua atendendo vocês, e vocês ganham prioridade na folga que o piloto abrir. Ninguém receberá uma posse sem gente. Quem quiser, assume uma tabela só, com ajuda." E um aviso honesto: como todas pagam por cabeça, as pequenas financiam uma plataforma que as grandes usarão primeiro. Isso precisa ser dito e votado.

**As duas que não compartilham preços.** O estatuto está do lado delas. A resposta é um acordo sobre médias, com jurídico, e o assunto não deve travar o cadastro.

**Rever** em seis meses, com três fatos: uma publicação feita sem ajuda, uma publicação recusada pela máquina e a taxa de erros de cadastro. Se nenhuma área publicou sozinha, parar.

**Outra resposta que se sustenta:** nenhum piloto agora. Fazer só o cadastro e segurar o time por seis meses, porque a saída do coordenador torna qualquer mudança arriscada. Perde ritmo e o entusiasmo da presidência. Ganha uma base.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | "A fila é o problema" | Separa fila de erro | Mostra que 22 dos 40 não dependem da malha |
| Escopo | As 12 até dezembro | Piloto | Piloto fundo, com o destino da fila antiga em número |
| Pessoas | Ignora a demissão | Registra o conhecimento | Lê a demissão como dado sobre o modo de decidir |
| Poder e dinheiro | Não comenta | Nota as pequenas | Mostra quem paga e quem usa primeiro |
| Fornecedor | Compra o nome | Desconfia | Separa o prazo do contrato da decisão de arquitetura |
| Revisão | "Acompanhar" | Data | Data, três fatos e critério de parada |

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Uma área publica melhor quando recebe a posse junto com a plataforma, ou uma de cada vez?

**Método.** Em uma organização que vai ligar pelo menos oito áreas, sortear a ordem. Metade recebe posse e plataforma na mesma semana. A outra metade recebe a posse e, oito semanas depois, a plataforma. Todas terminam com as duas. É um sorteio de calendário, e não de direitos.

**Dado.** Semanas até a primeira publicação sem ajuda; horas gastas, anotadas em faixas pela própria área; publicações recusadas pela regra; e uso por gente de fora, em 16 semanas.

**Análise.** Diferença entre os grupos, com intervalo. Oito áreas só mostram diferenças grandes. Trate como piloto e publique o plano antes.

**Ameaças.** As áreas conversam, e quem espera aprende com quem começou. A equipe da plataforma melhora com o tempo, o que favorece as últimas. Uma área que já queria a posse trabalha mais em qualquer grupo.

**Ética.** Nenhuma área fica sem apoio para servir de comparação ruim. O resultado vai primeiro a elas.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Com ganhos só positivos entre os pares, todo caminho começa em um vale | Demonstrado aqui, dentro do modelo |
| Parar a entrada não esvazia a fila que já existe | Aritmética; os números são inventados |
| Quem adotou relata acesso mais livre e mais rapidez | 15 entrevistas com quem adotou [@bode2024, p. 14] |
| Governança federada e passagem da responsabilidade são os pontos difíceis | As mesmas entrevistas [@bode2024, p. 10-11] e um caso norueguês [@vestues2022, p. 12-13] |
| Adotar em graus diferentes é o comum; implantação completa, raridade | Dez organizações suíças [@winter2025, p. 1 e 12] |
| Práticas que se completam rendem mais juntas | Medido em linhas de aço [@ichniowski1995]; em data mesh, não encontramos medida |
| Os quatro são necessários e suficientes | Intenção da autora [@dehghani2020] |

**Até onde lemos.** Das obras desta aula, três foram lidas só no resumo: Athey e Stern, Oliveira e o artigo de 1997 citado abaixo. As demais, por inteiro ou nas partes indicadas em cada referência. O livro que Dehghani dedicou ao assunto em 2022 não foi lido. Usamos os artigos abertos dela e o capítulo que ela assina com Ford e colegas.

## Debates que continuam
::: debate Tudo junto ou aos pedaços?
**Tudo junto.** Se as partes se sustentam, meia malha é o pior dos lugares. O estudo do aço achou os melhores resultados nas linhas com o conjunto inteiro, e o artigo principal desse grupo, de 1997, liga a produtividade maior a conjuntos de práticas, em acordo com a teoria [@ichniowski1997].

**Aos pedaços.** O mesmo estudo do aço mostra ganho já nos primeiros degraus [@ichniowski1995, p. 18]. As pessoas ouvidas por Bode e colegas relatam benefício ainda nas fases iniciais [@bode2024, p. 15]. Ninguém implanta quatro coisas em um dia.

**A posição desta aula.** Os dois falam de eixos diferentes. **Aos pedaços em largura, inteiro em profundidade**: poucas áreas, com os quatro princípios em versão mínima. O que não se sustenta é o contrário, uma fatia fina para todo mundo.
:::

::: debate O nome ajuda ou atrapalha?
Duas das pessoas entrevistadas por Bode e colegas chegaram a sugerir que não se usasse vocabulário de data mesh dentro da organização, para evitar moda e mal-entendido [@bode2024, p. 13]. Do outro lado, um nome junta gente, dinheiro e atenção; foi ele que pôs o assunto na pauta de Nair.

Uma saída: usar o nome com quem aprova e palavras comuns com quem faz. "A matrícula cuida do dado da matrícula" se entende sem curso. O risco é ter duas conversas que não se encontram. Quem é principal precisa saber traduzir uma na outra, em público.
:::

## Perguntas em aberto
::: aberto O que aconteceu com quem desistiu?
**Por que está aberta.** Os estudos lidos entrevistam quem adotou, ou quem quer adotar. **Como investigar.** Partir de quem anunciou a mudança em eventos entre 2020 e 2022 e procurar cada organização hoje, inclusive as que sumiram do assunto. **Dado.** O que ficou, o que voltou ao centro, o que a organização diz que faria diferente. **Ameaça.** Quem desistiu prefere não falar, e quem fala pode culpar uma pessoa que já saiu. **O que mudaria esta aula.** Se as desistências vierem sobretudo de quem fez poucas áreas a fundo, o nosso conselho central está errado.
:::

::: aberto A malha serve à lei que pede menos dado?
**Por que está aberta.** Vestues e colegas apontam que os princípios da malha e os da proteção de dados não se harmonizam por inteiro, e que não se sabe como conciliar os dois na prática [@vestues2022, p. 13]. **Como investigar.** Comparar, em áreas que assumiram a posse, quantos campos pessoais são publicados e quantas finalidades são declaradas, antes e depois. **Ameaça.** O registro melhora junto com a mudança, e pode parecer que o uso cresceu. **O que mudaria esta aula.** Se a posse nas áreas reduzir os campos publicados, por conhecerem melhor a sensibilidade, o quarto princípio ganha um argumento novo.
:::

::: aberto Quem deve publicar o número que avalia a própria área?
**Por que está aberta.** A posse por domínio entrega o dado a quem mais entende dele e, às vezes, a quem mais perde com ele. Não encontramos, nesta busca, estudo sobre isso em malhas de dados. **Como investigar.** Acompanhar indicadores com bônus antes e depois da passagem da posse, comparando com uma medida independente. **Ameaça.** O número pode melhorar porque a área passou a cuidar melhor do **trabalho**, e não do número. É justamente o que se quer distinguir.
:::

## Para a segunda-feira
Reserve uma hora com três pessoas: uma do centro, uma de uma área e uma que só usa os dados.

1. Quantos pedidos chegam por mês, quantos são atendidos e quantos estão parados? Três números, sem adjetivo.
2. Dos últimos vinte erros, quantos nasceram de regra que só a área conhece?
3. Para cada princípio, escrevam um fato do último mês. Se não houver, escrevam "nenhum" e sigam.
4. Qual área tem duas pessoas que poderiam cobrir as férias uma da outra?
5. Que número essa área publicaria sobre si mesma?
6. Se der errado, quem para, em que dia, e quanto terá sido gasto?

**O que faria esta aula mudar de conselho.** Uma comparação em que largura rasa ganhasse de profundidade estreita. Uma plataforma tão pronta que custasse perto de zero para começar, o que apagaria o vale. Ou um bom estudo de organizações que voltaram ao centro e ficaram melhor assim.

## Para guardar
Cada princípio conserta o estrago do anterior. O vale da entrada existe em qualquer ordem, e escolhe-se a profundidade. Distribuir a posse não esvazia a fila antiga: diga em que mês ela acaba. Troque a nota de maturidade por um fato. E, quando a diretoria aprovar metade, volte com menos áreas, e não com menos princípios.
