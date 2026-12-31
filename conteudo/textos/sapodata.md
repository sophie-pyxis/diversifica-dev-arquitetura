# ideia
## O que a cópia promete, dito com precisão
"O painel está sincronizado com o SAP" é uma frase que ninguém consegue testar. Se uma entrega muda às 10h00min00s e a tela muda às 10h00min03s, houve três segundos em que as duas discordaram. Isso é defeito? Depende do que foi prometido.

Uma promessa possível, e testável, fala do que acontece quando a origem sossega.

::: definicao Cópia convergente
Uma cópia **converge** para a origem se, para cada item, vale o seguinte: quando o item para de mudar, a cópia dele fica igual à origem depois de um tempo finito, e continua igual. Um item apagado na origem precisa ficar ausente na cópia.
:::

É a condição de convergência que Andreas Andreakis usa para estudar réplicas feitas só com consultas, sem acesso ao registro de mudanças do banco [@andreakis2026b, p. 5]. Repare no que ela deixa de fora. Ela não dá prazo. Não diz que duas entregas mostradas juntas existiram juntas em algum momento. E não promete a história: se a 88 passou por 5, 9 e 6 potes, a cópia pode nunca mostrar o 9.

Essa última ausência é a mais esquecida. **Quem busca o estado atual não recupera o caminho.** Uma leitura na segunda e outra na quarta não dizem se houve uma mudança desfeita na terça, e nenhum capricho no programa resolve isso, porque as respostas recebidas são idênticas nos dois casos [@andreakis2026b, p. 1 e 2]. Para a tela de Cássia, tanto faz. Para uma auditoria de quem alterou a quantidade, o desenho inteiro desta aula é o errado, e a pergunta deve ir ao histórico de alterações do próprio SAP.

| Pergunta de quem usa | O que é preciso prometer | Este desenho serve? |
|---|---|---|
| Quantos potes separo agora? | convergência, com prazo curto | sim |
| A 88 e a 89 cabem juntas no carro? | as duas lidas do mesmo instante | só com cuidado extra |
| Quem mudou a 88, e quantas vezes? | a história completa | não |

## OData é uma forma de perguntar, e deixa escolhas para cada serviço
OData é um padrão da OASIS sobre HTTP. Ele define como nomear um conjunto, como filtrar, escolher campos e ordenar, e o formato da resposta. A versão 4.01 da parte de protocolo é de abril de 2020 [@odata401].

A ideia de andar pela lista seguindo um endereço que veio na resposta é mais antiga. Na tese em que descreveu o estilo REST, Roy Fielding pôs entre as restrições da interface uniforme a de que o cliente avança pelos caminhos que o próprio servidor oferece [@fielding2000, seção 5.1.5]. O `@odata.nextLink` é um caso concreto. Quem segue o endereço não precisa saber como o servidor corta as páginas, e o servidor pode mudar o corte sem quebrar ninguém.

O que surpreende quem lê o padrão pela primeira vez é a quantidade de "pode". Várias capacidades que parecem parte do OData são opcionais, e cada serviço declara as que tem:

| Capacidade | O que o padrão diz | Pergunta para o time do SAP |
|---|---|---|
| Tamanho da página | o cliente sugere, e o serviço pode usar outro | quantos itens vêm por página? |
| Leitura de um instante só, em várias páginas | opcional; quem não tem deve recusar o pedido | a lista é uma foto ou um passeio? |
| Endereço de mudanças | opcional, pedido na primeira chamada | dá para pedir só o que mudou? |
| Aviso de volta quando houver mudança | opcional | vocês oferecem ou usamos eventos? |

As quatro linhas saem das seções 8.2.6, 8.2.8 e 11.3 [@odata401]. "A API é OData" responde pouco. As respostas da terceira coluna decidem o desenho.

## Aviso e dado são dois eventos diferentes, e a SAP publica os dois
O material de estudo da SAP separa **evento de aviso**, que traz pouco mais que o código, de **evento com dados**, que leva o conteúdo. O exemplo do primeiro é o do parceiro de negócio do S/4HANA Cloud: o corpo tem só o número, e a página manda chamar a API para saber o resto. O do segundo é o de um cadastro de veículos, com dezenas de campos [@sapeventos].

Por que avisar com pouco? A aula [aula:eventos] trata a escolha a fundo, com o ponto em que a balança vira. Aqui interessam duas consequências. O aviso pequeno obriga a uma busca, e a busca gasta o teto de chamadas. Em troca, ele não carrega um valor que envelhece na fila.

## O que fica nas aulas vizinhas
A escolha entre RFC, IDoc, OData e evento está em [aula:sapinterface]. Reconhecer um documento repetido, em [aula:sapidoc]. Copiar milhões de linhas e saber se isso é permitido, em [aula:sapextrair]. A comparação noturna entre os dois lados tem uma aula inteira, [aula:reconciliar]. Esta fica com um pedaço: **manter em dia uma cópia pequena, com páginas, avisos e um número limitado de chamadas.**

# imagine
Os envelopes do coral acertam em duas coisas. Você não precisa saber quantos são, e o fim é um fato escrito, e não uma impressão.

Eles escondem que a coleção muda enquanto você a percorre. Os envelopes estão parados na mesa. As páginas de uma API são montadas na hora do pedido, uma de cada vez. Alguém pode tirar uma música do envelope 2 depois que você leu o 1, e as que vinham atrás andam uma casa para a frente.

E o bilhete esconde quem o escreveu. "A 8 mudou" pode ter sido escrito por quem *vai* mudar a 8 e ainda não mudou. Se você correr até a pasta, encontra a versão velha e volta satisfeita. O bilhete só funciona se for escrito depois da troca, e quem lê não tem como conferir isso no papel.

# preveja
## "Página 2 é pular os itens da página 1"
É o palpite mais comum de quem já montou uma tela com páginas. Ele funciona nos testes, porque nos testes ninguém mexe na tabela.

O programa lê cinco entregas em páginas de duas, de dois modos. No primeiro, a página seguinte é uma **posição**: pule as que já li. No segundo, é uma **chave**: traga as que vêm depois da última que li. No meio da leitura, alguém apaga a 88 ou cria a 87.

