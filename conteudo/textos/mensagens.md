# ideia
## Um nome útil diz o que a peça pode fazer e o que ela não pode
Chamar uma caixa de "integração" não ajuda ninguém a revisar um desenho. Chamá-la de roteador ajuda, porque o nome traz uma promessa: ela lê a mensagem, escolhe um destino e devolve a mensagem igual. Se alguém achar uma soma lá dentro, há um erro de desenho ou um erro de nome.

Hohpe apresentou parte desse vocabulário em 2002, em uma conferência de autores de padrões. O texto dizia querer registrar experiência coletiva e criar um vocabulário comum para quem arquiteta integrações [@hohpe2002, p. 1]. Ele separava os padrões em três grupos: roteamento, transformação e gestão das mensagens. Cada padrão ganhava um nome e um símbolo, para que o desenho no quadro usasse a mesma língua do texto [@hohpe2002, p. 6]. O livro com Bobby Woolf veio depois e organizou o conjunto em seis seções, na ordem em que a mensagem vive: ela é criada, posta em um canal, roteada, transformada e consumida, com a gestão do sistema em volta [@zimmermann2016, p. 15].

::: definicao Mensagem, canal, roteador, tradutor e agregador
Uma **mensagem** é um par $m = (h, b)$: um cabeçalho $h$, com dados sobre a entrega, e um corpo $b$, com o fato.

Um **canal** guarda mensagens entre quem envia e quem recebe. Ele não calcula nada sobre $b$.

Um **roteador** é uma função $r$ que leva cada mensagem a um canal de saída. A mensagem sai igual.

Um **tradutor** é uma função $t$ que leva cada mensagem de um formato $A$ a uma mensagem de um formato $B$. Ele olha uma mensagem por vez.

Um **agregador** é uma máquina com estado. Ele recebe várias mensagens, guarda o que falta e emite uma mensagem nova quando uma condição fica verdadeira.
:::

**Essa definição é da aula, não do livro.** O livro descreve os padrões em prosa e desenhos. Ela serve para enxergar uma divisão que os quatro nomes escondem: aqui, três peças tratam cada mensagem sozinha, e uma precisa lembrar das anteriores.

O livro é mais largo em um ponto. Para ele, o roteador se define por não alterar o conteúdo, e a memória é opcional. Há roteador que decide pelas mensagens anteriores, como o que descarta repetidas, e há o que decide pela situação do ambiente, como o que desvia de um destino fora do ar [@hohpewoolf2003, p. 80, 82]. O agregador, esse sim, sempre guarda estado [@hohpewoolf2003, p. 269]. As provas desta aula usam o roteador sem memória. Se o seu guarda alguma coisa, elas não o cobrem.

## Separar pelo que muda, e não pelos passos
Em 1972, Parnas comparou duas divisões do mesmo programa. A primeira punha em um módulo cada passo do processamento: ler, deslocar, ordenar, imprimir. Ele supôs que a maioria dos programadores proporia algo assim. A segunda dava a cada módulo uma decisão a esconder dos outros. Depois listou mudanças prováveis. Trocar o modo de guardar as linhas mexia em **todos** os módulos da primeira divisão, e em um só da segunda [@parnas1972, p. 1054-1055].

A conclusão dele incomoda esta aula. Canal, roteador, tradutor e agregador parecem os passos de um fluxograma, e o fluxograma é o critério que Parnas critica: a ordem em que o processamento acontece não deveria guiar a divisão [@parnas1972, p. 1056-1057]. Um desenho de integração pode cair nesse erro. Se todas as peças conhecem o formato do boleto, são quatro passos e uma decisão espalhada.

Os nomes só valem o que prometem quando cada peça esconde algo. O canal esconde onde está quem recebe. O roteador esconde a regra de destino. O tradutor esconde o formato de fora. O agregador esconde quem falta. A leitura é da aula, pois as duas obras não falam uma da outra. Ela dá um teste: para cada caixa do desenho, escreva a decisão escondida. Caixa sem decisão é passo de fluxograma.

## Uma arquitetura de 1993 já tinha quase tudo
O Information Bus nasceu em fábricas de circuitos e em mesas de operação financeira, que não podiam parar. Quando o artigo saiu, os autores relatavam mais de 150 locais em produção e mais de dez mil estações de trabalho [@oki1993, p. 58]. Quatro princípios sustentavam o projeto: o núcleo de comunicação entende o mínimo do que transporta, os objetos descrevem a si mesmos, classes novas entram com o sistema no ar, e a comunicação é anônima [@oki1993, p. 60-61].

O primeiro princípio foi uma recusa consciente. O barramento não oferecia ordens complexas nem transações, porque não existe resposta certa para toda aplicação, e a maioria não precisava delas [@oki1993, p. 59]. Em troca, a promessa era clara: sem queda nem partição longa, cada mensagem chega uma vez, na ordem de quem enviou; com queda, chega no máximo uma vez. Quem precisava de mais pedia a entrega garantida, gravada antes do envio, que chega ao menos uma vez [@oki1993, p. 61]. É a distinção que os produtos atuais ainda fazem.

O artigo também tinha tradutores, com o nome de adaptadores. Um deles ligava um sistema em COBOL que só tinha interface de terminal: o adaptador fingia ser uma pessoa digitando [@oki1993, p. 63]. E tinha o ganho que a aula curta promete. Um serviço novo, que extraía palavras-chave das notícias, foi ligado ao barramento, e os outros programas passaram a receber o resultado sem saber quem o produzia [@oki1993, p. 64-65].

## Catálogo, linguagem e norma são três coisas
Quem usa os nomes costuma tratá-los como uma lista fechada. Os autores discordam. Na entrevista de 2016, Hohpe diz que o livro é uma linguagem de padrões, e não um catálogo: um padrão leva ao seguinte, e o conjunto funciona como um ecossistema [@zimmermann2016, p. 14-15]. Ele também recusa o uso do livro como lista de recursos para comparar produtos. Woolf é mais tolerante nesse ponto e vê vantagem em produtos que implementam os padrões e usam os mesmos nomes [@zimmermann2016, p. 16].

Já a linha de pesquisa de Ritter e colegas quer mais que uma linguagem: quer uma semântica. O argumento é que os fornecedores usam os padrões dentro de linguagens próprias, sem base formal. Achar um erro de desenho vira trabalho manual, e nada garante que a composição esteja correta [@ritter2021, p. 1]. O levantamento desse grupo chegou a 166 padrões, somando o livro original e catálogos posteriores [@ritter2023, p. 2].

| Visão | O que o nome é | O que ela permite | O que ela não garante |
|---|---|---|---|
| Linguagem de padrões, de Hohpe e Woolf | Um conselho com contexto | Conversar e decidir em ordem | Que duas equipes montem a mesma coisa |
| Recurso de produto | Uma opção na tela da ferramenta | Montar rápido | Que o comportamento seja o do livro |
| Semântica formal, de Ritter e colegas | Um modelo que se executa e se verifica | Provar que uma troca preserva o resultado | Que alguém modele todos os detalhes reais |

As três visões têm razão em momentos diferentes. No quadro branco, a primeira serve. Na hora de trocar a ordem de duas peças em um fluxo que move dinheiro, a terceira é a única que responde.

## Os vizinhos com que cada nome é confundido
- **Canal e fila.** Fila é um tipo de canal, em que cada mensagem vai a um leitor. A aula [aula:canal] trata dessa escolha.
- **Roteador e orquestrador.** O roteador decide o próximo destino de uma mensagem. O orquestrador lembra em que passo o processo está. Se o roteador começou a guardar passos, ele mudou de profissão.
- **Tradutor e enriquecedor.** O tradutor usa só o que veio na mensagem. O enriquecedor busca dado em outro lugar. A diferença parece pequena até o outro lugar cair.
- **Agregador e lote.** O lote junta mensagens porque estão perto no tempo. O agregador junta porque pertencem ao mesmo assunto.

# imagine
## O restaurante acerta na divisão e engana na memória
A cozinha mostra bem quatro trabalhos diferentes. Ela engana em três pontos.

O primeiro é a visão de todos. Na cozinha, qualquer pessoa olha para o trilho e vê a comanda parada. Em um sistema de mensagens, ninguém vê nada sem um painel. Pesquisadores que examinaram perguntas de desenvolvedores encontraram exatamente essa queixa: a dificuldade de observar interrupções no fluxo de eventos e de achar sua causa [@laigner2024, p. 32].

O segundo é a repetição. Uma comanda de papel existe uma vez. Uma mensagem pode chegar duas vezes, porque quem enviou não soube se a primeira chegou.

O terceiro é a memória de quem monta os pratos. A pessoa sabe que a mesa 4 pediu três pratos porque viu a comanda inteira. O agregador só sabe quantas partes esperar se alguém contar a ele. No texto de 2002, isso já aparecia como a pergunta que abre o padrão: quantas mensagens existem, e quanto tempo esperar por elas [@hohpe2002, p. 13-14]?

# preveja
## A previsão errada mais comum é achar que os nomes já são combinados
Peça a cinco pessoas que deem nome à mesma caixa. Você espera quatro respostas iguais. Furnas e colegas mediram algo próximo em 1987, com objetos de cinco domínios ligados a aplicações de computador. Em todos eles, a chance de duas pessoas escolherem espontaneamente o mesmo termo ficou abaixo de 0,20 [@furnas1987].

