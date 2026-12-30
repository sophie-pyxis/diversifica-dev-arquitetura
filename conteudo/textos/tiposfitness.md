# ideia
## Uma classificação serve quando muda o que você faz
Dar nome a tipos ocupa bem uma aula e pode não servir para nada. O teste é este: se você trocar o rótulo de uma verificação, alguma decisão muda? Se nada muda, o rótulo é enfeite. As três perguntas da aula passam no teste, porque cada uma mexe em uma coisa concreta.

| pergunta | respostas | o que ela decide |
|---|---|---|
| **escopo**: olha uma característica em um ponto, ou várias juntas? | atômica, holística | onde pôr o instrumento e quem procura a causa |
| **momento**: quando roda? | acionada, temporal, contínua | quanto tempo o defeito fica escondido |
| **limite**: é fixo ou acompanha o contexto? | fixo, dinâmico | o que acontece quando o sistema cresce |

Convém dizer de onde vêm os nomes. Eles são do livro de Ford, Parsons, Kua e Sadalage, que é pago e que não lemos. A página aberta de exercícios confirma que os autores trabalham com várias dimensões, e cita três: contexto, cadência e escopo [@katas]. A página do capítulo na editora recusou a leitura. As definições abaixo, portanto, são **da aula**, escritas para poderem ser conferidas.

::: definicao Verificação e os seus três eixos
Uma verificação é um conjunto $(O, D, L)$. $O$ é a lista do que ela observa. $D$ é o conjunto de instantes em que roda. $L$ é a regra que transforma o observado em passa ou falha.

- É **atômica** se $O$ contém uma medida de uma peça, e **holística** se contém medidas de várias peças ou de várias características ao mesmo tempo.
- É **acionada** se $D$ é definido por acontecimentos, como uma mudança; **temporal** se é definido pelo calendário; **contínua** se o intervalo entre dois instantes é pequeno perto do tempo em que o defeito causa estrago.
- Tem limite **fixo** se $L$ não usa nada além de $O$ e de um número escrito à mão, e **dinâmico** se usa também o contexto, como a carga ou o passado recente.
:::

Repare na definição de contínua. "O tempo todo" não existe: todo monitor mede de tantos em tantos segundos. Medir uma vez por dia é contínuo para um certificado que vence em 40 dias. Para uma fraude que esvazia uma conta em dois minutos, medir de hora em hora é quase nunca. **O nome depende do defeito**, e não da ferramenta.

## Duas palavras "estático" que não se conversam
Uma confusão atrapalha quase toda conversa sobre o assunto. "Estático" aparece em dois sentidos.

- **Análise estática** é a que lê o programa sem executar. O oposto é a análise dinâmica, que executa e observa.
- **Limite estático**, ou fixo, é o que não muda com o contexto. O oposto é o limite dinâmico.

Os dois se combinam de todas as formas. Conferir imports é análise estática com limite fixo: zero. "O número de imports não pode crescer mais que o número de módulos" é análise estática com limite dinâmico. "Responder em até 400 milissegundos" é análise dinâmica com limite fixo.

O primeiro sentido traz um limite que nenhum ajuste remove. Michael Ernst resumiu a diferença: a análise estática raciocina sobre **todas** as execuções possíveis, e para dar conta abre mão de detalhe; a dinâmica vê **com exatidão** as execuções que aconteceram, e nada garante que as próximas sejam parecidas [@ernst2003, p. 24-25]. A primeira pode acusar o que nunca vai acontecer. A segunda pode calar sobre o que ainda não aconteceu. A aula anterior, [aula:fitness], prova por que a primeira nunca será perfeita. Esta aqui cuida mais da segunda.

## Uma divisão mais velha: o que dá para desmentir a tempo
Em 1985, Bowen Alpern e Fred Schneider deram forma exata a uma ideia de Leslie Lamport. Toda propriedade do comportamento de um programa é a combinação de duas espécies [@alpern1985, p. 181]:

- **Segurança**: "nada de ruim acontece". Quando falha, existe um instante em que falhou, e nada do que venha depois conserta.
- **Vivacidade**: "algo de bom acaba acontecendo". Enquanto não acontece, ainda pode acontecer.

A palavra "segurança" aqui não tem relação com invasores. E a divisão tem uma consequência dura para quem monitora.

::: teorema Nenhum monitor desmente um "vai acontecer" sem prazo
Considere a regra "toda ouvinte que pede um programa acaba recebendo". Nenhuma verificação que observe só o que já aconteceu consegue, em algum momento, afirmar com certeza que a regra foi violada.
:::

::: demonstracao
Tome qualquer instante e tudo o que foi observado até ele. Imagine a continuação em que o programa pedido chega no segundo seguinte, e todos os outros também. Essa continuação é compatível com o observado e cumpre a regra. Logo o que foi observado não prova a violação. Como o instante era qualquer, isso vale sempre.
:::

O remédio cabe em duas palavras: **ponha prazo**. "Toda ouvinte recebe em até 5 segundos" tem um instante de falha, e um monitor a pega. Schneider mostrou, em 2000, que um mecanismo que só observa a execução e a interrompe consegue impor apenas propriedades de segurança [@schneider2000, p. 35], e que a disponibilidade vira uma delas quando se fixa um tempo máximo de espera. Quando alguém escrever "o sistema se recupera", pergunte em quantos minutos. Sem isso, a regra é um desejo, e nenhum tipo de verificação a salva.

## Os eixos não são independentes
Três perguntas, com duas, três e duas respostas, dão doze combinações. No papel, todas existem. Na prática, umas puxam as outras.

- O que é **holístico** costuma ser caro e lento, então dificilmente roda a cada mudança. Vai para o calendário ou para a produção.
- O que é **acionado** precisa responder depressa e igual toda vez. Isso favorece medida atômica e limite fixo.
- O que é **contínuo** vê carga de verdade, que varia. Isso pede limite que acompanhe o contexto.

São tendências, e não leis. Uma jornada inteira pode rodar a cada mudança se for curta. A consequência útil é outra: se todas as suas verificações estão no mesmo canto da tabela, as que faltam são previsíveis. A maioria das equipes tem muitas atômicas, acionadas e fixas. O que escapa é o que surge na soma, com o tempo ou com o crescimento.

```svg alt="Cubo aberto em seis casas: linhas atômica e holística; colunas acionada, temporal e contínua; a casa atômica e acionada está cheia de pontos, e as outras quase vazias" legenda="Cada ponto é uma verificação de uma equipe imaginária. Marque as suas. As casas vazias mostram onde um defeito pode morar sem ser visto."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="144" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">acionada</text><text x="242" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">temporal</text><text x="340" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">contínua</text><text x="8" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">atômica</text><rect x="98" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="294" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="8" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">holística</text><rect x="98" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="196" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="294" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><circle cx="112" cy="54" r="5" fill="#facc15"/><circle cx="129" cy="54" r="5" fill="#facc15"/><circle cx="146" cy="54" r="5" fill="#facc15"/><circle cx="163" cy="54" r="5" fill="#facc15"/><circle cx="180" cy="54" r="5" fill="#facc15"/><circle cx="112" cy="72" r="5" fill="#facc15"/><circle cx="129" cy="72" r="5" fill="#facc15"/><circle cx="146" cy="72" r="5" fill="#facc15"/><circle cx="163" cy="72" r="5" fill="#facc15"/><circle cx="180" cy="72" r="5" fill="#facc15"/><circle cx="112" cy="90" r="5" fill="#facc15"/><circle cx="129" cy="90" r="5" fill="#facc15"/><circle cx="146" cy="90" r="5" fill="#facc15"/><circle cx="163" cy="90" r="5" fill="#facc15"/><circle cx="180" cy="90" r="5" fill="#facc15"/><circle cx="112" cy="108" r="5" fill="#facc15"/><circle cx="129" cy="108" r="5" fill="#facc15"/><circle cx="218" cy="80" r="5" fill="#facc15"/><circle cx="238" cy="96" r="5" fill="#facc15"/><circle cx="318" cy="76" r="5" fill="#facc15"/><circle cx="338" cy="92" r="5" fill="#facc15"/><circle cx="326" cy="100" r="5" fill="#facc15"/><circle cx="340" cy="180" r="5" fill="#facc15"/><text x="144" y="184" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="242" y="184" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">onde não há ponto, o defeito mora sem ser visto</text></svg>
```

## "Acionada" por qual acontecimento?
A palavra parece clara até se perguntar o que conta como mudança. A maioria das esteiras acorda com uma só: alguém alterou o código. Há pelo menos outras quatro.

- **Configuração.** Um endereço, um limite, uma chave de liga e desliga. Muda o comportamento e, em muitas equipes, não passa por esteira nenhuma.
- **Dado.** Uma tabela de preços nova, um cadastro com um país que ninguém previu.
- **Dependência.** Uma biblioteca publicou outra versão, e a sua receita aceita qualquer uma.
- **Infraestrutura.** O fornecedor trocou a máquina, a região ou a versão do banco.

Para cada uma, a pergunta é a mesma: quando isto muda, alguma verificação acorda? Se a configuração vai ao ar por uma tela, sem passar por lugar nenhum, a rádio tem uma porta dos fundos na sua arquitetura. A verificação acionada mais útil de uma equipe costuma ser uma que ela já tem, ligada a um acontecimento que ela esquecia.

## O que fica com as vizinhas
Como escrever uma regra, testá-la e combinar a resposta está em [aula:fitness]. Cinco regras prontas estão em [aula:cincofitness]. De onde vem o número do limite é assunto de [aula:atributos]. O limite que vira meta e é burlado está em [aula:goodhart], e quanto risco se aceita, em [aula:apetite].

