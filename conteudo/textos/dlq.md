# ideia
## Há dois destinos com nomes parecidos, e a diferença diz quem conserta
O catálogo de Hohpe e Woolf separa duas situações que muitos times põem na mesma fila. No **canal de mensagens mortas**, quem desiste é o sistema de mensagens: ele conclui que não consegue ou não deve entregar [@hohpewoolf2003, p. 119]. No **canal de mensagens inválidas**, a entrega funcionou, e quem desiste é o receptor: ele leu a mensagem e ela não faz sentido para ele [@hohpewoolf2003, p. 115-116].

A mensagem `c2` da aula curta, com a letra O no lugar do zero, seria inválida nesse vocabulário. Os produtos de fila usam o nome DLQ para as duas, porque contam recebimentos e não sabem por que o receptor falhou. A distinção continua útil na triagem:

| O que aconteceu | Quem sabe o motivo | Quem costuma consertar |
|---|---|---|
| Prazo da mensagem venceu, destino não existe | O sistema de mensagens | Quem opera o canal |
| Conteúdo ilegível ou fora do contrato | O receptor | Quem envia |
| Conteúdo certo, regra de negócio recusou | O receptor | A área dona do processo |
| Conteúdo certo, receptor com defeito | Ninguém, até alguém olhar | Quem mantém o receptor |

A última linha é a que mais engana. A fila se chama "mortas", e a mensagem está perfeita: morto estava o programa.

A terceira linha tem um aviso no livro. Mensagem bem formada que pede algo impossível, como apagar um registro que não existe, é erro da aplicação, e não da mensagem. Mandá-la ao canal de inválidas engana quem investiga [@hohpewoolf2003, p. 117]. A recusa da regra de negócio merece uma resposta de negócio: um estado "recusado" que alguém consulta. Um livro mais novo já usa DLQ no sentido largo dos produtos, o do que falhou depois de várias tentativas [@fordhardparts2021, p. 279]. Combine com a equipe de qual dos sentidos se fala.

## A pergunta de 1985 ainda decide o que tentar de novo
Gray estudou por que computadores param e propôs uma distinção que virou vocabulário. Alguns defeitos são sólidos: repetem sempre que a mesma entrada volta. Ele os chamou de *Bohrbugs*. Outros somem quando se tenta de novo, porque o ambiente já mudou um pouco: os *Heisenbugs*. A hipótese dele era que, em programas já em produção, a maioria é do segundo tipo, pois os sólidos foram achados antes [@gray1985, p. 11-12].

O experimento que ele relata é pequeno e muito citado. No registro de erros de um serviço de impressão em dezenas de sistemas, quando um processo falhava, um irmão tentava de novo. De 132 defeitos, só um se repetiu [@gray1985, p. 12]. O próprio autor chama a medição de difícil.

Quinze anos depois, Chandra e Chen testaram a hipótese em três programas abertos muito usados: um servidor web, um ambiente gráfico e um banco de dados. Leram os relatos e o código de 139 defeitos graves. Só 12, ou 9%, dependiam de algo passageiro, como a ordem de execução ou uma rede lenta. Outros 14 dependiam do ambiente, mas de uma condição que continuaria lá na nova tentativa, como disco cheio. Todos os demais eram deterministas: a mesma entrada, a mesma falha [@chandra2000, p. 7].

::: debate Quase todos somem ou quase nenhum some?
Um diz 131 de 132; os outros, 12 de 139. Os dois podem estar certos, porque contam coisas diferentes. Gray contou **falhas em operação** de um serviço maduro. Chandra e Chen contaram **defeitos relatados**, e um defeito passageiro, supõe a aula, é menos relatado. Eles também notam que o mecanismo de recuperação da Tandem, a empresa de Gray, usava algum conhecimento da aplicação, e não só repetição [@chandra2000, p. 9].

Para a sua fila, a leitura da aula é esta. A fração que some depende de **onde** está a causa. Rede, banco e serviço reiniciando somem. Programa e conteúdo voltam iguais. Ninguém pode emprestar a você a taxa de outro sistema: ela precisa sair dos seus desfechos.
:::

**Uma mensagem com conteúdo errado é ainda outra população.** Nela, o defeito está na entrada, e a entrada volta igual.

::: definicao Mensagem venenosa
Uma mensagem é **venenosa** para um receptor se toda tentativa de processá-la falha, enquanto o receptor e o ambiente de que ele depende ficam como estão. A definição fala do par mensagem e receptor: a mesma mensagem pode deixar de ser venenosa depois de uma correção no programa.
:::

## Processos de negócio já tinham um mapa das exceções
Antes das filas em nuvem, quem estudava fluxos de trabalho já classificava o que dá errado. Russell, van der Aalst e ter Hofstede separam cinco tipos: a tarefa falhou, o prazo venceu, falta um recurso, chegou um aviso de fora, uma regra foi violada [@russell2006, p. 4-6]. Uma DLQ comum reduz os cinco a um só, "excedeu as tentativas".

Eles também dizem que tratar uma exceção exige três respostas, e não uma: o que fazer com **esta tarefa**, o que fazer com **as outras tarefas do mesmo caso**, e que **recuperação** aplicar ao que já foi feito [@russell2006, p. 4]. A DLQ responde só à primeira: tira a mensagem do caminho. As outras duas ficam para você. As próximas mensagens da mesma conta seguem ou esperam? O que já foi feito com as anteriores precisa ser desfeito? A segunda resposta aparece adiante, no estacionamento por chave. A terceira é assunto da aula [aula:saga].

## O que o livro não disse
Perguntado em 2016 sobre o que faria diferente, Hohpe citou este canal. Responder ao que acontece em seguida exigiria um vocabulário com estado [@zimmermann2016, p. 14]. O livro confirma a lacuna: pede que alguém vigie o canal e avise, observa que a causa costuma ser de programa ou de configuração e pede uma pessoa, e para aí [@hohpewoolf2003, p. 117]. O resto desta aula trata desse "em seguida".

Richards e Ford deram um passo a mais em 2020. O consumidor entrega a mensagem com erro a um serviço à parte e segue; esse serviço tenta consertar o conteúdo sozinho e devolvê-lo à fila, e só o que ele não entende vai para uma pessoa [@richardsford2020, p. 197-198]. A ideia livra a fila. O conserto automático pede um limite, que é da aula: só mude o que tem **uma** leitura possível, guarde o original e conte a quem enviou. Tirar um espaço sobrando no fim do valor passa. Decidir se o `5O` de `c2` era 50 ou 5 é inventar um valor.

