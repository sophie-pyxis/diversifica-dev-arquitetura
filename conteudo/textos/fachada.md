# ideia
## A construção civil já sabe o que uma peça provisória cobra
A primeira passada comparou a fachada a uma ponte sobre boias. A comparação pode ser levada a sério, porque existe um ofício inteiro dedicado a estruturas que nascem para ser retiradas. São os andaimes, os escoramentos, as fôrmas do concreto. Em inglês, *temporary works*: obras temporárias.

O órgão britânico de saúde e segurança no trabalho responde a quem pergunta se elas merecem menos cuidado. Diz que projeto e montagem pedem o **mesmo grau de atenção** da obra definitiva. E aponta o engano: como ficam pouco tempo no lugar, há uma tendência a achar que importam menos. "Isso é incorreto", escreve o órgão [@hse2026a]. Três recomendações dele servem palavra por palavra a quem vai pôr uma fachada na frente de um sistema antigo.

| O que o ofício exige | O que a fachada costuma ter |
|---|---|
| Alguém que autoriza **pôr carga** e alguém que autoriza **retirar** [@hse2026a] | Uma data de entrada no ar, e nenhuma de saída |
| Estrutura usada só para o fim para o qual foi calculada [@hse2026b] | Uma regra nova por mês, porque "já passa tudo por ali" |
| Uma pessoa coordenadora com autoridade para parar a obra [@hse2026b] | Um time de plataforma que descobre a regra depois de publicada |

O órgão acrescenta uma observação técnica. As falhas costumam vir de carga subestimada, em especial da carga que chega **de lado** [@hse2026a]. Uma escora é calculada para o peso que vem de cima. A fachada é calculada para pedidos por segundo. O que a derruba, como você verá em seis incidentes, quase nunca é o pedido a mais. É a regra que chegou de lado.

## Três peças diferentes atendem pelo mesmo nome
"Fachada" virou o nome de qualquer coisa que fica na frente. Para falar de risco, é preciso separar pelo que ela **faz** com o pedido.

::: definicao Fachada, rota e tradução
Seja $r$ um pedido. Uma **fachada** $F$ é uma peça que recebe todo $r$ de um conjunto de clientes e aplica duas funções:
- a **rota** $\rho(r)$, que escolhe um destino entre o sistema antigo $V$ e o novo $N$;
- a **tradução** $\tau$, que altera o pedido na ida ou a resposta na volta.

A fachada é **transparente** quando $\tau$ não altera nada: a resposta que a pessoa recebe é a que o destino deu.
:::

A definição é da aula. Dela saem três peças:

- **Desvio puro.** Só tem rota. A tabela diz que `/extrato` vai para o novo, e o resto vai para o antigo.
- **Desvio com tradução.** Tem rota e troca de formato: o antigo responde em um formato, o aplicativo espera outro.
- **Fachada que decide.** A tradução depende do estado do negócio: calcula tarifa, aplica desconto, completa campo que falta.

Quem herda uma fachada raramente sabe qual das três recebeu. A resposta decide se a peça sai em uma tarde ou em um ano.

::: lema Quando a fachada pode sair
Suponha que uma fachada seja transparente e que, para todo pedido, a rota aponte para o mesmo destino $N$. Então mandar os clientes direto a $N$ devolve a cada pedido a mesma resposta que ele receberia pela fachada.

Se a fachada não é transparente, existe ao menos um pedido cuja resposta muda no dia da retirada.
:::

::: demonstracao
Primeira parte. Com a fachada, a resposta a $r$ é $\tau(\rho(r)(r))$. Como a rota é sempre $N$, isso é $\tau(N(r))$. Como $\tau$ não altera nada, é $N(r)$. Sem a fachada, a resposta é $N(r)$. As duas são iguais.

Segunda parte. Se $\tau$ altera alguma coisa, há um $r$ com $\tau(N(r)) \ne N(r)$. Sem a fachada, esse $r$ recebe $N(r)$, que é outra resposta. ∎
:::

A prova é curta, e o uso dela é grande. Ela diz que **a retirada tem duas condições, e só uma aparece no painel de tráfego**. "Cem por cento já vai para o novo" cumpre a condição da rota. A da tradução fica escondida até o dia em que alguém desliga a peça e um campo some. O lema fala de conteúdo da resposta. Não promete o mesmo tempo, nem a mesma identidade de quem chama, e as duas coisas também precisam de conferência.

## O dia a dia e a mudança de regra são dois sistemas
A fachada tem dois serviços dentro. Um encaminha pedidos, o tempo todo. O outro muda a tabela, de vez em quando. O vocabulário de redes chama o primeiro de **plano de dados** e o segundo de **plano de controle**.

Mike Furr, da AWS, explica por que separá-los. O plano de controle tem mais partes móveis, e por isso tem mais chance de falhar. O plano de dados é o que as pessoas usam. O desenho que ele defende se chama **estabilidade estática**: quando o controle cai, os dados continuam com a última informação que tinham. A novidade não chega, e tudo o que funcionava continua funcionando [@furr2019].

```svg alt="Um painel de regras liga-se por uma seta tracejada a uma cópia da fachada, que guarda a tabela na memória e em disco. Da cópia saem duas setas cheias, para o antigo e para o novo" legenda="A seta tracejada é o plano de controle: usada de vez em quando. As cheias são o plano de dados: usadas em todo pedido. O caminho cheio precisa funcionar com o tracejado cortado."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="10" y="14" width="166" height="62" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="93" y="40" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Painel de regras</text><text x="93" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">muda a tabela</text><path d="M93 76V113" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M93 122l-7 -12h14z" fill="#a9b7c6"/><text x="106" y="103" font-size="15" text-anchor="start" fill="#facc15">se cair, nada muda</text><rect x="10" y="122" width="166" height="84" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="93" y="147" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Cópia da fachada</text><text x="93" y="169" font-size="15" text-anchor="middle" fill="#e6edf3">tabela na memória</text><text x="93" y="190" font-size="15" text-anchor="middle" fill="#e6edf3">e em disco</text><path d="M176 146H262M176 182H262" stroke="#a9b7c6" stroke-width="2.5"/><path d="M272 146l-12 -7v14zM272 182l-12 -7v14z" fill="#a9b7c6"/><rect x="272" y="122" width="118" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="331" y="147" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Antigo</text><rect x="272" y="168" width="118" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="331" y="193" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Novo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M176 182H262"/></circle></svg>
```

Aplicado à fachada, o princípio vira uma pergunta que se faz em cinco minutos: *se o painel de regras estiver fora do ar e uma cópia reiniciar, ela sabe para onde mandar os pedidos?* Quando a tabela só existe no painel, a resposta é não. A cópia volta vazia. A peça que tinha uma dependência passou a ter duas.

## "Ponto único de falha" quer dizer três coisas
A primeira passada trouxe a pergunta da entrevista: a fachada não é só mais um ponto único de falha? A frase junta três riscos, e cada um tem um remédio que não serve para os outros.

| Leitura | O que é único | Remédio | O que o remédio não cobre |
|---|---|---|---|
| Física | A máquina ou o prédio | Cópias em zonas separadas | Um erro igual em todas |
| Lógica | A tabela, a versão, o certificado | Mudança em ondas, volta rápida | A queda de um prédio |
| Organizacional | O time que aprova cada regra | Dono por rota, regra curta | As duas anteriores |

A documentação da AWS avisa que a camada de desvio pode virar ponto único de falha ou gargalo. Em seguida diz que usar o produto de gateway da própria AWS **mitiga** o risco, porque ele funciona em várias zonas [@awssf]. Isso é verdade na primeira linha da tabela. O produto não tem como cuidar das outras duas, já que a regra errada é escrita por quem o contrata.

A mesma página traz um exemplo involuntário de outra dependência. O roteiro sugere um serviço de nome Refactor Spaces para montar a fachada, e um aviso informa que ele deixou de aceitar clientes novos em 7 de novembro de 2025 [@awssf]. A peça provisória também tem fornecedor, contrato e fim de linha.

## O que fica com as aulas vizinhas
O padrão inteiro está em [aula:strangler]. Quais políticas cabem na entrada é assunto de [aula:gateway], e o servidor de cada tela, de [aula:bff]. Traduzir o modelo antigo sem deixá-lo entrar é o trabalho de [aula:acl]. O disjuntor e a repartição de conexões têm aula própria, [aula:breaker], e a queda que se alimenta sozinha está em [aula:cascata]. Escolher **quem** muda primeiro é de [aula:coorte].

Esta aula fica com a peça: quanto ela precisa aguentar, como ela cai, o que se acumula dentro dela e como se tira.

# imagine
## A placa mostra o peso, e o perigo costuma estar em quem monta
A ponte sobre boias acerta em três coisas: todo mundo passa por ela, ela tem limite, e ela tem data.

Ela engana na causa da queda. Quem olha a ponte pensa no caminhão pesado. Nos incidentes públicos que esta aula lê, o tráfego estava normal. O que mudou foi a própria ponte: alguém trocou uma peça com os carros em cima, e trocou em todas as pontes da cidade no mesmo minuto. Em uma ponte de verdade isso é impossível. Em software, é um botão.

Ela engana também no tamanho. Duas pontes provisórias, uma ao lado da outra, dão mais segurança. Duas cópias da fachada que leem a mesma tabela são, para uma linha errada, uma ponte só.

E a imagem esconde uma pessoa. Enquanto a ponte existe, alguém verifica as boias de madrugada. Quando a obra termina e a ponte fica, essa pessoa continua lá. O nome dela não aparece na planta da cidade.

