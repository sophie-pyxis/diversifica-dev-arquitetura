# ideia
## O arquivo é um depoimento, e alguém o assina
A parte curta mostrou um arquivo que confere a si mesmo. Falta dizer o que ele afirma. A norma chama a escrituração fiscal digital de **totalidade das informações** necessárias à apuração dos impostos, e pede que sejam prestadas "sob o enfoque do declarante" [@sinief0209, cláusula primeira, § 1º, e cláusula quarta, § 3º].

As duas ideias juntas têm força. O arquivo promete estar completo. E conta a história do ponto de vista de quem conta. A mesma venda aparece na escrituração do vendedor como saída e na do comprador como entrada, com códigos diferentes, e as duas podem estar certas.

::: definicao Três espécies de campo
Nesta aula, separamos o conteúdo de um arquivo fiscal em três espécies:
1. **transcrito**, o que já existia em um documento: número, data, valor da nota;
2. **classificado**, o que alguém ou uma regra decidiu: o tipo da operação, o tratamento do imposto;
3. **calculado**, o que decorre dos outros: somas, saldos, contagens.
:::

A norma sustenta essa divisão. Ela diz que os registros gravam as informações dos documentos, **além de classificações e ajustes efetuados pelo próprio contribuinte** [@sinief0209, cláusula oitava, parágrafo único]. O nome das três espécies é nosso.

Cada espécie erra de um jeito. O transcrito erra por omissão ou cópia, e uma comparação com a origem pega. O calculado erra por conta, e refazer a conta pega. O classificado erra por julgamento, e nenhum programa que olhe só o arquivo sabe se aquele queijo tinha mesmo direito àquele tratamento. Um conferidor que promete "zero erro" está falando das duas primeiras.

## Uma promessa de 2007 e uma família que cresceu
O SPED foi criado por decreto em janeiro de 2007. Na redação atual, é o instrumento que unifica recepção, validação, armazenamento e autenticação de livros e documentos da escrituração contábil e fiscal, em fluxo único e computadorizado [@decreto6022, art. 2º]. A escrituração do ICMS e do IPI, a EFD ICMS/IPI, veio com obrigatoriedade a partir de janeiro de 2009 [@sinief0209, cláusula terceira].

Ela substituiu livros de papel: entradas, saídas, inventário, apuração dos dois impostos. A lista aumentou desde então. O controle de produção e estoque entrou, e, em setembro de 2025, o livro de movimentação de combustíveis [@sinief0209, cláusula primeira, § 3º]. Leia a estrutura de blocos por aí: cada bloco é um livro que deixou de ser impresso. Isso explica repetições que pareceriam erro de projeto a quem visse só um banco de dados.

O guia prático diz que o objetivo era simplificar processos e reduzir obrigações [@guia325, p. 2]. Se isso aconteceu é uma pergunta para a pesquisa, e a parte final volta a ela.

## Vizinhos que se confundem
- **A nota é o acontecimento; a escrituração é o mês.** A NF-e é autorizada uma a uma, antes da saída. A EFD junta tudo depois, por estabelecimento. Veja [aula:nfe].
- **O validador não é o fisco.** O PVA confere estrutura e consistência aritmética e lógica antes do envio [@sinief0209, cláusula décima, § 2º]. O recibo prova que o arquivo chegou. Nenhum dos dois diz que o imposto está certo.
- **Retificar não é complementar.** Retificar troca o arquivo inteiro. Complementar é proibido [@sinief0209, cláusula décima terceira, §§ 1º e 3º].
- **EFD ICMS/IPI não é o SPED todo.** Há arquivos de contabilidade, de contribuições e outros, com regras próprias. E a apuração de IBS, CBS e IS está fora deste [@guia325, p. 7]: [aula:ibscbs].

# imagine
## O que a folha da mudança acerta, e o que ela deixa de fora
A folha acerta no ponto central: quem conta as caixas do caminhão não sabe do violão atrás da porta.

Ela engana em dois pontos.

**Na mudança, a família quer o violão.** Na escrituração, os interesses se misturam. Esquecer uma compra faz a empresa pagar mais. Esquecer uma venda faz pagar menos. Quem confere precisa saber para que lado o esquecimento empurra, porque a reação das pessoas a cada um é diferente.

**Na mudança, só a família tem a lista.** Aqui, cada caixa tem uma segunda lista, na casa de outra pessoa. O fornecedor escriturou a venda que você esqueceu de escriturar como compra. O fisco pode pôr as duas lado a lado. O violão esquecido, neste caso, tem testemunha.

# preveja
## "Passou no validador" parece dizer mais do que diz
A frase é verdadeira e inútil para a pergunta que se costuma fazer. Um teste mostra o tamanho do engano. O ERP tem seis notas. O gerador pode esquecer qualquer combinação delas. Quantos dos arquivos possíveis passam na contagem?

::: experimento Todos os esquecimentos possíveis
```python rodar
from itertools import combinations


def fechar(notas):
    corpo = ["|C001|0|"] + [f"|C100|{n}|" for n in notas]
    return corpo + [f"|C990|{len(corpo) + 1}|"]


def contagem_confere(arquivo):
    return int(arquivo[-1].split("|")[2]) == len(arquivo)


no_erp = [10, 11, 12, 13, 14, 15]
arquivos = [
    fechar(escolha)
    for quantas in range(len(no_erp) + 1)
    for escolha in combinations(no_erp, quantas)
]
aprovados = sum(contagem_confere(a) for a in arquivos)
completos = sum(len(a) == len(no_erp) + 2 for a in arquivos)
print("arquivos possíveis:", len(arquivos))
print("aprovados na contagem:", aprovados)
print("completos:", completos)
```
:::

Passam todos, inclusive o arquivo sem nota nenhuma. A contagem não deu uma nota ruim ao arquivo incompleto. Ela não deu nota.

É tentador concluir que a contagem não serve. Serve para outra coisa, e a próxima parte diz qual.

## "O erro sempre ajuda a empresa"
Este é o palpite de quem olha de fora, e às vezes o de quem dirige: se faltou, foi para pagar menos. A conta mostra que depende do que faltou.

::: experimento Para que lado a falta empurra
Valores e alíquota inventados.
```python rodar
ALIQUOTA = 0.18
vendas = {10: 500, 11: 80, 12: 300}
compras = {901: 200, 902: 150}


def imposto(vendas, compras):
    debito = sum(vendas.values()) * ALIQUOTA
    credito = sum(compras.values()) * ALIQUOTA
    return debito - credito


def sem(notas, numero):
    return {n: v for n, v in notas.items() if n != numero}


certo = imposto(vendas, compras)
print(f"completo:           {certo:7.2f}")
for nome, valor in (
    ("faltou a venda 12", imposto(sem(vendas, 12), compras)),
    ("faltou a compra 902", imposto(vendas, sem(compras, 902))),
):
    print(f"{nome:<20}{valor:7.2f}  ({valor - certo:+.2f})")
```
:::

