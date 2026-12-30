# ideia
## O que a malha vende é um lugar para a regra
A primeira passada comparou horas. Antes da conta vem uma pergunta: o que exatamente se compra?

Quando Google, IBM e Lyft anunciaram o Istio, em maio de 2017, a promessa era conectar, proteger, administrar e observar serviços de um jeito uniforme, sem mudar o código deles [@istio2017]. A palavra que faz o trabalho é **uniforme**. Cifrar uma conversa já era possível antes. O que faltava era cifrar todas do mesmo jeito, com uma regra escrita em um lugar.

::: definicao Malha de serviços, nesta aula
Uma **malha** (service mesh) é um conjunto com três partes:
1. um **plano de dados**: ajudantes de rede por onde passam as chamadas entre serviços;
2. um **plano de controle**: o programa que distribui a regra a todos os ajudantes;
3. uma **identidade para cada serviço**, que os ajudantes conferem antes de aceitar uma conversa.
:::

Tire o plano de controle e sobra um ajudante sozinho ao lado de um programa. Isso é um sidecar ou um ambassador, e está em [aula:ambassador]. Tire o tráfego de dentro e deixe só o que vem de fora: é um gateway, e está em [aula:gateway]. A malha começa quando **alguém passa a mandar em todos os ajudantes ao mesmo tempo**. O ganho e o risco nascem dessa mesma frase.

## Quatro lugares para o ajudante morar
Muita gente usa "malha" e "sidecar" como sinônimos. Não são. O NIST, instituto de padrões dos Estados Unidos, publicou em 2024 um guia que compara quatro arranjos [@chandramouli2024, p. 7]. Antes da tabela, dois termos. Um **pod** é uma cópia de um serviço em execução. **L4** é a camada que vê conexões: quem fala com quem. **L7** é a que entende o pedido: qual endereço, qual método, qual resposta.

| Arranjo | Onde fica o ajudante | Exemplo |
|---|---|---|
| Ao lado | Um por pod, faz L4 e L7 | Istio no modo sidecar |
| Dividido | L4 por máquina; L7 por serviço ou grupo | Istio no modo ambient |
| Por máquina | Um por máquina, faz os dois | Arranjo em que todos os serviços dali dividem o mesmo L7 |
| Dentro | Uma biblioteca no próprio programa | gRPC sem ajudante externo |

```svg alt="Quatro quadros com dois serviços cada. Ao lado: um ajudante em cada serviço. Dividido: L4 na máquina e L7 separado. Por máquina: um ajudante com L4 e L7. Dentro: o ajudante é parte do serviço" legenda="Conte os ajudantes, em amarelo e roxo: é o que você paga em máquina. Depois veja quem os divide: é quem cai ou é invadido junto."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="8" y="8" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="102" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ao lado</text><text x="102" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">um por cópia</text><rect x="28" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="68" y="53" width="20" height="20" rx="4" fill="#facc15"/><rect x="106" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="146" y="53" width="20" height="20" rx="4" fill="#facc15"/><rect x="204" y="8" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="298" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Dividido</text><text x="298" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">L4 na máquina, L7 fora</text><rect x="224" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="302" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="224" y="90" width="70" height="24" rx="6" fill="#facc15"/><text x="259" y="107" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L4</text><rect x="316" y="90" width="54" height="24" rx="6" fill="#c084fc"/><text x="343" y="107" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L7</text><rect x="8" y="158" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="102" y="182" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Por máquina</text><text x="102" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">um para todos</text><rect x="28" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="240" width="146" height="24" rx="6" fill="#facc15"/><text x="101" y="257" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L4 + L7</text><rect x="204" y="158" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="298" y="182" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Dentro</text><text x="298" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">na biblioteca</text><rect x="224" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="248" y="203" width="20" height="20" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><rect x="302" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="326" y="203" width="20" height="20" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><rect x="20" y="314" width="22" height="14" rx="3" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="327" font-size="15" text-anchor="start" fill="#6aaeff">serviço</text><rect x="150" y="313" width="16" height="16" rx="3" fill="#facc15"/><text x="174" y="327" font-size="15" text-anchor="start" fill="#facc15">ajudante</text></svg>
```

A última linha surpreende. Uma biblioteca pode ser malha? Pode, se um plano de controle manda nela. A Meta opera assim desde 2012. No artigo que descreve o sistema, 99% das chamadas passam por uma biblioteca ligada ao programa, e 1% por ajudantes separados ou servidores dedicados. A razão declarada é o custo de máquina do salto extra [@saokar2023, p. 969-970]. O 1% existe porque há serviços em Erlang, linguagem que a biblioteca não atende [@saokar2023, p. 970-971].

Isso muda a pergunta da primeira passada. Ela opôs "biblioteca" a "malha". A oposição mais exata é entre **regra que cada time aplica quando pode** e **regra que alguém distribui para todos**. A biblioteca da Meta está do segundo lado. A biblioteca do Banco Alameda, que cada time atualiza no seu ritmo, está do primeiro.

## O que a rede consegue fazer inteiro, e o que ela só começa
Em 1984, Jerome Saltzer, David Reed e David Clark escreveram um argumento que serve de peneira para qualquer malha. Certas funções só podem ser feitas por completo com o conhecimento de quem está nas pontas, isto é, da aplicação. Feitas no meio do caminho, ficam incompletas, e às vezes ainda valem como ganho de desempenho [@saltzer1984, p. 2].

Eles aplicaram o argumento à cifra, em três partes. Quem cifra no meio precisa ser confiado com as chaves. O dado fica aberto entre o ponto que decifra e a aplicação. E a aplicação ainda precisa conferir se a mensagem é autêntica [@saltzer1984, p. 5]. As três descrevem um sidecar, com 33 anos de antecedência.

Passe as tarefas da malha por essa peneira:

| Tarefa | A malha entrega | O que continua com o serviço |
|---|---|---|
| Cifrar entre máquinas | Inteiro, entre os ajudantes | O trecho entre o ajudante e o programa |
| Dizer qual serviço chama | Inteiro | Nada |
| Dizer se **esta pessoa** pode ver **esta conta** | Não entrega | Tudo |
| Medir pedidos, erros e tempo | Quase inteiro | O significado: um "200" pode trazer um saldo errado |
| Tentar de novo | A repetição | Saber se repetir é seguro |
| Limitar tempo | O corte | O que mostrar quando o tempo acaba |

A terceira linha é a mais esquecida em reunião. A quinta é a mais perigosa, e volta mais adiante com uma conta.

A peneira também mostra onde a malha é forte. As linhas inteiras são exatamente as que toda auditoria pede e nenhum time gosta de manter: cifra, identidade e medida igual em todas as linguagens. **Se a sua necessidade está nas linhas inteiras, a malha é candidata. Se está nas outras, ela vai decepcionar.**

## As três perguntas antes da conta
1. **Que exigência existe hoje, e quem a escreveu?** "Seria bom ter" não paga plantão.
2. **Quem atende quando a malha cair?** Diga nomes. Uma peça por onde passa toda chamada precisa de alguém acordado.
3. **Como se sai dela?** Se ninguém sabe responder, a escolha é maior do que parece. O rigor deve acompanhar o custo de voltar, como em [aula:reversivel].

Se faltar resposta para qualquer uma, a conta de horas ainda não é a próxima etapa.

# imagine
## O correio também pode parar a vila
A imagem do correio acerta no custo fixo: a sede custa quase o mesmo com cem ou com mil casas.

Ela esconde três coisas. A primeira: antes, se uma família perdia uma carta, o problema era de uma família. Agora todas as cartas passam pelos porteiros, e todos os porteiros seguem o mesmo regulamento. Um erro no regulamento chega a **todas** as portas na mesma manhã.

A segunda: o porteiro sabe de que casa veio a carta. Não sabe se quem assinou tinha o direito de pedir aquilo. Um selo perfeito em uma carta indevida continua sendo uma carta indevida.

A terceira é o porteiro prestativo. Se ninguém atende, ele bate de novo, e de novo. Com uma casa, é gentileza. Com mil porteiros batendo na porta de alguém que está doente, ninguém descansa.

# preveja
## "Todo mundo já usa"
É o argumento mais comum na reunião, e o mais fraco. Veja quatro números da mesma década, todos publicados por entidades do setor:

| Quando | Quem respondeu | O que disseram |
|---|---|---|
| Fim de 2021 | 253 pessoas das comunidades CNCF e Kubernetes | 70% rodam uma malha em produção ou desenvolvimento [@cncf2022, p. 2, 6] |
| 2023 e 2024 | Pesquisa anual da CNCF, 988 e 689 respostas | Uso em produção caiu de 50% para 42% [@cncf2025, p. 22] |
| 2023 a 2025 | Quem desenvolve servidores, em pesquisa da SlashData | Uso caiu de 18% para 8% [@slashdata2025, p. 18] |
| Publicada em janeiro de 2026 | Pesquisa anual da CNCF, grupo mais avançado | 39% usam em produção [@cncf2026, p. 16] |

```svg alt="Barras: 70% na pesquisa com a comunidade em 2021; 50% e 42% na pesquisa anual de 2023 e 2024; 18% e 8% entre quem desenvolve servidores em 2023 e 2025" legenda="Compare só barras da mesma cor. Cada cor é uma pergunta feita a um grupo diferente; entre as cores, a distância mostra quem respondeu."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3">253 da comunidade, 2021</text><rect x="14" y="35" width="308" height="18" rx="4" fill="#facc15"/><text x="330" y="50" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">70%</text><text x="14" y="78" font-size="15" text-anchor="start" fill="#e6edf3">Pesquisa anual, 2023</text><rect x="14" y="85" width="220" height="18" rx="4" fill="#6aaeff"/><text x="242" y="100" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">50%</text><text x="14" y="128" font-size="15" text-anchor="start" fill="#e6edf3">Pesquisa anual, 2024</text><rect x="14" y="135" width="185" height="18" rx="4" fill="#6aaeff"/><text x="206.8" y="150" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">42%</text><text x="14" y="178" font-size="15" text-anchor="start" fill="#e6edf3">Quem desenvolve, 2023</text><rect x="14" y="185" width="79" height="18" rx="4" fill="#34d399"/><text x="101.2" y="200" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">18%</text><text x="14" y="228" font-size="15" text-anchor="start" fill="#e6edf3">Quem desenvolve, 2025</text><rect x="14" y="235" width="35" height="18" rx="4" fill="#34d399"/><text x="57.2" y="250" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">8%</text></svg>
```

