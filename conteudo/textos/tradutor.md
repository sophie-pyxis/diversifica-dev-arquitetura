# ideia
## Traduzir é preservar significado, e o formato é a parte menor
A aula curta converte `R$ 90,00` em 9.000 centavos. Há três camadas nessa frase, e cada uma falha de um jeito.

- **Escrita.** Vírgula ou ponto, data com dia ou mês na frente, XML ou JSON. O erro costuma aparecer na hora: o programa não consegue ler.
- **Estrutura.** Um campo `endereco` de um lado, rua, número e cidade do outro. O erro aparece quando falta um pedaço.
- **Significado.** O preço inclui imposto? O prazo conta dias úteis? O peso está em quilos? Aqui o programa lê, converte e segue. Nada avisa.

Hohpe e Woolf dividem o trabalho de outro modo, em quatro camadas que vão do transporte à estrutura dos dados, para que se troque uma sem mexer nas outras [@hohpewoolf2003, p. 87-90]. É uma boa divisão para montar peças. Ela não dá camada própria ao significado, que aparece dentro das outras: duas áreas dividem o país em regiões diferentes, e nenhum código de uma corresponde ao da outra [@hohpewoolf2003, p. 88]. A divisão desta aula separa pelo modo como o erro se mostra, e por isso põe o significado à parte.

::: definicao Tradutor correto
Seja $\llbracket a \rrbracket_A$ o significado da mensagem $a$ segundo o acordo do formato $A$, e o mesmo para $B$. O tradutor $t: A \to B$ é **correto** se, para toda mensagem $a$ que ele aceita,
$$ \llbracket t(a) \rrbracket_B = \llbracket a \rrbracket_A $$
Ele é **sem perda** se mensagens de significado diferente nunca viram a mesma mensagem.
:::

**A definição tem uma consequência incômoda.** Os dois lados da igualdade falam de acordos que não estão na mensagem. Um teste que só olha o texto de entrada e o de saída não tem como provar que o tradutor está correto. Alguém precisa dizer o que cada campo quer dizer.

## De onde vem a ideia de uma peça no meio
Em 1992, Wiederhold propôs os **mediadores**: módulos entre as aplicações e os bancos, que usam conhecimento sobre os dados para produzir informação. Ao combinar bancos diferentes, dizia ele, a maior preocupação é o desencontro de representação e estrutura; o mediador simplifica, resume, junta e explica [@wiederhold1992]. O tradutor e o agregador desta aula são dois trabalhos que ele punha na mesma peça.

Goh e colegas discordaram do momento em que o conflito deve ser achado. Em vez de alguém listar antes todas as diferenças, cada sistema declara o próprio contexto, como moeda e escala, e um mediador compara as declarações e concilia os conflitos quando a consulta passa [@goh1999]. A diferença prática é grande. No primeiro modo, cada par novo pede análise. No segundo, cada sistema se descreve uma vez, e o custo vai para manter as descrições verdadeiras.

Outra linha automatizou a pergunta anterior: que campo daqui corresponde a que campo de lá? O nome técnico é casamento de esquemas. Mergen, em um mestrado na UFRGS, tratou do caso entre XML e tabelas, e descreve o trabalho manual em esquemas grandes como caro e sujeito a erro [@mergen2005]. Rodrigues, na UFAM, combinou aprendizado ativo com a intervenção de especialistas, chamados só quando necessário, e obteve medida F média de 0,64 [@rodrigues2013]. Essa medida junta acertos e omissões; 1 seria perfeito. O número diz que a máquina ajuda e que alguém confere.

## Agregar é decidir sob informação incompleta
Hohpe descreveu o agregador em 2002 com uma pergunta que ainda manda: o canal garante que a mensagem chega, mas não quando; quanto esperar [@hohpe2002, p. 13-14]? Ele listou quatro respostas: esperar todas; esperar um tempo fixo; ficar com a primeira; ou esperar um tempo e sair antes se aparecer uma resposta boa o bastante.

::: definicao Agregador
Um agregador é definido por três escolhas: a **correlação**, que diz a que grupo pertence uma mensagem; a **completude**, que diz quando o grupo fecha; e a **combinação** $\oplus$, que transforma as partes em um resultado.
:::

As três escolhas são de Hohpe e Woolf [@hohpewoolf2003, p. 270]; a notação é da aula. O livro também soma um quinto fechamento à lista de 2002: um fato do negócio encerra o grupo [@hohpewoolf2003, p. 273]. Se as cotações servem para encher o caminhão das seis, quem fecha é o aviso "caminhão saiu", e não um cronômetro. No dia em que a saída atrasar, o fechamento atrasa junto, sem ninguém mexer no programa.

**Quem estuda fluxos de dados** chegou ao mesmo ponto por outro caminho. Tucker e colegas notaram que dois tipos de operação não servem para um fluxo sem fim: as que guardam estado sem limite, e as que só respondem depois de ler tudo. A saída foi pôr no próprio fluxo marcas que dizem "acabou este pedaço" [@tucker2003]. O artigo do modelo Dataflow, de 2015, foi além e pediu uma mudança de atitude: viver supondo que nunca se saberá se todos os dados chegaram [@akidau2015, p. 1792]. O primeiro princípio de projeto deles é nunca depender de uma noção de completude [@akidau2015, p. 1801]. O agregador da aula, com prazo e lista de quem faltou, é uma versão pequena dessa atitude.

# imagine
## A vaquinha acerta no prazo e esconde a segunda decisão
A história do presente mostra bem de onde vem o prazo: da loja que fecha, e não do primo mais lento. Ela esconde três coisas.

O dinheiro que chega depois precisa de destino. No presente, você devolve ou guarda. Em um sistema, a resposta atrasada chega a um grupo que já fechou, e alguém decidiu, talvez sem perceber, o que acontece com ela.

Os primos são conhecidos. Você sabe quem falta porque escreveu a lista. Quando a pergunta vai para um tópico, em que não se sabe quem escuta, "quem falta?" não tem resposta.

E você lembra da vaquinha mesmo se dormir. O agregador que guarda os grupos só na memória do programa esquece tudo quando reinicia.

# preveja
## A média de cada origem engana sobre o conjunto
Se cada transportadora responde a tempo em 95% das vezes, a intuição diz que o conjunto também está perto disso. Com respostas independentes, a chance de **todas** chegarem é o produto:

$$ \Pr[\text{todas até } t] = \prod_{i=1}^{n} F_i(t) $$

em que $F_i(t)$ é a chance de a origem $i$ responder até o instante $t$. Com três origens a 95%, dá 86%. Com dez, 60%. Com cinquenta, 8%. É a razão de sistemas grandes precisarem de técnicas que tolerem a variação da demora [@dean2013]. A aula [aula:cauda] desenvolve essa conta. Aqui interessa o efeito sobre a regra de fechamento: "esperar todas" é uma regra que piora sozinha a cada parceiro novo.

