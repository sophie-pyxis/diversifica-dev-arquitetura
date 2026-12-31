# ideia
## Seguro para quem?
A primeira passada classificou a mudança: coluna nova, tipo diferente, chave ausente. Falta a outra metade. Uma mudança é segura ou perigosa **para alguém que lê**. A mesma coluna removida derruba um relatório e passa despercebida por outro.

::: definicao Mudança segura para um leitor
Um leitor $L$ usa um conjunto de colunas $U$. Uma mudança do esquema $S$ para $S'$ é **segura para $L$** quando três condições valem para cada coluna de $U$:

1. ela continua em $S'$, e o leitor a encontra;
2. todo valor do tipo antigo tem um só correspondente no tipo novo, sem perda;
3. o valor continua significando a mesma coisa.

A mudança é segura para a tabela quando é segura para todos os seus leitores.
:::

As duas primeiras condições um programa confere. A terceira, nenhum programa confere sozinho, e a parte "Quebre de propósito" prova por quê. Guarde a ordem: a condição que mais custa quando falha é a que nenhum alarme toca.

Há dois sentidos a conferir. Martin Kleppmann separa a **compatibilidade para trás**, em que código novo lê dado antigo, da **compatibilidade para a frente**, em que código antigo lê dado novo [@kleppmann2017, p. 112]. Quem recebe cargas precisa das duas. A carga de amanhã será lida por um relatório escrito no ano passado. O relatório de amanhã vai ler a carga do ano passado.

## O dado de cinco anos atrás ainda está lá
Uma equipe troca um programa em minutos. O registro gravado há cinco anos continua no formato antigo até alguém reescrevê-lo, e Kleppmann resume isso dizendo que o dado vive mais do que o código [@kleppmann2017, p. 130]. É por isso que "atualizamos o sistema" nunca encerra o assunto em uma tabela. Quem abre um arquivo do primeiro ano encontra o esquema do primeiro ano.

Daí vem a palavra **evolução**, e não "troca". Vários esquemas convivem na mesma tabela, e alguém precisa dizer como cada um se traduz para o de hoje.

## Uma pergunta de 2001 que continua na mesa
Em 2001, na Universidade Federal do Paraná, Gilmar Kavalco estudou como manter um data warehouse em dia com sistemas de origem que mudam. O exemplo dele é o desta aula: o cadastro de clientes ganha o endereço de e-mail, e todos os processos de integração precisam ser revistos [@kavalco2001, p. 3 e 4]. A proposta foi mandar a mudança **como dado**. Cada registro dizia se um atributo entrou, mudou ou saiu, e um processo o convertia em comando para o banco de destino [@kavalco2001, p. 21].

A dissertação testou a ideia em um protótipo que imitava um ambiente bancário. E deixou anotado o que faltava: a descrição de arquivo usada na época não validava bem os **tipos** de dado, e isso ficou para trabalhos futuros [@kavalco2001, p. 62]. É a carga de terça-feira da primeira passada.

Um grupo grego atacou o passo seguinte, a reação. O Hecataeus, apresentado em 2010, desenha tabelas, visões e consultas como um grafo, simula a mudança antes de fazê-la e deixa a pessoa escrever regras que regulam o efeito: um comportamento padrão para todos e anotações para as exceções [@papastefanatos2010]. Lemos o resumo. A estrutura é a que recomendamos: **um padrão e poucas exceções escritas**, no lugar de uma decisão nova a cada madrugada.

## Onde a tradução mora
Aceitar uma mudança deixa uma pergunta em aberto: quem traduz o antigo para o novo, e quando? Michiel Overeem e colegas entrevistaram 25 pessoas que mantêm sistemas em que o registro de acontecimentos nunca deveria ser reescrito. Encontraram cinco táticas [@overeem2021, p. 14 e 15].

| Tática | O que faz | Quantas das 25 pessoas usam | O que cobra |
|---|---|---|---|
| Esquema fraco | o leitor tolera campo a mais ou a menos | 11 | a tolerância se espalha pelo programa |
| Tradução na leitura | uma função converte o antigo antes de entregar | 12 | as funções se empilham e a leitura fica lenta |
| Copiar e transformar | grava uma cópia inteira no formato novo | 14 | demora em tabela grande |
| Reescrever no lugar | altera o que já estava gravado | 5 | perde o original, com risco de estragar dado |
| Versões explícitas | cada formato tem um nome | 2 | o programa conhece todos |

As colunas resumem a tabela 7 do artigo. Muita gente usa mais de uma, e por isso a soma passa de 25. Os próprios autores avisam que o número de entrevistas não permite dizer qual é a melhor [@overeem2021, p. 16].

Para quem recebe cargas de fora, tiramos daí uma regra desta aula: guarde o que chegou **como chegou**, e traduza em um lugar só, na passagem para a tabela limpa. Se a tradução estiver errada, o original permite refazer. [aula:medallion] mostra essas camadas, e [aula:backfill], como rodar de novo sem duplicar.

## Vizinhas que dividem o assunto
- [aula:expandir] olha do lado de quem **manda** na tabela e quer mudá-la sem parar. Aqui a mudança chega pronta, feita por outra equipe.
- [aula:schemareg] recusa a mudança **antes** da publicação, em um registro comum.
- [aula:contrato] escreve o que foi combinado. [aula:confirmarorigem] trata da conversa que vem antes.
- [aula:gate] escolhe a reação quando o esquema está certo e o **valor** está errado.
- [aula:tabelaaberta] explica o registro que torna possível acrescentar uma coluna sem mexer nos arquivos.

# imagine
## A bandeja acerta no gesto e esconde o relógio
A secretaria da escola de dança acerta em separar três destinos. A analogia esconde três coisas.

**A ficha de papel mostra que está estranha.** "Ano passado" no lugar da data salta aos olhos. Em uma tabela, o número 45 parece igual em reais, em centavos e em porcentagem.

**Na secretaria, a bandeja fica em cima da mesa.** Alguém a vê ao sentar. Uma área de isolamento é uma pasta em um servidor. Ela não ocupa espaço na mesa de ninguém, e a pilha cresce sem fazer sombra.

**A bandeja parece um lugar neutro.** Não é. Enquanto a ficha espera, a pessoa não está matriculada. Isolar protege a tabela e adia alguém. A cena da parte "Quebre de propósito" mostra quem.

# preveja
## "Coluna a mais não quebra ninguém"
A previsão está certa para quem pede as colunas pelo nome. Há um jeito comum de não pedir: copiar tudo com `SELECT *`. Uma rede de brechós recebe as vendas do dia. A origem passou a mandar as mesmas três colunas em outra ordem.

::: experimento A mesma cópia, por posição e por nome
```sql rodar
create table vendas (peca int, pago int, devido int);
create table chegou (peca int, devido int, pago int);
insert into chegou values (1, 0, 80), (2, 80, 0);

insert into vendas select * from chegou;
select 'por posição' as copia, * from vendas order by peca;
```
```sql rodar
create table vendas (peca int, pago int, devido int);
create table chegou (peca int, devido int, pago int);
insert into chegou values (1, 0, 80), (2, 80, 0);

insert into vendas by name select * from chegou;
select 'por nome' as copia, * from vendas order by peca;
```
:::

A primeira cópia trocou quem pagou por quem deve. Os tipos combinam, a contagem de linhas confere e a soma das duas colunas juntas também. Nenhuma das verificações comuns percebe. O `BY NAME` do DuckDB resolve aqui. Onde ele não existe, escreva a lista de colunas nos dois lados do `INSERT`.

