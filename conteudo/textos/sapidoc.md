# ideia
## O documento é uma coisa, e a história dele é outra
As três partes do IDoc costumam ser desenhadas empilhadas, como andares de um prédio. O desenho esconde uma diferença. Duas partes viajam, e a terceira fica.

::: definicao Um IDoc, para esta aula
Um IDoc é um trio $(C, D, S)$.

- $C$, o **controle**, é um registro só: número do documento, formato, assunto, quem envia, quem recebe.
- $D$, os **dados**, é uma lista ordenada de segmentos. Cada um tem número, nome e, se for o caso, um segmento pai.
- $S$, a **situação**, é uma lista que só cresce. Cada linha diz o que aconteceu e quando.
:::

A documentação da SAP confirma o formato: três tabelas no banco, uma por parte, e o controle igual para todos os tipos. Ela acrescenta que a situação **não segue junto** quando o documento viaja; se alguém precisa dela do outro lado, ela vai em um envio separado [@sapbapiidoc]. Por isso o seu programa não vai achar no arquivo a resposta para "isto já foi lançado?". Quem sabe é quem lançou.

O controle guarda também uma cópia da última situação [@sapbapiidoc]. É cômodo para listar documentos e insuficiente para entender um caso. "Lançado" na capa não conta que ele parou duas vezes antes.

## Um formato feito de letras
Em um IDoc não há número nem data. **Só há caracteres** [@saplib46]. O campo com `5.000` é um texto de cinco letras que alguém combinou de ler como cinco. Quem lê precisa trazer o combinado de fora: qual sinal separa decimais, quantas casas, que unidade.

Cada segmento leva um cabeçalho curto e um campo de até **1.000 letras** com os dados [@saplib46; @msformato]. O nome do segmento diz como fatiar aquelas mil posições. O XML da parte curta é outra roupa para o mesmo corpo: as etiquetas ocupam o lugar das posições.

Dois nomes se confundem. O **tipo de mensagem** diz o assunto, como pedido. O **tipo de IDoc** diz a forma. Uma forma pode servir a mais de um assunto: o exemplo da SAP é o `ORDERS01`, que leva tanto o pedido quanto a confirmação dele [@sapbapiidoc]. Um programa que decide o que fazer olhando só a forma pode separar potes para uma confirmação.

## "Processar uma vez" pode querer dizer três coisas
A frase do título desta aula parece uma só. Ela esconde três promessas, de força crescente.

1. **Receber uma vez.** O transporte não entrega o mesmo envio de novo.
2. **Executar uma vez.** O programa de lançamento não roda de novo para o mesmo documento.
3. **Causar uma vez.** A compra da loja vira um pedido, e só um, haja o que houver no caminho.

O galpão só se importa com a terceira. As duas primeiras são meios, e nenhuma delas a garante.

::: definicao Receptor idempotente
Seja $E$ o estado de quem recebe e $r(E, m)$ o estado depois de tratar a mensagem $m$. O receptor é idempotente se tratar $m$ outra vez, a qualquer momento depois, não muda mais nada que importe: $r(r(E,m),m) \equiv r(E,m)$, e o mesmo com outras mensagens no meio.
:::

O sinal $\equiv$ merece uma leitura. O programa da parte curta anota "repetido, ignorado", então o estado muda. O que não muda é o que importa, os potes. **Escolher o que conta como igual é decisão de negócio**, e deveria estar escrita.

Hohpe e Woolf dão dois caminhos para chegar lá: lembrar o que já se viu, ou formular a mensagem de modo que repeti-la não faça mal, como "o saldo é 110" em vez de "some 10" [@hohpewoolf2003, p. 529, 531]. Um pedido de compra é do segundo tipo só na aparência. "Quero 7 potes" pode ser a mesma vontade dita duas vezes ou duas vontades iguais. A frase não distingue, e é aí que a aula mora.

## Quem deve reconhecer a repetição
A resposta tem mais de quarenta anos. Jerome Saltzer, David Reed e David Clark examinaram funções que se costuma pedir à rede e mostraram que algumas só podem ser completas nas pontas. A supressão de repetidos é um dos exemplos. Mesmo que a rede elimine toda cópia que ela mesma cria, a **aplicação** pode criar uma, ao tentar de novo depois de uma dúvida. Para a rede, as duas são mensagens diferentes [@saltzer1984, p. 6].

É a etiqueta nova da parte curta, descrita em 1984. O integrador que promete entrega única fala a verdade sobre o que vê. A compra repetida com outro número está fora do alcance dele.

O argumento tem um limite que os autores também discutem: fazer parte do trabalho embaixo pode valer por desempenho [@saltzer1984, p. 4]. Um integrador que barra a maioria das repetições poupa o banco de quem recebe. Ele ajuda. Não substitui.

## O que fica com as aulas vizinhas
A chave de repetição em uma API está em [aula:idem]. O publicador que não perde avisos está em [aula:outbox], e a fila do que falhou, em [aula:dlq]. Escolher entre RFC, IDoc, OData e evento foi a aula anterior, [aula:sapinterface]. Aqui fica o documento: ler a forma, a árvore e a história, e decidir que igualdade protege o galpão.

# imagine
## O que o laboratório sabe e a etiqueta não diz
O tubo de sangue mostra bem as três partes. Também mostra o limite de cada uma.

A etiqueta nova no mesmo sangue engana a esteira, e não engana uma pessoa que lê o pedido médico: mesma paciente, mesmo exame, colhidos com dez minutos de diferença. Ela desconfia. **Desconfiar** é o que falta ao programa, e a parte "Quebre de propósito" o ensina a fazer isso com custo.

A analogia falha em um ponto. Dois tubos da mesma pessoa, no mesmo dia, podem ser corretos: uma curva de glicose pede vários. O laboratório sabe porque o pedido médico diz "curva". Na loja, quem compra 7 potes na segunda e 7 na segunda à tarde não escreve o motivo.

# preveja
## Um ponto vale três zeros
Quem respondeu 7.000 leu `5.000` com os olhos do Brasil. Não foi distração; foi o combinado errado, trazido de fora. O mesmo erro, no sentido contrário, transforma cinco mil potes em cinco.

O perigo é que nenhum dos dois falha. `float("5.000")` devolve 5.0 com a mesma confiança nas duas situações. Uma defesa barata usa o que o negócio sabe: qual foi a maior quantidade desse item em um ano? Um valor mil vezes maior ou mil vezes menor que o costume não é prova de erro. É motivo para uma pessoa olhar antes do caminhão.

## "Eletrônico repete menos"
É uma previsão quase universal: trocar papel por sistema acaba com o pedido em dobro. Um hospital mediu.

Tosha Wetterneck e colegas contaram prescrições repetidas em duas unidades de terapia intensiva, antes e depois da prescrição eletrônica, em perto de 4 mil pacientes-dia de cada lado. O sistema novo tinha até **alerta de duplicidade**. As repetições passaram de **48 para 167** [@wetterneck2011]. Entre os fatores apontados: duas pessoas prescrevendo com minutos de diferença, troca de turno, tela em que não se via o que já estava pedido, e alerta que tocava tanto por engano que perdia o valor.

É um hospital só, comparado antes e depois, e lemos o resumo. Prescrição não é pedido de mel. O que atravessa é o mecanismo: o sistema tornou **repetir** tão rápido quanto pedir, e o aviso de repetição virou ruído.

