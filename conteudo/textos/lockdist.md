# ideia

## Uma trava distribuída promete três coisas, e uma delas não cabe

Dentro de um programa, uma trava garante que só uma linha de execução passa por um trecho. Em várias máquinas, o mesmo nome esconde outro objeto.

::: definicao Exclusão mútua com quedas
Processos pedem um recurso, usam e devolvem. Um serviço de travas deveria garantir: **exclusão**, nunca há dois donos ao mesmo tempo; **progresso**, se a dona cai, outra consegue entrar; e **independência do tempo**, as duas anteriores valem mesmo que mensagens e processos atrasem sem limite.
:::

As três juntas são impossíveis, e o motivo cabe em duas frases. O serviço não distingue uma dona caída de uma dona lenta. Se entrega a trava a outra, arrisca duas donas; se não entrega, arrisca parar para sempre. Kingsbury resume a escolha usual: em um sistema sem limite de tempo, serviços de trava sacrificam a correção para continuar andando [@kingsbury2020]. O prazo é a forma concreta desse sacrifício.

::: definicao Concessão com prazo
Uma **concessão** (*lease*) é um direito que vale por um tempo combinado e que ninguém precisa devolver. Quando o prazo acaba, o direito acaba, mesmo que a dona não saiba.
:::

Gray e Cheriton propuseram a concessão em 1989 para manter cópias de arquivos coerentes entre máquinas. O resumo do artigo faz uma promessa precisa: falhas que não sejam de máquinas mentirosas afetam o desempenho, e não a correção [@gray1989]. A promessa parece contradizer esta aula. Não contradiz, e a diferença ensina. No desenho deles, quem **recebe a escrita** é o mesmo servidor que **concedeu** o prazo. Ele espera o prazo vencer antes de aceitar a mudança. Na trava usada para proteger outro sistema, quem concede é um serviço e quem recebe a escrita é outro, que não sabe do prazo. A garantia se perdeu na separação.

## Trava de várias máquinas é mais antiga que a nuvem, e começou sem prazo

Em 1978, Lamport usou exclusão mútua como exemplo no artigo que criou os relógios lógicos. O algoritmo não tem servidor central: cada processo anuncia o pedido a todos e entra quando o seu é o mais antigo e todos já responderam. O próprio texto aponta o limite: a falha de um único processo para o sistema. E acrescenta uma observação que vale para a aula toda: sem tempo físico, não há como distinguir um processo que falhou de um que está em pausa [@lamport1978, p. 562].

Ricart e Agrawala reduziram o custo para $2(N-1)$ mensagens por entrada e mostraram que não dá para gastar menos com controle simétrico e distribuído [@ricart1981]. A linha continuou no Brasil. A tese de Rodrigues, na UFPR, propõe algoritmos em que até $k$ processos entram juntos e que continuam funcionando com até $n-1$ processos caídos, reorganizando a rede de mensagens sozinhos, com provas e simulação [@rodrigues2014].

Por que quase ninguém usa essa família em aplicações de negócio? Porque ela pede que os participantes se conheçam e respondam. Robôs que nascem e morrem o dia inteiro não formam um grupo estável. A solução prática foi mover o problema para um serviço pequeno e replicado, que decide por consenso. O Chubby, do Google, foi apresentado em 2006 com esse argumento, e foi pensado para travas de longa duração, de horas ou dias, como a eleição de uma líder [@burrows2006, p. 3]. O ZooKeeper seguiu caminho parecido, com a ressalva dos autores de que não é um serviço de travas, mas serve para construir travas [@hunt2010, p. 6].

## A pergunta que decide tudo é para que serve a trava

Kleppmann separou dois usos. Trava **por eficiência**: se falhar, alguém repete um trabalho e paga um pouco mais. Trava **por correção**: se falhar, um dado se corrompe [@kleppmann2016]. A primeira aceita quase qualquer mecanismo. A segunda, diz ele, não pode depender só da trava.

A distinção parece óbvia no papel e falha na prática por um motivo de calendário. A trava nasce por eficiência. Meses depois alguém remove uma checagem no banco, porque "a trava já garante". Ninguém mudou a trava. Mudou a promessa feita em cima dela. Vale escrever ao lado do código o que acontece se dois donos existirem por um minuto.

::: debate Ordem importa, ou identidade é suficiente?
**Kleppmann** defende o token crescente: o destino recusa quem chega com número menor. Ele critica o Redlock, um algoritmo de trava sobre vários servidores Redis, por não produzir um número assim e por depender de premissas de tempo [@kleppmann2016].

**Sanfilippo**, autor do Redis, responde em três pontos. Se o destino já consegue recusar gravações antigas, a trava forte era desnecessária. Um valor aleatório único também serve: marca-se o recurso com ele e grava-se só se a marca ainda for a mesma. E muitos recursos reais não sabem comparar nada [@antirez2016].

Os dois têm razão em condições diferentes. O experimento da aula mostra que a identidade única protege tão bem quanto a ordem **quando a dona se registra no destino antes de ler**. A ordem é necessária quando o destino só vê a gravação. E o terceiro ponto de Sanfilippo, que ele usa a favor da trava, é o mais forte contra ela: se o destino não compara nada, nenhuma trava com prazo garante exclusão.
:::

## Vizinhos com que a trava é confundida

| Mecanismo | Quem decide | Resiste a uma pausa longa? |
|---|---|---|
| Trava com prazo | O serviço de travas | Não |
| Trava com prazo e token conferido | O destino | Sim, no destino que confere |
| Gravação condicional por versão | O destino | Sim |
| Chave única | O destino | Sim, para repetição da mesma operação |
| Trava de linha em uma transação | O banco, que também grava | Sim: a conexão perdida desfaz tudo |
| Líder eleita | O grupo de consenso | A eleição sim; o que a líder faz fora dele, não |

A última coluna tem um padrão. Resiste quem decide **no mesmo lugar em que o efeito acontece**. Essa é a frase para levar da aula.

# imagine

A quadra acerta em pôr a decisão na porta, com o zelador, e não na memória de Teo. Ela esconde três coisas.

A quadra tem uma porta só. Um relatório que grava em dois arquivos tem duas, e um zelador em cada uma, que não conversam. A ficha 33 pode ter entrado na primeira antes de a 34 aparecer.

O zelador vê a pessoa. O destino vê uma mensagem, que pode ter sido enviada quando a ficha ainda valia e chegado depois. Nem Teo acordado e honesto conseguiria evitar isso.

E Teo, ao ser barrado, sabe o que não fez. Um robô barrado no terceiro de cinco passos deixa dois passos feitos. A ficha impede o próximo estrago, e não desfaz o anterior.

# preveja

## Três respostas comuns e o que cada uma supõe

Quem responde que a gravação de A "é aceita" imagina a trava como dentro de um programa, em que ter a trava e poder gravar são a mesma coisa. Quem responde que ela "nem chega" imagina que o serviço avisa A do vencimento a tempo. O aviso também é uma mensagem, e A está congelado.

O terceiro engano aparece em quem acerta: concluir que a trava protegeu o arquivo. Ela só distribuiu números. Se `gravar` ignorasse o token, a mesma trava, com os mesmos números, deixaria A gravar.

## Equipes experientes erram isso em produção

