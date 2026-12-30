# ideia
## A palavra "razão" escondeu quatro ideias diferentes
A primeira passada disse: pergunte quem pediria a mudança. Essa frase é uma das leituras do princípio, e nem sempre foi a mais comum. Robert Martin conta que formulou o princípio no fim dos anos 1990, para reunir em uma frase ideias que já circulavam: a decomposição de Parnas, a separação de assuntos de Dijkstra e as noções de coesão e acoplamento de Constantine, desenvolvidas por DeMarco e Page-Jones [@martin2014]. A frase famosa dizia que um módulo deve ter uma, e só uma, razão para mudar. O próprio autor reconhece que ela deixava uma pergunta aberta: o que conta como razão?

A resposta de 2014 é a que esta aula usa. A razão é um grupo de pessoas, unido por uma mesma função no negócio, de quem o pedido pode partir. O programa responde a alguém. Defeito e limpeza não entram na conta, porque são responsabilidade de quem programa [@martin2014].

::: definicao Responsabilidade, no sentido desta aula
Seja $D$ o conjunto de donos: grupos de pessoas que podem pedir uma mudança de comportamento e responder por ela. Para cada unidade de código $u$ (uma linha, uma função, um módulo), $\delta(u) \subseteq D$ é o conjunto de donos cujos pedidos legítimos alteram $u$. A unidade $u$ tem **uma responsabilidade** quando $\delta(u)$ tem um elemento.
:::

A definição tem duas consequências que a frase curta esconde. A primeira: responsabilidade é uma relação entre código e organização. Você não a encontra lendo só o código. A segunda: ela depende do tamanho da unidade. Uma função pode ter dois donos e cada linha dela ter um só. É por isso que dividir funciona: o corte passa entre linhas que já tinham donos diferentes.

## O que cada autor manda separar
Quatro textos fundadores parecem dizer a mesma coisa. Quando você tenta usá-los no mesmo código, eles pedem cortes diferentes.

| Autor | Pergunta que orienta o corte | O que fica junto | Ponto cego |
|---|---|---|---|
| Dijkstra, 1974 | Que aspecto posso estudar sozinho? | O que se entende de uma vez | Fala de pensamento; não diz onde pôr o código |
| Parnas, 1972 | Que decisão é difícil ou deve mudar? | Tudo o que conhece a mesma decisão | Exige prever a mudança |
| Martin, 2014 | Quem pode pedir a mudança? | O que atende ao mesmo grupo | Exige conhecer a organização |
| Tarr e outros, 1999 | Quantos assuntos se cruzam aqui? | Depende da dimensão escolhida | Pede ferramentas que quase ninguém usa |

**Dijkstra** fala de atenção. Separar assuntos, para ele, é olhar um aspecto por vez sabendo que os outros existem e são irrelevantes naquele momento. Ele avisa que a separação pode não ser perfeitamente possível, e ainda assim a considera a única técnica que conhece para ordenar o pensamento [@dijkstra1974]. O texto não promete que cada aspecto terá um arquivo.

**Parnas** fala de decisões. Em vez de cortar o programa pelas etapas do processamento, ele propõe listar as decisões difíceis ou com chance de mudar e dar a cada uma um módulo que a esconda [@parnas1972]. A aula [aula:ocultar] trata disso. O ponto para guardar aqui: uma decisão pode mudar sem que ninguém de fora peça. Trocar o formato interno de uma lista é uma mudança legítima para Parnas, e não tem dono no sentido de Martin.

**Tarr, Ossher, Harrison e Sutton** atacam o que os outros supõem. As linguagens oferecem uma única maneira de decompor por vez, e os assuntos de um sistema real se sobrepõem em várias dimensões [@tarr1999]. Se você corta por dono, o registro de auditoria fica espalhado por todos os donos. Se corta por tipo de dado, cada dono fica espalhado por vários dados. A literatura de modularidade chama isso de decomposição dominante: a primeira dimensão escolhida manda, e as demais se espalham [@silva2015, resumo].

```svg alt="Tabela com cinco funções e três colunas. Em cada coluna as funções recebem A ou B, e a divisão é diferente em cada uma" legenda="Leia uma coluna por vez. As mesmas cinco funções se dividem de três jeitos, conforme a pergunta. Nenhuma coluna está errada: cada uma protege de um tipo de mudança."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="182" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">dono</text><text x="262" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">dado</text><text x="342" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">história</text><text x="12" y="62" font-size="15" fill="#e6edf3" text-anchor="start">mensalidade</text><rect x="150" y="40" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="62" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="40" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="62" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="40" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="62" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="100" font-size="15" fill="#e6edf3" text-anchor="start">multa</text><rect x="150" y="78" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="100" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="78" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="262" y="100" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="310" y="78" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="100" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="138" font-size="15" fill="#e6edf3" text-anchor="start">boletim</text><rect x="150" y="116" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="138" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="116" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="262" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="310" y="116" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="176" font-size="15" fill="#e6edf3" text-anchor="start">recibo</text><rect x="150" y="154" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="182" y="176" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="230" y="154" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="176" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="154" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="342" y="176" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="12" y="214" font-size="15" fill="#e6edf3" text-anchor="start">convite</text><rect x="150" y="192" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="182" y="214" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="230" y="192" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="214" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="192" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="214" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">A e B são os dois grupos de cada coluna</text></svg>
```

## Dono não é quem programou, nem quem usa
Três papéis se confundem quando a equipe aplica a ideia com pressa.

- **Quem pede** responde pela regra. A tesoureira responde pelo desconto. É esse o dono desta aula.
- **Quem programa** escreve e mantém o código. Existe pesquisa sobre a relação entre autoria concentrada e falhas, com medidas como a proporção de alterações feitas pela pessoa que mais contribuiu [@bird2011, p. 3]. É um assunto vizinho, com o mesmo nome em inglês, *ownership*. Um arquivo pode ter um único autor e servir a três donos.
- **Quem usa** recebe o resultado. Milhares de cantores recebem o recibo e nenhum deles decide o texto. Usuários diferentes só viram donos diferentes quando existe alguém que pede em nome deles.

O exemplo original deixa isso claro. Martin imagina uma classe de empregado com três operações: calcular o pagamento, relatar horas e gravar no banco. Cada uma responde a uma diretoria. O teste mental é perguntar quem seria demitido se aquela regra estivesse muito errada, e ele mesmo avisa em nota que a demissão é um exagero de propósito [@martin2014].

## A organização já aparece no desenho, com ou sem princípio
Se a razão da mudança são pessoas, o desenho do código fica ligado ao desenho da organização. Melvin Conway defendeu em 1968 que organizações que projetam sistemas acabam produzindo cópias da própria estrutura de comunicação [@conway1968]. Ele descreve a relação como um mapeamento que preserva estrutura: cada parte do sistema corresponde a um grupo, e cada ligação entre partes corresponde a uma conversa que precisou existir.

