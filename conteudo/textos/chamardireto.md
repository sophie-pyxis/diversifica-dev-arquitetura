# ideia
## Chamar uma função é uma promessa com quatro cláusulas
Você viu que a rede acrescenta espera, conversão e um jeito novo de falhar. Para decidir quando ela vale a pena, ajuda escrever o que a chamada comum entrega sem ninguém pedir.

::: definicao Chamada no mesmo processo
Uma **chamada direta** acontece quando quem chama e quem responde estão no mesmo espaço de endereços, a memória que um programa em execução enxerga como sua. Ela garante quatro coisas:

- **A mesma memória.** O argumento chega como é, com o tipo que tem, e pode até ser o próprio objeto de quem chamou.
- **O mesmo destino.** Se o programa cai, caem os dois. Não existe o caso em que um continua sem saber do outro.
- **A mesma versão.** As duas partes foram publicadas juntas.
- **A mesma transação.** Uma única operação no banco pode envolver as duas.
:::

Atravessar a rede é abrir mão das quatro. Às vezes é exatamente o que você quer. Equipes que precisam publicar em dias diferentes estão pagando para se livrar da mesma versão. Quem isola um leitor de arquivos perigosos paga para se livrar do mesmo destino. O erro que esta aula combate é outro: pagar sem querer se livrar de nenhuma.

## Os inventores da chamada remota queriam escondê-la
Birrell e Nelson publicaram em 1984 a construção que deu forma à **chamada remota de procedimento**, conhecida pela sigla RPC. O objetivo declarado era tornar a computação distribuída acessível, com uma comunicação quase tão cômoda quanto a chamada local [@birrell1984, p. 41]. A regra que guiou o projeto foi manter o comportamento da chamada remota tão perto quanto possível do da local. Eles a levaram tão a sério que decidiram **não oferecer prazo máximo**: chamada local não tem prazo, então a remota também não teria [@birrell1984, p. 43]. Se o outro lado entrasse em um laço infinito, quem chamou esperaria para sempre.

Os autores não eram ingênuos. O mesmo texto diz que o RPC tira as dificuldades desnecessárias e deixa as fundamentais: o tempo, a falha independente das partes e a convivência de ambientes separados [@birrell1984, p. 41]. Também mediram o preço. Uma chamada remota sem argumentos levou 1.097 microssegundos na mediana, e a mesma chamada feita localmente, 9 [@birrell1984, p. 57]. Eram duas máquinas em uma rede pouco carregada, e a diferença já passava de cem vezes.

## Dez anos depois, a resposta: a diferença não é de velocidade
Waldo, Wyant, Wollrath e Kendall responderam em 1994, na versão de laboratório do artigo que a aula cita. A tese deles é que esconder a distância está errado por princípio, e não por falta de máquina rápida. Eles separam quatro diferenças [@waldo1997, p. 53-58]:

| Diferença | Dá para esconder? | Por quê |
|---|---|---|
| Espera | Em tese, sim | Máquinas melhoram, e ferramentas mostram o que aproximar |
| Acesso à memória | Em tese, sim | Exigiria controlar todo acesso, inclusive o que a linguagem oferece |
| Falha parcial | Não | Ninguém consegue dizer se caiu o outro lado ou o caminho até ele |
| Concorrência | Não | Não há um árbitro comum que ponha os pedidos em ordem |

A frase que resume a seção merece ser guardada em paráfrase: uma função pode não terminar bem, mas ela sempre termina de um jeito que dá para conhecer. Na chamada remota, não há como determinar quanto do trabalho foi feito.

O melhor argumento deles é um caso. O NFS, sistema de arquivos em rede da Sun, manteve a mesma interface de abrir, ler e gravar arquivos locais. Sobraram duas opções ruins. Ou a falha da rede aparecia em programas que não a esperavam e corrompia arquivos, ou o programa congelava até o servidor voltar. Nenhuma melhoria na implementação resolvia, porque o defeito estava na interface, desenhada para um mundo sem falha parcial [@waldo1997, p. 60-61].

::: debate Birrell e Nelson contra Waldo e colegas
Lidos lado a lado, os dois trabalhos discordam menos do que a fama sugere. Ambos listam a falha independente como dificuldade que não some. A divergência é sobre o que a **aparência** da chamada deve fazer com quem programa. Para os primeiros, parecer local atrai gente e remove obstáculos. Para os segundos, parecer local ensina errado, porque o código compila sem tratar o que importa.

A história deu razão a cada um em uma parte. A forma de chamada remota venceu e está em toda parte. A decisão de não ter prazo não sobreviveu: hoje, uma chamada sem prazo é tratada como defeito. A aula [aula:falhaparcial] mostra o que a falta de resposta permite concluir. Este balanço é da aula.
:::

## A fronteira no código e a fronteira na rede são duas decisões
Um grupo do Google deu nome, em 2023, à confusão por trás de muita travessia inútil. Serviços pequenos misturam a **fronteira lógica**, que diz como o código é escrito, com a **fronteira física**, que diz onde ele roda [@ghemawat2023, p. 110-111]. Quem quer código separado acaba levando máquinas separadas de brinde.

Separadas as duas, aparecem quatro casos, e não dois:

- Módulos separados, mesmo processo: o assunto da aula [aula:modular].
- Módulos separados, processos separados: serviços, com o preço calculado em [aula:micro].
- Tudo misturado no mesmo processo: o sistema que ninguém quer mexer.
- Tudo misturado, em processos separados: o pior dos quatro, porque mantém o acoplamento e soma a rede.

A recomendação desta aula é tomar a primeira decisão sempre e a segunda só com motivo.

# imagine
## A carta mostra a demora e esconde a dúvida
A imagem das duas pessoas à mesa acerta no absurdo: há um esforço enorme para cobrir um metro.

Ela esconde o pior. Na mesa, se você pergunta e a pessoa não responde, você olha para ela. Dormiu? Está pensando? Saiu? Com a carta, o silêncio não se explica. A carta se perdeu na ida, a pessoa não respondeu, ou a resposta se perdeu na volta, e as três situações chegam a você do mesmo jeito. Se o pedido era "pague a conta", mandar outra carta pode pagar duas vezes.

E ela engana em um ponto a favor da carta. Às vezes você não quer dividir a mesa. Se a outra pessoa trabalha com produtos inflamáveis, o quarteirão de distância é proteção.

