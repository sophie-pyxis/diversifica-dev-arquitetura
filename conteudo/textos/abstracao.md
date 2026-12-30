# ideia
## Uma abstração é uma promessa sobre uma família
Juntar dois trechos em uma função faz mais do que poupar linhas. A função nova diz: "estes casos são membros de uma mesma família, e o que os distingue está nos meus parâmetros". Essa frase pode estar errada mesmo quando o código está certo.

::: definicao Abstração, usos e folga
Sejam $P_1, \dots, P_n$ os trechos que existem hoje. Uma **abstração** deles é uma função $A$ com um conjunto $\Theta$ de argumentos possíveis, tal que para cada $i$ existe $\theta_i \in \Theta$ com $A(\theta_i)$ fazendo o mesmo que $P_i$. O conjunto **em uso** é $U = \{\theta_1, \dots, \theta_n\}$. A **folga** é $\Theta \setminus U$: tudo o que a função aceita e ninguém pediu.
:::

A definição separa três perguntas que costumam ser feitas como se fossem uma só:

1. **Está correta?** Para cada uso, $A(\theta_i)$ faz o que $P_i$ fazia. Testes respondem.
2. **O que ela aceita a mais faz sentido?** É uma pergunta sobre a folga. `round(valor, casas)` tem folga enorme, e todo valor de `casas` significa alguma coisa. `mensagem(tipo, curto, com_data)` tem folga pequena, e ninguém sabe dizer o que é um aviso sem data.
3. **Os casos mudam juntos?** É uma pergunta sobre o futuro. Nenhum teste de hoje responde.

A **abstração errada** desta aula passa na primeira pergunta e falha na segunda ou na terceira. Por isso ela escapa das ferramentas: o programa está certo.

```svg alt="Grade com as oito combinações da função. Duas áreas verdes em uso: aviso longo com data e parabéns curto. As demais têm ponto de interrogação, e em parabéns as duas colunas de data formam uma célula só" legenda="Cada área é um texto diferente que a função sabe produzir. Verde é o que alguém pediu. Tracejado é a folga: existe, funciona e ninguém sabe dizer se está certo. Em parabéns, a opção de data não muda nada."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="152" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">aviso</text><text x="312" y="24" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">parabéns</text><text x="112" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">sem data</text><text x="192" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">com data</text><text x="272" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">sem data</text><text x="352" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">com data</text><text x="64" y="88" font-size="15" fill="#a9b7c6" text-anchor="end">longo</text><rect x="74" y="56" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="112" y="89" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="154" y="56" width="76" height="54" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="192" y="89" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">em uso</text><rect x="234" y="56" width="156" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="312" y="79" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><text x="312" y="99" font-size="15" fill="#a9b7c6" text-anchor="middle">mesmo texto</text><text x="64" y="150" font-size="15" fill="#a9b7c6" text-anchor="end">curto</text><rect x="74" y="118" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="112" y="151" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="154" y="118" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="192" y="151" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="234" y="118" width="156" height="54" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="312" y="141" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">em uso</text><text x="312" y="161" font-size="15" fill="#a9b7c6" text-anchor="middle">mesmo texto</text><rect x="74" y="190" width="18" height="16" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="100" y="204" font-size="15" fill="#e6edf3" text-anchor="start">2 pedidos</text><rect x="234" y="190" width="18" height="16" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/><text x="260" y="204" font-size="15" fill="#e6edf3" text-anchor="start">4 textos sem dono</text></svg>
```

## Parecido em três sentidos
Dois trechos podem ser parecidos no texto, no comportamento ou no motivo. São relações diferentes, e só a primeira se enxerga na tela.

A pesquisa sobre **clones** (trechos copiados ou muito semelhantes) deu nome à semelhança de texto. No tipo 1, só mudam espaços e comentários. No tipo 2, mudam também nomes e tipos. No tipo 3, há comandos acrescentados, retirados ou alterados [@wagner2016, p. 2]. Existe ainda um tipo 4: a mesma lógica escrita com outra sintaxe [@huang2026, p. 1].

| Texto parecido | Mesmo motivo para mudar | O que fazer |
|---|---|---|
| sim | sim | juntar: é uma regra com duas cópias |
| sim | não | deixar separado: é coincidência |
| não | sim | juntar ou ligar por teste: é o caso mais perigoso, porque ninguém vê |
| não | não | nada |

A terceira linha merece atenção. Uma alíquota escrita como `* 0.12` em um arquivo e como `/ 100 * 12` em outro é a mesma decisão em dois lugares. Um detector de texto não a encontra. A tabela mostra por que "elimine a repetição" e "elimine o que se parece" são conselhos diferentes.

## Quatro autores, quatro alvos
O conselho mais citado sobre o tema é o princípio de não se repetir, de Hunt e Thomas. Wagner e colegas o resumem pela consequência: modificar um elemento não deveria obrigar a mudar outros [@wagner2016, p. 1]. Nessa forma, o princípio fala de *mudança*, e a semelhança do texto nem aparece.

Sandi Metz escreveu a contraparte. Ela descreve uma sequência: alguém vê a repetição e a extrai; chega um pedido quase igual; outra pessoa, por respeito ao que existe, acrescenta um parâmetro e um desvio; o ciclo recomeça até ninguém entender o código [@metz2016]. O centro do argumento é **histórico**: a abstração podia estar certa no primeiro dia.

Martin Fowler olhou para a assinatura. Um parâmetro que diz à função qual de duas operações executar esconde a intenção de quem chama, e ele prefere dois métodos com nomes próprios. Ele aceita uma exceção: se as duas variantes estão muito entrelaçadas, a função com a opção pode continuar existindo, escondida atrás das duas com nome [@fowlerflag].

Kapser e Godfrey olharam para a cópia. Depois de estudar sistemas grandes, descreveram onze padrões de clonagem, com vantagens e riscos de cada um, e defenderam que copiar pode ser decisão de projeto [@kapser2008, p. 2]. Um exemplo é o código para plataformas diferentes: ele começa igual e é empurrado para lados diferentes por sistemas que evoluem separados [@kapser2008, p. 4].

| Autor | O que observa | Quando prefere separar | O que deixa em aberto |
|---|---|---|---|
| Hunt e Thomas | a regra que vive em dois lugares | quando não é a mesma regra | como saber que é a mesma |
| Metz | a sequência de pedidos | quando surgem parâmetros e desvios | nenhum dado: é ensaio de experiência |
| Fowler | a chamada | quando quem chama escolhe a operação | quanta repetição aceitar |
| Kapser e Godfrey | o clone e seu contexto | quando as cópias vão divergir | quem julga se o clone é bom |

Eles discordam menos do que parece. Todos respondem à terceira pergunta da definição, cada um com o indício que tem à mão.

## Vizinhos que se confundem com este assunto
**Esconder uma decisão** ([aula:ocultar]) é um motivo para criar um módulo mesmo com um único uso. Aqui o assunto é juntar usos que já existem.

**Uma razão para mudar** ([aula:srp]) olha para dentro de um trecho e pergunta se há dois motivos nele. A abstração errada é como se chega a dois motivos: por fusão.

**Padrões** ([aula:padroes]) dão forma à variação quando ela é real. A pergunta desta aula vem antes: existe uma variação, ou são dois assuntos?

**Construir para o futuro** é prima próxima. Fowler chama de *funcionalidade presumida* o código feito agora para uma necessidade que se imagina depois [@fowleryagni]. A abstração errada pode nascer sem nenhuma presunção, de dois casos reais.

# imagine
O formulário do clube acerta no custo de leitura: quem quer xadrez paga, com atenção, pela existência da natação. Acerta também na origem, porque ninguém o desenhou assim. Ele foi crescendo.

Ele engana em um ponto. No papel, um item inútil incomoda e nada mais. No código, a instrução "se for xadrez, pule" é executada, e uma mudança feita para a colônia de férias pode alterar o que acontece com o xadrez sem que ninguém do xadrez perceba.

E esconde o outro lado. Três folhas curtas repetem o campo do telefone. No dia em que o telefone ganhar um dígito, alguém precisa lembrar das três. A folha única tinha uma vantagem de verdade, e a separação a joga fora. O resto da aula é sobre quando essa troca vale a pena.

# preveja
## Oito combinações, seis textos e um buraco
A resposta curta contou 8 combinações. Vale conferir o que elas fazem.

```python rodar
from itertools import product


def mensagem(nome, tipo, curto=False, com_data=False):
    texto = ("Oi" if curto else "Olá") + f", {nome}"
    if tipo == "aviso" and com_data:
        texto += ": dia 5"
    if tipo == "parabens":
        texto += ": parabéns"
    return texto


grupos = {}
opcoes = [False, True]
for escolha in product(["aviso", "parabens"], opcoes, opcoes):
    grupos.setdefault(mensagem("Rita", *escolha), []).append(escolha)
for texto, chamadas in grupos.items():
    print(len(chamadas), texto)
print(len(grupos), "textos para 8 combinações")
print(mensagem("Rita", "avizo", com_data=True))
```