Conway e Martin olham para grupos diferentes. O primeiro fala de quem projeta; o segundo, de quem pede. Os dois mapas podem brigar. Se uma equipe só atende tesouraria e divulgação, a força descrita por Conway junta o que o princípio de Martin manda separar. Se duas equipes atendem a mesma tesouraria, a força separa o que deveria ficar junto. Esta comparação é leitura da aula, e não de um dos dois textos.

Há um dado que dá peso à dimensão organizacional. Em um estudo de caso com o Windows Vista, medidas da estrutura da organização que desenvolvia cada binário previram a tendência a falhas com precisão e cobertura maiores do que medidas tradicionais, como complexidade e quantidade de código alterado [@nagappan2008]. Entre as medidas estão quantas pessoas mexeram no binário e quantas delas já saíram da empresa [@nagappan2008, p. 3-4]. É um produto, de uma empresa, e o resultado é previsão, não causa.

# imagine
## A folha do coral acerta no conflito e esconde o custo
A analogia acerta no mecanismo: dois lápis na mesma folha estragam um o trabalho do outro sem má intenção. Ela engana em três pontos.

- **Na folha, o estrago aparece.** O rabisco está à vista. No código, a conta estragada pode continuar com cara de conta certa por meses.
- **Duas folhas de papel não precisam combinar nada.** Dois módulos precisam: um chama o outro, e o formato do que passa entre eles vira um compromisso. A analogia mostra o ganho da divisão e omite o preço.
- **Os donos do coral são conhecidos e estáveis.** Em uma empresa, áreas se fundem, trocam de nome e mudam de responsabilidade. Um corte certo em um ano pode ficar errado no outro sem que uma linha mude.

# preveja
## O erro silencioso é mais comum do que o `TypeError`
Na primeira passada, o erro gritou: somar número com texto para o programa. Esse é o caso de sorte. O caso caro é aquele em que os dois assuntos usam o mesmo tipo de valor, e a mudança pedida por um altera o número do outro sem nenhuma mensagem.

Antes de rodar, preveja. A tesouraria decidiu cobrar toda aula iniciada como hora cheia. Alguém alterou `horas`, que já existia. Davi fez cinco aulas de 50 minutos. O certificado exige quatro horas e meia de prática. O que muda para ele?

```python rodar
def horas(aulas):
    return sum(minutos for minutos in aulas) / 60


def mensalidade(aulas):
    return round(horas(aulas) * 30)


def certificado(aulas):
    return "sim" if horas(aulas) >= 4.5 else "não"


davi = [50, 50, 50, 50, 50]
print("antes: ", mensalidade(davi), certificado(davi))


def horas(aulas):
    return sum(60 for minutos in aulas) / 60


print("depois:", mensalidade(davi), certificado(davi))
```

A cobrança mudou, como pedido. O certificado também mudou, e ninguém pediu. Davi passou a ter direito a um documento sem ter completado a carga. O programa rodou até o fim, com os tipos certos e sem aviso.

O que falhou foi uma coincidência tratada como regra. "Hora de cobrança" e "hora de prática" eram a mesma conta no dia em que `horas` nasceu. A semelhança do código não provava que a regra era uma só. A aula [aula:abstracao] discute quando repetir custa menos; aqui interessa o sinal: **uma função auxiliar com dois donos é mais perigosa do que uma função grande com dois donos**, porque o nome curto e inocente não avisa que há duas pessoas ali.

## Três previsões que costumam falhar
As previsões abaixo são típicas de quem conhece só a frase curta. A coluna da direita diz qual parte da definição foi esquecida. A seleção é da aula, sem medida de frequência.

| Previsão | O que acontece | O que faltou |
|---|---|---|
| "Função com um só assunto tem poucas linhas" | Uma folha de pagamento com 60 linhas pode ter um dono | Tamanho não aparece na definição |
| "Se dividi, a mudança ficou barata" | Fica barata só para pedidos que cabem em um lado | O pedido que cruza os dois lados encarece |
| "O nome do módulo diz a responsabilidade" | `util` e `comum` não dizem nada; `aluno` diz o dado, e não o dono | O dono está na organização |

# rodar
## Os blocos podem ser calculados a partir dos pedidos
Se você tem o histórico, não precisa adivinhar o corte. Chame de pedido o conjunto de funções que mudaram juntas por um motivo. Queremos dividir as funções em blocos de modo que nenhum pedido do histórico atravesse dois blocos. Existe uma resposta melhor que todas as outras, e ela é única.

::: definicao Divisão que contém os pedidos
Seja $F$ um conjunto finito de funções e $R$ uma família de pedidos, cada um um subconjunto não vazio de $F$. Uma partição de $F$ **contém** $R$ quando todo pedido $r \in R$ está inteiro dentro de um bloco. O **grafo de mudança conjunta** tem as funções como pontos e uma linha entre $f$ e $g$ quando algum pedido inclui as duas.
:::

::: teorema A divisão mais fina que contém os pedidos
As componentes conexas do grafo de mudança conjunta formam uma partição que contém $R$. Toda outra partição que contém $R$ se obtém juntando blocos dela.
:::

::: demonstracao
*Contém.* Seja $r$ um pedido. Duas funções quaisquer de $r$ têm uma linha entre si, logo estão na mesma componente. Então $r$ cabe em uma componente.

*É a mais fina.* Seja $P$ uma partição que contém $R$ e sejam $f$ e $g$ duas funções na mesma componente. Existe um caminho $f = h_0, h_1, \dots, h_k = g$ em que cada par vizinho mudou junto em algum pedido. Como $P$ contém esse pedido, $h_i$ e $h_{i+1}$ estão no mesmo bloco de $P$. Aplicando isso a cada passo do caminho, $f$ e $g$ estão no mesmo bloco de $P$. Portanto cada componente está inteira dentro de um bloco de $P$, e cada bloco de $P$ é uma união de componentes.
:::

O teorema dá um método e também um aviso. O método: ligue o que mudou junto e leia as componentes. O aviso está na palavra "todo". **Um único pedido que toque em todas as funções deixa só uma partição possível: tudo junto.** O programa mostra os dois lados.

