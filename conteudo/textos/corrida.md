# ideia
## Corrida de dados e condição de corrida são defeitos diferentes
A primeira passada disse que o resultado depende de quem chega primeiro. Isso descreve o sintoma. Para diagnosticar, é preciso separar duas coisas que o mercado chama pelo mesmo nome. Uma é propriedade dos **acessos à memória**. A outra é propriedade do **resultado**. Um programa pode ter a primeira sem a segunda, a segunda sem a primeira, as duas ou nenhuma.

::: definicao Conflito e corrida de dados
Dois acessos estão em **conflito** quando tocam a mesma posição de memória, vêm de threads diferentes e ao menos um deles grava. Há uma **corrida de dados** (*data race*) quando dois acessos em conflito não estão ordenados pela relação "aconteceu antes" e ao menos um deles não é uma operação de sincronização. A relação "aconteceu antes" é definida na parte Linha a linha. Esta forma segue o texto do modelo de memória do Go [@gomem2022].
:::

::: definicao Condição de corrida
Seja $E$ o conjunto de execuções possíveis de um programa para uma entrada fixa e $\Phi$ o que se espera do resultado. Há uma **condição de corrida** quando existem duas execuções em $E$ que diferem só na ordem relativa das ações concorrentes, uma satisfaz $\Phi$ e a outra viola $\Phi$. (Formulação desta aula, para fixar o sentido da palavra no texto.)
:::

A diferença está no que cada definição pergunta. A primeira olha para o programa e a linguagem, e uma ferramenta consegue conferi-la sem saber para que o programa serve. A segunda precisa de $\Phi$. Sem alguém dizer que "a lousa deve cair um por casaco entregue", nenhuma ferramenta sabe que 9 está errado.

```svg alt="Quadro de quatro casos: programa correto sem corrida de dados; corrida tolerada em código x86; a lousa da aula, sem corrida de dados e com resultado errado; e o caso clássico, com as duas coisas" legenda="As colunas perguntam sobre os acessos. As linhas perguntam sobre o resultado. A lousa desta aula fica embaixo, à esquerda: cada acesso é atômico e a conta ainda sai errada."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="140" y="22" text-anchor="middle" font-size="15" fill="#a9b7c6">sem corrida de dados</text><text x="305" y="22" text-anchor="middle" font-size="15" fill="#a9b7c6">com corrida de dados</text><rect x="58" y="34" width="164" height="104" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="140" y="60" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Programa correto</text><text x="140" y="88" text-anchor="middle" font-size="15" fill="#a9b7c6">uma trava cobre</text><text x="140" y="110" text-anchor="middle" font-size="15" fill="#a9b7c6">ler e gravar</text><rect x="228" y="34" width="164" height="104" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="310" y="60" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Corrida tolerada</text><text x="310" y="88" text-anchor="middle" font-size="15" fill="#a9b7c6">aviso de parada,</text><text x="310" y="110" text-anchor="middle" font-size="15" fill="#a9b7c6">em código x86</text><rect x="58" y="146" width="164" height="104" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="140" y="172" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">A lousa da aula</text><text x="140" y="200" text-anchor="middle" font-size="15" fill="#a9b7c6">acessos atômicos,</text><text x="140" y="222" text-anchor="middle" font-size="15" fill="#a9b7c6">conta partida</text><rect x="228" y="146" width="164" height="104" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="310" y="172" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">O caso clássico</text><text x="310" y="200" text-anchor="middle" font-size="15" fill="#a9b7c6">saldo comum,</text><text x="310" y="222" text-anchor="middle" font-size="15" fill="#a9b7c6">sem trava nenhuma</text><text transform="translate(24 88) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">resultado</text><text transform="translate(43 88) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">sempre certo</text><text transform="translate(24 198) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">resultado</text><text transform="translate(43 198) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">pode errar</text></svg>
```

## O nome mudou de dono desde 1992
Netzer e Miller escreveram o artigo que organizou o vocabulário porque, segundo eles, a literatura usava "condição de corrida" sem acordo sobre o que era [@netzer1992, relatório, p. 1]. Eles propuseram dois tipos. A **corrida geral** quebra o determinismo e é defeito em programa que deveria dar sempre o mesmo resultado. A **corrida de dados** faz uma seção crítica deixar de ser atômica e é defeito em programa que protege dados com seções críticas. Uma nota de rodapé do próprio artigo registra que outras pessoas preferiam os nomes "corrida de atomicidade" e "corrida de determinismo" [@netzer1992, relatório, p. 1].

O sentido mais usado hoje é outro. Ele nasceu do estudo de modelos de memória e fala só de acessos sem ordem, sem mencionar seção crítica. Por isso uma frase de 1992 e uma de 2022 podem usar "corrida de dados" e falar de coisas diferentes. O quadro mostra como cada fonte recorta o assunto.

| Fonte | Termo | O que exige | O que fica de fora |
|---|---|---|---|
| Netzer e Miller [@netzer1992] | corrida geral | conflito cuja ordem poderia ter sido outra | se o programa deveria ser determinístico |
| Netzer e Miller [@netzer1992] | corrida de dados | conflito que poderia ocorrer ao mesmo tempo | conflitos serializados, mesmo em ordem arbitrária |
| Savage e outros [@savage1997, p. 392-393] | corrida de dados | conflito sem mecanismo explícito que impeça a simultaneidade | a correção da conta |
| Flanagan e Freund [@flanagan2009] | condição de corrida | conflito sem ordem "aconteceu antes" | a correção da conta |
| Modelo do Go [@gomem2022] | corrida de dados | conflito sem ordem, com ao menos um acesso comum | conflito entre dois acessos atômicos |
| CWE-362 [@cwe362] | condição de corrida | janela de tempo em que outro código altera o recurso que deveria ser exclusivo | se a janela é de memória, arquivo ou rede |

Repare em Flanagan e Freund: o artigo do detector FastTrack chama de "condição de corrida" o que o modelo do Go chama de corrida de dados. O CWE, catálogo de fraquezas de software usado em segurança, chama de condição de corrida a violação de exclusividade ou de atomicidade, em qualquer recurso. Quando você ler um relatório, procure a definição antes do número. Nesta aula, "corrida de dados" tem sempre o sentido do Go e "condição de corrida" o sentido da segunda definição.

::: debate O Rust "sem medo" tem corridas de dados?
A documentação do Rust promete que o código seguro não tem corrida de dados e avisa, na mesma página, que a linguagem não impede condições de corrida em geral [@rustonomicon]. Yu, Song e Zhang estudaram 18 defeitos de concorrência em três projetos Rust e relataram três corridas de dados em código seguro [@yu2019].

As duas afirmações parecem se contradizer. A saída está na definição. Os três casos usam variáveis atômicas, e o exemplo que o artigo detalha é uma violação de atomicidade: conferir uma marca e depois agir. Pela definição do Rust e do Go, acessos atômicos não formam corrida de dados. O estudo achou condições de corrida reais e usou para elas o nome antigo. Esta leitura é da aula, não do estudo.
:::

## A lousa da primeira passada não tem corrida de dados em Python
Vale aplicar as definições ao programa que você já rodou. A documentação do Python diz que ler `d[key]` é atômico, que gravar uma chave é seguro entre threads e não corrompe o dicionário, e que `d[key] = d[key] + 1` **não** é atômico, porque são vários acessos [@pythreads]. O dicionário nunca fica quebrado. A lousa fica errada. É uma condição de corrida pura, da família que Lu e outros chamam de **violação de atomicidade**: um trecho que deveria valer por inteiro foi cortado no meio [@lu2008].

Essa página descreve a versão do Python sem a trava global do interpretador, chamada de *free-threaded*, que existe desde a 3.13 [@pyfree]. Com a trava global ligada, a maioria das operações internas já anda em fila [@pythreads]. Nenhuma das duas versões promete que a sua conta de duas partes ande inteira. Quem diz "em Python não preciso de trava" confunde a coluna com a linha do quadro: o interpretador cuida dos acessos, e o resultado continua por sua conta.

O programa abaixo leva a ideia ao limite. Ele é em C, linguagem em que uma corrida de dados deixa o programa sem significado definido. Todos os acessos à lousa são atômicos, então não há corrida de dados. A espera no meio faz o papel da `Barrier`.

```c rodar
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

atomic_int casacos = 10;
atomic_int leram = 0;

void *retirar(void *nada) {
    int visto = atomic_load(&casacos);
    atomic_fetch_add(&leram, 1);
    while (atomic_load(&leram) < 2) { }
    atomic_store(&casacos, visto - 1);
    return NULL;
}

int main(void) {
    pthread_t iara, bento;
    pthread_create(&iara, NULL, retirar, NULL);
    pthread_create(&bento, NULL, retirar, NULL);
    pthread_join(iara, NULL);
    pthread_join(bento, NULL);
    printf("Na lousa: %d\n", atomic_load(&casacos));
    return 0;
}
```

A lousa diz 9 em toda execução. Trocar o tipo comum por um tipo atômico eliminou a corrida de dados e deixou o defeito inteiro. Guarde este caso para quando alguém propuser "torne a variável atômica" como conserto: a operação que precisa ser atômica é a **retirada**, e a retirada tem duas partes. Em C, `atomic_fetch_sub` faria as duas de uma vez.

## Uma thread só também corre
Se a corrida de dados exige duas threads, um programa de uma thread está a salvo dela. Da condição de corrida, não. Em JavaScript no Node, uma função `async` anda sem interrupção até o próximo `await`. No `await`, ela devolve a vez, e outra função pode andar. O corte no meio da conta volta a existir, agora em um lugar que você consegue apontar com o dedo.

```js rodar
let casacos = 10;
const respiro = () => new Promise((segue) => setTimeout(segue, 0));

async function retirar(pessoa) {
  const visto = casacos;
  await respiro();
  casacos = visto - 1;
  return `${pessoa} leu ${visto}`;
}

const recados = await Promise.all([retirar("Iara"), retirar("Bento")]);
console.log(recados.join("\n"));
console.log("Na lousa:", casacos);
```

Não há memória fraca, trava nem sorte: cada linha roda inteira, e o resultado é errado em toda execução. O mesmo vale para o `asyncio` do Python, assunto da próxima aula. Isso muda o conselho habitual. Usar um laço de eventos no lugar de threads reduz os **pontos de troca** de "qualquer lugar" para "cada `await`". A revisão de código fica mais curta, porque dá para procurar todo `await` que cai entre uma leitura e a gravação que depende dela. O defeito continua possível.

## Atômico em relação a quê
"Um passo só" foi a expressão da primeira passada. Ela tem versão precisa. Um trecho é **atômico** quando todo resultado que o programa pode produzir é igual ao de alguma execução em que o trecho roda sem ninguém no meio. O trecho pode até ser interrompido. O que não pode é a interrupção aparecer no resultado.

Três propriedades vizinhas costumam ser trocadas umas pelas outras:

- **Consistência sequencial**: o resultado é o mesmo que se todas as operações de todos os processadores tivessem sido executadas em alguma ordem única, com as de cada processador na ordem do programa dele. A definição é de Lamport [@lamport1979]. Ela fala de leituras e gravações soltas.
- **Linearizabilidade**: cada operação sobre um objeto parece acontecer de uma vez, em algum instante entre a chamada e a resposta. A definição é de Herlihy e Wing [@herlihy1990, p. 463]. Ela fala de operações de um objeto, como "retirar" ou "enfileirar".
- **Serializabilidade**: um conjunto de transações, cada uma com vários acessos, equivale a alguma execução uma de cada vez [@berenson1995]. Ela fala de grupos de operações sobre vários objetos.

Herlihy e Wing provaram que a linearizabilidade é **local**: se cada objeto é linearizável, o sistema todo é [@herlihy1990, p. 470]. Essa garantia é boa para compor objetos e enganosa para compor **ações**. A lousa em C tem leitura e gravação linearizáveis. A sequência "leia, depois grave" não é. Uma biblioteca inteira de estruturas "seguras para threads" pode, assim, montar um programa cheio de condições de corrida.

::: exemplo Duas retiradas, dois registros
Suponha que `retirar()` devolva o número que ficou na lousa. As chamadas de Iara e de Bento se sobrepõem no tempo. Se uma devolve 9 e a outra 8, o registro é linearizável, seja quem for que recebeu o 9: existe um instante para cada chamada que explica as duas respostas. Se as duas devolvem 9, nenhum instante explica, porque em qualquer fila a segunda retirada parte de 9 e devolve 8.

Agora suponha que a chamada de Iara **terminou** antes de a de Bento começar. Então só vale 9 para ela e 8 para ele. A linearizabilidade respeita o tempo real entre operações que não se sobrepõem. A serializabilidade, na definição usual, aceita qualquer fila. Por isso um sistema serializável pode, em princípio, responder com um passado antigo sem violar a definição, o que surpreende quem esperava ver a própria gravação.
:::

## Parentes próximos que pedem outro remédio
Nem todo defeito de concorrência é uma corrida, e nem toda corrida se cura com trava. O quadro ajuda a separar.

| Defeito | O que se vê | Uma trava resolve? |
|---|---|---|
| Violação de atomicidade | trecho cortado no meio, como na lousa | sim, se cobrir o trecho inteiro |
| Violação de ordem | B usa algo que A ainda não preparou | em geral não: é preciso esperar por A |
| Impasse (*deadlock*) | cada parte espera a outra e nada anda | não: costuma nascer das travas |
| Conferir e depois usar (*TOCTOU*) | a condição valia na checagem e deixou de valer no uso | só se checagem e uso ficarem dentro dela |
| Leitura velha por reordenação | a gravação existe, mas a outra thread ainda não a vê | sim, porque a trava também ordena a memória |

Lu e outros examinaram 74 defeitos reais que não eram impasse. Em 24 deles havia violação de ordem, e os autores observam que uma trava não garante que A aconteça antes de B [@lu2008]. Quem conhece um único remédio tende a errar um terço dos casos. As aulas **Transação: tudo ou nada**, **Leitura e escrita ao mesmo tempo** e **Trava distribuída** tratam dos remédios para o banco e para várias máquinas. Aqui eles aparecem só onde ajudam a entender a corrida.

# imagine
## A lousa acerta na cópia velha e engana sobre o tempo
A analogia acerta no ponto central: o erro nasce entre olhar e escrever, e cada pessoa age direito com a informação que tem. Ela também mostra por que o defeito é silencioso. Ninguém vê uma mensagem de erro em uma lousa.

Ela engana em três pontos. O primeiro é a **lousa única**. Na praça, quem olha vê o que está escrito agora. Em um computador com vários núcleos, uma gravação pode ficar um tempo em uma fila particular antes de aparecer para os outros. A parte Linha a linha mostra um resultado que nenhuma lousa de madeira permitiria: as duas pessoas escrevem, as duas olham depois, e as duas veem o quadro em branco.

O segundo é o **"ao mesmo tempo"**. A cena sugere um relógio na parede que todos enxergam. Lamport mostrou que, em um sistema com partes separadas, às vezes não existe resposta para "qual evento veio primeiro": o que existe é uma ordem parcial, dada pelas mensagens trocadas [@lamport1978, p. 558-559]. Duas ações são concorrentes quando nenhuma pode ter influenciado a outra, seja qual for a hora marcada em cada relógio.

