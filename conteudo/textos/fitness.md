# ideia
## O nome veio de um programa que precisava escolher
A expressão em inglês quer dizer "função de aptidão". Ela nasceu na **computação evolutiva**, um jeito de resolver problemas por tentativa. O programa cria muitas soluções, dá uma nota a cada uma, descarta as piores, embaralha as melhores e repete. A nota vem da função de aptidão. Sem ela, o programa não sabe o que é melhorar.

Neal Ford, Rebecca Parsons e Patrick Kua levaram o termo para a arquitetura de software em um livro de 2017. A página de exercícios do livro explica a troca: na computação evolutiva, a função resume o quanto uma solução está perto do objetivo; na arquitetura, ela faz uma **avaliação objetiva da integridade de alguma característica** do sistema [@katas]. O radar de tecnologia da empresa em que os três trabalhavam repetiu a definição no mesmo ano e acrescentou que cabem ali testes, métricas e monitores que já existem [@radar2017]. O livro é pago e não o lemos para esta aula. O que atribuímos a ele vem dessas páginas abertas.

A ideia de olhar uma medida desse jeito já circulava na engenharia de software. Mark Harman e John Clark defenderam, em 2004, que toda métrica pode ser vista como função de aptidão: além de avaliar um programa, ela pode **guiar a busca** por um melhor [@harman2004]. É a mesma metáfora com outro uso. Compare os dois.

| | na computação evolutiva | na arquitetura |
|---|---|---|
| quem cria as variações | o programa, ao acaso | pessoas, com intenção |
| o que a função devolve | uma nota | quase sempre passa ou falha |
| o que se faz com o resultado | as melhores soluções seguem | a mudança segue ou volta para conserto |
| o que acontece sem ela | a busca anda sem rumo | o sistema continua mudando, sem aviso |

A última linha guarda a diferença mais importante. No algoritmo, a função **puxa** para cima. Na arquitetura do dia a dia, ela **segura** para não cair. Uma regra que só sabe dizer "não importe o banco" nunca vai sugerir um desenho melhor. Quem espera evolução de uma lista de proibições pediu à metáfora mais do que ela dá. Esta leitura é da aula.

## Seis partes, e a que falta é quase sempre a última
"Avaliação objetiva da integridade" soa bem e deixa muito em aberto. Para usar, desmonte.

::: definicao Função de aptidão de arquitetura
Um conjunto de seis partes: uma **característica** que uma decisão quis proteger; uma **medida** que se calcula do sistema; um **escopo**, que diz onde medir; um **limite**, que separa passa de falha; um **momento** em que a medida é feita; e uma **resposta** combinada para quando falha.
:::

A definição é da aula, montada sobre a dos autores. As quatro primeiras partes cabem em código. As duas últimas são acordo entre pessoas. O programa do clube tem as quatro primeiras. Ele imprime "falha" e termina. Se ninguém combinou o que acontece depois, ele é um mural mais moderno.

Repare no papel da primeira parte. A lista `proibidos` não é a característica. A característica é "poder trocar o banco sem mexer na regra do ingresso". A lista é uma **medida substituta**: supomos que, sem o import, a troca continua possível. A suposição pode falhar. O ingresso pode guardar a data no formato que só aquele banco entende, sem importar nada. Uma regra verde diz que a medida está bem. A característica é outra conversa, e a [aula:goodhart] mostra o que acontece quando alguém confunde as duas de propósito ou por pressa.

## A prática é vinte anos mais velha que o nome
Em 1992, Dewayne Perry e Alexander Wolf escreveram o artigo que ajudou a fundar o estudo da arquitetura de software. Nele separaram dois problemas que hoje andam misturados [@perry1992, p. 43]:

- **Erosão** é o que resulta de **violar** a arquitetura. O exemplo deles é tirar uma parede que sustenta a casa.
- **Deriva** é o que resulta de **não ligar** para ela. O sistema não desaba. Ele perde coerência e fica difícil de adaptar.

O mesmo texto pede que se deixe claro o que sustenta e o que é enfeite [@perry1992, p. 44]. Esse conselho, de três décadas atrás, é o melhor critério que conhecemos para escolher regras. Automatize as paredes. Deixe a cor da tinta para a conversa.

Uma função de aptidão pega erosão, porque erosão quebra uma regra escrita. Ela quase nunca pega deriva, porque na deriva nenhuma regra foi quebrada. Cada mudança está certa sozinha, e o conjunto vai perdendo a forma. Guarde essa distinção: ela explica boa parte das decepções.

Três anos depois, Gail Murphy, David Notkin e Kevin Sullivan publicaram o **modelo de reflexão**, que virou a base de muita ferramenta de verificação [@murphy1995]. A pessoa desenha as caixas e setas em que acredita, escreve um mapa que liga arquivos a caixas, e o programa compara com as chamadas que existem no código. A comparação tem três resultados:

$$ \text{convergências} = H \cap S \qquad \text{divergências} = S \setminus H \qquad \text{ausências} = H \setminus S $$

$H$ são as setas do desenho, e $S$, as setas que o código mostra depois de passar pelo mapa. O programa do clube procura um tipo só, a divergência. As ausências aparecem quando a regra é "todo acesso *precisa* passar pela auditoria", e um `if` que procura imports proibidos nunca vai achá-las.

```svg alt="Dois conjuntos que se cruzam: o desenho e o código. Só no desenho fica a ausência; no meio, a convergência; só no código, a divergência" legenda="Três regiões. O programa desta aula vigia a da direita. A da esquerda precisa de outra regra, que procure o que deveria existir."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><circle cx="156" cy="124" r="92" fill="#1f3a5f" fill-opacity=".7" stroke="#6aaeff" stroke-width="2.5"/><circle cx="244" cy="124" r="92" fill="#43262a" fill-opacity=".6" stroke="#fb8b8b" stroke-width="2.5"/><text x="110" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">o desenho</text><text x="290" y="22" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">o código</text><text x="104" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">ausência</text><text x="200" y="112" font-size="15" text-anchor="middle" fill="#34d399">conver-</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#34d399">gência</text><text x="292" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">divergência</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15">a regra da aula vigia só a direita</text></svg>
```

Os autores contam dois usos que mostram o alcance. Em uma sessão de uma hora, um especialista comparou a ideia que tinha de um sistema Unix com um código de 250 mil linhas [@murphy1995, p. 19-20]. E um engenheiro da Microsoft calculou o modelo várias vezes ao dia, por quatro semanas, sobre o Excel, que passava de um milhão de linhas [@murphy1995, p. 24]. O segundo caso já tinha a repetição que hoje damos à esteira de entrega.

O que o nome de 2017 trouxe, então? Duas coisas, na nossa leitura. Juntou sob a mesma palavra a estrutura do código e as qualidades em produção, como tempo e segurança. E pôs a verificação na rotina de quem muda o sistema, no lugar da visita do auditor.

## Vizinhos que se confundem
- **Teste de unidade.** Confere se uma peça faz o que deve. A função de aptidão confere uma propriedade que atravessa peças. Os dois podem usar a mesma ferramenta.
- **Regra de estilo.** Nome de variável e tamanho de linha importam para a leitura. Se ninguém consegue dizer que decisão a regra protege, ela é estilo, e merece outro lugar e outra severidade.
- **Registro de decisão.** O [aula:adr] guarda o porquê. A regra guarda o "não pode". Um sem o outro envelhece mal: regra sem motivo vira superstição, motivo sem regra vira lembrança.
- **Requisito de qualidade.** O cenário mensurável vem antes, em [aula:atributos]. Sem ele, o limite é palpite.
- **Desvio aceito.** O que fazer com a violação que vai ficar por um tempo é o assunto de [aula:dividaregistro].
- **Os tipos.** Quando rodar, com que alcance e com limite fixo ou móvel fica para a próxima aula, [aula:tiposfitness]. Um conjunto pronto está em [aula:cincofitness].

## Duas regras boas podem brigar
A página dos autores dá o exemplo que justifica ter mais de uma função: guardar respostas prontas em memória melhora o tempo e pode, sem ninguém querer, piorar a segurança [@katas]. Vale fazer a conta desse exemplo.

O clube guarda por algum tempo a resposta de "esta pessoa pode entrar?". A regra de tempo pede resposta média de até 200 milissegundos, e os testes mostram que isso só acontece se a resposta ficar guardada por **10 minutos ou mais**. A regra de segurança diz que um ingresso cancelado deixa de valer em **até 5 minutos**. Os números são inventados.

Cada regra, sozinha, é razoável. Juntas, pedem um tempo que seja ao mesmo tempo maior que 10 e menor que 5. Não existe. O conjunto dos desenhos que cumprem as duas está vazio **dentro deste desenho**.

É aqui que as funções de aptidão prestam o melhor serviço, e ele não é segurar nada. Elas mostram, com número, que duas decisões registradas não cabem juntas. As saídas são três, e nenhuma é da máquina. Mudar o desenho, por exemplo avisando a memória quando um ingresso é cancelado. Afrouxar uma das regras, com o nome de quem aceitou. Ou admitir que uma delas nunca foi uma parede. Quem resolve a briga editando o limite até ficar verde escolheu a segunda saída sem contar a ninguém. Como pesar uma coisa contra a outra é o assunto de [aula:tradeoff].

## Nem toda regra merece ser regra
O direito discute há muito tempo quando escrever uma ordem precisa ("até 80 km/h") e quando deixar um princípio ("dirija com prudência"). Louis Kaplow resumiu a troca em 1992. A regra precisa costuma custar mais para **criar**. O princípio custa mais para **aplicar**, porque cada pessoa e cada juiz têm de interpretá-lo de novo. E, se a regra é barata de consultar, o comportamento tende a segui-la melhor. O preço é que ela erra nas bordas: pega o que não devia e deixa escapar o que devia [@kaplow1992].