# preveja
## "São várias cópias, então não é ponto único"
Uma dissertação de mestrado defendida na Universidade de Brasília em 2021 propôs um método para levar sistemas antigos a microsserviços e o avaliou por simulação, em uma aplicação real. O texto trata a peça de entrada com cuidado. Mesmo sendo centralizadora, diz, ela não pode ser considerada um ponto único de falha, porque **tem a capacidade** de rodar em várias instâncias [@lopes2021, p. 135]. Duas páginas depois vem o comando que a cria. Uma das opções é `--replicas 1` [@lopes2021, p. 137].

Era um ambiente de estudo, e uma cópia bastava ao objetivo do autor. O valor do exemplo está em mostrar, no mesmo documento, dois estados que todo projeto confunde: *poder* ter várias cópias e *ter* várias cópias. A frase do desenho é sobre a tecnologia. O comando é sobre a terça-feira.

Mesmo com nove cópias reais, a previsão continua errada pela metade. A engenharia nuclear estuda isso desde que percebeu que bombas de reserva falhavam juntas. Um guia da comissão reguladora dos Estados Unidos separa dois ingredientes de toda falha coletiva: a **suscetibilidade** de cada peça e o **fator de acoplamento**, aquilo que faz a mesma causa chegar a várias. O exemplo é o de duas válvulas de alívio que não abrem porque foram calibradas pelo mesmo procedimento errado [@mosleh1998, p. 6]. O guia acrescenta que melhorar cada peça não reduz, por si, a **fração** das falhas que vem de causa comum.

Troque "procedimento de calibração" por "tabela de rotas". Nove cópias da mesma fachada têm o mesmo programa, a mesma versão, a mesma tabela e o mesmo certificado, vencendo no mesmo minuto. São quatro fatores de acoplamento de fábrica.

## "É provisório, então pode ser mais simples"
A segunda previsão erra no tempo. Xhevahire Tërnava mediu quanto duram as chaves de funcionalidade, outro objeto que nasce para ser retirado. Ela reconstruiu a história de dois projetos abertos grandes. No Kubernetes, metade das chaves ficou ativa por pelo menos **734 dias**. No GitLab, por 185 [@ternava2026, p. 10 e 11]. Oito chaves do primeiro e 25 do segundo já passaram do tempo de vida da mais longeva que alguém conseguiu remover. A autora as chama de permanentes de fato.

Chave não é fachada, e são só dois projetos. A comparação serve para calibrar o palpite. Quando a equipe diz "uns três meses", a experiência com o objeto provisório mais estudado do software responde com números entre seis meses e dois anos, em projetos que têm rotina de limpeza.

## "Ela só encaminha, então é a peça que menos preocupa"
A terceira previsão olha o tamanho do código. A Amazon descreve a frota de entrada do Kinesis, o serviço dela que transporta fluxos de dados, com uma frase que caberia em qualquer fachada: o trabalho é pequeno, mas importante. Ela confere quem chama, limita o volume e encaminha ao grupo certo de servidores [@aws2020]. Em 25 de novembro de 2020, essa peça de trabalho pequeno deixou o serviço com erros por cerca de 17 horas na região da Virgínia, e levou outros serviços junto. Você verá o motivo em "Quebre de propósito". Adianto a parte que contraria a intuição: o gatilho foi **aumentar** a capacidade.

O tamanho do trabalho não mede o tamanho do estrago. O estrago é medido por quem espera do outro lado, e do outro lado da fachada está todo mundo.

# rodar
Os cinco programas usam a ViaSul da primeira passada. Eles rodam na sua máquina, sem rede. As taxas de falha são inventadas: servem para mostrar **qual parcela manda na conta**, e não para prever o próximo feriado.

## A conta das zonas tem uma fórmula, e ela não anda em linha reta
A primeira passada chegou a nove cópias tentando seis, oito e nove. Dá para chegar direto. Se uma cópia atende $c$ pedidos por segundo e o pico é $P$, você precisa de $m = \lceil P/c \rceil$ cópias vivas. Os símbolos $\lceil\ \rceil$ mandam arredondar para cima. Com $z$ zonas iguais e a promessa de perder uma, cada zona leva

$$ k = \left\lceil \frac{m}{z-1} \right\rceil \quad\text{cópias, e o total é}\quad n = z\,k. $$

```python rodar
from math import ceil

pico, por_copia = 1400, 250
vivas = ceil(pico / por_copia)
print("zonas  por zona  total  folga sem uma zona")
for zonas in range(2, 7):
    por_zona = ceil(vivas / (zonas - 1))
    total = zonas * por_zona
    folga = (zonas - 1) * por_zona * por_copia - pico
    print(f"{zonas:5}  {por_zona:8}  {total:5}  {folga:19}")
```

Leia a coluna do total: 12, 9, 8, 10, 12. Espalhar por mais zonas economiza no começo, porque cada zona perdida leva uma fatia menor. Depois encarece, porque não existe meia cópia. O melhor número depende do pico, e muda quando ele muda.

Com três zonas, a regra equivale a ter metade a mais do que o necessário. É a mesma proporção que a AWS descreve para os serviços dela: 50% de capacidade extra, com cada zona trabalhando a 66% do nível em que foi testada [@furr2019].

A fórmula supõe que os pedidos se dividem por igual. Eles não se dividem. A equipe do Maglev, o balanceador de carga do Google, comparou métodos de repartir conexões entre mil servidores. Com a tabela menor, dois métodos clássicos obrigavam a comprar 29,7% e 49,5% de capacidade a mais, só para cobrir a desigualdade [@eisenbud2016, p. 533]. Na ViaSul, com uma zona fora, seis cópias atendem 1.500 para um pico de 1.400. Se uma delas receber pouco mais de 7% acima da média, já passou do limite. A folga de 100 pedidos é menor do que parece na folha.

## Na primeira metade do caminho, a fachada piora o serviço
Esta é a conta que falta na maioria dos planos. A fachada fica em série com os dois sistemas: se ela para, os dois param para quem está do lado de fora. Ela soma indisponibilidade desde o primeiro dia. O sistema novo só devolve alguma coisa quando recebe pedidos.

::: teorema O ponto em que a fachada se paga
Sejam $A_V$, $A_N$ e $A_F$ as disponibilidades do antigo, do novo e da fachada, com falhas independentes e $A_N > A_V$. Seja $s$ a parte dos pedidos que já vai para o novo. A disponibilidade média de quem chega pela fachada é maior ou igual à do antigo sozinho se, e somente se,

$$ s \;\ge\; s^{*} = \frac{A_V\,(1-A_F)}{A_F\,(A_N-A_V)}. $$
:::

::: demonstracao
Um pedido dá certo quando a fachada e o destino dele estão de pé. Com falhas independentes, a média é $A(s) = A_F\,[(1-s)A_V + sA_N] = A_F\,[A_V + s(A_N-A_V)]$. A condição $A(s) \ge A_V$ vira $A_F A_V + sA_F(A_N-A_V) \ge A_V$. Passe $A_F A_V$ para o outro lado: $sA_F(A_N-A_V) \ge A_V(1-A_F)$. Como $A_F$ e $A_N-A_V$ são positivos, dividir por eles mantém o sentido da desigualdade. ∎
:::

Duas consequências saem sem mais contas. Se $s^{*}$ passa de 1, a fachada **nunca** se paga em disponibilidade, por mais que a migração avance. E, como $s^*$ cresce com $1-A_F$, cada melhora na fachada adianta o dia em que o serviço volta a ser tão bom quanto era.

```python rodar
antigo, fachada, novo = 0.9990, 0.9995, 0.9997
minutos = 30 * 24 * 60


def fora(disponibilidade):
    return (1 - disponibilidade) * minutos


print(f"só o antigo: {fora(antigo):.1f} minutos fora em 30 dias")
for parte in (0, 0.25, 0.5, 0.75, 1):
    destino = (1 - parte) * antigo + parte * novo
    print(f"{parte:4.0%} no novo: {fora(fachada * destino):.1f}")
corte = antigo * (1 - fachada) / (fachada * (novo - antigo))
print(f"a fachada se paga a partir de {corte:.0%}")
```

```svg alt="Cinco barras com os minutos fora do ar: 65, 57, 50, 42 e 35, para zero, 25, 50, 75 e 100% dos pedidos no sistema novo. Uma linha tracejada em 43 marca o antigo sem fachada; as três primeiras barras passam dela" legenda="A linha é o que havia antes da migração. Com metade do caminho andado, a pessoa ainda tem um serviço pior do que tinha. A fachada se paga perto do fim."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Minutos fora do ar em 30 dias</text><rect x="22" y="48.0" width="54" height="162.0" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="49" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">65</text><text x="49" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><rect x="96" y="67.0" width="54" height="143.0" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="123" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">57</text><text x="123" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><rect x="170" y="85.8" width="54" height="124.2" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="197" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><text x="197" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><rect x="244" y="104.8" width="54" height="105.2" rx="5" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="271" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42</text><text x="271" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">75%</text><rect x="318" y="123.5" width="54" height="86.5" rx="5" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="345" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">35</text><text x="345" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M12 102.0H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="388" y="94.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">só o antigo: 43</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">parte dos pedidos já no novo</text></svg>
```

Com estes números, a pessoa que compra passagem só recupera o serviço que tinha quando 71% dos pedidos já mudaram. Troque o novo por 0.9995 e o corte vai a 99,95%: a fachada come todo o ganho.

A conclusão não é desistir. A fachada compra outra coisa: a possibilidade de voltar em minutos. Isso vale muito, e não aparece no gráfico de disponibilidade. O que o teorema proíbe é prometer à diretoria que "a migração melhora a estabilidade" e silenciar sobre os primeiros meses. A promessa correta tem duas frases: *vai piorar um pouco até a parte tal; em troca, cada passo tem volta.*

