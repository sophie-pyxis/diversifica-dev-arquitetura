# ideia
## O estado é uma função da história
Dizer que "o estado é a conta feita sobre os fatos" tem uma forma exata. São três conjuntos, um estado inicial e duas funções. É com elas que se prova o que um replay garante e se descobre o que ele não garante.

::: definicao Sistema com event sourcing
Sejam $E$ o conjunto dos eventos, $S$ o dos estados e $C$ o dos comandos, com um estado inicial $s_0 \in S$.

A função **evoluir**, $f : S \times E \to S$, aplica um evento a um estado. A função **decidir**, $d : S \times C \to E^* \cup \{\text{recusa}\}$, olha o estado e o pedido, e devolve zero ou mais eventos ou uma recusa.

O estado depois da história $h = \langle e_1, \dots, e_n \rangle$ é a dobra (em inglês, *fold*) de $f$ sobre $h$:
$$ F(s_0, h) = f(\dots f(f(s_0, e_1), e_2) \dots, e_n) $$
O sistema grava $h$. O valor $F(s_0, h)$ pode ser guardado também, e continua sendo derivado.
:::

Overeem e coautores chegaram a uma estrutura parecida entrevistando quem constrói esses sistemas: um fluxo é uma sequência de pares (evento, número), com números naturais seguidos a partir de 1, e a loja de eventos é um conjunto de fluxos sem interseção [@overeem2021, p. 8-9]. Eles chamam as duas funções de *project* e *accept* e observam que a primeira se comporta como a dobra da programação funcional [@overeem2021, p. 9-10].

A separação entre $f$ e $d$ carrega quase todo o peso do desenho. **Decidir** pode recusar, consultar regra e depender de permissão. **Evoluir** não pode recusar nada, porque o fato já aconteceu. Quando uma validação escapa para dentro de $f$, um evento aceito no ano passado pode ser rejeitado pelo código de hoje, e a história deixa de abrir.

::: teorema A história pode ser cortada em qualquer ponto
Para todo estado $s$ e todas as histórias $h_1$ e $h_2$, vale $F(s, h_1 \cdot h_2) = F(F(s, h_1), h_2)$, em que o ponto é a concatenação.
:::

::: demonstracao
Por indução no tamanho de $h_2$. Se $h_2$ é vazia, os dois lados são $F(s, h_1)$. Suponha a igualdade para $h_2$ e acrescente um evento $e$ no fim. Pela definição da dobra, $F(s, h_1 \cdot h_2 \cdot e) = f(F(s, h_1 \cdot h_2), e)$. Pela hipótese, isso é $f(F(F(s, h_1), h_2), e)$, que é a definição de $F(F(s, h_1), h_2 \cdot e)$.
:::

O teorema parece modesto e sustenta três práticas. O **snapshot** é correto porque guarda $F(s_0, h_1)$ e continua com $h_2$. A **consulta ao passado** é correta porque uma história cortada ainda é uma história. A **projeção** pode parar e retomar de uma posição. A prova usa uma hipótese que ficou escondida: $f$ é uma função no sentido matemático. Se ela lê o relógio, sorteia ou consulta outro serviço, a igualdade cai, e as três práticas caem com ela.

## Cinco autores, quatro definições
O nome é um só, e as definições não coincidem. A diferença aparece no que cada uma obriga a guardar.

| Autoria | O que é essencial | O que fica permitido |
|---|---|---|
| Fowler (2005) | Toda mudança de estado nasce de um objeto evento, guardado na ordem de aplicação | O registro oficial pode ser o log ou o estado atual |
| Young (2010) | O evento é um fato no passado, na língua do negócio, e apagar é acrescentar uma reversão | Uma foto do estado é um atalho de leitura |
| Overeem e outros (2021) | O evento é guardado como o estado da aplicação e corresponde a algo do mundo real | Vários graus de imutabilidade |
| Kleppmann, Beresford e Svingen (2019) | Uma técnica de modelagem que prefere o log a mutações livres | O log também liga sistemas diferentes |

Fowler escreveu em 2005, em um texto que ele mesmo marca como rascunho. Ali, o sistema pode manter o estado atual em um banco e usar o log só para auditoria e processamento especial [@fowler2005]. Young é mais estrito com a linguagem: um evento é sempre um verbo no passado, e o que chega do cliente é um comando, no imperativo, que pode ser recusado [@young2010, p. 25-27]. Overeem e coautores traçam a fronteira pelo papel do evento: em uma arquitetura orientada a eventos ele serve primeiro para comunicar, e no event sourcing ele serve primeiro como estado [@overeem2021, p. 1]. Kleppmann e coautores destacam a intenção: "a pessoa cancelou a matrícula" diz mais do que as linhas alteradas nas tabelas [@kleppmann2019, p. 6 do PDF].

A consequência prática está na primeira linha da tabela. Pela definição de Fowler, uma tabela de saldo atualizada junto com um log completo já é event sourcing. Pela de Overeem, falta perguntar quem ganha quando os dois divergem. Em uma revisão de arquitetura, troque a palavra pela pergunta: **se a tabela e o log discordarem, qual deles você corrige?**

Erb acrescenta uma variante. No *command sourcing*, o log guarda também o pedido que gerou os eventos, inclusive o que não deu em nada. O log cresce, e em troca a intenção e a tentativa recusada ficam registradas [@erb2020, p. 41]. Isso interessa a quem investiga fraude: a retirada negada também conta uma história.

## Quatro parentes mais velhos, e o que cada um provou primeiro
Helland resume a tradição em uma imagem: quem faz contabilidade não usa borracha. A correção entra como novo lançamento, e o saldo é um fato derivado dos fatos observados. Ele estende a ideia aos bancos de dados: o log de transações registra todas as mudanças, e o conteúdo das tabelas funciona como um cache dos valores mais recentes [@helland2015, p. 1].

A contabilidade é um parente. Há outros três na computação, e cada um já resolveu uma parte do problema.

**O log do banco de dados.** A imagem do cache ajuda e pode enganar. O log de um banco relacional registra mudanças técnicas, como "a linha 71 passou a ter este conteúdo", e existe para recuperar e replicar o banco. Overeem e coautores usam essa diferença para separar as duas coisas: a transação do banco é uma entidade técnica, e o evento do event sourcing se parece com um acontecimento do negócio [@overeem2021, p. 5]. Ter um log não torna um sistema capaz de explicar uma decisão. O que torna é o vocabulário dos eventos.

Mesmo assim, o método ARIES, publicado em 1992, já traz duas ideias que o event sourcing redescobriu. Cada página guarda o número do último registro aplicado a ela, e é assim que a recuperação sabe o que falta refazer. E o desfazer também é gravado: a compensação entra no log como registro próprio, que se refaz e nunca se desfaz [@mohan1992, p. 94 e 110-111]. O cofrinho faz igual quando corrige com um evento novo.

**A máquina de estados.** Schneider dá a definição que sustenta a repetição. As saídas de uma máquina de estados dependem só da sequência de pedidos que ela processou, sem depender do tempo nem de outra atividade do sistema [@schneider1990, p. 301]. É a hipótese escondida do teorema acima, escrita quinze anos antes do nome event sourcing. Schneider a usa para manter várias cópias iguais: mesma sequência, mesmo resultado. O event sourcing usa a mesma frase para comparar uma cópia com ela mesma em outro dia. Como várias máquinas concordam sobre a sequência é o assunto de [aula:quorum].

**O banco temporal.** O SQL de 2011 padronizou tabelas em que o próprio sistema mantém as versões antigas de cada linha, com o período em que valeram no banco, e proíbe que a pessoa as altere. O artigo que apresenta a norma cita bancos e obrigações legais como casos típicos [@kulkarni2012, p. 38-39]. Para "qual era o saldo registrado no dia 9?", essa tabela resolve sem event sourcing. O que ela não guarda é o porquê, e isso se demonstra com um exemplo. Uma cliente mudou de endereço. Outra corrigiu um erro de digitação. As duas histórias produzem as mesmas duas versões da linha, com os mesmos períodos. Como entradas diferentes levam à mesma tabela, nenhuma consulta sobre ela separa os dois casos. Se o negócio precisa separar, o motivo tem de ser gravado.

## Explicar um número é um problema de proveniência
"De onde veio este saldo?" tem uma teoria própria nos bancos de dados. Cheney, Chiticariu e Tan distinguem três perguntas: **por que** o resultado existe, ou seja, que entradas bastam para produzi-lo; **como** ele foi calculado a partir delas; e **de onde** cada valor foi copiado [@cheney2009, p. 381-384]. Um conjunto de entradas suficiente se chama testemunha.

O event sourcing entrega uma testemunha de graça: a história até ali é sempre suficiente para produzir o estado. Ela quase nunca é a menor. Para o saldo de 120 da aula, os quatro eventos aparecem, e o "abriu" não contribui com nada. Para "o cofrinho está ativo?", um evento é suficiente, e entregar a uma auditora uma lista de 4 mil é responder sem explicar.

Isso muda o que se promete. O log garante que a explicação **pode ser encontrada**. Encontrá-la é trabalho de consulta: que eventos este número usou, com que versão da regra. Quem precisa explicar valores com frequência grava, no evento derivado, os números dos eventos que ele leu e a versão do código. O rastro entre conjuntos de dados, fora de um serviço, está em [aula:catalogo].

## CQRS responde a outra pergunta
Bertrand Meyer propôs que um método ou muda o estado ou devolve uma resposta, e nunca as duas coisas. Young conta que o CQRS nasceu como extensão dessa regra e depois foi reconhecido como padrão distinto: em vez de separar métodos, separa objetos, um para comandos e outro para consultas [@young2010, p. 17]. Fowler descreve a separação no nível do modelo conceitual e avisa que os casos que ele viu foram, na maioria, ruins, com o padrão levando sistemas a dificuldades sérias [@fowler2011].

As duas decisões são independentes, e as quatro combinações existem:

| | Um modelo para ler e escrever | Modelos separados |
|---|---|---|
| **Guarda o estado** | A aplicação comum, com tabelas | Escrita normalizada e uma visão pronta para a tela |
| **Guarda os eventos** | Dobra o fluxo a cada consulta, viável com fluxos curtos | O desenho mais citado em palestras e guias |

A quarta casa domina na prática estudada. Os 19 sistemas analisados por Overeem e coautores usavam as duas técnicas, e as entrevistas não explicaram por quê. Os autores levantam a hipótese de que as duas são divulgadas juntas na comunidade [@overeem2021, p. 7]. Em perguntas públicas de desenvolvedores sobre microsserviços, Laigner e coautores contaram 537 textos que mencionam event sourcing, 219 que mencionam CQRS e 122 que mencionam o par [@laigner2024, p. 12-13]. São números de menção em um fórum, e não de adoção em empresas.

Há uma razão técnica para a companhia frequente. Perguntas como "quais cofrinhos têm mais de mil reais?" atravessam todos os fluxos, e a loja de eventos só sabe ler um fluxo por vez. Sem um modelo de leitura, essa pergunta custa a releitura de tudo. O caminho inverso não tem essa força: um sistema de estado ganha pouco ou nada em trocar as tabelas por eventos só porque separou a leitura. O modelo de leitura em si é o assunto de [aula:leituramodelo], e aqui ele aparece só quando afeta a escrita.

