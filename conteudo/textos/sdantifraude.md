# ideia
## "Tempo quase real" junta duas promessas, e cada uma quebra sozinha
*Este texto trata só da defesa: como um banco protege as pessoas. Os limites e valores são inventados, e em um banco de verdade eles ficam fora de página pública.*

O enunciado diz "antifraude em tempo quase real" e parece falar de velocidade. Ele fala de duas coisas. Uma é quanto **demora a resposta**. A outra é de **quando é o conhecimento** usado para responder. O contador parado da primeira passada separou as duas: resposta em 75 ms, conhecimento de quinze minutos atrás.

::: definicao Antifraude em tempo quase real, nesta aula
Um sistema que decide sobre um pagamento enquanto ele acontece, com quatro compromissos escritos antes:

1. **Prazo** $D$: em quanto tempo a decisão sai.
2. **Idade máxima** $A_s$ de cada sinal $s$: até quando o que sabemos ainda vale.
3. **Ação sem o sinal**: o que se decide quando $s$ passou de $A_s$ ou não veio.
4. **Dono**: quem aprovou os três números e quando eles vencem.
:::

A **idade** de um sinal é a distância entre agora e o último instante até o qual ele já contou tudo. Se o contador da conta incluiu todos os Pix até 14h02m10s, e são 14h02m13s, a idade é de 3 segundos. O instante até onde se contou tem nome no processamento de fluxos, **marca d'água**, e [aula:marca] explica como ela é estimada.

A definição tem uma consequência para o quadro branco. A maioria das candidatas escreve um número de prazo ao lado da seta do pagamento. Escreva também um número de idade ao lado da caixa do estado. É esse segundo número que Yara vai procurar.

## Quatro pessoas dizem "tempo real" e pensam em quatro coisas
Antes de desenhar, vale descobrir quem escreveu o enunciado. A mesma expressão muda de sentido conforme a mesa.

| Quem diz | O que costuma querer | O que perguntar |
|---|---|---|
| Produto | A tela responde sem a pessoa esperar | "Quanto a cliente aguenta?" |
| Risco | O golpe é barrado **antes** de o dinheiro sair | "Em quanto tempo o golpe comum acontece inteiro?" |
| Dados | O painel mostra os últimos minutos | "Alguém decide algo com isso, ou acompanha?" |
| Engenharia de sistemas críticos | O prazo é uma garantia, e perdê-lo é uma falha | "O que acontece se atrasar uma vez?" |

O segundo é o que manda neste caso. Os outros três continuam na sala, e podem puxar o desenho para lados diferentes. Um painel com dez segundos de atraso não precisa da mesma máquina que uma decisão.

Dois parentes também se confundem com o antifraude do caminho. A **análise em lote** olha o dia inteiro, com calma, e serve para treinar, descobrir quadrilhas e corrigir. A **vigilância posterior** olha cada pagamento minutos depois, com mais sinais, e serve para recuperar dinheiro e avisar a vítima. Nenhum dos dois barra o Pix. Os dois achariam o que o caminho rápido deixou passar. Um desenho completo tem os três, e a candidata diz qual deles está desenhando.

## O estado não é um só: há três velocidades de saber
"Estado da conta" parece uma ficha. É melhor pensar em três prateleiras, porque cada uma se atualiza, falha e se conserta de um jeito.

| Prateleira | Exemplos | Idade que se tolera | Onde nasce |
|---|---|---|---|
| **Agora** | Valor, destino, aparelho, o que a pessoa acabou de fazer | Nenhuma: vem no próprio pedido | No caminho do pagamento |
| **Minutos** | Pix nos últimos 10 minutos, destinos novos hoje | Segundos | No fluxo de eventos |
| **Semanas** | Valor costumeiro, horário habitual, idade da conta | Horas, às vezes um dia | Em um cálculo diário |

A tolerância é escolha do caso. A forma da tabela vale em geral, e ela muda a conversa sobre queda. "O estado caiu" é vago. "A prateleira dos minutos está velha; a das semanas está boa" já diz que ainda dá para decidir com mais do que o valor.

Stephan Kovach, em sua tese de doutorado na USP, propôs em 2011 uma arquitetura para transações bancárias pela internet com duas fontes de evidência. Uma compara a pessoa com o costume dela. A outra olha o que o **aparelho** fez em contas diferentes, e reforça ou enfraquece a primeira [@kovach2011]. Lemos o resumo. A lição de desenho continua atual: o estado não é só por conta. Conta, aparelho e destino são três chaves diferentes, e o mesmo pagamento atualiza as três.

## Cinco sistemas publicados, a mesma separação, idades muito diferentes
O corte da primeira passada, um caminho que prepara e outro que decide, aparece em todos os sistemas que lemos. O que muda é a idade que cada um aceita.

| Sistema | Como prepara | Como decide | Idade do que prepara |
|---|---|---|---|
| Ant Financial, 2019 | Treina e calcula a representação de cada pessoa uma vez por dia | Busca pronto e responde em poucas dezenas de milissegundos [@titant2019, p. 6-7] | Até um dia |
| SCARFF, 2018, com empresa belga de pagamentos | Fila, processamento em lotes e banco de leitura | Em lotes de 240 segundos, nos testes [@scarff2018, p. 16-17] | Minutos |
| eBay, 2022 | Relações entre compras em lote | Só o último passo é feito na hora; p99 de 251 para 73 ms [@bright2022, p. 1, 8] | A do lote |
| Feedzai, 2020, com redes neurais | Guarda um resumo por cartão e o atualiza a cada compra | Lê o resumo da memória e combina com a compra [@branco2020, p. 1, 7] | A última compra |
| Railgun, protótipo da Feedzai, 2020 | Conta em janela exata, a cada evento | Usa a contagem já com o evento atual [@railgun2020, p. 2-3] | Quase zero |

Os números de cada linha vêm de quem construiu o sistema, em condições que escolheu. Não servem para comparar um com o outro. Servem para mostrar que **"quase real" não tem um valor**: vai de um dia a quase nada, e cada escolha fazia sentido em seu caso. O SCARFF, por exemplo, alimenta investigadores que telefonam para a cliente, e os autores dizem que alguns minutos a mais mudam pouco ali [@scarff2018, p. 20]. No Pix, alguns minutos são a diferença entre segurar e lamentar.

```svg alt="Uma régua de idade, de zero a um dia, com cinco sistemas publicados: Railgun perto de zero, rede por cartão na última compra, contador do Pitanga em segundos, SCARFF em minutos e Ant Financial em um dia" legenda="Quanto mais à direita, mais velho é o que o sistema sabe quando decide. Nenhum ponto é o certo: a pergunta é qual idade o seu golpe mais comum perdoa."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Idade do que o sistema sabe ao decidir</text><path d="M26 82H26" stroke="#34d399" stroke-width="4"/><circle cx="26" cy="82" r="8" fill="#34d399"/><text x="26" y="66" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Railgun</text><text x="388" y="66" font-size="15" fill="#e6edf3" text-anchor="end">o próprio evento</text><path d="M26 130H96" stroke="#6aaeff" stroke-width="4"/><circle cx="96" cy="130" r="8" fill="#6aaeff"/><text x="26" y="114" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Rede por cartão</text><text x="388" y="114" font-size="15" fill="#e6edf3" text-anchor="end">a última compra</text><path d="M26 178H150" stroke="#facc15" stroke-width="4"/><circle cx="150" cy="178" r="8" fill="#facc15"/><text x="26" y="162" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Contador do Pitanga</text><text x="388" y="162" font-size="15" fill="#e6edf3" text-anchor="end">cerca de 2 s</text><path d="M26 226H250" stroke="#c084fc" stroke-width="4"/><circle cx="250" cy="226" r="8" fill="#c084fc"/><text x="26" y="210" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">SCARFF</text><text x="388" y="210" font-size="15" fill="#e6edf3" text-anchor="end">lotes de 240 s</text><path d="M26 274H374" stroke="#fb8b8b" stroke-width="4"/><circle cx="374" cy="274" r="8" fill="#fb8b8b"/><text x="26" y="258" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Ant Financial</text><text x="388" y="258" font-size="15" fill="#e6edf3" text-anchor="end">um dia</text><path d="M26 296H388" stroke="#a9b7c6" stroke-width="2"/><path d="M388 296l-10 -6v12z" fill="#a9b7c6"/><text x="26" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">mais novo</text><text x="388" y="318" font-size="15" fill="#a9b7c6" text-anchor="end">mais velho</text></svg>
```

## A pergunta de desenho: quem pode atrasar e quem não pode?
Com as prateleiras e as idades na mesa, o problema de arquitetura fica curto. Cada sinal tem de ir para um dos dois caminhos. No **caminho do pagamento** ele é exato e gasta prazo. No **caminho de preparo** ele é barato e envelhece.

A regra que esta aula defende: um sinal só entra no caminho do pagamento se um atraso de segundos **muda a decisão** e se ele pode ser atualizado em um lugar só, com uma operação curta. Quase nada passa nas duas condições. O que passa costuma ser um contador pequeno por conta, e a parte "Linha a linha" mostra por que ele é indispensável.

## O que fica com as vizinhas
Onde pôr o corte, quanto custa cada erro e quantas pessoas a mesa atende está em [aula:numantifraude]. Os relógios do Pix, a repartição dos milissegundos, o plano quando a nota atrasa e o que é justo dizer a quem foi segurado, em [aula:fraudelinha]. Janela, atraso e estado em fluxo, com calma, em [aula:tempo], [aula:marca] e [aula:estadofluxo]. A gravação do evento junto com a operação, em [aula:outbox]. O caminho inteiro de um Pix, em [aula:pixreal]. Isolar esse ambiente porque a norma pede, em [aula:regula60]. O roteiro da conversa, em [aula:metodosd].