## "Se estivesse errado, daria erro"
A segunda previsão é sobre a ferramenta. A parte curta mostrou o pacote `deltalake` recusar uma coluna desconhecida. É tentador concluir que ele recusa o que for estranho. Antes de rodar, aposte: das seis cargas abaixo, quantas entram com o modo padrão? E com `merge`?

::: experimento Seis cargas, dois modos
```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

chegadas = {
    "cupom a mais": {"id": [2], "valor": [45], "cupom": ["VIVA"]},
    "sem id": {"valor": [45]},
    'texto "45"': {"id": [2], "valor": ["45"]},
    'texto "45,90"': {"id": [2], "valor": ["45,90"]},
    "decimal 45.0": {"id": [2], "valor": [45.0]},
    "verdadeiro": {"id": [2], "valor": [True]},
}


def tentar(lugar, dados, modo):
    base = pa.table({"id": [1], "valor": [30]})
    write_deltalake(lugar, base)
    extra = {"schema_mode": modo} if modo else {}
    try:
        chegou = pa.table(dados)
        write_deltalake(lugar, chegou, mode="append", **extra)
    except Exception:
        return "recusou"
    tabela = DeltaTable(lugar).to_pyarrow_table(engine="datafusion")
    nova = [x for x in tabela.to_pylist() if x["id"] != 1][0]
    return "gravou id={id} valor={valor}".format(**nova)


def mostrar():
    for n, (nome, dados) in enumerate(chegadas.items()):
        print(nome)
        print("   padrão:", tentar(f"lago/a{n}", dados, None))
        print("   merge: ", tentar(f"lago/b{n}", dados, "merge"))


mostrar()
```
:::

Três resultados merecem uma parada.

**A carga sem `id` entrou com `merge`.** Era a de quarta-feira, a que a nossa função recusa. Para o pacote, `merge` quer dizer "complete o que falta com vazio", e ele completou a chave. O modo que resolve a coluna nova desliga, na mesma tacada, a proteção contra a coluna que sumiu.

**O texto `"45"` entrou nos dois modos.** O pacote converteu para número sem avisar. O texto `"45,90"` foi recusado. Repare no perigo: a coluna já tinha virado texto nos dois casos. Quem decidiu a reação foi o **valor** daquele dia. A origem pode mudar o tipo na segunda e a carga só falhar na quinta, no primeiro valor com centavos.

**O verdadeiro virou 1.** Uma coluna que dizia "quanto" passou a dizer "sim", e a soma continua funcionando.

Rodamos com a versão 1.7.0 do pacote, em 30 de dezembro de 2026. Outra versão ou outro motor pode reagir de outro jeito. A lição que fica: **a verificação é sua**. Compare os esquemas antes de chamar a gravação, como na previsão da primeira passada, e trate a recusa da ferramenta como segunda barreira.

## Que mudança esperar
Eric Breck e colegas, do Google, olharam 30 dias de mais de 700 fluxos de dados que alimentam modelos. Contaram em que parte deles cada aviso disparou, e quantas vezes o problema foi resolvido depois [@breck2019, p. 9].

| O que mudou | Fluxos em que disparou | Resolvidos |
|---|---|---|
| coluna nova, fora do esquema | 10% | 65% |
| coluna do esquema que faltou | 6% | 53% |
| tipo de dado incorreto | menos de 1% | 100% |

A coluna nova é a mais comum, e um terço delas ninguém resolveu. O tipo errado quase não acontece, e todos correm para consertar. São fluxos de uma empresa só, contados por quem fez a ferramenta. [aula:cincofitness] discute por que manter uma verificação que quase nunca dispara.

Outro estudo parece dizer o contrário. Harald Foidl e colegas analisaram à mão 100 problemas de dados em projetos abertos, e em 33% deles a causa era o tipo [@foidl2024, p. 23]. Os dois cabem juntos. Um conta **avisos** em fluxos prontos e vigiados. O outro conta **defeitos relatados** no código de quem ainda constrói. Antes de copiar um percentual para a sua lista de prioridades, pergunte o que foi contado.

# rodar
## Quando recusar tudo derrubava os vizinhos
A escolha entre aceitar, isolar e recusar parece assunto de planilha. A internet já passou por ela, com consequência. Os roteadores trocam rotas em mensagens de um protocolo chamado BGP. A regra original era severa: chegou uma mensagem com um atributo malformado, encerre a sessão inteira com quem a mandou.

A RFC 7606, de 2015, explica por que a regra foi trocada. Encerrar a sessão jogava fora também as rotas **válidas** que vinham pela mesma conexão. E havia um agravante. Um roteador podia repassar, sem conferir, um atributo que não conhecia. O defeito só explodia longe, em quem o reconhecia, e a sessão encerrada nem era com o culpado [@rfc7606, seção 1].

O documento lista quatro reações, da mais forte para a mais fraca, e diz qual usar em cada caso [@rfc7606, seções 2 e 3].

| Reação na RFC 7606 | O que acontece | Parente nesta aula |
|---|---|---|
| encerrar a sessão | nada mais passa | recusar a origem inteira |
| desligar uma família de rotas | só aquele grupo para | parar uma tabela |
| tratar como retirada | as rotas daquela mensagem saem | isolar a carga |
| descartar o atributo | o resto da mensagem segue | aceitar e avisar |

A terceira coluna é nossa. Três decisões de lá servem aqui.

- **Descartar tem condição.** Só é permitido quando o atributo não afeta a escolha nem a instalação da rota. Traduzindo: ignore uma coluna quando ninguém a usa para decidir.
- **Com vários defeitos na mesma mensagem, vale a reação mais forte** [@rfc7606, seção 3, item h].
- **Quem isola precisa guardar a prova.** O roteador deve registrar a mensagem malformada inteira, e alguém deve investigar a causa [@rfc7606, seção 6].

A mesma seção admite o preço. Tratar como retirada pode deixar o roteamento **incoerente** dentro da rede, porque uns receberam a rota e outros não [@rfc7606, seção 6]. Isolar uma carga faz isso com os seus números: treze lojas entram no total, e a décima quarta espera.

## A reação de cada leitor
A função da primeira passada olha a tabela inteira. A definição desta aula olha quem lê. O programa abaixo calcula as duas coisas. Quando uma coluna muda de `int32` para `int64`, ele avisa em vez de isolar, porque nenhum valor se perde.

::: experimento Uma mudança, três respostas
```python rodar
largura = {"int32": 1, "int64": 2}
ordem = ["aceitar", "avisar", "isolar", "recusar"]


def grau(campo, antes, depois, chave):
    if campo not in depois:
        return "recusar" if campo == chave else "isolar"
    if campo not in antes:
        return "avisar"
    a, d = antes[campo], depois[campo]
    if a == d:
        return "aceitar"
    alargou = largura.get(a, 9) < largura.get(d, 0)
    return "avisar" if alargou else "isolar"


def reagir(antes, depois, chave, usados=None):
    campos = set(antes) | set(depois)
    if usados is not None:
        campos &= usados | {chave}
    graus = [grau(c, antes, depois, chave) for c in campos]
    return max(graus, key=ordem.index)


antes = {"id": "int32", "valor": "int32", "bairro": "text"}
depois = {"id": "int64", "valor": "int32", "cupom": "text"}
leitores = {"caixa": {"valor"}, "entregas": {"bairro"}}

print("tabela inteira:", reagir(antes, depois, "id"))
for nome, usados in leitores.items():
    print(nome + ":", reagir(antes, depois, "id", usados))
```
:::