O estudo tratava de palavras para comandar sistemas, e não de peças de integração. A conta por trás dele, porém, serve para qualquer nome. Se cada nome $i$ é escolhido por uma fração $p_i$ das pessoas, a chance de duas concordarem é

$$ C_2 = \sum_i p_i^2 $$

Para um grupo de $k$ pessoas concordar por inteiro, o expoente vira $k$. A concordância cai depressa.

```python rodar
nomes = {"fila": 0.40, "integração": 0.20, "barramento": 0.15, "tópico": 0.15, "conector": 0.10}
for k in (2, 3, 5):
    todos_iguais = sum(p**k for p in nomes.values())
    print(f"{k} pessoas dizem o mesmo nome: {todos_iguais:.1%}")
```

As frações são inventadas para a aula. Mesmo com um nome favorito, escolhido por 40% das pessoas, um grupo de cinco concorda de forma espontânea em cerca de 1% das vezes. Um vocabulário combinado antes não melhora um pouco a conversa: ele troca um sorteio por um acordo.

## "O canal caiu"
Um vocabulário combinado também tira a palavra de alguém. A cena é composta e fictícia, com números inventados.

Sábado, 21h04, em uma emissora de TV. A equipe de integração escreve no grupo do plantão: "o canal caiu". Waldir, da exibição, olha os monitores e responde: "canal no ar, tudo certo". A equipe lê "tudo certo" e entende que alguém já resolveu. Às 21h30, Jussara, do comercial, pergunta por que sete anúncios vendidos não passaram.

Os dois lados disseram a verdade. O canal **de mensagens** que leva os anúncios até a exibição estava parado. O canal que chega à casa das pessoas estava perfeito. Foram 26 minutos em que todos julgaram ter se entendido.

### Todo mundo achou que tinha entendido
Becky Lau, Boaz Keysar e colegas contam um caso parecido: um hospital avisou a universidade de que havia "a shooting on campus". A palavra inglesa serve para tiroteio e para filmagem. Era uma filmagem [@lau2022, p. 2957]. No experimento do mesmo artigo, 120 duplas trocaram frases ambíguas na própria língua. Quem ouvia acertou o sentido em 44% das vezes e achava ter acertado em 85%. Quem falava achava ter sido entendido em 70%. Nas vezes em que os dois julgaram ter dado certo, estavam errados em quase metade [@lau2022, p. 2959].

As frases foram escolhidas por serem ambíguas, e ninguém podia perguntar de volta. Os autores dizem que o resultado vale mais para recados e e-mails do que para conversa [@lau2022, p. 2960]. Um grupo de plantão fica mais perto do recado. Repare no que os números sugerem: **a sensação de ter sido entendido não serve de confirmação**.

### Segunda-feira, a reunião do vocabulário
Cecília, a arquiteta, propõe adotar os nomes do livro. Tem razão no diagnóstico. Quando Waldir diz "o canal não caiu, caiu foi a fila dos comerciais", ela corrige: "o nome certo disso é canal". Alguém ri. Waldir trabalha ali há 31 anos, e fica calado pelo resto da reunião.

Cecília quer que o próximo incidente dure dois minutos, e não vinte e seis. Também precisa que o desenho converse com a ferramenta comprada no ano passado, em que a tela diz "canal". Waldir quer continuar entendendo o próprio trabalho sem pedir tradução a quem chegou há oito meses. Jussara quer saber quem ligará para os anunciantes.

O silêncio tem um custo que a ata não registra. Waldir ia contar que os comerciais de um intervalo só valem **juntos**: se um falta, o intervalo inteiro precisa ser remontado. É a regra de fechamento de um agregador, dita sem a palavra agregador. A reunião combinou quatro nomes e perdeu a informação que eles servem para achar.

### Quem cede a palavra
| Acordo | Ganha | Custa |
|---|---|---|
| Vale o nome do livro | desenho, ferramenta e estudo usam a mesma língua | a exibição abandona uma palavra que usa com os telespectadores e com a direção |
| Vale o nome da casa; o de mensagens vira "esteira" | ninguém de casa precisa reaprender | quem chega de fora e a tela da ferramenta dizem outra coisa |
| Sobrenome obrigatório: "canal no ar" e "canal de mensagens" | as duas línguas continuam | frases mais longas, e alguém para lembrar às três da manhã |

Cecília volta com o terceiro acordo e duas regras de plantão: a palavra "canal" sozinha não vale, e quem recebe um aviso repete o que entendeu **e o que vai fazer**. Antes, ela procura Waldir. "Corrigi a sua palavra na frente de todos, e perdi o que você ia dizer. Pode me contar?" A regra do intervalo entra no desenho naquele dia, com o nome dele. O preço fica com ela: metade dos esquemas prontos precisa ser refeita, e o glossário passa a ter um trabalho mensal que não aparece em entrega nenhuma.

**Um degrau acima.** Uma principal mede um vocabulário pelo que as pessoas passam a dizer com ele, e repara em quem parou de falar. Uma diretora percebe que aprovou uma ferramenta que usa a palavra mais antiga da casa com outro sentido, e que ninguém da exibição estava na escolha. A confusão de sábado foi comprada um ano antes.

::: exercicio Refaça as duas mensagens
Reescreva o aviso de 21h04 e a resposta da exibição, para que o engano apareça em menos de um minuto. Até quatro frases cada.
:::
::: solucao
Uma versão. Aviso: "Parou o canal **de mensagens** que leva os anúncios à exibição; o sinal no ar não foi afetado. Desde 20h58 nenhum anúncio novo chega. O intervalo das 21h12 pode sair incompleto. Waldir, você consegue montar esse intervalo à mão, e até que horas preciso avisar?" Resposta: "Entendi: o sinal está no ar, e os anúncios das 21h12 não vão chegar sozinhos. Vou montar à mão com a grade da tarde. Preciso da lista da Jussara até 21h09."

**Correção, de 0 a 5.** O aviso diz qual canal, e também o que **não** parou (1). Diz o efeito no trabalho de quem lê, com hora (1). Pergunta algo que obriga a uma resposta com conteúdo (1). A resposta repete o entendido com outras palavras (1) e diz a ação (1). "Ok", "ciente" e um polegar valem zero, porque são iguais para quem entendeu e para quem não entendeu.
:::

## O nome certo ajuda a prever; a evidência é boa e limitada
Unger e Tichy observaram pares de pessoas em uma tarefa de manutenção de um desenho, antes e depois de aprenderem padrões de projeto. Uma pessoa explicava o desenho, e depois as duas discutiam a mudança. O resultado indicou uma explicação mais condensada e uma troca mais equilibrada quando as duas conheciam os padrões [@unger2000]. O próprio artigo avisa que não se trata de um experimento controlado. Os pares podiam ter aprendido a conversar melhor na primeira sessão, e as diferenças de comunicação entre pessoas eram grandes [@unger2000].

Prechelt e colegas fizeram dois experimentos controlados com outra pergunta: ajuda escrever no código, em comentários, qual padrão está em uso? Os programas tinham de 360 a 560 linhas. Uma análise conservadora sustentou que as tarefas ligadas aos padrões foram terminadas mais depressa ou com menos erros quando essa informação estava lá [@prechelt2002].

Um terceiro experimento usou profissionais de uma empresa de software de Munique, antes e depois de um curso de dois dias. Eles mantiveram programas pequenos em duas versões: com o padrão, ou com uma solução mais enxuta que fazia só o necessário. Na maioria das nove tarefas, o padrão ajudou ou não atrapalhou [@prechelt2001, p. 1-2]. O desenho do estudo é cuidadoso em um ponto que costuma faltar: ele dá à solução sem padrão a chance de ganhar.

Nenhum desses estudos usou padrões de integração, filas ou sistemas distribuídos. O que eles autorizam a dizer é modesto: nomes compartilhados e escritos perto do desenho ajudaram pessoas a entender desenhos pequenos. Dizer que os quatro nomes desta aula reduzem incidentes seria inferência sem medida.

# rodar
## Cada peça tem uma forma: quantas entram e quantas saem
Ritter e colegas classificaram os padrões da literatura por características que aparecem no fluxo de controle e no de dados. Duas existem em todos: a **cardinalidade de canal**, ou quantos canais entram e saem, e a **cardinalidade de mensagem**, ou quantas mensagens entram e saem [@ritter2023, p. 4-5].

| Peça | Canais | Mensagens | Muda o corpo? | Precisa lembrar? |
|---|---|---|---|---|
| Canal | 1 para 1 | 1 para 1 | Não | Guarda, sem interpretar |
| Roteador por conteúdo | 1 para muitos, com condição | 1 para 1 | Não | Não |
| Tradutor | 1 para 1 | 1 para 1 | Sim | Não |
| Agregador | 1 para 1 | Muitas para 1 | Cria outra | Sim |
| Divisor | 1 para 1 | 1 para muitas | Cria outras | Não |

As linhas do roteador, do tradutor, do agregador e do divisor seguem a classificação do estudo. A linha do canal e a última coluna são da aula. Repare em dois achados. Só três padrões criam mensagens novas; os outros repassam ou alteram a recebida. E nenhum padrão tem muitos canais de entrada e muitos de saída ao mesmo tempo [@ritter2023, p. 5]. Se a sua caixa recebe de cinco lugares, decide e envia a sete, ela é uma composição, e convém abri-la.