Aqui fica o desenho: onde mora o que o banco sabe, de quando é, e o que ele faz quando não sabe.

# imagine
## O que a bandeira ensina e o que a praia esconde
**Onde acerta.** A salva-vidas não faz conta quando perguntam. A conta já está feita. E a neblina não apaga o que ela sabe: apaga a **validade** do que ela sabe. Trocar a bandeira é uma ação combinada, e não um improviso.

**Onde engana.** Quem entra no mar vê a neblina também. No banco, ninguém de fora percebe que o contador parou. Nem o próprio sistema, se não olhar para o relógio do estado. A praia avisa sozinha, e o banco precisa construir o aviso.

**O que esconde.** Três coisas:

- **A neblina não fecha tudo ao mesmo tempo.** Dá para ver a areia e não o fundo. Trocar a praia inteira para vermelho por causa de um trecho incomoda gente à toa.
- **A vista não volta de uma vez.** Quando a neblina sai, a salva-vidas leva um tempo para saber de novo quem está onde. Bandeira verde no primeiro raio de sol é cedo demais.
- **Quem nunca foi à praia também precisa entrar.** Ela não conhece aquela pessoa. Não conhecer é diferente de desconfiar.

As três viram seções: degradar por sinal, voltar devagar e tratar o vazio.

# preveja
## "Todos os painéis estão verdes, então está funcionando"
Preveja: o contador parou há quinze minutos. Quais alarmes tocam? Memória, processador, erros e tempo de resposta estão normais.

Nenhum. Peng Huang e colegas, da Microsoft, deram nome a essa situação depois de anos operando uma nuvem: **falha cinzenta**. O traço comum é uma diferença de visão. Quem usa o serviço sofre com a falha, e quem deveria detectá-la não vê nada [@huang2017, p. 1]. Eles contam que ela está por trás da maioria dos incidentes que viveram. É o relato de uma empresa, sem números no trecho que lemos.

A saída que propõem é aproximar as duas visões. Para o antifraude, isso quer dizer medir o que a **decisão** sente. A idade do estado, lida por quem decide, no momento em que decide. Um processo que publica "estou vivo" a cada segundo prova que ele publica. Não prova que contou o último Pix.

## "A fila garante exatamente uma vez"
Essa frase aparece em quase toda entrevista sobre fluxo de dados. Ela é verdadeira em um sentido e falsa no que mais importa aqui.

O Apache Flink, um dos motores mais usados, tira retratos coerentes de todo o estado enquanto trabalha. Se cai, volta ao último retrato e relê a fila dali. Dentro dele, cada evento pesa **uma vez** no estado final. O que já saiu para fora é outra história. Paris Carbone e colegas usam uma imagem ótima: se a saída for uma impressora, a volta ao retrato pode imprimir o mesmo texto de novo. Para fora, é preciso que o destino aceite repetição sem efeito ou participe da transação [@carbone2017, p. 1725].

No Banco Pitanga, a "impressora" é o banco de estados, o aviso à cliente e o pedido de retenção. Pergunte de cada seta que **sai** do motor: se isto acontecer duas vezes, o que a pessoa sente? Um contador regravado com o mesmo valor, nada. Uma segunda retenção do mesmo Pix, muito.

## "Dez minutos são dez minutos"
A regra diz: reter a conta que passar de 4 Pix em 10 minutos. Cinco Pix saem nos segundos 50, 200, 350, 500 e 630. Do primeiro ao último são 580 segundos, menos de dez minutos. A regra deve disparar. Dispara?

Muitos motores aproximam a janela que desliza por várias janelas fixas, que começam de tempos em tempos. O intervalo entre um começo e outro se chama **passo**. O programa compara as duas.

```python rodar
from bisect import bisect_left


def exata(tempos, tamanho):
    """maior contagem vista logo depois de cada evento"""
    return max(i + 1 - bisect_left(tempos, t - tamanho) for i, t in enumerate(tempos))


def em_passos(tempos, tamanho, passo):
    inicio, maior = -tamanho, 0
    while inicio <= tempos[-1]:
        dentro = sum(inicio <= t < inicio + tamanho for t in tempos)
        maior = max(maior, dentro)
        inicio += passo
    return maior


tempos = [50, 200, 350, 500, 630]
print("exata:", exata(tempos, 600))
for passo in (300, 60, 10):
    print(
        f"passo de {passo} s:", em_passos(tempos, 600, passo), "| cópias da janela:", 600 // passo
    )
```

Com passo de um minuto, **nenhuma** das dez cópias viu os cinco. A regra escrita no papel e a regra que roda são diferentes, e o painel não mostra erro. Com passo de dez segundos, a contagem acerta neste caso, e o motor passa a manter 60 cópias de cada contador.

O exemplo segue o de João Oliveirinha e colegas, da Feedzai, que acrescentam: o problema pode acontecer com qualquer passo, e diminuí-lo derruba o desempenho [@railgun2020, p. 1-2]. No teste deles, com 500 eventos por segundo, um motor comum só ficou dentro de 250 ms no percentil 99,9 com passo de um minuto ou mais [@railgun2020, p. 5]. Quem mede é quem vende a alternativa, então leia o número com cuidado. O argumento da contagem você acabou de conferir sozinha.

Na entrevista: "a regra é de dez minutos com passo de um. Isso pode deixar de contar um evento na borda. Se a regra vem de norma ou contrato, eu uso janela exata nesse contador e aproximada nos outros".

## "Se o estado está vazio, a conta está limpa"
Última previsão. O serviço lê o estado da conta e recebe nada. O que ele deve concluir?

Há pelo menos quatro histórias atrás do vazio: a conta é nova; é antiga e quase não se mexe; o estado foi apagado em uma manutenção; a leitura falhou. As duas primeiras são fatos sobre a pessoa. As outras são fatos sobre o banco. Um programa que devolve zero nas quatro transforma uma pane em elogio, como [aula:fraudelinha] mostra com quatro caracteres de código.

O conserto é de desenho: o estado devolve sempre três coisas, o **valor**, a **idade** e a **origem** ("calculado", "nunca visto", "indisponível"). Parece burocracia até o caso contado em "Quebre de propósito", em que um campo em branco calou a vigilância de centenas de milhares de contas.

# rodar
## O que Bento e Yara fizeram com os 45 minutos
A primeira passada mostrou o ponto da virada. Aqui está a conversa inteira, com o que cada trecho comprou. O banco e as falas são fictícios.

**Minutos 0 a 6. Bento pergunta.** "O que acontece com um Pix suspeito: segura, recusa ou avisa?" Yara: segura para análise. "Que golpe dói mais hoje?" Conta tomada que esvazia em um minuto. Essa resposta vale mais do que o volume, porque diz que a prateleira dos **minutos** é a que importa. "Quem decide o que fazer quando não sabemos?" A área de risco. Bento escreve esse nome no canto do quadro.

**Minutos 6 a 12. A conta.** 8 milhões por dia, 93 por segundo na média, 741 no pico. Ele não para no volume. "Cada Pix atualiza três chaves: a conta, o aparelho e o destino. São 2.223 atualizações de estado por segundo no pico." Yara levanta os olhos. Quase toda candidata esquece de multiplicar.

**Minutos 12 a 22. O desenho em três etapas,** como você viu.

**Minutos 22 a 34. Yara escolhe um ponto e aperta.** O contador parou. Bento põe a idade ao lado do estado. Ela continua: "Ótimo. O contador **voltou**. Em quanto tempo você volta a usar o modelo?" Ele responde "na hora" e percebe que chutou. A próxima seção é a conta que ele fez no quadro.

**Minutos 34 a 41. Riscos.** Bento diz três, em ordem: o estado velho sem alarme, a conta quente e a diferença entre o dado do treino e o da produção. Para cada um, um número a vigiar.

**Minutos 41 a 45. Fecho.** "Eu começaria com a regra local e o contador por conta. O modelo entra depois, em sombra. Se eu tivesse mais uma hora, estudaria o destino do dinheiro, que hoje só conto."

::: exemplo O que mudou a avaliação de Yara
**A favor:** multiplicou as chaves; pôs idade no estado; refez uma resposta em voz alta quando viu que tinha chutado.

**Contra:** demorou a separar conta, aparelho e destino; não falou do que a cliente vê.

**Pergunta que ela guardou:** o que acontece com a cliente nova, sem estado?
:::

## A conta que cabe no canto do quadro
O volume por segundo é a conta que todo mundo faz. A do estado é a que muda o desenho. Bento a fez em quatro linhas, com números inventados que ele pediu a Yara para confirmar.

1. **Quantas chaves.** 30 milhões de contas ativas, 40 milhões de aparelhos e 50 milhões de destinos: 120 milhões.
2. **Quanto por chave.** Dois contadores por janela, três janelas, datas e versão: uns 200 bytes. São 24 GB. Cabe na memória de poucas máquinas, e com duas cópias, 48 GB.
3. **Quantas escritas.** 2.223 por segundo no pico. É pouco para um banco de chave e valor.
4. **Quantas leituras.** As mesmas três chaves por Pix, no mesmo pico. A leitura não é maior que a escrita, então **cópia só de leitura ajuda pouco**.

A quarta linha surpreende. Em uma loja ou rede social, lê-se muito mais do que se escreve, e a resposta de manual é acrescentar réplicas de leitura. Aqui cada pagamento lê e escreve. Quem recita a receita perde o ponto.