## Vizinhos que se confundem com event sourcing
| Vizinho | O que guarda | O que falta para ser event sourcing |
|---|---|---|
| Trilha de auditoria | Quem mudou o quê, ao lado do estado | O estado não é calculado a partir dela, e os dois podem divergir |
| Captura de mudança (CDC) | As linhas alteradas, lidas do log do banco | A intenção do negócio |
| Tabela temporal | Versões da linha, com período | O motivo da mudança |
| Fila ou tópico de eventos | Mensagens em trânsito, em geral com prazo | O papel de estado, e às vezes a retenção |
| Blockchain | Lista que só cresce, com consenso entre partes | O problema é outro: confiança entre quem não se conhece |

A última linha merece cuidado porque leva a decisões caras. Overeem e coautores notam que a imutabilidade de um blockchain é imposta pela técnica, e a do event sourcing é uma escolha da própria equipe. Consenso e distribuição não melhoram os objetivos de quem quer história e auditoria [@overeem2021, p. 5]. Há pesquisa brasileira que combina as duas ideias por outro motivo: Luz propõe, para a área financeira, um estilo arquitetural com comunicação assíncrona e blockchain, avaliado com um protótipo e com um questionário de aceitação respondido por profissionais [@luz2021]. Aceitação declarada e protótipo viável são evidências de possibilidade. Elas não medem custo de operação.

**A limpeza revela a diferença.** Na captura de mudanças, o registro costuma trazer a linha inteira, e o mais novo de cada chave é suficiente. Um tópico pode descartar os anteriores, a chamada compactação, e ainda reconstruir a tabela [@kleppmann2017, p. 456]. No event sourcing, o evento guarda a intenção, um não substitui o outro, e a mesma limpeza destrói o estado [@kleppmann2017, p. 458]. De "saldo 100" e "saldo 70", o segundo diz tudo. De "guardou 100" e "retirou 30", o segundo sozinho não diz quanto há. Quem guarda eventos em um tópico precisa conferir essa configuração: ela apaga em silêncio, e a perda só aparece no replay seguinte. Fica um teste: **se sobrar só o último registro de cada chave, o estado sobrevive?** Se sobrevive, você guardou estados, e não acontecimentos.

# imagine
## Onde o xadrez acerta e onde engana
A lista de lances acerta em um ponto profundo: ela permite saber a posição em qualquer momento, e nenhuma foto permite o contrário. Duas posições iguais podem ter vindo de partidas diferentes. A dobra perde informação, e por isso não existe caminho geral do estado para a história.

A analogia engana em três pontos. No xadrez, as regras não mudam durante a partida. Em um banco, a regra de rendimento muda, e a mesma lista de lances passa a poder dar dois resultados. No xadrez, os dois jogadores alternam. No sistema, dois comandos chegam juntos e disputam o próximo número da lista. E a carta com o lance chega na ordem em que foi jogada, enquanto um evento pode ser registrado dias depois de ter acontecido.

O que o xadrez esconde de todo é a obrigação de esquecer. Ninguém pede para sumir de uma partida. Uma cliente pode pedir, e a lei pode lhe dar razão.

# preveja
## O erro mais comum é tratar o tempo como um só
Na previsão da aula, "o saldo no dia 9" tinha uma resposta. Isso foi possível porque cada evento foi registrado no dia em que aconteceu. Quando o registro atrasa, a pergunta se divide em duas, e a intuição costuma responder só uma delas.

A pesquisa em bancos temporais deu nome às duas linhas. O **tempo de validade** diz quando o fato foi verdadeiro no mundo. O **tempo de transação** diz desde quando o banco sabe dele. Um registro que carrega os dois é bitemporal: ocupa uma região em um plano, e não um ponto em uma linha [@jensen1993, p. 2].

O exemplo abaixo repete o cofrinho da aula e acrescenta uma retirada de 40 feita no dia 8, em um caixa sem conexão, que só chegou ao banco no dia 22.

```sql rodar
create table eventos (tipo text, valor integer, aconteceu integer, gravado integer);
insert into eventos values
  ('guardou', 100, 3, 3), ('retirou', -30, 9, 9),
  ('guardou', 50, 20, 20), ('retirou', -40, 8, 22);
select
  sum(valor) filter (where gravado <= 9) as "visto no dia 9",
  sum(valor) filter (where aconteceu <= 9) as "sabido hoje"
from eventos;
```

As duas respostas estão certas. **70** é o que a tela mostrava no dia 9, e é o número que explica por que uma retirada foi autorizada naquela tarde. **30** é o que de fato estava no cofrinho. Uma auditoria pede o primeiro. O cálculo de rendimento pede o segundo. Um evento com uma data só não responde às duas, e a data que falta não pode ser reconstruída depois.

```svg alt="Plano com o dia em que o fato aconteceu na horizontal e o dia em que foi gravado na vertical. Três eventos ficam sobre a diagonal, nos dias 3, 9 e 20. Um quarto evento aconteceu no dia 8 e foi gravado no dia 22, bem acima da diagonal." legenda="Cada ponto é um evento. Sobre a diagonal, o banco soube no mesmo dia. O ponto amarelo mostra a retirada que chegou atrasada: a distância até a diagonal é o tempo em que a tela esteve errada sem ninguém saber."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M60 20V240H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 240L360 40" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><text x="250" y="150" font-size="15" fill="#a9b7c6">gravado na hora</text><circle cx="96" cy="216" r="8" fill="#6aaeff"/><text x="108" y="230" font-size="15" fill="#e6edf3">+100</text><circle cx="168" cy="168" r="8" fill="#6aaeff"/><text x="180" y="184" font-size="15" fill="#e6edf3">−30</text><circle cx="300" cy="80" r="8" fill="#6aaeff"/><text x="312" y="96" font-size="15" fill="#e6edf3">+50</text><path d="M156 74V168" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><rect x="147" y="55" width="18" height="18" fill="#facc15"/><text x="172" y="58" font-size="16" fill="#facc15" font-weight="700">−40, chegou depois</text><text x="220" y="284" font-size="16" fill="#e6edf3" text-anchor="middle">dia em que aconteceu</text><text x="96" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="156" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="300" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="30" y="68" font-size="15" fill="#a9b7c6" text-anchor="middle">22</text><text x="30" y="174" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="70" y="24" font-size="16" fill="#e6edf3">dia em que foi gravado</text></svg>
```

## O que se sabe sobre a dificuldade de quem começa
Treze dos 25 engenheiros entrevistados por Overeem e coautores disseram que pensar em eventos é muito diferente de pensar em estado atual. Entre os tropeços relatados está usar o resultado de uma consulta, que pode estar atrasada, para decidir um comando [@overeem2021, p. 12]. É um estudo de entrevistas com voluntários, sem experimento controlado, e portanto mostra que a dificuldade é percebida, e não o tamanho dela.

Vale ter três previsões erradas em mente ao ler código alheio. A primeira é achar que o evento guarda o novo valor. "Saldo passou a 110" não permite desfazer nem somar com outro evento, enquanto "guardou 10" permite. Fowler já apontava que o evento escrito como diferença pode ser revertido sem consultar o estado anterior [@fowler2005]. A segunda é achar que o replay repete o que aconteceu. Ele repete a **interpretação** atual do que aconteceu. A terceira é achar que imutável quer dizer incorrigível. A correção existe, e entra no fim.

# rodar
## A concorrência se resolve no número do próximo evento
O programa da aula tem uma pessoa só. Em produção, dois pedidos chegam juntos: os dois leem o mesmo histórico, os dois concluem que há saldo, e os dois gravam. A loja de eventos evita isso com um único mecanismo. Quem acrescenta diz qual número espera ocupar, e a loja recusa se o número já tem dono. É controle otimista de concorrência, e um dos entrevistados por Overeem e coautores o descreve como a garantia mais forte que a loja deveria oferecer [@overeem2021, p. 9].

Uma chave primária composta faz esse papel em qualquer banco relacional.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE eventos (fluxo TEXT, n INTEGER, valor INTEGER, PRIMARY KEY (fluxo, n))")
banco.execute("INSERT INTO eventos VALUES ('k7', 1, 100)")


def ler():
    linhas = banco.execute("SELECT n, valor FROM eventos WHERE fluxo = 'k7' ORDER BY n").fetchall()
    return linhas[-1][0], sum(valor for _, valor in linhas)


def gravar(quem, versao, saldo, quanto):
    if saldo < quanto:
        return f"{quem}: recusado, saldo {saldo}"
    try:
        banco.execute("INSERT INTO eventos VALUES ('k7', ?, ?)", (versao + 1, -quanto))
        return f"{quem}: gravado como evento {versao + 1}"
    except sqlite3.IntegrityError:
        return f"{quem}: conflito no evento {versao + 1}, leia de novo"


ana, bia = ler(), ler()
print(gravar("Ana", *ana, 80))
print(gravar("Bia", *bia, 80))
print(gravar("Bia", *ler(), 80))
```

A segunda chamada não falhou por falta de saldo: pelo que Bia leu, havia 100. Falhou porque a decisão foi tomada sobre uma história que já não era a mais recente. A terceira leu de novo e recebeu a recusa certa. O próximo teorema diz por que isso protege qualquer regra que caiba em um fluxo.

::: teorema A regra vale para sempre dentro de um fluxo
Seja $I \subseteq S$ o conjunto dos estados que respeitam uma regra, com $s_0 \in I$. Suponha que (1) todo grupo de eventos é decidido a partir de $F(s_0, h_n)$ e só é gravado se o fluxo ainda tem exatamente os $n$ eventos de $h_n$, e que (2) a decisão só devolve eventos que levam de um estado de $I$ a outro estado de $I$. Então todo estado confirmado do fluxo está em $I$.
:::

::: demonstracao
Por indução no número de gravações. Antes da primeira, o estado é $s_0 \in I$. Suponha que depois de $k$ gravações a história é $h_n$ e $F(s_0, h_n) \in I$. A gravação $k+1$ só é aceita se quem decidiu leu $h_n$ inteira, por (1). Por (2), os eventos novos $g$ levam $F(s_0, h_n)$ a um estado de $I$. Pelo teorema do corte, esse estado é $F(s_0, h_n \cdot g)$, o estado da história nova.
:::

O enunciado mostra também o limite. Ele fala de **um fluxo**. Uma regra que soma dois cofrinhos não tem um número único para disputar, e nada na prova a protege. Por isso Overeem e coautores tratam como regra que um comando acrescenta a um fluxo só, e concluem que o desenho dos fluxos ganha importância [@overeem2021, p. 10]. Quando a operação precisa mesmo de dois, o assunto passa a ser [aula:saga].

A recusa pode ser menos brusca. Khononov lembra que a loja sabe quais eventos entraram entre a leitura e a gravação, e que o negócio pode decidir se eles atrapalham [@khononov2021, p. 111]. Dois depósitos no mesmo cofrinho não brigam. Duas retiradas, sim. O teorema mostra como fazer isso sem perder a garantia: aplique os eventos que chegaram, rode a decisão de novo sobre o estado novo e tente o número seguinte. A hipótese (1) volta a valer, porque a decisão passou a ser sobre a história atual. O atalho perigoso é uma lista de tipos que "nunca conflitam", sem decidir de novo. Ela só é segura quando a regra resiste à junção, assunto da parte "Quebre de propósito".

A escolha do tamanho do fluxo é, portanto, uma troca. Fluxo grande protege mais regras e gera mais conflitos. Fluxo pequeno deixa as pessoas trabalharem em paralelo e protege menos. A pergunta que decide é: **quais dados precisam estar certos juntos, no mesmo instante, para esta regra valer?**

## Quando a foto intermediária compensa
A aula diz que, com milhões de eventos, começa-se de uma foto. De quantos em quantos eventos? A orientação da Microsoft é equilibrar o custo de guardar as fotos com o tempo de releitura [@azure2026]. Um modelo pequeno transforma o equilíbrio em conta. Ele é desta aula, e serve para raciocinar, e não para prever o seu sistema.

Suponha que gravar uma foto custa $c_s$, reaplicar um evento custa $c_e$, e o fluxo é carregado $r$ vezes para cada evento gravado. Com uma foto a cada $N$ eventos, uma carga reaplica entre 0 e $N-1$ eventos, em média $(N-1)/2$. O custo por evento gravado fica:
$$ g(N) = \frac{c_s}{N} + r\,c_e\,\frac{N-1}{2} $$

O primeiro termo cai com $N$, e o segundo sobe. Tratando $N$ como número real, a derivada $-c_s/N^2 + r\,c_e/2$ se anula em
$$ N^* = \sqrt{\frac{2\,c_s}{r\,c_e}} $$

A raiz quadrada tem uma consequência útil: errar as estimativas custa pouco. Se a foto for quatro vezes mais cara do que você pensava, o intervalo ideal só dobra. O programa confere a fórmula contando cada operação, com $c_s = 200$, $c_e = 1$ e $r = 4$, valores inventados. A fórmula prevê $N^* = \sqrt{400/4} = 10$.

```python rodar
eventos, por_evento, foto, reaplicar = 1000, 4, 200, 1