## Todos supõem que o outro lado cumpriu o combinado
O erro de previsão mais caro desta aula tem relatório oficial. Em setembro de 1999, a sonda Mars Climate Orbiter se perdeu ao chegar a Marte. O programa de solo que calculava o efeito dos propulsores entregava valores em libra-força-segundo. A especificação da interface pedia newton-segundo, e quem modelava a trajetória supôs que ela fora cumprida [@nasa1999, p. 6, 16].

Dois detalhes interessam a quem escreve tradutores. A especificação existia e definia o formato **e** a unidade; ela não foi seguida [@nasa1999, p. 16]. E houve sinais. Havia preocupação com diferenças entre as soluções de navegação durante a primavera e o verão daquele ano, no hemisfério norte, e as diferenças foram comunicadas só de modo informal [@nasa1999, p. 13]. A documentação certa não impede o erro, e um número plausível não dispara alarme.

# rodar
## O prazo tem um valor ótimo, e ele depende do que a espera custa
A aula curta fixou 800 milissegundos. Por que não 400, ou 2.000? Esperar mais traz mais respostas, e cada resposta extra melhora menos o resultado.

Um modelo pequeno mostra a forma. Suponha cinco transportadoras. Cada uma responde em um tempo exponencial de média 400 ms. Os preços são independentes e uniformes entre 80 e 120. O menor de $k$ preços assim tem valor esperado $80 + 40/(k+1)$. O número de respostas até o instante $t$ segue uma binomial. Sem resposta alguma, a compra sai por 120.

```python rodar
from math import comb, exp


def preco_esperado(t, n=5, media=400):
    chegou = 1 - exp(-t / media)
    total = (1 - chegou) ** n * 120
    for k in range(1, n + 1):
        total += comb(n, k) * chegou**k * (1 - chegou) ** (n - k) * (80 + 40 / (k + 1))
    return total


for t in (100, 200, 400, 800, 1600, 3200):
    print(f"{t:>4} ms: preço esperado {preco_esperado(t):.2f}")

for custo in (0.005, 0.02):
    melhor = min(range(50, 4001, 10), key=lambda t: preco_esperado(t) + custo * t)
    print(f"se cada ms custa {custo}: feche aos {melhor} ms")
```

De 100 para 400 ms, o preço esperado cai quase 13. De 800 para 3.200, cai cerca de 1. O prazo ótimo é aquele em que mais um milissegundo de espera economiza no preço o mesmo que custa em desistência. Quando o custo da espera quadruplica, o prazo encolhe.

O modelo é inventado e simplifica muito. As respostas reais não são exponenciais nem independentes: uma lentidão da rede atrasa todas juntas. O que ele ensina é a pergunta certa para levar à reunião. Em vez de "qual é o prazo?", pergunte "quanto perdemos por milissegundo de espera, e quanto ganhamos por resposta a mais?". Os dois números podem ser medidos.

## O prazo de quem está no meio é menor que o de quem está na ponta
A tela espera 800 ms. O agregador não pode usar os 800: ele ainda precisa combinar e responder. Kumar e colegas estudaram esse caso em buscadores e análise de dados, em que agregadores formam uma árvore. Se um agregador perde o prazo, **tudo** que ele juntou é ignorado por quem está acima [@kumar2015, p. 1]. Esperar demais, ali, custa mais que esperar de menos.

Escreva $F_1$ para o tempo de uma origem e $F_2$ para o tempo entre o fechamento e a chegada à tela. Com prazo total $D$ e fechamento em $t$, a fração esperada de respostas aproveitadas é

$$ Q(t) = F_1(t) \cdot F_2(D - t) $$

```python rodar
from math import exp


def aproveitado(t, D=800, origem=100, volta=300):
    return (1 - exp(-t / origem)) * (1 - exp(-(D - t) / volta))


melhor = max(range(801), key=aproveitado)
for nome, t in (("proporcional à média", 200), ("metade", 400), ("ótimo", melhor)):
    print(f"{nome:<21} fecha aos {t} ms: {aproveitado(t):.1%}")
```

A regra que divide o prazo na proporção das médias parece justa e não é a melhor. A metade é pior ainda. O sistema de Kumar e colegas aprende a distribuição dos tempos durante a própria consulta, a partir das primeiras respostas, e ajusta a espera. Eles relatam melhora média de mais de 100% na qualidade da resposta, medida como a fração de saídas incluídas, com distribuições de tempo de três empresas [@kumar2015, p. 1, 4]. O ganho é contra a divisão proporcional, com prazos apertados. Onde sobra tempo, qualquer regra serve.

```svg alt="Linha do tempo de zero a 800 milissegundos. O agregador coleta respostas de zero a 273, fecha e usa o restante para combinar e devolver. Uma resposta que chega aos 500 está dentro do prazo da tela, mas depois do fechamento" legenda="Leia da esquerda para a direita. O fechamento, em amarelo, vem antes do prazo da tela, em vermelho. A resposta dos 500 ms chegou dentro do prazo da tela e mesmo assim não entra: já não haveria tempo de devolvê-la com segurança."
<svg viewBox="0 0 400 210"><rect width="400" height="210" rx="12" fill="#0f1419"/>
<text x="20" y="28" font-size="15" fill="#34d399">coletar</text><text x="152" y="28" font-size="15" fill="#6aaeff">combinar e devolver</text>
<rect x="20" y="38" width="123" height="40" rx="4" fill="#34d399" opacity="0.35"/><rect x="143" y="38" width="237" height="40" rx="4" fill="#6aaeff" opacity="0.25"/>
<path d="M20 100 H380" stroke="#a9b7c6" stroke-width="2"/>
<path d="M143 34 V114" stroke="#facc15" stroke-width="3"/><text x="143" y="134" font-size="15" fill="#facc15" text-anchor="middle">fecha: 273</text>
<path d="M380 34 V114" stroke="#fb8b8b" stroke-width="3"/><text x="384" y="134" font-size="15" fill="#fb8b8b" text-anchor="end">tela: 800</text>
<circle cx="50" cy="100" r="8" fill="#34d399"/><circle cx="92" cy="100" r="8" fill="#34d399"/>
<circle cx="245" cy="100" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="245" y="134" font-size="15" fill="#e6edf3" text-anchor="middle">500</text>
<circle cx="28" cy="166" r="7" fill="#34d399"/><text x="42" y="171" font-size="15" fill="#e6edf3">entra na conta</text>
<circle cx="28" cy="192" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="42" y="197" font-size="15" fill="#e6edf3">atrasada: precisa de destino</text></svg>
```

## Quanta memória os grupos abertos ocupam
Se chegam $\lambda$ grupos por segundo e nenhum fica aberto mais que $T$ segundos, a lei de Little dá o número médio de grupos abertos: no máximo $\lambda T$. Com 200 cotações por segundo e prazo de 0,8 s, são até 160 grupos. Com o mesmo ritmo e prazo de um dia, são mais de 17 milhões. A regra "quando a espera passa de segundos para dias, mude de peça", da aula curta, tem essa conta por trás.

