# ideia
## Achar e decidir são duas perguntas, e elas podem discordar
A primeira passada pediu o ponto em que o leitor procura e o dono decide. Para usar isso em um caso difícil, as duas metades precisam de definição.

::: definicao Os dois critérios de lugar
Seja $L$ o conjunto de lugares possíveis para uma regra $r$: funções, arquivos, módulos, sistemas.

- **Critério do leitor.** Cada pessoa que procura $r$ abre os lugares em certa ordem e paga um custo por lugar aberto. $B(\ell)$ é o custo médio de achar $r$ quando ela está em $\ell$.
- **Critério do dono.** Alguém tem autoridade para mudar $r$. $M(\ell)$ é o custo de essa pessoa fazer a mudança quando $r$ está em $\ell$: arquivos abertos, outras equipes consultadas, publicações.

Um lugar é bom quando $n_b\,B(\ell) + n_m\,M(\ell)$ é pequeno, com $n_b$ procuras e $n_m$ mudanças por mês.
:::

A soma explica por que o conselho "ponha onde faz sentido" gera briga. Quem lê muito e muda pouco olha para $B$. Quem muda toda semana olha para $M$. As duas pessoas têm razão sobre a parte delas.

Ela também mostra que há mais de um conserto. Mudar o código de lugar mexe em $B$ e em $M$ ao mesmo tempo, e custa. Um nome melhor mexe só em $B$, e costuma custar menos.

```svg alt="Quatro casos: o leitor acha ou não acha, e quem decide mora ali ou longe" legenda="Leia a coluna para saber se alguém encontra o código e a linha para saber se quem decide a regra mora ali. Cada caixa traz o conserto mais barato."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="110" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">o leitor acha</text><text x="294" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">o leitor não acha</text><rect x="20" y="58" width="176" height="78" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="108" y="92" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">lugar certo</text><text x="108" y="116" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">deixe como está</text><rect x="204" y="58" width="176" height="78" rx="9" fill="#33300f" stroke="#facc15" stroke-width="2"/><text x="292" y="92" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">falta uma placa</text><text x="292" y="116" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">nome, índice, link</text><rect x="20" y="172" width="176" height="78" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="108" y="206" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">falta um caminho</text><text x="108" y="230" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">chame quem decide</text><rect x="204" y="172" width="176" height="78" rx="9" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2"/><text x="292" y="206" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">gaveta da recepção</text><text x="292" y="230" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">mude na próxima vez</text><text x="200" y="48" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">quem decide mora aqui</text><text x="200" y="162" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">quem decide mora longe</text></svg>
```

A palavra **dono** aqui é a da aula [aula:srp]: quem pede a mudança e responde por ela. Não é quem escreveu a linha.

## O nome é metade do endereço
Ninguém procura em um arquivo pelo que ele contém. Procura pelo que o nome promete. Por isso a questão do lugar é, em parte, uma questão de palavras, e as palavras das pessoas concordam pouco.

George Furnas e colegas pediram a pessoas que dessem nome a objetos em cinco domínios. Em todos, duas pessoas preferiram o mesmo termo com probabilidade menor que 0,20. Dar acesso por um único nome, escolhido por quem projetou, falharia de 80% a 90% das vezes em muitas situações comuns [@furnas1987].

Com programas, o resultado foi parecido. Dror Feitelson e colegas pediram a 334 pessoas que nomeassem variáveis, constantes e funções em cenários descritos. Em 47 perguntas, a chance mediana de duas pessoas darem o mesmo nome completo foi de 6,9% [@feitelson2022, p. 6].

O mesmo estudo traz a boa notícia. Depois de escolhido, o nome costuma ser entendido pela maioria [@feitelson2022, p. 6]. **Inventar o nome que o outro usaria é difícil. Reconhecer um nome bom, não tanto.** A consequência para o lugar: conte com alguém que passa os olhos por uma lista de nomes, mais do que com alguém que adivinha o seu.

## Três tradições respondem "onde?" com medos diferentes
**A dos objetos** quer dado e comportamento juntos. Martin Fowler chama de *modelo anêmico* o desenho em que os objetos só guardam valores e toda a regra mora em serviços ao redor. O argumento dele é de custo: paga-se o trabalho de ligar objetos ao banco sem receber o que os objetos oferecem [@fowler2003anemico]. O medo é a regra espalhada.

**A dos sistemas** quer a função onde há conhecimento para completá-la. Jerome Saltzer, David Reed e David Clark abrem o artigo de 1984 dizendo que escolher as fronteiras entre funções talvez seja a principal atividade de quem projeta sistemas [@saltzer1984, p. 1]. O argumento deles empurra a função para cima, para perto de quem a usa. O medo é a garantia que parece completa e não é.

**A dos dados** quer a conta perto das linhas que ela lê. Se o programa pergunta, espera, pergunta de novo, boa parte do tempo vai para a rede. Mandar o procedimento inteiro para o banco evita essa conversa [@kleppmann2017, p. 254]. O medo é a viagem.

As três não disputam o mesmo caso. A primeira fala de *mudança*, a segunda de *correção*, a terceira de *tempo*. Quando alguém disser "isso está no lugar errado", pergunte qual dos três está em jogo. Boa parte da discussão termina ali.

## O que fica com as aulas vizinhas
[aula:camadas] trata de quem pode depender de quem. [aula:ocultar] trata do que um módulo esconde. [aula:bordafina] trata da mesma regra em vários canais, e [aula:chamardireto], do custo de atravessar a rede. Aqui a pergunta é anterior: dada uma linha de regra, em qual desses lugares ela mora.

# imagine
## A gaveta acerta no leitor e esconde quem decide
A história das luvas mostra bem o primeiro critério. A enfermeira tem uma ordem de procura, a sala de curativos vem antes, e a recepção nem entra na lista. O custo não apareceu para quem guardou. Apareceu depois, para outra pessoa, como uma caixa comprada sem precisar.

A analogia engana em dois pontos.

- **Uma luva só existe em um lugar.** Uma regra pode existir em dois. A enfermeira que não acha as luvas percebe a falta. Quem não acha a regra da multa escreve outra, e ninguém percebe até as duas discordarem.
- **A gaveta não decide nada.** Luvas não mudam de preço. Uma regra muda, e alguém responde por ela. É a metade do dono, que a história deixa de fora.

O posto também tem uma saída que o código herda: a placa. Se as luvas precisam ficar na farmácia por controle de estoque, um cartaz na sala de curativos resolve a procura sem mover a caixa. No programa, a placa é um nome, um atalho, uma linha na documentação ou uma função pequena que só chama a certa.

# preveja
## Procura-se pelo sintoma, e o sintoma mora em outro lugar
A pergunta da aula tem uma resposta que se calcula. A que vem depois não: onde uma pessoa nova abriria primeiro?

Andrew Ko e colegas filmaram dez estudantes com experiência em Java em um programa de desenho de 508 linhas que nenhuma conhecia. Eram cinco tarefas em 70 minutos. De 48 inícios de tarefa, 40 começaram por uma busca de texto. Em média, **88% das buscas não levaram a nada que servisse depois** [@ko2006, p. 977].