```python rodar
def por_posicao(tabela, pular, tamanho):
    linhas = sorted(tabela)[pular : pular + tamanho]
    return linhas, pular + len(linhas)


def por_chave(tabela, depois, tamanho):
    linhas = [k for k in sorted(tabela) if k > depois][:tamanho]
    return linhas, linhas[-1] if linhas else depois


def ler(pagina, inicio, mexer):
    tabela, lidas, ponto = {88, 89, 90, 91, 92}, [], inicio
    while True:
        linhas, ponto = pagina(tabela, ponto, 2)
        if not linhas:
            return lidas
        lidas += linhas
        mexer(tabela, len(lidas))


def apaga(tabela, quantas):
    if quantas == 2:
        tabela.discard(88)


def insere(tabela, quantas):
    if quantas == 2:
        tabela.add(87)


for nome, mexer in [
    ("apagar a 88", apaga),
    ("criar a 87", insere),
]:
    print(nome)
    print("  por posição:", ler(por_posicao, 0, mexer))
    print("  por chave:  ", ler(por_chave, 0, mexer))
```

Por posição, apagar a 88 faz a **90 sumir**. Ela nunca mudou, nunca saiu do SAP e não gerou aviso nenhum. É o pior tipo de falta: nada, em nenhum registro, aponta para ela. Criar a 87 tem o efeito contrário e repete a 89, o que não faz mal a quem grava pela chave.

```svg alt="Cinco entregas em fila; depois que a 88 sai, a 90 passa para a posição 2, e quem pula duas recomeça na 91" legenda="Compare as duas filas. A linha amarela marca a posição, que ficou parada enquanto as entregas andaram."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">A 88 sai depois da página 1</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">antes</text><rect x="86" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">88</text><rect x="147" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="173" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">89</text><rect x="208" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="234" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">90</text><rect x="269" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="295" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">91</text><rect x="330" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="356" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">92</text><text x="20" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">depois</text><rect x="86" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">89</text><rect x="147" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="173" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">90</text><rect x="208" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="234" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">91</text><rect x="269" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="295" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">92</text><path d="M205 88V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="205" y="172" font-size="15" text-anchor="middle" fill="#facc15">pule 2: recomeça aqui</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">A 90 caiu para a posição 2 e foi pulada.</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#34d399">“Depois da 89” acharia a 90.</text></svg>
```

O padrão manda o serviço manter uma ordem estável entre pedidos que usam `$top` e `$skip` [@odata401, seções 11.2.6.3 e 11.2.6.4]. Ordem estável não salva a 90. A ordem continuou a mesma; o que mudou foi o conjunto.

Isto chega ao SAP por um campo de tela. No adaptador de OData V2 do SAP Integration Suite, o campo *Page Size* em branco deixa valer a paginação do servidor, com o endereço `__next`. Preenchido com um número, passa a valer a do cliente [@sapodatav2]. A documentação não chama isso de risco. Quem preenche o campo "para ir mais rápido" trocou de mecanismo sem saber. Se o pedido passa a usar posição, e é o que se espera de uma paginação do cliente em OData, a leitura fica exposta ao sumiço da 90. Confira no registro das chamadas se aparece `$skip`.

E o `$skiptoken`, garante a leitura por chave? **Não.** O conteúdo dele é assunto do serviço, e o padrão só diz que é opaco [@odata401, seção 11.2.6.7]. Um serviço pode muito bem guardar ali uma posição. É uma pergunta para quem o escreveu, e um teste de cinco minutos: abra uma leitura, apague um item da página já lida, siga adiante e veja se faltou alguém.

## "Leio só o que tem data de alteração maior que a última"
O segundo palpite evita a lista inteira. Guarda-se a maior data vista, e na próxima vez se pede o que veio depois. A SAP publica um exemplo desse desenho para o Integration Suite: o filtro usa `gt`, "maior que", contra o carimbo mais recente do lote anterior, e a marca só é gravada no fim, para que uma falha repita em vez de perder [@sapdelta].

A parte da marca no fim está certa. O perigo mora em outro lugar. A data é escolhida *antes* de a gravação terminar, e as gravações terminam fora de ordem.

```python rodar
mudancas = [
    ("88", 100, 101),
    ("89", 103, 104),
    ("90", 102, 109),
    ("91", 104, 111),
]


def visiveis(agora):
    return [(e, c) for e, c, gravou in mudancas if gravou <= agora]


def coletar(folga):
    marca, achadas, leituras = 0, set(), 0
    for agora in (105, 110, 115):
        novas = [(e, c) for e, c in visiveis(agora) if c > marca - folga]
        leituras += len(novas)
        achadas |= {e for e, _ in novas}
        marca = max([marca, *(c for _, c in novas)])
    return sorted(achadas), leituras


for folga in (0, 5):
    achadas, leituras = coletar(folga)
    print("folga", folga, "achou", achadas, "em", leituras, "linhas")
```

A 90 pegou o carimbo 102 e só ficou visível no instante 109. Às 105, a leitura já tinha avançado a marca para 103. Na leitura seguinte, 102 não é maior que 103, e a 90 fica de fora para sempre. Uma folga de 5 a traz de volta, ao preço de reler: 9 linhas em vez de 3.

De que tamanho deve ser a folga? Do tamanho da gravação mais demorada, e esse número ninguém garante. Nas visões que a SAP prepara para extração por carimbo, a folga é de 30 minutos quando ninguém escolhe outra [@saplearncds]. Por isso a folga reduz o problema e não o encerra. E há uma falta que folga nenhuma cobre: **a entrega apagada não tem mais linha, então não tem data** [@andreakis2026b, p. 1 e 16]. O exemplo da SAP lê registros de execução, que só se acumulam, e ali o desenho cai bem. Levado para entregas, que mudam e somem, ele precisa de companhia. A técnica está em [aula:incremental].

# rodar
## Buscar menos sem mostrar valor velho
O painel gasta uma busca por aviso. São 6.000 por dia, com um teto de 10.000. Quando a mesma entrega muda várias vezes em poucos minutos, a maior parte dessas buscas é desperdício: só a última importa.

A saída é **juntar**. Chegou um aviso da 88? Marque a 88 e espere um pouco. Os avisos seguintes dela não abrem outra busca, porque a que está marcada vai trazer o estado mais novo de qualquer jeito. A conta do ganho cabe em uma linha.

::: teorema Quantas buscas sobram ao juntar avisos
Se os avisos de uma entrega chegam ao acaso, em média um a cada $m$ minutos, e a busca acontece $w$ minutos depois do primeiro aviso de cada grupo, a parte dos avisos que vira busca é $\dfrac{1}{1 + w/m}$.
:::
::: demonstracao
Olhe um ciclo: da abertura de um grupo até a abertura do próximo. Ele começa com um aviso, que abre a espera de $w$ minutos. Durante a espera chegam, em média, $w/m$ avisos, e nenhum abre busca. Fechada a espera, o próximo aviso abre um grupo novo. Como as chegadas não têm memória, o tempo já passado não muda nada. Cada ciclo tem então uma busca e, em média, $1 + w/m$ avisos. Os ciclos são independentes e parecidos entre si, e a razão de longo prazo é a razão das médias.
:::

