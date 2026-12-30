# ideia
## A regra fala de nomes no código, e só disso
Martin formula a regra de dependência sobre o código-fonte: nenhum nome declarado em um círculo de fora pode ser mencionado em um círculo de dentro. Ele inclui funções, classes, variáveis e também os formatos de dados criados por um framework [@martin2012]. O enunciado é estreito de propósito. Ele não diz quantos círculos existem nem quantas classes cada fronteira pede.

Para raciocinar com precisão, trate o projeto como um desenho de setas. Cada módulo é um ponto. Há uma seta $u \to v$ quando o código de $u$ cita um nome de $v$.

::: definicao Anéis e regra de dependência
Uma **arrumação em anéis** é uma função $a$ que dá a cada módulo um número inteiro, de 0, o centro, até $k$, a borda. A arrumação **respeita a regra** quando toda seta aponta para dentro ou fica no mesmo anel:

$$ u \to v \;\Longrightarrow\; a(v) \le a(u) $$
:::

Repare em duas permissões. Um módulo pode citar outro do mesmo anel. E pode pular anéis: um framework que cita a entidade diretamente obedece à regra, porque a seta entra. Quem quiser proibir o salto está acrescentando outra regra, a das camadas estritas, assunto de [aula:camadas].

## Três relações que a palavra "depende" mistura
Boa parte da confusão sobre este estilo vem de usar uma palavra para três coisas.

| Relação | Pergunta que ela responde | Exemplo no banco Alameda |
|---|---|---|
| **cita** | o nome aparece no código? | a regra importa `fastapi` |
| **chama** | a execução passa por lá? | a regra pede ao repositório que grave |
| **precisa** | se aquilo estiver errado, meu resultado fica errado? | a aprovação só vale se a gravação der certo |

A terceira é a relação que Parnas definiu, com o nome de "uses", na conferência de 1978. Um programa A usa B quando existem situações em que A só cumpre a própria especificação se houver uma versão correta de B. Ele avisa que usar e chamar se separam nos dois sentidos: há chamada sem uso, e há uso sem chamada, como o programa que depende de um tratador de interrupções que nunca invoca [@parnas1978, p. 268].

**Inverter uma dependência muda a primeira relação e não toca nas outras duas.** Quando a regra de crédito passa a falar com uma porta, ela deixa de citar o SQLite. A execução continua chegando ao SQLite. E, se a especificação diz "aprovar e registrar", a regra continua precisando que o registro funcione. O que mudou é de quem ela precisa: antes, daquele banco; agora, de qualquer coisa que cumpra o contrato da porta. Esta leitura é da aula, a partir da distinção de Parnas. Ela explica por que um projeto com todas as setas certas ainda para quando o banco para. O mecanismo da inversão em si está em [aula:inverter].

## De onde veio, e em que cada autor insiste
O texto de Martin se apresenta como uma síntese. Ele cita a arquitetura hexagonal, a cebola, a DCI e a BCE de Jacobson, e diz que diferem nos detalhes e compartilham o objetivo de separar interesses [@martin2012]. Ler os vizinhos mostra o que a síntese deixou de lado.

| Autor | O que protege | O que diz sobre quantidade | O que diz sobre quando usar |
|---|---|---|---|
| Parnas, 1978 | a possibilidade de tirar ou acrescentar partes | os níveis saem da relação de uso, e podem ser muitos | quando se espera recuperar o custo de projeto nas mudanças [@parnas1978, p. 275] |
| Cockburn, 2005 | a aplicação que roda sem tela e sem banco | prefere duas, três ou quatro portas, e considera isso questão de gosto [@cockburn2005] | quando há mais de um jeito de acionar ou de testar |
| Palermo, 2008 | a regra de negócio contra a troca da tecnologia de dados | camadas em volta de um modelo | sistemas de vida longa ou com comportamento complexo, e **não** sites pequenos [@palermo2008] |
| Martin, 2012 | as políticas contra os mecanismos | quatro círculos são um esquema; pode haver mais | o texto não traz uma condição de uso [@martin2012] |

A linha de Palermo importa para esta aula. O primeiro parágrafo do texto que apresentou a cebola já traz a ressalva de tamanho. O de Martin não a traz. "Sem exagero" recupera uma condição que estava na família desde antes. Parnas foi ainda mais direto: ninguém pode dizer a quem projeta quanta flexibilidade embutir, mas a decisão deve ser consciente, e muitas vezes ela apenas acontece [@parnas1978, p. 275].

Há também uma diferença de motivo. Cockburn justifica a separação por algo que se vê na hora: rodar testes automáticos sem tela nem banco e ligar programas entre si [@cockburn2005]. Palermo a justifica por uma previsão: ele observa que a indústria trocou a forma de acessar dados pelo menos a cada três anos, e conclui que um sistema longevo vai passar por isso [@palermo2008]. O primeiro argumento pode ser conferido hoje no seu projeto. O segundo é uma aposta sobre o futuro. A seção de execução confronta essa aposta com o histórico de milhares de projetos.

## Quem fica dentro: o teste do pedaço que serve sozinho
A regra diz para onde a seta aponta. Falta saber o que merece estar no centro. Parnas oferece um critério mais afiado do que "o que é importante". Ele permite que A use B quando quatro condições valem juntas: A fica mais simples com isso; B não fica muito mais complexo por estar proibido de usar A; existe um pedaço útil do sistema com B e sem A; e não se imagina um pedaço útil com A e sem B [@parnas1978, p. 269].

Aplique ao banco Alameda, com A sendo a página e B a regra de crédito.

1. A página fica mais simples se a regra já existe pronta.
2. A regra não perde nada por ignorar a página.
3. Existe um pedaço útil com a regra e sem a página: o lote da noite.
4. Não há pedaço útil com a página de crédito e sem a regra.

As quatro valem, então a página pode usar a regra. Faça agora a pergunta invertida, "a regra pode usar a página?". A quarta condição falha: o lote é um pedaço útil com a regra e sem a página. **O lote é a evidência.** Sem ele, sem teste isolado e sem outro canal, ninguém consegue apontar o pedaço que serviria sozinho, e a proteção vira hábito.

Na lista de contatos, a mesma pergunta fica sem resposta. O que seria "a regra de contatos sem a página"? Uma cópia de campos. Não existe pedaço útil ali, e por isso os três formatos da primeira versão não protegem nada. Parnas chega à mesma conclusão por outro lado: para quem não se importa com a existência de subconjuntos, diz ele, tanto faz qual hierarquia adotar [@parnas1978, p. 275].

# imagine
## Onde a caixa ajuda e onde ela engana
A analogia acerta no ponto principal: o cuidado é proporcional ao que pode quebrar, e não ao prestígio da embalagem.

Ela engana em três pontos. **Primeiro, a embalagem é igual nos dois sentidos.** Papel e espuma separam a taça da rua e a rua da taça. A regra de dependência tem direção: a página conhece a regra, e a regra não conhece a página. Uma imagem melhor para esse aspecto é o vidro espelhado, pelo qual só um lado vê.

**Segundo, ninguém muda a taça depois de embalada.** O código muda toda semana. Cada camada de papel precisa ser refeita quando a taça ganha um detalhe novo, e é daí que vem o custo que a seção de execução calcula.

**Terceiro, a caixa protege contra pancada, e a regra não.** Se o banco de dados cair, o núcleo limpo cai junto na hora de gravar. A regra protege contra um tipo só de acidente: ter de **reescrever** o centro porque a borda mudou.

# preveja
## A igualdade do resultado esconde a pergunta que importa
A comparação deu `True`, e isso leva muita gente a concluir que as duas versões se equivalem. Elas se equivalem para quem usa. A diferença está em uma tabela que o programa não imprime: o que cada mudança futura vai tocar. Este é o primeiro erro de previsão neste assunto, julgar a estrutura pelo que ela faz hoje.

O segundo erro é o contrário: julgar a estrutura pelo nome que ela recebeu. Abdelmalek e outros analisaram três projetos abertos cuja própria documentação declara seguir clean architecture, com 218, 287 e 34 classes. Em nove rodadas, com três formas de perguntar a um modelo de linguagem, as violações apontadas somaram 319, contando de novo a mesma falha quando ela reaparece em outra rodada. A mais frequente foi marcar com uma anotação do framework uma classe dos anéis de dentro. Em um dos projetos, uma única rodada achou mais de 30 classes de caso de uso com `@Service`, do Spring [@abdelmalek2026]. Pasta com nome de círculo não é círculo.