A venda esquecida diminui o imposto. A compra esquecida aumenta, porque leva embora um crédito.

Quem erra mais para que lado, na vida real? Almunia e colegas tiveram acesso às declarações de imposto sobre valor agregado de Uganda, em que vendedor e comprador informam cada transação. Os dois lados informavam valores diferentes em 79% das vezes. Pela estimativa dos autores, a maioria das empresas errava a seu favor, e **25% erravam contra si mesmas**, de forma sistemática [@almunia2024]. O artigo pergunta, no título, se são empresas estratégicas ou confusas. A resposta é: há as duas.

Uganda não é o Brasil, e lá a nota não era autorizada antes da saída. O que se aproveita é a pergunta. Diante de uma diferença, "quem quis isso?" não deve ser a primeira. A primeira é "para que lado empurra, e em que parte do processo nasce?".

## Três palpites para corrigir
**"Se faltar, mando só a que faltou."** A norma não permite [@sinief0209, cláusula décima terceira, § 3º].

**"Nota cancelada não entra."** Entra, com código de situação próprio, com a chave e sem valores [@guia325, p. 63]. Um conferidor que compara só as válidas vai acusar as canceladas como sobra, e alguém vai apagá-las.

**"O número inutilizado também entra."** Já entrou. A informação deixou de ser obrigatória em dezembro de 2021, e o código foi descontinuado a partir de 2023 [@guia325, p. 63]. A regra tem data, e o filtro escrito em 2019 não sabe disso.

# rodar
## Uma conferência feita depois do filtro não enxerga o filtro
O experimento dos 64 arquivos pode virar uma prova, e ela vale para qualquer tamanho.

::: teorema Fechamento não detecta omissão
Seja $N$ o conjunto de notas da origem e $F$ um filtro qualquer, que deixa passar $F(N) \subseteq N$. Seja $g$ um gerador que escreve as notas recebidas e depois calcula contagens e somas sobre o que escreveu. Seja $V$ um validador que só lê o arquivo e aprova quando contagens e somas conferem. Então $V$ aprova $g(F(N))$ para todo $F$.
:::
::: demonstracao
$V$ refaz, sobre o arquivo, as mesmas contas que $g$ fez sobre o mesmo conteúdo. Contas iguais sobre dados iguais dão resultados iguais, seja qual for o conjunto recebido. Logo $V$ aprova sempre, e a aprovação não depende de $F$. Uma resposta que é a mesma em todos os casos não informa nada sobre qual deles ocorreu.
:::

A prova é da aula e tem um limite declarado: $V$ só lê o arquivo. O PVA real faz muito mais do que contar. Confere tabelas, datas e relações entre registros. Uma nota com um campo impossível cai ali. A nota que não está no arquivo, porém, não oferece campo nenhum para conferir.

O que a contagem protege, então? O caminho **depois** do fechamento: um arquivo cortado na cópia, uma linha apagada por engano em um editor, uma mudança feita à mão. É uma proteção de transporte.

## Cada conferência olha uma parte do caminho
Saltzer, Reed e Clark deram forma a essa ideia em 1984. Eles analisam a transferência de um arquivo entre duas máquinas e mostram que proteger cada trecho é insuficiente: só quem está nas pontas pode dizer se o arquivo chegou certo. As proteções do meio se justificam como ganho de desempenho [@saltzer1984].

Na escrituração, uma ponta é a mercadoria que saiu. A outra é o arquivo entregue. Há pelo menos três trechos entre elas, e três conferências possíveis:

- **por dentro:** o arquivo concorda consigo mesmo;
- **contra o ERP:** o arquivo concorda com o que o sistema sabe;
- **contra o outro lado:** o arquivo concorda com o que o cliente ou o fornecedor tem.

::: experimento Seis defeitos, três conferências
Antes de rodar, escolha uma só conferência para a cooperativa. Depois veja o que ela deixaria passar.
```python rodar
REAL = {10: 500, 11: 80, 12: 300}


def montar(notas, some_linha=False, soma_errada=False):
    linhas = [(n, v) for n, v in sorted(notas.items())]
    total = sum(v for _, v in linhas) + (50 if soma_errada else 0)
    contagem = len(linhas)
    if some_linha:
        linhas = linhas[:-1]
    return linhas, contagem, total


def dentro(arquivo):
    linhas, contagem, total = arquivo
    soma = sum(v for _, v in linhas)
    return len(linhas) != contagem or soma != total


def contra(arquivo, lista):
    return dict(arquivo[0]) != lista


sem_12 = {10: 500, 11: 80}
trocado = {10: 500, 11: 800, 12: 300}
casos = {
    "linha perdida na cópia": (montar(REAL, some_linha=True), REAL, REAL),
    "total digitado à mão": (montar(REAL, soma_errada=True), REAL, REAL),
    "filtro esqueceu a 12": (montar(sem_12), REAL, REAL),
    "valor copiado errado": (montar(trocado), REAL, REAL),
    "ERP já tinha o erro": (montar(trocado), trocado, REAL),
    "carga saiu sem nota": (montar(sem_12), sem_12, sem_12),
}
print(f"{'defeito':<24}{'arquivo':>8}{'ERP':>5}{'cliente':>9}")
for nome, (arquivo, erp, cliente) in casos.items():
    sinais = (dentro(arquivo), contra(arquivo, erp), contra(arquivo, cliente))
    a, b, c = ("viu" if s else "-" for s in sinais)
    print(f"{nome:<24}{a:>8}{b:>5}{c:>9}")
```
Os dados são inventados. "Cliente" é a lista de notas que o comprador recebeu.
:::

Leia por coluna. A conferência por dentro é a única que vê o total alterado, e pega também a linha perdida. A comparação com o ERP pega o filtro e a cópia errada. Só o outro lado vê o erro que já estava no ERP.

Agora leia a última linha. A carga que saiu sem nota não aparece em lugar nenhum. Nenhum dos três documentos sabe dela. Para esse caso é preciso sair do papel.