## "Se o número é único, não há repetição"
O número do documento é único porque quem o cria não o usa duas vezes. Isso garante que dois documentos nunca terão o mesmo número. Não garante o contrário, que duas **intenções** nunca terão dois números, nem que uma intenção terá um só. A parte "Linha a linha" mostra onde cada número falha.

# rodar
## Cortar na coluna certa
Antes do XML, o IDoc viajava como linhas de texto em posição fixa, e muitos ainda viajam. A SAP publicou a lista de campos do registro de dados, com o tamanho de cada um [@sapforma46]. O programa monta e lê uma linha com essas larguras.

```python rodar
LARGURAS = [
    ("tabela", 10),
    ("mandante", 3),
    ("documento", 16),
    ("numero", 6),
    ("segmento", 10),
    ("pai", 6),
    ("nivel", 2),
    ("vazio", 2),
    ("dados", 1000),
]


def escrever(**campos):
    return "".join(str(campos.get(nome, "")).ljust(tamanho) for nome, tamanho in LARGURAS)


def ler(linha):
    registro, inicio = {}, 0
    for nome, tamanho in LARGURAS:
        registro[nome] = linha[inicio : inicio + tamanho].strip()
        inicio += tamanho
    return registro


linha = escrever(
    mandante="100",
    documento="0001".zfill(16),
    numero="000003",
    segmento="E1EDP01",
    pai="000001",
    nivel="02",
    dados="000010   5.000",
)
r = ler(linha)
antes = len(linha) - 1000
print(len(linha), "posições; os dados começam na", antes + 1)
print(r["segmento"], "| item", r["dados"][:6], "| pai", r["pai"])
torta = linha[1:]
print("sem a primeira letra:", ler(torta)["segmento"])
```

São 55 posições de cabeçalho e 1.000 de dados. A última linha é a lição: uma letra a menos no começo, e **tudo** anda uma casa. O segmento vira `1EDP01   0`, um nome que não existe, e isso é sorte. Entre dois campos de algarismos encostados, a mesma falta passa um algarismo de um para o outro. O resultado ainda é um número, e ninguém reclama.

Daí duas regras. Confira o tamanho da linha antes de fatiar. E desconfie de quem "limpa espaços" no caminho: em posição fixa, espaço é dado. A Microsoft avisa, na documentação do conector dela, que o SAP manda o registro **sem** completar os 1.000 espaços do fim [@mslogic]. Uma linha curta pode estar perfeita. Uma linha comprida demais nunca está.

::: limite As larguras mudam com a versão
A lista usada aqui é da documentação de uma versão antiga, a 4.6C, e repete a de uma versão mais nova de outro produto. Há mais de um desenho de registro em uso; nomes de segmento, por exemplo, ficaram mais compridos na versão 4 [@msformato]. No trabalho, peça a descrição do formato do **seu** parceiro e guarde-a junto do programa.
:::

## A árvore aparece por dois caminhos
O item 10 tem um prazo de entrega. O item 20 também. No arquivo, são cinco linhas em fila. Quem diz que o segundo prazo é do item 20?

O registro responde de duas maneiras: traz o **nível** do segmento e o **número do pai**. A documentação os descreve e avisa que nenhum dos dois é obrigatório na entrada [@sapforma46]. Parece redundância. É uma conferência de graça.

::: teorema Só com o nível dá para reconstruir a árvore
Considere uma lista de segmentos em que cada pai vem antes dos filhos, e os descendentes de um segmento vêm todos logo depois dele. Se o primeiro nível é 1 e o nível nunca sobe mais de um por vez, existe uma única floresta com esses níveis. O pai de cada segmento de nível $n > 1$ é o último segmento anterior de nível $n-1$.
:::
::: demonstracao
Tome um segmento $x$ de nível $n > 1$. O pai dele tem nível $n-1$ e vem antes. Seja $p$ o último segmento de nível $n-1$ antes de $x$. Suponha que o pai fosse outro, $q$, anterior a $p$. Os descendentes de $q$ formam um bloco contínuo que começa logo depois de $q$ e inclui $x$, então inclui $p$, que está entre os dois. Mas $p$ tem o mesmo nível de $q$, e um descendente tem nível maior. Contradição. Logo o pai é $p$, e a árvore é única.

$p$ existe: o nível começa em 1 e sobe de um em um, então, para chegar a $n$, a lista passou por $n-1$.
:::

```python rodar
def pais_pelo_nivel(segmentos):
    ultimo, pais = {0: 0}, {}
    for numero, nome, nivel, _ in segmentos:
        if nivel - 1 not in ultimo:
            raise ValueError(f"{nome} {numero}: pulou um nível")
        pais[numero] = ultimo[nivel - 1]
        ultimo = {n: s for n, s in ultimo.items() if n < nivel}
        ultimo[nivel] = numero
    return pais


# número, nome, nível, pai declarado
pedido = [
    (1, "cabeçalho", 1, 0),
    (2, "item 10", 2, 1),
    (3, "prazo", 3, 2),
    (4, "item 20", 2, 1),
    (5, "prazo", 3, 2),
]
calculado = pais_pelo_nivel(pedido)
for numero, nome, nivel, declarado in pedido:
    certo = calculado[numero] == declarado
    print(
        "   " * nivel + nome,
        "" if certo else f"<- diz ser filho de {declarado}, está debaixo de {calculado[numero]}",
    )
```

O último prazo diz ser do item 10 e está debaixo do item 20. Um dos dois erros aconteceu: alguém copiou a linha e esqueceu de trocar o pai, ou alguém mudou a linha de lugar. O programa não sabe qual. Ele sabe que **não deve escolher**. Se o prazo do item 10 é amanhã e o do item 20 é na semana que vem, a escolha errada atrasa a loja.

```svg alt="Cinco segmentos em árvore; o quinto, um prazo, está debaixo do item 20, e uma seta tracejada diz que o pai dele é o item 10" legenda="Linha cheia: a árvore pelos níveis. Linha tracejada: o pai que o segmento 5 declara. As duas discordam, e o documento para."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M34 48V175H60" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M34 79H60" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M80 96V127H106" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M80 192V223H106" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="14" y="14" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="79" y="36" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">1 cabeçalho</text><rect x="60" y="62" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="125" y="84" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">2 item 10</text><rect x="106" y="110" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">3 prazo</text><rect x="60" y="158" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="125" y="180" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">4 item 20</text><rect x="106" y="206" width="130" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="171" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">5 prazo</text><path d="M236 223H268V79H194" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M202 73l-8 6l8 6" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="278" y="140" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">diz ser</text><text x="278" y="160" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">filho do 2</text><text x="278" y="206" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="400">está</text><text x="278" y="226" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="400">debaixo do 4</text></svg>
```

## O que a forma garante e o que ela não vê
A documentação da SAP dá um exemplo de definição de tipo: um cabeçalho; depois um ou mais itens; cada item com 1 a 99 subitens e, opcionalmente, até 9.999 textos; no fim, um segmento de fecho [@saplib46]. Isso é uma gramática. Uma letra por segmento, e ela cabe em uma expressão regular.