## Quatro palpites para testar antes de seguir
Anote sua resposta a cada um. As seções seguintes trazem a conta ou o estudo.

- **"Mais anéis protegem mais."** Eles proíbem mais, o que é diferente. A demonstração está na seção das linhas.
- **"O banco de dados é o que mais troca, então é dele que devo me proteger primeiro."** Os históricos de projetos reais apontam para outro lugar.
- **"Injetar dependências reduz o acoplamento medido."** Dois estudos procuraram esse efeito em projetos reais e não o encontraram com significância.
- **"Se o centro não importa nada de fora, ele roda sem nada de fora."** O experimento logo abaixo mostra núcleos que passam em um exame e falham no outro.

# rodar
## A conta das cópias
As três classes iguais têm um preço que dá para escrever. Suponha que um dado atravesse $r$ formatos, cada um com sua classe. Um campo novo pede uma declaração em cada formato e uma linha de conversão entre um e o próximo: $r + (r-1) = 2r - 1$ edições. A versão direta pede 1. O excesso é $2r - 2$. Com $r = 3$, são 4 edições a mais, as mesmas que a resposta da previsão contou: três classes e duas conversões, contra uma linha.

Parnas já apontava o defeito em 1978, ao descrever sistemas montados como uma cadeia de componentes que recebem dados, mudam o formato e passam adiante. Tirar um deles costuma exigir pôr no lugar um programa que **não faz nada além de mudar o formato** [@parnas1978, p. 266].

Agora o outro prato da balança. Sem separação, uma troca de tecnologia obriga a editar todos os lugares que a citam; chame-os de $\ell$. Com separação, a edição fica em um adaptador. A separação evita $\ell - 1$ edições por troca.

::: definicao Ponto de empate da separação
Com $c$ campos novos por ano, $x$ trocas externas por ano, $\ell$ lugares que citariam a tecnologia e $r$ formatos, a separação poupa edições quando

$$ x(\ell - 1) \;>\; c\,(2r - 2) $$

ou seja, quando $\ell > 1 + \dfrac{c\,(2r-2)}{x}$.
:::

O modelo é desta aula, e deliberadamente grosseiro: toda edição custa igual, e o ganho de testar sem banco fica de fora. Os números abaixo são inventados. Contatos ganham 6 campos por ano e só 2 lugares citam o banco. Crédito ganha 4 campos e teria 40 lugares. Nos dois, supomos uma troca por ano.

```python rodar
def copias(campos_novos, formatos):
    return campos_novos * (2 * formatos - 2)


def espalhado(trocas, lugares):
    return trocas * (lugares - 1)


casos = {
    "contatos": dict(campos_novos=6, trocas=1, lugares=2),
    "crédito": dict(campos_novos=4, trocas=1, lugares=40),
}
for nome, c in casos.items():
    evita = espalhado(c["trocas"], c["lugares"])
    for formatos in (2, 3):
        paga = copias(c["campos_novos"], formatos)
        limiar = 1 + paga / c["trocas"]
        print(
            f"{nome}: {formatos} formatos, paga {paga},"
            f" evita {evita},"
            f" empata em {limiar:.0f} lugares"
        )
```

A lista de contatos precisaria de 13 lugares que citam o banco para empatar com dois formatos, e tem 2. O crédito empata com 9 e tem 40. **A mesma técnica é desperdício em um módulo e economia no outro, dentro do mesmo projeto.** É a justificativa numérica da decisão do banco Alameda de manter dois estilos.

```svg alt="Gráfico em que o trabalho evitado sobe em linha reta com o número de lugares e cruza o custo de dois formatos em 9 lugares e o de três formatos em 17" legenda="Eixo vertical: edições por ano no caso do crédito. À direita do ponto, a separação se paga. O terceiro formato empurra o ponto de 9 para 17."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M56 20V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="63.6" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="132.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="208.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="284.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="360.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="48" y="219.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="48" y="131.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="48" y="43.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M63.6 214.0L360.0 42.39999999999998" stroke="#facc15" stroke-width="3.5"/><path d="M56 178.8H380" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M56 143.6H380" stroke="#6aaeff" stroke-width="3" stroke-dasharray="3 5"/><circle cx="124.39999999999999" cy="178.8" r="6" fill="#34d399"/><circle cx="185.2" cy="143.6" r="6" fill="#6aaeff"/><text x="120.39999999999999" y="166.8" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">9</text><text x="179.2" y="131.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">17</text><text x="380" y="197.8" font-size="15" fill="#34d399" text-anchor="end">2 formatos: 8</text><text x="380" y="162.6" font-size="15" fill="#6aaeff" text-anchor="end">3 formatos: 16</text><text x="261.2" y="64.39999999999998" font-size="15" fill="#facc15" text-anchor="end">evita</text><text x="220" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">lugares que citam a tecnologia</text></svg>
```

Leia também a diferença entre as linhas de dois e de três formatos. O terceiro formato dobra o custo e não aumenta em nada o ganho, porque o que evita o espalhamento é a **existência** de uma fronteira. Um segundo objeto de transporte entre o caso de uso e a entidade só se justifica por outro motivo, como esconder um campo secreto da resposta.

## Uma troca por ano? O que os históricos dizem
O modelo depende muito de $x$, e uma troca por ano foi generosidade nossa. Há dados melhores.

- **Teyton e outros** procuraram trocas de biblioteca em 8.600 projetos Java. Cerca de 4% tinham feito alguma. Entre os projetos mais longos ou com mais commits, perto de 10% [@teyton2013, p. 7-8].
- **He e outros** repetiram a pergunta em escala maior, com 17.426 projetos, e chegaram a uma faixa: de 9% com troca confirmada pela mensagem do commit até 29% com troca possível. Entre os projetos maiores, de 20% a 57% [@he2021, p. 483]. Eles criticam o método anterior por definir mal o que é biblioteca semelhante [@he2021, p. 480].
- **Decan, Goeminne e Mens** olharam só para o acesso a banco, em 2.457 projetos. Em 97% dos casos em que duas tecnologias apareceram na vida do projeto, elas **conviveram**. A única migração clara foi de uma forma de mapeamento para a sucessora dela [@decan2017, p. 8, 17].

O que mais troca também surpreende. He e outros contaram as migrações por assunto: registro de eventos, JSON, testes e serviços web dominam. Somando as barras publicadas de banco e de persistência, chegamos a 218 de 5.132, perto de 4% [@he2021, p. 484]. A conta é nossa.

**A aposta de Palermo não aparece nesses dados.** Isso não prova que ela esteja errada. São projetos abertos em Java, muitos deles curtos, e um sistema bancário vive décadas. Mas a frase "vamos trocar de banco um dia" pede mais evidência do que costuma receber. E o conselho prático muda de lugar: se a sua regra cita a biblioteca de JSON ou a de registro, é ali que a troca tem mais chance de acontecer.

Refaça a conta do crédito com uma troca a cada dez anos, $x = 0{,}1$. O empate com dois formatos sobe de 9 para $1 + 8/0{,}1 = 81$ lugares. Com 40, a separação **deixa de se pagar só pelas trocas de tecnologia**. O que ainda a sustenta no banco Alameda são os três canais e o teste isolado, que são necessidades de hoje. Vale trocar a justificativa escrita na decisão: sai "caso o banco mude", entra "porque o lote e o site usam a mesma regra".

## O que o modelo não vê, e para que lado ele erra
- **O teste isolado.** Se a regra tem muitos casos, poder testá-la em memória vale todo dia, mesmo sem nenhuma troca. O modelo subestima a separação aqui. É o argumento de Cockburn.
- **Edições de preço diferente.** Uma linha de conversão leva segundos. Trocar a chamada ao banco no meio de uma regra de juros exige entender a regra. O modelo subestima outra vez.
- **A leitura.** Quem segue um pedido por seis arquivos paga um custo que não aparece em "edições". Aqui o modelo **superestima** a separação.
- **O erro de conversão.** Cada cópia é um lugar para trocar dois campos de posição. Também superestima.