O que esses números decidem? Que o gargalo não será o espaço nem a vazão média. Serão três coisas que a média não mostra: a chave quente, a volta depois da parada e a demora do pior caso. A conversa pode ir direto para elas.

Se alguém pedir histórico de um ano por conta, a segunda linha muda de tamanho. Mande a prateleira das semanas para um cálculo diário que grava só o **resumo**. O detalhe fica no armazém barato, fora do caminho.

## A idade tem um piso, e nenhum limite abaixo dele funciona
De onde sai a idade de um sinal? De três atrasos em fila. O evento demora a chegar ao contador ($L$). O contador publica de tempos em tempos ($W$). E a leitura demora um pouco ($d$).

::: teorema Piso e teto da idade
Se cada evento chega ao contador em até $L$, exatamente $L$ no caso mais desfavorável considerado, se o contador publica a cada $W$ e se a leitura leva $d$, então a idade $a$ do valor lido fica entre
$$ L + d \;\le\; a \;\le\; L + W + d . $$
Se o limite de idade $A$ é menor que $L + d$, o sinal **nunca** é aceito.
:::

::: demonstracao
Logo depois de uma publicação, o valor já conta tudo até $L$ atrás; a leitura soma $d$. É o menor caso. Imediatamente antes da publicação seguinte passou mais um intervalo $W$, e a idade cresceu exatamente isso. É o maior caso. Entre os dois ela cresce junto com o relógio. Se $A < L + d$, até o menor valor possível passa do limite.
:::

O resultado, nessa forma, é de Amit Rajula, em um trabalho de 2026 sobre sinais que alimentam modelos [@rajula2026, p. 4]. Ele montou o fluxo com ferramentas reais e achou a virada onde a fórmula previa: abaixo do limiar, a taxa de decisões erradas ia a 35%; acima, a quase zero [@rajula2026, p. 6-7]. É autor único, sem revisão por pares, com carga artificial. A conta dá para conferir à mão.

Ponha os números do Pitanga, inventados: $L = 1{,}5$ s, $W = 0{,}5$ s, $d = 0{,}01$ s. A idade em dia bom fica entre 1,5 e 2 segundos, e o "2 segundos" da primeira passada tem agora uma origem. Um limite de 1 segundo, pedido por alguém zeloso na reunião, desligaria o modelo **para sempre**, com tudo funcionando.

O mesmo trabalho relata dois defeitos que apareceram só no sistema montado. Em um deles, o contador publicava **quando chegava evento**, e não de tempos em tempos. Uma conta quieta ficava com a idade crescendo sem fim [@rajula2026, p. 6]. Pense em quem usa o Pix uma vez por mês: o estado dela está perfeito e parece velho. A saída é medir a idade pelo **fluxo**, e não pela conta: até que instante o contador já leu a fila inteira, tenha ou não havido Pix daquela pessoa.

## De onde sai o 60, se não for de um palpite
Yara perguntou "por que 60 segundos, e não outro número?". A primeira passada comparou três limites pelo volume de Pix não vistos. Dá para chegar mais perto da resposta olhando o **ritmo do golpe**.

Suponha que a área de risco reconstruiu 200 casos de conta tomada e mediu, em cada um, quanto do dinheiro saiu até cada instante depois do primeiro pagamento. Os números são inventados.

| Tempo desde o primeiro Pix do golpe | Parte do dinheiro que já saiu |
|---|---|
| 5 s | 12% |
| 20 s | 30% |
| 60 s | 55% |
| 5 min | 90% |

O sinal dos minutos só ajuda **depois** de enxergar os primeiros pagamentos. Com idade de 2 segundos, ele alcança o golpe quando pouco saiu, e ainda pode proteger cerca de nove décimos. Com 60 segundos, chega quando mais da metade já foi. O limite de 60 aceita operar, em um dia ruim, com um sinal que protege **menos da metade** do que protegia.

Isso muda a frase da defesa. "Sessenta segundos, porque acima disso o sinal perde mais da metade do valor, e abaixo de vinte eu trocaria de modo em atrasos comuns, que incomodam gente honesta. Se o ritmo do golpe mudar, o número muda." Há dado, há troca e há gatilho de revisão.

Duas cautelas. A tabela vem dos casos **descobertos**, e o golpe mais rápido pode ser justamente o menos descoberto. E ela muda por causa da própria defesa: quem é barrado aos vinte segundos deixa um registro que parece golpe pequeno. Refaça-a a cada seis meses.

## O contador voltou, e o banco continua cego por quarenta minutos
Agora a pergunta de Yara. O contador ficou parado 900 segundos. Os eventos não se perderam: esperaram na fila. Ele volta e precisa ler o que acumulou **enquanto chegam novos**.

::: teorema Tempo para alcançar
Um leitor parado por $S$ segundos, com chegada constante de $\lambda$ eventos por segundo e capacidade $\mu > \lambda$, zera a fila em
$$ T = \frac{S\,\lambda}{\mu - \lambda} $$
segundos depois de voltar. Se $\mu \le \lambda$, nunca.
:::

::: demonstracao
Na volta há $S\lambda$ eventos na fila. A cada segundo saem $\mu$ e entram $\lambda$: a fila encolhe $\mu - \lambda$ por segundo. Ela zera quando $S\lambda = (\mu-\lambda)T$. Se $\mu \le \lambda$, ela não encolhe.
:::

A pessoa que desenhou o sistema escolheu $\mu$ com folga para o pico, digamos 1.000 por segundo para 741. A folga parece boa: 35%. O programa compara três jeitos de voltar.

```python rodar
def alcancar(parada, chegam, atende):
    """segundos até a fila acumulada acabar"""
    if atende <= chegam:
        return None
    return parada * chegam / (atende - chegam)


parada, janela = 900, 600
print("chegam atende | ler tudo | só a janela | recomeçar")
for chegam in (93, 400, 741):
    for atende in (800, 1000, 3000):
        tudo = alcancar(parada, chegam, atende)
        curta = alcancar(janela, chegam, atende)
        print(
            f"{chegam:>6} {atende:>6} | {tudo / 60:>4.0f} min"
            f" | {curta / 60:>7.0f} min |"
            f" {janela / 60:>5.0f} min"
        )
```

Leia a linha 741 e 1.000. A pane durou 15 minutos, e **a volta dura 43**. O banco passa quase uma hora na regra local por causa de um quarto de hora de parada. De madrugada, com 93 por segundo, a mesma pane se resolve em menos de dois minutos. É a mesma máquina e o mesmo código. A folga para aguentar o pico não é a folga para **se recuperar** no pico.

As outras colunas mostram duas ideias boas:

- **Só a janela.** O contador é dos últimos 10 minutos. O que aconteceu há 14 minutos não entra na conta. Pular esses eventos encurta a volta para 29 minutos.
- **Recomeçar.** Ligar um contador zerado lendo só o que chega agora. Em 10 minutos ele viu a janela inteira e está certo, qualquer que seja a fila.

A terceira parece mágica e tem um preço: durante esses 10 minutos ela **conta de menos**. A idade é ótima, e o valor está incompleto. Um sistema que só olha a idade a aceitaria. Por isso o estado precisa declarar também desde quando conta. O desenho mais robusto usa dois leitores, um que recomeça e outro que relê, e fica com o que terminar primeiro.

```svg alt="Linha do tempo: 15 minutos de contador parado, seguidos de três formas de voltar: ler tudo leva 43 minutos, ler só a janela leva 29 e recomeçar do zero leva 10" legenda="A parte vermelha é a pane, igual nas três. A amarela é o tempo ainda na regra local depois que o contador voltou, no pico."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Depois de 15 minutos parado, no pico</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">ler toda a fila</text><rect x="14" y="68" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="68" width="254" height="24" rx="4" fill="#facc15"/><text x="58.25" y="85" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="229.35000000000002" y="85" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">43</text><text x="14" y="118" font-size="15" fill="#e6edf3" text-anchor="start">ler só os últimos 10 minutos</text><rect x="14" y="126" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="126" width="171" height="24" rx="4" fill="#facc15"/><text x="58.25" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="188.05" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">29</text><text x="14" y="176" font-size="15" fill="#e6edf3" text-anchor="start">recomeçar do zero</text><rect x="14" y="184" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="184" width="59" height="24" rx="4" fill="#facc15"/><text x="58.25" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="132.0" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">10</text><rect x="14" y="226" width="16" height="14" rx="3" fill="#fb8b8b"/><text x="38" y="238" font-size="15" fill="#fb8b8b" text-anchor="start">parado</text><rect x="176" y="226" width="16" height="14" rx="3" fill="#facc15"/><text x="200" y="238" font-size="15" fill="#facc15" text-anchor="start">ainda na regra (min)</text></svg>
```

A frase para a entrevista: "**eu dimensiono o contador pela volta, e não pelo pico**. Se quero voltar em cinco minutos de uma parada de quinze, preciso de quatro vezes a chegada". A conta: $900 \cdot 741/(\mu - 741) = 300$ dá $\mu = 2.964$, exatamente $4\lambda$.

::: limite O que a conta esconde
Chegada constante não existe, e o pico pode subir durante a pane, porque as pessoas tentam de novo. Reler também pesa em outras partes, como o banco de estados, que recebe escritas quatro vezes mais depressa. E a capacidade de leitura costuma cair logo depois de uma queda. Adriano Vogel e colegas derrubaram partes de três motores de fluxo e mediram a volta. Um deles não se recuperou por inteiro na janela de cinco minutos em 4 de 10 falhas maiores [@vogel2024, p. 10]. Versões mudam; meça a sua.
:::

## Voltar também precisa de regra
O contador está quase em dia. A idade passa de 63 segundos para 57, volta a 64, cai a 59. Com um limite só, o sistema troca de modo a cada leitura. Duas pessoas iguais, no mesmo minuto, recebem respostas diferentes.