# preveja
## "O que entra em JSON sai igual"
O programa da aula mostrou um `Decimal` que virou `float`. É um caso de uma família. Antes de rodar, diga quais destes seis valores voltam idênticos de uma viagem de ida e volta por texto JSON.

```python rodar
import json
from datetime import date
from decimal import Decimal


def ida_e_volta(valor):
    try:
        return repr(json.loads(json.dumps(valor)))
    except TypeError:
        return "recusa: este tipo não existe em JSON"


for valor in [Decimal("0.30"), date(2026, 12, 26), (1, 2), {7: "sete"}, 0.1, None]:
    print(f"{valor!r:<27} -> {ida_e_volta(valor)}")
```

Voltam dois, o `0.1` e o `None`. Dois nem embarcam, porque a biblioteca padrão recusa. E dois são os perigosos: a tupla volta como lista, e a chave `7` volta como o texto `'7'`. Ninguém acusa erro. O programa que fizer `tabela[7]` depois da viagem vai dizer que a chave não existe.

Uma ferramenta melhor, como o FastAPI, converte o `Decimal` e a data em vez de recusar. Isso troca um erro visível por uma mudança silenciosa de tipo, a menos que o outro lado declare o que espera.

## "Número inteiro não perde nada"
Os códigos de conta costumam ser inteiros grandes. Este programa é em JavaScript, a língua do navegador que vai receber a resposta.

```js rodar
const conta = "9007199254740993";
console.log("como número:", JSON.parse(`{"conta": ${conta}}`).conta);
console.log("como texto: ", JSON.parse(`{"conta": "${conta}"}`).conta);
```

O último dígito mudou de 3 para 2. A norma do JSON não fixa a precisão dos números. Ela avisa que há acordo exato entre programas para inteiros entre $-(2^{53})+1$ e $2^{53}-1$, porque muitos leitores guardam qualquer número no formato binário de 64 bits [@rfc8259]. O Python leria o valor certo, e o defeito só apareceria na tela. **Identificador não é quantidade: viaja como texto.**

## "Rede é lenta, então serviço é lento"
Este palpite erra para o outro lado. Um estudo com mais de 10.000 métodos remotos do Google mediu quanto do tempo de cada chamada era imposto da distância: fila, conversão, transporte. Na média, 2,0% do tempo total [@seemakhupt2023, p. 504].

Como um imposto tão falado pode ser tão pequeno? Porque as chamadas ali fazem muito trabalho. Em 90% dos serviços, a mediana é de 10,7 ms ou mais [@seemakhupt2023, p. 501]. Um imposto fixo pesa pouco sobre uma conta grande. Já nos 10% de métodos mais castigados, o imposto mediano é de 38%, e no nonagésimo percentil chega a 96% [@seemakhupt2023, p. 504].

A pergunta útil deixa de ser "a rede é lenta?" e passa a ser "quanto trabalho cada travessia carrega?". A próxima parte transforma isso em conta.

# rodar
## A escada de distâncias, medida na mesma máquina
Comparar números de artigos diferentes engana, porque as máquinas mudam. Um trabalho de 1993 mediu três distâncias no mesmo computador, uma DECstation. Uma chamada comum levou 0,10 microssegundo. Uma chamada entre dois módulos isolados por software, dentro do mesmo processo, 1,11. A mesma ida e volta entre dois processos da máquina, por um canal do sistema operacional, 204,72 [@wahbe1993, p. 212].

```svg alt="Três barras em escala que multiplica: 0,10 microssegundo para a função, 1,11 entre módulos isolados e 204,72 entre processos da mesma máquina" legenda="Tempos medidos em uma DECstation, publicados em 1993. A escala é logarítmica: em escala comum, a barra de baixo seria duas mil vezes maior que a de cima."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">função no mesmo módulo</text><rect x="20" y="40" width="28" height="30" rx="5" fill="#34d399"/><text x="55.60000000000001" y="61" font-size="15" text-anchor="start" fill="#e6edf3">0,10 µs</text><text x="20" y="108" font-size="15" text-anchor="start" fill="#e6edf3">entre módulos isolados no processo</text><rect x="20" y="118" width="124" height="30" rx="5" fill="#facc15"/><text x="151.76971404837246" y="139" font-size="15" text-anchor="start" fill="#e6edf3">1,11 µs</text><text x="20" y="186" font-size="15" text-anchor="start" fill="#e6edf3">entre processos da mesma máquina</text><rect x="20" y="196" width="332" height="30" rx="5" fill="#fb8b8b"/><text x="344.22674510487985" y="217" font-size="15" text-anchor="end" fill="#0f1419">204,72 µs</text><path d="M48 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="47.60000000000001" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">0,1</text><path d="M140 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="139.60000000000002" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M232 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="231.6" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M324 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="323.59999999999997" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><path d="M20 238H385" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">cada passo largo multiplica por dez</text></svg>
```

Repare onde está o salto grande. Ele acontece **antes** de qualquer rede: é a troca de processo. Bershad e colegas chegaram à mesma conclusão por outro caminho, ao contar para onde iam as chamadas em três sistemas operacionais. Só 3,0%, 5,3% e 0,6% delas saíam da máquina [@bershad1990, p. 41]. As outras pagavam por uma máquina de comunicação feita para a distância, sem ter distância. O remédio deles, uma chamada entre processos pensada para o caso local, baixou o tempo de 464 para 157 microssegundos no mesmo equipamento [@bershad1990, p. 39].

Eles notaram também a consequência para o projeto. Como a travessia era cara, as equipes juntavam em um processo só partes que deveriam estar isoladas, e trocavam segurança por velocidade [@bershad1990, p. 37]. O preço da travessia decide a arquitetura, mesmo quando ninguém escreve essa decisão.

Os valores absolutos envelheceram. A ordem, não: chamada, processo, rede. Você pode conferir uma parte na sua máquina. O programa compara somar 200 preços com converter os mesmos preços para texto e de volta, sem rede nenhuma.

```python rodar
import json
from timeit import timeit

precos = [n / 4 for n in range(200)]


def direto():
    return sum(precos)


def com_viagem():
    chegou = json.loads(json.dumps(precos))
    return json.loads(json.dumps(sum(chegou)))


rapido = min(timeit(direto, number=200) for _ in range(5))
viagem = min(timeit(com_viagem, number=200) for _ in range(5))
print("mesmo resultado:", direto() == com_viagem())
print("converter custa mais que a conta inteira:", viagem - rapido > rapido)
```