# linhas
## A combinação precisa aguentar ordem trocada e repetição
O programa da aula guarda cotações por origem e escolhe a menor. Funciona em qualquer ordem de chegada. Isso não é sorte: vem de propriedades de $\min$.

::: teorema Ordem de chegada não importa
Seja $\oplus$ uma operação associativa e comutativa. Então o resultado de combinar $x_1, \dots, x_n$, um por vez, é o mesmo para toda ordem de chegada e para todo modo de combinar partes já combinadas.
:::

::: demonstracao
Trocar dois vizinhos não muda o resultado: com $s$ o acumulado antes deles, $(s \oplus x) \oplus y = s \oplus (x \oplus y) = s \oplus (y \oplus x) = (s \oplus y) \oplus x$. O começo da fila, sem acumulado, é a própria comutatividade. Toda ordem se obtém de outra por trocas de vizinhos. O agrupamento não importa pela associatividade.
:::

::: teorema Repetição não importa
Se, além disso, $x \oplus x = x$ para todo $x$, o resultado depende só do **conjunto** de valores: receber um valor duas vezes não muda nada.
:::

::: demonstracao
Pelo teorema anterior, leve a segunda cópia para perto da primeira. As duas viram uma só. Repita até não sobrar cópia.
:::

**Idempotência** é o nome da segunda propriedade. $\min$, $\max$ e união de conjuntos a têm. Soma e contagem não. O agregador quebrado da aula contava mensagens, e contagem não aguenta repetição. O conserto trocou a contagem por uma união de origens, que aguenta. Vale como método: **se a operação não é idempotente, guarde a identidade das partes e aplique a operação só no fim.**

## O que dá para resumir e o que obriga a guardar tudo
Se as partes são muitas, você quer guardar um resumo, e não todas. Nem sempre dá. Gray e colegas separaram as funções de agregação em três classes, em um artigo sobre resumos em bancos de dados [@gray1997, p. 10-11]:

| Classe | O que guardar por grupo | Exemplos |
|---|---|---|
| Distributiva | Um valor, do mesmo tipo do resultado | soma, contagem, mínimo, máximo |
| Algébrica | Um número fixo de valores | média, com soma e contagem; desvio padrão |
| Holística | Sem limite fixo em geral | mediana, valor mais frequente |

A média é a armadilha clássica. A média das médias de dois lotes só acerta quando os lotes têm o mesmo tamanho. Quem guarda soma e contagem acerta sempre. Já a mediana de dois lotes não sai das duas medianas: é preciso voltar aos dados ou aceitar uma aproximação.

```python rodar
from statistics import mean, median

manha, tarde = [10, 10, 10, 10], [50, 90]
print("média das médias:", mean([mean(manha), mean(tarde)]))
print("média certa:", round((sum(manha) + sum(tarde)) / (len(manha) + len(tarde)), 2))
print(
    "mediana das medianas:",
    median([median(manha), median(tarde)]),
    "| mediana certa:",
    median(manha + tarde),
)
```

Antes de aceitar um agregador em vários níveis, pergunte a classe da função. Se ela é holística, o nível de baixo não pode resumir sem perda.

## O que fazer quando o destino pede o que a origem não tem
A transportadora norte não informa o prazo de entrega, e o formato comum tem o campo `prazo_dias`. O que o tradutor põe ali? A teoria da **troca de dados** estudou essa pergunta. Fagin, Kolaitis, Miller e Popa partem de regras do tipo "se há isto na origem, existe aquilo no destino", e observam que elas quase nunca determinam o destino por inteiro: pode haver muitas soluções, ou nenhuma [@fagin2005, p. 90-91].

::: definicao Nulo rotulado e solução universal
Um **nulo rotulado** é um valor que diz "existe algo aqui, e não sei o quê". Uma solução é **universal** quando pode ser transformada em qualquer outra solução trocando os nulos por valores, sem mexer nos valores conhecidos [@fagin2005, p. 98].
:::

A solução universal é a que não afirma nada além do que as regras exigem. Pôr zero em `prazo_dias` também satisfaz a regra "existe um prazo", mas afirma um fato que ninguém informou. No exemplo do artigo, soluções assim são recusadas por conter informação extra [@fagin2005, p. 97].

O ganho aparece na hora de perguntar. Uma resposta é **certa** quando aparece em toda solução possível.

::: teorema Perguntas positivas sobre a solução universal [@fagin2005, p. 94]
Seja $J$ uma solução universal e $q$ uma pergunta feita só com igualdade, junção e união. As respostas certas de $q$ são exatamente as respostas de $q$ em $J$ que não contêm nulo.
:::

::: demonstracao
**Toda resposta sem nulo é certa.** Seja $t$ uma resposta de $q$ em $J$, sem nulos, obtida por um conjunto de linhas. Dada outra solução $J'$, há uma troca de nulos $h$ que leva cada linha de $J$ a uma linha de $J'$. As igualdades usadas por $q$ continuam valendo depois de $h$, porque valores iguais vão para valores iguais. Então $h(t)$ é resposta em $J'$. Como $t$ não tem nulos, $h(t) = t$.

**Toda resposta certa aparece em $J$ sem nulo.** Ela aparece em $J$, porque $J$ é solução. Se contivesse um nulo, bastaria trocar o nome desse nulo para obter outra solução em que ela não aparece, e ela não seria certa.
:::

```sql rodar
create table com_nulo as select * from (values ('norte', null), ('sul', 2), ('leste', 5)) t(origem, prazo_dias);
create table com_zero as select origem, coalesce(prazo_dias, 0) as prazo_dias from com_nulo;

select 'nulo' as escolha, count(*) filter (where prazo_dias <= 3) as entrega_rapida,
       round(avg(prazo_dias), 2) as prazo_medio, count(*) - count(prazo_dias) as nao_informado
from com_nulo
union all
select 'zero', count(*) filter (where prazo_dias <= 3), round(avg(prazo_dias), 2), count(*) - count(prazo_dias)
from com_zero order by escolha;
```

Com zero, a norte virou a entrega mais rápida, e o prazo médio caiu. O tradutor inventou uma vantagem comercial.

O teorema tem limite. Com perguntas de **diferente**, a garantia some, e os autores provam que em certos casos nenhuma consulta comum sobre a solução universal devolve as respostas certas [@fagin2005, p. 95]. Na prática: "quais não entregam em 5 dias?" tem três respostas honestas: sim, não e não sei. O SQL devolve as duas primeiras e omite a terceira em silêncio.

## Ida e volta: as leis e o teste
Um tradutor sem perda permite voltar. Se existe $u$ com $u(t(a)) = a$ para toda $a$, nada se perdeu; e se nada se perde, esse $u$ existe, porque cada saída vem de uma entrada só.