# imagine
## O painel do carro também tem lâmpadas que queimam
**Onde acerta.** Pneu, teste na estrada, luz do painel e revisão pegam defeitos diferentes. Quem só confere o pneu não descobre que o carro puxa para a direita a 100 por hora. Quem só espera a luz descobre tarde.

**Onde engana.** No carro, o fabricante já escolheu o que cada luz vigia, depois de décadas de defeitos. No seu sistema, ninguém escolheu. O painel vem vazio, e a tentação é encher de luzes que a ferramenta oferece de graça.

**O que esconde.** Ao girar a chave, o painel acende todas as luzes por um segundo. É um teste das próprias lâmpadas: se a do óleo não acendeu, você sabe que o silêncio dela não quer dizer nada. Poucos monitores de software fazem isso. Um dos casos desta aula custou os dados de 145 milhões de pessoas porque um aparelho de vigia estava apagado havia meses, e ninguém notou a diferença entre "tudo bem" e "não estou olhando".

# preveja
## Achamos que verificar mais vezes é verificar melhor
No exemplo da aula, a verificação acionada rodou nos dias 3, 10 e 55. Suponha que a equipe tenha uma semana animada e rode seis vezes: nos dias 2, 3, 4, 5, 6 e 55. É o dobro. O defeito vai ficar menos tempo escondido?

```python rodar
def espera_media(dias, fim):
    total = 0
    for defeito in range(1, fim + 1):
        achou = next(d for d in dias if d >= defeito)
        total += achou - defeito
    return total / fim


agendas = {
    "acionada, 3 vezes": [3, 10, 55],
    "acionada, 6 vezes": [2, 3, 4, 5, 6, 55],
    "a cada 15 dias": [15, 30, 45, 60],
    "todo dia": list(range(1, 61)),
}
for nome, dias in agendas.items():
    media = espera_media(dias, 55)
    pior = max(b - a for a, b in zip([0] + dias, dias)) - 1
    print(f"{nome:18} média {media:4.1f}  pior {pior:2}")
```

Ficou **mais**. A espera média subiu de 18 para 21 dias. As cinco primeiras rodadas se amontoaram onde quase não havia o que achar, e o buraco até o dia 55 cresceu. A verificação de 15 em 15 dias rodou quatro vezes e venceu as duas com folga.

A intuição conta as rodadas. O defeito olha para os **buracos**. A parte "Veja rodar" prova a fórmula.

## Achamos que "contínuo" é o tipo de luxo
Se dá para olhar o tempo todo, por que olhar menos? A equipe de confiabilidade do Google faz a conta de um alarme desses. A promessa é 99,9% de sucesso em 30 dias, e o alarme toca sempre que a taxa de falha passa de 0,1% em uma janela de 10 minutos. Ele pega tudo que importa. Pode também tocar **144 vezes por dia**, todos os dias, sem que a promessa seja quebrada [@srealerta].

Olhar mais traz mais ocasiões de se enganar. O tipo contínuo cobra em dinheiro de máquina e, muito mais, em gente acordada à toa.

## Achamos que muitas verificações boas somam confiança
Cada regra da esteira erra raramente: uma vez em cem, digamos, acusa sem motivo. A equipe tem trinta. Quando a esteira fica vermelha, qual é a chance de haver um defeito de verdade? Suponha que 5 em cada 100 mudanças tragam um defeito, e que as regras o peguem em 90% dos casos.

```python rodar
def vermelho(engano, regras):
    return 1 - (1 - engano) ** regras


def crer(engano, regras, defeito=0.05, acha=0.9):
    falso = vermelho(engano, regras)
    certo = defeito * (acha + (1 - acha) * falso)
    return certo / (certo + (1 - defeito) * falso)


print("engano por regra  regras  vermelho à toa  é defeito")
for engano in [0.001, 0.01, 0.05]:
    for regras in [5, 30]:
        v = vermelho(engano, regras)
        c = crer(engano, regras)
        print(f"{engano:16.1%} {regras:7} {v:15.1%} {c:10.0%}")
```

Com 1% de engano e 30 regras, uma em cada quatro mudanças **boas** fica vermelha. E o vermelho quer dizer defeito em 16% das vezes. As pessoas aprendem a apertar "rodar de novo", e aprendem certo: na maioria das vezes, era engano.

Isso tem medida em empresas grandes. No Google, em um período de quinze meses, 1,6 milhão de testes falhavam por dia em média, e 4,56% dessas falhas vinham de testes que passam e falham sem que nada tenha mudado [@luo2014, p. 643]. A resposta usual, rodar dez vezes e aceitar uma passagem, esconde também o defeito que só aparece às vezes.

A conta supõe que as regras errem de forma independente, e os 5% são inventados. O que fica é o formato: **o engano de cada regra se multiplica pelo número de regras**. Dobrar as regras sem reduzir o engano piora a esteira.

::: limite O que o estudo dos testes instáveis mostra
Qingzhou Luo e colegas leram 201 consertos em 51 projetos da fundação Apache. Três causas respondem por 77% dos casos classificados: espera mal feita, simultaneidade e ordem entre testes. E 78% eram instáveis **desde o dia em que foram escritos** [@luo2014, p. 644-646]. A amostra só tem os casos que alguém consertou. Os que foram abandonados podem ser diferentes.
:::

## Achamos que peças verdes fazem um sistema verde
É o engano da parte "Quebre de propósito", e ele tem versões menos óbvias que a soma dos tempos. Imagine três serviços em fila. Cada um, quando não recebe resposta, tenta de novo, até **três vezes**. Três tentativas é um número prudente, e a regra atômica aprova os três serviços.

O último da fila cai. O primeiro tenta três vezes. Cada tentativa faz o segundo tentar três. Cada uma dessas faz o terceiro tentar três. O serviço doente, que precisava de descanso, recebe $3 \times 3 \times 3 = 27$ pedidos para cada pessoa que apertou o botão. Nenhuma regra foi quebrada. A propriedade ruim mora na **combinação**, e só uma verificação que olhe a combinação a encontra.

# rodar
## A conta dos buracos
O programa de "Preveja" mostrou que rodar mais vezes pode piorar. Eis a razão exata.

::: teorema A espera cresce com o quadrado do buraco
Uma verificação roda em instantes separados por intervalos $g_1, g_2, \dots, g_n$, que somam $S$. Um defeito aparece em um instante qualquer desse período, todos igualmente prováveis. O tempo médio até a próxima verificação é
$$ E = \frac{g_1^2 + g_2^2 + \dots + g_n^2}{2\,S} $$
Para $n$ e $S$ dados, $E$ é o menor possível quando todos os intervalos são iguais, e aí vale $S/(2n)$.
:::

::: demonstracao
A chance de o defeito cair no intervalo $i$ é $g_i/S$: intervalos longos pegam mais defeitos. Caindo ali, a espera até o fim do intervalo é em média $g_i/2$. Somando, $E = \sum_i \frac{g_i}{S}\cdot\frac{g_i}{2}$, que é a fórmula.

Para a segunda parte, escreva $g_i = S/n + d_i$, com $\sum_i d_i = 0$. Então $\sum_i g_i^2 = S^2/n + \sum_i d_i^2$. O segundo termo é zero quando os intervalos são iguais e positivo em qualquer outro caso. Dividindo $S^2/n$ por $2S$, sai $S/(2n)$.
:::

Com os dias da aula, os intervalos são 3, 7 e 45, e $E = (9 + 49 + 2025)/110 \approx 18{,}9$. O programa deu 18,4 porque conta dias inteiros. Quase todo o valor vem de um termo só, o 45 ao quadrado. **Um buraco grande manda na média.**

A consequência para a rádio: a verificação acionada tem o ritmo da equipe, e o ritmo da equipe tem férias, festas e meses parados. Para defeitos que nascem do tempo, o calendário vence mesmo rodando menos. Uma tarefa agendada que falha em silêncio devolve o problema, porque cria um buraco que ninguém vê.

## O intervalo entre dar para ver e dar problema
Nem todo defeito faz estrago na hora em que nasce. Entre o momento em que já **dá para notar** e o momento em que **quebra**, passa um tempo. A engenharia de manutenção chama isso de tempo de atraso, e voltaremos a ela no fim. Chame-o de $H$.

::: teorema A chance de pegar antes da quebra
Um defeito fica visível em um instante qualquer e quebra o sistema $H$ depois. Uma verificação sem engano roda a cada $T$. A chance de ela o encontrar antes da quebra é $H/T$ quando $H < T$, e é certeza quando $H \ge T$.
:::

::: demonstracao
Meça o tempo desde o instante em que o defeito fica visível até a próxima verificação. Como o defeito aparece em um ponto qualquer do intervalo, essa espera é igualmente provável entre $0$ e $T$. A verificação chega a tempo se a espera for menor que $H$. Se $H < T$, a fração dos casos é $H/T$. Se $H \ge T$, toda espera serve.
:::

| defeito | tempo de atraso | verificação diária pega | para ter certeza |
|---|---|---|---|
| certificado, visível 30 dias antes | 30 dias | sempre | a cada 30 dias |
| disco que enche em 2 dias | 2 dias | sempre | a cada 2 dias |
| fila que transborda em 3 horas | 3 horas | 1 vez em 8 | a cada 3 horas |
| chave publicada por engano, usada em 10 minutos | 10 minutos | 1 vez em 144 | impedir antes |

Os tempos são exemplos. A tabela responde à pergunta "de quanto em quanto tempo?" sem palpite: meça $H$ e rode com intervalo menor. A última linha mostra quando desistir de descobrir. Se o atraso é menor que o tempo de uma pessoa ler o aviso e agir, nenhuma frequência salva, e a única verificação útil é a que barra antes.

## Conferir antes de vencer
Achar o certificado vencido, mesmo no próprio dia, já é tarde. A rádio decidiu avisar 30 dias antes. O que essa regra garante?