O terceiro é a **raridade**. Iara e Bento se cruzam uma vez por campanha. Um serviço atende milhares de pedidos por segundo, e uma coincidência de uma em um milhão vira rotina. A analogia esconde a escala, e é a escala que transforma curiosidade em prejuízo.

# preveja
## O erro mais comum é proteger um pedaço
Prever 8 é a resposta de quem executa o programa de cabeça uma linha por vez. Esse hábito funciona em programa sequencial e falha aqui por uma razão estudada. Strömbäck, Mannila e Kamkar analisaram 137 respostas de prova em um curso introdutório de concorrência na Suécia, em dois anos. Cerca de 55% estavam certas no primeiro ano e 56% no segundo. Entre as erradas, uma das categorias presentes nas duas questões foi a **seção crítica pequena demais** [@stromback2021, p. 697-698]. É o mesmo erro da parte Quebre de propósito: a trava em volta da gravação e a leitura do lado de fora.

Os autores propõem uma explicação útil. Para cada resposta errada, eles procuraram uma regra sob a qual ela estaria certa. Várias ficariam certas se usar uma trava dentro de uma função impedisse a função inteira de rodar em paralelo [@stromback2021, p. 698]. Se você já pensou assim, seu raciocínio era coerente. A regra é que era outra: a trava protege o que está entre pegar e soltar, e só contra quem pega a **mesma** trava.

O estudo tem limites que os autores declaram: uma só universidade, respostas escritas e nenhuma medida de quão difícil é cada ideia. Um trabalho de Traversaro, Delzanno e Guerrini, com 184 participantes na Itália, usou um ambiente musical em que se pode ouvir a falta de sincronização e também concluiu que os enganos precisam de intervenção dirigida [@traversaro2024]. Os dois estudos concordam em um ponto: praticar por tentativa e erro ensina pouco, porque um programa errado costuma parecer certo.

## Três intuições que falham mesmo em gente experiente
- **"Rodei cem vezes, então está certo."** Repetição sem controle da ordem visita quase sempre as mesmas ordens. A próxima parte faz essa conta.
- **"Coloquei uma pausa e o erro sumiu."** A pausa muda a chance, e a possibilidade continua lá. Lu e outros acharam o padrão em correções reais: das 23 correções defeituosas que examinaram na Mozilla, 6 só tinham diminuído a probabilidade do erro [@lu2008].
- **"Isso é raro demais para importar."** Engenheiros da AWS escreveram que a intuição humana estima mal a probabilidade de combinações "extremamente raras" em sistemas que atendem milhões de pedidos por segundo [@newcombe2015]. É relato de prática, sem medida, e a conta da próxima parte mostra por que faz sentido.

# rodar
## Quantas ordens existem e quantas estão certas
A `Barrier` forçou uma ordem. Quantas outras havia? O modelo mais limpo tem $n$ pessoas, e cada uma faz duas ações: lê e depois grava o que leu menos 1. Uma execução é uma fila com as $2n$ ações em que cada pessoa lê antes de gravar.

::: teorema Contagem de ordens
Com $n$ pessoas há $(2n)!/2^n$ ordens possíveis. A lousa que começa em $c$ termina em $c-n$ em exatamente $n!$ delas: aquelas em que nenhuma pessoa lê entre a leitura e a gravação de outra.
:::

::: demonstracao
*Total.* Há $(2n)!$ filas de $2n$ ações distintas. Para cada pessoa, metade das filas põe a leitura antes da gravação, e as $n$ condições são independentes, porque trocar de lugar as duas ações de uma pessoa não mexe nas das outras. Sobram $(2n)!/2^n$.

*Certas.* Diga que a gravação de uma pessoa **vem de** outra gravação quando o valor lido foi escrito por ela, e que vem do início quando o valor lido é $c$, o inicial. Cada gravação escreve 1 a menos do que leu. Logo, o valor de uma gravação é $c$ menos o tamanho da corrente que vai dela até o início. O valor final é o da última gravação. Ele vale $c-n$ se, e só se, a corrente dela tem as $n$ gravações. Nessa corrente, cada pessoa lê depois da gravação anterior e, claro, antes da própria. As $n$ duplas ficam então uma depois da outra, sem se misturar. Ao contrário, se as duplas não se misturam, cada leitura vê a gravação anterior e a corrente tem tamanho $n$. O número de maneiras de enfileirar $n$ duplas inteiras é $n!$.
:::

O programa percorre todas as ordens e confere a conta.

```python rodar
from collections import Counter
from math import factorial


def finais(pessoas):
    """Percorre todas as ordens de 'ler' e 'gravar' e conta cada valor final."""
    conta = Counter()

    def andar(lousa, vistos, passo):
        if all(p == 2 for p in passo):
            conta[lousa] += 1
        for i in range(pessoas):
            if passo[i] == 0:
                andar(lousa, vistos | {i: lousa}, passo[:i] + (1,) + passo[i + 1 :])
            elif passo[i] == 1:
                andar(vistos[i] - 1, vistos, passo[:i] + (2,) + passo[i + 1 :])

    andar(10, {}, (0,) * pessoas)
    return conta


for n in range(2, 6):
    conta = finais(n)
    total = sum(conta.values())
    assert total == factorial(2 * n) // 2**n and conta[10 - n] == factorial(n)
    print(
        f"{n} pessoas: {total} ordens, {conta[10 - n]} certas ({conta[10 - n] / total:.4f})",
        dict(sorted(conta.items())),
    )
```

Com duas pessoas, 2 de 6 ordens estão certas. Com cinco, 120 de 113.400. A fração certa é $n!\,2^n/(2n)!$ e despenca. Repare também no resto da distribuição: com cinco pessoas o erro típico é perder duas ou três retiradas, não uma.

```svg alt="Quadro com as ações da Iara na horizontal e as do Bento na vertical; dois caminhos contornam o ponto central, marcado com um X, em que as duas já leram 10" legenda="Cada execução é um caminho do canto de baixo ao canto de cima, andando para a direita ou para cima. Só os dois caminhos da borda dão 8. Os outros quatro passam pelo centro, onde as duas pessoas já leram e nenhuma gravou. Uma trava em volta da dupla fecha o centro."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="100" y="60" width="200" height="180" rx="0" fill="#17202c"/><path d="M100 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M200 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 150H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 60H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="200" cy="150" r="16" fill="#4a2230" stroke="#fb8b8b" stroke-width="2.5"/><path d="M193 143L207 157M207 143L193 157" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240H300V60" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240V60H300" fill="none" stroke="#6aaeff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="9 7"/><circle cx="100" cy="240" r="6" fill="#e6edf3"/><circle cx="300" cy="60" r="6" fill="#e6edf3"/><text x="150" y="262" text-anchor="middle" font-size="15" fill="#a9b7c6">lê</text><text x="250" y="262" text-anchor="middle" font-size="15" fill="#a9b7c6">grava</text><text x="200" y="284" text-anchor="middle" font-size="15" fill="#e6edf3">Iara →</text><text x="88" y="200" text-anchor="end" font-size="15" fill="#a9b7c6">lê</text><text x="88" y="110" text-anchor="end" font-size="15" fill="#a9b7c6">grava</text><text x="52" y="40" text-anchor="middle" font-size="15" fill="#e6edf3">Bento ↑</text><text x="312" y="150" text-anchor="start" font-size="15" fill="#34d399">Iara antes</text><text x="200" y="46" text-anchor="middle" font-size="15" fill="#6aaeff">Bento antes</text><text x="312" y="176" text-anchor="start" font-size="15" fill="#fb8b8b">as duas</text><text x="312" y="196" text-anchor="start" font-size="15" fill="#fb8b8b">leram 10</text></svg>
```

::: limite O escalonador não sorteia ordens
A fração do teorema **não** é a chance de o defeito aparecer em produção. Ela trata toda ordem como igualmente provável. Um computador real deixa cada thread andar milhares de instruções antes de trocar, e por isso as ordens da borda são muito mais comuns do que o modelo sugere. O modelo conta possibilidades. Para falar de chance, é preciso falar de tempo.
:::

## A chance depende da largura da janela e do movimento
Suponha pedidos que chegam ao acaso, em média $\lambda$ por segundo, sem combinar entre si (um processo de Poisson). Cada um lê ao chegar e grava $w$ segundos depois. Dois pedidos se atropelam quando chegam com menos de $w$ de diferença. Um pedido escolhido escapa quando não há outra chegada nos $w$ segundos antes nem nos $w$ segundos depois dele. A chance de zero chegadas em uma janela de tamanho $2w$ é $e^{-2\lambda w}$. Então:

$$ \Pr[\text{um pedido se atropela com outro}] = 1 - e^{-2\lambda w} $$

A simulação usa sorteio com semente fixa e serve para conferir a fórmula. Os números de pedidos e de janela são inventados para a aula.

```python rodar
import math, random


def medir(por_segundo, janela, pedidos=200_000, semente=7):
    sorte = random.Random(semente)
    chegadas, agora = [], 0.0
    for _ in range(pedidos):
        agora += sorte.expovariate(por_segundo)
        chegadas.append(agora)
    juntos = 0
    for antes, este, depois in zip(chegadas, chegadas[1:], chegadas[2:]):
        juntos += este - antes < janela or depois - este < janela
    return juntos / (pedidos - 2)


print("pedidos/s  janela   conta    simulado")
for por_segundo, janela in [(1, 0.005), (20, 0.005), (200, 0.005), (200, 0.0005)]:
    conta = 1 - math.exp(-2 * por_segundo * janela)
    print(
        f"{por_segundo:9}  {janela * 1000:4.1f} ms  {conta:.4f}   {medir(por_segundo, janela):.4f}"
    )
for chance in (0.01, 0.0001):
    print(
        f"chance {chance}: {math.ceil(math.log(0.05) / math.log(1 - chance))} rodadas para 95% de ver uma vez"
    )
```

Três leituras saem da tabela. Com 1 pedido por segundo, 1 em cada 100 pedidos já se cruza com outro. Com 200 por segundo, quase nove em cada dez se cruzam, sem que uma linha do programa tenha mudado: **o defeito cresce com o sucesso do produto**. E reduzir a janela dez vezes tem o mesmo efeito de dividir o movimento por dez, porque só o produto $\lambda w$ importa.

O modelo supõe um único contador disputado por todos. Se cada pessoa mexe na própria linha do banco, $\lambda$ é o ritmo de pedidos **daquela linha**. Ele também supõe chegadas independentes, o que falha quando alguém provoca o encontro de propósito. A parte Quebre de propósito mostra lojas atacadas desse jeito. E a janela cresce com a carga, porque o servidor cheio demora mais entre ler e gravar.

## A trava troca o erro por espera, e a conta é a mesma
A trava em volta da retirada zera o erro. Os pedidos que se atropelariam agora fazem fila. O tamanho dessa fila sai dos mesmos dois números, $\lambda$ e $w$. A trava fica ocupada uma fração $\lambda w$ do tempo. Se $\lambda w$ passa de 1, chega mais trabalho do que a trava deixa passar, e a fila cresce sem parar. A simulação mostra o que acontece antes disso, outra vez com números inventados.

```python rodar
import random


def espera_media(por_segundo, dentro, pedidos=200_000, semente=7):
    """Uma trava, uma pessoa por vez. Devolve a espera média na porta, em milissegundos."""
    sorte = random.Random(semente)
    agora = livre = soma = 0.0
    for _ in range(pedidos):
        agora += sorte.expovariate(por_segundo)
        entra = max(agora, livre)
        soma += entra - agora
        livre = entra + dentro
    return 1000 * soma / pedidos


print("pedidos/s  dentro da trava  ocupação  espera média")
for por_segundo, dentro in [(20, 0.005), (100, 0.005), (160, 0.005), (190, 0.005), (190, 0.0005)]:
    ocupa = por_segundo * dentro
    print(
        f"{por_segundo:9}  {dentro * 1000:12.1f} ms  {ocupa:8.1%}  {espera_media(por_segundo, dentro):9.2f} ms"
    )
```

De 100 para 190 pedidos por segundo o movimento nem dobra, e a espera média sobe quase vinte vezes. É por isso que "deixe dentro da trava só o necessário", conselho da primeira passada, tem efeito tão grande: com um décimo do tempo lá dentro, a espera praticamente some. O conselho tem um limite que esta aula já mostrou. A leitura faz parte do necessário. Quem encolhe a trava até deixar a leitura de fora troca a espera pelo erro. A aula **Lei de Little no serviço** aprofunda a relação entre chegada, espera e ocupação.

## Por que repetir o teste ajuda pouco e controlar a ordem ajuda muito
As últimas linhas da simulação respondem a uma pergunta de quem testa. Se cada rodada tem chance $p$ de mostrar o defeito, $r$ rodadas mostram ao menos uma vez com chance $1-(1-p)^r$. Para chegar a 95%, são 299 rodadas quando $p$ é 1 em 100 e 29.956 quando é 1 em 10 mil. E ninguém conhece $p$ de antemão. Passar em mil rodadas quer dizer pouco.

A alternativa é tirar a decisão do acaso. O CHESS, da Microsoft, controla o escalonador e força cada rodada do teste por uma ordem diferente, começando pelas que têm menos trocas forçadas de thread; quando acha o erro, consegue repeti-lo [@musuvathi2008]. Burckhardt e outros mostraram que até o sorteio pode dar garantia, se for bem feito. O método deles, chamado **PCT**, sorteia prioridades para as threads em vez de sortear cada passo.

::: definicao Profundidade de um defeito
A profundidade $d$ é o menor número de exigências do tipo "a ação $a$ antes da ação $b$" que garantem o aparecimento do defeito. Violação de ordem costuma ter profundidade 1. Violação de atomicidade, como a da lousa, costuma ter profundidade 2 [@burckhardt2010].
:::

::: teorema Garantia do PCT [@burckhardt2010]
Em um programa com no máximo $n$ threads e $k$ passos, cada rodada do PCT encontra um defeito de profundidade $d$ com chance de ao menos $\dfrac{1}{n\,k^{\,d-1}}$.
:::

O artigo prova o caso geral. O caso $d=1$ cabe aqui e mostra a ideia.

::: demonstracao Caso de profundidade 1
O defeito aparece quando $a$ ocorre antes de $b$. Seja $B$ a thread que executa $b$. Suponha, como na definição formal do artigo, que a exigência possa ser cumprida: sempre que $B$ está prestes a executar $b$ e $a$ ainda não ocorreu, há outra thread pronta para andar. Com $d=1$, o PCT sorteia as prioridades no início e não as muda. Ele sempre deixa andar a thread pronta de maior prioridade.

Com chance $1/n$, a thread $B$ recebe a menor prioridade. Nesse caso, sempre que $B$ está para executar $b$ e $a$ não ocorreu, há outra thread pronta, com prioridade maior, e é ela que anda. Então $b$ não ocorre antes de $a$. O programa termina com $a$ antes de $b$, e o defeito aparece. A chance é de ao menos $1/n$.
:::