No caso da Aroeira, 10 avisos por minuto vêm de umas 40 entregas em separação, o que dá um aviso a cada 4 minutos por entrega. O programa compara a conta com um sorteio. Na segunda tabela, ele mede a alternativa sem avisos: perguntar a lista inteira, em 12 páginas, de tempos em tempos.

```python rodar
import random
from math import exp


def simular(media, janela, dias=400):
    sorteio, t = random.Random(7), 0
    livre = avisos = buscas = 0
    while t < dias * 600:
        t += sorteio.expovariate(1 / media)
        avisos += 1
        if t >= livre:
            buscas += 1
            livre = t + janela
    return buscas / avisos


print("espera     conta  sorteio  buscas/dia")
for janela in [0, 0.5, 2, 5]:
    parte = 1 / (1 + janela / 4)
    feito = simular(4, janela)
    print(f"{janela:4} min    {parte:.2f}   {feito:.2f}     {6000 * parte:5.0f}")

print("pergunta   ativa  lista   páginas/dia")
for espera in [1, 5, 15, 60]:
    x = espera / 4
    ativa = (1 - exp(-x)) / x
    toda = (5960 + 40 * ativa) / 6000
    print(f"{espera:4} min    {ativa:4.0%}   {toda:.1%}    {12 * 600 // espera:5}")
```

**Esperar 2 minutos corta um terço das buscas.** Esperar meio minuto corta 11%. O ganho depende de as mudanças virem em rajada. Se cada entrega mudasse uma vez por dia, a espera não economizaria nada e só atrasaria a tela.

A hipótese do "ao acaso" é otimista ou pessimista? Em uma separação de verdade, os toques vêm agrupados: a pessoa bipa cinco itens seguidos. Com rajadas assim, juntar economiza mais do que a conta promete. Meça os seus intervalos antes de escolher.

## A média que esconde as quarenta que importam
Olhe a coluna do meio da segunda tabela. Perguntando a cada 15 minutos, a lista está 99,5% certa. Parece ótimo, e custa 480 páginas por dia, doze vezes menos que os avisos.

Agora olhe a primeira coluna. **Das 40 entregas em separação, só 26% estão certas em um instante qualquer.** As outras 5.960 estão paradas e inflam a média. Cássia trabalha o dia inteiro dentro das 40.

A coluna sai de uma conta curta. Se o item muda ao acaso, em média a cada $m$ minutos, a chance de ele não ter mudado desde a última leitura, feita há $u$ minutos, é $e^{-u/m}$. A média disso entre uma leitura e a seguinte, com intervalo $T$, é

$$ F = \frac{1 - e^{-T/m}}{T/m} $$

Junghoo Cho e Hector Garcia-Molina estudaram essa questão para cópias de páginas da internet, com medidas próprias de quanto uma cópia está em dia e dados de 270 sites acompanhados por mais de quatro meses [@cho2000]. A dedução acima é da aula. A lição que se aproveita aqui é de método: antes de dizer que a cópia está "99% em dia", diga **em dia para quem**. Um indicador honesto deste painel mede só as entregas abertas.

## Quanto tempo a fila aguenta sem ninguém ouvindo
Se o painel cair na sexta, os avisos esperam na fila. Até quando? A documentação do Event Mesh, no Integration Suite, dá os números que faltam: cada mensagem pode ter até 1 MB, e todas as filas juntas dividem 2 GB [@sapmesh].

| Tipo de aviso | Tamanho suposto | Cabem em 2 GB | A 10 por minuto, dura |
|---|---|---|---|
| só o código | 1 KB | 2 milhões | 139 dias |
| com os dados da entrega | 100 KB | 20 mil | 33 horas |

Os tamanhos são suposições da aula. Meça os seus. A conta mostra uma vantagem do aviso pequeno que raramente aparece na comparação: **ele compra tempo**. Com dados dentro, um fim de semana parado já perde mensagem. Como o espaço é de todas as filas, o consumidor esquecido de outra equipe também gasta o seu.

Depois da volta, a pressa tem limite. Três horas paradas acumulam 1.800 avisos. O teto deixa 3.988 buscas livres por dia além das 6.012 do plano. Dá para pôr tudo em dia no mesmo dia, se o ritmo da recuperação não derrubar o SAP. Juntando os avisos por entrega antes de buscar, os 1.800 viram no máximo tantas buscas quantas forem as entregas tocadas.

# linhas
## As quatro condições que fazem a cópia chegar lá
A primeira passada deu a receita: ligue a escuta, carregue, trate os avisos. Falta dizer *quando* ela funciona. São quatro condições, e tirar qualquer uma quebra o resultado.

::: teorema Carga mais avisos convergem
Comece com a cópia vazia. Suponha que:

1. **Escuta antes.** A escuta está ligada antes de a primeira página ser lida.
2. **Aviso depois.** Toda mudança feita após o início da escuta gera ao menos um aviso, que é entregue em algum momento, e a busca feita por causa dele já enxerga a mudança. Nenhuma leitura posterior volta a mostrar um estado mais velho.
3. **Um de cada vez, por item.** Para cada entrega, a leitura e a gravação de um pedido terminam antes de começar a leitura do seguinte.
4. **Leitura inteira.** A carga devolve toda entrega que existiu, sem interrupção, do começo ao fim dela, e uma busca que não acha a entrega a retira da cópia.

Se uma entrega para de mudar, a cópia dela fica igual à origem depois de um tempo finito.
:::
::: demonstracao
Fixe uma entrega e olhe a última mudança dela.

*A mudança veio depois do início da escuta.* Pela condição 2, há um aviso, e a busca dele lê o valor final. Pela 3, nenhuma leitura mais antiga é gravada depois dela. Leituras posteriores também encontram o valor final. A cópia fica certa, inclusive se a última mudança foi apagar, pela condição 4.

*A mudança veio antes do início da escuta.* Então, pela condição 1, ela é anterior à primeira página. Se a entrega existe, ficou parada durante toda a carga, e a condição 4 garante que ela foi lida, com o valor final. Se não existe, nenhuma leitura a trouxe, e a cópia começou vazia. Avisos atrasados provocam buscas que confirmam o mesmo estado.
:::