Três coisas saem daqui. **Primeira:** duas combinações não se distinguem de outras duas. Com `tipo="parabens"`, a opção `com_data` não tem efeito, e quem lê a chamada `mensagem("Rita", "parabens", com_data=True)` acredita que tem. **Segunda:** quatro textos que o programa sabe escrever nunca foram pedidos. **Terceira:** a última linha mostra que 8 era otimismo. `tipo` é um texto livre, e `"avizo"` passa sem reclamação e produz uma saudação sem aviso nenhum.

Um conjunto fechado de valores tiraria o buraco do `"avizo"`. Não tiraria a folga: ela vem do produto entre opções que não são independentes.

## Quem escreve a opção não sabe quem vai usá-la
Prever que uma opção será útil é um palpite, e há medida desse palpite em escala grande. Xu e colegas compararam os parâmetros de configuração de sistemas de servidor com o que os usuários de fato ajustavam. Só de 6,1% a 16,7% dos parâmetros eram ajustados pela maioria, e até 54,1% quase nunca o eram [@xu2015, p. 308]. O histórico mostrou outra assimetria: em média, parâmetros eram removidos quase sete vezes mais devagar do que eram acrescentados [@xu2015, p. 308].

São opções de configuração de quatro sistemas, e não parâmetros de função. A comparação é desta aula. O que ela sugere é o mecanismo: acrescentar uma opção é decisão de uma pessoa, e retirar exige provar que ninguém a usa.

O valor padrão, que parece resolver o problema de quem não quer escolher, também tem preço. Nos erros de configuração que os mesmos autores examinaram, de 17,5% a 53,3% aconteceram porque alguém deixou o padrão onde ele não servia [@xu2015, p. 312]. Um parâmetro com padrão transforma uma pergunta em silêncio. Em `mensagem("Rita", "aviso")`, ninguém avisa que faltou decidir sobre a data.

## O palpite de que a opção é inofensiva
"Mais um parâmetro com valor padrão não quebra ninguém." É verdade no dia da mudança. O preço aparece na mudança seguinte.

Um experimento com 29 profissionais, feito em 1997, permite ver isso de perto. Um dos programas ligava e desligava registro, compressão e cifra de um canal de comunicação. Uma versão usava opções e sequências de `if` em uma classe só. A outra punha cada função em um objeto que envolve o canal. Ao acrescentar uma função nova, quem tinha a versão com opções levou 46,2 minutos em média, contra 28,8. Erraram 13 das 15 pessoas com a versão de opções e nenhuma com a outra [@prechelt2001, p. 1140 e 1141].

Uma repetição publicada em 2004, com 44 profissionais, usou um ambiente de programação no lugar do papel. O tempo antes do curso de padrões ficou praticamente igual nos dois grupos, e as soluções da versão com objetos continuaram mais corretas. Depois do curso, ela também foi mais rápida [@vokac2004, p. 82]. O que resistiu à repetição foi a diferença de acertos, mais do que a de tempo.

Antes de concluir, veja a outra tarefa. Para *criar* um canal com compressão e cifra, as opções ganharam: 3 minutos contra 6,4, sem erro nenhum, enquanto 6 de 14 pessoas erraram a ordem dos objetos [@prechelt2001, p. 1141]. As opções são boas para quem **usa** e ruins para quem **muda por dentro**. Uma função com opções costuma ser elogiada por quem a chama, e com razão.

# rodar
## Testar pares não resolve a folga
Com $k$ opções de sim ou não, a função aceita $2^k$ combinações. Parece que ninguém conseguiria testá-la. A saída conhecida é testar *interações*: garantir que todo par de opções, ou todo trio, apareça em algum teste.

A justificativa é medida. Em um conjunto de sistemas estudados pelo NIST, todas as falhas podiam ser provocadas por interações de no máximo 4 a 6 fatores. Em uma aplicação da NASA, 67% dependiam de um valor só, 93% de até dois e 98% de até três [@kuhn2010, p. 5]. O próprio guia avisa que o resultado não é conclusivo. Para 10 opções binárias, 13 testes cobrem todos os trios, contra 1.024 para cobrir tudo [@kuhn2010, p. 8].

O programa escolhe, a cada passo, o teste que cobre mais interações ainda descobertas.

```python rodar
from itertools import combinations, product


def suite(k, t):
    def cobre(linha):
        return {(c, tuple(linha[i] for i in c)) for c in combinations(range(k), t)}

    linhas = list(product([0, 1], repeat=k))
    alvos = {linha: cobre(linha) for linha in linhas}
    faltam = set().union(*alvos.values())
    escolhidas = 0
    while faltam:
        melhor = max(linhas, key=lambda linha: len(alvos[linha] & faltam))
        faltam -= alvos[melhor]
        escolhidas += 1
    return escolhidas


print("opções  todas  pares  trios")
for k in [3, 4, 6, 8]:
    print(f"{k:>6}{2**k:>7}{suite(k, 2):>7}{suite(k, 3):>7}")
```

A coluna da direita cresce devagar, e essa é uma ótima notícia para quem precisa manter a função. Repare no que ela **não** diz. Cada teste precisa de uma resposta esperada. Para a combinação "aviso, curto, sem data", quem sabe a resposta? O guia chama isso de problema do oráculo [@kuhn2010, p. 9]. Na abstração errada, a folga é justamente o lugar em que não há oráculo: ninguém pediu, então ninguém sabe. Cobertura de interações reduz o número de testes e deixa intacta a pergunta sobre o significado.

## Um modelo de custo com uma conta que dá para refazer
Metz diz que a repetição é mais barata do que a abstração errada. Mais barata em quê? O modelo a seguir é desta aula. Ele cabe em seis letras.

São $n$ usos. Chega uma mudança. Com probabilidade $f$ ela é **comum** (vale para todos os usos); com probabilidade $1-f$ é **própria** de um deles. Os custos, em qualquer unidade:

- $e$: editar um lugar;
- $v$: verificar que um uso continua certo;
- $r$: prejuízo esperado de esquecer uma cópia em uma mudança comum (chance de esquecer vezes o estrago);
- $g$: acrescentar uma opção e um desvio à função única.

Com cópias separadas, a mudança comum mexe em $n$ lugares e corre $n-1$ riscos de esquecimento. A própria mexe em um:

$$ S(f) = f\,\bigl[n(e+v) + (n-1)r\bigr] + (1-f)(e+v) $$

Com a função única, edita-se um lugar, verificam-se todos os usos, porque todos passam por ali, e a mudança própria custa também a opção:

$$ J(f) = e + nv + (1-f)\,g $$

::: teorema Limiar das mudanças comuns
Se $e + r > 0$ e $n \ge 2$, existe um único $f^*$ em que os custos empatam:
$$ f^* = \frac{(n-1)v + g}{(n-1)(e+v+r) + g} $$
Juntar é mais barato quando $f > f^*$, e separar é mais barato quando $f < f^*$. Se $g > 0$, o limiar **diminui** quando $n$ cresce e se aproxima de $\frac{v}{e+v+r}$.
:::

::: demonstracao
A diferença $S - J$ é uma reta em $f$. Em $f=0$ ela vale $(e+v) - (e+nv) - g = -(n-1)v - g$. Em $f=1$ vale $n(e+v) + (n-1)r - e - nv = (n-1)(e+r)$, que é positivo. A inclinação é a soma dos dois tamanhos, $(n-1)(e+r+v) + g$, também positiva. Logo a reta cruza o zero uma vez, em $f^*$ igual ao tamanho em $f=0$ dividido pela inclinação, que é a fórmula.

Para o efeito de $n$, escreva $N = n-1$ e $K = e+v+r$. A derivada de $\frac{Nv+g}{NK+g}$ em $N$ tem o sinal de $v(NK+g) - K(Nv+g) = g(v-K)$. Como $K > v$, ela é negativa quando $g>0$. Dividindo numerador e denominador por $N$, o limite é $v/K$.
:::

Com números inventados para a aula ($e=2$, $v=1$, $g=4$, $r=3$):

```python rodar
from fractions import Fraction as F


def separadas(n, f, e, v, r):
    return f * (n * (e + v) + (n - 1) * r) + (1 - f) * (e + v)


def unica(n, f, e, v, g):
    return e + n * v + (1 - f) * g


def limiar(n, e, v, g, r):
    return F((n - 1) * v + g, (n - 1) * (e + v + r) + g)


e, v, g, r = 2, 1, 4, 3
for n in [2, 3, 5, 10, 100]:
    f = limiar(n, e, v, g, r)
    assert separadas(n, f, e, v, r) == unica(n, f, e, v, g)
    print(f"{n:>3} usos: juntar compensa acima de {float(f):.0%} de mudanças comuns")
print(f"limite: {float(F(v, e + v + r)):.0%}")
```