Tang e outros estudaram 91 trechos em que 8 aplicações web populares e abertas coordenam operações de banco no próprio código, com travas ou validações feitas à mão. Todas as aplicações tinham trechos assim, e 71 dos 91 cuidavam de partes críticas. Em 53 os pesquisadores acharam problemas de correção, e 33 foram confirmados por quem mantém os projetos [@tang2022].

O estudo cobre todo tipo de coordenação manual, e não só travas com prazo, e as 8 aplicações foram escolhidas por serem populares, não por sorteio. Mesmo assim, mais da metade é um número que muda a pergunta de uma revisão de código. Em vez de "esta trava está certa?", pergunte "por que o banco não está fazendo isto?".

## Antes de seguir, preveja mais uma

O programa da aula confere o token na gravação. Suponha que o relatório seja uma **soma**: cada robô lê o total, acrescenta a sua parte e grava. A pega o token 33 e lê. B pega o 34 e lê. A grava com 33. B grava com 34. Alguma parte se perde? O destino recusou alguém?

# rodar

## O token na gravação não é suficiente quando o trabalho começa por uma leitura

A resposta da última previsão: a parte de A se perde, e o destino não recusou ninguém. Quando o 33 chegou, o maior token visto era menor que ele. Quando o 34 chegou, também estava em ordem. As gravações obedeceram à regra e o resultado está errado, porque B leu **antes** de A gravar.

O programa abaixo testa todas as ordens em que os passos de A e B podem chegar ao destino, para cinco desenhos. Cada robô soma 1. Há atualização perdida quando o valor final é menor que o número de gravações aceitas.

```python rodar
from itertools import combinations


def executar(ordem, plano):
    destino = {"valor": 0, "versao": 0, "guarda": 0}
    robos = {"A": {"token": 33, "passo": 0}, "B": {"token": 34, "passo": 0}}
    aceitas = 0
    for nome in ordem:
        r = robos[nome]
        acao = plano[r["passo"]]
        r["passo"] += 1
        if acao == "registra maior":
            destino["guarda"] = max(destino["guarda"], r["token"])
        elif acao == "registra igual":
            destino["guarda"] = r["token"]
        elif acao == "lê":
            r["leu"], r["versao"] = destino["valor"], destino["versao"]
        else:
            pode = {
                "grava": True,
                "grava se maior": r["token"] >= destino["guarda"],
                "grava se igual": r["token"] == destino["guarda"],
                "grava se versão": r["versao"] == destino["versao"],
            }[acao]
            if pode:
                destino["valor"] = r["leu"] + 1
                destino["versao"] += 1
                aceitas += 1
                if acao == "grava se maior":
                    destino["guarda"] = r["token"]
    return aceitas - destino["valor"]


planos = {
    "sem token": ("lê", "grava"),
    "token só na gravação": ("lê", "grava se maior"),
    "registra token, lê, grava": ("registra maior", "lê", "grava se maior"),
    "registra nome único, lê, grava": ("registra igual", "lê", "grava se igual"),
    "versão, sem trava": ("lê", "grava se versão"),
}


def conferir(nome, plano):
    n = len(plano)
    ordens = [["A" if i in a else "B" for i in range(2 * n)] for a in combinations(range(2 * n), n)]
    perdem = sum(executar(o, plano) > 0 for o in ordens)
    return f"{nome}: {perdem} de {len(ordens)} ordens perdem atualização"


print("\n".join(conferir(nome, plano) for nome, plano in planos.items()))
```

Quatro leituras.

1. Sem token, só as 2 ordens em que um termina antes de o outro começar dão certo.
2. O token só na gravação elimina parte do problema. Restam 2 ordens ruins em 6: as duas em que ambos leem antes e A grava primeiro.
3. Registrar antes de ler zera as perdas, com número crescente **ou** com nome único. É a base do argumento de Sanfilippo.
4. A gravação por versão também zera, e **não usa trava nenhuma**.

::: limite O que o experimento cobre
São dois robôs, uma posição de memória e destino que executa cada passo de uma vez. O experimento não modela mensagens repetidas nem dois arquivos. Esses dois casos voltam adiante, porque quebram desenhos que aqui parecem perfeitos. A demonstração geral do desenho com registro está na parte das linhas.
:::

```svg alt="Linha do tempo com A em cima e B embaixo. Os dois leem o valor 0; A grava 1 com o token 33; B grava 1 com o token 34. As duas gravações são aceitas" legenda="O tempo corre para a direita. Cada caixa é um passo que chega ao destino. O destino vê 33 e depois 34, em ordem, e aceita os dois. O valor final é 1, e deveria ser 2."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="62" font-size="18" fill="#6aaeff" font-weight="700">A</text><text x="14" y="142" font-size="18" fill="#facc15" font-weight="700">B</text><path d="M36 56H390M36 136H390" stroke="#94a3b8" stroke-width="2"/><rect x="44" y="36" width="76" height="40" rx="6" fill="#6aaeff"/><rect x="204" y="36" width="86" height="40" rx="6" fill="#6aaeff"/><rect x="124" y="116" width="76" height="40" rx="6" fill="#facc15"/><rect x="296" y="116" width="86" height="40" rx="6" fill="#facc15"/><g font-size="16" text-anchor="middle" fill="#14181d" font-weight="700"><text x="82" y="61">lê 0</text><text x="247" y="61">grava 1</text><text x="162" y="141">lê 0</text><text x="339" y="141">grava 1</text></g><text x="247" y="96" font-size="15" fill="#34d399" text-anchor="middle">33: aceita</text><text x="339" y="176" font-size="15" fill="#34d399" text-anchor="middle">34: aceita</text><text x="200" y="214" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">final 1: a parte de A sumiu</text></svg>
```

## Quanto o relógio pode errar antes de a trava errar

Um prazo é medido por dois relógios: o do serviço, que decide quando entregar a trava a outra, e o da dona, que decide quando parar. Os dois não andam na mesma velocidade. Suponha que cada um avance entre $1-\rho$ e $1+\rho$ segundos por segundo verdadeiro.

::: teorema Margem do prazo
O serviço concede por $L$ segundos do próprio relógio. A dona marca o instante em que **enviou** o pedido e se considera dona por $D$ segundos do seu relógio. Ela para sempre antes de o serviço liberar a trava se

$$ D \le L \cdot \frac{1-\rho}{1+\rho} $$
:::

::: demonstracao
No pior caso o relógio da dona é lento: $D$ segundos dele duram $D/(1-\rho)$ segundos verdadeiros. O do serviço é rápido: $L$ segundos dele duram $L/(1+\rho)$. A dona começa a contar no envio, que vem antes da concessão. Logo ela para até $D/(1-\rho)$ depois do envio, e o serviço libera no mínimo $L/(1+\rho)$ depois da concessão, que é mais tarde. A desigualdade garante a ordem.
:::

Dois erros comuns aparecem nessa conta. O primeiro é contar a partir do **recebimento** da resposta: se ela demorou 5 segundos na rede, a dona ganha 5 segundos que o serviço não deu. O segundo é usar o relógio de parede, que pode saltar quando é ajustado. A documentação do Redis avisa que o vencimento de chaves não usa relógio monotônico e que um salto pode deixar a trava com mais de um dono [@redis2026].