Compare com o sorteio ingênuo, que joga uma moeda a cada passo para escolher entre duas threads. Se $a$ está depois de $m$ passos da thread dela e $b$ é o primeiro passo da outra, a moeda precisa cair do mesmo lado $m$ vezes: chance $2^{-m}$. Com $m=20$, é menos de uma em um milhão. O PCT acerta com chance de ao menos 1/2. O exemplo é do artigo [@burckhardt2010]. A lição vale fora do laboratório: **espalhar pausas ao acaso é o sorteio ruim; segurar uma parte até a outra terminar é o sorteio bom**. A `Barrier` da primeira passada é a versão sem sorteio.

A garantia tem preço. Para a lousa, com $d=2$, duas threads e um teste de mil passos, a chance mínima por rodada é 1 em 2 mil. São cerca de 6 mil rodadas para 95%. O artigo relata que, na prática, a chance costuma ser bem maior que o mínimo, porque há várias posições boas para a troca.

## "Aqui não acontece": duas pessoas certas sobre o mesmo defeito
Essa conta explica uma briga comum. A empresa de balsas, as pessoas e os números desta cena são fictícios. Cada travessia leva 30 carros, e a vaga é vendida pelo celular. Josué organiza o embarque às seis da manhã. Duas vezes neste mês ele teve 31 carros na rampa, os dois últimos com comprovante válido, e foi ele quem escolheu quem ficava.

Mirela mantém o serviço de reservas. Rodou o teste cem vezes e nada. Respondeu no chamado: "não reproduzido aqui; pode ter sido clique duplo". Josué leu aquilo como "você está inventando".

Suponha que o defeito apareça em 1 de cada 300 disputas pela última vaga, e que haja 600 travessias cheias por mês.

```python rodar
p = 1 / 300
for onde, vezes in [("teste de Mirela", 100), ("um mês na rampa", 600)]:
    viu = 1 - (1 - p) ** vezes
    print(f"{onde}: {vezes} disputas, {viu:.0%} de ver o defeito")
print(f"carros sobrando por mês, em média: {600 * p:.0f}")
```

A mesma chance dá duas experiências opostas. Mirela tinha mais de 70% de probabilidade de não ver nada. Josué tinha quase 90% de ver. **O relato dele é um teste mais longo do que o dela.** E a hipótese de clique duplo também se confere: os dois comprovantes eram de pessoas diferentes.

### O que se promete até sexta
Anselmo cuida das vendas. Na sexta abre o feriado, e ele já anunciou. Cada um defende algo justo. Anselmo responde pela receita do trimestre. Mirela não quer mexer às pressas na parte que recebe dinheiro. Josué quer parar de dar a má notícia a uma família dentro do carro, sem poder resolver.

| Caminho | O que resolve | O que custa |
|---|---|---|
| Uma trava em volta da venda inteira, inclusive o pagamento | o carro a mais | cada compra espera o cartão da anterior; na abertura do feriado, a fila chega a minutos |
| Baixar a vaga em um só comando, com a condição junto, e testar com a ordem forçada | o defeito, sem fila | três dias; não chega até sexta |
| Vender 29 vagas até o conserto entrar | quase toda sobra cabe na balsa | até 600 vagas por mês sem vender; a R\$ 38, no máximo R\$ 22.800 |

Mirela disse a Anselmo: "Não consigo prometer o conserto para sexta. Consigo abrir na sexta com 29 vagas e entregar o conserto na quarta. Se três pessoas disputarem a última no mesmo instante, ainda pode sobrar um carro. Quer que eu siga assim?".

É um "não" com três partes: o que não cabe, o que cabe e o que ainda pode falhar. Anselmo perdeu vendas no fim de semana mais caro do ano, e reclamou com motivo. O feriado ocupa cinco dias; a vaga guardada custou uma fração daquele teto. Já a primeira linha da tabela parecia a mais segura, e trocaria um carro a mais por uma rampa vazia.

Faltava Josué, que não estava na conversa. Mirela ligou para ele: "O defeito existe, e eu errei ao fechar o seu chamado. Até quarta, se sobrar carro, ligue para mim, e não para o atendimento. A empresa paga a próxima travessia". Quem aguenta a falha na rampa precisa de alguém que atenda e de algo a oferecer.

### O que se sabe sobre o "não reproduzido"
Mona Erfani Joorabchi e colegas juntaram 32 mil relatos marcados assim em seis repositórios, um deles de uma empresa. Eram 17% de todos os relatos, em média, e ficavam abertos três meses a mais. Dos que acabaram consertados, os autores examinaram 120: em 66%, o defeito tinha sido, sim, reproduzido [@joorabchi2014]. Lemos o resumo.

Mohammad Masudur Rahman, Foutse Khomh e Marco Castelluccio olharam 576 desses relatos no Firefox e no Eclipse. No Firefox, até 26% falavam de defeito que vai e volta [@rahman2021, p. 6]. Pessoas que programam contaram o que fazem com eles: a prioridade é baixa e, se o defeito some por um período, por exemplo doze semanas, o relato é fechado [@rahman2021, p. 8].

Isso não é preguiça. O mesmo estudo põe entre as causas o relato que não era defeito. Quem mantém um sistema não consegue perseguir todos. O problema é o critério: "não vi de novo" mede a sorte, como a conta mostrou, e não o tamanho do estrago. São projetos de código aberto em sua maioria, e ninguém ali estava na rampa. Essa leitura é da aula.

::: exercicio Responda ao chamado
Uma recepcionista de clínica escreve: "duas pessoas marcaram o mesmo horário de novo". Você rodou o teste 50 vezes e não viu nada. Escreva a resposta, em até cinco frases.
:::
::: solucao
Uma versão: "Obrigada, Lúcia. Rodei 50 vezes e não vi, mas um defeito raro passa por 50 tentativas, então o chamado fica aberto. Me mande o horário e os dois nomes de agendamento, que eu procuro os dois pedidos no registro. Até sexta, o sistema segura a última vaga de cada turno para você liberar à mão. Se acontecer antes, ligue para o plantão, que sou eu nesta semana."

**Correção, de 0 a 5.** Não trata a falta de prova como prova de engano (1). Pede o dado que falta, e só ele (1). Oferece uma contenção para já e diz o que ela custa a quem está no balcão (2: um para cada). Diz quem atende se repetir (1). Prometer "está resolvido" depois de 50 rodadas verdes zera a questão. A versão acima perde um ponto: não reconhece que liberar vaga à mão dá trabalho a Lúcia.
:::

**Um degrau acima.** Uma principal muda a regra do chamado: antes de fechar, estime quantas vezes a situação ocorre em produção e compare com o tamanho do teste. Uma diretora pergunta quem pagou pelo defeito até ali. Eram Josué e as famílias, e o custo não aparecia em painel nenhum. Enquanto a falha só dói em quem não tem como priorizar o conserto, ela continuará com prioridade baixa.

## Experimento para a sua máquina: o detector também depende da sorte
::: experimento Duas gravações sem ordem e um detector de corridas
Copie o programa em C da parte A ideia. Faça uma segunda versão em que `casacos` é um `int` comum, lido e gravado sem função atômica. Compile as duas com o ThreadSanitizer, o detector que vem no Clang e no GCC, e rode cada uma 200 vezes:

`clang -std=c17 -g -O1 -fsanitize=thread -pthread lousa.c -o lousa`

Conte em quantas rodadas aparece `WARNING: ThreadSanitizer: data race`.
:::

No computador em que a aula foi conferida (processador arm64, macOS 27.2.1, Apple Clang 21), a versão atômica teve 0 avisos em 200, como previsto: não há corrida de dados para avisar, embora a lousa termine errada sempre. A versão comum tem corrida de dados em **toda** execução. Mesmo assim, houve aviso em só 34 das 200 rodadas, e em 30 de 200 quando repetimos. Uma terceira versão, com uma pausa de 2 milissegundos antes da segunda gravação, teve aviso em 200 de 200.

É uma medição pequena, em uma máquina, e o seu número será outro. A documentação do detector não promete achar toda corrida. A nossa hipótese, não verificada, é que duas gravações quase simultâneas às vezes atropelam a própria anotação do detector. O que os números sustentam é uma recomendação de método: um teste com detector que passa uma vez é uma amostra, e forçar a ordem melhora a amostra.

# linhas
## "Aconteceu antes" troca o relógio por uma relação
O passo a passo da primeira passada mostrou linhas em sequência. Para raciocinar sobre duas threads é preciso dizer quais linhas estão em sequência e quais estão soltas. Lamport resolveu isso em 1978 para processos que trocam mensagens [@lamport1978, p. 559]. Detectores de corrida usam a mesma ideia com travas no lugar das mensagens [@flanagan2009].

::: definicao Aconteceu antes
Em uma execução, $a \to b$ ("$a$ aconteceu antes de $b$") é a menor relação transitiva tal que:

1. se $a$ e $b$ são da mesma thread e $a$ vem primeiro, então $a \to b$;
2. se $a$ solta uma trava e $b$ é uma tomada posterior da mesma trava, então $a \to b$;
3. se $a$ cria uma thread e $b$ é dessa thread, ou se $a$ é dela e $b$ espera pelo fim dela, então $a \to b$;
4. se $a$ é a chegada de alguém a um encontro e $b$ é a saída de qualquer participante, então $a \to b$.

Se nem $a \to b$ nem $b \to a$, as ações são **concorrentes**.
:::

A relação é uma ordem parcial: ela deixa pares sem ordem, e é nesses pares que mora a corrida de dados. "Concorrente" aqui não quer dizer "no mesmo instante". Quer dizer que nada no programa obriga uma a vir antes da outra.

```svg alt="Linhas do tempo da Iara e do Bento: as duas leem 10, passam pelo encontro, e depois a Iara pega a trava, grava 9 e solta, e só então o Bento pega, grava 9 e solta" legenda="O programa da parte Quebre de propósito, com a ordem que ele garante. As leituras vêm antes do encontro, e o encontro vem antes das gravações. A trava põe uma gravação depois da outra. Todo par em conflito está ordenado, e o resultado está errado."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="100" y="24" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="300" y="24" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><path d="M100 34V318" fill="none" stroke="#3a4a5e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 34V318" fill="none" stroke="#3a4a5e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="58" r="7" fill="#6aaeff"/><text x="86" y="63" text-anchor="end" font-size="15" fill="#e6edf3">lê 10</text><circle cx="300" cy="58" r="7" fill="#6aaeff"/><text x="314" y="63" text-anchor="start" font-size="15" fill="#e6edf3">lê 10</text><rect x="92" y="92" width="216" height="30" rx="8" fill="#2a3646" stroke="#c084fc" stroke-width="2"/><text x="200" y="112" text-anchor="middle" font-size="15" fill="#e6edf3">encontro (Barrier)</text><circle cx="100" cy="152" r="7" fill="#facc15"/><text x="86" y="157" text-anchor="end" font-size="15" fill="#e6edf3">pega</text><circle cx="100" cy="182" r="7" fill="#f472b6"/><text x="86" y="187" text-anchor="end" font-size="15" fill="#e6edf3">grava 9</text><circle cx="100" cy="212" r="7" fill="#facc15"/><text x="86" y="217" text-anchor="end" font-size="15" fill="#e6edf3">solta</text><circle cx="300" cy="242" r="7" fill="#facc15"/><text x="314" y="247" text-anchor="start" font-size="15" fill="#e6edf3">pega</text><circle cx="300" cy="272" r="7" fill="#f472b6"/><text x="314" y="277" text-anchor="start" font-size="15" fill="#e6edf3">grava 9</text><circle cx="300" cy="302" r="7" fill="#facc15"/><text x="314" y="307" text-anchor="start" font-size="15" fill="#e6edf3">solta</text><path d="M109 214L289 239" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M281.5 234.0L289 239L280.4 241.8" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M109 214L289 239"/></circle><text x="196" y="172" text-anchor="middle" font-size="15" fill="#34d399">gravações</text><text x="196" y="192" text-anchor="middle" font-size="15" fill="#34d399">em ordem</text><text x="192" y="272" text-anchor="middle" font-size="15" fill="#fb8b8b">mas o 10</text><text x="192" y="292" text-anchor="middle" font-size="15" fill="#fb8b8b">já era velho</text></svg>
```

A figura explica o que a primeira passada chamou de "proteger metade do caminho". A trava na gravação fez um trabalho real: em C, ela tira a corrida de dados que existia entre as duas gravações. O que ela não faz é renovar o 10 que cada pessoa carrega na memória.

## Uma trava em comum elimina a corrida de dados
::: teorema Disciplina de travas
Se toda thread segura a trava $\ell$ em todo acesso à variável $v$, nenhuma execução tem corrida de dados em $v$.
:::

::: demonstracao
Sejam $a$ e $b$ dois acessos em conflito a $v$, em threads diferentes. Cada um ocorre entre uma tomada e uma soltura de $\ell$: $p_1 \to a \to s_1$ e $p_2 \to b \to s_2$, pela regra 1. A trava só tem uma dona por vez, então as duas seções não se sobrepõem. Uma foi solta antes de a outra ser tomada. Digamos que $s_1$ veio antes de $p_2$. Pela regra 2, $s_1 \to p_2$. Por transitividade, $a \to s_1 \to p_2 \to b$. Logo $a \to b$, e o par está ordenado. O outro caso é simétrico.
:::

Leia o teorema com atenção ao que ele **não** diz. Ele não fala do resultado. Um programa pode seguir a disciplina à risca, com uma seção para ler e outra para gravar, e perder retiradas. Ele também não tem volta: existem programas sem corrida de dados e sem trava em comum, como os que usam um encontro.

## Dois detectores e o que cada um enxerga
O teorema inspirou o **Eraser**, de 1997. Para cada variável, ele guarda o conjunto de travas candidatas e, a cada acesso, retira as que a thread não está segurando. Conjunto vazio vira aviso [@savage1997, p. 396]. A outra família usa a definição: anota em **relógios vetoriais** o que cada thread já "sabe" das outras e avisa quando chega um acesso que não sabe do anterior.

Um relógio vetorial é uma lista com um contador por thread. Ao soltar uma trava, a thread deixa nela uma cópia do seu relógio. Quem pega a trava junta essa cópia ao próprio relógio, ficando com o maior número de cada posição. Assim a regra 2 vira conta de máximo. Um acesso anterior de `Bento`, feito quando o contador dele valia 3, aconteceu antes de agora se o meu relógio tem 3 ou mais na posição do Bento.

O programa abaixo faz as duas análises sobre cinco históricos. É uma versão didática, escrita para a aula. As ferramentas reais observam o programa rodando e tratam muitos outros casos.