O teorema é desta aula, feito para este desenho. Ele tem parentes bem mais gerais. No DBLog, da Netflix, a leitura da tabela é cercada por duas marcas no registro de mudanças, e as linhas que mudaram entre elas são descartadas da leitura, para o registro vencer [@andreakis2020, p. 4]. Em 2026, o mesmo autor isolou o que qualquer desenho desse tipo precisa cumprir: cada item lido tem de refletir a origem em **algum** ponto dentro do intervalo cercado, e não é preciso uma foto única da tabela inteira [@andreakis2026a, p. 6 e 8]. A prova foi conferida por computador. Nosso caso é mais pobre, porque o aviso não traz valor nem posição. Em compensação, buscamos o estado atual, e a ordem dos avisos deixa de importar.

O programa testa as duas primeiras condições por força bruta. Ele monta todas as ordens possíveis de cinco passos: ligar a escuta, ler a página, mudar a entrega, avisar e começar a tratar.

```python rodar
from itertools import permutations


def rodar(ordem):
    sap, copia = 5, None
    escuta, tratando, fila = False, False, 0
    for passo in ordem:
        if passo == "L":
            escuta = True
        elif passo == "P":
            copia = sap
        elif passo == "M":
            sap = 6
        elif passo == "A" and escuta:
            fila += 1
        elif passo == "T":
            tratando = True
        if tratando and fila:
            copia, fila = sap, 0
    return copia == sap


def contar(regras):
    certas = total = 0
    for ordem in permutations("LPMAT"):
        if all(ordem.index(a) < ordem.index(b) for a, b in regras):
            total += 1
            certas += rodar(ordem)
    return f"{certas} de {total}"


ESCUTA_ANTES = [("L", "P"), ("P", "T")]
CARGA_ANTES = [("P", "L"), ("L", "T")]
print(
    "escuta, carga, aviso depois:",
    contar([*ESCUTA_ANTES, ("M", "A")]),
)
print(
    "carga, escuta, aviso depois:",
    contar([*CARGA_ANTES, ("M", "A")]),
)
print(
    "escuta, carga, aviso antes: ",
    contar([*ESCUTA_ANTES, ("A", "M")]),
)
```

Com a escuta antes e o aviso depois, as 10 ordens dão certo. Com a carga antes, falha uma: aquela em que a mudança e o aviso caem no intervalo entre ler e escutar. **Uma em dez é o tipo de defeito que passa nos testes.** Já na terceira linha, com o aviso saindo antes da mudança, metade falha.

## Linha 2
**O endereço da próxima página pode vencer.** Se o serviço oferece a leitura de um instante só e você a pediu, cada endereço aponta para uma foto guardada. Quando a foto não existe mais, o serviço responde 410 ou 404 [@odata401, seção 8.2.6]. Um leitor que trata 404 como "acabou a lista" encerra a carga pela metade, sem erro. No meio de uma lista, qualquer resposta diferente de 200 significa **recomece**, e nunca **terminei**.

## Linha 6
**Dois números, dois usos.** No CloudEvents, `source` e `id` juntos identificam o aviso, e um reenvio pode repetir os dois [@cloudevents]. Eles servem para reconhecer a repetição. Neste desenho, porém, repetir é inofensivo: a busca devolve o estado atual, e gravar de novo dá no mesmo. Guardar a lista de avisos vistos economiza chamadas, e não corrige nada. Se um dia ela atrapalhar, por crescer demais ou por perder uma marca, pode sair sem risco para o valor da cópia.

Isso muda quando o tratamento faz mais do que gravar. Se cada aviso imprime uma etiqueta, repetir gasta papel, e o reconhecimento volta a ser obrigatório.

## Linha 9
**A resposta pode ser "agora não".** O 503 e o 429 costumam trazer o cabeçalho `Retry-After`, que diz quanto esperar, em segundos ou com uma data [@rfc9110, seção 10.2.3]. Respeite o número quando ele vier. Quando não vier, espere cada vez mais, com um sorteio, como em [aula:backoff]. O que muda aqui é a conta do teto: cada nova tentativa também é uma chamada. Uma hora de SAP lento, com três tentativas por aviso, consome 1.800 buscas onde o plano previa 600. Reserve isso no teto, ou o dia ruim termina com o painel parado por ordem dele mesmo.

## Linha 12
**Usar o endereço como veio tem uma consequência de segurança.** O programa vai chamar qualquer endereço que a resposta trouxer, com a senha junto. Confira que ele continua no mesmo servidor antes de seguir. O padrão exige que você não mexa no conteúdo; não exige que você confie no destino. Esta recomendação é da aula.

## Linha 14
**"Um de cada vez, por item" é a condição mais fácil de perder.** Ela vale de graça enquanto há um programa só. No dia em que a fila cresce, alguém liga um segundo leitor, e a condição 3 cai sem que ninguém tenha tocado no código que busca.

```svg alt="O SAP passa de 6 para 7. O leitor A lê 6 e demora; o leitor B lê 7 e grava logo; A grava 6 por último" legenda="O tempo vai da esquerda para a direita. Siga as duas linhas que descem até a cópia: a vermelha chega depois e traz o valor antigo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">O SAP</text><text x="20" y="98" font-size="15" text-anchor="start" fill="#6aaeff">Leitor A</text><text x="20" y="168" font-size="15" text-anchor="start" fill="#c084fc">Leitor B</text><text x="20" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">A cópia</text><rect x="110" y="10" width="60" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="140" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="230" y="10" width="60" height="30" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="260" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="130" y="80" width="222" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="241" y="101" font-size="15" text-anchor="middle" fill="#e6edf3">leu 6, demora</text><rect x="246" y="150" width="62" height="30" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="277" y="171" font-size="15" text-anchor="middle" fill="#e6edf3">leu 7</text><path d="M140 42V78" stroke="#6aaeff" stroke-width="2.5"/><path d="M256 42V76" stroke="#c084fc" stroke-width="2.5" /><path d="M256 114V148" stroke="#c084fc" stroke-width="2.5"/><rect x="270" y="220" width="46" height="30" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="293" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="334" y="220" width="46" height="30" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="357" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><path d="M293 182V218" stroke="#34d399" stroke-width="2.5"/><path d="M346 112V218" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#fb8b8b">A última escrita veio da leitura mais velha.</text></svg>
```

```python rodar
from itertools import permutations


def rodar(ordem, com_versao):
    sap, copia, lido = (1, 5), (1, 5), {}
    for passo in ordem:
        if passo == "M2":
            sap = (2, 6)
        elif passo == "M3":
            sap = (3, 7)
        elif passo[0] == "b":
            lido[passo[1]] = sap
        else:
            nova = lido[passo[1]]
            if not com_versao or nova[0] >= copia[0]:
                copia = nova
    return copia == sap


regras = [
    ("M2", "bA"),
    ("M2", "M3"),
    ("M3", "bB"),
    ("bA", "gA"),
    ("bB", "gB"),
]
passos = ["M2", "M3", "bA", "gA", "bB", "gB"]


def possiveis():
    return [o for o in permutations(passos) if all(o.index(a) < o.index(b) for a, b in regras)]


ordens = possiveis()
for com_versao in (False, True):
    erradas = [o for o in ordens if not rodar(o, com_versao)]
    print(
        "compara versão:",
        com_versao,
        "| erradas:",
        len(erradas),
        "de",
        len(ordens),
    )
    if erradas:
        print("  exemplo:", " ".join(erradas[0]))
```