A origem alargou o `id`, criou `cupom` e tirou `bairro`. Para a tabela inteira, a resposta é isolar. Para o painel do caixa, que só usa `valor` e a chave, um aviso resolve. Quem precisa parar é o painel das entregas.

Isso abre uma saída que a regra única esconde: gravar a carga para quem não usa `bairro` e segurar só o que alimenta as entregas. A saída tem preço. Exige saber **quais colunas cada leitor usa**, e a lista envelhece. [aula:catalogo] mostra como tirá-la das consultas reais. Se você não tem essa lista, a resposta honesta é a da tabela inteira.

## Uma semana de teste não garante o esquema
Muitas equipes montam o combinado olhando uns dias de dados. "A coluna só tem números, então é número." Suponha que uma em cada mil linhas traga uma letra, e que as linhas sejam independentes. A chance de **não** ver a letra em $m$ linhas é $(1-q)^m$, com $q = 0{,}001$.

::: experimento O caso raro que o teste não viu
```python rodar
from math import ceil, log

q = 1 / 1000
por_dia = 200
for dias in (1, 3, 7, 15):
    passa = (1 - q) ** (por_dia * dias)
    print(f"{dias:2} dias de teste: não vê o caso em {passa:.0%}")
linhas = ceil(log(0.05) / log(1 - q))
print("para ver com 95% de chance:", linhas, "linhas")
```
:::

Com 200 linhas por dia, uma semana limpa acontece em um quarto das vezes, mesmo com o defeito lá. E a conta é otimista. Casos raros vêm em grupo: a loja que só abre em dezembro, o contrato assinado no fim do ano. A amostra diz o que **já apareceu**. O que pode aparecer, só a origem sabe.

# linhas
## Linhas 9 a 13: o mais grave vence, em qualquer ordem
A função testa a falta de campo antes do tipo diferente. E se uma carga trouxer os dois problemas? A resposta sai da primeira pergunta que der "sim". Vale conferir que isso não é sorte.

::: teorema A reação mais forte não depende da ordem
Dê a cada mudança elementar um grau em uma escala com ordem total: aceitar < avisar < isolar < recusar. Defina a reação da carga como o **maior** grau entre as mudanças dela. Então o resultado é o mesmo em qualquer ordem de exame, examinar uma mudança duas vezes não altera nada, e acrescentar um leitor ou uma mudança nunca abranda a reação.
:::
::: demonstracao
O máximo entre dois graus é comutativo, associativo e satisfaz $\max(x, x) = x$. Aplicado repetidas vezes a uma lista, ele devolve o maior elemento, seja qual for a ordem e a repetição. Ao acrescentar um elemento $y$, o novo resultado é $\max(m, y) \ge m$, em que $m$ era o anterior.

A função da primeira passada calcula esse máximo porque pergunta do grau mais alto para o mais baixo e para no primeiro "sim". Se alguém inverter os dois `if`, uma carga sem `id` e com tipo trocado passa a ser isolada, e o teorema deixa de valer para o código.
:::

A RFC 7606 escreveu a mesma regra em uma linha [@rfc7606, seção 3, item h]. Quando a sua lista de verificações passar de três, prefira o `max` do programa anterior aos `if` em sequência. A ordem dos `if` é uma regra que ninguém vê.

O isolamento é o terceiro grau de quatro por um motivo. Recusar apaga a sua chance de examinar. Aceitar apaga a chance de voltar atrás. Isolar guarda as duas, e por isso serve de padrão para o que ninguém previu.

## Linha 4: quando um tipo cabe no outro
"Alargar é seguro" vale para alguns pares de tipos. O teste é a segunda condição da definição: dois valores diferentes nunca podem virar o mesmo.

::: teorema Inteiro que cabe em um número de ponto flutuante
Um formato de ponto flutuante binário com $p$ bits de precisão representa todos os inteiros de $-2^p$ a $2^p$, e não representa $2^p + 1$. Logo, todos os inteiros com sinal de $b$ bits cabem nele se, e somente se, $b - 1 \le p$.
:::
::: demonstracao
Um inteiro $n$ com $0 < n < 2^p$ se escreve com no máximo $p$ algarismos binários, e cabe na precisão. O próprio $2^p$ é uma potência de dois, e cabe com um algarismo. O sinal ocupa um bit à parte.

O número $2^p + 1$ é ímpar e precisa de $p + 1$ algarismos, do primeiro ao último 1. Não cabe em $p$, e vira um vizinho.

Os inteiros de $b$ bits vão de $-2^{b-1}$ a $2^{b-1} - 1$. Se $b - 1 \le p$, todos estão na faixa segura. Se $b - 1 \ge p + 1$, então $2^{b-1} - 1 \ge 2^{p+1} - 1 \ge 2^p + 1$, e o número que não cabe está entre eles.
:::

O ponto flutuante de 32 bits tem $p = 24$, e o de 64 bits, $p = 53$. Então `int32` cabe em `double`. Não cabe em `float`. E `int64` não cabe em nenhum dos dois.

::: experimento O primeiro inteiro que se perde
```python rodar
import struct


def cabe(numero, formato):
    pacote = struct.pack(formato, float(numero))
    return int(struct.unpack(formato, pacote)[0]) == numero


def primeiro_perdido(formato, bits):
    limite = 2**bits
    assert all(cabe(n, formato) for n in range(limite - 999, limite + 1))
    return next(n for n in range(limite, limite + 9) if not cabe(n, formato))


print("float de 32 bits perde", primeiro_perdido("f", 24))
print("float de 64 bits perde", primeiro_perdido("d", 53))
conta = 9007199254740993
print("conta", conta, "vira", int(float(conta)))
```
:::

O programa confere os mil inteiros antes de cada limite; a garantia para todos vem da prova. A última linha é a que dói. Um número de conta com 16 algarismos mudou de dono, sem erro na tela.

```svg alt="Quatro tipos ligados por setas. int32 cabe em int64 e em double; float cabe em double. int32 para float e int64 para double perdem valores" legenda="O inteiro cabe quando os bits dele, sem o sinal, não passam da precisão do destino. Seta cheia: nenhum valor se perde. Linha tracejada com X: dois inteiros podem virar o mesmo."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="20" y="40" width="130" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="61" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">int32</text><text x="85.0" y="81" fill="#a9b7c6" font-size="15" text-anchor="middle">31 bits</text><rect x="20" y="190" width="130" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">int64</text><text x="85.0" y="231" fill="#a9b7c6" font-size="15" text-anchor="middle">63 bits</text><rect x="250" y="40" width="130" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="315.0" y="61" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">float</text><text x="315.0" y="81" fill="#a9b7c6" font-size="15" text-anchor="middle">24 bits</text><rect x="250" y="190" width="130" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="315.0" y="211" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">double</text><text x="315.0" y="231" fill="#a9b7c6" font-size="15" text-anchor="middle">53 bits</text><g fill="none" stroke-width="3"><path d="M85 92v90M79 173l6 9 6-9" stroke="#34d399"/><path d="M315 92v90M309 173l6 9 6-9" stroke="#34d399"/><path d="M152 78L244 200M243 188l1 12-12-3" stroke="#34d399"/></g><g fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"><path d="M152 62h92"/><path d="M152 215h92"/></g><g stroke="#fb8b8b" stroke-width="4"><path d="M190 54l16 16M206 54l-16 16M190 207l16 16M206 207l-16 16"/></g><text x="198" y="38" fill="#fb8b8b" font-size="15" text-anchor="middle">perde</text><text x="198" y="246" fill="#fb8b8b" font-size="15" text-anchor="middle">perde</text><text x="76" y="142" fill="#34d399" font-size="15" text-anchor="end">cabe</text><text x="326" y="142" fill="#34d399" font-size="15" text-anchor="start">cabe</text><text x="214" y="130" fill="#34d399" font-size="15" text-anchor="start">cabe</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M152 78L244 200"/></circle></svg>
```