Se o aviso deve sair com $A$ dias de antecedência e a verificação roda a cada $T$ dias, o primeiro aviso sai com, no mínimo, $A - T$ dias de folga. Com $A = 30$ e $T = 15$, sobram pelo menos 15 dias. Se o conserto leva $C$ dias, contando a pessoa de férias, a conta que precisa fechar é

$$ A - T \ge C $$

A desigualdade mostra uma troca: rodar com mais frequência vale o mesmo que avisar mais cedo. E ela vai ficar mais apertada. O fórum que reúne navegadores e emissores de certificados aprovou, em 2025, um calendário que reduz a validade máxima de 398 para **47 dias** até março de 2029 [@cabforum2025]. Com um certificado de 47 dias e aviso com 30 de antecedência, o alarme passa a tocar 17 dias depois de cada troca e não para mais. A regra de hoje vira ruído sem ninguém ter mexido nela. Um limite fixo envelhece também assim, quando o mundo muda o tamanho das coisas.

A saída não está em ajustar o 30. Com 47 dias, a troca precisa ser automática, e a verificação muda de pergunta: "a última troca automática deu certo?".

## Em que ordem rodar o que é acionado
A cada mudança, as verificações rodam em fila, e a primeira que falha encerra. A ordem não muda o que é encontrado. Muda quanto tempo a pessoa espera para saber.

::: teorema Primeiro a mais barata por chance de falhar
Cada verificação $i$ leva um tempo $c_i$ e falha com chance $p_i > 0$, uma independente da outra. A fila para na primeira falha. O tempo médio total é o menor possível quando elas rodam em ordem crescente de $c_i / p_i$.
:::

::: demonstracao
Tome duas vizinhas na fila, $a$ e depois $b$, e seja $q$ a chance de a fila chegar até elas. A parte do tempo médio que depende da ordem das duas é $q\,(c_a + (1-p_a)\,c_b)$. Trocando, fica $q\,(c_b + (1-p_b)\,c_a)$. O resto da fila não muda, porque a chance de passar pelas duas é a mesma nas duas ordens. A primeira ordem é melhor ou igual quando $c_a + c_b - p_a c_b \le c_a + c_b - p_b c_a$, isto é, $p_b\,c_a \le p_a\,c_b$, ou $c_a/p_a \le c_b/p_b$. Se uma fila tem duas vizinhas fora dessa ordem, trocá-las não piora. Repetindo as trocas, chega-se à fila ordenada.
:::

| verificação | tempo | falha em | tempo dividido pela chance |
|---|---|---|---|
| imports | 5 s | 2% | 250 |
| testes de unidade | 60 s | 6% | 1.000 |
| estilo | 20 s | 1% | 2.000 |
| jornada completa | 600 s | 10% | 6.000 |

Com esses números inventados, a ordem da tabela leva em média 629 segundos, e a pior ordem, 676. A diferença parece pequena porque quase toda mudança passa por tudo. Olhe para quem errou um import: na boa ordem, sabe em 5 segundos; na ordem com a jornada na frente, em dez minutos. O ganho é de quem erra, e é quem mais precisa de resposta.

## O sapo e a panela: o limite que se acostuma
O desafio da aula mostrou a vantagem do limite que acompanha o contexto. Falta mostrar a doença dele.

Uma regra muito usada compara a medida de hoje com o passado recente: alerta se passar da média das últimas versões mais dois desvios padrão. Críssia Marcelino propôs, em dissertação na Universidade Federal de Pernambuco, um método desse tipo para testes de desempenho, com uma janela que desliza conforme o software evolui [@marcelino2026]. A regra se ajusta sozinha. Faça-a encontrar um sistema que piora 3 milissegundos por versão, sem falhar uma.

```python rodar
from statistics import mean, pstdev


def primeiro_alerta(medidas, janela, teto=None):
    for i in range(janela, len(medidas)):
        antes = medidas[i - janela : i]
        movel = mean(antes) + 2 * pstdev(antes)
        if teto is not None:
            movel = min(movel, teto)
        if medidas[i] > movel:
            return f"alerta na versão {i}: {medidas[i]} ms"
    return f"nunca alerta; terminou em {medidas[-1]} ms"


devagar = [200 + 3 * v for v in range(60)]
pulo = [200 + (v % 3) for v in range(30)] + [230] * 30
for nome, medidas in {"devagar": devagar, "pulo": pulo}.items():
    print(nome)
    print("  móvel, janela 10:", primeiro_alerta(medidas, 10))
    print("  móvel, janela 5: ", primeiro_alerta(medidas, 5))
    com_teto = primeiro_alerta(medidas, 10, teto=260)
    print("  móvel com teto:  ", com_teto)
```

Na linha "devagar", o tempo quase **dobrou**, de 200 para 377, e a regra de janela 10 nunca disse nada. Cada medida estava perto das anteriores. No "pulo", uma piora muito menor, de 30 milissegundos de uma vez, disparou na hora. A regra não vê o quanto piorou. Vê o quanto piorou **de repente**.

Mudar o tamanho do passo ajuda? Não. É um fato curioso, e dá para provar.

::: teorema Piora constante engana a janela, seja qual for o tamanho do passo
Uma medida cresce sempre o mesmo tanto $g > 0$ a cada versão. A regra alerta quando a medida passa da média das $w$ anteriores mais $k$ desvios padrão delas. Então o alerta não depende de $g$. Para $k = 2$, a regra alerta sempre se $w < 7$ e **nunca** se $w \ge 7$.
:::

::: demonstracao
As $w$ medidas anteriores estão a $g, 2g, \dots, wg$ abaixo da atual. A média delas está a $g(w+1)/2$ abaixo. O desvio padrão de $w$ valores igualmente espaçados por $g$ é $g\sqrt{(w^2-1)/12}$. A regra alerta quando
$$ g\,\frac{w+1}{2} > k\,g\,\sqrt{\frac{w^2-1}{12}} $$
O $g$ aparece dos dois lados e some. Elevando ao quadrado e simplificando $w+1$, para $w > 1$, sobra $3(w+1) > k^2(w-1)$. Com $k = 2$, isso é $3w + 3 > 4w - 4$, ou $w < 7$.
:::

A piora infla as duas coisas ao mesmo tempo: afasta a medida da média e alarga a margem. Piorar três vezes mais rápido alarga três vezes mais. Com o ruído de um sistema real, a janela larga fica ainda mais tolerante. O resultado e a conta são da aula. A dissertação conhece um parente do problema e tira do passado as versões em que a piora foi **confirmada**, para que não contaminem a referência [@marcelino2026, p. 9 do PDF]. Isso resolve o pulo que alguém viu. A piora lenta, por definição, ninguém confirmou.

A última linha de cada bloco mostra o remédio: um **teto fixo** junto da regra móvel. Em 260 milissegundos, chega. A móvel pega o susto, e a fixa pega o costume.

```svg alt="Linha que sobe devagar por sessenta versões; a margem móvel sobe colada a ela, sempre um pouco acima; o teto fixo é horizontal e é cruzado na versão vinte e um" legenda="A linha azul é a medida. A faixa amarela é o limite que acompanha: ele sobe colado à medida, na mesma velocidade. A vermelha não sai do lugar, e por isso avisa."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M44 20V220H392" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44 155.6H392" stroke="#fb8b8b" stroke-width="3"/><text x="388" y="175.6" font-size="15" text-anchor="end" fill="#fb8b8b">teto fixo: 260 ms</text><polyline points="102.0,179.5 107.8,176.8 113.6,174.0 119.4,171.2 125.2,168.5 131.0,165.7 136.8,163.0 142.6,160.2 148.4,157.4 154.2,154.7 160.0,151.9 165.8,149.2 171.6,146.4 177.4,143.6 183.2,140.9 189.0,138.1 194.8,135.4 200.6,132.6 206.4,129.8 212.2,127.1 218.0,124.3 223.8,121.6 229.6,118.8 235.4,116.0 241.2,113.3 247.0,110.5 252.8,107.8 258.6,105.0 264.4,102.2 270.2,99.5 276.0,96.7 281.8,94.0 287.6,91.2 293.4,88.4 299.2,85.7 305.0,82.9 310.8,80.2 316.6,77.4 322.4,74.6 328.2,71.9 334.0,69.1 339.8,66.4 345.6,63.6 351.4,60.8 357.2,58.1 363.0,55.3 368.8,52.6 374.6,49.8 380.4,47.0 386.2,44.3" fill="none" stroke="#facc15" stroke-opacity=".55" stroke-width="13"/><polyline points="44.0,210.8 49.8,208.0 55.6,205.3 61.4,202.5 67.2,199.8 73.0,197.0 78.8,194.2 84.6,191.5 90.4,188.7 96.2,186.0 102.0,183.2 107.8,180.4 113.6,177.7 119.4,174.9 125.2,172.2 131.0,169.4 136.8,166.6 142.6,163.9 148.4,161.1 154.2,158.4 160.0,155.6 165.8,152.8 171.6,150.1 177.4,147.3 183.2,144.6 189.0,141.8 194.8,139.0 200.6,136.3 206.4,133.5 212.2,130.8 218.0,128.0 223.8,125.2 229.6,122.5 235.4,119.7 241.2,117.0 247.0,114.2 252.8,111.4 258.6,108.7 264.4,105.9 270.2,103.2 276.0,100.4 281.8,97.6 287.6,94.9 293.4,92.1 299.2,89.4 305.0,86.6 310.8,83.8 316.6,81.1 322.4,78.3 328.2,75.6 334.0,72.8 339.8,70.0 345.6,67.3 351.4,64.5 357.2,61.8 363.0,59.0 368.8,56.2 374.6,53.5 380.4,50.7 386.2,48.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="165.8" cy="152.8" r="9" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="58" y="52" font-size="15" text-anchor="start" fill="#facc15">limite que acompanha</text><text x="58" y="76" font-size="15" text-anchor="start" fill="#6aaeff">medida</text><text x="218" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">versões</text><text x="200" y="265" font-size="15" text-anchor="middle" fill="#e6edf3">o amarelo sobe junto e nunca é cruzado</text></svg>
```