Traduza para o clube. "Mantenha o domínio limpo" é princípio. "Nada em `dominio/` importa `sqlite3`" é regra. Escrever a segunda custou uma tarde. Aplicá-la custa um segundo por mudança. A primeira não custou nada e cobra dez minutos de conversa a cada revisão, com respostas diferentes conforme quem revisa.

Daí sai um critério que usaremos até o fim: **automatize o que se repete muito, tem borda clara e custa caro quando passa**. Se a situação aparece uma vez por ano, ou se a resposta certa depende do caso, a conversa sai mais barata e erra menos.

# imagine
## As solas mostram o que a chuteira tem, e não como a pessoa joga
**Onde acerta.** A trava de metal é visível, a resposta é sim ou não, e a conferência acontece **antes** do jogo. Uma boa regra de arquitetura tem as três qualidades. Quem confere na saída do campo só conta feridos.

**Onde engana.** Quem olha as solas na porta vê todas as solas. O verificador de código vê só o que aprendeu a reconhecer. Se alguém entra com uma trava de um metal que ele não conhece, ele diz "pode passar" com a mesma voz de sempre. O porteiro humano ao menos estranharia.

**O que esconde.** Alguém decidiu que metal não pode. Talvez o campo tenha mudado e a trava de metal hoje seja a mais segura. O porteiro não sabe disso, e quem está atrasado para o jogo não vai abrir essa discussão na porta. A analogia esconde duas perguntas: quem escreveu a regra, e a quem se reclama dela.

# preveja
## Achamos que ver o problema leva a consertá-lo
É a previsão mais comum de quem instala um verificador: "agora que aparece na tela, vão arrumar". A pesquisa a desmente em lugares muito diferentes.

Jacek Rosik e colegas acompanharam o desenvolvimento de um sistema comercial, usando o modelo de reflexão para achar os desvios. O sistema se afastou do desenho já na primeira construção. E achar as inconsistências **não foi suficiente** para que fossem removidas, na equipe pequena e informal que estudaram [@rosik2011]. É um caso só, e lemos o resumo. A direção, porém, se repete.

No Google, entre as tentativas de usar um analisador de Java, houve um mutirão. As pessoas examinaram 3.954 avisos, abriram um registro de defeito para 44% deles e consertaram **16%** [@sadowski2018, p. 61]. Muitos avisos eram verdadeiros. Só não eram importantes o bastante.

No Facebook, a equipe do analisador Infer entregou listas de 20 a 30 problemas às pessoas mais indicadas para resolvê-los. A taxa de conserto ficou perto de **zero**. Depois ligou **o mesmo analisador, com a mesma taxa de engano**, no momento em que a mudança era enviada para revisão. A taxa passou de **70%** [@distefano2019, p. 3 do manuscrito].

```svg alt="Duas barras: lista entregue fora do trabalho, conserto perto de 0%; aviso dentro da mudança, conserto acima de 70%" legenda="O analisador é o mesmo e erra o mesmo tanto. Só mudou o momento em que a pessoa recebe o aviso."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">lista entregue fora do trabalho</text><rect x="16" y="42" width="6" height="34" rx="3" fill="#fb8b8b"/><text x="34" y="65" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">perto de 0%</text><text x="16" y="112" font-size="15" text-anchor="start" fill="#a9b7c6">aviso dentro da mudança</text><rect x="16" y="124" width="259" height="34" rx="5" fill="#34d399"/><text x="286" y="147" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">mais de 70%</text><text x="200" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">parte dos avisos que foi consertada</text></svg>
```

As pessoas de lá deram duas razões. Uma é o esforço de trocar de assunto: um aviso sobre outra coisa obriga a guardar o que se tinha na cabeça e carregar o problema antigo. A outra é a relevância: o aviso fala do código que a pessoa acabou de escrever [@distefano2019, p. 3 do manuscrito]. São números da própria empresa, sobre defeitos de programa e não sobre arquitetura. Ainda assim, mudam a pergunta inicial. Antes de "o que vamos conferir?", pergunte "quem vai estar com esse código aberto quando o aviso chegar?".

## Achamos que toda violação é um erro de quem programou
João Brunet Monteiro estudou, no doutorado na Universidade Federal de Campina Grande, as regras de três sistemas e o que aconteceu com as violações delas [@monteiro2014, p. 64].

| sistema | violações achadas | exceções ou não tratadas |
|---|---|---|
| Eclipse, versões 3.4.2 a 3.5 | 372 | 64% |
| Eclipse, versões 4.2.2 a 4.3 | 229 | 99% |
| BeeFS | 142 | 71% |
| e-Pol | 246 | 68% |

A maioria não era problema para quem mantinha o sistema. O autor lê isso como sinal de que a regra escrita era geral demais. A coluna junta duas coisas, e convém não esquecer: no Eclipse, "não tratada" quer dizer que ninguém mexeu, e o estudo não pôde perguntar caso a caso se era aceitável.

A previsão honesta para a primeira rodada da sua regra, então, é: vai aparecer muita coisa, e uma parte grande vai ensinar que **a regra** estava errada.

## Achamos que quem viola não conhece a regra
Se fosse assim, um treinamento resolveria. O mesmo estudo reuniu 137 respostas sobre por que o código violador foi escrito. Uma resposta podia entrar em mais de uma categoria [@monteiro2014, p. 67]:

| causa citada | vezes |
|---|---|
| era o caminho mais fácil | 68 |
| não conhecia a regra | 25 |
| prazo | 23 |
| a peça estava no lugar errado | 18 |
| copiou de outro trecho | 14 |

O desconhecimento aparece, e fica bem atrás. O campeão é o caminho curto. Isso dá uma pista de projeto: a mensagem da regra que só diz "proibido" combate a causa número dois. A que diz "use `Vendas.registrar()` no lugar" combate a número um, porque deixa o caminho certo mais curto.

::: limite De onde vêm essas causas
São três sistemas em Java: o Eclipse, projeto aberto e enorme, e dois sistemas fechados e menores, um deles feito para a Polícia Federal brasileira. As respostas vieram de 24 pessoas [@monteiro2014, p. 52-53]. As causas são o que as pessoas **disseram**, e não o que se observou. Ninguém gosta de contar que não sabia. O número 25 pode ser baixo por isso.
:::

# rodar
## O import que chega por um atalho
O programa da aula olha um arquivo por vez e pergunta: você importa o banco? A decisão do clube, porém, diz que o domínio *não conhece* o banco. Conhecer pode ter intermediários. Veja um projeto em que cada módulo aparece com o que ele usa.

```python rodar
usa = {
    "dominio.ingresso": ["dominio.preco", "comum.datas"],
    "dominio.preco": [],
    "comum.datas": ["comum.config"],
    "comum.config": ["sqlite3"],
    "banco.vendas": ["dominio.ingresso", "sqlite3"],
}


def caminho(inicio, alvo):
    fila, vistos = [[inicio]], {inicio}
    while fila:
        trilha = fila.pop(0)
        for prox in usa.get(trilha[-1], []):
            if prox == alvo:
                return trilha + [prox]
            if prox not in vistos:
                vistos.add(prox)
                fila.append(trilha + [prox])


for modulo in usa:
    if modulo.startswith("dominio."):
        direto = "sqlite3" in usa[modulo]
        achado = caminho(modulo, "sqlite3")
        print(modulo)
        print("  direto:", "falha" if direto else "passa")
        print("  caminho:", " > ".join(achado or ["nenhum"]))
```

A regra direta aprova `dominio.ingresso`. O caminho mostra que ele depende do banco por três passos: usa as datas, que usam a configuração, que abre o banco. Trocar o banco vai quebrar a venda de ingressos, e o verificador disse que estava tudo certo.

Há duas saídas. Uma é procurar caminhos, como o programa acima faz. A outra é mais barata e pede uma ideia: dar um **andar** a cada módulo.

::: teorema Se cada passo desce, nenhum caminho sobe
Dê a cada módulo $m$ um número $r(m)$, o andar. Suponha que toda dependência direta $m \to n$ respeite $r(n) \le r(m)$. Então todo módulo alcançável a partir de $m$, por qualquer caminho, está em um andar menor ou igual a $r(m)$.
:::

::: demonstracao
Por indução no número de passos do caminho. Com zero passos, o módulo é o próprio $m$, e $r(m) \le r(m)$. Suponha que valha para caminhos de $k$ passos e tome um de $k+1$: ele vai de $m$ a um certo $p$ em $k$ passos e dá mais um, $p \to n$. Pela hipótese, $r(p) \le r(m)$. Pela regra, $r(n) \le r(p)$. Logo $r(n) \le r(m)$.
:::

A consequência prática é grande. Se o banco está em um andar **acima** do domínio, e todas as setas diretas descem ou ficam no mesmo andar, nenhum caminho do domínio chega ao banco. Conferir passo a passo passa a ser suficiente, sem busca.

A condição que todo mundo esquece é a palavra "cada". No exemplo, `comum` não tinha andar. Dê a ele o número que quiser e veja: se `comum` fica acima do domínio, a seta `dominio.ingresso` → `comum.datas` sobe, e a regra pega. Se fica no andar do domínio ou abaixo, a seta `comum.config` → `sqlite3` sobe, e a regra pega ali. **Não existe andar para `comum` que esconda o desvio.** O que o escondia era não ter andar nenhum. Por isso, a primeira verificação de um conjunto de regras deveria ser: todo módulo pertence a algum grupo?