As especificações não concordam sobre o que deixar passar.

| Mudança | Avro 1.12 | Iceberg | Delta |
|---|---|---|---|
| `int` para `long` | permite | permite | permite |
| `int` para `float` | permite, **com perda** | não | não |
| `int` para `double` | permite | não | permite |
| `long` para `double` | permite, **com perda** | não | não |
| `float` para `double` | permite | permite | permite |
| número para texto | não | não | não |

As regras são da resolução de esquemas do Avro [@avrospec, seção Schema Resolution], da evolução de esquemas do Iceberg [@icebergspec, seção Schema Evolution] e do alargamento de tipos do protocolo Delta [@deltaprotocolo, seção Type Widening], lidas em 30 de dezembro de 2026. As marcas "com perda" são conclusão do teorema. O Avro diz que o leitor **pode** receber o valor promovido. Cabe a você saber se ele sobrevive.

O Iceberg guarda ainda uma sutileza que mostra o cuidado necessário. Ele proíbe promover o tipo de uma coluna usada para dividir a tabela quando a promoção mudaria o resultado da divisão. O número 34 e o texto "34" caem em baldes diferentes [@icebergspec, seção Schema Evolution]. A coluna estaria certa, e a busca procuraria no balde errado.

## Linha 9 outra vez: por nome, por posição ou por número
O desafio da primeira passada parou em uma suspeita: `valor` sumiu, `total` apareceu, pergunte à origem. O motivo é que o nome faz dois trabalhos. Ele **identifica** a coluna e a **descreve** para gente. Quando a descrição melhora, a identidade se perde.

O problema espelhado é pior. A rede de brechós tinha uma coluna `nota`, com uma observação sobre a peça. Ela foi apagada. Meses depois, outra equipe criou uma coluna `nota`, com a avaliação da cliente. São duas colunas com um nome.

::: experimento A observação antiga volta como avaliação
```python rodar
import duckdb
import pyarrow as pa
import pyarrow.parquet as pq


def gravar(arquivo, colunas):
    campos, valores = [], []
    for numero, nome, tipo, dados in colunas:
        marca = {"PARQUET:field_id": str(numero)}
        campos.append(pa.field(nome, tipo, metadata=marca))
        valores.append(pa.array(dados, tipo))
    tabela = pa.table(valores, schema=pa.schema(campos))
    pq.write_table(tabela, arquivo)


inteiro, texto = pa.int64(), pa.string()
gravar(
    "1.parquet",
    [
        (1, "peca", inteiro, [1, 2]),
        (2, "nota", texto, ["rasgada", "ok"]),
    ],
)
gravar("2.parquet", [(1, "peca", inteiro, [3])])
gravar(
    "3.parquet",
    [(1, "peca", inteiro, [4]), (3, "nota", texto, ["9.5"])],
)

arquivos = "['1.parquet', '2.parquet', '3.parquet']"
por_nome = f"read_parquet({arquivos}, union_by_name = true)"
por_numero = f"""read_parquet({arquivos}, schema = MAP {{
    1: {{name: 'peca', type: 'BIGINT', default_value: NULL}},
    3: {{name: 'nota', type: 'VARCHAR', default_value: NULL}}
}})"""
for titulo, origem in (
    ("nome", por_nome),
    ("número", por_numero),
):
    linhas = duckdb.sql(f"from {origem} order by peca").fetchall()
    print("por", titulo, linhas)
```
:::

Lendo por nome, "rasgada" ressuscita como avaliação da peça 1. Lendo por número, os arquivos antigos respondem vazio, que é a verdade: ninguém tinha avaliado aquelas peças. Os dois arquivos são idênticos nos dois casos. Mudou o que o leitor usa para casar colunas.

```svg alt="Três arquivos: em janeiro a coluna nota é a de número 2; em maio não há nota; em agosto nota é a de número 3. Por nome, a leitura traz rasgada; pelo número, traz vazio" legenda="Duas colunas tiveram o mesmo nome em épocas diferentes. Leia as duas faixas de baixo: por nome, a observação de janeiro volta como se fosse avaliação; pelo número, ela não volta."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="72" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">janeiro</text><path d="M14 34h96l20 20v56H14z" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="70" y="66" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">nº 2 · nota</text><text x="70" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">rasgada</text><text x="200" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">maio</text><path d="M142 34h96l20 20v56H142z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="198" y="66" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">sem nota</text><text x="328" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">agosto</text><path d="M270 34h96l20 20v56H270z" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="326" y="66" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">nº 3 · nota</text><text x="326" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">9.5</text><rect x="14" y="134" width="372" height="62" rx="8" fill="#17202c"/><text x="24" y="158" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">ler por nome</text><text x="72" y="184" fill="#fb8b8b" font-size="15" text-anchor="middle">rasgada ✗</text><text x="200" y="184" fill="#a9b7c6" font-size="15" text-anchor="middle">vazio</text><text x="328" y="184" fill="#34d399" font-size="15" text-anchor="middle">9.5 ✓</text><rect x="14" y="212" width="372" height="62" rx="8" fill="#17202c"/><text x="24" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">ler pelo nº 3</text><text x="72" y="262" fill="#34d399" font-size="15" text-anchor="middle">vazio ✓</text><text x="200" y="262" fill="#34d399" font-size="15" text-anchor="middle">vazio ✓</text><text x="328" y="262" fill="#34d399" font-size="15" text-anchor="middle">9.5 ✓</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.8s" repeatCount="indefinite" path="M328 112V252"/></circle></svg>
```

::: teorema Ler por número resiste a troca de nome, de ordem e a reaparição
Suponha que cada coluna receba, ao nascer, um número nunca usado antes, e que cada arquivo guarde o número de cada coluna. Ler a coluna $i$ em um arquivo devolve exatamente o que foi gravado como coluna $i$, ou vazio se ele não a tem, depois de qualquer sequência de renomeações, trocas de ordem, remoções e criações.
:::
::: demonstracao
Renomear e reordenar mudam o nome e o lugar no esquema da tabela. Não alteram o número nem os arquivos. Remover tira o número do esquema e não o devolve à lista de livres. Criar usa um número novo, diferente de todos os que já existiram, e portanto diferente de todos os que estão nos arquivos. Assim, em cada arquivo, o número $i$ aparece somente se foi gravado para a coluna $i$.
:::

A frase "nunca usado antes" carrega a prova. O Iceberg escolhe as colunas dos arquivos pelo número, e exige que renomear mude o nome e preserve o número [@icebergspec, seções Schema Evolution e Column Projection]. No Delta existe um modo parecido, o mapeamento de colunas: cada uma ganha um número e um nome físico, fixo, separado do nome que as pessoas veem [@deltaprotocolo, seção Column Mapping]. É um recurso que precisa ser ligado na tabela. Sem ele, o casamento é por nome.

