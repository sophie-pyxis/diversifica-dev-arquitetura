# ideia
## Três coisas que a palavra mistura
Quem diz "isto cheira mal" costuma juntar três afirmações diferentes em uma só. Separá-las é metade do trabalho de quem revisa código.

::: definicao Cheiro, indício e custo
Seja $c$ um trecho de código. Um **cheiro** é um predicado $S(c)$ sobre a forma do trecho: dá para decidir se vale olhando para ele, sem executar o programa. Um **problema de projeto** é uma propriedade $P(c)$ sobre as mudanças futuras: certas alterações prováveis sairão mais caras do que precisariam. Dizer que $S$ é um **indício** de $P$ é afirmar que $\Pr[P \mid S] > \Pr[P]$, e não que $S$ implica $P$.
:::

A definição é desta aula, mas a ideia por trás dela já está no texto curto em que Martin Fowler explica o termo. Ele insiste em dois pontos: o cheiro é, por definição, rápido de perceber, e nem sempre indica um problema, de modo que é preciso olhar mais fundo [@fowler2006].

Cada uma das três partes pede uma prova diferente. Para sustentar $S(c)$, você aponta a linha. Para sustentar que $S$ é indício de $P$, precisa de dados sobre muitos trechos. Para sustentar que *este* trecho tem o problema $P$, precisa saber quais mudanças vêm pela frente. A maior parte das discussões sem fim em revisão de código acontece porque alguém provou a primeira e acha que provou a terceira.

## Um catálogo sem régua
A lista mais conhecida vem do livro de refatoração de Fowler, com nomes como função longa, classe grande, lista longa de parâmetros e código duplicado. Duas décadas depois, Lacerda, Petrillo, Pimenta e Guéhéneuc reuniram os estudos secundários sobre o tema, em uma revisão de revisões feita entre a UFRGS e universidades do Canadá. Encontraram um conceito muito usado e mal delimitado: não há definição rigorosa nem acordo sobre como classificar os cheiros [@lacerda2020, p. 3], o mesmo problema aparece com nomes diferentes em estudos diferentes [@lacerda2020, p. 18], e não existe consenso sobre os limites numéricos que separam o que cheira do que não cheira [@lacerda2020, p. 21].

A consequência é prática. Quando duas ferramentas discordam sobre a sua "classe grande", talvez nenhuma esteja com defeito. Elas adotaram limites diferentes para uma palavra que nunca teve um limite.

## Quatro vizinhos que pedem outra resposta

| Nome | O que afirma | Prova que pede |
|---|---|---|
| Defeito | o resultado está errado | uma entrada e a saída esperada |
| Violação de regra | o time combinou outra coisa | a regra escrita |
| Antipadrão | uma solução recorrente que costuma dar errado | o contexto em que ela falha |
| Dívida técnica | há um custo que cresce com o tempo | o que se paga a cada mudança |

O cheiro é o mais fraco dos cinco, e isso é uma qualidade. Ele permite começar a conversa sem acusar ninguém de erro. A passagem de cheiro para dívida exige medir o que se paga, e disso cuida [aula:divida]. A pergunta sobre quantos arquivos uma mudança toca pertence a [aula:coesao], e a decisão de repetir ou extrair, a [aula:abstracao].

## De onde os cheiros vêm
A história mais contada é a da erosão: o código nasce limpo e se degrada um remendo por vez. Tufano e colegas testaram isso no histórico de 200 projetos abertos dos ecossistemas Android, Apache e Eclipse, com mais de meio milhão de commits minerados e 9.164 commits analisados à mão. O resultado contraria boa parte da história [@tufano2015, p. 1]. A maioria das ocorrências já está lá quando o arquivo é criado. Só alguns tipos, como a classe complexa, aparecem depois de várias mudanças [@tufano2015, p. 7]. Na mediana, o número de commits até o cheiro aparecer é zero [@tufano2015, p. 5].

O mesmo estudo procurou culpados. Quem introduz o cheiro quase nunca acabou de chegar ao projeto, e em mais da metade dos casos estava em um mês de carga alta. Os autores concluem que carga e pressão de prazo favorecem os cheiros [@tufano2015, p. 8, 10]. Aqui cabe uma ressalva. Carga alta, no estudo, é estar no quarto superior em número de commits do mês [@tufano2015, p. 5]. Quem faz mais commits introduz mais de tudo, inclusive cheiros, e os autores reconhecem isso [@tufano2015, p. 8]. Para culpar a pressa, seria preciso comparar cheiros *por commit*. O dado sobre novatos tem o mesmo limite: só contam os três primeiros commits de cada pessoa, que são uma fração pequena do total.

Um número costuma surpreender: entre 4% e 11% dos commits que introduziram cheiros eram refatorações [@tufano2015, p. 7]. Arrumar também suja.

Uma dissertação da UFMG chegou a um número parecido por outro caminho. Thanis Paiva acompanhou a evolução de dois sistemas e viu que os cheiros estavam presentes desde a criação da classe ou do método em 74,4% dos casos em um e em 87,5% no outro [@paiva2017]. São dois sistemas, escolhidos para estudo, e não uma amostra do mundo. A concordância entre os dois trabalhos, porém, muda o conselho: a revisão do arquivo *novo* rende mais do que a caça ao arquivo velho.

## Cada sinal encarece uma mudança diferente
Um cheiro só serve para decidir se você souber dizer *qual* mudança ele atrapalha. A tabela é uma leitura desta aula sobre os nomes mais comuns do catálogo.

| Sinal | Mudança que fica cara | Quando pode ficar como está |
|---|---|---|
| Lista longa de parâmetros | acrescentar mais um dado a quem chama | quem chama é uma ferramenta, e não uma pessoa |
| Condições encaixadas | incluir uma exceção à regra | a regra veio de uma norma que não muda |
| A mesma alteração em vários arquivos | qualquer mudança naquela regra | a regra está para ser aposentada |
| Um arquivo alterado por motivos diferentes | trabalhar em paralelo sem conflito | uma pessoa só cuida dele |
| Atributos públicos usados de longe | trocar a representação do dado | o dado é um formato público e estável |

A terceira coluna é a que costuma faltar em listas de cheiros. Ela transforma a lista em perguntas. Um cheiro pode também ser sinal de algo maior do que o trecho: a tese de Isela Macía Bertran, na PUC-Rio, trata justamente de separar as anomalias de código ligadas a problemas de arquitetura das que não são, e relata que os detectores olham o código sem considerar como ele se relaciona com a arquitetura [@macia2015].

# imagine
A afinadora acerta no essencial. Ela separa ouvir de mexer, escreve o que ouviu, e a anotação permite que outra pessoa confira.

A analogia engana em um ponto. O piano tem padrão. Existe uma frequência certa para cada tecla, e duas afinadoras com o mesmo aparelho chegam à mesma nota. O código não tem diapasão. Duas pessoas experientes olham a mesma função e discordam, e a parte "Linha a linha" mede o tamanho dessa discordância.

Ela também esconde o futuro. Uma corda desafinada incomoda no próximo concerto, qualquer que seja a música. Um trecho confuso só incomoda se alguém precisar mudá-lo. Para completar a imagem, dê à afinadora o programa da temporada: se o fá do meio não aparece em nenhuma peça, ele vai para o fim da lista.