```python rodar
def blocos(pedidos, minimo=1):
    funcoes = sorted({f for p in pedidos for f in p})
    juntas = {}
    for p in pedidos:
        for a in p:
            for b in p:
                juntas[a, b] = juntas.get((a, b), 0) + 1
    vistos, saida = set(), []
    for inicio in funcoes:
        if inicio in vistos:
            continue
        bloco, fila = set(), [inicio]
        while fila:
            f = fila.pop()
            if f not in bloco:
                bloco.add(f)
                fila += [g for g in funcoes if juntas.get((f, g), 0) >= minimo]
        vistos |= bloco
        saida.append(sorted(bloco))
    return saida


pedidos = [
    {"mensalidade", "desconto"},
    {"desconto", "multa"},
    {"mensalidade", "multa"},
    {"recibo", "convite"},
    {"recibo", "convite"},
    {"mensalidade", "desconto"},
]
print(blocos(pedidos))
faxina = {"mensalidade", "desconto", "multa", "recibo", "convite"}
print(blocos(pedidos + [faxina]))
print(blocos(pedidos + [faxina], minimo=2))
```

A primeira linha separa conta e texto. A segunda, com uma faxina que tocou nas cinco funções, junta tudo. A terceira exige que duas funções tenham mudado juntas pelo menos duas vezes, e a divisão volta. Esse limite mínimo se chama **suporte**, e quase todo método que lê histórico depende de um.

```svg alt="Rede de cinco funções: mensalidade, desconto e multa ligadas entre si; recibo e convite ligados entre si; três linhas tracejadas amarelas unem os dois blocos" legenda="Cada linha cinza é um pedido que mudou as duas funções. Os blocos aparecem sozinhos. Uma única mudança grande, em amarelo, costura os dois e apaga a divisão."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="4" y="34" width="186" height="146" rx="14" fill="#14233a" stroke="#6aaeff" stroke-width="2" stroke-dasharray="4 4"/><rect x="236" y="34" width="158" height="146" rx="14" fill="#2b1a2b" stroke="#f472b6" stroke-width="2" stroke-dasharray="4 4"/><path d="M80 70L34 150" stroke="#a9b7c6" stroke-width="4"/><path d="M34 150L143 150" stroke="#a9b7c6" stroke-width="4"/><path d="M80 70L143 150" stroke="#a9b7c6" stroke-width="4"/><path d="M300 70L320 150" stroke="#a9b7c6" stroke-width="4"/><path d="M143 150L300 70M80 70L300 70M143 150L320 150" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="26.799999999999997" y="55" width="106.4" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="80" y="75.5" font-size="15" fill="#e6edf3" text-anchor="middle">mensalidade</text><rect x="8.0" y="135" width="81.2" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="48.6" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">desconto</text><rect x="115.0" y="135" width="56.0" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="143" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">multa</text><rect x="267.8" y="55" width="64.4" height="30" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2" /><text x="300" y="75.5" font-size="15" fill="#e6edf3" text-anchor="middle">recibo</text><rect x="283.6" y="135" width="72.80000000000001" height="30" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2" /><text x="320" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">convite</text><text x="94" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">bloco da conta</text><text x="315" y="24" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">bloco do texto</text><path d="M24 208H64" stroke="#a9b7c6" stroke-width="4"/><text x="74" y="213" font-size="15" fill="#e6edf3" text-anchor="start">pedidos do ano</text><path d="M24 236H64" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="74" y="241" font-size="15" fill="#e6edf3" text-anchor="start">uma faxina que tocou em tudo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M196 125L282 81"/></circle></svg>
```

## Repita com um repositório de verdade
O histórico do `git` diz o que mudou. Ele não diz quem pediu, a menos que a equipe registre. Uma linha de rodapé na mensagem resolve: `Pedido-por: tesouraria`. O roteiro abaixo cria um repositório pequeno, registra cinco mudanças e conta donos por arquivo.

```shell rodar
mkdir coral && cd coral && git init -q
anota() { echo "$2" >> "$1"; git add "$1"; git commit -q -m "$3" -m "Pedido-por: $4"; }
anota conta.py  "a = 1" "desconto novo"      tesouraria
anota recibo.py "b = 1" "letra maior"        divulgacao
anota lista.py  "c = 1" "coluna de atraso"   tesouraria
anota lista.py  "c = 2" "ordem por voz"      regencia
anota lista.py  "c = 3" "nome social"        secretaria
for arquivo in $(git ls-files); do
  donos=$(git log --format=%b -- "$arquivo" | grep '^Pedido-por' | sort -u | wc -l)
  echo "$arquivo" $donos
done
```

`lista.py` tem três donos em três mudanças. Em um projeto seu, troque a criação pelo repositório real. Se a equipe não usa rodapé, o número da tarefa na mensagem costuma levar à pessoa que pediu. O que você obtém é uma lista de perguntas, e não uma sentença: um arquivo com muitos donos pode ser um ponto de montagem legítimo, como veremos mais adiante.

## Um modelo de custo diz quando dividir perde
Dividir tem preço, e dá para escrevê-lo. Suponha dois assuntos. De cada cem pedidos, uma fração $q$ muda os dois ao mesmo tempo. Cada pedido paga três coisas: $e$ para abrir e entender um lugar, $v$ para conferir de novo um assunto que estava no lugar mexido e $c$ para combinar a mudança entre dois lugares.

- **Um lugar só:** todo pedido abre um lugar e confere os dois assuntos. Custo por pedido: $e + 2v$.
- **Dois lugares:** o pedido isolado paga $e + v$. O pedido conjunto paga $2e + 2v + c$.

Dividir compensa quando o segundo custo médio é menor:

$$ (1-q)(e+v) + q(2e+2v+c) < e + 2v $$

Passando os termos em $q$ para um lado:

$$ q\,(e+v+c) < v \quad\Longrightarrow\quad q < \frac{v}{v+e+c} $$

O limiar tem uma leitura direta. Se conferir é caro ($v$ grande), dividir ganha quase sempre, porque a divisão poupa conferência. Se conferir é barato, por exemplo com bons testes automáticos, a divisão precisa de assuntos bem independentes para se pagar. Se combinar é caro ($c$ grande), por exemplo com dois times e duas publicações, junte.

```python rodar
def custos(q, abrir=1, conferir=2, combinar=1, pedidos=100):
    juntos = q * pedidos
    sozinhos = pedidos - juntos
    um = pedidos * (abrir + 2 * conferir)
    dois = sozinhos * (abrir + conferir) + juntos * (2 * abrir + 2 * conferir + combinar)
    return um, dois


for q in [0, 0.25, 0.5, 0.75, 1]:
    um, dois = custos(q)
    print(f"{q:.0%} juntos: um lugar {um:.0f}, dois {dois:.0f}")
```

Com $e = 1$, $v = 2$ e $c = 1$, o limiar é $2/4 = 50\%$, e a conta confirma: os custos empatam em 500. Os valores são inventados. O que se aproveita do modelo é a forma: existe um limiar, ele depende de três preços e nenhum deles é o número de linhas.