O número não resolve tudo. Quem apaga `valor` e cria `total` com o mesmo significado, em vez de **renomear**, ganha uma coluna nova e vazia no passado. O formato guarda a intenção de quem deu o comando. Se a mudança chega de fora, em um arquivo, ninguém deu comando nenhum, e a pergunta à origem continua necessária.

## O que `merge` grava de verdade
A coluna nova parece surgir em toda a tabela. Nenhum arquivo antigo foi tocado. Dá para ver no registro.

::: experimento Duas versões, um arquivo antigo intacto
```python rodar
import json
import pyarrow as pa
from deltalake import write_deltalake

velha = pa.table({"id": [1], "valor": [30]})
nova = pa.table({"id": [2], "valor": [45], "cupom": ["VIVA"]})
write_deltalake("lago", velha)
write_deltalake("lago", nova, mode="append", schema_mode="merge")

for versao in (0, 1):
    print("versão", versao)
    with open(f"lago/_delta_log/{versao:020}.json") as registro:
        for linha in registro:
            acao, corpo = next(iter(json.loads(linha).items()))
            if acao == "metaData":
                campos = json.loads(corpo["schemaString"])["fields"]
                print("  esquema:", [c["name"] for c in campos])
            elif acao in ("add", "remove"):
                print("  arquivo:", acao)
```
:::

A segunda versão tem um esquema novo e **um** arquivo acrescentado. Não há `remove`. Quem preenche o vazio nas linhas velhas é o leitor, na hora de ler. Isso explica por que acrescentar é barato em qualquer tamanho de tabela. Explica também por que o vazio é ambíguo: "não havia cupom" e "a coluna ainda não existia" chegam iguais. Se a diferença importa, guarde a data em que a coluna nasceu. O Iceberg oferece outra saída, um valor inicial fixado na criação do campo e que não pode mudar depois [@icebergspec, seção Schema Evolution].

# quebre
## A mudança que nenhum verificador vê
A primeira passada terminou com uma afirmação forte: mudança de significado escapa a qualquer verificador de esquema. Dá para provar mais. Escapa também a um verificador que leia **todos os valores**.

::: teorema Os mesmos bytes, dois significados
Nenhum programa que receba só os arquivos, o de hoje e todos os anteriores, consegue decidir sempre se a unidade de uma coluna mudou.
:::
::: demonstracao
Imagine dois mundos. Nos dois, chegam 100 dias de valores perto de 4.500 e, no dia 101, valores perto de 45. No primeiro mundo, a origem passou de centavos a reais, e as peças custam o mesmo. No segundo, a unidade é a mesma, e a loja fez uma queima de estoque a 45 centavos.

Os arquivos são iguais byte a byte. O programa recebe a mesma entrada e dá a mesma resposta nos dois. Em um deles, ela está errada.
:::

O programa pode **suspeitar**, e deve: um salto de cem vezes em um dia merece isolamento. O que ele não pode é concluir. A informação que falta precisa vir de fora do arquivo, e há três caminhos: a unidade no nome da coluna, como `valor_centavos`; um total de controle calculado por quem envia; ou uma pessoa que responda pela coluna.

## A coluna nova pode ser a que não deveria chegar
"Aceitar e avisar" protege os leitores de hoje. Não protege quem está dentro do dado. Suponha que a coluna nova da segunda-feira se chame `cpf_cliente`. Com a regra da primeira passada, ela entra, é copiada para a tabela limpa, vai para a cópia de teste e para o arquivo que a agência de propaganda recebe. O aviso chega depois.

A Lei Geral de Proteção de Dados limita o tratamento ao mínimo necessário para a finalidade [@lgpd, art. 6º, III]. Uma coluna que ninguém pediu não tem finalidade declarada. Uma prática da autora ajuda: **o campo entra pelo nome**. A lista diz o que passa, e não o que fica de fora. Coluna desconhecida não derruba a carga e também não viaja.

| | Grava as colunas combinadas | O que faz com a desconhecida |
|---|---|---|
| aceitar tudo | sim | copia nome e valores |
| recusar tudo | não | para o dia |
| **entrar pelo nome** | sim | registra nome, tipo e dia, **sem os valores**, e avisa |

A terceira linha refina a reação "aceitar e avisar". O preço é perder o passado: se em março alguém decidir que `cupom` interessa, os valores de janeiro só existirão se a origem ainda os tiver. Em uma origem que não guarda dado pessoal, copiar tudo na camada bruta pode ser a escolha melhor. Quem decide se há base para guardar é a pessoa responsável por proteção de dados, e não esta aula. [aula:lgpd] trata disso.

## Vinte e três manhãs com o mesmo aviso
O assunto desta mensagem não mudou entre 3 e 25 de novembro. Ela chegou às 6h10, todos os dias, para 31 pessoas.

*[dados] 1 carga isolada. Ver bandeja.*

A rede Volta e Meia tem 14 brechós. As pessoas deixam roupas em consignação e recebem uma parte quando a peça é vendida. A rede, as pessoas e os números são inventados.

No dia 25, a rede pagou as consignações do mês. No dia 26, Iolanda ligou para a loja de Santa Rosa. Tinha vendido onze peças e recebido nada. A atendente olhou a tela e disse que estava tudo certo no sistema. Até o meio-dia, ligaram mais nove pessoas.

**O que havia na bandeja.** A coluna `repasse` guardava um número, 50, e queria dizer 50%. Em 3 de novembro, o programa de caixa passou a aceitar outro tipo de acordo, e a coluna virou texto: `"50%"` ou `"R$ 30"`. Santa Rosa era a loja de teste. A regra viu o tipo trocado e isolou a carga daquela loja, como devia. Isolou de novo no dia seguinte, e nos outros vinte e um. Ficaram de fora 290 vendas de 41 pessoas, com R\$ 6.970 a pagar. O total da rede caiu 5,9%.

### Quatro pessoas que fizeram a sua parte
- **Lívia** escreveu a regra. Viu o aviso no dia 3 e imaginou que era a vez de Bento, com quem divide a bandeja. O número que a direção acompanha é "erros na tabela de vendas", e ele estava em zero.
- **Bento** viu o aviso no dia 4. Como já tinha tocado na véspera, supôs que Lívia estava cuidando.
- **Caetano** cuida do programa de caixa. Ele **avisou**. A nota da versão tem 22 linhas, e a 14ª diz "campo repasse aceita valor fixo". Para ele, o campo é da tela.
- **Eunice** paga as consignações. Notou o mês 6% mais fraco e pôs na conta da chuva.

Nenhum deles podia ver a cena inteira. O aviso dizia que havia **uma carga**. Se dissesse "Santa Rosa está sem repasse há 9 dias; 17 pessoas deixam de receber no dia 25", qualquer um dos 31 teria levantado da cadeira.