Das 10 ordens possíveis, uma termina com o valor velho gravado por último. E ninguém vai corrigir: não há aviso novo a caminho. Há dois consertos:

- **Dividir por entrega.** Todo aviso da 88 vai para o mesmo leitor. Nada muda no programa de busca.
- **Comparar versão.** A cópia guarda a versão da linha e recusa uma mais velha. Precisa de um número que só cresce, por entrega.

O segundo parece caber no **ETag**, a etiqueta que o serviço dá ao estado de um item. Não cabe. O ETag muda quando o item muda [@odata401, seção 11.4.1.1], mas dois ETags só se comparam por igual ou diferente. Eles não dizem qual é o mais novo. Para ordenar, procure um campo de versão ou de data de alteração, com a ressalva de que duas mudanças no mesmo segundo empatam.

O ETag serve para outra economia. Com `If-None-Match`, você pergunta "mudou em relação a esta etiqueta?", e a resposta 304 vem sem o corpo [@rfc9110, seções 13.1.2 e 15.4.5]. Poupa banda. Não poupa chamada: o pedido foi feito e, salvo regra diferente do serviço, conta no teto.

## Uma entrega são várias linhas, e elas podem não combinar
O exemplo busca um número. Uma entrega de verdade tem cabeçalho e itens. Se o painel busca o cabeçalho em um pedido e os itens em outro, pode montar uma entrega que nunca existiu: o cabeçalho de antes da correção com os itens de depois.

Com `$expand`, cabeçalho e itens vêm no mesmo pedido. Isso reduz a janela e não prova, por si, que tudo saiu do mesmo instante. A garantia do padrão é a de isolamento, `Isolation: snapshot`, que é opcional; o serviço que não a oferece deve recusar o pedido com 412 em vez de fingir [@odata401, seção 8.2.6]. É uma boa propriedade para testar: peça, e veja se vem 412.

Yue Zhuge e colegas descreveram, em 1995, a família desse problema. Quando a origem avisa que mudou e o armazém volta a consultá-la para calcular o resultado, a consulta já encontra outro estado, e o cálculo sai errado. O algoritmo deles faz consultas extras de compensação [@zhuge1995]. O painel desta aula escapa porque **substitui** a entrega inteira. Se ele somasse diferenças ("a 88 ganhou 1 pote"), cairia na armadilha. Daí uma regra de desenho: *depois de um aviso sem dados, troque o registro completo; nunca some.*

## A versão do OData muda o que chega nas suas mãos
Um leitor escrito para a versão 4 não lê a versão 2, e o SAP tem serviços nas duas. As diferenças que mais ferem não estão no endereço:

| | Versão 2 | Versão 4.01 |
|---|---|---|
| Onde está a lista | `d.results` | `value` |
| Próxima página | `__next` | `@odata.nextLink` |
| Número decimal | texto, como `"0.10"` | número, ou texto se o cliente pedir |
| Data | texto com milissegundos desde 1970 | data em formato legível |
| O que mudou desde a última vez | a página que lemos não descreve | endereço de mudanças, opcional |

As linhas saem dos dois formatos oficiais [@odatav2json; @odatajson]. O decimal como texto parece um capricho. Ele protege o peso e o preço do arredondamento do ponto flutuante, desde que você não o desfaça na primeira linha do leitor:

```python rodar
import json
from datetime import UTC, datetime
from decimal import Decimal

resposta = """{"d": {"results": [
  {"id": "88", "peso": "0.10", "dia": "/Date(1796083200000)/"},
  {"id": "89", "peso": "0.20", "dia": "/Date(1796083200000)/"}
]}}"""
linhas = json.loads(resposta)["d"]["results"]

print("float:  ", sum(float(x["peso"]) for x in linhas) == 0.3)
certo = sum(Decimal(x["peso"]) for x in linhas)
print("Decimal:", certo == Decimal("0.3"), certo)

milis = int(linhas[0]["dia"][6:-2])
print("dia:    ", datetime.fromtimestamp(milis / 1000, UTC))
```

Converter com `float` joga a proteção fora. Use `Decimal`, como em [aula:dinheiro].

A resposta de mudanças da versão 4 guarda outra surpresa. Um item **alterado** precisa trazer só as propriedades que mudaram, e o resto pode não vir [@odatajson, seção 15.2]. Quem troca o registro completo por essa resposta apaga campos bons. São, portanto, duas regras opostas. Depois de uma *busca do item*, troque tudo. Depois de uma *resposta de mudanças*, atualize só o que veio, na ordem em que veio.

## Pedir menos campos e menos viagens
Uma entrega pode ter cem campos, e o painel usa três. O `$select` pede só esses. Há uma medida, em outra tecnologia, de quanto isso vale. Gleison Brito, Thais Mombach e Marco Tulio Valente, da UFMG, migraram sete sistemas de APIs REST para GraphQL, em que o cliente escolhe os campos. O documento devolvido encolheu 94% em número de campos e 99% em bytes, nas medianas [@brito2019]. São sete sistemas, com APIs públicas largas, e o ganho vem de escolher campos, coisa que o OData também permite. Não espere 99% de uma API estreita.

Em outro estudo, 22 estudantes escreveram consultas nas duas formas e levaram menos tempo com GraphQL, medianas de 6 e 9 minutos, com a vantagem concentrada nas consultas de muitos parâmetros [@brito2020]. O OData tem consultas compridas desse tipo. A inferência é da aula: escreva-as uma vez, com teste, e não em cada tela.

O `$select` tem ainda um lado de privacidade. A entrega traz nome e endereço de quem recebe. O painel de separação não precisa deles. Campo que não foi pedido não vaza.

# quebre
## O aviso que sai antes da gravação
A terceira linha do programa das ordens é um caso real de desenho, e não uma curiosidade. O aviso pode sair de dentro da transação que ainda não terminou. Pode também sair na hora certa, enquanto a consulta é atendida por uma réplica do banco alguns segundos atrasada. Nos dois casos, a busca chega cedo e traz o valor velho.