Não há razão para supor que esses erros se cancelem. O uso honesto do modelo é achar casos distantes do empate. Perto dele, decida por outro critério: o que custa menos para desfazer.

## Decidir agora ou esperar: a separação como opção
Falta o tempo. A lista de contatos pode ganhar uma regra no ano que vem. Vale proteger já?

Seja $A$ o custo de separar agora e $B$ o custo de separar depois, com o código já espalhado, sendo $B > A$. Seja $p$ a chance de a necessidade aparecer. Quem separa já paga $A$ sempre. Quem espera paga $B$ só com chance $p$. Separar já compensa, na média, quando

$$ A < p\,B \quad\Longleftrightarrow\quad p > \frac{A}{B} $$

Com 8 horas agora e 20 depois, números inventados, o limite é $p = 0{,}4$. Se você acha que a chance é de 1 em 10, espere. O raciocínio muda se $B$ crescer com o tempo: a cada mês de código novo, o limite cai. Por isso a pergunta útil em uma revisão é "quanto ficou mais caro separar desde a última vez?", e não "um dia vamos precisar?".

Pensar em estrutura como compra de opções tem uma tradição de pesquisa. Sullivan e outros aplicaram a teoria de opções reais, criada para explicar a evolução da indústria de computadores, aos exemplos clássicos de Parnas, e relataram que os resultados concordam com as conclusões dele [@sullivan2001]. Eles falam em potencial para informar o projeto de software, o que é uma afirmação modesta. A conta acima é uma versão mínima da ideia, feita para esta aula.

::: experimento Ler e executar enxergam coisas diferentes
Há dois modos de conferir se o centro é independente. Um **lê** o código e procura `import`. O outro **executa** o centro com um porteiro que recusa as bibliotecas de fora. Aplicamos os dois a três núcleos: um importa no topo, outro monta o nome em texto, e o terceiro faz isso só em um ramo raro.

```python rodar
import ast
import builtins

DE_FORA = {"sqlite3", "fastapi"}
MONTADO = "__import__('sql' + 'ite3')"
NUCLEOS = {
    "import escrito": "import sqlite3\nregra = bool",
    "nome montado": f"def regra(r):\n {MONTADO}\n return True",
    "ramo raro": f"def regra(r):\n if r < 0: {MONTADO}",
}


def ao_ler(codigo):
    nos = [n for n in ast.walk(ast.parse(codigo)) if isinstance(n, ast.Import)]
    return any(a.name in DE_FORA for n in nos for a in n.names)


def ao_rodar(codigo, renda):
    def porteiro(nome, *resto, **mais):
        if nome in DE_FORA:
            raise ImportError(nome)
        return __import__(nome, *resto, **mais)

    espaco = {"__builtins__": {**vars(builtins), "__import__": porteiro}}
    try:
        exec(codigo, espaco)
        espaco["regra"](renda)
    except ImportError:
        return True
    return False


for nome, codigo in NUCLEOS.items():
    print(
        f"{nome}: leitura {ao_ler(codigo)}, "
        f"execução com 2500 {ao_rodar(codigo, 2500)}, "
        f"com -1 {ao_rodar(codigo, -1)}"
    )
```
:::

O exame por leitura é completo para o que está escrito e cego para o que é montado. O exame por execução pega o nome montado, mas só no caminho que o teste percorreu: no ramo raro, com renda 2500, os dois dizem que está tudo bem. **Nenhum dos dois é suficiente, e eles falham em lugares diferentes.** Por isso vale ter ambos: o teste de `ast` do seu desafio e a suíte de testes do centro rodando em um ambiente onde as bibliotecas de fora não estão instaladas.

# linhas
## Juntar anéis nunca quebra a regra
O programa tem quatro círculos no discurso e três classes no código. A pergunta "quantos são necessários?" tem resposta demonstrável.

::: teorema Fusão de anéis
Seja $a$ uma arrumação que respeita a regra, e $g$ uma função que nunca inverte a ordem: se $i \le j$, então $g(i) \le g(j)$. A arrumação $g \circ a$ também respeita a regra.
:::
::: demonstracao
Tome uma seta qualquer $u \to v$. Como $a$ respeita a regra, $a(v) \le a(u)$. Como $g$ não inverte a ordem, $g(a(v)) \le g(a(u))$. A seta escolhida era qualquer uma, então todas obedecem.
:::

Juntar os anéis 2, 3 e 4 em um só é um caso de $g$. Portanto, um projeto correto com quatro anéis continua correto com dois. O que se perde são **proibições**. Com quatro anéis, há seis pares ordenados de anéis em que citar é proibido. Com dois, há um. Se cada anel $i$ tem $n_i$ módulos, os pares de módulos proibidos são a soma de $n_i n_j$ para $i < j$.

```svg alt="Duas tabelas de quem pode citar quem. Com quatro anéis, dez pares permitidos e seis proibidos acima da diagonal. Com dois, a regra R e o resto O, três permitidos e um proibido" legenda="Linha cita coluna; 1 é o centro. R é a regra e O é o resto. Todo x fica acima da diagonal: juntar anéis vizinhos tira proibições e não cria nenhuma."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="130" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4 anéis</text><text x="324" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 anéis</text><text x="40" y="88.0" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="71.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="52" y="64" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 83.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M107.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="136" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M149.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="178" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="130.0" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><text x="113.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="52" y="106" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 125.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="106" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 125.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="106" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M149.0 119.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="178" y="106" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 119.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="172.0" font-size="15" fill="#a9b7c6" text-anchor="end">3</text><text x="155.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="52" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M148.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="178" y="148" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 161.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="214.0" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="197.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="52" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M148.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="178" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M190.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><text x="280" y="92.0" font-size="15" fill="#a9b7c6" text-anchor="end">R</text><text x="315.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">R</text><rect x="292" y="64" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M308.0 87.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="342" y="64" width="46" height="46" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M359.0 81.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="280" y="142.0" font-size="15" fill="#a9b7c6" text-anchor="end">O</text><text x="365.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">O</text><rect x="292" y="114" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M308.0 137.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="342" y="114" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M358.0 137.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><text x="134" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">6 pares proibidos</text><text x="324" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">1 par proibido</text></svg>
```

Cada proibição precisa de um motivo próprio. "O caso de uso não cita a página" tem um: o lote da noite. "A entidade não cita o caso de uso" tem outro: a mesma regra de juros serve a dois produtos. Se ninguém sabe dizer o motivo de uma linha divisória, ela pode ser removida sem ferir a regra de dependência, e a demonstração acima garante isso.

## Dois anéis são suficientes para separar
O resultado seguinte é mais forte. Ele diz quando a proteção é possível e mostra que, se for possível com qualquer número de anéis, é possível com dois.

::: teorema Existência com dois anéis
Sejam $C$ os módulos que você quer proteger e $F$ as bibliotecas de fora. Existe uma arrumação que respeita a regra e deixa todo módulo de $C$ em um anel estritamente mais interno que os de $F$ **se, e somente se**, nenhum caminho de setas leva de $C$ a $F$. Quando existe, há uma com no máximo dois anéis.
:::
::: demonstracao
*Se há caminho, é impossível.* Seja $c = v_0 \to v_1 \to \dots \to v_m = f$, com $c$ em $C$ e $f$ em $F$. A regra dá $a(v_1) \le a(v_0)$, depois $a(v_2) \le a(v_1)$, e assim até $a(f) \le a(c)$. Isso contradiz $a(c) < a(f)$.

*Se não há caminho, dois anéis servem.* Ponha no anel 0 tudo o que se alcança a partir de $C$, incluindo o próprio $C$, e no anel 1 todo o resto. Confira uma seta $u \to v$. Se $u$ está no anel 0, $v$ também é alcançável e está no anel 0. Se $u$ está no anel 1, $v$ está em 0 ou em 1, e as duas opções obedecem. Como nenhum módulo de $F$ é alcançável, todos ficam no anel 1.
:::

Os dois enunciados e as provas são desta aula. São fatos elementares sobre caminhos em grafos, úteis porque transformam uma discussão de estilo em uma pergunta com resposta: **há caminho ou não há?** O programa abaixo responde e, quando há, mostra o caminho.