```svg alt="Em cima, 23 avisos idênticos, de 3 a 25 de novembro. Embaixo, barras que crescem todo dia até R$ 6.970" legenda="O aviso tem sempre o mesmo tamanho; o que ele deveria mostrar cresce. As barras supõem o mesmo valor por dia, para ilustrar."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">o aviso, igual todo dia</text><rect x="20.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="35.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="51.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="67.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="83.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="99.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="114.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="130.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="146.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="162.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="178.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="193.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="209.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="225.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="241.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="257.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="272.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="288.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="304.4" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="320.2" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="336.0" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="351.8" y="42" width="12" height="16" rx="2" fill="#facc15"/><rect x="367.6" y="42" width="12" height="16" rx="2" fill="#facc15"/><text x="20" y="80" fill="#a9b7c6" font-size="15" text-anchor="start">3 nov</text><text x="380" y="80" fill="#a9b7c6" font-size="15" text-anchor="end">25 nov</text><text x="20" y="116" fill="#a9b7c6" font-size="15" text-anchor="start">dinheiro parado na bandeja</text><rect x="20.0" y="225.8" width="12" height="10.2" fill="#fb8b8b"/><rect x="35.8" y="221.7" width="12" height="14.3" fill="#fb8b8b"/><rect x="51.6" y="217.5" width="12" height="18.5" fill="#fb8b8b"/><rect x="67.4" y="213.3" width="12" height="22.7" fill="#fb8b8b"/><rect x="83.2" y="209.1" width="12" height="26.9" fill="#fb8b8b"/><rect x="99.0" y="205.0" width="12" height="31.0" fill="#fb8b8b"/><rect x="114.8" y="200.8" width="12" height="35.2" fill="#fb8b8b"/><rect x="130.6" y="196.6" width="12" height="39.4" fill="#fb8b8b"/><rect x="146.4" y="192.4" width="12" height="43.6" fill="#fb8b8b"/><rect x="162.2" y="188.3" width="12" height="47.7" fill="#fb8b8b"/><rect x="178.0" y="184.1" width="12" height="51.9" fill="#fb8b8b"/><rect x="193.8" y="179.9" width="12" height="56.1" fill="#fb8b8b"/><rect x="209.6" y="175.7" width="12" height="60.3" fill="#fb8b8b"/><rect x="225.4" y="171.6" width="12" height="64.4" fill="#fb8b8b"/><rect x="241.2" y="167.4" width="12" height="68.6" fill="#fb8b8b"/><rect x="257.0" y="163.2" width="12" height="72.8" fill="#fb8b8b"/><rect x="272.8" y="159.0" width="12" height="77.0" fill="#fb8b8b"/><rect x="288.6" y="154.9" width="12" height="81.1" fill="#fb8b8b"/><rect x="304.4" y="150.7" width="12" height="85.3" fill="#fb8b8b"/><rect x="320.2" y="146.5" width="12" height="89.5" fill="#fb8b8b"/><rect x="336.0" y="142.3" width="12" height="93.7" fill="#fb8b8b"/><rect x="351.8" y="138.2" width="12" height="97.8" fill="#fb8b8b"/><rect x="367.6" y="134.0" width="12" height="102.0" fill="#fb8b8b"/><path d="M16 238h368" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="260" fill="#fb8b8b" font-size="15" text-anchor="start">R$ 303</text><text x="380" y="260" fill="#fb8b8b" font-size="15" text-anchor="end">R$ 6.970</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M26 50H374"/></circle></svg>
```

### A saída rápida pagava errado
Às 14h, Caetano oferece um conserto. "Tira o símbolo e converte. Em dez minutos está todo mundo pago." São 283 linhas com `"50%"`, e elas ficariam certas. As outras sete dizem `"R$ 30"`. Sem o símbolo, viram 30, e o pagamento as leria como 30%. Essas sete peças somaram R\$ 1.400. A rede pagaria R\$ 420 onde devia R\$ 210, e ninguém perceberia, porque o erro favorece quem recebe.

É o caso do texto `"45"` que entrou calado no experimento das seis cargas. A conversão funciona, e o significado ficou para trás com o símbolo.

### O que escolheram, e quem pagou
Havia três caminhos sobre a mesa.

**Abrir a porta.** Converter o que der e seguir. Santa Rosa recebe hoje, e o próximo formato inesperado entra sem pergunta.

**Trancar a rede.** Se houver qualquer carga isolada há mais de um dia, nenhuma loja é publicada. Ninguém mais ignora a bandeja. Treze lojas e centenas de pessoas esperam por um defeito que não é delas.

**Dar prazo e nome à bandeja.** Eunice paga Santa Rosa à mão, pelos recibos da loja. A regra ganha uma idade máxima de um dia útil; passou disso, a lista de pagamento não fecha, e o telefone que toca é o de Lívia ou o de Bento, em semanas alternadas. E seis colunas que decidem dinheiro ganham um combinado: Caetano pergunta antes de mudá-las. Nas outras, ele continua livre.

Ficaram com a terceira. Eunice perdeu dois dias com recibos. Lívia teve de escrever, no relatório do mês, que a tabela sem erros escondia 23 dias de falta. Caetano segurou o acordo novo nas outras treze lojas por duas semanas, e o recurso perdeu parte do movimento de dezembro. Ele disse que estava pagando pela bandeja dos outros. Tinha razão em parte.

A segunda saída seria melhor se a conta não separasse por loja, porque aí um total incompleto enganaria a todos. E a primeira serve quando a conversão foi combinada com quem criou o formato, e testada com os sete casos difíceis.

### O que a pesquisa ajuda a ver
Christopher Bogart e colegas compararam comunidades de software livre e o que cada uma espera de quem quebra a compatibilidade. A conclusão do resumo, que é o que lemos, descreve a cena: normas diferentes **deslocam o custo** da mudança entre as partes [@bogart2021]. Na Volta e Meia, a norma não escrita era "a origem muda, quem lê se vira". O custo andou de mesa em mesa até parar em quem não estava em nenhuma: Iolanda.

E os 31 destinatários? O experimento que [aula:assincrono] conta sugere que cada pessoa responde menos quando vê muitas outras na lista. Há uma pesquisa que contraria o pessimismo comum sobre grupos. Richard Philpot e colegas analisaram 219 brigas de rua filmadas em três países. Em 90,9% delas, **alguém** interveio, e a chance de haver ajuda crescia com o número de presentes [@philpot2020, p. 10 e 13 do manuscrito]. As duas coisas podem ser verdade: cada um ajuda menos, e o grupo ajuda mais.

Por que ninguém ajudou aqui? A ponte é nossa, e não do estudo. Em uma briga, quem está em volta **vê** alguém em perigo. O aviso das 6h10 não mostrava ninguém. Antes de concluir que a equipe é indiferente, pergunte se o aviso deixava ver a pessoa.

::: exercicio Reescreva o aviso
Escreva a mensagem das 6h10 do dia 5 de novembro, em até quatro linhas. Diga também para quem ela vai. Você tem acesso às vendas isoladas e ao calendário de pagamentos.
:::
::: solucao
Uma versão, enviada a Lívia, com cópia para Bento e Eunice: *"Santa Rosa está fora da tabela de vendas há 2 dias. O campo repasse chegou como texto (`"50%"`, `"R$ 30"`). Se não resolvermos até o dia 24, quem vendeu lá não recebe no dia 25. Lívia, é a sua semana: fale hoje com o Caetano, que mudou o campo na versão do dia 3. Se até amanhã às 10h não houver resposta, eu bloqueio a lista de pagamento e aviso a Eunice."*

**Correção, de 0 a 5.** Diz quem fica sem o quê, e quando (2). Traz a mudança observada, com exemplo do valor (1). Tem um nome, e não um grupo (1). Diz o que acontece sozinho se ninguém agir (1). Perde um ponto quem escreve "o Caetano quebrou a carga": ele mudou um campo que ninguém lhe disse que era de pagamento.
:::

**Um degrau acima.** Uma pessoa especialista pergunta, em todo desenho com isolamento, três coisas: quem abre a bandeja, em quanto tempo, e quem fica esperando dentro dela. Quem dirige a rede olha para o próprio painel. Pediu "zero erros na tabela" e recebeu exatamente isso. A regra tirava o erro da tabela e o punha onde a direção não olhava. O indicador que faltava é a idade da carga isolada mais antiga, com o nome da loja.