O DBLog põe isso como exigência da origem: a leitura precisa enxergar tudo o que foi confirmado antes dela [@andreakis2020, p. 4]. Você não controla isso no SAP. Pode medir. Compare a data de alteração que veio na busca com a hora do aviso. Se a busca trouxer data *anterior* ao aviso em parte dos casos, há atraso, e a proporção diz de que tamanho. O remendo usual é uma segunda busca, um ou dois minutos depois, só para esses casos. Ele diminui a falha, e a conferência da noite pega o resto. Do lado de quem publica, o conserto de verdade é o de [aula:outbox].

## 404 tem três significados, e só um manda apagar
O código 404 diz que o servidor não achou o recurso, ou não quer dizer que ele existe. O 410 afirma a remoção, e o próprio padrão deixa cada servidor livre para nunca usá-lo [@rfc9110, seção 15.5.11]. Para o painel, um 404 pode ser:

1. a entrega foi apagada;
2. a entrega existe, e **este usuário perdeu a permissão** de vê-la;
3. o endereço foi montado errado.

Um resultado filtrado por permissão não prova ausência, a não ser que a interface diga isso com todas as letras [@andreakis2026b, p. 3]. A segunda causa é traiçoeira porque vem em bloco. Alguém ajusta um perfil de acesso na sexta à tarde, 400 entregas passam a responder 404, e o painel as apaga com toda a disciplina.

Uma trava barata separa os casos. Conte os 404 por hora. Um ou dois são exclusões. Trinta em dez minutos são outra coisa: pare de apagar, marque como "sem resposta" e chame alguém. O limite sai do seu histórico.

## O dia em que é preciso recomeçar
Se o serviço oferece endereço de mudanças, a vida melhora. O último pedaço da carga traz um `@odata.deltaLink`, e uma chamada a ele devolve o que foi criado, alterado e apagado desde então. Quando a consulta tem filtro, o padrão exige até que um item que *deixou de atender* ao filtro apareça como removido [@odata401, seção 11.3.1]. A resposta pode trazer o motivo da retirada: `deleted`, se foi apagado, ou `changed`, se saiu do filtro [@odatajson, seção 15.3]. É a distinção que o 404 não faz.

Só que esse endereço vence. O serviço guarda a história por um tempo e, depois disso, responde 410, com a indicação de buscar tudo outra vez [@odata401, seção 11.3.2]. O WebDAV, padrão de arquivos na web, tem a mesma regra para o seu marcador de sincronia [@rfc6578, seção 3]. Não é azar. É o que acontece com qualquer história de tamanho limitado quando alguém demora a voltar.

Recarregar parece inocente: rode a carga de novo por cima. O programa mostra três maneiras de fazer isso. A cópia tem quatro entregas. A 89 foi apagada enquanto ninguém olhava. A 91 nasceu durante a recarga, depois que a página dela já tinha passado, e entrou na cópia por um aviso.

```python rodar
sap = {"88": 6, "90": 4, "91": 3}
copia = {"88": 5, "89": 2, "90": 4, "91": 3}
lista_nova = {"88": 6, "90": 4}

so_grava = {**copia, **lista_nova}
troca_tudo = dict(lista_nova)

com_pergunta, perguntas = {**copia, **lista_nova}, 0
for numero in sorted(copia.keys() - lista_nova.keys()):
    perguntas += 1
    if numero in sap:
        com_pergunta[numero] = sap[numero]
    else:
        del com_pergunta[numero]

for nome, final in [
    ("só grava o que veio", so_grava),
    ("troca a cópia toda", troca_tudo),
    ("pergunta pelos ausentes", com_pergunta),
]:
    print(f"{nome:24}", final, "certa" if final == sap else "errada")
print("perguntas:", perguntas)
```

Só gravar o que veio deixa a 89 como **fantasma**, porque uma carga traz o que existe e não fala do que falta. Trocar a cópia inteira mata a 91, que é verdadeira. A terceira maneira pergunta, um por um, pelos que estavam na cópia e não vieram na lista. São poucas perguntas, e cada uma tem resposta fresca. Andreakis chega ao mesmo cuidado no caso geral: a lista serve para achar *candidatos*, e só uma consulta nova na origem autoriza remover [@andreakis2026b, p. 16].

## O teto que caiu no dia do fechamento
Trinta de novembro, último dia do mês. Às 13h, a tela de Cássia para de mudar. Ela separa mais 40 entregas pelo que está escrito ali. Nove saem com a quantidade errada.

Téo, que fez o painel, acha a causa em uma hora. O teto diário, combinado em 10.000 buscas, está em 3.000. A 10 avisos por minuto, 3.000 acabam em 300 minutos: das 8h às 13h, na conta exata. Quem baixou foi Leda, que cuida da operação do SAP. Ela não avisou.

"Você derrubou a separação", diz Téo. "Seu painel derruba o meu fechamento", responde Leda. Ela tem um gráfico: das 14h às 18h, quando a contabilidade fecha o mês, o sistema fica no limite, e o painel é o maior consumidor de chamadas. No mês passado, Ivone, da contabilidade, saiu às 23h e pediu providência. Leda tomou a que estava ao alcance dela, e não gostou de ter sido a única a decidir.

Repare que os três têm razão em algo, e que **o número 10.000 não descreve o problema de ninguém**. O de Leda é a tarde. O de Cássia são as entregas abertas. O de Ivone é ir para casa. Um teto por dia não fala de tarde, nem de entrega aberta, nem de Ivone.

Nair, da arquitetura, leva a conta de juntar avisos para a mesa. Até as 14h, tudo como sempre: 360 minutos, 3.600 buscas. Das 14h às 18h, só nos dias de fechamento, o painel espera 5 minutos antes de buscar: $2.400 \times 0{,}44 \approx 1.067$. O dia soma 4.667 buscas. É mais do que os 3.000 de Leda, e na hora que lhe importa a carga cai a menos da metade.

```svg alt="Gráfico de buscas acumuladas das 8h às 18h: com o corte, a linha sobe até 3.000 às 13h e para; com o acordo, sobe até 3.600 às 14h e segue mais devagar até 4.667" legenda="Olhe a inclinação, que é a carga sobre o SAP. O acordo alivia a tarde, que era a hora do problema, sem apagar a tela."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Buscas no dia do fechamento</text><path d="M40 40V220H370" fill="none" stroke="#4b5b6e" stroke-width="2"/><text x="40" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">8h</text><text x="190" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">13h</text><text x="246" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">14h</text><text x="360" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">18h</text><path d="M40 112.00000000000001H370" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="368" y="104.00000000000001" font-size="15" text-anchor="end" fill="#fb8b8b">teto 3.000</text><path d="M40 220.0L200 112.00000000000001H360" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M40 220.0L232 90.4L360 51.988" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 5" stroke-linecap="round"/><rect x="40" y="256" width="18" height="8" rx="3" fill="#6aaeff"/><text x="66" y="265" font-size="15" text-anchor="start" fill="#e6edf3">corte sem aviso: para às 13h</text><rect x="40" y="280" width="18" height="8" rx="3" fill="#34d399"/><text x="66" y="289" font-size="15" text-anchor="start" fill="#e6edf3">acordo: mais devagar das 14h em diante</text></svg>
```