Antes dele, Bernstein e colegas já tinham estudado o fluxo de pedidos entre clientes e servidores com filas recuperáveis. O resumo promete algo forte: o servidor processa cada pedido exatamente uma vez, e o cliente processa cada resposta ao menos uma vez [@bernstein1990]. A promessa vale dentro de transações. Uma mensagem que sempre aborta a transação cabe mal nela: "exatamente uma vez" não diz o que fazer com o que nunca dá certo.

# imagine
## A caixa dos correios esconde o tempo e a fila atrás da carta
A analogia acerta em separar sem parar a esteira, e em exigir que alguém abra a caixa. Ela esconde três coisas.

A carta borrada continua borrada, mas não vence. Na DLQ, há um prazo de retenção, e no fim dele o sistema apaga a mensagem sozinho.

As cartas são independentes. Mensagens da mesma conta não são: se "conta aberta" está na caixa e "conta encerrada" passou, o destino recebeu uma história sem começo.

E ninguém devolve mil cartas à esteira de uma vez só. Um botão de reprocessar faz isso com um clique.

# preveja
## Sua previsão sobre tentar de novo depende de uma taxa que você não mediu
Uma mensagem falhou três vezes. Ela é venenosa? A intuição diz que sim. A conta depende de duas quantidades: a fração $\pi$ de mensagens venenosas antes de qualquer tentativa, e a chance $q$ de uma mensagem boa falhar em uma tentativa. Se as falhas das boas são independentes, a regra de Bayes dá

$$ \Pr[\text{venenosa} \mid k \text{ falhas}] = \frac{\pi}{\pi + (1 - \pi)\, q^k} $$

```python rodar
def chance(veneno, q, k):
    return veneno / (veneno + (1 - veneno) * q**k)


for q in (0.05, 0.3):
    linha = [f"{chance(0.01, q, k):.0%}" for k in (1, 2, 3, 5)]
    print(f"boa falha {q:.0%} das vezes -> depois de 1, 2, 3, 5 falhas:", ", ".join(linha))
```

Com 1% de venenosas e um ambiente estável, em que uma boa falha 5% das vezes, duas falhas já apontam para veneno. Com ambiente instável, a 30%, três falhas deixam a chance em 27%: três em cada quatro mensagens desviadas ali estavam boas. O mesmo limite de "três tentativas" é prudente em um caso e apressado no outro.

O número que importa para a equipe é o segundo: quantas mensagens boas vão para a DLQ. É $(1-\pi)\,q^k$ por mensagem. A 30% e três tentativas, são 2,7% de tudo. Em um milhão de avisos por dia, mais de 26 mil. Nenhuma pessoa abre 26 mil envelopes.

## A suposição que quebra a conta
A independência é falsa justamente quando mais importa. Se o banco caiu por dez minutos, a segunda tentativa falha porque a primeira falhou: é a mesma queda. Contar tentativas mede paciência, e não quantidade de evidência. O que protege contra uma queda é o **tempo** coberto pelas tentativas, e não o número delas. A próxima parte faz essa conta.

# rodar
## Quanto tempo as tentativas cobrem
Com espera inicial $b$ que dobra a cada falha, as $k$ tentativas acontecem nos instantes $0, b, 3b, 7b, \dots$ O intervalo entre a primeira e a última é

$$ W = b\,(2^{k-1} - 1) $$

Se uma dependência fica fora por um tempo $D$ e as mensagens chegam a $\lambda$ por segundo, uma mensagem que chega no instante $t$ da queda esgota as tentativas em $t + W$. Ela vai para a DLQ se isso acontece antes de a queda acabar. São as que chegam até $D - W$:

$$ N = \lambda \cdot \max(0,\; D - W) $$

```python rodar
def janela(k, base=1):
    return base * (2 ** (k - 1) - 1)


chegada, queda = 50, 600
for k in (3, 5, 8, 11):
    desviadas = chegada * max(0, queda - janela(k))
    print(f"{k:>2} tentativas cobrem {janela(k):>4} s: {desviadas:>6} mensagens boas na DLQ")
```

Com cinco tentativas e espera de 1 segundo, uma queda de dez minutos manda mais de 29 mil mensagens boas para a DLQ. Com onze, nenhuma. A coluna que falta é o preço: durante a queda, as mensagens esperam em algum lugar, e a venenosa de verdade leva 17 minutos para ser reconhecida.

A conta ignora o sorteio que se soma à espera, para que as tentativas não voltem todas juntas, e o tempo da própria tentativa. Ela serve para a ordem de grandeza. A ordem entre prazo, tentativa e disjuntor está na aula [aula:catalogopadroes].

## Duas filas de decisão, e não uma
Há uma saída melhor que esticar as tentativas para todos: separar os motivos antes de contar.

1. **O erro não muda com o tempo**, como texto ilegível. Desvie já na primeira.
2. **O erro é da mensagem e pode mudar**, como um cadastro que ainda não chegou. Tente com espera crescente.
3. **O erro é de todos**, como banco fora do ar. Pare de consumir. A mensagem fica na fila de origem, que é o lugar mais barato para esperar.

O terceiro caso é o que evita as 29 mil. O sinal que o distingue é a fração de **chaves diferentes** que falham ao mesmo tempo. Uma conta falhando é defeito da conta. Todas falhando é defeito seu.

```svg alt="Árvore de decisão. Falhou. Muda com o tempo? Se não, vai para a DLQ já. Se sim, outras contas também falham? Se sim, pare de consumir. Se não, tente de novo com espera, e depois do limite vá para a DLQ" legenda="Comece no alto e responda uma pergunta por vez. O contador de tentativas só entra no último ramo, à direita, embaixo."
<svg viewBox="0 0 400 290"><rect width="400" height="290" rx="12" fill="#0f1419"/>
<rect x="100" y="14" width="200" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="15" fill="#e6edf3" text-anchor="middle">Muda com o tempo?</text>
<path d="M130 58 L78 98" stroke="#a9b7c6" stroke-width="2"/><text x="76" y="80" font-size="15" fill="#a9b7c6">não</text>
<path d="M270 58 L290 98" stroke="#a9b7c6" stroke-width="2"/><text x="290" y="80" font-size="15" fill="#a9b7c6">sim</text>
<rect x="14" y="100" width="128" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="78" y="128" font-size="15" fill="#fb8b8b" text-anchor="middle">DLQ já</text>
<rect x="190" y="100" width="198" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="289" y="128" font-size="15" fill="#e6edf3" text-anchor="middle">Outras contas falham?</text>
<path d="M240 148 L140 192" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="170" font-size="15" fill="#a9b7c6">sim</text>
<path d="M310 148 L310 192" stroke="#a9b7c6" stroke-width="2"/><text x="318" y="175" font-size="15" fill="#a9b7c6">não</text>
<rect x="30" y="194" width="170" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="215" font-size="15" fill="#6aaeff" text-anchor="middle">Pare de consumir</text><text x="115" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">espere na origem</text>
<rect x="222" y="194" width="166" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="215" font-size="15" fill="#34d399" text-anchor="middle">Tente com espera</text><text x="305" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">no limite: DLQ</text>
<text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">o contador só vale no último ramo</text></svg>
```