Ele não mostra tempos, porque cada computador dá um número. Mostra o que se mantém: para uma conta pequena, **converter custa mais do que calcular**.

## O ponto de empate
Agora a conta que decide. Uma tarefa leva $w$ no seu processo. Do outro lado, uma máquina $s$ vezes mais rápida leva $w/s$, e a travessia de ida e volta custa $L$.

::: teorema Ponto de empate
Com $s > 1$, mandar a tarefa para longe termina antes se, e somente se,
$$ w > \frac{s}{s-1}\,L $$
Com $s \le 1$ e $L > 0$, nunca termina antes.
:::

::: demonstracao
Longe, o tempo é $L + w/s$. Ele é menor que $w$ quando $L < w - w/s = w\,(s-1)/s$. Se $s > 1$, o fator $(s-1)/s$ é positivo, e dividir por ele mantém o sentido da desigualdade. Se $s \le 1$, o lado direito é zero ou negativo, e $L$ é positivo, então a desigualdade é falsa.
:::

```python rodar
def empate(ida_e_volta_ms, vezes_mais_rapido):
    return ida_e_volta_ms * vezes_mais_rapido / (vezes_mais_rapido - 1)


def longe(trabalho_ms, ida_e_volta_ms, vezes_mais_rapido):
    return ida_e_volta_ms + trabalho_ms / vezes_mais_rapido


for vezes in (1.1, 2, 10, 100):
    print(f"máquina {vezes:>4} vezes mais rápida: empata em {empate(1, vezes):.2f} ms de trabalho")
for trabalho in (0.05, 80):
    print(f"{trabalho} ms aqui ou {longe(trabalho, 1, 10):.3f} ms lá, dez vezes mais rápido")
```

Leia a quarta linha da saída: com uma máquina cem vezes mais rápida, o empate é em 1,01 ms. O limite nunca fica abaixo de $L$. **Nenhum servidor é rápido o bastante para compensar a travessia de uma tarefa menor do que a própria travessia.** É o caso do total de compras da aula.

O teorema também mostra quando a rede compensa sem discussão: tarefas longas, com uma máquina de fato melhor. Treinar um modelo ou converter um vídeo entram aqui. E ele trata de tempo de resposta de uma tarefa isolada. Se a sua máquina está cheia, sair dela pode valer a pena mesmo com $s = 1$, porque a fila também conta. A aula [aula:cauda] cuida disso.

## Quanto da melhora vem de ficar perto
O mesmo grupo do Google separou os efeitos em um experimento. Eles pegaram uma aplicação de demonstração com onze serviços e a rodaram de três jeitos, sempre com 10.000 pedidos por segundo [@ghemawat2023, p. 114-115].

| Versão | Processadores usados | Mediana da resposta |
|---|---|---|
| Onze serviços, comunicação comum | 78 | 5,47 ms |
| Onze componentes separados, com formato e transporte próprios | 28 | 2,66 ms |
| Os onze no mesmo processo | 9 | 0,38 ms |

A segunda linha é a mais instrutiva, porque os componentes continuam em máquinas separadas. A melhora de cerca de duas vezes no tempo vem de trocar o formato de mensagem por um que supõe a mesma versão dos dois lados. Ficar no mesmo processo dá mais sete vezes. Das quatro cláusulas da definição, duas apareceram no relógio: a mesma versão e a mesma memória.

Leia com o freio puxado. É uma aplicação só, de demonstração, em que cada serviço faz pouco trabalho, e foi medida pelos autores da ferramenta. Pelo teorema do empate, é o cenário em que a travessia pesa mais. O estudo dos 10.000 métodos, na mesma empresa, mostra o cenário oposto.

## O banco que mora dentro do programa
O caso mais comum de travessia inútil talvez não seja um serviço. É um banco de dados. Raasveldt e Mühleisen mediram quanto custa trazer uma tabela inteira para o programa que vai analisá-la, com o banco e o programa **na mesma máquina**. Mandar os mesmos dados como texto puro por um canal local levou 10,25 segundos. O banco mais rápido do teste levou 101,22, e o mais lento, 686,45. Conectar e executar a consulta quase não contavam: o tempo ia para converter o resultado de um lado e desconverter do outro [@raasveldt2017, p. 1022, 1024].

Parte da saída foi trocar o formato, e o formato por colunas que eles propuseram foi cerca de dez vezes mais rápido [@raasveldt2017, p. 1022]. A outra saída foi remover a travessia. A tese de doutorado de Raasveldt põe o banco **dentro do processo** de quem analisa, e dela nasceu o DuckDB, o banco que os exemplos em SQL deste curso usam [@raasveldt2020, p. 127].

A tese vale também pelo que conta de ruim. Transformar um servidor pronto em biblioteca revelou o que o processo separado escondia [@raasveldt2020, p. 111-112]:

- Variáveis globais impediam abrir dois bancos no mesmo programa.
- A memória nunca devolvida deixou de ser perdoada, porque ninguém mais reinicia o servidor.
- Uma chamada que encerrava o servidor diante de um erro grave passou a encerrar o programa de quem estava usando.

E há o preço que não some: um banco embutido que cai leva o hospedeiro junto, e só um cliente por vez acessa os dados [@raasveldt2020, p. 25, 126]. É a cláusula do mesmo destino, cobrada de um produto real. Para uma pessoa analisando os seus dados, a troca é ótima. Para um sistema com muitos clientes gravando, não serve.

## Experimentos que se contradizem, e por quê
Três comparações entre um programa único e a versão dividida chegam a resultados diferentes.

**Blinowski, Ojdowska e Przybyłek** fizeram a mesma aplicação em quatro versões. Em uma máquina só, a versão única teve desempenho melhor. Aumentar a máquina saiu mais barato que multiplicá-la, e passar de certo número de cópias piorou o resultado [@blinowski2022].

**Katole** encontrou o contrário em uma loja virtual: com 100 usuários simulados, a versão em três serviços respondeu 25% mais rápido na média, na mesma máquina [@katole2026, p. 3]. O próprio artigo aponta uma explicação que muda a leitura: cada serviço tinha o seu conjunto de conexões com o banco, e a versão única tinha um conjunto só para tudo [@katole2026, p. 3-4]. A divisão veio junto com mais recursos. Foram três repetições por caso, e o artigo reconhece que faltam testes estatísticos. O experimento não separa "dividir ajuda" de "mais conexões ajudam".