# preveja
## O número certo para a pergunta errada
A previsão da aula pede dois números, e quase todo mundo acerta. O erro interessante vem depois: achar que os números medem dificuldade. Veja três funções que devolvem sempre o mesmo resultado, com três medidas.

A primeira é a **complexidade ciclomática**, proposta por Thomas McCabe em 1976, que conta os caminhos independentes de uma função [@mccabe1976, p. 308]. A segunda é a **complexidade cognitiva**, criada pela empresa SonarSource, que soma 1 a cada quebra no fluxo e mais 1 por nível de encaixe [@campbell2023, p. 5]. A terceira é a profundidade que você já conhece. O programa implementa uma versão reduzida das duas primeiras, suficiente para `if`, expressão condicional e operadores `and` e `or`.

```python rodar
import ast

codigo = """
def encaixada(a, b, c):
    if a:
        if b:
            if c: return 1
    return 0

def em_fila(a, b, c):
    if not a: return 0
    if not b: return 0
    if not c: return 0
    return 1

def em_uma(a, b, c):
    return 1 if a and b and c else 0
"""


def visitar(no, nivel, conta):
    for filho in ast.iter_child_nodes(no):
        if isinstance(filho, (ast.If, ast.IfExp)):
            conta["caminhos"] += 1
            conta["cognitiva"] += 1 + nivel
            conta["fundo"] = max(conta["fundo"], nivel + 1)
            visitar(filho, nivel + 1, conta)
        else:
            if isinstance(filho, ast.BoolOp):
                conta["caminhos"] += len(filho.values) - 1
                conta["cognitiva"] += 1
            visitar(filho, nivel, conta)


for f in ast.parse(codigo).body:
    conta = {"caminhos": 1, "cognitiva": 0, "fundo": 0}
    visitar(f, 0, conta)
    print(f"{f.name:10}", conta)
```

Para a contagem de caminhos, as três funções são iguais: 4. Para a contagem cognitiva, a encaixada custa 6, a fila de retornos custa 3 e a versão em uma linha custa 2. Nenhuma das medidas está errada. A primeira responde "quantos testes preciso para passar por todos os caminhos independentes?". A segunda tenta responder "quanto uma pessoa precisa segurar na cabeça?".

```svg alt="Dois desenhos lado a lado. À esquerda três caixas de if, cada uma mais para dentro, valendo mais 1, mais 2 e mais 3. À direita três caixas alinhadas, valendo mais 1 cada" legenda="As duas formas têm os mesmos quatro caminhos. A medida cognitiva cobra mais por nível de encaixe, e por isso separa 6 de 3."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Encaixada</text><text x="218" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Em fila</text><rect x="20" y="42" width="150" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="64" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="64" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+1</text><rect x="218" y="42" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="64" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="64" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><rect x="46" y="86" width="124" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="56" y="108" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="108" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+2</text><rect x="218" y="86" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="108" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="108" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><rect x="72" y="130" width="98" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="82" y="152" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="152" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+3</text><rect x="218" y="130" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="152" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="152" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><text x="20" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">caminhos: 4</text><text x="218" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">caminhos: 4</text><text x="20" y="226" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">cognitiva: 6</text><text x="218" y="226" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">cognitiva: 3</text></svg>
```

## O que se sabe sobre a segunda pergunta
Muñoz Barón, Wyrich e Wagner foram verificar se a complexidade cognitiva mede mesmo a compreensão. Juntaram dados de dez estudos anteriores, com cerca de 24 mil avaliações de 427 trechos, e combinaram as correlações [@munoz2020, p. 1]. Com o **tempo** que as pessoas levam para entender, a correlação média foi de 0,54. Com a **nota** que elas dão à clareza do código, foi de −0,29: mais complexidade, nota pior. Com o **acerto** nas perguntas sobre o código, a média foi de −0,13, com um intervalo que inclui o zero e um estudo em que o sinal se inverte. A única fonte de medida fisiológica tinha 12 trechos e deu zero [@munoz2020, p. 7-8].

Leia o conjunto com cuidado. Um código pode demorar mais para ser lido e ainda assim ser entendido corretamente. A métrica acompanha a demora e a sensação. Os autores sugerem uma explicação: diante do trecho difícil, a pessoa gasta mais tempo e compensa [@munoz2020, p. 9].

Há um limite que passa despercebido. Em nove dos dez conjuntos de dados, o trecho mais complexo tinha nota 16 ou menos, e as medianas ficavam entre 1 e 4. Sete conjuntos usaram estudantes, sozinhos ou misturados com profissionais [@munoz2020, p. 6]. A frase "acima de 15 fica incompreensível", comum em configurações de ferramenta, fala de uma região em que esses estudos quase não têm dados.

Há outro aviso contra a intuição. Em um experimento com 222 profissionais, Ajami, Woodbridge e Feitelson compararam trechos de função parecida e estrutura diferente. Laços `for` foram significativamente mais difíceis do que `if`, e só algumas negações dificultaram a leitura [@ajami2018]. Uma régua que soma 1 para todo desvio trata como iguais coisas que as pessoas não leem do mesmo jeito.

# rodar
## O arquivo grande engana qualquer régua
Suponha que alguém meça mil arquivos e mostre: "os que cheiram têm o dobro da chance de ter defeito". Parece prova. Antes de aceitar, pergunte pelo tamanho. Um arquivo grande tem mais lugares para um defeito morar e mais lugares para uma ferramenta achar um cheiro. O tamanho sozinho pode fabricar a relação.

O programa cria dois mundos com 40 mil arquivos inventados. Nos dois, o cheiro é mais provável em arquivo grande, e o defeito chega a uma taxa proporcional às linhas. No primeiro mundo, o cheiro não faz mal nenhum. No segundo, ele dobra a taxa de defeitos. Para cada mundo saem dois números. A **razão de chances** divide a chance de defeito entre os que cheiram pela chance entre os que não cheiram, e 1 quer dizer "tanto faz". A segunda versão compara apenas arquivos da mesma faixa de tamanho e junta as faixas, pelo método de Mantel e Haenszel.

```python rodar
import math
import random


def odds(tabela):
    a, b, c, d = tabela
    return (a * d) / (b * c)


def por_faixa(arquivos, faixas=10):
    ordem = sorted(arquivos)
    passo = len(ordem) // faixas
    cima = baixo = 0
    for i in range(faixas):
        a, b, c, d = contar(ordem[i * passo : (i + 1) * passo])
        total = a + b + c + d
        cima += a * d / total
        baixo += b * c / total
    return cima / baixo


def contar(arquivos):
    a = sum(s and d for _, s, d in arquivos)
    b = sum(s and not d for _, s, d in arquivos)
    c = sum(d and not s for _, s, d in arquivos)
    return a, b, c, len(arquivos) - a - b - c


def simular(efeito):
    sorteio = random.Random(13)
    arquivos = []
    for _ in range(40_000):
        linhas = math.exp(sorteio.gauss(5, 1))
        cheiro = sorteio.random() < linhas / (linhas + 600)
        taxa = linhas / 1000 * (efeito if cheiro else 1)
        defeito = sorteio.random() < 1 - math.exp(-taxa)
        arquivos.append((linhas, cheiro, defeito))
    return odds(contar(arquivos)), por_faixa(arquivos)


for efeito in [1, 2]:
    bruta, ajustada = simular(efeito)
    print(
        f"cheiro multiplica a taxa por {efeito}: "
        f"bruta {bruta:.2f}, por faixa de tamanho {ajustada:.2f}"
    )
```