O acordo cobra de cada um:

- **Cássia** trabalha, quatro horas por mês, com uma tela até 5 minutos atrasada. Ela pede uma coisa em troca: a hora da última busca escrita ao lado da quantidade. Assim ela sabe quando conferir na prateleira.
- **Téo** gasta dois dias para construir a espera, e perde a tela instantânea de que se orgulhava.
- **Leda** aceita um total acima do que tinha fixado, e se compromete a não mudar o teto sem avisar os donos dos programas.
- **Ivone** entra na conversa de cada mês. Foi ela quem trouxe o problema, e ninguém a tinha chamado.

Havia uma quarta proposta. Uma consultoria ofereceu trocar os avisos por eventos com a entrega inteira dentro, sem busca nenhuma. São 12 dias de trabalho e um evento da casa para manter. Resolve o teto e cria outro dono. Ficou para quando houver um segundo interessado no mesmo evento.

### O que se sabe sobre dividir um recurso
Um sistema que várias equipes consultam se parece com um poço ou um pasto: o uso de cada uma diminui o que sobra. Elinor Ostrom propôs oito princípios para grupos que cuidam bem desse tipo de recurso. Michael Cox, Gwen Arnold e Sergio Villamayor Tomás foram conferi-los em 91 estudos [@cox2010, p. 1 e 4].

O princípio com a razão mais alta entre casos a favor e contra é um detalhe da vigilância: **quem mede responde a quem usa**, ou é um deles. Entre 38 casos, 35 combinam com ele e 3 não. A participação de quem é afetado na mudança das regras também se sustenta, com menos força: 36 casos a favor e 13 contra [@cox2010, tabela 3, p. 8].

Leia com cuidado antes de citar em reunião. São florestas, pescarias e sistemas de irrigação, e não APIs. Os estudos foram escolhidos por falarem do tema, e sucesso e regra boa aparecem juntos sem que se prove qual causou qual. Os próprios autores registram a crítica de que os princípios viram receita universal [@cox2010, p. 13]. A ponte para o SAP é da aula. Ela sugere o que experimentar: um gráfico de consumo por programa que **todos os donos veem**, no lugar de um que só Leda vê.

**Um degrau acima.** Quem é principal repara que o teto foi negociado uma vez e virou senha: ninguém lembrava do motivo. Pede que todo limite venha com o porquê, com um dono e com a regra de como mudar. Quem dirige a área olha para outra cena. Leda recebeu a cobrança pela lentidão e não recebeu a autoridade para reunir as pessoas. Quando se pede a alguém que proteja um sistema e não se diz como negociar, a pessoa usa a única chave que tem. A diretora que cobrou Leda em outubro ajudou a baixar aquele teto.

# agora
## Do reconhecimento à banca
::: exercicio A lista que termina cedo
Um leitor para quando a página vem com menos itens que o tamanho combinado. O serviço devolve páginas de "até 500" e às vezes manda 480 com endereço de próxima. O que acontece, e como você descobriria sem ler o código?
:::
::: solucao
O leitor para na página de 480 e ignora o resto. Sem erro. Para descobrir, compare a contagem da cópia com a da origem, pedida com `$count=true`, em um momento de pouco movimento. A diferença será de centenas, e os itens que faltam terão números altos, porque o corte é sempre no fim. O conserto é usar o único sinal de fim que o padrão garante: a ausência do endereço da próxima página.

**Correção, de 0 a 3.** Diz que não há erro visível (1). Propõe uma conferência que não depende do leitor (1). Nomeia o sinal certo (1).
:::

::: exercicio A espera que cabe no contrato
A separação aceita ver a quantidade com até 1 minuto de atraso. São 25 avisos por minuto, vindos de 50 entregas, em um dia de 10 horas. O teto é de 10.000 buscas, e a conferência usa 12. Juntar avisos com espera de 1 minuto cabe? Qual espera caberia?
:::
::: solucao
Por dia são $25 \times 600 = 15.000$ avisos. Cada entrega avisa em média a cada $m = 50/25 = 2$ minutos. Com $w = 1$, sobra a parte $1/(1 + 1/2) = 0{,}67$, ou 10.000 buscas. Com as 12 da conferência, 10.012: **não cabe**, e por pouco.

Para caber em 9.988, é preciso $1/(1+w/2) \le 9.988/15.000$, o que dá $w \ge 1{,}004$ minuto. Passa do contrato em um quarto de segundo.

A resposta madura não é usar 1,004. Um plano sem folga quebra no primeiro dia cheio. Leve as opções: aceitar 90 segundos, com $15.000/1{,}75 \approx 8.571$ buscas; esperar só nas entregas ainda não iniciadas; ou pedir teto maior, com esta conta na mão.

**Correção, de 0 a 4.** Conta certa (1). Percebe que falta folga, e não só que passa por 12 (1). Traz ao menos duas saídas (1). Diz quem decide sobre o atraso, que é a separação (1).
:::

::: exercicio Encontre a condição que caiu
Um colega resolveu a demora da fila com quatro leitores em paralelo. Dias depois, uma em cada poucas centenas de entregas fica com valor antigo até o dia seguinte. A escuta começa antes da carga, e os avisos chegam todos. Que condição do teorema caiu? Dê dois consertos e diga qual não depende do SAP.
:::
::: solucao
Caiu a terceira: um pedido de cada vez, por item. Dois leitores tratam avisos da mesma entrega, e a leitura mais velha é gravada por último. O sintoma "volta ao normal no dia seguinte" combina com a conferência noturna corrigindo o que ninguém corrigiu durante o dia.

Encaminhar todo aviso da mesma entrega para o mesmo leitor não depende do SAP. Comparar versões depende: é preciso um campo que cresça a cada mudança. O ETag não serve, porque não diz quem é mais novo.

**Correção, de 0 a 4.** Nomeia a condição (1). Explica pela ordem das gravações, e não por "lentidão" (1). Dois consertos (1). Separa o que depende da origem (1).
:::