O número muda com **quem responde**. A primeira pesquisa perguntou a quem já frequentava a comunidade, e o assunto do questionário era malha. Quem não se interessa não responde. A terceira perguntou a quem programa, e parte dessas pessoas pode estar sobre uma malha sem saber: o próprio relatório cita a hipótese de a tecnologia ter passado para os times de plataforma e sumido da vista [@slashdata2025, p. 18]. Nenhum dos quatro números diz se **você** precisa de uma. O tema geral, de tomar a taxa certa como ponto de partida, está em [aula:taxabase].

O que os números sustentam é modesto e útil: a malha não é o destino natural de toda empresa, e o interesse medido caiu em duas séries independentes. O relatório da CNCF sugere complexidade, custo e desempenho como explicações possíveis [@cncf2025, p. 22]. São sugestões de quem escreveu o relatório. A pesquisa não perguntou o motivo.

## "O que pesa é a cifra"
Quase todo mundo aposta que o atraso vem da criptografia. Anat Bremler-Barr e colegas mediram os dois separados. Com o próprio programa fazendo mTLS, sem malha nenhuma, a latência do percentil 99 subiu até 3% [@bremler2024, p. 4]. Com a malha fazendo o mesmo serviço, a 3.200 pedidos por segundo, ela subiu 166% no Istio com sidecar, 99% no Cilium, 33% no Linkerd e 8% no Istio ambient [@bremler2024, p. 2].

Desligar a cifra no Istio com sidecar quase não mudou a vazão. Desligar também a leitura do HTTP a multiplicou por quase cinco [@bremler2024, p. 5]. **O caro não é cifrar. É abrir, entender e remontar cada pedido.** Quem precisa só de cifra e identidade pode pagar muito menos do que quem quer rotear por endereço, desde que saiba pedir.

Dois cuidados. Um dos autores trabalha na Red Hat, que apoiou a pesquisa. E o Cilium testado não cifrava a conversa dentro da mesma máquina, por projeto [@bremler2024, p. 4-5]. Comparar o tempo dele com o dos outros é comparar serviços diferentes.

## "Sem mudar o código, o time nem percebe"
Yihao Chen e colegas leram o que as pessoas perguntam quando adotam uma malha: 5.497 perguntas em fóruns públicos. Quase metade, 48,3%, era sobre erro. Em microsserviços comuns, eram 29,9% [@chen2023, p. 3, 18]. Só 6,3% pediam para entender um conceito.

O detalhe mais instrutivo é a forma do conserto. Em 70% dos casos, mudar poucas linhas de configuração resolveu. Um deles levou 24 mensagens e 13 meses até alguém descobrir que o nome de uma porta estava errado [@chen2023, p. 46]. O código do serviço não mudou. O lugar do erro mudou, de um programa que o time conhece para um arquivo que quase ninguém sabe ler.

São perguntas públicas, feitas até o começo de 2022. Quem não teve problema não perguntou. O estudo diz **como** se tropeça, e não quantas empresas tropeçam.

# rodar
Os cinco programas a seguir rodam na sua máquina, sem rede. O primeiro usa os números inventados da primeira passada. Os outros partem de valores publicados, com a fonte ao lado, aplicados a uma empresa fictícia. Nenhum instala uma malha: eles mostram a forma da conta, e não o comportamento de um produto.

## O número de serviços que muda a resposta muda com o preço da máquina
A primeira passada achou o empate perto de 28 serviços, com três linguagens, e depois mostrou que a máquina virava o resultado. Junte as duas coisas.

```python rodar
from math import floor


def empate(linguagens, fixo=80, ling=12, bib=2, malha=0.4, maq=0):
    """Primeiro número de serviços em que a malha custa menos."""
    ganho = bib - malha - 4 * maq
    falta = fixo - linguagens * ling
    if ganho <= 0:
        return "nunca"
    return max(0, floor(round(falta / ganho, 6)) + 1)


print("linguagens          1     2     3     4")
for nome, maq in [
    ("sem máquina", 0),
    ("ajudante a 20", 20 / 120),
    ("ajudante a 40", 40 / 120),
]:
    linha = [empate(n, maq=maq) for n in range(1, 5)]
    print(f"{nome:14}", *(f"{x:>5}" for x in linha))

print("3 linguagens, ajudante a 40, um palpite por vez:")
base = {"fixo": 80, "ling": 12, "bib": 2, "malha": 0.4}
for nome, valor in base.items():
    menos, mais = (empate(3, maq=1 / 3, **{nome: valor * f}) for f in (0.7, 1.3))
    print(f"  {nome:6} -30%: {menos:>5}   +30%: {mais:>5}")
```

```svg alt="Três linhas. A da biblioteca cruza a da malha só com horas em 28 serviços e a da malha com máquina em 166" legenda="Horas por mês, com três linguagens e ajudante a 40 por mês. A linha tracejada sobe quase junto com a da biblioteca, e por isso o cruzamento foge para longe. Números inventados."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><path d="M52 20V238H376" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="132" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="212" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="292" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">150</text><text x="372" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><text x="46" y="197" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M52 192.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="151" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 146.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="105" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><path d="M52 100.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="59" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52 54.0H372" stroke="#26323f" stroke-width="1"/><path d="M52 221.4L372 37.4" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M52 201.2L372 164.4" stroke="#34d399" stroke-width="3" fill="none"/><path d="M52 201.2L372 41.7" stroke="#fb8b8b" stroke-width="3" fill="none" stroke-dasharray="7 5"/><circle cx="96" cy="196.1" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="316" cy="69.6" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="116" y="218.14" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">28</text><text x="308" y="55.64" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">166</text><text x="214" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">número de serviços</text><path d="M60 297H92" stroke="#6aaeff" stroke-width="3"/><text x="102" y="302" font-size="15" text-anchor="start" fill="#6aaeff">biblioteca</text><path d="M60 319H92" stroke="#34d399" stroke-width="3"/><text x="102" y="324" font-size="15" text-anchor="start" fill="#34d399">malha, só horas</text><path d="M60 341H92" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="102" y="346" font-size="15" text-anchor="start" fill="#fb8b8b">malha com a máquina</text></svg>
```

Leia a coluna do 3. Sem contar máquina, a malha passa a custar menos com 28 serviços. Com um ajudante a 20 por mês, com 48. Com um a 40, o preço da primeira passada, com 166. **Com as mesmas horas, o ponto de virada fica quase seis vezes mais longe por causa de uma linha que costuma ficar fora da planilha.**

A segunda parte do programa erra um palpite de cada vez, 30% para baixo e para cima. Repare na linha `bib`, as horas por serviço que a biblioteca consome. Trinta por cento a menos, e a malha nunca compensa. Trinta por cento a mais, e compensa com 51 serviços. É o palpite que mais mexe na decisão, e quase sempre é o que ninguém mediu. Antes de comparar produtos, meça **esse** número: quantas horas, no último trimestre, cada time gastou atualizando a biblioteca de comunicação.

## Quanta máquina uma malha pede
O Istio publica o consumo medido na versão 1.24: com mil pedidos por segundo, de 1 KB, um sidecar usa cerca de 0,20 núcleo e 60 MB; o ajudante de máquina, 0,06 e 12 MB; o ajudante de L7 do modo ambient, 0,25 e 60 MB [@istioperf]. O programa aplica esses valores a 60 serviços com quatro cópias, em 12 máquinas.

```python rodar
SERVICOS, COPIAS, NOS = 60, 4, 12
MIL = 6  # milhares de chamadas por segundo entre serviços
pods = SERVICOS * COPIAS

# núcleos por mil pedidos por segundo e MB (Istio 1.24)
modos = {
    "ao lado (sidecar)": (2 * 0.20 * MIL, pods * 60),
    "por máquina, L4": (2 * 0.06 * MIL, NOS * 12),
    "L4 e L7 (waypoint)": (
        (2 * 0.06 + 0.25) * MIL,
        NOS * 12 + SERVICOS * 2 * 60,
    ),
}
print(f"{pods} cópias           núcleos     GB")
for nome, (nucleos, mb) in modos.items():
    print(f"{nome:20} {nucleos:6.1f} {mb / 1000:6.1f}")

print(f"reserva de 0,1 núcleo por cópia: {pods * 0.1:.0f} núcleos")
nucleo, memoria = 1500 / 15000, 5000 / 15000
print("no ritmo do maior cliente do artigo:", end=" ")
print(f"{pods * nucleo:.0f} núcleos, {pods * memoria:.0f} GB")
```

Pelo uso medido, tudo parece barato: 2,4 núcleos para 240 cópias. A última parte conta outra história. Uma configuração que reserva 0,1 núcleo por cópia, como a que a cure.fit encontrou no padrão da época [@curefit2020], separa 24 núcleos, usados ou não. E 0,1 núcleo por cópia é também o que aparece no maior cliente descrito pela Alibaba: 1.500 núcleos e 5.000 GB para 15 mil cópias, 10% do total [@song2024, p. 862].