```svg alt="Gráfico: linha azul horizontal em 500 e linha amarela tracejada que sobe de 300 a 700; elas se cruzam em 50 por cento" legenda="A altura é o custo de cem pedidos, em unidades inventadas. À esquerda do ponto verde, dois lugares custam menos. À direita, a divisão cobra mais do que devolve."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M56 34V230H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 122.0H376" stroke="#6aaeff" stroke-width="4"/><path d="M56 194.0L376 50.0" stroke="#facc15" stroke-width="4" stroke-dasharray="10 5"/><path d="M216.0 122.0V230" stroke="#34d399" stroke-width="2" stroke-dasharray="4 4"/><circle cx="216.0" cy="122.0" r="7" fill="#34d399"/><text x="50" y="199.0" font-size="15" fill="#a9b7c6" text-anchor="end">300</text><text x="50" y="127.0" font-size="15" fill="#a9b7c6" text-anchor="end">500</text><text x="50" y="55.0" font-size="15" fill="#a9b7c6" text-anchor="end">700</text><text x="56" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="216.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="372" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="66" y="112.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">um lugar só</text><text x="376" y="146.0" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">dois lugares</text><text x="136" y="218" font-size="15" fill="#34d399" text-anchor="middle">dividir ganha</text><text x="296" y="218" font-size="15" fill="#34d399" text-anchor="middle">juntar ganha</text><text x="220" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">parte dos pedidos que muda os dois assuntos</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 194.0L376 50.0"/></circle></svg>
```

::: limite O que o modelo deixa de fora
Ele supõe que os preços não mudam com o tempo, que todo pedido é igual e que conferir é proporcional ao número de assuntos. Também ignora o dano do erro silencioso, que é o maior argumento a favor de dividir. Use-o para organizar a discussão, e não para decidir por ela.
:::

# linhas
## O corte segue uma ordem: decidir, depois apresentar
Volte à função `recibo_junto`. Ela faz duas coisas em sequência: decide um valor e depois monta um texto com ele. O corte ficou entre as duas porque ali havia um valor pequeno e estável para passar adiante: um número. Isso é uma pista geral. Um bom ponto de corte tem três propriedades.

1. **As linhas de cada lado têm donos diferentes.** Sem isso, a divisão não responde a nenhum pedido.
2. **O que atravessa é pouco e tem sentido próprio.** `130` significa "o que Davi deve". Um pacote com oito variáveis intermediárias significa "cortei no meio".
3. **A dependência aponta em um sentido só.** O texto conhece a conta. A conta não conhece o texto. Se os dois lados se chamam, você tem uma função só, espalhada em dois lugares.

A terceira propriedade protege o lado que mais pessoas usam. A soma do fim do mês, o relatório e o recibo podem depender da conta sem que a conta saiba deles. Quem escolhe para onde a seta aponta é assunto da aula [aula:inverter].

Para achar as linhas de cada dono, há um teste emprestado da pesquisa. Eaddy e colegas precisavam decidir quais trechos pertenciam a um assunto e usaram a **regra da poda**: imagine que o assunto foi retirado do programa; pertence a ele todo trecho que teria de sair ou mudar [@eaddy2008, p. 502]. Se amanhã a divulgação não existisse, o que sairia de `recibo_junto`? A linha do texto. O desconto ficaria. O corte está entre os dois.

Quando nenhum ponto da função tem as três propriedades, há duas saídas honestas. Uma é reorganizar primeiro, sem mudar o comportamento, até que o ponto apareça. A outra é aceitar que o assunto é um só.

## Medir coesão pela estrutura responde a outra pergunta
Existe uma tradição de medir coesão olhando se os métodos de uma classe usam os mesmos atributos. Uma versão didática: ligue dois métodos quando eles tocam o mesmo atributo e conte os pedaços que sobram separados. Um pedaço seria uma classe coesa; dois ou mais sugeririam divisão. O programa abaixo faz a conta para duas classes e a compara com o número de donos.

```python rodar
import ast

codigo = """
class Aluno:
    def pagar(self): return self.aulas * 30
    def boletim(self): return f"{self.nome}: {self.aulas} aulas"

class Tarifas:
    def matricula(self): return self.taxa
    def multa(self): return self.atraso * 2
"""


def pedacos(classe):
    usos = {
        m.name: {n.attr for n in ast.walk(m) if isinstance(n, ast.Attribute)} for m in classe.body
    }
    grupos = []
    for nome, usa in usos.items():
        toca = [g for g in grupos if g[1] & usa]
        novo = (
            {nome}.union(*[g[0] for g in toca]),
            usa.union(*[g[1] for g in toca]),
        )
        grupos = [g for g in grupos if g not in toca] + [novo]
    return len(grupos)


donos = {
    "Aluno": {"tesouraria", "coordenação"},
    "Tarifas": {"tesouraria"},
}
for classe in ast.parse(codigo).body:
    print(
        classe.name,
        "pedaços:",
        pedacos(classe),
        "donos:",
        len(donos[classe.name]),
    )
```

As respostas se invertem. `Aluno` é um pedaço só, porque as duas operações usam `aulas`, e tem dois donos: tesouraria e coordenação. `Tarifas` tem dois pedaços soltos e um dono. A medida estrutural mandaria dividir a classe que está bem e deixaria em paz a que mistura.

Isso não torna a medida inútil. Ela aponta código que não conversa entre si, e isso é informação. O exemplo prova algo mais limitado e suficiente: **nenhuma medida calculada só com o código decide quantas responsabilidades existem**, porque a definição usa um dado que não está no código, o conjunto de donos.

## Quem tentou definir coesão de uma vez por todas desistiu
A desconfiança não é só desta aula. Yourdon e Constantine propuseram nos anos 1970 uma escala de sete pontos, da coesão funcional, em que o módulo faz uma coisa bem definida, à coincidental, em que ele junta coisas sem relação. Décadas depois, Counsell, Mendes e Swift examinaram 60 classes de três sistemas em C++ e chegaram a um resultado desanimador [@counsell2002, p. 1-6].

- A medida de coesão que testaram anda junto com a de acoplamento em dois dos três sistemas. Quem mede uma está, em boa parte, medindo a outra.
- Classes maiores não eram menos coesas. Os números apontavam para o lado contrário, e a explicação era um efeito da própria fórmula.
- Quanto mais fundo iam, mais difícil ficava dizer o que coesão significa.

A mesma instabilidade aparece quando se usa a medida para prever defeitos. Uma revisão de trabalhos anteriores registra que a falta de coesão entre métodos não se relacionou com defeitos em oito projetos de estudantes e se relacionou em um estudo industrial [@nagappan2008, p. 2-3]. O conceito continua útil para conversar. Como critério automático de corte, ele não se sustenta sozinho.