def custo(cada):
    total = desde_a_foto = 0
    for _ in range(eventos):
        desde_a_foto += 1
        if desde_a_foto == cada:
            total += foto
            desde_a_foto = 0
        total += por_evento * desde_a_foto * reaplicar
    return total / eventos


for cada in [1, 5, 10, 20, 40, 1000]:
    print(f"foto a cada {cada:>4}: {custo(cada):>7.1f} por evento")
```

```svg alt="Curva em forma de U. O custo por evento cai de 48 com foto a cada 5 eventos para 38 a cada 10, volta a 48 a cada 20 e chega a 83 a cada 40." legenda="Leia da esquerda para a direita. Fotos demais custam gravação, e fotos de menos custam releitura. O fundo da curva é largo: entre 5 e 20 o custo fica no máximo 26% acima do menor, e por isso uma estimativa grosseira já serve."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M54 24V226H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M94 130L134 150L214 130L374 60" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="94" cy="130" r="6" fill="#6aaeff"/><circle cx="134" cy="150" r="9" fill="#facc15"/><circle cx="214" cy="130" r="6" fill="#6aaeff"/><circle cx="374" cy="60" r="6" fill="#6aaeff"/><text x="94" y="116" font-size="16" fill="#e6edf3" text-anchor="middle">48</text><text x="134" y="180" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">38</text><text x="214" y="116" font-size="16" fill="#e6edf3" text-anchor="middle">48</text><text x="366" y="46" font-size="16" fill="#e6edf3" text-anchor="middle">83</text><text x="94" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="134" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="214" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="374" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="219" y="270" font-size="16" fill="#e6edf3" text-anchor="middle">eventos entre duas fotos</text><text x="62" y="36" font-size="16" fill="#e6edf3">custo por evento</text></svg>
```

O modelo sugere também quando **não** usar foto. Se o fluxo termina antes de $N^*$ eventos, a foto não chega a existir. Um pedido de loja com oito eventos se relê inteiro. Young trata a foto como uma heurística para não carregar tudo, e não como parte da definição [@young2010, p. 33-34]. Comece sem ela e meça o tamanho dos fluxos.

Há um custo que o modelo deixa de fora: a foto é uma cópia da **interpretação**. Se a função evoluir mudar, toda foto antiga passa a guardar o resultado do código velho. Grave na foto a versão do código que a gerou e descarte as que não combinam. Uma foto sempre pode ser refeita, e é isso que a torna segura.

## O que já foi medido, e o custo que o modelo esqueceu
Três medições publicadas dão escala à conta. Nenhuma se parece com um banco, e por isso servem de ordem de grandeza.

| Sistema | O que mediu | Resultado |
|---|---|---|
| Kit OpenHands, para agentes de programação | Gravar um evento em arquivo local, em 39.870 eventos reais | Mediana de 0,20 ms e percentil 95 de 0,31 ms |
| O mesmo | Reler o estado inteiro | Mediana de 4,1 ms, e 18,9 ms na conversa mais longa, com 358 eventos |
| Chronograph, da tese de Erb | Reler mais de 20 milhões de eventos em uma máquina | Menos de 45 segundos |

As duas primeiras linhas vêm de [@wang2025, p. 13], e a última, de [@erb2020, p. 243-244]. A leitura é clara para fluxos curtos: reler algumas centenas de eventos custa milissegundos, e a foto é um cuidado prematuro.

Compare com a regra de bolso de Khononov: na maioria dos sistemas, a releitura só incomodaria depois de dez mil eventos por agregado, e na grande maioria deles a vida média de um agregado não passaria de cem [@khononov2021, p. 112]. O livro não diz de onde vêm os dois números. O primeiro é plausível. Se o custo por evento da conversa mais longa acima se mantivesse, dez mil levariam cerca de meio segundo, muito para uma tela e pouco para uma tarefa noturna. O conselho que vem junto vale mais: antes de criar a foto, reveja a fronteira do agregado [@khononov2021, p. 113].

A tese mede também o que o modelo anterior deixou de fora: **espaço**. Com uma foto completa a cada 100 mil eventos, a releitura caiu para no máximo 0,3 segundo. As 201 fotos somaram 194 GB, para um log de 4,1 GB [@erb2020, p. 243]. São 47 vezes o log. A causa é o tamanho do estado, que cresce com a história: a última foto sozinha tinha 1,53 GB.

A saída sugerida na tese é guardar uma foto só, trocada de tempos em tempos [@erb2020, p. 244]. Ela atende a quase toda leitura, que quer o presente. As perguntas sobre o passado distante pagam a releitura inteira, e quem pergunta pelo ano passado costuma poder esperar 45 segundos.

## A ordem importa para decidir mais do que para somar
No cofrinho, somar em qualquer ordem dá o mesmo saldo. A regra "não pode ficar negativo", porém, depende da ordem: retirar antes de guardar é recusado, e guardar antes de retirar é aceito. A dobra pode ser indiferente à ordem mesmo quando a decisão não é.

Essa diferença define o preço de um fato que chega atrasado. Se cada evento só soma um valor a um estado, inserir um evento no passado é somar uma vez. Se a ordem importa, é preciso reaplicar tudo o que veio depois. Demaine, Iacono e Langerman estudaram o problema geral, o das estruturas de dados retroativas. Desfazer até o ponto e refazer custa, no pior caso, um fator proporcional ao número $r$ de operações posteriores à mudança [@demaine2007, teorema 1]. E eles provam que não há atalho geral: existem estruturas com operações de tempo constante em que qualquer versão retroativa precisa de tempo proporcional a $r$, em modelos de computação bem definidos [@demaine2007, teorema 2].

Para a arquitetura, isso vira uma pergunta de projeto. Antes de prometer "se o fato chegar atrasado, o sistema recalcula", descubra se o recálculo é uma soma ou uma releitura, e quem precisa ser avisado do resultado novo.

## Repetir com fidelidade exige gravar o que veio de fora
A hipótese da máquina de estados é violada pelo código mais comum: uma decisão que consulta um preço, sorteia um código ou lê o relógio. O conserto é uma regra só. **Tudo o que entrou de fora vira dado gravado, e a repetição lê o gravado.**

```python rodar
def fluxo(pedir):
    cotacao = pedir("cotacao")
    codigo = pedir("sorteio")
    return f"comprou a {cotacao} com o código {codigo}"


def executar(mundo, historia=None):
    def pedir(nome):
        if historia is None:
            return mundo[nome]
        if nome not in historia:
            historia[nome] = mundo[nome]
        return historia[nome]

    return fluxo(pedir)


segunda, terca = {"cotacao": 5.10, "sorteio": 83}, {"cotacao": 5.40, "sorteio": 17}
print("Sem gravar, segunda:", executar(segunda))
print("Sem gravar, terça:  ", executar(terca))
gravada = {}
print("Gravando, segunda:  ", executar(segunda, gravada))
print("Repetindo na terça: ", executar(terca, gravada))
```

::: teorema Repetição fiel
Seja um programa determinístico, exceto pelas respostas que pede ao mundo. Se a cada pedido a repetição devolve a resposta gravada na execução original, na mesma ordem, então a repetição passa pelos mesmos estados.
:::

::: demonstracao
Por indução no número de pedidos já respondidos. Antes do primeiro, o programa é determinístico e parte do mesmo estado: chega ao mesmo primeiro pedido. Suponha que as duas execuções coincidem até receber a resposta $k$. O trecho seguinte não consulta o mundo e é determinístico, portanto leva ao mesmo estado e ao mesmo pedido $k+1$. A repetição devolve a resposta gravada, igual à original, e a igualdade passa para $k+1$.
:::

A prova depende de o **código** ser o mesmo. Se uma versão nova acrescenta um pedido no meio, a repetição de uma execução antiga procura uma resposta que não foi gravada. É o quarto lado do problema de versões, e atinge quem guarda fluxos longos.

O Durable Functions, da Microsoft, usa exatamente esse desenho: registra uma história de eventos, reconstrói o fluxo por repetição e reaproveita os resultados gravados das tarefas. O artigo pede a quem programa que isole o não determinismo em tarefas e que limite o tamanho das histórias [@burckhardt2021, p. 4 do PDF]. E dá um alerta que contraria um hábito: entregar ao menos uma vez e ser idempotente **não** é suficiente quando há não determinismo. Se a segunda execução produz outro efeito, os dois ficam, porque não são duplicatas um do outro [@burckhardt2021, p. 5 do PDF].

## Uma foto de vários fluxos precisa de um corte coerente
Com um fluxo só, qualquer prefixo é um estado que existiu. Com vários, isso deixa de valer. Suponha uma transferência que sai de um cofrinho e entra em outro, com um evento em cada fluxo. Quem lê o primeiro fluxo antes da saída e o segundo depois da entrada vê dinheiro que nunca existiu.

::: definicao Corte coerente
Um corte escolhe um prefixo de cada fluxo. Ele é coerente quando, para todo evento incluído, os eventos que o causaram também estão incluídos.
:::

A definição vem do estudo de sistemas distribuídos, e a tese de Erb a leva para o event sourcing. Quando existe um log único, todo estado reconstruído já é coerente. Quando cada entidade tem o seu log, é preciso guardar de que eventos cada um depende e percorrer essas dependências para montar a foto [@erb2020, p. 94]. Mesmo um corte coerente pode mostrar algo estranho: uma mensagem já enviada e ainda não recebida aparece como em trânsito [@erb2020, p. 116].

```python rodar
fluxos = {"k7": [("guardou", 100, None), ("enviou", -40, None)], "m2": [("recebeu", 40, ("k7", 2))]}