**Cândido**, em uma dissertação da Universidade Federal do Ceará, migrou uma plataforma que executa tarefas de celulares em um servidor. A primeira versão, com cada serviço em seu lugar, ficou tão mais lenta que inviabilizava o produto. A investigação achou a causa em um par de serviços que trocavam os dados da tarefa na ida e na volta. Postos juntos, o tempo voltou ao da versão única [@candido2019, p. 71-72]. Já na prova de carga com 20 celulares, a versão dividida ganhou: três cópias da parte pesada atenderam 100% dos pedidos, contra 63,6% da versão única, que não podia ser multiplicada [@candido2019, p. 76].

O terceiro trabalho concilia os outros dois. Dividir custou caro onde a conversa era intensa e valeu a pena onde a carga era desigual. **A pergunta certa não é quantos serviços, e sim por onde passa o corte.** A próxima parte resolve essa pergunta com um algoritmo.

# linhas
## Onde cortar: o corte de menor travessia
Desenhe as partes do sistema como pontos. Ligue duas partes com uma linha e escreva nela quantas vezes elas se chamam para atender um pedido. Separar o sistema em dois processos é riscar uma curva entre os pontos. O custo é a soma das linhas cortadas.

::: definicao Corte entre dois processos
Dado um grafo com as partes do sistema e um peso $c(u,v)$ de chamadas entre cada par, um **corte** divide as partes em $A$ e $B$. O custo dele é
$$ c(A,B) = \sum_{u \in A,\; v \in B} c(u,v) $$
o número de travessias por pedido.
:::

Sem mais nenhuma condição, o melhor corte é não cortar: tudo em um processo custa zero. A divisão só existe porque algo a obriga. Uma parte precisa de placa de vídeo, outra tem de ficar no celular da pessoa, uma terceira processa arquivos perigosos. Essas partes ficam **presas** a um lado.

Harold Stone mostrou em 1977 que, com dois lados, achar a melhor divisão é um problema de fluxo máximo, com algoritmo eficiente [@stone1977]. O modelo dele inclui também o custo de executar cada parte em cada lado. O programa usa o caso mais curto, só com as chamadas. A tela tem de ficar em um lado, e a previsão, que exige outra máquina, no outro. Os números são inventados para a aula.

```python rodar
import networkx as nx

chamadas = [
    ("tela", "pedido", 3),
    ("pedido", "preço", 40),
    ("pedido", "estoque", 25),
    ("preço", "imposto", 60),
    ("estoque", "previsão", 2),
    ("preço", "previsão", 1),
    ("pedido", "foto", 4),
    ("foto", "previsão", 6),
]
mapa = nx.Graph()
for quem, responde, vezes in chamadas:
    mapa.add_edge(quem, responde, capacity=vezes)


def travessias(grupos):
    onde = {parte: g for g, partes in enumerate(grupos) for parte in partes}
    return sum(v for a, b, v in chamadas if onde[a] != onde[b])


partes = sorted(mapa)
resto = [p for p in partes if p != "previsão"]
print("cada parte em um serviço:", travessias([[p] for p in partes]))
print("fora, só a previsão:", travessias([resto, ["previsão"]]))
custo, (perto, longe) = nx.minimum_cut(mapa, "tela", "previsão")
print("melhor separação:", custo, "| fora:", sorted(longe))
fixo = mapa.copy()
fixo.add_edge("pedido", "tela", capacity=10_000)
custo, (perto, longe) = nx.minimum_cut(fixo, "tela", "previsão")
print("com pedido preso à tela:", custo, "| fora:", sorted(longe))
```

```svg alt="Sete partes ligadas por linhas com o número de chamadas. Uma curva amarela separa foto e previsão das demais e corta três linhas vermelhas, com pesos 4, 2 e 1" legenda="Quanto mais grossa a linha, mais chamadas. A curva amarela passa só por linhas finas, as vermelhas, que somam 7."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><path d="M50 60L140 120" stroke="#94a3b8" stroke-width="2.2"/><circle cx="95.0" cy="90.0" r="12" fill="#0f1419"/><text x="95.0" y="95.0" font-size="15" text-anchor="middle" fill="#e6edf3">3</text><path d="M140 120L60 210" stroke="#94a3b8" stroke-width="5.3"/><circle cx="100.0" cy="165.0" r="12" fill="#0f1419"/><text x="100.0" y="170.0" font-size="15" text-anchor="middle" fill="#e6edf3">40</text><path d="M140 120L200 205" stroke="#94a3b8" stroke-width="4.1"/><circle cx="170.0" cy="162.5" r="12" fill="#0f1419"/><text x="170.0" y="167.5" font-size="15" text-anchor="middle" fill="#e6edf3">25</text><path d="M60 210L60 292" stroke="#94a3b8" stroke-width="7.0"/><circle cx="60.0" cy="251.0" r="12" fill="#0f1419"/><text x="60.0" y="256.0" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><path d="M200 205L335 170" stroke="#fb8b8b" stroke-width="2.2"/><circle cx="286" cy="191" r="12" fill="#0f1419"/><text x="286" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">2</text><path d="M60 210Q250 300 335 170" fill="none" stroke="#fb8b8b" stroke-width="2"/><circle cx="172" cy="249" r="12" fill="#0f1419"/><text x="172" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b">1</text><path d="M140 120L270 60" stroke="#fb8b8b" stroke-width="2.3"/><circle cx="188" cy="98" r="12" fill="#0f1419"/><text x="188" y="103" font-size="15" text-anchor="middle" fill="#fb8b8b">4</text><path d="M270 60L335 170" stroke="#94a3b8" stroke-width="2.5"/><circle cx="302.5" cy="115.0" r="12" fill="#0f1419"/><text x="302.5" y="120.0" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="8" y="43" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="50.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3">tela</text><rect x="98" y="103" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140.0" y="125.5" font-size="15" text-anchor="middle" fill="#e6edf3">pedido</text><rect x="18" y="193" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="60.0" y="215.5" font-size="15" text-anchor="middle" fill="#e6edf3">preço</text><rect x="158" y="188" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="210.5" font-size="15" text-anchor="middle" fill="#e6edf3">estoque</text><rect x="18" y="275" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="60.0" y="297.5" font-size="15" text-anchor="middle" fill="#e6edf3">imposto</text><rect x="228" y="43" width="84" height="34" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="270.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3">foto</text><rect x="293" y="153" width="84" height="34" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="335.0" y="175.5" font-size="15" text-anchor="middle" fill="#e6edf3">previsão</text><path d="M196 14C214 70 236 130 256 180S290 280 318 326" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><text x="330" y="320" font-size="15" text-anchor="start" fill="#facc15">corte: 7</text></svg>
```