## Contas diferentes valem mais que tentativas repetidas
A regra "pare quando muitas chaves falham" tem uma conta por trás. Suponha que, antes de olhar, a chance de a dependência estar fora do ar seja $\pi_0$. Durante a queda, toda mensagem falha. Fora dela, uma mensagem falha com chance $q$, de modo independente entre contas.

::: teorema Evidência de queda
Depois de $k$ falhas seguidas em **contas diferentes**, a chance de haver uma queda é
$$ \Pr[\text{queda} \mid k] = \frac{\pi_0}{\pi_0 + (1 - \pi_0)\, q^k} $$
Já $k$ falhas da **mesma** conta, que é venenosa com chance $\pi$, nunca levam essa chance acima de $\dfrac{\pi_0}{\pi_0 + (1-\pi_0)\,\pi}$.
:::

::: demonstracao
A primeira parte é a regra de Bayes: a chance de $k$ falhas é 1 na queda e $q^k$ fora dela. Para a segunda, fora da queda a mesma conta falha $k$ vezes com chance $\pi + (1-\pi)q^k$, que nunca é menor que $\pi$. Ponha $\pi$ no lugar de $q^k$ na fórmula, e sai o teto.
:::

```python rodar
def chance_de_queda(k, antes=0.001, falha_normal=0.01):
    return antes / (antes + (1 - antes) * falha_normal**k)


for k in range(4):
    print(f"{k} contas diferentes falharam em seguida: {chance_de_queda(k):.1%} de chance de queda")
```

Com esses números inventados, uma falha quase não diz nada. Duas contas em seguida já levam a chance a cerca de 91%, e três passam de 99%. O sinal é rápido, e o contador de tentativas de cada mensagem não o vê, porque olha uma mensagem por vez.

O modelo supõe que as falhas normais são independentes entre contas. Se um lote inteiro veio de um parceiro com o formato errado, várias contas falham juntas sem queda nenhuma. Por isso compare também o **motivo**: tempo esgotado em contas diferentes aponta para a dependência; formato inválido em contas do mesmo parceiro aponta para o parceiro.

## O veneno que derruba o programa mata os vizinhos
A mensagem `c2` da aula gera um erro que o programa captura. Pior é a que derruba o processo, por falta de memória, por exemplo. O consumidor costuma receber em lotes. Se ele cai no meio, **todas** as mensagens do lote voltam sem confirmação, e o contador de todas sobe. No SQS, o limite conta quantas vezes a mensagem foi recebida [@sqsdlq], e não quantas vezes ela causou a falha.

```python rodar
from collections import deque


def simular(lote, limite=3):
    fila, recebidas, mortas = deque(range(1, 9)), {}, []
    while fila:
        grupo = [fila.popleft() for _ in range(min(lote, len(fila)))]
        for m in grupo:
            recebidas[m] = recebidas.get(m, 0) + 1
        if 3 in grupo:
            for m in reversed(grupo):
                if recebidas[m] >= limite:
                    mortas.append(m)
                else:
                    fila.appendleft(m)
    return sorted(mortas)


for lote in (1, 4):
    print(f"lote de {lote}: na DLQ {simular(lote)}")
```

Só a mensagem 3 é venenosa. Com lote de quatro, três inocentes morrem com ela. A simulação supõe que o lote volta inteiro e junto, e que nada é confirmado antes da queda. O remédio tem dois passos: confirme cada mensagem quando terminar, e, depois da primeira falha de um lote, reprocesse aquelas mensagens uma a uma.

Quando abrir a DLQ e achar mensagens perfeitas ao lado de uma estranha, com o mesmo horário, desconfie disso antes de culpar a rede.

# linhas
## Gravar no desvio e confirmar na origem: a ordem que não perde
O consumidor faz duas escritas em dois lugares: põe a mensagem na DLQ e confirma na fila de origem. Uma queda pode cair entre elas.

::: teorema A ordem segura do desvio
Se a gravação na DLQ é durável e a confirmação só é feita depois dela, então, em qualquer queda, a mensagem está na origem, na DLQ ou nas duas. Na ordem contrária, há uma queda em que ela não está em lugar nenhum.
:::

::: demonstracao
Ordem segura. Queda antes da gravação: a origem não foi confirmada e ainda tem a mensagem. Queda entre os passos: está nas duas. Queda depois da confirmação: está na DLQ. Ordem contrária: na queda entre os passos, a origem já foi confirmada e a DLQ ainda não recebeu.
:::

**O preço da ordem segura é a cópia repetida.** Uma mensagem pode aparecer duas vezes na DLQ, ou aparecer na DLQ e ainda ser processada com sucesso. A triagem da aula curta começa por "já foi aplicada?" por causa disso.

Vale conferir o que o seu produto faz, porque o padrão nem sempre é a ordem segura. No RabbitMQ, as mensagens desviadas são republicadas, por padrão, **sem** confirmação interna; a documentação avisa que podem se perder se a fila de destino não estiver disponível [@rabbitdlx]. As filas de quórum oferecem desvio com entrega ao menos uma vez, e ele precisa ser ligado: o padrão delas continua sendo no máximo uma vez [@rabbitquorum]. Quem imagina que "foi para a DLQ" é uma garantia está, nessa configuração, contando com uma tentativa.

## Segurar só a conta: ordem sem parar a esteira
Na partição ordenada, há duas saídas ruins. Parar tudo castiga as contas sadias. Desviar e seguir aplica o futuro antes do passado. A terceira saída é estacionar por chave.

::: definicao Estacionamento por chave
O consumidor mantém um conjunto $B$ de chaves bloqueadas. Ao ler uma mensagem de chave $c$: se $c \in B$, ela vai direto para o estacionamento, atrás das outras de $c$. Se não, ele tenta; se falhar em definitivo, põe $c$ em $B$ e estaciona a mensagem. Depois do conserto, as mensagens de $c$ são reprocessadas na ordem, e só então $c$ sai de $B$.
:::