## Quando as peças bastam
A regra holística custa mais. Há uma situação em que ela é dispensável, e vale reconhecê-la.

::: teorema Limites atômicos garantem a soma só quando cabem nela
Uma jornada passa por $n$ peças em sequência, com tempos $x_1, \dots, x_n$ e limites atômicos $L_1, \dots, L_n$. A promessa é $x_1 + \dots + x_n \le J$. Cumprir todos os limites atômicos garante a promessa se, e somente se, $L_1 + \dots + L_n \le J$.
:::

::: demonstracao
Se a soma dos limites cabe em $J$, então $\sum x_i \le \sum L_i \le J$. Se não cabe, tome $x_i = L_i$ para todo $i$: todas as peças estão dentro do limite e a jornada passa de $J$.
:::

Na rádio, $3 \times 200 = 600$, e a promessa é 400. As regras atômicas nunca garantiram a jornada, nem no dia em que foram escritas. Isso se via no papel, sem medir nada. A primeira verificação holística de um sistema pode ser essa soma, feita com lápis.

Por que não apertar cada peça para 133 e dispensar a holística? Porque a garantia fica severa demais. Uma jornada com 100, 200 e 90 soma 390, cumpre a promessa e seria reprovada pela segunda peça. As atômicas apertadas trocam o silêncio falso pelo alarme falso.

| arranjo | deixa passar jornada ruim? | acusa jornada boa? |
|---|---|---|
| atômicas de 200 | sim | não |
| atômicas de 133 | não | sim |
| holística de 400 | não | não |
| holística de 400 e atômicas como pista | não | não, se as atômicas não barram |

A última linha é o arranjo da aula, com um detalhe que ela não disse: as atômicas ficam para **ajudar a achar onde**, e quem decide é a holística. Se as duas barram, você tem os dois defeitos.

Para tempos que variam, em que se promete um percentual, a repartição tem outra conta, feita em [aula:atributos].

# linhas
## Cinco perguntas que escolhem o tipo
A decisão da rádio foi "escolher o tipo pelo defeito". Aqui está o caminho, na ordem em que as perguntas eliminam mais opções.

1. **O que faz o defeito nascer?** Uma mudança nossa, a passagem do tempo, a carga, ou outra empresa. A resposta escolhe o momento.
2. **Dá para vê-lo em uma peça só?** Se some quando você olha cada peça, o escopo é holístico.
3. **Quanto tempo ele pode ficar sem fazer estrago?** Esse é o maior buraco permitido entre duas rodadas.
4. **O valor aceitável muda com o contexto?** Se muda, o limite precisa acompanhar. Se acompanha, ponha também um teto.
5. **O que se faz quando falha?** Barrar, voltar atrás, abrir tarefa ou acordar alguém. Se a resposta é "nada", pare aqui: a verificação não deve existir.

::: exemplo As verificações da rádio, uma por uma
| defeito temido | nasce de | escopo | momento | limite | quando falha |
|---|---|---|---|---|---|
| o catálogo importa o banco | mudança | atômica | acionada | fixo: 0 | barra |
| o certificado vence | tempo | atômica | todo dia | fixo: 30 dias | tarefa com dono |
| ouvir demora mais de 400 ms | carga | holística | a cada minuto | fixo: 400 ms | acorda alguém se durar |
| servidores ociosos | carga | atômica | a cada hora | ouvintes por servidor | tarefa na semana |
| a emissora parceira cai | terceiro | holística | a cada minuto | fixo: a jornada cai para o plano B? | aviso no painel |
| o plano B nunca foi testado | tempo | holística | uma vez por mês | fixo: a troca funciona? | tarefa urgente |
| uma biblioteca ganha falha conhecida | terceiro | atômica | todo dia | fixo: 0 graves | tarefa com prazo |
| a página piora um pouco por mês | mudança e tempo | holística | a cada versão | móvel, com teto | conversa no time |
:::

Olhe a coluna "nasce de". Só dois defeitos em oito nascem, no todo ou em parte, de uma mudança da equipe. Uma rádio que põe tudo na esteira de código está olhando para um quarto do problema.

Repare também na sexta linha. O plano B é uma peça que só trabalha no desastre. Ela apodrece sem ninguém usar, e o defeito dela é invisível para todo monitor que olha o caminho normal. Para esses, a única verificação que serve é **provocar** o desastre em pequena escala, com hora marcada.

## O que cada tipo não vê
Toda escolha compra um ponto cego junto. Escreva-o ao lado da verificação.

| tipo | o que ele nunca mostra | companhia de que precisa |
|---|---|---|
| **atômica** | o que surge na soma, na ordem ou na disputa por algo comum | uma holística sobre a jornada |
| **holística** | onde está a causa | atômicas como pista |
| **acionada** | o que muda sem ninguém mudar o código | uma temporal |
| **temporal** | o que nasce e faz estrago entre duas datas | uma contínua, se o estrago for rápido |
| **contínua** | o que ainda não aconteceu; o caminho que ninguém percorre | uma acionada antes, um ensaio de vez em quando |
| **limite fixo** | que o número ficou velho | uma data para rever o número |
| **limite dinâmico** | a piora lenta | um teto fixo |
| **análise estática** | o que só existe na execução | uma medida em produção |
| **análise dinâmica** | as execuções que não ocorreram | casos provocados de propósito |

A linha da contínua surpreende. Um monitor em produção parece ver tudo, e vê só o que as pessoas fizeram. Se ninguém tentou cancelar a assinatura esta semana, o cancelamento pode estar quebrado desde segunda. Uma saída conhecida é criar pedidos artificiais, que percorrem o caminho de tempos em tempos. Ela tem preço: os pedidos artificiais cobrem uma parte pequena do que as pessoas fazem, e, se eles passam enquanto as pessoas sofrem, o verde deles **esconde** o problema [@srealerta].

## Só um dos momentos impede
Os três momentos parecem pontos de uma mesma linha, do raro ao frequente. Há uma diferença de natureza entre eles, e ela aparece quando a verificação falha.

A acionada que roda **antes** de a mudança entrar pode dizer não. O defeito não existiu para ninguém. A temporal e a contínua só podem **contar** que ele existe. Uma impede; as outras duas descobrem.

Disso sai uma regra de arrumação. Quando um defeito é encontrado em produção, pergunte se havia informação suficiente para achá-lo antes. Se havia, crie a acionada, e mantenha a outra como rede. Se não havia, porque dependia da carga ou de um terceiro, não force: um teste de carga na esteira, com dados inventados, costuma dar um verde que não quer dizer nada.

Entre as duas há um meio-termo. A mudança entra para uma parte pequena das pessoas, e uma verificação compara essa parte com o resto. É a **entrega canário**. Ela olha a carga de verdade e ainda pode voltar atrás. A equipe do Google faz dois avisos que combinam com esta aula. Comparar **antes e depois** é arriscado, porque o tempo muda tudo ao mesmo tempo; o melhor é comparar dois grupos no mesmo instante. E a parte escolhida precisa ter tráfego e horário que representem o todo: um canário às três da manhã não mostra defeito que só aparece com carga [@srecanario].

## O alarme que sabe a diferença entre fogo e fumaça
Uma verificação contínua com limite fixo cai no problema das 144 vezes por dia. A solução publicada pela equipe do Google muda a pergunta. No lugar de "a taxa passou do limite?", ela pergunta "**a que velocidade** estamos gastando o que ainda podemos errar?".

Com 99,9% de meta em 30 dias, pode-se errar 0,1% dos pedidos. Se a taxa de erro é exatamente 0,1%, o que se podia errar acaba no trigésimo dia: velocidade 1. Se a taxa é 1%, velocidade 10, acaba em três dias. A equipe recomenda, como ponto de partida, três alarmes [@srealerta]:

| janela | velocidade | o que já se gastou | o que fazer |
|---|---|---|---|
| 1 hora | 14,4 | 2% | acordar alguém |
| 6 horas | 6 | 5% | acordar alguém |
| 3 dias | 1 | 10% | abrir tarefa |

Quanto demora cada um?

```python rodar
def minutos_ate_alertar(taxa, janela_h, queima, meta=0.001):
    limite = queima * meta
    if taxa <= limite:
        return None
    return limite / taxa * janela_h * 60


print("falhas    1 h x 14,4   6 h x 6   3 dias x 1")
for taxa in [1.0, 0.10, 0.02, 0.008, 0.002]:
    linha = []
    for janela, queima in [(1, 14.4), (6, 6), (72, 1)]:
        m = minutos_ate_alertar(taxa, janela, queima)
        linha.append("nunca" if m is None else f"{m:.0f} min")
    a, b, c = linha
    print(f"{taxa:6.1%} {a:>12} {b:>9} {c:>12}")
```

Leia as linhas como histórias. Se tudo cai, o primeiro alarme toca em menos de um minuto. Se 2% dos pedidos falham, ele leva 43 minutos, o que é aceitável, porque o prejuízo é menor. Se 0,8% falham, ele **nunca** toca, e o segundo pega em quatro horas e meia. Se 0,2% falham, só o terceiro percebe, em um dia e meio, e ninguém precisa acordar para isso.

É um limite dinâmico em um sentido novo. O que se ajusta não é o número. É a **urgência**. E o conjunto continua ancorado em um combinado fixo, os 99,9%, o que o protege do sapo na panela.