Com $\rho = 1\%$ e $L = 30$, a dona deve parar aos 29,4 s. A biblioteca de eleição de líder do Kubernetes documenta a mesma relação em forma de razão: para tolerar relógios que andem até duas vezes mais rápido que outros, use 60 segundos de concessão e 30 de renovação [@kubernetes2026]. Na fórmula, a razão $(1+\rho)/(1-\rho) = 2$ dá exatamente $D = L/2$.

A mesma página faz um aviso que muita gente não lê: a implementação **não garante** que só uma cliente aja como líder. A conta do relógio protege a decisão "ainda sou a dona?". Ela não protege o que vem depois.

```svg alt="Duas barras de tempo. A da dona para aos 29 segundos e a do serviço libera aos 30. Depois disso, uma mensagem enviada pela dona antes de parar chega ao destino" legenda="Barra azul: a dona se considera dona. Barra cinza: o serviço ainda reserva a trava. A margem entre as duas cobre o erro dos relógios. A seta amarela é uma gravação enviada a tempo que chega tarde: nenhuma margem a cobre."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="16" y="30" font-size="16" fill="#6aaeff" font-weight="700">dona</text><rect x="80" y="14" width="190" height="24" rx="5" fill="#6aaeff"/><text x="16" y="72" font-size="16" fill="#a9b7c6" font-weight="700">serviço</text><rect x="80" y="56" width="210" height="24" rx="5" fill="#4b5a6b"/><path d="M270 10V96M290 10V96" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="296" y="34" font-size="15" fill="#34d399">margem</text><text x="296" y="74" font-size="15" fill="#a9b7c6">livre para B</text><text x="16" y="156" font-size="16" fill="#e6edf3" font-weight="700">destino</text><path d="M80 150H390" stroke="#94a3b8" stroke-width="2"/><path d="M250 40L348 142" stroke="#facc15" stroke-width="3"/><path d="M356 150L340 145L351 134Z" fill="#facc15"/><text x="200" y="196" font-size="16" fill="#facc15" text-anchor="middle">enviada a tempo, chega depois de B</text></svg>
```

## Prazo curto ou longo: a conta tem um mínimo

Prazo longo faz o sistema esperar mais depois de uma queda. Prazo curto entrega a trava com a dona viva mais vezes. Dá para escrever o custo. Sejam $r$ quedas por dia, cada uma custando $C_w$ por segundo de espera; $q$ usos da trava por dia; e uma pausa que passa de $t$ segundos com probabilidade $(m/t)^a$, uma cauda pesada, em que pausas longas são raras mas não desprezíveis. Cada troca indevida custa $C_f$. O custo por dia é

$$ C(L) = r\,C_w\,L + q\,C_f \left(\frac{m}{L}\right)^{a} $$

Derivando e igualando a zero, o melhor prazo é

$$ L^{*} = \left( \frac{a\,q\,C_f\,m^{a}}{r\,C_w} \right)^{1/(a+1)} $$

```python rodar
def custo(L, r=0.1, cw=1.0, q=1000, cf=50.0, m=0.05, a=1.5):
    trocas = q * (m / L) ** a
    return r * cw * L + cf * trocas, trocas


def melhor(r=0.1, cw=1.0, q=1000, cf=50.0, m=0.05, a=1.5):
    return (a * q * cf * m**a / (r * cw)) ** (1 / (a + 1))


print("prazo  custo/dia  donos em dobro por ano")
for L in (5, 15, 30, melhor(), 120):
    c, trocas = custo(L)
    print(f"{L:5.0f}  {c:9.2f}  {trocas * 365:9.1f}")
print("melhor prazo se a troca indevida custar 100 vezes mais:", round(melhor(cf=5000.0)))
```

Os números foram inventados para a aula. A forma da curva não. Mesmo no melhor prazo, a última coluna **não chega a zero**: são cerca de 18 vezes por ano com dois donos. Aumentar o prazo troca espera por risco, sem eliminar nenhum. Se cada troca indevida custa um pagamento em dobro, o caminho é tirar $C_f$ da conta, fazendo o destino recusar, e não procurar um $L$ melhor. Com $C_f$ perto de zero, o prazo pode ser curto, e o sistema volta mais depressa depois de uma queda. Um destino que confere torna a trava **mais barata**, além de mais segura.

# linhas

## Por que registrar o token antes de ler funciona

A linha 11 do programa, `if token < arquivo["maior"]`, é a metade da proteção. A outra metade é a ordem dos passos. A demonstração mostra o que cada metade faz.

::: teorema Registro antes da leitura
Suponha um destino que executa um pedido por vez, guarda o maior token visto $h$ e segue duas regras: registrar $t$ faz $h \leftarrow \max(h, t)$; uma gravação com $t$ é aceita só se $t = h$ (e recusada se $t < h$). Se cada dona tem um token diferente e **registra, depois lê, depois grava**, então entre a leitura e a gravação aceita de uma dona nenhuma outra dona teve gravação aceita.
:::

::: demonstracao
Seja $t$ o token de uma dona cuja gravação foi aceita. No momento da aceitação, $h = t$. Como $h$ nunca diminui e valia pelo menos $t$ desde o registro, $h = t$ em todo o intervalo entre o registro e a aceitação. A leitura está dentro desse intervalo. Uma gravação de outra dona, com token $u \ne t$, só seria aceita com $h = u$, o que não ocorreu no intervalo.
:::

A gravação com $t > h$ não aparece, porque toda dona registra antes. No programa da aula, que não tem registro, `gravar` aceita $t \ge h$ e faz as duas coisas de uma vez. Isso protege quem grava **sem depender do que leu**, como um relatório inteiro que substitui o anterior. Não protege uma soma. O mesmo programa está certo para um caso e errado para o outro.

Kleppmann descreve no livro a conferência no momento da gravação, com um arquivo que duas clientes não podem escrever juntas, e conta que o HBase já teve esse defeito [@kleppmann2017, p. 302-303]. Para um arquivo substituído inteiro, ela é suficiente. A soma do experimento é o caso que essa passagem não discute.

Registrar primeiro tem nome em outros sistemas. No Grove, biblioteca de provas para sistemas distribuídos, a troca de grupo primeiro **sela** um servidor da época antiga: a partir daí ele não muda mais o estado, e só então a cópia do estado é usada para montar o grupo novo [@sharma2023, p. 4]. É a mesma ideia: feche a porta para o passado antes de olhar o que ficou.

## Sem ajuda do destino, nenhuma trava com prazo resolve

::: teorema Limite da trava sozinha
Se o destino aceita toda gravação que recebe, e o serviço de travas entrega a trava a outra dona depois de algum tempo sem notícias, então existe uma execução em que uma gravação da dona antiga é aceita depois de uma da dona nova, por mais conferências que a antiga faça antes de enviar.
:::

::: demonstracao
A dona antiga faz todas as conferências, todas dão certo, e ela envia a gravação. A rede atrasa essa mensagem mais do que o tempo de espera do serviço. O serviço não tem notícias e entrega a trava à nova dona, que grava, e a gravação é aceita. Então a mensagem atrasada chega. O destino aceita tudo, logo aceita.
:::

O atraso não é hipótese de livro. Kleppmann lembra um incidente do GitHub em que pacotes ficaram cerca de 90 segundos na rede [@kleppmann2016]. Repare que a prova não usou pausa de memória nem relógio errado. Uma dona perfeita, com relógio perfeito, produz o mesmo resultado. Renovar a trava em segundo plano também não muda a prova.