```python rodar
def trocas(idades, sai, volta):
    """sai: idade que liga a regra; volta: a que desliga"""
    regra, n, em_regra = False, 0, 0
    for idade in idades:
        nova = idade > (volta if regra else sai)
        n += nova != regra
        regra = nova
        em_regra += regra
    return n, em_regra


idades = [2, 30, 58, 63, 57, 64, 59, 66, 58, 61, 40, 8, 3]
print("um limite só:", trocas(idades, 60, 60))
print("sai em 60, volta em 20:", trocas(idades, 60, 20))
```

Com um limite, foram 8 trocas em 13 leituras. Com dois, a regra entra aos 60 segundos e só sai quando a idade cai a 20: 2 trocas. O preço está no segundo número: 8 leituras na regra em vez de 4. Fica-se mais tempo no modo cauteloso em troca de um comportamento que alguém consegue explicar.

Na sala, a frase é "entro rápido e saio devagar". O nome é **histerese**, e o termostato da geladeira faz a mesma coisa.

# linhas
## Os dois segundos normais também têm um ponto cego
A linha 4 do caso diz que o modelo enxerga com até 60 segundos de atraso. Vale olhar o que cabe no atraso **normal**, o de 2 segundos.

Uma conta tomada por outra pessoa pode fazer vários pagamentos em sequência rápida. Cada um lê o estado, e o estado ainda não contou os anteriores. Para a decisão, todos parecem o primeiro do dia.

::: teorema O que o atraso esconde
Se o estado tem idade $a$ e os pagamentos de uma conta chegam a no máximo $r$ por segundo, a contagem lida pode estar abaixo da verdadeira em até $\lceil r\,a \rceil$ pagamentos. Um limite de $k$ pagamentos por janela, conferido só no estado atrasado, pode deixar passar até $k + \lceil r\,a \rceil$.
:::

::: demonstracao
O estado conta tudo até o instante $t - a$. Faltam os pagamentos feitos depois disso, em um intervalo de duração $a$. Neles cabem no máximo $\lceil r\,a \rceil$ pagamentos. O sistema só para quando o valor lido chega a $k$, e nesse momento a contagem verdadeira pode ser maior justamente por essa diferença.
:::

A defesa tem duas peças. A primeira baixa $r$: o banco **processa um pagamento de cada vez por conta**, o que o saldo já exige. A segunda tira um contador do caminho lento. Um número pequeno por conta, quantos Pix e quanto dinheiro nos últimos minutos, é atualizado **no mesmo lugar e na mesma operação** que reserva o saldo. Não há atraso, porque não há cópia.

Não contradiz a decisão da primeira passada? Lá foi recusado contar no banco de pagamentos com uma consulta pesada sobre o histórico. Aqui se soma um em uma linha que já ia ser gravada. Uma lê centenas de registros; a outra toca um.

A equipe da Feedzai chegou a uma solução parecida para o resumo por cartão. O valor novo vai primeiro para a memória, de onde a próxima compra o lê, e só depois, sem esperar, para o disco. Eles dizem que evitar a escrita síncrona foi indispensável para cumprir o prazo nos piores casos [@branco2020, p. 7, 9]. O preço está escondido: se a máquina cai antes da gravação, aquele pedaço de memória se perde, e alguém precisa refazê-lo pela fila.

```svg alt="Dois contadores para a mesma conta: um pequeno e exato, junto do saldo, no caminho do pagamento; outro rico e atrasado, alimentado pela fila de eventos" legenda="A decisão lê os dois. O pequeno pega a sequência rápida, e o rico pega o que foge do costume. Se o rico envelhece, o pequeno continua valendo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="18" width="96" height="54" rx="9" fill="#3d2738" stroke="#f472b6" stroke-width="2" /><text x="60" y="50" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Pix</text><rect x="148" y="18" width="112" height="54" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="204" y="50" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Decisão</text><rect x="300" y="18" width="88" height="54" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="344" y="50" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">resposta</text><rect x="148" y="112" width="112" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="204" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Contador</text><text x="204" y="157" font-size="15" fill="#34d399" text-anchor="middle">exato</text><rect x="276" y="112" width="112" height="58" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="332" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Estado</text><text x="332" y="157" font-size="15" fill="#c084fc" text-anchor="middle">até 60 s</text><rect x="12" y="214" width="96" height="54" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="60" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Fila</text><rect x="276" y="214" width="112" height="54" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="332" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Contagem</text><path d="M108 45H138" fill="none" stroke="#a9bdd3" stroke-width="2.5" /><path d="M148 45l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M108 45H138"/></circle><path d="M260 45H290" fill="none" stroke="#a9bdd3" stroke-width="2.5" /><path d="M300 45l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M260 45H290"/></circle><path d="M204 112V82" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M204 72l-6 10h12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M204 112V82"/></circle><path d="M332 112C332 88 270 96 246 80" fill="none" stroke="#c084fc" stroke-width="2.5" /><path d="M238 73l5 11 7 -9z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" repeatCount="indefinite" path="M332 112C332 88 270 96 246 80"/></circle><path d="M60 72V204" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M60 214l-6 -10h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M60 72V204"/></circle><path d="M108 241H266" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M276 241l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M108 241H266"/></circle><path d="M332 214V180" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M332 170l-6 10h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M332 214V180"/></circle><text x="188" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">cópia do evento</text></svg>
```

## Como medir a idade sem confiar em quem envelheceu
Se o próprio contador informa a sua idade, quem avisa quando ele para? Um processo travado não atualiza o aviso de que travou. A medida precisa vir de fora.

A técnica mais honesta é um **evento-sonda**. A cada segundo, um programa independente põe na fila um pagamento de mentira, de uma conta de teste, com a hora dentro. Ele atravessa o mesmo caminho dos outros. O serviço que decide lê o estado da conta de teste e subtrai: agora menos a hora da última sonda contada. Essa diferença inclui fila, contagem, gravação e leitura. Se qualquer peça parar, o número cresce sozinho.

Quatro cuidados evitam que a sonda minta. Uma sonda **por partição**, porque uma parte parada se esconde na média. O relógio que põe a hora e o que a compara precisam estar acertados; meça a diferença entre eles. A conta de teste fica fora dos relatórios e das regras. E a ausência da sonda é o pior caso, e não "sem dado".

Repare no papel de quem lê. A idade é conferida por **quem decide**, no momento da decisão, e não por um painel que alguém olha depois. O alarme acorda a equipe. A conferência protege a cliente enquanto a equipe não acorda.

## Ler o estado é onde o prazo costuma estourar
O caso reserva 10 ms para ler o estado e 40 para o modelo. A intuição diz que o modelo é o perigo. O mesmo artigo da Feedzai conta que, em suas instalações comuns, um pagamento leva em média de 2 a 3 ms, e que a maior fonte de demora nos percentis altos era **buscar perfis em sistemas externos** [@branco2020, p. 9]. O modelo é conta em memória. O estado é uma viagem pela rede.

Três decisões saem daí. Busque as três chaves, conta, aparelho e destino, ao mesmo tempo, e não uma depois da outra. Dê a cada busca um prazo próprio, menor que o total. E trate a que não voltou como sinal ausente, com nome, em vez de derrubar a decisão inteira. A conta de por que três buscas juntas atrasam mais do que uma está em [aula:cauda].

## Onde mora a decisão: dentro do pagamento ou em um serviço ao lado?
O quadro mostra uma caixa "Decisão". Yara pode perguntar se ela é um programa à parte. As duas respostas têm defensores, e a diferença aparece no dia ruim.

| | Dentro do programa de pagamento | Serviço separado |
|---|---|---|
| Viagem pela rede | Nenhuma para decidir; só para ler o estado | Uma a mais, com o seu próprio pior caso |
| Mudar uma regra | Pede atualizar o pagamento, se a regra não vier de fora | Muda sozinho |
| Se a decisão quebra | Pode levar o pagamento junto | O pagamento continua, com o modo mínimo |
| Quem responde às três da manhã | A equipe de pagamentos | A equipe de risco e dados |
| Usar também no cartão e no boleto | Copiar | Chamar |

Há um arranjo do meio, que o Pitanga adota. O serviço separado decide no dia comum. O programa de pagamento carrega dentro de si uma versão **pequena**: o contador exato, os tetos e as regras do modo mínimo, atualizadas de hora em hora. Se o serviço não responde em 100 ms, a versão de dentro decide na mesma hora, sem pedir nada a ninguém.

O detalhe importa porque a regra local é o que sobra quando a rede falha. Se ela morar do outro lado da rede, some junto. O teste é direto: desligue o cabo entre os dois e faça um Pix. O preço do arranjo é manter duas versões de uma regra, e um dia elas vão divergir. Registre qual versão decidiu e compare as duas toda noite.

## Dividir a conta quente traz de volta o problema do repetido
O desafio da primeira passada dividiu o contador do recebedor popular em três partes. O conserto do "Quebre de propósito" guardou os identificadores já vistos. Junte os dois e aparece um defeito que cada um, sozinho, não tem.

O evento repetido chega de novo. Para qual das três partes ele vai? Se as partes se revezam, provavelmente para **outra**, que nunca o viu.