::: limite Onde essa conta não serve
Com poucos pedidos, ela se perde. Em um serviço que recebe 10 por hora, uma única falha vira 10% de erro naquela hora, e o alarme dispara [@srealerta]. A rádio às quatro da manhã está nessa situação. Nesses horários, conte falhas, e não taxas, ou use uma janela maior.
:::

## Um ofício, duas agendas: conferir a entrega e procurar o desvio
Algumas verificações fazem dois trabalhos com o mesmo programa, e ninguém percebe. A que compara a infraestrutura com o texto que a descreve é um bom exemplo. Ela prova que a **publicação** deu certo. E procura o **desvio**, a mudança que alguém fez por fora.

A rádio roda essa comparação inteira a cada entrega. São 8 minutos. Com 45 entregas no mês, dá 360 minutos de espera. Nico, que publica quase todo dia, quer tirá-la: "nunca achou nada". Dora, que cuida da segurança, responde: "no dia em que tirarem, vai achar".

Cada um defende algo que faz falta. Nico vê o programa das 18h esperar por uma busca que não tem a ver com a mudança dele. Dora sabe que "depois a gente confere" costuma querer dizer nunca. Ela também teme perder o único ponto em que a segurança é consultada, e isso merece ser dito em voz alta.

Olhe cada trabalho com as perguntas do começo desta parte. A entrega nasce de uma mudança nossa: pede uma verificação **acionada**. O desvio nasce de uma mão alheia, em qualquer dia: pede uma **temporal**. Prender o segundo ao primeiro tem um defeito pior do que a espera. Em mês sem entrega, ninguém procura.

| desenho | espera por mês | maior tempo sem procurar desvio |
|---|---|---|
| comparação inteira em cada entrega | 360 min | o maior intervalo entre entregas |
| nada na entrega, comparação toda noite | 0 | 1 dia |
| na entrega, só as peças tocadas (2 min); toda noite, a inteira | 90 min | 1 dia |

A terceira linha é a prática da autora. Os números são inventados.

A documentação do Terraform, uma ferramenta que faz essa comparação, mostra os dois lados. O serviço da empresa tem avaliações periódicas, com agenda própria, que não dependem de alguém publicar [@tfhealth]. E a opção que pula a leitura do estado real na hora de planejar é mais rápida, mas ignora o que foi mudado por fora, e o plano pode sair incompleto ou errado [@tfplan]. Por isso a segunda linha da tabela é a mais arriscada: **ter agenda noturna não autoriza a publicar às cegas**. É documentação de fornecedor. Ela diz o que o programa faz, e não quantos desvios cada arranjo encontra.

### O que se faz com o primeiro achado
Na terceira noite, a comparação encontra uma porta de rede aberta. Foi Zé, no sábado, às 23h, para um programa ao vivo não cair. Ele não contou a ninguém.

É aqui que a agenda nova vive ou morre. Se a manhã de segunda começar com "quem abriu isso?", o próximo desvio será mais bem escondido. Dora começa de outro jeito: "a porta segurou o programa. Vamos fechar ou pôr no texto?". A pergunta seguinte, "o que teria tornado possível avisar no sábado?", mostra que o único caminho oficial leva quatro horas. O caminho de emergência passa a existir: abrir, avisar em uma linha, e a porta fecha sozinha em um dia.

O arranjo cobra o seu preço. Alguém precisa **ler** o resultado toda manhã, e por até um dia há um desvio que ninguém viu. Para uma porta que dá para a internet, um dia é muito: essa peça ganha uma verificação de hora em hora. Nico e Dora se revezam na leitura, para que o benefício e o trabalho fiquem com as mesmas pessoas.

::: exercicio Separe os dois trabalhos
A cada venda, uma livraria confere se o estoque da prateleira bate com o sistema inteiro. A fila cresce. Diga quais são os dois trabalhos, dê a cada um o seu momento e escreva o que diria à pessoa que criou a conferência depois de um furto.
:::
::: solucao
Um trabalho confere **esta venda**: o livro saiu e o sistema registrou. É acionado, e olha um item. O outro procura **diferença feita por fora**: furto, livro fora do lugar, erro de digitação. É temporal, por exemplo toda noite uma estante, e a loja inteira a cada mês.

À pessoa: "a conferência continua, e passa a achar furto também em dia sem venda. Que estantes você olharia toda noite?".

**Correção, de 0 a 5.** Separa os trabalhos pela causa (2). Dá um intervalo máximo a cada um (1). A mensagem mostra o que melhora para quem teme perder o controle (1). Diz quem lê o resultado e o que faz com ele (1).
:::

**Um degrau acima.** Uma principal pergunta, diante de qualquer etapa lenta, quantos trabalhos ela faz. Uma diretora nota que Nico e Dora discutiam minutos e falavam de confiança. Se a segurança só é ouvida quando pode travar uma entrega, ela vai querer travar entregas.

## Todo limite fixo deveria nascer com data
O limite dinâmico tem fama de complicado, e o fixo, de honesto. O fixo tem uma mentira própria: ele parece uma verdade e é uma **fotografia**. "No máximo 5 servidores" era razoável com 400 ouvintes.

Escreva ao lado do número três coisas: de onde ele veio, em que condição foi escolhido e quando será olhado de novo. "400 ms; acima disso, no teste de março, as pessoas fechavam a página; rever em março que vem ou se o público dobrar." A última parte é um gatilho, igual ao que a [aula:adrvivo] pede para as decisões. Um limite sem data só é revisto no dia em que atrapalha, e nesse dia quem revê está com pressa e quer que ele suba.

## Quanto vale um ensaio de um mês atrás
O plano B da rádio funcionou no ensaio de março. Funciona hoje? Ninguém mexeu nele, e tudo em volta mudou. A confiança em um ensaio envelhece, e dá para fazer ideia de quão depressa.

Suponha que, sem ninguém notar, algo quebre o plano B em média uma vez a cada seis meses, em um momento qualquer. Quem ensaia e conserta a cada $T$ meses encontra o plano quebrado, em um dia tomado ao acaso, em uma fração do tempo:

| ensaio | parte do tempo com o plano B quebrado |
|---|---|
| todo mês | 8% |
| a cada 3 meses | 21% |
| a cada 6 meses | 37% |
| um ensaio só, há um ano | 86% de chance de estar quebrado hoje |

A conta usa $1 - \frac{1 - e^{-T/6}}{T/6}$ para as três primeiras linhas e $1 - e^{-12/6}$ para a última. O "seis meses" é um palpite, e o seu histórico tem o número melhor: quantas vezes, nos últimos ensaios, algo não funcionou?

A última linha descreve a maioria dos planos de desastre que existem. Eles foram testados uma vez, no dia em que foram aprovados. Um plano assim é uma lembrança, e é tratado como proteção.

## Trinta peças têm 435 pares
Quem descobre as verificações holísticas quer olhar todas as combinações. Não dá. Dez peças formam 45 pares, e trinta formam 435. Com trios, passa-se de quatro mil.

A saída é escolher **jornadas**, e não combinações. Uma jornada é um caminho que uma pessoa percorre: ouvir um programa, cadastrar-se, cancelar. Cada uma atravessa várias peças e testa de uma vez os pares que importam. A rádio tem trinta peças e talvez seis jornadas. Comece pela que mais dói quando para. Um par de peças que nenhuma jornada percorre provavelmente não precisa de vigia, e talvez nem precise existir.

## A jornada ficou vermelha e as peças estão verdes
É a situação que mais assusta quem começa a usar os dois escopos. Alguém sempre propõe desligar a holística, "que está com defeito". Antes, percorra três hipóteses, da mais barata para a mais cara.

1. **A soma.** Some os tempos das peças naquele minuto. Se a soma passa da promessa, não há mistério: os limites atômicos é que estavam largos.
2. **O vão.** Se a soma das peças dá 300 e a jornada mediu 520, faltam 220 que ninguém mede. O tempo está na rede, em uma fila, em uma nova tentativa ou em uma peça que não tem medida. A diferença entre o todo e a soma **é** o instrumento: ela mede o que você esqueceu de medir.
3. **A disputa.** Se cada peça só fica verde quando é medida sozinha, elas estão brigando por algo comum: conexões, memória, a mesma tabela. Procure o que as três usam.

A segunda hipótese é a que mais ensina, e vale guardar o número que ela produz. "Quanto da jornada não tem dono?" é uma boa verificação dinâmica: se o vão cresce, apareceu uma peça nova que ninguém pôs no mapa.

## Três respostas, e não duas
Quase todo alarme é escrito com duas saídas, passa e falha. Falta a terceira. Compare a regra ingênua com uma que pergunta, antes de julgar, se há o que julgar.

```python rodar
def julgar(medidas, minimo, teto):
    if len(medidas) < minimo:
        return "sem dado: ninguém está olhando"
    pior = max(medidas)
    return "falha" if pior > teto else "passa"


horas = {
    "dia comum": [210, 230, 190, 205],
    "dia ruim": [220, 480, 510, 230],
    "aparelho mudo": [],
    "quase mudo": [200],
}
for nome, medidas in horas.items():
    ruim = any(m > 400 for m in medidas)
    ingenuo = "falha" if ruim else "passa"
    print(f"{nome:14} ingênuo: {ingenuo:6}", end=" ")
    print("honesto:", julgar(medidas, minimo=3, teto=400))
```

No aparelho mudo, a regra ingênua diz "passa": nenhuma medida passou do teto, porque não há medida. É o mesmo engano da pasta renomeada, em [aula:fitness], agora em produção. A regra honesta exige um mínimo de medidas, e trata a falta como notícia.

De onde sai o mínimo? Do seu próprio histórico. Se a rádio nunca teve menos de 40 pedidos em uma hora, menos de 10 é estranho. Se às quatro da manhã há horas com zero, o mínimo muda com o horário, e você acaba de ganhar um limite dinâmico por um bom motivo.