def olhar(corte):
    total = sum(valor for f, n in corte.items() for _, valor, _ in fluxos[f][:n])
    causas = [causa for f, n in corte.items() for *_, causa in fluxos[f][:n] if causa]
    coerente = all(corte[f] >= n for f, n in causas)
    return total, "coerente" if coerente else "incoerente"


for corte in [{"k7": 1, "m2": 0}, {"k7": 2, "m2": 0}, {"k7": 2, "m2": 1}, {"k7": 1, "m2": 1}]:
    print(corte, *olhar(corte))
```

O segundo corte soma 60 e é coerente: os 40 estão a caminho, e um relatório honesto os mostra como "em trânsito". O quarto soma 140 e é impossível. Uma loja que numera todos os eventos com uma posição global resolve o problema de leitura, porque cortar em uma posição única dá sempre um corte coerente, desde que a causa seja gravada antes do efeito. O preço é um ponto por onde toda gravação passa.

# linhas
## A quem pertence cada linha do programa
O código da aula tem três donos. A lista `eventos` pertence ao passado e ninguém a edita. O dicionário `sinal` e a função `saldo` pertencem à interpretação, e a equipe pode mudar os dois a qualquer dia. O filtro por dia pertence à pergunta. Quase todos os problemas difíceis nascem quando esses donos se misturam. O mais estudado é a mudança de formato, em que a interpretação de hoje encontra um passado escrito em outra língua.

## Cinco técnicas para um passado em formato antigo
O estudo com 25 engenheiros encontrou cinco técnicas em uso [@overeem2021, p. 13-15]. A tese de Overeem, que reúne também o trabalho anterior sobre conversão de dados, avalia técnicas semelhantes em quatro qualidades [@overeem2022, tabela 2.2].

| Técnica | O que faz | Quem a usou, entre 25 | Preço relatado |
|---|---|---|---|
| Eventos com versão | Cria um tipo novo e mantém o antigo | 2 | As duas versões se espalham pelo código |
| Esquema fraco | Lê campos por nome e aceita ausência | 11 | Só resolve mudanças pequenas |
| Conversão na leitura (*upcasting*) | Traduz o antigo para o novo antes da dobra | 12 | Funções se acumulam e pesam na leitura |
| Transformação no lugar | Reescreve os eventos gravados | 5 | Perde a imutabilidade e pode perder dado |
| Copiar e transformar | Gera um fluxo novo e abandona o antigo | 14 | Demora, e as projeções precisam ser refeitas |

Os números contam quem relatou usar cada técnica. Os próprios autores avisam que a amostra não permite dizer que a mais citada é a recomendada [@overeem2021, p. 16]. O conselho deles é uma escada: começar com versão e esquema fraco, passar à conversão na leitura quando isso não der conta, copiar e transformar quando o desempenho ou a manutenção cobrarem, e transformar no lugar só onde ninguém precisa de imutabilidade nem de trilha [@overeem2021, p. 15].

A conversão na leitura, que a aula mostrou, tem uma fronteira precisa. A tese lista dezessete operações de mudança, do evento à loja inteira, e observa que juntar dois fluxos ou mover um evento entre fluxos está fora do alcance das técnicas que rodam durante a leitura, porque elas veem um fluxo por vez [@overeem2022, seções 2.4 e 2.5]. Se a mudança que você quer é "um fluxo por pessoa em vez de um por cofrinho", nenhuma função de conversão resolve. Será preciso copiar.

## Como provar que uma conversão está certa
As obras lidas descrevem técnicas de conversão, e nenhuma dá um critério para dizer que uma conversão de eventos está certa. O critério abaixo, a **conversão fiel**, é uma formulação desta aula. Ele adapta ao log uma ideia conhecida na evolução de bancos relacionais, que aparece logo depois.

"Testamos com alguns eventos reais" é um bom começo e não é um critério. Um critério é que o mundo novo, lendo a história convertida, chegue ao mesmo lugar que o mundo antigo, lendo a original. Dá para dizer isso com um quadrado.

::: definicao Conversão fiel
Sejam $f_1 : S_1 \times E_1 \to S_1$ e $f_2 : S_2 \times E_2 \to S_2$ as funções evoluir antiga e nova, $u : E_1 \to E_2$ a conversão de eventos e $\varphi : S_1 \to S_2$ a tradução de estados. A conversão é fiel quando, para toda história antiga $h$,
$$ \varphi(F_1(s_0, h)) = F_2(\varphi(s_0), u(h)) $$
em que $u(h)$ converte evento por evento.
:::

::: teorema Conferir um passo é suficiente
Se $\varphi(f_1(s, e)) = f_2(\varphi(s), u(e))$ para todo estado $s$ e todo evento $e$, então a conversão é fiel.
:::

::: demonstracao
Por indução no tamanho de $h$. Para a história vazia, os dois lados são $\varphi(s_0)$. Suponha a igualdade para $h$ e acrescente $e$. O lado esquerdo é $\varphi(f_1(F_1(s_0, h), e))$. Pela hipótese do passo, com $s = F_1(s_0, h)$, ele vale $f_2(\varphi(F_1(s_0, h)), u(e))$. Pela hipótese de indução, isso é $f_2(F_2(\varphi(s_0), u(h)), u(e))$, que é $F_2(\varphi(s_0), u(h \cdot e))$.
:::

```svg alt="Quadrado com quatro caixas. Em cima, estado antigo leva a estado antigo seguinte pelo evento em reais. Embaixo, estado novo leva a estado novo seguinte pelo evento em centavos. Setas verticais traduzem o estado, multiplicando por cem." legenda="Há dois caminhos do canto de cima à esquerda até o canto de baixo à direita. Se os dois sempre chegam ao mesmo valor, a conversão está certa. Aqui, 70 reais mais 50 reais dá 12000 centavos pelos dois lados."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g stroke-width="2"><rect x="20" y="36" width="120" height="58" rx="9" fill="#2a3139" stroke="#a9b7c6"/><rect x="260" y="36" width="120" height="58" rx="9" fill="#2a3139" stroke="#a9b7c6"/><rect x="20" y="184" width="120" height="58" rx="9" fill="#173a30" stroke="#34d399"/><rect x="260" y="184" width="120" height="58" rx="9" fill="#173a30" stroke="#34d399"/></g><g font-size="18" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="80" y="71">R$ 70</text><text x="320" y="71">R$ 120</text><text x="80" y="219">7000</text><text x="320" y="219">12000</text></g><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M140 65H250"/><path d="M140 213H250"/></g><path d="M260 65l-11-6v12zM260 213l-11-6v12z" fill="#facc15"/><g stroke="#6aaeff" stroke-width="2.5" fill="none"><path d="M80 94V174"/><path d="M320 94V174"/></g><path d="M80 184l-6-11h12zM320 184l-6-11h12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M140 65H250"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M140 213H250"/></circle><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="200" y="54">+50 reais</text><text x="200" y="202">+5000</text></g><text x="92" y="144" font-size="15" fill="#6aaeff">vezes 100</text><text x="308" y="144" font-size="15" fill="#6aaeff" text-anchor="end">vezes 100</text><text x="20" y="24" font-size="15" fill="#a9b7c6">antes</text><text x="20" y="262" font-size="15" fill="#a9b7c6">depois, em centavos</text></svg>
```

O teorema troca um teste sobre infinitas histórias por um teste sobre um passo. Quando os estados são muitos, um programa pode enumerar as histórias curtas e procurar o menor contraexemplo. A conversão abaixo tem um defeito real de equipe: alguém tratou os tipos que conhecia e esqueceu o estorno.

```python rodar
from itertools import product


def evoluir_antigo(saldo, evento):
    tipo, reais = evento
    return saldo - reais if tipo == "retirou" else saldo + reais


def evoluir_novo(saldo, evento):
    return saldo + evento["centavos"]


def converter_errado(evento):
    tipo, reais = evento
    return {"centavos": reais * 100 if tipo == "guardou" else -reais * 100}


def converter_certo(evento):
    tipo, reais = evento
    return {"centavos": -reais * 100 if tipo == "retirou" else reais * 100}


def procurar_falha(converter):
    amostra = [("guardou", 10), ("retirou", 3), ("estornou", 3)]
    for tamanho in range(5):
        for historia in product(amostra, repeat=tamanho):
            antigo, novo = 0, 0
            for evento in historia:
                antigo = evoluir_antigo(antigo, evento)
                novo = evoluir_novo(novo, converter(evento))
            if antigo * 100 != novo:
                return historia, antigo * 100, novo
    return "nenhuma falha em 121 histórias"