## O mesmo token duas vezes: o caso que o sinal de menor deixa passar

A linha 11 recusa $33 < 34$ e aceita $33 = 33$. Precisa aceitar, porque a mesma dona grava várias vezes. Mas imagine que A, dona legítima, envia "versão 1", não recebe resposta, envia de novo, depois envia "versão 2". Uma cópia atrasada da versão 1 chega por último. O token é igual. O arquivo volta à versão 1 sem que nenhuma outra dona exista.

O token ordena **donas**, e não as mensagens de uma dona. Para isso é preciso um segundo número, que cresce a cada gravação, e a comparação passa a ser do par (token, sequência):

```python rodar
arquivo = {"visto": (0, 0), "texto": ""}


def gravar(token, sequencia, texto):
    if (token, sequencia) <= arquivo["visto"]:
        return "ignorada"
    arquivo.update(visto=(token, sequencia), texto=texto)
    return "aceita"


print("versão 1:", gravar(33, 1, "versão 1"))
print("versão 2:", gravar(33, 2, "versão 2"))
print("cópia atrasada da 1:", gravar(33, 1, "versão 1"))
print("dona nova:", gravar(34, 1, "de B"))
print("arquivo:", arquivo["texto"])
```

Quem conhece a aula de quórum reconhece o par: é o termo e o índice do Raft. Uma líder é uma dona de trava que tem o registro como destino.

## De onde vem um número que nunca volta

O token só serve se nunca se repetir nem diminuir, inclusive quando o serviço reinicia. Um contador na memória de uma máquina volta a zero com ela. Um contador copiado sem coordenação pode dar o mesmo número a duas donas. Kleppmann conclui que é provável que se precise de consenso só para gerar o número [@kleppmann2016].

A teoria confirma que a trava é mais forte do que uma variável. Herlihy mostrou que registros de leitura e escrita estão na base de uma hierarquia: com eles não se constroem, sem espera, objetos comuns como um que testa e marca de uma vez [@herlihy1991]. Conquistar uma trava é testar e marcar. Por isso serviços de trava sérios têm consenso por dentro, e é também por isso que o número sai quase de graça: a posição no registro já é crescente.

| Serviço | Número que serve de token | Fonte |
|---|---|---|
| Chubby | Número de geração, dentro do *sequencer* | [@burrows2006, p. 5] |
| ZooKeeper | Versão do nó ou número da transação | [@kleppmann2016; @kleppmann2017, p. 303] |
| etcd | Revisão da chave da trava | [@kingsbury2020] |
| Redlock | Nenhum: o valor é aleatório | [@kleppmann2016] |

O Chubby merece uma leitura atenta. A dona pede um *sequencer*, uma sequência de bytes com o nome da trava, o modo e a geração, e o passa ao servidor que vai usar. O servidor pode conferir de dois modos: perguntando ao Chubby ou comparando com o mais recente que já viu [@burrows2006, p. 5]. O segundo modo é o programa da aula.

O token supõe donas honestas. Ele barra quem se engana, e não quem mente sobre o próprio número [@kleppmann2017, p. 304]. Um defeito pode ter o mesmo efeito de uma mentira, e esta conta é da aula: se um robô envia 9.999 por engano, o destino guarda esse valor e passa a recusar todas as donas legítimas. A exclusão continua de pé, e o progresso acabou. O primeiro modo do Chubby evita isso, porque o destino confirma o número com quem o deu.

Para servidores que não podem ser alterados, há um remendo assumido: se a dona some, a trava fica reservada por até um minuto antes de ir para outra. O artigo chama essa espera de imperfeita e diz que ela protege de problemas do dia a dia com atrasos e reinícios [@burrows2006, p. 5]. É uma descrição honesta de eficiência sem garantia.

## A norma da web já tem o destino que compara

O destino que recusa o atrasado não precisa ser inventado. Ele está no protocolo HTTP. Cada resposta pode trazer uma etiqueta da versão (`ETag`). A cliente devolve essa etiqueta em `If-Match` ao gravar, e o servidor só aplica a mudança se a versão atual ainda for aquela. A norma diz para que serve: evitar a "atualização perdida", em que uma cliente sobrescreve sem querer o trabalho de outra feito em paralelo [@rfc9110, seção 13].

É a gravação por versão do experimento, a que zerou as perdas sem trava. Leia com cuidado duas palavras da norma. A etiqueta precisa ser **forte**, isto é, mudar sempre que o conteúdo muda; uma etiqueta fraca não serve para isso [@rfc9110, seção 8.8]. E a comparação precisa ser **indivisível** com a gravação, dentro do servidor.

Armazenamento de objetos adotou o mesmo vocabulário. A documentação do Amazon S3 descreve gravar com `If-None-Match`, que falha se o objeto já existe, e com `If-Match`, que falha se a etiqueta mudou [@aws2026]. O primeiro resolve "só um robô cria o relatório de hoje". O segundo resolve "só grava quem leu a versão atual". Muito código de trava em volta de arquivos fica desnecessário.

O sistema de arquivos em rede NFS 4.1 padroniza um parente próximo. Cada conjunto de travas de uma dona tem um identificador com um contador, que o servidor aumenta a cada mudança. Se a cliente manda um contador menor que o atual, o servidor é obrigado a devolver um erro próprio, de estado antigo. Mandar zero desliga a conferência, e a norma diz que essa é a escolha comum em leituras e gravações [@rfc8881, seção 8.2]. Dois detalhes ensinam. O contador ordena mudanças da **mesma** dona, como o segundo número do par acima, e não donas diferentes. E a proteção existe, mas quem não a pede não a tem.

## Quando quem concede é quem recebe a escrita

O armazenamento de blobs do Azure mostra a configuração de Gray e Cheriton em um produto atual. A concessão é sobre o próprio objeto, de 15 a 60 segundos ou sem fim. Enquanto ela vale, toda gravação precisa trazer o identificador da concessão, ou é recusada com o código 412 [@azure2026]. O identificador é único e **não** é crescente.

Por que ali a ordem não faz falta? Porque o destino sabe quem é a dona atual. Não precisa deduzir pela comparação de números. A igualdade é suficiente, como no quarto desenho do experimento, e a etapa de registro é o próprio ato de pegar a concessão.

Um detalhe da documentação mostra o cuidado do desenho: uma concessão vencida ainda pode ser renovada, desde que o objeto não tenha sido modificado nem concedido a outra nesse meio-tempo [@azure2026]. O prazo só libera o recurso para outras. Se ninguém o quis, a dona atrasada não perdeu nada. Isso é possível porque o serviço vê os dois fatos, a concessão e a modificação, no mesmo lugar.

Falta um cuidado para quem usa. A conferência vale "enquanto a concessão está ativa". Se a dona manda uma gravação **sem** identificador depois do vencimento, e ninguém pegou a concessão, a gravação passa. Mande sempre o identificador e a etiqueta da versão. O primeiro diz quem você é; a segunda, o que você leu.