```svg alt="Quatro trechos em fila: mercadoria, ERP, arquivo e SEFAZ. A contagem cobre o último trecho, o conferidor cobre do ERP ao arquivo, o estoque contado cobre desde a mercadoria" legenda="Cada faixa colorida é uma conferência. O começo da faixa é o primeiro ponto que ela enxerga: o que aconteceu antes dali passa."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="8" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="50" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">carga</text><path d="M94 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="108" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="150" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">ERP</text><path d="M194 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="208" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="250" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">arquivo</text><path d="M294 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="308" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="350" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">SEFAZ</text><path d="M250 62V100" stroke="#c084fc" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="250" cy="100" r="6" fill="#c084fc"/><path d="M250 100H342" stroke="#c084fc" stroke-width="3"/><path d="M340 94L350 100L340 106z" fill="#c084fc"/><text x="346" y="122" fill="#c084fc" font-size="15" text-anchor="end">contagem</text><path d="M150 62V148" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="150" cy="148" r="6" fill="#6aaeff"/><path d="M150 148H342" stroke="#6aaeff" stroke-width="3"/><path d="M340 142L350 148L340 154z" fill="#6aaeff"/><text x="346" y="170" fill="#6aaeff" font-size="15" text-anchor="end">contra o ERP</text><path d="M100 62V196" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="100" cy="196" r="6" fill="#f472b6"/><path d="M100 196H342" stroke="#f472b6" stroke-width="3"/><path d="M340 190L350 196L340 202z" fill="#f472b6"/><text x="346" y="218" fill="#f472b6" font-size="15" text-anchor="end">contra o cliente</text><path d="M50 62V244" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="50" cy="244" r="6" fill="#facc15"/><path d="M50 244H342" stroke="#facc15" stroke-width="3"/><path d="M340 238L350 244L340 250z" fill="#facc15"/><text x="346" y="266" fill="#facc15" font-size="15" text-anchor="end">estoque contado</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M50 66H350"/></circle></svg>
```

## As compras podem ser achadas antes que alguém ligue
O conferidor da aula compara as notas **emitidas**. E as recebidas? A cooperativa só sabe de uma compra quando o papel, o arquivo ou o caminhão chega. O fisco soube antes. Existe um serviço nacional que distribui a cada empresa os documentos de interesse dela que **outros** emitiram [@moc7, Visão Geral, item 5.7].

O desenho desse serviço é uma aula de integração. Cada documento recebe um número sequencial, próprio daquele destinatário e sem lacunas, na ordem em que chegou ao ambiente nacional. A empresa informa o último que tem e recebe um lote de até 50 documentos seguintes. Um buraco na sequência guardada é prova de que algo falhou no caminho, e o serviço permite pedir o número que falta [@moc7, Visão Geral, itens 5.7.4.4 e 5.7.4.5].

Compare com a contagem do começo desta aula. Aquela era feita por quem escreve, depois do filtro. Esta é feita **por quem envia**, na origem. Por isso ela acusa a ausência.

::: experimento O que gravar primeiro
O programa cai uma vez, no lote que contém o 3. Veja o que cada ordem de gravação deixa para trás.
```python rodar
nacional = {1: "nota F1", 2: "nota F2", 3: "cancela F1", 4: "nota F3", 5: "nota F4"}


def lote(ultimo, limite=2):
    novos = [n for n in sorted(nacional) if n > ultimo]
    return novos[:limite]


def baixar(salva_ponteiro_antes):
    guardados, ponteiro, caiu = {}, 0, False
    while novos := lote(ponteiro):
        if salva_ponteiro_antes:
            ponteiro = novos[-1]
        if not caiu and 3 in novos:
            caiu = True
            continue
        for n in novos:
            guardados[n] = nacional[n]
        ponteiro = novos[-1]
    return guardados


for antes in (True, False):
    guardados = baixar(antes)
    faltam = [n for n in range(1, max(guardados) + 1) if n not in guardados]
    ordem = "ponteiro antes" if antes else "documento antes"
    print(f"{ordem:<16} guardou {sorted(guardados)} lacunas {faltam}")
```
Simulação da aula, com lotes de dois documentos.
:::

Guardar o ponteiro antes do documento perde dois. A numeração sem lacunas mostra quais, e o conserto é pedir cada um. Guardar o documento antes evita a perda, ao preço de receber algum duas vezes.

Há um prazo, e ele é curto. Os documentos ficam disponíveis por cerca de três meses, e, quando não há mais nada a buscar, é preciso esperar uma hora antes de perguntar de novo [@moc7, Visão Geral, itens 5.7 e 5.7.4.4]. Quem liga esse serviço no fim do ano não recupera março por essa via. As 14 compras atrasadas da história que vem na próxima parte apareceriam aqui semanas antes do prazo.

## O estoque é a testemunha que não lê notas
Existe uma equação que liga papel e mundo. O guia a escreve para o registro de estoque: o final é o inicial, mais entradas, produção e movimentação interna, menos saídas e consumo [@guia325, registro K200]. Se todos os movimentos foram escriturados, o saldo calculado coincide com a prateleira.

::: exemplo Vinte e quatro queijos
A Serra Miúda começou o mês com 200 queijos. Produziu 1.000 e vendeu 950, segundo as notas. O saldo calculado é 250. A contagem na câmara fria encontrou 226.

Os 24 que faltam podem ter saído sem nota, estragado, sido dados como amostra, contados errado ou produzidos a menos do que se anotou. A equação não diz qual. Ela diz que **algum papel está errado**, coisa que nenhuma das três conferências anteriores conseguiria dizer.
:::

Repare no custo. A contagem de linhas é grátis e instantânea. A comparação com o ERP custa 500 reais por mês no caso da aula. A contagem física para a câmara fria. A ordem barata primeiro, cara depois, faz sentido. Parar na barata porque ela deu "confere" é que não faz.

Que itens contar, e com que frequência, é um problema de amostragem, tratado em [aula:reconciliar]. Aqui importa a consequência legal do registro: a empresa que escritura estoque assina também esse saldo. Quem está obrigado a qual versão do controle de estoque depende de atividade e faturamento, com um calendário de vários anos [@sinief0209, cláusula terceira, § 7º]. Confirme com quem responde pelo fiscal.

# linhas
## A barra vertical é uma fronteira sem escolta
O formato é de uma franqueza rara: campos separados por `|`, uma linha por registro. O guia proíbe a própria barra dentro de um campo de texto, os caracteres não imprimíveis e os espaços na ponta [@guia325, p. 19]. Não há um jeito de "escapar" a barra. Se ela vier no nome do cliente, o registro ganha um campo.