Muitos tradutores úteis perdem de propósito: a tela não mostra o código interno da transportadora. Se alguém corrige o preço na tela, como atualizar o original sem apagar o código? Foster e colegas estudaram esses pares, com o nome de **lentes**. A ida, $\text{ver}(c)$, extrai a visão. A volta, $\text{gravar}(a, c)$, recebe a visão alterada **e** o original [@foster2007, p. 2].

::: definicao Lente bem comportada
$$ \text{gravar}(\text{ver}(c), c) = c \qquad\qquad \text{ver}(\text{gravar}(a, c)) = a $$
A primeira lei diz que gravar sem ter mudado nada não muda nada. A segunda diz que o que foi gravado é o que se vê [@foster2007, p. 3].
:::

::: lema Uma volta que confunde visões está errada
Em uma lente bem comportada, se $a \neq a'$, então $\text{gravar}(a, c) \neq \text{gravar}(a', c')$ para quaisquer originais $c$ e $c'$.
:::

::: demonstracao
Se fossem iguais, $\text{ver}$ aplicado aos dois lados daria, pela segunda lei, $a = a'$.
:::

**O lema dá um teste rápido**, e os autores contam que o usaram muitas vezes para descartar candidatas [@foster2007, p. 8]. Ache duas visões diferentes que gravam o mesmo original, e a lente está quebrada. O programa abaixo confere as duas leis em uma lente correta e em outra que parece correta.

```python rodar
def ver(c):
    return {"origem": c["origem"], "centavos": c["centavos"]}


def gravar(a, c):
    return {**c, **a}


def gravar_ruim(a, c):
    return {"origem": a["origem"], "centavos": a["centavos"], "codigo": None}


original = {"origem": "sul", "centavos": 8700, "codigo": "TX-9"}
mudada = {"origem": "sul", "centavos": 8500}

for nome, volta in (("gravar", gravar), ("gravar_ruim", gravar_ruim)):
    primeira = volta(ver(original), original) == original
    segunda = ver(volta(mudada, original)) == mudada
    print(f"{nome}: sem mudar nada, nada muda: {primeira}; o gravado é o visto: {segunda}")
```

A segunda versão passa na segunda lei e falha na primeira: abrir e salvar sem editar já apaga o código. Muitos defeitos de sincronização são esse.

Há uma terceira lei, opcional: gravar duas vezes equivale a gravar só a última. Os próprios autores a deixam de fora em algumas construções, e dão um exemplo legítimo que a quebra: uma lente que soma 1 ao número de versão a cada mudança [@foster2007, p. 7]. Se o seu destino guarda versão ou histórico, não exija a terceira.

Para tradutores sem perda, o teste não depende de ninguém escrever exemplos à mão. Gere mensagens, traduza, volte e compare.

```python rodar
import random


def para_centavos(texto):
    return int(texto.replace("R$ ", "").replace(".", "").replace(",", ""))


def para_texto(centavos):
    reais, resto = divmod(centavos, 100)
    return f"R$ {reais:,}".replace(",", ".") + f",{resto:02d}"


def procurar_falha(ida, volta, tentativas=5_000):
    r = random.Random(3)
    for _ in range(tentativas):
        original = r.randrange(0, 1_000_000)
        if ida(volta(original)) != original:
            return original
    return None


print("com inteiros:", procurar_falha(para_centavos, para_texto))
truncado = procurar_falha(lambda reais: int(reais * 100), lambda c: c / 100)
print("com ponto flutuante, falha em:", truncado, "->", int(truncado / 100 * 100))
```

A segunda dupla usa número com casas decimais e corta em vez de arredondar. O teste acha um valor que volta um centavo menor. Ninguém escreveria esse caso à mão.

O limite do teste está na definição do começo da aula. Um tradutor que troca quilos por libras nos dois sentidos passa na ida e volta e continua errado. As leis provam que nada se perdeu sem querer. Não provam que o significado foi preservado.

## O formato vai mudar: quem se atualiza primeiro
O acordo de hoje não é o de amanhã. Pense no formato como o conjunto das mensagens que ele aceita. Uma versão nova é **compatível para trás** quando quem lê com a nova entende o que foi escrito com a velha. É compatível **para a frente** quando quem lê com a velha entende o que foi escrito com a nova.

::: teorema Ordem de implantação
Suponha que quem lê com um formato entende exatamente as mensagens do conjunto dele, e que $V$ é o conjunto velho e $N$ o novo. Se $V \subseteq N$, atualizar primeiro **todos os leitores** e depois os escritores nunca produz mensagem ilegível. Se $N \subseteq V$, a ordem segura é a contrária.
:::

::: demonstracao
Caso $V \subseteq N$. Enquanto os leitores são trocados, só se escreve em $V$. Leitores velhos entendem $V$, e novos entendem $N \supseteq V$. Quando os escritores começam a usar $N$, todos os leitores já são novos. O outro caso é igual, com os papéis trocados: escritores passam primeiro a $N \subseteq V$, que os leitores velhos entendem.
:::

Se nenhum contém o outro, não há ordem segura, e é preciso manter os dois formatos por um tempo. A regra vale para troca gradual sem mensagens antigas guardadas. Em um canal que guarda sete dias, os escritores velhos continuam "falando" por sete dias depois de desligados.

Viotti e Kinderkhedia testaram na prática o que cada mudança faz em sete formatos binários. Quatro linhas do resultado, para dois deles [@viotti2022, p. 82-85]:

| Mudança | Avro | Protocol Buffers |
|---|---|---|
| Acrescentar campo opcional no fim | Compatível nos dois sentidos | Compatível nos dois sentidos |
| Acrescentar campo obrigatório | Só para a frente | Não se aplica |
| Trocar um valor por uma lista desse valor | Erro ao ler | Compatível para trás |
| Aumentar o tamanho de um inteiro | Compatível para trás | Compatível para trás |

A linha mais perigosa não cabe na tabela. Trocar o **valor padrão** de um campo foi incompatível em todos os formatos em que se aplicava, e sem erro nenhum: escritor e leitor passam a discordar em silêncio [@viotti2022, p. 83-84]. O Avro explica por quê: o padrão só é usado na leitura, quando o campo falta [@avro, seção Schema Record]. Se o leitor muda o padrão de `imposto_incluso` de falso para verdadeiro, todo o passado muda de significado.

Os autores também acharam mudanças que funcionam por acidente, sem que a documentação prometa. O conselho deles é testar cada mudança antes de implantar [@viotti2022, p. 83]. E no Protocol Buffers o campo é reconhecido pelo **número**: apagar um campo e reusar o número faz mensagens antigas serem lidas com o significado novo. A documentação manda reservar o número apagado [@protobuf, seção Deleting Fields].