```python rodar
from random import Random
from zlib import crc32


def contar(eventos, partes, escolher):
    vistos = [set() for _ in range(partes)]
    carga = [0] * partes
    for n, pix in enumerate(eventos):
        p = escolher(n, pix) % partes
        carga[p] += 1
        vistos[p].add(pix)
    return sum(len(v) for v in vistos), carga


def fabricar(n):
    pagos = [f"pix-{i}" for i in range(n)]
    eventos = pagos + pagos[::10]
    Random(5).shuffle(eventos)
    return pagos, eventos


pagos, eventos = fabricar(9000)
jeitos = {
    "rodízio": lambda n, pix: n,
    "pelo código do Pix": lambda n, pix: crc32(pix.encode()),
}
print("pagamentos de verdade:", len(pagos))
for nome, jeito in jeitos.items():
    total, carga = contar(eventos, 3, jeito)
    print(f"{nome}: total {total}, carga {carga}")
```

Com rodízio, a carga fica perfeita, e o total conta 621 pagamentos que não existiram. Escolhendo a parte pelo **código do próprio Pix**, o repetido cai sempre onde o original caiu, e a contagem fecha em 9.000. A carga sai um pouco desigual, e isso não incomoda ninguém.

::: teorema Dividir sem perder o repetido
Se a parte de cada evento é uma função só do identificador dele, e cada parte ignora identificadores que já viu, então a soma das partes é o número de identificadores distintos, com qualquer repetição e em qualquer ordem.
:::

::: demonstracao
Todas as cópias de um identificador vão para a mesma parte, porque a função dá sempre a mesma resposta. Naquela parte, a primeira cópia soma um, e as outras, zero. Cada identificador contribui com exatamente um, em exatamente uma parte. A soma sobre as partes é a quantidade de identificadores.
:::

Existe uma técnica mais esperta para equilibrar a carga, em que cada mensagem escolhe entre duas partes a que está mais vazia. Muhammad Nasir e colegas mediram ganhos de até 60% na vazão em um sistema real [@nasir2015, p. 1]. Ela serve para contas em que repetir não faz mal. Aqui, duas cópias do mesmo Pix podem escolher partes diferentes. Use-a só com a repetição eliminada **antes**. É o tipo de conflito entre duas boas ideias que uma entrevistadora experiente procura.

## Por quanto tempo lembrar o que já foi visto
Guardar todos os identificadores para sempre não cabe. Guardar pouco deixa o repetido entrar. Quanto guardar?

::: teorema Lembrar uma janela é suficiente
Um contador soma os eventos cujo **instante de ocorrência** está nos últimos $W$ segundos do relógio do fluxo, e descarta os mais velhos ao chegar. Se ele guarda os identificadores dos eventos ocorridos nos últimos $W$ segundos, nenhum repetido é contado duas vezes, por mais tarde que chegue.
:::

::: demonstracao
Seja um repetido de um evento ocorrido no instante $o$. Quando ele chega, o relógio do fluxo marca $m$. Se $o < m - W$, ele é velho e é descartado sem contar. Se $o \ge m - W$, o identificador do original ainda está guardado, porque a memória cobre exatamente esse intervalo, e ele é reconhecido.
:::

A prova depende de uma palavra: **ocorrência**. Se o contador usa a hora de chegada, um Pix das 14h entregue de novo às 14h20 parece novo. Com a hora em que o fato aconteceu, ele é velho e sai. A economia é grande: no pico, $741 \times 600 = 444.600$ identificadores. Com 40 bytes cada, por chute, são menos de 18 MB. Cabe na memória de qualquer máquina.

O que se perde são os eventos **novos** que chegam atrasados mais de dez minutos. Eles não entram na contagem dos minutos e precisam entrar na das semanas. Conte-os: se forem muitos, há uma pane mais adiante na fila que ninguém viu.

## Esperar o evento atrasado ou decidir com o que há?
Em relatórios, costuma-se esperar a janela fechar para publicar um número certo. Quem decide sobre um pagamento não pode. Tyler Akidau e colegas, do Google, escreveram o modelo que separa duas perguntas: em que janela o fato aconteceu, e **quando** publicar o resultado, sabendo que ele pode mudar. Citam a detecção de abuso como exemplo em que a maioria dos dados agora vale mais do que todos depois [@akidau2015, p. 1802].

Para o Pitanga, isso vira três regras. O contador dos minutos publica sempre, sem esperar. O das semanas espera e fecha de madrugada. E a **decisão tomada não é reescrita** quando o evento atrasado chega. Ela abre uma conferência, como em [aula:fraudelinha].

## O retrato do estado decide quanto se relê
Se a máquina do contador quebra, o estado em memória some. O motor volta ao último **retrato** gravado e relê a fila a partir dele. De quanto em quanto tempo tirar o retrato?

Chame o intervalo de $I$ e o tempo para trocar a máquina de $R$. A quebra cai em um ponto qualquer do intervalo, então, em média, relê-se $I/2$ de eventos já contados, mais os que chegaram durante $R$. A volta média leva

$$ T = \Big(\frac{I}{2} + R\Big)\frac{\lambda}{\mu-\lambda} . $$

Com retrato a cada 10 minutos, troca em 1 minuto e os números do pico, são $360 \times 2{,}86 \approx 1.030$ segundos, 17 minutos. Com retrato a cada minuto, $90 \times 2{,}86 \approx 257$, pouco mais de 4 minutos. O retrato frequente custa escrita constante, e guardar só o que mudou desde o anterior reduz esse custo, recurso que o Flink descreve [@carbone2017, p. 1724].

Repare no que a fórmula **não** recompensa. Baixar o retrato de 10 segundos para 1 quase não muda nada, porque $R$ domina. Trocar a máquina mais rápido ou aumentar $\mu$ rende mais. Antes de afinar um número, veja se ele ainda é a maior parcela.

## Regra e modelo envelhecem em ritmos diferentes
Por que manter regras escritas à mão, se o modelo acerta mais? A resposta comum é "porque explicam melhor". Há uma razão de arquitetura mais forte: **o tempo até mudar**.

Um golpe novo aparece na terça. O modelo só aprende depois que alguém o rotula, e os rótulos chegam em semanas. No sistema da Ant Financial, o modelo é refeito todo dia, e os autores explicam que não treinam na hora porque os rótulos vêm atrasados, do retorno das pessoas [@titant2019, p. 7]. Uma regra escrita na terça à tarde protege na terça à noite.

A pressa cobra. Uma regra nova é código em produção que segura dinheiro de gente. Ela precisa do mesmo cuidado: rodar primeiro em **sombra**, contando quem seguraria; ter dona e data de vencimento; valer para uma parcela pequena antes de valer para todos; e poder ser desligada em um minuto. Regras sem vencimento se acumulam, e dois anos depois ninguém sabe qual delas prende Noêmia.

No desenho, isso é uma caixa: um lugar único de onde a decisão lê as regras em vigor, com versão. Se cada serviço guarda a sua cópia, há minutos em que duas pessoas são julgadas por livros diferentes.

## O modelo treinou com um estado que ninguém teria visto
A linha 1 do caso esconde uma etapa anterior: alguém treinou o modelo com o histórico. De que instante eram os dados do treino?

A tabela tem três valores do contador da conta A. O das 10h19 só ficou **visível** às 10h22, por causa do atraso do fluxo. Dois Pix da conta A, às 10h05 e às 10h20. Qual contagem usar para treinar?

```sql rodar
create table pagamento(id int, conta text, hora time);
insert into pagamento values
 (1, 'A', '10:05'), (2, 'A', '10:20'), (3, 'B', '10:20');
create table estado(conta text, n int, feito time,
  visivel time);
insert into estado values
 ('A', 1, '10:00', '10:01'), ('A', 4, '10:19', '10:22'),
 ('A', 9, '11:00', '11:01'), ('B', 2, '10:10', '10:11');
select p.id,
  (select arg_max(n, feito) from estado e
    where e.conta = p.conta) as ultimo,
  (select arg_max(n, feito) from estado e
    where e.conta = p.conta and feito <= p.hora) as feito_ate,
  (select arg_max(n, feito) from estado e
    where e.conta = p.conta and visivel <= p.hora) as lido
from pagamento p order by p.id;
```

Três respostas para o Pix das 10h20. A primeira coluna usa o último valor que existe: 9, calculado **quarenta minutos depois** do pagamento. É espiar o futuro. O modelo aprende que fraudes têm contagem alta, porque a contagem alta veio depois da fraude, e brilha no teste.

A segunda usa o que já tinha sido calculado até ali: 4. É a correção que quase todo guia recomenda. Só que às 10h20, em produção, o serviço leria **1**, porque o 4 ainda não estava visível. A terceira coluna é a honesta. O modelo treinado com a segunda espera um mundo mais atual do que o dele.

O defeito tem uma versão ainda mais comum, em que as duas equipes usam a mesma palavra para coisas diferentes. Xuanhe Zhou e colegas citam um caso de fraude em um banco digital: no serviço, "saldo da conta" era o de agora; no treino, o do dia anterior. E relatam que conferir a coerência entre os dois lados pode levar meses, até um ano [@zhou2025, p. 2].

A defesa mais simples é não reconstruir: **grave, a cada decisão, o que o serviço leu**, com valor e idade. Esse registro é o melhor conjunto de treino que existe, porque é o mundo que o modelo vai encontrar. Também é a prova para a revisão que uma cliente pode pedir [@lgpd, art. 20]. O custo é guardar dado pessoal com prazo e dono, como em [aula:lgpd].

## Degradar por sinal, e não o sistema inteiro
"Modelo ou regra" é uma chave de luz. Com três prateleiras, dá para fazer melhor. Escreva a tabela com a área de risco, em um dia calmo.