## O histórico chega mais perto do que a fotografia
O catálogo de cheiros de código tem um nome para a violação deste princípio: mudança divergente, quando uma classe é alterada de modos diferentes por motivos diferentes. O oposto é a cirurgia com espingarda, em que uma mudança obriga a tocar em muitas classes [@palomba2015, tabela 1]. As duas falhas são simétricas. Quem só combate a primeira produz a segunda.

Palomba e outros construíram um detector que lê o histórico em vez do código. Ele trata cada alteração registrada como um conjunto de métodos que mudaram juntos e procura regras de associação entre eles. Se uma classe tem grupos de métodos que mudam muito entre si e pouco com os outros grupos, ela é candidata a mudança divergente. É a mesma ideia das componentes que você calculou com o grafo, com limites mínimos para descartar coincidência.

Duas medidas controlam esses limites. Para uma regra "quando $A$ muda, $B$ também muda":

$$ \text{suporte} = \frac{n(A \cap B)}{n} \qquad \text{confiança} = \frac{n(A \cap B)}{n(A)} $$

Aqui $n$ é o total de alterações, $n(A)$ conta as que tocaram em $A$, e $n(A \cap B)$, as que tocaram nos dois. O suporte diz se o caso é frequente. A confiança diz se a ligação é forte em um sentido, e ela não é simétrica: a conta pode mudar sozinha quase sempre, enquanto o recibo raramente muda sem a conta.

O resultado em 20 projetos Java abertos é bem diferente entre os dois métodos. Para mudança divergente, o detector que lê o histórico teve 80% de precisão e 83% de cobertura. O que olha só a estrutura teve 11% e 13% [@palomba2015, p. 10]. Os autores avisam que isso era esperado, já que o defeito é histórico por definição. Avisam também o limite: sem histórico suficiente, o método não vê nada. A amostra confirma a cautela, com só 24 casos de mudança divergente nos vinte sistemas [@palomba2015, p. 10].

## A cirurgia tem formas que se repetem
Luciana Silva, em tese na UFMG, foi além do par "mistura ou espalha". Ela agrupou arquivos que mudam juntos e comparou os grupos com a divisão em pacotes que o projeto já tinha. Usou duas medidas: quanto do pacote o grupo ocupa e por quantos pacotes ele se espalha. Dali saíram padrões com nome [@silva2015, resumo e cap. 4].

| Padrão | Forma do grupo | O que as pessoas do projeto disseram |
|---|---|---|
| Encapsulado | ocupa pacotes inteiros | em geral, desenho saudável |
| Transversal | toca quatro ou mais pacotes e ocupa pouco de cada um | cerca de metade ligada a anomalias |
| Polvo | um corpo em um pacote e braços em vários | em geral esperado, e difícil de encapsular |

No estudo com projetos do GitHub em seis linguagens, os grupos em polvo foram 48,33% do total, os encapsulados, 38,35%, e os transversais, 8,71% [@silva2015, p. 102]. Repare no terceiro padrão. Quase metade dos grupos tem braços fora do pacote, e as pessoas consultadas acham isso normal. **Mudar em vários lugares não é, sozinho, prova de divisão errada.** A prova pede que os lugares tenham donos diferentes ou que a mudança seja difícil de acompanhar.

## Uma máquina pode aprender o que é uma responsabilidade?
Dois trabalhos recentes tentam, e os limites deles iluminam a definição.

**Aprender com classes prontas.** Lefever e outros treinaram um modelo em quase dois milhões de arquivos Java. O sinal de treino é a decisão de quem programou: métodos da mesma classe contam como próximos, e métodos de classes diferentes, como distantes. Para testar, misturaram os métodos de duas ou mais classes e pediram que o modelo as separasse. Em uma escala em que 1 é a separação perfeita e 0 é o acaso, ele fez 0,728 com duas classes e 0,565 com cem. O segundo colocado, que compara vocabulário, fez 0,558 e 0,365 [@lefever2026, p. 9-12].

O ganho mostra que há sinal de responsabilidade além das palavras usadas. O método também tem um círculo, e os autores o declaram: supõe que as classes de partida já têm um assunto só [@lefever2026, p. 16-17]. O modelo aprende **como as pessoas costumam agrupar**, e não quem pede a mudança. Se o costume é agrupar por tipo de dado, ele aprende a agrupar por tipo de dado.

**Pedir a um modelo de linguagem que aponte a violação.** Pehlivan e outros montaram 240 exemplos em quatro linguagens e testaram quatro modelos nos cinco princípios. Para este princípio, o melhor chegou a 99,7 em 100 na medida F1. Para o de inverter dependências, três dos quatro modelos não deram resposta aproveitável [@pehlivan2025, p. 3].

O 99,7 pede cuidado. Os exemplos eram sintéticos, escritos para violar um princípio conhecido, e os autores notam que os modelos tendem a exagerar na detecção justamente deste princípio, porque se apoiam em sinais de superfície [@pehlivan2025, p. 4]. Um arquivo de exemplo com e-mail, banco e cálculo juntos tem cara de violação. Um `horas` de uma linha com dois donos não tem.

**Definir pela saída.** Há ainda quem resolva o problema trocando a definição. Ardalani e outros tratam cada instrução de saída de um método, um `return` ou uma escrita, como uma responsabilidade, e recolhem as linhas que contribuem para ela [@ardalani2023, p. 1-3]. Com isso o corte vira cálculo. O preço é que duas saídas pedidas pela mesma pessoa contam como duas, e uma saída disputada por duas pessoas conta como uma.

# quebre
## A evidência a favor é real e menor do que a fama
O princípio é ensinado como regra. A pesquisa sobre ele é pequena, e vale olhar o que cada estudo mediu.

**Percepção.** Cabral e outros reestruturaram código industrial de aprendizado de máquina segundo os cinco princípios SOLID e compararam a leitura com a do código original. Participaram 100 cientistas de dados, em três rodadas: na Universidade de Bari, na PUC-Rio e no Serpro. No conjunto, o código reestruturado foi considerado mais compreensível [@cabral2024].

Leia o método antes de citar o resultado. As respostas eram notas de 1 a 5 para a dificuldade percebida e para frases como a de que as responsabilidades estavam bem distribuídas. O nível de significância foi de 0,1, menos exigente que o 0,05 habitual. Na pergunta geral sobre entender o código do princípio desta aula, a diferença não foi significativa em Bari nem na PUC-Rio; foi no Serpro e na soma das três rodadas [@cabral2024, p. 7-10]. O estudo mostra que as pessoas **acharam** o código mais claro. Ele não mede se elas o modificaram mais depressa ou com menos defeitos.