```svg alt="Gráfico do limiar de mudanças comuns pelo número de usos: começa em 50% com dois usos e desce em curva até perto de 22% com dez usos, com uma linha tracejada em 17%" legenda="Ache o número de usos embaixo e a fração de mudanças comuns ao lado. Acima da curva, a função única sai mais barata; abaixo, as cópias. Números inventados: outra equipe terá outra curva, com a mesma forma."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2L380 30L60 30Z" fill="#173a30"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2L380 230L60 230Z" fill="#16283d"/><path d="M60 196.7H380" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2" fill="none" stroke="#facc15" stroke-width="4"/><path d="M60 30V230H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="235" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="135" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="60" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="140" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="220" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="300" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="380" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="230" y="78" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">juntar</text><text x="230" y="99" font-size="15" fill="#a9b7c6" text-anchor="middle">custa menos</text><text x="230" y="218" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">separar</text><text x="220" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">número de usos</text><text x="66" y="189.667" font-size="15" fill="#a9b7c6" text-anchor="start">limite: 17%</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2"/></circle></svg>
```

Três leituras.

**O número de usos importa, e não decide.** Com dois usos, juntar só compensa se metade das mudanças for comum. Com dez, 22% já servem. É uma razão para esperar a terceira ocorrência que não depende de gosto: o custo $g$ das opções se dilui entre mais usos.

**O esquecimento puxa para juntar.** Quando $r$ é grande, como em imposto, segurança ou dose de remédio, $f^*$ cai. É o caso em que uma cópia divergente machuca alguém.

**A verificação puxa para separar.** Se conferir um uso é caro ($v$ grande), cada mudança na função única cobra $n$ conferências. Kapser e Godfrey relatam esse argumento em instituições financeiras: mexer em uma abstração obriga a testar tudo o que depende dela, e copiar limita o risco a um sistema [@kapser2008, p. 4]. Testes automáticos baratos diminuem $v$ e tornam a abstração mais atraente. A decisão depende da rede de proteção que a equipe tem.

O modelo supõe mudanças independentes, custos constantes e $f$ conhecido. A última suposição é a mais frágil.

Um caso medido mostra os dois lados da conta. Rajapakse e Jarzabek reduziram em 75% o código de uma aplicação web retirando clones. Seis módulos viraram um, e a partir daí mudar uma característica de um dos seis obrigava a testar todos de novo. A aplicação final também ficou três vezes mais lenta. Quem conta é a revisão de Kapser e Godfrey [@kapser2008, p. 43]; o estudo original não foi lido para esta aula. No vocabulário do modelo, $e$ caiu e $nv$ apareceu.

## Antes de haver histórico, pergunte de quem é o requisito
No primeiro dia não existe commit nenhum para contar. Kapser e Godfrey usaram, para julgar cada clone, uma pergunta que serve de substituto: **de que requisitos este trecho depende, e quantos deles as cópias compartilham?** [@kapser2008, p. 25].

Se os trechos dependem de conceitos **internos** do sistema, como a fila de pedidos ou o formato de um cadastro, tendem a mudar juntos. Se são a interface com sistemas **externos** independentes, como três bancos de dados de fornecedores diferentes, tendem a mudar separados, porque nenhum fornecedor combina com o outro o que vai alterar [@kapser2008, p. 25]. As outras duas perguntas deles são quão complicada ficaria a forma comum e o que a junção faria com a leitura [@kapser2008, p. 26].

Aplicado à aula: quem decide o texto do aviso é a secretaria; quem decide o dos parabéns é a equipe de eventos. São duas donas. Pela pergunta dos requisitos, $f$ é baixo antes de qualquer commit. A taxa da loja e a do site têm uma dona só, e $f$ é alto. É a mesma ideia de achar o dono da decisão que aparece em [aula:lugarcerto], usada como estimativa.

## Quanto se sabe sobre f depois de três mudanças
Ninguém conhece $f$. O que existe é o histórico: em $m$ mudanças que tocaram algum dos trechos, $a$ tocaram todos. Se antes de olhar você considera todo valor de $f$ igualmente plausível, a chance de $f$ passar de um corte $x$ depois de olhar é a cauda de uma distribuição beta, que com números inteiros vira uma soma:

$$ \Pr[f > x \mid a, m] = \sum_{j=0}^{a} \binom{m+1}{j} x^j (1-x)^{m+1-j} $$

```python rodar
from math import comb


def chance(juntas, total, corte):
    n = total + 1
    return sum(comb(n, j) * corte**j * (1 - corte) ** (n - j) for j in range(juntas + 1))


for juntas, total in [(0, 0), (1, 1), (2, 2), (3, 3), (2, 3), (1, 3), (6, 8)]:
    print(f"{juntas} de {total} juntas: {chance(juntas, total, 0.5):.0%} acima de metade")
```

Leia as quatro primeiras linhas como a história da "regra de três". Sem histórico, a chance é de uma em duas. Uma mudança conjunta leva a 75%; três, a 94%. Há uma advertência embutida: o que foi contado são **mudanças**, e não cópias. Três cópias paradas há dois anos não dizem nada sobre $f$. Duas cópias que mudaram juntas três vezes dizem muito.

Isso corrige a versão popular da regra. Esperar a terceira *ocorrência* ajuda pelo motivo do teorema, a diluição de $g$. Esperar a terceira *mudança conjunta* ajuda por outro: é ali que está a evidência sobre o motivo.

::: experimento Meça no seu repositório
O histórico do Git tem os dados. O comando `git log --name-only --format=commit` lista os arquivos de cada commit. Para trechos dentro de um arquivo, `git log -L :nome_da_funcao:arquivo.py` mostra os commits que tocaram uma função. Com a lista de quem mudou em cada commit, a conta é esta. Os commits do exemplo são inventados.

```python rodar
commits = [
    {"aviso", "parabens"},
    {"aviso"},
    {"aviso"},
    {"parabens"},
    {"aviso"},
    {"imposto_loja", "imposto_site"},
    {"imposto_loja", "imposto_site"},
    {"imposto_loja", "imposto_site"},
    {"imposto_site"},
]


def par(a, b):
    juntas = sum({a, b} <= c for c in commits)
    alguma = sum(bool({a, b} & c) for c in commits)
    return juntas, alguma


for a, b in [("aviso", "parabens"), ("imposto_loja", "imposto_site")]:
    juntas, alguma = par(a, b)
    print(f"{a} e {b}: {juntas} de {alguma} mudanças foram juntas")
```

Os dois pares têm textos parecidos. Um mudou junto 1 vez em 5, e o outro, 3 em 4. O commit solitário em `imposto_site` pede uma pergunta: foi um caso próprio ou alguém esqueceu a loja?
:::

A ameaça à validade está na última frase. Um commit conjunto pode ser arrumação de estilo, e um commit isolado pode ser justamente o esquecimento que se quer evitar. A contagem aponta onde perguntar. Ela não responde sozinha.

# linhas
## O molde comum sempre existe, e por isso não prova nada
As linhas 3 e 5 da função única nasceram de um gesto: alguém pôs dois trechos lado a lado, manteve o que era igual e trocou por parâmetro o que era diferente. Esse gesto tem nome e teoria. Chama-se **antiunificação**, foi introduzido em 1970 por Plotkin e por Reynolds, em trabalhos separados, e é o dual da unificação usada em provadores de teoremas [@cerna2023, p. 1].

Um trecho de código é uma árvore. `x * 2 + 5` tem a soma no topo, com o produto e o 5 embaixo. Dadas duas árvores, procura-se o **molde mais específico**: uma árvore com furos que vira a primeira com um preenchimento e a segunda com outro, e que guarda o máximo do que as duas têm em comum.

::: definicao Molde mais específico
Fixe um nome de furo $\varphi(s,t)$ para cada par de árvores, com pares diferentes recebendo nomes diferentes. Defina
$$ m(s,t) = \begin{cases} h(m(s_1,t_1), \dots, m(s_k,t_k)) & \text{se } s = h(s_1,\dots,s_k) \text{ e } t = h(t_1,\dots,t_k) \\ \varphi(s,t) & \text{nos outros casos} \end{cases} $$
Uma árvore com furos $r$ **serve** a $s$ e $t$ se existe um preenchimento que a transforma em $s$ e outro que a transforma em $t$.
:::

::: teorema Existência e otimalidade
Para quaisquer árvores $s$ e $t$ sem furos, $m(s,t)$ serve às duas. E toda árvore $r$ que serve às duas pode ser transformada em $m(s,t)$ preenchendo seus furos. Ou seja, $m(s,t)$ é a mais específica.
:::

::: demonstracao
**Serve.** Seja $\sigma$ o preenchimento que troca cada furo $\varphi(a,b)$ por $a$. Ele está bem definido, porque nomes diferentes vêm de pares diferentes. Por indução no tamanho de $s$: se os topos são diferentes, $m(s,t)=\varphi(s,t)$ e $\sigma$ devolve $s$. Se são iguais, $\sigma$ age em cada filho, e por hipótese devolve $s_1, \dots, s_k$, o que remonta $s$. Para $t$, troque $\varphi(a,b)$ por $b$.

**É a mais específica.** Suponha que $r$ vira $s$ com $\rho_1$ e $t$ com $\rho_2$. Preencha cada furo $x$ de $r$ com $\tau(x) = m(\rho_1(x), \rho_2(x))$. Por indução em $r$: se $r$ é um furo $x$, então $\rho_1(x)=s$, $\rho_2(x)=t$ e $\tau$ dá $m(s,t)$. Se $r = h(r_1,\dots,r_k)$, então $s$ e $t$ têm o mesmo topo $h$, e $m(s,t)$ é $h$ aplicado aos moldes dos filhos. Por hipótese, $\tau$ leva cada $r_i$ ao molde dos filhos correspondentes. Logo $\tau$ leva $r$ a $m(s,t)$.
:::