| O que está bom | Modo | O que se faz | O que se perde |
|---|---|---|---|
| Tudo | Completo | Modelo e regras | Nada |
| Minutos velhos; semanas e contador exato bons | Sem minutos | Modelo **reduzido**, treinado sem esses sinais | A rajada entre contas e aparelhos |
| Só o contador exato | Local | Valor, destino novo e limite por conta | O costume da pessoa |
| Modelo sem resposta | Regras | As regras, com os sinais que houver | O que só o modelo combina |
| Nem o contador exato | Mínimo | Teto baixo por pagamento, e o resto espera confirmação | Quase tudo; chame alguém |

Três detalhes separam a tabela boa da bonita. **Cada linha foi ensaiada**, desligando o sinal de propósito. **O modo entra no registro** de cada decisão. E **o modo não vale para o banco inteiro** se o problema for em uma parte: se a partição 7 do contador atrasou, só as contas dela mudam de modo. A idade se mede por partição, e a pior partição é a que interessa, não a média.

A resolução do Conselho Monetário inclui, entre os requisitos de quem se liga aos sistemas do mercado financeiro, controles para **prevenir, detectar e responder** a fraudes [@cmn4893, art. 3º-A, II]. O texto não diz como. Uma tabela ensaiada, com dono e registro, é uma forma de mostrar que o controle existe também quando algo cai. Essa leitura é da aula.

# quebre
## Um campo em branco calou a vigilância por quase três anos
Em outubro de 2012, um grande banco australiano juntou dados de dois sistemas. Um campo que dizia se a conta era pessoal ou comercial ficou **vazio** em 778.370 contas. As regras automáticas de vigilância contra lavagem de dinheiro dependiam desse campo. Sem ele, elas não funcionavam como deviam naquelas contas [@cba2018, p. 11].

Nada caiu. O sistema rodava todos os dias e gerava alertas sobre as outras contas. O erro foi achado em junho de 2014. A causa foi corrigida em setembro. O preenchimento de **todas** as contas afetadas só terminou em outubro de 2015. O documento, assinado pelo banco e pelo regulador, diz que o número de transações que ficaram sem vigilância é desconhecido, e atribui a demora à falta de processos de garantia [@cba2018, p. 11, 20].

É vigilância contra lavagem, feita depois do pagamento, e não o antifraude deste caso. A anatomia é a mesma. Leia com as ferramentas da aula:

- O estado estava **presente e incompleto**, e ninguém distinguia as duas coisas.
- A regra, diante do vazio, ficou **calada**. O silêncio foi lido como "nada suspeito".
- O conserto teve três datas: achar, parar de errar e **refazer o passado**. A terceira foi a mais longa. Quem planeja só as duas primeiras promete a metade.

O teste que pegaria isso é barato: todo dia, quantas contas **ativas** não foram avaliadas por nenhuma regra? O número deveria ser perto de zero. Ele não olha a qualidade do alerta. Olha se alguém ficou de fora.

## O tipo novo de evento que ninguém avisou
O mesmo documento traz um segundo caso, ainda mais parecido com um fluxo de eventos. O banco criou um código novo, 5000, para certos depósitos em dinheiro nas máquinas. Era para consertar uma mensagem de erro na tela do cliente. O processo que procurava depósitos grandes, para informar à autoridade, continuou buscando só os dois códigos antigos.

De novembro de 2012 a setembro de 2015, **53.506** comunicações obrigatórias deixaram de sair. Quem percebeu foi a autoridade, ao procurar duas que deveriam ter chegado [@cba2018, p. 10].

Troque os nomes. A equipe do Pix cria um tipo novo de pagamento, com aproximação do celular. O contador de risco filtra por tipo e o ignora. A contagem fica baixa **para quem usa a novidade**, e o painel de latência está ótimo. A defesa é uma regra na borda do contador: tipo desconhecido não é ignorado, vai para uma lista com alarme. E um acordo sobre o evento, com quem produz e quem consome, assunto de [aula:sdcontrato].

A penalidade acertada entre banco e regulador, por um conjunto de falhas maior do que estas duas, foi de 700 milhões de dólares australianos, sujeita à aprovação do tribunal [@cba2018].

## Reler a fila de novo retém a cliente de novo
O contador voltou e está relendo 40 minutos de eventos. A equipe, orgulhosa, usou o mesmo programa que decide. Ele relê o Pix de Socorro das 14h05, já concluído, acha a contagem alta e manda **reter**. Socorro recebe às 14h50 um aviso sobre um pagamento que fez, e que já chegou.

Reler é seguro para o que só **conta**. É perigoso para o que **age**. Separe os dois em programas diferentes: um atualiza estado, e o outro toma decisões e nunca lê o passado. Se precisar reler com o que age, para corrigir decisões, faça-o com as ações desligadas e uma pessoa olhando a lista do que mudaria.

## Um número de fornecedor não é um número seu
Esta aula cita trabalhos da Feedzai, da Ant Financial, do eBay e de uma empresa belga de pagamentos. Todos foram escritos, no todo ou em parte, por quem construiu o que mede. O protótipo Railgun foi testado com 500 eventos por segundo, em uma máquina de cálculo, sem réplica na fila [@railgun2020, p. 5]. Os próprios autores dizem que a recuperação depois de falha ainda precisava ser validada [@railgun2020, p. 6]. É exatamente a parte que decide a sua noite de sexta.

Isso não torna os textos inúteis. O **mecanismo** que descrevem, como a janela de passo fixo que perde um evento, se confere no papel. O **desempenho** só se confere na sua casa. Em uma entrevista, cite o mecanismo e diga que mediria o número.

E falta uma parte da literatura. Quase nada do que lemos descreve a queda de um antifraude, quanto durou e o que se perdeu. As empresas publicam o que funcionou. A ausência é informação: quando alguém disser que "ninguém tem esse problema", o mais provável é que ninguém tenha publicado.

## A cliente nova não tem estado, e isso não é um crime
Noêmia abriu a primeira conta ontem para receber o salário. Todas as prateleiras dela estão vazias. Se o sistema trata vazio como suspeito, ela será parada em cada compra da primeira semana, justamente quando decide se confia no banco. Se trata vazio como limpo, quem abre contas para receber dinheiro de golpe agradece.

Nenhum dos dois. "Nunca visto" é um terceiro valor, com regra própria: limites iniciais explicados na abertura, que crescem com o uso; confirmações leves; um caminho rápido de revisão. O modelo reduzido, treinado só com contas novas, tende a servir melhor a ela do que o completo com buracos.

Meça o resultado por tempo de conta. Se as contas de primeira semana são retidas muito mais, o problema pode ser o desenho do estado, e não o comportamento delas. Por que o mesmo corte pesa mais sobre quem tem pouco histórico está provado em [aula:fraudelinha].

## Quem divide o aparelho divide a suspeita
O estado por aparelho é um dos sinais mais úteis e um dos mais injustos. Um celular usado por três pessoas da família, um computador de biblioteca, a máquina da associação de moradores: para o contador, é "um aparelho com muitas contas". É o mesmo desenho de um celular usado para golpes.

A chave não sabe a diferença. Quem decide precisa combinar: aparelho compartilhado **e** contas antigas que se comportam como sempre é uma casa. Aparelho compartilhado **e** contas abertas na mesma semana, todas mandando para o mesmo destino, é outra conversa. E a marca no aparelho precisa **vencer**. Um celular vendido na feira não pode carregar para a nova dona o que fez com a antiga.

## A defesa não pode derrubar o que defende
Kenji, da operação, fez o pedido certo no começo da aula: nada de conta pesada no banco dos pagamentos. Há outras maneiras de a proteção virar a causa da queda.

**Dividir recursos.** O contador e o saldo no mesmo servidor competem na pior hora. O pequeno contador exato mora junto do saldo. O rico, não.

**Tentar de novo sem limite.** O serviço de estado demora, a decisão tenta outra vez, e a carga dobra em cima de quem já estava lento. Uma tentativa, com prazo curto, e depois o modo degradado. O ciclo em que a tentativa sustenta a pane está em [aula:breaker].

**Reler com toda a força.** A volta em quatro vezes a velocidade escreve quatro vezes mais no banco de estados, que é o mesmo lido pelas decisões. A recuperação do contador atrasa os pagamentos que estavam bem. Dê à releitura um teto de velocidade, e trate o tempo de volta como escolha: mais depressa para o estado ou mais calmo para quem está pagando agora.

As três têm a mesma forma. Um caminho lento e um rápido se encontram em um recurso que ninguém desenhou como compartilhado. No quadro, circule cada caixa tocada pelos dois. São esses os lugares para perguntar "e se este ficar lento?".

## Quando não construir isto
Dois caminhos, fila, retrato, três prateleiras e cinco modos pedem uma equipe de plantão. Uma cooperativa com 50 mil Pix por dia tem menos de um por segundo na média. O contador no próprio banco de dados, com um índice bom, responde em poucos milissegundos, sempre atual, sem fila nenhuma. A opção recusada na primeira passada é a **certa** ali.

Outra saída é usar o serviço de quem já fez, da central ou de um fornecedor. A idade do estado, os modos e o registro continuam sendo perguntas suas, agora no contrato. "Qual é a idade do estado no pior minuto do mês passado?" é uma boa pergunta para um fornecedor, e a reação a ela diz bastante.

O sinal para mudar é uma medida: a leitura do histórico passou a pesar no prazo do pagamento, ou os sinais que faltam moram fora do seu banco de dados. Antes disso, o desenho grande é um custo sem dono. Dizer isso em voz alta, em uma entrevista que esperava caixas, costuma contar a favor.