Isso acontece com frequência? Um levantamento de 2026 examinou históricos públicos de formatos, incluindo o protocolo do Kafka e o gRPC. De 372 mudanças de arquivo, 184 quebravam a compatibilidade segundo a regra dos autores [@alpay2026, p. 3]. Os conjuntos foram escolhidos por terem muitas quebras, e a regra é uma aproximação declarada. A proporção não vale para a sua empresa. O que ela mostra é que projetos maduros, com gente cuidadosa, também quebram formatos.

## Arredondar cedo sai caro na soma
Traduzir costuma incluir arredondar. Onde pôr o arredondamento?

::: teorema Erro de arredondar antes de somar
Se cada um de $n$ valores é arredondado para o centavo mais próximo antes da soma, o erro do total é de no máximo $n/2$ centavos, e esse limite é atingido. Arredondar só o total erra no máximo meio centavo.
:::

::: demonstracao
Cada arredondamento erra no máximo meio centavo, e o erro da soma é a soma dos erros; pela desigualdade triangular, no máximo $n \cdot \tfrac12$. Se todos os valores terminam em exatamente meio centavo e a regra arredonda para cima, todos erram para o mesmo lado, e o total é $n/2$. No segundo caso há um arredondamento só.
:::

**Com 10.000 itens**, o pior caso é de 50 reais. Na maioria das vezes os erros se compensam em parte, e o total parece bom, o que atrasa a descoberta. A conclusão não é "nunca arredonde cedo". Uma nota fiscal soma itens já arredondados, porque cada linha é um documento. A conclusão é que o ponto de arredondar é uma regra de negócio, e o tradutor precisa conhecê-la.

## O relógio, a queda e a resposta atrasada
O desafio da aula curta terminou com um aviso: o grupo só fecha quando outra mensagem chega. Um agregador que se sustenta trata três eventos, em três situações.

| Evento | Grupo aberto | Grupo fechado | Grupo desconhecido |
|---|---|---|---|
| Chega uma parte | Guarda; fecha se completou | Registra como atrasada | Abre o grupo e marca o prazo |
| O relógio vence | Fecha com o que há e diz o que faltou | Ignora | Ignora |
| O programa reinicia | Recarrega e remarca o prazo | Recarrega a marca de fechado | Nada a fazer |

Quatro consequências costumam faltar no desenho.

- **O prazo é gravado, e não só a duração.** Se o programa guarda "800 ms a partir de agora" e reinicia, o grupo ganha tempo extra a cada queda. Guarde o instante em que vence.
- **A parte só é confirmada depois de guardada.** Confirmar ao canal e cair antes de gravar perde a parte. Gravar e cair antes de confirmar a repete, e a chave por origem absorve.
- **A marca de fechado também tem prazo.** Ela existe para reconhecer atrasadas. Guardá-la para sempre faz a memória crescer; apagá-la cedo faz a atrasada abrir um grupo fantasma, de uma parte só. Escolha um tempo maior que o maior atraso que você já mediu. Guardar só o fato de ter fechado, sem o conteúdo, torna essa folga barata [@hohpewoolf2003, p. 271].
- **O pedido sem resposta nenhuma também precisa vencer.** Na tabela, o grupo nasce com a primeira parte. Se nenhuma chega, não há grupo, não há prazo e ninguém é avisado. Hohpe e Woolf descrevem a variante em que o agregador recebe antes uma cópia do pedido e sabe o que esperar [@hohpewoolf2003, p. 274]. Assim o prazo corre desde o envio. A ligação com o caso de zero respostas é da aula.

# quebre
## A sonda, lida como um defeito de tradutor
Vale voltar ao relatório da NASA com as palavras desta aula. O fator entre libras-força e newtons é 4,45. O programa de navegação subestimou o efeito dos propulsores por esse fator [@nasa1999, p. 16]. Cada erro era pequeno. Somados ao longo de nove meses, deixaram a trajetória cerca de 170 km abaixo do planejado na chegada a Marte [@nasa1999, p. 7]. O agregador, aqui, foi a própria trajetória: uma soma de parcelas na unidade errada.

A comissão separou **causa raiz** de **causas contribuintes**. A raiz foi não usar unidades métricas no código. Entre as oito contribuintes estão comunicação inadequada entre as partes do projeto, equipe de navegação pouco familiarizada com a sonda, treinamento insuficiente e um processo de verificação que não tratou bem do programa de solo [@nasa1999, p. 7]. O relatório acrescenta que enganos acontecem em projetos, e que o esperado é que os processos os peguem antes.

A leitura para quem desenha: um tradutor testado não teria sido suficiente, mas um **tipo** com unidade teria ajudado. Compare três contratos:

1. `impulso: 12.5` obriga a ler a documentação.
2. `impulso_newton_segundo: 12.5` põe a unidade onde todo mundo passa.
3. `{"valor": "12.5", "unidade": "N.s"}` permite que o tradutor recuse o que não conhece.

O terceiro custa mais bytes e uma verificação por mensagem. Em valores que se somam por meses, é barato.

## Tolerar entrada estranha cobra depois
Há um conselho antigo: seja rigoroso ao enviar e tolerante ao receber. A RFC 9413, do conselho de arquitetura da internet, revê esse conselho e descreve o que ele faz com o tempo. Se as implementações aceitam o que está fora da norma, as novas têm forte incentivo para aceitar também, e o defeito vira norma de fato [@rfc9413, seção 4.2]. O texto reconhece que tolerar pode ser necessário por um tempo, sobretudo quando não há como consertar o outro lado.

Aplicado ao tradutor: o `totem` que manda `9` sem unidade tem três destinos possíveis. Adivinhar ajuda hoje e cria um acordo que ninguém escreveu. Recusar protege e transfere o problema para quem envia. Separar e avisar é o meio. A escolha depende de quem pode consertar a origem, e em quanto tempo.

::: debate Leitor tolerante ou contrato rígido?
Quem defende o leitor tolerante quer que um campo novo não quebre os consumidores. Quem defende o contrato rígido quer que um campo errado não passe. Os dois falam de coisas diferentes. **Ignorar um campo desconhecido** é tolerância que preserva o significado do que você usa. **Preencher um campo ausente com zero** é tolerância que inventa significado. A primeira costuma ser boa regra. A segunda é a sonda de novo, em escala pequena. A distinção é da aula; a RFC trata de protocolos em geral.
:::

## A resposta que falta não falta ao acaso
"Mostro o melhor preço entre os que chegaram" parece neutro. Só é neutro se demora e preço não têm relação. Se as transportadoras mais baratas também respondem mais devagar, talvez por terem sistemas mais simples, o prazo escolhe sempre as caras.

```sql rodar
create table cotacao as select * from (values
  ('norte', 120, 90), ('sul', 430, 87), ('oeste', 300, 92), ('leste', 950, 79), ('serra', 1100, 81)) t(origem, ms, preco);

select prazo, count(preco) as respostas, min(preco) as melhor, round(avg(preco), 2) as media
from (values (500), (800), (2000)) p(prazo)
left join cotacao on ms <= prazo
group by prazo order by prazo;
```