Siga as quatro linhas da saída.

1. **Cada parte em um serviço: 141 travessias por pedido.** É o desenho "uma caixa, um serviço".
2. **Só a previsão fora: 9.** Parece o melhor possível, porque só ela precisava sair.
3. **Melhor separação sem outra condição: 3.** Tudo sai, menos a tela. Faz sentido para uma tela no celular e o resto no servidor.
4. **Com o pedido preso à tela: 7.** A foto vai junto com a previsão, embora não precisasse. Ela conversa mais com a previsão do que com o pedido.

A quarta linha é a lição. **A fronteira certa pode levar junto uma parte que não tinha motivo próprio para sair.** Quem decide parte por parte não vê isso.

O modelo é cego para três coisas, e você precisa olhar por ele. Chamadas de tamanhos diferentes contam igual, o que se corrige pesando por bytes. A chance de duas partes mudarem juntas não aparece, e ela pode importar mais que o tempo, como discute a aula [aula:coesao]. E o corte supõe que as chamadas não mudam, quando uma boa interface em lote derruba 40 para 1.

Com três ou mais lados obrigatórios, a facilidade acaba: o problema passa a ser NP-difícil já com três, embora exista aproximação com garantia de ficar a no máximo $2 - 2/k$ vezes o ótimo, para $k$ lados [@dahlhaus1994]. Com as poucas dezenas de partes de um sistema comum, dá para testar as opções que a equipe levaria a sério.

## O que o outro lado não sabe
A conversão recebe a fama, mas as perdas mais caras não são de formato.

**A versão.** Durante uma publicação gradual, cópias novas e velhas do serviço atendem ao mesmo tempo. Ghemawat e colegas citam um estudo de mais de cem falhas graves em oito sistemas conhecidos, em que dois terços vieram da interação entre versões, e propõem trocar a aplicação inteira de uma vez, com cada pedido atendido do início ao fim por uma versão só [@ghemawat2023, p. 110, 113]. Em uma chamada direta, isso já acontece sem esforço. O estudo original não foi lido para esta aula.

**A repetição.** Birrell e Nelson já davam um número a cada chamada para que o outro lado descartasse as repetidas [@birrell1984, p. 50]. Waldo e colegas contam a versão triste: uma fila que não aceita identificador de pedido vai processar em dobro sempre que alguém repetir por falta de resposta, e nenhuma implementação melhor conserta, porque falta um campo na interface [@waldo1997, p. 58-59]. Em cada operação remota, a pergunta deles é: o que acontece se o cliente repetir com os mesmos argumentos?

**A transação.** No mesmo processo, gravar a nota e baixar o estoque cabe em uma transação do banco. Separados, viram duas, e a consistência passa a ser um protocolo. É o assunto de [aula:saga].

## A interface que serve para os dois lugares serve mal para os dois
A tentação é escrever uma interface só e decidir depois onde ela roda. Waldo e colegas mostram por que isso falha. Se você a desenha como local, ela ignora as falhas da rede e quebra quando for remota. Se a desenha como remota, todo uso local carrega prazos, identificadores e erros que nunca vão acontecer [@waldo1997, p. 57]. O conselho deles é ter duas interfaces, que podem dividir a mesma implementação [@waldo1997, p. 62].

É o desenho desta aula e da vizinha [aula:bordafina]. O núcleo oferece funções, com tipos ricos. A borda remota oferece outra coisa: menos operações, maiores, com identificador de pedido, prazo e erros próprios.

| Aspecto | Interface local | Interface remota |
|---|---|---|
| Tamanho | Muitas funções pequenas | Poucas operações, em lote |
| Argumentos | Objetos do domínio | Dados simples, com versão |
| Erro | Exceção | Resposta, recusa ou silêncio |
| Repetir | Não se pensa nisso | Previsto, com identificador |
| Prazo | Nenhum | Obrigatório |

# quebre
## O serviço que telefona para si mesmo
A opção "chamar a própria rota HTTP" foi recusada na decisão da aula por custo. Há um motivo pior: ela pode travar.

Um servidor atende com um número fixo de atendentes, que são threads ou processos. O relatório ocupa um atendente e pede o total pela rota do mesmo servidor. Esse segundo pedido precisa de outro atendente. O programa imita a situação com um grupo de threads. Cada relatório pede um total ao próprio grupo e só desocupa a vaga depois da resposta. O `Barrier` faz todos ocuparem a vaga antes de qualquer um pedir, que é o pior caso; sem ele, o resultado dependeria da pressa da máquina. Contamos quantos totais saem em um segundo.

```python rodar
from concurrent.futures import ThreadPoolExecutor, wait
from threading import Barrier, Event, Semaphore


def respondidos(atendentes, relatorios):
    fila = ThreadPoolExecutor(max_workers=atendentes)
    pediram, liberar = Semaphore(0), Event()
    todos_ocupam = Barrier(relatorios)
    totais = []

    def relatorio():
        todos_ocupam.wait()
        totais.append(fila.submit(sum, [1, 2, 3]))
        pediram.release()
        liberar.wait()

    for _ in range(relatorios):
        fila.submit(relatorio)
    for _ in range(relatorios):
        pediram.acquire()
    prontos = len(wait(totais, timeout=1).done)
    liberar.set()
    fila.shutdown()
    return prontos


for atendentes, relatorios in [(1, 1), (2, 1), (4, 3), (4, 4)]:
    prontos = respondidos(atendentes, relatorios)
    print(f"atendentes {atendentes}, relatórios {relatorios}: totais respondidos {prontos}")
```

Com um atendente e um relatório, nada sai. Com quatro atendentes, três relatórios funcionam e **quatro param tudo**. Nenhum programa está com erro. Todos esperam por uma vaga que só existe quando alguém terminar.

::: teorema Quantos pedidos aninhados cabem
Um servidor tem $w$ atendentes. Cada pedido externo ocupa um deles e faz, em sequência, pedidos internos ao mesmo servidor, sem soltar a vaga. Se no máximo $w-1$ pedidos externos estão ativos ao mesmo tempo, o sistema sempre avança. Se $w$ estiverem ativos e todos já esperarem resposta interna, ele nunca mais avança.
:::