Outra contagem do mesmo estudo ajuda a desconfiar de desenhos pesados. Foram 29 padrões que mudam o conteúdo, 40 que dependem de uma condição, 34 que pedem um programa ou expressão complexa e 36 sem nenhuma dessas características [@ritter2023, p. 5-6]. As características podem se somar no mesmo padrão, por isso os números não fecham em 166.

## A ordem das peças tem preço, e o preço se calcula
O mesmo grupo propõe um custo abstrato para cada peça, em função do tamanho dos dados. Para um roteador por conteúdo com $n$ canais de saída, o custo cresce com o número de condições avaliadas, em média metade delas [@ritter2023, p. 11-12]. Para uma sequência, o tempo é a soma. Para duas peças independentes em paralelo, é o tempo da maior, mais o custo de abrir e fechar o paralelo:

$$ L_{\text{seq}} = L_1 + L_2 \qquad L_{\text{par}} = \max(L_1, L_2) + L_{\text{copiar}} + L_{\text{reunir}} + L_{\text{agregar}} $$

É a fórmula que os autores usam para decidir se vale pôr em paralelo um enriquecedor e um tradutor que não dependem um do outro [@ritter2023, p. 11]. Paralelo não é grátis. Rode a comparação com tempos inventados:

```python rodar
def sequencia(a, b):
    return a + b


def paralelo(a, b, extra):
    return max(a, b) + extra


for enriquecer, traduzir in [(40, 35), (40, 5), (4, 3)]:
    s, p = sequencia(enriquecer, traduzir), paralelo(enriquecer, traduzir, extra=6)
    print(
        f"{enriquecer:>2} e {traduzir:>2} ms: sequência {s}, paralelo {p}, melhor: {'paralelo' if p < s else 'sequência'}"
    )
```

O paralelo ganha quando a peça menor custa mais que o extra: $\min(L_1, L_2) > L_{\text{extra}}$. A dedução cabe em uma linha, porque $L_1 + L_2 - \max(L_1, L_2) = \min(L_1, L_2)$. E há um segundo preço, que não aparece no relógio: o desenho paralelo tem mais peças para entender. Os autores tratam a complexidade do modelo como um objetivo separado, que pode piorar enquanto o tempo melhora [@ritter2023, p. 6, 11].

## O que a conta mudou em 902 fluxos reais
Os autores aplicaram essas regras a dois catálogos de um mesmo fornecedor: 275 fluxos de 2015 e 627 de 2017 [@ritter2023, p. 26]. Três resultados interessam a quem desenha.

**Especialistas deixam peças sobrando.** Em média, dava para retirar 1,47 peça por fluxo no catálogo de 2015 e 2,72 no de 2017, sem mudar o resultado [@ritter2023, p. 27]. Dois anos de experiência não reduziram a sobra.

**O paralelo ganhou pouco.** A melhora medida chegou a 230 milissegundos por fluxo, sobre uma duração média de 1,79 segundo. As sequências que dava para pôr em paralelo eram curtas: 2,3 peças em média [@ritter2023, p. 27].

**O mesmo desenho muda de resposta com um detalhe.** No exemplo do enriquecedor com o tradutor, abrir e fechar o paralelo custava 0,017 segundo. Com o dado local, o enriquecedor levava 0,005, e o paralelo perdia. Com uma chamada remota, levava 0,021, e o paralelo ganhava [@ritter2023, p. 28-29]. É a condição do mínimo, com números medidos.

Os catálogos e o ambiente são de um fornecedor, e vários autores trabalhavam nele. As proporções podem não valer na sua empresa. O método vale: extraia os fluxos, conte e só então decida.

## Filtros na ordem certa: um ótimo que se prova
Muitos fluxos descartam mensagens em mais de um ponto: duplicadas, contas encerradas, valores zerados. Se os filtros não dependem um do outro, a ordem não muda o que sobra. Muda o custo.

::: teorema Ordem ótima de filtros independentes
Sejam filtros $1, \dots, n$, em que o filtro $i$ custa $c_i > 0$ por mensagem e deixa passar uma fração $s_i < 1$, de modo independente dos outros. O custo esperado por mensagem é mínimo quando os filtros estão em ordem crescente de
$$ \frac{c_i}{1 - s_i} $$
:::

::: demonstracao
O custo de uma ordem é $\sum_j c_{(j)} \prod_{l < j} s_{(l)}$. Troque dois vizinhos, $i$ e $j$. O que vem antes não muda. O que vem depois também não, porque o produto $s_i s_j$ é o mesmo. Seja $q > 0$ a fração que chega aos dois. Com $i$ na frente, eles custam $q(c_i + s_i c_j)$; com $j$ na frente, $q(c_j + s_j c_i)$. O primeiro é menor ou igual quando $c_i (1 - s_j) \le c_j (1 - s_i)$, isto é, quando $c_i/(1-s_i) \le c_j/(1-s_j)$. Se uma ordem não é crescente nessa razão, há dois vizinhos fora de lugar, e trocá-los não aumenta o custo. Repetindo, chega-se à ordem crescente. Se $q = 0$, a troca não faz diferença.
:::

Em palavras: ponha primeiro o filtro que descarta mais por unidade de esforço. Um filtro caro que descarta quase tudo pode vir antes de um barato que não descarta nada.

```python rodar
from itertools import permutations

filtros = {"duplicada": (4.0, 0.90), "conta encerrada": (1.0, 0.95), "valor zero": (0.5, 0.60)}


def custo(ordem):
    total, chega = 0.0, 1.0
    for nome in ordem:
        c, passa = filtros[nome]
        total, chega = total + chega * c, chega * passa
    return total


pela_razao = sorted(filtros, key=lambda n: filtros[n][0] / (1 - filtros[n][1]))
melhor, pior = min(permutations(filtros), key=custo), max(permutations(filtros), key=custo)
print("pela razão:", pela_razao, f"{custo(pela_razao):.2f} ms")
print("testando todas:", list(melhor), f"{custo(melhor):.2f} ms; pior: {custo(pior):.2f} ms")
```

O ótimo depende das frações, e elas mudam. Uma promoção enche a entrada de pedidos novos, e o filtro de duplicadas deixa de descartar. Boehm e colegas trataram esse problema em fluxos de integração, que ficam no ar por meses. Em vez de recalcular o plano de tempos em tempos, o sistema guarda as **condições** que tornam o plano atual ótimo, como "este filtro é mais seletivo que o seguinte", e só recalcula quando uma delas deixa de valer [@boehm2014, p. 8-9].

Em experimentos com 100 mil execuções, a revisão periódica ficou tão ruim quanto não otimizar quando a carga mudava muito. A revisão por condição melhorou o tempo total em 40,0% em um plano e 60,4% no outro [@boehm2014, p. 23-24]. Os dados eram sintéticos, e o protótipo era dos autores. A ideia cabe em qualquer sistema, mesmo sem otimizador: **escreva ao lado do desenho a condição que o justifica**, e ponha um alerta nela.

## A peça mais lenta decide a vazão, e as visitas contam
Tempo é uma medida. Vazão é outra. Uma mensagem de entrada pode passar várias vezes pela mesma peça: um pedido com seis itens gera seis traduções. Chame de $V_i$ o número médio de visitas à peça $i$ por mensagem de entrada, e de $S_i$ o tempo de trabalho por visita. O produto $D_i = V_i S_i$ é a demanda da peça. A análise operacional de redes de filas, apresentada no tutorial de Denning e Buzen, usa essas grandezas medidas para limitar a vazão [@denning1978]. Se cada peça tem um só trabalhador, nenhuma passa mais que uma unidade de tempo ocupada por unidade de tempo. Logo $X \cdot D_i \le 1$ para toda peça $i$, e a vazão $X$ do conjunto obedece a

$$ X \le \frac{1}{\max_i V_i S_i} $$

```python rodar
pecas = {"divisor": (1, 4.0), "tradutor": (6, 1.5), "roteador": (6, 0.5), "agregador": (6, 0.8)}
demanda = {nome: visitas * ms for nome, (visitas, ms) in pecas.items()}
for nome, d in demanda.items():
    print(f"{nome:<10} {d:.1f} ms por pedido")
pior = max(demanda, key=demanda.get)
print(f"Limite: {1000 / demanda[pior]:.0f} pedidos por segundo, por causa do {pior}")
```

Os tempos são inventados. O tradutor leva 1,5 ms, menos da metade do divisor, e mesmo assim é o gargalo, porque é visitado seis vezes. Quem olha só o tempo por chamada otimiza a peça errada. Repare também no que **não** está no limite: a espera. Perto dele, a fila cresce muito antes de a conta acusar problema. A aula [aula:little] trata dessa relação.

Pôr cópias da peça lenta aumenta a vazão e cobra em ordem. Hohpe e Woolf apresentam o roteador único como garantia de que as mensagens são tratadas em sequência e, na página seguinte, sugerem roteadores em paralelo contra o gargalo [@hohpewoolf2003, p. 80-81]. As duas vantagens não vêm juntas: o próprio livro avisa, ao falar de filtros, que cópias podem trocar a ordem [@hohpewoolf2003, p. 74]. Kleppmann mostra um caso menos visível. Com vários leitores na mesma fila, a queda de um deles faz a mensagem voltar mais tarde, atrás de outra que era posterior [@kleppmann2017, p. 446].