::: teorema O que o estacionamento preserva
Com leitura em ordem e um leitor por partição, (a) os efeitos de cada chave acontecem na ordem da partição, e (b) nenhuma mensagem de chave fora de $B$ espera por causa de uma mensagem estacionada.
:::

::: demonstracao
(a) Enquanto $c \notin B$, as mensagens de $c$ são aplicadas na leitura, em ordem. No primeiro fracasso, $c$ entra em $B$, e todas as seguintes vão para o fim do estacionamento de $c$, em ordem de leitura. O reprocessamento segue essa ordem, e $c$ só sai de $B$ com o estacionamento vazio. Nenhuma mensagem de $c$ é aplicada antes de uma anterior de $c$. (b) A leitura avança sempre: cada mensagem é aplicada ou estacionada, e estacionar não depende do conserto.
:::

```python rodar
partida = [("c1", 1), ("c2", 1), ("c3", 1), ("c2", 2), ("c1", 2), ("c2", 3)]
com_defeito = {("c2", 1)}
aplicadas, bloqueadas, patio = [], set(), []

for mensagem in partida:
    conta, versao = mensagem
    if conta in bloqueadas or mensagem in com_defeito:
        bloqueadas.add(conta)
        patio.append(mensagem)
    else:
        aplicadas.append(mensagem)
print("aplicadas:", aplicadas)
print("no pátio:", patio)

com_defeito.clear()
aplicadas += patio
print("ordem de c2:", [v for c, v in aplicadas if c == "c2"])
```

O passo delicado é o último: tirar $c$ de $B$ enquanto novas mensagens chegam. Entre "o pátio esvaziou" e "desbloqueei", uma mensagem nova pode ser estacionada e esquecida. Faça a verificação e o desbloqueio na mesma transação, ou deixe o próprio leitor da partição fazer os dois. E $B$ precisa estar em disco: se o consumidor reinicia sem lembrar dos bloqueios, aplica `c2` versão 3 antes da 1.

Richards e Ford sugerem o mesmo arranjo para ordens de uma mesma conta: quando uma falha, as seguintes dessa conta esperam em uma fila provisória, e saem em ordem depois do conserto [@richardsford2020, p. 200]. Eles avisam que é trabalhoso. O teorema e o cuidado com a corrida no desbloqueio são desta aula.

## O relógio que já estava correndo
A DLQ guarda por um prazo. A partir de quando? No SQS, em filas comuns, a contagem usa o instante em que a mensagem entrou na fila **original**. A documentação dá o exemplo: um dia na origem e retenção de quatro dias na DLQ deixam três para agir. Nas filas FIFO, o relógio recomeça na mudança [@sqsdlq].

Seja $R$ a retenção da DLQ e $a$ a idade da mensagem ao chegar. O tempo que sobra é $R - a$ nas comuns. No pior caso, $a$ é quase a retenção da origem. Se as duas retenções são iguais, uma mensagem que esperou muito pode chegar à DLQ e ser apagada antes do primeiro café. Por isso a recomendação oficial de a DLQ ter retenção maior.

O tempo de decisão da equipe também entra: fins de semana, férias, a dona que mudou de time. Uma regra prática, desta aula: retenção da DLQ de ao menos a da origem, mais o dobro do prazo combinado para tratar.

## O que gravar junto
Quem abre a mensagem três dias depois não tem o contexto. Grave o corpo original intacto, a origem e a posição, a chave, a versão do contrato, o identificador de rastreio, o motivo em **código** e em texto, a versão do programa que falhou, o número de tentativas e os instantes da primeira e da última.

O motivo em código é o que permite agrupar. A versão do programa responde à pergunta mais útil de todas: "isto começou na implantação de ontem?".

```sql rodar
create table dlq as select * from (values
  ('m1', 'VALOR_INVALIDO', 'v41', 9), ('m2', 'CONTA_AUSENTE', 'v42', 3), ('m3', 'CONTA_AUSENTE', 'v42', 3),
  ('m4', 'CONTA_AUSENTE', 'v42', 2), ('m5', 'VALOR_INVALIDO', 'v41', 30), ('m6', 'CONTA_AUSENTE', 'v42', 1)
) t(id, motivo, programa, horas);

select motivo, programa, count(*) as quantas, max(horas) as mais_antiga_h,
       case when max(horas) > 24 then 'prazo estourado' else 'no prazo' end as situacao
from dlq group by motivo, programa order by quantas desc, motivo;
```

Seis mensagens, dois problemas. Um nasceu com a versão 42 e pede retorno ou correção do programa. O outro é antigo, raro e passou do prazo combinado de 24 horas. Uma lista de seis linhas em ordem de chegada esconderia os dois.

# quebre
## Tentar errado é um defeito comum, e os testes não o veem
Stoica e colegas estudaram 70 problemas de nova tentativa em oito programas abertos muito usados. As causas se dividem quase por igual: **se** deve tentar (36%), **quando** e quantas vezes (33%) e **como** tentar sem corromper estado (31%) [@stoica2024, p. 2]. Dentro da primeira, 17 casos tinham a política errada: em 8, um erro recuperável não era tentado; em 9, um erro sem volta era tentado à toa [@stoica2024, p. 3].

Dois exemplos deles servem de alerta para qualquer DLQ. O primeiro: uma permissão negada ficava dentro de uma classe geral de erros de entrada e saída, e por isso era tentada de novo. O segundo: uma biblioteca passou a devolver um erro transitório novo, e o programa que a usava levou mais de um ano para tratá-lo [@stoica2024, p. 3]. A lista de "erros que merecem nova tentativa" não é um arquivo que se escreve uma vez.

E os testes? Perto de 10% dos testes de unidade passavam por código que poderia tentar de novo, mas só entre 0,1% e 0,5% injetavam um erro transitório [@stoica2024, p. 2]. Os autores avisam que o estudo cobre programas em Java, com relatos que contêm certas palavras, e pode não valer para outros [@stoica2024, p. 3].

Outro estudo chega perto por outro lado. Yuan e colegas examinaram 198 falhas relatadas por usuários em cinco sistemas distribuídos. Entre as catastróficas, 92% vieram do tratamento errado de um erro que **não era fatal** e que o programa tinha percebido. Em 35%, o defeito era banal: o tratamento estava vazio ou só escrevia no registro, derrubava tudo por um erro genérico, ou trazia um comentário de "fazer depois" [@yuan2014, p. 249-250]. Em um quarto das catastróficas, o erro foi ignorado [@yuan2014, p. 256].