::: demonstracao
Com no máximo $w-1$ externos, sobra ao menos um atendente que nenhum deles ocupa. Esse atendente pega pedidos internos da fila. Um pedido interno não espera por ninguém, então termina, libera a vaga e responde. Logo, enquanto houver pedido interno na fila, algum termina, e o externo correspondente avança.

Com $w$ externos à espera, todas as vagas estão ocupadas por quem aguarda. Um pedido interno só começa se uma vaga abrir, e uma vaga só abre se um externo terminar, o que exige um pedido interno concluído. Nenhum dos dois pode vir primeiro.
:::

A crueldade está no número. Em teste, com um usuário, sobra atendente e tudo funciona. Em produção, o travamento surge no primeiro pico, justo quando $w$ relatórios coincidem. Um prazo desfaz o nó, ao custo de fracassar todos os pedidos envolvidos. A chamada direta remove a possibilidade: o total é calculado na vaga que o relatório já tem.

```svg alt="Quatro vagas ocupadas por relatórios que esperam. Embaixo, na fila, quatro totais com setas para cima, sem vaga livre" legenda="Cada relatório espera o total que está logo abaixo, e cada total espera uma das vagas de cima. Ninguém pode dar o primeiro passo."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">quatro atendentes, todos ocupados</text><rect x="14" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="56.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">relatório 1</text><text x="56.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">espera</text><rect x="110" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="152.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">relatório 2</text><text x="152.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">espera</text><rect x="206" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="248.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">relatório 3</text><text x="248.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">espera</text><rect x="302" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="344.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">relatório 4</text><text x="344.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">espera</text><rect x="14" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="56.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 1</text><path d="M56 170L56.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(56.0 111.0) rotate(-90.0)"/><rect x="110" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="152.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 2</text><path d="M152 170L152.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(152.0 111.0) rotate(-90.0)"/><rect x="206" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="248.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 3</text><path d="M248 170L248.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(248.0 111.0) rotate(-90.0)"/><rect x="302" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="344.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 4</text><path d="M344 170L344.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(344.0 111.0) rotate(-90.0)"/><text x="200" y="238" font-size="15" text-anchor="middle" fill="#facc15">fila: cada total precisa de uma vaga</text></svg>
```

O mesmo desenho aparece com nomes diferentes: dois serviços que se chamam em círculo, ou uma conexão de banco pedida por quem já segura outra do mesmo conjunto.

## Os defeitos próprios da chamada direta
Defender a chamada direta exige mostrar onde ela falha. A primeira cláusula, a mesma memória, corta para os dois lados.

```python rodar
import json

tabela = {"P1": (10, 12)}
tabela_solta = {"P1": [10, 12]}


def pesos_por_texto(codigo):
    return json.loads(json.dumps(tabela_solta[codigo]))


def pesos_direto(codigo):
    return tabela_solta[codigo]


pesos_por_texto("P1").append(999)
print("mexi na resposta por texto:", tabela_solta["P1"])
pesos_direto("P1").append(999)
print("mexi na resposta direta:   ", tabela_solta["P1"])
try:
    tabela["P1"].append(999)
except AttributeError:
    print("tupla não deixa mexer:     ", tabela["P1"])
```

Quem chamou acrescentou um peso à **resposta** e mudou a **tabela do núcleo**. Pela rota HTTP isso não aconteceria, porque a resposta seria uma cópia. A troca de um serviço por uma chamada direta pode, então, criar um defeito que não existia. A defesa é entregar valores que não mudam, como tuplas e classes de dados congeladas, ou uma cópia feita de propósito.

As outras três cláusulas têm custo também:

- **O mesmo destino.** Uma biblioteca que estoura a memória derruba todos. O banco POSTGRES executava código de extensão dos usuários dentro do próprio processo, e o risco era conhecido. Wahbe e colegas mostraram um meio-termo, com isolamento por software no mesmo processo, que acrescentou de 1,7% a 5,7% ao tempo de quatro consultas. A estimativa para processos separados ficava entre 18,6% e 38,6% [@wahbe1993, p. 212].
- **A mesma versão.** Corrigir o relatório exige publicar o núcleo.
- **A mesma transação.** Uma transação que cresce demais segura travas do banco por mais tempo.

Há ainda a escala. Se uma parte precisa de dez vezes mais máquina que o resto, tudo cresce junto. Foi o que limitou a versão única no experimento do Ceará.

## Um caso de volta: quando as razões não existiam
O Istio é um programa que gerencia a comunicação entre serviços. O centro de controle dele nasceu como um conjunto de serviços pequenos e, menos de três anos depois do lançamento, foi reunido em um programa só. Mendonça, da Universidade de Fortaleza, e três pessoas do Google contam o porquê [@mendonca2021, p. 18-19]:

- **Publicação separada?** Todas as partes eram instaladas juntas, pela mesma equipe.
- **Escala separada?** Uma única função dominava o consumo. Separar as outras não economizava nada.
- **Isolamento de segurança?** Invadir qualquer uma das partes causava quase o mesmo dano.

As fronteiras entre módulos continuaram no código. Só as da rede saíram. É a distinção entre fronteira lógica e física, vista de dentro de um projeto real.

Os autores contam de onde veio o engano: eles conheciam serviços parecidos dentro da própria empresa e confundiram a sua experiência de operação com a de quem instalaria o produto [@mendonca2021, p. 20]. A razão existia, em outro lugar.

::: limite Quanto pesa um relato de sucesso
O caso do Istio é contado por pessoas ligadas ao projeto. Uma revisão de 2023 procurou relatos de volta ao programa único e encontrou quatro empresas, com custo como motivo mais comum. Dos 29 textos reunidos, quase todos eram relatos fora da literatura científica, e os autores dizem que é cedo para falar em tendência [@su2023, p. 2, 5]. Quem voltou e se arrependeu, ou quem dividiu e ficou satisfeito, tem menos motivo para escrever. Use esses casos para aprender **quais perguntas fazer**, e não para estimar chances.
:::

## O serviço que alguém teria de deixar de ter
No Istio, a mesma equipe cuidava de tudo. Quando a fronteira de rede coincide com a de uma equipe, tirar a primeira mexe com a segunda. A cena é composta e fictícia, com números inventados.

Em uma gráfica, o serviço `calendario` calcula em que dia cada item de uma encomenda fica pronto. Um único programa o chama: o orçamento. Ele faz uma chamada por item, 52 em uma encomenda escolar comum, a 170 milissegundos cada. A tela leva perto de 9 segundos para abrir. Priscila, do orçamento, propõe trazer o cálculo como biblioteca, no mesmo processo.