```svg alt="Quatro andares: banco no topo, domínio no meio; uma seta desce do domínio para comum, e outra sobe de comum até o banco, marcada em vermelho" legenda="Siga as setas a partir do domínio. A primeira desce e é permitida. A que sai de comum sobe até o banco, e é ela que a regra dos andares apanha."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="70" y="20" width="200" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="51" font-size="15" text-anchor="middle" fill="#e6edf3">banco (andar 2)</text><rect x="70" y="112" width="200" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="170" y="143" font-size="15" text-anchor="middle" fill="#e6edf3">domínio (andar 1)</text><rect x="70" y="204" width="200" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="170" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">comum (andar ?)</text><path d="M170 164V194" stroke="#34d399" stroke-width="3"/><path d="M170 203l-7 -12h14z" fill="#34d399"/><text x="184" y="188" font-size="15" text-anchor="start" fill="#34d399">desce: pode</text><path d="M272 229H330V45H284" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 5"/><path d="M273 45l12 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M272 229H330V45H284"/></circle><text x="342" y="132" font-size="15" text-anchor="start" fill="#fb8b8b">sobe:</text><text x="342" y="152" font-size="15" text-anchor="start" fill="#fb8b8b">falha</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">qualquer andar para comum denuncia uma seta</text></svg>
```

Pastas com nome `comum`, `util` e `compartilhado` são as candidatas naturais a ficar sem andar. Todos as usam, ninguém é dono, e a dependência proibida passa por elas sem pedir licença. A história das camadas e o que fazer quando uma precisa pular a outra está em [aula:camadas].

## O que dá para acreditar quando sai verde
Verde quer dizer "não achei". Quanto isso vale depende de quão bem a ferramenta procura, e esse número foi medido.

Leo Pruijt e colegas testaram dez ferramentas de verificação de arquitetura em Java. Montaram um programa com 34 tipos de dependência e contaram quantas cada uma via. Na média, viam **77%**. Em um módulo de um programa real, o FreeMind, as ferramentas acusaram em média **72%** das dependências que violavam a regra [@pruijt2017, p. 273]. A melhor delas deixou passar 18 de 109. A pior, 46 [@pruijt2017, p. 306].

O que isso faz com a confiança? Suponha que você ache tão provável haver violação quanto não haver, e que a ferramenta veja cada uma com chance de 72%, uma independente da outra. A regra de Bayes diz quanto resta de dúvida depois do verde.

```python rodar
def verde(restantes, acha):
    return (1 - acha) ** restantes


def crenca(antes, restantes, acha):
    calado = antes * verde(restantes, acha)
    return calado / (calado + 1 - antes)


print("violações   sai verde   depois do verde")
for quantas in [1, 2, 5]:
    v = verde(quantas, acha=0.72)
    c = crenca(0.5, quantas, acha=0.72)
    print(f"{quantas:9} {v:11.1%} {c:17.1%}")
print("um tipo que a ferramenta não vê:")
print(f"{5:9} {verde(5, 0):11.1%} {crenca(0.5, 5, 0):17.1%}")
```

Leia a primeira linha. Se há uma violação só, a ferramenta sai verde em 28% das vezes, e a dúvida cai de 50% para 22%. Melhorou, e está longe de zero. Com cinco violações, o verde quase não acontece: a ferramenta falha em ver alguma, e dificilmente falha em ver todas.

A última linha é a que importa. Quando as violações são todas de um **tipo** que a ferramenta não reconhece, cinco são tão invisíveis quanto uma, e o verde não ensina nada. A dúvida entra em 50% e sai em 50%. Os enganos reais são assim: não vêm sorteados, vêm em bloco. O estudo achou dez tipos difíceis, ligados a herança e a classes internas, e nos cinco programas abertos examinados eles somavam pelo menos 47% das dependências [@pruijt2017, p. 306].

::: limite O que o cálculo não diz
Os 50% de partida e a independência são escolhas da aula. Os testes foram feitos em Java e com versões de ferramentas de mais de dez anos atrás. O 72% serve para mostrar a forma do raciocínio. Para a sua ferramenta, o número é outro, e a seção "Linha a linha" mostra como começar a medi-lo.
:::

## "Estamos 97% conformes" pode querer dizer três coisas
Painéis de conformidade mostram uma porcentagem, e ela esconde uma escolha: porcentagem **de quê**? Um sistema inventado tem 40 módulos, mil dependências e 10 regras. Há 30 violações, todas em 3 módulos, e todas da mesma regra.

| o que se divide | conta | índice |
|---|---|---|
| dependências sem violação | 970 de 1.000 | 97% |
| módulos sem violação | 37 de 40 | 92,5% |
| regras sem violação | 9 de 10 | 90% |

Os três são verdadeiros. O primeiro é o mais comum e o mais fácil de melhorar sem fazer nada. Escreva mil dependências novas e inocentes, sem tocar nas 30 antigas: o índice vai a 98,5%. O sistema cresceu, e a doença continua do mesmo tamanho. Knodel usa esse tipo de índice em seus casos, e tem o cuidado de dar também a quantidade: o produto com 72,7% de conformidade tinha mais de 2 mil violações [@knodel2011, p. 14].

Se for mostrar um número só, mostre uma **contagem**: violações de parede sem registro. Ela tem um alvo natural, o zero. Não melhora quando o sistema engorda. E cada unidade dela é um arquivo com nome, que alguém pode abrir.

## Quanto custa esperar para saber
A opção recusada na aula era revisar a cada três meses. Um modelo pequeno mostra de que tamanho é a diferença. Nasce uma violação a cada cinco dias. Consertá-la no ato leva meio dia. Cada dia que ela fica no código, outras partes se apoiam nela, e o conserto cresce um décimo de dia. São números inventados.

```python rodar
def simular(espera, dias=360):
    abertas, gasto = [], 0.0
    for dia in range(1, dias + 1):
        if dia % 5 == 0:
            abertas.append(dia)
        if dia % espera == 0:
            for nasceu in abertas:
                gasto += 0.5 + 0.1 * (dia - nasceu)
            abertas = []
    return gasto


base = simular(5)
print("confere a cada   dias de conserto   vezes a base")
for espera in [5, 30, 90, 180]:
    gasto = simular(espera)
    print(f"{espera:9} dias {gasto:15.0f} {gasto / base:16.1f}")
```

De três em três meses, o conserto custa 9,5 vezes o de quem confere sempre. A conta fechada explica por quê. Se o conserto custa $a + b\,t$ para uma violação com $t$ dias, e a revisão acontece a cada $T$ dias, a idade média é perto de $T/2$, e o custo médio fica perto de $a + b\,T/2$. O preço de nascer, $a$, você paga de qualquer jeito. O resto é aluguel da espera, e **cresce em proporção ao intervalo**.

O parâmetro que decide é $b$, o quanto a violação se enraíza. Uma pessoa entrevistada por Nour Ali e colegas descreveu esse $b$ sem fórmula: é como puxar um fio de um suéter velho e ver a peça inteira vir junto, porque tudo depende de tudo [@ali2018, p. 239]. Se $b$ é zero, revisar uma vez por ano custa o mesmo que revisar sempre. Regras sobre coisas que **não** se enraízam, como o nome de um arquivo, não precisam de pressa.

Há medida de quanto pesa a estrutura violada? Jens Knodel pôs pessoas diante da mesma tarefa em duas versões do mesmo programa, uma fiel à arquitetura e outra cheia de violações. Somadas três rodadas, quem recebeu a versão violada gastou em média 112 minutos, e quem recebeu a outra, 55. As respostas do primeiro grupo saíram 70% corretas, contra 99% [@knodel2011, p. 19]. As rodadas tiveram 4, 8 e 16 pessoas, a maioria estudantes, com um programa só [@knodel2011, p. 18]. Na rodada feita com profissionais, a diferença de tempo foi bem menor: 103 contra 88 minutos.

::: experimento Meça o seu "b"
Pegue as três últimas violações que alguém consertou. Para cada uma, ache no histórico o dia em que nasceu e o tamanho do conserto em arquivos tocados. Três pontos não provam nada. Mostram se vale a pena olhar os próximos vinte.
:::

# linhas
## A ficha que o programa não mostra
O código da aula tem dezessete linhas, e a regra completa tem mais. Preencha o que falta antes de ligar a verificação para os outros.

::: exemplo Regra 1 do clube, a ficha inteira
**Decisão que ela protege.** Registro 7: poder trocar o banco sem mexer nas regras do ingresso.

**O que se mede.** Imports, diretos e por caminho, de `sqlite3` ou `requests` a partir de `dominio/`.

**O que ela não mede.** Nome de módulo montado durante a execução; formato de data que só aquele banco entende; tabela lida por dois programas.

**Limite.** Zero violações sem registro de desvio.

**Quando roda.** Em toda mudança, antes de ela entrar. Leva dois segundos.

**O que a mensagem diz.** "`dominio/ingresso.py` importa `sqlite3`. O domínio não conhece o banco (registro 7). Use `Vendas.registrar()`. Se a regra não serve para este caso, fale com Dalva."

**Quem cuida.** Dalva mantém a regra. Qualquer pessoa do time pode propor mudança.

**Como sabemos que ela funciona.** Sete casos de controle, rodados junto com ela.

**Quando ela morre.** Se o registro 7 for substituído, a regra sai no mesmo dia.
:::

A linha da mensagem carrega mais do que parece. Ela junta o fato, o motivo, o caminho certo e uma pessoa. As tabelas de "Preveja" mostraram que a causa mais citada de violação é o caminho fácil. Uma mensagem que ensina o caminho certo trabalha contra a causa principal. As equipes do Google chegaram a critério parecido para os avisos que mostram na revisão de código: qualquer pessoa entende, o aviso diz como consertar, e no máximo 10% deles são inúteis para quem lê [@sadowski2018, p. 62].

Vale guardar a definição de "inútil" que eles usam. Um aviso conta como engano se a pessoa **não fez nada de bom com ele**, ainda que estivesse tecnicamente certo [@sadowski2018, p. 59]. Quem julga é quem lê, e não quem escreveu a regra.