**Defeitos.** Eaddy e outros olharam o problema oposto: assuntos espalhados por muitos módulos. Em três programas Java, quanto mais espalhado um assunto, mais defeitos associados a ele, com correlação de moderada a forte.

O tamanho atrapalha a leitura, e os autores enfrentaram o problema. Em dois dos três programas, o tamanho do assunto explica a maior parte da variação dos defeitos, e o espalhamento acrescenta pouco. No terceiro, o maior, as medidas de espalhamento explicaram 92,8% da variação, e o tamanho nem entrou no modelo final [@eaddy2008, p. 507-509]. Eles tiram daí um aviso raro nos livros: uma refatoração que diminui o espalhamento e aumenta o código pode **aumentar** os defeitos [@eaddy2008, p. 508].

**Prevalência.** Walker, Rawal e Sillito foram conferir se o problema aparece na prática. Examinaram mais de 200 mil correções da Mozilla, ligadas a mais de 90 mil problemas, em uma década. Em 90% delas havia pouca ou nenhuma evidência de espalhamento [@walker2012].

**Esforço.** Sjøberg e outros contrataram seis profissionais para manter quatro sistemas Java equivalentes, por três a quatro semanas cada um, e mediram o tempo por arquivo. Nenhum dos 12 cheiros de código estudados se associou a mais esforço depois de descontados o tamanho do arquivo e o número de mudanças. Os autores concluem que reduzir o tamanho do código e limitar o número de mudanças pode render mais do que refatorar cheiros [@sjoberg2013].

::: debate Espalhar causa defeito ou não causa problema?
Eaddy e Walker parecem se contradizer. Os números respondem a perguntas diferentes. O primeiro compara assuntos entre si: os mais espalhados têm mais defeitos. O segundo pergunta quantas mudanças são espalhadas: poucas. As duas coisas podem ser verdade juntas. Um problema raro pode ser grave quando aparece.

A consequência prática favorece o meio-termo. Procure os poucos lugares em que o histórico mostra mistura ou espalhamento, em vez de dividir tudo por precaução. Fica também uma dúvida de medida. No estudo de Eaddy, pessoas decidiram a qual assunto cada trecho pertencia, e os autores lembram que analistas diferentes chegam a atribuições diferentes [@eaddy2008, p. 510].
:::

## O histórico mente quando as mudanças vêm emboladas
Todo método que lê o repositório supõe que uma alteração registrada tem um motivo. Muitas têm vários. Alguém conserta um defeito, renomeia uma variável e arruma a formatação no mesmo registro.

Herzig e Zeller encontraram, em cinco projetos Java, até 15% de correções de defeito com mudanças emboladas, e estimaram que ao menos 16,6% dos arquivos, em média, ficam associados por engano a relatos de defeito [@herzig2013, p. 1]. A contagem é um piso: só entrou o caso em que as pessoas que classificaram não tinham dúvida [@herzig2013, p. 3]. Herbold e outros foram linha a linha, com quatro pessoas rotulando cada uma. Só entre 17% e 32% das mudanças em registros de correção alteravam o código para corrigir o problema. Considerando só arquivos de produção, a faixa sobe para 66% a 87% [@herbold2022].

Você viu o efeito no teorema da divisão mais fina: uma faxina juntou todos os blocos. Três defesas ajudam.

- Registre um motivo por alteração. É a mais barata e só vale dali em diante.
- Exija suporte mínimo e descarte registros que tocam arquivos demais. O preço é perder assuntos raros.
- Pergunte a quem pediu. O histórico levanta a suspeita, e a pessoa confirma.

## Quatro maneiras de aplicar o princípio e piorar o código
**Dividir por verbo.** Uma classe vira `Validador`, `Calculador`, `Formatador` e `Gravador`, e todo pedido da tesouraria passa pelas quatro. O corte seguiu as etapas do processamento, o critério que Parnas já considerava quase sempre incorreto como ponto de partida [@parnas1972]. O sintoma é a cirurgia com espingarda.

**Confundir dono com camada.** "Tela, regra e banco" separa por tecnologia. Às vezes coincide com donos diferentes. Quando um campo novo pedido por uma pessoa atravessa as três partes, não coincidiu. A aula [aula:camadas] trata do que elas protegem.

**Dividir o ponto de montagem.** Todo programa tem um lugar que liga as partes: a função que chama a conta, o recibo e o envio. Ela muda quando qualquer parte entra ou sai, e por isso parece ter todos os donos. Olhe o conteúdo. Se ela só chama as partes em ordem, sem decidir regra nenhuma, cada pedido altera uma linha independente. Quebrá-la só muda o lugar da montagem.

**Dividir antes de haver dois donos.** O segundo dono imaginado raramente é o que chega. Com $q$ desconhecido, a fração do modelo de custo não pode ser estimada, e a divisão vira aposta. Um estudo com 222 registros de refatoração em 124 projetos Java do GitHub perguntou às pessoas por que tinham mexido na forma do código. O motivo principal foi uma mudança de requisito em andamento, e muito menos um cheiro de código [@silva2016]. Quem divide na hora do segundo pedido já sabe por onde cortar.

## Na hora do erro, ninguém quer ser o dono
O princípio pede que cada trecho tenha um dono. Falta dizer que ser dono custa: quem responde pela regra também responde pelo estrago. Por isso a pergunta "de quem é esta função?" costuma receber silêncio. A rede de hotéis, as pessoas e os números desta história são fictícios.

O sistema tem uma função pequena, `noites(reserva)`. Ela serve à **cobrança**, que multiplica o resultado pela diária, e à **governança**, a equipe que limpa os quartos e monta a escala do dia.

Em maio, Ataíde, da cobrança, pediu uma mudança razoável: quem sai depois das 14h paga mais uma noite. Caetana alterou `noites`, testou com a fatura e publicou na sexta. No domingo, a lista de limpeza deixou de fora 19 quartos. Para o sistema, eles ainda estavam ocupados. Às 15h havia hóspedes no saguão, e Noêmia, que chefia a governança, chamou seis pessoas na folga.

Na segunda, a gerente pergunta de quem é a função. Ataíde diz: "eu pedi uma regra de cobrança, não mexi em limpeza". Noêmia diz: "eu nem sabia que essa função existia". Os dois olham para Caetana, que fez exatamente o que o pedido dizia.

### Três versões honestas do mesmo domingo
Ataíde protege a receita. A saída tardia custava caro, e a diretoria cobrava dele. Noêmia protege a escala, e quem trabalha nela. O domingo de folga das seis pessoas foi o preço pago por uma regra de fatura. Caetana protege a confiança no próprio trabalho. Ela viu que `noites` era usada em outro lugar e supôs que "noite é noite".