```python rodar
from collections import defaultdict


def analisar(traco):
    """Relógios vetoriais ('aconteceu antes') e conjunto de travas, lado a lado."""
    relogio = defaultdict(lambda: defaultdict(int))
    solta, escrita, leitura = {}, {}, defaultdict(dict)
    segura, candidatas = defaultdict(set), {}
    ordem, travas = [], []

    def juntar(t, outro):
        for quem, n in outro.items():
            relogio[t][quem] = max(relogio[t][quem], n)

    for t, acao, alvo in traco:
        relogio[t][t] = relogio[t][t] or 1
        if acao == "pega":
            segura[t].add(alvo)
            juntar(t, solta.get(alvo, {}))
        elif acao == "solta":
            segura[t].discard(alvo)
            solta[alvo] = dict(relogio[t])
            relogio[t][t] += 1
        elif acao == "encontro":
            for outro in alvo:
                relogio[outro][outro] = relogio[outro][outro] or 1
            todos = {q: max(relogio[o][q] for o in alvo) for q in alvo}
            for outro in alvo:
                juntar(outro, todos)
                relogio[outro][outro] += 1
        else:
            antes = dict(escrita.get(alvo, {}))
            if acao == "grava":
                for quem, n in leitura[alvo].items():
                    antes[quem] = max(antes.get(quem, 0), n)
            if any(n > relogio[t][quem] for quem, n in antes.items()):
                ordem.append(f"{acao} de {t} em {alvo}")
            (escrita.setdefault(alvo, {}) if acao == "grava" else leitura[alvo])[t] = relogio[t][t]
            candidatas[alvo] = candidatas.get(alvo, segura[t]) & segura[t]
            if not candidatas[alvo]:
                travas.append(alvo)
    return ordem or "nada", sorted(set(travas)) or "nada"


I, B = "Iara", "Bento"


def secao(t, *acoes):
    return [(t, "pega", "m"), *[(t, *a) for a in acoes], (t, "solta", "m")]


ler, gravar = ("lê", "lousa"), ("grava", "lousa")
tracos = {
    "aula, sem trava": [(I, *ler), (B, *ler), (I, "encontro", (I, B)), (I, *gravar), (B, *gravar)],
    "trava só na gravação": [
        (I, *ler),
        (B, *ler),
        (I, "encontro", (I, B)),
        *secao(I, gravar),
        *secao(B, gravar),
    ],
    "duas travas seguidas": [*secao(I, ler), *secao(B, ler), *secao(I, gravar), *secao(B, gravar)],
    "uma trava em tudo": [*secao(I, ler, gravar), *secao(B, ler, gravar)],
    "sorte na ordem": [(I, "grava", "y"), *secao(I, gravar), *secao(B, gravar), (B, "grava", "y")],
}
for nome, traco in tracos.items():
    ordem, travas = analisar(traco)
    print(f"{nome}\n   ordem: {ordem}\n   travas: {travas}")
```

Cada histórico ensina uma coisa:

1. **Aula, sem trava.** Os dois avisam. Este é o programa da primeira passada escrito como se os acessos fossem comuns, em C.
2. **Trava só na gravação.** A ordem não acusa nada, porque o encontro ordena as leituras. O conjunto de travas acusa, porque a leitura foi feita sem trava. O aviso é falso como corrida de dados e, por acaso, aponta para o defeito verdadeiro.
3. **Duas travas seguidas.** Ninguém avisa, e uma retirada se perdeu. É a condição de corrida pura, invisível para detectores de corrida de dados.
4. **Uma trava em tudo.** Ninguém avisa, e a conta está certa.
5. **Sorte na ordem.** Há uma variável `y` sem proteção nenhuma. Nesta execução, a trava da outra variável ordenou por acaso os dois acessos a `y`, e o detector de ordem se cala. O de travas percebe. O caso é a Figura 2 do artigo do Eraser [@savage1997, p. 395].

Os casos 2 e 5 resumem uma discussão de décadas. A análise de travas generaliza a partir de uma execução e por isso inventa avisos. A análise de ordem só fala do que viu e por isso deixa passar. Flanagan e Freund implementaram as duas no mesmo sistema, com programas Java. O Eraser deu 27 avisos e o FastTrack, 8, todos corridas de dados de fato; em um dos programas o Eraser ainda perdeu duas corridas que o outro achou [@flanagan2009]. O FastTrack também mostrou que a precisão não precisava custar caro. Na maioria dos acessos, um par "contador e thread" substitui o relógio inteiro. O programa ficou em média 8,5 vezes mais lento, contra 89,8 vezes com relógios completos em toda operação [@flanagan2009].

O ThreadSanitizer nasceu no Google como mistura das duas famílias, depois que a equipe testou ferramentas prontas e viu avisos falsos demais em um modo e corridas perdidas demais no outro [@serebryany2009]. A versão atual, integrada ao compilador, custa de 5 a 15 vezes em tempo e de 5 a 10 vezes em memória, segundo a documentação [@clangtsan].

## Por que o relógio vetorial acerta
A frase "se o meu relógio tem 3 ou mais na posição do Bento, aconteceu antes" merece prova. Ela é o que separa um detector preciso de um palpite. As regras são as do programa: cada thread começa com 1 na própria posição; ao soltar uma trava, deixa nela uma cópia do relógio e **depois** soma 1 à própria posição; ao pegar, junta por máximo.

::: teorema Relógio e ordem coincidem
Seja $e$ uma ação da thread $u$ feita quando a posição de $u$ no relógio de $u$ valia $k$. Seja $f$ uma ação posterior da thread $t \ne u$. Então $e \to f$ se, e só se, o relógio de $t$ no momento de $f$ tem ao menos $k$ na posição de $u$.
:::

::: demonstracao
*Ida.* Se $e \to f$, há uma corrente de passos das regras 1 e 2 que sai de $e$ e chega a $f$. Como $t \ne u$, a corrente deixa $u$ por alguma soltura $s$, que vem depois de $e$ em $u$. A cópia deixada por $s$ tem ao menos $k$ na posição de $u$, porque essa posição nunca diminui. Dali em diante, cada tomada junta por máximo e cada soltura copia. A cópia nova deixada em uma trava inclui a anterior, porque quem solta juntou a anterior ao pegar. O valor, então, nunca cai abaixo de $k$ ao longo da corrente. No momento de $f$, o relógio de $t$ tem ao menos $k$.

*Volta.* Só a própria $u$ aumenta a posição de $u$. Qualquer outra thread recebe esse número por uma corrente de solturas e tomadas que começa em uma soltura de $u$. Se $t$ tem ao menos $k$, a corrente começou em uma soltura $s$ de $u$ feita quando a posição valia ao menos $k$. A cópia é tirada antes de somar 1. Logo, a soltura que exporta $k$ encerra o período em que a posição valia $k$, e $e$ pertence a esse período. As que exportam valores maiores vêm ainda mais tarde. Em todos os casos $e$ vem antes de $s$ em $u$, e então $e \to s \to \cdots \to f$.
:::

O FastTrack economiza com uma observação simples de enunciar. Enquanto não houve corrida em `x`, todas as gravações de `x` estão em uma fila só. Se a **última** gravação aconteceu antes de mim, todas as anteriores também, por transitividade. Guardar a última, com o par "contador e thread", dá a mesma resposta que guardar o relógio inteiro. Com leituras o truque falha, porque várias leituras podem ser concorrentes entre si sem nenhum defeito, e nesse caso o algoritmo volta ao relógio completo [@flanagan2009].

Há uma sutileza no que o aviso prova. O primeiro aviso de uma execução aponta uma corrida de dados real. Os seguintes podem ser consequência dele, porque depois de uma corrida o programa pode ter seguido um caminho que não existiria sem ela. Netzer e Miller já alertavam para isso em 1992: interessam sobretudo as partes da execução não afetadas por corridas anteriores [@netzer1992, relatório, p. 9]. Na prática, corrija a primeira da lista e rode de novo.

## O que a memória promete a quem não sincroniza
Até aqui supusemos que uma gravação aparece na hora para todos. Lamport avisou em 1979 que cada processador pode respeitar a ordem do próprio programa e, ainda assim, o conjunto não se comportar como uma ordem única [@lamport1979]. O teste mais conhecido tem duas variáveis, `A` e `B`, que começam em 0. Iara faz `A = 1` e depois olha `B`. Bento faz `B = 1` e depois olha `A`. As duas podem ver 0?

```svg alt="Iara grava A igual a 1 e Bento grava B igual a 1; cada gravação espera em uma fila própria e a memória ainda tem zero nas duas" legenda="Cada processador anota a gravação em uma fila própria e segue adiante. As filas são esvaziadas depois. Quem olha a memória nesse meio tempo ainda vê 0."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="20" y="14" width="160" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100" y="37" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="100" y="60" text-anchor="middle" font-size="15" fill="#a9b7c6">A = 1; olha B</text><rect x="28" y="104" width="144" height="38" rx="8" fill="#2a3646" stroke="#facc15" stroke-width="2"/><text x="100" y="128" text-anchor="middle" font-size="15" fill="#e6edf3">fila: A = 1</text><path d="M100 74L100 101" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M103.9 92.9L100 101L96.1 92.9" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="220" y="14" width="160" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="300" y="37" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><text x="300" y="60" text-anchor="middle" font-size="15" fill="#a9b7c6">B = 1; olha A</text><rect x="228" y="104" width="144" height="38" rx="8" fill="#2a3646" stroke="#facc15" stroke-width="2"/><text x="300" y="128" text-anchor="middle" font-size="15" fill="#e6edf3">fila: B = 1</text><path d="M300 74L300 101" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M303.9 92.9L300 101L296.1 92.9" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="20" y="196" width="360" height="50" rx="8" fill="#1f3b32" stroke="#34d399" stroke-width="2"/><text x="200" y="227" text-anchor="middle" font-size="15" fill="#e6edf3">memória: A = 0, B = 0</text><path d="M60 144V186" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 6"/><path d="M340 144V186" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 6"/><text x="66" y="172" text-anchor="start" font-size="15" fill="#facc15">mais tarde</text><text x="334" y="172" text-anchor="end" font-size="15" fill="#facc15">mais tarde</text><text x="200" y="272" text-anchor="middle" font-size="15" fill="#fb8b8b">as duas olham e veem 0</text></svg>
```

O programa lista todos os resultados possíveis em dois modelos. **SC** é a consistência sequencial. **TSO**, de *total store order*, dá uma fila de gravação a cada processador.

```python rodar
from itertools import permutations


# Cada pessoa levanta a própria placa e depois olha a placa da outra.
def sc():
    """Memória sequencialmente consistente: toda gravação aparece na hora."""
    vistos = set()
    for ordem in set(permutations("IIBB")):
        placa, leu, passo = {"I": 0, "B": 0}, {}, {"I": 0, "B": 0}
        for t in ordem:
            outra = "B" if t == "I" else "I"
            if passo[t] == 0:
                placa[t] = 1
            else:
                leu[t] = placa[outra]
            passo[t] += 1
        vistos.add((leu["I"], leu["B"]))
    return sorted(vistos)


def tso():
    """Cada pessoa tem uma fila de gravação. 'i' e 'b' são o esvaziar da fila."""
    vistos = set()
    for ordem in set(permutations("IIiBBb")):
        placa, fila, leu, passo, vale = {"I": 0, "B": 0}, set(), {}, {"I": 0, "B": 0}, True
        for t in ordem:
            if t.islower():
                vale = vale and t.upper() in fila
                placa[t.upper()] = 1
            elif passo[t] == 0:
                fila.add(t)
                passo[t] = 1
            else:
                leu[t] = placa["B" if t == "I" else "I"]
        if vale:
            vistos.add((leu["I"], leu["B"]))
    return sorted(vistos)


print("SC :", sc())
print("TSO:", tso())
```

O par `(0, 0)` só existe com a fila. Batty e outros resumem o que se sabe dos processadores: em x86, o modelo é o da fila, e esse resultado é permitido; em Power e ARM há mais reordenações possíveis [@batty2015]. Compiladores fazem trocas parecidas. Ao juntar duas leituras iguais em uma só, por exemplo, adiantam a segunda.

Se fosse preciso pensar em filas o tempo todo, ninguém escreveria programa concorrente. A saída foi um contrato. Adve e Hill propuseram em 1990 ver a memória fraca como um acordo entre programa e máquina: quem segue uma regra de sincronização recebe a aparência de consistência sequencial [@adve1990]. A regra que venceu é a ausência de corrida de dados.

::: teorema Contrato DRF-SC
Se nenhuma execução sequencialmente consistente de um programa tem corrida de dados, então todas as execuções permitidas pela linguagem são sequencialmente consistentes. (Vale para programas que usam travas e operações atômicas sequencialmente consistentes. Batty e outros verificaram a prova para C/C++11 em um assistente de provas, para programas sem laços nem recursão [@batty2015].)
:::

O valor prático é enorme. A pessoa procura corridas de dados imaginando um computador simples, uma ação por vez. Se não achar nenhuma, pode esquecer as filas. É por isso que a corrida de dados importa mesmo quando "parece inofensiva": ela rompe o contrato. O que acontece depois disso depende da linguagem.

| Linguagem | O que vale quando há corrida de dados |
|---|---|
| C e C++ | nada é garantido: o programa inteiro perde o significado [@batty2015] |
| Go | leituras de uma palavra devolvem algum valor de fato gravado, e a implementação pode parar o programa ao detectar a corrida [@gomem2022] |
| Java | há uma semântica própria, e ela proíbe otimizações que compiladores fazem [@batty2015] |
| Rust sem `unsafe` | o compilador recusa o programa [@rustonomicon] |
| Python | operações internas documentadas como atômicas não corrompem os objetos [@pythreads] |

### Publicar um dado sem trava
O uso mais comum de acessos atômicos fora de contadores é **publicar**: uma thread prepara um dado e levanta uma marca; a outra espera a marca e usa o dado. O trecho em C a seguir é para leitura e não é executado nesta página.

```c
/* quem prepara */
receita = calcular();
atomic_store_explicit(&pronta, 1, memory_order_release);

/* quem usa */
while (!atomic_load_explicit(&pronta, memory_order_acquire)) { }
usar(receita);
```

`receita` é uma variável comum. O programa não tem corrida de dados porque o par *release* e *acquire* cria uma seta "aconteceu antes": tudo o que veio antes da gravação da marca fica visível para quem leu a marca levantada. Se `pronta` fosse uma variável comum, haveria duas quebras possíveis. O compilador poderia ler a marca uma vez só e girar para sempre [@boehm2011]. E, em processadores Power ou ARM, quem usa poderia ver a marca nova e a receita velha [@batty2015].

Trocar *release* e *acquire* por `memory_order_relaxed` conserta a primeira quebra e deixa a segunda. É o engano que sobra depois que a pessoa aprende que "precisa ser atômico": a marca vira atômica e continua sem ordenar o que está em volta. Na dúvida, use a trava. Ela já traz a ordem embutida, e o contrato DRF-SC dispensa você de pensar nisso.

::: debate Modelos fracos valem o que custam?
O argumento a favor da memória fraca sempre foi o desempenho. Zhang, em tese de doutorado no MIT, construiu um processador e mediu. Nos programas medidos, uma implementação cuidadosa de TSO igualou modelos mais fracos em desempenho, potência e área, e em programas com muita sincronização chegou a ser mais rápida [@zhang2019]. A tese conjectura que o ganho não existe em processadores grandes que executam fora de ordem e deixa em aberto o caso dos pequenos e econômicos.

Do outro lado, Batty e outros registram a posição de quem escreve núcleo de sistema operacional: o Linux usa bastante a ordenação fraca, e a consistência sequencial não corresponde ao modo como essas pessoas pensam [@batty2015]. As duas posições convivem porque falam de coisas diferentes. Zhang mede um projeto de processador com programas portáteis. O pessoal do núcleo escreve para máquinas que já existem.
:::