O `except: pass` do exemplo quebrado da aula pertence a essa família. O código do erro existia, e ninguém o tinha exercitado. Uma DLQ não corrige isso: ela só recebe a mensagem se o erro chegar até ela. Um programa que engole o erro e confirma a mensagem tem a DLQ vazia e os dados perdidos.

## Reprocessar tudo é um ataque contra si mesmo
A causa foi corrigida. Há 29 mil mensagens na DLQ, e o botão diz "reenviar todas". Seja $\mu$ a capacidade do consumidor e $\lambda$ a chegada normal. A folga é $\mu - \lambda$. Se o reenvio despeja $N$ mensagens de uma vez, a fila principal ganha $N$ na frente ou no meio das novas, e o atraso leva $N / (\mu - \lambda)$ para sumir. Com $\mu = 60$ e $\lambda = 50$ por segundo, são 48 minutos em que **todos** os clientes esperam por causa dos antigos.

Pode ser pior que esperar. Se as mensagens antigas são caras, ou se o atraso faz os clientes repetirem pedidos, a carga nova alimenta a si mesma. Huang e colegas leram centenas de relatos públicos de incidentes e separaram 21 em que o sistema continuou mal depois que o gatilho sumiu. São as falhas metaestáveis. Duraram de 1,5 a 73,5 horas. Em mais da metade, o que as manteve vivas foram **novas tentativas**. Cerca de 45% dos gatilhos foram ações da própria equipe, como configuração ou implantação [@huang2022, p. 74-75]. Apertar "reenviar todas" é uma ação da própria equipe.

O mesmo artigo dá uma garantia útil. Um gatilho só pode levar a esse estado se a carga que ele acrescenta, somada à capacidade que ele retira, alcança a folga do sistema [@huang2022, p. 77]. Um reenvio com ritmo menor que $\mu - \lambda$ não alcança. É o motivo, provado, de limitar o ritmo. A condição é medir a folga **na hora do reenvio**, incluindo tudo o que a mensagem consome: banco, serviços vizinhos, e não só o consumidor.

Um reprocessamento que respeita os outros tem cinco regras: começa com **uma** mensagem; segue com um lote pequeno e confere o efeito; usa uma fila própria e um ritmo abaixo da folga; para sozinho se a taxa de erro subir; e registra quem mandou, quando e quais.

## O que relatos públicos contam sobre o dia seguinte
Dois relatos de empresas mostram a parte que os manuais pulam. São textos das próprias empresas, com o que elas escolheram contar.

**Buttondown, 2025.** Um servidor de envio de boletins travou com cerca de 70 mil mensagens em situação incerta: algumas constavam como pendentes e já tinham saído, outras constavam como enviadas e não tinham. A equipe isolou o servidor, desviou o tráfego e reenviou só aquilo que tinha certeza de não ter saído. Mesmo assim, cerca de 13 mil assinantes foram afetados, com atrasos, faltas e duplicatas. O alerta de mensagens presas existia, e dependia do banco que caiu [@buttondown2025].

**PagerDuty, 2025.** Um defeito em uma função nova criava um produtor do Kafka a cada pedido, até 4,2 milhões por hora, e esgotou a memória dos servidores. A empresa relata que nenhum evento aceito se perdeu. Na recuperação, clientes receberam avisos atrasados, vindos da fila acumulada, e alguns receberam mensagens repetidas. A primeira mitigação não achou o gatilho, e o problema voltou horas depois [@pagerduty2025].

Três lições cabem em uma lista de conferência. O alarme da DLQ não pode depender do que a DLQ vigia. Saber **o que já teve efeito** vale mais que saber o que está na fila: sem isso, a escolha é entre perder e repetir. E a mensagem velha pode fazer mal ao ser entregue: um aviso de incidente de ontem, hoje, é ruído.

A biblioteca de práticas da Amazon trata do último ponto. Quando há acúmulo, clientes costumam preferir ver primeiro os dados novos. A sugestão é mover as mensagens antigas para uma fila lateral, tratada com a capacidade que sobra [@awsbacklog, seção Sidelining old traffic]. Isso inverte a ordem de chegada; só serve onde a ordem não manda ou onde há versão.

## A DLQ que vira rotina
Se toda segunda-feira a equipe reenvia as mesmas quarenta mensagens, a DLQ virou um passo do processo, feito à mão e sem nome. O sinal é a proporção de mensagens que saem **sem correção nenhuma** e dão certo. Elas nunca foram venenosas. O que falta é espera maior, ou uma dependência que deveria ser esperada de propósito.

O alarme sofre a mesma erosão. O livro de Google sobre operação defende que toda chamada a quem está de plantão exija ação e inteligência, e observa que uma pessoa só consegue reagir com urgência poucas vezes por dia [@sre, seção sobre filosofia de monitoramento]. A Amazon diz alarmar com qualquer mensagem na DLQ, porque ela indica um defeito a corrigir, e avisa que esse sinal pode chegar tarde: olhe também a idade na fila de origem [@awsbacklog, seções sobre medição e DLQ]. "Tocar na primeira mensagem", como na decisão da aula curta, funciona se a primeira é rara. Se chegam dez por dia, troque: alarme para motivo novo, para idade perto do prazo e para crescimento rápido; o resto vai para a lista do dia.

A tese de Gomes, defendida na UFC, organizou 37 maus hábitos de observabilidade em microsserviços, avaliados por 60 especialistas com 95% de concordância, e cita a fadiga de alertas entre as consequências da prática sem padrão [@gomes2026]. O número é acordo de especialistas sobre a relevância da lista. Não mede quanto cada hábito prejudica.

## Faltam dois dias para o problema se apagar sozinho
Há uma fila pior que a esquecida: a que todos sabem que existe. A cena é composta e fictícia, com números inventados.

Uma associação de compositores repassa direitos autorais todo mês, em média R$ 700 por pessoa. A fila `repasses-falhas` tem 312 mensagens, e cada uma é um pagamento que não saiu. A retenção é de 14 dias. A mensagem mais velha está ali há 12. Depois de amanhã o sistema começa a apagar, a fila encolhe, e o alarme se cala.

**2 de março.** O alarme toca. Renan, da tecnologia, escreve no grupo: "tem coisa na fila dos repasses". Recebe dois polegares.