Um exemplo do estudo parece feito para esta aula. Em uma das tarefas de conserto, metade das pessoas abriu primeiro a classe `PencilPaint`, "pintura a lápis". O arquivo que importava tinha um nome genérico, `PaintWindow` [@ko2006, p. 977]. O nome específico atraiu, e o genérico não avisou.

É uma amostra pequena, com um programa e o editor de 2006. As porcentagens não valem para a sua equipe. O mecanismo é o que interessa: a pessoa transforma o sintoma em uma palavra e procura a palavra.

Outros autores chegaram ao mesmo ponto por uma teoria. Joseph Lawrance e colegas compararam quem depura com um animal que segue o cheiro da presa. Com dez profissionais, um modelo que usava só pistas e ligações entre trechos previu a navegação melhor do que modelos comparáveis sem as pistas [@lawrance2013]. O "cheiro" é a palavra que aparece no nome do arquivo.

## "O nome certo é óbvio"
Imagine que vinte pessoas de uma equipe digam como chamariam a função da multa. As respostas abaixo são inventadas para a aula. Antes de ler a saída, dê um palpite: quantos nomes você teria de aceitar para atender 80% delas?

```python rodar
from collections import Counter

nomes = Counter(
    multa=5,
    valor_multa=4,
    calcular_multa=4,
    taxa_atraso=3,
    cobranca=2,
    preco_atraso=1,
    penalidade=1,
)
total = nomes.total()

mesmo = sum((n / total) ** 2 for n in nomes.values())
print(f"mesmo nome por acaso: {mesmo:.0%}")

achou = 0
for quantos, (nome, n) in enumerate(nomes.most_common(4), 1):
    achou += n
    print(quantos, f"{achou / total:.0%}", "com", nome)

com_multa = sum(n for nome, n in nomes.items() if "multa" in nome)
print(f"busca pelo pedaço 'multa': {com_multa / total:.0%}")
```

A chance de duas pessoas darem o mesmo nome é a soma dos quadrados das proporções, a mesma conta usada no estudo de Feitelson [@feitelson2022, p. 6]. Deu 18%, mesmo com um nome claramente favorito.

Compare as duas últimas linhas. São precisos quatro nomes inteiros para cobrir 80% das pessoas. O pedaço `multa`, sozinho, cobre 65%. Daí uma recomendação da aula: **ponha no nome a palavra do negócio, inteira e sem abreviar**. Quem busca por um pedaço acha, mesmo que tivesse escolhido outro nome.

## "Eu leria o corpo antes de usar"
Na parte "Quebre de propósito", a pessoa nova acreditou em `ler_atraso_magico`. A primeira reação de muita gente é dizer que ela deveria ter lido a função. Ler todas as funções que se chamam custaria o dia inteiro. O nome existe para dispensar a leitura.

E nomes razoáveis já dividem opiniões. Feitelson perguntou o que faz `pay(hours, rate)`, em português `pagar(horas, valor)`, em uma fábrica. Entenderam que ela *calcula* o valor 49 pessoas. Entenderam que ela *transfere* o dinheiro, 36 [@feitelson2022, p. 6]. Se metade da equipe acha que a função só faz conta, alguém vai chamá-la dentro de um relatório.

A diferença entre calcular e transferir é uma diferença de lugar. A conta mora na regra. A transferência fala com um banco. Quando um nome deixa dúvida entre as duas, o mais provável é que a função esteja em dois lugares ao mesmo tempo.

# rodar
## A melhor ordem de procura é chance dividida por custo
Transforme a procura em números. A regra da multa está em um de três arquivos. Você tem um palpite sobre a chance de cada um e sabe quantas linhas teria de ler. Em que ordem abrir?

::: teorema Ordem ótima de procura
A regra está em exatamente um dos lugares $1, \dots, n$. O lugar $i$ a contém com chance $p_i$ e custa $c_i > 0$ para ler. Quem lê o lugar certo reconhece a regra e para. O custo médio é mínimo quando os lugares são abertos em ordem decrescente de $p_i / c_i$.
:::

::: demonstracao
Numere os lugares na ordem em que são abertos. O custo médio é $\sum_i p_i \sum_{j \le i} c_j$.

Tome dois vizinhos na ordem, $a$ logo antes de $b$, e troque os dois. Quem está antes ou depois do par não muda de custo, porque a soma das linhas lidas até lá é a mesma. Se a regra está em $a$, a troca acrescenta $c_b$. Se está em $b$, a troca economiza $c_a$. A variação é
$$ \Delta = p_a c_b - p_b c_a. $$
Ela é negativa exatamente quando $p_a / c_a < p_b / c_b$. Logo, uma ordem que tem um vizinho de razão menor na frente de um de razão maior pode ser melhorada. Trocar vizinhos fora de ordem termina na ordem decrescente, sem nunca aumentar o custo. Partindo de qualquer ordem, chega-se a ela, então nenhuma é melhor.
:::

O programa testa as seis ordens possíveis. As chances e os tamanhos são inventados.

```python rodar
from itertools import permutations

lugares = {
    "atrasos.py": (0.20, 40),
    "multas.py": (0.45, 60),
    "tela.py": (0.35, 200),
}


def media(ordem):
    lidas = total = 0
    for nome in ordem:
        chance, linhas = lugares[nome]
        lidas += linhas
        total += chance * lidas
    return round(total, 1)


for ordem in sorted(permutations(lugares), key=media):
    print(media(ordem), " > ".join(ordem))

for nome, (chance, linhas) in lugares.items():
    print(nome, round(1000 * chance / linhas, 2))
```

A melhor ordem lê 152 linhas em média. A pior, 253. E veja a posição de `tela.py`: ela tem 35% de chance, quase o dobro de `atrasos.py`, e mesmo assim fica por último. Um arquivo de 200 linhas afasta a procura, mesmo quando é um bom palpite.

```svg alt="Duas ordens de procura. Começando por multas, lê-se 60, 100 ou 300 linhas; começando pela tela, 200, 260 ou 300" legenda="Cada barra é o total de linhas lidas até achar o código naquele arquivo. O arquivo comprido no começo encarece todas as outras respostas."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">linhas lidas até achar, se estiver em</text><text x="16" y="54" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">multas.py primeiro</text><text x="384" y="54" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">média: 152</text><text x="16" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">multas</text><rect x="84" y="68" width="48" height="18" rx="4" fill="#34d399"/><text x="140.0" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">60</text><text x="16" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">atrasos</text><rect x="84" y="96" width="80" height="18" rx="4" fill="#34d399"/><text x="172.0" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">100</text><text x="16" y="138" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">tela</text><rect x="84" y="124" width="240" height="18" rx="4" fill="#34d399"/><text x="332.0" y="138" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">300</text><text x="16" y="172" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">tela.py primeiro</text><text x="384" y="172" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">média: 247</text><text x="16" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">tela</text><rect x="84" y="186" width="160" height="18" rx="4" fill="#fb8b8b"/><text x="252.0" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">200</text><text x="16" y="228" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">multas</text><rect x="84" y="214" width="208" height="18" rx="4" fill="#fb8b8b"/><text x="300.0" y="228" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">260</text><text x="16" y="256" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">atrasos</text><rect x="84" y="242" width="240" height="18" rx="4" fill="#fb8b8b"/><text x="332.0" y="256" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">300</text></svg>
```