## No banco, a mesma corrida tem catálogo
Troque "thread" por "transação" e "variável" por "linha da tabela". O defeito da lousa é o fenômeno **P4**, a atualização perdida, no artigo em que Berenson e outros criticaram as definições do padrão SQL [@berenson1995]. Na notação deles, `r1[x]` é a transação 1 lendo `x`, `w` é gravar e `c` é confirmar:

`r1[x=100] r2[x=100] w2[x=120] c2 w1[x=130] c1`

O padrão descrevia os níveis de isolamento por três fenômenos proibidos. O artigo mostrou que proibir os três não garante a serializabilidade e que a atualização perdida é possível no nível *read committed*. Esse nível é o padrão do PostgreSQL [@pgiso].

Isso explica um detalhe do exercício da primeira passada. O `UPDATE ... SET restam = restam - 1 WHERE restam > 0` funciona em *read committed*, e a versão com `SELECT` seguido de `UPDATE` com valor calculado no programa não funciona. Segundo o manual, quando a linha foi alterada por outra transação, o `UPDATE` espera, reavalia o `WHERE` e aplica a conta sobre a versão **nova** [@pgiso]. O valor calculado no programa continua sendo o velho.

Muitos bancos oferecem a **fotografia** (*snapshot isolation*). Cada transação lê o estado confirmado no início dela. Se duas transações concorrentes gravam a mesma linha, a segunda é recusada. Essa regra acaba com a atualização perdida [@fekete2005, p. 496]. Sobra um defeito mais discreto.

::: exemplo Desvio de escrita (*write skew*)
Um posto de saúde exige ao menos uma pessoa de plantão. Iara e Bento estão de plantão e pedem para sair ao mesmo tempo. Cada pedido confere que há duas pessoas e tira **a própria**. Nenhuma linha foi gravada duas vezes, então a regra da fotografia não reclama. O posto fica vazio. O exemplo segue o dos médicos de plantão que Ports e Grittner usam [@ports2012].
:::

O programa roda no DuckDB, banco que documenta seu isolamento como *snapshot* [@duckdbtx]. O gerador avança uma transação de cada vez, para a ordem ser sempre a mesma. No final, a lousa volta para mostrar o que a fotografia impede.

```python rodar
import duckdb


def plantao(banco, nome):
    """Sai do plantão se houver ao menos duas pessoas. Uma função em etapas, para intercalar."""
    banco.execute("BEGIN")
    quantas = banco.execute("SELECT count(*) FROM equipe WHERE de_plantao").fetchone()[0]
    yield f"{nome} vê {quantas} de plantão"
    if quantas >= 2:
        banco.execute("UPDATE equipe SET de_plantao = false WHERE nome = ?", [nome])
    yield f"{nome} pede para sair"
    banco.execute("COMMIT")
    yield f"{nome} confirmou"


banco = duckdb.connect()
banco.execute("CREATE TABLE equipe (nome TEXT, de_plantao BOOLEAN)")
banco.execute("INSERT INTO equipe VALUES ('Iara', true), ('Bento', true)")
iara, bento = plantao(banco.cursor(), "Iara"), plantao(banco.cursor(), "Bento")
for etapa in (iara, bento, iara, bento, iara, bento):
    print(next(etapa))
print("De plantão:", banco.execute("SELECT count(*) FROM equipe WHERE de_plantao").fetchone()[0])

banco.execute("CREATE TABLE lousa (casacos INTEGER)")
banco.execute("INSERT INTO lousa VALUES (10)")
a, b = banco.cursor(), banco.cursor()
for c in (a, b):
    c.execute("BEGIN")
    c.execute("SELECT casacos FROM lousa").fetchone()
a.execute("UPDATE lousa SET casacos = 9")
try:
    b.execute("UPDATE lousa SET casacos = 9")
except duckdb.TransactionException:
    print("Segunda gravação na mesma linha: recusada")
```

Nenhuma transação errou sozinha. Uma depois da outra, em qualquer ordem, a segunda veria 1 e ficaria. O par produz um estado que nenhuma fila produziria. É a definição de violação de serializabilidade.

## Todo erro da fotografia tem duas setas vermelhas seguidas
Para saber se um conjunto de transações é serializável, desenha-se um grafo. Há uma seta $T \to U$ quando $U$ precisa vir depois de $T$ em qualquer fila equivalente. São três casos: $U$ leu o que $T$ gravou (**wr**); $U$ gravou por cima de $T$ (**ww**); ou $T$ leu uma versão que $U$ depois substituiu (**rw**, chamada antidependência). Um ciclo significa que não há fila possível. Este modo de definir isolamento, por grafos, foi desenvolvido na tese de Adya [@adya1999].

::: teorema Sem ciclo, há fila
Suponha que toda transação confirmada leu só versões confirmadas. Existe uma fila com as mesmas leituras e a mesma ordem de versões de cada linha se, e só se, o grafo não tem ciclo.
:::

::: demonstracao
*Com ciclo não há fila.* Cada seta $T \to U$ obriga $T$ a vir antes de $U$ em qualquer fila com essas leituras e versões. Em wr e ww isso é imediato. Em rw, se $U$ viesse antes de $T$, a versão que $T$ leu já teria sido substituída. Um ciclo obrigaria uma transação a vir antes dela mesma.

*Sem ciclo há fila.* Um grafo sem ciclo pode ser posto em fila respeitando todas as setas. Falta ver que cada leitura dá o mesmo valor. Seja $T$ uma transação que leu a versão de $x$ gravada por $U$. A seta wr põe $U$ antes de $T$. Seja $W$ outra transação que gravou $x$. Se a versão de $W$ é anterior à de $U$, setas ww levam de $W$ a $U$, e $W$ fica antes de $U$. Se é posterior, há uma seta rw de $T$ para a versão seguinte à de $U$ e setas ww dali até $W$, e $W$ fica depois de $T$. Nos dois casos, a última gravação de $x$ antes de $T$ na fila é a de $U$. As leituras coincidem, logo cada transação calcula e grava os mesmos valores.
:::

```svg alt="Duas transações, Iara e Bento, ligadas por duas setas em ciclo: cada uma leu a linha que a outra mudou" legenda="O plantão visto como grafo. Iara leu a linha de Bento antes da mudança, então viria antes dele. Bento leu a linha da Iara antes da mudança, então viria antes dela. Não há fila que atenda às duas setas."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><rect x="20" y="66" width="130" height="76" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="94" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="85" y="116" text-anchor="middle" font-size="15" fill="#a9b7c6">lê as duas linhas</text><text x="85" y="134" text-anchor="middle" font-size="15" fill="#a9b7c6">muda a dela</text><rect x="250" y="66" width="130" height="76" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="315" y="94" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><text x="315" y="116" text-anchor="middle" font-size="15" fill="#a9b7c6">lê as duas linhas</text><text x="315" y="134" text-anchor="middle" font-size="15" fill="#a9b7c6">muda a dele</text><path d="M100 62Q200 6 296 58" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M286 48L297 59L282 63" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 146Q200 202 104 150" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M114 160L103 149L118 145" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 62Q200 6 296 58"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 146Q200 202 104 150"/></circle><text x="200" y="24" text-anchor="middle" font-size="15" fill="#fb8b8b">leu o que Bento mudou</text><text x="200" y="196" text-anchor="middle" font-size="15" fill="#fb8b8b">leu o que Iara mudou</text><text x="200" y="100" text-anchor="middle" font-size="15" fill="#e6edf3">cada uma</text><text x="200" y="120" text-anchor="middle" font-size="15" fill="#e6edf3">viria antes</text></svg>
```

::: teorema Estrutura perigosa [@fekete2005, p. 506]
Se uma execução com isolamento por fotografia não é serializável, então o grafo tem um ciclo, e em todo ciclo existem três transações seguidas $T_1 \to T_2 \to T_3$ em que as duas setas são antidependências (rw), $T_1$ é concorrente com $T_2$ e $T_2$ é concorrente com $T_3$. $T_1$ e $T_3$ podem ser a mesma.
:::

::: demonstracao
Escreva $i(T)$ e $f(T)$ para os instantes de início e de confirmação de $T$. Primeiro, dois fatos sobre a fotografia.

*Fato A.* Se $T \to U$, então $i(T) < f(U)$. Em wr, $U$ só vê o que foi confirmado antes de começar, logo $f(T) < i(U)$. Em ww, a regra da fotografia proíbe que concorrentes gravem a mesma linha, logo também $f(T) < i(U)$. Nos dois casos $i(T) < f(T) < i(U) < f(U)$. Em rw, se fosse $f(U) < i(T)$, a fotografia de $T$ já traria a versão de $U$ ou uma mais nova, e $T$ não teria lido a anterior. Logo $i(T) < f(U)$.

*Fato B.* Se $T \to U$ e as duas são concorrentes, a seta é rw. Acabamos de ver que wr e ww exigem que $T$ termine antes de $U$ começar.

Uma execução não serializável tem ciclo no grafo. Tome um ciclo qualquer e chame de $T_3$ a transação dele que confirma **primeiro**. Seja $T_2$ a anterior a $T_3$ no ciclo e $T_1$ a anterior a $T_2$.

$T_2$ e $T_3$ são concorrentes. Se $T_2$ terminasse antes de $T_3$ começar, teria confirmado antes de $T_3$, contra a escolha. Se $T_3$ terminasse antes de $T_2$ começar, teríamos $f(T_3) < i(T_2)$, contra o Fato A.

$T_1$ e $T_2$ são concorrentes. Se $T_2$ terminasse antes de $T_1$ começar, o Fato A seria violado. Se $T_1$ terminasse antes de $T_2$ começar, valeria $f(T_1) < i(T_2) < f(T_3)$, em que a última desigualdade é o Fato A aplicado a $T_2 \to T_3$. Então $T_1$ teria confirmado antes de $T_3$, contra a escolha. (Se $T_1$ é a própria $T_3$, a concorrência já foi provada.)

Pelo Fato B, as duas setas são rw.
:::

O teorema virou produto. O PostgreSQL, desde a versão 9.1, roda o nível *serializable* com fotografias, vigia as antidependências entre transações concorrentes e aborta alguém quando o padrão perigoso pode aparecer. Ports e Grittner mediram menos de 7% de custo em relação à fotografia pura nos testes deles [@ports2012]. O preço é outro: como o banco não confere o ciclo inteiro, ele às vezes aborta uma transação inocente. **O programa precisa saber tentar de novo**, assunto da aula **Tentar de novo sem piorar**.

No Brasil, Almeida, em dissertação de mestrado na Unesp, seguiu outro caminho: um mecanismo que ele chama de *Daemon Snapshot*, que vigia só o que as transações escrevem. No teste feito para provocar o desvio de escrita, o custo foi de cerca de 1,5 ponto percentual a mais de transações abortadas; em uma versão relacional do teste, de até seis pontos [@almeida2014]. São números de um protótipo e de cargas montadas pelo próprio autor. O que interessa é a pergunta de projeto: vigiar leituras custa caro, então quanto dá para garantir vigiando só gravações?

### Seis consertos no banco e o que cada um paga
| Conserto | Fecha a lousa? | Fecha o plantão? | O que cobra |
|---|---|---|---|
| Comando único com condição no `WHERE` | sim | não, se a condição olha outra linha | a regra precisa caber em um comando sobre a própria linha |
| `SELECT ... FOR UPDATE` nas linhas lidas | sim | sim, se travar **todas** as linhas que decidem | espera, risco de impasse, e não trava linha que ainda não existe |
| Número de versão conferido na gravação | sim | não | repetição quando há disputa |
| Restrição no banco (único, `CHECK`) | só impede valor proibido | não, em geral | tratar a recusa no programa |
| Nível serializável | sim | sim | repetir transações abortadas |
| Linha que resume a regra, alterada por todos | sim | sim | todos disputam a mesma linha |

Duas linhas merecem comentário. A restrição não salva a lousa: 9 é um valor permitido. Ela impede o estoque negativo, não a retirada esquecida. E a última linha, que Fekete e outros descrevem como guardar em um dado à parte o valor de que a regra depende [@fekete2005, p. 497], funciona por um motivo curioso. Ela **cria** um conflito de gravação de propósito, para que a regra da fotografia, que só vigia gravações, enxergue o problema. O restante do quadro é raciocínio da aula a partir das definições acima.

::: debate Definir por sintomas ou por grafos
Berenson e outros corrigiram o padrão SQL dando leitura mais ampla aos fenômenos proibidos [@berenson1995]. Adya respondeu que essa leitura vai longe demais: proíbe execuções perfeitamente serializáveis que bancos otimistas e de várias versões produzem, porque no fundo descreve travas com outro nome [@adya1999, p. 28-31]. O próprio artigo de 1995 reconhece que seus fenômenos são uma forma disfarçada de falar de travas. Para comprar ou configurar um banco, a consequência é direta: o **nome** do nível não diz quais corridas ele impede. Warszawski e Bailis esperavam que o *repeatable read* do MySQL 5.5 impedisse a atualização perdida e conseguiram provocá-la mesmo assim [@warszawski2017]. Pergunte pelo desvio de escrita.
:::

## Quando a corrida nem precisa de ordem
Nem toda concorrência pede fila. Somar 1 e somar 1 dá 2 em qualquer ordem. Bailis e outros transformaram essa observação em uma pergunta sobre a **regra** do negócio: se dois ramos válidos sempre se juntam em um estado válido, dá para executar sem coordenação e sem quebrar a regra; se não, nenhuma implementação consegue [@bailis2014]. Eles examinaram o TPC-C, teste clássico de vendas em banco de dados, e concluíram que dez das doze regras dele dispensam coordenação. As duas que restam pedem números de pedido em sequência. O protótipo que explorou isso fez 25 vezes mais pedidos do que o melhor resultado anterior, em 200 servidores [@bailis2014].

O ganho é de protótipo e vale para aquele teste. O método vale para a sua lista de regras. "O e-mail é único" pede coordenação. "O pedido tem um cliente que existe" costuma dispensar, enquanto ninguém apaga clientes. "O estoque não fica negativo" pede, a menos que você divida o estoque em cotas. Um dos exercícios prova os dois últimos passos. A aula **Edição simultânea** mostra estruturas de dados feitas para se juntar sem conflito.

## Provar em vez de testar
Se o número de estados é pequeno, um programa pode visitar **todos**. Isso se chama verificação de modelos (*model checking*). O exemplo tem 2 casacos e explora os três desenhos da aula. A busca em largura garante que o erro mostrado é um dos mais curtos.