## O que o painel mostra e o que ele deveria mostrar
| O painel comum | O que ele não vê | O número que falta |
|---|---|---|
| Tempo de resposta | Que a resposta usou dado velho | Idade do estado na leitura, por partição, no pior caso |
| Processo de pé | Que ele não conta mais nada | Distância até o fim da fila, em segundos |
| Alertas por hora | Que um grupo de contas ficou de fora | Contas ativas não avaliadas |
| Precisão do modelo no mês | Que metade das decisões foi por regra | Parcela de decisões em cada modo |
| Erros do serviço | Que o vazio virou zero | Leituras "nunca visto" e "indisponível" |

A coluna da direita cabe em um painel de cinco linhas. Em uma entrevista, citar duas delas já mostra que você operou alguma coisa.

# agora
## A folha que acompanha o desenho
Uma página, preenchida antes de a primeira linha de código existir. Os valores são do Pitanga, inventados.

| Pergunta | Resposta |
|---|---|
| Prazo da decisão | 150 ms; o caminho usa 75 no caso comum |
| Chaves | Conta, aparelho e destino |
| Sinal que não pode atrasar | Quantidade e soma por conta, junto do saldo |
| Idade máxima dos minutos | 60 s para sair do modelo, 20 s para voltar |
| Idade máxima das semanas | 36 horas |
| Piso de idade medido | 1,5 s em dia comum |
| O que o estado devolve | Valor, idade, desde quando conta e origem |
| Meta de volta | 5 minutos depois de uma parada de 15, no pico |
| Capacidade do contador | 3.000 eventos por segundo, por causa da meta acima |
| Repetido | Ignorado pelo código do Pix, na janela de 10 minutos |
| Conta quente | Dividida pelo código do Pix, só acima de 100 por segundo |
| Modos | Completo, sem minutos, local, regras, mínimo; ensaio mensal de cada um |
| O que fica gravado por decisão | Sinais lidos, idade de cada um, modo, versão da regra e do modelo |
| Dono e validade | Área de risco; vence em seis meses ou depois de cada pane |

A linha "piso de idade medido" impede que alguém peça um limite impossível. A "meta de volta" justifica o tamanho da máquina. São as duas que quase nenhum documento tem.

## Falas para as passagens difíceis
**Ao pôr a primeira caixa.** "Antes da velocidade: qual informação decide este caso, e de quando ela pode ser?"

**Ao separar os caminhos.** "Este prepara, este decide. Eles só se encontram aqui, no estado. Se o de baixo parar, o de cima continua, e sabe que está com informação velha."

**Ao ser pega sem resposta.** "Eu disse que a volta era imediata, e não é. Deixe eu fazer a conta: a fila tem 900 segundos de eventos."

**Ao recusar algo.** "Dá para contar tudo na hora. O preço é uma leitura longa no sistema que move o dinheiro. Para 50 mil por dia, eu aceitaria."

**Ao fechar.** "O que eu mediria na primeira semana é a idade do estado na leitura, por partição. Se ela for ruim, nada mais do que desenhei importa."

## Sete perguntas que Yara ainda tem
**"E se o volume dobrar?"** A média vai a 185 e o pico, a 1.482. O estado em memória quase não muda, porque depende de quantas contas existem, e não de quantos Pix fazem. O que quebra primeiro é a volta: com a mesma máquina de 3.000, uma parada de 15 minutos passa de 5 para 15 minutos.

**"Por que não perguntar a um modelo de linguagem?"** O prazo é de 150 ms, a decisão precisa se repetir igual em uma revisão, e o caso é de contagem e comparação. Um modelo desses pode ajudar a analista a resumir o histórico, fora do caminho, com a decisão nas mãos dela.

**"O fraudador não vai descobrir a sua regra?"** Vai testar. Por isso os limites não ficam em lugar público, variam por conta e olham o conjunto de sinais. A mensagem à cliente diz o tipo do motivo. E a regra tem validade curta.

**"Vocês guardam tudo isso de cada pessoa?"** Cada sinal tem finalidade e prazo. O contador de minutos se apaga sozinho. O registro da decisão fica enquanto puder ser contestado. O que ninguém usa sai do desenho.

**"E se o modelo estiver errado para um grupo inteiro?"** Medimos retenção injusta por tempo de conta e por região, com amostra revista por pessoas. Se a diferença passar do combinado, o grupo volta para as regras enquanto se investiga.

**"Quem desliga isso às três da manhã?"** A pessoa de plantão pode passar para um modo **mais** cauteloso sozinha. Para um modo menos cauteloso, são duas pessoas, e fica registrado.

**"O que você deixou de fora?"** Contas laranja, que recebem e repassam; a recuperação do dinheiro; o golpe em que a própria vítima confirma. O primeiro pede olhar a rede de destinos. O último, nenhuma contagem resolve, e [aula:fraudelinha] mostra por quê.

## A mesma pergunta em três alturas
Yara pergunta: "E se o serviço de estado cair?". Três respostas corretas, em alturas diferentes.

**Quem está começando a desenhar.** "Uso a regra local por valor." Certa e curta. Mostra que existe um plano.

**Quem já operou.** "Depende do sinal. O contador exato mora junto do saldo e continua. Perco os minutos e as semanas, e caio no modo local, por partição. O painel mostra a parcela em cada modo. Quando volta, espero a idade cair a 20 segundos." Mostra que a queda tem partes e que a volta é um evento.

**Quem responde pelo conjunto.** Tudo isso, e mais: "Essa troca é do risco, e não minha. Levei três opções com perda esperada e gente parada, ela escolheu e vai reavaliar em seis meses. O modo mínimo afeta mais quem tem pouco histórico, então combinei com o atendimento um caminho rápido. E ensaiamos uma vez por mês, porque plano que não roda não existe".

A altura não vem de mais tecnologia. Vem de quantas pessoas cabem na resposta.

## Exercícios
::: exercicio 1. Qual prateleira?
Diga se cada sinal é do agora, dos minutos ou das semanas, e o que acontece se ele atrasar um dia. (a) O aparelho é o de sempre? (b) O destino recebeu de 40 contas diferentes na última hora. (c) O valor é o dobro do maior já enviado. (d) A cliente acabou de trocar a senha.
:::
::: solucao
(a) O aparelho usado vem no pedido, **agora**; a lista dos habituais é das **semanas**. Com um dia de atraso, um aparelho novo de ontem parece estranho: um incômodo leve.

(b) **Minutos**. Com um dia de atraso, o sinal não serve para nada.

(c) O valor é do agora; o maior já enviado é das **semanas**. Com um dia de atraso, quase sempre continua certo.

(d) Parece das semanas e é dos **minutos**, ou mesmo do caminho exato. A troca de senha seguida de um Pix alto é o que interessa, e o intervalo pode ser de segundos. É o erro clássico de classificar pelo assunto, e não pela velocidade com que o sinal perde valor.
:::

::: exercicio 2. O limite zeloso
Um sinal chega em até 4 s, é publicado a cada 10 s e a leitura leva 0,05 s. A área de risco pede idade máxima de 12 s. Em que fração do tempo o sinal será aceito? E com limite de 4 s?
:::
::: solucao
A idade vai de 4,05 a 14,05 s, crescendo junto com o relógio. Como as leituras caem em qualquer ponto do ciclo, a fração aceita com 12 s é $(12 - 4{,}05)/10 = 79{,}5\%$. Em um quinto das decisões o modelo ficará sem o sinal, com tudo funcionando.

Com 4 s, nunca: o piso é 4,05. Para atender aos 12 s sempre, publique a cada 7,95 s ou menos. A conversa com o risco muda de "não dá" para "dá, e custa publicar um pouco mais vezes".
:::

::: exercicio 3. Quando dá para sair da regra?
Uma parada de 900 s, chegada de 741 por segundo e capacidade de 1.000. Em que momento, depois da volta, a idade cai a 60 s? E a 20 s? Suponha que a fila é lida em ordem.
:::
::: solucao
Depois de $t$ segundos, a fila tem $900 \cdot 741 - 259\,t$ eventos. A idade é o tempo que esses eventos representam: a fila dividida por 741, isto é, $900 - 259t/741$.

Para 60 s: $t = 840 \cdot 741/259 \approx 2.403$ s, 40 minutos. Para 20 s: $880 \cdot 741/259 \approx 2.518$ s, 42 minutos. A histerese custou menos de dois minutos nessa volta. É barata aqui, porque no fim a idade cai depressa.
:::

::: exercicio 4. O contador que recomeça
Um contador de janela $W$ recomeça vazio no instante 0 e recebe todos os eventos dali em diante, sem atraso. Prove que, a partir do instante $W$, ele está certo. Antes disso, em que direção ele erra? O que isso implica para uma regra que retém quando a contagem passa de $k$?
:::
::: solucao
No instante $t \ge W$, a janela é $[t-W, t]$, contida em $[0, t]$. O contador recebeu todos os eventos desse período, logo a contagem é exata. Para $t < W$, faltam os eventos de $[t-W, 0)$, e ele só pode contar **a menos**.

Uma regra do tipo "passou de $k$" então nunca retém alguém por engano durante o recomeço, e pode deixar passar. É um erro conhecido, de um lado só e com hora para acabar. Dá para compensar baixando $k$ durante esses minutos, e dizendo isso no registro. Para uma regra do tipo "a conta costuma ter movimento e hoje não teve", o erro vira para o outro lado.
:::

::: exercicio 5. Duas partes ou três?
A conta mais quente recebe 222 eventos por segundo, e cada parte aguenta 100. Com três partes escolhidas pelo código do Pix, a carga média é 74. A equipe propõe duas partes maiores, de 120 cada, para somar menos na leitura. Que número falta para decidir?
:::
::: solucao
A carga em duas partes seria 111 de média, para um teto de 120: folga de 8%. Faltam três números. A **variação** da carga no segundo pior, porque 222 é uma média do pico. O custo da **volta**: com chegada de 111 e capacidade de 120, uma parada de 15 minutos leva $900 \cdot 111/9 = 11.100$ s para se resolver, mais de três horas. E o crescimento esperado do recebedor.