A hipótese de independência também merece um olhar. Se o antigo e a fachada caem juntos, porque estão no mesmo prédio, o preço da fachada é menor do que a conta mostra. Se o novo depende de algo que só a fachada fornece, é maior.

## O que ela compra é a volta, e dá para pôr preço nisso
Se a fachada piora a disponibilidade no começo, por que pagar? Porque uma onda que dá errado termina em minutos, e não em horas. Dá para estimar esse valor com quatro números: quantas ondas haverá ($w$), a chance de cada uma dar problema ($q$), a parte dos clientes atingida ($a$) e quanto tempo se ganha ao voltar depressa ($\Delta t$). Se um minuto de venda parada custa $m$, o valor esperado da volta é

$$ G = w\,q\,a\,\Delta t\,m. $$

Suponha oito ondas, 15% de chance de problema em cada, 12,5% dos clientes atingidos e uma volta em 5 minutos no lugar de 120. São $8 \times 0{,}15 \times 0{,}125 \times 115 = 17{,}25$ minutos de venda inteira poupados. A fachada custa 80 mil até o mês 10. Ela se paga pela volta quando um minuto de venda parada vale mais de $80/17{,}25 \approx 4{,}6$ mil.

O número não é o que importa. Importa **o que o faz mudar**. Com ondas menores, $a$ cai e a volta rápida vale menos por onda. Depois da última onda, $w$ é zero, e $G$ também. É a demonstração mais curta de que a fachada de uma migração terminada só custa. E, se a volta nunca foi ensaiada, os 5 minutos são uma suposição, e o cálculo inteiro se apoia nela.

## Mais cópias param de ajudar quando a causa é comum
Quanto se ganha indo de nove para doze cópias? Depende de qual falha se conta. O programa soma três: uma cópia que quebra sozinha, uma zona que cai e uma causa comum, que derruba todas de uma vez.

```python rodar
from math import comb

COPIA, ZONA, COMUM = 0.01, 0.001, 0.0002
ANO = 365 * 24 * 60


def binomial(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def faltam(copias, minimo=6):
    if copias < minimo:
        return 1.0
    caidas = range(copias - minimo + 1, copias + 1)
    return sum(binomial(copias, k, COPIA) for k in caidas)


def com_zonas(por_zona):
    return sum(binomial(3, z, ZONA) * faltam(por_zona * (3 - z)) for z in range(4))


print("cópias  só cópias  com zonas  com causa comum")
for por_zona in (3, 4, 5):
    a = faltam(3 * por_zona) * ANO
    b = com_zonas(por_zona) * ANO
    c = (COMUM + (1 - COMUM) * com_zonas(por_zona)) * ANO
    print(f"{3 * por_zona:6}  {a:9.1f}  {b:9.1f}  {c:15.1f}")
print("minutos por ano com menos de seis cópias vivas")
```

A linha das nove cópias conta a história em três números. Quem olha só para cópias espera **menos de um minuto** ruim por ano. Quem inclui as zonas espera 94, porque com uma zona fora sobram exatamente seis, e qualquer uma que tropece leva o serviço. Quem inclui a causa comum espera quase 200.

Agora desça para doze. A coluna do meio despenca, de 94 para 1,7. A última cai de 199 para 107 e para ali. Com quinze, continua em 107. **Dali em diante, comprar cópia é comprar sossego.** O dinheiro precisa ir para a causa comum: a mudança em ondas, a tabela validada, a volta ensaiada.

O resultado também acrescenta uma nuance à primeira passada. Nove cópias cumprem a promessa feita, que era perder **uma zona**. Não cumprem "uma zona e uma cópia ao mesmo tempo". Se a diretoria quiser essa segunda promessa, o número é doze, e agora há uma razão para ele.

```svg alt="Dois quadros com nove cópias em três zonas. À esquerda, a zona A caiu e seis cópias seguem de pé. À direita, uma regra ruim chegou às nove, e nenhuma ficou de pé" legenda="Compare o que as zonas separam. Elas contêm a queda de um prédio. Não contêm uma regra que é entregue às nove cópias ao mesmo tempo."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Uma zona cai</text><text x="300" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Uma regra ruim sai</text><rect x="16" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="24" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="24" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="24" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="42" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><rect x="74" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="82" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 73l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="82" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 119l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="82" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 165l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><text x="100" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">B</text><rect x="132" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="140" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 73l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="140" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 119l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="140" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 165l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><text x="158" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">C</text><rect x="216" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="224" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="224" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="224" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="242" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><rect x="274" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="282" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="282" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="282" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="300" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">B</text><rect x="332" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="340" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="340" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="340" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="358" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">C</text><text x="100" y="244" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sobram 6 de 9</text><text x="300" y="244" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sobram 0 de 9</text></svg>
```

## A mudança em ondas compra tempo de ver
Uma regra nova pode ir a todas as cópias em segundos ou a uma parte de cada vez. O estrago é a parte atingida vezes o tempo até alguém perceber e desfazer. Suponha que perceber leva 4 minutos e desfazer, 3.

```python rodar
pico = 1400
perceber, desfazer = 4, 3
estrago = pico * 60 * (perceber + desfazer)
print(f"tudo de uma vez: {estrago} pedidos com erro")
print(f"parando no 1%:   {estrago // 100}")

print("\nchance de o defeito aparecer em 10 minutos de cada onda")
print("um em cada    1%    10%    50%")
for raro in (1_000, 10_000, 100_000):
    linha = f"{raro:10}"
    for parte in (1, 10, 50):
        pedidos = pico * 60 * 10 * parte // 100
        linha += f"  {1 - (1 - 1 / raro) ** pedidos:5.0%}"
    print(linha)
```

A primeira parte é o argumento de sempre: cem vezes menos erros. A segunda parte é a letra miúda. Um defeito que só aparece com um tipo raro de pedido, um em cada cem mil, tem 8% de chance de se mostrar na onda de 1%. A onda passa verde, e a equipe acelera confiante.

Isso muda como se escolhe a primeira onda. Dez minutos com 1% de **pedidos sorteados** exercitam o caminho comum. Para o caminho raro, é preciso **mandar** o pedido raro: uma coleção de casos conhecidos, um por regra, rodada contra a cópia nova antes de ela receber gente. O caso da Google, adiante, é exatamente uma mudança que passou por todas as regiões, uma a uma, sem que ninguém exercitasse o trecho defeituoso.

## O provisório que ninguém marca tem prazo próprio
Quanto custa não marcar a retirada? Suponha que, passado o mês 10, a chance de alguém fazer o trabalho seja a mesma todo mês. O número de meses extras segue uma distribuição geométrica, com média $(1-p)/p$.

```python rodar
from math import ceil, log

CUSTO = 8
print("chance  meses extras  custo extra  um em dez passa de")
for p in (0.50, 0.25, 0.10, 0.028):
    media = (1 - p) / p
    demora = ceil(log(0.10) / log(1 - p)) - 1
    custo = media * CUSTO
    prazo = f"{demora} meses"
    print(f"{p:6.1%}  {media:12.1f}  {custo:6.0f} mil {prazo:>18}")
```

A última linha usa um número tirado da pesquisa sobre chaves: se metade sobrevive 734 dias, e se a chance fosse constante, ela seria de 2,8% ao mês. A suposição de chance constante é da aula. A autora do estudo diz até o contrário, que a chance de remoção **cai** depois de certo tempo [@ternava2026, p. 11]. Então o quadro real é pior do que a última linha.

Compare com a ata da ViaSul: no mês 9, Elis leva a lista e a diretoria escolhe entre retirar e assumir. O papel dela é trocar a chance de 2,8% por uma decisão com dia marcado. É a linha mais barata do projeto.

# linhas
## "Cada cópia atende 250" precisa ter sido visto acontecer
A segunda linha da folha sustenta todas as outras. De onde veio o 250?

David Yanacek, da AWS, propõe um teste que incomoda. Quem ainda não levou o serviço até o ponto em que ele quebra, **e muito além desse ponto**, deve supor que ele vai falhar do pior jeito possível [@yanacek2019]. O teste mede a vazão útil, que são as respostas certas e a tempo. O resultado desejado é uma linha que sobe, fica plana e continua plana com o dobro dos pedidos. O resultado comum é uma linha que sobe e despenca.

A diferença muda o significado da folha. Se a cópia fica plana, 1.500 pedidos contra uma capacidade de 1.400 significam 100 pessoas recusadas. Se ela despenca, significam quase todo mundo recusado. O número 250 é o mesmo nos dois casos.

O teste da fachada tem quatro exigências próprias:
1. **Com a tabela de produção.** Cada regra custa tempo de processador. Em 2019, uma única regra ocupou todos os processadores de uma rede mundial.
2. **Com os destinos lentos.** Uma fachada diante de um simulador que responde na hora nunca acumula conexões abertas.
3. **Com os pedidos grandes.** Quem guarda o corpo do pedido na memória para inspecionar tem um limite que não aparece em pedidos por segundo.
4. **Com uma zona desligada durante o pico**, e não antes dele. Migrar os pedidos de uma zona para as outras é um evento, com conexões novas e negociação de criptografia.

O conselho de Yanacek para fazer isso sem gerador gigante é elegante: mantenha a carga e vá **retirando** cópias [@yanacek2019].

## O salto tem preço, e o preço depende do que se lê
"É mais um salto" costuma ser dito como se fosse um número fixo. Xiangfeng Zhu e colegas mediram intermediários de uma malha de serviços, em um estudo ainda sem a versão de revista. Nas aplicações de teste, o tempo de resposta subiu de 30% a 185%, e o uso de processador, de 41% a 92%. A maior causa variava com a configuração. Quando o intermediário lia o protocolo HTTP, **só a leitura** respondia por 62% a 73% do custo extra [@zhu2022, p. 2].