```python rodar
from collections import deque


def explorar(passos, pessoas=("Iara", "Bento")):
    """Visita todo estado alcançável. Devolve quantos são e o caminho mais curto até um erro."""
    inicio = (2, "", tuple((0, None) for _ in pessoas))
    veio, fila = {inicio: None}, deque([inicio])
    while fila:
        estado = fila.popleft()
        casacos, trava, locais = estado
        if all(p == len(passos) for p, _ in locais) and casacos != 2 - len(pessoas):
            caminho = []
            while veio[estado]:
                estado, passo = veio[estado]
                caminho.append(passo)
            return len(veio), caminho[::-1]
        for i, (p, visto) in enumerate(locais):
            if p == len(passos):
                continue
            acao, c, t, v = passos[p], casacos, trava, visto
            if acao == "pega":
                if t:
                    continue
                t = pessoas[i]
            elif acao == "solta":
                t = ""
            elif acao == "lê":
                v = c
            else:
                c = v - 1
            novo = (c, t, locais[:i] + ((p + 1, v),) + locais[i + 1 :])
            if novo not in veio:
                veio[novo] = (estado, f"{pessoas[i]} {acao}")
                fila.append(novo)
    return len(veio), None


desenhos = {
    "sem trava": ["lê", "grava"],
    "trava só na gravação": ["lê", "pega", "grava", "solta"],
    "trava em tudo": ["pega", "lê", "grava", "solta"],
}
for nome, passos in desenhos.items():
    estados, erro = explorar(passos)
    print(f"{nome}: {estados} estados;", " > ".join(erro) if erro else "nenhum erro")
print("trava em tudo, 5 pessoas:", *explorar(desenhos["trava em tudo"], tuple("ABCDE")))
```

A ferramenta achou sozinha os dois defeitos, com a ordem exata de cada um, e percorreu todos os estados do terceiro desenho sem achar erro. "Nenhum erro" aqui é prova, com um porém: vale para **este modelo**, com este número de pessoas. Com cinco pessoas são 1.301 estados. Esse crescimento, chamado explosão de estados, é o limite do método.

Para valer com **qualquer** número de pessoas, é preciso um argumento que não liste estados. Ele costuma ser um **invariante**: uma frase verdadeira no início e preservada por todo passo.

::: teorema A trava em tudo está certa para qualquer grupo
Com o desenho "pega, lê, grava, solta", se a lousa começa em $c$ e $n$ pessoas retiram uma vez cada, ela termina em $c-n$.
:::

::: demonstracao
Seja $k$ quantas pessoas já gravaram. O invariante tem duas partes: (1) a lousa vale $c-k$; (2) se alguém já leu e ainda não gravou, essa pessoa segura a trava e o número que ela leu é o que está na lousa agora.

*Início.* $k=0$, a lousa vale $c$ e ninguém leu. As duas partes valem.

*Pegar e soltar* não mexem na lousa nem em $k$. Quem solta já gravou, então a parte 2 continua valendo.

*Ler.* Só lê quem segura a trava. O número lido é o da lousa agora, o que torna a parte 2 verdadeira para essa pessoa. Nenhuma outra pode estar entre ler e gravar, porque ela também precisaria da trava.

*Gravar.* Pela parte 2, o número lido é o atual, que pela parte 1 é $c-k$. A pessoa grava $c-k-1$, e $k$ passa a $k+1$. A parte 1 vale de novo. Ninguém mais estava entre ler e gravar, então a parte 2 também.

No fim, $k=n$ e a lousa vale $c-n$.
:::

Procure onde a prova quebra com a trava só na gravação. A parte 2 deixa de valer: quem leu não segura a trava, e outra pessoa pode mudar a lousa antes. O ponto em que a prova falha é o ponto em que o programa falha. Esse é o uso cotidiano da prova, mesmo sem ferramenta: ao revisar um código com trava, pergunte **qual frase a trava mantém verdadeira** e procure o passo que a desmente.

Em projetos reais, a descrição é escrita em uma linguagem própria. A seguir, o desenho sem trava em TLA+, para leitura. Este trecho não é executado nesta página.

```tla
---- MODULE Lousa ----
EXTENDS Integers, FiniteSets
CONSTANTS Pessoas, Inicio
VARIABLES casacos, visto, etapa

Init == /\ casacos = Inicio
        /\ visto = [p \in Pessoas |-> 0]
        /\ etapa = [p \in Pessoas |-> "ler"]

Ler(p) == /\ etapa[p] = "ler"
          /\ visto' = [visto EXCEPT ![p] = casacos]
          /\ etapa' = [etapa EXCEPT ![p] = "gravar"]
          /\ UNCHANGED casacos

Gravar(p) == /\ etapa[p] = "gravar"
             /\ casacos' = visto[p] - 1
             /\ etapa' = [etapa EXCEPT ![p] = "fim"]
             /\ UNCHANGED visto

Next == \E p \in Pessoas : Ler(p) \/ Gravar(p)

Certo == (\A p \in Pessoas : etapa[p] = "fim")
            => casacos = Inicio - Cardinality(Pessoas)
====
```

A pessoa escreve o que cada passo faz e a propriedade `Certo`. O verificador procura uma execução que a viole. Newcombe e outros relatam o uso de TLA+ em dez sistemas da AWS até 2014. No DynamoDB foram três defeitos, alguns com caminhos de 35 passos até o erro [@newcombe2015]. Trinta e cinco passos na ordem certa é algo que nenhuma repetição de teste encontra por sorte. O relato vem de quem adotou o método e não compara com um grupo que não adotou. Ele também anota um caso em que um defeito passou, porque a propriedade correspondente não foi escrita. A prova só cobre o que você perguntou.

A outra via é provar o **código**. A lógica de separação concorrente trata a memória como algo que se possui: uma thread só pode mexer no que é seu, e a posse passa de mão em mão pelas travas. Brookes demonstrou que todo programa que se consegue provar nessa lógica é livre de corridas, no sentido de um processo mudar um dado enquanto outro o usa [@brookes2007]. A ideia de posse chegou às linguagens. O Rust a confere na compilação, e a tese de Jung trouxe uma prova formal de que a promessa se sustenta mesmo com bibliotecas que usam trechos `unsafe` por dentro [@jung2020]. No Brasil, Santos defendeu em 2025, na PUC-Rio, a tese que revisita os monitores, o mecanismo clássico que junta dados e trava. Ele propõe uma linguagem pequena, com ponteiros e threads, e prova em um assistente de provas que nenhum programa dela tem corrida de dados [@santos2025].

### Como um compilador consegue excluir corridas de dados
A regra que ele aplica é mais forte do que o necessário, e isso é proposital. Corrida exige três ingredientes ao mesmo tempo: o dado é compartilhado, alguém grava e falta ordem. O compilador não consegue provar a ordem em geral. Então proíbe a combinação dos dois primeiros, a menos que o acesso passe por um tipo que garante o terceiro.

No Rust, um dado pode ter várias referências de leitura **ou** uma única de gravação, e nunca as duas ao mesmo tempo. Tipos como a trava embrulham o dado e só entregam a referência de gravação a quem a pegou [@rustonomicon]. Na linguagem de Santos há três tipos de referência: a de só leitura, que pode ser compartilhada; a de gravação, que pertence a uma thread; e a monitorada, que só abre em exclusão mútua [@santos2025, p. 9]. A prova dele segue o mesmo desenho do invariante da lousa: em todo instante, cada endereço tem uma dona, que é uma thread ou uma referência monitorada, e só uma thread por vez está dentro de cada uma [@santos2025, p. 10-11].

O custo aparece nos programas recusados que estariam certos, como os que se ordenam por um encontro sem trava. Para eles existe a saída de emergência: no Rust, a palavra `unsafe`, que transfere a obrigação de provar para quem escreve. A tese de Jung trata justamente do que uma biblioteca com `unsafe` precisa provar para ser considerada segura por fora [@jung2020].

Entre testar e provar há um meio-termo que a pesquisa brasileira explorou. Brito, em dissertação na USP, injetou defeitos em oito programas concorrentes por mensagens e comparou critérios de teste. Segundo o resumo, os critérios se completam, e a combinação serviu para montar uma estratégia incremental com boa relação entre custo e eficácia [@brito2011]. Alves, na UFAM, partiu do outro lado: usou verificação de modelos limitada para obter um caminho até o erro e o reproduziu em uma versão sequencial do programa em C, a fim de apontar as linhas defeituosas [@alves2018]. As duas ideias se encaixam no dia a dia: o teste escolhe onde olhar, e a verificação explica o que foi achado.

Note o que todas essas provas garantem de graça: a ausência de **corrida de dados**. A ausência de condição de corrida continua exigindo que alguém escreva $\Phi$.

# quebre
## Therac-25: uma corrida entre a mão e a máquina
O caso mais estudado é o de um acelerador de radioterapia dos anos 1980. Leveson e Turner reconstruíram os acidentes a partir de documentos públicos [@leveson1993]. Em Tyler, no Texas, a operadora digitava a prescrição, percebia um engano, subia o cursor, corrigia e voltava à linha de comando em menos de 8 segundos. O ajuste dos ímãs levava cerca de 8 segundos. A rotina que os ajustava não percebia edições feitas depois da primeira passagem, e a variável compartilhada que indicava "digitação concluída" dizia só que o cursor **tinha chegado** à linha de comando, e não que ainda estava lá.

Releia a frase com a lousa em mente. Uma parte leu um estado, outra o alterou, e a primeira seguiu com a cópia velha. Quem operava com calma nunca via o defeito. Quem ficou rápido com a prática caía na janela. **O tempo humano também faz parte do escalonador.**

No acidente seguinte, em Yakima, o mecanismo foi outro. Uma variável de 1 byte era somada de 1 a cada passagem de uma rotina e, a cada 256 passagens, voltava a zero. Zero queria dizer "tudo conferido". Se o botão fosse apertado nesse instante, a checagem de posição era pulada [@leveson1993]. O conserto foi gravar um valor fixo diferente de zero em vez de somar.

Os autores também mostram o que a palavra "corrida" não explica. Eles contam avisos vagos aos hospitais, falta de documentação e de plano de teste, confiança demais no programa e a retirada de proteções físicas. O modelo anterior tinha o mesmo defeito de software, e as travas mecânicas seguraram as consequências. Para eles, atribuir um acidente a "erro de software" ajuda quase tão pouco quanto atribuí-lo a "erro humano" [@leveson1993]. Reduzir o caso a "faltou uma trava" seria esse tipo de explicação.

## O que cinco estudos de defeitos reais contam
| Estudo | O que foi examinado | Achado que interessa aqui |
|---|---|---|
| Lu e outros [@lu2008] | 105 defeitos em MySQL, Apache, Mozilla e OpenOffice | 72 dos 74 que não eram impasse são violação de atomicidade ou de ordem |
| Tu e outros [@tu2019] | 171 defeitos em seis projetos Go | trocar memória compartilhada por mensagens não eliminou os defeitos |
| Yu, Song e Zhang [@yu2019] | 18 defeitos em três projetos Rust | restam violações de atomicidade em código seguro |
| Chabbi e Ramanathan [@chabbi2022] | 1.011 corridas de dados corrigidas na Uber, em Go | trava ausente ou parcial recebeu 470 rótulos, o maior grupo |
| Leesatapornwongsa [@leesatapornwongsa2017] | 104 defeitos de concorrência em sistemas distribuídos | a ordem que falha é a de mensagens, quedas e reinícios |

O estudo de Lu é o mais útil para quem testa. Em 101 dos 105 defeitos, forçar uma ordem entre no máximo duas threads já provocava o erro. Em 97 dos 105, cerca de 92%, quatro acessos ou menos na ordem certa eram suficientes. Essa é a base empírica dos métodos que exploram poucas trocas, como o CHESS e o PCT. E 34% dos defeitos que não eram impasse envolviam mais de uma variável, caso em que olhar para cada variável em separado não ajuda.

O estudo tem dezoito anos, cobre quatro programas em C e C++ e parte de relatos escolhidos por palavras-chave como "race" e "lock". Só entram defeitos que alguém notou, relatou com clareza e corrigiu. Os próprios autores pedem que ninguém generalize para todo programa concorrente [@lu2008]. Os outros estudos têm o mesmo filtro. Tu e outros dizem que defeitos nunca reproduzidos podem ter ficado de fora [@tu2019]. No caso da Uber, quem escolheu a amostra foi o detector: condições de corrida sem corrida de dados não aparecem nela. **As porcentagens descrevem os defeitos que se deixam achar.**

Há um ponto em que os estudos divergem de verdade. A cultura do Go recomenda trocar mensagens em vez de compartilhar memória. Tu e outros contaram e encontraram que 58% dos defeitos de bloqueio vinham de mensagens mal usadas. Nos defeitos sem bloqueio, a memória compartilhada causou a grande maioria [@tu2019]. A recomendação, então, acerta para a corrida e cobra em impasses. Como cada projeto usa os dois mecanismos em proporções diferentes, a contagem não diz qual deles é mais seguro por uso.

## A corrida "inofensiva" em C não existe
Durante anos se procurou separar corridas boas das ruins, para reduzir a lista de avisos. Boehm respondeu tipo por tipo e mostrou, para cada corrida "benigna" da literatura, uma transformação razoável do compilador que a torna um erro [@boehm2011].

O caso mais surpreendente é o de duas threads que gravam **o mesmo valor**. Parece impossível dar errado. Suponha `count` valendo 17. Cada thread zera `count` e chama uma função que só soma nele em certos casos, que não ocorrem. Como há uma gravação certa por perto, e a linguagem promete que não há corrida, o compilador pode copiar `count` para um registrador antes do laço e devolvê-lo depois. Na ordem infeliz, uma thread copia 17, a outra zera, e a primeira devolve o 17. As duas mandaram zerar, e o contador termina em 17.

O argumento não é que os compiladores de 2011 faziam isso. O autor diz que não conhecia nenhum que fizesse a transformação só nesse caso. O argumento é que a permissão está no contrato, e o próximo compilador pode usá-la. Ele restringe a tese ao código-fonte: em linguagem de máquina x86, uma corrida tem significado definido, e as próprias travas são feitas com elas [@boehm2011]. É a célula "corrida tolerada" do primeiro desenho.

O Eraser traz um exemplo vivido. No motor de busca AltaVista havia uma corrida proposital para evitar o custo da trava. O código estava certo. Depois do aviso, quem programava o reescreveu mesmo assim, para que o argumento de correção ficasse mais curto [@savage1997, p. 405].

## Lojas virtuais: a transação existia e não cobria a conta
Warszawski e Bailis fizeram o papel do adversário. Eles registraram os comandos SQL de 12 plataformas de comércio eletrônico, procuraram trechos que poderiam se intercalar e atacaram instalações próprias com pedidos simultâneos. Confirmaram 22 falhas: gastar o mesmo vale-presente várias vezes, levar itens sem pagar, corromper o estoque [@warszawski2017]. O artigo lembra que uma corretora de bitcoins fechou em 2014 depois de um ataque desse tipo: milhares de pedidos ao mesmo tempo, com transferências aceitas antes de o saldo ser atualizado.