A terceira resposta também precisa de um destino. "Sem dado" não acorda ninguém às três da manhã em um sistema tranquilo. Vira tarefa do dia seguinte, com dono. O que não pode é aparecer em **verde** no painel. Cinza serve.

## Quantos pedidos um canário precisa ver?
A entrega para poucas pessoas só ensina se elas forem em número suficiente. A rádio manda a versão nova para 1% dos pedidos. Em um dia de 20 mil, são 200. A versão tem um defeito que atinge uma parte $p$ dos pedidos. A chance de o canário ver **ao menos um** erro é $1 - (1-p)^{200}$.

| defeito atinge | chance de aparecer em 200 pedidos |
|---|---|
| 5% | quase certa |
| 1% | 87% |
| 0,2% | 33% |

O terceiro defeito passa duas vezes em três, e em um mês de tráfego normal vai atingir perto de 1.200 pedidos. Para vê-lo com 95% de chance, seriam 1.500 pedidos, ou pouco mais de uma semana de canário.

E ver um erro não é o mesmo que culpar a versão. Se a antiga também erra de vez em quando, é preciso comparar as duas taxas, o que pede ainda mais pedidos. Sistemas pequenos descobrem assim que o canário é uma ferramenta de quem tem muito tráfego. Para os outros, sobra a troca rápida de volta, que protege sem precisar adivinhar.

## A verificação que ninguém automatizou
A classificação tem um quarto eixo, que a aula curta deixou de lado: quem executa. Algumas verificações são feitas por gente e continuarão sendo.

Uma pessoa com deficiência visual tentando ouvir um programa com o leitor de tela é uma verificação holística, temporal, com limite que depende do contexto. Um programa confere se os botões têm nome. Ele não percebe que a ordem dos botões não faz sentido.

O erro é tratar a manual como a automática que ainda não ficou pronta. Ela tem as mesmas obrigações das outras: um dono, uma data, um resultado escrito e uma resposta combinada. O que a diferencia é que consegue achar o que ninguém tinha pensado em procurar. A automática só responde a perguntas que alguém já fez.

# quebre
## O vigia que estava dormindo: Equifax, 2017
Em 2017, invasores copiaram dados de pelo menos 145,5 milhões de pessoas guardados por uma empresa de crédito dos Estados Unidos. O órgão de auditoria do Congresso americano contou a história em um relatório [@gao2018].

A empresa **tinha** um aparelho para inspecionar o tráfego da rede e procurar sinais de invasão. Era uma verificação contínua. Para ler o tráfego cifrado, ele precisava de um certificado digital. O certificado venceu. O aparelho passou a deixar o tráfego cifrado seguir sem inspeção, e não reclamou. Quando a invasão começou, o certificado já estava vencido havia cerca de **dez meses**. Quando o certificado foi trocado e a inspeção voltou, a pessoa que administrava a rede viu os sinais logo em seguida [@gao2018, p. 14].

Leia com os eixos na mão. O defeito não era de falta de monitoramento contínuo. Era um defeito que **nasce do tempo**, dentro de um instrumento contínuo, e o instrumento não vigiava a si mesmo. A verificação que faltou é a mais barata desta aula: atômica, temporal, com limite fixo. "Faltam menos de 30 dias?"

E faltou outra, a do programa que diz "sem dado" na parte "Linha a linha". Um aparelho que inspeciona zero mensagem por hora, em uma rede que tem milhões, não está em paz. Está parado. A regra "**quantas coisas você olhou na última hora?**" separa os dois silêncios.

```svg alt="Duas linhas do tempo: a de cima mostra o aparelho inspecionando e depois vazio, do vencimento até a troca do certificado; a de baixo mostra que, para as pessoas, não houve alarme em momento nenhum" legenda="Em cima, o que o aparelho olhava. Embaixo, o que chegava às pessoas. Durante o buraco, a falta de alarme não queria dizer nada."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">o que o aparelho olhava</text><rect x="16.0" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="31.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="47.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="62.8" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="78.4" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="94.0" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="109.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="125.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="343.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="359.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="374.8" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="141" y="42" width="196" height="34" rx="5" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="239" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">nada</text><text x="141" y="98" font-size="15" text-anchor="middle" fill="#fb8b8b">venceu</text><text x="337" y="98" font-size="15" text-anchor="middle" fill="#34d399">trocado</text><text x="14" y="136" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">o que chegava às pessoas</text><rect x="16" y="150" width="372" height="34" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="202" y="173" font-size="15" text-anchor="middle" fill="#34d399">nenhum alarme</text><text x="200" y="220" font-size="15" text-anchor="middle" fill="#e6edf3">silêncio com vigia e silêncio sem vigia são iguais</text></svg>
```

O mesmo relatório traz mais duas falhas de tipo. A empresa rodou uma **varredura**, uma semana depois do aviso público da falha de programa que os invasores usaram. A varredura não a encontrou no portal atacado. E o aviso foi mandado a uma lista de pessoas desatualizada, então quem deveria corrigir não o recebeu [@gao2018, p. 15]. Verificação que roda e não acha, e resposta que não chega. O certificado foi uma peça de um conjunto, e o relatório aponta quatro fatores. Quem conta o caso como "a empresa que esqueceu um certificado" perde três quartos da lição.

## As peças testadas e a jornada não: HealthCare.gov, 2013
Em 1º de outubro de 2013, o governo dos Estados Unidos abriu o site em que as pessoas contratariam planos de saúde. No lançamento e por algum tempo depois, quem usou encontrou o site fora do ar e com defeitos [@hhs2016]. Era a união de vários sistemas, feitos por empresas diferentes.

O regulamento do próprio órgão exigia teste de **ponta a ponta**, o que percorre o caminho inteiro. Pela auditoria, esse teste **não aconteceu** antes do lançamento. A integração com as empresas de planos também não tinha terminado. A equipe disse que não houve tempo: as exigências ainda eram definidas em meados de 2013 [@gao2015, p. 29-30].

É a versão em escala nacional das "peças verdes, jornada vermelha". A auditoria escreve a consequência com precisão: sem aqueles testes, o órgão não tinha base para saber se os sistemas conversavam corretamente. Repare na frase. Ela não diz que os sistemas estavam errados. Diz que **ninguém podia saber**.

O caso mostra uma força que age contra a verificação holística em qualquer projeto. Ela só pode rodar quando tudo está pronto, e então é a primeira a perder tempo quando algo atrasa. Quem depende dela no fim, depende da sobra. A defesa é ter uma jornada **fina** funcionando desde o começo, com peças de mentira no lugar das que faltam, e trocar as peças aos poucos. A primeira versão dela verifica quase nada, e já reserva o lugar.

::: limite O que o caso não prova
O relatório do órgão de saúde põe a falta de liderança clara como o fator mais crítico, e cita um contrato mal administrado [@hhs2016]. O teste que faltou foi sintoma tanto quanto causa. Uma regra na esteira não teria salvado aquele lançamento.
:::

## Três tipos em sequência, e o preço de cada um: MongoDB
David Daly e colegas contam como a empresa de banco de dados MongoDB tentou perceber quando o próprio produto ficava mais lento. A história passa por três tipos de verificação, e cada troca resolveu uma dor e trouxe outra [@daly2020].

**Primeiro, pessoas olhando gráficos.** Limite: o olho. Funcionava para quedas grandes. As pessoas perdem a atenção depois de muitos gráficos, e a quantidade só crescia.

**Depois, limites automáticos.** Cada resultado era comparado com o anterior, com o de uma semana antes e com o da última versão estável. Mudou mais de 10%? Alerta. Veja como o desenho é bom: a terceira comparação é uma **âncora**, justamente o que falta à regra que se acostuma. O problema foi o ruído. Cada teste treme de um jeito, e o mesmo 10% era apertado para uns e frouxo para outros. Em cinco meses, foram 2.393 alertas. Depois de triados por gente, sobraram 160 casos e **24 úteis** [@daly2020, p. 7 do PDF]. Cem alertas para um achado.

**Por fim, um método estatístico** que olha a série inteira e aponta onde ela muda de patamar. Passou a ser algo como nove avisos para seis que mereciam atenção [@daly2020, p. 7 do PDF]. O preço: ele precisa de vários resultados **depois** da mudança para ter certeza. O alerta chega, em geral, cinco ou seis dias depois [@daly2020, p. 8 do PDF].

A equipe trocou rapidez por confiança, e trocou de propósito. Era o certo para eles, porque uma lentidão de 5% não derruba ninguém. O mesmo atraso, em uma regra de vazamento de dados, seria um desastre. **Não existe o melhor tipo de limite. Existe o defeito que pode esperar uma semana, e o que não pode.** Os próprios autores avisam que o método não serve para julgar um resultado isolado.

O ruído pode ser combatido na fonte. Christoph Laaber e colegas mediram o quanto testes de desempenho variam em máquinas alugadas na nuvem, com mais de 4,5 milhões de medições. A variação ia de 0,03% a mais de 100%, conforme o teste e a máquina. Rodando a versão velha e a nova **na mesma máquina**, em ordem sorteada, conseguiam perceber pioras de 10% ou menos com segurança [@laaber2019]. É a ideia do canário outra vez: comparar no mesmo instante e no mesmo lugar.

## Provocar o defeito tem dono e tem limite
A Netflix descreve a prática de provocar falhas de propósito como um experimento. Define-se um estado normal que as pessoas percebem, supõe-se que ele continua, introduz-se a falha em um grupo pequeno, e compara-se com outro [@basiri2016]. É a verificação holística levada ao extremo, e pega o que nenhuma outra pega: um exemplo do artigo é o de um erro passageiro que fica guardado na memória rápida e passa a ser servido a todos [@basiri2016, p. 8 do PDF].