## Cada salto pode repetir, e as repetições se multiplicam
Toda passagem entre peças é uma entrega. Suponha que cada entrega tenha chance $q$ de acontecer uma segunda vez, de modo independente, e que nenhuma peça descarte repetidas. Depois de $k$ saltos, o número médio de cópias é $(1+q)^k$, porque cada cópia que chega a um salto gera em média $1+q$ na saída dele.

Com $q = 0{,}02$ e quatro saltos, chegam em média 1,082 cópias por mensagem. Com oito, 1,172. A independência é uma suposição da aula. Em uma queda real, muitas entregas se repetem juntas, e a média engana ainda mais. A conclusão de desenho não depende do valor de $q$: separar em mais peças aumenta o número de lugares onde uma repetição pode nascer. O agregador, no fim da linha, recebe todas.

O livro de padrões se contradiz aqui, e vale saber em qual página confiar. A introdução diz que quem recebe pode contar com uma cópia só [@hohpewoolf2003, p. xxxiii]. O padrão do receptor que tolera repetição desfaz a promessa: até canais confiáveis podem entregar duas vezes, por exemplo quando a confirmação se perde no caminho [@hohpewoolf2003, p. 528]. Fique com a segunda. O que fazer com a repetida é assunto de [aula:idem].

# linhas
## Quando o roteador e o tradutor podem trocar de lugar
No programa da aula, o roteador vem antes do tradutor. Poderia vir depois? A resposta depende do que a tradução joga fora.

::: teorema Troca entre roteador e tradutor
Sejam $r: A \to C$ um roteador e $t: A \to B$ um tradutor. Existe um roteador $r': B \to C$, colocado depois da tradução, com $r'(t(a)) = r(a)$ para toda mensagem $a$, se e somente se
$$ t(a) = t(a') \implies r(a) = r(a') $$
para todo par de mensagens $a, a'$.
:::

::: demonstracao
**Ida.** Suponha que $r'$ existe e que $t(a) = t(a')$. Então $r(a) = r'(t(a)) = r'(t(a')) = r(a')$.

**Volta.** Suponha a condição. Para cada $b$ que é tradução de alguma mensagem, escolha uma mensagem $a$ com $t(a) = b$ e defina $r'(b) = r(a)$. A escolha não importa: qualquer outra $a'$ com $t(a') = b$ tem $r(a') = r(a)$, pela condição. Para os $b$ que não são tradução de nada, defina $r'(b)$ como quiser. Então $r'(t(a)) = r(a)$ para toda $a$.
:::

**O resultado é um fato geral sobre funções**, aplicado aqui a mensagens. Em palavras: você só pode rotear depois se a tradução preservou tudo o que a rota usa. No programa da aula, o tradutor reduz cada mensagem ao par `(lote, centavos)`. O campo `tipo` some. Um Pix de 2.000 centavos e um boleto de 2.000 centavos do mesmo lote viram o mesmo par. Logo, uma rota por `tipo` depois da tradução é impossível, e não só inconveniente.

Quanto isso é comum? Em um mundo minúsculo, dá para contar todos os casos.

```python rodar
from itertools import product


def contar(mensagens=range(4)):
    total = trocaveis = 0
    for t in product(range(2), repeat=4):
        for r in product(range(2), repeat=4):
            total += 1
            trocaveis += all(r[a] == r[b] for a in mensagens for b in mensagens if t[a] == t[b])
    return trocaveis, total


print("{} de {} pares permitem trocar a ordem".format(*contar()))
```

Com quatro mensagens possíveis, dois formatos traduzidos e dois canais, só 60 dos 256 pares permitem a troca. O número vale para esse mundo inventado e não estima sistemas reais. A direção é o que interessa: a liberdade de trocar é uma propriedade a verificar, e não o caso normal.

Há um remédio conhecido: copiar para o cabeçalho o campo que decide a rota, antes de traduzir. Em símbolos, troque $t$ por $t^+(a) = (r(a), t(a))$. Agora mensagens com rotas diferentes têm traduções diferentes, e a condição do teorema vale sempre. O preço é um campo a mais que alguém precisa manter verdadeiro.

```svg alt="Dois caminhos. No de cima, Pix e boleto de 2000 centavos passam por um tradutor que apaga o tipo e saem iguais, então o roteador seguinte não sabe para onde mandar. No de baixo, a etiqueta do tipo fica no envelope e o roteador separa os dois" legenda="Compare os dois caminhos. Em cima, a tradução apagou o tipo, e as duas mensagens ficaram iguais. Embaixo, a etiqueta ficou do lado de fora, e o roteador ainda consegue escolher."
<svg viewBox="0 0 400 270"><rect width="400" height="270" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="16" fill="#fb8b8b">A tradução apagou o tipo</text>
<rect x="16" y="40" width="80" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="56" y="61" font-size="15" fill="#e6edf3" text-anchor="middle">pix 20</text>
<rect x="16" y="80" width="80" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="56" y="101" font-size="15" fill="#e6edf3" text-anchor="middle">bol 2000</text>
<path d="M100 56 L128 70 M100 96 L128 82" stroke="#a9b7c6" stroke-width="2"/>
<rect x="130" y="58" width="84" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="172" y="81" font-size="15" fill="#34d399" text-anchor="middle">traduz</text>
<path d="M216 70 L236 58 M216 82 L236 94" stroke="#a9b7c6" stroke-width="2"/>
<rect x="238" y="40" width="62" height="32" rx="6" fill="#17202c" stroke="#a9b7c6"/><text x="269" y="61" font-size="15" fill="#e6edf3" text-anchor="middle">2000</text>
<rect x="238" y="80" width="62" height="32" rx="6" fill="#17202c" stroke="#a9b7c6"/><text x="269" y="101" font-size="15" fill="#e6edf3" text-anchor="middle">2000</text>
<path d="M304 76 L330 76" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/><circle cx="352" cy="76" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="352" y="83" font-size="20" fill="#fb8b8b" text-anchor="middle">?</text>
<path d="M16 132 H384" stroke="#2b3848"/>
<text x="16" y="158" font-size="16" fill="#34d399">A etiqueta ficou no envelope</text>
<rect x="16" y="172" width="80" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="56" y="193" font-size="15" fill="#e6edf3" text-anchor="middle">pix 20</text>
<rect x="16" y="214" width="80" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="56" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">bol 2000</text>
<path d="M100 188 L118 202 M100 230 L118 216" stroke="#a9b7c6" stroke-width="2"/>
<rect x="120" y="190" width="70" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="155" y="214" font-size="15" fill="#34d399" text-anchor="middle">traduz</text>
<path d="M192 202 L206 188 M192 216 L206 230" stroke="#a9b7c6" stroke-width="2"/>
<rect x="208" y="172" width="98" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="257" y="193" font-size="15" fill="#e6edf3" text-anchor="middle">pix | 2000</text>
<rect x="208" y="214" width="98" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="257" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">bol | 2000</text>
<path d="M310 188 H334 M310 230 H334" stroke="#a9b7c6" stroke-width="2"/>
<text x="340" y="193" font-size="15" fill="#6aaeff">pix</text><text x="340" y="235" font-size="15" fill="#facc15">boleto</text></svg>
```

## Quanto se erra ao rotear tarde demais
O teorema da troca responde sim ou não. Na prática, alguém dirá que "quase sempre dá certo". Dá para medir esse quase. Suponha que as mensagens apareçam com probabilidade conhecida, e chame de $P(b, c)$ a probabilidade de a tradução ser $b$ e a rota correta ser $c$.

::: teorema Erro mínimo do roteador tardio
Entre todos os roteadores que só enxergam a mensagem traduzida, a menor probabilidade de rota errada é
$$ e^{*} = 1 - \sum_b \max_c P(b, c) $$
Ela é zero se e somente se a condição do teorema da troca vale para as mensagens de probabilidade positiva.
:::

::: demonstracao
Um roteador tardio escolhe, para cada $b$, uma rota $r'(b)$. Ele acerta com probabilidade $\sum_b P(b, r'(b))$. Cada parcela é no máximo $\max_c P(b, c)$, e escolher a rota mais provável atinge esse máximo em todas ao mesmo tempo. Isso dá a fórmula. O erro é zero quando, para cada $b$, uma única rota tem probabilidade positiva. É a condição do teorema: traduções iguais, rotas iguais.
:::

```python rodar
chegadas = {("pix", 2000): 0.30, ("boleto", 2000): 0.20, ("pix", 1050): 0.40, ("boleto", 990): 0.10}
por_valor = {}
for (tipo, centavos), p in chegadas.items():
    por_valor.setdefault(centavos, {})[tipo] = p
erro = 1 - sum(max(rotas.values()) for rotas in por_valor.values())
print(f"Melhor roteador possível depois da tradução erra {erro:.0%}")
```