O resultado é de Plotkin e de Reynolds, e a unicidade vale a menos dos nomes dos furos [@cerna2023, p. 3]. A demonstração acima foi escrita para a aula.

A consequência é o que interessa. A existência de uma forma comum **não é uma descoberta**: ela existe para quaisquer dois trechos, e no pior caso é um furo só. O programa calcula o molde de duas funções Python.

```python rodar
import ast


def molde(a, b, furos):
    if type(a) is type(b) and isinstance(a, ast.AST):
        antes = dict(furos)
        partes = {c: molde(getattr(a, c), getattr(b, c), furos) for c in a._fields}
        if not any(p is None and getattr(a, c) is not None for c, p in partes.items()):
            return type(a)(**partes)
        furos.clear()
        furos.update(antes)
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [molde(x, y, furos) for x, y in zip(a, b)]
    if not isinstance(a, ast.AST) and a == b:
        return a
    if isinstance(a, ast.AST) and not isinstance(a, ast.expr):
        return None
    ver = lambda x: ast.unparse(x) if isinstance(x, ast.AST) else str(x)
    nome = furos.setdefault((ver(a), ver(b)), f"F{len(furos) + 1}")
    return ast.Name(nome) if isinstance(a, ast.expr) else nome


def comparar(um, outro):
    furos = {}
    comum = molde(ast.parse(um).body[0], ast.parse(outro).body[0], furos)
    print(ast.unparse(ast.fix_missing_locations(comum)))
    for (x, y), nome in furos.items():
        print(f"  {nome}: {x} | {y}")


comparar(
    "def frete(caixa):\n    return caixa.peso * 2 + 5",
    "def multa(livro):\n    return livro.dias * 2 + 5",
)
comparar(
    "def media(xs):\n    return sum(xs) / len(xs)", "def nota(ps):\n    return max(ps) - min(ps)"
)
```

O primeiro resultado é o perigoso. Frete e multa têm um molde quase sem furos: `F2.F3 * 2 + 5`. Quem olha para a tela vê uma função esperando para ser extraída. O peso de uma caixa e o atraso de um livro não têm nada a ver um com o outro, e o 2 e o 5 são iguais por acaso. O segundo resultado mostra o outro extremo: média e amplitude têm como forma comum "devolva alguma coisa".

O algoritmo só vê árvores. O motivo da mudança não está na árvore.

## O critério automático mede o passado
Se sempre existe um molde, qual vale a pena? Pesquisadores de síntese de programas automatizaram a pergunta com o nome de **aprendizado de biblioteca**: dado um conjunto de programas, encontrar funções que, uma vez extraídas, deixem o conjunto menor. O Stitch busca as abstrações que mais comprimem o conjunto e, nos testes dos autores, foi de 3 a 4 ordens de grandeza mais rápido que o método anterior, com qualidade medida justamente pela compressão [@bowers2023, p. 1]. O babble usa a antiunificação de forma explícita e parte de uma observação que cabe nesta aula: uma abstração útil precisa aparecer ao menos duas vezes no conjunto [@cao2022, p. 2].

A conta da compressão se faz à mão. Conte símbolos. O molde tem $c$ símbolos fixos e $p$ furos, cada um usado uma vez, e há $n$ usos. Os preenchimentos aparecem antes e depois, então se cancelam. Sem a função, os símbolos fixos aparecem $n$ vezes. Com ela, aparecem uma vez, junto com os $p$ parâmetros, e cada chamada acrescenta um nome:

$$ nc - \bigl[(c + p) + n\bigr] = (n-1)c - n - p. $$

Para frete e multa, os símbolos fixos são quatro ($+$, $\times$, 2 e 5), com $n = 2$ e $p = 1$. A economia é $4 - 2 - 1 = 1$. É pouco, e é positiva: o critério manda juntar. Ele está certo sobre o que mede, que é o texto de hoje, e nada sabe sobre os pedidos de amanhã.

Compare com o teorema da parte "Veja rodar": o critério de compressão depende de $n$, $c$ e $p$, e o critério de manutenção depende de $f$. Na primeira fórmula não aparece nenhuma variável sobre mudança. É a melhor explicação que esta aula tem para o desentendimento entre quem quer extrair e quem quer deixar como está: cada um está otimizando uma conta diferente.

## Um parâmetro que a função não pode espiar
Todo furo do molde vira parâmetro. Há duas maneiras muito diferentes de usá-lo. A função pode **inspecionar** o parâmetro e decidir com base nele, como em `if tipo == "aviso"`. Ou pode só **usá-lo**, sem saber qual é: guardar, passar adiante, chamar.

```python rodar
def enviar(nome, escrever):
    return f"[{escrever(nome.strip().title())}]"


def aviso(nome):
    return f"Olá, {nome}: dia 5"


def parabens(nome):
    return f"Oi, {nome}: parabéns"


print(enviar(" rita ", aviso))
print(enviar("rita", parabens))
print(enviar("rita", lambda nome: f"{nome}, a aula mudou de sala"))
```

`enviar` faz o que é comum (arrumar o nome, pôr os colchetes) e chama `escrever` sem saber quem é. Não existe `if`, e o terceiro uso não obrigou a abrir a função. O que variava saiu de dentro dela.

A teoria dos tipos dá a essa diferença uma forma exata. Philip Wadler mostrou que, em uma linguagem com tipos genéricos de verdade, o tipo de uma função já determina um teorema que ela tem de cumprir. O exemplo dele: uma função que recebe uma lista de *qualquer* tipo e devolve uma lista do mesmo tipo só pode reorganizar, repetir ou descartar elementos, porque não tem como olhar para eles. Aplicar uma operação a cada elemento antes ou depois dela dá no mesmo [@wadler1989, p. 1]. Quanto menos a função pode saber, mais você sabe sobre ela.

Um parâmetro booleano é o extremo oposto. A função conhece os dois valores e pode fazer coisas sem nenhuma relação em cada um. O tipo não promete nada. Em Python, nada *impede* `enviar` de comparar `escrever is aviso`; a garantia vira combinado, e um `if` sobre a identidade do parâmetro é o sinal de que o combinado foi quebrado.

Passar comportamento amplia o que dá para juntar, e a ampliação tem limite. Kawamoto e Higo procuraram, em 22 projetos C#, pares de clones que pudessem ser unidos passando blocos de código como parâmetro. Dos 2.217 pares, 35,0% foram considerados adequados, e destes, 28,9% foram refatorados com sucesso pela ferramenta [@kawamoto2025, p. 1]. São cerca de 10% do total. A ferramenta mede se *dá* para juntar. A pergunta desta aula, se *convém*, continua sem resposta automática.

## O caminho de volta é uma transformação que preserva o texto produzido
Metz descreve a volta em três passos: copiar o corpo para dentro de cada chamada, usar os argumentos daquela chamada para descobrir que pedaços executam e apagar o resto [@metz2016]. Esses passos também têm teoria: fixar parte das entradas de um programa e simplificar o que ficou decidido.

O programa faz isso com a função da aula. Ele troca `tipo`, `curto` e `com_data` pelos valores de cada uso, calcula as comparações que ficaram sem nenhuma variável e remove os desvios já decididos.

```python rodar
import ast

FONTE = """
def mensagem(nome, tipo, curto=False, com_data=False):
    texto = ("Oi" if curto else "Olá") + f", {nome}"
    if tipo == "aviso" and com_data:
        texto += ": dia 5"
    if tipo == "parabens":
        texto += ": parabéns"
    return texto
"""


class Fixar(ast.NodeTransformer):
    def __init__(self, valores):
        self.valores = valores

    def visit_Name(self, no):
        return ast.Constant(self.valores[no.id]) if no.id in self.valores else no

    def dobrar(self, no):
        self.generic_visit(no)
        filhos = no.values if isinstance(no, ast.BoolOp) else [no.left, *no.comparators]
        if all(isinstance(f, ast.Constant) for f in filhos):
            return ast.Constant(eval(ast.unparse(no)))
        return no

    visit_BoolOp = visit_Compare = dobrar

    def escolher(self, no):
        self.generic_visit(no)
        if isinstance(no.test, ast.Constant):
            return no.body if no.test.value else no.orelse
        return no

    visit_If = visit_IfExp = escolher


def especializar(novo, **valores):
    funcao = ast.parse(FONTE).body[0]
    funcao.name = novo
    funcao.args = ast.arguments([], [ast.arg("nome")], None, [], [], None, [])
    corpo = []
    for no in funcao.body:
        novo_no = Fixar(valores).visit(no)
        corpo += novo_no if isinstance(novo_no, list) else [novo_no]
    funcao.body = corpo
    return ast.unparse(ast.fix_missing_locations(funcao))


aviso = especializar("aviso", tipo="aviso", curto=False, com_data=True)
parabens = especializar("parabens", tipo="parabens", curto=True, com_data=False)
print(aviso, parabens, sep="\n\n")
casa = {}
exec("\n".join([FONTE, aviso, parabens]), casa)
for nome in ["Rita", "", "Zé, o tio"]:
    assert casa["mensagem"](nome, "aviso", com_data=True) == casa["aviso"](nome)
    assert casa["mensagem"](nome, "parabens", curto=True) == casa["parabens"](nome)
print("\nmesmos textos nos nomes testados")
```