No mundo em que o cheiro é inocente, a conta ingênua o condena com 2,27. Comparando iguais com iguais, sobra 1,02, que é ruído. No segundo mundo, a conta por faixa acusa um efeito de verdade. Ela não devolve exatamente 2 porque razão de chances e razão de taxas são coisas diferentes, e a primeira exagera a segunda quando o defeito é comum.

```svg alt="Quatro barras. No mundo do cheiro inocente, a conta ingênua dá 2,27 e a conta por tamanho dá 1,02. No mundo do cheiro culpado, 4,80 e 2,50" legenda="Compare cada par de barras com a linha tracejada. À esquerda, só a conta ingênua acusa. À direita, a acusação sobrevive depois de comparar arquivos do mesmo tamanho."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M54 168H388" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="70" y="127.4" width="50" height="72.6" fill="#fb8b8b" fill-opacity=".8"/><text x="95" y="119" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">2,27</text><rect x="132" y="167.4" width="50" height="32.6" fill="#34d399" fill-opacity=".8"/><text x="157" y="159" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1,02</text><text x="126" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">cheiro inocente</text><rect x="240" y="46.4" width="50" height="153.6" fill="#fb8b8b" fill-opacity=".8"/><text x="265" y="38" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">4,80</text><rect x="302" y="120.0" width="50" height="80.0" fill="#34d399" fill-opacity=".8"/><text x="327" y="112" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">2,50</text><text x="296" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">cheiro culpado</text><path d="M54 30V200H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="66" y="26" width="12" height="12" fill="#fb8b8b"/><text x="84" y="37" font-size="15" fill="#e6edf3" text-anchor="start">conta ingênua</text><rect x="66" y="48" width="12" height="12" fill="#34d399"/><text x="84" y="59" font-size="15" fill="#e6edf3" text-anchor="start">só tamanhos iguais</text><path d="M62 75H80" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="84" y="80" font-size="15" fill="#a9b7c6" text-anchor="start">1 = tanto faz</text><text x="222" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">razão de chances de ter defeito</text></svg>
```

## A disputa real tem o mesmo formato
O experimento acima não é uma caricatura. Em 1999, El Emam, Benlarbi e Goel mostraram isso em um sistema de telecomunicações em C++: antes de controlar o tamanho das classes, as métricas orientadas a objetos pareciam prever defeitos, como nos estudos anteriores. Depois do controle, nenhuma das métricas analisadas continuou associada a eles [@elemam1999, p. 1].

Khomh e colegas chegaram a outra conclusão com 13 antipadrões em 54 versões de quatro sistemas Java. As classes envolvidas mudavam mais e tinham mais correções de defeito, e o tamanho sozinho não explicava a diferença [@khomh2011, p. 1]. Nas tabelas, porém, os tipos variam muito: alguns se associam a defeitos em todas as versões do Eclipse e em nenhuma do ArgoUML.

Lenarduzzi, Saarimäki e Taibi olharam 33 projetos Java da Apache com as regras da ferramenta SonarQube. As classes limpas mudavam um pouco menos do que as sujas, com diferença pequena, e em defeitos não houve diferença entre os dois grupos [@lenarduzzi2020, p. 1].

| Estudo | O que comparou | Tamanho controlado? | Resultado |
|---|---|---|---|
| El Emam e outros, 1999 | métricas de classe e falhas em campo | sim | a associação desaparece |
| Khomh e outros, 2011 | 13 antipadrões, 4 sistemas | sim, em análise separada | a associação permanece, e varia por tipo |
| Lenarduzzi e outros, 2020 | 173 regras, 33 projetos | mudanças por linha | diferença pequena em mudança, nenhuma em defeito |

Quem tem razão? Cada um dentro do que mediu. O primeiro estudou métricas contínuas em um sistema. O segundo, combinações de sintomas detectadas por regras. O terceiro, uma lista enorme de regras de ferramenta, muitas de estilo. "Cheiro" significa três coisas nesses três trabalhos. A leitura que os concilia, e que é desta aula, é modesta: alguns sinais carregam informação além do tamanho, a maioria carrega pouca, e uma lista longa de avisos dilui os que importam.

## Medir o tempo das pessoas, e não o dos arquivos
Defeito é um sinal indireto. Sjøberg, Yamashita, Anda, Mockus e Dybå foram direto ao custo. Contrataram seis profissionais por três a quatro semanas. Cada pessoa fez as mesmas três tarefas em dois de quatro sistemas Java com a mesma função e desenhos diferentes, e um programa no editor registrou o tempo gasto em cada um dos 298 arquivos modificados [@sjoberg2013, p. 4]. Nenhum dos 12 cheiros ficou associado a mais esforço depois de ajustar por tamanho do arquivo e número de mudanças [@sjoberg2013, p. 1]. 

A tabela de resultados mostra o engano do tamanho acontecendo em câmera lenta. Acompanhe a inveja de dados, quando um método usa mais os dados de outra classe do que os da sua. Os números são os coeficientes dela conforme o modelo ganha controles [@sjoberg2013, p. 7]:

| O que o modelo já desconta | Efeito da inveja de dados | Variação explicada pelo modelo |
|---|---|---|
| pessoa, sistema e rodada | 0,72, muito significativo | 36% |
| e também o tamanho do arquivo | 0,37, significativo | 42% |
| e também o número de mudanças | 0,02, nenhum | 58% |

Sem os 12 cheiros, o último modelo continua em 58%. O tamanho, sozinho, explica 38%: mais do que os 12 cheiros juntos [@sjoberg2013, p. 8].

Antes de concluir "então divida os arquivos grandes", veja o contraexemplo do mesmo artigo. O sistema C tinha quase o mesmo total de linhas do sistema D, em metade dos arquivos, e foi o que exigiu menos horas [@sjoberg2013, p. 10]. Arquivo grande custa mais do que arquivo pequeno, e dividir não elimina o custo: espalha.

O resultado é forte e tem limites que os próprios autores listam: seis pessoas, de habilidade parecida, e poucas rodadas de manutenção, quando o efeito de um desenho ruim talvez só apareça depois de muitas [@sjoberg2013, p. 11].

Três anos depois, uma equipe que incluía Yamashita voltou *aos mesmos dados* e trocou a pergunta. Em vez do tempo total, separou ler, editar, procurar e navegar. Aí os cheiros apareceram: a inveja de dados afetou a procura, e grupos de parâmetros que andam sempre juntos afetaram a edição [@soh2016, p. 1]. Na procura, o efeito resistiu até ao desconto do tamanho e das mudanças. Na edição, os cheiros explicavam 26% da variação e o tamanho sozinho, 11%, mas quase tudo sumiu quando o número de mudanças entrou na conta [@soh2016, p. 7-8].