Com essas frequências inventadas, nem o melhor roteador possível erra menos de 20%. Nenhum programador talentoso, nenhuma regra mais esperta e nenhum modelo treinado melhora isso, porque a informação já não está lá. É o mesmo raciocínio do classificador que escolhe a classe mais provável. Quando uma equipe pede "um roteador mais inteligente", vale perguntar antes que campo foi apagado, e por quem.

## Por que o agregador não consegue ser uma função
A aula curta diz que o agregador precisa de memória. Isso se prova, e a prova diz quanta memória.

::: teorema O agregador precisa de estado
Nenhuma peça que decide a saída olhando só a mensagem atual consegue avisar, na chegada da segunda parte, que um lote de duas partes está completo, se as partes podem chegar em qualquer ordem.
:::

::: demonstracao
Sejam $a$ e $b$ as partes do lote. Se a ordem for $a, b$, a peça deve ficar calada em $a$ e avisar em $b$. Se for $b, a$, deve ficar calada em $b$. A decisão em $b$ depende só de $b$, então é a mesma nos dois casos. Ela teria de avisar e calar. Contradição.
:::

::: teorema Quanto estado
Com $n$ lotes abertos ao mesmo tempo, cada um de duas partes, qualquer agregador correto precisa de ao menos $n$ bits de memória.
:::

::: demonstracao
Considere os momentos em que cada lote recebeu nenhuma ou uma parte. Cada momento corresponde a um subconjunto $S$ dos lotes: os que já têm uma. Há $2^n$ subconjuntos. Suponha que dois subconjuntos diferentes, $S$ e $S'$, levem o agregador à mesma memória. Algum lote $x$ está em um e não no outro. Envie agora uma parte de $x$, aquela que falta no caso em que $x$ já tem uma. No primeiro caso, o agregador deve fechar $x$; no segundo, não deve. Com a mesma memória e a mesma mensagem, ele faz a mesma coisa nos dois. Um dos casos sai errado. Logo, são precisas $2^n$ memórias diferentes, ou $n$ bits.
:::

**A consequência prática** não está na conta de bits, que é pequena. Está no $n$: a memória cresce com os lotes **abertos**, e não com o total que já passou. Se algum lote nunca fecha, $n$ só aumenta. Por isso o prazo do agregador, assunto da aula [aula:tradutor], também é um controle de memória.

## Dividir e juntar só se anulam com três dados no cabeçalho
Um pedido com vários itens passa por um divisor e volta por um agregador. Queremos que juntar desfaça dividir: $\text{agrega}(\text{divide}(m)) = m$. O texto de 2002 já mandava pôr em cada parte um número de sequência e o total [@hohpe2002, p. 12-13]. Dá para mostrar que cada dado tem um papel, retirando um por vez.

- **Sem o identificador do conjunto**, partes de dois pedidos se misturam. Os pedidos $\{x, y\}$ e $\{z, w\}$ produzem as mesmas quatro partes que $\{x, z\}$ e $\{y, w\}$.
- **Sem o total**, o agregador não distingue um pedido de dois itens completo de um pedido de três com um atrasado.
- **Sem a posição**, ele não distingue $[x, y]$ de $[y, x]$, nem uma parte repetida de duas partes iguais, como dois itens idênticos no mesmo pedido.

Com os três, a reconstrução funciona para qualquer ordem de chegada e qualquer repetição: guarde cada parte na sua posição, ignore posição já ocupada e feche quando as posições de 1 até o total estiverem cheias. Falta um caso, que o cabeçalho não resolve: a parte que nunca chega. Para ela é preciso prazo.

Na aula curta, o total estava escrito no programa: "de 2 partes". Funciona enquanto todo lote tem Pix e boleto. No dia em que um lote vier só com Pix, o programa esperará para sempre por uma parte que não existe. O total precisa vir de quem criou o lote.

O livro é menos exigente que a lista acima. Recomenda que cada parte aponte para a mensagem original, trata a numeração como útil em alguns casos e, em um exemplo, deixa a posição de fora porque ali a ordem dos itens não importa [@hohpewoolf2003, p. 262-263]. A lista mostra o que essa economia custa. Sem nenhum número por parte, um item entregue duas vezes e dois itens iguais ficam com a mesma cara. Se a ordem não importa, dispense a ordem, e mantenha um identificador em cada parte.

## Um fluxo pode virar uma máquina que se explora por inteiro
Prosa e desenho não respondem "este fluxo pode entregar duas vezes?". Um modelo formal responde. O mais usado para integrações é a **rede de Petri**.

::: definicao Rede de Petri
Uma rede tem **lugares**, que guardam fichas, e **transições**, que as movem. Uma transição pode disparar quando há ficha em todos os seus lugares de entrada. Ao disparar, ela consome essas fichas e põe fichas nos lugares de saída. A distribuição das fichas em um instante se chama **marcação**. O que a rede pode fazer é o conjunto de marcações que se alcança a partir da inicial.
:::

O canal vira lugar, a mensagem vira ficha, a peça vira transição. O agregador fica visível: é uma transição com vários lugares de entrada, que só dispara quando todos têm ficha. Nas redes **coloridas**, cada ficha carrega dados.

```svg alt="Duas redes. Na de cima, o agregador tem dois lugares de entrada; só o do Pix tem ficha, e a barra não dispara. Na de baixo, o roteador defeituoso disparou e pôs uma ficha em cada empresa" legenda="Círculo é lugar, barra é transição, ponto amarelo é ficha. Em cima, a barra espera a segunda ficha. Embaixo, uma ficha entrou e saíram duas."
<svg viewBox="0 0 400 250"><rect width="400" height="250" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="16" fill="#34d399">Agregador: espera as duas fichas</text>
<circle cx="60" cy="62" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="60" cy="62" r="7" fill="#facc15"/>
<circle cx="60" cy="112" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<path d="M82 66 L186 82 M82 108 L186 92" stroke="#a9b7c6" stroke-width="2"/>
<rect x="188" y="58" width="14" height="58" fill="#a9b7c6"/><path d="M204 87 H286" stroke="#a9b7c6" stroke-width="2"/><path d="M286 81 L296 87 L286 93 Z" fill="#a9b7c6"/>
<circle cx="318" cy="87" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<text x="92" y="58" font-size="15" fill="#e6edf3">pix</text><text x="92" y="128" font-size="15" fill="#fb8b8b">falta o boleto</text><text x="212" y="124" font-size="15" fill="#a9b7c6">não dispara</text>
<path d="M16 150 H384" stroke="#2b3848"/>
<text x="16" y="174" font-size="16" fill="#fb8b8b">Roteador ruim: uma entrou, duas saíram</text>
<circle cx="60" cy="212" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<path d="M82 212 H150" stroke="#a9b7c6" stroke-width="2"/><rect x="152" y="186" width="14" height="52" fill="#a9b7c6"/>
<path d="M168 204 L238 194 M168 220 L238 226" stroke="#a9b7c6" stroke-width="2"/>
<circle cx="258" cy="192" r="16" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="258" cy="192" r="7" fill="#facc15"/>
<circle cx="258" cy="230" r="16" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="258" cy="230" r="7" fill="#facc15"/>
<text x="284" y="197" font-size="15" fill="#e6edf3">empresa 1</text><text x="284" y="235" font-size="15" fill="#e6edf3">empresa 2</text></svg>
```

Ritter e colegas mostram um roteador que parece certo e não é. As duas condições de saída aceitam o mesmo valor, e a mensagem sai pelos dois canais. O exemplo deles: duas empresas recebem um pedido de pagamento que era de uma só [@ritter2021, p. 18-19]. O programa abaixo explora todas as marcações de três redes pequenas.

```python rodar
def explorar(rede, inicio):
    vistas, fila, finais = {inicio}, [inicio], set()
    while fila:
        marca = fila.pop()
        disparou = False
        for entra, sai in rede.values():
            resto = list(marca)
            if all(resto.count(x) >= entra.count(x) for x in entra):
                disparou = True
                for x in entra:
                    resto.remove(x)
                nova = tuple(sorted(resto + list(sai)))
                if nova not in vistas:
                    vistas.add(nova)
                    fila.append(nova)
        if not disparou:
            finais.add(marca)
    return len(vistas), sorted(finais)


sequencia = {"enriquece": (["ent"], ["meio"]), "traduz": (["meio"], ["saida"])}
paralelo = {
    "copia": (["ent"], ["a", "b"]),
    "enriquece": (["a"], ["a2"]),
    "traduz": (["b"], ["b2"]),
    "reune": (["a2", "b2"], ["saida"]),
}
roteador_ruim = {"rota": (["ent"], ["empresa1", "empresa2"])}

for nome, rede in [
    ("sequência", sequencia),
    ("paralelo", paralelo),
    ("roteador ruim", roteador_ruim),
]:
    print(nome, explorar(rede, ("ent",)))
```

A sequência e o paralelo terminam na mesma marcação, uma ficha na saída, embora o paralelo passe por mais estados no caminho. O roteador ruim termina com duas fichas. Ninguém precisou rodar o sistema para saber.

## Quando dois fluxos são o mesmo fluxo
Trocar uma sequência por um paralelo só é seguro se quem olha de fora não nota. A ideia formal se chama **bissimulação**. Dois sistemas são bissimilares quando cada passo de um pode ser imitado pelo outro, de modo que os dois continuem se imitando depois. Comparar só o resultado final é mais fraco: dois sistemas podem ter os mesmos finais possíveis, e um deles travar no meio em uma escolha que o outro ainda deixaria aberta.