A prova supõe que quem lê o lugar certo reconhece a regra. Ko mostrou que isso falha: nomes ruins fazem a pessoa passar por cima. Nesse caso ela volta ao mesmo arquivo, e o custo real é maior que o do modelo.

## O que vale uma convenção
Agora inverta o papel. Você é quem *guarda*. Se a pessoa segue a melhor ordem, achar a regra em `multas.py` custa 60 linhas. Em `atrasos.py`, 100. Em `tela.py`, 300. **O mesmo código custa cinco vezes mais para ser achado no último lugar da lista do que no primeiro.**

Uma convenção de equipe age sobre os $p_i$. Se todo mundo sabe que preço mora em `multas.py`, a chance ali vai a quase 100%, e a média cai de 152 para 60 linhas. A economia aparece uma vez por procura, e o custo de combinar a convenção se paga uma vez. Pela mesma conta, uma convenção que metade da equipe ignora vale pouco: as chances continuam espalhadas.

A escolha entre "a gaveta mais lógica" e "a gaveta que todo mundo já abre" fica clara. Com o critério do leitor, vence a segunda. Um lugar um pouco menos elegante e muito conhecido ganha de um perfeito que ninguém imagina.

## Repetir uma etapa só é inofensivo em um caso
Na parte "Quebre de propósito", a multa foi aplicada duas vezes. Nem toda etapa repetida faz estrago. Dá para dizer exatamente quais fazem.

::: definicao Etapa idempotente
Uma função $f$ de um conjunto nele mesmo é **idempotente** quando $f(f(x)) = f(x)$ para todo $x$.
:::

::: teorema Quando a camada distraída não faz mal
Se $k \ge 1$ camadas aplicam $f$ em sequência, o resultado é igual ao de uma só camada para todo $x$ e todo $k$ se, e somente se, $f$ é idempotente.
:::

::: demonstracao
Se o resultado é igual para todo $k$, tome $k = 2$: é a definição. No outro sentido, por indução: para $k = 1$ não há o que provar. Se $f^{k}(x) = f(x)$, então $f^{k+1}(x) = f(f^{k}(x)) = f(f(x)) = f(x)$.
:::

```python rodar
from html import escape


def multa(dias):
    return dias * 2


def limitar(dias):
    return min(dias, 30)


etapas = {
    "tirar espaços": (str.strip, "  escada "),
    "limitar a 30": (limitar, 45),
    "arredondar": (round, 7.6),
    "dobrar": (multa, 3),
    "escapar HTML": (escape, "serra & lima"),
}
for nome, (etapa, dado) in etapas.items():
    uma = etapa(dado)
    duas = etapa(uma)
    print(f"{nome}: {uma!r} -> {duas!r}", uma == duas)
```

Tirar espaços, limitar e arredondar aguentam repetição. Dobrar não aguenta. Escapar texto para HTML também não: o `&` vira `&amp;`, e na segunda vez o `&` de `&amp;` é escapado de novo. Quem já viu `&amp;amp;` em uma página viu duas camadas que não combinaram quem faria o trabalho.

Isso dá uma prioridade. Converter unidade, aplicar taxa, somar imposto, ajustar fuso e escapar texto **precisam de um lugar só e de um nome que avise**. Normalizar e limitar toleram descuido. Se o tempo é curto, comece a arrumação pelas primeiras.

## O tipo fecha a porta que o nome deixa entreaberta
O nome avisa quem lê. O tipo avisa quem não leu. Se dias e reais forem tipos diferentes, aplicar a multa sobre uma multa deixa de ser possível.

```python rodar falha
from dataclasses import dataclass


@dataclass(frozen=True)
class Dias:
    valor: int


@dataclass(frozen=True)
class Reais:
    valor: int


def multa(atraso):
    if not isinstance(atraso, Dias):
        raise TypeError(f"multa espera Dias, veio {atraso}")
    return Reais(atraso.valor * 2)


print(multa(Dias(3)))
print(multa(multa(Dias(3))))
```

O erro aponta a linha que chamou e diz o que veio. A etapa agora vai de um conjunto para *outro*, de `Dias` para `Reais`, e a composição `multa(multa(x))` perdeu o sentido. Aqui a conferência é feita durante a execução. Um verificador de tipos acharia o mesmo erro sem rodar, a partir das anotações `atraso: Dias` e `-> Reais`.

O preço é mais cerimônia para somar e mostrar valores. Vale para as grandezas que atravessam módulos. Dentro de uma função de três linhas, um número resolve.

# linhas
## Quatro perguntas, na ordem em que eliminam lugares
O desafio da aula usou duas perguntas. Com casos reais, quatro resolvem mais, e a ordem importa: as primeiras cortam opções, as últimas desempatam. A lista é desta aula.

1. **A regra continua valendo sem este canal?** Se vale também por telefone, por arquivo ou por agente, ela não mora na tela.
2. **Quem tem conhecimento para completá-la?** Se só um ponto do sistema sabe tudo o que ela exige, ela mora ali, mesmo que haja uma cópia parcial antes.
3. **Quem pede a mudança?** Ela mora no módulo que essa pessoa ou área já faz mudar.
4. **Quanto dado ela lê para devolver quanto?** Se lê muito e devolve pouco, a *execução* pode ir para perto do dado.

Aplique às linhas do exemplo.

| Linha | O que faz | Pergunta que decide | Lugar |
|---|---|---|---|
| 1 | guarda os atrasos | 2: só o armazenamento sabe o formato | armazenamento |
| 7 | devolve os dias | 2 | armazenamento |
| 10 | multiplica por 2 | 1 e 3: vale por telefone, e a diretoria decide | regra |
| 4 | lê e multiplica | nenhuma: junta dois donos | dividir em duas |
| 13 | mostra lado a lado | 1: só existe na tela | tela |

A quarta pergunta fala de *onde roda*, e as três primeiras, de *onde está escrito*. Confundir as duas é a origem de muita discussão sobre banco de dados. O texto da regra pode morar em um arquivo da equipe de cobrança e ser executado dentro do banco.

## Mudar a etapa de lugar pode mudar o resultado
"Só movi a linha" parece seguro. Depende do que a linha faz e do que ela atravessou. O caso mais comum é trocar a ordem entre uma conta e uma soma.

::: teorema Quando uma conta pode atravessar a soma
Seja $f$ uma função de números para números. Vale $f(x_1 + \dots + x_n) = f(x_1) + \dots + f(x_n)$ para toda lista não vazia se, e somente se, $f(x + y) = f(x) + f(y)$ para todo par.
:::

::: demonstracao
A ida é o caso $n = 2$. A volta é por indução. Para $n = 1$, os dois lados são $f(x_1)$. Se vale para $n$, chame $s = x_1 + \dots + x_n$. Então $f(s + x_{n+1}) = f(s) + f(x_{n+1})$, e $f(s)$ é a soma das parcelas pela hipótese.
:::