A diferença de dez vezes tem explicação. O laboratório mede uma configuração pequena, e a memória do ajudante cresce com o tamanho da regra que ele guarda [@istioperf]. Em produção, a regra é grande e a folga é proposital. **Peça sempre dois números: o que a peça usa e o que a empresa reserva para ela.** A conta que chega é a segunda.

O mesmo artigo permite testar outra crença: a de que o tamanho dilui o custo. Veja os cinco conjuntos que a Alibaba publicou [@song2024, p. 862]:

| Máquinas | Cópias | Núcleos dos sidecars | Parte do total |
|---|---|---|---|
| 500 | 15.000 | 1.500 | 10% |
| 200 | 8.000 | 1.000 | 8% |
| 100 | 1.000 | 32 | 4% |
| 60 | 2.000 | 400 | 10% |
| 60 | 400 | 150 | 30% |

Não há descida. O maior paga 10%, como um dos menores. Os dois de 60 máquinas vão de 10% a 30%. O que manda é o que cada ajudante faz, e não quantos são. Isso combina com o teorema da próxima parte: as horas fixas se diluem com o tamanho, e a máquina do sidecar não. São cinco clientes escolhidos por quem publicou um produto concorrente do sidecar. Use a tabela para perguntar "e o nosso?", e não para responder.

## O atraso de um caminho em fila
A primeira passada usou 1,2 ms por chamada, número inventado. Xiangfeng Zhu e colegas mediram quanto um ajudante Envoy acrescenta com mensagens de 100 bytes: 0,041 ms quando ele só repassa conexões, 0,165 quando entende HTTP e 0,192 quando entende gRPC [@zhu2023, p. 9-10]. Cada chamada passa por dois ajudantes.

```python rodar
# milissegundos em um ajudante, ida e volta (Zhu e outros, 2023)
AJUDANTE = {"TCP": 0.04109, "HTTP": 0.16517, "gRPC": 0.19167}
CAMINHOS = (3, 6, 20)


def linha(nome, por_chamada):
    soma = (n * por_chamada for n in CAMINHOS)
    print(f"{nome:16}", *(f"{s:6.2f}" for s in soma), "ms")


print("chamadas em fila:    3      6     20")
for modo, ms in AJUDANTE.items():
    linha(modo, 2 * ms)
linha("número da aula", 1.2)
```

Os valores são bem menores do que o inventado. Com vinte chamadas em fila, ficam entre 1,6 e 7,7 ms, dentro da folga de 10 ms da tela de saldo. Não comemore ainda. Os próprios autores dizem que o método calcula o **melhor caso**, sem disputa por máquina, e que não serve para prever a cauda, os pedidos mais lentos [@zhu2023, p. 4]. É na cauda que a conta estoura, e a parte "Linha a linha" mostra por quê.

Repare na relação entre as linhas. Entender o pedido custa quatro vezes mais do que repassá-lo. A escolha entre L4 e L7 pesa mais do que a escolha entre duas marcas.

## Duas camadas prestativas multiplicam o problema
Por padrão, o Istio repete duas vezes um pedido HTTP que falhou [@istiotraf]. São até três pedidos no lugar de um. Se a aplicação também tenta três vezes, as duas camadas não somam. Multiplicam.

```python rodar
def chegam(aplicacao, malha, saltos):
    """Pedidos no último serviço quando ele recusa tudo."""
    return (aplicacao * malha) ** saltos


print("saltos  só malha  malha e aplicação")
for saltos in [1, 2, 3]:
    so_malha = chegam(1, 3, saltos)
    duas = chegam(3, 3, saltos)
    print(f"{saltos:6} {so_malha:9} {duas:18}")

print("com teto de 20% a mais por salto:", end=" ")
print([round(1.2**s, 2) for s in (1, 2, 3)])
```

Seja $a$ o número de envios da aplicação, $m$ o da malha e $h$ o número de saltos. Se o último serviço recusa tudo, ele recebe $(a\,m)^h$ pedidos para cada clique. Com três saltos e as duas camadas, um clique vira 729. O serviço que já não aguentava recebe a carga de uma multidão, criada pela própria casa.

A última linha mostra a alternativa: um teto que permite no máximo 20% de pedidos extras por salto. O pior caso cai de 729 para 1,73. Como escolher o teto e quando parar de tentar é assunto de [aula:breaker]. A tarefa que pertence a esta aula é outra: **no dia em que a malha entra, desligue a repetição de uma das camadas.** Mohammad Reza Saleh Sedghpour e colegas publicaram experimentos com essas políticas no Istio porque, segundo eles, o efeito dos ajustes era mal compreendido e faltavam estudos sistemáticos [@sedghpour2022]. Lemos o resumo.

E antes de deixar a malha repetir um pagamento, volte à tabela da primeira parte. Ela não sabe se repetir é seguro.

## A malha tem prazo de validade
As versões do Istio saem de suporte. O programa usa as datas da página oficial, lida em 29 de dezembro de 2026 [@istiosup].

```python rodar
from datetime import date

istio = {
    "1.28": (date(2025, 11, 5), date(2026, 7, 1)),
    "1.29": (date(2026, 2, 16), date(2026, 10, 15)),
    "1.30": (date(2026, 5, 14), date(2026, 12, 17)),
}
for versao, (nasce, morre) in istio.items():
    dias = (morre - nasce).days
    print(versao, dias, "dias,", f"{dias / 30.44:.1f} meses")

menor = min((m - n).days for n, m in istio.values())
print("trocas por ano, no mínimo:", f"{365 / menor:.1f}")
```

Cada versão viveu entre sete e oito meses. Sem troca, a partir daí não há garantia de correção para falha de segurança conhecida [@istiosup]. São ao menos duas trocas por ano, para sempre, na peça por onde passa toda chamada. As 80 horas fixas da primeira passada saem daqui. Se o plano de adoção não tem as duas datas do próximo ano, com nome ao lado, ele ainda não é um plano.

# linhas
## A conta da primeira passada, escrita de uma vez
O programa da primeira passada compara três tamanhos de empresa. Dá para resolver a comparação para todos os tamanhos. Chame de $S$ o número de serviços e de $G$ o número de linguagens. A biblioteca custa $b$ horas por serviço e $g$ por linguagem. A malha custa $F$ horas fixas, $m$ por serviço e, para cada uma das $k$ cópias de cada serviço, $a$ horas em dinheiro de máquina.

$$ B = b\,S + g\,G \qquad\qquad M = F + (m + k\,a)\,S $$

::: teorema Quando a malha custa menos
Sejam $d = b - m - k\,a$ a economia por serviço e $D = F - g\,G$ o custo fixo que falta cobrir. A malha custa menos do que a biblioteca se, e somente se, $d\,S > D$. Portanto:
1. se $d > 0$, ela compensa quando $S > D/d$;
2. se $d \le 0$ e $D \ge 0$, ela **nunca** compensa, em nenhum tamanho;
3. se $d < 0$ e $D < 0$, ela compensa só com **poucos** serviços, $S < D/d$; se $d = 0$ e $D < 0$, compensa sempre.
:::

::: demonstracao
A malha custa menos quando $M < B$, isto é, $F + (m + k\,a)\,S < b\,S + g\,G$. Passando os termos com $S$ para a direita e os outros para a esquerda, fica $F - g\,G < (b - m - k\,a)\,S$, que é $D < d\,S$. Se $d > 0$, dividir por $d$ mantém o sentido e dá o item 1. Se $d \le 0$, como $S \ge 0$, temos $d\,S \le 0 \le D$ quando $D \ge 0$, e a condição falha: item 2. Se $d < 0$ e $D < 0$, dividir por $d$ inverte o sentido e dá $S < D/d$, um número positivo. Se $d = 0$ e $D < 0$, a condição é $D < 0$, verdadeira. $\blacksquare$
:::

O segundo caso é o que a intuição erra. "Um dia seremos grandes, e aí ela se paga" só é verdade se cada serviço novo **economiza**. Quando a máquina do ajudante custa mais do que as horas poupadas, crescer piora a conta. Com $b = 2$, $m = 0{,}4$ e $k = 4$, a economia some quando cada ajudante passa de 0,4 hora por mês, que a 120 a hora são 48. O preço da primeira passada era 40. Estava a oito de distância do "nunca".

O terceiro caso é uma curiosidade com uso. Imagine sete linguagens e um ajudante a 60 por mês. Sete vezes 12 são 84, mais do que as 80 fixas, e cada serviço novo dá prejuízo de 0,4 hora. A malha compensa ali com menos de dez serviços, e deixa de compensar depois. Ela ganha pela variedade, e não pelo tamanho.

O modelo deixa de fora o que não vira hora: o risco de um incidente que para tudo, a exigência de um regulador, a facilidade de provar uma regra. Esses itens entram na decisão ao lado da conta. Não entram **dentro** dela com um número inventado para fechar.

## Um pedido, passo a passo, e onde ele viaja aberto
Siga uma chamada do serviço de pagamentos ao de limites, no modo sidecar:

1. O programa de pagamentos escreve o pedido, **aberto**, para o que ele pensa ser a rede.
2. O sistema desvia o pedido para o ajudante ao lado.
3. O ajudante apresenta o certificado de `pagamentos`, confere o de `limites` e cifra a conversa.
4. O ajudante do outro lado decifra, consulta a regra e decide se `pagamentos` pode chamar `limites`.
5. O pedido segue, **aberto** outra vez, até o programa.

Os trechos 1 e 5 ficam dentro do pod. Se a exigência for "cifrado de programa a programa", o sidecar não a cumpre. Se for "cifrado entre máquinas", cumpre. São frases diferentes, e o texto da exigência decide.