## Onde as três reações não chegam
- **A mudança que vem com a mudança certa.** A origem avisa, o campo novo entra, o tipo confere, e o processo por trás dele mudou. Só a conversa alcança.
- **A soma de mudanças pequenas.** Cada uma é aceita. Depois de vinte, a tabela tem 60 colunas, metade vazia. Reveja o esquema por inteiro uma vez por ano.
- **O leitor que ninguém conhece.** A definição fala em "todos os leitores". Uma planilha ligada à tabela em 2023 também lê.

::: limite O que não encontramos
Não achamos, nesta busca, estudo que compare equipes que aceitam, isolam ou recusam mudanças e meça o prejuízo de cada escolha. O que apresentamos sobre a reação por tipo de mudança é prática documentada, uma norma da internet e os teoremas desta aula. A frequência das mudanças vem de uma empresa.
:::

# agora
## Exercícios, do balcão à qualificação
::: exercicio 1. Segura para quem?
Uma escola de natação recebe a planilha de alunos com `matricula`, `nome`, `turma` e `nascimento`. A origem troca `nascimento` (data) por `idade` (número). Três leitores usam a tabela: a lista de chamada (`nome`, `turma`), o cálculo da mensalidade (`matricula`, `turma`) e a escolha da piscina infantil (`nascimento`). Dê a reação para cada um e para a tabela.
:::
::: solucao
Lista de chamada e mensalidade: aceitar com aviso, porque nenhuma coluna que usam mudou. Piscina infantil: isolar. Para a tabela inteira, isolar, que é o maior grau.

A conversão de `nascimento` para `idade` perde informação: muitas datas viram a mesma idade, e a idade envelhece sozinha. Falha a segunda condição da definição. Voltar atrás, de `idade` para `nascimento`, é impossível. A pergunta à origem: "podem manter as duas colunas?".
:::

::: exercicio 2. Cabe ou não cabe?
Diga quais mudanças preservam todos os valores: (a) inteiro de 16 bits para `float` de 32; (b) inteiro de 64 bits para `double`; (c) `decimal(10,2)` para `decimal(12,2)`; (d) `decimal(10,2)` para `decimal(10,4)`; (e) data para data com hora.
:::
::: solucao
(a) Sim: $16 - 1 = 15 \le 24$. (b) Não: $63 > 53$. (c) Sim: há mais algarismos no total e as mesmas casas. (d) Não: com o mesmo total, duas casas a mais tiram dois algarismos da parte inteira, e 12345678,90 deixa de caber. (e) Sim como valor, com uma escolha escondida: que hora se põe? Se for meia-noite, "antes do dia 5 ao meio-dia" passa a incluir tudo o que aconteceu no dia 5. O valor cabe, e a condição do significado pede uma conversa.
:::

::: exercicio 3. Traduza sem adivinhar
Volte à rede Volta e Meia. Escreva a consulta que calcula quanto pagar para `"50%"` e `"R$ 30"`, e que deixa **vazio** o que não reconhece.
:::
::: solucao
```sql rodar
create table chegou (peca int, preco int, repasse text);
insert into chegou values
    (1, 100, '50%'), (2, 200, 'R$ 30'), (3, 80, '40%'),
    (4, 60, 'metade');

select peca, preco, repasse,
    case
        when regexp_full_match(repasse, '[0-9]+%')
            then preco * replace(repasse, '%', '')::int // 100
        when regexp_full_match(repasse, 'R\$ [0-9]+')
            then replace(repasse, 'R$ ', '')::int
    end as a_pagar
from chegou
order by peca;
```
O `CASE` não tem `ELSE`. "metade" fica vazio, e a linha vai para a bandeja sozinha, sem arrastar a loja. Um `ELSE preco / 2` pagaria a pessoa hoje, e esconderia todos os formatos futuros atrás de um palpite.

Antes de usar: quem define se o valor fixo é por peça ou por venda? A consulta supõe por peça.
:::

::: exercicio 4. O esquema comum de muitos arquivos
Uma pasta tem arquivos com esquemas diferentes. Escreva uma função que calcule o esquema comum: a união das colunas, com o tipo mais largo entre inteiros e a palavra `conflito` quando os tipos não combinam. Mostre que a ordem dos arquivos não altera o resultado, inclusive com três arquivos.
:::
::: solucao
```python rodar
largura = {"int32": 1, "int64": 2}


def juntar(a, b):
    if a == b or b is None:
        return a
    if a is None:
        return b
    if a in largura and b in largura:
        return max(a, b, key=largura.get)
    return "conflito"


def esquema_comum(arquivos):
    comum = {}
    for campos in arquivos:
        for nome, tipo in campos.items():
            comum[nome] = juntar(comum.get(nome), tipo)
    return dict(sorted(comum.items()))


jan = {"id": "int32", "valor": "int32"}
fev = {"id": "int64", "valor": "int32", "cupom": "text"}
mar = {"id": "int32", "valor": "text"}
print(esquema_comum([jan, fev, mar]))
print(esquema_comum([mar, fev, jan]))
```
`juntar` é um máximo em uma ordem: ausente, depois `int32`, depois `int64`, e `conflito` acima de tudo. Texto fica ao lado dos inteiros, e o menor grau acima dos dois é `conflito`. Falta conferir que `conflito` se conserva. Nos dois sentidos, `juntar("conflito", x)` devolve `conflito` para qualquer `x`: se são iguais, devolve o próprio; se não, `conflito` não está em `largura` e cai na última linha. A função devolve sempre o menor grau que fica acima dos dois. Essa operação é comutativa e associativa em qualquer ordem em que ela exista, e a sequência dos arquivos deixa de importar.

Uma versão que devolvesse `text` no conflito também não dependeria da ordem. Ela só trocaria um aviso por silêncio.
:::

::: exercicio 5. Quanto tempo até o primeiro susto
Uma origem muda o tipo de `valor` para texto na segunda-feira. Todos os valores são inteiros, menos os que têm centavos, uma em cada 500 linhas. Chegam 100 linhas por dia. O pacote converte texto inteiro e recusa o resto. (a) Qual a chance de a carga de segunda passar? (b) Em média, em que dia aparece a primeira recusa? (c) O que você muda para saber na própria segunda?
:::
::: solucao
(a) $(1 - 1/500)^{100} \approx 0{,}819$. Passa em quatro de cada cinco vezes.

(b) A chance de recusa em um dia é cerca de $0{,}181$, e o número de dias até a primeira segue a distribuição geométrica, com média $1/0{,}181 \approx 5{,}5$ dias. Em 55% das vezes, os três primeiros dias passam limpos, e a recusa aparece longe da causa.

(c) Compare o **esquema** antes de gravar. A mudança de tipo aconteceu na segunda, para todas as linhas. Só o valor que a denuncia é raro.
:::

::: exercicio 6. Qualificação: a rede que não pode parar
Uma central fictícia de 40 cooperativas de táxi recebe corridas em uma tabela única. Fatos: (1) cada cooperativa escolhe o próprio sistema, e há 9 fornecedores; (2) em média, um esquema muda a cada 12 dias; (3) o repasse aos motoristas sai toda sexta às 16h; (4) uma análise de demanda usa a tabela de hora em hora e tolera um dia de falta; (5) a coluna `telefone_passageiro` apareceu em uma cooperativa na semana passada; (6) a equipe tem três pessoas e nenhuma trabalha no fim de semana; (7) o diretor pede "nenhuma carga recusada".