Valter, que lidera os três responsáveis pelo `calendario`, responde: "vocês vão perder a publicação independente". Ele repete isso em três reuniões.

### O que a objeção traz junto
Priscila faz a pergunta do Istio: quantas vezes o `calendario` foi publicado sozinho no último ano? Foram 3 de 41. Para ela, o assunto está encerrado, e a insistência de Valter parece vaidade.

Ela não sabe de duas coisas. A primeira é técnica: em março, o sistema das impressoras, escrito em outra linguagem, vai precisar das mesmas datas. Uma biblioteca em Python não serve a ele. Valter citou isso uma vez, no meio de uma frase longa, e ninguém anotou.

A segunda ele só diria a sós. Há dois anos, criar esse serviço lhe rendeu a promoção. A equipe dele existe, no organograma, porque existe um serviço com esse nome. Se virar uma biblioteca de outra equipe, o que acontece com três pessoas?

### Perder um lugar custa mais a quem tinha mais
Jennifer Marr e Stefan Thau estudaram o que acontece com o desempenho depois de uma perda de posição. Entre jogadores de beisebol, os de posição alta pioraram, e os de posição baixa, não. Um experimento em grupo foi na mesma direção. Em outro, dar às pessoas a chance de reafirmar o próprio valor devolveu a qualidade do trabalho [@marr2014]. Lemos o resumo. Beisebol não é arquitetura, e o estudo não autoriza ninguém a dizer "Valter reage assim porque perdeu status". Ele serve para planejar: se a proposta tira algo de uma pessoa respeitada, o que continua sendo dela precisa estar no papel, e ser verdadeiro.

| Caminho | Ganha | Perde |
|---|---|---|
| Uma chamada só, com os 52 itens | a tela abre em menos de 1 segundo, e nada muda de dono | o servidor, o prazo e o plantão continuam, por um cliente |
| Biblioteca, e fim do serviço | nenhuma travessia, nenhum plantão | em março, alguém refaz a borda às pressas |
| Biblioteca agora; em março, uma borda remota fina sobre ela, se o outro sistema confirmar | cada chamada no lugar que a pede | a equipe de Valter muda de tarefa, e o orçamento passa a publicar junto |

O primeiro merece respeito. Ele resolve a queixa de Priscila em dois dias, e dá para escolhê-lo com a cabeça tranquila. Quem o recusa deve dizer por quê. Aqui, o motivo é o plantão: onze chamados noturnos no ano, para um cálculo que caberia no programa de quem o usa.

Edna, a gerente das duas equipes, escolhe o terceiro, e faz uma parte que Priscila não podia fazer. Conversa com Valter antes da reunião, a sós. A equipe continua dona do cálculo e das regras dele. Dois dos três passam, em abril, para a integração das impressoras. O serviço some do organograma. "Isso conta contra mim na avaliação?", ele pergunta. Edna responde que não sabe ainda, e que vai trazer a resposta em uma semana, por escrito. Traz: encerrar o serviço entra como entrega.

A tela abre em meio segundo. Priscila ganha velocidade e uma obrigação: quando o cálculo muda, é ela quem publica. Valter ainda acha que a borda de março devia ter vindo primeiro. Pode estar certo.

::: exercicio Proponha o fim de um serviço ao dono dele
Você tem bons números para trazer uma função de outra equipe para dentro do seu programa. Escreva a primeira mensagem a quem cuida dela, em até seis frases.
:::
::: solucao
Uma versão: "Valter, o orçamento faz 52 chamadas ao `calendario` por encomenda e leva 9 segundos. Vejo duas saídas: uma chamada em lote, ou o cálculo como biblioteca, com as regras ainda com vocês. A segunda tira o plantão e também tira o serviço, e sei que isso não é pouco. Não quero levar à Edna sem entender o que eu não vejo. Quem mais vai precisar dessas datas nos próximos seis meses? E o que teria de ficar com a sua equipe para a segunda fazer sentido?"

**Correção, de 0 a 5.** Mostra o problema com número (1). Traz a alternativa que preserva o serviço, sem caricatura (1). Diz o que a outra pessoa perde (2). Pergunta por usos futuros (1). Não prometa cargo nem posição que você não pode garantir: isso é conversa de quem gerencia, e a mensagem perde um ponto se fizer.
:::

**Um degrau acima.** Uma principal separa três perguntas que chegam juntas: onde o código roda, quem o publica e de quem ele é. Uma diretora olha para a lista de promoções dos últimos quatro anos. Todas citam algo criado, e nenhuma cita algo encerrado. Ela pagou por serviços, e recebeu serviços.

# agora
## Exercícios, do aquecimento à prova de qualificação

::: exercicio 1. Que cláusula você está comprando?
Para cada separação, diga de qual das quatro cláusulas a equipe quer se livrar, ou se não há nenhuma: (a) o leitor de PDF enviado por desconhecidos roda em outro processo; (b) o cálculo de frete vira serviço "para organizar"; (c) o módulo de pagamento vira serviço porque outra equipe o publica toda semana; (d) a previsão roda em uma máquina com placa de vídeo.
:::
::: solucao
(a) O mesmo destino: um arquivo malicioso não deve derrubar nem invadir o resto. Outro processo na mesma máquina já resolve boa parte. (b) Nenhuma. Um módulo com fronteira clara dá a organização sem a rede. (c) A mesma versão. (d) Nenhuma das quatro, em rigor: é uma exigência de equipamento, que obriga a separar e faz perder as quatro. Vale conferir com o teorema do empate se cada chamada carrega trabalho suficiente.
:::

::: exercicio 2. Lote contra empate
Cada item leva 0,2 ms no seu processo e 0,02 ms em uma máquina dez vezes mais rápida. A travessia custa 3 ms. Mandar um item compensa? A partir de quantos itens em uma única chamada compensa?
:::
::: solucao
Um item: $3 + 0{,}02 = 3{,}02$ ms contra $0{,}2$. Não compensa. Com $n$ itens juntos, a condição é $3 + 0{,}02n < 0{,}2n$, ou $n > 3/0{,}18 \approx 16{,}7$. A partir de 17 itens. O lote funciona porque divide a travessia por muitos itens. A conta ignora o tamanho da mensagem, que cresce com $n$, então o valor real é um pouco maior.
:::