**6 de março.** Ele repete, com o número. Valdete, do financeiro, responde que está no fechamento do mês.

**10 de março.** Ivo, do atendimento, comenta que alguns compositores ligaram, e que ele já pediu pagamento à mão para uns casos.

**14 de março, hoje.** Ninguém abriu uma mensagem.

### O que cada um teme encontrar
Renan pode ler o conteúdo, e não pode mandar pagar. Se abrir e vir nomes, terá uma lista de pessoas sem dinheiro e nenhum poder sobre ela. Valdete teme o contrário: se alguém reenviar tudo, a associação paga em dobro, e a assinatura é a dela. Ivo teme descobrir que os casos que resolveu à mão estão na fila também.

Há uma regra que ninguém escreveu e todos seguem: **quem abre vira dono**. Enquanto ela valer, fechar os olhos é a escolha sensata de cada um, e a soma das três é ruim para 312 pagamentos.

### O que se sabe sobre preferir não saber
Linh Vu e colegas reuniram 56 comparações de um mesmo tipo de experimento, com 6.531 participantes. A pessoa escolhe quanto ganha, e pode saber, sem custo, se a escolha prejudica alguém. Perto de 40% preferiram **não** saber. E, quando a informação ficava escondida atrás dessa escolha, as decisões generosas caíram 15,6 pontos percentuais em relação a quem recebia a informação pronta [@vu2023, p. 611, 622 e 624].

Isso não prova que Renan, Valdete e Ivo fogem. São jogos com pouco dinheiro, entre desconhecidos, em laboratório ou pela internet, e os autores discutem que parte do resultado pode vir de desatenção. A explicação mais curta também existe aqui: três pessoas ocupadas, cada uma supondo que outra olhou. O estudo serve para o desenho, e não para o julgamento. Se saber depende de um gesto voluntário, muita gente boa não faz o gesto. Logo, **ponha a informação no caminho**: em vez de "312 na fila", o alarme diz "312 repasses parados, o mais antigo de 2 de março, somem no dia 16".

### Quarenta minutos, três pessoas
| Saída | Ganha | Custa |
|---|---|---|
| Aumentar a retenção | duas semanas | mais duas semanas sem o repasse, com a sensação de ter agido |
| Reenviar tudo | acaba hoje | paga em dobro o que Ivo já resolveu |
| Copiar a fila para um lugar de acesso restrito e abrir juntos | cada motivo sai com dono | o fechamento de Valdete atrasa meio dia |

Renan propõe a terceira, e muda a regra antes de abrir: "quem abre não vira dono; dono é quem tem poder sobre o motivo". Em quarenta minutos, as 312 viram três linhas. Em 287, um banco trocou o código das agências: perto de R$ 200 mil para reenviar em ritmo controlado, com Valdete. Em 19, Ivo já tinha pago à mão, e reenviar pagaria duas vezes. Seis ninguém entende, e ficam com Renan até sexta.

O custo não acaba ali. Ivo precisou contar, na frente de Valdete, que pagava por fora. Ela não gostou, e tinha razão: 19 pagamentos sem registro também são um risco. Renan passou a ter uma obrigação que não era dele. E alguém ainda precisa avisar 287 compositores por que o dinheiro demorou, sem escrever "falha técnica".

**Um degrau acima.** Uma principal testa se a fila tem dono com uma pergunta: quem pode abri-la **e** resolver? Se são pessoas diferentes, a fila tem um leitor e não tem dono. Uma diretora vê que o repasse atravessa três áreas e que cada uma presta contas da sua parte: sistema no ar, mês fechado, compositor atendido. Nenhuma presta contas do dinheiro na conta. Ela pediu três relatórios verdes, e recebeu.

::: exercicio Escreva o convite que faz a fila ser aberta
É 14 de março. Escreva a mensagem de Renan a Valdete e a Ivo, em até seis frases.
:::
::: solucao
Uma versão: "Há 312 repasses a compositores parados. No dia 16 o sistema começa a apagar os mais antigos, e aí não saberemos mais quem ficou sem receber. Hoje à tarde copio tudo para uma pasta em que só nós três entramos, e isso não muda nenhum pagamento. Preciso de vocês dois amanhã, das 14h às 14h40, para separar por motivo. Valdete, nada será reenviado sem o seu sim. Ivo, traga a lista do que já foi pago à mão, para ninguém receber em dobro; não é cobrança."

**Correção, de 0 a 5.** Diz o que são as mensagens para quem recebe o repasse, e não quantas são na fila (1). Traz a data em que a escolha deixa de existir (1). Pede um tempo curto e marcado (1). Responde ao medo de cada pessoa, sem expor ninguém (1). Diz o que Renan já faz sozinho, para que o "não" dos outros não apague os dados (1). Se ninguém puder às 14h, a mensagem seguinte vai para quem responde pelos três, e avisa isso com clareza.
:::

## O arquivo de dados pessoais que ninguém listou
A DLQ guarda corpos inteiros: nome, conta, valor, às vezes saúde. Costuma ter acesso mais largo que o banco, porque "é só para depurar". No Brasil, a LGPD manda eliminar os dados pessoais depois do fim do tratamento, com exceções como obrigação legal, e exige medidas de segurança contra acesso não autorizado, perda e alteração [@lgpd, arts. 16 e 46]. As duas regras alcançam a cópia que está na DLQ.

Isso puxa para lados opostos: guardar mais dá tempo de consertar, e guardar menos reduz exposição. Uma saída é guardar na DLQ uma referência e os campos do erro, com o corpo em um lugar de acesso controlado. Outra é mascarar no painel e abrir o corpo só com registro de quem abriu. Combine com quem responde pela proteção de dados antes do primeiro incidente. Esta aula não substitui essa conversa.

::: debate Parar a linha ou desviar?
O Service Broker do SQL Server escolheu parar: se a transação que recebe mensagens é desfeita cinco vezes, a fila é desligada, e o processamento para até alguém remover a mensagem. A documentação chama isso de proteção contra falhas catastróficas e recomenda que o programa detecte e remova o veneno por conta própria, sem depender dela [@msbroker]. O SQS e o RabbitMQ oferecem o desvio. O próprio texto do SQS aconselha **não** usar DLQ em fila ordenada quando a ordem exata não pode quebrar, e dá o exemplo de uma lista de edições de vídeo, em que mudar a ordem muda o sentido das seguintes [@sqsdlq].