Multiplicar por 2 passa no teste. Arredondar, não. Limitar a um teto também não.

```python rodar
from decimal import ROUND_HALF_UP, Decimal

CENTAVO = Decimal("0.01")


def centavos(valor):
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


multas = [Decimal("0.335")] * 3
por_item = sum(centavos(m) for m in multas)
no_total = centavos(sum(multas))
print("arredonda cada uma:", por_item)
print("arredonda a soma:  ", no_total)

dobro = [2 * m for m in multas]
print("dobrar comuta com somar:", sum(dobro) == 2 * sum(multas))
```

Três multas de 0,335 dão 1,02 se cada uma for arredondada e 1,01 se o arredondamento vier no fim. Nenhum dos dois é erro de programação. São **duas regras**, e quem escolhe é quem responde pela cobrança. Com $n$ parcelas arredondadas ao centavo, a soma se afasta do valor exato em até $n \times 0{,}005$. Em um milhão de linhas, o limite é de 5.000 reais.

Por isso mover um arredondamento da tela para o banco, ou do item para o total, não é arrumação. É mudança de regra, com dono e com teste.

## Quando o cálculo deve rodar dentro do banco
A pergunta de entrevista sobre somar um milhão de linhas tem pesquisa por trás. Alvin Cheung, Samuel Madden, Owen Arden e Andrew Myers fizeram um sistema que divide um programa entre o servidor da aplicação e o do banco. Ele mede a execução, monta um grafo com o que cada passo entrega ao outro e resolve um problema de otimização: cortar o mínimo de comunicação, sem passar de um limite de trabalho no banco [@cheung2012, p. 1476].

A aula [aula:chamardireto] mostra o corte mínimo entre dois processos. O que muda aqui é a **folga**: quanto processamento o banco ainda aguenta. O programa testa todas as divisões de uma tarefa de quatro passos. Os números são inventados.

```python rodar
from itertools import product

passos = ["buscar", "filtrar", "somar", "formatar"]
cpu = {"buscar": 0, "filtrar": 3, "somar": 2, "formatar": 1}
rede = {
    ("buscar", "filtrar"): 900,
    ("filtrar", "somar"): 80,
    ("somar", "formatar"): 1,
}


def melhor(folga):
    opcoes = []
    for lados in product(["banco", "app"], repeat=len(passos)):
        onde = dict(zip(passos, lados))
        if onde["buscar"] == "app" or onde["formatar"] == "banco":
            continue
        no_banco = [p for p in passos if onde[p] == "banco"]
        if sum(cpu[p] for p in no_banco) > folga:
            continue
        kb = sum(v for (a, b), v in rede.items() if onde[a] != onde[b])
        opcoes.append((kb, no_banco))
    return min(opcoes)


for folga in [6, 4, 2]:
    kb, no_banco = melhor(folga)
    print(f"folga {folga}: {kb} KB, no banco: {', '.join(no_banco)}")
```

```svg alt="Três linhas com os quatro passos. Com folga 6, três passos ficam no banco; com folga 4, dois; com folga 2, um" legenda="A linha tracejada é a rede. Quanto menos folga o banco tem, mais cedo o trabalho sai dele e mais dado viaja."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="400">azul: no banco</text><text x="384" y="24" font-size="15" fill="#34d399" text-anchor="end" font-weight="400">verde: na aplicação</text><text x="16" y="56" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">folga 6</text><text x="384" y="56" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">1 KB na rede</text><rect x="16" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">buscar</text><rect x="111" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="152.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filtrar</text><rect x="206" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="247.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">somar</text><rect x="301" y="66" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">formatar</text><path d="M295 60V106" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><text x="16" y="132" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">folga 4</text><text x="384" y="132" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">80 KB na rede</text><rect x="16" y="142" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">buscar</text><rect x="111" y="142" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="152.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filtrar</text><rect x="206" y="142" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">somar</text><rect x="301" y="142" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">formatar</text><path d="M200 136V182" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><text x="16" y="208" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">folga 2</text><text x="384" y="208" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">900 KB na rede</text><rect x="16" y="218" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">buscar</text><rect x="111" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filtrar</text><rect x="206" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">somar</text><rect x="301" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">formatar</text><path d="M105 212V258" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/></svg>
```

Com folga, filtrar e somar vão para o banco, e atravessa 1 KB. Sem folga, a melhor divisão *permitida* carrega 900 KB. A resposta ótima mudou sem que uma linha do programa mudasse.

Os autores observaram isso com carga de verdade. Com 16 núcleos no banco, a divisão automática pôs quase toda a lógica lá, igual à versão feita à mão. Limitado a três núcleos e com muita demanda, o banco virou gargalo, e a versão com tudo no banco perdeu para a que deixava a lógica na aplicação [@cheung2012, p. 1479]. O ganho máximo que eles relatam é de 3 vezes na demora e 1,7 vez na vazão, em testes padronizados e com a rede respondendo em 2 milissegundos.

Outro grupo olhou o problema de dentro do banco. Karthik Ramachandra e colegas explicam por que funções escritas em SQL Server ficavam lentas: elas eram chamadas uma vez por linha, com troca de contexto a cada chamada, e o otimizador não enxergava o que havia dentro [@ramachandra2017, p. 3]. Ao traduzir a função para uma expressão da própria consulta, um exemplo caiu de 24,2 para 0,8 segundo [@ramachandra2017, p. 11]. **"No banco" não garante "perto do dado".** Um laço dentro do banco ainda é um laço.

Fowler pesa o outro lado: compreensão, duplicação, teste, troca de fornecedor. A posição dele é que a facilidade de mudar vem primeiro e cede a um problema de desempenho crítico. Nesse caso, ele sugere escrever a consulta como *fonte de dados*, com o mínimo possível de regra dentro [@fowler2003sql]. Kleppmann lista os incômodos do código no banco: depurar, versionar, testar e acompanhar são mais difíceis, e um procedimento ruim atrapalha todas as aplicações que dividem aquele banco [@kleppmann2017, p. 255].

Junte os quatro e sai uma regra de uso, que é inferência desta aula:

- **filtrar, juntar e somar** vão para o banco, porque reduzem o que viaja;
- **a definição** ("atraso conta a partir do segundo dia útil") fica em um lugar com nome, dono e teste, seja uma função, seja uma visão versionada junto do código;
- **a decisão de mover** tem número antes e depois, e é revista quando a carga do banco muda.

## Certas regras só ficam completas na ponta
Saltzer, Reed e Clark contam um caso do MIT. A rede conferia cada pacote em cada trecho. As pessoas que programavam confiaram nisso. Um equipamento no meio do caminho trocava dois bytes de lugar a cada milhão, *dentro da memória dele*, onde nada era conferido. Arquivos de um sistema operacional foram corrompidos aos poucos, e o conserto foi comparar com listagens antigas, à mão [@saltzer1984, p. 3-4].