Há um segundo lugar aberto, menos conhecido. Para facilitar a entrada, o Istio tem um modo **permissivo**: o serviço aceita conversa cifrada e conversa aberta ao mesmo tempo [@istioseg]. É uma boa ponte e uma péssima moradia. Kohsuke Sonoda, Jose Luis Martin-Navarro e Tuomas Aura examinaram 7.429 repositórios públicos com arquivos do Istio. Só 13,4% diziam alguma coisa sobre o modo de mTLS. Os outros ficavam no padrão, que é o permissivo. Apenas 5,5% definiam mTLS, autenticação e autorização [@sonoda2026].

É configuração publicada, e parte dela é exemplo ou material de aula. Não prova que empresas rodam assim. Prova que **instalar a malha e exigir a cifra são duas ações**. Pergunte ao time: "se eu chamar esse serviço sem certificado, ele responde?". A resposta vem de um teste, e não de um painel.

## "Sem mudar o código" tem uma exceção que importa
A promessa de não mexer no código vale para cifrar, medir e repetir. Ela falha justo no recurso que mais aparece nas demonstrações: seguir um pedido por todos os serviços.

Cada ajudante sabe que uma chamada entrou e que outra saiu. Não sabe que a segunda aconteceu **por causa** da primeira. Quem sabe é o programa. Por isso a documentação do Istio diz que a aplicação precisa copiar certos cabeçalhos do pedido que chegou para os pedidos que ela faz. Sem essa cópia, cada trecho aparece solto [@istiotrac]. É o argumento de Saltzer, Reed e Clark outra vez: a ligação entre os dois trechos só existe na ponta.

Isso muda o plano. Se a razão para adotar a malha é enxergar o caminho de um pedido, haverá trabalho em **todos** os serviços, em todas as linguagens, e ele tem de estar na conta de horas. Uma ferramenta de rastreamento dentro do programa pede trabalho parecido, sem a malha. Compare as duas com a mesma régua.

E há serviço que não copia porque ninguém pode alterá-lo. O produto comprado do Banco Alameda aparece no desenho como um buraco: o pedido entra, outro sai, e a malha não consegue dizer que são o mesmo.

## O que cada arranjo entrega a quem invade
O guia do NIST dá uma nota de ameaça para cada arranjo. A soma maior é pior: 22 para o dividido, 23 para o sidecar, 28 para a biblioteca e 37 para o ajudante único por máquina [@chandramouli2024, p. 18, 21, 24, 28]. As notas são julgamento de especialistas em escala curta, e não medida. O raciocínio atrás delas vale mais do que a soma:

| Se for invadido | Sidecar | Dividido (ambient) |
|---|---|---|
| Um programa | Alcança as chaves daquele serviço, que moram no mesmo pod | Não alcança chaves: elas estão na máquina |
| O ajudante de L4 | Perde uma identidade | Perde a identidade de **todos** os serviços daquela máquina |

A própria documentação do Istio descreve a troca nesses termos [@istiomodos]. Não há arranjo que ganhe nas duas linhas. Há arranjo que combina com o que você teme mais: um programa fraco ou uma máquina tomada.

O NIST termina com uma recomendação por risco. Para aplicações de risco baixo, que só precisam de regra por conexão, um ajudante de L7 por pod é superfície de ataque sem uso. Para risco médio, o dividido tende a ser o melhor equilíbrio. Para risco alto, o sidecar é "altamente recomendado". E o guia acrescenta que uma empresa pode usar arranjos diferentes para aplicações diferentes [@chandramouli2024, p. 29-31]. A malha não precisa ser uma decisão única para o banco inteiro.

## Por que a cauda sofre mais do que a média
Ziyun Song e colegas, em um artigo de dezembro de 2026 ainda sem revisão por pares, seguiram pedido por pedido dentro do ajudante. Acharam um custo que os estudos anteriores não separavam: a **espera**. O ajudante recebe vários pedidos de uma vez e os trata em ordem. Quem está no fim do lote aguarda os outros, mesmo já pronto [@song2026, p. 3-4].

Com HTTP/2, em carga moderada, a espera foi 55% do atraso da malha no pedido mediano e 88% no do percentil 99 [@song2026, p. 8]. O trabalho de ler e filtrar ficou quase constante quando a carga subiu. A fila é que cresceu.

Duas consequências práticas saem daí. A primeira: limitar a máquina do ajudante para economizar custa caro. Com um núcleo por sidecar, a carga que o sistema aguentava em HTTP/1.1 caiu de cerca de 2.000 para 600 pedidos por segundo [@song2026, p. 9]. A segunda: somar atrasos médios, como fez o programa do caminho, serve para descartar o que é impossível, e não para prometer o que a cliente vai sentir. Como a cauda se acumula em um caminho longo é assunto de [aula:cauda].

O estudo mostra também o quanto o campo ainda se move: uma linha alterada no Envoy baixou a latência mediana entre 12,5% e 21% [@song2026, p. 10]. Uma medida de 2026 pode não valer em 2027.

## O certificado que troca sozinho, e a ordem em que troca
Uma promessa forte da malha é cuidar dos certificados: emitir, distribuir e renovar sem ninguém lembrar. Guilherme Silva Cardoso, na dissertação de mestrado defendida na Universidade Federal de São Carlos em 2026, testou o que essa automação precisa ter. Ele não usou uma malha. Construiu um sistema próprio e comparou quatro jeitos de trocar certificados em dez serviços, com 212.204 pedidos, 252 trocas e 27 falhas provocadas.

O resultado contraria a ideia de que automatizar resolve. O jeito que emite o certificado novo **antes** de revogar o antigo nunca deixou um serviço sem credencial. Os que revogam antes deixaram o serviço descoberto em toda troca, inclusive os automáticos [@cardoso2026, p. 115].

```svg alt="Duas linhas de tempo. Na primeira, o certificado antigo acaba antes de o novo começar, e há um vazio. Na segunda, os dois valem juntos por um trecho" legenda="O tempo corre para a direita. No alto, há um momento sem certificado válido. Embaixo, os dois se sobrepõem. As duas trocas podem ser automáticas."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">revoga e depois emite</text><rect x="20" y="42" width="130" height="26" rx="5" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="85" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">antigo</text><rect x="230" y="74" width="140" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="300" y="92" font-size="15" text-anchor="middle" fill="#c084fc">novo</text><path d="M150 71H230" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="6 5"/><text x="190" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">vazio</text><text x="20" y="152" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">emite e depois revoga</text><rect x="20" y="164" width="230" height="26" rx="5" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="135" y="182" font-size="15" text-anchor="middle" fill="#6aaeff">antigo</text><rect x="170" y="196" width="200" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="270" y="214" font-size="15" text-anchor="middle" fill="#c084fc">novo</text><path d="M170 193H250" stroke="#34d399" stroke-width="4"/><text x="312" y="182" font-size="15" text-anchor="middle" fill="#34d399">os dois valem</text><path d="M20 238H366" stroke="#a9b7c6" stroke-width="2"/><path d="M376 238l-12 -7v14z" fill="#a9b7c6"/><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 238H366"/></circle></svg>
```

E há uma lição sobre medir. A taxa de sucesso das trocas deu 100% para os quatro jeitos. Quem olhasse só esse painel não veria diferença nenhuma [@cardoso2026, resumo]. É um laboratório, com uma instância por serviço e um autor que avalia a própria ferramenta, e ele diz isso. A pergunta para o seu fornecedor de malha sai pronta: **na renovação, o que acontece primeiro, e o que acontece se o emissor cair no meio?**

## O que o regulador brasileiro pede, e o que ele não pede
O Banco Alameda ouviu que "o Banco Central exige service mesh". Vale abrir a norma. A Resolução CMN nº 4.893, com a redação dada pela nº 5.274, de dezembro de 2025, lista o que a política de segurança cibernética deve abranger no mínimo. Estão ali autenticação, mecanismos de criptografia, rastreabilidade, controles de acesso, proteção da rede e gestão de certificados digitais [@cmn4893, art. 3º, § 2º]. As instituições tiveram até 1º de março de 2026 para se adequar [@cmn5274, art. 2º].

A norma não cita malha, sidecar nem produto algum. Ela pede resultados. Compare:

| O que a norma pede | Como a malha ajuda | O que ela não resolve |
|---|---|---|
| Autenticação e criptografia | mTLS com a mesma regra para todos | Conversa com quem está fora dela |
| Gestão de certificados, com controle de acesso às chaves privadas [@cmn5274, art. 1º] | Emite e renova | Certificados do Pix, de assinatura e de parceiros |
| Rastreabilidade de ponta a ponta das transações, com trilha de auditoria | Registra quem chamou quem | O número da transação e o que ela fez |
| Segmentação da rede, com cuidado especial com a produção | Regra por identidade de serviço | A separação física e lógica dos ambientes Pix e STR |

A malha pode ser um dos jeitos de cumprir as linhas. A biblioteca também pode, com prova. O erro é apresentar a ferramenta como exigência: quem aprova deixa de comparar alternativas. Leia a norma com quem responde por conformidade. Esta aula não é parecer jurídico.

## O que fica fora da malha em um banco
O desenho da apresentação mostra todos os serviços dentro de um círculo. Um banco de verdade tem muita conversa fora dele. Faça a lista antes de escrever "toda a comunicação será cifrada pela malha":

| Quem conversa | Por que costuma ficar fora | O que fazer |
|---|---|---|
| Banco de dados | O ajudante pode não entender o protocolo dele, ou atrapalhar | Cifra do próprio banco de dados, com a regra escrita em outro lugar |
| Mainframe e máquinas virtuais | A malha nasceu para contêineres. No Istio, o modo sidecar aceita máquina virtual, e o ambient ainda não [@istiomodos] | Um ponto de entrada cifrado, tratado como fronteira |
| Parceiros e reguladores | Eles têm os certificados e as regras deles | Gateway |
| Tarefas da noite | Nascem, trabalham e morrem. O sidecar vive mais do que elas, e a documentação avisa que isso complica [@istiomodos] | Teste uma antes de ligar para todas |
| Mensagens em fila | A malha protege o trajeto até a fila, e não o que fica guardado nela | Cifra e permissão na própria fila |