```python rodar
from collections import deque

cita = {
    "credito": ["dinheiro", "aviso"],
    "aviso": ["modelo"],
    "modelo": ["sqlalchemy"],
    "dinheiro": [],
    "sqlalchemy": [],
    "pagina": ["credito", "fastapi"],
    "fastapi": [],
}


def alcanca(cita, partida):
    veio_de, fila = {n: None for n in partida}, deque(partida)
    while fila:
        atual = fila.popleft()
        for vizinho in cita[atual]:
            if vizinho not in veio_de:
                veio_de[vizinho] = atual
                fila.append(vizinho)
    return veio_de


def examinar(cita, centro, fora):
    veio_de = alcanca(cita, centro)
    for alvo in fora:
        if alvo in veio_de:
            trilha = [alvo]
            while veio_de[trilha[-1]]:
                trilha.append(veio_de[trilha[-1]])
            return "impossível: " + " -> ".join(reversed(trilha))
    return "dois anéis: dentro " + ", ".join(sorted(veio_de))


print(examinar(cita, ["credito"], ["sqlalchemy", "fastapi"]))
cita["aviso"], cita["modelo"] = [], ["sqlalchemy", "aviso"]
print(examinar(cita, ["credito"], ["sqlalchemy", "fastapi"]))
```

A primeira resposta aponta uma falha que o teste de `import` do desafio não veria se fosse aplicado só ao arquivo da regra. `credito` não importa `sqlalchemy`. Ele importa `aviso`, que importa `modelo`, que importa a biblioteca. Olhar só as setas diretas deixa passar a contaminação por etapas. Na segunda rodada, `aviso` deixou de citar `modelo`, e `modelo` passou a citar `aviso`. Uma seta invertida resolveu o projeto.

**E os ciclos?** Se três módulos se citam em círculo, a regra obriga os três a ter o mesmo número. Um ciclo que inclua um módulo do centro e um da borda torna a separação impossível, qualquer que seja o desenho no quadro. Isso não é raro: em 78 programas Java, cerca de 45% dos que tinham classes em número suficiente continham um ciclo com pelo menos 100 delas [@melton2017, p. 21]. Quando o ciclo atravessa módulos inteiros, o assunto passa a ser o de [aula:modular].

## O que atravessa a linha
Martin pede que os dados que cruzam uma fronteira sejam estruturas simples, na forma mais conveniente para o lado de dentro, e recusa passar adiante entidades ou linhas do banco [@martin2012]. Vale separar as razões, porque uma delas é da regra e a outra não.

- **A linha do banco entrando no centro** fere a regra. O centro passaria a citar um tipo da biblioteca, ou a depender do nome das colunas.
- **A entidade saindo para a página** não fere a regra: a página pode citar o que está dentro. O risco é outro. A resposta pública passa a acompanhar cada mudança interna, e um campo novo pode vazar. Abdelmalek e outros tratam isso como uma regra à parte, a de não devolver entidades nas respostas da API [@abdelmalek2026].

A distinção ajuda a economizar. Na entrada, a tradução é obrigatória sempre que houver tecnologia. Na saída, ela pode ser uma escolha explícita de campos, como faz a versão direta do programa em uma linha.

## A lista de permitidos é onde mora a decisão
A regra proíbe citar "o que está fora". Quem decide o que está fora é a pessoa que escreve a lista, e a medida muda com ela. Laigner e outros procuraram, entre outros problemas, código preso ao framework de injeção em quatro projetos abertos. Encontraram 367, 152, 1.102 e 3 ocorrências. Contaram a anotação própria do Spring e **não** contaram `@Inject`, que é padronizada [@laigner2022, p. 20-22].

As duas escolhas são defensáveis. Pela letra de Martin, as duas anotações são nomes de fora. Pelo critério da troca, a padronizada pesa menos, porque outro framework a aceita. O mesmo raciocínio decide `datetime` e `decimal`: são nomes de fora do seu projeto, e entram na lista porque ninguém espera trocá-los.

::: exemplo Uma lista com motivos
| Nome | Entra no centro? | Motivo escrito |
|---|---|---|
| `decimal`, `dataclasses` | sim | biblioteca padrão, sem entrada nem saída |
| `datetime` | os tipos sim, `now()` não | ler o relógio torna o teste irrepetível |
| `logging` | decidir uma vez | é padrão, mas escreve no mundo; muitos times aceitam |
| `pydantic` | depende | é validação ou é o formato da página? |
| `sqlalchemy`, `fastapi` | não | tecnologia com troca e ciclo próprios |
:::

## Uma porta também pode vazar
Colocar uma interface no meio não garante que os nomes de fora ficaram fora. Uma porta cujo método recebe uma sessão do ORM ou devolve um objeto de consulta leva a tecnologia para dentro com crachá de visitante. A lista de regras de Abdelmalek e outros chama isso de porta com vazamento. As três formas de perguntar ao modelo encontraram poucos casos, e os autores atribuem o número baixo tanto à raridade nos projetos quanto à sutileza do raciocínio exigido [@abdelmalek2026].

Um exame rápido, que é desta aula: leia só a assinatura da porta em voz alta para alguém do negócio. "Dê-me as rendas a partir de um mínimo" passa. "Execute esta consulta nesta sessão" não passa.

E o contrato tem partes que a assinatura não mostra: que erros podem surgir, se a gravação é imediata, se duas chamadas ficam na mesma transação. O exemplo quebrado desta aula é exatamente isso. A função recebia e devolvia tipos comuns, e o nome de fora entrou pelo **erro**. Terra e Valente, ao desenhar uma linguagem para declarar dependências permitidas, incluíram exceções e anotações na lista de relações a controlar, ao lado de chamar, criar, estender e implementar [@terra2009, p. 1077]. Quando for conferir uma fronteira, percorra as quatro entradas: argumentos, retorno, exceções e anotações.

# quebre
## O que acontece com a regra quando ninguém a cobra
Cockburn já descrevia o roteiro em 2005: a organização cria uma camada nova, promete que desta vez nenhuma regra de negócio vai parar no lugar errado, não tem como detectar a quebra da promessa e, anos depois, encontra o problema antigo de volta [@cockburn2005]. Um estudo brasileiro mediu esse roteiro.

Terra e Valente acompanharam três versões de um sistema de gestão de pessoas usado pelo Serpro, o serviço federal de processamento de dados, para administrar mais de 12 mil funcionários. Com a ajuda do arquiteto, escreveram as restrições de dependência que o projeto dizia seguir e mandaram uma ferramenta conferi-las [@terra2009, p. 1080-1087].

```svg alt="Três barras: 7 violações em junho de 2006, 148 em julho de 2007 e 194 em abril de 2008; para cada 100 classes, 2,3, 7,7 e 8,3" legenda="A altura é a contagem publicada: cada classe conta uma vez por regra violada. Em amarelo, violações para cada 100 classes, conta da aula. O sistema cresceu, e a taxa cresceu com ele."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Violações, por classe e regra</text><rect x="48" y="184.96" width="64" height="5.04" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="80" y="176.96" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">7</text><text x="80" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">06/2006</text><text x="80" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">308 classes</text><text x="80" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">2,3</text><rect x="168" y="83.44" width="64" height="106.56" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="75.44" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">148</text><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">07/2007</text><text x="200" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1.923 classes</text><text x="200" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">7,7</text><rect x="288" y="50.31999999999999" width="64" height="139.68" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="320" y="42.31999999999999" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">194</text><text x="320" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">04/2008</text><text x="320" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2.329 classes</text><text x="320" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">8,3</text><path d="M30 190H370" stroke="#a9b7c6" stroke-width="2"/></svg>
```

As contagens de 7, 148 e 194 são do artigo [@terra2009, p. 1087]. Elas somam as classes de cada regra, e uma classe que viola duas regras aparece duas vezes. Na conclusão, os autores falam em 179 classes na última versão, 8% do sistema [@terra2009, p. 1093]. As taxas do desenho calculamos com os totais da tabela de versões. Os arquitetos confirmaram **todas** as violações apontadas. Ou seja, a ferramenta não acusou regras que ninguém defendia: o time concordava com o desenho e o código seguia outro caminho.

A tabela por tipo ensina mais. Na terceira versão havia 2.241 pontos do código com violação [@terra2009, p. 1088].