```python rodar
import re

letra = {"cabeçalho": "C", "item": "I", "subitem": "S", "texto": "T", "fecho": "F"}
forma = re.compile(r"C(IS{1,99}T{0,9999})+F")


def confere(nomes):
    texto = "".join(letra[n] for n in nomes)
    return bool(forma.fullmatch(texto))


bom = ["cabeçalho", "item", "subitem", "texto", "item", "subitem", "fecho"]
casos = {
    "completo": bom,
    "texto antes do subitem": ["cabeçalho", "item", "texto", "subitem", "fecho"],
    "sem o fecho": bom[:-1],
    "um item inteiro a menos": bom[:4] + bom[-1:],
}
for nome, nomes in casos.items():
    resposta = "passa" if confere(nomes) else "recusado"
    print(f"{nome:<25}", resposta)
```

A quarta linha é a que assusta. O documento perdeu um item inteiro, e a conferência **passa**.

::: teorema Nenhuma conferência de forma percebe um item que sumiu
Se a definição do tipo aceita $k$ itens e também aceita $k-1$, então nenhum programa que olhe só a forma distingue um documento de $k-1$ itens de um documento de $k$ itens que perdeu um pelo caminho.
:::
::: demonstracao
Os dois são a mesma sequência de segmentos. Um programa que só olha a sequência dá a mesma resposta às duas.
:::

A demonstração tem duas linhas, e a consequência é grande. A conferência de sintaxe do SAP existe e é ligada parceiro por parceiro [@sapbapiidoc; @saperro46]. Ligada, ela pega o segmento que falta na forma. Não pega o pote que falta no pedido.

O remédio é informação a mais, posta por quem envia: um total no fecho, com o número de itens e a soma das quantidades. Quem recebe refaz a conta. O fecho do exemplo da SAP serve justamente para acumular.

Murata, Lee, Mani e Kawaguchi estudaram as linguagens que descrevem documentos XML e as separaram em classes, conforme o quanto conseguem exigir. Na classe mais restrita, cada nome de elemento tem **uma** definição só, em qualquer lugar da árvore. O preço é não poder dizer "o texto dentro do item é diferente do texto dentro do cabeçalho". O ganho é que cada documento tem uma única interpretação, e a conferência se faz em uma passada [@murata2005, p. 6-7, 18 do manuscrito]. Um tipo de IDoc em que cada segmento tem um desenho só fica nessa classe. Essa ligação é da aula.

# linhas
## Que igualdade reconhece uma compra
A linha 11 pergunta "esse número já passou por aqui?". Há pelo menos quatro números candidatos, e cada um responde a uma pergunta diferente.

| Chave | Quem a cria | O que ela identifica |
|---|---|---|
| número do envio (transação) | o programa que transmite | uma tentativa de entrega |
| `DOCNUM` | o sistema que gera o IDoc | um documento |
| parceiro mais `BELNR` | a pessoa ou o sistema que compra | uma compra |
| resumo do conteúdo | quem recebe | um texto igual |

Para comparar chaves, dá para dizer com exatidão o que é acertar. Cada chegada $x$ nasceu de uma compra de verdade, $v(x)$. Uma chave é uma função $k(x)$. O programa lança a primeira chegada de cada valor de $k$ e ignora as outras.

::: teorema As duas metades de uma boa chave
Para qualquer conjunto de chegadas, em qualquer ordem:

(a) o programa nunca lança a mesma compra duas vezes se e somente se $v(x)=v(y)$ implica $k(x)=k(y)$;

(b) o programa nunca perde uma compra se e somente se $k(x)=k(y)$ implica $v(x)=v(y)$.
:::
::: demonstracao
(a) Se a mesma compra sempre tem a mesma chave, a segunda chegada dela encontra a chave vista e é ignorada. No sentido contrário, se duas chegadas têm a mesma compra e chaves diferentes, a sequência $x, y$ lança as duas.

(b) Suponha que chave igual implique compra igual. Se $y$ foi ignorada, houve antes uma $x$ lançada com a mesma chave, logo da mesma compra, e a compra não se perdeu. No sentido contrário, se $x$ e $y$ têm a mesma chave e compras diferentes, a sequência $x, y$ perde a compra de $y$.
:::

Uma chave **fina** demais, que separa o que é igual, lança em dobro. Uma chave **grossa** demais, que junta o que é diferente, perde compra. Só acerta sempre a que separa exatamente como as compras se separam.

```python rodar
# (envio, documento, pedido, conteúdo, compra de verdade)
chegadas = [
    ("t1", "0001", "PED-77", "7 potes", "A"),
    ("t1", "0001", "PED-77", "7 potes", "A"),  # reenvio técnico
    ("t2", "0002", "PED-77", "7 potes", "A"),  # refeito do zero
    ("t3", "0003", "PED-78", "7 potes", "B"),  # outra compra
    ("t4", "0004", "PED-79", "9 potes", "C"),
]
chaves = {"envio": 0, "documento": 1, "pedido": 2, "conteúdo": 3}
print("chave        lança  em dobro  compras perdidas")
for nome, coluna in chaves.items():
    vistos, lancadas = set(), []
    for chegada in chegadas:
        if chegada[coluna] not in vistos:
            vistos.add(chegada[coluna])
            lancadas.append(chegada[4])
    dobro = len(lancadas) - len(set(lancadas))
    perdidas = len({c[4] for c in chegadas} - set(lancadas))
    print(f"{nome:<11}{len(lancadas):>7}{dobro:>10}{perdidas:>18}")
```

Envio e documento são finos: cada um lança uma compra em dobro. O conteúdo é grosso: some com a compra B, que era uma segunda compra de 7 potes. O número do pedido acerta nos dois lados, **neste conjunto**. Ele continua certo enquanto o parceiro não reusar números e cada mudança vier com outro sinal. As duas condições estão no bloco de arquitetura da parte curta, e agora têm nome: a primeira protege a metade (b), e a segunda, também.

```svg alt="Cinco chegadas, três da compra A, uma de B e uma de C; a chave documento separa A em dois grupos, a chave pedido forma três grupos certos e a chave conteúdo junta A e B" legenda="Cada caixa é um valor da chave, e só a primeira bolinha da caixa é lançada. Procure letra igual em caixas diferentes e letras diferentes na mesma caixa."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">documento</text><text x="386" y="28" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">fina: lança A em dobro</text><rect x="14" y="38" width="144" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="164" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="239" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="48" cy="58" r="14" fill="#6aaeff"/><text x="48" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="58" r="14" fill="#6aaeff"/><text x="123" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="58" r="14" fill="#6aaeff"/><text x="198" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="58" r="14" fill="#facc15"/><text x="273" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="58" r="14" fill="#c084fc"/><text x="348" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text><text x="14" y="108" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">pedido</text><text x="386" y="108" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">acerta</text><rect x="14" y="118" width="219" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="239" y="118" width="69" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="314" y="118" width="69" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="138" r="14" fill="#6aaeff"/><text x="48" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="138" r="14" fill="#6aaeff"/><text x="123" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="138" r="14" fill="#6aaeff"/><text x="198" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="138" r="14" fill="#facc15"/><text x="273" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="138" r="14" fill="#c084fc"/><text x="348" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text><text x="14" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">conteúdo</text><text x="386" y="188" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">grossa: perde B</text><rect x="14" y="198" width="294" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="198" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="48" cy="218" r="14" fill="#6aaeff"/><text x="48" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="218" r="14" fill="#6aaeff"/><text x="123" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="218" r="14" fill="#6aaeff"/><text x="198" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="218" r="14" fill="#facc15"/><text x="273" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="218" r="14" fill="#c084fc"/><text x="348" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text></svg>
```