O momento também foi pensado. O programa que derruba servidores roda sem parar, **nos dias úteis**. O ensaio de perder uma região inteira acontece uma vez por mês. A confiança em um experimento antigo diminui com o tempo, porque o sistema muda, e por isso ele se repete [@basiri2016, p. 8 do PDF].

Há uma questão que a técnica não resolve. O artigo não diz se as pessoas do grupo pequeno sabem que participam. Em um site de filmes, o pior caso é um filme que não abre. Em um hospital, um banco ou um serviço de emergência, "um grupo pequeno de usuários" são pessoas que podem se machucar. Antes de provocar um defeito onde há gente, três perguntas: qual é o pior que acontece a alguém deste grupo? Quem interrompe, e em quantos segundos? Quem aprovou, além de quem quer aprender? Se uma ficar sem resposta, ensaie fora de produção e aceite que vai saber menos.

## O preço cai sobre quem está de plantão
Cada verificação contínua com a resposta "acorda alguém" gasta uma noite de uma pessoa. O quadro de tipos não mostra isso, e a conta precisa aparecer.

O livro da equipe do Google sobre operação propõe um filtro: todo chamado deve pedir uma ação, e uma ação que exija pensar. Se a resposta é sempre a mesma, um programa deveria dá-la. A razão é humana: uma pessoa só consegue reagir com urgência **poucas vezes por dia** antes de se cansar [@sremonitor, seção sobre filosofia de alertas].

O mesmo texto conta o caso do Bigtable, um sistema de armazenamento deles. A promessa era alta demais para o que o sistema conseguia, e os avisos eram tantos que ninguém tinha tempo de separá-los. Problemas que atingiam pessoas passavam despercebidos no meio. A equipe fez o que parece um pecado: **baixou a meta** por um tempo, trocou a medida por uma mais tolerante e desligou os avisos por mensagem. Com o silêncio, sobrou gente para consertar as causas.

O caso é contado pela própria empresa, e não traz números de antes e depois. O raciocínio vale por si. Um alarme que ninguém pode atender não protege quem usa o sistema. Ele protege quem o criou, que poderá dizer "nós avisamos".

Três perguntas antes de ligar qualquer coisa que toque à noite. Quem atende tem poder para consertar? Quantas vezes tocaria por semana, rodando a regra sobre os últimos três meses? E quem recebe o benefício está dividindo o plantão? Se a área que pediu o alarme nunca acorda, o custo ficou invisível para quem decide.

## Quando o próprio esquema atrapalha
- **A equipe discute o rótulo.** "É atômica ou holística?" é uma pergunta sem prêmio. Pergunte "que defeito ela deixa passar?".
- **Cada casa da tabela vira meta.** Doze combinações não pedem doze verificações. Uma rádio pequena vive bem com cinco.
- **O tipo raro vira prova de maturidade.** Um ensaio de desastre em um sistema que não tem cópia de segurança é teatro.
- **O calendário esconde a ausência de dono.** "Roda todo dia" não quer dizer que alguém lê.

# agora
## Na segunda-feira: o mapa em uma hora
**Quinze minutos.** Liste o que já existe: testes, alarmes, tarefas agendadas, revisões feitas por gente. Uma linha cada.

**Quinze minutos.** Marque cada linha nos três eixos. Desenhe a tabela de duas linhas por três colunas e ponha um ponto por verificação.

**Quinze minutos.** Escreva os cinco piores problemas do último ano. Para cada um: em que casa ele teria sido visto?

**Quinze minutos.** Escolha **uma** casa vazia que teria pego dois ou mais problemas. Crie uma verificação ali. E escolha uma verificação que não teria pego nenhum: ela é candidata a sair.

Antes de fechar, faça a todas a pergunta do vigia: se você estivesse parada, alguém saberia?

## Seis perguntas para quem vende monitoramento
Ferramentas chegam com centenas de verificações prontas. Leve estas perguntas à demonstração, e peça que respondam **mostrando**, e não falando.

1. "Desliguem a fonte dos dados. O que aparece no painel?" Se continua verde, você já sabe o bastante.
2. "Piorem a medida 1% por semana. Em que semana vocês avisam?"
3. "Quantos avisos isto teria dado nos nossos últimos três meses?"
4. "Como eu escrevo uma regra sobre a jornada inteira, e não sobre um servidor?"
5. "Como eu ponho um teto que o aprendizado não mexe?"
6. "Se eu parar de pagar, as regras saem comigo?"

A primeira leva um minuto e separa mais do que uma tarde de apresentação.

## Exercícios
::: exercicio 1. Classifique e ache o ponto cego
Diga o escopo, o momento e o limite, e o que cada uma não vê. (a) Um teste, a cada mudança, confere que nenhum serviço lê a tabela de outro. (b) Todo domingo, um programa restaura a cópia de segurança em uma máquina vazia. (c) A cada minuto, um alarme compara a fila de pedidos com a média da última hora.
:::

::: solucao
**(a)** Olha uma característica, a posse das tabelas: atômica. Acionada. Fixo, zero. Não vê a consulta montada durante a execução.

**(b)** Junta cópia, arquivo, rede e banco: holística. Temporal. Fixo, "restaurou ou não". Não vê se os dados restaurados são os de ontem ou os de março. Acrescente a pergunta: qual é o registro mais novo?

**(c)** Atômica, contínua, dinâmica. Não vê a fila que cresce devagar por dias: a média sobe junto. Falta um teto.
:::

::: exercicio 2. Qual agenda é melhor?
Uma verificação pode rodar quatro vezes em 60 dias. A equipe A propõe os dias 15, 30, 45 e 60. A equipe B, os dias 5, 10, 15 e 60. Calcule a espera média de cada uma para um defeito que surge em um dia qualquer. Existe defeito para o qual B seja melhor?
:::

::: solucao
A: quatro intervalos de 15. $E = 4 \times 225 / 120 = 7{,}5$ dias. B: intervalos de 5, 5, 5 e 45. $E = (75 + 2025)/120 = 17{,}5$ dias.

B é melhor quando o defeito **não** é igualmente provável em qualquer dia. Se quase todos aparecem nos primeiros 15 dias, logo depois de uma troca de versão, por exemplo, B os acha em 2,5 dias em média, e A, em 7,5. A fórmula vale para a hipótese que a sustenta. Trocar a hipótese pode trocar a resposta.
:::

::: exercicio 3. A janela de três desvios
Refaça a conta do teorema da piora constante para uma regra com $k = 3$. Para que tamanhos de janela a regra alerta?
:::

::: solucao
A desigualdade é $3(w+1) > k^2(w-1)$. Com $k = 3$: $3w + 3 > 9w - 9$, ou $12 > 6w$, ou $w < 2$. A conta pede $w > 1$, então **nenhuma** janela serve. Uma regra de três desvios, muito recomendada por ser prudente, é cega a toda piora constante.

Vale o outro lado. Com $k^2 \le 3$, isto é, $k$ até cerca de 1,73, a desigualdade vale para toda janela. Só que uma regra tão apertada, com ruído de verdade, alerta o tempo todo. O teto fixo sai mais barato que qualquer valor de $k$.
:::

::: exercicio 4. Prove que o par é melhor
Mostre que uma regra que alerta quando a medida passa do limite móvel **ou** do teto nunca demora mais que cada uma sozinha. Isso prova que se deve sempre usar as duas?
:::

::: solucao
Seja $t_1$ o primeiro instante em que a móvel alertaria, e $t_2$, o da fixa. A regra combinada alerta no primeiro instante em que uma das duas alerta, que é $\min(t_1, t_2)$. Esse valor é menor ou igual a $t_1$ e a $t_2$.

Não prova. O mesmo raciocínio vale para os alarmes **falsos**: a combinada erra em todo instante em que qualquer uma erra. Quem une regras ganha velocidade e soma enganos. Vale a pena aqui porque o teto, posto longe do valor normal, quase nunca se engana.
:::

::: exercicio 5. O certificado de 47 dias
A troca do certificado é automática e acontece quando faltam 15 dias. Uma pessoa precisa de até 5 dias para resolver uma falha na troca. Proponha a verificação: o que observa, quando roda e qual é o limite.
:::

::: solucao
Se a troca funciona, o certificado nunca tem menos de 15 dias pela frente, com uma folga para a hora em que o robô roda. Alerte quando faltarem **13 dias ou menos**: isso só acontece se a troca falhou. Rodando uma vez por dia, o primeiro aviso sai com pelo menos 12 dias, e 12 é mais que os 5 necessários.

Alertar com 30 dias, como hoje, tocaria todo mês, sem defeito nenhum. E observe o certificado **que o público recebe**, pela internet, e não o arquivo no servidor. O arquivo pode ter sido trocado e o programa continuar usando o antigo.
:::

::: exercicio 6. Descobrir ou impedir?
Um erro de configuração abre um arquivo de ouvintes para a internet. Programas que varrem a rede o encontram em cerca de 4 horas. A equipe tem uma verificação que roda uma vez por dia. Qual é a chance de ela achar o erro antes? De quanto em quanto tempo precisaria rodar para ter certeza, sabendo que uma pessoa leva 1 hora para fechar o arquivo? Há uma opção melhor?
:::

::: solucao
O tempo de atraso é 4 horas. Com uma rodada a cada 24, a chance de ver antes é $4/24$, uma em seis. E ver não é fechar: descontada a hora de trabalho, sobram 3 horas úteis, e a chance de **resolver** a tempo cai para $3/24$, uma em oito.

Para garantir, a verificação teria de rodar a cada 3 horas ou menos, com alguém disponível de madrugada.