Uma regra nova em um sistema antigo encontra um estoque de violações. Há duas ferramentas para isso, já explicadas em outras aulas: congelar as antigas e barrar só as novas, em [aula:camadas], e a catraca que só deixa o total descer, em [aula:dividaregistro]. Escolha uma antes do primeiro dia. Ligar uma regra que nasce vermelha ensina, logo na estreia, que vermelho é normal.

## Nenhum verificador acerta sempre, e isso se prova
Seria bom ter um programa que lesse qualquer código e respondesse, sem errar: "quando isto rodar, vai importar o banco?". Ele não existe. Não por falta de esforço.

::: teorema Não há verificador perfeito do que acontece na execução
Não existe programa $V$ que receba qualquer programa em Python, sempre termine e sempre responda certo se a execução dele chega a importar `sqlite3`.
:::

::: demonstracao
Suponha que $V$ exista. Tome um programa $Q$ qualquer, sem entrada. Escreva outro, $P_Q$, com duas partes: a primeira **simula** $Q$ passo a passo, dentro de um interpretador que nunca importa nada de verdade; a segunda, que só começa se a simulação terminar, é a linha `import sqlite3`.

Se $Q$ termina, $P_Q$ chega à segunda parte e importa o banco. Se $Q$ nunca termina, $P_Q$ fica preso na simulação e não importa. Então perguntar a $V$ se $P_Q$ importa o banco é perguntar se $Q$ termina. $V$ responderia sempre, e certo, se um programa qualquer termina. Sabe-se, desde Turing, que nenhum programa faz isso. Logo $V$ não existe.
:::

O argumento serve para quase tudo que se queira saber sobre o comportamento de programas. O resultado geral leva o nome de Henry Rice, que o publicou em 1953 [@rice1953].

::: lema Os erros não acabam
Todo verificador que sempre termina e sempre responde erra em infinitos programas.
:::

::: demonstracao
Suponha que errasse só em um número finito. Poríamos esses programas em uma tabela, com a resposta certa ao lado. O verificador novo olharia a tabela e, se o programa não estivesse lá, usaria o antigo. Ele acertaria sempre, e o teorema diz que isso não existe.
:::

Remendar caso a caso, portanto, nunca chega ao fim. O que se pode fazer é **escolher o lado do erro**.

| escolha | o que sai | quando convém |
|---|---|---|
| na dúvida, acusa | alarme falso: código certo é barrado | o dano é grave e sem volta, como dado pessoal exposto |
| na dúvida, deixa passar | silêncio falso: desvio aprovado | o dano se conserta depois, e a paciência da equipe é curta |
| na dúvida, **pergunta** | um aviso separado: "não consegui decidir" | quase sempre, e quase ninguém oferece |

Há também uma saída lateral, e é a que o programa do clube usa. Troque a pergunta. "O que vai acontecer na execução?" não tem resposta garantida. "Existe um nó `Import` com este nome no texto?" tem, porque o texto é finito e a árvore também. A regra vira uma regra **sobre a escrita**, e não sobre o comportamento. É honesta se a ficha disser isso. Para fechar o buraco, muitas equipes proíbem também a construção que confunde: "em `dominio/`, nada de `__import__` nem de `importlib`". O que não se consegue analisar, não se permite escrever ali.

```svg alt="Um eixo com dois erros opostos: à esquerda alarme falso, à direita silêncio falso; no meio, a dúvida declarada" legenda="Todo verificador automático erra para algum lado. A escolha é qual erro custa menos, e se a dúvida será dita em voz alta."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M200 186L172 214H228z" fill="#334155"/><path d="M40 92L360 92" stroke="#94a3b8" stroke-width="4"/><path d="M200 92V188" stroke="#94a3b8" stroke-width="4"/><rect x="12" y="104" width="148" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="86" y="128" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">alarme falso</text><text x="86" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">barra o certo</text><rect x="240" y="104" width="148" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="314" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">silêncio falso</text><text x="314" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">aprova o desvio</text><rect x="112" y="20" width="176" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="42" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">dúvida declarada</text><text x="200" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">“não decidi”</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">nenhum ajuste zera os dois lados</text></svg>
```

## Quem confere o verificador
A aula deu a regra: teste com um caso que deveria falhar. Um caso é pouco. Três famílias cobrem os enganos mais comuns.

- **Deve falhar.** Todas as formas de escrever o que é proibido.
- **Deve passar.** Coisas parecidas e permitidas. Sem elas, um verificador que acusa tudo parece ótimo.
- **Deve reclamar que não olhou.** A regra aplicada a nada.

```python rodar
import ast


def regra(arquivos, pasta, proibido):
    olhados, achados = 0, []
    for caminho, texto in arquivos.items():
        if not caminho.startswith(pasta):
            continue
        olhados += 1
        for no in ast.walk(ast.parse(texto)):
            nomes = []
            if isinstance(no, ast.Import):
                nomes = [i.name for i in no.names]
            elif isinstance(no, ast.ImportFrom):
                nomes = [no.module or ""]
            for nome in nomes:
                if nome.split(".")[0] == proibido:
                    achados.append(caminho)
    if olhados == 0:
        return "erro: nenhum arquivo olhado"
    return "falha" if achados else "passa"


casos = {
    "import simples": "import sqlite3",
    "from import": "from sqlite3 import connect",
    "submódulo": "import sqlite3.dbapi2",
    "apelido": "import sqlite3 as s",
    "só no comentário": "# import sqlite3",
    "nome parecido": "import sqlite3_falso",
    "nome montado": "__import__('sql' + 'ite3')",
}
for nome, texto in casos.items():
    projeto = {"dominio/a.py": texto}
    print(f"{nome:17}", regra(projeto, "dominio/", "sqlite3"))
mudou = {"nucleo/a.py": "import sqlite3"}
print("pasta renomeada  ", regra(mudou, "dominio/", "sqlite3"))
```

As quatro primeiras linhas são os casos que devem falhar, e falham. As duas seguintes devem passar, e passam. A sétima é o buraco que o teorema prometeu: o nome é montado na hora, a regra diz "passa", e a ficha precisa confessar.

A última linha é a mais traiçoeira na vida real. Alguém renomeou a pasta de `dominio` para `nucleo`. Nenhum arquivo começa mais com `dominio/`, a lista de violações fica vazia, e lista vazia parece sucesso. Em lógica, "todo elemento de um conjunto vazio obedece" é verdade. Na esteira, essa verdade é um alarme desligado que mostra luz verde. O programa se protege contando o que olhou.

Os autores do ArchUnit, uma ferramenta de regras para Java, tomaram a mesma decisão: por padrão, a biblioteca **proíbe** que uma regra seja avaliada sobre um conjunto vazio de classes [@archunit, seção 10.4]. Se a sua ferramenta não faz isso, escreva você: conte os arquivos e falhe quando a conta der zero.

## Uma regra que nunca falha está obedecida ou está cega?
Doze meses de luz verde têm duas explicações opostas, e o histórico não as separa. Ou a equipe respeita a decisão, ou a regra não enxerga. É preciso provocar.

**Plante.** Em um ramo de teste, escreva dez violações de propósito, de formas diferentes, e conte quantas a regra acusa. Peça que outra pessoa as escreva: quem fez a regra conhece os casos que ela pega. Se oito forem acusadas, a estimativa é 80%, e a amostra pequena deixa uma margem larga, de cerca de 49% a 94%. Já é muito mais do que se sabia.

**Conte duas vezes.** Quem estima peixes em um lago usa um truque que serve aqui. Pesca, marca, devolve e pesca de novo. A parte marcada da segunda pesca diz quanto do lago a primeira alcançou.

Faça o mesmo com a regra e uma pessoa. A regra acha $a = 30$ violações. Uma pessoa, sem ver a lista, lê o código e acha $b = 20$. Doze estão nas duas listas, $c = 12$. Das 20 que a pessoa achou, a regra conhecia 12, ou 60%. Se esse é o alcance da regra no conjunto todo, então as 30 que ela achou são 60% do total $N$:

$$ \frac{a}{N} \approx \frac{c}{b} \quad\Rightarrow\quad N \approx \frac{a\,b}{c} = \frac{30 \times 20}{12} = 50 $$

Conhecidas, até aqui, são $30 + 20 - 12 = 38$. Faltariam perto de 12 que ninguém viu.

::: limite Quando o truque engana
A conta supõe que a regra e a pessoa erram de forma independente. Em geral não erram: o que é difícil para uma costuma ser difícil para a outra. Nesse caso as duas listas se parecem demais, $c$ sai grande e $N$ sai **pequeno**. Leia o 50 como piso provável, e não como contagem.
:::

## A deriva não quebra regra nenhuma
Perry e Wolf separaram erosão de deriva, e a regra de zero ou um só pega a primeira. O que se faz com a segunda?

Um limite não serve, porque nenhum valor é errado sozinho. Serve olhar a **direção**. Conte uma vez por mês quantos módulos cada módulo usa, em média, e quantos o domínio usa. Não ponha limite. Ponha uma pergunta: "subiu três meses seguidos; o que mudou?".

A resposta pode ser boa. O sistema ganhou uma função nova, e as ligações vieram com ela. Pode ser que ninguém saiba explicar, e aí está a deriva, vista cedo. O número não acusa. Ele chama a conversa que ninguém teria marcado. Um cuidado: se ele virar meta, as pessoas juntarão módulos para baixar a contagem, e o desenho piora com o gráfico melhorando.

## "Não pode" ou "só pode": a forma da frase decide quem fica de fora
A regra do clube é uma lista de proibidos: `sqlite3` e `requests`. Amanhã alguém instala `psycopg`, outro banco. O nome não está na lista, e o domínio passa a conhecer um banco com luz verde.