O resumo do conteúdo tem um uso bom: comparar duas chegadas **da mesma compra**. Chave igual e conteúdo igual é repetição. Chave igual e conteúdo diferente é mudança ou engano, e pede uma pessoa. É o que faz o conserto da parte curta.

::: debate Usar o número do pedido como chave é boa ideia?
Hohpe e Woolf desaconselham. O exemplo deles: um dia o negócio passa a aceitar alterações, que chegam com o **mesmo** número de pedido. A chave que protegia de repetição passa a barrar mudanças verdadeiras. Um campo só, dizem, não deveria ter dois significados [@hohpewoolf2003, p. 530-531].

A documentação do integrador da SAP faz o contrário em um dos cenários: quando o protocolo não traz identificador, manda derivá-lo de um número do negócio, como a referência da reserva, supondo que ele seja único [@sapduplica].

As duas posições cabem juntas se cada chave ficar com o seu papel. O número do envio reconhece a tentativa. O número do pedido reconhece a compra. Uma versão, ou a data da mudança, diz qual conteúdo vale. O erro que Hohpe e Woolf apontam é economizar a terceira.
:::

## "Antes do efeito" quer dizer na mesma transação
A linha 15 avisa: se o programa cair entre somar e anotar, o efeito existe e a anotação não. Inverter a ordem troca o defeito: anota, cai, e a compra se perde como "já vista". Não há ordem boa. As duas coisas precisam acontecer juntas.

O programa usa um banco de verdade, o SQLite, que vem com o Python. A chave única fica **no banco**, e a queda é provocada.

```python rodar
import sqlite3


def banco():
    b = sqlite3.connect(":memory:", isolation_level=None)
    b.execute("create table compra (parceiro, pedido, potes, unique (parceiro, pedido))")
    b.execute("create table separar (pedido, potes)")
    return b


def lancar(b, parceiro, pedido, potes, cai=False):
    b.execute("begin")
    try:
        b.execute("insert into compra values (?, ?, ?)", (parceiro, pedido, potes))
        if cai:
            raise RuntimeError("queda")
        b.execute("insert into separar values (?, ?)", (pedido, potes))
        b.execute("commit")
        return "lançado"
    except sqlite3.IntegrityError:
        b.execute("rollback")
        return "já existe"
    except RuntimeError:
        b.execute("rollback")
        return "caiu, nada ficou"


b = banco()
print(lancar(b, "REDE", "PED-77", 7, cai=True))
print(lancar(b, "REDE", "PED-77", 7))
print(lancar(b, "REDE", "PED-77", 7))
print("potes:", b.execute("select sum(potes) from separar").fetchone()[0])
```

A primeira tentativa cai depois de anotar e antes de separar. Desfazer a transação leva a anotação junto, e a segunda tentativa funciona. A terceira bate na regra de unicidade. Repare que o programa não pergunta "já existe?" antes de gravar. Ele tenta gravar e deixa o banco responder. Com duas cópias do programa rodando ao mesmo tempo, a pergunta feita antes pode receber "não" nas duas; a regra do banco aceita uma só. Por que isso acontece está em [aula:corrida].

A documentação do integrador da SAP diz o mesmo com outras palavras: a conferência de repetidos deve ficar o mais perto possível de quem usa os dados e, de preferência, na mesma transação da gravação. Quando ela fica no meio do caminho, sobra um risco pequeno que não se elimina, o da confirmação perdida [@sapnaoidem]. Ramalingam e Vaswani deram a essa ideia uma forma que se pode provar: definiram o que é ser correto apesar de quedas e pedidos repetidos, e construíram a garantia **sem** coordenação entre bancos, com transações locais [@ramalingam2013]. Lemos o resumo.

## A memória do meio tem prazo e tamanho
Se você usa o integrador, vale ler duas linhas da documentação que mudam o desenho. Quando ele traduz o identificador de origem em um identificador da SAP, guarda essa tradução por **90 dias**. E só considera as **primeiras 120 letras** do identificador de origem [@sapidocadapter]. O programa imita as duas regras.

```python rodar
class Mapa:
    def __init__(self, dias=90, letras=120):
        self.dias, self.letras = dias, letras
        self.guardado, self.proximo = {}, 1

    def destino(self, origem, dia):
        chave = origem[: self.letras]
        numero, desde = self.guardado.get(chave, (None, None))
        if numero is None or dia - desde > self.dias:
            numero = self.proximo
            self.proximo += 1
            self.guardado[chave] = (numero, dia)
        return numero


mapa = Mapa()
print("mesmo pedido, dias 0, 89 e 91:", [mapa.destino("PED-77", dia) for dia in (0, 89, 91)])
endereco = "rede/" + "filial-muito-distante/" * 6
print("dois pedidos, nome comprido:", [mapa.destino(endereco + p, 0) for p in ("PED-1", "PED-2")])
print("com o pedido na frente:", [mapa.destino(p + endereco, 0) for p in ("PED-1/", "PED-2/")])
```

Na primeira linha, um reenvio 91 dias depois ganha identificador novo e deixa de ser repetição. Parece improvável, até alguém reprocessar um arquivo morto para fechar uma auditoria. Na segunda, dois pedidos **diferentes** recebem o mesmo identificador, porque os nomes só diferem depois da letra 120. É a chave grossa do teorema, criada por um limite de tamanho: a segunda compra some.

Ponha a parte que varia no começo, e guarde a sua própria memória por mais tempo do que alguém pode reenviar. A especificação de repetição do OData tira a mesma conclusão pelo outro lado: o servidor que já esqueceu **recusa** o pedido velho em vez de arriscar [@odatarepete, seção 3.1.2]. As anotações da Aroeira duram 400 dias. Depois disso, um documento com data antiga deve parar para uma pessoa, e não passar por novo.

## A mudança verdadeira também chega fora de ordem
A rede pede 7 potes, muda para 12 e cancela. Três documentos do mesmo pedido, que podem chegar em qualquer ordem. O programa testa as seis ordens com três regras.

```python rodar
from itertools import permutations

mudancas = {1: 7, 2: 12, 3: 0}  # versão: potes (3 cancela)


def ultima_que_chega(fila):
    return mudancas[fila[-1]]


def descarta_antiga(fila):
    versao = 0
    for v in fila:
        if v > versao:
            versao = v
    return mudancas[versao]


def espera_a_anterior(fila):
    guardadas, proxima, potes = set(), 1, None
    for v in fila:
        guardadas.add(v)
        while proxima in guardadas:
            potes, proxima = mudancas[proxima], proxima + 1
    return potes, proxima > 3


ordens = list(permutations(mudancas))
print("fica a última que chega:", sum(ultima_que_chega(o) == 0 for o in ordens), "de", 6)
print("descarta a mais velha:  ", sum(descarta_antiga(o) == 0 for o in ordens), "de", 6)
print("espera a anterior:      ", sum(espera_a_anterior(o) == (0, True) for o in ordens), "de", 6)
print("se a versão 2 nunca vier:", descarta_antiga((1, 3)), "ou", espera_a_anterior((1, 3)))
```

Ficar com a última que chega acerta em 2 de 6. As outras duas regras acertam sempre, e **não são equivalentes**. A última linha mostra a diferença: se a versão 2 nunca vier, descartar a antiga termina em zero potes, cancelado. Esperar a anterior fica parada em 7, com a versão 3 guardada.