A suposição dela tem nome na pesquisa. Deborah Dougherty estudou por que empresas grandes tropeçam ao criar produtos e encontrou o que chamou de mundos de pensamento: cada departamento interpreta o mesmo produto do seu modo, e as rotinas da casa pioram a separação em vez de curá-la. Quem conseguia inovar tinha encontrado meios de atravessar essas barreiras [@dougherty1992]. Lemos o resumo, e o assunto dele é produto novo, não uma função de programa. A ponte é desta aula: `noites` parecia uma palavra comum às duas áreas, e era uma palavra para cada uma.

### Uma reserva em cima da mesa
A discussão sobre culpa para quando Caetana escreve uma reserva só no quadro. Entrada na sexta às 15h, saída no domingo às 16h.

| Pergunta | Quem precisa da resposta | Resposta |
|---|---|---|
| Quantas noites cobrar? | cobrança | 3 |
| Quantas noites a pessoa dormiu? | ninguém tinha pedido | 2 |
| A partir de quando o quarto pode ser limpo? | governança | domingo, 16h |

A governança nunca quis um número de noites. Queria um **horário**, e o deduzia do número porque era o que havia. A função se divide em `noites_cobradas` e `quarto_livre_em`, e cada uma ganha um nome que avisa.

Agora vem a parte que o código não resolve. Noêmia diz: "não tenho tempo de aprovar programa". É verdade, e um dono sem tempo é um dono de enfeite. Há duas saídas razoáveis. Na primeira, Ataíde aprova as duas funções, porque já aprova mudanças toda semana. É rápido, e devolve à cobrança o poder de decidir a limpeza sem perceber. Na segunda, Noêmia responde pela regra e confere **exemplos**, e não código: três reservas com o horário esperado, uma folha por mudança.

Eles ficam com a segunda. O preço é real. No último ano, uma de nove mudanças valia para as duas áreas, como a troca do horário oficial de saída. Essa vai precisar de duas pessoas dizendo sim, e vai demorar mais. Noêmia passa a ter mais uma coisa que pode dar errado com o nome dela. E Ataíde precisa avisar uma área que antes nem aparecia no caminho dele.

::: exercicio Pergunte de quem é
Você achou uma função usada por duas áreas, e nenhuma se diz dona. Ainda não houve erro. Escreva a mensagem às duas chefias, em até seis frases.
:::
::: solucao
Uma versão: "Ataíde e Noêmia, a função que conta noites é usada pela fatura e pela lista de limpeza. Hoje ela dá a mesma resposta às duas, e um pedido de uma muda o resultado da outra sem aviso. Vejam esta reserva: sexta às 15h até domingo às 16h. Que resposta cada um precisa dela? Se forem diferentes, separo em duas, e cada área confere os exemplos da sua, uns dez minutos por mudança. Se um de vocês não puder assumir essa conferência, prefiro saber agora e procurar outra pessoa da área."

**Correção, de 0 a 5.** Mostra o risco antes do estrago, sem procurar culpado (1). Usa um caso concreto que as duas pessoas entendem sem ler código (2). Diz quanto trabalho ser dono vai dar (1). Aceita o "não posso" e pede outro nome, em vez de registrar um dono de enfeite (1). Mensagem que pergunta "quem é o dono?" e para aí recebe no máximo 1.
:::

**Um degrau acima.** Uma principal procura funções com nome inocente e duas áreas atrás delas, e leva um exemplo a cada uma antes do próximo pedido. Quem dirige os hotéis pode reparar na segunda-feira. A primeira pergunta da gerente foi "de quem é?", com seis folgas perdidas em cima da mesa. Feita assim, ela ensina as áreas a não ter função nenhuma. Se a posse só é lembrada para distribuir culpa, a resposta sensata é sempre "não é minha".

## Quando os donos não querem a mesma coisa
O princípio supõe que dois donos têm pedidos separáveis. Há casos em que eles disputam **a mesma linha**. A tesouraria quer o desconto a partir de quatro aulas; a divulgação promete desconto a partir de três. Não existe corte que resolva isso, porque o conflito é sobre a regra, e não sobre o arquivo.

Nesses casos o código presta um serviço diferente: mostra que falta uma decisão. Guardar as duas regras em dois módulos esconde a briga e deixa o programa responder conforme o caminho. A saída é levar o conflito a quem pode decidir, registrar a decisão e manter um lugar só.

# agora
## Exercícios, do básico ao de qualificação
::: exercicio Um dono ou dois?
Para cada função, diga quantos donos existem e o que falta saber: (a) `cpf_valido(texto)`; (b) `email_de_boas_vindas(aluno)`, com texto e regra de quem recebe; (c) `gravar(aluno)`.
::: solucao
(a) Um. A regra é externa e só muda se o formato oficial mudar. Validar o tamanho e os dígitos são passos, e não donos. (b) Provavelmente dois: divulgação decide o texto, e secretaria decide quem recebe. Corte entre "quem recebe" e "o que está escrito". (c) Depende da organização. Se existe quem responda pelo armazenamento, é um dono. Se é detalhe interno, não há dono no sentido de Martin, e o critério de Parnas serve melhor: esconda o formato.
:::
:::

::: exercicio Suporte e confiança
Em dez pedidos, seis mudaram só a conta, dois mudaram conta e recibo e dois mudaram só o recibo. Calcule suporte e confiança da regra nos dois sentidos. O que você faria com os dois módulos?
::: solucao
```python rodar
def regra(historico, a, b):
    com_a = [p for p in historico if a in p]
    ambos = [p for p in com_a if b in p]
    return len(ambos) / len(historico), len(ambos) / len(com_a)


historico = [{"conta"}] * 6 + [{"conta", "recibo"}] * 2 + [{"recibo"}] * 2
for a, b in [("conta", "recibo"), ("recibo", "conta")]:
    suporte, confianca = regra(historico, a, b)
    print(
        a,
        "->",
        b,
        f"suporte {suporte:.2f} confiança {confianca:.2f}",
    )
```

O suporte é o mesmo, 2 em 10. A confiança muda: a conta arrasta o recibo em 25% das vezes, e o recibo arrasta a conta em 50%. A fração de pedidos conjuntos é $q = 0{,}2$. Com os preços do modelo de custo, o limiar era 50%, então manter separado compensa. Metade das mudanças do recibo ainda vem com mudança na conta; vale olhar esses dois pedidos para saber se o recibo está repetindo alguma regra dela.
:::
:::