O estudo trata de um processo auxiliar ao lado de cada serviço, em que cada chamada atravessa dois. Uma fachada na entrada é atravessada uma vez. Os percentuais não se transferem. A ordem se transfere: encaminhar bytes é barato, entender o pedido é caro, alterar o corpo é mais caro ainda. Uma fachada que escolhe o destino pelo endereço paga pouco. Uma que abre o corpo, troca três campos e fecha de novo paga em todo pedido, inclusive nos que não precisavam.

A geografia também cobra. Furr faz uma conta que serve à fachada. Se uma peça em três zonas chama outra peça em três zonas, sem cuidar de onde cada uma está, a chance de um pedido escapar da zona doente é $2/3 \times 2/3 = 4/9$, menos da metade. Se cada cópia chama só vizinhos da própria zona, a chance fica em $2/3$, não importa quantas peças haja no caminho [@furr2019]. Pôr uma fachada que espalha os pedidos entre zonas, na frente de sistemas que também espalham, piora o pior dia de graça.

## Quem disse "não"?
No feriado da primeira passada, Rui olhou os erros da venda e concluiu que a venda estava com defeito. Ele leu certo o que tinha na tela. O que faltava na tela era o autor da recusa.

O protocolo HTTP dá pistas. O código 502 diz que a peça do meio recebeu do destino uma resposta inválida. O 504 diz que ela não recebeu resposta a tempo [@rfc9110, seções 15.6.3 e 15.6.5]. Um 503 pode ter vindo de qualquer um. A especificação de um campo chamado `Proxy-Status`, publicada em 2022, parte dessa queixa: esses códigos ajudam, e a experiência mostrou que é preciso mais informação para descobrir o que houve [@rfc9209, seção 1]. O campo deixa cada intermediário assinar o que fez:

```http
HTTP/1.1 504 Gateway Timeout
Proxy-Status: fachada-viasul; error=http_response_timeout; next-hop=extrato-antigo
```

O exemplo é para leitura e não é executado aqui. Ele diz três coisas que Rui precisava: quem respondeu foi a fachada, o motivo foi espera longa demais, o destino era o extrato. A própria norma alerta que o campo pode revelar a quem ataca como a casa é por dentro [@rfc9209, seção 4]. Uma saída é mandá-lo ao registro interno e tirá-lo da resposta pública.

Sem isso, toda queda perto da fachada começa com a mesma reunião: três equipes provando que não foram elas.

## Repetir no meio do caminho cria compras em dobro
A venda não respondeu. A fachada tenta de novo? Depende do que o pedido faz.

A norma do HTTP chama de **idempotente** o pedido que, repetido, tem o mesmo efeito de uma vez só. Consultar o extrato é. Comprar a passagem, não. Para quem está no meio, a regra não deixa margem: um intermediário **não deve** repetir por conta própria pedidos que não são idempotentes [@rfc9110, seção 9.2.2]. No vocabulário da norma, isso é proibição, e não conselho.

O motivo está na posição da peça. A fachada vê que a resposta não chegou. Ela não vê se a compra aconteceu. O cliente talvez saiba, porque pode perguntar. O serviço sabe. Quem está no meio é justamente quem tem menos informação e mais oportunidade de repetir. Em uma migração há um agravante: na segunda tentativa, a rota pode ter mudado, e o mesmo pedido vai para **outro** sistema. São duas passagens, uma em cada banco.

O prazo segue a mesma lógica. Se o aplicativo desiste em 5 segundos e a fachada espera 8, ela passa três segundos trabalhando para ninguém. Mike Ulrich, no livro de confiabilidade do Google, mostra até onde isso vai. Um serviço com mil lugares e prazo de 100 segundos recebe 5% de pedidos que nunca terminam. Eles sozinhos pediriam cinco mil lugares. O resultado é 80,4% de erro, causado por 5% dos pedidos [@ulrich2016]. O prazo da fachada precisa ser **menor** que o de quem chama e **maior** que o de quem responde. Como o antigo e o novo têm tempos diferentes, há um prazo por rota, e não um da casa.

## Atrás da fachada, todo mundo tem o mesmo endereço
No dia em que a fachada entra, o sistema antigo passa a receber todas as conexões da mesma origem: ela. Três coisas que funcionavam há dez anos quebram em silêncio.

- **O limite por origem.** O antigo recusava quem fizesse cem pedidos por minuto do mesmo endereço. Agora toda a cidade é um endereço só.
- **O registro de quem fez.** A auditoria do antigo guardava a origem. Passa a guardar a fachada.
- **A confiança na rede.** O antigo aceitava sem perguntar tudo o que vinha de dentro. A fachada é de dentro, e traz gente de fora.

O conserto usual é a fachada informar, em um campo do pedido, quem era o cliente. A documentação da Microsoft lembra dois cuidados. Um campo encaminhado e não verificado **não é prova de identidade**. E os sistemas de trás precisam aceitar pedidos só pelo caminho previsto, senão alguém fala direto com eles, escreve o campo que quiser e pula a verificação [@msoffload2026].

Repare no conflito com a retirada. O quarto passo do roteiro, mais adiante, pede que uma parte dos clientes passe por fora. Se o novo só confia na fachada, ele recusará essa parte, ou a aceitará sem conferir. **A identidade é a tradução que quase ninguém põe na lista.** Resolva-a no novo sistema antes do primeiro 1% por fora.

## O que fazer com o que ela não conhece
Toda tabela de rotas tem uma linha que ninguém discute: o destino padrão. Durante a migração, ele costuma ser o antigo. É sensato no começo. No fim, é o que mantém o antigo vivo sem que ninguém decida, porque todo endereço esquecido cai lá.

Uma ideia da aula: faça o padrão mudar de papel com o tempo.

| Fase | Destino padrão | Por quê |
|---|---|---|
| Começo | Antigo | O desconhecido já funcionava lá |
| Meio | Antigo, com registro de cada caso | O desconhecido vira lista |
| Fim | Recusa explícita, com aviso e telefone | O desconhecido aparece enquanto há volta |

A segunda decisão é o que fazer quando a própria fachada não consegue concluir uma verificação: o limite de uso não responde, a regra veio corrompida. **Falhar aberto** é deixar passar. **Falhar fechado** é recusar.

Depois de duas quedas em 2025, a Cloudflare anunciou que trocaria a recusa por deixar passar em peças críticas, quando a configuração estiver corrompida [@cloudflare2025b]. A Google prometeu o mesmo para a verificação de cotas [@google2025]. Os dois casos tratam de verificações acessórias. Para "esta pessoa pode ver este extrato?", deixar passar é vazamento. A escolha se faz regra por regra, e a pergunta é: *o que é pior, para quem está do outro lado, recusar cem pessoas certas ou aceitar uma errada?*

## Cinco medidas, e a pergunta que cada uma responde
O painel comum da fachada mostra pedidos e erros. Falta o que decide a permanência dela.

| Medida | Pergunta que responde | Alarme |
|---|---|---|
| Tempo gasto **dentro** da peça, separado do destino | O salto está caro? | Cresce com o mesmo tráfego: entrou regra pesada |
| Conexões abertas por rota | Quem está segurando lugar? | Uma rota com mais da metade |
| Idade da tabela em cada cópia | Todas têm a mesma versão? | Uma cópia atrasada decide com regra velha |
| Pedidos no destino padrão, por endereço | O que ninguém listou? | Endereço novo na lista |
| Regras que fazem mais que encaminhar | Ela ainda pode sair? | O número subiu no mês |

A terceira é a menos lembrada. Com nove cópias e uma atrasada, um em cada nove pedidos segue a regra antiga. Para a pessoa, o extrato aparece, some e volta. Quem investiga abre a tela, vê tudo certo e fecha o chamado.

A quinta é a que Elis leva à diretoria. Um gráfico com essa única linha, mês a mês, diz mais sobre o futuro da fachada do que o percentual de tráfego.

## A tabela de rotas é um programa sem testes
Uma tabela com quarenta linhas decide o destino de todos os pedidos. Ela tem condição, ordem, exceção e valor padrão. É um programa. Costuma morar em um painel, sem dono por linha e sem data.

O programa abaixo faz a revisão que Elis precisa levar à diretoria no mês 9. Cada regra declara o que faz, quem responde por ela e até quando vale.

```python rodar
regras = [
    ("/venda", "novo", "encaminha", "Rui", 10),
    ("/extrato", "novo", "encaminha", "Elis", 9),
    ("/extrato/pdf", "antigo", "encaminha", None, None),
    ("/tarifa", "novo", "calcula", "Rui", 10),
    ("/embarque", "novo", "traduz", "Cida", 12),
    ("*", "antigo", "encaminha", None, None),
]
MES = 10


def impede(regra):
    caminho, destino, acao, dona, vence = regra
    motivos = []
    if destino == "antigo":
        motivos.append("ainda usa o antigo")
    if acao != "encaminha":
        motivos.append(f"{acao}: precisa de outra casa")
    if dona is None:
        motivos.append("sem dona")
    elif vence < MES:
        motivos.append("prazo vencido")
    return motivos


presas = 0
for regra in regras:
    motivos = impede(regra)
    presas += bool(motivos)
    print(f"{regra[0]:13}", "; ".join(motivos) or "livre")
print(f"{presas} de {len(regras)} regras impedem a retirada")
```

A conta de tráfego dessa fachada diria "quase tudo no novo". A revisão diz que cinco de seis linhas ainda a prendem. As duas primeiras condições vêm do lema da parte inicial: rota e tradução. As outras são sobre gente. Regra sem dona não sai, porque ninguém pode dizer que ela já não serve.