O SAP oferece as duas, com nomes próprios. Na ordenação por documento, cada um leva uma marca de tempo, e a função de lançamento pode recusar o que for mais velho do que o já processado [@sapserieidoc]. Na ordenação por objeto, cada mensagem recebe um número seguido; se falta um, a seguinte espera com a situação **66** até a anterior ser lançada [@sapserieobjeto].

| Quando o documento traz | Use | Porque |
|---|---|---|
| o estado inteiro ("agora são 12") | descartar a mais velha | a última diz tudo |
| uma diferença ("mais 5") | esperar a anterior | pular uma erra a conta |

Descartar a mais velha tem uma falha silenciosa: ninguém fica sabendo que a versão 2 existiu. Esperar tem uma falha barulhenta: tudo atrás dela para. A segunda costuma ser melhor para dinheiro e pior para a doca às 7h.

## O tamanho do canal decide o tamanho do estrago
Esperar o anterior obriga a responder: anterior **de quê**? Do mesmo pedido, da mesma loja, do parceiro inteiro? A documentação chama esse agrupamento de canal: dentro dele, a ordem vale; entre canais, não [@sapserieobjeto].

::: teorema Quantos entram antes do primeiro tropeço
Em um canal com $n$ documentos, cada um falha com chance $f$, independente dos outros, e quem vem depois de uma falha espera. O número médio de lançados é $(1-f)\,\dfrac{1-(1-f)^n}{f}$, e nunca passa de $(1-f)/f$, por maior que seja $n$.
:::
::: demonstracao
O documento $i$ entra se ele e os $i-1$ anteriores não falharem, o que tem chance $(1-f)^i$. A média de lançados é a soma dessas chances, de $i=1$ até $n$: uma progressão geométrica de razão $1-f$, que dá a fórmula. Quando $n$ cresce, $(1-f)^n$ vai a zero, e sobra $(1-f)/f$.
:::

```python rodar
def lancados(por_canal, falha):
    certo = 1 - falha
    return certo * (1 - certo**por_canal) / falha


total, falha = 3000, 0.01
print("um canal por     canais  lançados  parados")
for nome, por_canal in [("parceiro", 3000), ("loja", 60), ("pedido", 2)]:
    canais = total / por_canal
    entram = canais * lancados(por_canal, falha)
    print(f"{nome:<13}{canais:>10.0f}{entram:>10.0f}{total - entram:>9.0f}")
```

São 3.000 documentos em uma noite, com 1% de falha. Um canal só para o parceiro inteiro lança em média **99** e para. O mesmo 1%, com um canal por pedido, deixa 45 parados. Ninguém errou o código em nenhum dos casos. Alguém escolheu "por parceiro" porque parecia mais seguro.

A regra: o canal é o **menor** grupo dentro do qual a ordem muda o resultado. Para pedidos e suas alterações, é o pedido. O modelo supõe falhas independentes; um cadastro que falta derruba muitos de uma vez e deixa a conta real pior em uns canais e melhor em outros.

## A situação é um diário, e os números têm dono
A parte curta usou nomes. O SAP usa códigos de dois algarismos. Estes são os que as páginas lidas explicam, no sentido de quem **recebe**:

| Código | O que aconteceu | Quem costuma resolver |
|---|---|---|
| 60 | a forma está errada | quem envia: corrige a estrutura e manda outro [@saperro46] |
| 63 | não há combinado com este parceiro | quem mantém os cadastros de parceiros [@saperro46] |
| 64 | recebido, esperando ser processado | ninguém, se for de propósito; alguém, se a tarefa agendada não rodou [@saperro46; @siebelstatus] |
| 66 | espera o documento anterior | quem resolver o anterior [@sapserieobjeto] |
| 51 | a aplicação recusou: em geral, um dado | a área dona do dado [@siebelstatus] |
| 53 | lançado | ninguém [@sapserieobjeto] |

Leia a terceira coluna antes da segunda. Uma tela que mostre "38 documentos com erro" mistura quatro donos. A mesma tela agrupada por código manda cada pilha para uma mesa.

O 64 merece cuidado. Muitas casas mandam guardar tudo primeiro e processar em lotes, porque lançar na hora ocupa os processos do sistema quando chegam muitos juntos [@siebelstatus; @sapagenda]. Aí o 64 é o normal das 22h e é um problema às 6h. **O código é o mesmo; o que muda é a idade.** O alarme precisa olhar as duas coisas.

# quebre
## O "talvez" precisa de uma terceira resposta
O conserto da parte curta reconhece `PED-77` duas vezes. E se a rede refizer o pedido com **outro** número, `PED-81`, com os mesmos itens, vinte minutos depois? Nenhuma chave pega isso. Também pode ser uma segunda compra.

Um programa que só sabe "sim" e "não" vai errar para um dos lados. Em 1969, Ivan Fellegi e Alan Sunter escreveram a teoria de juntar registros que talvez sejam da mesma pessoa, e puseram três decisões na mesa: é o mesmo, não é, e **possível**, que vai para uma pessoa. A regra ótima deles, para taxas de erro fixadas, é a que deixa menos casos no meio [@fellegi1969]. Lemos o resumo.

Com custos, a conta fica curta. Lançar uma repetição custa $D$. Recusar uma compra verdadeira custa $R$. Pedir a alguém que olhe custa $q$. Se a chance de ser repetição é $p$, lançar custa em média $pD$, recusar custa $(1-p)R$, e perguntar custa $q$. Pergunte quando $q/D < p < 1 - q/R$.

```python rodar
dobro = 400  # custo de lançar uma repetição
perda = 250  # custo de recusar uma compra verdadeira
olhar = 12  # custo de uma pessoa conferir


def decidir(p):
    custos = {"lançar": p * dobro, "recusar": (1 - p) * perda, "perguntar": olhar}
    escolha = min(custos, key=custos.get)
    return escolha, custos[escolha]


print(f"abaixo de {olhar / dobro:.1%} lança, acima de {1 - olhar / perda:.1%} recusa")
for p in (0.01, 0.10, 0.60, 0.97):
    escolha, custo = decidir(p)
    print(f"chance de repetição {p:>4.0%}: {escolha:<10}custo médio {custo:.2f}")
```

Os valores são inventados. Com eles, só vale lançar sem olhar se a chance de repetição for menor que 3%. A faixa do meio é larga porque a pergunta é barata. Se a pessoa que confere custasse 160 por caso, a faixa **sumiria**: o limite de baixo passaria o de cima.

De onde sai $p$? Do seu histórico: entre os pares de pedidos com os mesmos itens, do mesmo parceiro, em menos de uma hora, quantos eram repetição? Cinquenta casos olhados à mão já dão uma primeira resposta, melhor do que uma regra de corredor.

Cuidado com a regra larga demais. Hussein Issa procurou pagamentos em dobro em uma empresa de telecomunicações. Comparando data, valor e nome do fornecedor, uma das bases, de 47.683 registros, devolveu **mais de 24 mil** candidatos; foi preciso incluir o número da fatura. Na outra base, a maioria das 168 suspeitas era alarme falso, segundo a empresa [@issa2010, p. 7, 9-10]. São resultados preliminares, ditos assim pelo autor. Eles repetem a lição do hospital: **alarme que toca sempre vira silêncio**.

O hospital também tem um final melhor. Outro grupo, em Nova York, acompanhou prescrições repetidas por 84 semanas. Descobriu que elas vinham mais de pessoas diferentes do que da mesma, e mais de pacotes prontos do que de pedidos avulsos. Mudou os pacotes, o fluxo, o treino e os alertas. A taxa caiu **84,8%** [@forrer2012]. Não foi uma chave melhor. Foi mexer no lugar onde a repetição nascia. Também aqui, só o resumo.