A forma contrária é a lista de permitidos: em `dominio/`, só pode importar `datetime`, `decimal` e o próprio domínio. O que é novo entra como **suspeito**. O que é novo na lista de proibidos entra como **inocente**.

| | lista de proibidos | lista de permitidos |
|---|---|---|
| módulo que ninguém previu | passa | falha |
| erro típico | silêncio falso | alarme falso |
| trabalho | lembrar de cada perigo | liberar cada novidade boa |
| combina com | partes que mudam muito | o núcleo, que deveria mudar pouco |

Brunet Monteiro viu as duas nos sistemas que estudou. No total, "não pode depender de" era a forma preferida. Nos dois sistemas menores, as equipes escolheram também "só pode depender de", porque era mais curto descrever as poucas ligações permitidas [@monteiro2014, p. 59]. A mesma pesquisa deixa uma frase que vale como tom de voz: as regras existiam para **guiar** quem programa, e não para culpar [@monteiro2014, p. 61].

O tamanho do alvo também conta. O Eclipse tinha 838 regras, muitas sobre uma única classe, e 133 violações na contagem por tipo de regra. O e-Pol tinha 24 regras, quase todas sobre pacotes inteiros, e 246 violações [@monteiro2014, p. 59, 62]. A comparação não é limpa: o Eclipse conferia as próprias regras havia cinco anos, e o e-Pol nunca tinha conferido. As duas explicações, regra mais fina e hábito mais antigo, cabem nos números.

## Uma regra que não lê código
O ponto cego mais caro da verificação de imports é o banco de dados. Dois programas que nunca se importam podem depender da mesma tabela. Todos os 19 profissionais ouvidos por Ali e colegas se queixaram de que olhar só o código-fonte é pouco [@ali2018, p. 242].

A saída é usar outra fonte de fatos. O próprio banco costuma guardar as consultas que recebeu. Com essa lista, a regra "cada tabela pertence a um programa" vira uma contagem.

```python rodar
import re

consultas = {
    "ingressos": ["insert into venda values (1)", "select preco from evento"],
    "portaria": ["select * from venda where lido = 0", "insert into catraca values (7)"],
    "agenda": ["update evento set hora = '19h'", "select * from evento"],
}
padrao = r"\b(?:from|join|into|update)\s+(\w+)"
quem_usa = {}
for programa, textos in consultas.items():
    for texto in textos:
        for tabela in re.findall(padrao, texto.lower()):
            quem_usa.setdefault(tabela, set()).add(programa)
for tabela, programas in sorted(quem_usa.items()):
    nomes = ", ".join(sorted(programas))
    estado = "falha" if len(programas) > 1 else "passa"
    print(f"{tabela:8} {estado}  {nomes}")
```

`evento` e `venda` são de dois donos. Nenhum import denunciaria isso. O programa tem os seus buracos: uma consulta montada em pedaços escapa, uma visão esconde a tabela de baixo, e a lista só contém o que **rodou** no período. A ficha dele é outra. Duas regras fracas em lugares diferentes veem mais do que uma regra forte em um lugar só.

## De onde saem as regras
Uma regra pode vir de três lugares, e cada um tem um defeito próprio.

**De quem decidiu.** É o melhor começo, porque traz o motivo. O defeito é que a pessoa descreve o sistema de que se lembra. Entre as causas de violação do estudo de Campina Grande está a peça que morava na pasta errada: o acesso era legítimo, e a casa da classe é que não era [@monteiro2014, p. 69].

**Do próprio código.** Cristiano Maffort, em tese na Universidade Federal de Minas Gerais, propôs heurísticas que olham o código e o histórico dele e apontam o que foge do padrão. Em dois sistemas de informação de grande porte, elas indicaram 539 violações, com acerto de 62,7% e 53,8% [@maffort2014]. Quase metade dos apontamentos não era violação. Como fonte de **perguntas** para quem conhece o sistema, é uma ajuda enorme. Como regra automática, seria um gerador de barulho.

**De quem sofreu.** O incidente do mês passado aponta uma parede. O defeito é proteger para sempre contra o último acidente, e nunca contra o próximo.

Uma sessão de uma hora junta as três. Leve o registro de decisões, uma lista de esquisitices tirada do código e os dois últimos incidentes. Para cada candidato, pergunte: que decisão isto protege? Já foi quebrada? Quanto custou? Fique com a que tiver as três respostas.

Sérgio Miranda mostra o que se ganha quando a conversa acontece com o código na mesa. A ferramenta dele, para Ruby, achou **48 violações que os arquitetos desconheciam** em três sistemas reais [@miranda2017]. Ruby decide os tipos na hora de rodar, e a ferramenta precisa adivinhá-los. A adivinhação recuperou em média 44% do que a observação da execução mostrava. É a mesma lição do teorema, agora com número.

# quebre
## A comparação que escondeu o desvio
O falso verde da aula vem de uma forma de escrever que o programa não conhecia. Há um falso verde mais fino, em que o programa vê tudo e **resume** demais.

No caso comercial que Rosik e colegas acompanharam, o modelo de reflexão achou desvios e também **escondeu** alguns. Os autores dizem que isso contradiz a boa fama da técnica [@rosik2011]. O resumo não conta o mecanismo. Um candidato, que é leitura da aula, está no próprio desenho do método.

A comparação trabalha com setas entre caixas. Se o desenho permite que `vendas` use `domínio`, uma chamada certa e outra errada entre as duas viram a **mesma** seta, com o número 2 ao lado. A seta estava prevista, então a cor é de convergência. A chamada errada desaparece dentro da permissão.

```svg alt="Duas caixas, vendas e domínio, ligadas por uma seta verde com o número 2; abaixo, a mesma seta aberta em duas chamadas, uma permitida e outra que fura a porta combinada" legenda="Em cima, o que o relatório mostra. Embaixo, o que há dentro da seta. A permissão entre caixas não diz por qual porta entrar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">no relatório</text><rect x="14" y="36" width="100" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">vendas</text><rect x="286" y="36" width="100" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="336" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">domínio</text><path d="M116 60H272" stroke="#34d399" stroke-width="4"/><path d="M284 60l-13 -7v14z" fill="#34d399"/><text x="196" y="50" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">2</text><path d="M14 108H386" stroke="#334155" stroke-width="2"/><text x="14" y="134" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">dentro da seta</text><rect x="14" y="150" width="92" height="104" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="60" y="207" font-size="15" text-anchor="middle" fill="#e6edf3">vendas</text><rect x="286" y="146" width="100" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">público</text><rect x="286" y="212" width="100" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="336" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">interno</text><path d="M108 169H272" stroke="#34d399" stroke-width="3"/><path d="M284 169l-12 -6v12z" fill="#34d399"/><text x="192" y="160" font-size="15" text-anchor="middle" fill="#34d399">combinado</text><path d="M108 235H272" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M284 235l-12 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M108 235H272"/></circle><text x="192" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b">fura a porta</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">a permissão larga pinta os dois de verde</text></svg>
```

O remédio é escrever a permissão mais estreita que a equipe consiga manter: `vendas` pode usar `dominio.publico`, e não `dominio` inteiro. Regra larga é barata e cega. Regra estreita enxerga e dá trabalho a cada mudança honesta. Não existe ajuste que dê as duas coisas.

## O número de 60% merece uma segunda leitura
Quem defende a conferência imediata cita um experimento de Jens Knodel. Seis equipes construíram um sistema por 35 dias. Três recebiam aviso na hora em que violavam a arquitetura. Essas três causaram cerca de **60% menos violações** [@knodel2011, p. 134]. É o melhor experimento que encontramos sobre o assunto, e o próprio autor descreve os limites com franqueza. Abra a caixa.

- Eram **19 estudantes** em um curso prático, e um sistema de 4.377 linhas [@knodel2011, p. 125].
- Cada equipe fazia uma parte **diferente**. Três das partes eram bibliotecas, quase sem setas para fora, e tiveram zero violação do começo ao fim, com exceção de uma nos últimos dias. Todas as violações do grupo sem aviso vieram de **uma só** equipe, a da tela [@knodel2011, p. 127].
- O uso da ferramenta não era obrigatório [@knodel2011, p. 132].
- Quem usou achou, no questionário, que ela **não ajudou** a melhorar o programa [@knodel2011, p. 131].

O segundo item é o mais sério. Compara-se, na prática, a equipe da tela com as equipes do controlador e da sincronização. Telas costumam depender de tudo. Se a tela tivesse caído no outro grupo, o resultado poderia se inverter.

Dá para pôr um número nesse desconforto. Há 20 maneiras de dividir seis equipes em três e três. Mesmo que as três com aviso tivessem ficado com os três menores resultados, a chance de isso acontecer por sorteio, sem efeito nenhum, seria de 1 em 20. **Nenhum** resultado possível desse desenho daria evidência mais forte do que essa. A conta é nossa.

O efeito pode ser real. O salto de 0% para 70% do Facebook aponta para o mesmo lado, com muito mais gente e outro tipo de defeito. O que não se pode é escrever "reduz violações em 60%" em uma proposta. O que se pode escrever: "há indícios de que avisar cedo ajuda; vamos medir aqui".

## Cinco tentativas, uma adoção
Andrea Caracciolo e colegas entrevistaram 14 profissionais de quatro empresas suíças e depois tentaram pôr um verificador em uso em cinco projetos. O artigo conta também os fracassos, o que é raro [@caracciolo2016, p. 3-9].

| projeto | o que aconteceu |
|---|---|
| plataforma de ensino, aberta | adotado e integrado à esteira |
| transportes, equipe de mais de 30 | instalado em máquinas isoladas |
| transportes, equipe do arcabouço comum | recusado, mesmo com violações novas à vista |
| consultoria pública | a empresa foi comprada antes do contrato |
| seguros | não responderam depois da primeira reunião |