::: exercicio Quando os testes ficam baratos
No modelo de custo, a equipe automatiza os testes e $v$ cai de 2 para 0,5, com $e = 1$ e $c = 1$. Qual é o novo limiar? O que isso diz sobre dividir em um projeto bem testado?
::: solucao
$q < 0{,}5/(0{,}5+1+1) = 0{,}2$. Só compensa dividir se menos de 20% dos pedidos forem conjuntos. Testes baratos diminuem um dos ganhos da divisão, o de poupar conferência. Sobram os ganhos que o modelo não conta, como duas pessoas trabalharem ao mesmo tempo sem se atrapalhar. O resultado contraria a intuição de que projeto bom é projeto muito dividido.
:::
:::

::: exercicio O efeito de um pedido novo
Prove que acrescentar um pedido ao histórico nunca aumenta o número de blocos da divisão mais fina, e diga de quanto ele pode diminuir.
::: solucao
Acrescentar um pedido só acrescenta linhas ao grafo. Duas funções ligadas por um caminho continuam ligadas, logo nenhuma componente se parte e o número não aumenta. Se o pedido novo toca funções de $k$ componentes diferentes, ele as une em uma, e as outras ficam como estavam. O número cai exatamente $k-1$. Se toca funções de uma componente só, cai zero.

A consequência é incômoda: sem limite mínimo de suporte e sem esquecer o passado, **o método só sabe juntar**. Um histórico longo tende a um bloco único. Por isso quem usa a técnica escolhe uma janela de tempo ou dá menos peso ao que é antigo.
:::
:::

::: exercicio Nível de qualificação: dono e história em conflito
Seja $\delta(f)$ o conjunto de donos de $f$. Chame uma partição de **pura** quando todas as funções de um bloco têm o mesmo $\delta$. (a) Descreva a partição pura mais grossa. (b) Dê a condição para existir uma partição pura que contenha $R$. (c) Interprete o caso em que ela não existe.
::: solucao
(a) Os blocos são as classes da relação "ter o mesmo $\delta$". Toda partição pura é um refinamento dela, porque cada bloco puro cabe em uma classe.

(b) Existe se, e somente se, em cada pedido $r \in R$ todas as funções têm o mesmo $\delta$. *Ida:* se $P$ é pura e contém $R$, cada $r$ está em um bloco, e o bloco tem um só $\delta$. *Volta:* se cada pedido tem um só $\delta$, cada linha do grafo liga funções de mesmo $\delta$; por indução no caminho, cada componente tem um só $\delta$. A partição em componentes é pura e, pelo teorema, contém $R$.

(c) Há pedidos que mudam funções de donos diferentes. Três explicações concorrem: a alteração estava embolada; uma função tem donos que ninguém registrou; ou existe uma regra de negócio que de fato pertence às duas áreas. As duas primeiras são erro de dado. A terceira é uma descoberta sobre a organização, e nenhuma partição a remove.
:::
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta:** no seu projeto, arquivos com mais donos quebram mais para quem não pediu a mudança?

1. Escolha os 30 arquivos mais alterados do último ano.
2. Para cada alteração, anote o grupo que pediu, a partir da tarefa ligada a ela. Peça a outra pessoa que repita a anotação em uma amostra de 50 e meça a concordância.
3. Para cada defeito relatado, anote quem sofreu e qual alteração o causou. Conte como **dano cruzado** o caso em que quem sofreu não foi quem pediu.
4. Compare a taxa de dano cruzado por alteração entre arquivos de um dono e de vários.
5. Compare de novo dentro de faixas de tamanho. O estudo de Sjøberg mostrou que tamanho e número de mudanças explicam quase toda a variação do esforço [@sjoberg2013]; sem esse controle, você pode estar medindo tamanho.

Com 30 arquivos, o resultado descreve o seu projeto. Ele não testa o princípio em geral.

# lembrar
## O que ainda se discute
**O princípio é uma definição ou um conselho?** A versão de 2014 pode ser contestada com um fato: mostre um pedido, de outro dono, que altera o módulo. A versão "um módulo deve fazer uma coisa só" não pode, porque sempre existe um nível em que o que o módulo faz tem um nome só. Ao revisar código, prefira a afirmação que admite resposta: "a divulgação pediu isto em março e a tesouraria pediu aquilo em maio".

**Quem é o dono quando não há organograma?** Em software aberto, o pedido vem de uma pessoa desconhecida. Em um produto com um modelo de aprendizado de máquina, parte das mudanças vem dos dados, e nenhuma pessoa pediu. O exemplo de Martin supõe uma empresa com diretorias [@martin2014]. Fora dela, a definição pede uma adaptação que os textos lidos para esta aula não fazem.

::: aberto Agrupar pelo histórico melhora mesmo a estrutura?
Marcos de Oliveira, em dissertação na UnB, testou a ideia de reorganizar sistemas segundo os grupos que mudam juntos. A conclusão foi que esses grupos não têm vantagem como unidade de módulo, embora revelem dependências escondidas e tenham coesão de conceito [@oliveira2015]. Silva, Valente e Maia usam grupos parecidos para avaliar a modularidade existente, e não para impor outra [@silva2015].

*Pergunta:* dividir pelo grupo que pede reduz o dano cruzado mais do que dividir pelo que muda junto? *Método:* em projetos que registram quem pediu, comparar as duas divisões em mudanças futuras que não entraram no cálculo. *Dado:* tarefas ligadas a alterações, com o grupo solicitante. *Ameaça:* o registro de quem pediu costuma existir em empresas mais organizadas, e a organização pode ser a causa do bom resultado.
:::

::: aberto O ganho percebido vira ganho medido?
O experimento com 100 participantes mediu percepção, com código lido em um questionário [@cabral2024]. *Pergunta:* a separação por dono reduz tempo e erro em uma mudança real? *Método:* sorteio entre duas versões do mesmo sistema e uma sequência de pedidos de donos alternados, medindo tempo e defeitos cruzados. *Ameaça:* em tarefas curtas, a versão junta leva vantagem, porque cabe na cabeça; o efeito esperado só aparece ao longo de vários pedidos.
:::

## O que faria esta aula mudar de ideia
Três resultados derrubariam partes do que foi dito aqui.

- Um experimento com mudanças reais em que a separação por dono não reduz dano cruzado, controlado o tamanho. Cairia a justificativa central.
- Uma medida só de estrutura que acertasse o número de donos em projetos variados. Cairia a afirmação de que a resposta não está no código.
- Um histórico em que pedidos conjuntos são a maioria e, mesmo assim, a divisão sai mais barata. O modelo de custo estaria errado em algum preço.

Enquanto isso, a regra de trabalho cabe em uma linha. Quando dois grupos diferentes pedirem mudança no mesmo lugar, corte entre as linhas de um e as do outro, com testes antes. Até lá, um lugar só serve bem.