## Reprocessar, editar e reenviar são três botões
Um documento parou. Há três saídas, e a confusão entre elas é uma fábrica de pedidos em dobro.

**Reprocessar** é tentar lançar o **mesmo** documento, depois de consertar algo fora dele: criou-se o cadastro que faltava. O número não muda, a história ganha linhas, e a chave protege.

**Editar** é mudar os dados do documento recebido e lançá-lo. Resolve às 6h da manhã. Cria um pedido que a loja não fez.

**Reenviar** é pedir que quem mandou mande outro. É obrigatório quando a forma está errada: a documentação diz que esses documentos não têm conserto e precisam ser transmitidos de novo [@saperro46]. Vem com outro número, e aí só a chave da compra reconhece os dois.

O acidente típico combina dois. O documento 0001 para, alguém pede reenvio, chega o 0002 e é lançado. Na semana seguinte, uma limpeza reprocessa "tudo o que ficou parado", com o 0001 no meio. A chave da compra segura. Sem ela, o galpão separa de novo um pedido entregue há sete dias.

## A resposta que faltou é metade das repetições
Volte ao começo da parte curta. A rede mandou de novo porque **não recebeu a confirmação**. Toda a aula tratou de quem recebe. Um pedaço do conserto está em responder.

O SAP tem um IDoc para isso, o `SYSTAT01`: ele leva de volta a situação de outros documentos, e as linhas são anotadas no documento original de quem enviou [@sapsystat]. A página traz um detalhe que vale para qualquer desenho. Se nem todas as linhas acharem o seu documento, o próprio aviso fica em situação de erro, e uma pessoa pode corrigir a que número ele se refere. **A confirmação também se perde, também erra de endereço e também precisa de dono.**

Três respostas diferentes cabem ao parceiro, e misturá-las cria repetição:

| Resposta | Quer dizer | Não quer dizer |
|---|---|---|
| "recebi o arquivo" | não precisa mandar de novo | que alguém leu |
| "o documento é válido" | a forma está certa | que haverá entrega |
| "o pedido 77 virou o nosso 5012" | está lançado | que o estoque existe |

Um parceiro que recebe só a primeira vai ligar na manhã seguinte. Se ninguém atender, manda de novo. A terceira, com os dois números lado a lado, é a que acaba com a conversa: dá à loja um nome para perguntar e a você a prova de que a compra 77 já existe.

## O pedido que dizia 2 e queria dizer 24
Todo dia, às 6h10, Dirce abre a lista dos documentos da noite. Ela cuida das vendas da Aroeira há dezenove anos. Às 7h, Cássia começa a separar.

Otávio levou o programa novo para mostrar: controle, dados, situação, chave da compra. No fim, disse com alegria que ninguém mais ia **poder** mexer em documento recebido. A auditoria tinha pedido isso. "Ótimo", respondeu Dirce, e voltou para a mesa dela.

Na primeira semana, o programa lançou tudo sem um erro. Na quinta-feira, onze lojas da rede Sol receberam 2 potes no lugar de 24.

O campo dizia `2.000`. A rede Sol pede em **caixas**, e cada caixa tem doze. Isso não está no documento, não está no contrato e não estava em nenhuma reunião. Estava em Dirce. Todo dia, às 6h10, ela abria os pedidos da Sol, trocava 2 por 24 e lançava. Fazia isso com três parceiros, de três jeitos diferentes, em uns trinta documentos por manhã.

Por que ela não avisou? Lia, colega dela, fez essa pergunta na copa, e não na reunião. A resposta veio em pedaços.

*Ela não sabia que era segredo.* "Todo mundo sabe que a Sol compra em caixa."

*Ela percebeu na hora em que Otávio falou.* "Eu ia dizer que mexo nos documentos, na frente da auditoria?"

*E ela fez uma conta.* A hora das 6h às 7h é hora extra. São R\$ 640 por mês. E, se o programa faz o que ela faz, o que ela faz?

Otávio também não estava errado. Um documento recebido e alterado sem registro é um pedido que a loja não reconhece. Se a Sol disser "eu pedi 2", a Aroeira não tem como mostrar o contrário. A auditoria pediu a coisa certa. Ninguém perguntou o que deixaria de acontecer.

A saída ficou pronta em nove dias, com Dirce e Otávio na mesma mesa das 6h10 às 7h. Eles leram trinta documentos por manhã e escreveram, para cada correção, a **regra** que ela aplicava sem dizer. Deu uma tabela de quatorze linhas: parceiro, item, unidade que ele escreve, fator. O documento continua intocado. O pedido lançado guarda os dois números, o recebido e o convertido, e o nome da regra. A tabela tem uma dona, com nome no cabeçalho: Dirce. Mudança nela passa por Dirce.

Isso tem preço, e nem todo ele tem conserto.

- Dirce **perdeu a hora extra**. Lia propôs ajustar o cargo dela para incluir a tabela e o contato com os parceiros. O pedido foi aceito com três meses de atraso, e nesses três meses faltou dinheiro.
- Três regras não couberam na tabela. "Quando o Ademar, da Sol, está de férias, a substituta pede em unidade." Esses casos param para uma pessoa olhar, que ainda é Dirce, e nas férias dela é Lia.
- A Sol recebeu um pedido formal: escrever a unidade no documento em até 60 dias. Ela respondeu que ia estudar. A Aroeira não tem força para exigir.

### O que se sabe sobre trabalho que ninguém vê
Vincent Blijleven, Florian Hoxha e Monique Jaspers revisaram 62 estudos sobre contornos em prontuários eletrônicos. Entre os motivos encontrados estão a falta de padrão nos dados, a troca de informação que não funciona entre sistemas e a ausência da opção de que a pessoa precisa. Muitos contornos parecem ajudar no momento e põem em risco segurança, qualidade e eficiência [@blijleven2022]. As duas metades descrevem Dirce: ela salvava as entregas da Sol todos os dias, e o registro ficava falso todos os dias.

Lan Cao e Hongwei Zhu olharam um grande fabricante na China, com ERP implantado e considerado um sucesso, e encontraram problemas de dados que persistiam. A leitura deles é a dos acidentes normais: em sistemas complexos e muito ligados entre si, certos defeitos são esperados, e não exceção [@cao2013]. Lemos o resumo. É um caso só, e a tese é forte. Ela serve de aviso contra a frase "depois do projeto, isso acaba".

Karine Ferreira registrou o lado otimista em uma empresa brasileira de alimentos. Quem antes digitava pedidos passou a poder "exercer outras funções" [@ferreira2005, p. 124]. O estudo não diz o que essas pessoas acharam. É uma pergunta que vale fazer antes, e não depois.

::: exercicio Pergunte antes de automatizar
Você vai trocar a conferência manual de notas de um almoxarifado por um programa. Seu Nivaldo confere há doze anos. Escreva o que você diria a ele no primeiro encontro, em até seis frases, e uma pergunta que faça aparecer o que não está escrito.
:::
::: solucao
Uma versão: "Seu Nivaldo, a partir de abril um programa vai fazer a primeira conferência das notas. Antes de ligar, preciso aprender com o senhor, porque o que o senhor corrige hoje não está em manual nenhum. Não vim procurar erro seu, e o que o senhor me contar sobre ajuste feito à mão entra como regra, sem nome. O que muda no seu trabalho ainda não está decidido; quem decide é a Marta, e eu pedi a ela uma resposta até o dia 10. Posso ficar ao seu lado três manhãs?". A pergunta: "me mostre a última nota que o programa teria aceitado e o senhor não aceitou".