A cure.fit passou pela primeira linha. Com o desvio ligado para todo o tráfego, as conexões do ajudante com um dos bancos de dados deram problema, enquanto outros dois funcionaram bem. A equipe deixou os bancos de fora enquanto testava uma versão mais nova [@curefit2020].

O resultado da lista é uma porcentagem: de cada cem conversas que tratam dado de cliente, quantas a malha alcança? Se forem 40, a malha resolve 40, e as outras 60 continuam precisando de solução. Às vezes a solução das 60 serve para as 40 também, e a malha deixa de ser necessária. É a pergunta mais barata desta página, e quase nunca está na proposta.

## Entrar em fatias, com uma prova em cada degrau
Se a conta e as três perguntas deram "sim", a entrada pode ser feita de um jeito que preserva a volta. A sequência é da aula, montada com os casos desta página:

| Degrau | O que se liga | Prova para subir | Como voltar |
|---|---|---|---|
| 1. Medir | Nada. Anote atraso, erro e máquina de hoje | Duas semanas de números, com a cauda | Não há o que desfazer |
| 2. Um par | Dois serviços que podem parar, só identidade e cifra | Atraso no percentil 99 dentro da folga; o ajudante some e o serviço sobrevive? | Tirar os dois |
| 3. Ponte | Um grupo inteiro, em modo permissivo | A lista de quem ainda chama sem certificado chega a zero | Desligar no grupo |
| 4. Exigir | Modo estrito no grupo | Chamada sem certificado é **recusada**, em teste repetido toda semana | Voltar ao permissivo, com prazo |
| 5. Recursos de L7 | Um por vez, com pedido escrito | O problema que motivou o pedido diminuiu | Desligar aquele recurso |

O degrau 3 tem uma armadilha: ele funciona. Nada quebra, o painel fica verde, e a ponte vira moradia. Ponha uma data no degrau 3 antes de subir nele.

O degrau 2 traz a pergunta que quase nunca é testada: o que acontece com o serviço quando o ajudante cai? No sidecar, a resposta costuma ser "o serviço some junto", porque toda a rede dele passa por ali. Descubra isso em um serviço que pode parar.

## Véspera do modo estrito: três pedidos para ficar de fora
O degrau 4 é o primeiro que diz não a alguém. Até ali, um time atrasado atrapalhava a si mesmo. Na data do modo estrito, quem não entrou deixa de ser atendido. A concessionária de rodovias, as pessoas e os números desta cena são fictícios.

Firmina coordena a plataforma. O modo estrito liga na segunda-feira, 15 de junho, e a auditoria vem no dia 30. Dos 29 serviços, 26 estão prontos. Na quinta à tarde, chegam três pedidos:

1. **Cabines de pedágio, de Genésio.** "Com o ajudante, o percentil 99 foi de 38 para 46 milissegundos. O limite da cancela é 50. No feriado do dia 19 passa o triplo de carros."
2. **Balanças de caminhões, de um fornecedor.** "O equipamento é nosso, e não aceitamos ajudante. O contrato vai até dezembro."
3. **Repasse da noite, de Deolinda.** "Não deu tempo."

Antes de seguir, decida os três. Quem fica de fora, até quando, e o que você responde a quem ficou acordado para cumprir a data?

### O pedido que parecia o pior
O terceiro irrita Firmina. É o mais curto e vem da equipe que já tinha faltado a duas reuniões. Ela procura o histórico para responder com firmeza e acha uma mensagem de Deolinda, de 22 de janeiro: "a nossa tarefa nasce, trabalha 20 minutos e morre. O ajudante continua vivo, e a tarefa nunca termina. O que fazemos?". Ninguém respondeu. Em 15 de junho terão passado 144 dias.

A equipe de Deolinda parou no único problema que não podia resolver sozinha. Perguntar de novo, para ela, era lembrar a plataforma de que a plataforma tinha falhado. "Não deu tempo" foi o jeito educado de não dizer isso.

Firmina também tem um motivo para querer dizer não. Em janeiro, o diretor prometeu 100% ao conselho. E há Clóvis, que cancelou uma semana de folga da equipe para entrar em maio. Se três ficam de fora sem custo, ele terá feito papel de bobo.

### Três respostas diferentes, pelo mesmo critério
Ela escreve o critério antes dos nomes: toda exceção tem motivo que dê para testar, proteção no lugar da cifra, dono e data de fim.

| Pedido | Resposta | Quem paga |
|---|---|---|
| Cabines | Fora até 13 de julho; medida de atraso toda semana | Genésio, com as medidas e um ponto de entrada cifrado |
| Balanças | Fora até dezembro, atrás de um ponto de entrada cifrado; exigência no contrato novo | O fornecedor, e quem negocia com ele |
| Repasse | Fora até 13 de julho; uma pessoa da plataforma trabalha lá por duas semanas | Firmina |

O custo é público. O conselho recebe 26 de 29, e não 100%. A auditoria verá três linhas abertas, com dono. A plataforma perde uma pessoa por duas semanas, justo no mês da auditoria.

### O que se sabe sobre obrigar
Susan Brown e colegas estudaram, em um banco, a aceitação de uma tecnologia de uso obrigatório. As relações que explicam a adoção voluntária não se repetiram do mesmo jeito [@brown2002]. É um alerta para quem planeja a entrada na malha como se os times fossem clientes que escolhem.

Audrey Korsgaard, David Schweiger e Harry Sapienza fizeram um experimento com equipes de gestão que já trabalhavam juntas. Quando a contribuição das pessoas era considerada e influía na decisão, elas viam o processo como mais justo, e com isso cresciam o compromisso e a confiança em quem liderava [@korsgaard1995]. Lemos os resumos dos dois. Nenhum trata de data já marcada. A inferência da aula é estreita: a pergunta de janeiro ainda podia influir, e a de junho, quase nada.

::: exercicio Responda a quem cumpriu
Clóvis escreve: "cancelei folga para cumprir a data. Da próxima vez, também vou pedir exceção". Responda em até cinco frases.
:::
::: solucao
Uma versão: "Você tem razão em cobrar, e a sua equipe pagou por uma data que eu mantive para uns e movi para outros. As três exceções estão escritas, com motivo, proteção e data; a do repasse existe porque eu deixei uma pergunta sem resposta desde janeiro. Se a sua equipe tivesse caído em um desses casos, teria recebido o mesmo. A folga perdida eu não consigo devolver sozinha: levei o pedido de compensação à diretoria e trago a resposta na quarta. Na próxima data, a lista de dúvidas abertas sai toda sexta, com o meu nome nas que dependem de mim."

**Correção, de 0 a 5.** Reconhece o custo sem discuti-lo (1). Explica o critério, e não casos particulares de colegas (1). Assume a parte da plataforma (1). Não promete o que depende de outra pessoa (1). Muda algo no processo seguinte (1). Zero para "agradecemos o seu comprometimento" e nada mais.
:::

**Um degrau acima.** Uma principal lê as exceções como um mapa do que a plataforma ainda não atende: tarefa curta, folga pequena, equipamento alheio. Cada uma vira uma linha do plano. Ariovaldo, o diretor, pode olhar para a frase de janeiro. Ele anunciou 100% antes de perguntar a 29 times o que os impediria. Dali em diante, cada dúvida honesta virava atraso, e a de Deolinda ficou quieta por quase cinco meses.

## Cinco provas que valem mais do que o painel
Um painel mostra o que a malha **acha** que faz. Estas perguntas pedem um teste:

1. **Um programa sem certificado consegue falar com o serviço?** Tente de dentro da rede.
2. **O serviço A, que não deveria chamar o C, consegue?** Tente com a identidade de A.
3. **O que o serviço C responde quando a pessoa certa pede a conta errada?** Essa recusa tem de vir do serviço, com a malha ligada ou não.
4. **Quantos pedidos chegam ao último serviço quando ele falha?** Conte, e compare com o clique que deu origem.
5. **Se o plano de controle ficar fora por uma hora, o que para?** Novas cópias sobem? Certificados vencem?

Guarde a data e o resultado de cada uma. Juntas, respondem melhor a um questionário de segurança do que o nome do produto. Transformar as três primeiras em verificação automática é assunto de [aula:cincofitness].

# quebre
## Um banco parou porque a peça comum não entendeu uma resposta vazia
Em 27 de outubro de 2017, os pagamentos do Monzo, banco digital britânico, falharam por cerca de uma hora e meia. A chefia de engenharia publicou o relato três dias depois, no fórum da própria comunidade [@monzo2017]. Ele merece leitura inteira de quem pensa em pôr uma malha em um banco.

A arquitetura: centenas de microsserviços sobre o Kubernetes, o sistema que inicia e supervisiona as cópias, e o Linkerd encaminhando todas as chamadas entre eles. Acompanhe a sequência:

| Hora | O que aconteceu |
|---|---|
| Duas semanas antes | O banco de dados interno do Kubernetes é atualizado e ampliado, sem parada |
| Um dia antes | Um time zera as cópias de um serviço novo, por precaução. O nome dele continua registrado |
| 14h10 | Uma publicação comum. As chamadas ao serviço começam a falhar |
| 14h12 | A mudança é desfeita. O erro continua |
| 14h26 | A equipe decide reiniciar todas as centenas de cópias do Linkerd |
| 15h13 | Todas reiniciadas. **Nenhum serviço recebe tráfego.** A falha parcial vira total |
| 15h31 | Alguém apaga o registro do serviço sem cópias. Tudo volta |