O estudo de Tërnava recomenda, para as chaves, o mesmo trio: data de validade explícita, limpeza automática e revisão regular [@ternava2026, p. 11]. Um passo a mais é pôr a revisão no caminho da publicação: a tabela com regra vencida não é aceita. Aí o prazo deixa de depender da lembrança de alguém.

# quebre
A primeira passada quebrou a fachada com um extrato lento. Repartir conexões, abrir disjuntor e evitar a queda que se alimenta sozinha têm aulas próprias, [aula:breaker] e [aula:cascata]. Aqui ficam as falhas que nascem **dentro da peça da frente**.

Todos os relatos desta parte foram escritos pelas empresas que caíram. Isso tem valor e tem viés. Elas sabem o que houve por dentro e escolhem o que contar. E só publica quem é grande, vende para muita gente e precisa se explicar. A lista mostra **mecanismos**. Não mostra frequência.

## A regra pequena que ocupou o mundo
Em 2 de julho de 2019, às 13h42 no horário de referência, uma mudança pequena nas regras do filtro de segurança da Cloudflare foi publicada. Uma delas tinha uma expressão de busca que, com certos textos, fazia o computador tentar combinações demais. Em minutos, os processadores que atendem páginas estavam ocupados no mundo inteiro, e o tráfego da rede caiu 80%. O serviço voltou 27 minutos depois do começo [@cloudflare2019].

Quatro detalhes do relato importam mais do que a expressão:
- A regra saiu em modo de **simulação**, sem bloquear ninguém. Só que simular também executa.
- Programas daquela empresa passavam por etapas antes de chegar ao mundo. **Regras, não**, porque ameaças pedem pressa. A distribuição levava pouco mais de 2 segundos.
- Uma proteção contra excesso de processador tinha sido removida por engano semanas antes, em uma reforma feita para gastar **menos** processador.
- A equipe demorou a apertar o botão de emergência porque o painel interno ficava atrás da própria rede que tinha caído.

O último detalhe é o mais esquecido nos planos. **A saída de emergência da fachada não pode passar pela fachada.** Nem o painel, nem o registro de erros, nem o canal em que a equipe conversa. Quem consertava também estava do lado de fora.

## O arquivo que dobrou de tamanho, e as duas fachadas que falharam diferente
Em 18 de novembro de 2025, a mesma empresa teve a pior queda desde aquela. Um componente que dá nota a robôs lia um arquivo de características, renovado a cada poucos minutos. Uma mudança de permissão em um banco de dados fez a consulta que gera o arquivo devolver linhas repetidas. O componente tinha um teto de 200 características, bem acima das cerca de 60 em uso. O arquivo passou do teto, e o programa parou com erro. O grosso do tráfego voltou às 14h30, três horas depois, e o restante às 17h06 [@cloudflare2025a].

Para uma aula de migração, a parte mais valiosa está em um parágrafo do meio. A empresa estava **trocando a própria fachada**: parte dos clientes já passava pelo intermediário novo, parte ainda pelo velho. Os dois receberam o mesmo arquivo ruim. O novo devolveu erro. O velho não deu erro nenhum: passou a dar nota zero a todos, e quem bloqueava robôs pela nota começou a barrar gente [@cloudflare2025a].

Qual dos dois falhou melhor? O erro do novo foi visto em minutos. O do velho parecia funcionamento normal. Em uma fachada de migração, a falha do segundo tipo é a que manda pedidos ao sistema errado com código 200.

Dezessete dias depois, a história se inverteu. Em 5 de dezembro, uma ferramenta interna de teste foi desligada pelo sistema de configuração global, o que vale para todos em segundos. A ação de desligar encontrou um defeito que estava no programa **havia muitos anos**. Dessa vez só o intermediário velho caiu, e por 25 minutos cerca de 28% do tráfego foi afetado. No novo, escrito em outra linguagem, o defeito não existia [@cloudflare2025b].

O relato traz uma confissão rara. Depois de novembro, a empresa tinha planejado mudanças que, segundo ela, teriam ajudado. Não deu tempo de terminá-las.

Três lições para quem opera duas versões da peça da frente:
1. Duas versões dão diversidade: cada uma falha em lugares diferentes. É um ganho real contra causa comum.
2. Duas versões que leem a mesma configuração continuam acopladas por ela.
3. O botão de desligar também é código, e ninguém o testou em todas as posições.

## O botão vermelho que levou quarenta minutos
Em 12 de junho de 2025, as interfaces do Google Cloud começaram a recusar pedidos no mundo todo. A peça que verifica cotas e permissões de cada chamada tinha recebido um recurso novo em 29 de maio. A publicação foi região por região, como manda o manual. O trecho defeituoso, porém, só rodava diante de um certo tipo de política, e nenhuma existia ainda. Duas semanas depois, alguém gravou uma, com campos em branco. O dado se espalhou pelo planeta em segundos, e as cópias entraram em ciclo de queda [@google2025].

A causa foi achada em 10 minutos. O botão para desligar aquele trecho existia, e levou cerca de 40 minutos para chegar a todos. Nas regiões grandes houve um segundo problema. As cópias voltaram ao mesmo tempo e soterraram o banco de que dependiam. A recuperação ali passou de duas horas e meia.

A mudança do **programa** foi cuidadosa. A mudança do **dado** foi instantânea. A fachada tratava as duas como coisas diferentes, e para o processador elas são a mesma: instrução nova.

## Uma configuração válida, de um cliente só
Em 8 de junho de 2021, um cliente da Fastly mudou a própria configuração. A mudança era válida. Ela acionou um defeito que tinha entrado em uma versão de 12 de maio, e 85% da rede passou a devolver erro. A empresa percebeu em um minuto e tinha 95% da rede normal em 49 [@fastly2021].

O caso responde a quem acha que valida tudo na entrada. A configuração estava **certa**. O erro estava em quem a lia. No Facebook, uma análise de três meses de incidentes graves atribuiu 16% deles à gestão de configuração. Dentro desse grupo, 22% eram mudanças corretas que revelaram defeito no programa. Os autores contam que esse número os surpreendeu [@tang2015, seção 6.4].

Para uma fachada compartilhada, a consequência é de vizinhança. O extrato muda a rota dele, com toda a razão, e derruba a venda.

## Mais servidores, menos serviço
O caso do Kinesis contraria o reflexo de quem está de plantão. Cada servidor da frota de entrada mantinha uma linha de execução para **cada um dos outros**. Com muitos milhares de servidores, eram muitos milhares de linhas em cada máquina. Na madrugada de 25 de novembro de 2020, a equipe acrescentou uma quantidade pequena de servidores. Todos os que já existiam abriram mais linhas, e todos passaram juntos do máximo permitido pelo sistema operacional. Sem as linhas, não montavam o mapa de destinos. Sem o mapa, recebiam pedidos e não sabiam para onde mandar [@aws2020].

A conta é de quem se liga a todos. Com $n$ cópias, cada uma guarda $n-1$ conexões, e o conjunto guarda $n(n-1)$. Dobrar a frota dobra o peso em cada máquina e quadruplica o total. O limite não avisa: a cópia número $n$ funciona, e a de número $n+1$ derruba todas.

Religar também levou tempo. As cópias só podiam voltar algumas centenas por hora, porque montar o mapa disputava a mesma máquina com os pedidos. Das primeiras falhas ao fim, foram cerca de 17 horas. O painel público de avisos atrasou, porque a ferramenta que o atualiza dependia de um serviço que dependia do Kinesis [@aws2020].

A fachada da ViaSul tem nove cópias e está longe disso. A pergunta vale igual: **o que cada cópia precisa saber sobre as outras, e o que acontece com esse conhecimento quando a frota dobra na véspera do feriado?**

## O que os seis têm em comum, e o que isso não prova

| Caso | O que mudou | Testado em partes? | Tempo até o alívio |
|---|---|---|---|
| Cloudflare, julho de 2019 | Regra | Não | 27 minutos |
| AWS Kinesis, novembro de 2020 | Capacidade | Não se aplica | Cerca de 17 horas |
| Fastly, junho de 2021 | Configuração de um cliente | O programa, não a combinação | 49 minutos para 95% |
| Google Cloud, junho de 2025 | Dado de política | O programa sim, o dado não | 40 minutos; mais de 2 h 30 em regiões grandes |
| Cloudflare, novembro de 2025 | Arquivo gerado | Não | Cerca de 3 horas |
| Cloudflare, dezembro de 2025 | Desligamento de ferramenta | Não | 25 minutos |

Nenhum começou por excesso de clientes. Em todos, a peça da frente recebeu algo novo e aplicou em toda parte. O Google escreve que, na experiência dele, a maioria dos incidentes é disparada por publicação de programa ou de configuração [@warner2018].

Cuidado com o salto. Seis casos escolhidos por serem famosos não dizem que sobrecarga é rara. Sobrecarga em empresa pequena não vira artigo. Um levantamento de quedas que se sustentam sozinhas, feito com relatos públicos, atribui 45% dos gatilhos a erro de engenharia e 35% a pico de carga [@huang2022, p. 74]. Os dois existem. O que os seis casos permitem afirmar é mais modesto e suficiente: **ter capacidade de sobra não protege contra a própria mão.**

## A regra que ninguém decidiu pôr ali
As quedas têm data. O acúmulo não tem. Ele entra uma linha por vez, e cada linha tem uma boa razão.

A história é conhecida. Em muitas empresas, um barramento ficou no centro da integração e absorveu transformação, orquestração e regra. James Lewis e Martin Fowler, ao descreverem microsserviços em 2014, partiram dessa crítica e tomaram o caminho contrário: a inteligência fica nas pontas, e o meio serve para transportar [@lewis2014]. No ano seguinte a consultoria deles passou a alertar que os produtos de gateway repetiam o erro. O alerta ficou em **suspenso** de novembro de 2015 a maio de 2018, com a mesma queixa: regra de negócio no meio do caminho é difícil de testar, difícil de publicar e concentra escala e controle em um ponto [@thoughtworks2018]. É opinião de consultoria, com interesse em vender o próprio jeito. A documentação da Microsoft, que vende um gateway, dá o mesmo conselho em uma linha: nunca transfira regra de negócio para ele [@msoffload2026].