::: experimento Um nome que quebra a linha
```python rodar
def registro(*campos):
    return "|" + "|".join(campos) + "|"


def ler(linha):
    return linha.split("|")[1:-1]


def registro_seguro(*campos):
    for campo in campos:
        if any(ord(c) < 32 or c == "|" for c in campo):
            raise ValueError(f"caractere proibido em {campo!r}")
        if campo != campo.strip():
            raise ValueError(f"espaço na ponta de {campo!r}")
    return registro(*campos)


nome = "LATICÍNIOS ALFA | FILIAL 2"
print(len(ler(registro("0150", "C77", nome, "1058"))), "campos")
for tentativa in (nome, "LATICÍNIOS ALFA "):
    try:
        registro_seguro("0150", "C77", tentativa, "1058")
    except ValueError as erro:
        print(erro)
```
:::

O programa ingênuo escreveu quatro campos, e quem lê encontra cinco. Tudo o que vem depois anda uma casa. Recusar na escrita é melhor do que limpar em silêncio: o nome com barra veio de algum cadastro, e alguém precisa corrigi-lo lá.

Outra regra do mesmo trecho pega quem compara textos. Maiúsculas e minúsculas são consideradas iguais [@guia325, p. 20]. Seu conferidor precisa usar a mesma régua, ou vai acusar diferenças que o fisco não vê.

## O bloco 9 fecha uma conta que inclui a si mesma
O desafio da aula pediu os totais por tipo de registro, inclusive os dos próprios totais. Por que isso não vira um círculo sem fim? Porque o número de linhas depende da **quantidade de tipos**, e não dos valores escritos nelas.

::: demonstracao
Seja $t$ o número de tipos de registro antes do bloco 9. O bloco acrescenta quatro tipos: `9001`, `9900`, `9990` e `9999`. Cada tipo ganha uma linha `9900`, então há $t + 4$ delas. O bloco 9 tem essas linhas, a abertura, o seu fechamento e o fechamento do arquivo: $t + 4 + 3 = t + 7$. Nenhuma dessas contas usa o conteúdo das linhas, só $t$. Logo dá para saber todos os totais antes de escrever.
:::

No exemplo da aula, os tipos eram sete: `0000`, `0001`, `0990`, `C001`, `C100`, `C190` e `C990`. O bloco 9 tem $7 + 7 = 14$ linhas, o número que o programa mostrou.

## O filho sabe quem é o pai pela posição
O `C190` não carrega o número da nota. Ele pertence ao `C100` que veio antes. A ordem das linhas é, portanto, **dado**. Ordenar o arquivo por código, inserir linhas em paralelo ou juntar dois arquivos com uma ferramenta de texto pode trocar filhos de família sem mudar nenhuma contagem.

O resumo tem ainda uma regra de unicidade: dentro da mesma nota, não pode haver dois `C190` com a mesma combinação de tratamento do imposto, tipo de operação e alíquota [@guia325, p. 106]. Quem gera por item precisa agrupar antes de escrever. O programa que soma depois de arredondar cada item pode diferir em centavos do que arredonda no fim. Escolha um dos dois e use o mesmo no conferidor.

## Do resumo da nota ao imposto do mês
A cadeia dos valores continua para cima. O total de débitos do `E110` precisa ser igual à soma do ICMS dos resumos de saída, com exclusões. Ficam de fora, por exemplo, os documentos escriturados fora do prazo, com código 01 [@guia325, registro E110]. O imposto deles se recolhe com acréscimos, à parte [@guia325, p. 5].

Aqui mora um erro caro e discreto. Uma nota de março, achada em maio, entra no arquivo de maio com o código de escrituração fora do prazo. Se o gerador a marcar como regular, todas as somas fecham, e o imposto de março foi para maio sem os acréscimos. É o erro da espécie **classificado**: a conta está perfeita, e o rótulo está errado.

Um conferidor honesto compara, então, quatro coisas por nota, e não só o número: chave, situação, período e valor. A chave do registro `C100` no guia inclui a situação e a chave da nota [@guia325, p. 65]. Use a mesma identidade.

::: experimento Quatro notas de cada lado, e seis achados
As contagens são iguais. Antes de rodar, diga o que você concluiria só com elas.
```python rodar
def conferir(origem, arquivo):
    achados = []
    for chave in sorted(origem.keys() | arquivo.keys()):
        if chave not in arquivo:
            achados.append((chave, "falta no arquivo"))
        elif chave not in origem:
            achados.append((chave, "não existe na origem"))
        else:
            campos = ("situação", "mês", "valor")
            pares = zip(campos, origem[chave], arquivo[chave])
            for campo, certo, escrito in pares:
                if certo != escrito:
                    texto = f"{campo}: {certo} virou {escrito}"
                    achados.append((chave, texto))
    return achados


origem = {
    "A10": ("regular", 5, 500),
    "A11": ("cancelada", 5, 0),
    "A12": ("regular", 5, 300),
    "A13": ("fora do prazo", 3, 90),
}
arquivo = {
    "A10": ("regular", 5, 500),
    "A11": ("regular", 5, 80),
    "A13": ("regular", 5, 90),
    "A77": ("regular", 5, 40),
}
print("notas:", len(origem), "e", len(arquivo))
for chave, achado in conferir(origem, arquivo):
    print(chave, achado)
```
Os dados são inventados. "Fora do prazo" abrevia a escrituração extemporânea.
:::

A lista sai pronta para trabalho porque cada linha diz **o que virou o quê**. A `A11` mostra uma cancelada que voltou à vida com 80 reais. A `A13` mostra a nota de março que perdeu o rótulo. São consertos diferentes, em lugares diferentes do gerador. Um relatório que dissesse "4 divergências" mandaria alguém procurar tudo de novo.

## Dois relógios em um arquivo
O registro `0000` traz a versão do leiaute. Ela decide como ler o resto, como [aula:canonico] discute. A retificação complica: usa-se o leiaute **vigente no período de apuração**, com o programa validador **atualizado na data da transmissão** [@guia325, p. 5].

Pense no que isso exige do ERP. Para corrigir janeiro em abril, ele precisa das regras de janeiro, dos cadastros como eram em janeiro e da nota que faltou. Se o sistema guarda só o endereço atual do cliente, o arquivo retificado conta uma história que não aconteceu. O problema tem nome em modelagem: uma data para quando o fato valia e outra para quando foi registrado. Guardar as duas é mais barato do que reconstituir.

## A janela da correção sem autorização
O prazo da norma é o quinto dia do mês seguinte, e o estado pode mudá-lo [@sinief0209, cláusula décima segunda]. A retificação livre vai até o último dia do terceiro mês seguinte ao da apuração [@sinief0209, cláusula décima terceira, II].