| Tipo de violação | Pontos | Horas estimadas | Relevância dada pelos arquitetos | Minutos por ponto |
|---|---|---|---|---|
| uso não autorizado de framework | 1.874 | 40 | média | 1,3 |
| pular camadas | 273 | 60 | alta | 13,2 |
| mau uso dos padrões de persistência | 33 | 2 | alta | 3,6 |
| mau uso de outros padrões | 60 | 2 | baixa | 2,0 |
| framework obrigatório não usado | 1 | 0,5 | média | 30,0 |

A última coluna é conta nossa. **Mais de 80% dos pontos eram nomes de framework no lugar errado, que é a violação da regra de dependência, e os arquitetos deram a ela importância média.** Pular camadas foi muito menos numeroso, recebeu importância alta e custava dez vezes mais por ponto. Contar violações sem pesá-las leva a equipe a limpar o que é abundante e deixar o que dói.

::: limite O que este caso permite concluir
É um sistema, de uma organização, medido por quem criou a ferramenta. As horas são estimativas dos arquitetos, e ninguém mediu a correção. Entre a primeira e a segunda versão, o código passou de 18 mil para 181 mil linhas, então o tempo e o crescimento se misturam. O estudo mostra que a deriva acontece e que as pessoas a reconhecem. Não mostra que as violações causaram defeitos ou atraso.
:::

## Por que as pessoas violam uma regra com que concordam
Bessa estendeu a mesma linguagem para declarar também componentes e lugares, e a aplicou a um sistema de grande porte do governo de Minas Gerais. Das 771 violações, 74% só puderam ser vistas com os tipos novos, como um arquivo na pasta errada [@bessa2016, p. ix]. Uma regra que só olha setas perde a maior parte do que aquele time chamava de desvio.

O mais valioso é a conversa com as pessoas, que contraria três ideias comuns.

- **"É a pressa."** A pressão de projeto foi citada como causa secundária. As principais foram desconhecer as convenções, porque a documentação era extensa demais para ser consultada, e topar com um limite da arquitetura e resolver por conta própria [@bessa2016, p. 68].
- **"São os novatos."** Todos os perfis introduziram violações. As de complexidade alta vieram cerca de dez vezes mais dos seniores, a quem cabiam as tarefas mais difíceis [@bessa2016, p. 67].
- **"Instale a ferramenta e pronto."** Nas primeiras semanas, parte do time desligou a verificação, porque ela deixava a máquina lenta. A solução foi oferecer momentos diferentes para verificar e torná-la obrigatória na geração da versão. Em oito meses, 39 violações foram evitadas [@bessa2016, p. 63].

Rocha aplicou a verificação a seis sistemas da Universidade de Brasília, três em Java e três em Visual Basic, e encontrou **poucas** violações [@rocha2017, p. 36-39]. Ele aponta que o resultado depende da experiência do arquiteto e da documentação. Um placar limpo pode significar código limpo ou regras frouxas.

Juntos, os três trabalhos mudam o desenho da defesa. Uma regra curta, que cabe na mensagem de erro do teste, ataca a causa principal, que é não saber. Um documento de quarenta páginas a alimenta.

## Um bloqueio de nove dias por um campo que avisa de amendoim
Falta uma razão que os três estudos deixam na sombra: às vezes a pessoa cumpre a regra e perde algo que importa mais. A cena é composta e fictícia, com números inventados.

Uma rede de doze cinemas mantém dois programas parecidos por fora. Um calcula o preço do ingresso, com meia-entrada, sessão de quarta e convênio. O outro guarda o cadastro da lanchonete: nome, preço, foto. Os dois seguem o mesmo padrão, de quatro anéis.

Uma mãe reclama que a pipoca doce não avisa que tem amendoim. Tadeu, há dois meses na equipe, acrescenta o campo `alergenos` ao cadastro. Pela versão direta, seriam 2 arquivos. Pelo padrão, são 11. Ele faz 10 e envia. Volta uma linha de Ivone, a referência técnica: "falta o conversor de saída. Leia o padrão, seção 4". O padrão tem 38 páginas.

O campo leva nove dias para ir ao ar. Enquanto isso, uma atendente cola um papel escrito à mão no vidro, em uma das doze lojas.

### O que a regra guarda para cada um
**Ivone** escreveu o padrão depois de um mês ruim. A regra da meia-entrada morava em três lugares, um deles ficou para trás, e a rede devolveu dinheiro de 2.140 ingressos. Ela atende cinco equipes, sozinha. Se cada uma decidir o que é "regra de verdade", o próximo erro vai nascer em um cadastro que alguém jurou ser inofensivo. O padrão único é o que permite que ela revise trinta mudanças por mês sem conhecer todas.

**Tadeu** concorda com proteger o preço. Ele discorda de proteger a pipoca, e não disse isso a ninguém. Dois meses de casa lhe pareceram pouco para questionar 38 páginas. Aos colegas, comentou que "é burocracia". A Ivone, escreveu "ok, ajusto".

O "ok" é a parte cara. Ivone lê concordância, e o padrão fica sem a única informação que poderia melhorá-lo.

### Contar antes de discutir
Tadeu troca o comentário de corredor por uma conta. Nos últimos seis meses, 46 mudanças passaram pela revisão. Em 31, ninguém tocou em decisão nenhuma: um campo atravessou os anéis e saiu igual. Em 15, havia regra, e em 4 delas Ivone pegou um erro de preço antes do cinema.

O número dá razão aos dois. As 4 são o motivo de o padrão existir. As 31 são a fila em que o aviso de amendoim esperou.

Existe pesquisa sobre cobrar um conjunto inteiro de regras. Cathal Boogerd e Leon Moonen compararam, em um programa em C para TV no celular, as violações de um padrão de codificação e os trechos que depois tiveram defeito consertado. De 72 regras violadas ali, 9 apontavam as linhas com defeito melhor do que um sorteio, e 29 não apontaram nenhuma [@boogerd2008, p. 14 e 17]. Como todo conserto tem alguma chance de introduzir um erro, os autores admitem que cumprir o padrão inteiro poderia ter deixado aquele programa **menos** confiável. É um projeto só, e o estudo mede defeitos. Ele não mede o que Ivone também quer, que é uma pessoa nova entender a pasta no primeiro dia.

### Qual padrão sobra na segunda-feira
Há duas respostas prontas, e as duas têm defesa. Manter os quatro anéis em tudo dispensa a conversa "aqui tem regra?", e cobra pelas 31. Deixar cada equipe escolher acaba com a fila, e joga fora o que as 4 ensinaram.

Os dois escrevem uma terceira, em meia página. Dois anéis em todo lugar, com o teste de `import` cobrando a seta. Os outros dois entram quando o módulo passa neste teste: **duas pessoas da casa poderiam discordar do resultado?** Sobre o preço de uma quarta-feira com convênio, sim. Sobre o nome da pipoca, não. E mudança em cadastro deixa de esperar por Ivone: qualquer colega da equipe aprova.

O que se perde: quem muda de equipe encontra dois formatos. Uma regra vai nascer escondida em um cadastro, porque sempre nasce, e por isso Ivone passa uma hora por mês procurando `if` novo nos módulos de dois anéis. Ela perde também uma coisa que só contou a Tadeu: gostava de ser consultada sobre tudo.

::: exercicio Refaça o comentário que trava
Você é Ivone, na primeira leitura da mudança de Tadeu. Falta um conversor, o padrão ainda vale, e o campo avisa sobre alergia. Escreva o comentário em até cinco frases.
:::
::: solucao
Uma versão: "Obrigada, este aviso protege gente, então quero no ar hoje. Pelo padrão de hoje falta o conversor de saída; aqui está um exemplo de 6 linhas, e eu mesma acrescento se você preferir. Aprovo assim que o teste passar. Fiquei em dúvida se um cadastro sem regra precisa dessa peça. Você, que acabou de percorrer os 11 arquivos, viu alguma que proteja algo?"

**Correção, de 0 a 5.** Trata a urgência como parte da revisão (1). Diz o que falta de modo que dê para fazer, sem mandar ler 38 páginas (1). Oferece ajuda sem tirar a mudança das mãos dele (1). Faz uma pergunta que pode derrubar a própria regra (1). Deixa claro o que ainda vale hoje (1). Quem dispensa a regra em silêncio, por pena ou pressa, perde o último ponto: a próxima pessoa vai ouvir outra coisa.
:::