Repare no que sobrou: nenhum `if`. As duas funções saíram da original sem ninguém reescrever uma frase, e ainda são feias. `"Olá" + f", {nome}"` pede uma arrumação, que vem depois, em outro passo ([aula:passos]).

::: teorema Quando a especialização é segura
Seja $A(x, c)$ uma função em que $c$ só é lido (nunca recebe novo valor) e $c_0$ é uma constante imutável. Se $A'(x)$ resulta de trocar as leituras de $c$ por $c_0$, calcular expressões puras formadas só por constantes e trocar cada `if` de condição constante pelo ramo escolhido, então $A'(x)$ e $A(x, c_0)$ têm o mesmo resultado e os mesmos efeitos para todo $x$.
:::

::: demonstracao
Compare as duas execuções passo a passo. Ler $c$ em $A(x,c_0)$ dá $c_0$, que é o que está escrito em $A'$. Uma expressão pura formada por constantes dá sempre o mesmo valor e não tem efeito, então calculá-la antes não muda nada. Em um `if` cuja condição vale sempre verdadeiro, a execução original entra sempre no primeiro ramo, que é o que ficou em $A'$; o caso falso é igual. Cada passo restante é o mesmo comando sobre o mesmo estado. Por indução no número de passos, os estados coincidem.
:::

A hipótese "só é lido" tem trabalho a fazer. Se o corpo tiver `com_data = com_data or urgente`, trocar o nome por uma constante produz código inválido ou errado. A hipótese "imutável" também: uma lista passada como opção pode mudar no meio do caminho.

E há uma armadilha que o teorema não cobre, porque está na outra metade da operação. Copiar o corpo para dentro da chamada troca também os **argumentos**.

```python rodar
def dobro(x):
    return x + x


fila = iter([10, 20, 30])
print("chamando:", dobro(next(fila)))

fila = iter([10, 20, 30])
print("texto copiado:", next(fila) + next(fila))

fila = iter([10, 20, 30])
x = next(fila)
print("com nome local:", x + x)
```

A chamada avalia `next(fila)` uma vez e usa o valor duas. O texto copiado avalia duas vezes e consome dois itens. Por isso o passo mecânico é: dê um nome local a cada argumento, copie o corpo, simplifique. As ferramentas de editor costumam fazer isso. À mão, é o erro mais comum.

## Quem já faz esse movimento
Silva, Tsantalis e Valente perguntaram a desenvolvedores do GitHub, logo depois do commit, por que tinham refatorado. Para extrair uma função, o motivo mais frequente foi reutilizar um trecho (43 respostas), e remover repetição apareceu 14 vezes [@silva2016, p. 6]. Para o movimento contrário, trazer o corpo de volta a quem chama, foram 13 respostas de função desnecessária ou que ficou trivial, 2 de chamador que ficou trivial e 1 de leitura [@silva2016, p. 7].

Ninguém no catálogo deles disse "a abstração estava errada". Pode ser que o caso seja raro. Pode ser que as pessoas o descrevam com outras palavras, ou que o caminho de volta não seja feito. O estudo não permite escolher entre essas leituras, e o tamanho do grupo (16 respostas sobre trazer de volta) recomenda cautela.

# quebre
## O defeito espelhado: a regra que vive em dois lugares
O caso da aula mostrou dois assuntos em uma função. O contrário também quebra, e é a razão de a repetição ter má fama.

```python rodar
def taxa_loja(valor):
    return round(valor * 0.12, 2)


def taxa_site(valor):
    return round(valor * 0.10, 2)


diferentes = [v for v in range(0, 60, 10) if taxa_loja(v) != taxa_site(v)]
print("valores em que a mesma regra dá respostas diferentes:", diferentes)
```

Alguém reduziu a taxa no site e não sabia da loja. Cada função, sozinha, está certa. O defeito está na relação entre elas, que não está escrita em lugar nenhum. Quem separar uma regra única por ter lido só metade desta aula vai produzir exatamente isso.

## O que os estudos dizem sobre cópias e defeitos
::: debate Cópias causam defeitos?
**Sim, quando divergem sem querer.** Juergens e colegas examinaram cinco sistemas com os próprios desenvolvedores, em um deles só por amostra. Dos 1.427 grupos de clones, 724 tinham diferenças entre as cópias. Entre estes, 203 tinham diferenças não intencionais, e 107 eram defeitos [@juergens2009, p. 8]. De cada duas divergências sem intenção, uma era defeito.

**Raramente, na maior parte dos clones.** Göde e Koschke seguiram a evolução de clones em projetos maduros. A maioria quase nunca muda, e as mudanças inconsistentes sem intenção são poucas [@gode2011].

**Clones aparecem menos nos consertos do que no resto do código.** Rahman, Bird e Devanbu cruzaram quatro projetos em C com os seus registros de defeitos. Perto de 80% dos defeitos, ou mais, não envolviam nenhuma linha clonada. A proporção de clones no código consertado era menor do que no projeto inteiro [@rahman2010, p. 5 e 6].

**Depende de quem cuida.** Wagner e colegas estudaram três sistemas de uma empresa alemã. Das cópias do tipo 3 que mudaram, 85% mudaram junto com as irmãs [@wagner2016, p. 7]. No sistema em que a equipe não procurava cópias ao corrigir nem discutia antes o alcance das mudanças, 7 dos 21 grupos tinham defeito. Nos outros dois, 3 em 86 [@wagner2016, p. 7 e 8].
:::

Os quatro resultados cabem juntos, porque respondem a perguntas com denominadores diferentes. Juergens parte dos clones que *já divergiram* e pergunta quantos estão errados. Göde parte de *todos* os clones e pergunta quantos mudam. Rahman parte dos *defeitos* e pergunta quantos tocam clones. Uma doença grave e rara produz os três números. Wagner e colegas chegam a uma conclusão parecida: a contradição estaria mais na interpretação do que nos estudos [@wagner2016, p. 10].

Há um quarto fator, a consciência. No sistema em Cobol de Juergens, a proporção de divergências sem intenção foi a menor (10%, contra 29% a 37% nos outros). As pessoas que o mantinham procuravam cópias como parte da rotina antes de mudar qualquer coisa [@juergens2009, p. 8 e 9]. Quando alguém divergia sem querer, a chance de defeito era parecida com a dos demais.

Rahman traz ainda um resultado estranho: grupos com mais de três cópias tinham **menos** linhas defeituosas por linha clonada do que grupos menores [@rahman2010, p. 6]. Antes de concluir que copiar muito protege, leia a ressalva dos autores: quem conserta a mesma falha em várias cópias, em commits separados, pode não registrar todos como conserto, e isso baixaria o número artificialmente. Os projetos são de código aberto, e a relação medida não prova causa [@rahman2010, p. 6, 8 e 9].

Dois cuidados com as contas. No estudo de Juergens, a densidade de 48,1 defeitos por mil linhas é a média simples dos cinco sistemas [@juergens2009, p. 8]. Somando defeitos e linhas da mesma tabela, dá $107/3{,}371 \approx 31{,}7$. A conta é desta aula. Os autores comparam com uma faixa de literatura de 0,1 a 50 e reconhecem que não puderam medir a densidade dos próprios sistemas [@juergens2009, p. 9].

No de Wagner, o texto afirma que 17% dos grupos do tipo 3 tinham defeito registrado. A tabela traz 10 grupos com defeito entre 107, ou 9,3%; a média simples dos três sistemas daria 13,7%. O valor 17% coincide com $10/58$, que é outra pergunta: a parte do tipo 3 entre os grupos defeituosos [@wagner2016, p. 7]. Esta leitura da tabela é da aula, e não houve confirmação dos autores. Seja qual for a explicação, são dez casos, e uma porcentagem sobre dez casos não sustenta uma política.

## Quando as opções viram a língua do projeto
A função da aula tem três opções. O que acontece com milhares? Programas em C usam `#ifdef` para incluir ou retirar trechos antes da compilação, e cada macro é uma opção de sim ou não que atravessa o código. No núcleo do Linux, mais de 12 mil macros decidem o que é compilado [@medeiros2015, p. 1002].

Medeiros e colegas, de universidades de Campina Grande, Alagoas, Pittsburgh e Darmstadt, entrevistaram 40 pessoas que programam assim e depois consultaram outras 202. Do segundo grupo, 67% consideram os defeitos ligados a essas opções mais fáceis de introduzir, e 74%, mais difíceis de achar [@medeiros2015, p. 1000]. Muitas contaram que testam poucas combinações, e algumas, só a de sua própria máquina, e que contam com os usuários para descobrir o resto [@medeiros2015, p. 1013 e 1014].