::: experimento Datas que o programa calcula
O primeiro caso é o exemplo do próprio guia, para conferir a conta. O prazo de entrega usa a regra geral. Troque `dia_da_entrega` pelo do seu estado.
```python rodar
from calendar import monthrange
from datetime import date


def soma_meses(ano, mes, quantos):
    indice = ano * 12 + (mes - 1) + quantos
    return indice // 12, indice % 12 + 1


def janelas(ano, mes, dia_da_entrega=5):
    entrega = date(*soma_meses(ano, mes, 1), dia_da_entrega)
    a, m = soma_meses(ano, mes, 3)
    livre = date(a, m, monthrange(a, m)[1])
    return entrega, livre


for ano, mes in ((2013, 1), (2026, 11), (2026, 12)):
    entrega, livre = janelas(ano, mes)
    print(f"{mes:02}/{ano}: entregar até {entrega:%d/%m/%Y}, corrigir até {livre:%d/%m/%Y}")
```
:::

A retificação livre não adia a entrega [@sinief0209, cláusula décima terceira, § 6º]. E ela perde o efeito em alguns casos, como o de período que esteja sob ação fiscal [@sinief0209, cláusula décima terceira, § 7º], salvo se a legislação do estado permitir. Passado o terceiro mês, em regra é preciso autorização, com prova de erro de fato. Os estados podem dispensá-la para o ICMS [@sinief0209, cláusula décima terceira, § 9º].

```svg alt="Linha do tempo de novembro de 2026 a março de 2027: apuração, entrega em 5 de dezembro, correção livre até 28 de fevereiro, e depois só com autorização" legenda="A faixa verde é o espaço em que achar um erro custa trabalho. A amarela, depois dela, é onde custa trabalho e depende de outra pessoa dizer sim. Datas da regra geral."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><path d="M10 78V136" stroke="#475569" stroke-width="2"/><text x="48" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">nov</text><path d="M86 78V136" stroke="#475569" stroke-width="2"/><text x="124" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">dez</text><path d="M162 78V136" stroke="#475569" stroke-width="2"/><text x="200" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">jan</text><path d="M238 78V136" stroke="#475569" stroke-width="2"/><text x="276" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">fev</text><path d="M314 78V136" stroke="#475569" stroke-width="2"/><text x="352" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">mar</text><rect x="12" y="82" width="72" height="50" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="48" y="103" fill="#e6edf3" font-size="15" text-anchor="middle">mês</text><text x="48" y="122" fill="#e6edf3" font-size="15" text-anchor="middle">apurado</text><rect x="98" y="82" width="214" height="50" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="205" y="113" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">corrige sem pedir</text><rect x="316" y="82" width="74" height="50" rx="7" fill="#3d3515" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="353" y="113" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">pede</text><path d="M98 82V46" stroke="#e6edf3" stroke-width="3"/><text x="98" y="36" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">5/12 entrega</text><path d="M314 132V180" stroke="#e6edf3" stroke-width="3"/><text x="386" y="198" fill="#e6edf3" font-size="16" text-anchor="end" font-weight="700">28/2 fim da janela</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M98 140H312"/></circle></svg>
```

O desenho sugere quando rodar o conferidor. Uma vez antes da entrega, claro. E outra **no fim do segundo mês seguinte**, quando já chegaram as notas atrasadas dos fornecedores e ainda sobra tempo para corrigir sem pedir licença. A segunda rodada é recomendação da aula.

# quebre
## O fisco tem a outra metade da conversa
A nota que faltou no seu arquivo costuma existir em outros lugares. Ela foi autorizada e está na base do fisco. O comprador a escriturou como entrada. O que acontece quando a administração compara os dois lados e avisa?

**Uganda, por experimento.** Almunia e outros sortearam 1.235 pares de vendedor e comprador com valores divergentes. Parte recebeu carta, parte não. Entre os avisados, 23,8% das diferenças foram corrigidas. No grupo sem carta, 1,6%. A correção veio quase sempre do vendedor, mesmo quando só o comprador tinha recebido o aviso: alguém ligou para alguém [@almunia2025, p. 3-4].

**Equador, por experiência natural.** Carrillo, Pomeranz e Singhal acompanharam empresas avisadas de receita não declarada. A maioria não respondeu. Quem respondeu aumentou a receita e também os custos declarados, em 96 centavos para cada dólar [@carrillo2017]. O imposto quase não mudou.

As duas histórias ensinam coisas opostas, e as duas valem. A comparação funciona e faz as partes conversarem. E um conferidor que olha **um lado só** da conta empurra o problema para o lado que ninguém olha. Se o painel da cooperativa medir apenas vendas faltantes, as compras vão ficar com os erros. A observação sobre o painel é da aula.

Há ainda o caso em que os dois lados concordam e mentem. No Equador, 4,7% das empresas que poderiam fazê-lo descontaram notas de empresas de fachada em 2015, criadas para vender papel [@carrillo2023, p. 428]. A nota existe, o arquivo a traz, e a mercadoria nunca existiu. É o espelho da carga sem nota: o papel perfeito de um acontecimento falso. Conferir se o **recebimento físico** existe é trabalho de outra área, e o conferidor deveria pedir essa prova para fornecedor novo com valor alto.

## "Passou no validador? Então manda"
Era o último dia do prazo, 16h10. O conferidor novo tinha rodado pela primeira vez na véspera. Dora mandou a mensagem, e a conversa foi esta.

::: exemplo Seis mensagens
**Dora:** Renato, o conferidor achou 17 notas fora do arquivo. Três são vendas em contingência. Quatorze são compras de fornecedor que lançamos tarde. O validador aprova do jeito que está.

**Renato, diretor:** Se o validador aprova, qual é o problema?

**Dora:** Ele não tem como ver nota que não está lá.

**Renato:** Se atrasar tem multa. Manda hoje e a gente retifica depois. Não é para isso que existe retificação?

**Dora:** As três vendas eu consigo pôr em uma hora. As compras precisam da conferência do recebimento, e a Lívia sai às cinco.

**Renato:** Então resolve. Só não me perde o prazo.
:::

Os nomes e os números são inventados. Repare que ninguém propôs fraude. Renato está protegendo a cooperativa de uma multa e acredita, com alguma razão, que a norma prevê correção. Dora está pedindo que ele entenda uma diferença que a frase dela não deixou clara: corrigir o que se **descobre** depois não é o mesmo que entregar sabendo que falta.

O que torna a situação perigosa é a última mensagem. "Então resolve" devolve a decisão para quem tem menos poder e guarda a cobrança para quem tem mais.

O que se sabe sobre esse tipo de pressão? Buttross, Schmelzle e Rao pediram a 168 profissionais de contabilidade gerencial que decidissem sobre uma dedução indevida de despesas. A pressão do superior teve efeito particularmente forte. A gravidade da violação também pesou. O tamanho do valor, não de modo significativo [@buttross2011]. Lemos só o resumo, e é um experimento com membros de uma associação profissional, longe do prazo e do chefe de verdade. Ele sugere que "é pouquinho" não explica o que as pessoas fazem, e que o cargo de quem pede explica bastante.