**Correção, de 0 a 5.** Diz o que vai mudar e quando (1). Reconhece um saber que falta ao projeto (1). Não promete o que não pode cumprir sobre o emprego, e diz quem decide (2). A pergunta pede um caso, e não uma lista de regras (1). Tire um ponto se prometer sigilo sobre algo que a auditoria precise saber.
:::

**Um degrau acima.** Uma principal passa a pedir, em todo projeto que tira a mão de alguém de um fluxo, uma semana de **sombra**: o programa roda ao lado, sem efeito, e toda diferença entre ele e a pessoa vira uma conversa. As onze lojas teriam aparecido na segunda-feira, em uma lista. Uma diretora nota que Dirce soube do risco na hora e calculou que não valia a pena falar. O que ela aprendeu, em dezenove anos, sobre o que acontece com quem conta?

## Um arquivo pequeno que derruba o leitor
O leitor da parte curta serve para um arquivo seu. O manual do Python avisa sobre documentos vindos de fora: definições que se referem umas às outras podem fazer poucas linhas crescerem até gigabytes na memória. Versões novas da biblioteca que faz o trabalho se protegem; o manual diz a partir de qual, e como conferir a sua [@pythonxml].

A defesa em camadas é curta: limite o tamanho do arquivo antes de abrir, confira a versão, recuse documento que traga definições próprias, porque um IDoc legítimo não precisa delas, e rode o leitor em um processo que possa cair sozinho. O parceiro pode ser honesto e ter sido invadido.

## Onde a nossa imitação mente
- **Um documento por arquivo.** Um arquivo pode trazer muitos. No integrador da SAP, a resposta a um envio com vários traz, em um dos campos, só o número do **primeiro** [@sapidocadapter]. Quem anota só esse perde a trilha dos outros.
- **Uma cópia do programa.** O dicionário `situacoes` mora na memória. Cai o programa, acaba a proteção.
- **`float` para quantidade.** Três décimos somados a seis décimos já não dão nove décimos exatos. Para potes inteiros, não se nota. Para quilos e dinheiro, use `Decimal`.
- **Nenhuma permissão.** Um parceiro que mude `SNDPRN` no arquivo faz pedidos em nome de outro. Quem enviou se confere na ligação, e não no texto.

# agora
## Exercícios, da leitura à prova
::: exercicio De quem é cada pilha
A lista das 6h mostra: 12 documentos em 51 com "cliente não cadastrado na organização de vendas"; 3 em 60; 40 em 64, dos quais 38 com vinte minutos e 2 com nove horas; 1 em 66. Diga quem recebe cada pilha e o que pede.
:::
::: solucao
**Os 12 em 51** vão para quem cuida do cadastro de clientes. Pergunte antes se são 12 clientes ou um cliente com 12 pedidos. Depois do conserto, reprocessar, e não reenviar. **Os 3 em 60** voltam ao parceiro, com o segmento que falta ou sobra: precisam ser mandados de novo. **Os 38 em 64** não têm dono agora: esperam a tarefa agendada. **Os 2 com nove horas** são o verdadeiro alarme: a tarefa rodou e passou por eles, ou eles não estão na seleção dela. Vão para quem mantém o agendamento. **O 1 em 66** espera outro. Ache o anterior, que pode ser um dos 12.
:::

::: exercicio O fecho que confere
Escreva uma conferência para o total que o parceiro manda no fecho: número de itens e soma das quantidades. Mostre um item perdido sendo pego. Depois ache um erro que ela **não** pega.
:::
::: solucao
```python rodar
from decimal import Decimal


def conferir(itens, itens_ditos, soma_dita):
    soma = sum(Decimal(q) for _, q in itens)
    falhas = []
    if len(itens) != itens_ditos:
        falhas.append(f"{len(itens)} itens, o fecho diz {itens_ditos}")
    if soma != Decimal(soma_dita):
        falhas.append(f"soma {soma}, o fecho diz {soma_dita}")
    return falhas or ["confere"]


inteiro = [("10", "5.000"), ("20", "2.000"), ("30", "0.500")]
print(conferir(inteiro, 3, "7.500"))
print(conferir(inteiro[:2], 3, "7.500"))
trocado = [("10", "2.000"), ("20", "5.000"), ("30", "0.500")]
print(conferir(trocado, 3, "7.500"))
```
A segunda linha mostra o item perdido. A terceira **confere** e está errada: as quantidades dos itens 10 e 20 foram trocadas entre si, e a soma é a mesma. Para pegar a troca, o total precisa misturar a quantidade com o item, por exemplo somando o produto dos dois. Mesmo assim haverá trocas que passam: um número só não distingue todos os pedidos possíveis.
:::

::: exercicio A fila que espera
Implemente a regra da situação 66: documentos numerados em sequência, cada um só entra depois do anterior. Rode com a chegada 1, 3, 4, 2, 3, 6 e explique o que sobra parado.
:::
::: solucao
```python rodar
def lancar(chegadas, ultima=0):
    guardadas, diario = {}, []
    for numero in chegadas:
        if numero <= ultima:
            diario.append(f"{numero}: já lançado, ignorado")
            continue
        guardadas[numero] = True
        if numero != ultima + 1:
            diario.append(f"{numero}: espera o {ultima + 1}")
        while ultima + 1 in guardadas:
            ultima += 1
            del guardadas[ultima]
            diario.append(f"{ultima}: lançado")
    return diario, sorted(guardadas)


diario, parados = lancar([1, 3, 4, 2, 3, 6])
print("\n".join(diario))
print("parados no fim:", parados)
```
O 3 e o 4 esperam o 2, e entram juntos quando ele chega. O segundo 3 é repetição: o número seguido também serve de chave, sem lista de vistos, porque lembrar o **último** lançado resume todos os anteriores. O 6 fica parado, e o programa não tem como saber se o 5 está atrasado ou nunca existiu. Só o tempo ou o remetente dizem. Por isso toda fila que espera precisa de um prazo e de alguém para ligar.
:::

::: exercicio Quando a chave precisa do ano
A rede Lua recomeça a numeração em janeiro. A chave é parceiro mais número. (a) Qual metade do teorema falha? (b) A equipe propõe incluir o ano **em que o documento chegou**. Ache um caso em que isso lança em dobro. (c) Proponha melhor.
:::
::: solucao
(a) A metade (b): dois pedidos de anos diferentes têm a mesma chave, e o segundo se perde. (b) `PED-3` chega em 31 de dezembro, às 23h58. A confirmação se perde, e o reenvio chega em 1º de janeiro. A mesma compra ganha duas chaves, e a metade (a) falha. (c) Use o ano da **data do pedido**, que vem no documento e não muda no reenvio. Uma chave só pode ser feita de coisas que o remetente repete igual.
:::

::: exercicio Duas chaves protegem mais que uma?
Um colega sugere recusar uma chegada se o número do documento **ou** o do pedido já foi visto. Outro sugere recusar só se **os dois** já foram vistos. Use o teorema para dizer o que cada regra ganha e perde em relação a usar só o pedido.
:::
::: solucao
Suponha que o número do pedido separe exatamente as compras, e que um número de documento pertença sempre a uma compra só.