O argumento geral: quando uma função só pode ser feita por completo com o conhecimento de quem está na ponta, a versão feita no meio não a substitui. Ela pode existir como ajuda ao desempenho [@saltzer1984, p. 2].

Leia de novo a pergunta do formulário com essa lente. A tela sabe se o campo está vazio. Ela *não sabe* se outra pessoa pegou a última furadeira há um segundo. A catalogação pública de fraquezas de software dá nome ao erro de confiar só nela, CWE-602, e pede que toda conferência de segurança feita no cliente seja repetida no servidor [@cwe602].

O serviço também não é a última ponta. "Não existem dois empréstimos ativos da mesma escada" depende de todos os registros, e dois pedidos simultâneos passam juntos pela conferência do serviço. Peter Bailis e colegas examinaram 67 aplicações e mostraram que a regra de não repetir, escrita só na aplicação, deixa entrar duplicatas quando há concorrência [@bailis2015, p. 6]. [aula:agregado] traz os números.

| Regra | A tela ajuda | O serviço garante | O banco garante |
|---|---|---|---|
| campo preenchido | sim, na hora | sim | pode |
| até três empréstimos | mostra quantos faltam | sim, se o grupo é protegido | com trava ou versão |
| uma escada, um empréstimo | não sabe | não sozinho | sim, com restrição única |
| data no formato 05/03 | sim, é dela | não | não |

Há repetição nessa tabela, e ela é diferente da repetição da multa. Conferir "está preenchido?" duas vezes é idempotente: a segunda vez confirma ou recusa, e não altera o valor. **Conferir pode repetir. Transformar, não.**

## O dono pode ser escrito, e o arquivo ajuda
Se o lugar depende de quem decide, vale registrar quem decide. Um repositório no GitHub aceita um arquivo `CODEOWNERS` que liga caminhos a pessoas ou equipes. Quando uma alteração toca o caminho, a revisão delas é pedida sozinha [@github2026].

```text
/regras/multa.py      @diretoria-emprestimos
/armazenamento/       @equipe-dados
/tela/                @equipe-atendimento
```

O exemplo não é executado, e os nomes são fictícios. Repare no efeito colateral útil: **escrever esse arquivo testa o seu desenho**. Se um caminho precisa de três donos, há três assuntos ali. Se a regra da multa está em `/armazenamento/`, a revisão vai para quem não decide o preço.

## "É a regra" não diz o que ela protege
Um arquivo pode registrar quem aprova. Uma regra de arquitetura vai além: ela decide o lugar antes de o caso existir. Quando o motivo se perde, sobra uma ordem, e quem a aplica já não sabe defendê-la. A rede de supermercados desta cena, com pessoas e números, não existe.

A regra tem uma linha: "regra de negócio só no serviço central". Quitéria revisa os projetos e a faz cumprir. Evaldo cuida dos caixas de 11 lojas.

No último trimestre, a ligação das lojas com o serviço central caiu 27 vezes, somando 14 horas. Nesse tempo o caixa continua vendendo, mas não calcula o "leve 3, pague 2". O cliente paga cheio, reclama e volta. Foram 8.900 reais em devoluções. Evaldo pede para calcular a promoção no próprio caixa quando a ligação cair.

Quitéria recusa: "a regra é essa". Evaldo pergunta por quê. Ela responde: "porque regra de negócio fica no central". Ele ouve que ninguém leu o pedido. Ela, a caminho da reunião seguinte, acha que explicou.

### Uma frase com "porque" e nenhum motivo
A segunda resposta de Quitéria tem a forma de uma explicação e repete a regra. Isso foi estudado em uma fila de copiadora. Em 1978, Ellen Langer, Arthur Blank e Benzion Chanowitz puseram gente para pedir a vez, às vezes com um motivo que fazia sentido, às vezes com um que não dizia nada. Concluíram que, se o pedido tem a forma costumeira e não exige esforço, as pessoas respondem sem notar que o motivo não diz nada [@langer1978].

O resultado virou lenda de curso de persuasão, e merece a outra metade. Em 1985, Valerie Folkes refez a situação em quatro estudos. Não reproduziu o resultado nos dois que o testavam, e viu as pessoas **pesarem** o motivo: quem dizia não querer esperar conseguia menos do que quem dizia estar passando mal [@folkes1985]. Lemos os resumos dos dois.

Para um projeto, os dois estudos juntos sugerem prudência. Não conte com a frase vazia nem quando ela passa. O próprio trabalho de 1978 previa a exceção: um pedido que custa caro faz a pessoa prestar atenção. Aceitar 27 quedas custa caro a Evaldo.

### A história que faltava
Quitéria tenta escrever o motivo e descobre que não sabe. Ela herdou a regra. Pergunta a Leonor, a diretora que a assinou, e a história aparece. Há dois anos, cada loja calculava a promoção do seu jeito. Havia quatro versões, e o mesmo carrinho custava valores diferentes em dois bairros.

A regra protegia **uma definição só**. Ela nunca foi sobre a máquina em que a conta roda. A aula separou essas duas coisas: onde a regra está escrita e onde ela é executada. Agora dá para comparar propostas pelo motivo:

| Proposta | Uma definição só? | Funciona sem ligação? | Preço |
|---|---|---|---|
| Tudo no central | sim | não | 8.900 reais por trimestre, e o desgaste |
| Cada caixa com a sua conta | não | sim | a volta das quatro versões |
| Definição no central, tabela publicada toda noite e aplicada no caixa | sim | sim | promoção cancelada de manhã ainda vale, até a noite, no caixa sem ligação |

Eles recomendam a terceira a Leonor, com o preço à vista. Alguém da área comercial terá de aceitar, por escrito, que uma promoção retirada pode valer mais algumas horas em uma loja sem rede. O caixa ganha uma cópia, e o central confere depois, venda por venda, se a conta foi a mesma. Evaldo recebe o que precisava e também uma obrigação: tabela com mais de 24 horas não é usada.

Quitéria perde algo que não estava na mesa. Ela passou dois anos dizendo não com firmeza, e parte daqueles nãos talvez não tivesse motivo. Em vez de defender o passado, ela reabre três recusas do semestre e avisa quem pediu.

::: exercicio Reescreva a ordem
Transforme "regra de negócio só no serviço central" em uma regra que alguém possa defender e contestar. Use até cinco frases.
:::
::: solucao
Uma versão: "Cada regra de preço tem uma definição só, no serviço central, com dono na área comercial. Motivo: em 2024, quatro versões da mesma promoção cobraram valores diferentes pelo mesmo carrinho. Outro sistema pode **executar** a regra a partir da tabela publicada, se conferir a versão e recusar tabela vencida. Escrever a conta de novo em outro lugar precisa de registro com motivo, dono e data de fim. Quem achar que a regra atrapalha traz o caso e o custo à revisão de quinta, e a resposta sai em cinco dias."

**Correção, de 0 a 5.** Diz o que protege, com o fato que a originou (2). Distingue o que é proibido do que só parece (1). Abre um caminho de exceção com dono e fim (1). Diz como contestar e em quanto tempo vem a resposta (1). "Salvo exceções justificadas", sem dizer por quem, não vale ponto.
:::