Com os dados inventados, subir o prazo de 500 para 800 não muda nada. Subir para 2.000 baixa o melhor preço em 8. Quem mede só a fração de respostas recebidas não vê isso. Registre também o preço das atrasadas, mesmo sem usá-las na tela: é o único modo de saber quanto o prazo está custando. É também um bom destino para a resposta que chegou tarde.

O mesmo cuidado vale para relatórios. Uma média calculada sobre quem respondeu descreve quem respondeu. Escreva o número de ausentes ao lado, como fez a linha impressa no programa da aula.

## O acordo que ninguém escreveu
Lercher e colegas entrevistaram 17 pessoas, em 11 empresas, sobre a evolução de interfaces entre microsserviços. Treze usavam eventos. Só três documentavam a comunicação por eventos de modo explícito, e uma usava uma especificação feita para isso [@lercher2023, p. 5-6]. A explicação dos autores é que os eventos circulam entre serviços internos, com responsáveis conhecidos.

O tradutor é quem paga por essa economia. Sem documento, o significado de cada campo é descoberto lendo exemplos, e exemplo não mostra o que é proibido. O conjunto é pequeno e formado por contatos dos pesquisadores, o que limita a generalização. Serve como pergunta para a sua próxima revisão: onde está escrito o que `prazo` quer dizer?

## Antes do programa, o tradutor era Edinalva
Entre dois sistemas que não se entendem quase sempre existe uma pessoa, e ela traduz mais do que campos. A cena é composta e fictícia, com números inventados.

Uma cooperativa de 38 sítios vende fruta a uma rede de restaurantes. O sistema de compras da rede pede quilos. Os produtores mandam áudio: "hoje tem trinta caixas de caqui". Edinalva ouve, converte, digita e liga quando algo está estranho. Leva três horas por dia, 66 por mês.

A cooperativa contrata um programa que transcreve o áudio e converte caixa em quilo. Na primeira semana, ele usa 22 quilos por caixa, que é o peso da caixa de **manga**. A de caqui tem 18. Trinta caixas viram 660 quilos na nota, e chegam 540. Murilo, comprador da rede, escreve que a cooperativa entrega menos do que cobra. Seu Anselmo, dono do sítio, diz que nunca foi chamado de ladrão.

### O que estava no trabalho dela e não estava no pedido
| O que Edinalva fazia | O programa faz? |
|---|---|
| Converter caixa em quilo | Sim, se souber a fruta |
| Perceber que "caixa" mudou de sentido | Não: usa o último valor |
| Perguntar quando o número é estranho | Não: grava |
| Dizer ao produtor que o preço caiu, de um jeito que dê para ouvir | Não |
| Aguentar a irritação dos dois lados | Não, e a irritação continua existindo |

As duas primeiras linhas são de tradutor no sentido desta aula. As outras são de relação, e ninguém as tinha escrito, nem ela.

Suzanne Pawlowski e Daniel Robey entrevistaram 23 pessoas, entre profissionais de tecnologia e usuários, em uma grande empresa. O papel de quem fica entre as áreas aparece em quatro práticas: conseguir permissão para atravessar a fronteira, questionar o que cada lado supõe, traduzir e interpretar, e **abrir mão da posse** do que sabe [@pawlowski2004]. Natalia Levina e Emmanuelle Vaast, com dois estudos de campo, acrescentam uma condição: é preciso que se construa uma prática comum, em que cada lado muda um pouco o próprio jeito para acomodar o outro [@levina2005]. Lemos os resumos dos dois. Eles descrevem o papel, e não medem quanto vale nem quanto cansa.

### A pessoa também perde informação
É tentador concluir que Edinalva era o tradutor perfeito. Não era. Em março, Murilo escreveu: "se falhar de novo, trocamos de fornecedor". Ela disse aos produtores: "eles estão precisando muito, vamos caprichar". Quis proteger as pessoas, e protegeu. Também tirou delas um aviso que mudaria a decisão de colher ou não debaixo de chuva. Pela definição do começo da aula, foi uma tradução **com perda**, e quem perdeu não ficou sabendo.

Ela tinha motivo. Quem leva a má notícia recebe a primeira raiva, dos dois lados, todo dia, sem cargo que a proteja. Suavizar era o único desconto que podia dar a si mesma.

### O que fazer com a parte que não se converte
Dona Odete, que preside a cooperativa, tem três caminhos.

- **Corrigir a tabela de pesos e seguir sem Edinalva.** Custa menos. O próximo sentido novo de "caixa" será descoberto por uma acusação.
- **Voltar ao que era.** Funciona, enquanto Edinalva não adoece nem tira férias.
- **Dividir.** O programa converte o que tem uma leitura só: fruta conhecida, peso dentro da faixa. O resto vai para ela, com o áudio original. E o trabalho ganha nome, horário e o direito de levar a mensagem inteira.

O terceiro é o recomendado, e tem um preço que quase ninguém menciona. Os casos fáceis eram o descanso do dia. Com o programa, sobram a Edinalva só os difíceis, e três horas variadas podem virar uma hora e meia de conflito seguido. Por isso o combinado inclui revezar com outra pessoa, uma ligação semanal direta entre Murilo e dois produtores, e rever tudo em 60 dias com ela na mesa. A ligação direta diminui a importância dela. Foi ela quem sugeriu.

::: exercicio Traduza sem perder e sem ferir
Passe para os produtores a mensagem de Murilo: "Terceira entrega abaixo do peso. Isso é falta de respeito. Se acontecer de novo, trocamos de fornecedor." Até cinco frases.
:::
::: solucao
Uma versão: "O comprador contou três entregas abaixo do peso da nota e está irritado. Ele disse que, se houver outra, troca de fornecedor; levem isso a sério. Já sei que em uma delas o erro foi da nossa conversão, que usou o peso da caixa de manga para o caqui, e vou dizer isso a ele hoje. Das outras duas eu não sei a causa. Quem entregou nos dias 4 e 9 pode me dizer quantas caixas eram e de que fruta?"

**Correção, de 0 a 5.** A consequência chega inteira, com as mesmas condições (2). A irritação é informada, e o insulto não é repassado como se fosse seu (1). O que é da própria casa aparece como tal (1). Separa o que se sabe do que falta saber, e pergunta (1). Perde dois pontos quem escreve "ele pediu mais atenção": ficou educado, e ficou falso.
:::

**Um degrau acima.** Uma principal desconfia de toda integração descrita como "a gente só digita no outro sistema" e passa uma manhã sentada ao lado de quem digita. Uma diretora encontra, na folha de pagamento, "auxiliar administrativa". Por seis anos, o cargo escondeu de quem decidia que o contrato mais importante da casa dependia de uma pessoa, e foi com esse nome errado que se calculou a economia do programa.