```svg alt="Vinte e dois quadradinhos, dezessete marcados com um risco e cinco com um ponto, representam as falhas confirmadas" legenda="Cada quadrado é uma falha. As 17 riscadas vinham de transação ausente ou mal colocada e resistiriam ao nível de isolamento mais forte. As 5 com ponto somem no nível serializável."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="20" y="26" text-anchor="start" font-size="15" fill="#e6edf3">22 falhas confirmadas em 12 lojas virtuais</text><rect x="20" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M27 47L40 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M60 47L73 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="86" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M93 47L106 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="119" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M126 47L139 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="152" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M159 47L172 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="185" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M192 47L205 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="218" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M225 47L238 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="251" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M258 47L271 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="284" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M291 47L304 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="317" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M324 47L337 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="350" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M357 47L370 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="20" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M27 80L40 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M60 80L73 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="86" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M93 80L106 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="119" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M126 80L139 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="152" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M159 80L172 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="185" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M192 80L205 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="218" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="231.5" cy="86.5" r="5" fill="#0f1419"/><rect x="251" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="264.5" cy="86.5" r="5" fill="#0f1419"/><rect x="284" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="297.5" cy="86.5" r="5" fill="#0f1419"/><rect x="317" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="330.5" cy="86.5" r="5" fill="#0f1419"/><rect x="350" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="363.5" cy="86.5" r="5" fill="#0f1419"/><rect x="20" y="122" width="20" height="20" rx="4" fill="#fb8b8b"/><path d="M25 127L35 137" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><text x="50" y="138" text-anchor="start" font-size="15" fill="#e6edf3">17: a transação não cobria a conta</text><text x="50" y="158" text-anchor="start" font-size="15" fill="#a9b7c6">nenhum nível de isolamento resolve</text><rect x="20" y="176" width="20" height="20" rx="4" fill="#facc15"/><circle cx="30" cy="186" r="4" fill="#0f1419"/><text x="50" y="192" text-anchor="start" font-size="15" fill="#e6edf3">5: o isolamento padrão era fraco</text><text x="50" y="212" text-anchor="start" font-size="15" fill="#a9b7c6">um nível mais forte resolve</text></svg>
```

A proporção é a lição de arquitetura. Pedir "isolamento serializável" ao banco resolveria 5 casos. Os outros 17 liam em uma transação e gravavam em outra, ou não abriam nenhuma. O banco não tem como proteger uma conta que ninguém lhe contou que é uma só.

O caso do Magento repete, em escala, a parte Quebre de propósito desta aula. O código usava `SELECT ... FOR UPDATE`, que é uma trava de linha. Mas a leitura usada para decidir se havia estoque era feita **fora** da transação [@warszawski2017]. A trava funcionava, e a conta usava um número velho. A mesma falha, com outro nome de ferramenta.

A regra também some da camada certa por escolha de projeto. Bailis e outros estudaram 67 aplicações em Ruby on Rails e viram que validações no código eram mais de 37 vezes mais usadas do que transações. Pela análise deles, até 86,9% desses usos são seguros mesmo sem coordenação. A validação de **valor único** não é. Em um teste de 100 rodadas com 64 pedidos simultâneos para a mesma chave, sem validação sobraram 6.300 duplicatas. Com validação e um processo, nenhuma; com dois processos, 70; no pior ponto, menos de 700. Com um índice único no banco, zero [@bailis2015]. A validação reduziu o dano e não o eliminou. A aula **A regra mora no banco** mostra a restrição que fecha a porta.

Sete anos depois, Tang e outros olharam para as "transações feitas à mão", em que o programa coordena com travas e checagens próprias. Segundo o resumo do artigo, das 91 que examinaram em 8 aplicações, 53 tinham problemas de correção, e 33 foram confirmados por quem mantém o código. O resumo também registra o outro lado: esse estilo pode render mais em cargas disputadas, porque aproveita o conhecimento da aplicação [@tang2022]. A equipe que escolhe esse caminho compra desempenho e assume a obrigação de provar o que o banco provava.

## No núcleo do sistema, a janela vira porta de entrada
Em segurança, a corrida é uma técnica de ataque. O registro CVE-2016-5195, apelidado de *Dirty COW*, descreve uma condição de corrida no núcleo do Linux, das versões 2.x até antes da 4.8.3. Ela permitia que uma pessoa com conta comum gravasse em memória que deveria ser só de leitura e ganhasse privilégios. O registro diz que a falha foi explorada de fato em outubro de 2016 [@cve20165195].

A diferença para a lousa está em quem controla o tempo. No serviço comum, o encontro é azar, e a fórmula da parte Veja rodar estima a frequência. Com um adversário, a chance de cada tentativa pode ser pequena, porque ele tenta quantas vezes quiser. **Ao avaliar risco, troque a pergunta "com que frequência acontece?" por "o que alguém ganha se fizer acontecer?"**

## Entre serviços, a rede é o escalonador
Troque as threads por serviços e a memória por mensagens, e a lousa volta a aparecer: dois serviços leem o mesmo cadastro por uma API, calculam e gravam. Nenhum detector de corrida de dados vê isso, porque não há memória em comum. Leesatapornwongsa, em tese na Universidade de Chicago, reuniu 104 defeitos de sistemas como esses. O resumo os atribui à ordem não determinística de mensagens, quedas e reinícios, e aponta que as combinações possíveis passam do que quem desenvolve consegue antecipar [@leesatapornwongsa2017].

Duas coisas mudam em relação às threads. Uma mensagem pode se perder ou chegar duas vezes, então o conserto precisa aguentar repetição. E a trava local perde o sentido, porque a dona dela pode cair sem soltar. As aulas **Fazer duas vezes e ter um só efeito** e **Trava distribuída** partem daqui. O que se transporta sem mudança é o diagnóstico: ache o par ler e agir, escreva $\Phi$ e coloque a decisão em um lugar que todos compartilham.

## Consertar corrida também dá errado
O que as pessoas fazem depois de achar o defeito? Em Lu e outros, só 20 dos 74 defeitos que não eram impasse foram corrigidos com acréscimo ou mudança de trava. Os demais mudaram a ordem de comandos, acrescentaram uma conferência ou redesenharam os dados, por exemplo parando de compartilhar uma variável que não precisava ser compartilhada. Na Mozilla, 17 dos 57 defeitos tiveram ao menos uma correção defeituosa pelo caminho [@lu2008].

A automação entrou nesse ponto. O Dr.Fix, da Uber, junta análise de programa e um modelo de linguagem para propor correções de corridas em Go. Em 18 meses, produziu correção para 224 de 404 corridas reproduzíveis, e 193 foram aceitas em revisão. O tempo médio até fechar o caso foi de 3 dias, contra 11 nos demais [@behrang2025]. Três cuidados ao ler. A comparação de prazos não sorteou os casos, e os que a ferramenta resolve podem ser os menos difíceis. A autoria é da própria empresa. E "aceita em revisão" mede a opinião de quem revisou. O artigo reconhece que passar nos testes sem novo aviso é condição necessária e não suficiente.

A mesma empresa deixou um relato útil sobre **onde** pôr o detector. Ele não entrou como condição para aceitar mudanças: a mesma corrida aparece em uma rodada e some na outra, e barrar alguém por um aviso que não se repete desgasta a confiança na ferramenta. A equipe passou a rodar os testes com o detector à parte, a juntar avisos repetidos e a abrir uma tarefa para a dona provável do código [@chabbi2022]. Um aviso que não se repete continua sendo prova de corrida de dados. Ele só não serve de catraca.

Junte isso ao que esta aula mostrou: uma correção que cala o detector pode ter transformado uma corrida de dados em uma condição de corrida silenciosa. Foi o que aconteceu ao trocar `int` por `atomic_int`.

::: limite O que um detector em silêncio quer dizer
Tu e outros reproduziram 20 defeitos sem bloqueio e rodaram cada um até 100 vezes com o detector de corridas do Go. Ele achou 10. Uma das razões dadas é que nem todo defeito é corrida de dados [@tu2019]. O FastTrack garante ao menos a primeira corrida de cada variável **na execução observada** [@flanagan2009]. O RacerD, analisador estático do Facebook, foi desenhado para dar poucos avisos falsos, e seus autores reconhecem que dá para fabricar casos que ele perde [@blackshear2018]. Nenhum dos três afirma que o programa está certo.
:::

## Um analisador que erra de propósito
O RacerD merece uma parada, porque inverteu um valor da área. Por décadas, análise estática boa era a que não deixava passar nada. O preço eram avisos falsos, e equipes que param de ler avisos ficam sem proteção. O RacerD examina cada mudança de código em poucos minutos e prefere calar a errar. Em pouco mais de um ano, mais de 2.500 problemas apontados por ele foram corrigidos antes de chegar à produção [@blackshear2018].

Gorogiannis, O'Hearn e Sergey perguntaram depois se havia teoria por trás do bom resultado. Provaram um **teorema de avisos verdadeiros**: sob certas hipóteses, uma versão idealizada do analisador nunca dá aviso falso. As hipóteses importam, entre elas a de que decisões de `if` e de laço são tratadas como sorteio. A versão que obedece ao teorema dá de 10% a 57% menos avisos do que a usada na empresa, e os autores deixam claro que o teorema não vale para o RacerD original [@gorogiannis2019].

Compare com o PCT e com a verificação de modelos e escolha a garantia pelo uso. Em revisão de código, aviso falso custa atenção: prefira a ferramenta que cala. Em um núcleo que decide pagamento ou dose, defeito perdido custa mais: prefira a que prova.

# agora
## Exercícios
::: exercicio Classifique antes de consertar
Para cada caso, diga se há corrida de dados, se há condição de corrida e qual remédio cobre a causa.

1. Duas threads em C somam 1 em um `int` comum, sem trava.
2. Um serviço pergunta ao banco "este e-mail já existe?" e, se a resposta for não, insere a linha. Cada comando roda em sua própria transação.
3. Uma thread cria uma lista, preenche e avisa por um canal que terminou. A outra espera o aviso e lê.
4. Um programa em Python faz `if fila: item = fila.pop()` em várias threads.
:::

::: solucao
1. Corrida de dados, porque os acessos comuns estão sem ordem. Condição de corrida, porque uma soma pode sumir. Remédio: soma atômica ou trava sobre a soma inteira.
2. Sem corrida de dados: os acessos ocorrem dentro do banco, que os sincroniza. Há condição de corrida, porque dois pedidos podem ouvir "não" e inserir. Remédio: índice único, tratando a recusa.
3. Nenhuma das duas. O envio e o recebimento do aviso criam a ordem "aconteceu antes" entre preencher e ler. Trava em comum não existe, e um detector só de travas avisaria à toa.
4. Sem corrupção da lista, segundo a documentação do Python, que cita justamente este formato como não atômico [@pythreads]. Há condição de corrida: a lista pode esvaziar entre a pergunta e a retirada. Remédio: tentar retirar e tratar a exceção, ou usar `queue.Queue`.
:::

::: exercicio Sem trava e sem perder: a versão da linha
Reescreva a retirada para que cada pessoa leia o número **e a versão** da lousa, calcule fora do banco e grave só se a versão ainda for a mesma. Quem perder a vez lê de novo. Force o pior caso com uma `Barrier` na primeira tentativa e mostre quantas tentativas cada uma precisou.
:::

::: solucao
```python rodar
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

dona = sqlite3.connect("lousa.db")
dona.execute("CREATE TABLE lousa (casacos INTEGER, versao INTEGER)")
dona.execute("INSERT INTO lousa VALUES (10, 1)")
dona.commit()
leram = Barrier(2)


def retirar(pessoa):
    con = sqlite3.connect("lousa.db", timeout=5, isolation_level=None)
    tentativas = 0
    while True:
        tentativas += 1
        casacos, versao = con.execute("SELECT casacos, versao FROM lousa").fetchone()
        if tentativas == 1:
            leram.wait(timeout=5)
        mudou = con.execute(
            "UPDATE lousa SET casacos = ?, versao = versao + 1 WHERE versao = ?",
            (casacos - 1, versao),
        ).rowcount
        if mudou:
            con.close()
            return tentativas


with ThreadPoolExecutor(max_workers=2) as equipe:
    print("Tentativas:", sorted(equipe.map(retirar, ["Iara", "Bento"])))
print("Lousa e versão:", *dona.execute("SELECT * FROM lousa").fetchone())
dona.close()
```

Uma das pessoas acerta na primeira e a outra precisa de duas, seja qual for a ordem, e por isso a lista sai ordenada. A lousa termina em 8. A versão existe por um motivo: se a comparação fosse pelo número de casacos, uma retirada seguida de uma devolução traria o número de volta, e a conferência passaria sem perceber as duas mudanças. É o chamado **problema ABA**. A técnica combina com pouca disputa. Com muita gente na mesma linha, as repetições se acumulam, e uma trava ou o `UPDATE` direto fazem menos trabalho.
:::

::: exercicio Quanto a janela precisa encolher?
Um contador recebe 40 pedidos por segundo, e a leitura fica a 25 ms da gravação (números inventados). Use o modelo da parte Veja rodar. (a) Qual a chance de um pedido se atropelar com outro? (b) Que janela deixaria essa chance em 1 em 10 mil? (c) Vale a pena perseguir essa janela?
:::

::: solucao
(a) $2\lambda w = 2 \times 40 \times 0{,}025 = 2$. A chance é $1-e^{-2} \approx 0{,}865$.

(b) Queremos $1-e^{-2\lambda w} = 10^{-4}$. Então $w = -\ln(1-10^{-4})/(2\lambda) \approx 10^{-4}/80 = 1{,}25 \times 10^{-6}$ segundo, ou 1,25 microssegundo.

(c) Não. Uma ida e volta a um banco pela rede costuma levar muito mais do que isso, e, mesmo atingindo a meta, 40 pedidos por segundo dão 3.456.000 por dia e cerca de 346 pedidos atropelados por dia. Encolher a janela muda a frequência. Fechar a janela, com um comando único, muda a possibilidade.
:::

::: exercicio Por que o par (0, 0) é impossível em consistência sequencial
No teste das duas filas, prove sem enumerar que as duas pessoas não podem ver 0 em uma execução sequencialmente consistente. Depois diga por que a prova falha com a fila de gravação.
:::

::: solucao
Suponha que as duas viram 0. Em consistência sequencial há uma ordem única das quatro ações que respeita a ordem de cada pessoa. Escreva $g_A$, $g_B$ para as gravações e $l_A$, $l_B$ para as leituras de `A` e `B`.

Iara viu `B = 0`, logo $l_B$ vem antes de $g_B$. Bento viu `A = 0`, logo $l_A$ vem antes de $g_A$. A ordem de Iara dá $g_A$ antes de $l_B$. A de Bento dá $g_B$ antes de $l_A$. Encadeando: $g_A, l_B, g_B, l_A, g_A$. A ação $g_A$ viria antes dela mesma, o que é absurdo.

Com a fila, a ordem de Iara garante só que ela **anotou** a gravação antes de ler. O instante em que `A = 1` chega à memória pode ser posterior a $l_B$. O passo "$g_A$ antes de $l_B$" deixa de valer, e o ciclo se desfaz.
:::

::: exercicio Uma corrida que o relógio vetorial não vê
Considere o histórico: Iara grava `x`; Iara pega e solta a trava `m`, sem fazer nada dentro; Bento pega e solta `m`, sem fazer nada dentro; Bento grava `x`. (a) O detector de ordem avisa? (b) O programa tem corrida de dados em alguma execução? (c) O que isso ensina sobre "sem aviso"?
:::

::: solucao
(a) Não. A soltura de Iara vem antes da tomada de Bento, e a corrente gravação, soltura, tomada, gravação ordena as duas gravações.