## Questão de qualificação
::: exercicio O fornecedor diz que avisos bastam
Uma cooperativa vai copiar 6.000 entregas por dia. O fornecedor da fila escreve: "nossa entrega é garantida, ao menos uma vez; a carga inicial e a conferência diária são desnecessárias depois da primeira semana". O time do SAP informa que as consultas são atendidas por uma réplica com atraso de até 8 segundos, e que a permissão do usuário de integração é revista a cada trimestre.

Avalie a frase. Diga o que ela garante, o que não garante, e que experimento de um dia mostraria a diferença.
:::
::: solucao
**O que a frase garante.** Que um aviso *publicado* chega. É uma parte da condição 2.

**O que não garante.** Que toda mudança publique um aviso: uma carga em massa ou um programa antigo pode gravar sem passar pelo caminho que publica. Que a busca enxergue a mudança: com réplica atrasada em até 8 segundos e busca em 1 ou 2, parte das leituras vem velha. E que um 404 signifique exclusão: na revisão trimestral, a permissão pode encolher e a cópia, com ela.

**Por que a conferência fica.** As três falhas são silenciosas do lado da cópia. Nenhum programa que só ouve avisos consegue perceber o aviso que não existiu. É preciso olhar a origem por outro caminho.

**O experimento.** Durante um dia, grave a hora de cada aviso, a data de alteração trazida pela busca e o resultado da comparação noturna, item a item. (a) Conte as buscas com data anterior ao aviso: medem o atraso da réplica. (b) Pegue as diferenças da noite e procure o aviso de cada uma: as que não têm aviso medem as mudanças caladas. (c) Em ambiente de teste, retire a permissão de dez entregas e veja se o painel as apaga.

**O que se decide.** Atraso de 15 segundos antes da busca, que cobre os 8 com folga; conferência diária mantida; trava de 404. Aceita-se rever a conferência para semanal se, em três meses, (b) der zero. "Nunca mais" não se aceita, porque um programa novo pode mudar (b) sem aviso.

**Correção, de 0 a 10.** Separa entrega do aviso de existência do aviso (2). Usa os 8 segundos na conta da busca (2). Liga a revisão de permissão ao 404 (2). Experimento que mede, com dado que o fornecedor não controla (2). Decisão com condição de revisão, sem acusar o fornecedor de mentir (2). Também vale defender conferência semanal desde já, se o custo de um dia de erro for baixo e isso estiver dito em número.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em integrações com ERP, que parte das divergências entre origem e cópia vem de mudança sem aviso, de leitura adiantada e de gravação fora de ordem?

**Método.** Três integrações em produção, por oito semanas. Toda divergência achada pela comparação noturna é classificada com o histórico de avisos, a data de alteração lida e a ordem de gravação. Duas pessoas classificam em separado uma amostra de cem, e a concordância é publicada.

**Dado.** Só chaves, horas e versões. Nenhum campo de negócio, nenhum nome.

**Ameaça à validade.** Divergências que nascem e se curam no mesmo dia escapam da comparação noturna. Uma amostra de itens comparada a cada hora, em uma das semanas, estima quantas. E três integrações não representam o conjunto: o resultado descreve casos, e não o mercado.

# lembrar
## O que está firme, o que é documento e o que é nosso
**Provado, dentro das condições.** A convergência da carga com avisos, neste desenho, tem a prova escrita acima e um teste de todas as ordens de um caso pequeno. O teste não é prova do caso geral. O resultado amplo, para réplicas alimentadas por registro de mudanças, é de Andreakis, com conferência por computador [@andreakis2026a].

**Escrito em norma.** O fim da lista, o endereço opaco, o 410 do endereço vencido, o que identifica um evento.

**Escrito pela SAP, lido em 30 de dezembro de 2026.** O campo de tamanho de página do adaptador, o exemplo de busca por carimbo, os limites da fila. Páginas de produto mudam sem aviso: releia antes de projetar.

**Nosso.** A conta de juntar avisos, os tamanhos de mensagem, a trava de 404, a cena do teto e a ponte entre recursos naturais e chamadas de API.

**Até onde lemos.** Das 20 obras desta aula, 3 foram lidas só no resumo ou na abertura. Os três trabalhos de Andreakis são textos sem revisão por pares, dois deles deste ano; lemos as partes citadas. Não encontramos, nesta busca, estudo independente que medisse falhas de cópia em integrações por OData com SAP, nem tese sobre isso nos repositórios que consultamos.

## Onde especialistas ainda discordam
::: debate Aviso pequeno ou aviso com dados?
De um lado, o aviso pequeno mantém o dado em um lugar só, não envelhece na fila e respeita a permissão na hora da leitura. Do outro, o aviso com dados não consome teto, não sofre com réplica atrasada e continua útil com o SAP fora do ar. A SAP publica os dois tipos e pergunta, no material de estudo, por que alguém preferiria o primeiro [@sapeventos]. A nossa leitura: a resposta depende de qual recurso é escasso. Se são as chamadas, leve dados. Se é o espaço da fila ou o sigilo, avise e busque.
:::

::: aberto Quanto se pode garantir só com consultas
O trabalho mais recente de Andreakis trata o caso em que não há aviso confiável nem registro de mudanças. Ele mostra que escolher a próxima leitura pelos valores já vistos pode manter mais itens em dia do que uma ordem fixa, com o mesmo número de consultas, e que um limite de consultas por segundo não garante, sozinho, um prazo [@andreakis2026b, p. 1 e 47]. Falta saber quanto disso sobrevive a um ERP de verdade, em que o teto muda no fim do mês e as mudanças vêm em rajada. Uma forma de investigar é repetir, com o histórico de um mês de avisos, as duas políticas de leitura e comparar o atraso das entregas abertas.
:::

## O que levar para a próxima revisão de desenho
1. A escuta liga antes da primeira página? Quem garante isso depois de uma reinstalação?
2. A página seguinte é uma posição ou uma chave? Foi testado apagando um item?
3. O aviso sai antes ou depois da gravação? A consulta passa por réplica?
4. O que o programa faz com trinta respostas 404 em dez minutos?
5. Dois leitores podem tratar a mesma entrega ao mesmo tempo?
6. O endereço de mudanças vence em quanto tempo, e o que acontece com os apagados na recarga?
7. O teto tem dono, motivo e regra de mudança? Quem usa consegue ver o consumo?
8. O indicador mede a lista inteira ou os itens que alguém está usando?

**O que nos faria mudar de conselho.** Se a comparação noturna passar um ano sem achar nada, ela pode ficar mais rara. Se o serviço oferecer um endereço de mudanças com exclusões e validade de semanas, ele substitui boa parte dos avisos, e a escuta fica só para quem precisa de segundos. E se a tela puder esperar uma hora, esqueça os avisos: 120 páginas por dia resolvem, com uma peça a menos para alguém acordar de madrugada.