E mesmo assim continuam usando, por um motivo que esta aula precisa respeitar: a variação é real. O programa tem de rodar em sistemas diferentes, e as pessoas não veem outro recurso da linguagem que substitua o mecanismo por completo [@medeiros2015, p. 1011]. A folga continua lá, sem dono e sem teste. O que muda é que uma parte das combinações tem quem peça. Uma saída preferida por 60% das respostas é separar a funcionalidade variável em arquivos ou funções próprias [@medeiros2015, p. 1011], que é o conselho de Fowler em escala maior.

As respostas são de quem quis responder: 202 de 3.091 convites, ou 6,5% [@medeiros2015, p. 1005]. São percepções, e não contagens de defeitos.

## Extrair cedo também desperdiça
Kim e colegas reconstruíram a história dos clones de dois programas Java, com cerca de 20 mil linhas cada. Em um deles, 37% das linhagens de clones sumiram em até cinco versões; no outro, 31% [@kim2005, p. 6]. Entre as que sumiram, de 26% a 34% acabaram porque as cópias tomaram rumos diferentes [@kim2005, p. 6 e 7]. Quem tivesse juntado essas cópias no primeiro dia teria de separá-las.

O mesmo estudo traz a dificuldade oposta. Muitos clones não podiam ser retirados com as refatorações usuais: 64% das linhagens em um programa e 49% no outro eram desse tipo, e a proporção crescia entre as que duravam e mudavam juntas [@kim2005, p. 7]. Parte disso era limite do Java da época. Os autores avisam que os programas são pequenos e mantidos por poucas pessoas [@kim2005, p. 9].

## Nem sempre a cópia é descuido, e quem julga é uma pessoa
Kapser e Godfrey classificaram amostras de clones de dois programas em C, com pouco mais de 300 mil linhas cada. Consideraram bons 71% e 42% no Apache, e 33% e 57% no Gnumeric, conforme o tamanho mínimo do clone [@kapser2008, p. 35]. O número 71% circula sozinho, e é o maior dos quatro.

Mais útil do que o total é a separação por tipo. Somando as quatro amostras, os 23 clones de bifurcação (plataforma e experimento) foram todos considerados bons. Entre os 79 que só mudavam nomes e valores, 57 foram considerados nocivos, ou 72% [@kapser2008, p. 29 e 30]. As somas são desta aula. A regra que aparece por baixo dos números é a dos requisitos: cópias que servem a mundos externos diferentes foram absolvidas, e cópias que só trocavam um parâmetro foram condenadas. O resultado não confirma a regra de modo independente, porque ela fazia parte do critério de quem julgou.

A limitação que mais pesa está dita por eles: um único especialista julgou, e ele é autor do artigo [@kapser2008, p. 39 e 40]. O resultado mostra que existem cópias defensáveis em programas respeitados. Não mede quantas existem no seu.

## Três trabalhos brasileiros e o que cada um acrescenta
Barbosa acompanhou por 13 meses as classes de customização de uma linha de produtos usada em vários países, com mais de 140 tarefas registradas [@barbosa2018, resumo]. Nas tarefas de desenvolvimento, as que tocavam código clonado levaram em média 720 minutos, contra 238,8 das que não tocavam [@barbosa2018, p. 81]. É o dado desta aula mais próximo do custo $n(e+v)$ do modelo. Ele não prova a causa: tarefas grandes têm mais chance de esbarrar em um clone, e é um projeto só, como o autor registra [@barbosa2018, p. 86]. No mesmo projeto, a taxa de cópia entre as versões caiu de 87% para 72% em um ano, porque cada versão foi ficando mais específica [@barbosa2018, p. 82]. As cópias estavam virando coisas diferentes.

Torres comparou, dentro de uma mesma organização, sete sistemas em Java e sete em PL/SQL. A média de linhas clonadas foi 19,54% em Java e 11,20% em PL/SQL [@torres2016, p. 46 e 47]. Uma linguagem com mais recursos de abstração não garantiu menos cópia. As equipes eram diferentes, e a de PL/SQL tinha menos rotatividade [@torres2016, p. 48], de modo que a comparação mistura linguagem e experiência.

Paulo Sobrinho estudou como cópia, classe grande e classe complexa aparecem juntas. Quando uma classe é grande e complexa, os clones são predominantemente internos a ela [@paulosobrinho2019]. Nesse caso, a cópia pode ser sintoma do tamanho, e extrair uma função compartilhada trataria o sintoma.

## A peça comum tem autora, e sair dela parece uma crítica
O limiar das mudanças comuns diz quando separar. Ele não diz como falar com quem passou anos construindo a peça que você quer deixar. A seguradora e as pessoas a seguir são fictícias, e os números foram inventados para caber no modelo da aula.

`Proposta` é o formulário comum de cinco seguros: carro, casa, vida, animal de estimação e viagem. Ofélia o criou para os três primeiros. Eles nunca mais tiveram erro de cadastro, e a promoção dela citou esse trabalho. Hoje a peça tem 14 opções.

Teodoro cuida do seguro de animais. Cada mudança dele leva 11 dias, porque os cinco produtos precisam ser testados de novo. Ele abre a reunião dizendo: "esse componente virou um monstro". Ofélia responde: "sem ele, você teria os erros que os outros já resolveram". A conversa acaba ali.

### A mesma conta, feita duas vezes
No último ano houve 30 mudanças. Seis valiam para todos. Dezoito eram só de animais ou de viagem, e seis, de um dos três primeiros. Use os custos do modelo desta aula ($e=2$, $v=1$, $g=4$, $r=3$):

| Grupo | Mudanças comuns | Limiar $f^*$ | O que a conta diz |
|---|---|---|---|
| Os cinco juntos | 6 em 30, $f = 0{,}20$ | $8/28 \approx 0{,}29$ | separar |
| Carro, casa e vida | 6 em 12, $f = 0{,}50$ | $6/16 \approx 0{,}38$ | manter juntos |

Ofélia está certa sobre os produtos para os quais fez a peça. Teodoro está certo sobre os que entraram depois. Os dois discutiam uma peça só, e eram duas situações.

### Por que ela a vê melhor, e ele a vê pior
Michael Norton, Daniel Mochon e Dan Ariely pediram a algumas pessoas que montassem uma caixa de móvel e a outras que examinassem uma já montada. Quem montou ofereceu 63% a mais por ela [@norton2011, p. 8 do manuscrito]. Com dobraduras de papel, quem dobrou avaliava a própria peça em quase cinco vezes o que os outros pagariam por ela [@norton2011, p. 10 do manuscrito]. E esperava que os outros concordassem. Quando a pessoa desmontava o que tinha feito, a diferença deixava de ser significativa [@norton2011, p. 13 do manuscrito].

São objetos baratos, montados em minutos por estudantes, e os próprios autores deixam em aberto o que acontece com coisas caras. Levar isso a três anos de código é inferência nossa. Ela serve para uma coisa: lembrar que Ofélia não precisa estar de má-fé para achar óbvio um valor que os outros não veem.

O espelho também tem nome. Chama-se "não foi inventado aqui" a atitude negativa diante do que veio de fora. David Antons e Frank Piller observam que a ideia é muito citada e pouco entendida [@antons2015]. Lemos o resumo. Pergunte a Teodoro quais das 14 opções ele conhece. Ele usa três, e nunca abriu as outras. "Monstro" era, em parte, distância.

### Sair sem levar o que era de todos
Das seis mudanças comuns, quatro foram no texto de consentimento para uso de dados pessoais, que o jurídico decide. Essa é uma regra só, e copiá-la seria o defeito espelhado. A proposta fica assim: animais e viagem ganham formulários próprios, curtos. Carro, casa e vida continuam na peça, que perde as nove opções que só os dois usavam. O texto de consentimento vira uma função pequena, chamada pelos três formulários.

O preço não é igual para todos. Teodoro passa a responder pelos próprios erros de cadastro, sem a proteção que criticava, e escreve os testes que não tinha. As outras duas mudanças comuns do ano, em validação de endereço, terão de ser feitas em três lugares, com o risco de esquecer um. Ofélia vê a peça cair de cinco produtos para três. Isso não é pouco, porque alguém contou "cinco" para promovê-la.

Quem conduz pode fazer uma coisa por ela sem enfeitar: registrar o que a peça resolveu e com que número. Ela mesma escreve as razões de cada opção que sai, porque é a única que as conhece. Se a separação for contada como "corrigimos o erro da Ofélia", ninguém mais vai construir nada comum naquela casa.

::: exercicio Abra a conversa de novo
Teodoro vai procurar Ofélia depois da reunião ruim. Escreva o que ele diz, em até seis frases.
:::
::: solucao
Uma versão: "Ofélia, chamei a peça de monstro e não conhecia nem metade dela. Fiz a conta do ano: para carro, casa e vida, metade das mudanças é comum, e ela se paga. Para animais e viagem, quase nada é comum, e cada mudança minha custa 11 dias aos cinco. Queria tirar os meus dois e deixar o consentimento em um lugar só. Quero ver com você o que eu perderia sem perceber: que erro essa peça evitou que eu voltaria a cometer? Se a conta estiver errada, me mostra onde."