## O tradutor escrito por um modelo de linguagem
É tentador pedir a um modelo de linguagem que descubra as correspondências entre dois formatos. Parciak e colegas testaram isso em 2024 com nove conjuntos da área de saúde, que somam 49 correspondências verdadeiras, só com nomes e descrições dos campos.

O melhor arranjo mostrava ao modelo mais novo todos os campos de origem para cada campo de destino. A medida F média foi de 0,58, contra 0,34 de uma comparação de letras. Ele achava 80% das correspondências, e quase metade das que propunha estava errada: precisão média de 0,53 [@parciak2024, p. 6]. Mostrar um par por vez deu resultado pior que comparar letras, por falta de contexto. Mostrar tudo de uma vez deixou o modelo sem opinião na maioria dos pares [@parciak2024, p. 6-7].

Leia isso como um colega rápido que acerta metade do que afirma. Ele encurta a busca e não dispensa a conferência. Os modelos testados são de 2024, e os de hoje devem ir melhor; a parte que não muda é a terceira camada. `price` e `preco` casam pelo nome. Se um inclui imposto e o outro não, o nome não conta. Exija que cada par proposto venha com unidade e exemplo, e rode a ida e volta. A pessoa que conhece o negócio assina.

# agora
## Do formato à decisão
::: exercicio Três camadas
Diga em que camada está cada problema: (a) a data `03/04/2026` é 3 de abril para uma origem e 4 de março para outra; (b) uma origem manda o nome completo, e o destino quer nome e sobrenome; (c) o arquivo veio com aspas faltando.
:::
::: solucao
(a) Significado. O texto é lido sem erro nos dois acordos, e por isso é o mais perigoso. Quando o dia é maior que 12, a leitura errada falha e denuncia o problema; nos outros dias, passa. (b) Estrutura. Separar um nome em dois é uma suposição sobre nomes que não vale para muita gente; prefira pedir os campos à origem. (c) Escrita. O leitor falha na hora.
:::

::: exercicio Qual regra de fechamento?
Escolha entre esperar todas, prazo fixo, primeira resposta e parar antes se for boa: (a) três cópias do mesmo catálogo respondem à mesma busca; (b) dois laudos médicos obrigatórios; (c) cotações, em que qualquer preço abaixo de 80 já serve.
:::
::: solucao
(a) Primeira resposta: todas dizem o mesmo, e a mais rápida ganha. (b) Todas, com prazo que **cancela ou avisa**, e nunca fecha com um laudo. (c) Prazo com saída antecipada: feche na primeira abaixo de 80 ou no prazo. São as estratégias que Hohpe listou, e cada uma responde a uma pergunta sobre o negócio, e não sobre a rede [@hohpe2002, p. 14].
:::

::: exercicio Esperar por quantas?
Dez origens respondem até o prazo com chance 0,95 cada, de modo independente. Qual a chance de chegarem as dez? E ao menos nove? O que isso sugere?
:::
::: solucao
As dez: $0{,}95^{10} \approx 0{,}599$. Exatamente nove: $10 \cdot 0{,}95^9 \cdot 0{,}05 \approx 0{,}315$. Ao menos nove: cerca de 0,914. Abrir mão de uma resposta leva o sucesso de 60% para 91%. Se o seu caso aceita "nove de dez", escreva essa regra no contrato e diga quem faltou. Se as origens ficam lentas juntas, a independência não vale, e o ganho será menor.
:::

::: exercicio Quem primeiro?
Hoje o campo `status` aceita `pago` e `pendente`. O time quer acrescentar `estornado`. (a) Quem deve ser atualizado primeiro? (b) E para remover `pendente`? (c) O canal guarda mensagens por 7 dias. O que muda?
:::
::: solucao
(a) O conjunto novo contém o velho. Leitores primeiro; quando todos entenderem `estornado`, os escritores podem usá-lo. (b) O conjunto novo está contido no velho. Escritores primeiro: eles param de enviar `pendente`, e depois os leitores podem deixar de tratá-lo. (c) No caso (b), depois do último `pendente` escrito, espere 7 dias antes de tirar o tratamento dos leitores, e some o tempo do maior reprocessamento que você permite. A retenção é um escritor velho que ninguém consegue desligar.
:::

::: exercicio Que lei quebrou?
Uma tela mostra nome e telefone de um cadastro que também tem `criado_em`. Ao salvar, o sistema grava nome, telefone e `criado_em` com a data de hoje. Que lei falha? E se a tela mostrasse o telefone sem o código do país, e a gravação o descartasse?
:::
::: solucao
Nos dois casos falha a primeira lei: abrir e salvar sem editar muda o original, na data em um caso e no código do país no outro. A segunda lei continua valendo, e por isso o teste de "salvei e apareceu certo" não acha o defeito. O conserto é a volta receber o original e preservar o que a visão não mostra. Um campo `alterado_em` seria diferente: mudar a cada gravação é a intenção, e você decide se a gravação sem mudança conta como alteração.
:::

::: exercicio Média em dois níveis
Três lojas mandam ao agregador regional a média diária de vendas e nada mais. O regional manda a média das três à matriz. O que a matriz pode afirmar? O que mudar?
:::
::: solucao
A matriz conhece a média das médias, e ela só é a média por venda se as três tiveram o mesmo número de vendas. Não dá para corrigir depois, porque o número de vendas não foi enviado. A média é algébrica: mande soma e contagem em todos os níveis e divida no fim. Se a matriz quiser a mediana, que é holística, os níveis de baixo precisam mandar os valores ou um resumo aproximado, com erro declarado.
:::

::: exercicio O prazo ótimo
Este caberia em uma prova de qualificação. Um agregador fecha em $t$; as origens respondem em tempo exponencial de média $a$, e a volta à tela leva um tempo exponencial de média $b$, com prazo total $D$. (a) Mostre que o $t$ ótimo de $Q(t) = (1 - e^{-t/a})(1 - e^{-(D-t)/b})$ satisfaz
$$ \frac{1}{a\,(e^{t/a} - 1)} = \frac{1}{b\,(e^{(D-t)/b} - 1)} $$
(b) Mostre que a solução é única. (c) Prove que, se $a = b$, o ótimo é $D/2$.
:::
::: solucao
**(a)** No interior, $Q > 0$, e maximizar $Q$ equivale a maximizar $\ln Q$. A derivada do primeiro termo é $\dfrac{e^{-t/a}/a}{1 - e^{-t/a}} = \dfrac{1}{a(e^{t/a}-1)}$. A do segundo é $-\dfrac{1}{b(e^{(D-t)/b}-1)}$. A soma igual a zero dá a condição.

**(b)** O lado esquerdo decresce em $t$, vai a infinito quando $t \to 0$ e é finito em $t = D$. O direito cresce em $t$, é finito em $t = 0$ e vai a infinito quando $t \to D$. A diferença é contínua, estritamente decrescente e troca de sinal. Há exatamente um zero. Como $Q$ vale zero nas pontas e é positiva dentro, ele é o máximo.