## Quando o destino não sabe comparar
Sanfilippo tem razão em que muitos recursos não comparam nada. Para arquivos, Kleppmann sugere um contorno, pôr o token no nome, e avisa que alguma conferência continua necessária [@kleppmann2017, p. 303]. Vale ver para onde ela vai; a análise é da aula. B grava `relatorio-34`. A acorda e grava `relatorio-33`. Nada foi sobrescrito. A pergunta "qual vale?" passou para quem lê, que precisa escolher o maior número. A tela que lista a pasta e pega o arquivo mais recente pela hora escolhe o 33, que chegou por último. Se houver um ponteiro para a versão atual, é a troca do ponteiro que precisa ser condicional. A conferência mudou de lugar, e todo leitor passou a depender dela.

## No banco de dados, conferir e gravar precisam ser um comando só

O comentário da linha 13 avisa que comparar e gravar devem ser indivisíveis. O erro clássico é escrever dois comandos. Com um, o banco faz a verificação e a mudança sob a mesma proteção:

```sql rodar
create table relatorio (dia date primary key, maior_token integer, texto varchar);
insert into relatorio values ('2026-12-26', 0, '');

update relatorio set maior_token = 34, texto = 'de B'
where dia = '2026-12-26' and maior_token <= 34
returning 'B gravou' as resultado;

update relatorio set maior_token = 33, texto = 'de A'
where dia = '2026-12-26' and maior_token <= 33
returning 'A gravou' as resultado;

select * from relatorio;
```

O segundo `update` não encontrou linha e não devolveu nada. Não houve erro. O programa **precisa** olhar quantas linhas mudaram: zero quer dizer "você perdeu a vez", e tratar zero como sucesso desfaz toda a proteção.

## Fila de espera: acordar uma, e não todas

O artigo do ZooKeeper mostra duas travas. Na primeira, todas as interessadas tentam criar o mesmo nó. Quando a dona sai, todas acordam e só uma ganha, o que os autores chamam de efeito manada. Na segunda, cada uma cria um nó numerado e vigia só o imediatamente anterior ao seu [@hunt2010, p. 6].

A conta explica o ganho. Com $k$ esperando, a primeira gera $k$ avisos na primeira saída, $k-1$ na seguinte, e assim por diante: $k(k+1)/2$ no total. A segunda gera $k$. Para 100 robôs, 5.050 contra 100. E o nó some sozinho se a sessão da dona expira, então a fila também tem prazo por dentro, com tudo o que esta aula diz sobre ele. O número do nó pode ser enviado ao destino como token.

## Devolver também tem uma corrida

Ao terminar, a dona apaga a trava. Se o prazo já venceu e a trava é de outra, ela apaga a **da outra**, e uma terceira entra. A defesa é gravar um valor único ao pegar e só apagar se o valor ainda for o seu, em uma operação só. A documentação do Redis descreve exatamente isso [@redis2026]. Note a semelhança: é outra gravação condicional. O valor aleatório resolve a devolução, porque ali a igualdade é suficiente. Ele não ordena donas.

## Travas por consenso, com o tempo dentro do pedido

Uma linha de pesquisa põe o prazo no próprio consenso. A dissertação de Rezende, na UFU, modela a concessão como um comando com quatro campos: recurso, processo, início e fim. Pedidos para recursos diferentes não se atrapalham e não precisam de ordem entre si; pedidos para o mesmo recurso entram em fila, e um conflito adia o início sem encurtar a duração [@rezende2017, p. 70]. O trabalho usa um consenso generalizado, que aproveita essa liberdade de ordem.

O modelo deixa explícita uma hipótese que produtos costumam esconder: a diferença entre os relógios de dois processos tem um limite, e nenhuma concessão pode ser menor que ele [@rezende2017, p. 70]. Uma trava de 1 segundo em máquinas cujo relógio difere em 2 não é uma trava curta. Não é nada.

# quebre

## Conferir de novo antes de gravar, e outras três defesas que não fecham a janela

O programa quebrado da aula grava depois de uma pausa. As correções que aparecem primeiro em uma revisão de código são estas.

| Defesa | O que melhora | Execução que ainda falha |
|---|---|---|
| Conferir a hora logo antes de gravar | A janela encurta | A pausa cai entre a conferência e o envio |
| Renovar a trava em segundo plano | O trabalho pode ser longo | A renovação para junto com o processo congelado |
| Aumentar o prazo | Trocas indevidas ficam raras | Uma pausa maior; e a volta depois da queda demora |
| Usar cinco servidores de trava | Aguenta a queda de um servidor de trava | A dona congela depois de receber as cinco confirmações |

A última linha é a mais cara e a mais enganosa. Replicar o serviço de travas protege **a trava**. A pausa acontece na dona.

## O que aconteceu quando alguém mediu

Kingsbury testou as travas do etcd 3.4.3 em 2020. O etcd usa Raft, e suas operações de chave e valor se comportaram bem. As travas, não. Com concessões de 1 a 3 segundos, a exclusão falhou depois de poucos minutos de teste, **mesmo em grupos saudáveis**. Com concessões de 2 segundos, cinco processos e uma pausa provocada a cada 5 segundos, cerca de 18% das atualizações confirmadas se perderam [@kingsbury2020].

Parte era defeito: o servidor não conferia se a concessão ainda valia depois de esperar a vez. O defeito foi apontado e tinha conserto. A outra parte não tem, e o relatório diz que violações de exclusão não podem ser eliminadas por completo. O que funcionou no teste foi amarrar a gravação à chave da trava, em uma transação do próprio etcd. O relatório também avisa o limite disso: uma mudança em vários passos ainda pode parar no meio [@kingsbury2020].

::: limite Como usar esse número
Os 18% vêm de um cenário agressivo, montado para mostrar a falha: concessão muito curta e pausas frequentes. O número prova que a falha existe e é reproduzível. Não estima a taxa na sua produção. Para isso, meça a distribuição das suas pausas e use a conta do prazo.
:::

Do outro lado, o Chubby registrou o que acontece quando o serviço de travas some. Em uma amostra de suas células, foram 61 interrupções em 700 dias de célula, 52 delas com menos de 30 segundos, e a maioria das aplicações não sentia as curtas [@burrows2006, p. 11]. A causa principal das longas foi manutenção de rede. É um serviço de uma empresa só, medido pelos autores, em 2006. Serve de lembrete: o serviço de travas entra na lista de coisas das quais o seu sistema depende para funcionar.

## O caso Redlock: duas perguntas que a discussão misturou

O Redlock pega a trava em cinco servidores Redis independentes e considera sua a que conseguiu na maioria, se sobrou tempo. Vale separar o debate em duas perguntas.

**O algoritmo entrega a trava a duas clientes?** Kleppmann mostra uma execução: a cliente 1 pega A, B e C; o relógio de C salta e a trava vence ali; a cliente 2 pega C, D e E [@kleppmann2016]. Sanfilippo responde que saltos de relógio podem ser evitados pela operação, que o algoritmo só precisa que as máquinas contem intervalos com erro limitado, e que a cliente confere o tempo **depois** de juntar a maioria, o que descarta respostas lentas [@antirez2016]. Nesse último ponto ele está certo: a pausa durante a aquisição é percebida. Sobre o relógio, os dois concordam no fato (o salto quebra) e discordam sobre quem deve impedi-lo.

**A cliente que pegou pode gravar em segurança?** Aqui Sanfilippo diz que o problema é comum a toda trava com devolução automática, e isso também está certo: é o teorema do limite da trava sozinha. Só que o argumento não defende o Redlock. Ele diz que nenhuma dessas travas serve para correção sem ajuda do destino.