O terceiro caso ensina mais que o primeiro. O verificador achou 18 ciclos de dependência onde a ferramenta que eles pagavam achava 3. A equipe olhou, entendeu e preferiu deixar como estava. O jeito dela era reagir a problemas relatados, e um programa que procura problemas o dia todo contrariava esse jeito [@caracciolo2016, p. 5]. Achar mais não convence quem não pediu para achar.

O caso que deu certo teve três escolhas que qualquer time pode copiar. O tempo de análise caiu de horas para minutos. O relatório passou a mostrar só as violações **da última versão**, para não afogar ninguém [@caracciolo2016, p. 8]. E as regras eram escritas em uma linguagem que todos liam, o que levou gente de fora a propor as suas.

Houve uma quarta escolha, mais arriscada: um placar de quem removia mais violações. Uma pessoa contou que o placar a motivou a limpar os módulos dela [@caracciolo2016, p. 9]. Funcionou ali, em um projeto aberto, por algum tempo. Antes de copiar, leia a [aula:goodhart]. Em um placar, dividir uma violação em três e consertar as três rende mais que não criar nenhuma.

## Três tentativas com um analisador que funcionava
O artigo das ferramentas do Google conta por que um bom analisador de Java não pegou ali, em três tentativas [@sadowski2018, p. 61]. Vale ler como um catálogo de erros de implantação.

**O painel.** Em 2006, o analisador rodava toda noite sobre o código inteiro e publicava os achados em uma página. Encontrou centenas de defeitos. Quase ninguém abriu a página: ela ficava fora do caminho de quem programa, e misturava o problema novo com o antigo.

**O registro de defeitos.** Uma equipe passou a ler os avisos e abrir um registro para cada um que importasse. Veio o mutirão dos 16%. Ler tudo à mão não acompanha o tamanho do código.

**A revisão de código.** O aviso passou a aparecer como comentário na mudança. É o lugar certo. Ainda assim a integração foi desligada, por dois motivos: avisos inúteis demais fizeram as pessoas perder a confiança, e, como cada uma podia escolher o que ver, duas pessoas olhavam a mesma mudança e viam resultados diferentes.

A terceira tentativa é a mais instrutiva, porque acertou o que as duas primeiras erraram e caiu assim mesmo. **Lugar certo não salva regra ruim.** E a personalização, que parece gentileza, tira da regra a qualidade que a faz ser regra: valer igual para todos.

Para a sua equipe, a ordem das perguntas sai daí. O aviso chega onde a pessoa já está? Fala só do que ela mudou? É útil nove vezes em dez? É o mesmo para todos? Um "não" em qualquer uma prevê o abandono.

## Quando a conferência chega no fim
Knodel reuniu casos da indústria em que mediu a distância entre o desenho e o código. Dois mostram o preço de medir tarde.

Uma fabricante de instrumentos de medição tinha uma família de aparelhos sobre um núcleo comum. Os três primeiros produtos, já no mercado, seguiam a arquitetura em 95,7%, 89,8% e **72,7%** das ligações. O terceiro tinha mais de 2 mil violações. Peças que deviam servir a todos dependiam de um produto só, e deixaram de poder ser reaproveitadas. Seguiu-se uma reforma que ninguém tinha planejado [@knodel2011, p. 14].

No outro, um cliente desconfiado pediu uma avaliação independente de um sistema de milhões de linhas, feito por uma empresa contratada. Quase um terço das dependências entre camadas violava o desenho, perto de 50 mil. O cliente perdeu a confiança de que aquilo teria conserto e **cancelou o projeto** [@knodel2011, p. 16].

A estrutura foi a causa do cancelamento? O texto conta também atraso, custo estourado e funções instáveis. A medida foi o golpe final em uma relação que já ia mal. E quem conta os casos é o autor da ferramenta que mediu. O que se aproveita é a ordem dos fatos: nos dois, o número existia desde o começo e só foi pedido quando já não havia o que fazer barato.

## O conserto volta a quebrar
Na mesma tese de Campina Grande, Brunet Monteiro seguiu mais de 3 mil violações em quatro projetos abertos, a cada duas semanas, por nove meses. As equipes consertavam. E o total, no longo prazo, **crescia** [@monteiro2014, p. 49]. Uma parte do que era consertado reaparecia: 11% no ArgoUML, 20% no Lucene, 23% no SweetHome3D [@monteiro2014, p. 43]. No Ant, o número passa de 90%, e o autor explica que foi uma mudança desfeita e refeita, e não teimosia.

Esse é o argumento mais forte a favor da regra automática, e ele é modesto. A regra não conserta o passado nem melhora o desenho. Ela impede que o conserto de hoje seja desfeito em silêncio daqui a dois meses. Um conserto sem regra é um empréstimo.

As violações também se juntam. Entre 5% e 11% das classes tinham todas elas [@monteiro2014, p. 39]. Quem precisa escolher por onde começar já sabe: pelo punhado de arquivos que aparece sempre.

## O preço cai sobre quem está mais longe da decisão
Uma regra que barra é um poder pequeno e constante. Vale perguntar sobre quem ele pesa.

**Quem chegou ontem.** A pessoa antiga conhece o atalho permitido e a quem pedir exceção. A nova só conhece o vermelho. Quinze dos 19 profissionais ouvidos por Ali e colegas viam nessas ferramentas um jeito de **ensinar** a arquitetura, sobretudo a quem é novo [@ali2018, p. 240]. A mesma regra ensina ou humilha, conforme a mensagem.

**Quem é de fora.** Onze dos 19 pensavam em usar a verificação para fiscalizar equipes contratadas [@ali2018, p. 241]. É legítimo conferir uma entrega. Fica injusto quando a regra não estava no contrato, ou quando só o fornecedor é medido e a equipe da casa, que também viola, não.

**Quem tem prazo e não tem voz.** O prazo aparece 23 vezes entre as causas de violação. Quem marcou a data não vê o vermelho. Se a regra trava a entrega e a data não se move, quem paga é a pessoa entre as duas. Combine antes: se a regra de parede falhar na véspera, quem decide, e quem avisa o cliente?

Uma equipe pode ainda usar o verde como escudo: "passou na esteira, não é problema meu". A regra que devia abrir uma conversa a encerra. Contra isso, há uma prática barata: na revisão, a primeira pergunta é "o que a máquina não teria como ver aqui?".

## Cada regra nova cobra das antigas
Uma regra boa parece não ter custo. Some. Ela precisa de casos de controle, de alguém que responda dúvidas, de ajuste quando a linguagem muda, e de alguns segundos em toda mudança. Mais importante: ela disputa **atenção**.

Ponha as regras candidatas em ordem, da que protege mais para a que protege menos. O ganho de cada uma cai conforme se desce. O custo de cada uma é parecido. Chega uma linha em que a próxima regra tira mais do que dá. Com números inventados: se a primeira poupa 20 dias por ano, a segunda 10, a terceira 5, a quarta 2,5 e a quinta 1,2, e cada uma custa 3 dias por ano, a conta fecha na **terceira**. A quarta já dá prejuízo de meio dia, e a sua luz vermelha ainda ensina a passar os olhos por cima das outras três.

Os números são de mentira, e a forma se repete. A pergunta "que outra regra podemos criar?" não tem fim. A pergunta "qual das nossas é a mais fraca, e ela ainda se paga?" tem resposta, e quase ninguém a faz. Marque uma vez por ano o dia de **apagar** uma regra.

## Quando a necessidade nova quebra a regra boa
Quinta-feira. O clube quer que a portaria confira o ingresso direto no celular, no jogo de sábado. Para isso, o programa da portaria precisa ler a tabela `venda`. A regra "cada tabela pertence a um programa" fica vermelha, e a entrega para.

"Apaga essa regra, ela é velha", diz Caio, da portaria. Ela é de Iara, que a escreveu depois de uma noite em que dois programas gravaram na mesma tabela e venderam a cadeira 14 duas vezes. Caio tem um jogo em dois dias e filas na rua. Iara tem uma lembrança ruim e o nome dela no arquivo. O vermelho parece uma briga entre os dois. É outra coisa: a regra guardava uma **suposição que ninguém tinha escrito**, a de que quem lê também grava.

| caminho | ganha | perde |
|---|---|---|
| apagar a regra | sábado resolvido | a guarda de todas as outras tabelas |
| abrir uma exceção com data para a portaria | sábado resolvido, e o prazo cobra | a exceção também libera gravar, que foi o que doeu |
| ensinar o caso novo à regra | a proteção fica para os demais | uma hora de trabalho, e a regra ganha mais uma ideia para explicar |

Na prática da autora, o terceiro é o padrão: **ampliar a regra testada, sem desligá-la**. A regra passa a separar gravar de ler. Só o dono grava. Quem lê precisa estar em uma lista curta, combinada com o dono.

```python rodar
dono = {"venda": "ingressos", "evento": "agenda"}
leitura = {("portaria", "venda")}


def confere(usos):
    falhas = []
    for programa, acao, tabela in usos:
        if programa == dono[tabela]:
            continue
        combinada = (programa, tabela) in leitura
        if acao == "lê" and combinada:
            continue
        falhas.append(f"{programa} {acao} {tabela}")
    return falhas


casos = {
    "o caso novo": ("portaria", "lê", "venda"),
    "o caso que doeu": ("portaria", "grava", "venda"),
    "leitura sem combinar": ("agenda", "lê", "venda"),
}
for nome, uso in casos.items():
    print(f"{nome}: {confere([uso]) or 'passa'}")
```

O primeiro caso passa, e os outros dois continuam falhando. O segundo é o que importa na conversa com Iara: a cadeira 14 continua protegida, e dá para ver. Sem ele, ninguém saberia se a regra foi ampliada ou esvaziada.

A mudança tem preço. Uma lista de leituras pode crescer até ninguém mais dizer não. Quando a sexta entrada chegar, a pergunta será outra: por que tanta gente precisa olhar dentro desta tabela?