Se todos concordam, por que acontece? Uma explicação da aula, com economia simples. Pôr uma regra na fachada custa pouco **para quem pede**: uma linha, uma aprovação, sem mexer no antigo nem esperar o novo. O custo de tirá-la é pago depois, por **outra** equipe, e cresce com o número de regras, porque elas passam a depender da ordem umas das outras. Quando quem decide não paga, a quantidade passa do ponto. Nenhuma pessoa foi descuidada.

Dois casos mostram o tamanho disso. Stefan Strobl acompanhou grandes migrações europeias em seu doutorado. Em uma seguradora, durante a convivência, três sistemas precisaram trocar os mesmos dados cadastrais, e dois deles ainda gravavam. A peça intermediária ficou muito complexa de construir e de operar. Não conseguia garantir que os dados batessem: detectava o conflito e avisava uma pessoa, que resolvia à mão. **Uma equipe inteira passou mais de um ano** corrigindo erros e casos de borda. O alívio só veio quando a gravação foi concentrada em um sistema [@strobl2019, p. 88]. O remédio não foi melhorar a peça. Foi tirar dela a decisão. É a ideia de [aula:fonteverdade].

No aeroporto do mesmo estudo, a peça da frente repetia de propósito as regras de validação do antigo. O autor diz por quê: se ela fosse mais rígida, faltaria função. Se fosse menos, a chamada quebraria lá dentro. A cópia tinha de ser exata [@strobl2019, p. 58]. Aqui a regra na fachada foi uma decisão, com motivo, e em um passo planejado para acabar. É o contraexemplo de que a aula precisava: **a regra no meio não é sempre um erro. Regra no meio sem plano de saída é.**

Vale lembrar quem avisou antes. Nos anos 1990, Michael Brodie e Michael Stonebraker já recomendavam migrar aos poucos com *gateways* entre o velho e o novo. Eles mesmos admitiam que manter os dois lados coerentes não tem solução geral, e que cada peça teria de ser feita à mão. A crítica que veio em seguida foi que construir essas peças é complexo a ponto de, muitas vezes, não ser viável na prática [@strobl2019, p. 14 e 18]. Lemos esse debate pela tese, e não nas obras originais.

## Quem espera na fila da fachada
Uma peça por onde tudo passa dá poder a quem a opera. Em geral ninguém quis esse poder. O time de plataforma recebe pedidos de rota de oito equipes, tem duas pessoas e vira o gargalo que o desenho prometia evitar. A Microsoft inclui isso entre os casos em que o padrão não serve: se o ciclo de publicação do time central for mais lento que o dos outros, centralizar atrasa todo mundo [@msoffload2026].

Em um caso chileno, uma pequena empresa avaliou a troca de um sistema de folha de pagamento de vinte anos. O grupo tinha oito pessoas e usou um método formal de comparação. Para a entrada única, anotou como ganho a flexibilidade, e como preço, o esforço de manter mais uma peça. No campo de risco, escreveu outra coisa: aquela porta nova poderia expor os dados dos trabalhadores dos clientes. No campo de "não riscos", deixou um traço [@cruz2018, p. 6].

O traço é honesto. E a frase sobre os trabalhadores faz o que poucas atas fazem: nomeia quem perde se der errado, e essa pessoa não estava na sala. Por uma fachada passam o endereço, o salário e o destino de viagem de quem nunca ouviu falar dela. Quem lê os registros dessa peça lê tudo. A lista de quem pode vê-los é parte do desenho, e não um detalhe da operação.

Há também o trabalho que ela cria e não aparece. Alguém acorda quando o certificado vence. Alguém explica, a cada pessoa nova, por que o extrato passa por ali. A Universidade de Brasília, ao adotar um barramento para integrar sistemas antigos, registrou que mais de uma instância seria necessária para não haver ponto único de falha, e deixou o teste de carga em condições reais como **trabalho futuro** [@agilar2016, p. 64 e 93]. O estudo é honesto ao dizê-lo. Em muitos lugares, o trabalho futuro é descoberto pelo plantão.

### Trinta pedidos, dois jeitos de esperar
Volte ao time de plataforma, com duas pessoas e oito equipes na porta. Vamos vê-lo por dentro, em um caso composto e fictício, com números inventados: uma rede de pontos de recarga para carros elétricos, que troca o sistema das estações atrás de uma fachada.

::: exercicio O que a média não conta
Em um trimestre, Joana e Téo atenderam 30 pedidos de rota. A diretoria recebeu um número: "espera média de 12,6 dias". Doze pedidos chegaram por conversa, no corredor ou por mensagem, e esperaram 3 dias. Dezoito vieram pelo formulário. (a) Quanto esperaram os do formulário? (b) Quem costuma usar cada caminho? (c) Escreva a frase que você poria no lugar da média.
:::
::: solucao
(a) $30 \times 12{,}6 = 378$ dias no total. Os da conversa somam $12 \times 3 = 36$. Sobram 342 para 18 pedidos: **19 dias** cada. (b) Usa a conversa quem se senta perto, tem cargo ou conhece alguém do time. Usa o formulário quem está longe ou acabou de chegar. É uma hipótese, e se confere com a lista. (c) "Quem fala com a Joana espera 3 dias; quem preenche o formulário espera 19."

**Correção, de 0 a 5.** A conta fecha (2). A hipótese de quem espera é dita como hipótese, com um jeito de conferir (1). A frase mostra os dois grupos (1). Nenhuma linha acusa Joana ou Téo (1).
:::

Mirela cuida da recarga em condomínios, com mais uma pessoa. O pedido dela, uma rota para o código de visitante, está no formulário há 34 dias. Afonso, do aplicativo, conseguiu três rotas no mesmo mês. "É só passar lá e pedir", ele ensina, querendo ajudar.

Joana não sabe que faz isso. Quando alguém para ao lado dela com um problema urgente, resolver é a coisa gentil a fazer. O formulário não tem rosto. E ela carrega algo que ninguém vê do lado de fora: a regra errada que derruba as recargas de uma cidade inteira às 19h acorda **ela**. Pedir calma, para Joana, é cuidado. Para Mirela, é uma porta que abre para os outros.

### De onde vem um poder que ninguém pediu
Em 1971, David Hickson e colegas propuseram uma explicação que não depende da personalidade de ninguém. O poder de uma área viria de três coisas: lidar com a incerteza dos outros, ser central no trabalho deles e ser difícil de substituir [@hickson1971]. A fachada entrega as três a quem a opera. Tudo passa por ela, ela falha em cima de todos, e só duas pessoas sabem mexer.

O mesmo grupo foi testar a ideia em sete organizações, com quatro áreas em cada uma [@hinings1974]. São 28 áreas, de décadas atrás. A ordem de importância entre os fatores é apresentada como tentativa. Dos dois trabalhos lemos o resumo. O uso que se faz aqui é da aula: se o poder vem do lugar, trocar Joana por alguém mais simpático não encurta a fila de Mirela.

### Abrir a porta sem tirar a tranca
Joana lê a lista dos 30 pedidos com Mirela e Téo. Em 21 deles, a regra só mudava um destino. Nove faziam outra coisa: traduziam, calculavam ou mexiam com identidade.

A decisão separa os dois tipos. Mudança de destino passa a ser feita pela própria equipe, com teste automático, aprovação de uma segunda pessoa e a mesma entrada em ondas de todas as regras. Os outros nove seguem com Joana e Téo, em uma fila **visível para as oito equipes**, com a data de entrada. Quem quiser passar na frente escreve o motivo ali, à vista.

O preço apareceu em três semanas. Uma equipe apontou uma rota para o endereço errado, e 1% das recargas de frotas falhou por 14 minutos. Téo teria visto o erro. Joana perdeu a conversa que a mantinha a par de tudo, e contou que sentia falta de ser procurada. Afonso agora espera como todo mundo, e reclamou. A outra saída, contratar uma terceira pessoa para a plataforma, manteria o olho experiente em cada regra. Custaria um salário e deixaria intacto o caminho do corredor.

**Um degrau acima.** Uma principal mede a espera por caminho de entrada, e não só no total, e trata "fala com a Joana" como um defeito do desenho. Quem dirige costuma ter criado a fila sem notar. A diretoria pôs duas pessoas em uma peça por onde passam oito equipes, chamou isso de economia e elogiou Joana, em público, por "resolver tudo na hora". O elogio era merecido, e ensinou a empresa a ir pelo corredor.

## A peça que ficou
O último modo de falhar não faz barulho. A migração termina, e a fachada continua. Todas as fontes combinam que ela deve sair, e discordam no quanto insistem.

A Microsoft desenha quatro fases, e a quarta é a retirada, com os clientes reconfigurados para falar direto com o novo. Diz que isso marca o fim da migração. Logo depois abre uma porta: você pode **mantê-la** como adaptador para clientes antigos [@msstrangler2026]. Ian Cartwright, Rob Horn e James Lewis são mais duros. Peça provisória tem de ser removida, e a que ninguém usa atrapalha quem vem depois. Sugerem gastar um pouco mais **na construção** para que ela saia com menos esforço [@cartwright2022]. O mesmo grupo conta um projeto em que retirar a peça antiga rendeu economia de licença, suporte e hospedagem. No mesmo projeto, relatórios importantes pararam de bater depois da troca, porque liam uma tabela interna que ninguém tinha listado, e foi preciso criar **mais** peças provisórias [@cartwright2021].