O trabalho de 2023 define uma versão que ignora a idade das mensagens e olha as saídas. Ele prova que cada regra de otimização proposta liga fluxos equivalentes nesse sentido [@ritter2023, p. 24-26]. A prova depende de duas ideias que você pode usar sem o formalismo.

- **Equivalência local vira global.** A relação é preservada por composição, então se pode provar a troca só no pedaço alterado [@ritter2023, p. 25]. É o que permite revisar uma mudança sem reler o fluxo todo.
- **Efeito externo desfaz a licença.** A troca de sequência por paralelo exige peças sem efeito colateral [@ritter2023, p. 26]. Se o enriquecedor registra uma consulta em um sistema de auditoria, a ordem ficou visível para alguém, e os dois fluxos já não são iguais.

Repare no que o teorema **não** cobre. Ignorar a idade das mensagens significa que um fluxo dez vezes mais lento é "equivalente". O prazo do agregador fica fora da garantia, e é nele que uma troca correta no papel pode mudar o resultado.

## O que uma máquina consegue decidir sozinha
Se o modelo é uma rede, dá para perguntar a um programa: existe um caminho até o estado ruim? Para redes com dados e tempo, em geral não há garantia de resposta. Ritter e colegas mostram que a pergunta é decidível sob duas condições: o número de fichas é limitado, e a rede não faz contas nas saídas [@ritter2021, p. 5, 8]. A prova é apresentada como esboço, apoiada em resultados anteriores.

As condições dizem algo sobre o seu desenho. "Número limitado" é a fila com tamanho máximo. Um canal sem limite, além de perigoso em produção, sai do que se consegue verificar.

O levantamento também mostra o que as redes mais antigas não alcançavam. Dos 166 padrões, 139 eram relevantes para formalizar. Onze pedem tempo, 49 pedem recursos externos e 28 pedem tratamento de exceção [@ritter2021, p. 3-4]. Um só ficou fora do modelo proposto: o roteador dinâmico, cujos canais surgem e somem com o sistema no ar [@ritter2021, p. 15].

## O contrato entre duas peças
Compor peças exige que a saída de uma sirva de entrada para a outra. Ritter e colegas escrevem isso como um contrato: cada padrão declara o que exige do que chega e o que promete no que sai, incluindo se a mensagem vem assinada, cifrada ou codificada. O grafo só é aceito se os contratos vizinhos combinam [@ritter2023, p. 9-10]. Um estudo anterior, de Fahland e Gierds, já traduzia cada padrão para uma rede de Petri colorida, um modelo em que fichas com dados andam por lugares e transições. O objetivo era simular desempenho, completar o fluxo de controle e achar erros em desenhos que, até então, só existiam como descrição informal [@fahland2013].

As duas propostas diferem no que cobrem. A comparação feita pelo grupo de Ritter diz que o modelo de 2013 trata fluxo de controle e de dados, mas não tempo, transações com banco nem exceções; por isso eles estenderam outro tipo de rede [@ritter2023, p. 9]. Quem fez a comparação é também quem propõe a alternativa, o que pede leitura atenta. Ainda assim, o ponto se verifica no agregador: sem tempo, não há como modelar o prazo.

Você não precisa de rede de Petri para usar a ideia. Uma tabela de três colunas por peça já evita a falha do quebre desta aula:

| Peça | Exige na entrada | Promete na saída |
|---|---|---|
| Roteador | `tipo` presente | A mesma mensagem, em um canal por tipo |
| Tradutor do Pix | `valor` em reais, texto com vírgula | `(lote, centavos)`, inteiro |
| Tradutor do boleto | `centavos`, inteiro | `(lote, centavos)`, inteiro |
| Agregador | `(lote, centavos)`, inteiro, um formato só | Total em centavos e número de partes |

Ligar o canal do Pix direto ao agregador viola a última linha. A tabela mostra o erro antes do primeiro pagamento.

## Linguagens próprias: o que se ganha e o que ainda falta
Algumas equipes escrevem integrações em uma linguagem feita para isso. O Apache Camel nomeia rotas e padrões em código. O Guaraná, do grupo da Unijuí, no Rio Grande do Sul, separa aplicações, processos, tarefas e *slots*, que são os canais internos [@klein2014, p. 315]. O ganho é ler o desenho no próprio programa.

Uma linguagem com nomes ainda não é uma linguagem com significado. O próprio grupo reconhece que o Guaraná tinha notação e não tinha semântica formal. Por isso não dava para verificar se as regras de detecção de erro escritas pela equipe cobriam todas as falhas possíveis [@klein2014, p. 314-315]. O artigo de 2014 dá o primeiro passo, a sintaxe em notação Z, e deixa o resto como trabalho futuro. No ano seguinte, o grupo traduziu os modelos para redes de Petri estocásticas, para simular a solução a partir do desenho, sem construí-la [@roosfrantz2015, p. 87-88].

O caminho dos dois grupos é parecido: nome, notação, modelo que se executa. A sua equipe pode parar no segundo. Só precisa saber que parou.

# quebre
## Somar antes de traduzir não tem conserto depois
O programa quebrado somou 10,50 reais com 2.000 centavos. Alguém pode propor consertar o total no fim, com um fator de correção. Não existe fator que funcione.

::: teorema A soma misturada perde a informação
Seja $x_i$ o valor verdadeiro da origem $i$, e $c_i \neq 0$ o fator da unidade dela, de modo que chega $c_i x_i$. Existe uma função $g$ com $g\left(\sum_i c_i x_i\right) = \sum_i x_i$ para todos os valores se e somente se todos os $c_i$ são iguais.
:::

::: demonstracao
Se todos valem $c$, use $g(s) = s / c$. Agora suponha $c_1 \neq c_2$. No primeiro caso, a origem 1 manda $x_1 = 1/c_1$ e as outras mandam zero: a soma recebida é 1, e a verdadeira é $1/c_1$. No segundo, só a origem 2 manda, com $x_2 = 1/c_2$: a soma recebida também é 1, e a verdadeira é $1/c_2$. A função $g$ teria de devolver dois valores para a mesma entrada.
:::

**Com reais e centavos**, o total 2.010,5 pode ser 10,50 reais mais 2.000 centavos ou 2.010 reais mais meio centavo. Os dois geram o mesmo número. Um processo que guardou só o total não tem como voltar. Daí a regra de guardar a mensagem original até o fim do processo, além da traduzida.

## Uma mudança deve tocar poucas peças; confira com uma tabela
A promessa das quatro peças é que cada mudança tenha endereço. Você pode testar a promessa no papel, antes de existir código. Escreva as mudanças prováveis nas linhas e marque o que cada uma obriga a alterar.

| Mudança | Canal | Roteador | Tradutor | Agregador |
|---|---|---|---|---|
| O boleto passa a vir em outro formato | Não | Não | Só o do boleto | Não |
| Surge uma terceira origem | Um novo | Uma rota | Um novo | Só se o total mudar |
| O lote passa a ter três partes | Não | Não | Não | Sim |
| O Pix passa a vir de outro servidor | Endereço | Não | Não | Não |
| O valor passa a ter moeda | Não | Não | Todos | Sim, para não somar moedas |

As quatro primeiras linhas tocam em poucos lugares. A última toca em quase tudo, e isso é informação: a unidade do dinheiro é um acordo entre todas as peças, e nenhuma divisão a esconde. Quando uma mudança comum da sua empresa se parece com a última linha, o limite entre as peças está no lugar errado, ou o assunto pede um contrato versionado. A tabela é um raciocínio, e não uma medição: ela depende de você ter imaginado as mudanças certas.

## Os quatro nomes calam sobre o erro
O próprio Hohpe aponta a lacuna. Perguntado sobre o que faria diferente, ele diz que o livro trouxe pouco sobre tratamento de erro, fora o canal de mensagens mortas, e pergunta o que acontece depois que a mensagem ruim chega lá. Uma resposta pediria um vocabulário maior, que incluísse estado [@zimmermann2016, p. 14]. Woolf aponta outra: gostaria de ter separado melhor os conceitos de transporte dos de integração, porque muitos padrões valem também sem fila [@zimmermann2016, p. 14].

A lacuna aparece no dia a dia. Laigner e colegas partiram de mais de 8.000 perguntas públicas sobre eventos em microsserviços e examinaram à mão 628. Encontraram dificuldades em todo o ciclo de vida do evento, da fila ao processamento, e concluíram que novas tentativas trazem duplicatas que a aplicação precisa tratar por conta própria [@laigner2024, p. 24]. Também relataram que desenvolvedores não encontram um modo com princípios para modelar eventos pesando desempenho e desacoplamento [@laigner2024, p. 27].

::: limite O que uma coleção de perguntas mostra
Perguntas em um fórum mostram onde pessoas travam, e não com que frequência sistemas falham. Quem resolveu sozinho não perguntou. Os autores reconhecem o risco de viés da fonte e defendem que a variedade de cenários o compensa em parte [@laigner2024, p. 34].
:::