### Quem mexe na regra do outro
Caio poderia mudar o arquivo sozinho e pedir desculpas depois. Funciona uma vez. Ele prefere escrever a Iara: "a regra pegou uma coisa que a gente não tinha dito, que ler é diferente de gravar. Propus separar as duas. O teste da cadeira 14 continua lá. Você confere?". A frase não é um truque. É o que aconteceu, e dá à regra o mérito de ter mostrado a lacuna.

Iara também cede algo. Ela gostaria de ter mais tempo, e o prazo de Caio é real. Combinam que ela revisa hoje, e que a lista de leituras tem dono: ela.

Apagar testes, em si, é comum. Leandro Pinto, Saurabh Sinha e Alessandro Orso estudaram muitas versões de seis programas e dos seus testes. O conserto de testes foi uma razão entre outras para a mudança. A maior parte veio de reorganizações, remoções e acréscimos [@pinto2012]. Lemos o resumo, que não diz quantas remoções tiraram uma proteção de verdade. Por isso a pergunta não é "pode apagar?". É "**que caso deixa de ser pego, e quem aceitou isso?**".

::: exercicio Amplie sem esvaziar
Uma regra diz: "todo relatório roda uma vez por noite". O financeiro precisa de um relatório de hora em hora na semana do fechamento. Escreva a regra nova em uma frase, dois casos de controle que devem falhar e a mensagem para quem criou a regra.
:::
::: solucao
Regra: "todo relatório roda uma vez por noite, exceto os da lista de fechamento, que rodam de hora em hora, só na última semana do mês". Devem falhar: um relatório fora da lista rodando de hora em hora; um relatório da lista rodando de hora em hora no dia 10.

A mensagem diz o que a regra revelou, o que continua protegido e o que se pede.

**Correção, de 0 a 5.** A regra nova ainda proíbe algo (1). Os dois casos falham por motivos diferentes (2). A mensagem mostra a proteção que ficou (1). Pergunta por que a regra era assim, antes de supor (1).
:::

**Um degrau acima.** Quem é principal lê uma regra que falha três vezes por mês como notícia de que o desenho mudou. Uma diretora faz duas perguntas: quem marcou o jogo de sábado sem falar com quem guarda a regra, e se alguém ali tem medo de dizer que ela ficou velha.

## Quando não escrever a regra
- **Ninguém consegue dizer que decisão ela protege.** Falta a decisão, e não o programa.
- **O caso acontece duas vezes por ano.** Uma lista curta na revisão custa menos.
- **A arquitetura ainda está sendo descoberta.** Travar cedo o desenho errado atrapalha o aprendizado. A [aula:emergente] trata dessa fase.
- **Ninguém pode agir.** Se a equipe não tem tempo nem poder para consertar, a regra só produz culpa registrada.
- **O próprio ambiente impede.** Se o domínio é um pacote separado que nem tem o banco entre as dependências, o import falha sozinho. Impedir é melhor que detectar.

A última linha merece atenção. A segurança do trabalho pensa assim há muito tempo. A norma brasileira manda agir em ordem: primeiro **eliminar** o risco; depois a proteção coletiva; depois as medidas de organização; e só no fim o equipamento individual [@nr1, item 1.4.1, g]. Traduzindo com liberdade: separar os pacotes elimina; a regra na esteira é proteção coletiva; a lista na revisão é organização; "programe com cuidado" é o capacete. A maioria das equipes começa pelo capacete.

# agora
## Na segunda-feira: uma regra em noventa minutos
**Vinte minutos, com o time.** Leiam os registros de decisão. Marquem as que já foram quebradas uma vez. Escolham **uma**, pela conta do estrago.

**Vinte minutos, duas pessoas.** Preencham a ficha da seção "Linha a linha". Se o campo "o que ela não mede" ficar vazio, voltem: sempre há algo.

**Trinta minutos, no código.** Escrevam a regra e seis casos de controle: três que devem falhar, dois que devem passar e um sobre nada.

**Dez minutos.** Rodem no projeto inteiro **sem barrar ninguém**. Leiam as dez primeiras violações, uma por uma, e separem: erro nosso, exceção justa, regra mal escrita.

**Dez minutos.** Decidam a data em que ela passa a barrar. Só depois de a terceira pilha chegar a zero.

Um mês depois, façam duas perguntas. Quantas vezes ela falhou? Quantas dessas falhas levaram a um conserto? Se a segunda resposta for menos da metade da primeira, a regra está ensinando a ignorar.

## Se outra empresa escreve o código
Uma regra só pode ser cobrada de quem a conhecia. Se parte do sistema é feita por fora, três frases no combinado evitam a cena do cliente que descobriu 50 mil violações no fim. Adapte com quem cuida de contratos.

- "As regras do anexo A são executadas em toda entrega. O fornecedor recebe o programa que as executa e pode rodá-lo quando quiser."
- "A primeira execução acontece em até 15 dias do início, e não na entrega final."
- "Violação nova sem registro volta para conserto. Violação que já existia no código recebido é listada no primeiro dia e não conta."

A segunda frase é a mais valiosa. A terceira é a mais justa. E a primeira obriga a sua própria equipe a ter regras que rodem fora da máquina de quem as escreveu.

## Exercícios
::: exercicio 1. Convergência, divergência ou ausência?
O desenho de uma biblioteca diz: `balcao` usa `acervo`; `acervo` usa `auditoria`. O código mostra: `balcao` usa `acervo`; `balcao` usa `auditoria`. Classifique cada seta. Qual delas uma lista de imports proibidos acharia?
:::

::: solucao
`balcao` → `acervo` está nos dois: convergência. `balcao` → `auditoria` está só no código: divergência. `acervo` → `auditoria` está só no desenho: ausência.

A lista de proibidos acha a segunda, se alguém a tiver escrito. A terceira é a mais grave: o acervo muda sem deixar rastro, e nenhum import proibido apareceu. Para achá-la, a regra precisa dizer "todo módulo que grava **deve** usar `auditoria`" e falhar quando a seta não existe.
:::

::: exercicio 2. Dê os andares
Módulos e dependências: `tela` → `servico`; `servico` → `dominio`; `servico` → `banco`; `banco` → `dominio`; `dominio` → `util`; `util` → `banco`. A regra é que o domínio nunca alcance o banco. Tente dar andares que respeitem todas as setas e ponham o banco acima do domínio. O que acontece?
:::

::: solucao
As setas pedem $r(\text{util}) \le r(\text{dominio})$ e $r(\text{banco}) \le r(\text{util})$. Juntas, $r(\text{banco}) \le r(\text{dominio})$. A meta pede $r(\text{banco}) > r(\text{dominio})$. As duas não cabem juntas, e a contradição **é** a prova de que existe um caminho proibido: `dominio` → `util` → `banco`.

Tirar uma seta resolve. A candidata é `util` → `banco`: um módulo de utilidades que abre banco costuma ser um módulo do banco com o nome errado.
:::

::: exercicio 3. Quanto vale o verde?
Uma ferramenta vê cada violação com chance de 60%, independente das outras. Antes de rodar, você acha que há 40% de chance de existirem exatamente duas violações, e 60% de não haver nenhuma. Ela sai verde. Qual é a nova chance de haver violação?
:::

::: solucao
Com duas violações, o verde acontece com chance $0{,}4^2 = 0{,}16$. Sem nenhuma, com chance 1. Então

$$ \frac{0{,}4 \times 0{,}16}{0{,}4 \times 0{,}16 + 0{,}6 \times 1} = \frac{0{,}064}{0{,}664} \approx 9{,}6\% $$

A dúvida caiu de 40% para perto de 10%. Agora a parte que vale nota: a conta supõe independência. Se as duas violações são do mesmo tipo, e a ferramenta não reconhece esse tipo, as duas somem juntas. No pior caso, a chance continua em 40%.
:::

::: exercicio 4. Prove
Uma regra tem $k$ casos de controle que devem falhar, e a regra acusa todos. Mostre que isso não garante que ela acuse o caso $k+1$. Depois diga que hipótese faria os $k$ casos bastarem.
:::

::: solucao
Construa a regra $R$ que guarda uma lista com os $k$ textos e acusa somente se o arquivo for igual a um deles. $R$ passa nos $k$ controles. Escreva uma violação cujo texto seja diferente dos $k$: há infinitas, porque se pode acrescentar uma linha em branco. $R$ a aprova. Logo passar nos controles não garante o próximo.

A hipótese que falta é sobre a **forma** da regra. Se sabemos que ela decide olhando só o tipo do nó da árvore e a primeira parte do nome do módulo, então o que importa é a combinação desses dois valores. Um caso para cada combinação cobre todos os textos que caem nela. É por isso que ler o código da regra, que é curto, vale mais do que acumular exemplos.
:::

::: exercicio 5. Barrar ou avisar?
Para cada regra, escolha barrar, avisar na revisão ou abrir tarefa. Justifique com o custo dos dois erros. (a) O domínio não importa o banco. (b) Nenhum arquivo tem mais de 400 linhas. (c) Nenhum registro grava o CPF. (d) Todo serviço tem dono.
:::

::: solucao
**(a) Barrar**, se os casos de controle estão bons e a primeira rodada foi lida. O alarme falso custa minutos; o silêncio se enraíza.

**(b) Avisar**, ou nem isso. O limite é arbitrário, e barrar produz arquivos de 399 linhas partidos no lugar errado.

**(c) Barrar, e na dúvida acusar.** O dano a uma pessoa não se desfaz. Aqui o alarme falso é o erro barato. A ficha precisa dizer que a regra só reconhece o formato que conhece.

**(d) Abrir tarefa.** Quem está mudando o código às seis da tarde não tem como nomear o dono. Barrar ensinaria a escrever "a definir".