O segundo número encerra a discussão. Com três partes de 120, a volta leva $900 \cdot 74/46 \approx 1.448$ s, 24 minutos. Somar três contadores na leitura custa um milissegundo. A divisão se decide pela volta, como a capacidade.
:::

## Um caso de qualificação
::: exercicio 6. A sexta-feira do Banco Pitanga
Bento foi contratado. Seis meses depois, numa sexta de pagamento, os fatos:

- Às 18h05 o contador dos minutos parou. Às 18h06 o modo local entrou, como planejado.
- A regra local aprova valores baixos e retém o resto. Em 40 minutos, 38 mil Pix foram para uma fila de análise que atende 300 por hora.
- Às 18h40 alguém reiniciou o contador zerado. A idade caiu a 2 segundos, e o modelo voltou às 18h41.
- Entre 18h41 e 18h50 passaram 112 pagamentos de um golpe que manda vários Pix seguidos da mesma conta.
- O contador exato, junto do saldo, estava desligado desde uma atualização em maio. Ninguém tinha notado.
- O painel de latência ficou verde o tempo todo.
- A diretora quer, até segunda, "a causa e a correção". Um colega sugere aumentar o limite de idade para 30 minutos, "para não acontecer de novo".

Escreva a análise em uma página. Separe o que aconteceu, por que cada proteção não protegeu e o que muda, em ordem.
:::
::: solucao
Mais de uma ordem é defensável. Uma boa resposta passa por estes pontos.

**Foram duas panes, e a segunda foi a cara.** A parada das 18h05 teve o modo certo. O estrago com fraude começou às 18h41, quando o banco **achou** que tinha voltado. O contador zerado tinha idade boa e janela incompleta até as 18h50. A decisão olhou só a idade.

**A primeira correção é um campo.** O estado declara desde quando conta. O modelo só volta com idade boa **e** janela completa. É pequena e fecha o caso exato que ocorreu.

**A segunda é religar o contador exato,** que teria pegado a sequência da mesma conta com ou sem o outro. Ele falhou em silêncio desde maio. Por isso a correção inclui o alarme: contas ativas sem contagem exata.

**O modo local protegeu e parou gente demais.** 38 mil retidos para 300 por hora são mais de cinco dias de fila. O plano nunca coube no plantão. O corte de valor precisa de outra conta, a de [aula:numantifraude], e uma confirmação pela própria cliente no lugar da fila. Esse foi provavelmente o dano a mais pessoas, e nenhum fato da lista fala delas. Pergunte: quantas desistiram, quantas perderam um prazo, quem avisou?

**A sugestão do limite de 30 minutos piora tudo.** Ela teria deixado o modelo cego no lugar da regra. Vale responder com respeito, porque a intenção é evitar a fila, e a fila é um problema real. O remédio dela está no parágrafo anterior.

**O painel verde é uma causa, e não um detalhe.** Idade na leitura, parcela por modo e contas não avaliadas entram antes de qualquer melhoria do modelo.

**Os 112 pagamentos têm vítimas.** Avise, acione a contestação e preserve o registro, antes da reunião de segunda. A análise do incidente sem culpado, em [aula:aposincidente].

**O que falta saber:** por que o contador parou às 18h05; se o golpe esperou a pane ou só coincidiu; quem podia religar o modelo sozinho, e por quê.

**Critérios de correção.** Ver a segunda pane e sua causa (3 pontos). Achar o contador exato desligado e o silêncio dele (2). Tratar os 38 mil como dano, e não como sucesso (2). Recusar o limite de 30 minutos com argumento (1). Pôr as vítimas antes do relatório (1). Dizer o que não se sabe (1). Perde pontos quem propõe trocar a tecnologia da fila.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Nas decisões automáticas do seu sistema, qual é a idade do dado usado, e quem sabe disso?

**Método.** Escolha um serviço que decide com dado preparado por outro. Durante uma semana, grave em cada decisão a idade de cada dado lido. Antes de olhar o resultado, peça a três pessoas da equipe que escrevam a idade mediana e a pior que esperam.

**Dado.** Mediana, percentil 99 e pior caso, por hora do dia, e as três estimativas.

**O que o resultado permite.** Achar as horas em que o dado é mais velho e medir a distância entre o que a equipe acredita e o que acontece. O segundo achado costuma mover o orçamento mais do que o primeiro.

**Ameaças à validade.** O relógio das máquinas pode divergir: grave também a diferença entre eles. Uma semana sem pane mostra só o dia bom. E idade alta não quer dizer decisão errada; para isso, recalcule uma amostra com o dado atual e conte quantas mudariam.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| Limite de idade abaixo do piso desliga o sinal para sempre | Prova desta aula, e um experimento de autor único |
| A volta depende da folga, e não da duração da pane sozinha | Prova desta aula, com chegada constante |
| Janela em passos pode perder um evento da borda | Exemplo executado aqui e artigo de fornecedor |
| Dividir pelo código do evento mantém a contagem | Prova desta aula |
| "Exatamente uma vez" vale dentro do motor | Artigo dos autores do Flink |
| Buscar o estado pesa mais no pior caso do que o modelo | Relato de um fornecedor; meça na sua casa |
| Um campo vazio pode calar a vigilância por anos | Um caso, documentado por banco e regulador |
| Cinco modos é um bom número | Escolha desta aula |

## O debate de agora: contar antes ou aprender o resumo?
**Contadores escolhidos por pessoas.** Cada sinal tem nome e se explica a uma cliente ou a um auditor. Custam manutenção: uma equipe acaba com centenas deles.

**Resumo aprendido.** A rede da Feedzai guarda por cartão um vetor de números e dispensa os contadores. Em dois conjuntos de dados reais, os autores relatam desempenho melhor do que o dos modelos com contadores [@branco2020, p. 1, 8]. O estado encolhe para uma coisa só por chave.

**A leitura da aula.** O vetor muda a pergunta sobre a queda. Um contador perdido se refaz relendo 10 minutos. Um resumo que depende de **toda** a história da conta se refaz relendo tudo, ou volta de uma cópia. E, se uma compra entrou duas vezes, não há como subtraí-la. Para quem responde a uma cliente parada, contadores ainda têm vantagem. Mudaria de ideia com um método de refazer o vetor em minutos e um modo de dizer, com verdade, por que ele levou à retenção.

## Quem pode ver a rede inteira?
O golpe atravessa bancos, e cada um vê a sua parte. Uma visão conjunta enxergaria a conta que recebe de quarenta lugares. No Brasil, a norma já obriga as instituições a compartilhar indícios de fraude, como conta [aula:fraudelinha].

A objeção é séria. Uma marca errada passa a seguir a pessoa por todos os bancos, e um lugar que vê tudo é também um lugar que vaza tudo. O problema de arquitetura é o de sempre, com mais gente dentro: idade da marca, quem a corrige e em quanto tempo a correção chega a todos. Um indício compartilhado é um **estado**, e tudo o que esta aula disse sobre estado vale para ele.

## Problemas em aberto
::: aberto Quanto custa um segundo de atraso?
Os trabalhos que lemos escolhem o limite de idade por experiência. Rajula mede a queda com carga artificial e regra fixa, e avisa que os resultados não valem para um sistema específico [@rajula2026, p. 1-2]. **Como investigar:** recalcular decisões passadas com o estado envelhecido de propósito em 1, 10, 60 e 300 segundos, e medir as que mudam e as que eram fraude. **Dado:** o registro de decisões com valor e idade. **Ameaça:** quem frauda reagiria a um sistema mais lento, e o passado não mostra isso.
:::

::: aberto Recuperar depressa sem atrasar o presente
Os autores do Railgun deixam a recuperação como trabalho a validar [@railgun2020, p. 6], e a comparação entre motores mostra comportamentos instáveis depois da falha [@vogel2024, p. 10-11]. **Como investigar:** variar o teto de velocidade da releitura e medir, juntos, o tempo de volta e o pior caso das decisões ao vivo. **Dado:** um ambiente de carga com quedas programadas. **Ameaça:** carga artificial não tem as chaves quentes da vida real.
:::

::: aberto Saber o que os incidentes ensinaram
Não encontramos, nesta busca, um conjunto público de incidentes de antifraude com duração, causa e dano. **Como investigar:** ler decisões de reguladores, como a que usamos aqui, e classificar a falha: estado velho, estado vazio, evento desconhecido, regra errada. **Dado:** documentos oficiais de alguns países. **Ameaça:** só vira processo o que foi grave e foi descoberto.
:::

## Para a segunda-feira
1. Em cada decisão nossa, de quando é o dado? Está gravado?
2. O que o serviço faz quando o estado vem vazio? E quem escolheu isso?
3. Se o contador parar 15 minutos no pico, em quanto tempo ele volta? Alguém fez a conta?
4. Que contas ativas não foram avaliadas por nenhuma regra ontem?
5. Se surgir um tipo novo de pagamento amanhã, quem avisa o contador?
6. Qual foi a última vez que desligamos um sinal de propósito?

## O que faria esta aula mudar de opinião
Se um motor passar a recuperar grandes estados em segundos, a conta da volta perde peso, e a capacidade pode ser menor. Se os bancos de pagamento passarem a manter contagens ricas sem custo na gravação, os dois caminhos se juntam de novo em mais casos. E, se uma medida séria mostrar que o golpe comum não muda com um minuto de atraso, a prateleira dos minutos vira um luxo. Nenhuma das três coisas nos parece próxima, e as três se medem.