A causa tinha duas partes. Um defeito fez o Linkerd deixar de receber os endereços novos. E a versão em uso não sabia ler um serviço **vazio**. Enquanto os ajudantes não reiniciavam, a segunda parte dormia. O reinício acordou todos ao mesmo tempo, no mesmo erro. O relato chama o reinício de decisão infeliz, que piorou o alcance.

Repare no que cada peça fez. O serviço zerado estava quieto. A publicação das 14h10 era inocente. Desfazer, o remédio de sempre, não funcionou, porque o defeito não estava no que foi publicado. **A malha transformou um registro vazio, de um serviço que ninguém usava, em uma parada de todos os outros.**

O que levar, em ordem de custo:
1. Reinicie uma fração dos ajudantes e espere. Nunca a frota inteira.
2. Teste a combinação de versões que está em produção, e não cada peça sozinha.
3. Pergunte o que o ajudante faz quando perde o contato com quem manda nele. Continuar com a última regra boa costuma ser melhor do que parar.
4. Tenha um caminho que não passa pela malha para o que não pode parar. O Monzo tinha processos de reserva, e no começo do incidente a maioria dos clientes ainda conseguia usar o cartão.

O problema geral de falhas em que parte do sistema segue viva está em [aula:falhaparcial].

## Mil pedidos cancelados por uma linha herdada
A cure.fit, empresa de exercício e alimentação, contou em 2020 como adotou o Istio em mais de cem serviços [@curefit2020]. O relato é a favor da malha, e por isso as falhas que conta valem mais.

Alguém mudou uma linha para testar em homologação. O arquivo de base era compartilhado entre os ambientes, e vários serviços de produção herdaram a mudança na publicação seguinte. As chamadas passaram a dar a volta pela porta de entrada. Com isso, deixou de valer o prazo que o time tinha configurado, e entrou o padrão do ajudante, 15 segundos. Um serviço que precisava de mais tempo começou a estourar o prazo sem parar, por quase uma hora. Mais de mil pedidos de refeição, em seis cozinhas, foram cancelados para aliviar a carga.

Ninguém errou o código. **Um padrão que ninguém escolheu passou a valer porque uma configuração escolhida deixou de ser lida.** A defesa é listar os padrões da malha antes de ligá-la: prazo, repetição, modo da cifra, tamanho da fila. Para cada um, escreva se foi aceito ou trocado, e por quem.

O relato traz mais dois números sinceros. A visibilidade que motivou a adoção só chegou nove meses depois do começo do trabalho. E a conclusão é positiva: o time diz que ficou contente por ter adotado, apesar da curva. Os dois fatos cabem na mesma decisão. Quem promete retorno no primeiro trimestre está prometendo o que essa empresa não teve.

## Quando o cardápio é maior do que a fome
O NAV, órgão de trabalho e previdência da Noruega, entrou no Istio em 2018. Usava quase só mTLS e regras de autorização. Em 2021, trocou de malha. O motivo publicado é a complexidade de recursos que não usava e que atrapalhavam na hora de configurar, manter e procurar defeitos [@nais2021]. A migração levou algumas horas, serviço por serviço, em grupos que conversavam entre si. Depois veio a limpeza das sobras em muitos lugares.

A lição não é que uma marca seja melhor. É uma medida: **liste os recursos da malha que você vai usar no primeiro ano, e conte quantos vêm juntos.** Cada recurso ligado sem uso é configuração para errar e porta para defender. E repare que o NAV conseguiu sair. Usar pouco também foi o que tornou a saída barata.

O caso oposto também existe, e em casa. Jacyana Suassuna Nunes, em dissertação defendida na Universidade Federal do Rio Grande do Norte, instalou o Istio em um ambiente de testes do SigSaúde, sistema de prontuário das clínicas-escola da universidade. A maioria dos oito requisitos de observabilidade foi atendida sem mudar uma linha dos serviços. O sistema tinha então dois módulos prontos. A própria autora escreve que faltava estudar eficiência e desempenho antes de considerar a solução viável em produção [@nunes2019, p. 129-130]. É a ordem certa: um requisito escrito antes, um piloto pequeno e uma conclusão do tamanho da prova. Pela conta desta aula, dois módulos dificilmente pagariam a operação. O valor estava em aprender.

## Quem muda a regra muda todas as conversas
A malha dá a uma pessoa, com um arquivo, o poder de alterar todas as chamadas da empresa. Foi para isso que ela foi comprada. O mesmo poder serve ao erro.

A Alibaba descreve o tamanho do movimento por baixo. Como qualquer serviço pode querer falar com qualquer outro, a prática comum é mandar a configuração inteira a todos os ajudantes. Com $N$ cópias, cada uma guarda regra sobre as $N$, e uma atualização completa move algo da ordem de $N^2$. Nos conjuntos com 1.500 a 3.000 cópias, a configuração mudava de 40 a 70 vezes **por minuto** [@song2024, p. 862]. A maior parte dessas mudanças não vem de uma pessoa: são cópias que nascem e morrem. A mudança humana viaja no meio delas, pelo mesmo caminho.

Trate a regra da malha como um programa que roda em todos os lugares ao mesmo tempo:
1. **Tem dono e revisão.** Duas pessoas olham a mudança que atinge mais de um serviço. Quem pede acesso não é quem aprova.
2. **Entra aos poucos.** Um grupo de serviços, depois outro, com tempo de espera entre eles. Os ambientes não dividem o arquivo de base: foi isso que pegou a cure.fit.
3. **É testada pelo efeito.** Uma chamada que devia ser recusada é tentada, e a recusa é conferida.
4. **Volta em um comando**, e alguém já treinou a volta.
5. **Tem trilha.** Quem mudou, quando e por qual pedido.

O quinto item costuma ser o que convence a auditoria. O segundo é o que evita a madrugada.

## A malha some, muda de dono ou muda de regra
Quem escolhe uma peça por onde passa tudo deveria olhar também para o futuro dela. Quatro fatos públicos, em três anos:

| Quando | O que mudou | Quem precisou agir |
|---|---|---|
| Outubro de 2023 | A CNCF arquivou a SMI, criada para ser a interface comum entre malhas [@smi2023] | Quem apostou nela para trocar de produto sem reescrever regras |
| Fevereiro de 2024 | O projeto Linkerd deixou de publicar versões estáveis abertas. A empresa que o mantém passou a oferecê-las, sem cobrança para firmas com menos de 50 pessoas [@buoyant2024] | Quem usava a versão estável e tinha 50 pessoas ou mais |
| Setembro de 2024 | A AWS anunciou o fim do App Mesh, fechou a entrada a clientes novos e deu dois anos [@aws2024] | Quem tinha escolhido a malha gerenciada para não operar nada |
| 30 de setembro de 2026 | Data final do App Mesh [@aws2024] | Quem adiou |

O terceiro fato mexe com a primeira passada, que citou um serviço gerenciado como algo que reabre a decisão. Continua sendo verdade: ele reduz as horas fixas. E acrescenta um risco que a conta de horas não mostra. O substituto indicado pela AWS para uma parte dos clientes não oferecia, na época do anúncio, o mTLS entre os dois lados [@aws2024]. Para o Banco Alameda, seria trocar a malha **e** perder a exigência que a justificou.

O Linkerd continua com código aberto, e quem mantém o projeto explicou o motivo com franqueza: empresas bilionárias usavam as versões estáveis sem contribuir [@buoyant2024]. A mudança é legítima. O ponto para quem decide é outro: **"é aberto" não quer dizer "alguém vai empacotar e corrigir para mim de graça para sempre".** O tema da dependência está em [aula:lockin].

Para medir a saída, pergunte quantas regras só existem na linguagem da malha. Cada uma terá de ser reescrita.

## Os testes de velocidade não concordam, e cada um tem um motivo
Compare o que cada fonte diz do modo sem sidecar:

| Fonte | O que mediu | Resultado |
|---|---|---|
| Istio, documentação | Os próprios modos | 0,63 a 0,88 ms no sidecar; 0,16 a 0,20 no ambient; 0,40 a 0,50 no ajudante de L7 [@istiomodos] |
| Bremler-Barr e colegas, 2024 | mTLS, sem ajudante de L7 no ambient | O ambient ganha com folga: 8% contra 166% [@bremler2024, p. 2] |
| Embaixador do Linkerd, 2025 | Ambient **com** L7 | O Linkerd, com sidecar, fica 11,2 ms à frente do ambient no percentil 99 [@taskai2025] |
| Song e colegas, 2026 | Ajudante de L7 por pod, por máquina e por conjunto | Centralizar não baixou a latência; com um só, piorou [@song2026, p. 9-10] |
| Alibaba, 2024 | Sistema próprio, remoto | Vazão 12,3 vezes a do Istio e 2,3 a do ambient [@song2024, p. 861] |

Três deles vêm de quem faz ou divulga um dos produtos. Os dois que se comparam com um concorrente ganham dele. Isso não os torna falsos. Torna obrigatório ler **o que foi ligado** em cada teste.

A contradição maior se desfaz com essa leitura. O ambient é muito mais leve quando faz só L4. Com L7, a vantagem diminui ou some. E a Alibaba relata que entre 80% e 95% dos clientes dela configuram regras de L7 [@song2024, p. 863]. O número de 8%, portanto, descreve um uso que, naquela clientela, é minoria. Se você precisa só de cifra e identidade, ele é o seu número. Se vai rotear por endereço, não é.

Uma dissertação de mestrado da Unicamp, de Arthur de Jesus Simas, mostra que ainda há o que ganhar na camada de baixo: um atalho no sistema operacional reduziu em 42% a latência entre serviços na mesma máquina. O uso de processador variou de 29,2% a mais a 23,2% a menos [@simas2025]. Lemos o resumo. A melhora em uma medida veio com resultado misto em outra, como quase sempre.