## O que vinte especialistas não mencionaram
Ritter e Holzleitner perguntaram a 20 especialistas em integração quais são as tarefas de um adaptador, a peça que liga um sistema ao canal. Todos citaram conexão, protocolo e segurança de transporte. **Menos da metade** citou tratamento de exceção [@ritterh2015, p. 4]. A maioria não citou idempotência nem reordenação pelo nome: elas foram vistas como parte de "qualidade de serviço".

São vinte pessoas, ouvidas por autores de um fornecedor, e nem todas responderam a tudo. O achado combina com a lacuna que Hohpe apontou no livro: o vocabulário é rico para o caminho feliz e pobre para a falha. O que não tem nome tende a não ser lembrado em uma revisão.

O mesmo estudo examinou 151 componentes do Camel. Cento e oito sabiam receber e enviar; 33 só enviavam; 10 só recebiam. Em 52, receber significava perguntar de tempos em tempos [@ritterh2015, p. 2-3]. "Conectado por mensagem" pode ser, por dentro, uma consulta repetida, com o atraso que isso traz. Pergunte qual é o seu caso.

Os participantes também rejeitaram diagramas em que o destino aparece só como nome escrito em duas caixas, sem linha entre elas. Acharam a ligação implícita demais [@ritterh2015, p. 6]. Vale para o seu quadro branco: desenhe o canal.

## A evidência a favor de padrões em geral é mais fraca do que se conta
Zhang e Budgen procuraram estudos sobre os 23 padrões do livro mais conhecido de projeto orientado a objetos. De 611 artigos candidatos, até o fim de 2009, restaram 10, com 11 experimentos. Somaram ainda sete relatos de experiência. A conclusão do resumo é direta: não encontraram apoio firme para nenhuma das alegações feitas sobre padrões em geral, embora houvesse algum apoio para a utilidade deles em pontos específicos [@zhang2012].

Isso não contradiz os experimentos de Prechelt e colegas, citados antes. Um estudo pode mostrar que documentar o padrão ajudou em dois programas pequenos, e a soma dos estudos ainda ser pouca para uma afirmação geral. Para os padrões de **integração**, esta aula não encontrou revisão equivalente nas buscas que fez. Trate a escolha de quatro peças como hipótese de projeto: escreva que mudança você espera tornar barata e, seis meses depois, confira se ela ficou.

## O nome bonito em uma peça que faz outra coisa
Quatro desvios aparecem quando você compara o nome com o comportamento.

- **O roteador que calcula.** Ele lê o valor, consulta o limite de crédito e escolhe a fila "aprovado". A decisão de negócio ficou em um lugar sem dono, sem teste de regra e sem histórico.
- **O tradutor que consulta.** Ele busca o nome da cidade em outro serviço. Quando o serviço cai, a tradução para, e o time procura o defeito no formato.
- **O agregador que ninguém fecha.** Ele tem lista de partes e não tem prazo. Funciona em teste, porque em teste tudo chega.
- **O canal que entende demais.** Uma ferramenta central valida, transforma, enriquece e decide. O canal deixa de ter a semântica mínima que os autores do Information Bus defendiam [@oki1993], e toda mudança passa por uma equipe só.

## Usar mensagem onde ela atrapalha
Gray escreveu em 1995 uma nota crítica sobre sistemas de filas. Um pedido com resposta, quando passa por fila, vira três transações: pôr o pedido na fila; retirar, processar e pôr a resposta; retirar a resposta. Isso desacopla cliente e servidor. Também torna impossível envolver uma conversa de vários passos em uma transação só [@gray1995, p. 4]. O texto não condena filas: diz que elas são boas para fluxo de trabalho, operação desconectada e replicação.

Vinte anos depois, os autores do livro de padrões chegam a pontos vizinhos por caminhos opostos. Woolf reclama de quem nem considera mensagens e liga tudo por chamadas síncronas, que ele julga frágeis. Hohpe se preocupa com quem quer resolver todo problema com mensagens, e recomenda protocolo síncrono quando a resposta precisa vir depressa [@zimmermann2016, p. 16]. Os dois têm razão em condições diferentes: a pergunta é se quem envia consegue seguir a vida sem a resposta.

::: debate Integrar por serviço ou por dados?
Kaneshima comparou, em um mestrado na USP, a integração por acesso compartilhado aos dados e a integração por web services, com revisão da literatura e um estudo experimental sobre tempo de desenvolvimento e código produzido. O resumo conclui que as duas são usadas com sucesso e têm vantagens e desvantagens a analisar, e propõe cinco padrões próprios [@kaneshima2012]. O catálogo de Hohpe e Woolf parte da mensagem como centro. O trabalho brasileiro lembra que a pergunta anterior, se deve haver mensagem, também é de desenho.
:::

# agora
## Do reconhecimento à prova
::: exercicio Dê o nome
Diga qual das quatro peças faz cada trabalho: (a) espera as três assinaturas de um contrato; (b) manda pedidos do Norte para um centro e do Sul para outro; (c) troca "S/N" por verdadeiro ou falso; (d) guarda avisos enquanto o sistema de notas está parado.
:::
::: solucao
(a) Agregador: lembra quem já assinou. (b) Roteador: escolhe o destino e não altera o pedido. (c) Tradutor: muda a forma e preserva o significado. (d) Canal: guarda sem interpretar.
:::

::: exercicio A peça escondida
Um componente recebe pedidos com vários itens, cria uma mensagem por item, manda cada uma ao estoque certo e devolve um resumo do pedido. Quantas peças há aí, e qual delas precisa de memória?
:::
::: solucao
Três: um divisor, que cria as mensagens de item; um roteador, que escolhe o estoque; e um agregador, que monta o resumo. Só o agregador precisa lembrar. O divisor deve escrever em cada item o número do pedido e o total de itens, para que o agregador saiba quando terminou. O texto de 2002 mostra essa mesma composição para um pedido com itens verificados em estoques diferentes [@hohpe2002, p. 15-16].
:::

::: exercicio Trocar a ordem
Um roteador separa pagamentos pelo país. O tradutor produz `(conta, centavos)`. As contas começam com a sigla do país. É possível rotear depois de traduzir? E se a sigla não estiver na conta?
:::
::: solucao
No primeiro caso, sim. Duas mensagens com a mesma tradução têm a mesma conta, portanto o mesmo país, e a condição do teorema vale. O novo roteador lê a sigla na conta. No segundo, em geral não: se duas mensagens de países diferentes puderem ter a mesma conta e o mesmo valor, a tradução as torna iguais. Copie o país para o cabeçalho antes de traduzir. Mesmo quando a troca é possível, ela cria uma dependência nova: agora a rota depende do modo de numerar contas.
:::

::: exercicio Vale o paralelo?
Um enriquecedor leva 30 ms e um tradutor leva 12 ms, sem dependência entre eles. Copiar, reunir e agregar custam 9 ms no total. Quanto se ganha? Com que custo extra o ganho some?
:::
::: solucao
Em sequência, 42 ms. Em paralelo, $\max(30, 12) + 9 = 39$ ms. O ganho é de 3 ms. Ele some quando o extra chega a 12 ms, o tempo da peça menor. Com um ganho de 7%, e três peças a mais para operar, a escolha razoável é ficar na sequência, a menos que esses 3 ms decidam algo.
:::

::: exercicio Reordene os filtros
Um fluxo tem três filtros independentes. A checagem de fraude custa 30 ms e deixa passar 98%. A de cadastro custa 5 ms e deixa passar 70%. A de formato custa 1 ms e deixa passar 95%. Qual é a melhor ordem? Que mudança no negócio a inverteria?
:::
::: solucao
As razões $c/(1-s)$ são: fraude, $30/0{,}02 = 1500$; cadastro, $5/0{,}30 \approx 16{,}7$; formato, $1/0{,}05 = 20$. A ordem é cadastro, formato, fraude. O custo é $5 + 0{,}70 \cdot 1 + 0{,}70 \cdot 0{,}95 \cdot 30 = 25{,}65$ ms por mensagem. Com fraude na frente, seriam mais de 35 ms.

Formato e cadastro estão próximos: se o cadastro melhorar e passar a deixar 80%, a razão dele vai a 25, e a ordem dos dois se inverte. Há um porém. A checagem de cadastro precisa ler a mensagem; se o formato inválido a faz falhar, os filtros **não** são independentes, e o formato vem antes por necessidade. O teorema só vale com a hipótese dele.
:::

::: exercicio Onde está o gargalo?
Um arquivo com 200 linhas entra por hora em cada uma de 50 lojas. O divisor leva 300 ms por arquivo. O tradutor leva 40 ms por linha. O agregador leva 10 ms por linha. Cada peça tem um trabalhador. Qual é o limite de arquivos por hora? Quantos trabalhadores de tradução são necessários para as 50 lojas?
:::
::: solucao
As demandas por arquivo são 0,3 s no divisor, $200 \times 0{,}04 = 8$ s no tradutor e $200 \times 0{,}01 = 2$ s no agregador. O limite é $3600 / 8 = 450$ arquivos por hora. Como chegam 50, um trabalhador resolve, ocupado $50 \times 8 / 3600 \approx 11\%$ do tempo.

Isso na média. Se as 50 lojas enviam às 18h em ponto, há 400 segundos de tradução para um trabalhador, e a última loja espera mais de seis minutos. A média de uma hora escondeu o pico. Pergunte pelo formato da chegada antes de dizer que sobra capacidade.
:::