**Correção, de 0 a 5.** Retira a palavra, e não o problema (1). Mostra com número onde a peça funciona e onde não (1). Diz que regra continua comum (1). Pergunta algo que só ela sabe e cuja resposta pode mudar o plano (2). Elogio sem fato, dito para amaciar, tira um ponto: ela vai perceber.
:::

**Um degrau acima.** Uma principal revisa a peça comum uma vez por ano com uma pergunta combinada desde o começo: quem deveria sair? Assim, sair deixa de ser rebeldia. Iolanda, a diretora, tinha no painel o número de "produtos que usam o componente", com meta de subir. Foi essa meta que pôs animais e viagem lá dentro. Ofélia defendia a peça, e defendia também o número que lhe pediram.

## Onde o argumento de Metz para
O ensaio de Metz descreve um padrão que muita gente reconhece. Ele não traz contagem, grupo de comparação nem critério para dizer, de fora, que uma abstração "está errada". Ela atribui a dificuldade de voltar atrás ao custo já gasto, que pesa na decisão embora não devesse [@metz2016]. É uma hipótese plausível sobre pessoas. Esta aula não encontrou, nas fontes lidas, um teste dela com código.

O experimento que chega mais perto comparou abstrair com editar cópias ligadas. Treze estudantes de Berkeley levaram em média 13 minutos e 6 segundos para transformar dois trechos em uma função, e 22 segundos para ligar as cópias em um editor que propagava as mudanças [@toomim2005, p. 5]. A tarefa era curta, ninguém testou o código, e o desvio padrão do primeiro grupo passou de 9 minutos. O número mostra que abstrair tem um custo inicial real. Não diz quem estaria melhor um ano depois.

::: limite O que não dá para afirmar
As fontes desta aula medem cópias, defeitos, tempo de tarefa e opções de configuração. Nenhuma mede diretamente "o custo de abstrações erradas em produção". A ligação entre elas é um argumento, e o modelo da parte "Veja rodar" é uma forma de deixá-lo à vista, com todas as suposições expostas.
:::

# agora
Os exercícios sobem de dificuldade. Tente cada um antes de abrir a solução.

::: exercicio Quatro pares
Para cada par, diga se o texto é parecido, se o motivo de mudança é o mesmo e o que você faria.
1. Duas telas validam um CPF com o mesmo trecho de doze linhas.
2. O cálculo do prazo de devolução da biblioteca e o do prazo de validade do iogurte: "data mais 14 dias".
3. O valor da passagem no aplicativo é `base * 0.5`. No relatório da prefeitura, é `base - base / 2`.
4. Dois testes montam o mesmo usuário de exemplo, com três linhas.
:::

::: solucao
1. Texto parecido, mesmo motivo: a regra do CPF tem um dono só. Junte.
2. Texto parecido, motivos diferentes: a biblioteca pode mudar para 21 dias sem consultar o iogurte. Deixe separado.
3. Texto diferente, mesmo motivo: é a meia passagem. É o caso perigoso. Junte, ou escreva um teste que compare os dois.
4. Depende de $f$. Se os testes exigem sempre o mesmo usuário, uma função ajuda. Se cada teste vai querer um detalhe diferente, a função ganhará opções. Três linhas repetidas em um teste têm uma vantagem: quem lê vê os dados sem sair dali.
:::

::: exercicio A conta da folga
Uma função tem 5 opções de sim ou não e um parâmetro com 3 valores. Há 4 chamadas no programa, todas diferentes. (a) Quantas combinações ela aceita e qual é a folga? (b) Duas opções só têm efeito quando o parâmetro vale o primeiro valor. Quantos comportamentos distintos existem, no máximo?
:::

::: solucao
(a) $2^5 \times 3 = 96$ combinações; a folga tem 92.
(b) Com o primeiro valor, as 5 opções contam: 32 comportamentos. Com cada um dos outros dois valores, só 3 opções contam: 8 cada um. No máximo $32 + 8 + 8 = 48$. As outras 48 combinações são formas diferentes de pedir algo que já se podia pedir. Elas confundem sem acrescentar nada.
:::

::: exercicio Decidir com o modelo
Três telas repetem um cálculo de multa. Editar custa 2, verificar um uso custa 3, esquecer uma cópia tem prejuízo esperado 1 e acrescentar uma opção custa 4. No histórico, 2 de 6 mudanças foram comuns. (a) Calcule $f^*$. (b) O que o modelo recomenda? (c) A equipe cria testes automáticos e o custo de verificar cai para 0,5. A recomendação muda?
:::

::: solucao
(a) $f^* = \frac{2 \cdot 3 + 4}{2(2+3+1) + 4} = \frac{10}{16} = 0{,}625$.
(b) A fração observada é $2/6 \approx 0{,}33$, abaixo do limiar. O modelo recomenda manter separado.
(c)
$$ f^* = \frac{2 \cdot 0{,}5 + 4}{2(2+0{,}5+1)+4} = \frac{5}{11} \approx 0{,}45. $$
O limiar caiu e continua acima de 0,33. A recomendação fica, com menos folga. Com seis observações, a incerteza sobre $f$ é grande: pela fórmula da beta, a chance de $f$ passar de $5/11$ é de cerca de 31%.
:::

::: exercicio Um molde com furo repetido
Calcule à mão o molde mais específico de `max(a, b) - a` e `max(c, d) - c`, e depois o de `max(a, b) - a` e `max(c, d) - d`. O que muda entre os dois, e por que isso importa para quem extrai uma função?
:::

::: solucao
No primeiro par, os filhos são $(a,c)$, $(b,d)$ e outra vez $(a,c)$. O par repetido recebe o mesmo nome: `max(F1, F2) - F1`. São 2 parâmetros. No segundo, os pares são $(a,c)$, $(b,d)$ e $(a,d)$, todos diferentes: `max(F1, F2) - F3`, com 3 parâmetros. Quem extrai o segundo caso com 2 parâmetros introduz um defeito. O nome repetido de um furo guarda uma restrição, "estes dois são o mesmo valor", e um parâmetro a mais é o sinal de que a restrição não existe.
:::

::: exercicio Quando voltar atrás (nível de qualificação)
Uma função única começa sem opções. Cada mudança própria acrescenta uma opção, e a $j$-ésima mudança custa $a + bj$, porque é preciso entender as opções anteriores ($a, b > 0$). Separar custa $s$ de uma vez, e depois cada mudança custa $c$, com $c > a$. (a) Prove que, para qualquer $s$, existe um número de mudanças a partir do qual ter separado no começo teria sido mais barato. (b) Suponha que você já fez $k$ mudanças na função única e que o custo $s$ não depende de $k$. Quando vale separar **agora**, se ainda virão $h$ mudanças? (c) Onde entra, ou não entra, o que já foi gasto?
:::

::: solucao
(a) O custo acumulado da função única é $\sum_{j=1}^{k}(a+bj) = ak + \frac{b\,k(k+1)}{2}$. O de separar no começo é $s + ck$. A diferença, $\frac{b}{2}k^2 + \left(a + \frac{b}{2} - c\right)k - s$, tem coeficiente positivo em $k^2$ e tende a infinito. Logo é positiva para todo $k$ grande o bastante.

(b) Continuar custa
$$ \sum_{j=k+1}^{k+h}(a+bj) = ah + b\left(kh + \frac{h(h+1)}{2}\right). $$
Separar custa $s + ch$. Vale separar quando
$$ b\left(k + \frac{h+1}{2}\right) + a - c > \frac{s}{h}. $$
À esquerda está o quanto cada mudança futura custa a mais, em média, na função única. À direita, o custo da separação dividido pelas mudanças futuras.

(c) A soma das $k$ mudanças já feitas não aparece na desigualdade. O $k$ aparece só porque determina quão difícil está a função hoje. É a forma algébrica do conselho de Metz: o que foi gasto não é argumento, e o estado em que o código ficou é. O exercício também mostra um caso em que voltar é errado: com $h$ pequeno, $s/h$ é grande. Uma função feia que quase não muda pode ficar onde está.

O programa usa $a=2$, $b=1$, $c=4$ e $s=12$, números inventados.

```python rodar
def acumulado(k, a, b):
    return sum(a + b * j for j in range(1, k + 1))


a, b, c, s = 2, 1, 4, 12
for k in range(1, 9):
    unica, voltar = acumulado(k, a, b), s + c * k
    print(k, unica, voltar, "voltar teria saído mais barato" if voltar < unica else "")
```
:::