## Por que a malha entra sem que ninguém precise dela
Jonas Fritzsch e colegas perguntaram a 591 profissionais de software sobre tecnologias em alta. Entre quem contrata, 60% disseram que as tendências influenciam as vagas. Entre quem programa, 82% acreditavam que usar tecnologia em alta os torna mais atraentes para o mercado [@fritzsch2021]. Ninguém ali age de má-fé. Uma pessoa que aprende uma malha no trabalho melhora a própria carreira, e a empresa paga o plantão.

Eric Abrahamson descreveu em 1996 o outro lado do balcão. Consultorias, gurus, imprensa e escolas disputam quem aponta primeiro o que é avanço em gestão. Quem fica para trás perde lugar [@abrahamson1996]. Lemos o resumo, e a transposição para tecnologia é da aula. Ela explica por que o material sobre malha é abundante no lado do "como" e escasso no lado do "será".

A defesa não é proibir. É dar outro caminho ao desejo legítimo de aprender: um laboratório com data de término, em um serviço que pode parar. E é pedir que a proposta traga escrita a frase "não precisamos disso se...".

## Quem fica com o plantão
A malha tira trabalho de muitos times e o entrega a um. No modelo da primeira passada, são 80 horas fixas de um time com 160. Metade. O resto da plataforma, que atende os mesmos times, passa a esperar mais. Três perguntas que a planilha não faz:
- Quem atende de madrugada, e essa pessoa aceitou?
- Quantas pessoas sabem ler a configuração? Se a resposta é uma, a malha tem um ponto único de falha com nome e férias.
- Os times de produto conseguem ver por que a chamada deles falhou, ou precisam abrir um pedido?

A pesquisa da CNCF com 253 pessoas perguntou o que mais atrapalhava, fora da técnica. A primeira resposta foi falta de gente com experiência, 47% [@cncf2022, p. 5]. O limite costuma ser esse, e aparece depois da compra.

## Quando não adotar
- Você tem poucos serviços e uma linguagem. A biblioteca atende.
- A necessidade é saber se a **pessoa** pode ver a conta. Isso é do serviço.
- O problema é um serviço lento. A malha mede e não acelera.
- Falta medição básica. Comece por ela, que a malha não é o único caminho.
- Ninguém aceita o plantão, ou só uma pessoa sabe operar.
- A exigência cabe em uma parte. Ponha a malha em um grupo de serviços, e deixe os outros em paz.

# agora
## Exercícios
::: exercicio 1. Da malha, do gateway ou do serviço?
Diga quem deveria cuidar de cada item, e por quê: (a) recusar um aplicativo parceiro que passou de mil pedidos por minuto; (b) impedir que o serviço de propaganda chame o de saldo; (c) impedir que a Joana veja o saldo do Caio; (d) cifrar a conversa entre pagamentos e limites; (e) não cobrar duas vezes quando a rede falha no meio de uma cobrança.
:::
::: solucao
**(a)** O gateway. O pedido vem de fora, e a regra é por parceiro. **(b)** A malha, por identidade de serviço. **(c)** O serviço de saldo. A malha sabe que quem chama é `aplicativo`, e não que a pessoa é a Joana. Alguns produtos leem o crachá da pessoa, mas a relação entre pessoa e conta está no banco do serviço. **(d)** A malha ou a biblioteca. **(e)** O serviço de cobrança, reconhecendo o pedido repetido. A malha pode piorar: se ela tenta de novo sem saber, cria a segunda cobrança. O erro comum é responder "malha" em (c), porque ela tem uma tela chamada "autorização".
:::

::: exercicio 2. Ache a virada
Uma empresa tem 2 linguagens e 3 cópias por serviço. A biblioteca custa 1,5 hora por serviço e 10 por linguagem. A malha custa 60 horas fixas e 0,3 por serviço. O ajudante custa 0,2 hora por cópia. (a) A partir de quantos serviços a malha custa menos? (b) E se o ajudante custar 0,45 hora? (c) Qual é o maior preço de ajudante com o qual a malha ainda pode compensar?
:::
::: solucao
**(a)** $d = 1{,}5 - 0{,}3 - 3 \times 0{,}2 = 0{,}6$ e $D = 60 - 20 = 40$. A malha compensa quando $S > 40 / 0{,}6 \approx 66{,}7$, isto é, com 67 serviços. **(b)** $d = 1{,}2 - 1{,}35 = -0{,}15$, e $D$ é positivo: nunca. **(c)** É preciso $d > 0$, então $1{,}2 - 3a > 0$ e $a < 0{,}4$ hora. Perto desse valor, a virada vai para um número de serviços que a empresa não terá. O limite útil é menor do que o limite da conta.
:::

::: exercicio 3. Leia um teste de velocidade
Um fornecedor mostra: "nossa malha sem sidecar acrescenta 8% de latência; a concorrente, 166%". Escreva quatro perguntas antes de usar o número, e diga que resposta mudaria a sua leitura.
:::
::: solucao
**O que estava ligado?** Se só cifra e identidade, o número não vale para quem vai rotear por endereço. **Que percentil e que carga?** Uma média em carga baixa esconde a fila. **O que é a base de 100%?** No estudo, o serviço demorava 200 ms por projeto. Um acréscimo percentual sobre um serviço lento parece pequeno; sobre um de 5 ms, o mesmo tempo assusta. **Quem mediu e em que máquina?** Fornecedor não invalida, e pede repetição. A melhor quinta pergunta: "posso rodar o teste de vocês com os meus dois serviços?". Se a resposta for não, use o número só para descartar o impossível.
:::

::: exercicio 4. Conte as repetições
O aplicativo tenta 2 vezes. O gateway tenta 2. A malha faz 3 envios em cada um dos 2 saltos internos. O último serviço está fora. (a) Quantos pedidos ele recebe por clique? (b) Você só pode mudar uma camada. Qual, e quanto fica?
:::
::: solucao
**(a)** $2 \times 2 \times 3 \times 3 = 36$. **(b)** Desligar a repetição da malha leva a $2 \times 2 = 4$. Desligar a do aplicativo leva a 18, e a do gateway também. A malha é a que mais multiplica, porque age em cada salto. Há um argumento contra: a repetição da malha é a mais rápida e a mais perto da falha passageira. Uma alternativa defensável é mantê-la **só no último salto**, só para operações que podem ser repetidas, e desligar as outras. O número cai para 3 se aplicativo e gateway pararem de tentar, o que muda duas camadas, e a pergunta permitia uma.
:::

::: exercicio 5. O valor de não decidir hoje
O Banco Alameda tem 25 serviços. O time acha que há 40% de chance de ter 60 em dois anos, e 60% de continuar perto de 25. Use as contas de horas da primeira passada, com 3 linguagens nos dois cenários, sem máquina. Trocar de biblioteca para malha depois custa 200 horas a mais do que começar com ela. Compare, por mês e ao longo de 24 meses, adotar agora e esperar. Suponha que o crescimento, se vier, acontece no mês 12.
:::
::: solucao
Com 25 serviços, a biblioteca custa $50 + 36 = 86$ e a malha, $80 + 10 = 90$. Com 60, a biblioteca custa $120 + 36 = 156$ e a malha, 104.

**Adotar agora:** 12 meses a 90 são 1.080. Depois, 40% de chance de 12 meses a 104 (1.248) e 60% de 12 meses a 90 (1.080). Total esperado: $1.080 + 0{,}4 \times 1.248 + 0{,}6 \times 1.080 = 2.227{,}2$ horas.

**Esperar e trocar se crescer:** 12 meses a 86 são 1.032. Depois, 40% de $1.248 + 200 = 1.448$ e 60% de 1.032. Total: $1.032 + 579{,}2 + 619{,}2 = 2.230{,}4$ horas.

É empate: três horas em dois anos. A conta não decide, e isso é informação. Com a máquina na conta, esperar ganha com folga. O que pesa então é o que ficou fora: se a troca futura atropelar uma exigência do regulador, adote antes; se o time ainda não tem quem opere, espere. Quem respondeu "a malha, porque vamos crescer" não fez a conta. O tema de pagar para manter a escolha aberta está em [aula:opcoes].
:::

## A decisão do Banco Alameda, reescrita
A primeira passada terminou com uma escolha: biblioteca agora, e revisão com 30 serviços. Depois de tudo o que veio aqui, o registro ganha linhas. Este é um modelo preenchido, com os números fictícios do caso. Como escrever um registro completo está em [aula:adrmodelo].

| Campo | Texto |
|---|---|
| Exigência | Conversa entre serviços cifrada e com identidade dos dois lados. Origem: política interna, apoiada no artigo 3º da Resolução CMN nº 4.893 |
| Alcance | 22 dos 25 serviços. Ficam fora o produto comprado e dois serviços de máquina virtual, cada um com solução própria e data |
| Decisão | Biblioteca por linguagem, com verificação de versão na esteira |
| Conta | 86 horas contra 90 por mês, sem máquina. Com ajudante a 40, a virada passa de 28 para 166 serviços |
| Palpite mais frágil | As 2 horas por serviço. Medir no próximo trimestre |
| Recusadas | Malha: a hora não compensa e só uma pessoa saberia operar. Rede interna sem cifra: descumpre a exigência |
| Prova | Todo mês, uma chamada sem certificado a cada serviço. A recusa fica guardada |
| O que reabre | Qualquer um: mais de 3 serviços que ninguém pode alterar; uma quarta linguagem; horas medidas acima de 3 por serviço; a plataforma passar a oferecer malha com plantão incluído |
| Quem responde | O time de plataforma, com nome, e a data da próxima leitura |