Parar é certo quando aplicar o resto sem a mensagem produz um resultado errado e caro de desfazer, como um fechamento contábil. Desviar é certo quando as mensagens são independentes. Estacionar por chave cobre o meio, ao custo de estado e de código. A página do Service Broker é de uma versão antiga do produto; confira a atual antes de decidir.
:::

# agora
## Da triagem ao dimensionamento
::: exercicio Tentar, desviar ou parar?
Decida para cada falha: (a) `conta não encontrada`, em um cadastro que chega por outra fila; (b) data `31/02/2026`; (c) todas as chamadas ao banco passam do prazo desde as 14h02; (d) acesso negado a uma conta só.
:::
::: solucao
(a) Tente com espera: o cadastro pode estar a caminho. Ponha um limite de tempo, porque talvez ele nunca venha. (b) Desvie na primeira: a data não vai passar a existir. (c) Pare de consumir: o erro é de todos. (d) Desvie na primeira e avise: permissão raramente se corrige sozinha, e insistir pode bloquear a credencial. O estudo de Stoica e colegas traz esse último caso como defeito real [@stoica2024, p. 3].
:::

::: exercicio Quantas tentativas?
A maior queda do banco no último ano durou 4 minutos. A espera começa em 2 segundos e dobra. Quantas tentativas cobrem a queda? Quanto tempo leva para uma mensagem que falha sempre chegar à DLQ?
:::
::: solucao
É preciso $2(2^{k-1} - 1) \ge 240$, ou $2^{k-1} \ge 121$. Como $2^6 = 64$ e $2^7 = 128$, $k = 8$. A janela é $2 \cdot 127 = 254$ segundos. Uma venenosa leva pouco mais de 4 minutos para sair, se o erro não for reconhecido como permanente antes. Note a sensibilidade: com $k = 7$, a janela cai pela metade, para 126 segundos. E uma queda de 5 minutos não seria coberta: por isso o consumo deve parar quando o erro é de todos.
:::

::: exercicio Queda ou veneno?
Em um minuto, falharam: a conta 7, cinco vezes; as contas 12, 31 e 40, uma vez cada, com "tempo esgotado". Uma conta sadia falha 2% das vezes, e quedas estão presentes em 1 de cada 500 minutos. O que você faz com a conta 7? E com o consumo?
:::
::: solucao
Para o consumo, contam as contas diferentes: 12, 31 e 40. A chance de queda é $0{,}002 / (0{,}002 + 0{,}998 \cdot 0{,}02^3) \approx 99{,}6\%$. Pare de consumir. Incluir a conta 7 aumentaria um pouco a certeza, e as quatro repetições dela acrescentam muito menos que quatro contas novas.

Para a conta 7, ainda não dá para dizer: se há queda, ela pode estar boa. Mandá-la à DLQ pelo contador seria um erro. Espere a dependência voltar, zere o contador das falhas ocorridas durante a queda e tente de novo. Se o motivo dela é outro, como formato inválido, a queda é irrelevante, e ela vai para a DLQ agora.
:::

::: exercicio Quanto tempo sobra?
A fila de origem retém 4 dias, e a DLQ também. O consumidor ficou parado 3 dias e meio por um defeito. Ao voltar, mandou as mensagens problemáticas à DLQ. Em uma fila comum do SQS, quanto tempo a equipe tem? O que mudar?
:::
::: solucao
Para as mais antigas, meio dia: a contagem vem da entrada na fila original. Suba a retenção da DLQ acima da retenção da origem, somada ao prazo de tratamento. E ponha alarme na idade da mais antiga na fila **de origem**: uma parada de 3 dias e meio não deveria ter sido descoberta pela DLQ. Na DLQ, segundo a documentação, a métrica de idade indica quando a mensagem mudou de fila, e não quando foi enviada [@sqsdlq]; ela não mostra esse prazo sozinha.
:::

::: exercicio Reenviar sem estragar
Há 12.000 mensagens corrigidas. O consumidor processa 80 por segundo, e chegam 65. A equipe quer usar no máximo 60% da folga. Quanto tempo leva? O que verificar antes de ligar?
:::
::: solucao
A folga é 15 por segundo; 60% dão 9. São $12.000 / 9 \approx 1.333$ segundos, cerca de 22 minutos. Antes: confirme que a correção está em produção; que o efeito é idempotente ou que há consulta às já aplicadas; que a versão de cada conta ainda aceita a mensagem; e que há um botão de parada. Reenvie uma, confira o efeito no destino, depois cem, depois o resto. Se 65 for a média do dia, verifique a chegada **daquele** horário: no pico, a folga pode ser zero.
:::

::: exercicio O limite que minimiza o custo
Este caberia em uma prova de qualificação. Cada mensagem é venenosa com probabilidade $\pi$. Uma boa falha em cada tentativa com probabilidade $q$, de modo independente. Cada tentativa custa $c$, e cada mensagem boa na DLQ custa $M$ em trabalho humano. (a) Escreva o custo esperado com limite $k$. (b) Ache a condição sobre $q^k$ em que vale passar de $k$ para $k+1$ tentativas. (c) Mostre que o ótimo cresce como o logaritmo de $M/c$. (d) Diga o que se perde se as falhas não são independentes.
:::
::: solucao
**(a)** Uma venenosa usa $k$ tentativas. Uma boa usa em média $\sum_{i=0}^{k-1} q^i = \dfrac{1-q^k}{1-q}$ e vai para a DLQ com probabilidade $q^k$. O custo é
$$ K(k) = \pi c k + (1-\pi)\left[ c\,\frac{1-q^k}{1-q} + M q^k \right] + \text{constante} $$
em que a constante é o custo das venenosas na DLQ, que não depende de $k$.

**(b)** A diferença é $K(k+1) - K(k) = \pi c + (1-\pi)\, q^k \left[ c - M(1-q) \right]$. Se $M(1-q) \le c$, ela é positiva, e tentar mais nunca compensa. Caso contrário, compensa se e somente se
$$ q^k > \frac{\pi c}{(1-\pi)\,\left[ M(1-q) - c \right]} $$

**(c)** O lado esquerdo decresce em $k$, então há um ponto de parada único: o menor $k$ em que a desigualdade falha. Tomando logaritmos, $k^{*} \approx \dfrac{\ln\left( (1-\pi)[M(1-q)-c] / (\pi c) \right)}{\ln(1/q)}$. Para $M$ grande diante de $c$, isso cresce como $\ln(M/c) / \ln(1/q)$. Multiplicar por dez o custo humano acrescenta um número fixo de tentativas, e não dez vezes mais.