**Um degrau acima.** Uma principal testa cada regra que aplica com uma pergunta: que caso ela deixaria passar? Se nenhum, virou reflexo. Leonor pode reconhecer a sua parte. Ela assinou a regra no dia seguinte ao problema, com o motivo tão vivo que pareceu desnecessário escrevê-lo. Dois anos depois, a pessoa encarregada de defendê-la só podia repeti-la, e levou a fama de inflexível no lugar de quem assinou.

# quebre
## A ferramenta que sugere o lugar conhece vizinhos, e não donos
Existe pesquisa de verdade sobre mover métodos para a classe certa, e parte dela é brasileira. A ideia comum: uma função pertence ao lugar com que ela mais conversa.

Vitor Sales, em dissertação na UFMG, comparou o conjunto de coisas de que um método depende com os conjuntos dos métodos de cada classe candidata. Em sistemas de uma coleção pública, a precisão média foi de 60% e a cobertura, de 81%, melhores que as da ferramenta conhecida da época [@sales2014]. Christian Couto, em dissertação na UFLA, preferiu mover o que melhora um conjunto de métricas de qualidade. Ele moveu métodos ao acaso em 13 sistemas e verificou se a ferramenta os mandava de volta: 84% voltaram, contra 30% e 29% de duas ferramentas anteriores [@couto2018].

Repare no que esse teste supõe: que o lugar *original* era o certo. É uma escolha razoável para medir, e não é uma verdade sobre desenho. O próprio Couto incluiu uma avaliação com especialistas em dois sistemas de empresas, e nela a contagem é outra: oito recomendações bem avaliadas [@couto2018].

O programa refaz a ideia central em miniatura. Ele mede a semelhança entre conjuntos, tamanho do que é comum dividido pelo tamanho do total, para duas versões da multa.

```python rodar
usa = {
    "ler_atraso": {"atrasos", "abrir_banco"},
    "gravar_atraso": {"atrasos", "abrir_banco"},
    "preco_do_dia": {"tabela_precos"},
    "desconto": {"tabela_precos", "socios"},
}
modulos = {
    "armazenamento": ["ler_atraso", "gravar_atraso"],
    "regras": ["preco_do_dia", "desconto"],
}
a_colocar = {
    "multa_escondida": {"atrasos", "abrir_banco"},
    "multa": {"tabela_precos"},
}


def semelhanca(a, b):
    return len(a & b) / len(a | b)


for nome, deps in a_colocar.items():
    for modulo, funcoes in modulos.items():
        notas = [semelhanca(deps, usa[f]) for f in funcoes]
        media = sum(notas) / len(notas)
        print(f"{nome} em {modulo}: {media:.2f}")
```

`multa` vai para as regras, como queríamos. `multa_escondida` recebe nota máxima em *armazenamento*. A ferramenta não errou a conta. A função lê atrasos e abre o banco, exatamente como as vizinhas. O número 2 escrito dentro dela não é uma dependência, e por isso ninguém o vê.

Nikolaos Tsantalis e Alexander Chatzigeorgiou, autores de uma das ferramentas mais citadas da área, chamam o método deles de semiautomático: a decisão final é de quem projeta, por critérios de conceito [@tsantalis2009]. **Use a nota para achar candidatos. Pergunte pelo dono antes de mover.**

## Regra dentro do acesso aos dados: o que foi medido
Maurício Aniche e colegas entrevistaram e consultaram 53 pessoas que programam para a web e tiraram dali seis sinais de desenho ruim. Um deles é o nosso caso: o *repositório cérebro*, uma classe de acesso a dados com lógica complicada. Em 100 projetos, 85 das 1.185 classes de repositório tinham o sinal, cerca de 7% [@aniche2017, p. 18].

Classes com esse sinal mudaram mais. A razão de chances foi de 5,08 em relação a classes limpas. Aí entra o cuidado: elas também são maiores, e classe grande muda mais de qualquer jeito. Comparando só classes grandes, a razão cai para 2,79 em mudanças. Em defeitos, a diferença deixa de ser estatisticamente significativa [@aniche2017, p. 20-21].

| Sinal | Mudanças, todas | Mudanças, só grandes | Defeitos, só grandes |
|---|---|---|---|
| repositório com lógica complicada | 5,08 | 2,79 | 2,03, não significativo |
| serviço que consulta o banco direto | 3,74 | 2,89 | 2,53 |

O segundo sinal é o erro inverso: a *regra* que fala com o banco. É o único que manteve ligação com defeitos nas classes grandes. E 69% dos sinais nunca foram removidos durante o histórico observado [@aniche2017, p. 23].

O estudo é de associação, em projetos abertos feitos com uma única plataforma Java. Ele não prova que mover a lógica reduziria as mudanças. Uma regra muito mexida pode atrair código para onde está.

## Mover também quebra
Se mover fosse de graça, a pergunta "onde?" teria pouca importância. Massimiliano Di Penta, Gabriele Bavota e Fiorella Zampetti olharam 103 sistemas e compararam alterações com e sem refatoração. Contaram em quais delas uma linha mexida precisou de conserto depois [@dipenta2020].

| O que a alteração fez | Razão de chances de precisar de conserto |
|---|---|
| mover e embutir método | 1,65 |
| extrair e mover método | 1,52 |
| mover método | 1,15 |
| mover classe | 0,37 |
| trocar o pacote | 0,33 |

A leitura da aula, e não dos autores: mover um arquivo inteiro muda o *endereço*; mover um pedaço muda o *conteúdo* de dois lugares. O primeiro costuma ser feito pela ferramenta. O segundo pede que alguém entenda o que o pedaço usava ao redor. A tabela é a da p. 7 do artigo [@dipenta2020, p. 7], e mede associação: quem mistura mudança e refatoração na mesma alteração também aparece ali.

O histórico sofre junto. Em uma consulta com 42 profissionais, Felix Grund e colegas encontraram distância grande entre o que as ferramentas de histórico mostram e o que as pessoas precisam para entender como um método chegou ao estado atual [@grund2021]. Quem procura "por que esta linha existe?" pode parar no dia da mudança de endereço.

Por que as equipes movem, então? Danilo Silva, Tsantalis e Marco Tulio Valente perguntaram a quem tinha acabado de mover. O motivo mais citado para mover um método foi levá-lo para uma classe mais adequada: 8 respostas. Permitir reúso e cortar dependências tiveram 3 cada [@silva2016, p. 7]. São poucos casos. O achado geral do estudo é mais firme: refatora-se sobretudo porque um requisito mudou, e bem menos porque o código cheira mal [@silva2016, p. 1].

Daí o conselho da parte "Para lembrar": espere a próxima mudança naquele trecho. Ela paga a leitura, os testes e a revisão. Mova em uma alteração separada, com o comportamento igual, e mude a regra na seguinte. [aula:passos] mostra como.

## O verificador de nomes ajuda menos do que promete
Se o nome mente, um programa poderia avisar. O mais simples procura funções que prometem ler e fazem conta.