```svg alt="Gráfico de custo acumulado: a função única começa em zero e sobe cada vez mais rápido; separar no começo parte de 12 e sobe em linha reta; as duas se cruzam entre a sexta e a sétima mudança" legenda="Linha cheia, a função única. Tracejada, a separação feita no primeiro dia. A função única ganha por muito tempo, e é por isso que ninguém percebe a hora de voltar."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M50 24V220H386" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 176.8L378 61.599999999999994" stroke="#34d399" stroke-width="4" stroke-dasharray="9 5" fill="none"/><path d="M50.0 220.0L54.1 219.1L58.2 218.1L62.3 217.1L66.4 216.1L70.5 215.1L74.6 214.0L78.7 212.8L82.8 211.6L86.9 210.4L91.0 209.2L95.1 207.9L99.2 206.6L103.3 205.3L107.4 203.9L111.5 202.4L115.6 201.0L119.7 199.5L123.8 198.0L127.9 196.4L132.0 194.8L136.1 193.2L140.2 191.5L144.3 189.8L148.4 188.0L152.5 186.2L156.6 184.4L160.7 182.6L164.8 180.7L168.9 178.8L173.0 176.8L177.1 174.8L181.2 172.8L185.3 170.7L189.4 168.6L193.5 166.4L197.6 164.3L201.7 162.1L205.8 159.8L209.9 157.5L214.0 155.2L218.1 152.8L222.2 150.4L226.3 148.0L230.4 145.6L234.5 143.1L238.6 140.5L242.7 137.9L246.8 135.3L250.9 132.7L255.0 130.0L259.1 127.3L263.2 124.5L267.3 121.7L271.4 118.9L275.5 116.0L279.6 113.2L283.7 110.2L287.8 107.2L291.9 104.2L296.0 101.2L300.1 98.1L304.2 95.0L308.3 91.9L312.4 88.7L316.5 85.4L320.6 82.2L324.7 78.9L328.8 75.6L332.9 72.2L337.0 68.8L341.1 65.4L345.2 61.9L349.3 58.4L353.4 54.8L357.5 51.2L361.6 47.6L365.7 44.0L369.8 40.3L373.9 36.6L378.0 32.8" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="50" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="132" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="214" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="296" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="378" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="42" y="225" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="42" y="81" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><circle cx="321.6" cy="81.4" r="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="62" y="106" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">separar no começo</text><text x="220" y="191.2" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">função única</text><text x="307.562" y="73.422" font-size="15" fill="#facc15" text-anchor="end">empate</text><text x="216" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">mudanças próprias</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 220.0L54.1 219.1L58.2 218.1L62.3 217.1L66.4 216.1L70.5 215.1L74.6 214.0L78.7 212.8L82.8 211.6L86.9 210.4L91.0 209.2L95.1 207.9L99.2 206.6L103.3 205.3L107.4 203.9L111.5 202.4L115.6 201.0L119.7 199.5L123.8 198.0L127.9 196.4L132.0 194.8L136.1 193.2L140.2 191.5L144.3 189.8L148.4 188.0L152.5 186.2L156.6 184.4L160.7 182.6L164.8 180.7L168.9 178.8L173.0 176.8L177.1 174.8L181.2 172.8L185.3 170.7L189.4 168.6L193.5 166.4L197.6 164.3L201.7 162.1L205.8 159.8L209.9 157.5L214.0 155.2L218.1 152.8L222.2 150.4L226.3 148.0L230.4 145.6L234.5 143.1L238.6 140.5L242.7 137.9L246.8 135.3L250.9 132.7L255.0 130.0L259.1 127.3L263.2 124.5L267.3 121.7L271.4 118.9L275.5 116.0L279.6 113.2L283.7 110.2L287.8 107.2L291.9 104.2L296.0 101.2L300.1 98.1L304.2 95.0L308.3 91.9L312.4 88.7L316.5 85.4L320.6 82.2L324.7 78.9L328.8 75.6L332.9 72.2L337.0 68.8L341.1 65.4L345.2 61.9L349.3 58.4L353.4 54.8L357.5 51.2L361.6 47.6L365.7 44.0L369.8 40.3L373.9 36.6L378.0 32.8"/></circle></svg>
```

::: experimento Roteiro de pesquisa para uma tarde
**Pergunta.** No seu repositório, funções com opções de sim ou não recebem mais mudanças próprias do que comuns?

**Método.** Liste as funções com ao menos dois parâmetros booleanos e ao menos três chamadas. Para cada uma, leia os commits que a tocaram (`git log -L`). Classifique cada mudança como comum ou própria, *sem* olhar o número de opções. Peça a outra pessoa que classifique um quarto da amostra e compare.

**Medida.** A fração de mudanças comuns por função, com o intervalo da distribuição beta, e o acordo entre as duas pessoas.

**Ameaças.** Funções que já foram separadas não aparecem, e são justamente as piores. Commits misturam assuntos. Quem classifica conhece o código e pode lembrar da história.

**O que mudaria a conclusão.** Se as funções cheias de opções tiverem fração alta de mudanças comuns, a contagem de opções é um mau sinal de abstração errada no seu contexto, e o conselho desta aula precisa ser revisto ali.
:::

# lembrar
## A pergunta mudou de autor: agora há código que ninguém copiou à mão
Agentes de programação produzem código novo em quantidade, e a repetição volta ao centro. Três estudos de 2026 usam o mesmo conjunto de dados, o AIDev, e parecem dizer coisas contrárias.

::: debate Agentes repetem mais?
**Huang e colegas: sim, na lógica.** Compararam mudanças feitas por agentes e por pessoas em um repositório Python. A medida de redundância semântica deu 0,2867 para agentes e 0,1532 para pessoas. As pessoas que revisaram reagiram com emoções mais neutras ou positivas ao código dos agentes [@huang2026, p. 3].

**Sousa e colegas: a maioria das cópias vem de pessoas.** Em seis projetos com participação equilibrada, 85,71% das 350 linhagens de clones nasceram em contribuições humanas, e 14,29% em contribuições de agentes. Nas linhagens criadas por agentes, 89% das mudanças de conteúdo foram feitas por pessoas [@sousa2026, p. 3 e 4].

**Uchoa e colegas: quando aparecem, ficam.** Entre 7.851 contribuições de agentes, 497 traziam clones [@uchoa2026, p. 1]. Os que se repetiam ao longo dos commits costumavam chegar ao código principal [@uchoa2026, p. 4].
:::

Os instrumentos explicam parte da diferença. Sousa e Uchoa usaram um detector que compara a estrutura do texto. Huang procurou funções com o mesmo papel escritas de outro jeito, que esse detector não acha. Se agentes reescrevem em vez de copiar, os dois resultados são compatíveis. É uma hipótese desta aula, e ela é testável: aplicar as duas medidas ao mesmo repositório.

Os limites são sérios. A medida de redundância foi calculada em um repositório só [@huang2026, p. 4]. No estudo de Sousa, um único projeto concentra 74% das linhagens criadas por agentes [@sousa2026, p. 3].

Para esta aula, o ponto é outro. A linha perigosa da tabela da parte "A ideia", *texto diferente e mesmo motivo*, pode ficar mais comum. Contra ela, procurar trechos parecidos não ajuda.

## Problemas em aberto
::: aberto Achar a mesma decisão escrita de dois jeitos
**Pergunta.** Como localizar trechos com o mesmo motivo de mudança quando o texto é diferente? Huang e colegas afirmam que as ferramentas existentes não são eficazes para clones semânticos nesse contexto [@huang2026, p. 4].
**Método.** Combinar semelhança de significado com histórico: pares que se parecem na função *e* mudam juntos.
**Dado.** Repositórios longos, com pares rotulados por quem os mantém.
**Ameaça.** Pares que deveriam ter mudado juntos e não mudaram parecem independentes no histórico. O defeito esconde a evidência.
:::

::: aberto Uma biblioteca que olhe para o futuro
**Pergunta.** O aprendizado de biblioteca escolhe abstrações pelo quanto comprimem os programas existentes. Escolher pelo quanto poupariam nas mudanças seguintes daria bibliotecas diferentes?
**Método.** Extrair abstrações da versão de um ano atrás pelos dois critérios e medir quantas linhas cada uma teria obrigado a mudar desde então.
**Dado.** Histórico de projetos com muitos commits pequenos.
**Ameaça.** O histórico real foi moldado pela estrutura que existia. Com outra estrutura, os pedidos teriam virado outras mudanças.
A avaliação publicada do Stitch mede a qualidade pela compressão [@bowers2023, p. 1]. Se já existe um trabalho com o critério de mudança, esta busca não o encontrou.
:::

::: aberto Quando os defeitos em cópias justificam a vigilância
Wagner e colegas terminam com uma pergunta sem resposta: a taxa de defeitos em clones do tipo 3 justifica usá-los como pista para achar defeitos? [@wagner2016, p. 1]. Responder pede o custo de examinar um clone, e não só a chance de ele estar errado. Um estudo teria de registrar o tempo de quem revisa e comparar com a revisão de trechos sorteados.
:::

## O que faria esta aula mudar de opinião
A aula defende três afirmações, com forças diferentes.

**Uma forma comum não é evidência de motivo comum.** Está demonstrado, no sentido preciso do teorema do molde. Nenhum dado muda isso.

**A decisão depende da fração de mudanças comuns, do custo de verificar e do número de usos.** É consequência de um modelo. Mudaria se as suposições falhassem muito: por exemplo, se mudar uma função única *não* obrigasse a verificar todos os usos, como acontece quando os tipos ou os testes garantem isso.

**Na dúvida entre dois casos, esperar costuma ser melhor.** É a mais fraca. Apoia-se no modelo, na proporção de clones que somem cedo em dois programas pequenos e na experiência de profissionais. Um estudo que acompanhasse equipes por anos e mostrasse que cópias deixadas para depois raramente são juntadas a tempo a derrubaria.