As duas posições se conciliam com uma pergunta: *a peça que fica tem orçamento, dona e nível de serviço de peça permanente?* Se tem, ela mudou de função, e está tudo bem. Se não tem, é um andaime com gente morando em cima.

## Quando não pôr fachada
- **Quando o pedido não pode ser interceptado.** Relatórios que leem o banco direto, arquivos trocados à noite e telas ligadas ao terminal passam por fora. A fachada mostrará 100% no novo, e o antigo seguirá em uso.
- **Quando o sistema é pequeno.** Se a troca cabe em um fim de semana com ensaio e volta, a peça custa mais do que protege.
- **Quando já existe quem desvie.** Um balanceador, um gateway em uso ou o próprio aplicativo com chave remota podem fazer o desvio puro. Reaproveitar evita a retirada, e exige limpar a regra depois.
- **Quando a disponibilidade exigida não cabe.** Se o teorema der $s^{*}$ acima de 1 e ninguém aceitar o preço, o caminho é outro: melhorar a fachada antes, ou desviar mais perto do cliente.
- **Quando ninguém assina a data.** Sem dona e sem mês de saída, o que está sendo aprovado é uma peça permanente. Aprove com esse nome.

# agora
## A folha da fachada, em uma página
Leve preenchida para a reunião que aprova a peça. Cada linha existe por causa de uma falha desta aula.

| Pergunta | Resposta da ViaSul |
|---|---|
| Que promessa ela cumpre? | Perder uma zona no pico do feriado |
| Quantas cópias, e de onde veio a conta? | Nove; 250 por cópia, em teste de 12 de março, com a tabela real |
| Ela só encaminha? | Sim, com uma tradução de data até o mês 12 |
| Como uma regra nova chega às cópias? | Casos conhecidos, depois 1%, 10%, 50% e 100%, com dez minutos em cada |
| Como a regra volta, e quem já fez isso? | Versão anterior em 3 minutos; Rui, no ensaio de abril |
| O botão de emergência passa por ela? | Não: outra rede, com acesso testado todo mês |
| Se o painel cair e uma cópia reiniciar? | Usa a última tabela guardada em disco |
| Quem respondeu o erro? | A fachada assina no registro interno |
| Quem pode ler o que passa por ela? | Quatro pessoas, por nome |
| Quando sai, e quem decide? | Mês 10; a diretoria, no mês 9, com a lista de Elis |

As datas, os nomes e os números são do caso fictício.

## Como tirar sem adivinhar
```svg alt="Seis degraus que descem: nenhuma regra nova, rota com um só destino, regras devolvidas aos donos, 1% passa por fora, 100% por fora com a peça ligada, desligar e parar de pagar. Uma seta para cima diz volta" legenda="Desça um degrau por vez. Até o quinto, voltar é mudar uma configuração. O sexto só vem depois de um ciclo inteiro no quinto."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="12" width="284" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="150" y="34" font-size="15" text-anchor="middle" fill="#e6edf3">1. Nenhuma regra nova</text><rect x="28" y="54" width="284" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="170" y="76" font-size="15" text-anchor="middle" fill="#6aaeff">2. Rota com um só destino</text><rect x="48" y="96" width="284" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="190" y="118" font-size="15" text-anchor="middle" fill="#6aaeff">3. Regras devolvidas aos donos</text><rect x="68" y="138" width="284" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="210" y="160" font-size="15" text-anchor="middle" fill="#facc15">4. 1% passa por fora</text><rect x="88" y="180" width="284" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="230" y="202" font-size="15" text-anchor="middle" fill="#facc15">5. 100% por fora, peça ligada</text><rect x="108" y="222" width="284" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="250" y="244" font-size="15" text-anchor="middle" fill="#34d399">6. Desligar e parar de pagar</text><path d="M352 66V26" stroke="#f472b6" stroke-width="3"/><path d="M352 16l-7 13h14z" fill="#f472b6"/><text x="388" y="88" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">volta</text></svg>
```

1. **Pare de aceitar regra nova.** Enquanto entra uma por semana, a lista não termina.
2. **Feche o destino.** Toda rota aponta para o novo. O destino padrão recusa e registra.
3. **Devolva as regras.** Cada tradução ganha outra casa: no serviço, no cliente ou no lixo. A última é a mais comum quando alguém pergunta para que servia.
4. **Passe 1% por fora.** Um grupo fala direto com o novo. Compare as respostas com as da fachada. Pelo lema, qualquer diferença é uma tradução que ninguém listou.
5. **Passe todos por fora e deixe a peça ligada** por um ciclo completo do negócio. O que ainda chegar nela tem nome e telefone.
6. **Desligue, apague a configuração, revogue o certificado, encerre o contrato.** Cada item é uma linha de custo ou uma porta aberta.

Clientes que você não controla precisam de aviso. Dois campos do HTTP ajudam. `Deprecation` informa que o recurso foi ou será desaconselhado e não muda o comportamento dele [@rfc9745, seção 1]. `Sunset` informa quando ele deve parar de responder. A norma o trata como **indício**, sem garantia para nenhum dos lados [@rfc8594, seção 3]. Quem não lê cabeçalho não verá nenhum dos dois. Por isso o aviso acompanha a busca pelos nomes, que [aula:extrato] mostra em detalhe.

## Uma conversa com quem pede só mais uma regra
O pedido chega em uma sexta-feira, e é razoável. Bento quer 10% de desconto no feriado, e o sistema novo só publica na quarta. "São duas linhas na fachada."

Uma recusa seca faz Bento procurar outro caminho. Um sim sem condição cria a sexta regra que decide. Elis responde com três perguntas:
- *Se a regra errar, quem percebe: a venda ou nós?* Ela mostra que a fachada não tem teste de preço.
- *Em que dia ela sai, e quem tira?* Bento responde "segunda-feira", e o nome dele entra na linha.
- *O que acontece com quem comprou pelo guichê?* O guichê não passa pela fachada. O desconto valeria só para uma parte das pessoas, na mesma fila.

A terceira pergunta encerra o assunto: Bento prefere esperar a quarta-feira. Em outro dia, a resposta poderia ser um sim com data. O que não muda é a ordem. Primeiro se decide quem perde se der errado. Depois se decide onde a linha mora.

## Exercícios
::: exercicio Quatro zonas
O pico passou a 2.000 pedidos por segundo, e a ViaSul vai a quatro zonas. Cada cópia atende 250. Quantas cópias são precisas para perder uma zona, e quanto sobra?
:::
::: solucao
São $\lceil 2000/250 \rceil = 8$ cópias vivas. Cada zona leva $\lceil 8/3 \rceil = 3$, e o total é 12. Sem uma zona sobram 9, que atendem 2.250: folga de 250. Repare que com três zonas seriam $\lceil 8/2 \rceil = 4$ por zona, também 12 no total, e a folga sem uma zona seria zero.
:::

::: exercicio Quando ela se paga
O antigo tem 99,5% de disponibilidade, a fachada, 99,95%, e o novo, 99,9%. A partir de que parte dos pedidos no novo a pessoa deixa de estar pior? O que muda na conversa com a diretoria, em comparação com o exemplo da aula?
:::
::: solucao
$s^{*} = 0{,}995 \times 0{,}0005 / (0{,}9995 \times 0{,}004) = 0{,}124$, ou 12,4%. Com um antigo ruim, a fachada se paga cedo. A conversa muda de "vai piorar por um bom tempo" para "vai piorar por uma ou duas ondas". O argumento da disponibilidade é forte quando o antigo é fraco, e fraco quando o antigo é bom. Muitos sistemas antigos são bons.
:::

::: exercicio Um piso que cópia nenhuma atravessa
Prove que, com uma causa comum de probabilidade $c$ que derruba todas as cópias, a indisponibilidade do conjunto é pelo menos $c$, para qualquer número de cópias. Depois diga o que o resultado **não** proíbe.
:::
::: solucao
Seja $D$ o evento "o conjunto está fora" e $K$ o evento "a causa comum ocorreu". Se $K$ ocorre, todas as cópias caem, e $D$ ocorre. Logo $K \subseteq D$ e $\Pr[D] \ge \Pr[K] = c$. O número de cópias não aparece na conta. ∎

O resultado não proíbe reduzir $c$. Ondas fazem uma regra ruim deixar de atingir todas. Duas versões do programa fazem um defeito deixar de ser comum. O piso é da **causa**, e a causa pode ser trabalhada.
:::

::: exercicio Qual destas linhas prende a fachada?
Para cada uma, diga se impede a retirada e para onde vai: (a) `/venda` para o novo; (b) acrescentar o identificador do pedido, se faltar; (c) recusar mais de 20 pedidos por minuto da mesma origem; (d) trocar `dt_viagem` por `data_viagem`; (e) dar 5% de desconto a quem chega pelo aplicativo.
:::
::: solucao
(a) Não prende. (b) Prende pouco: o novo ou o cliente passa a criar o identificador. (c) Prende por segurança: a proteção precisa existir em outro ponto **antes** da saída, senão a retirada abre o serviço. (d) Prende: é tradução, e ou o cliente muda o nome do campo, ou o novo aceita os dois por um tempo. (e) Prende e nunca deveria ter entrado: é regra de preço, vai para o serviço, com o canal como dado de entrada. A ordem de retirada é e, d, b, c. A última é a que protege as outras.
:::