**(c)** Com $a = b$, $t = D/2$ torna os dois lados iguais. Pela unicidade, é o ótimo.

Com $a = 100$, $b = 300$ e $D = 800$, a condição dá cerca de 273 ms, o valor que o programa achou por força bruta.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** No seu sistema, ou em um simulado, quanto custa o prazo atual?

**Dado.** Para cada grupo, guarde por duas semanas o instante e o conteúdo de **todas** as respostas, inclusive as atrasadas. **Método.** Recalcule o resultado que cada prazo de 100 a 3.000 ms teria dado e trace duas curvas: qualidade do resultado e chance de completar. **Medida.** O ponto em que mais 100 ms melhoram o resultado menos que um limite escolhido antes de olhar os dados. **Ameaça.** O prazo atual pode ter moldado o comportamento das origens, que talvez cancelem o trabalho ao perceber que ninguém espera. **Cuidado.** Respostas guardadas contêm dados de clientes; combine retenção e acesso antes de começar.

# lembrar
## Quatro perguntas que cabem em uma revisão
1. O que cada campo quer dizer, e onde isso está escrito?
2. A combinação aguenta ordem trocada e repetição? Se não, onde está a identidade das partes?
3. De onde vem o prazo, e quanto custa cada milissegundo dele?
4. O que acontece com a parte que chega depois?

A última é a que mais fica sem resposta. O modelo Dataflow dá nome às três saídas para resultados que mudam depois de publicados [@akidau2015, p. 1797-1798]. **Descartar**: cada publicação traz só o que chegou desde a anterior. **Acumular**: cada publicação traz o total até agora e substitui a anterior. **Acumular e retratar**: antes do total novo, vai uma mensagem que cancela o velho.

O defeito aparece quando quem recebe supõe outro modo.

```python rodar
lotes = [[90, 87], [79]]

descartar = [sum(lote) for lote in lotes]
acumular, total = [], 0
for lote in lotes:
    total += sum(lote)
    acumular.append(total)
retratar = [acumular[0], -acumular[0], acumular[1]]

for nome, saida in (("descartar", descartar), ("acumular", acumular), ("retratar", retratar)):
    print(
        f"{nome:<10} publica {saida}: quem soma obtém {sum(saida)}, quem guarda o último obtém {saida[-1]}"
    )
```

O valor certo é 256. Quem **soma** acerta com descartar e com retratar, e erra com acumular. Quem **guarda o último** acerta com acumular e com retratar, e erra com descartar. O modo faz parte do contrato, tanto quanto a unidade. Os autores contam que equipes de cobrança tiveram problemas justamente por falta de um modo organizado de corrigir resultados já enviados [@akidau2015, p. 1802]. E se o primeiro resultado já virou uma compra, nenhum modo resolve: só resta avisar alguém.

## Completude: declarada, estimada ou desistida
Uma origem pode **declarar** que acabou, como nas marcas de Tucker e colegas [@tucker2003]. O sistema pode **estimar** que acabou: é o papel da marca d'água, um instante $w$ que promete que tudo o que aconteceu até $w$ já chegou. Akidau e colegas separam a marca perfeita, que cumpre a promessa, da heurística, que costuma cumprir [@akidau2021, p. 3136]. A estimativa erra para os dois lados: rápida demais, deixa atrasados para trás; lenta demais, uma única mensagem demorada segura todo o resultado [@akidau2015, p. 1797]. Ou alguém **desiste** de esperar, que é o prazo.

A completude serve a dois fins que se confundem: saber que já dá para responder, e saber que já dá para **esquecer** [@akidau2021, p. 3136-3137]. O segundo é o prazo da marca de fechado, na tabela de eventos desta aula.

```svg alt="Três cartões. Declarada: a origem diz que acabou; risco, ela cair antes de dizer. Estimada: o sistema calcula que acabou; risco, errar a estimativa. Desistida: o relógio decide; risco, perder o que ainda viria" legenda="Leia cada linha como quem decide e o que pode dar errado. Um agregador sério costuma combinar a primeira com a terceira."
<svg viewBox="0 0 400 250"><rect width="400" height="250" rx="12" fill="#0f1419"/>
<rect x="14" y="16" width="372" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="30" y="42" font-size="16" fill="#34d399">Declarada: a origem diz "acabou"</text><text x="30" y="67" font-size="15" fill="#a9b7c6">risco: cair antes de dizer</text>
<rect x="14" y="92" width="372" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="118" font-size="16" fill="#6aaeff">Estimada: o sistema calcula</text><text x="30" y="143" font-size="15" fill="#a9b7c6">risco: a estimativa errar</text>
<rect x="14" y="168" width="372" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="30" y="194" font-size="16" fill="#facc15">Desistida: o relógio decide</text><text x="30" y="219" font-size="15" fill="#a9b7c6">risco: perder o que ainda viria</text></svg>
```

Hohpe já listava, em 2002, resposta parcial com prazo como estratégia legítima [@hohpe2002, p. 14]. O que falta em muitas telas é a segunda metade: dizer que o resultado é parcial.

## Problemas em aberto
::: aberto Verificar significado, e não só formato
Os trabalhos de casamento automático avaliam se os campos correspondem [@rodrigues2013; @parciak2024], e os de compatibilidade, se a mensagem se lê [@viotti2022]. A correspondência não garante unidade, imposto incluído ou momento da medida. **Pergunta:** quanto dos defeitos de integração está em cada uma das três camadas? **Dado:** correções em repositórios públicos de conectores, classificadas por duas pessoas, com a concordância entre elas publicada. **Ameaça:** defeito de significado que ninguém percebeu não vira correção, e a contagem o subestima. **O que mudaria a conclusão:** se quase tudo estiver na escrita e na estrutura, validar esquema já resolve a maior parte.
:::

::: aberto Aprender o prazo sem criar injustiça
Kumar e colegas aprendem a espera a partir dos tempos [@kumar2015]. **Pergunta:** o que acontece quando a origem lenta é sistematicamente a menor empresa, ou a que atende uma região com rede pior? Otimizar a fração de respostas pode excluí-la sempre. **Método:** simular prazos aprendidos com origens de tempos diferentes e medir a participação de cada uma ao longo do tempo. **Ameaça:** em dados reais, tamanho, preço e rede andam juntos, e separar o efeito exige variar o prazo de propósito.
:::

::: aberto Mostrar o parcial de modo que alguém entenda
Sabemos calcular um resultado parcial. Esta aula não encontrou, nas buscas que fez, estudo sobre como pessoas que compram interpretam "faltou uma transportadora". **Pergunta:** que forma de aviso muda a decisão de esperar, e sem assustar? **Método:** telas alternativas, com a mesma informação, e medida da compreensão, além da medida de cliques. **O que mudaria a conclusão:** se nenhuma forma altera a compreensão, talvez a decisão deva ser do sistema, e o aviso, só do registro.
:::