Há outras respostas boas. Elas têm de dizer o custo de cada erro. "Barrar tudo, por segurança" não diz.
:::

::: exercicio 6. Qual índice melhorou de verdade?
Em janeiro, um sistema tinha 2.000 dependências e 80 violações. Em junho, 3.200 dependências e 96 violações. A diretoria recebeu: "a conformidade subiu de 96% para 97%". Confira a conta e escreva a frase que você mandaria no lugar.
:::

::: solucao
$1 - 80/2000 = 96\%$ e $1 - 96/3200 = 97\%$. A conta está certa. As violações subiram de 80 para 96.

Uma frase melhor: "O sistema cresceu 60%, e as violações cresceram 20%. Há 16 a mais do que em janeiro. O código novo viola menos que o antigo: 16 em 1.200, ou 1,3%, contra 4%, supondo que nenhuma antiga foi consertada". A frase dá a notícia boa, que existe, e não esconde a ruim. A ressalva do fim é necessária: se 30 antigas foram consertadas, então nasceram 46 novas, e o código novo viola quase 4%.
:::

## Uma questão no nível de qualificação
::: exercicio 7. A cooperativa e o relatório verde
Uma cooperativa de crédito fictícia tem 40 sistemas e contratou uma ferramenta de conformidade. Seis meses depois, a diretora de tecnologia recebe estes fatos:

1. O índice de conformidade subiu de 71% para 94%.
2. O número de regras caiu de 120 para 85. As retiradas "geravam ruído".
3. A ferramenta só analisa os 22 sistemas escritos em Java.
4. Nos seis meses, houve três incidentes por acoplamento. Dois passaram por uma tabela lida por dois sistemas. O terceiro, por um dos 18 sistemas não analisados.
5. Uma arquiteta leu 50 violações ao acaso, das antigas: 31 eram exceções aceitas.
6. As equipes dizem que o tempo de entrega não mudou.

A diretora pergunta: "a arquitetura melhorou? Renovamos o contrato?". Responda em duas páginas. Diga o que os fatos permitem afirmar, o que não permitem, o que você mediria em 30 dias e o que recomenda.
:::

::: solucao
**O que o 94% quer dizer.** Quase nada, sozinho. O índice subiu enquanto o denominador mudava. Um exemplo com números inventados: se cada regra vale um ponto, 85 cumpridas em 120 dão 71%, e 80 em 85 dão 94%. Os dois índices do caso saem **sem nenhuma melhoria**, com 35 regras retiradas, das quais 30 falhavam. Pode ter havido melhora. O índice não prova.

**A retirada das regras foi ruim?** Não se sabe. O fato 5 sugere que muita violação antiga era exceção: 31 de 50, ou 62%, com intervalo de 95% de cerca de 48% a 74%. É compatível com o que Brunet Monteiro encontrou. Tirar regra que acusa exceção aceita é manutenção. Tirar regra que incomoda é outra coisa. Falta ver a lista das 35, com o motivo de cada saída.

**O que os incidentes mostram.** Nenhum dos três estava ao alcance da ferramenta. Dois passaram por uma tabela, que análise de código Java não vê. O terceiro estava fora do conjunto analisado. Isso não prova que a ferramenta não serve: ela pode ter evitado outros. Prova que o **mapa de riscos** e o **mapa de regras** não coincidem.

**O que não se pode dizer.** Que a ferramenta causou a melhora; que não serviu para nada; que o tempo de entrega igual é bom ou ruim. Não há grupo de comparação.

**Trinta dias.** (a) Recalcular o índice de hoje e o de seis meses atrás com as **mesmas** 85 regras. (b) Classificar as 35 retiradas. (c) Listar as tabelas lidas por mais de um sistema, com uma consulta ao catálogo do banco. (d) Plantar dez violações de propósito em ramos de teste e contar quantas a ferramenta acusa.

**Recomendação defensável.** Renovar por prazo curto, com três condições: índice sempre com denominador fixo e declarado; uma regra nova sobre tabelas compartilhadas; fim do índice único no painel da diretoria, trocado por "violações de parede sem registro". Também se defende **não renovar** e escrever cinco regras próprias, se (d) mostrar que a ferramenta deixa passar muito. A resposta fraca é escolher um lado citando o 94%.

**Critérios de correção.** Percebe a troca de denominador (3 pontos). Separa "fora do alcance" de "inútil" (2). Trata a amostra de 50 com a incerteza dela (1). Propõe medida que poderia **contrariar** a própria recomendação (2). Diz quem decide e o que muda para as equipes (2).
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Uma mensagem que mostra o caminho certo leva a mais consertos do que uma que só acusa?

**Método.** Uma regra, duas mensagens. Sorteie, por **pessoa** e não por mudança, qual versão cada uma recebe. A mesma pessoa vê sempre a mesma.

**Dado.** Para cada falha: houve conserto antes de entrar? Quanto tempo levou? Houve pedido de exceção?

**Análise.** Compare as proporções com intervalo de confiança, contando cada pessoa uma vez. Com 20 pessoas por grupo, só um efeito enorme aparece. Calcule isso antes de começar e procure mais de uma equipe.

**Ameaças.** As pessoas conversam e mostram a mensagem umas às outras. A regra pode falhar pouco. Quem escreveu as mensagens quer que a segunda vença: peça a outra pessoa que classifique os consertos sem saber o grupo.

**Cuidado.** O dado é sobre mensagens. Não guarde nomes, não faça ranking, peça consentimento e apague a ligação com a pessoa no fim.

# lembrar
## Barrar ou avisar: o debate que continua
::: debate Onde a regra deve morder?
**De um lado, quem barra.** As equipes do Google mostram os resultados como erro de compilação ou dentro da revisão, e chegaram a isso depois de ver um painel separado ficar às moscas [@sadowski2018, p. 61-62]. Aviso que não interrompe vira paisagem.

**Do outro, quem conversa.** No estudo suíço, uma das pessoas ouvidas dizia que há coisas que não se decidem de forma automática, e outra, que nesses casos convém deixar com gente [@caracciolo2016, p. 2]. E a maioria das violações do estudo de Campina Grande era exceção.

**Em que condição cada um tem razão.** Quem barra fala de regras com poucos enganos e conserto claro. Para erro de compilação, a exigência deles é de quase nenhum engano. Quem conversa fala de regras cujo limite depende do caso. O desacordo desaparece quando se separa a regra de parede da regra de gosto. Ele volta inteiro quando alguém chama de parede o próprio gosto.
:::

## Um leitor de código que não segue regra escrita
Modelos de linguagem leem código e dizem se ele respeita uma arquitetura descrita em texto. Isso reabre a escolha de Kaplow. Um princípio, como "o domínio não deve saber como os dados são guardados", passa a custar pouco para aplicar. O modelo talvez perceba a data no formato do banco, que nenhum `import` revela.

Três perdas vêm junto. A resposta pode mudar de um dia para o outro sem o código mudar. O engano não fica do lado que você escolheu. E a explicação convincente vem igual quando está certa e quando está errada. A [aula:limpa] discute um estudo com projetos abertos.

Um uso prudente põe o modelo no papel que as heurísticas de Maffort já tinham: sugerir **perguntas** e **regras candidatas**. A pessoa decide. A regra aprovada vira código que responde sempre igual.

## O que está em aberto
::: aberto A conformidade causa menos custo, ou as duas coisas vêm de equipes melhores?
Sebastian Herold e colegas mapearam a pesquisa sobre degradação e verificação de arquitetura. Encontraram muita proposta de solução e, entre os estudos empíricos, sobretudo estudos de caso. Pedem mais experimentos e mais levantamentos sobre o efeito na prática [@herold2016].

**Como investigar.** Uma organização com muitos sistemas liga a mesma regra em ondas sorteadas. Os que ainda não receberam servem de comparação. **Dado:** tempo de mudança e defeitos nos arquivos cobertos. **Ameaça:** quem ainda não recebeu fica sabendo e se antecipa.
:::

::: aberto Quanto custa uma violação?
A dificuldade de pôr número no efeito das inconsistências é a primeira barreira citada pelos 19 profissionais de Ali e colegas [@ali2018, p. 238]. Há pistas isoladas: em um dos sistemas de Brunet Monteiro, a equipe gastou 183 horas para refazer a parte com violações graves [@monteiro2014, p. 66].

**Como investigar.** Comparar mudanças parecidas em arquivos com e sem violação, no mesmo sistema. **Ameaça:** os arquivos com violação costumam ser os mais mexidos e os mais difíceis, com ou sem regra.
:::

::: aberto As funções de aptidão, com esse nome, já foram avaliadas?
Encontramos trabalho recente que as propõe para software de pesquisa e mostra um protótipo, com estudo de caso [@zech2026]. Não encontramos, nesta busca, um estudo que compare equipes com e sem elas. O mapeamento de Ruiyin Li e colegas, com 73 estudos sobre erosão, registra que 25 deles propõem comparar o sistema com a arquitetura pretendida, e 14 desses usam verificação de conformidade [@li2022, p. 21]. A base de evidência que existe é a da família mais velha.
:::

O que mudaria a conclusão desta aula? Um experimento grande em que avisar cedo não fizesse diferença derrubaria o conselho sobre o momento. Uma ferramenta que visse tabelas, filas e configuração junto com o código encolheria a lista do que a ficha confessa.

## Para levar
- A regra protege uma decisão. Sem decisão, é estilo.
- Dê um andar a **todo** módulo. O que não tem grupo é por onde o desvio passa.
- Verde quer dizer "não achei". Pergunte o que ela não procura.
- Teste a regra com o que deve falhar, com o que deve passar e com nada.
- Avise quem está com o código aberto, e mostre o caminho certo na mensagem.
- Se der para tornar o erro impossível, esqueça a regra.