Escreva a política de mudança de esquema em uma página. Diga o que ela não resolve.
:::
::: solucao
**Reações, por leitor.** O repasse usa quatro ou cinco colunas; elas ficam em uma lista, e qualquer mudança nelas isola a carga daquela cooperativa. A análise de demanda aceita coluna a mais, e aceita um dia sem uma cooperativa, desde que a tela diga quantas das 40 entraram.

**O relógio.** A idade máxima da bandeja sai da sexta às 16h, e não de um número redondo. Uma carga isolada na quinta de manhã tem um dia. Uma isolada na sexta às 14h tem duas horas: a cooperativa recebe um aviso de que o repasse dela sairá na segunda, com valor calculado pelo formato antigo até lá, se ela concordar. No fim de semana ninguém olha, e a política diz isso.

**O telefone.** Não é aceito com valores. A central registra nome, tipo e dia, pergunta à cooperativa por que envia e pede que pare. O que já foi copiado vai para a pessoa responsável por proteção de dados decidir.

**A frase do diretor.** "Nenhuma carga recusada" se cumpre aceitando tudo, e piora o repasse. Proponha outra: "nenhum motorista descobre a falta antes de nós".

**Os 9 fornecedores.** Mudança a cada 12 dias em 40 cooperativas quer dizer que o mesmo fornecedor muda várias de uma vez. Combinar aviso com 9 empresas rende mais do que com 40.

**O que não resolve.** Mudança de significado; cooperativa que muda na sexta às 15h50; e a dependência da lista de colunas do repasse, que alguém precisa manter.

**Correção, de 0 a 10.** Separa os dois leitores (2). Tira o prazo do calendário do repasse (2). Trata o telefone sem copiar valores e sem decidir a parte jurídica (2). Responde ao diretor com outro indicador (1). Percebe que a causa se agrupa por fornecedor (1). Diz o que acontece no fim de semana (1) e o que a política não alcança (1). Quem propõe "um esquema único obrigatório em 30 dias" sem dizer com que poder fica abaixo de 5.
:::

## Uma pesquisa pequena, com o registro que você já tem
**Pergunta.** Na sua organização, que mudanças de esquema chegaram no último ano, e quanto tempo cada uma levou para ser percebida por gente?

**Método.** Leia os esquemas guardados com cada versão da tabela ou com cada arquivo. Compare versões vizinhas e classifique: coluna a mais, a menos, tipo alargado, tipo trocado, nome trocado. Para cada mudança, procure a primeira mensagem, tarefa ou correção que a menciona. O intervalo entre as duas datas é o tempo até perceber.

**Dado.** Uma linha por mudança, com origem, classe, dia em que chegou, dia em que alguém falou dela e quem falou: a origem, a equipe de dados ou quem usa.

**Ameaças à validade.** Mudança de significado não deixa rastro no esquema, e fica fora da contagem. Mudança que ninguém notou até hoje entra com tempo desconhecido; retirá-la faz o tempo médio parecer menor. Conversas de corredor não têm data.

**Por que vale.** A última coluna. Se a maioria das mudanças foi descoberta por quem usa, você tem o argumento para a conversa de [aula:confirmarorigem].

# lembrar
## O que é prova, o que foi medido e o que é escolha
**Provado aqui.** A reação mais forte não depende da ordem de exame. O inteiro de $b$ bits cabe no ponto flutuante quando $b - 1 \le p$. Ler por número resiste a troca de nome, desde que nenhum número seja reaproveitado. Nenhum programa que leia só os arquivos decide sempre se a unidade mudou.

**Observado aqui.** O que o `deltalake` 1.7.0 aceita e recusa, e o que o DuckDB lê por nome e por número. Outra versão pode mudar.

**Medido por outros.** As frequências do Google, em uma empresa; os 100 problemas de projetos abertos; as táticas de 25 pessoas entrevistadas. Nenhum desses números descreve a sua origem.

**Escolha.** Isolar o que ninguém previu, registrar coluna desconhecida sem os valores e dar idade máxima à bandeja são recomendações desta aula. Têm preço, e você pode discordar com bons motivos.

**Até onde lemos.** Das 15 obras desta aula, três foram lidas só no resumo: a do Hecataeus, a das comunidades de software livre e a dos modelos de linguagem. Das outras, lemos as partes indicadas nas fontes.

## O debate: ser tolerante ou ser rigoroso
::: debate Aceitar com tolerância ou cobrar o formato?
**Tolerar.** Mundos com muitas origens e nenhum chefe comum dependem disso. Quem recusa tudo para de receber. O esquema fraco foi usado por 11 das 25 pessoas ouvidas por Overeem, quase sempre porque dá pouco trabalho no começo [@overeem2021, p. 14].

**Cobrar.** Um defeito aceito vira costume, e outros passam a depender dele. O conselho de arquitetura da internet descreve esse ciclo e observa que os sistemas tendem a um de dois extremos: quase todos rigorosos ou quase todos permissivos [@rfc9413, seções 4.1 e 4.2].

**Onde cada lado ganha.** A própria RFC separa duas coisas que o debate mistura: tolerar o inesperado e prever a **extensão**. Um formato que diz de antemão o que fazer com um campo desconhecido torna esse campo esperado [@rfc9413, seção 2.2]. É o que a sua lista de reações faz. Ela não é tolerante nem rigorosa: é escrita antes.
:::

## Perguntas em aberto
::: aberto Quando a tradução escrita por um modelo merece confiança?
Roman Malyi e Pavlo Serdyuk testaram modelos de linguagem para recomendar como evoluir um esquema, e relatam que o tipo e a qualidade do contexto fornecido mudam bastante a resposta [@malyi2025]. O teorema dos dois mundos vale para esses modelos também: sem informação de fora, a unidade continua indecidível. Uma investigação viável: reúna mudanças reais em que a origem confirmou o significado, peça a tradução a um modelo sem mostrar a resposta e conte separadamente os erros de **forma**, que um teste pega, e os de **significado**. A ameaça principal é o modelo ter visto o projeto aberto de onde veio o exemplo.
:::
::: aberto Quanto custa uma carga isolada por hora?
As equipes medem erros na tabela. O custo de quem espera na bandeja quase não aparece em indicador nenhum. Para medi-lo, ligue cada carga isolada à decisão que ela alimenta e registre o que atrasou. A dificuldade é o contrafactual: algumas cargas isoladas teriam causado um dano maior se passassem.
:::

## O que faria esta aula mudar de conselho
- Se quase toda mudança da sua origem for coluna nova e inofensiva, a revisão humana de cada uma vira ritual. Automatize e olhe por amostra.
- Se a bandeja nunca for aberta em um dia, isolar é pior do que recusar com barulho. A escolha certa supõe que alguém olhe.
- Se a origem e o leitor forem da mesma equipe e publicados juntos, um teste antes da publicação substitui quase tudo isto.

## Cinco perguntas para a segunda-feira
1. Onde está escrito o esquema combinado, e quando ele foi comparado com o que chega?
2. Que colunas decidem dinheiro, prazo ou direito de alguém? Quem as muda sabe disso?
3. Qual é a carga isolada mais antiga hoje, e quem espera dentro dela?
4. Se chegar uma coluna com dado pessoal amanhã, até onde ela viaja antes de alguém ver?
5. A última mudança foi descoberta por quem: a origem, a equipe de dados ou a pessoa prejudicada?