**Com "ou":** repetição do pedido já é motivo para recusar, então nada sai em dobro. O documento repetido implica o mesmo pedido, então não acrescenta recusa nenhuma. O resultado é igual a usar só o pedido. Ele só difere se a segunda hipótese falhar: se um parceiro reusar número de documento, o "ou" passa a **perder** compra.

**Com "e":** a etiqueta nova tem documento inédito e passa. É tão fraca quanto usar só o documento contra repetição. Juntar condições com "e" deixa a chave mais fina, e com "ou", mais grossa. Mais chaves não quer dizer mais proteção.
:::

## Um caso de qualificação: a editora e as livrarias
A Editora Ipê, fictícia, recebe pedidos de 40 redes de livrarias, 9.000 documentos por semana. Uma auditoria achou 63 entregas em dobro no semestre. Fatos:

- **TI:** "nosso integrador garante exatamente uma vez". Ele usa o número do envio, e guarda os identificadores por 90 dias.
- **Vendas:** 41 das 63 vieram de três redes, na semana da volta às aulas.
- **Expedição:** "em 15 casos, a segunda entrega foi aceita e paga".
- **Rede Farol:** manda alterações com o mesmo número de pedido, e às vezes o pedido inteiro, às vezes só a diferença.
- **Financeiro:** cada entrega em dobro custa R\$ 180. Uma venda recusada por engano, R\$ 300 em média.
- **Diretoria:** quer "bloquear qualquer pedido igual a outro da mesma semana".

Escreva a recomendação em até uma página e meia.

::: solucao
**O que os fatos dizem juntos.** A frase da TI é verdadeira e responde a outra pergunta: ela vale para o envio, e não para a compra. As 41 em três redes, em uma semana de sistema carregado, combinam com "caiu e refez do zero". É uma hipótese; confirme com cinco documentos de cada rede, comparando número do envio, do documento e do pedido.

**As 15 aceitas e pagas** podem não ser repetição. Podem ser segundas compras de verdade, ou livrarias que ficaram com os livros por educação. Pergunte a cinco. Se forem compras, o problema é menor que 63, e uma regra dura teria perdido 15 vendas, R\$ 4.500, para evitar 48 repetições, R\$ 8.640.

**Recomendação.** Guardar parceiro, número e data do pedido, na mesma transação do lançamento. Conteúdo igual, ignorar e anotar. Conteúdo diferente, parar para uma pessoa. Com a rede Farol, combinar um formato só: sempre o pedido inteiro, com um número de versão. Enquanto não vier, tudo da Farol que repita número para.

**Sobre a ideia da diretoria.** "Igual na mesma semana" é chave grossa: na volta às aulas, a mesma livraria pede o mesmo livro duas vezes porque vendeu tudo. Proponha a versão que ela aceita medir: por quatro semanas, a regra só **marca**, sem bloquear, e alguém conta quantas marcas eram repetição.

**Correção, de 0 a 10.** Separa a garantia do envio da garantia da compra (2). Trata as 15 como dúvida, e não como dado (2). Resolve a Farol por contrato e não só por código (2). Põe a chave na transação do lançamento (1). Faz a conta dos dois erros (2). Dá à diretoria um teste no lugar de um não (1).
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Entre as repetições que chegam a uma empresa, que parte é do transporte, que parte é do sistema que envia e que parte é de uma pessoa que pediu de novo?

**Método.** Pegue 90 dias de documentos recebidos de cinco parceiros. Agrupe os que têm mesmo parceiro e mesmo pedido, e os que têm mesmo parceiro, mesmos itens e menos de 24 horas. Classifique cada par com os quatro números: mesmo envio, mesmo documento, mesmo pedido, só o conteúdo. Ligue para o parceiro em uma amostra de cinquenta.

**Ameaças.** O integrador já removeu repetições que você não vê; peça o registro dele. E a chance de achar cada tipo depende de como a busca foi feita: a de conteúdo acha também compras verdadeiras.

**O que muda no trabalho.** Se a maior parte vier de pessoas, o conserto está na tela de quem compra, como no hospital de Nova York, e não na sua chave.

# lembrar
## O que está provado, o que está documentado e o que é escolha
**Provado aqui.** O nível dos segmentos determina a árvore. Conferir a forma não percebe item perdido. Uma chave evita o dobro quando a compra determina a chave, e evita a perda quando a chave determina a compra. Um canal largo demais para em média depois de $(1-f)/f$ documentos.

**Testado aqui, nas seis ordens.** Quem espera o anterior e quem descarta o mais velho chegam ao mesmo resultado, e discordam quando falta um.

**Documentado pela SAP e por quem se liga a ela.** As três partes e as três tabelas; os tamanhos dos campos; os códigos 51, 53, 60, 63, 64 e 66; os 90 dias e as 120 letras; a recomendação de conferir perto do lançamento. Parte dessas páginas é de versões antigas, a 4.6C entre elas. As ideias continuam; larguras e nomes de tela, confirme na sua versão.

**Escolha da aula.** Os 400 dias, a tabela de quatorze regras, os custos da dúvida. Mude com os seus números.

**Até onde lemos.** Das 27 obras desta parte longa, 5 foram lidas só no resumo: os dois estudos de prescrição repetida, Fellegi e Sunter, Ramalingam e Vaswani, e Cao e Zhu. Não encontramos, nesta busca, estudo que meça com que frequência um IDoc é lançado em dobro em empresas. Os hospitais entraram porque lá alguém contou.

## O debate que continua
**Onde pôr a inteligência: no documento ou em quem lê?** Um documento rico, com versão, total e unidade, protege todos os leitores e exige acordo com quarenta parceiros. Um leitor esperto resolve hoje e guarda regras que só ele conhece, como Dirce. Em quarenta anos de troca eletrônica, os formatos ficaram mais ricos, e as tabelas de exceção não sumiram. A aula aposta em leitor com regras **escritas**, como ponte, e em pedir a melhora do documento com data.

## Problemas em aberto
**Aprender $p$ sem perguntar tanto.** A chance de um par parecido ser repetição muda por parceiro e por época do ano. Um modelo que aprenda com as respostas da pessoa parece natural. A dificuldade é que ela só responde sobre os casos que foram parar; os lançados direto nunca são conferidos, e o modelo aprende com uma amostra torta. Separar ao acaso uma fração pequena dos "certos" para conferir mede esse erro.

**Dizer o que é "o mesmo efeito".** As provas de correção com pedidos repetidos comparam estados do banco [@ramalingam2013]. No galpão, o efeito é um caminhão. Um lançamento desfeito às 6h50 não deixou marca no estoque, e a pessoa que já separou os potes discorda. Como escrever, para um processo inteiro, o que pode ser repetido sem dano?

**Contar o trabalho que some.** Quantas correções silenciosas existem antes de uma automação? A semana de sombra acha as que mudam o resultado. Não acha as que a pessoa faz por telefone, antes de o documento nascer.

## Cinco perguntas para a segunda-feira
1. Que número a nossa conferência de repetidos usa, e o que ele identifica: envio, documento ou compra?
2. A chave e o efeito estão na mesma transação? Mostre a linha.
3. Qual é o documento mais velho parado agora, e quem é o dono dele?
4. Que correções alguém faz à mão toda manhã, e onde está escrito o porquê?
5. Se um parceiro mandasse de novo um arquivo de seis meses atrás, o que aconteceria?