```python rodar
import ast

fonte = """
def ler_atraso(item):
    return atrasos[item]
def ler_atraso_magico(item):
    return atrasos[item] * 2
def ler_atraso_em_horas(item):
    return atrasos[item] * 24
def ler_saldo(pessoa):
    return aplicar_multa(saldos[pessoa])
"""

for funcao in ast.parse(fonte).body:
    promete_ler = funcao.name.startswith("ler_")
    contas = [n for n in ast.walk(funcao) if isinstance(n, ast.BinOp)]
    if promete_ler:
        print(
            funcao.name,
            "| confira" if contas else "| nada a dizer",
        )
```

Ele achou `ler_atraso_magico`. Acusou também `ler_atraso_em_horas`, que converte unidade e diz isso no nome. E deixou passar `ler_saldo`, que aplica a multa *chamando* outra função. Um falso alarme e um esquecimento em quatro funções.

Ferramentas com aprendizado de máquina vão além e batem no mesmo muro. Kisub Kim e colegas montaram um conjunto de nomes trocados durante revisões de código, com a conversa que justificou cada troca. As técnicas existentes foram pior nesse conjunto do que nos testes habituais, tanto para detectar quanto para sugerir [@kim2023]. O motivo de um nome estar errado costuma morar na cabeça da equipe, e não no corpo da função.

## Quem procura agora também é um programa
Um agente de programação procura do mesmo jeito que a pessoa nova: pelo nome do arquivo. Isso foi testado de propósito. Hanyu Li e colegas pegaram tarefas reais de conserto e alteraram os repositórios sem mudar o comportamento: esconderam dependências atrás de atalhos, renomearam o arquivo que importava e puseram cópias parecidas por perto, e levaram valores para arquivos externos [@li2026, p. 4].

Os oito modelos pioraram. A queda relativa na taxa de solução foi de 16% a 53%, e a média de arquivos abertos subiu de 4,8 para 13,2 [@li2026, p. 5]. Cada alteração sozinha já reduzia o acerto. É um texto ainda sem revisão por pares, e as alterações são artificiais e juntas são mais duras que a bagunça comum.

Outro trabalho, também preliminar, trocou só os identificadores. Com nomes enganosos, as respostas dos modelos tendiam para o significado sugerido pelo nome, contra o que o código fazia [@shen2026]. É a história da tela de cobrança, com um leitor diferente.

E a distância pesa. Em um estudo sobre localizar onde consertar, todos os métodos pioraram conforme aumentava o número de passos entre a função citada no relato e a função que precisava mudar [@chen2025, p. 8703]. Um código em que o sintoma e a causa moram perto é mais fácil para os dois leitores.

A conclusão prática é modesta. O critério do leitor ficou *mais* importante, porque há mais leitores, e eles abrem mais arquivos por dia. O critério do dono não mudou: o agente não responde pela regra.

## Uma pasta por camada ou uma pasta por assunto
Os lugares desta aula, armazenamento, regra e tela, podem virar três pastas. Em um programa pequeno, funciona. Fowler recomenda parar quando uma delas cresce: a divisão de cima passa a ser por assunto, e as camadas ficam dentro de cada um [@fowler2015]. Vlad Khononov dá o mesmo primeiro passo para modernizar um sistema antigo: alinhar pastas e pacotes aos assuntos do negócio antes de separar qualquer coisa em serviços [@khononov2021, p. 205]. Ele lembra de levar junto os procedimentos guardados no banco, que ninguém vê ao olhar as pastas.

Pelo critério do leitor, dá para ver o porquê. Quem procura pensa "multa", e não "camada de regra". Uma pasta `multas/` com três arquivos resolve a procura em um passo. Três pastas com quarenta arquivos cada exigem três. A aula [aula:modular] continua daqui.

# agora
## Exercícios, do aquecimento à qualificação
::: exercicio 1. Três lugares, cinco tarefas
Diga onde mora cada tarefa e qual das quatro perguntas decidiu: (a) mostrar o atraso em vermelho; (b) não emprestar para quem deve mais de 20 reais; (c) guardar a data com fuso; (d) calcular o total emprestado no ano; (e) avisar que o campo "nome" está vazio.
:::

::: solucao
(a) Tela, pergunta 1: a cor só existe ali. Mas "o que conta como atraso" é regra. (b) Regra, perguntas 1 e 3. (c) Armazenamento, pergunta 2, com uma ressalva: escolher *qual* fuso vale para o prazo é regra. (d) A definição fica na regra e a soma roda no banco, pergunta 4. (e) Tela para ajudar e serviço para garantir, pergunta 2. Quatro das cinco se dividem em duas partes, e perceber isso vale mais do que acertar o nome da gaveta.
:::

::: exercicio 2. A ordem de quem procura
Uma regra pode estar em `a.py` (chance 0,5; 300 linhas), `b.py` (0,3; 60 linhas) ou `c.py` (0,2; 50 linhas). Ache a melhor ordem e o custo médio. Depois, diga quanto se ganha partindo `a.py` em dois arquivos de 150 linhas, com chances 0,4 e 0,1.
:::

::: solucao
Razões por mil linhas: $a = 1{,}67$; $b = 5$; $c = 4$. Ordem: b, c, a. Custo: $0{,}3 \times 60 + 0{,}2 \times 110 + 0{,}5 \times 410 = 18 + 22 + 205 = 245$.

Com a divisão, as razões são $a_1 = 2{,}67$ e $a_2 = 0{,}67$. Ordem: b, c, a1, a2. Custo: $18 + 22 + 0{,}4 \times 260 + 0{,}1 \times 410 = 18 + 22 + 104 + 41 = 185$. Economia de 60 linhas por procura. Ela só existe porque a divisão separou o provável do improvável: com 0,25 em cada metade, daria $40 + 65 + 102{,}5 = 207{,}5$.
:::

::: exercicio 3. Quais etapas aguentam repetição?
Classifique: (a) passar para minúsculas; (b) somar 3 horas de fuso; (c) tirar 10%; (d) completar com zeros à esquerda até 8 casas; (e) `lista.append(x)`; (f) pôr a pessoa em um conjunto.
:::

::: solucao
Idempotentes: (a) para textos comuns em português; (d), porque na segunda vez já há 8 casas; (f), porque o conjunto não guarda repetição. Não idempotentes: (b), (c) e (e). O par (e) e (f) mostra que a estrutura de dados escolhida pode tornar a repetição inofensiva. É a mesma ideia usada para receber mensagens repetidas.
:::

::: exercicio 4. Limitar e somar
A multa por ferramenta é limitada a 30. Alguém quer trocar "soma das multas limitadas" por "soma das multas, limitada a 30", porque a consulta fica menor. Mostre quando as duas dão o mesmo resultado e quem decide.
:::

::: solucao
Com $f(x) = \min(x, 30)$ e multas não negativas, $f(x+y) \le f(x) + f(y)$. A igualdade vale quando a soma não passa de 30, ou quando no máximo uma multa é diferente de zero. Exemplo em que falha: 20 e 20 dão 40 de um jeito e 30 do outro. A troca favorece quem deve mais de uma ferramenta. É decisão de quem responde pela cobrança, e não de quem escreve a consulta.
:::