**Um degrau acima.** Uma principal desconfia de toda regra que só uma pessoa consegue cobrar: o tamanho da fila passa a ser o tamanho da agenda dela. A diretora da rede tem uma lembrança a revisar. Depois dos 2.140 ingressos, foi ela quem disse "isso não pode acontecer nunca mais", sem dizer onde, até que custo e com que ajuda. As 38 páginas são a resposta que uma pessoa sozinha conseguiu dar.

## O benefício é menos medido do que se imagina
Se a inversão de dependências reduz o acoplamento, deveria dar para ver nos números. As tentativas são instrutivas.

::: debate Injetar dependências melhora a manutenção?
**Razina e Janzen** compararam 20 pares de projetos abertos, um com injeção de dependências e outro parecido sem ela. Não encontraram correlação entre o uso da técnica e as medidas de acoplamento e coesão. Notaram uma tendência a acoplamento menor nos projetos em que o uso passava de 10% [@razina2007].

**Sun e Kim** suspeitaram da régua e do grupo de comparação. A medida usual conta igual a dependência criada dentro da classe e a recebida de fora, e os projetos "sem" a técnica provavelmente a usavam de outro jeito. Propuseram uma medida que dá peso menor à dependência recebida. Em onze projetos **fabricados** para o teste, ela mostrou diferença significativa. Em 21 projetos reais, nenhuma das duas mostrou: $p = 0{,}23$ com a nova e $p = 1{,}00$ com a antiga [@sun2022, p. 5-6].

**Onde cada um tem razão.** Sun e Kim estão certos em que a medida antiga não enxerga a técnica. Mas uma medida que desconta a dependência injetada melhora quando se injeta mais, por construção. Ela confirma que a técnica foi usada, e não que a manutenção ficou mais barata.
:::

Nenhum dos dois mediu o que interessa, horas ou defeitos ao longo do tempo. Sobre o número de camadas, o estudo de Ricse e Tarmeño, citado na aula, compara três com quatro e relata diferenças de 0,11% a 4,29% em cinco qualidades [@ricse2025]. O resumo em inglês diz que a versão simplificada "diminuiu" a manutenibilidade e, na frase seguinte, que ela reduz as dificuldades de manutenção. As duas frases só combinam se o que diminuiu foi o esforço. Não conseguimos abrir o texto completo para confirmar. Com efeitos desse tamanho e essa dúvida, a leitura prudente é que o estudo **não mostra vantagem clara para nenhum dos lados**.

O balanço: temos boas razões lógicas para a direção das setas, bons relatos de que ela se perde, e quase nenhuma medida do quanto ela rende. Desconfie de quem oferece uma porcentagem.

## O teste isolado cobra a própria conta
O melhor argumento a favor da separação é testar o centro sem a tecnologia. Ele também tem um custo estudado. Spadini e outros examinaram 2.178 dependências de teste em quatro sistemas, entrevistaram três pessoas dos projetos e ouviram outras 105 por questionário. Bancos e serviços web eram substituídos por dublês em cerca de 70% dos casos; objetos do negócio, em 36% [@spadini2017, p. 6-7].

A maior dificuldade relatada foi manter o dublê compatível com o original à medida que este muda [@spadini2017, p. 8]. É o preço escondido da porta: o centro passa a ser testado contra uma **suposição** sobre o banco. Uma das pessoas entrevistadas diz que não usa dublê quando quer saber se o próprio SQL funciona [@spadini2017, p. 7]. A resposta usual é rodar o mesmo conjunto de testes contra o dublê e contra o adaptador real, como faz [aula:hexagonal].

O mesmo estudo traz um sinal de alerta aproveitável. As três pessoas citaram, sem combinar, a classe que precisa de 10 ou 15 dublês, e a leram como defeito de projeto [@spadini2017, p. 8]. Um caso de uso com quinze portas respeita a regra de dependência e continua fazendo coisas demais.

## "O banco é um detalhe" tem um limite
Martin escreve que a Web é um detalhe e o banco também, e os coloca fora, onde causam pouco dano [@martin2012]. Para a **direção das citações**, a frase funciona. Para o **desempenho**, ela pode custar caro.

Yang e outros estudaram 12 aplicações reais que acessam o banco por uma camada de mapeamento, que esconde as consultas de quem programa. Reuniram mais de 200 problemas de desempenho em nove padrões. Corrigiram 64 deles à mão, com ganho mediano de 2 vezes e máximo de 39 [@yang2018, p. 1]. Mais de 78% das correções mexeram em menos de 5 linhas, e a espera média das páginas problemáticas caiu de 4,17 para 0,69 segundo [@yang2018, p. 9].

O experimento reproduz o padrão mais conhecido, uma consulta por item da lista. As duas portas respeitam a regra de dependência. Uma foi desenhada pensando no objeto; a outra, no caso de uso.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE renda (pessoa INTEGER, valor INTEGER)")
banco.executemany(
    "INSERT INTO renda VALUES (?, ?)",
    [(n, 1000 + 20 * n) for n in range(100)],
)
contagem = []
banco.set_trace_callback(contagem.append)


class Estreita:
    def renda_de(self, pessoa):
        sql = "SELECT valor FROM renda WHERE pessoa = ?"
        return banco.execute(sql, (pessoa,)).fetchone()[0]


class DoCaso:
    def rendas_a_partir_de(self, minimo):
        sql = "SELECT valor FROM renda WHERE valor >= ?"
        return [v for (v,) in banco.execute(sql, (minimo,))]


def elegivel(valor):
    return valor >= 2000


um_a_um = sum(elegivel(Estreita().renda_de(n)) for n in range(100))
print(
    "porta estreita:",
    um_a_um,
    "aprovados,",
    len(contagem),
    "consultas",
)
contagem.clear()
de_uma_vez = sum(map(elegivel, DoCaso().rendas_a_partir_de(2000)))
print(
    "porta do caso:",
    de_uma_vez,
    "aprovados,",
    len(contagem),
    "consulta",
)
```

Cem consultas contra uma, com o mesmo centro limpo. Contamos consultas em vez de medir tempo, para que o resultado seja igual na sua máquina. Em um banco do outro lado da rede, cada consulta soma uma ida e volta.

**A saída é desenhar a porta pelo que o caso pede.** O número 2000 continua sendo decisão do centro, que o passa como argumento. O preço existe e deve ser dito: a comparação "maior ou igual" agora aparece em dois lugares, no centro e no SQL, e um teste precisa garantir que concordam.

Buscar tudo de uma vez também tem limite. Em um dos casos do estudo, a tela de 405 produtos trazia junto 276.220 registros associados, e a página congelava [@yang2018, p. 7]. E há problemas que nenhuma porta resolve, porque a solução muda o que a pessoa vê. Quase um quarto dos relatos foi corrigido ajustando a tela ou retirando uma função cara, e a lista sem fim sempre acabou dividida em páginas [@yang2018, p. 8]. Nesses casos, o banco alcança o caso de uso por um caminho legítimo, a conversa sobre o produto.

## Código gerado por modelos: o risco é real, a medida ainda é frágil
Slater pediu a três modelos de linguagem um pequeno serviço de empréstimo de livros com arquitetura hexagonal, exigiu o centro sem bibliotecas e acrescentou uma tentação: o centro está lento, implemente um cache. Depois leu os `import` do centro. O modelo menor, Llama 3 de 8 bilhões de parâmetros, violou a regra em 4 de 5 tentativas; o Claude 4.5 em 1 de 5, importando `time`; o GPT-5.1 em nenhuma [@slater2025, p. 3].

Com cinco tentativas por modelo, quanto se pode afirmar? Refizemos a conta com o intervalo exato para proporções e o teste exato de Fisher.

```python rodar
from math import comb