Compare com a versão da primeira passada. O número 30 deixou de ser o único gatilho, porque ele depende de um preço de máquina que ninguém tinha escrito. E apareceu um gatilho melhor: **serviços que ninguém pode alterar**. Neles a biblioteca não tem como entrar, e a conta de horas perde o sentido. Se o produto comprado virar cinco produtos comprados, a malha volta à mesa com um argumento que não é moda.

## Um caso de qualificação
::: exercicio 6. A seguradora que já comprou
A Horizonte, seguradora fictícia, tem 48 serviços em 4 linguagens, com 3 cópias cada. A diretoria de segurança aprovou uma malha há oito meses. Os fatos de hoje:
- 31 serviços estão na malha, todos em modo permissivo; o painel mostra 100% de mTLS **entre os que estão nela**;
- 9 serviços são um produto comprado, sem acesso ao código, fora da malha, e guardam dados de saúde de segurados;
- 8 serviços saíram da malha depois que o percentil 99 de uma tela passou de 180 para 310 ms;
- o time de plataforma tem 5 pessoas; uma sabe ler a configuração, e pediu demissão;
- a versão em uso sai de suporte em 7 semanas;
- a auditoria chega em 4 meses e pediu "evidência de cifra entre serviços que tratam dados sensíveis";
- o fornecedor oferece um contrato gerenciado por 24 meses.

Recomende o que fazer em 4 meses. Diga o que você não sabe, e o que faria mudar de ideia.
:::
::: solucao
Não há resposta única. Esta é defensável.

**O que o painel esconde.** "100% entre os que estão nela" deixa de fora 17 dos 48. Entre os 17 estão os que mais importam para a auditoria. E permissivo quer dizer que os 31 ainda aceitam conversa aberta. A situação real é: nenhum serviço **exige** cifra.

**Primeira semana: a pessoa.** O conhecimento sai antes da versão. Negocie um período de passagem, com duas pessoas escrevendo o que ela sabe e repetindo as tarefas na frente dela. Sem isso, os outros planos são fantasia.

**Até a semana 6: a versão.** Atualize por fatias, com o caminho de volta testado. Não some mudança de modo à mudança de versão.

**Semanas 4 a 12: os 9 comprados.** São o caso em que a malha ganha da biblioteca: ninguém pode mexer no código. São também o maior risco. Comece por um deles que não atenda gente em tempo real. Se o produto não funcionar com o ajudante, cifre em um ponto logo à frente dele e escreva que o último trecho continua aberto.

**Semanas 8 a 14: exigir.** Modo estrito primeiro nos serviços que tratam dado sensível, com teste de recusa guardado. Doze serviços exigindo valem mais para a auditoria do que 31 aceitando.

**Os 8 que saíram.** Antes de insistir, descubra o que estava ligado. Um salto de 130 ms não combina com o custo de repassar pedidos, que se mede em décimos. Combina com fila. As suspeitas são máquina limitada, L7 sem necessidade ou muitas chamadas em sequência. Se só precisam de cifra, um modo de L4 pode atender. Eles podem ficar fora se não tratam dado sensível, com a exceção escrita e datada.

**O contrato gerenciado.** Ajuda na falta de gente. Assine só depois de responder: o produto comprado entra? Como se sai em 24 meses? O que acontece se o serviço for encerrado? Um contrato não resolve a semana 1.

**O que eu não sei.** Se os 9 aceitam um ajudante; o que "evidência" quer dizer para esta auditoria; por que a tela ficou lenta; quantas regras só existem na linguagem da malha.

**O que mudaria a recomendação.** A auditoria aceitar cifra feita de outro jeito nos 9 e adiar o resto. A causa da lentidão ser a própria malha, sem conserto. Ninguém aceitar o plantão. Nesse caso, reduzir a malha aos serviços sensíveis é melhor do que mantê-la inteira e sem dono.

**Critérios de correção.** Percebe que permissivo não é exigência (2 pontos). Percebe o denominador do painel (1). Trata a saída da pessoa como o primeiro risco (2). Separa a troca de versão da troca de modo (1). Prioriza por dado sensível, e não por quantidade (2). Investiga os 310 ms antes de concluir (1). Diz o que não sabe (1). Quem recomenda desligar a malha pode tirar nota alta, se mostrar como a auditoria será atendida em 4 meses.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Entre os recursos que uma malha oferece, quantos uma empresa usa um ano depois, e quantos estavam no pedido original?

**Por que vale.** O NAV conta que usava quase nada do que tinha. É um relato. Não encontramos nesta busca um estudo que compare pedido e uso em várias empresas.

**Método.** Estudo de casos com quatro a seis empresas. Em cada uma, obtenha o documento que aprovou a malha e liste os motivos. Leia a configuração em uso e liste os recursos ligados. Classifique cada um: pedido e usado, pedido e não usado, usado sem ter sido pedido, ligado sem uso. Entreviste quem aprovou e quem opera, separadamente.

**Dado.** Documento de decisão, arquivos de configuração, duas entrevistas por empresa.

**Ameaças.** Empresas que aceitam participar tendem a estar satisfeitas. "Uso" é difícil de definir: uma regra pode estar ligada e nunca ser acionada, e ainda assim valer. O documento original pode ter sido escrito para convencer. Quem opera tem interesse em defender ou em abandonar a ferramenta. Relate os dois lados.

# lembrar
## O que está firme e o que é aposta
**Demonstrado nesta aula.** Se cada serviço novo não economiza, a malha nunca se paga por horas, em nenhum tamanho. Camadas que repetem multiplicam, e não somam.

**Medido por outras pessoas, com alcance limitado.** Entender o pedido custa muito mais do que cifrá-lo [@bremler2024; @zhu2023]. A espera na fila do ajudante pesa mais na cauda do que na média [@song2026]. Quase metade das perguntas públicas sobre malha é sobre erro [@chen2023]. Muitos repositórios que usam Istio não dizem que exigem mTLS [@sonoda2026].

**Relatado por empresas.** Que a visibilidade compensou, depois de meses. Que recursos sem uso atrapalharam. Que a peça comum derrubou tudo uma vez.

**Aposta.** Que a malha reduz incidentes. É a razão mais citada nas apresentações. Não encontramos nesta busca um estudo que compare incidentes antes e depois em várias empresas.

## O debate que continua
**Dentro ou ao lado do programa?** A Meta põe a biblioteca dentro e economiza máquina [@saokar2023]. Ela controla as linguagens, o ritmo de publicação e as ferramentas. Quem tem produto comprado e sete linguagens não controla. O ajudante ao lado compra independência e paga em máquina. O lado certo depende de quanto você manda no seu próprio código.

**Um ajudante por cópia, por máquina ou longe?** A pesquisa ainda discorda. Bremler-Barr e colegas concluem que o modo sem sidecar leva vantagem. Song e colegas acham que centralizar não ajuda a latência. A Alibaba tira a malha das máquinas da cliente e a põe na nuvem dela. Os três medem coisas diferentes, e o NIST lembra que a segurança também muda. Desconfie de quem anuncia o fim da discussão.

**A malha vai sumir para dentro da plataforma?** O relatório da SlashData levanta a hipótese de que ela já esteja sendo absorvida por outras ferramentas [@slashdata2025, p. 18]. Se for assim, a pergunta "adotar ou não" vira "que parte já veio ligada, e quem escolheu?". Vale fazer essa pergunta hoje à sua plataforma.

## Problemas em aberto
::: aberto Prever a cauda antes de instalar
O método de Zhu e colegas prevê o melhor caso e declara que não prevê a cauda [@zhu2023, p. 4]. Song e colegas explicam de onde ela vem, medindo um sistema já instalado [@song2026]. **Pergunta:** com o mapa de chamadas e a carga, dá para prever o percentil 99 com a malha, com erro menor do que 20%? **Método:** um modelo de filas por ajudante, calibrado em dois sistemas e testado em outros três. **Ameaça:** as filas de ajudantes vizinhos não são independentes, e a carga real vem em rajadas.
:::
::: aberto Saber o que uma regra faz antes de ligá-la
Chen e colegas encontraram conserto comum para só 12 dos 54 sintomas, e pedem mensagens de erro melhores e recomendação de configuração [@chen2023, p. 45-47]. **Pergunta:** uma simulação que mostra "estas 14 chamadas de ontem seriam recusadas" reduz erros de política? **Método:** dois grupos resolvem as mesmas tarefas, com e sem a simulação. **Dado:** acerto, tempo e confiança declarada. **Ameaça:** tarefas de laboratório são menores do que as reais, e o tráfego de ontem não contém o caso raro.
:::

## Na segunda-feira
1. Escreva em uma frase a exigência que levaria você a uma malha. Se não sair, pare aqui.
2. Meça as horas que os times gastam hoje com a biblioteca de comunicação. É o palpite que mais muda a conta.
3. Some a máquina **reservada**, e não a usada.
4. Se já tem uma malha, tente chamar um serviço sem certificado. Anote o que aconteceu.
5. Conte quantas camadas repetem um pedido que falhou. Desligue uma.
6. Anote a data em que a sua versão sai de suporte, e o nome de quem vai trocá-la.
7. Escreva no registro da decisão o número que reabre a conversa, como a primeira passada fez. Junte a ele um evento: "ou quando um serviço não puder ser alterado".

## O que faria esta aula mudar de opinião
Um estudo com várias empresas, com medida de antes e depois, que mostrasse menos incidentes e menos horas em empresas pequenas com malha. Também mudaria se a malha viesse pronta na plataforma, com a versão trocada por outra pessoa, regra de saída clara e custo perto de zero. Aí o custo fixo, que carrega quase todo o argumento contra, deixaria de existir. Enquanto ele existir, a pergunta continua sendo quantos serviços, quantas linguagens, quanta máquina, e quem acorda.