O ponto em disputa é essa última variável. Sjøberg a inclui como sinal da qualidade do trabalho feito [@sjoberg2013, p. 5]. Soh lembra que ela só é conhecida *depois* da manutenção, enquanto o cheiro pode ser visto antes [@soh2016, p. 7]. Há uma razão mais forte, que é leitura desta aula. Se um código confuso obriga a pessoa a mexer nele várias vezes, o número de mudanças é parte do *caminho* pelo qual o cheiro custa caro. Descontá-lo apaga o efeito que se queria medir. Se, ao contrário, as mudanças dependem só da tarefa, descontá-lo é o correto. Os dados não decidem entre as duas histórias, e é por isso que dois estudos sérios, com os mesmos números, dão conselhos diferentes.

## Quando o conserto se paga
O desafio da aula ordena arquivos pelo produto de linhas e mudanças. Para decidir se vale mexer em *um* deles, falta uma conta. Sejam $C$ o custo do conserto em horas, $r$ a chance de ele introduzir um defeito, $D$ o custo desse defeito e $e$ a economia em cada mudança futura. O conserto se paga depois de $n$ mudanças quando

$$ n \cdot e > C + r \cdot D $$

```python rodar
import math


def mudancas_para_pagar(conserto, risco, prejuizo, economia):
    return math.ceil((conserto + risco * prejuizo) / economia)


for nome, dados in {
    "relatorio (1 por ano)": (16, 0.05, 40, 1.5),
    "pedido (22 por ano)": (8, 0.05, 40, 1.5),
}.items():
    print(nome, "paga depois de", mudancas_para_pagar(*dados), "mudanças")
```

Os números são inventados. O `relatorio` muda uma vez por ano e precisa de 12 mudanças: doze anos. O `pedido` muda 22 vezes por ano e precisa de 7: cerca de quatro meses. O mesmo sinal, com a mesma gravidade, pede decisões opostas. Repare no termo $r \cdot D$, que quase nunca entra na conversa. Ele é o motivo de [aula:seguranca] vir logo depois desta aula: a rede de testes não muda a economia, ela derruba $r$.

# linhas
## Por que contar desvios conta caminhos
A linha 13 da aula soma 1 para cada `if`. A complexidade de McCabe também acaba em uma soma assim, mas nasce de um grafo: cada comando é um ponto, cada passagem possível de um para outro é uma seta. Para uma função com $n$ pontos e $e$ setas, a medida é $V = e - n + 2$ [@mccabe1976, p. 308]. Vale a pena ver como a contagem de setas vira contagem de desvios.

::: lema Contar decisões é suficiente
Em uma função com um só começo e um só fim, em que toda decisão tem duas saídas, $V = d + 1$, sendo $d$ o número de decisões.
:::

::: demonstracao
Conte as setas pelo ponto de onde saem. O fim não tem saída. Cada uma das $d$ decisões tem duas. Cada um dos $n - d - 1$ pontos restantes tem uma. Então $e = 2d + (n - d - 1) = n + d - 1$. Substituindo, $V = (n + d - 1) - n + 2 = d + 1$.
:::

Duas consequências. A medida não enxerga o encaixe, porque a posição das decisões sumiu da conta: foi isso que você viu nas três funções da parte anterior. E ela não enxerga o tamanho, já que um comando a mais acrescenta um ponto e uma seta. O próprio McCabe destaca essa independência [@mccabe1976, p. 308].

O limite de 10, repetido em ferramentas até hoje, também vem dali. O autor o apresenta como um valor que pareceu razoável no trabalho dele, sem nada de mágico [@mccabe1976, p. 314]. Quem o transforma em regra que bloqueia a entrega está usando um chute honesto de 1976 como se fosse uma medição.

Já o encaixe tem fórmula própria. Com $k$ desvios um dentro do outro, a complexidade cognitiva soma $1 + 2 + \dots + k = k(k+1)/2$. Com $k$ desvios em fila, soma $k$. Para três, 6 contra 3. Para seis, 21 contra 6. O crescimento quadrático é uma *decisão de quem desenhou a métrica*, e não um fato medido sobre a memória das pessoas.

## Duas pessoas olham o mesmo código
A frase "o que cheira para mim, cheira para todo mundo" pode ser testada. Mäntylä e Lassenius pediram a pessoas de uma empresa finlandesa que avaliassem os cheiros de módulos que conheciam. As avaliações entraram em conflito, parte da variação se explicava pelo perfil de quem avaliava, e as notas humanas não coincidiram por inteiro com as métricas automáticas [@mantyla2006].

Palomba e colegas mostraram trechos com e sem cheiro a 34 pessoas: 15 estudantes de mestrado, 9 profissionais de fora e 10 que tinham escrito os sistemas [@palomba2014, p. 1]. Classe complexa, classe que sabe demais, método longo e código espaguete foram reconhecidos e considerados graves [@palomba2014, p. 6]. Atributo público, classe que só repassa chamadas e lista longa de parâmetros, em geral, não foram vistos como problema. No caso dos parâmetros, quem escreveu o sistema sabia por que eram tantos e não se incomodava [@palomba2014, p. 6].

Vale parar aqui, porque a lista longa de parâmetros é o primeiro sinal desta aula. O estudo não diz que ela é inofensiva. Diz que quem está dentro deixou de senti-la. O sinal continua caro para quem chega, e por isso a frase da aula, "quem chama precisa decorar a ordem", ajuda mais do que "são parâmetros demais".

A inveja de dados foi sentida por quase todos os estudantes, que não sabiam dizer o que era, e bem identificada por 70% de quem conhecia o sistema [@palomba2014, p. 7]. Já a classe abstrata sem uso incomodou os estudantes e nenhum autor, que sabia para que ela estava reservada [@palomba2014, p. 7]. O contexto muda o diagnóstico nas duas direções. Foi mostrado um exemplo de cada cheiro por sistema, uma base pequena.

Quem mede concordância precisa descontar a sorte. Se quase nada cheira, duas pessoas que respondem "não" para tudo concordam quase sempre. O **kappa** de Cohen faz esse desconto:

$$ \kappa = \frac{p_o - p_a}{1 - p_a} $$

em que $p_o$ é a concordância observada e $p_a$ a que o acaso produziria com as mesmas proporções de "sim" e "não".

```python rodar
def kappa(so_sim, so_a, so_b, so_nao):
    total = so_sim + so_a + so_b + so_nao
    iguais = (so_sim + so_nao) / total
    a, b = (so_sim + so_a) / total, (so_sim + so_b) / total
    acaso = a * b + (1 - a) * (1 - b)
    return iguais, acaso, (iguais - acaso) / (1 - acaso)


for nome, caso in {
    "cheiro raro": (2, 5, 5, 988),
    "cheiro comum": (400, 5, 5, 590),
}.items():
    iguais, acaso, k = kappa(*caso)
    print(f"{nome}: concordam em {iguais:.1%}, acaso {acaso:.1%}, kappa {k:.2f}")
```