::: exercicio 3. Aninhamento mais fundo
Agora cada pedido passa por $d$ níveis dentro do mesmo servidor, e cada nível segura um atendente enquanto espera o seguinte. O último nível não espera ninguém. Com até $k$ pedidos externos ativos, quantos atendentes garantem que o sistema nunca trava?
:::
::: solucao
Um pedido segura, à espera, no máximo $d-1$ atendentes, porque o último nível trabalha sem esperar. No pior caso, $k(d-1)$ atendentes estão bloqueados. Com $w \ge k(d-1)+1$, sempre há um livre ou trabalhando, e o sistema avança. Com $w \le k(d-1)$, existe uma ordem de chegada em que todas as $w$ vagas ficam com quem espera, e ele trava. Para $d = 2$, a fórmula dá $w \ge k+1$, o teorema da aula. O valor cresce com o produto, então círculos profundos entre serviços exigem folgas que ninguém reserva.
:::

::: exercicio 4. Incluir o custo de executar
No modelo de Stone, cada parte tem um custo de execução diferente em cada lado. Mostre como transformar esse problema em um corte mínimo comum.
:::
::: solucao
Crie dois pontos especiais, $a$ e $b$, um para cada lado. Para cada parte $u$, acrescente uma linha de $u$ até $a$ com peso igual ao custo de executar $u$ no lado $b$, e uma linha de $u$ até $b$ com peso igual ao custo de executá-la no lado $a$. Se $u$ fica com $a$, a linha até $b$ é cortada, e paga-se o custo de executar em $a$, como se queria. O outro caso é igual. As linhas entre partes continuam com o custo das travessias, na mesma unidade. O peso total do corte é execução mais comunicação, e o corte mínimo entre $a$ e $b$ é a divisão ótima. Uma parte presa a $a$ recebe uma linha de peso enorme até $a$, como o `10_000` do programa.
:::

::: exercicio 5. Nível de qualificação
Um artigo afirma: "migramos de um programa único para oito serviços, e a resposta mediana caiu 30%, logo serviços são mais rápidos". (a) Dê três explicações rivais. (b) Desenhe um experimento que as separe. (c) Diga que resultado faria você aceitar a conclusão.
:::
::: solucao
(a) Mais recursos: oito conjuntos de conexões, de memória e de threads no lugar de um, como no trabalho de Katole. Reescrita: o código novo corrigiu consultas ruins. Isolamento da disputa: uma operação lenta deixou de ocupar as threads das outras, o que um limite por operação faria no programa único.

(b) Compare quatro versões com o **mesmo código**: única com recursos originais; única com o total de recursos dos oito; única com limites separados por operação; oito serviços. Mesma carga, ordem sorteada, dezenas de repetições, com intervalos de confiança para a mediana e para a cauda. O mesmo código em lugares diferentes é o que o protótipo de Ghemawat e colegas permite [@ghemawat2023, p. 111-114].

(c) Os oito serviços teriam de vencer a segunda e a terceira versões, em mais de uma carga. Se só vencem a primeira, a causa são os recursos. E a conclusão continuaria restrita a aplicações parecidas, com chamadas do mesmo tamanho.
:::

## Roteiro de pesquisa pequeno e viável
**Pergunta.** Em aplicações abertas com vários serviços, quanto do corte atual está longe do corte de menor travessia?

**Método.** Escolha de cinco a dez aplicações de demonstração que registrem as chamadas entre serviços. Rode uma carga fixa, monte o grafo com contagem e bytes, marque as partes presas a um lado com a justificativa por escrito e calcule o corte mínimo. Compare com o corte existente.

**Dado.** Travessias e bytes por pedido, no desenho atual e no calculado.

**Ameaças.** Aplicações de demonstração são divididas para ensinar, e não para produzir, então exageram o problema. A escolha das partes presas é um julgamento: peça a duas pessoas e informe onde discordam.

**O que mudaria a conclusão desta aula.** Se os cortes existentes já estivessem perto do mínimo, o conselho de medir antes de dividir teria pouco efeito prático.

# lembrar
## O que está em debate
**A distância pode ser decidida depois?** O grupo de Ghemawat propõe escrever um programa único em componentes e deixar que o ambiente de execução escolha quais ficam juntos [@ghemawat2023, p. 111]. É, quase palavra por palavra, a visão que Waldo e colegas atacaram em 1994: escrever sem pensar em lugar e ajustar depois [@waldo1997, p. 50-51]. A proposta nova responde a uma parte da crítica, a das versões, porque troca tudo de uma vez. À outra parte, a da falha parcial, ela não responde, e o próprio artigo admite que os problemas fundamentais continuam com quem programa [@ghemawat2023, p. 115]. A leitura cruzada é desta aula. O teste para qualquer ferramenta do tipo é perguntar o que a função devolve quando o outro lado some.

**Quanto custa a travessia em escala.** No Google, a comunicação remota consumia 7,1% de todos os ciclos de processador medidos, com a compressão como maior parcela [@seemakhupt2023, p. 507]. Um estudo anterior da mesma empresa chegou a quase 30% ao somar um conjunto maior de tarefas de base [@kanev2015]. No balanço que os autores publicaram depois, esse conjunto inclui também alocação e cópia de memória, que existem em qualquer programa [@kanev2023, p. 1]. Os dois números não se contradizem, porque contam coisas diferentes. Antes de citar um "imposto", veja o que entrou nele.

::: aberto Voltar é tão barato quanto separar?
Freire, em tese na Universidade de Fortaleza, desviou chamadas internas para serviços sem quase alterar o código original, de modo que desse para ir e voltar, e testou em duas aplicações [@freire2021]. A revisão de Su, Li e Taibi achou poucos relatos de volta e pediu estudos comparativos [@su2023, p. 5]. **Pergunta aberta:** quanto do custo de voltar vem do código, e quanto vem dos dados que já se separaram? **Método possível:** acompanhar projetos que voltaram, contando semanas gastas em código, em dados e em operação. **Ameaça:** só aparecem os que conseguiram.
:::

## O que levar para a próxima revisão de desenho
- Que cláusula estamos dispostos a perder, e o que ela compra?
- Quanto trabalho cada travessia carrega? Compare com o tempo da própria travessia.
- Alguma rota nossa chama outra rota nossa?
- O que a resposta entrega é uma cópia ou o objeto do núcleo?
- Se o outro lado não responder, o que a pessoa vê?