::: exercicio Mesmo final, fluxos diferentes
O fluxo A escolhe primeiro entre dois canais e depois espera a confirmação do canal escolhido. O fluxo B espera a primeira confirmação de qualquer um dos dois. Os finais possíveis são iguais: confirmado por 1, ou confirmado por 2. Mostre uma situação em que A trava e B não. O que isso diz sobre testar só o resultado?
:::
::: solucao
Suponha que o canal 1 esteja fora do ar. Se A escolheu o canal 1, ele espera para sempre. B recebe a confirmação do 2 e segue. Os finais **possíveis** são os mesmos, mas A pode chegar a um estado em que um deles deixou de ser alcançável.

Os dois não são bissimilares. Depois da escolha, A só responde a "confirma 1", e B ainda responde às duas. Um teste que compara resultados quando tudo funciona aprova os dois. Para separar, o teste precisa derrubar um canal **no meio** do fluxo. É o argumento a favor de ensaiar falhas em estados intermediários, e não só no início.
:::

::: exercicio Quanto custa desconfiar da entrega
Este caberia em uma prova de qualificação. Cada um de $n$ lotes abertos tem $p$ partes distintas. Compare a memória mínima de um agregador em dois mundos: (a) cada parte chega no máximo uma vez, e ele só precisa avisar a completude; (b) a mesma parte pode chegar várias vezes. Quantos estados por lote são necessários enquanto o lote está incompleto?
:::
::: solucao
**(a)** O que resta fazer depende só de quantas partes faltam. São necessários estados distintos para $0, 1, \dots, p-1$ partes recebidas: se duas contagens $i < j$ compartilhassem memória, envie $p - j$ partes que ainda não chegaram em nenhum dos dois casos. Elas existem, pois faltam ao menos $p - j$ em ambos, e podemos escolher o segundo conjunto contendo o primeiro. Com $j$, o lote fecha; com $i$, não. Contar é suficiente. São $p$ estados por lote, e $n \log_2 p$ bits.

**(b)** Agora importa **quais** partes chegaram. Sejam $S \neq S'$ dois subconjuntos próprios das partes. Sem perda de generalidade, há uma parte $x$ em $S$ e fora de $S'$. Envie todas as partes, menos $x$. As repetidas são permitidas neste mundo. No caso $S$, o lote fica completo em algum momento; no caso $S'$, falta $x$, e ele não pode fechar. Logo, $S$ e $S'$ exigem memórias diferentes. São $2^p - 1$ estados por lote incompleto, e $n \log_2(2^p - 1)$ bits, quase $np$.

Para $p = 2$, a diferença é de 2 para 3 estados. Para $p = 50$, é de 50 para cerca de $10^{15}$: de 6 bits para 50 bits por lote. Contar envelopes só está certo no mundo (a). Como a entrega repetida é o caso normal em mensageria, guarde a identidade das partes. É o defeito que a aula [aula:tradutor] conserta com um conjunto de origens.
:::

## Um roteiro de pesquisa que cabe em duas semanas
**Pergunta.** Combinar os quatro nomes antes de uma revisão de desenho muda o número de defeitos que o grupo encontra?

**Desenho.** Prepare dois desenhos fictícios com cinco defeitos cada, como somar antes de traduzir ou agregador sem prazo. Forme duplas. Metade recebe uma página com as quatro definições; a outra recebe um texto neutro do mesmo tamanho. Na segunda rodada, inverta. **Medida.** Defeitos achados em vinte minutos e nomes usados para cada peça. **Ameaças.** Quem revisa aprende entre as rodadas, como avisaram Unger e Tichy [@unger2000]; por isso varie a ordem dos desenhos entre as duplas. Doze duplas não provam um efeito pequeno. Publique o intervalo, e não só a média.

# lembrar
## Quatro nomes cobrem o caminho feliz
A frase da aula curta, de que quatro nomes descrevem quase toda troca, vale para o caminho em que tudo chega. Para operar, faltam outros: o receptor que aguenta repetição, o canal do que falhou, o registro que segue a mensagem de ponta a ponta. A contagem de 166 padrões [@ritter2023, p. 2] mostra que o vocabulário cresceu. Ninguém conversa com 166 palavras. A saída prática é um núcleo pequeno, combinado por escrito, e um lugar para consultar o resto.

```svg alt="Um alvo com três anéis. No centro, canal, roteador, tradutor e agregador. No anel do meio, erro, repetição, prazo e rastro. No anel de fora, 166 padrões catalogados para consulta" legenda="Leia de dentro para fora. O centro é o que todos falam. O anel do meio é o que se precisa para operar. O de fora se consulta."
<svg viewBox="0 0 400 290"><rect width="400" height="290" rx="12" fill="#0f1419"/>
<ellipse cx="200" cy="146" rx="188" ry="134" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/>
<ellipse cx="200" cy="154" rx="150" ry="100" fill="#0f1419" stroke="#facc15" stroke-width="2"/>
<ellipse cx="200" cy="154" rx="98" ry="54" fill="#17202c" stroke="#34d399" stroke-width="3"/>
<text x="200" y="42" font-size="15" fill="#c084fc" text-anchor="middle">166 na estante</text>
<text x="200" y="80" font-size="15" fill="#facc15" text-anchor="middle">erro e repetição</text>
<text x="200" y="236" font-size="15" fill="#facc15" text-anchor="middle">prazo e rastro</text>
<text x="200" y="140" font-size="16" fill="#e6edf3" text-anchor="middle">canal, roteador,</text>
<text x="200" y="162" font-size="16" fill="#e6edf3" text-anchor="middle">tradutor,</text>
<text x="200" y="184" font-size="16" fill="#e6edf3" text-anchor="middle">agregador</text></svg>
```

## O que a prática confirma e o que ela corrige
Vale e colegas entrevistaram nove profissionais sobre 14 padrões de microsserviços. Muitas das trocas relatadas batiam com a documentação de cada padrão. Mas surgiram 14 ganhos e 6 dores que a documentação consultada não trazia [@vale2022, p. 8]. Nove entrevistas não medem frequência. Mostram que a ficha de um padrão é um ponto de partida, e que a equipe deve anotar o que ela mesma pagou.

Na direção oposta, há quem leve o nome até o modelo que se executa, como os grupos de Ritter e da Unijuí. O vocabulário deixa o quadro branco e passa a ser conferido. O ganho é o desenho não envelhecer longe do código. O risco é aquele que Hohpe levantou: tratar um conselho com contexto como peça de prateleira.

## Problemas em aberto
::: aberto Verificar uma composição inteira, com tempo e falha
A tese de Ritter propõe bases formais para os padrões e suas composições, porque as descrições informais não sustentam garantias de correção [@ritter2019tese]. O trabalho de 2023 prova regras uma a uma e avisa que não espera um procedimento que decida a correção de qualquer regra [@ritter2023, p. 26]. A equivalência dele ignora o tempo. **Pergunta:** que otimizações continuam corretas quando há um agregador com prazo no fim do fluxo? **Como investigar:** acrescente o prazo ao programa que explora marcações, com tempos discretos, e procure trocas que mudam o conjunto de partes que chega a tempo. **Ameaça:** tempo discreto e fluxos pequenos podem esconder casos. **O que mudaria a conclusão:** uma classe de fluxos em que o prazo nunca interfere permitiria aplicar as regras atuais sem medo.
:::

::: aberto O vocabulário de integração melhora decisões?
A revisão de Zhang e Budgen encontrou pouca evidência para padrões de projeto [@zhang2012], e os estudos de comunicação e de documentação usaram programas pequenos [@unger2000; @prechelt2002]. **Pergunta:** equipes que nomeiam as peças de integração erram menos ao mudar um fluxo? **Método:** experimento com profissionais, em que a mesma mudança é pedida sobre o mesmo fluxo, com e sem nomes e contratos no desenho. **Medida:** peças alteradas sem necessidade e defeitos que sobraram. **Ameaça:** um desenho com nomes costuma também ser mais bem escrito; os dois textos precisam ter a mesma qualidade. **O que mudaria a conclusão:** um resultado nulo com amostra suficiente indicaria que o ganho vem do contrato, e não do nome.
:::

::: aberto Evolução do formato entre muitas equipes
Laigner e colegas descrevem o apoio sistemático à mudança de esquema de eventos como problema aberto na prática [@laigner2024, p. 27]. **Pergunta:** que mudanças de formato um tradutor consegue absorver sozinho, e quais exigem conversa entre equipes? **Dado:** o histórico de esquemas em repositórios públicos, com cada mudança classificada pela condição do teorema da troca, ou seja, se informação foi perdida. **Ameaça:** repositório público não representa sistema interno de empresa.
:::

::: aberto Vocabulário para o erro
Os autores do catálogo reconhecem que descrever estratégias de erro exigiria nomes para estado e conversa [@zimmermann2016, p. 14]. Hohpe também vê padrões por colher em conversas com estado, fluxos de trabalho e eventos [@zimmermann2016, p. 17]. **Método possível:** ler relatos públicos de incidentes e anotar que palavras as equipes criaram para o que não tinha nome. **O que mudaria a conclusão:** se poucas palavras bastassem para quase todos os relatos, o núcleo desta aula poderia crescer pouco e cobrir muito mais.
:::