Volte ao programa que mostrou para que lado a falta empurra. Ele muda a conversa, porque as 17 notas não são iguais.

| Grupo | Efeito no imposto | Dá tempo hoje? |
|---|---|---|
| 3 vendas | faltando, a cooperativa declara menos do que deve | sim, uma hora |
| 14 compras | faltando, a cooperativa paga mais do que deve | não, falta conferir |

Dora respondeu com o quadro e uma frase: "Entrego às 17h30 com as três vendas. As 14 compras ficam de fora hoje porque o recebimento não foi conferido, e entram na retificação até o dia 20. Registro isso no chamado, com a lista, e preciso do seu de acordo por escrito e da opinião do jurídico sobre a entrega com pendência conhecida."

O preço dessa saída é real. A cooperativa paga imposto a mais por alguns dias e gasta horas em um segundo arquivo. Dora fica com fama de complicada naquela tarde. E existe um risco que ela não pode avaliar sozinha: a norma pede a **totalidade** das informações, sem ressalva para o que é desfavorável a quem declara. Entregar com falta conhecida, mesmo contra si, pode gerar penalidade. Por isso o jurídico entra na frase, e não no rodapé. Outra resposta defensável seria atrasar um dia e aceitar a multa. Quem decide é quem responde pela empresa, com a informação completa na mão.

::: limite Quando deixa de ser prazo e vira outra coisa
Se a ordem fosse "deixe as três vendas fora", o assunto mudaria de natureza. A lei trata como crime suprimir ou reduzir tributo omitindo informação às autoridades, ou omitindo operação em livro exigido pela lei fiscal [@lei8137, art. 1º, I e II]. Nesse ponto, não é hora de negociar com habilidade. É hora de não executar, guardar o registro e procurar o canal de integridade, o jurídico ou uma advogada própria. Esta aula não interpreta a lei para o seu caso.
:::

**Um degrau acima.** Renato, meses depois, contou a história em uma reunião como exemplo de equipe que "criou caso no último dia". Quem dirige deveria ler ao contrário. O alarme tocou no último dia porque o conferidor foi ligado na véspera. As compras estavam atrasadas porque o recebimento fecha às cinco e ninguém mede quantas notas ficam para amanhã. E a frase "se o validador aprova" circulava havia anos, sem que alguém a corrigisse na sala em que se decide orçamento. O conselho da cooperativa tem uma pergunta melhor do que "entregamos no prazo?". É "com quantas pendências conhecidas entregamos?". Se a resposta é sempre zero, desconfie do medidor.

## Depois de noventa dias, o silêncio confirma
A consulta das notas recebidas traz às vezes uma surpresa: uma compra que ninguém fez. Pode ser erro de digitação do CNPJ, um fornecedor que trocou de filial, ou alguém usando o nome da cooperativa.

O destinatário pode responder com um evento: confirmar, dizer que a operação não se realizou ou dizer que a desconhece. O prazo é de 90 dias desde a autorização, na redação que vale desde junho de 2026. Era de 180. Passado o prazo sem resposta, considera-se que a operação **ocorreu** [@sinief0705, cláusula décima quinta-C, *caput* e § 6º].

Para quem desenha, é a regra oposta à da nota sem resposta. Lá, o silêncio não quer dizer nada, e a empresa precisa investigar. Aqui, o silêncio tem significado definido pela norma, e contra quem calou. O mesmo sistema precisa de dois tratamentos para a ausência. Uma fila de notas recebidas sem pedido de compra, ordenada pelos dias que faltam, resolve a maior parte. O dono natural dela é quem compra, e não Dora.

## Retificar tudo para mudar uma linha
Substituir o arquivo inteiro parece exagero. Há uma boa razão: um estado só, sem pedaços que precisem ser aplicados em ordem. Quem recebe não tem de adivinhar se o complemento chegou antes do principal. É a mesma escolha que se discute em [aula:reconciliar], entre comparar estados e acompanhar mudanças.

O custo aparece do lado de quem envia. O arquivo novo leva **tudo de novo**, inclusive o que mudou no cadastro desde então. A correção de uma nota pode alterar outras 40 sem ninguém pedir. Por isso, antes de retificar, compare o arquivo novo com o anterior e leia a lista de diferenças. Ela precisa conter o que você quis mudar e nada mais.

::: exemplo Uma linha do registro de retificação
Período: março. Motivo: nota de entrada 4471 ausente. Diferenças esperadas: um `C100`, um `C190`, os totais que dependem deles. Diferenças encontradas: as esperadas e mais 12 participantes com endereço novo. Decisão: voltar os endereços ao que valia em março. Conferido por: duas pessoas.
:::

## O arquivo que ninguém trancou
Um arquivo desses diz para quem a cooperativa vende, por quanto, com que frequência e quanto tem em estoque. Se vende a pessoas, traz documentos delas. O decreto do SPED limita o acesso a usuários definidos, dentro das suas competências, e lembra os sigilos comercial, fiscal e bancário [@decreto6022, art. 4º].

Essas proteções começam **depois** do envio. Antes dele, o arquivo de texto passou por uma pasta compartilhada, pelo computador de Dora, pelo anexo de um e-mail para o contador e pela cópia que o conferidor fez para comparar. O conferidor novo aumentou o número de lugares.

O cuidado é de rotina. Uma pasta com acesso nominal. Comparação feita no servidor, com um relatório que traz a chave e a diferença, e não o arquivo todo. Prazo para apagar cópias de trabalho, sem tocar no arquivo transmitido e no recibo, que precisam ser guardados [@guia325, p. 6]. Quem cuida de dados pessoais na empresa participa dessa lista.

## O conferidor que aprende o erro do gerador
O desenho da aula pede um conferidor **independente**. Independência não é outro programa. É outra fonte e outra regra.

Se o conferidor lê a mesma visão do banco que o gerador usa, e a visão já exclui a contingência, os dois concordam na ausência. Se a mesma pessoa escreveu as duas regras a partir da mesma lista de situações, o esquecimento é um só. Teste assim: **plante um erro**. Retire de propósito uma nota de uma cópia do arquivo, em ambiente de teste, e veja se o conferidor acusa. Faça o mesmo com um valor trocado, uma cancelada e uma nota do mês errado. Um alarme que nunca tocou não provou que funciona.