A documentação atual do Redis traz os dois textos e recomenda implementar tokens, em especial para processos demorados, observando que isso vale para qualquer sistema de travas distribuídas [@redis2026]. Dez anos depois, a recomendação para quem precisa de garantia convergiu: a conferência é no destino. Para quem só quer economizar trabalho, continua aberta a divergência de custo. Kleppmann acha cinco servidores um exagero para isso e indica um só, com a ressalva escrita no código [@kleppmann2016].

## Dois destinos, um token, meia operação

A gravação de saldo fica no banco e o comprovante, no armazenamento de objetos. A pega o token 33, grava o saldo e congela. B pega o 34 e grava os dois. A acorda e tenta o comprovante: recusada, porque o 34 já passou por ali. Bom.

Agora mude um detalhe. B cai depois de registrar o 34 no banco e antes de chegar ao armazenamento. A acorda, e o armazenamento nunca viu o 34. O comprovante de A é aceito, ao lado de um saldo que B alterou. Cada destino obedeceu à regra. O par está incoerente.

O token ordena os acessos a **um** destino. Coerência entre dois é outro problema, com outras ferramentas: um só banco com transação, a publicação do fato na mesma transação ou uma saga, que têm aulas próprias. Quem usa uma trava para "amarrar" dois sistemas está tentando fazer uma transação distribuída sem o protocolo dela.

## A trava que ninguém confere em uma parte do código

O Chubby escolheu travas **consultivas**: a trava só conflita com quem pede a mesma trava, e nada impede outra parte do sistema de mexer no dado [@burrows2006, p. 5]. Quase todas as travas distribuídas são assim. O risco aparece com o tempo. O robô da noite pega a trava; a tela de correção manual, escrita dois anos depois por outra equipe, não sabe que ela existe.

Esse é um motivo de projeto para preferir a regra no destino. Uma chave única ou um `where versao = ...` vale para todos os caminhos, inclusive o que ainda não foi escrito. A trava vale para quem se lembrou.

## "A trava nunca falhou" e "eu salvei"
As duas frases foram ditas na mesma reunião, sobre o mesmo defeito, e as duas eram verdade. A fundação, as pessoas e os números desta cena são fictícios.

A fundação paga bolsas a 2.300 atletas. Às 23h, o robô da equipe de Lorena pega a trava `folha`, lê todas as bolsas, calcula e grava até perto da uma da manhã. Zuleide, da secretaria, corrige valores por uma tela que outra equipe fez dois anos depois. A tela não sabe que a trava existe.

Às 23h40, Zuleide sobe a bolsa de Miro de R\$ 900 para R\$ 1.400. A tela diz "salvo". À 0h50, o robô grava o valor que tinha lido às 23h05. Miro recebe 900. Na segunda, alguém escreve no chamado: "secretaria esqueceu de atualizar". Em oito meses, isso aconteceu 17 vezes em 1.040 correções. Zuleide passou a fotografar a tela.

### Como a proteção saiu sem ninguém notar
Até março, o robô só gravava se a versão da linha fosse a mesma que ele tinha lido. Uma revisão de código tirou a conferência, com um comentário de Caetano: "redundante, a trava já garante". A documentação dizia "acesso exclusivo à folha durante o fechamento". Ele leu, acreditou e simplificou. A revisora aprovou em quatro minutos.

É a história do começo da aula: a trava nasceu para que dois robôs não repetissem trabalho, e um dia alguém apoiou nela uma promessa maior. Procurar quem errou leva a Caetano, que seguiu o texto, ou a Zuleide, que fez o próprio trabalho.

Há um experimento que ajuda a entender o relaxamento. Dietlind Cymek, Anna Truckenbrodt e Linda Onnasch pediram a 42 pessoas que procurassem defeitos em imagens de placas eletrônicas. Metade recebia as placas já conferidas por um robô. Nos cinco defeitos que o robô deixou passar, quem trabalhava sozinho achou 4,2, em média, e quem vinha depois dele, 3,3 [@cymek2023, p. 7 e 8]. O detalhe que interessa: as pessoas dos dois grupos olharam quase a placa toda, pelo mesmo tempo, e se disseram igualmente responsáveis. **Ninguém percebeu que estava olhando menos.**

É um estudo pequeno, com estudantes, em laboratório, e as autoras pedem repetição com mais gente [@cymek2023, p. 8]. Um revisor de código não é um inspetor de placas. Fica como hipótese da aula: "já tem uma trava" pode baixar a atenção de quem revisa, sem que a pessoa sinta.

### Quem paga por cada conserto
Lorena propôs primeiro o que era mais perto dela: a tela passa a pedir a mesma trava. Zuleide perguntou o que isso queria dizer. Queria dizer ficar das 23h à uma sem corrigir nada, justamente nos cinco dias do mês em que a secretaria trabalha até a meia-noite. E a próxima tela, feita por uma terceira equipe, também não saberia da trava.

Outra pessoa sugeriu um aviso: "não corrigir após as 23h". É de graça, e transfere o defeito para a memória de Zuleide.

Ficou a conferência de volta, no destino. O robô grava só se a versão for a que ele leu, e **conta as recusas**. O preço caiu sobre Lorena: três dias de trabalho e uma lista, às 7h, das linhas que o robô não conseguiu gravar. Alguém precisa recalculá-las antes das 9h, quando o arquivo vai ao banco. Ela pediu, e conseguiu, que nesses cinco dias uma pessoa da secretaria ajude. A trava continuou onde estava, com a frase corrigida: "evita dois robôs ao mesmo tempo; não protege contra a tela nem contra outros programas".

Faltava uma mensagem. Lorena escreveu ao mesmo grupo que tinha recebido os 17 chamados: "As correções estavam salvas. O nosso robô gravou por cima. Zuleide avisou em maio, e nós respondemos que a trava não falhava."

::: exercicio A linha que parece sobrar
Em uma revisão, você vê uma conferência de versão ser removida, com a justificativa "redundante, já temos a trava". Quem propõe está há duas semanas no time. Escreva o seu comentário, em até seis frases.
:::
::: solucao
Uma versão: "Boa pergunta, porque a documentação dá mesmo a entender que sobra. A trava impede dois robôs ao mesmo tempo, mas vence em 30 segundos e não vale para a tela da secretaria, que grava na mesma tabela. A conferência cobre esses dois casos. Você consegue escrever um teste em que a tela grava no meio do cálculo? Se ele passar sem esta linha, eu aprovo a remoção. De qualquer jeito, vamos corrigir a frase da documentação que induziu a isto, e pode pôr o seu nome na mudança."

**Correção, de 0 a 5.** Diz **qual** execução a linha protege, e não só "é mais seguro" (2). Aponta quem mais grava no mesmo lugar (1). Propõe uma prova que poderia dar razão à outra pessoa (1). Conserta a fonte do engano, sem expor quem perguntou (1).
:::

**Um degrau acima.** Uma principal pede que toda trava traga, na mesma linha, o que ela **não** protege e quem mais escreve naquele dado; e que remover uma conferência exija dizer o que fica no lugar. Uma diretora repara que a tela e o robô nasceram em duas equipes, pagas por dois projetos, sobre uma tabela sem dono. Foi ela quem aprovou os dois orçamentos, com um ano de diferença, e nenhum dos formulários perguntava "quem mais grava aqui?".