::: exercicio 5. Prove o limite do arredondamento
Mostre que a soma de $n$ parcelas, cada uma arredondada ao centavo, difere da soma exata em até $n \times 0{,}005$, e que o limite pode ser atingido.
:::

::: solucao
Seja $r(x) = x + e$, com $\lvert e \rvert \le 0{,}005$. A diferença é $\lvert \sum e_i \rvert \le \sum \lvert e_i \rvert \le 0{,}005\,n$, pela desigualdade triangular. Com $n$ parcelas de 0,335 e meio centavo sempre para cima, cada erro vale $+0{,}005$ e a soma dos erros é $0{,}005\,n$. O arredondamento que manda o meio para o par mais próximo não muda o limite. Ele evita que os erros tenham todos o mesmo sinal quando as parcelas variam.
:::

## Exercício de qualificação
::: exercicio 6. A regra que mora em três sistemas
Uma cooperativa fictícia calcula o juro por atraso em três pontos: um procedimento no banco, usado pelo fechamento da noite sobre 4 milhões de linhas; uma função no serviço, usada pelo aplicativo; uma fórmula na planilha da tesouraria. Eles diferem em centavos. A tesouraria decide a taxa. O banco de dados passa de 80% de processamento durante o dia e fica livre à noite. O serviço é mantido por outra equipe. Proponha onde a regra mora, onde ela roda e a ordem da mudança. Diga o que você precisaria medir antes.
:::

::: solucao
**Uma resposta defensável.** A definição (taxa, dias, arredondamento) fica em um módulo de regras com a tesouraria como dona e com casos de teste escritos por ela. A execução fica em dois lugares: no serviço durante o dia, porque são poucas linhas por pedido e o banco não tem folga; no banco à noite, porque são 4 milhões de linhas e há folga. As duas execuções passam nos mesmos casos de teste. A planilha deixa de calcular e passa a ler o resultado.

**Outra, também defensável.** Uma única execução no banco, por uma função que o serviço chama. Elimina a segunda versão. Exige provar que a carga do dia cabe em um banco que já passa de 80%, e aceita que a equipe do serviço dependa da equipe do banco para cada mudança.

**Ordem.** Primeiro, descobrir se os centavos vêm do arredondamento, da contagem de dias ou da taxa. Segundo, pedir à tesouraria que escolha *a* regra, por escrito. Terceiro, escrever os casos. Só então mover, uma execução por vez, comparando a nova com a antiga em paralelo.

**Critérios de correção (10 pontos).** Separa onde está escrito de onde roda (3). Trata a diferença de centavos como decisão de regra, e não como defeito a esconder (2). Usa a folga do banco nos dois horários (2). Nomeia o dono e como ele valida (1). Traz um plano com comparação e volta (1). Diz o que mudaria a escolha (1). Perde pontos quem resolve tudo com "um serviço de juros" sem dizer o custo da travessia para 4 milhões de linhas.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Na sua equipe, o lugar de uma regra influencia o tempo para achá-la mais do que o nome?

**Método.** Escolha 12 regras do sistema. Peça a 8 pessoas que não as escreveram para localizar cada uma a partir de uma frase de negócio, e registre os arquivos abertos e o tempo. Antes, peça a cada pessoa os três lugares em que procuraria. Isso dá os $p_i$ do modelo.

**Análise.** Compare o número de arquivos abertos com a posição do lugar real na lista de palpites e com a presença da palavra do negócio no nome. Use um modelo com efeito de pessoa e de regra, porque as medidas se repetem.

**Ameaças.** Quem conhece o sistema acha mais rápido. A frase pode entregar a palavra do nome, então escreva-a com quem não viu o código. São 96 observações em grupos: o estudo encontra efeitos grandes e perde os pequenos.

# lembrar
## O que está firme e o que é aposta
**Firme.** As pessoas dão nomes diferentes às mesmas coisas, com medida em mais de um estudo [@furnas1987; @feitelson2022, p. 6]. Etapas não idempotentes estragam quando repetidas: é lógica. Uma conferência feita só no cliente pode ser contornada [@cwe602].

**Provável.** Regra misturada ao acesso a dados anda junto com mais mudanças, mesmo entre classes grandes [@aniche2017, p. 20-21]. A causa não foi isolada.

**Aposta.** Que mover o código para o "lugar certo" devolve o que custou. Não encontramos nesta busca um experimento que tenha medido isso com equipes de trabalho.

## Onde quem pesquisa ainda discorda
::: debate Reunir pelo que o código usa ou pelo que as pessoas decidem
As ferramentas de mover método olham dependências, porque dependências estão no código e podem ser medidas. Fowler e Khononov partem do assunto e de quem decide, que não estão no código. Na leitura desta aula, os dois costumam coincidir, já que a função de quem decide sobre multa usa a tabela de preços. Quando divergem, a dependência mostra o custo de *hoje*, e o dono indica o custo da *próxima mudança*. Se a regra quase não muda, siga a dependência. Se muda todo mês, fique com o dono.
:::

::: aberto Três perguntas sem resposta
- **O lugar muda o trabalho dos agentes?** Os estudos citados pioram o repositório de propósito e medem a queda. Falta o contrário: melhorar nomes e lugares em repositórios reais e medir se o acerto sobe. Método: pares do mesmo repositório antes e depois de uma reorganização, com as mesmas tarefas. Ameaça: o modelo pode ter visto o repositório no treino.
- **Dá para medir o critério do dono?** O pedido de mudança está em conversas e chamados, e não no código. Kim e colegas mostraram o valor de ligar a troca de nome à revisão que a motivou. O mesmo poderia ser feito com trocas de lugar.
- **Quando mover compensa?** O modelo desta aula soma procuras e mudanças. Ninguém forneceu os números para uma equipe comum. Um registro de três meses das procuras que falharam já daria uma primeira estimativa.
:::

## O que faria esta aula mudar de conselho
Se buscas por significado, em vez de por palavra, passarem a achar o código certo quase sempre, o critério do leitor perde peso, e o do dono fica sozinho. Em 2025, com 1.945 respostas e registros de mais de cem mil usuários, a busca de código no Google continuava tão frequente quanto antes da chegada dos assistentes [@stolee2025]. A procura não desapareceu ali.

## Um guia de uma página
1. Diga a regra em uma frase de negócio. Anote quem pode mudá-la.
2. Pergunte a duas pessoas onde procurariam. Se as respostas coincidem, comece por esse lugar.
3. Separe **ler**, **decidir** e **mostrar**. Se a função faz dois, divida.
4. A etapa é idempotente? Se não, ela tem um lugar só, um nome que avisa e, se atravessa módulos, um tipo próprio.
5. Vai mudar a ordem entre arredondar, limitar e somar? É mudança de regra. Chame o dono.
6. Precisa rodar perto do dado? Mova a execução, meça antes e depois, e deixe a definição com nome e teste.
7. Leitor e dono discordam? O código fica com o dono, e o leitor ganha uma placa.
8. Está no lugar errado e ninguém mexe? Melhore o nome e espere a próxima mudança.