Quantos erros plantar? Dá para calcular. Se o conferidor pega uma fração $p$ dos erros daquele tipo, a chance de pegar $k$ seguidos é $p^k$. Para poder dizer "pega mais de 90%", queremos que um conferidor de 90% só passasse em todos com chance de até 5%:
$$ 0{,}9^{k} \le 0{,}05 \quad\Longrightarrow\quad k \ge \frac{\ln 0{,}05}{\ln 0{,}9} \approx 28{,}4 $$
São 29 acertos seguidos. Um erro por mês levaria mais de dois anos. Cinco por mês chegam lá em seis meses. A conta supõe erros independentes e parecidos com os reais. Se todos os plantados forem do mesmo jeito, você provou 29 vezes a mesma coisa.

# agora
## Exercícios, do reconhecimento ao desenho
::: exercicio 1. Que espécie de erro é este?
Diga se o campo é transcrito, classificado ou calculado, e qual conferência pegaria o erro: (a) o valor da nota 31 está 1.200,00 no arquivo e 120,00 na nota; (b) o total de débitos do mês tem 50 reais a mais que a soma dos resumos; (c) uma devolução foi escriturada como venda comum.
:::
::: solucao
(a) Transcrito. A comparação com a origem pega, se comparar valor e não só número.

(b) Calculado. A conferência por dentro pega: é só refazer a soma dos resumos.

(c) Classificado. A conferência por dentro não vê, porque as somas fecham. A comparação com o ERP só vê se o ERP estiver certo e o erro tiver nascido no gerador. Se o ERP também chama a devolução de venda, só uma pessoa, ou uma regra que relacione a nota com a venda original, percebe.
:::

::: exercicio 2. A conta que aprovou o conferidor
A decisão da aula: 18 mil reais para construir, 500 por mês, contra seis correções de 40 horas a 120 reais a hora. (a) Que fração das correções o conferidor precisa evitar para se pagar no primeiro ano? (b) E no segundo? (c) A aula deu o conferidor como escolhido. Com esses números, a escolha é óbvia?
:::
::: solucao
(a) O conferidor custa $18.000 + 12 \times 500 = 24.000$. As correções custaram $6 \times 40 \times 120 = 28.800$. A fração é $24.000 / 28.800 \approx 83\%$: precisa evitar cinco das seis.

(b) No segundo ano custa 6.000. A fração cai para $6.000/28.800 \approx 21\%$: evitar duas das seis já paga.

(c) Não. No primeiro ano, a margem é estreita, e um conferidor que pegue só notas faltantes não evita correções por classificação errada. A decisão se sustenta em dois anos ou mais, ou se o risco de multa entrar na conta. Escreva a premissa: "as seis correções foram por nota ausente". A aula diz isso. Se duas tivessem outra causa, o primeiro ano não se pagaria.
:::

::: exercicio 3. Um fechamento que detecta omissão
O teorema da aula diz que o fechamento calculado depois do filtro é cego. Proponha uma mudança mínima no gerador para que o próprio arquivo de trabalho, antes da entrega, acuse a omissão. Diga o que ela ainda não vê.
:::
::: solucao
Contar **antes** do filtro, em outro lugar, e levar o número junto. Por exemplo, um manifesto feito pelo serviço de emissão, no momento da autorização: quantidade, soma dos valores e uma impressão digital do conjunto de chaves. O gerador escreve o arquivo, e o conferidor compara com o manifesto.

O teorema deixa de valer porque a conta agora depende da origem, e não do que passou. O que continua invisível: a nota que o serviço de emissão também não registrou, a carga sem nota e a classificação errada. O manifesto é interno. Ele não vai no arquivo oficial, que tem leiaute fixo.
:::

::: exercicio 4. A mensagem de Dora
Reescreva a primeira mensagem de Dora para que Renato não possa responder "se o validador aprova, qual é o problema?". Máximo de 60 palavras.
:::
::: solucao
Uma versão: "Renato, preciso de uma decisão até as 16h30. O arquivo de hoje omite três vendas, R\$ 8 mil, e declara menos imposto do que devemos. Ponho em uma hora. Omite também 14 compras, que só confiro amanhã. O validador não enxerga ausência. Proponho entregar 17h30 com as vendas e retificar as compras até o dia 20. Você concorda, por escrito?"

De 0 a 5: pede uma decisão com hora; diz o efeito em dinheiro, e não em registros; separa os dois grupos; traz proposta com data; explica o validador em uma frase, sem aula.
:::

## Um caso de qualificação: o mês em que tudo conferia
A Cooperativa Vale do Butiá, fictícia, tem um conferidor que compara, todo mês, as notas autorizadas com o arquivo. Há 14 meses, diferença zero. Em outubro chega um aviso do fisco: nove vendas de agosto constam na escrituração de clientes e não na dela. Somam 61 mil reais.

A investigação encontra três fatos. As nove notas saíram em contingência no mesmo dia. O serviço de emissão as guardou com situação "transmitida depois". O conferidor lê as notas autorizadas da **mesma tabela** que o gerador, com o mesmo filtro. O prazo de retificação livre de agosto vai até 30 de novembro.

O gerente de TI propõe corrigir o filtro nos dois programas e retificar agosto. A contadora quer parar tudo e revisar os 14 meses. O presidente pergunta se o aviso já é uma ação fiscal.

Escreva a recomendação em uma página.

::: solucao
**O que os 14 meses de zero valiam.** Nada sobre contingência. Gerador e conferidor tinham a mesma fonte e o mesmo filtro, e concordavam na ausência. O zero media a coerência entre dois programas, e não a completude.

**A pergunta do presidente vem primeiro.** Se o período estiver sob ação fiscal, a retificação pode não produzir efeito. Um aviso pode ou não ser o começo de uma. Isso é questão jurídica, e o texto do aviso e a lei do estado decidem. Ninguém transmite nada antes da resposta.

**Agosto.** Preparar o arquivo com o leiaute de agosto, comparar com o entregue e esperar que a lista de diferenças tenha as nove notas, seus resumos e os totais dependentes. Prazo: a janela livre fecha em 30 de novembro. Trabalhar com folga de duas semanas.

**Os outros meses.** Não revisar tudo do mesmo jeito. Buscar primeiro, na base do serviço de emissão, toda nota com tipo de emissão em contingência nos 14 meses, e cruzar com os arquivos. É uma consulta, e não 14 revisões. Se ela achar poucas, revisar esses meses. Se achar muitas, a contadora tinha razão.

**O conserto.** Mudar a **fonte** do conferidor, e não só o filtro: a lista de chaves autorizadas obtida do registro de autorizações, sem interpretar a situação interna. E plantar erros de tipos diferentes todo mês.