(b) Sim, desde que o que Bento faz não dependa de Iara, como no histórico, em que ele não lê nada dela. Deixe Bento correr primeiro: ele pega e solta `m` e fica prestes a gravar `x`. Iara, que ainda não pegou `m`, também está prestes a gravar `x`. As duas gravações estão prontas ao mesmo tempo, sem ordem entre elas.

(c) O detector respeita a ordem das travas que viu. Esta corrida aparece quando se omite a seção de Iara. O exemplo é a primeira figura de Mathur, Pavlogiannis e Viswanathan, que definem as **corridas que preservam sincronização** e mostram como prevê-las em tempo quase linear no tamanho do histórico [@mathur2021].
:::

::: exercicio Quando dá para retirar sem coordenar?
Duas cópias do serviço ficam sem se falar por um tempo e depois juntam as mudanças somando as diferenças. A regra é "casacos nunca abaixo de zero". Diga que um conjunto de operações é **confluente** com a regra se, partindo de um estado válido, dois ramos válidos sempre se juntam em um estado válido. (a) Doações são confluentes com a regra? (b) Retiradas são? (c) Proponha um jeito de retirar sem coordenar a cada pedido e prove que funciona.
:::

::: solucao
Seja $c \ge 0$ o estado comum, e $d_1$, $d_2$ as mudanças dos dois ramos. A junção é $c + d_1 + d_2$.

(a) Sim. Em doações $d_1, d_2 \ge 0$, e então $c+d_1+d_2 \ge c \ge 0$.

(b) Não. Com $c = 1$, cada ramo retira 1 e fica com 0, que é válido. A junção dá $-1$.

(c) Divida o estoque em cotas: a cópia $i$ recebe $q_i \ge 0$, com $q_1 + q_2 = c$, e só aceita retiradas enquanto o total retirado por ela, $r_i$, cumprir $r_i \le q_i$. A junção vale $c - r_1 - r_2 \ge c - q_1 - q_2 = 0$. A coordenação não sumiu: ela foi para o momento de dividir ou refazer as cotas. O preço é recusar alguém em uma cópia enquanto sobra casaco na outra.

A definição é uma versão reduzida da **confluência de invariantes**. Bailis e outros provaram que ela é necessária e suficiente para executar sem coordenação mantendo a regra, com disponibilidade e convergência [@bailis2014]. Isso responde a uma pergunta de projeto antes de qualquer código: se a regra não é confluente, nenhum truque de implementação dispensa a coordenação.
:::

::: exercicio Nível de qualificação: a anomalia de quem só lê
Em um banco com isolamento por fotografia, `X` é a conta corrente e `Y` a poupança, as duas com 0. $T_1$ deposita 20 em `Y`. $T_2$ saca 10 de `X` e cobra taxa de 1 se a soma vista por ela ficar negativa. $T_3$ só lê as duas para imprimir um extrato. A execução é:

`r2[X=0] r2[Y=0] r1[Y=0] w1[Y=20] c1 r3[X=0] r3[Y=20] c3 w2[X=-11] c2`

(a) Prove que a execução não é serializável. (b) Mostre que, sem $T_3$, ela seria. (c) Aponte a estrutura perigosa do teorema. (d) Qual conserto você escolheria se o extrato puder esperar? E se não puder?
:::

::: solucao
(a) $T_3$ leu `Y = 20`, que $T_1$ gravou: $T_1 \to T_3$ (wr). $T_3$ leu `X = 0`, e $T_2$ depois gravou `X`: $T_3 \to T_2$ (rw). $T_2$ leu `Y = 0`, e $T_1$ depois gravou `Y`: $T_2 \to T_1$ (rw). O ciclo $T_1 \to T_3 \to T_2 \to T_1$ impede qualquer fila. Em termos de negócio: o extrato mostra o depósito sem o saque, então o saque teria visto 20 de saldo e não haveria taxa. Mas a taxa foi cobrada.

(b) Sem $T_3$, resta só $T_2 \to T_1$. A fila $T_2, T_1$ produz os mesmos valores: $T_2$ vê 0 e 0, cobra a taxa, `X` fica em $-11$, e $T_1$ deposita 20.

(c) No ciclo, quem confirma primeiro é $T_1$. A anterior é $T_2$ e a anterior a ela é $T_3$. As setas $T_3 \to T_2$ e $T_2 \to T_1$ são rw e ligam transações concorrentes, como o teorema exige. Aqui a primeira da trinca só lê.

(d) A anomalia existe porque o extrato foi tirado enquanto $T_2$ estava aberta. Se ele puder esperar, uma transação de leitura adiável, que aguarda uma fotografia segura, evita o problema sem abortar ninguém; o PostgreSQL oferece esse modo [@ports2012]. Se não puder, use o nível serializável para as três e trate a repetição, ou faça $T_2$ travar a linha `Y` que ela usa para decidir. A última opção transforma a antidependência $T_2 \to T_1$ em espera e cobra isso de todo depósito.

O exemplo é de Fekete e outros, que registram a surpresa: supunha-se até então que transações só de leitura estavam sempre a salvo nesse isolamento [@fekete2005, p. 497-498].
:::

## Roteiro de pesquisa: quanto a ordem forçada melhora um detector?
O experimento da parte Veja rodar deixou uma pergunta que cabe em um trabalho de disciplina ou em um capítulo curto de mestrado.

- **Pergunta.** Como a chance de um detector dinâmico avisar varia com a distância, no tempo, entre os dois acessos em corrida?
- **Hipótese.** A chance cresce com a distância até um patamar e é baixa quando os acessos quase coincidem.
- **Material.** De 10 a 15 programas curtos em C com uma corrida conhecida: soma, publicação sem trava, inicialização dupla, fila. Versões corrigidas servem de controle, e nelas todo aviso conta como erro.
- **Fatores.** Pausa antes do segundo acesso (0, 10, 100 e 1.000 microssegundos), quantidade de threads (2, 4 e 8) e nível de otimização. Sorteie a ordem das combinações.
- **Medida.** Proporção de rodadas com aviso em 200 rodadas, com intervalo de confiança de Wilson. A primeira medição desta aula, 34 em 200, dá um intervalo de 95% de 12% a 23%. A segunda, 30 em 200, vai de 11% a 21%. Com essa amostra, as duas não se distinguem, e diferenças de poucos pontos não devem virar conclusão.
- **Análise.** Regressão logística com efeito aleatório de programa, porque rodadas do mesmo programa se parecem.
- **Ameaças.** A pausa muda o programa medido. Programas pequenos não representam sistemas. O resultado vale para uma versão do detector e um processador: repita em x86 e ARM.
- **O que mudaria a conclusão.** Se a chance não depender da distância, a hipótese cai, e a explicação deve ser procurada na capacidade do histórico do detector.

Publique os programas, as versões e os dados brutos. Antes de afirmar novidade, faça uma busca sistemática: esta aula não verificou se a medição já existe.

# lembrar
## Qual garantia procurar em cada momento
| Pergunta que você tem | Ferramenta | O que o silêncio dela garante |
|---|---|---|
| Algum acesso ficou sem ordem nesta execução? | detector dinâmico | nada sobre outras execuções |
| Esta mudança criou uma corrida provável? | analisador estático de poucos avisos falsos | que nenhum padrão conhecido apareceu |
| O defeito aparece com poucas trocas de thread? | escalonador controlado | que não aparece até aquele limite, com aquela entrada |
| O **desenho** está certo? | verificação de modelos | que está certo no tamanho explorado e na propriedade escrita |
| Nenhum programa desta linguagem tem corrida de dados? | sistema de tipos com prova | ausência de corrida de dados, e nada sobre a sua regra |
| A regra do negócio resiste a pedidos simultâneos? | restrição no banco, comando único ou nível serializável com repetição | a regra que você escreveu, onde ela foi aplicada |

A última linha é a única que fala do resultado. Todas as outras cuidam dos meios. Por isso a primeira tarefa diante de uma suspeita de corrida é escrever, em uma frase, o que deveria ser verdade no fim.

## Problemas em aberto
::: aberto Dar significado a programas com acessos fracos
Linguagens como C++ oferecem acessos atômicos "relaxados", baratos e quase sem ordem. O modelo oficial permite, no papel, execuções em que um valor surge do nada: duas threads justificam uma à outra. Em 2015, Batty e outros chamaram isso de grande problema em aberto e provaram que nenhuma regra que julgue uma execução por vez o resolve sem restringir compiladores [@batty2015]. Lahav e outros propuseram um modelo corrigido que mantém o contrato DRF-SC e exclui esses casos, ao preço de exigir mais ordem na compilação para algumas arquiteturas [@lahav2017].

Dez anos depois, um texto apresentado ao comitê do C++ descreve o problema como aberto há mais de 20 anos. Os autores sustentam que implementações tradicionais já o evitam sem mudança nenhuma e pedem só uma nota no padrão [@stern2025]. *Como investigar:* formalizar "dependência" de modo que compiladores reais a respeitem e conferir com testes pequenos em várias arquiteturas. *Ameaça:* nenhum caso foi observado em implementações reais, segundo o mesmo texto, então a falta de contraexemplo diz pouco. *O que mudaria a conclusão:* um compilador que produza o valor do nada em código útil.
:::

::: aberto Até onde dá para prever corridas a partir de uma execução
Um detector preditivo recebe um histórico e pergunta se outra ordem das mesmas ações mostraria uma corrida. Atribui-se a Netzer e Miller a prova de que isso é intratável. Mathur, Pavlogiannis e Viswanathan mostraram que o problema de 1992 era outro, com sincronização mais poderosa e execuções mais restritas, e então provaram a dificuldade do problema atual: ele é NP-difícil e nem fixar o número de threads como parâmetro o torna tratável no sentido usual [@mathur2020].

```svg alt="Quatro degraus: aconteceu antes, linear; preserva as travas, quase linear; troca otimista, quadrático; qualquer troca, intratável" legenda="Cada degrau acima acha mais corridas e custa mais, em função do tamanho do histórico. A pesquisa atual procura degraus úteis entre os dois do meio e o topo."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="206" width="372" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="229" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Aconteceu antes</text><text x="26" y="249" text-anchor="start" font-size="15" fill="#a9b7c6">respeita cada trava vista</text><text x="374" y="239" text-anchor="end" font-size="15" fill="#34d399">linear</text><rect x="32" y="144" width="354" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="167" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Preserva as travas</text><text x="44" y="187" text-anchor="start" font-size="15" fill="#a9b7c6">pode omitir seções</text><text x="374" y="177" text-anchor="end" font-size="15" fill="#6aaeff">quase linear</text><rect x="50" y="82" width="336" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62" y="105" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Troca otimista</text><text x="62" y="125" text-anchor="start" font-size="15" fill="#a9b7c6">inverte algumas travas</text><text x="374" y="115" text-anchor="end" font-size="15" fill="#facc15">quadrático</text><rect x="68" y="20" width="318" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="80" y="43" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Qualquer troca</text><text x="80" y="63" text-anchor="start" font-size="15" fill="#a9b7c6">o problema inteiro</text><text x="374" y="53" text-anchor="end" font-size="15" fill="#fb8b8b">intratável</text></svg>
```

O mesmo grupo achou uma fronteira nítida. Prever corridas que preservam a ordem das travas é quase linear, e permitir **uma** inversão já torna o problema NP-completo [@mathur2021]. Em 2024, Shi, Mathur e Pavlogiannis isolaram uma classe de inversões que se resolve em tempo quadrático. O limite inferior correspondente depende de uma conjectura muito aceita sobre complexidade [@shi2024]. *Pergunta aberta:* que outras classes, frequentes em programas reais, ficam do lado tratável? *Dado:* históricos longos de sistemas de verdade. *Ameaça:* os conjuntos de teste da área se repetem de artigo em artigo, e uma ferramenta pode se ajustar a eles.
:::

::: aberto Modelos de linguagem entendem intercalação?
As evidências ainda são poucas e envelhecem depressa. Chen e outros testaram modelos de 2023 em trechos curtos com OpenMP. O melhor, GPT-4, chegou a F1 de 0,757 e a ferramenta tradicional, a 0,762; ao pedir quais variáveis estavam em corrida, os modelos ficaram muito atrás [@chen2023]. Jain e Purandare viram bom desempenho com memória sequencialmente consistente e dificuldade com memórias relaxadas, mesmo em programas pequenos [@jain2025].

Um trabalho de 2026 avaliou 23 modelos gerando programas concorrentes em Java e conferiu as respostas com verificação de modelos. O achado mais instrutivo está nos erros que **passaram**: programas em que cada thread trabalhava em um objeto próprio, sem compartilhar nada. Não havia corrida, e o pedido não tinha sido atendido. Os autores tratam a falta de propriedades específicas de cada tarefa como desafio em aberto [@huang2026]. É a distinção que abriu esta aula: sem $\Phi$, "nenhuma corrida encontrada" pode premiar o programa que não faz o trabalho.

*Como investigar:* tarefas novas, para reduzir a chance de o modelo já tê-las visto; propriedades escritas antes; ordem forçada no lugar de repetição. *O que mudaria a conclusão:* desempenho estável em programas grandes e em memória fraca, com explicação que um verificador aceite.
:::

::: aberto Conferir se o banco entrega o isolamento que promete
Bailis e outros acharam em 2015 um defeito no nível serializável do PostgreSQL enquanto estudavam validações do Rails [@bailis2015]. Bancos novos continuam a falhar: o Elle, de Kingsbury e Alvaro, encontrou anomalias em quatro bancos distribuídos [@kingsbury2020]. O limite teórico é duro. Biswas e Enea provaram que conferir uma execução contra *read committed* ou consistência causal é tratável, e contra o isolamento por fotografia é NP-completo, como já se sabia da serializabilidade [@biswas2019].

O Elle contorna o muro escolhendo operações que deixam rastro, como acrescentar itens a uma lista: a leitura revela a história das versões. *Pergunta aberta:* como conferir a carga **real** de uma empresa, em que ninguém escolheu operações convenientes, sem parar o serviço? *Ameaça:* registros incompletos podem esconder a anomalia ou inventar uma.
:::

::: aberto Descobrir a intenção de quem programou
Lu e outros já apontavam em 2008 que ferramentas olham uma variável por vez, embora um terço dos defeitos envolvesse várias, e que é difícil inferir quais variáveis andam juntas [@lu2008]. O estudo de 2022 sobre transações feitas à mão mostra o mesmo vazio na camada do banco [@tang2022]. A anotação manual resolve onde existe, e quase ninguém anota. *Como investigar:* extrair regras candidatas de restrições do banco, testes e histórico de correções, e medir quantas a equipe confirma. *Ameaça:* a regra mais frequente no código pode ser o próprio defeito repetido.
:::

## O que levar para a próxima revisão de código
Procure o par **ler e depois agir**, em qualquer camada: memória, arquivo, banco, API. Pergunte o que pode mudar no meio e quem garante que não mude. Se a resposta for "é rápido demais para acontecer", você achou uma condição de corrida com data marcada.

Peça a frase $\Phi$ por escrito, prefira o comando único ou a restrição à trava, e a trava à pausa. E desconfie do conserto que só fez o aviso sumir.