A concordância bruta é a mesma nos dois casos: 99%. No primeiro, o kappa cai para 0,28, porque quase toda a coincidência está nos arquivos que ninguém marcou. Desconfie de qualquer relatório de ferramenta que mostre só a porcentagem de concordância. Foi por isso que a dissertação de Paiva, ao comparar quatro detectores em sete projetos, calculou a porcentagem, a versão corrigida pelo acaso, e em separado a concordância sobre presença e sobre ausência. A média passou de 90% na porcentagem, no valor corrigido e na ausência. Na concordância sobre a *presença* do cheiro, os valores foram mais baixos [@paiva2017]. As ferramentas concordam sobre o que está limpo. O motivo da divergência aparece nos limites: para o mesmo cheiro, uma delas exige acesso a mais de dois dados de fora, outra a mais de cinco [@paiva2017].

## Um sinal que nenhuma função mostra sozinha
O programa da aula olha uma função por vez. Alguns cheiros só aparecem quando se comparam várias. Um deles é o grupo de parâmetros que viaja junto. O detector abaixo conta quantas funções recebem cada trio de nomes.

```python rodar
import ast
from collections import Counter
from itertools import combinations

codigo = """
def reservar(sala, dia, inicio, fim, nome): ...
def cancelar(sala, dia, inicio, fim): ...
def conflito(agenda, dia, inicio, fim): ...
def avisar(nome, texto): ...
def multa(dia, inicio, fim, motivo): ...
"""

conta = Counter()
for funcao in ast.parse(codigo).body:
    nomes = sorted(a.arg for a in funcao.args.args)
    conta.update(combinations(nomes, 3))
for grupo, vezes in conta.most_common(2):
    print(vezes, "funções com", ", ".join(grupo))
```

Nenhuma das quatro funções tem uma assinatura absurda. Juntas, elas dizem que `dia`, `inicio` e `fim` são uma coisa só, um horário, que ainda não ganhou nome. O custo é concreto: aceitar reservas que passam da meia-noite exigiria mexer nas quatro. Foi esse tipo de sinal que o estudo de Soh e colegas associou ao esforço de *editar* [@soh2016, p. 1].

O detector tem um ponto cego visível. Ele compara nomes, e não significados. Se uma função chamar de `comeco` o que as outras chamam de `inicio`, ela some da conta. Todo detector é uma hipótese sobre a forma do problema, e erra onde a hipótese falha.

## Por que um detector bom dá tanto alarme falso
Considere uma ferramenta que acha 95% dos cheiros reais e só erra em 5% dos arquivos limpos. Parece excelente.

::: teorema Precisão depende da raridade
Seja $\pi$ a proporção de arquivos com o cheiro, $s$ a fração deles que o detector acha e $f$ a fração dos limpos que ele acusa por engano, com $f > 0$. A proporção de avisos corretos é
$$ \text{precisão} = \frac{\pi s}{\pi s + (1 - \pi) f} $$
e tende a zero quando $\pi$ tende a zero, por melhores que sejam $s$ e $f$.
:::

::: demonstracao
Entre $N$ arquivos, $\pi N$ têm o cheiro e o detector acusa $\pi s N$ deles. Os limpos são $(1 - \pi) N$ e geram $(1 - \pi) f N$ acusações. A precisão é a primeira parcela sobre a soma das duas, e $N$ se cancela. Quando $\pi \to 0$, o numerador vai a zero e o denominador vai a $f > 0$.
:::

```python rodar
def precisao(prevalencia, acha, alarme_falso):
    certos = prevalencia * acha
    falsos = (1 - prevalencia) * alarme_falso
    return certos / (certos + falsos)


for prevalencia in [1 / 3, 1 / 6, 0.05, 0.01]:
    p = precisao(prevalencia, acha=0.95, alarme_falso=0.05)
    print(f"um cheiro real a cada {1 / prevalencia:4.0f} arquivos: {p:.0%} dos avisos estão certos")
```

```svg alt="Cem quadradinhos. Um verde com sinal de certo, cinco vermelhos com xis e o restante cinza" legenda="Cada quadrado é um arquivo. O detector acusa 5% dos limpos, e os limpos são 99. Os alarmes falsos vencem pela quantidade."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">100 arquivos, 1 com o cheiro</text><rect x="20" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="44" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M130 47l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="146" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="66" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M76 69l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="92" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="88" width="13" height="16" rx="2" fill="#34d399"/><path d="M148 96l4 4l6 -8" fill="none" stroke="#0f1419" stroke-width="2.5"/><rect x="164" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="88" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M346 91l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="362" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="110" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M238 113l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="254" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="132" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M220 135l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="236" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="172" width="14" height="16" fill="#34d399"/><text x="44" y="186" font-size="15" fill="#34d399" text-anchor="start">1 aviso certo</text><rect x="20" y="198" width="14" height="16" fill="#fb8b8b"/><text x="44" y="212" font-size="15" fill="#fb8b8b" text-anchor="start">5 avisos errados</text><text x="20" y="242" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Quem lê os avisos erra 5 em cada 6</text></svg>
```

O teorema explica um tropeço da pesquisa. Um trabalho anterior tinha treinado modelos de aprendizado de máquina com um conjunto em que um terço dos exemplos cheirava, e o desempenho pareceu quase perfeito. Di Nucci e colegas refizeram o estudo com uma mistura mais próxima da realidade, com vários tipos de cheiro e um sexto de exemplos positivos. A medida que combina precisão e cobertura caiu até 90% [@dinucci2018, p. 2, 4, 7]. Eles lembram que, em sistemas reais, um dos cheiros mais estudados aparece em menos de 1% das classes [@dinucci2018, p. 4].

Use a conta ao avaliar qualquer verificador, inclusive um modelo de linguagem que comenta revisões. Pergunte pela precisão *no seu repositório*, com a raridade do seu repositório. O número do anúncio foi medido em outra mistura.

# quebre
## A negação tem vários enganos, e um deles se esconde
A versão nova da aula trocou o conectivo ao negar três condições. A regra certa leva o nome de De Morgan: a negação de "A e B" é "não A ou não B". A demonstração cabe em uma frase. "A e B" só falha quando ao menos uma das duas falha, e é isso que "não A ou não B" diz. Com três condições, aplique duas vezes.

Há outros jeitos de errar a mesma negação. O programa compara quatro tentativas com a regra certa nas oito combinações.

```python rodar
from itertools import product


def certa(socia, pesado, longe):
    return not (socia and not pesado and not longe)


tentativas = {
    "trocou o conectivo": lambda s, p, l: not s and p and l,
    "esqueceu a distância": lambda s, p, l: not s or p,
    "esqueceu um não": lambda s, p, l: s or p or l,
    "negou tudo certo": lambda s, p, l: not s or p or l,
}
casos = list(product([True, False], repeat=3))
for nome, tenta in tentativas.items():
    difere = sum(certa(*c) != tenta(*c) for c in casos)
    print(f"{nome:21} difere em {difere} de {len(casos)}")
```

O engano da aula difere em seis das oito, e um teste qualquer teria boa chance de achá-lo. Esquecer a distância difere em *uma*. Quem experimentar três ou quatro casos à mão tem grande chance de não passar por ela. O engano escandaloso é o menos perigoso, porque aparece. Este é o argumento para comparar todas as combinações quando elas são poucas.

## Quantos casos bastaram, e por quê
O conserto da aula comparou oito combinações e deu o caso por encerrado. O peso, porém, pode ser qualquer número. Por que testar só 2 e 5 foi suficiente? A resposta é um argumento que você pode reutilizar.