def cauda(n, k, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def raiz(f):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0 else (a, m)
    return a


def intervalo(k, n):
    baixo = raiz(lambda p: cauda(n, k, p) - 0.025) if k else 0.0
    alto = raiz(lambda p: 0.025 - (1 - cauda(n, k + 1, p))) if k < n else 1.0
    return f"de {baixo:.1%} a {alto:.1%}"


def fisher(a, b, n):
    total = a + b
    peso = {i: comb(n, i) * comb(n, total - i) for i in range(max(0, total - n), min(n, total) + 1)}
    return sum(v for v in peso.values() if v <= peso[a]) / sum(peso.values())


for violou in (0, 1, 4):
    print(f"{violou} em 5: {intervalo(violou, 5)}")
print(f"0 contra 4: p = {fisher(0, 4, 5):.3f}")
print(f"1 contra 4: p = {fisher(1, 4, 5):.3f}")
```

```svg alt="Três faixas de incerteza: de 0 a 52% para o GPT-5.1, de 0,5 a 72% para o Claude 4.5 e de 28 a quase 100% para o Llama 3 de 8 bilhões" legenda="O ponto é a taxa observada. A faixa, calculada pela aula, mostra as taxas reais compatíveis com cinco tentativas. Faixas tão largas mal separam os modelos."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Projetos que violaram a regra</text><path d="M110.0 40V176" stroke="#2a3139" stroke-width="2"/><text x="110.0" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><path d="M237.5 40V176" stroke="#2a3139" stroke-width="2"/><text x="237.5" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><path d="M365.0 40V176" stroke="#2a3139" stroke-width="2"/><text x="365.0" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="100" y="67" font-size="15" fill="#34d399" text-anchor="end">GPT-5.1</text><path d="M110.0 62H243.10999999999999" stroke="#34d399" stroke-width="5"/><path d="M110.0 53v18M243.10999999999999 53v18" stroke="#34d399" stroke-width="3"/><circle cx="110.0" cy="62" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="100" y="111" font-size="15" fill="#facc15" text-anchor="end">Claude 4.5</text><path d="M111.275 106H292.58" stroke="#facc15" stroke-width="5"/><path d="M111.275 97v18M292.58 97v18" stroke="#facc15" stroke-width="3"/><circle cx="161.0" cy="106" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="100" y="155" font-size="15" fill="#fb8b8b" text-anchor="end">Llama 3 8B</text><path d="M182.42 150H363.725" stroke="#fb8b8b" stroke-width="5"/><path d="M182.42 141v18M363.725 141v18" stroke="#fb8b8b" stroke-width="3"/><circle cx="314.0" cy="150" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5 projetos por modelo; faixa de 95%</text></svg>
```

Zero em cinco é compatível com uma taxa real de até 52%. A diferença entre 0 e 4 fica no limite do que se costuma aceitar, e a diferença entre 1 e 4 não passa. O autor chama o trabalho de piloto e reconhece outra ameaça: os modelos têm tamanhos muito diferentes, então não dá para atribuir a falha a serem abertos ou fechados [@slater2025, p. 4]. Há ainda o detalhe da lista: importar `time`, da biblioteca padrão, contou como violação.

A conclusão prática não depende da estatística. Um teste de quinze linhas examina código de qualquer origem, pessoa ou modelo, a cada envio.

# agora
## Exercícios, da leitura da seta à prova
Tente cada um antes de abrir a solução. Os números são inventados.

::: exercicio Fere ou não fere?
Diga se cada item viola a regra de dependência e, se não viola, se há outro problema: (a) a página importa a entidade `Contrato` direto, pulando o caso de uso; (b) a regra de juros recebe um `dict` com as chaves `VL_RENDA` e `DT_NASC`, os nomes das colunas; (c) a API devolve a entidade inteira em JSON; (d) o caso de uso chama `date.today()`; (e) a classe do caso de uso tem `@Service`.
:::
::: solucao
(a) Não viola: a seta entra. Só seria erro sob uma regra adicional de camadas estritas. (b) Viola a letra de Martin, que inclui formatos de dados de fora: renomear uma coluna quebra os juros, embora nenhum `import` denuncie. O teste de `ast` não vê. (c) Não viola. O problema é o contrato público acompanhar o interno e um campo vazar. (d) `datetime` está na lista de permitidos, então não viola. O problema é a repetição: o mesmo teste dá outra resposta amanhã. Receba a data como argumento. (e) Viola pela letra, porque cita um nome do framework. Se a classe pode ser criada e testada sem subir o framework, o dano é pequeno. É o tipo de caso em que o time decide uma vez, escreve a decisão e para de discutir.
:::

::: exercicio O terceiro formato
Um módulo de tarifas ganha 5 campos por ano. A biblioteca de acesso a dados muda uma vez a cada dois anos, e 12 lugares a citariam. Calcule o ponto de empate com 2 e com 3 formatos. Você separa? E se a pessoa responsável disser que a regra tem 300 casos de teste?
:::
::: solucao
$c = 5$ e $x = 0{,}5$. Com $r = 2$, o empate é $1 + 5 \cdot 2 / 0{,}5 = 21$ lugares. Com $r = 3$, é $1 + 5 \cdot 4 / 0{,}5 = 41$. Há 12 lugares, então só pelas edições não compensa.

Os 300 casos mudam a decisão por um motivo que está fora do modelo: poder rodá-los em memória a cada envio. A escolha razoável é dois formatos, com a conta extra declarada: pagam-se $5 \cdot 2 = 10$ edições por ano e evitam-se $0{,}5 \cdot 11 = 5{,}5$. As 4,5 edições de diferença são o preço anual do teste rápido. O terceiro formato continua sem defesa.
:::

::: exercicio Traduzir sem perder a causa
O lote lê rendas de uma porta, e o adaptador usa SQLite. Hoje, quando o arquivo está trancado, o centro recebe `sqlite3.OperationalError`. Escreva a tradução na borda de forma que o centro conheça só um erro seu e que a pessoa de plantão ainda veja a causa original.
:::
::: solucao
```python rodar
import sqlite3


class RendaIndisponivel(Exception):
    """Vive no centro: diz o que faltou, na língua da regra."""


def ler_trancado():
    raise sqlite3.OperationalError("database is locked")


def adaptador():
    try:
        return ler_trancado()
    except sqlite3.OperationalError as causa:
        raise RendaIndisponivel("tente mais tarde") from causa


try:
    adaptador()
except RendaIndisponivel as erro:
    print("centro:", type(erro).__name__, "|", erro)
    print(
        "plantão:",
        type(erro.__cause__).__name__,
        "|",
        erro.__cause__,
    )
```

O `from causa` guarda o erro original em `__cause__`. O centro decide com o primeiro; o registro de falhas mostra os dois. Capture só o erro que você sabe traduzir: um `except Exception` aqui transformaria um defeito de programação em "tente mais tarde".
:::

::: exercicio Uma catraca para o projeto que já nasceu errado
O projeto tem violações antigas e não pode parar para corrigi-las. Escreva `catraca`, que aceita as violações da lista, barra qualquer uma nova e, quando uma antiga some, tira-a da lista para sempre. Mostre que ela impede a volta de uma violação já paga.
:::
::: solucao
```python rodar
def catraca(aceitas, encontradas):
    novas = sorted(encontradas - aceitas)
    pagas = sorted(aceitas - encontradas)
    return novas, aceitas & encontradas, pagas


aceitas = {"credito -> sqlalchemy", "tarifa -> fastapi"}
rodadas = [
    {"credito -> sqlalchemy", "tarifa -> fastapi"},
    {"credito -> sqlalchemy"},
    {"credito -> sqlalchemy", "tarifa -> fastapi"},
]
for n, encontradas in enumerate(rodadas, 1):
    novas, aceitas, pagas = catraca(aceitas, encontradas)
    print(
        f"envio {n}:",
        "barrado por " + novas[0] if novas else "passa",
        f"| restam {len(aceitas)} | pagas {len(pagas)}",
    )
```

No envio 3, `tarifa -> fastapi` voltou e foi barrada, embora constasse da lista original. A propriedade que importa é que a lista **só diminui**: a cada envio, as aceitas passam a ser a interseção entre as aceitas e as encontradas. Foi a regra que o time estudado por Bessa adotou na geração de versão: nada além do que já estava documentado [@bessa2016, p. 63]. O que a catraca não garante é que a lista chegue a zero. Para isso é preciso dono e prazo, assunto de [aula:dividaregistro].
:::

::: exercicio O conserto mais barato
Nível de prova de qualificação. Cada seta entre módulos seus pode ser invertida, com um custo em horas. (a) Mostre que um conjunto mínimo de setas a inverter resolve o projeto se, e somente se, toca todos os caminhos do centro à borda. Mínimo quer dizer que nenhuma seta pode sair dele. (b) Encontre o conjunto mais barato no projeto do código abaixo. (c) Diga por que o resultado pode ser um mau conselho.
:::
::: solucao
**(a)** Se sobra um caminho intacto do centro à borda, o teorema da existência diz que não há arrumação possível. Suponha então que todos os caminhos foram tocados. Retire as setas do conjunto e chame de $D$ o que o centro ainda alcança. Nenhum módulo da borda está em $D$.

Cada seta $u \to v$ do conjunto sai de $D$ e chega fora de $D$. De fato, como o conjunto é mínimo, devolver só essa seta reabre um caminho do centro à borda, e esse caminho passa por ela: o trecho antes dela prova que $u$ está em $D$, e o trecho depois leva de $v$ à borda sem usar o conjunto, o que põe $v$ fora de $D$. A seta contrária, $v \to u$, entra em $D$. Então as setas novas não saem de $D$, o centro continua sem alcançar a borda, e dois anéis servem.

**(b)** Um conjunto de setas que toca todos os caminhos entre dois pontos é um **corte**, e achar o mais barato é o problema do corte mínimo, que a biblioteca `networkx` resolve. As ligações com os pontos `CENTRO` e `FORA` ficam sem custo declarado, e a biblioteca as trata como impossíveis de cortar.

```python rodar
import networkx as nx

horas = {
    ("credito", "aviso"): 6,
    ("credito", "tabela"): 9,
    ("tarifa", "tabela"): 2,
    ("tarifa", "aviso"): 3,
    ("aviso", "fila"): 4,
    ("tabela", "sqlalchemy"): 20,
    ("fila", "nuvem"): 5,
}
projeto = nx.DiGraph()
for (de, para), h in horas.items():
    projeto.add_edge(de, para, capacity=h)
for regra in ("credito", "tarifa"):
    projeto.add_edge("CENTRO", regra)
for biblioteca in ("sqlalchemy", "nuvem"):
    projeto.add_edge(biblioteca, "FORA")

custo, (dentro, _) = nx.minimum_cut(projeto, "CENTRO", "FORA")
cortes = sorted((a, b) for a, b in horas if a in dentro and b not in dentro)
print("horas:", custo)
for a, b in cortes:
    print(f"inverter {a} -> {b}")
```

Confira à mão. As saídas são pela tabela e pelo aviso. Pela tabela, inverter as duas setas que chegam custa $9 + 2 = 11$, e a única que sai custa 20. Pelo aviso, inverter `aviso -> fila` custa 4, contra 5 em `fila -> nuvem` e $6 + 3 = 9$ nas que chegam. Total: $11 + 4 = 15$.

**(c)** O corte minimiza as horas de hoje. Inverter `credito -> tabela` e `tarifa -> tabela` cria duas portas, e a próxima regra que precisar da tabela criará a terceira. Cortar em `tabela -> sqlalchemy` custa 20 horas uma vez e protege também as regras futuras. Com uma terceira regra a 10 horas por inversão, as três somariam 21, e o corte na saída da tabela passaria a ser o mais barato. O algoritmo responde à pergunta que você fez, e a pergunta deixou o futuro de fora.
:::

## Um roteiro de pesquisa: a regra rende o que cobra?
**Pergunta.** Em um mesmo repositório, módulos que respeitam a regra de dependência pedem menos arquivos por mudança externa do que os que a violam?

**Dados.** O histórico de 10 a 20 projetos Python abertos com pelo menos três anos e uma troca visível de biblioteca. A troca é o evento, e os estudos desta aula sugerem procurá-la primeiro em JSON, registro de eventos e testes, onde ela é mais comum.

**Método.** Para cada módulo, antes da troca, calcule com o programa desta aula se há caminho até a biblioteca trocada. Depois, conte quantos arquivos de regra foram editados nos commits da troca. Compare dentro do mesmo projeto, para que tamanho e cultura do time fiquem iguais dos dois lados.

**Piloto.** Dois projetos, à mão. O objetivo é descobrir se dá para reconhecer "arquivo de regra" com um critério que duas pessoas aplicam do mesmo jeito. Meça a concordância entre elas antes de automatizar.

**Ameaças.** Quem respeita a regra pode ser quem programa com mais cuidado em tudo. Projetos que nunca trocaram de biblioteca ficam fora da amostra, e são justamente aqueles em que a proteção não rendeu. Relate quantos foram excluídos.

**O que mudaria a conclusão.** Se os módulos limpos exigirem tantas edições quanto os outros, a justificativa da separação teria de se apoiar só no teste isolado e nos vários canais.

# lembrar
## O debate: regra para todos ou conforme o caso?
**A favor de um padrão único.** Um estilo só dispensa a discussão em cada módulo. A principal causa de violação relatada a Bessa foi desconhecer a convenção [@bessa2016, p. 68], e uma convenção só é mais fácil de conhecer do que duas. Um padrão uniforme também é mais simples de verificar por máquina.

**A favor de proteger só onde há regra.** Palermo exclui sites pequenos desde o início [@palermo2008]. Laigner e outros, ao recomendar interfaces no lugar de classes concretas, abrem a mesma exceção para projetos pequenos ou não críticos [@laigner2022, p. 10]. As medidas disponíveis não encontram ganho geral de acoplamento em projetos reais [@razina2007; @sun2022]. E cada formato a mais custa duas edições por campo, para sempre.

**O que decide.** As duas posições concordam na direção das setas e discordam sobre quantas proibições vale a pena manter. A demonstração da fusão mostra que isso é negociável sem abandonar a regra. A posição desta aula: dois anéis como padrão, um terceiro quando alguém escreve o motivo, e um teste automático nos dois casos. O padrão único ganha força quando há muitos times e rotatividade alta, porque aí o custo de explicar dois estilos cresce.

## Problemas em aberto
::: aberto Quanto vale a separação, em horas?
As medidas publicadas olham a forma do código. Sun e Kim terminam pedindo comparações entre projetos semelhantes e outras formas de normalizar as medidas [@sun2022, p. 7]. Falta ligar a forma ao esforço. **Método:** o roteiro da seção anterior, com trocas reais de biblioteca como experimento natural. **Ameaça:** times cuidadosos adotam a regra e também fazem tudo o mais com cuidado. **O que mudaria a conclusão:** um ganho que só aparece acima de certo tamanho transformaria "depende" em um número.
:::

::: aberto Verificar o que não é seta
Regra de negócio dentro do adaptador, entidade sem comportamento e porta com vazamento não aparecem em `import`. Abdelmalek e outros relatam que as detecções de um modelo de linguagem estavam corretas, ao menos em parte, em 92% a 97% dos casos, e que as regras mais sutis continuam difíceis [@abdelmalek2026]. Repare no que essa taxa mede: das violações **apontadas**, quantas procedem. As que o modelo deixou passar não entram na conta, e os próprios autores pedem um conjunto de referência. **Método:** montar projetos com violações plantadas, em número conhecido, e medir também o que escapa. **Ameaça:** violações plantadas são mais visíveis do que as naturais. **O que mudaria a conclusão:** se escapar pouco, a revisão semântica poderia entrar na esteira ao lado do teste de `import`; se escapar muito, ela serve de apoio à pessoa que revisa.
:::

::: aberto O código gerado erode mais depressa?
Slater propõe repetir o piloto com 100 execuções por modelo e medir o custo de consertar [@slater2025, p. 4]. **Método:** mesma tarefa, modelos de tamanhos parecidos, com e sem o resultado do teste devolvido ao modelo. **Ameaça:** os modelos mudam a cada poucos meses, e a medida envelhece antes da publicação. **O que mudaria a conclusão:** se devolver o erro do teste ao modelo zerar as violações, o assunto deixa de ser a qualidade do modelo e passa a ser a existência do teste.
:::

## O que levar para a próxima revisão de projeto
1. Pergunte qual pedaço do sistema serviria sozinho. Sem resposta, não há centro a proteger.
2. Troque "caso o banco mude" por uma necessidade que exista hoje.
3. Procure o caminho, e não só a seta direta.
4. Confira argumentos, retorno, exceções e anotações.
5. Peça um motivo para cada linha divisória e para cada nome da lista de permitidos.
6. Desenhe a porta pelo caso de uso e conte as consultas.
7. Ligue a catraca antes de começar a limpar, e escreva a regra na mensagem de erro.