**O que não se sabe.** Por que a situação "transmitida depois" existe e quem mais a lê. Provavelmente há outros relatórios com o mesmo buraco.

**Critérios, até 10.** Explica por que zero não provava: 3. Põe a questão jurídica antes da transmissão: 2. Limita a revisão por uma consulta que pode ser refutada: 2. Troca a fonte, e não só o filtro: 2. Declara o que não sabe: 1. Quem só corrige o filtro resolve agosto e guarda o próximo susto.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Onde nascem as diferenças entre notas autorizadas e escrituradas: omissão, valor, situação ou período?

**Dado.** De três a cinco empresas voluntárias, 12 meses de chaves autorizadas e de arquivos entregues, sem nome de cliente nem de produto, com termo de confidencialidade.

**Método.** Cruzar por chave, classificar cada diferença por espécie e por sentido do efeito no imposto. Duas pessoas classificam em separado e medem a concordância. Comparar com a fração de 25% de empresas que erravam contra si em Uganda, com o cuidado de que lá a unidade é a empresa, e aqui é a nota.

**Ameaças.** Empresas voluntárias tendem a ser as organizadas. A retificação apaga o erro original: é preciso guardar a primeira versão entregue. E o estudo pode revelar problema fiscal real, então o combinado sobre o que fazer nesse caso vem antes da coleta, com apoio jurídico.

# lembrar
## O SPED ficou mais barato para quem?
O guia fala em simplificar e reduzir obrigações. Lima, Galegale, Arima e Côrtes perguntaram a 20 empresas o que aconteceu de verdade entre 2007 e 2013. O resultado foi aumento dos custos de conformidade, temporários e permanentes, com peso maior nas empresas menores. Para 65% dos entrevistados, um fator crítico foi a permanência de obrigações antigas que a nova já tornava desnecessárias. Os autores viram também sinal de que custo da administração pública migrou para o contribuinte. E a maior parte dos entrevistados ainda achava que o projeto traria mais benefício do que custo à sociedade [@lima2016].

Leia com o limite que os próprios autores declaram: 20 empresas, escolhidas sem sorteio, e dados públicos de gasto de qualidade ruim. Não é um retrato do país. É um motivo para medir.

Do outro lado do balcão, Dantas entrevistou auditores fiscais de Sergipe. No resumo, a tecnologia melhorou o trabalho em parte, com falta de treinamento, de divulgação e de aprimoramento do uso [@dantas2019]. O dado chega completo e nem sempre encontra quem saiba perguntar.

Majolo propôs, em uma dissertação de direito, que essas obrigações passem por análise de impacto regulatório. A exigência é recente na administração federal, e o autor aponta dúvida sobre o seu alcance nos tributos. O argumento é que a análise protege o cidadão e também dá legitimidade ao trabalho do fisco [@majolo2022].

## Por que pedir de novo o que já foi informado?
A venda da Serra Miúda foi autorizada nota a nota. O fisco tem as notas. Por que entregar, no mês seguinte, um arquivo que as repete?

A melhor defesa está no que a nota **não** tem: a entrada vista pelo comprador, os ajustes, o crédito que a empresa entende ter, o estoque. Nisso, o arquivo traz informação nova. A segunda defesa é a redundância: duas fontes que podem discordar são uma conferência.

A crítica também é boa. Para as notas próprias, a repetição é quase cópia, e cada cópia é uma chance de erro. A norma já reconhece isso: desde 2020, o estado pode dispensar no arquivo as informações de operações internas que recebeu por documento eletrônico [@sinief0209, cláusula quarta, § 4º].

::: debate Conferir dois ou receber um?
Quem defende duas fontes lembra que a cópia feita pelo contribuinte revela o que **ele** entende. Quem defende uma só responde que a diferença entre cópias mede, na maior parte, defeito de programa.

A posição desta aula: a redundância vale quando as fontes são independentes e alguém olha a diferença. Sem as duas condições, é só trabalho dobrado. O estudo de Uganda ajuda aqui. Vendedor e comprador informavam cada transação, e a comparação existia no papel. Só mudou o comportamento quando alguém mandou a carta [@almunia2025].
:::

## O que está firme e o que é escolha
| Afirmação | De onde vem |
|---|---|
| Não existe arquivo complementar | norma, lida em 30/12/2026 |
| Fechamento posterior ao filtro não detecta omissão | prova da aula |
| O bloco 9 tem sete linhas a mais que os tipos anteriores | prova da aula, sobre a regra do guia |
| Comparar os dois lados faz corrigir | experimento em Uganda |
| Corrigir um lado pode deslocar o erro | estudo no Equador |
| Conferidor com fonte própria e erro plantado | recomendação da aula |
| Entregar as vendas e deixar as compras para depois | escolha de Dora, com risco a validar |

Das 15 obras desta aula, 3 foram lidas só no resumo, e as demais na íntegra ou nas partes indicadas. Leiaute, prazos, códigos de situação e estados com regra própria **envelhecem**. O guia que lemos já traz campos novos para janeiro de 2027. Confira a versão a cada mês, e deixe a decisão fiscal com quem responde por ela.

## Perguntas em aberto
**Quanto erro nasce na cópia?** Não encontramos, nesta busca, um estudo brasileiro que compare notas autorizadas com a escrituração da mesma empresa. Os estados têm os dois lados. Um estudo com dados anônimos diria se o arquivo mensal acrescenta informação ou ruído.

**Avisar ou punir?** O experimento de Uganda testou cartas. Falta saber se um aviso automático, na hora da entrega e sem ameaça, corrigiria mais entre as empresas confusas do que entre as estratégicas. A dificuldade é distinguir umas das outras antes.

**O que sobra do arquivo com os tributos novos?** O guia deixa IBS, CBS e IS de fora. Durante a convivência dos dois sistemas, a mesma venda alimentará apurações diferentes. Como provar que elas partem do mesmo conjunto de notas é uma pergunta de arquitetura que vai chegar ao seu projeto. Veja [aula:ibscbs].

## O que faria esta aula mudar de conselho
Se o validador oficial passasse a receber a lista de chaves autorizadas e a acusar ausências, boa parte do conferidor próprio perderia a razão. Se o seu estado dispensar as notas próprias, o esforço deve migrar para entradas e estoque. E, se a fonte única da empresa fosse o próprio registro de autorizações, a comparação com o ERP viraria um teste do ERP, e não do arquivo.

## Quatro frases para levar
- Aprovado no validador quer dizer bem formado, e não completo.
- Pergunte para que lado a falta empurra antes de perguntar quem errou.
- Um conferidor que bebe da mesma fonte concorda com o erro.
- Corrigir o que se descobriu depois é diferente de entregar sabendo que falta.