## Trocar a trava por um dono fixo não elimina a trava

Uma saída comum é não disputar: todas as mensagens da conta 17 vão para o mesmo consumidor, que processa uma por vez. Sem disputa, sem trava. É um bom desenho, e diminui muito a coordenação.

Esta leitura é da aula: a trava não sumiu, mudou de nome. Alguém decide qual consumidor é dono da partição, e troca essa decisão quando ele para de responder. É uma concessão com prazo. O consumidor antigo pode estar congelado com meia mensagem processada, e acordar depois da troca. A pergunta da aula volta inteira: quem recusa a gravação dele? Se o destino confere uma chave única ou uma versão, a troca é segura. Se a equipe confiou em "só existe um consumidor", o defeito está lá, mais difícil de ver, porque ninguém escreveu a palavra trava.

O ganho real do dono fixo é outro: a troca acontece poucas vezes por dia, e não a cada operação. Diminui a frequência do problema e o custo da coordenação. Não muda o que é preciso no destino.

# agora

Os exercícios sobem do diagnóstico à demonstração. Responda antes de abrir a solução.

::: exercicio Eficiência ou correção
Classifique cada trava e diga o que aconteceria com duas donas por um minuto: (a) só um robô recalcula o cache da página inicial; (b) só um robô envia o lote de cobranças a uma empresa parceira; (c) só um robô apaga arquivos temporários com mais de 7 dias.
:::

::: solucao
(a) Eficiência. O cache é calculado duas vezes, com o mesmo resultado. Uma trava com prazo resolve.

(b) Correção. Clientes podem ser cobrados duas vezes, e o efeito é fora do seu banco. A trava não garante. Dê a cada cobrança uma identidade e peça que a parceira recuse repetição. Se ela não oferece isso, registre a intenção antes de enviar e concilie depois, porque sem ajuda do destino resta detectar.

(c) Eficiência, por um motivo que vale notar: apagar o que já foi apagado não muda nada. A operação é **idempotente**. Muitas vezes, em vez de proteger a operação com trava, dá para reescrevê-la até que repetir não faça mal.
:::

::: exercicio A margem do relógio
Uma concessão dura 20 segundos no serviço. Os relógios variam até 2%. A resposta do serviço pode levar até 3 segundos. Por quanto tempo a dona pode se considerar dona, contando do envio do pedido? E se um colega contar do recebimento?
:::

::: solucao
Do envio: $20 \cdot 0{,}98/1{,}02 \approx 19{,}2$ s. A demora da resposta já está dentro desse tempo, então a dona que espera 3 s pela resposta tem cerca de 16 s de trabalho.

Do recebimento, com os mesmos 19,2 s, ela pararia cerca de 22 s depois do envio, e o serviço pode ter liberado aos $20/1{,}02 \approx 19{,}6$ s depois da concessão. Haveria mais de 2 segundos com duas donas, sem pausa nem queda. O colega precisaria descontar os 3 s, o que só é possível se esse limite for garantido, e na prática não é.
:::

::: exercicio Trava em SQLite com conferência no destino
Escreva `pegar` e `gravar` com o banco como único juiz. O token cresce no banco, a gravação confere em um comando só e a função diz se a dona perdeu a vez. Mostre A congelada, B assumindo e A sendo recusada. O tempo é um número passado à função.
:::

::: solucao
```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE trava (nome TEXT PRIMARY KEY, vence INTEGER, token INTEGER);
    CREATE TABLE relatorio (dia TEXT PRIMARY KEY, guarda INTEGER, texto TEXT);
    INSERT INTO trava VALUES ('noite', 0, 32);
    INSERT INTO relatorio VALUES ('2026-12-26', 0, '');
""")


def pegar(agora, prazo=30):
    with banco:
        linha = banco.execute(
            "UPDATE trava SET vence = ?, token = token + 1 WHERE nome = 'noite' AND vence <= ? RETURNING token",
            (agora + prazo, agora),
        ).fetchone()
    return linha and linha[0]


def registrar(token):
    with banco:
        return (
            banco.execute(
                "UPDATE relatorio SET guarda = ? WHERE guarda < ?", (token, token)
            ).rowcount
            == 1
        )


def gravar(token, texto):
    with banco:
        return (
            banco.execute(
                "UPDATE relatorio SET texto = ? WHERE guarda = ?", (texto, token)
            ).rowcount
            == 1
        )


a = pegar(agora=0)
print("A:", a, registrar(a), "| B tenta aos 10 s:", pegar(agora=10))
b = pegar(agora=35)
print("B:", b, registrar(b), "grava:", gravar(b, "relatório de B"))
print("A acorda e grava:", gravar(a, "relatório de A"))
print(banco.execute("SELECT * FROM relatorio").fetchone())
```

Três comandos condicionais fazem todo o trabalho, e cada um devolve se valeu. Como a trava e o relatório estão no **mesmo** banco, há uma pergunta honesta a fazer: por que não uma transação só, sem trava? Se o cálculo leva segundos, a transação cabe. A trava com prazo se justifica quando o trabalho leva minutos, e segurar uma transação aberta por minutos atrapalharia as outras.
:::

::: exercicio Dois destinos
Mostre, com uma sequência de no máximo seis passos, que o token conferido em cada um de dois destinos não garante que os dois terminem com dados da mesma dona. Depois proponha uma mudança que garanta isso, e diga o que ela custa.
:::

::: solucao
(1) A pega 33. (2) A grava no destino X. (3) A congela, B pega 34. (4) B grava em X e cai. (5) A acorda e grava em Y, que nunca viu o 34: aceita. (6) Ninguém mais grava. X tem dado de B, e Y, de A.

Uma mudança: B, antes de qualquer gravação, registra o 34 nos **dois** destinos, e só grava se os dois confirmarem. Então o passo 5 é recusado. Se B cair depois de registrar e antes de gravar, X e Y ficam com dados antigos, talvez de donas diferentes, até que uma terceira dona complete. O custo é uma ida a mais a cada destino e a necessidade de alguém que termine o trabalho. A garantia obtida é "nenhuma dona antiga interfere", e não "os dois mudam juntos". Para isso é preciso gravar um só registro que aponte para as versões dos dois, e trocar o ponteiro em um comando.
:::

::: exercicio Questão de qualificação
Considere um destino que só oferece "gravar" e "ler", sem condição e sem token, em uma rede sem limite de tempo. Um colega propõe este protocolo: a dona grava seu nome em uma chave, espera $\Delta$ segundos, lê a chave e, se ainda vir o próprio nome, considera-se dona. (a) Sob qual hipótese de tempo ele garante exclusão na entrada? (b) Mostre uma execução que o quebra sem essa hipótese. (c) Relacione com a hierarquia de Herlihy.
:::

::: solucao
(a) Suponha que toda gravação é aplicada até $\Delta$ depois de a cliente ter lido a chave **vazia**, e que só grava quem leu vazia. Se A vê o próprio nome depois de esperar $\Delta$, toda gravação de quem leu a chave vazia antes da gravação de A já foi aplicada, e nenhuma venceu a de A. Quem ler depois verá a chave ocupada e não gravará. Então só A entra. A hipótese é um limite conhecido para mensagens **e** pausas.