::: exercicio O prazo certo
O aplicativo desiste em 6 segundos. O extrato antigo responde em até 4 segundos em 99% das vezes; o novo, em até 0,8. A equipe pôs 10 segundos na fachada, igual para as duas rotas. O que está errado e que números você proporia?
:::
::: solucao
Dez é maior do que seis: entre o sexto e o décimo segundo, a fachada segura uma conexão por alguém que já foi embora. O prazo precisa ficar abaixo de 6, com margem para a volta da resposta, e acima do tempo normal do destino. Uma proposta: 5 segundos para o antigo e 1,5 para o novo. Para o novo, o prazo curto tem um motivo a mais: durante a migração, ele permite devolver a consulta ao antigo ainda dentro dos 6 segundos. Isso só vale porque consultar extrato pode ser repetido.
:::

## Um caso com mais de uma resposta defensável
::: exercicio Caso de qualificação: a fachada de Serra Azul
A prefeitura de Serra Azul, fictícia, trocou o sistema de agendamento dos postos de saúde. A fachada foi ligada há 26 meses, com retirada prevista para o mês 12. Você recebeu estes fatos:
- O painel mostra 99,6% dos pedidos no novo.
- Os 0,4% restantes vêm de duas unidades rurais e da impressão de guias de exame.
- A tabela tem 41 rotas. Seis fazem mais do que encaminhar. Uma delas decide a prioridade de gestantes, por uma lei municipal, e foi posta ali em uma sexta-feira.
- O contrato da fachada vence em 60 dias. Renovar por um ano custa 96 mil. Por mês, sem compromisso, custa 11 mil.
- O time tem duas pessoas. Uma sai de licença em 45 dias.
- As finanças querem desligar no vencimento. A plataforma propõe declará-la gateway oficial da prefeitura.
- No mês passado, uma regra nova parou os agendamentos por 50 minutos.

Escreva a recomendação em uma página: o que fazer com a fachada, em que ordem, o que você aceita perder e que fato faria você mudar.
:::
::: solucao
Há três respostas sérias.

**Retirar em prazo curto, renovando por mês.** Cinco meses custam 55 mil, contra 96. A primeira ação não é técnica: a regra das gestantes vai para o serviço de agendamento, com teste e com a área responsável assinando, **antes** da licença. Depois as outras cinco. As guias e as unidades rurais ganham visita, porque 0,4% pode ser gente sem outro caminho. O risco é o mês sem compromisso virar o mês 38. Por isso a recomendação leva um limite: se em cinco meses houver mais de duas regras presas, a decisão volta à mesa.

**Assumir como permanente.** É defensável se a prefeitura **precisa** de um gateway para outros sistemas. Então ela ganha time, orçamento e nível de serviço, e perde as seis regras do mesmo jeito. Uma peça permanente que decide prioridade de gestante é pior do que uma provisória. O que não se aceita é escolher esse caminho porque a retirada deu trabalho.

**Desligar no vencimento.** Só fica de pé se, em 60 dias, as seis regras tiverem casa nova e as duas unidades tiverem outro acesso. Com uma pessoa de saída, é uma aposta. Quem a propõe precisa dizer quem atende a gestante se falhar.

**O que mudaria a escolha.** Se a fachada também limita acesso indevido, a retirada depende de outra proteção. Se o contrato mensal não existir de verdade, a renovação anual com cláusula de saída volta a ser comparável.

**Critérios de correção (10 pontos).** Trata os 0,4% como pessoas, e não como sobra (2). Separa rota de tradução (2). Tira a regra das gestantes primeiro e diz quem a valida (2). Compara 55 e 96 mil e nota que a conta vira perto do nono mês, porque $96/11 = 8{,}7$ (1). Considera a licença no calendário (1). Diz o que aceita perder (1). Escreve o fato que faria mudar (1). Perde pontos quem usa os 50 minutos de parada como prova de que a fachada é ruim, sem perguntar como a regra foi publicada.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto tempo vive uma regra de roteamento, e as que transformam o pedido vivem mais do que as que só encaminham?

**Método.** Escolha projetos abertos que guardam no repositório a configuração de um intermediário, em formatos públicos. Reconstrua, pelo histórico, quando cada regra entrou e saiu. Classifique cada uma em encaminhar, traduzir ou decidir, com duas pessoas de forma independente e medida de concordância. Use análise de sobrevivência, que aproveita também as regras ainda vivas, como no estudo das chaves [@ternava2026].

**Dado.** Público. Cinquenta repositórios são viáveis para uma dupla.

**Ameaças à validade.** Repositório aberto não representa banco nem prefeitura. Renomear um arquivo parece morte e nascimento: em um dos projetos de Tërnava, uma arrumação em ordem alfabética gerou mais de cem entradas e saídas falsas em um dia. A classificação depende de contexto que o arquivo não traz. E regra que vive muito pode estar viva porque é boa.

**O que contaria como surpresa.** Traduções com vida **mais curta**. Isso sugeriria que as equipes já as tratam como provisórias, e a preocupação desta aula estaria no lugar errado.

# lembrar
## O que está firme e o que é aposta

| Afirmação | Base |
|---|---|
| A retirada exige rota única **e** ausência de tradução | Provado nesta aula, para o conteúdo da resposta |
| A fachada piora a disponibilidade até um ponto calculável | Provado, com falhas independentes |
| Cópias não reduzem a parcela de causa comum | Provado; o conceito vem da engenharia nuclear [@mosleh1998] |
| Mudança de regra é gatilho frequente em quedas da peça da frente | Seis relatos públicos, escritos por quem caiu |
| Entender o pedido custa bem mais do que encaminhá-lo | Medido em malhas de serviço, em laboratório [@zhu2022] |
| O provisório tende a ficar | Medido em chaves de dois projetos [@ternava2026]; para fachadas, é analogia |
| Quem pede a regra não paga a retirada, e por isso elas se acumulam | Explicação da aula, sem teste |

## O que ainda se discute
::: debate Regra de emergência: rápida ou em ondas?
A Cloudflare publicava regras de segurança no mundo todo em segundos **por escolha**: um ataque não espera quatro etapas. Depois de 2019, anunciou que guardaria a via rápida para emergências e poria as demais em etapas [@cloudflare2019]. Em dezembro de 2025, a via global voltou a derrubar parte da rede, usada para algo que não era emergência [@cloudflare2025b].

O argumento da rapidez é forte: uma regra atrasada deixa gente exposta. O argumento das ondas também: a regra apressada derruba todos, inclusive quem não estava em risco. As fontes não oferecem uma conta que compare os dois danos. Uma posição intermediária, da aula: a via rápida existe, só aceita um tipo restrito de mudança e exige a assinatura de quem responde pelo estrago. Se ela é usada toda semana, deixou de ser de emergência.
:::

::: debate Duas fachadas são melhores do que uma?
Diversidade reduz causa comum, e os dois casos de 2025 mostram versões diferentes falhando em momentos diferentes. Ela também dobra o que se mantém, e a configuração comum continua acoplando as duas. Na migração, a diversidade costuma existir por acidente, durante alguns meses. Mantê-la de propósito é caro, e não encontramos nesta busca um estudo que mostre a partir de que tamanho isso compensa.
:::

::: limite Até onde esta aula vai
As contas supõem falhas independentes, exceto a causa comum. As taxas são inventadas. Os seis casos são de empresas que vendem infraestrutura ao mundo, e a fachada de uma empresa média tem outras fraquezas: menos gente, menos ensaio, um certificado que vence no domingo. Não achamos pesquisa que acompanhe fachadas de migração do nascimento à retirada. O que se diz sobre elas aqui vem de relato, de objeto parecido ou de raciocínio, e cada trecho diz qual.
:::

## Problemas em aberto, e como investigar
**Prever a queda que nasce de uma mudança válida.** O caso da Fastly mostra que validar a configuração não alcança o defeito de quem a lê. *Pergunta:* dá para medir que trechos do programa uma configuração nova exercita pela primeira vez, e segurar só essas? *Método:* comparar a cobertura de código da regra nova com a das regras já em uso. *Dado:* um intermediário aberto e seu histórico de defeitos. *Ameaça:* o defeito pode depender da combinação, e não do trecho.

**Reconhecer o estado vulnerável antes do gatilho.** Nathan Bronson e colegas tratam como aberta a construção sistemática de sistemas que resistam a quedas ainda desconhecidas que se sustentam sozinhas [@bronson2021]. Para a fachada, há uma versão menor: qual medida barata avisa que a frota está perto de um limite que ninguém listou, como o de linhas de execução do Kinesis?

**Medir o preço de não retirar.** *Pergunta:* empresas que mantêm a fachada depois da migração gastam mais tempo por mudança? *Método:* comparar o tempo entre pedido e publicação antes e depois da retirada, na mesma empresa. *Ameaça:* quem retira costuma ser quem já trabalha melhor, e a diferença pode ser da equipe.

## O que faria esta aula mudar de ideia
- Um levantamento amplo, com empresas de vários tamanhos, em que sobrecarga supere mudança como causa de queda da peça da frente. A ênfase do texto teria de se inverter.
- Um estudo que mostre que traduções na fachada saem tão depressa quanto rotas. O lema continuaria valendo, e a insistência na lista de regras perderia força.
- Fachadas que ficaram, com dona e orçamento, e que custam menos do que retirá-las. Já há quem defenda isso. Falta a conta publicada.

## Três perguntas para a segunda-feira
1. *Qual foi a última regra que entrou, quem pediu e quando ela sai?* Se ninguém souber em cinco minutos, comece pela lista.
2. *Se a fachada cair agora, por onde a equipe entra para consertá-la?* Peça para alguém fazer o caminho, com a rede do prédio desligada.
3. *Que parte dos pedidos já está no novo, e qual é o nosso $s^{*}$?* É a diferença entre dizer "está melhorando" e saber se já melhorou.

Uma fachada bem cuidada aparece pouco na memória das pessoas. Ela aguentou o feriado, deixou as regras com quem as entende e saiu no mês marcado.