A opção melhor é mudar o momento: acionar a verificação **quando a configuração muda**, antes de valer, e recusar arquivo aberto ao público sem um registro de desvio. O defeito nasce de uma mudança da equipe, e por isso pode ser impedido. A verificação periódica continua, com outra função: pegar o que entrar por uma porta que ninguém lembrou.
:::

## Uma questão no nível de qualificação
::: exercicio 7. O laboratório que nunca atrasa
Uma rede fictícia de laboratórios promete resultado de exame urgente em até 60 minutos. O sistema tem quatro etapas: coleta, transporte, análise e laudo. A diretora recebe este quadro:

1. Cada etapa tem um limite de 20 minutos e um alarme contínuo. Em seis meses, nenhum alarme tocou.
2. Os alarmes comparam o tempo de cada etapa com a média dos últimos 30 dias mais dois desvios padrão. O limite de 20 minutos aparece só no relatório mensal, como média.
3. A média da análise subiu de 9 para 16 minutos nos seis meses, sem saltos.
4. Um hospital reclamou: 7 dos últimos 50 urgentes passaram de 60 minutos.
5. O alarme do transporte não recebeu nenhuma medida nos últimos 40 dias. Um aplicativo foi trocado.
6. A fornecedora do sistema propõe "monitoramento inteligente", que aprende o normal de cada etapa.

A diretora pergunta: "nossos alarmes funcionam? Compro o inteligente?". Responda em duas páginas, com o que os fatos sustentam, o que falta saber, o que fazer nesta semana e o que decidir sobre a compra.
:::

::: solucao
**Os alarmes funcionam?** Fazem o que foram construídos para fazer, e isso é o problema. São três falhas diferentes.

*A regra que se acostuma.* O fato 3 é a piora lenta. A média de 30 dias subiu junto, e o alarme não tinha como tocar. O teorema da aula trata do caso exato, sem ruído; o real é parecido e mais tolerante.

*A soma que ninguém olha.* Quatro etapas de 20 minutos somam 80, e a promessa é 60. Os limites nunca garantiram o combinado, nem no primeiro dia. Não existe alarme sobre a jornada. Quem a mediu foi o hospital.

*O vigia parado.* O transporte está sem medida há 40 dias. O silêncio dele não vale como boa notícia. Uma parte do atraso pode estar ali, e não se sabe.

**O que os 7 em 50 dizem.** São 14%, com intervalo de 95% de cerca de 7% a 26%. É de um hospital só, que reclamou, e portanto pode não representar os outros. É o suficiente para agir, e pouco para publicar.

**O que falta saber.** O tempo total por exame, em todos os hospitais. O tempo do transporte. Se a análise piorou por volume, por máquina ou por gente. E o que aconteceu com os sete pacientes: essa pergunta vem antes das outras, e quem a responde é a área clínica.

**Nesta semana.** (a) Religar a medida do transporte e criar, para todos, o aviso "nenhuma medida em 2 horas". (b) Medir a jornada inteira, do pedido ao laudo, com limite fixo de 60 e aviso aos 45, enquanto ainda dá tempo de correr. (c) Pôr teto fixo em cada etapa, como pista, sem acordar ninguém por ele. (d) Avisar os hospitais do que se sabe.

**A compra.** O que a fornecedora oferece é uma versão melhor da regra que falhou. "Aprende o normal" é a definição de se acostumar. Pode ajudar com saltos e com horários diferentes. Não substitui o teto nem a jornada. Uma decisão defensável é adiar por 60 dias, corrigir os quatro itens e perguntar à fornecedora: "se piorarmos 1% por semana, em que semana vocês avisam?". Também se defende comprar, se ela demonstrar isso com os dados dos seis meses e se o teto de 60 ficar fora do alcance do aprendizado.

**Critérios de correção.** Separa as três falhas (3 pontos). Percebe que $4 \times 20 > 60$ (2). Trata a ausência de medida como falha (1). Põe os pacientes na resposta (1). Dá incerteza ao 14% (1). Propõe um teste que a fornecedora possa **reprovar** (2).
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Em que casa do mapa os defeitos escapam, e em que casa as equipes têm verificações?

**Dado.** Relatos públicos de incidentes de 10 organizações, uns 100 no total, e a lista de verificações de 5 equipes que aceitem participar.

**Método.** Duas pessoas classificam cada incidente, sem conversar: de que nasceu, que escopo o mostraria, que momento o pegaria. Meça a concordância antes de usar os dados. Se ela for baixa em um eixo, esse é um resultado: o eixo é ambíguo.

**Análise.** Duas tabelas lado a lado, a dos defeitos e a das verificações. O interesse está nas casas em que uma é cheia e a outra é vazia.

**Ameaças.** Organizações publicam os incidentes que ficam bem contar. Um defeito pego na esteira nunca vira incidente, então a casa acionada parecerá melhor do que é. E as classificações desta aula podem não servir para outros sistemas.

# lembrar
## Impedir antes ou perceber depressa: o debate
::: debate Onde pôr o próximo real?
**De um lado, antes.** O defeito barrado na esteira não machuca ninguém. A equipe da ferramenta Infer mostrou que o aviso dado no momento da mudança é o que as pessoas consertam [@distefano2019, p. 3 do manuscrito]. Quanto mais cedo, melhor.

**Do outro, depois.** A equipe da Netflix sustenta que um sistema grande nunca se reproduz por inteiro fora de produção, e que há falhas que só existem lá [@basiri2016, p. 8 do PDF]. Quem gasta tudo na esteira compra uma certeza que ela não pode dar.

**Em que condição cada um tem razão.** O primeiro fala de defeitos que nascem de uma mudança e cabem na leitura do código. O segundo fala dos que nascem da interação, da carga e do tempo. A pergunta que decide é a primeira das cinco: **de que nascem os seus?** A resposta está na lista de incidentes do último ano, e quase ninguém a lê com essa pergunta.
:::

Há um dado que incomoda os dois lados. No Google, muito poucos dos testes chegam a falhar alguma vez, e os que falham costumam estar perto do código que mudou [@memon2017]. Rodar tudo a cada mudança gasta quase todo o esforço em respostas que já se conhecem. Escolher **quais** acionar a cada mudança é um tipo que esta aula não nomeou.

## A engenharia de manutenção chegou antes
A pergunta "de quanto em quanto tempo inspecionar?" é velha nas fábricas. Christer e Waller estudaram, em 1984, o **tempo de atraso**: o intervalo entre o momento em que um defeito já pode ser notado e o momento em que a máquina para [@christer1984]. Se a inspeção cai nesse intervalo, conserta-se antes da quebra. Se não cai, a quebra avisa.

É a terceira pergunta da nossa lista, com outro nome. Um certificado tem um atraso longo e conhecido: sabe-se a data com meses de antecedência. Um disco que enche tem um atraso de dias. Uma chave de acesso publicada por engano tem um atraso de minutos.

Gisele Salles usou esse tipo de raciocínio em dissertação na Universidade Tecnológica Federal do Paraná, sobre as escovas dos geradores de uma usina. A inspeção obriga a parar a máquina, e era feita de três em três ou de quatro em quatro meses, pela experiência das equipes. O trabalho simula o desgaste, que varia ao acaso, e procura o intervalo que equilibra o custo de parar com o risco de não parar [@salles2020]. Trocar "sempre foi a cada três meses" por uma conta com o desgaste medido é um passo que poucas equipes de software deram.

## O que está em aberto
::: aberto Dá para reconhecer um teste instável antes de rodá-lo?
Rafael Soratto, em dissertação na Universidade Tecnológica Federal do Paraná, treinou programas para reconhecer testes instáveis pelas palavras do código, em três linguagens. Dentro do mesmo projeto, os resultados são bons. Em falhas de um projeto desconhecido, a qualidade é **baixa** [@soratto2025].

**Como investigar.** Seguir testes novos desde o primeiro dia, em projetos que não entraram no treino. **Ameaça:** só se descobre que um teste é instável quando ele falha, e os raros parecem estáveis por muito tempo.
:::

::: aberto Que limite avisa a piora lenta sem gritar no ruído?
O teorema desta aula vale para uma piora exata, sem ruído. O caso de MongoDB mostra um método que tolera ruído e demora dias. Entre os dois há um espaço grande.

**Como investigar.** Pegar séries reais de desempenho, somar a elas pioras lentas de tamanho conhecido e medir, para cada regra, o atraso e os alarmes falsos. **Ameaça:** a piora inventada pode ser mais regular que a verdadeira.
:::

::: aberto A classificação ajuda a escolher melhor?
Não encontramos, nesta busca, um estudo que compare equipes que usam estes eixos com equipes que não usam. O que existe são propostas, como a de Philipp Zech e Irdin Pekaric para software de pesquisa [@zech2026].

**Como investigar.** Dar o mesmo sistema e a mesma lista de defeitos a grupos com e sem o mapa, e contar quantos defeitos as verificações propostas pegariam. **Ameaça:** o mapa pode ajudar só por fazer o grupo pensar mais tempo.
:::

O que mudaria a conclusão? Se os incidentes mostrassem que quase tudo nasce de mudanças da própria equipe, a esteira sozinha seria suficiente, e metade desta aula seria luxo.

## Para levar
- Comece pelo defeito: de que ele nasce, onde aparece, quanto pode esperar.
- O que manda na demora é o maior buraco, e não o número de rodadas.
- Limite que acompanha precisa de um teto que não acompanha.
- Some os limites das peças. Se não cabem na promessa, a jornada precisa de regra própria.
- Todo "vai acontecer" pede um prazo.
- Ensaie o plano B com hora marcada. Ele apodrece sem ninguém usar.
- Ao lado de cada limite fixo, escreva o dia em que ele será revisto.
- Pergunte ao vigia quantas coisas ele olhou na última hora.