print("Errado:", procurar_falha(converter_errado))
print("Certo:", procurar_falha(converter_certo))
```

O menor contraexemplo tem um evento, como o teorema anuncia: se há falha, há falha em algum passo. Enumerar 121 histórias não é prova para todos os valores. Neste caso a prova é curta, porque as duas funções são somas e multiplicar por cem preserva somas. Em casos menos regulares, o teste enumera, e a pessoa argumenta.

## Conversões se compõem, e a volta também pode ser provada
Depois de cinco anos, um evento passa por quatro conversões em fila. É preciso provar a fila inteira?

::: teorema A fila de conversões fiéis é fiel
Se $u$ é fiel da versão 1 para a 2, com tradução de estados $\varphi$, e $w$ é fiel da versão 2 para a 3, com tradução $\psi$, então converter com $u$ e depois com $w$ é fiel da 1 para a 3, com tradução $\psi \circ \varphi$.
:::

::: demonstracao
Para toda história $h$ da versão 1, a fidelidade de $u$ dá $\varphi(F_1(s_0, h)) = F_2(\varphi(s_0), u(h))$. Aplique $\psi$ aos dois lados. A fidelidade de $w$, aplicada à história $u(h)$ a partir de $\varphi(s_0)$, dá $\psi(F_2(\varphi(s_0), u(h))) = F_3(\psi(\varphi(s_0)), w(u(h)))$. Juntando, $\psi(\varphi(F_1(s_0, h))) = F_3(\psi(\varphi(s_0)), w(u(h)))$.
:::

Um detalhe do enunciado cobra atenção: $w$ precisa ser fiel a partir de **todo** estado inicial que a tradução produz, e não só do zero. O critério de um passo garante isso, porque vale para todo estado. A consequência é boa: cada mudança se prova contra a anterior, uma vez, e ninguém reabre as antigas.

Durante uma troca gradual de versão, porém, falta a volta: a máquina antiga recebe um evento novo. Herrmann e coautores enfrentaram o problema em bancos relacionais, com várias versões do esquema vivas sobre os mesmos dados. A condição que eles provam para cada operação da sua linguagem é ir e voltar sem ganhar nem perder: $\gamma_{\text{src}}(\gamma_{\text{tgt}}(D)) = D$, e o mesmo no outro sentido [@herrmann2017, p. 5 e 7 do PDF]. Quando a operação perde informação, eles guardam o que se perderia em tabelas auxiliares.

Traduzido para eventos, pede-se uma função de volta $v$ com $v(u(e)) = e$ para o evento antigo. Para o novo, $u(v(e'))$ perde o que o formato antigo não sabe dizer. A lição das tabelas auxiliares serve aqui: a conversão de volta deve **carregar junto** o que não entende, e nunca descartar em silêncio. Uma máquina antiga que lê um evento novo, ignora um campo e regrava o evento sem ele apagou um fato. Regras de compatibilidade por campo, aplicadas antes de publicar, estão em [aula:schemareg].

## Quando nenhuma conversão existe
Há mudanças para as quais **nenhuma** conversão fiel existe. Se o evento antigo nunca registrou o motivo da retirada, a versão nova que exige o motivo só pode preencher "desconhecido". Overeem e coautores observam que o esquema de uma loja de eventos é implícito, codificado nas funções que leem [@overeem2021, p. 10 e 13]. Isso torna o buraco invisível até o dia em que alguém pergunta. Um campo "desconhecido" explícito é melhor do que um valor inventado que ninguém distingue dos verdadeiros.

O problema tem uma história mais longa do que o nome event sourcing. Na UFRGS, Galante propôs em 2003 um modelo que junta tempo e versão para gerenciar, de modo homogêneo, a história dos dados e a história do próprio esquema, com protótipo e semântica operacional para parte do modelo [@galante2003]. A lição que esta aula tira daí é direta: o esquema também tem passado, e ele merece ser guardado com o mesmo cuidado.

## Trocar o formato com o sistema no ar
A conversão na leitura cuida do código novo lendo eventos antigos. Falta o sentido oposto. Em uma troca gradual de versão, por algum tempo, máquinas com código antigo e novo trabalham juntas. A primeira máquina nova grava um evento no formato novo, e uma máquina antiga precisa lê-lo. A tese de Overeem descreve esse convívio como a complicação própria da troca gradual e combina cada técnica de conversão com as estratégias que evitam a parada [@overeem2022, seção 2.6].

O caminho que sobrevive às duas direções tem três entregas, e não uma:

1. O código aprende a **ler** o formato novo e continua gravando o antigo. Espere até que nenhuma máquina antiga reste.
2. O código passa a **gravar** o formato novo. Quem estiver no ar já sabe lê-lo.
3. A conversão do antigo fica no lugar enquanto houver evento antigo, o que pode ser para sempre.

A ordem importa por causa da volta atrás. Se a segunda entrega falhar e você retornar à primeira, os eventos novos já gravados continuam legíveis. Quem juntou leitura e gravação em uma entrega só descobre, na volta, que o histórico tem eventos que o código restaurado não entende, e não existe migração que os desfaça sem mexer no passado.

Copiar e transformar tem outra dificuldade: enquanto a cópia corre, chegam eventos. É preciso copiar, acompanhar os que chegaram e só então trocar. No experimento relatado na tese, feito em escala pequena com cópia e duas instalações paralelas, não houve parada observada, e a conversão demorou mais do que o esperado porque o banco de consulta também precisou ser refeito [@overeem2022, p. 38]. Reserve tempo para as duas reconstruções.

## Guardar o pedido, o fato ou os dois
O programa da aula guarda fatos. Uma alternativa é guardar os pedidos e executá-los de novo. A tese de Erb observa que, com lógica determinística, guardar os dois é redundante para refazer o estado. Ela supõe que pedidos são mais curtos, e a sua própria medição mostra quase um empate: em 6,6 milhões de entradas de uma carga simulada de rede social, 1,4 GB de pedidos e 1,3 GB de eventos [@erb2020, p. 241]. A diferença é que refazer por pedidos executa a **decisão** outra vez, e refazer por eventos só aplica o resultado [@erb2020, p. 108 e 115].

Isso muda o que uma correção de código significa. Se a função decidir tinha um defeito que aprovava retiradas sem saldo, a repetição por pedidos, com o código corrigido, recusa a retirada antiga. O dinheiro, porém, já saiu. A repetição por eventos preserva a retirada, e o saldo negativo aparece para alguém tratar. Para um sistema que registra o que ocorreu no mundo, o evento é o registro. O pedido é útil ao lado dele, como explicação de intenção e de recusa, e nunca no lugar dele.

## O dado pessoal: três desenhos e o que cada um promete
A aula tirou o nome do evento e o colocou em uma tabela à parte. O estudo de Overeem e coautores encontrou essa separação em um sistema de identidade, e em outros dois encontrou anonimização ou remoção, que exigem reescrever eventos [@overeem2021, p. 12]. Há um terceiro desenho: cifrar o dado pessoal com uma chave por pessoa e, no pedido de eliminação, destruir a chave. A documentação da Microsoft descreve essa opção e avisa do custo em cada leitura e gravação e da gestão de chaves [@azure2026].

A ideia tem origem acadêmica. Em 1996, Boneh e Lipton propuseram usar cifra para **esquecer**: em vez de apagar um arquivo de todas as fitas de backup, o sistema esquece a chave, e as cópias viram ruído. Eles notam que tudo passa a depender de garantir que só a chave mais recente continue acessível [@boneh1996, p. 1 e 3].

```python rodar
import hashlib
import hmac

chaves = {"k7": b"chave de brinquedo"}


def misturar(pessoa, n, dados):
    fita = hmac.new(chaves[pessoa], str(n).encode(), hashlib.sha256).digest()
    return bytes(a ^ b for a, b in zip(dados, fita))


eventos = [
    ("k7", 1, 100, misturar("k7", 1, b"Rosa Lima")),
    ("k7", 2, -30, misturar("k7", 2, b"Rosa Lima")),
]


def extrato():
    saldo = sum(valor for _, _, valor, _ in eventos)
    pessoa, n, _, cifrado = eventos[0]
    nome = misturar(pessoa, n, cifrado).decode() if pessoa in chaves else "ilegível"
    return nome, saldo


print("Antes:", extrato())
del chaves["k7"]
print("Depois:", extrato(), "| eventos intactos:", len(eventos))
```

O programa é um modelo de brinquedo, com cifra feita à mão para caber na página. Em um sistema real, use uma biblioteca de criptografia revisada, com autenticação, e um cofre de chaves.

O que isso vale perante a lei? A LGPD diz que dado anonimizado deixa de ser dado pessoal, salvo quando o processo puder ser revertido com esforços razoáveis ou por meios próprios, e manda considerar custo, tempo e tecnologia disponível [@lgpd2018, art. 12]. Chama de pseudonimização o tratamento em que a associação à pessoa ainda é possível com informação guardada em separado [@lgpd2018, art. 13, § 4º]. Enquanto a tabela ou a chave existe, portanto, o evento com `k7` é dado pessoal.

A orientação europeia mais recente trata de blockchain, e o raciocínio interessa a qualquer registro que não se altera. O Comitê Europeu para a Proteção de Dados reconhece que apagar a chave torna o conteúdo ininteligível, com três ressalvas: o algoritmo pode ser quebrado com o tempo, a chave pode já ter vazado, e o dado cifrado continua sendo dado pessoal [@edpb2026, par. 51]. A recomendação é não gravar dado pessoal em texto claro, cifrado nem em resumo criptográfico diretamente no blockchain, e guardá-lo fora [@edpb2026, par. 104]. Uma loja de eventos é diferente em um ponto que ajuda: ela tem um dono, que pode copiar e transformar um fluxo. A cadeia pública não tem.

A norma de descarte de mídias do NIST, revista em setembro de 2025, trata a destruição da chave como técnica legítima, o *cryptographic erase*, e lista condições. Três delas reprovam muitos sistemas de eventos [@nist2025, p. 11-13]:

- **O dado nunca esteve em claro naquele lugar.** Cifrar hoje um log que passou dois anos com nomes legíveis não apaga as cópias antigas.
- **A chave é boa e foi bem gerada,** com pelo menos 128 bits de segurança e aleatoriedade à altura.
- **Todas as chaves do caminho foram destruídas.** Se uma chave mestra cifra as chaves das pessoas, uma cópia de segurança do cofre as traz de volta.

A norma lembra ainda que há dado sensível por décadas, e que o texto cifrado continua lá à espera de um ataque futuro [@nist2025, p. 13]. Ela fala de mídias, e a aplicação a uma loja de eventos é inferência desta aula. Como guardar e girar chaves está em [aula:cripto], e o pedido da pessoa, em [aula:titular].

Os livros também divergem aqui. Khononov apresenta a chave destruída como a resposta para quando a lei exige eliminar [@khononov2021, p. 114]. Kleppmann é mais cético: há cópias em discos, sistemas de arquivos e backups, e apagar costuma ser dificultar a recuperação, mais do que torná-la impossível [@kleppmann2017, p. 463-464]. As ressalvas do comitê europeu e do NIST estão mais perto do segundo.

A leitura desta aula, que não substitui a do jurídico, é a seguinte ordem de preferência. Primeiro, não coloque o dado pessoal no evento. Segundo, se ele for indispensável, use a chave por pessoa e trate a destruição da chave como parte do processo, com registro e com backups incluídos. Terceiro, mantenha pronta a rotina de copiar e transformar um fluxo, porque algum dia um nome vai parar no campo de observações.

# quebre
## O replay que muda o passado
A falha da aula grita: falta um campo, e o programa para. A mais cara fica em silêncio. Acontece quando a função evoluir contém uma regra de negócio que muda com o tempo. O cofrinho rende 1% até o dia 10 e 2% depois. Os números são inventados.

```python rodar
eventos = [("rendeu", 10000, 5), ("rendeu", 10000, 15)]


def taxa_de_hoje(dia):
    return 2


def taxa_da_epoca(dia):
    return 1 if dia <= 10 else 2