**(d)** Com falhas correlacionadas, a chance de uma boa falhar $k$ vezes não é $q^k$: durante uma queda, é quase 1 enquanto as tentativas couberem nela. O $k$ da fórmula fica baixo demais. O modelo vale para falhas esparsas, e a janela $W$ precisa ser escolhida à parte, pela duração das quedas.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Do que chega à sua DLQ, quanto era venenoso?

**Dado.** Três meses de mensagens da DLQ, com motivo, versão do programa e desfecho. É a pergunta de Gray e de Chandra e Chen, feita ao seu sistema. **Método.** Classifique o desfecho em quatro: deu certo sem mudança; deu certo depois de corrigir o programa; deu certo depois de corrigir a mensagem; descartada. Duas pessoas classificam uma amostra em separado e comparam. **Medida.** A fração do primeiro grupo, com intervalo de confiança; ela estima as mensagens boas desviadas à toa. **Ameaças.** Uma queda grande domina a contagem: conte também **incidentes**, e não só mensagens. O que expirou antes de alguém olhar não aparece no dado. **Decisão ligada ao resultado.** Escolha antes: acima de 30% no primeiro grupo, muda-se a espera, e não a triagem.

# lembrar
## Quatro números e um nome
Uma DLQ saudável se descreve em uma linha: quantas entraram hoje, a idade da mais antiga, o motivo mais comum, a fração que saiu sem correção, e o nome de quem responde. A lei de Little liga os dois primeiros: se entram $\lambda$ por dia e cada uma leva em média $T$ dias para sair, a fila tem em média $\lambda T$ mensagens. Uma DLQ que mantém 200 mensagens, com 20 entradas por dia, está levando dez dias por mensagem. O prazo combinado era dois.

```svg alt="Barra do tempo de vida de uma mensagem com retenção de quatro dias. Um dia foi gasto na fila de origem. Restam três na fila de mortas, dos quais dois são o prazo da dona e um é a folga antes de o sistema apagar" legenda="Leia da esquerda para a direita, em dias. A mensagem chega à DLQ com um dia já gasto. Depois do quarto dia, o sistema apaga sozinho, sem avisar."
<svg viewBox="0 0 400 200"><rect width="400" height="200" rx="12" fill="#0f1419"/>
<text x="20" y="28" font-size="15" fill="#a9b7c6">Retenção de 4 dias, em fila comum</text>
<rect x="20" y="44" width="85" height="46" fill="#a9b7c6" opacity="0.4"/><text x="62" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">origem</text>
<rect x="107" y="44" width="168" height="46" fill="#34d399" opacity="0.4"/><text x="191" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">prazo da dona</text>
<rect x="277" y="44" width="83" height="46" fill="#facc15" opacity="0.4"/><text x="318" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">folga</text>
<path d="M20 104 H372" stroke="#a9b7c6" stroke-width="2"/>
<path d="M20 98 V110 M105 98 V110 M190 98 V110 M275 98 V110" stroke="#a9b7c6" stroke-width="2"/><path d="M360 38 V114" stroke="#fb8b8b" stroke-width="4"/>
<text x="20" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="105" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="190" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="275" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="360" y="130" font-size="15" fill="#fb8b8b" text-anchor="middle">4</text>
<text x="105" y="160" font-size="15" fill="#6aaeff" text-anchor="middle">entra na DLQ</text><text x="360" y="160" font-size="15" fill="#fb8b8b" text-anchor="end">o sistema apaga</text>
<text x="20" y="186" font-size="15" fill="#a9b7c6">Mais tempo na origem encolhe a folga.</text></svg>
```

## Ensaiar é a única prova
Dizer que a DLQ funciona é uma afirmação sobre um dia ruim. Só um dia ruim, ou um ensaio, a confirma. Injetar falhas de comunicação é técnica antiga: Jacques-Silva, em um mestrado na UFRGS, levou essa ideia a sistemas de larga escala, com controle central de falhas em vários nós, porque os injetores tradicionais agiam em uma máquina de cada vez [@jacques2005]. Para a sua DLQ, um ensaio mensal cabe em meia hora: uma mensagem ilegível, uma que derruba o consumidor, uma queda simulada do banco. Anote quanto tempo levou até alguém saber.

A direção oposta também avança. Alf, em um mestrado na PUCRS, criou uma biblioteca para que programas de fluxo de dados se recuperem de falhas e mantenham resultados corretos, com suporte a processamento exatamente uma vez [@alf2025]. Mecanismos assim reduzem o que vai para a DLQ por falha de máquina. A mensagem com defeito no conteúdo continua lá, agora em proporção maior.

## Problemas em aberto
::: aberto Distinguir a mensagem ruim do dia ruim
Os contadores dos produtos olham uma mensagem por vez. A decisão certa depende das vizinhas. **Pergunta:** um classificador que use motivo, chave, versão do programa e a taxa de falha dos últimos segundos separa melhor que um limite fixo? **Método:** reproduzir cargas com venenos e quedas injetados, e medir mensagens boas desviadas e tempo até isolar o veneno. **Ameaça:** falhas injetadas são mais limpas que as reais, e o cálculo desta aula supõe independência entre contas. **O que mudaria a conclusão:** se a regra "pare quando muitas chaves falham" alcançar quase o mesmo resultado, o classificador não compensa.
:::

::: aberto Manter a política de tentativas viva
O caso da biblioteca que mudou o erro e passou mais de um ano sem tratamento [@stoica2024, p. 3] mostra uma política que envelhece. Os autores combinam análise do código, modelos de linguagem e injeção de falhas para achar defeitos desse tipo. **Pergunta:** a própria DLQ pode denunciar a política? Uma mensagem que deu certo sem mudança acusa um erro transitório tratado como definitivo. **Dado:** desfechos de reprocessamento ligados ao código do erro. **Ameaça:** quase ninguém registra o desfecho.
:::

::: aberto Um vocabulário para o depois
A lacuna que Hohpe apontou [@zimmermann2016, p. 14] continua visível: Laigner e colegas relatam que tentativas trazem duplicatas que cada aplicação precisa tratar por conta própria [@laigner2024, p. 24]. **Pergunta:** quais são os poucos estados pelos quais passa uma mensagem que falhou, e os nomes deles servem a produtos diferentes? **Método:** ler procedimentos públicos de operação e relatos de incidentes, codificar os passos e testar se duas pessoas chegam aos mesmos estados. **O que mudaria a conclusão:** se cada domínio tiver estados próprios, o vocabulário comum será curto, e o resto ficará com o negócio.
:::