(b) B lê vazia e congela antes de gravar. A lê vazia, grava "A", espera $\Delta$, lê "A" e entra. B acorda, grava "B", espera $\Delta$, lê "B" e entra. Há duas donas. O nome de A foi sobrescrito, e A não tem motivo para ler de novo.

(c) O protocolo tenta conquistar uma trava usando só leitura e escrita. Herlihy mostra que esses registros estão na base da hierarquia e não constroem, sem espera, objetos que testam e marcam [@herlihy1991]. A saída (a) escapa comprando uma hipótese de tempo. A outra saída é um destino mais forte, com gravação condicional. São as mesmas duas saídas da impossibilidade do consenso: mais sincronia ou um objeto mais forte.
:::

## Roteiro de pesquisa: suas pausas cabem no seu prazo?

Um estudo de três a quatro semanas, com dados que quase toda equipe pode produzir.

- **Pergunta.** Em um serviço real, com que frequência o tempo entre conferir a trava e o destino aplicar a gravação passa do prazo restante?
- **Método.** Registrar três instantes em relógio monotônico: o envio do pedido da trava, a última conferência e a confirmação do destino. Um processo auxiliar, que dorme 10 ms e mede quanto dormiu de verdade, revela pausas mesmo sem trava em uso.
- **Análise.** Estimar a cauda das pausas e comparar com o modelo $(m/t)^a$ usado na conta do prazo. Se a cauda real for mais leve, o risco foi superestimado.
- **Ameaças.** Quatro semanas quase não contêm eventos raros, que são os que importam. O processo auxiliar pode ser suspenso de modo diferente do principal. Máquinas de teste pausam menos.
- **Decisão que muda.** Se houver um só caso acima do prazo em uma trava de correção, a conferência vai para o destino. Se não houver nenhum, a conclusão é "não observado em $n$ usos", e não "impossível". Com zero casos em $n$ usos independentes, a taxa real ainda pode chegar a cerca de $3/n$ com 95% de confiança, porque $(1-3/n)^n \approx e^{-3} \approx 0{,}05$.

# lembrar

## O que sobrou de pé

1. O prazo troca a certeza de exclusão pela certeza de continuar. Nenhum ajuste desfaz a troca.
2. A garantia mora onde o efeito acontece. Token, versão e chave única são três formas de o destino recusar.
3. Token só na gravação protege quem **substitui**. Quem lê e depois grava precisa registrar antes ou gravar por versão.
4. Ordem é necessária quando o destino só vê a gravação. Identidade é suficiente quando a dona se registra antes.
5. O token cuida de um destino e de uma etapa. Vários destinos e trabalho pela metade são outros problemas.

```svg alt="Escada de quatro degraus: nada, trava com prazo, token no destino, gravação condicional sem trava. Os dois últimos estão marcados como garantia" legenda="Leia da esquerda para a direita. A altura mostra quanto o resultado depende de sorte com o tempo: quanto mais alto, menos sorte. Os degraus com borda branca continuam certos depois de uma pausa longa."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="14" y="176" width="88" height="44" fill="#fb8b8b"/><rect x="108" y="136" width="88" height="84" fill="#facc15"/><rect x="202" y="92" width="88" height="128" fill="#34d399" stroke="#e6edf3" stroke-width="3"/><rect x="296" y="62" width="88" height="158" fill="#6aaeff" stroke="#e6edf3" stroke-width="3"/><g font-size="15" fill="#14181d" text-anchor="middle" font-weight="700"><text x="58" y="203">sem nada</text><text x="152" y="166">trava</text><text x="152" y="186">com prazo</text><text x="246" y="122">token</text><text x="246" y="142">conferido</text><text x="340" y="92">versão</text><text x="340" y="112">ou chave</text></g><text x="58" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle">repete</text><text x="152" y="124" font-size="15" fill="#facc15" text-anchor="middle">economiza</text><text x="292" y="40" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">garantem no destino</text></svg>
```

## O que ainda se discute

::: aberto Prazos corretos sem parar o sistema
**O problema.** Prazos de liderança evitam consultar a maioria a cada leitura. Mal feitos, permitem leitura antiga.

**O estado.** Davis e outros relatam que implementações conhecidas de consenso têm erros de prazo registrados desde 2016 e ainda abertos em 2025, e propõem um desenho em que o próprio registro serve de prazo [@davis2025, p. 1]. Outro caminho é a prova por máquina: o Grove, de 2023, se apresenta como a primeira biblioteca do seu tipo a tratar concessões com prazo junto com queda, troca de grupo e rede não confiável [@sharma2023, p. 1].

**Como investigar.** Escolher uma biblioteca de travas aberta, escrever o modelo dela com relógios que andam em ritmos diferentes e procurar por máquina uma execução com duas donas. **Ameaça:** o modelo pode não ser o código. **O que mudaria a conclusão:** encontrar implementações amplamente usadas sem nenhum erro desse tipo.
:::

::: aberto Quanto se erra em aplicações comuns
**O problema.** Sabemos que coordenação feita à mão erra muito em aplicações abertas. Sabemos menos sobre as consequências em produção.

**O estado.** O estudo de Tang e outros confirmou 33 problemas com quem mantém os projetos [@tang2022]. O resumo não diz quantos causaram prejuízo a alguém.

**Como investigar.** Procurar, em relatos públicos de incidente, os que citam trava vencida ou duas donas, e classificar se a trava era de eficiência ou de correção e se o destino conferia. **Ameaça:** incidente discreto não é publicado. **O que mudaria a conclusão:** descobrir que a maior parte dos prejuízos vem de travas que ficam **presas**, e não de travas em dobro. Isso daria razão a quem prioriza progresso.
:::

::: limite Qual é a informação mínima sobre falhas
**A pergunta.** Se atrasos não têm limite, exclusão com quedas exige alguma informação sobre quem falhou. Quanto?

**O que há.** Ela é tratada como teoria por Delporte-Gallet e outros em 2005, para mensagens [@delporte2005], e em 2021, para memória compartilhada [@delporte2021]. Nesta pesquisa só tivemos acesso às fichas dessas obras, e por isso não resumimos os resultados.

**Como investigar.** É um tema para quem gosta de prova: ler os dois artigos em ordem e perguntar que detector de falhas um serviço de nuvem de fato oferece. **O que mudaria a conclusão prática:** um provedor garantir, em contrato, que uma máquina declarada morta não envia mais nada. Desligar ou isolar a máquina antiga antes de entregar a trava busca o mesmo efeito, e desloca o problema para a garantia do isolamento. Kleppmann avisa do risco oposto: mal desenhado, o desligamento automático pode derrubar os dois nós [@kleppmann2017, p. 158].
:::

## Perguntas para revisar um desenho com trava

1. Se duas donas existirem por um minuto, o que se perde? Escreva a resposta ao lado do código.
2. Quem recusa a atrasada: o serviço de travas ou o destino?
3. O trabalho lê antes de gravar? Então onde a dona se registra?
4. O número zera se o serviço reiniciar?
5. O programa olha quantas linhas a gravação mudou?
6. Dá para trocar a trava por uma chave única, uma versão ou uma operação que pode repetir?

A sexta resolve mais casos do que as outras cinco, e elimina um serviço da lista de dependências.