def rendimento(taxa):
    return sum(base * taxa(dia) // 100 for _, base, dia in eventos)


print("Pago na época:", 100 + 200)
print("Replay com a regra de hoje:", rendimento(taxa_de_hoje))
print("Replay com a regra da época:", rendimento(taxa_da_epoca))

gravados = [("rendeu", 100, 5), ("rendeu", 200, 15)]
print("Replay do valor gravado:", sum(valor for _, valor, _ in gravados))
```

O replay com a regra de hoje devolve 400 e reescreve um pagamento que já foi feito. Fowler separa três motivos para mudar o código: funcionalidade nova, correção de defeito e regra que varia no tempo. Só o terceiro obriga o modelo a saber qual regra valia em cada data [@fowler2005]. Há duas saídas, e elas dizem coisas diferentes:

- **Guardar a regra com vigência.** O replay recalcula com a taxa do dia. Serve quando você quer poder perguntar "e se a taxa fosse outra?".
- **Guardar o resultado no evento.** O evento diz "rendeu 100", e a dobra só soma. Serve quando o valor foi comunicado, pago ou declarado, e deixou de ser conta para virar fato.

Para dinheiro que já saiu, a segunda é a mais segura. O teste para escolher é perguntar: **se o código tinha um defeito naquele dia, o que aconteceu de verdade foi o valor certo ou o valor errado?** Se a cliente recebeu o valor errado, o fato é o errado, e a correção é outro evento.

## Efeitos para fora não se repetem
Um replay que manda e-mail outra vez é o exemplo clássico. Fowler propõe que toda conversa com sistemas externos passe por uma porta que sabe se o processamento é real ou repetição [@fowler2005]. A consulta externa é mais traiçoeira do que o envio. Se o evento pediu a cotação do dólar no dia 5 e o replay acontece no dia 20, a cotação será outra. A saída é gravar a resposta recebida como parte do fato, ou consultar um serviço que responda por data.

O desenho da definição inicial evita os dois casos pela raiz: a função evoluir não fala com ninguém. O efeito externo nasce de um evento novo, processado uma vez, com a posição guardada. As peças desse caminho estão em [aula:outbox] e [aula:idem].

## A regra que não cabe em um fluxo
"Cada pessoa tem um cofrinho só" parece uma regra pequena. Com um fluxo por cofrinho, dois pedidos simultâneos criam dois fluxos diferentes. Os dois ocupam o número 1, cada um no seu, e não há conflito. O modelo de leitura que listaria os cofrinhos da pessoa está atrasado justamente nesse instante. Overeem e coautores relatam o tropeço: equipes usam o resultado de uma consulta para decidir dentro da escrita, e a consulta ainda não viu os eventos recentes [@overeem2021, p. 12].

Esse problema tem um resultado geral. Bailis e coautores perguntam quando duas partes podem decidir sem conversar e ainda assim preservar uma regra. A resposta é uma condição necessária e suficiente, que chamam de confluência da invariante: quaisquer dois estados válidos, alcançados em separado a partir de um ancestral comum, precisam continuar válidos depois de juntados [@bailis2014, teorema 1]. Se a condição falha, nenhuma implementação, por mais engenhosa, evita a coordenação.

| Regra | Operação | Pode decidir em separado? |
|---|---|---|
| Valor único | Escolher um valor específico | Não |
| Valor único | Receber um valor qualquer | Sim |
| Saldo acima de um mínimo | Somar | Sim |
| Saldo acima de um mínimo | Subtrair | Não |
| Referência a algo que existe | Inserir | Sim |
| Referência a algo que existe | Apagar o alvo | Não |

A tabela resume parte da classificação do artigo [@bailis2014, tabela 2]. "Um cofrinho por pessoa" é a primeira linha. O programa procura, para uma regra e dois conjuntos de operações, um par que cada lado aprova e que a junção reprova:

```python rodar
from itertools import product


def procurar_conflito(regra, de_a, de_b, inicio=(50, 50)):
    a, b = inicio
    for x, y in product(de_a, de_b):
        sozinhos = regra(a + x, b) and regra(a, b + y)
        if sozinhos and not regra(a + x, b + y):
            return f"conflito: {x} e {y}"
    return "nenhum conflito na amostra"


def soma_positiva(a, b):
    return a + b >= 0


def cada_um_positivo(a, b):
    return a >= 0 and b >= 0


print("Soma, retirando:   ", procurar_conflito(soma_positiva, [-60, -100], [-60, -100]))
print("Soma, guardando:   ", procurar_conflito(soma_positiva, [10, 60], [10, 60]))
print("Cada um, retirando:", procurar_conflito(cada_um_positivo, [-30, -50], [-30, -50]))
```

A terceira linha aponta uma saída de projeto. A regra sobre a soma pode ser trocada por uma cota para cada cofrinho, com as cotas somando o limite. Se cada fluxo respeita a sua cota, a soma respeita o limite, e cada fluxo volta a caber no teorema da regra. O preço é recusar alguém cuja cota acabou enquanto sobra na outra.

Para as regras que não se dividem, quatro respostas são honestas. Mudar a fronteira, com um fluxo por pessoa. Reservar o nome em uma tabela com chave única, na mesma transação do primeiro evento, se tudo estiver no mesmo banco. Aceitar a duplicidade e tratá-la depois como exceção de negócio, com um prazo e um dono. Ou reconhecer que o assunto pede uma tabela comum, e não event sourcing.

## O teste que combina com o desenho, e o que ele não vê
Como decidir e evoluir são funções, um teste de regra se escreve sem banco e sem fila: dado este histórico, quando chega este comando, então saem estes eventos. A documentação da Microsoft recomenda essa forma e lembra que ela não dispensa testes de integração para projeções, repetição de mensagens e evolução de formato, uma superfície a mais em relação a um sistema de tabelas [@azure2026].

O ponto cego desse teste é o histórico inventado. Quem escreve o "dado" escreve eventos limpos, no formato atual. Os defeitos moram em fluxos de anos atrás, com tipos que ninguém lembra. Um complemento barato é guardar, sem dado pessoal, um fluxo de cada época e exigir que o código novo chegue ao mesmo estado que o antigo. É a conversão fiel da parte anterior, aplicada a uma amostra.

## O que os estudos medem e o que eles não medem
A evidência disponível é mais fina do que a confiança dos dois lados do debate. Cinco estudos ajudam, cada um com um limite.

**Entrevistas.** Nos 19 sistemas de Overeem e coautores, nenhum voltou para o modelo de estado atual, e quase todas as pessoas disseram que não usariam event sourcing em qualquer sistema [@overeem2021, p. 5]. O primeiro dado parece um elogio, e pede cautela: as pessoas foram recrutadas em comunidades de event sourcing e se ofereceram. Quem abandonou a técnica dificilmente estava lá. Os autores reconhecem o risco de ter ouvido um grupo particular e dizem que não chegaram à saturação [@overeem2021, p. 4 e 16].

**Código.** Alongi e coautores construíram versões com e sem event sourcing de aplicações pequenas, para estudar a facilidade de observar o sistema por fora. O número de linhas cresceu 26,9% e 36,5% nos dois lados da aplicação cliente e servidor, e 93,7% na aplicação de serviços. As medidas de manutenção não mudaram de modo importante [@alongi2022, p. 2146]. O texto avisa que os casos são simples, e que em arquiteturas maiores o custo deve ser mais alto. Linhas de código medem o tamanho do trabalho, e não o valor da história guardada.

**Perguntas públicas.** Laigner e coautores leram à mão uma amostra de 628 perguntas entre mais de 8 mil. A evolução do formato dos eventos responde por 20,59% das dúvidas sobre esquema e por 5,02% do total [@laigner2024, p. 1 e 27]. Um fórum mostra onde as pessoas travam, e não com que frequência o problema ocorre em sistemas maduros.

**Repositórios.** Özkan e coautores analisaram 2.502 projetos abertos de *domain-driven design*. CQRS foi o estilo principal de 285 deles, 11,39%, atrás de camadas e de arquitetura limpa. CQRS e event sourcing aparecem com destaque entre os projetos mais ativos [@ozkan2026, p. 27 e 29]. O estilo foi atribuído por um modelo de linguagem, o event sourcing não tem contagem própria, e um projeto muito ativo pode ser uma biblioteca que ensina o padrão. O estudo mostra presença, e não resultado.

**Produção.** A equipe do OpenHands comparou por 15 dias a versão antiga e a nova do seu sistema, esta com event sourcing. Os erros atribuíveis ao sistema caíram de 78 para 30 por mil conversas [@wang2025, p. 12]. É tentador creditar a queda ao padrão. O próprio texto a atribui ao fim da comunicação por rede entre dois componentes. A versão nova mudou muitas coisas de uma vez, e a comparação não isola nenhuma. O que ela sustenta é mais modesto: naquele sistema, com fluxos curtos, gravar eventos não custou desempenho perceptível.

::: limite O que falta medir
Não encontramos nesta busca um experimento controlado que compare o custo total de manter o mesmo sistema com e sem event sourcing por vários anos. A frase "event sourcing se paga com o tempo" é, hoje, experiência profissional. Trate-a como hipótese a testar no seu contexto.
:::

## Corrigir para trás: compensar ou recalcular
::: debate Três maneiras de lidar com um fato errado
**Young** defende a reversão: o evento errado fica, e outro o desfaz. O estado final é o mesmo de quem nunca errou, e o rastro mostra que o erro existiu [@young2010, p. 31].

**Fowler** descreve também o caminho retroativo: descobrir o que teria acontecido se o evento certo estivesse no lugar, desfazendo ou refazendo a partir do ponto [@fowler2005].

**Erb** separa os dois com nomes. Retrospecção só lê o passado. Retroação muda o passado e recalcula o que veio depois, e deveria produzir um log novo, como um ramo alternativo, sem tocar no original. Ele enumera as dificuldades: decisões posteriores podem perder a validade, efeitos externos não voltam, e uma pessoa talvez nem tivesse feito o pedido se tivesse visto outro estado [@erb2020, p. 117-121].
:::

Os três têm razão em perguntas diferentes. Para o registro oficial, compense: outras pessoas já agiram com base no que estava lá. Para responder "quanto pagamos a mais por causa do defeito?", crie o ramo alternativo, compare e jogue-o fora. A diferença entre os dois resultados vira o valor de **um** evento de ajuste no registro oficial. A retroação calcula, e a compensação registra.

## A correção fica, e o nome de quem errou também
Compensar preserva o rastro. O rastro tem um autor, e quase nenhum desenho pergunta o que acontece com ele. O banco de sementes, as pessoas e os números desta cena são fictícios.

Um banco de sementes guarda 11 mil lotes em câmara fria. Cada lote é um fluxo de eventos. Em março, a tela do histórico foi aberta às instituições parceiras, com todos os campos. Veja o que mudou:

| | Antes de março | Depois |
|---|---|---|
| Correções de etiqueta registradas por mês | 26 | 9 |
| Etiquetas erradas **sem** correção, na conferência anual | 5 em 400 lotes | 14 em 400 lotes |

A diretora Clotilde pôs a primeira linha em um slide: "erros caem 65%". Em agosto chegou a segunda. O engano escondido tinha ido de 1,25% para 3,5% dos lotes conferidos. É uma amostra pequena de um lugar só, e ela aponta para uma explicação incômoda. As pessoas não passaram a errar menos. Passaram a contar menos.

### O lote 3107
Dois anos antes, Nélio trocou as etiquetas de dois feijões. Percebeu no mesmo dia e registrou a correção, como manda o método. Quarenta gramas já tinham saído para três parceiros, que foram avisados. O evento diz: `ErroDeIdentificacao, responsável: Nélio`.

Em abril, uma visitante abriu o lote e brincou: "ah, você é o Nélio do 3107". Desde então, ele anota as trocas em um caderno e conserta a etiqueta sem gravar nada. Dois colegas fazem igual. Ele também foi a Edvaldo, que mantém o sistema, e pediu: "apaga aquela linha, eu já corrigi".

Edvaldo respondeu que evento não se apaga. É verdade, e não responde ao que Nélio disse.

- **Nélio** protege o próprio nome. A correção honesta, feita no dia, virou a única coisa que os parceiros sabem dele.
- **Edvaldo** protege a promessa do log. Se reescrever uma linha a pedido, qual será o motivo para recusar a próxima?
- **Eunice**, a curadora, protege a ciência. Três parceiros plantaram aquelas sementes. Em 2031, alguém vai perguntar por que duas colheitas diferem, e a resposta está no 3107.

### O que uma cortina mostrou em uma fábrica
Ethan Bernstein acompanhou uma fábrica de celulares na China em que tudo ficava à vista, de propósito. As equipes escondiam dos supervisores as melhorias que inventavam. Quatro linhas sorteadas, contando cada turno como uma, ganharam uma cortina em volta. A produção sem defeito subiu até 10% a 15% depois da primeira semana e continuou à frente das outras 28 por cinco meses [@bernstein2012, p. 20 a 22 do manuscrito]. Repare no que a cortina **não** tirou: a produção de cada linha continuou medida, hora a hora. Saiu a plateia, e ficou o resultado.

Uma metanálise de 94 amostras sobre monitoramento eletrônico no trabalho vai na mesma direção. Ela não encontrou evidência de que ele melhore o desempenho, e o associou a mais estresse. Onde havia mais transparência sobre a vigilância e menos invasão, as atitudes eram melhores [@ravid2022]. Dessa lemos o resumo.

São uma fábrica e muitos tipos de vigilância, e nenhum deles é um log de eventos. Bernstein avisa que o lugar único é o maior limite do estudo dele [@bernstein2012, p. 40 do manuscrito]. A ponte é nossa: um histórico feito para explicar valores vira monitoramento de gente no dia em que a tela mostra o nome.

### O fato e a assinatura são dois dados
| Saída | O que se perde |
|---|---|
| Apagar o evento | a explicação de três plantios, e a palavra do log |
| Deixar como está | as correções que ninguém mais vai registrar |
| Guardar no evento o fato e um código de autoria; o nome mora em outra tabela, com acesso por motivo | trabalho de conversão, e o contato direto entre parceiro e técnico |

Eunice assinou a terceira. O evento passa a se chamar `LoteReclassificado` e diz o motivo, a data da saída, a data da correção e os parceiros avisados. No lugar do nome vai `autoria: p17`. Os 212 fluxos antigos são copiados e transformados. Pelo critério da próxima parte, nada se perde: enquanto a tabela existir, `p17` leva de volta à pessoa. Pelo mesmo motivo, `p17` continua sendo dado pessoal de quem trabalha ali, e [aula:titular] vale também para ele.

O preço ficou escrito. São três semanas de Edvaldo. A dúvida de um parceiro agora passa pela mesa de Eunice, e demora um dia a mais. E a regra não dá anonimato. Quem investiga um padrão de trocas pede o nome, diz por quê, e o pedido também vira evento. Se o padrão for de uma pessoa, a conversa é com ela, em particular.

Em novembro, as correções voltaram a 22 por mês. Pode ter sido o código, pode ter sido Clotilde, que contou em reunião por que tirou o slide. As duas coisas mudaram juntas, e ninguém ali consegue separá-las.

::: exercicio Escreva a correção que vai ficar para sempre
Você registrou 4 °C em uma câmara que estava a 14 °C, e percebeu três dias depois. Dois lotes já saíram. Escreva o evento de correção, em até cinco campos, e a mensagem a quem recebeu os lotes, em até quatro frases.
:::
::: solucao
O evento: `TemperaturaCorrigida; medição de 6/5; de 4 para 14 °C; motivo: leitura do sensor vizinho; lotes afetados: 812 e 840`. A autoria vai pelo código, como em qualquer evento.

A mensagem: "Os lotes 812 e 840 passaram até três dias a 14 °C, e não a 4 °C como informamos. O erro foi meu, na leitura do sensor. Não sabemos ainda se a germinação caiu; o teste sai no dia 20. Até lá, sugiro não plantar o lote inteiro."

**Correção, de 0 a 5.** O evento diz o valor velho, o novo e o motivo, sem adjetivo sobre a pessoa (2). Liga o erro a quem foi afetado (1). A mensagem assume a autoria diante de quem precisa dela (1) e separa o que se sabe do que falta saber (1). Perde ponto quem escreve "houve uma inconsistência".
:::

**Um degrau acima.** Uma principal inclui, na revisão de qualquer histórico permanente, a pergunta "quem aparece aqui, para quem, e até quando?". Ela a faz antes do primeiro evento, porque depois custa 212 cópias. Uma diretora olha para o próprio slide. Foi ela quem premiou a queda do número, e por cinco meses quem calava parecia melhor do que quem registrava. Antes de comemorar menos erros, ela passa a pedir a segunda linha da tabela.

## Imutável até que ponto?
Entre os 19 sistemas estudados, 8 nunca alteravam um evento, 3 permitiam cortes com cópia guardada para sempre, e 8 alteravam eventos em algumas ocasiões [@overeem2021, p. 6-7]. O dado incomoda quem ensina imutabilidade como mandamento. Ele também não é uma licença. Os autores registram que os sistemas do último grupo não atendem ao objetivo de uma trilha de auditoria completa.

Entre os extremos há uma posição defendida por um dos especialistas ouvidos na tese: a imutabilidade **funcional**. O evento pode ser reescrito, desde que a informação de negócio permaneça [@overeem2022, p. 39-40]. A ideia é útil e pede um critério, porque dizer "a informação permaneceu" custa pouco, e verificar custa muito. A conversão fiel, com volta, é um candidato: se o evento antigo pode ser recuperado do novo, nada se perdeu. Se não pode, a reescrita apagou algo, e a cópia de segurança precisa existir.

Podar o log, por espaço ou por lei, tem um custo que Erb formula sem rodeio: é sempre uma operação com perda, porque alguma reconstrução deixa de ser possível [@erb2020, p. 106]. Antes de podar, escreva qual pergunta sobre o passado você está abandonando, e quem aceitou. Kleppmann acrescenta quando o espaço vira problema: um conjunto pequeno de dados, alterado o tempo todo [@kleppmann2017, p. 463]. A posição de um ônibus a cada cinco segundos é má candidata a história eterna.

# agora
Tente cada um no papel antes de abrir a solução. Eles sobem de dificuldade.

::: exercicio Duas datas, duas respostas
Um cofrinho tem três eventos: guardou 200 (aconteceu no dia 1, gravado no dia 1), retirou 50 (aconteceu no dia 4, gravado no dia 6) e guardou 30 (aconteceu no dia 5, gravado no dia 5). Qual era o saldo no dia 5 segundo o que o banco sabia no dia 5? E segundo o que se sabe hoje?
:::

::: solucao
No dia 5, o banco conhecia os eventos gravados até ali: 200 e 30. O saldo mostrado era **230**. Hoje se conhecem todos, e os três aconteceram até o dia 5: 200 menos 50 mais 30 dá **180**. Se uma retirada de 220 foi autorizada no dia 5, a decisão estava certa com a informação da época. A pergunta seguinte é de negócio: quem assume a diferença?
:::

::: exercicio De quantos em quantos eventos
Gravar uma foto custa 800 unidades, reaplicar um evento custa 2, e cada evento gravado provoca 2 cargas do fluxo. Calcule o intervalo ideal e o custo por evento. Depois diga o que muda se a foto ficar quatro vezes mais barata.
:::

::: solucao
$N^* = \sqrt{2 \cdot 800 / (2 \cdot 2)} = \sqrt{400} = 20$. O custo é $800/20 + 2 \cdot 2 \cdot 19/2 = 40 + 38 = 78$ por evento. Com a foto a 200 unidades, $N^* = \sqrt{100} = 10$, e o custo cai para $20 + 18 = 38$. A foto ficou quatro vezes mais barata, e o intervalo caiu pela metade, e não a um quarto: é o efeito da raiz.
:::

::: exercicio A conversão que não existe
O evento antigo diz "o saldo passou a ser $x$". O novo deve dizer "o saldo mudou em $d$". Mostre que nenhuma função que olhe um evento por vez faz essa conversão. O que resolveria?
:::

::: solucao
As funções evoluir são $f_1(s, x) = x$ e $f_2(s, d) = s + d$, com a mesma unidade, e portanto $\varphi(s) = s$. A condição de um passo pede $x = s + u(x)$ para todo $s$. Com $s = 0$, sai $u(x) = x$. Com $s = 1$, sai $u(x) = x - 1$. As duas não podem valer juntas.

Isso derruba a condição do passo. Falta ver que a própria fidelidade falha. Considere as histórias $\langle 5 \rangle$ e $\langle 3, 5 \rangle$, começando em zero. As duas terminam em 5. A nova precisa ter $u(5) = 5$ pela primeira e $u(3) + u(5) = 5$ pela segunda, com $u(3) = 3$ pela história $\langle 3 \rangle$. Daria $8 = 5$.

A saída é uma conversão com memória, que percorre o fluxo na ordem e calcula $d = x - s$ a partir do saldo anterior. Ela funciona na leitura do fluxo inteiro e não funciona para quem lê do meio, o que afeta snapshots e consumidores. Por isso, nesse caso, copiar e transformar uma vez costuma ser melhor.
:::

::: exercicio Duas versões certas e uma regra quebrada
O banco promete que a soma dos dois cofrinhos de uma pessoa nunca fica negativa, e permite que um deles fique. É o exemplo que Berenson e coautores usaram em 1995 para mostrar uma anomalia de bancos de dados, a escrita enviesada [@berenson1995, p. 9 do PDF]. Cada cofrinho é um fluxo com número esperado. Construa uma execução em que nenhum conflito acontece e a promessa é quebrada. Depois proponha dois consertos e diga o preço de cada um.
:::

::: solucao
Os dois cofrinhos têm 50. O pedido A lê os dois, soma 100 e retira 100 do primeiro. O pedido B lê os dois ao mesmo tempo, soma 100 e retira 100 do segundo. A grava o evento 2 no primeiro fluxo, e B grava o evento 2 no segundo. Nenhum número foi disputado. A soma final é $-50 + (-50) = -100$.

O teorema da regra não foi contrariado: ele exige que a decisão dependa de um fluxo só, e aqui ela leu dois e protegeu um.

**Conserto 1:** um fluxo por pessoa, com os dois cofrinhos dentro. A regra passa a caber no teorema. O preço é o conflito entre operações que antes não se tocavam.

**Conserto 2:** cada retirada confere também o número do fluxo que só foi lido, na mesma transação. O preço é que os dois fluxos precisam morar no mesmo banco, o que limita a divisão dos dados.
:::

::: exercicio Quando inserir no passado custa uma soma
**(a)** Prove que, se $f(s, e) = s + v(e)$, em que a soma é associativa e comutativa, inserir um evento em qualquer posição da história dá o mesmo estado que acrescentá-lo no fim. **(b)** Troque a função por $f(s, e) = \max(0, s + v(e))$, em que o saldo nunca passa de zero para baixo. Mostre com um contraexemplo que o resultado de (a) deixa de valer. **(c)** Diga o que isso muda na escolha de como tratar um evento atrasado.
:::

::: solucao
**(a)** Pela definição, $F(s_0, \langle e_1, \dots, e_n \rangle) = s_0 + v(e_1) + \dots + v(e_n)$: a indução é imediata, porque cada passo soma um termo. Com o evento $e$ inserido depois da posição $k$, a soma tem os mesmos termos em outra ordem. Associatividade e comutatividade permitem levar $v(e)$ para o fim. Logo os dois estados são iguais a $F(s_0, h) + v(e)$, e o trabalho é uma soma, sem reler nada.

**(b)** Comece em 0 com os valores $-5$ e $+10$. O primeiro passo dá $\max(0, -5) = 0$, e o segundo dá 10. Acrescente $+5$ no fim: 15. Insira $+5$ no começo: 5, depois 0, depois 10. Resultados 15 e 10.

**(c)** No caso (a), o evento atrasado entra no fim com a data certa, e o estado atual fica correto na hora. No caso (b), é preciso reaplicar tudo a partir do ponto de inserção. O corte em zero descarta informação, e a ordem passa a importar. Uma equipe que conhece essa diferença procura guardar o estado em uma forma que só soma, por exemplo o total guardado e o total retirado em separado, e aplica o corte na hora de mostrar.
:::

::: exercicio Decidir junto ou separado
Para cada regra, diga se dois fluxos podem decidir sem conversar, e dê um contraexemplo ou um argumento. **(a)** Nenhum curso passa de 40 inscrições, e cada balcão tem um fluxo próprio. **(b)** Todo recibo tem um número diferente. **(c)** Os recibos são numerados de 1 em 1, sem buraco. **(d)** Toda inscrição aponta para um curso que existe, e cursos nunca são apagados.
:::

::: solucao
**(a)** Não. Com 39 inscrições, cada balcão aceita uma e chega a 40, válido. Juntos, são 41. Cotas por balcão resolvem, com o preço de recusar em um enquanto sobra no outro.

**(b)** Sim, se a regra aceita qualquer número. Cada balcão usa uma faixa ou um prefixo próprio, e a junção não repete.

**(c)** Não. Os dois balcões partem de 7 e emitem o 8. Se um deles usar o 9 por precaução, a sequência dele fica com um buraco, inválida sozinha. A exigência de não ter buraco é o que obriga a coordenar, e vale perguntar à área fiscal se ela é mesmo exigida.

**(d)** Sim. Cada lado válido já tem o curso, e juntar só acrescenta. Se cursos pudessem ser apagados, um balcão apagaria enquanto o outro inscreve.
:::

::: exercicio Repetir com a versão nova
Um fluxo gravou as respostas de dois pedidos: cotação e código. A versão nova do programa consulta também o limite da cliente, **entre** os dois. O sistema lê as respostas gravadas por ordem, e não por nome. **(a)** O que acontece ao repetir uma execução antiga? **(b)** Ler por nome resolve? **(c)** Proponha uma regra de equipe que evite o problema.
:::

::: solucao
**(a)** O programa novo faz o segundo pedido, "limite", e recebe a segunda resposta gravada, que é o código. Não há erro: um número entra no lugar de outro. É o pior tipo de falha desta aula.

**(b)** Em parte. Por nome, o código é achado, e o limite não. O sistema percebe a falta, e isso já é melhor. Mas consultar o limite **agora** para uma execução de meses atrás mistura épocas. O teorema da repetição não se aplica, porque o programa mudou.

**(c)** Marque cada execução com a versão do programa em que começou e termine-a naquela versão. Quando for preciso mudar no meio, grave a própria mudança como um pedido: "esta execução usa a regra nova?", com resposta gravada. Execuções antigas têm a resposta "não" e continuam fiéis.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em projetos abertos que usam event sourcing, como os formatos de evento mudam ao longo do tempo, e qual das cinco técnicas aparece em cada mudança?

**Método.** Escolha de 10 a 20 repositórios públicos com histórico de pelo menos dois anos. Extraia do git cada alteração nas classes de evento. Classifique cada uma pelas dezessete operações da tese de Overeem [@overeem2022, tabela 2.1] e registre a técnica usada. Duas pessoas classificam uma amostra em separado, e você relata a concordância.

**Ameaças à validade.** Projeto aberto pode ser demonstração sem dado de produção, e então ninguém precisa converter nada. Exclua os que não mostram sinal de uso real e diga como decidiu. A busca por nome de biblioteca favorece certas linguagens.

**O que o resultado permite dizer.** A frequência de cada operação naquela amostra, e se as mudanças entre fluxos, que a conversão na leitura não alcança, são raras ou comuns.

# lembrar
## Como decidir se o histórico é o estado
As obras lidas não oferecem uma regra numérica. A tabela abaixo é uma síntese desta aula, para conduzir a conversa.

| Pergunta | Aponta para event sourcing | Aponta para estado com trilha |
|---|---|---|
| Alguém age sobre o passado? | Recalcula, contesta ou explica valores | Só consulta quem mudou o quê |
| O vocabulário está maduro? | As pessoas do negócio já nomeiam os eventos | Os nomes mudam a cada mês |
| A regra cabe em um fluxo? | Quase sempre | Muitas regras cruzam entidades |
| O dado pessoal pode ficar fora? | Sim, por referência | Está no centro do registro |
| Quem mantém os formatos antigos? | Há equipe estável | O time troca a cada projeto |

Duas respostas na coluna da direita já pedem uma conversa séria. A orientação da Microsoft vai na mesma direção: para a maior parte dos sistemas, e das partes de um sistema, o modelo tradicional atende, e a migração de ida ou de volta é cara [@azure2026].

## Quando não compensa, com o que os dados permitem dizer
A ausência de um estudo comparativo não obriga ninguém a decidir no escuro. Cinco situações pesam contra, cada uma com um tipo de apoio diferente.

1. **O passado tem uma pergunta só, e ela é "quanto era?".** Uma tabela com versões mantidas pelo banco responde, e é recurso padronizado desde 2011 [@kulkarni2012, p. 38]. *Apoio: norma.*
2. **As regras cruzam entidades e não se dividem.** A coordenação volta por outra porta, e o benefício do fluxo independente some [@bailis2014, teorema 1]. *Apoio: prova.*
3. **O domínio ainda muda de nome.** Praticantes relatam que evento gravado cedo demais vira conversão para sempre [@overeem2021, p. 13]. *Apoio: experiência relatada.*
4. **O dado pessoal é o próprio registro.** Um prontuário ou um cadastro não cabe em "guarde fora do evento". A loja continua possível, e todo o cuidado da parte anterior passa a ser obrigatório. *Apoio: leitura da lei e das orientações.*
5. **A equipe é pequena e passageira.** O estudo de código mostra de 27% a 94% mais linhas em aplicações pequenas [@alongi2022, p. 2146]. Em um sistema pequeno, isso é uma fração grande do trabalho. *Apoio: dois casos.*

Desempenho não está na lista. As medições encontradas não o apontam como obstáculo em fluxos curtos, e o custo de gravar é baixo. Quem recusa event sourcing "porque é lento" recusa pelo motivo errado, e costuma estar pensando na releitura de fluxos longos ou na reconstrução de telas.

## Um desacordo que muda o cronograma
::: debate Começar com eventos ou chegar a eles
**Fowler (2005)** escreve que é muito difícil encaixar depois os modelos paralelos e os eventos retroativos em um sistema que não nasceu com event sourcing. Se há chance razoável de precisar deles, vale construir desde já [@fowler2005].

**Praticantes ouvidos em 2021** dizem o contrário. Um deles prefere começar sempre sem event sourcing e só adotá-lo quando o modelo do domínio inspira confiança. Outro trata o conhecimento maduro do domínio como pré-requisito [@overeem2021, p. 7 e 13].
:::

A divergência diminui quando se vê o que cada um teme. Fowler teme perder a história que ninguém guardou. Os praticantes temem gravar para sempre uma história mal contada. Uma posição intermediária, que é sugestão desta aula, atende aos dois: comece com tabelas de estado e grave desde o primeiro dia, na mesma transação, um registro de fatos de negócio com data de acontecimento e de gravação. Enquanto o vocabulário amadurece, esse registro é uma trilha. Se ele provar valor, pode ser promovido a fonte da verdade, e o passado já estará lá.

## O que continua em aberto
::: aberto Evoluir eventos que atravessam equipes
**Por que está aberto.** Laigner e coautores não encontraram modo sistemático de administrar mudanças de esquema de eventos entre microsserviços e classificam o suporte automático como um problema aberto e complexo [@laigner2024, p. 27].

**Como investigar.** Tome o critério da conversão fiel e escreva uma ferramenta que receba as duas funções evoluir e procure contraexemplos a cada mudança proposta. Compare com as regras de compatibilidade por campo, que os formatos de serialização já oferecem. **Dado:** mudanças reais de repositórios abertos, com defeitos plantados. **Ameaça:** defeito plantado pode ser mais fácil de achar do que defeito verdadeiro.

**O que mudaria a conclusão.** Se as regras por campo pegarem quase todos os defeitos, o critério semântico não paga o próprio custo.
:::

::: aberto Repetir com segurança para auditar
**Por que está aberto.** O mesmo estudo mostra pessoas tentando reproduzir o comportamento passado a partir de eventos e conclui que a tecnologia atual dá apoio insuficiente para isso [@laigner2024, p. 31-32].

**Como investigar.** Meça, em um sistema de teste, quantas execuções repetidas divergem da original quando se controlam, uma por vez, as fontes de variação: relógio, consulta externa, ordem entre fluxos e versão da regra. **Ameaça:** um sistema de teste tem menos fontes de variação do que um real, e o resultado é um piso.
:::

::: aberto Esquecer sem destruir a prova
**Por que está aberto.** Schwarzkopf e coautores propõem que o próprio banco propague a retirada dos dados de uma pessoa a tudo o que derivou deles, e listam dificuldades que ficam para a pesquisa, como o dado que pertence a mais de uma pessoa [@schwarzkopf2019, seções 2.1 e 2.3]. Em um registro contábil, soma-se a obrigação de conservar.

**Como investigar.** Escolha um fluxo fictício com transferências entre duas pessoas, elimine uma delas pelos três desenhos desta aula e meça o que ainda permite reidentificá-la. **Ameaça:** a medida depende dos dados auxiliares que o investigador imagina, e a ausência de reidentificação não prova anonimato.
:::

::: aberto Mudar o passado em um sistema distribuído
**Por que está aberto.** Erb mostra a retroação em um serviço isolado, com uma linha do tempo única. Para um sistema com muitos logs, trabalho paralelo e não determinismo, ele deixa como pesquisa futura a execução e também a explicação do resultado a quem programa [@erb2020, p. 258].

**Como investigar.** Tome dois serviços fictícios, altere um evento no primeiro e classifique o que acontece com cada evento do segundo: continua válido, muda de valor ou perde o sentido. Compare com a classificação feita por pessoas do negócio. **Ameaça:** a relação de causa que o sistema registra não inclui o que uma pessoa viu na tela antes de agir.
:::

::: aberto Mudar o evento e a tela ao mesmo tempo
**Por que está aberto.** Overeem aponta a interação entre a mudança de formato na loja de eventos e a dos bancos derivados como tema novo, que pede mais estudo [@overeem2022, p. 182].

**Como investigar.** Parta de um conjunto de mudanças de evento e meça que fração pode ser absorvida só na projeção, sem tocar no evento. Dois dos três especialistas da tese dizem que são muitas [@overeem2022, p. 40]. **O que mudaria a conclusão:** se forem quase todas, a discussão sobre técnicas de conversão importa menos do que parece.
:::

O que faria esta aula mudar de posição? Um estudo que acompanhasse pares de sistemas semelhantes por anos e mostrasse que o custo de manter formatos antigos é menor do que se teme, ou uma ferramenta que tornasse a conversão fiel verificável no dia a dia. Até lá, o event sourcing se justifica por uma pergunta do negócio sobre o passado, em um limite pequeno, com uma pessoa responsável por ler o que já foi escrito.