::: teorema Comparar por células
Sejam $f$ e $g$ duas funções que só usam a entrada por meio das mesmas $k$ perguntas de sim ou não. Se elas concordam em um exemplo de cada combinação possível de respostas, concordam em todas as entradas.
:::

::: demonstracao
Tome uma entrada $x$ qualquer e seja $x'$ o exemplo escolhido com as mesmas respostas. Como $f$ só depende das respostas, $f(x) = f(x')$. Pelo mesmo motivo, $g(x') = g(x)$. Como $f(x') = g(x')$, segue que $f(x) = g(x)$.
:::

Nas duas versões do frete, as perguntas são três: é sócia, o peso passa de 2, é longe. São $2^3 = 8$ células, e cada par de testes tinha um peso de cada lado. A força do teorema está na hipótese "as mesmas perguntas", e é nela que o erro costuma entrar. Troque `<=` por `<` em uma das versões. Agora uma pergunta "o peso passa de 2?" e a outra pergunta "o peso chega a 2?". São perguntas diferentes, e o exemplo precisa separar as duas.

```python rodar
from itertools import product


def frete(socia, peso, longe):
    if socia:
        if peso <= 2:
            if not longe:
                return 0
    return 15


def frete_novo(socia, peso, longe):
    return 0 if socia and peso < 2 and not longe else 15


def compara(pesos):
    casos = product([True, False], pesos, [True, False])
    return [c for c in casos if frete(*c) != frete_novo(*c)]


print("pesos 1 e 5:", compara([1, 5]))
print("pesos 1, 2 e 3:", compara([1, 2, 3]))
```

Com pesos 1 e 5, as versões parecem iguais. O peso 2, exatamente no limite, denuncia a troca. A aula acertou ao escolher 2, e não por sorte: ele é o limite escrito no código. A escolha de entradas nos limites é o assunto de [aula:seguranca].

## Quinze vezes mais defeitos, com uma ressalva
O número mais citado a favor de código limpo hoje vem de um estudo de Adam Tornhill e Markus Borg com 39 bases de código privadas e 30.737 arquivos. Os arquivos com a pior nota tinham 15 vezes mais defeitos do que os saudáveis, e resolver um item neles levava em média 124% mais tempo de desenvolvimento [@tornhill2022, p. 1].

O tamanho da amostra impressiona, e são sistemas comerciais, coisa rara nessa literatura. Agora leia a tabela com a parte anterior em mente. As médias são 0,25 e 3,70 defeitos **por arquivo** [@tornhill2022, p. 6]. Não há divisão por linhas. Os autores mostram que a nota deles se relaciona com o tempo de resolução bem mais do que a contagem de linhas ($-0{,}58$ contra $0{,}13$) [@tornhill2022, p. 2-3], o que enfraquece a explicação pelo tamanho para o *tempo*. Para os *defeitos*, a tabela sozinha não a afasta. Em 2024, parte da mesma equipe voltou aos dados e escreveu a ressalva com todas as letras: o tamanho do arquivo não foi controlado, e controlá-lo explicaria melhor a variação [@borg2024, p. 8].

Há mais três cuidados, todos registrados pelos autores. Os arquivos com a pior nota eram 350, ou 1,14% do total [@tornhill2022, p. 5]. A direção da causa fica em aberto: defeitos repetidos também estragam o código [@tornhill2022, p. 8]. E, quando uma entrega toca vários arquivos, todos recebem o mesmo tempo [@tornhill2022, p. 8]. Um dos autores também trabalha na empresa que vende a ferramenta que dá a nota. Isso não invalida nada, e deve ser dito a quem vai decidir com base no número.

O estudo de 2024 acrescenta uma forma. A relação entre nota e defeitos não é uma reta: cai no começo da escala, fica plana no meio e volta a cair no alto [@borg2024, p. 6]. Se isso se confirmar em outros dados, melhorar um arquivo de péssimo para mediano e de mediano para bom tem retornos diferentes, e a média geral de um sistema diz pouco.

A forma honesta de usar o estudo em uma reunião é esta: "em 39 sistemas, os arquivos com pior nota concentraram mais defeitos e mais atraso; parte disso pode ser tamanho; vamos ver se vale para os nossos".

## O arquivo da lista tem alguém sentado ao lado
Quase todo cheiro tem autoria, e muitas vezes a pessoa ainda está no time. A medida pode estar certa e a conversa, perdida. O estúdio de animação desta cena não existe, e os números foram inventados.

Jacira acaba de virar referência técnica do estúdio. Na segunda semana, ela põe na parede da sala virtual um painel com os dez piores arquivos. Em primeiro lugar, `montagem.py`: 640 linhas e 26 mudanças no ano. Ao lado, uma coluna que a ferramenta preenche sozinha, "quem mais alterou": Crispim.

Crispim escreveu quase tudo aquilo em cinco anos. Ele não comenta o painel. Nas três semanas seguintes, recusa duas mudanças em `montagem.py`, sempre com motivos técnicos. Jacira abre uma terceira, que apaga 210 linhas "sem uso". Ele responde: "isso é usado".

### O que cada um leu no painel
Para Jacira, a lista era um mapa, e ela seguiu o que esta aula ensina: linhas vezes mudanças. Ela queria mostrar serviço com número, e não com opinião.

Para Crispim, era a primeira vez em cinco anos que o nome dele aparecia em uma parede. Das 26 mudanças, 19 foram pedidos de clientes com prazo no mesmo dia. O arquivo é feio porque ele disse sim. E ele sabe algo sobre as 210 linhas: 60 delas tratam quadros que um cliente entrega fora de ordem, duas vezes por ano.

### Acrescentar entra, tirar dói
Markus Baer e Graham Brown fizeram dois experimentos sobre o que acontece quando alguém sente que uma ideia é sua. A pessoa não se fecha a toda sugestão. Ela **aceita as que ampliam** o que é dela e **recusa as que diminuem**. No segundo estudo, o caminho passava por uma sensação de perda, seguida de mal-estar [@baer2012]. Lemos o resumo. Eram ideias em laboratório, e a passagem para código é inferência desta aula.

O estudo é desconfortável para quem conserta cheiros, porque a maior parte dos bons consertos **tira**: linhas, desvios, parâmetros. Ele também traz uma tentação, que é embrulhar o corte como acréscimo. Não faça isso. Crispim descobriria no primeiro `git diff`, e a próxima conversa custaria o dobro. O uso honesto é outro: saber que o corte será sentido como perda, dizer que é um corte e dar tempo para ele mostrar o que se perderia.

E a recusa pode estar certa. A pesquisa que esta aula já citou viu autores que sabiam por que uma lista de parâmetros era longa, e viu gente de dentro que deixou de sentir o peso. As duas coisas moram na mesma pessoa.

### Três caminhos
| Caminho | Ganha | Perde |
|---|---|---|
| Jacira reescreve sozinha | uma semana, e um arquivo limpo | as 60 linhas que ninguém explicou, e Crispim |
| Deixar como está | paz | a próxima mudança continua levando três dias |
| Os dois, começando pela próxima mudança real | o motivo de cada desvio, por escrito | quatro semanas, e um arquivo que ainda não fica bonito |

Eles fazem o terceiro. O ponto de partida é um pedido que já chegou, um formato novo de arquivo de som. Crispim diz em voz alta o que cada bloco faz. Das 210 linhas, 150 saem, e as 60 ganham nome e teste. Foi mais lento do que Jacira tinha prometido ao diretor, e ela precisou dizer isso a ele. Crispim abriu mão de ser o único que entende o arquivo. Em troca, deixou de ser chamado no mesmo dia por qualquer cliente, e isso foi combinado, não suposto.

O painel também muda. Sai a coluna de nomes. Entra outra: "o que fica mais barato se melhorar".

::: exercicio Conserte o painel em público
O painel com nomes ficou três semanas no ar. Escreva a mensagem de Jacira ao time, em até seis frases.
:::
::: solucao
Uma versão: "Tirei do painel a coluna 'quem mais alterou'. Ela dizia quem trabalhou no arquivo, e eu deixei parecer que dizia quem estragou. A escolha foi minha, e já falei com as pessoas que apareciam ali. A lista continua, porque precisamos decidir por onde começar: ela multiplica linhas por mudanças, e isso não mede qualidade. Em `montagem.py`, 19 das 26 mudanças foram pedidos para o mesmo dia, e essa parte é assunto nosso com o atendimento, não do arquivo. Quem conhece um motivo que a conta não vê, escreva ao lado da linha."

**Correção, de 0 a 5.** Diz o que estava errado sem "se alguém se ofendeu" (1). Assume a escolha, em vez de culpar a ferramenta (1). Mantém o que era útil e explica o que o número mede (1). Traz a causa que está fora do código (1). Falou antes com quem foi exposto, e não o expõe de novo (1). Uma mensagem que elogia Crispim por nome para compensar tira um ponto: ele não pediu para voltar à parede.
:::

**Um degrau acima.** Uma principal separa duas listas: a dos arquivos que custam caro, que é pública, e a dos motivos, que se colhe conversando. O diretor do estúdio tinha pedido "um retrato da qualidade" para mostrar aos sócios em quinze dias. Um retrato rápido só podia sair de uma ferramenta, com nomes. E foi ele quem vendeu, 19 vezes, a entrega no mesmo dia. O arquivo no topo da lista é, em boa parte, o registro das promessas dele.

## Quatro jeitos de estragar um bom sinal
**Transformar o sinal em meta.** Se a regra diz "no máximo três parâmetros", aparece um objeto chamado `opcoes` com onze campos. O número melhora e quem chama continua precisando decorar tudo.

**Partir o que era inteiro.** Uma função de quarenta linhas que se lê de cima a baixo pode virar oito de cinco linhas, todas chamadas uma única vez, com nomes que obrigam a pular pela tela. A profundidade cai, e o caminho da leitura fica mais longo.

**Somar cheiros para comparar sistemas.** Yamashita e Counsell tentaram usar o total de cheiros para avaliar quatro sistemas inteiros. O total acompanhava o tamanho, e a comparação entre sistemas de tamanhos diferentes saía errada. O julgamento de especialistas foi mais preciso, e os cheiros ajudaram em outra coisa: apontar trechos críticos que os especialistas tinham deixado passar [@yamashita2013b, p. 1].

**Consertar sem entender.** É o erro da aula, e o mais caro dos quatro, porque troca uma dificuldade por um defeito.

::: limite Quase tudo isto é Java
A maior parte dos estudos citados usa Java, projetos abertos e catálogos pensados para classes. Python, SQL, configuração e infraestrutura aparecem pouco. Um cheiro como "método longo" tem limites calibrados em outra linguagem. Trate os números como direção, e meça os seus.
:::

# agora
## Exercícios, do primeiro ao de qualificação
::: exercicio Descrever sem julgar
Reescreva como cheiro, com evidência e custo: "essa função está horrível, ninguém entende nada, refaz". A função tem seis parâmetros, três deles verdadeiro ou falso, e foi mudada nove vezes no semestre.
:::

::: solucao
"`emitir` recebe seis parâmetros, três deles de sim ou não. Na chamada da linha 40, li `emitir(p, True, False, True, 2, None)` e precisei abrir a definição para saber o que cada valor quer dizer. Ela mudou nove vezes no semestre, então esse passo se repete. Existe um motivo para os três ficarem juntos?" Há um fato que dá para conferir, um custo e uma pergunta. A sugestão de mudança vem depois da resposta.
:::

::: exercicio Mesmos caminhos, outra dificuldade
Quanto valem a complexidade de McCabe e a cognitiva para cinco `if` encaixados e para cinco `if` em fila?
:::

::: solucao
Cinco decisões dão $V = 6$ nos dois casos. A cognitiva dá $5 \cdot 6 / 2 = 15$ para os encaixados e 5 para a fila.
:::

::: exercicio Avisos que ninguém lê
Um verificador acha 90% dos casos reais e acusa 8% dos arquivos limpos. No seu repositório de 2.000 arquivos, 40 têm o problema. Quantos avisos saem, e quantos estão certos? Vale exigir que toda entrega zere os avisos?
:::

::: solucao
Certos: $0{,}9 \times 40 = 36$. Falsos: $0{,}08 \times 1960 = 156{,}8$, cerca de 157. São uns 193 avisos, com 19% de acerto. Exigir zero avisos obriga o time a mexer em quatro arquivos bons para cada arquivo ruim, com o risco de defeito que toda mudança traz. Melhor mostrar o aviso apenas nas linhas alteradas e medir quantos são aceitos.
:::

::: exercicio Quando o conserto não se paga
Use a condição $n e > C + rD$. O conserto custa 10 horas, um defeito custa 60 e cada mudança futura fica 2 horas mais barata. Sem testes, a chance de defeito é de 25%. Com uma rede de testes que leva 4 horas para montar, cai para 5%. Qual caminho se paga primeiro?
:::

::: solucao
Sem rede: $10 + 0{,}25 \times 60 = 25$ horas, que pedem mais de 12,5 mudanças, ou seja, 13. Com rede: $10 + 4 + 0{,}05 \times 60 = 17$ horas, mais de 8,5, ou seja, 9. A rede custa 4 horas e economiza 12 de risco. Se a chance de defeito sem testes já fosse de 8%, ela não se pagaria nesta mudança: economizaria 1,8 hora.
:::

::: exercicio De qualificação
Um artigo afirma: "arquivos com o cheiro X têm razão de chances 3 para defeitos, logo remover X reduz defeitos". Aponte três explicações rivais e desenhe um estudo que as separe.
:::

::: solucao
**Tamanho:** arquivo maior tem mais cheiro e mais defeito. **Atividade:** arquivo que muda muito acumula os dois, e o defeito vem da mudança. **Direção inversa:** correções apressadas de defeito criam o cheiro, que então aparece depois, e não antes. Há ainda a dificuldade própria do assunto: a regra de imposto mais confusa produz código confuso e erros, mesmo bem escrita.

Um desenho possível é uma série interrompida com controle. Escolha arquivos em que X foi removido por um motivo alheio aos defeitos, como a adoção de um formatador ou a troca de uma biblioteca. Para cada um, encontre um par que manteve X, com tamanho, idade e número de mudanças parecidos nos seis meses anteriores. Compare a taxa de defeitos *por mudança*, antes e depois, nos dois grupos. A diferença das diferenças estima o efeito da remoção. A direção inversa cai porque o cheiro existia antes da janela. Ficam ameaças: a remoção raramente vem sozinha, o defeito registrado depende de quem o reporta, e o par pode diferir no que não foi medido. Antes de coletar, calcule quantos pares são necessários para enxergar uma redução de 20%, e registre a análise.
:::

## Um roteiro de pesquisa para um mês
**Pergunta.** No seu projeto, os avisos do verificador apontam os arquivos em que as mudanças demoram mais?
**Método.** Tire do histórico do Git, por arquivo, o tamanho e o número de mudanças do primeiro semestre. Rode o verificador na versão do fim desse semestre. No segundo semestre, meça os dias entre a abertura e a integração de cada mudança que tocou o arquivo.
**Análise.** Separe os arquivos em faixas de tamanho e compare, dentro de cada faixa, os que têm aviso com os que não têm. Mostre o resultado por faixa antes de juntar.
**Ameaças.** Os dias de espera medem também fila de revisão e férias. Uma mudança toca vários arquivos e será contada mais de uma vez.
**O que mudaria a conclusão.** Se a diferença sumir dentro das faixas, desligue os avisos que não ajudam. Se ficar em dois ou três tipos, mantenha só eles.

# lembrar
## O debate de hoje
**Vale ensinar catálogos?** Em 2013, Yamashita e Moonen perguntaram a profissionais contratados por um site de trabalho autônomo o que sabiam do assunto. Entre os 73 que responderam a essa pergunta, 32% nunca tinham ouvido falar de cheiros nem de antipadrões, e só 18% diziam entender bem e usar os conceitos [@yamashita2013, p. 4]. Um lado conclui que falta formação. O outro responde que essas pessoas entregam software mesmo assim.

A revisão de código dá um dado intermediário. Han e colegas examinaram à mão 25.415 comentários de revisão em quatro projetos grandes e acharam 1.539 sobre cheiros: eles são pouco apontados. Quando são, a causa mais comum é a quebra de uma convenção do projeto, e quem escreveu costuma aceitar a sugestão e corrigir em menos de uma semana [@han2022, p. 1, 41]. Marcelo Fechine repetiu o estudo em sua dissertação na UFCG, com 26 pessoas na análise, 18.850 comentários e três projetos em outras linguagens. A raridade dos apontamentos se confirmou, e em cerca de 70% das revisões, nos dois estudos, ninguém disse a causa. Duas coisas mudaram. A quebra de convenção, causa mais citada no original, com 26%, caiu para 7%, no mesmo nível de falta de familiaridade e de projeto inadequado. E em 82% dos casos quem revisou só apontou o cheiro, sem sugerir conserto, contra 23% no original [@fechine2024, p. 43-45]. O que parecia uma lei era, em parte, o costume de uma comunidade. É para isso que servem as replicações.

**Sozinha ou em dupla?** A tese de Roberto Oliveira, na PUC-Rio, comparou a identificação individual com a colaborativa, em empresas e laboratórios, com 67 pessoas no total. Quem trabalhou junto foi significativamente mais eficaz, tanto entre novatos quanto entre experientes [@oliveira2018]. Isso combina com a falta de acordo que você viu: se cada pessoa enxerga uma parte, a conversa soma as partes.

**E o código escrito por modelos?** Paul, Zhu e Bayley compararam programas Java gerados por quatro modelos com soluções de referência escritas por pessoas. A incidência de cheiros foi, em média, 63% maior, e piorou nas tarefas mais complexas [@paul2025, p. 1]. São modelos já substituídos, em tarefas de livro e de fórum. O estudo não diz se esses cheiros custaram algo a alguém. Na direção contrária, a dissertação de Raimundo Moreira, na UFC, mostrou pares de trechos sem dizer a origem a sete pessoas, e em 34 de 35 escolhas elas preferiram a versão refatorada por um modelo, com alertas para o excesso de estrutura [@moreira2025, p. 104-105]. Preferir ao ler não é o mesmo que gastar menos ao mudar.

Um trabalho de 2026 mediu a mudança. Patel, Hou e colegas pegaram 1.377 tarefas reais, fizeram um agente e uma pessoa escreverem a mesma parte, e pediram a um agente a alteração seguinte. Continuar a partir do código de agente deu certo menos vezes na maioria das combinações, com perda de até 13,1 pontos [@patel2026, p. 1, 4-6]. O achado que interessa a esta aula é outro: a diferença de complexidade ciclomática, de complexidade cognitiva e de tamanho no código de partida **não** previu quem fracassaria. Previram a mudança no tratamento de entradas e de erros, o tamanho da edição seguinte e a dificuldade da tarefa [@patel2026, p. 8]. Quem continuou o trabalho ali foi um agente, e não uma pessoa. Mesmo assim, fica um aviso para quem mede só a forma: o que mais atrapalhou foi uma diferença de *comportamento* que nenhuma régua de estrutura enxerga.

## Problemas em aberto
::: aberto Qual limite, para qual projeto
A revisão de Lacerda e colegas registra a falta de consenso sobre os limites numéricos e a trata como desafio [@lacerda2020, p. 21]. **Pergunta:** limites tirados da distribuição do próprio projeto geram avisos mais aceitos do que limites fixos? **Método:** sortear, por equipe, qual dos dois o verificador usa durante três meses. **Dado:** proporção de avisos que levam a uma alteração. **Ameaça:** aceitar o aviso pode ser obediência. **O que mudaria a conclusão:** avisos aceitos que não barateiam a mudança seguinte.
:::

::: aberto O que as pessoas entendem quando entendem
Muñoz Barón e colegas mostram que compreensão é medida por tempo, acerto, nota e sinais do corpo, e que não se sabe como essas medidas se relacionam [@munoz2020, p. 1, 5]. **Pergunta:** qual delas prevê o tempo da próxima mudança correta? **Método:** as mesmas pessoas leem trechos, passam pelas quatro medidas e, dias depois, alteram o código. **Ameaça:** quem leu antes aprendeu. É preciso um grupo que só altera.
:::

::: aberto Cheiro que custa ao longo de anos
O estudo de Sjøberg avisa que poucas rodadas podem esconder o efeito [@sjoberg2013, p. 11]. **Pergunta:** o custo aparece na quinta mudança, ou na vigésima? **Dado:** históricos longos com tempo registrado, que quase nenhuma empresa publica. **Ameaça:** arquivos que ficam vinte mudanças sem conserto talvez sejam os que não precisavam dele.
:::

## O que levar para a próxima revisão
Conte primeiro as mudanças: Nagappan e Ball mostraram, em um sistema operacional com 44,97 milhões de linhas, que medidas *relativas* de alteração separavam os componentes propensos a falha com 89% de acerto, e que as medidas absolutas serviam mal para isso [@nagappan2005, p. 1-2, 8]. Depois olhe o sinal, compare com arquivos do mesmo tamanho e diga o custo em horas de alguém. Se você só puder guardar uma frase desta aula, guarde a pergunta: *o que fica mais barato, e para quem, depois que isto sair daqui?*
