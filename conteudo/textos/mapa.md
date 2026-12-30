# ideia
## O mapa é de influência, e não de chamadas
A palavra "acima" confunde quem vem de diagramas de sistema, porque lá as setas mostram quem chama quem. No mapa de contextos elas mostram outra coisa.

::: definicao Acima e abaixo
Um grupo está **acima** de outro quando o que ele faz afeta o sucesso do projeto de baixo, e o que o de baixo faz não afeta de modo relevante o de cima [@evans2015, p. 28].
:::

O exemplo de Eric Evans é o de duas cidades no mesmo rio: a poluição de uma atinge sobretudo a outra. A definição fala de *sucesso de projeto*, e isso tem três consequências.

**A chamada pode ir no sentido contrário.** Bolsas pergunta as notas, então a chamada sai de bolsas. A influência vem de notas. **A tecnologia não decide.** Um arquivo mandado por e-mail e uma API têm a mesma direção de influência. **O mapa mostra o que existe.** Evans pede que se desenhe o terreno como ele está e que as transformações fiquem para depois [@evans2015, p. 29]. Um mapa que mostra a relação desejada engana justamente quem precisa dele.

## Três situações, e as relações que cabem em cada uma
Evans distingue três graus de dependência entre dois projetos: um está acima do outro; os dois dependem um do outro, e nenhum tem sucesso sozinho; ou são livres [@evans2015, p. 28]. Os nomes que a aula ensinou se encaixam nessa divisão.

| Situação | Relações | Quem se adapta |
|---|---|---|
| dependência mútua | parceria, núcleo compartilhado | os dois, com planejamento conjunto |
| um acima do outro | cliente e fornecedor, conformista, camada anticorrupção, serviço aberto, linguagem publicada | depende da combinação |
| livres | caminhos separados | ninguém |

Falta um nome que a prática obriga a usar. Quando não há fronteira nenhuma, só modelos misturados, Evans recomenda cercar a bagunça inteira, chamá-la de **grande bola de lama** e não tentar modelagem fina ali dentro. E alerta que ela tende a se espalhar para os vizinhos [@evans2015, p. 38]. Pôr esse nome no mapa não é ofensa. É a informação de que ali só cabe uma camada de proteção.

## Papel de cada lado: o que o formalismo acrescentou
Os nomes não são todos do mesmo tipo, e a lista corrida esconde isso. Stefan Kapferer e Olaf Zimmermann, na Suíça, transformaram o vocabulário em uma linguagem que o computador confere. O ganho foi separar três coisas [@kapferer2020, p. 301-302]:

- **relações simétricas**, em que os dois lados têm o mesmo papel: parceria e núcleo compartilhado;
- **papéis de quem está acima**: oferecer um serviço aberto, publicar uma linguagem;
- **papéis de quem está abaixo**: conformar-se ou proteger-se com uma camada.

Cliente e fornecedor é um caso especial da relação de cima para baixo, em que o de baixo tem voz. Assim uma mesma seta pode levar um papel em cada ponta: notas publica uma linguagem, e bolsas se protege com uma camada. Dizer só "é camada anticorrupção" conta metade da história.

Eles mesmos avisam que não há consenso sobre como os padrões se combinam, e que as regras refletem a interpretação deles [@kapferer2020, p. 302]. O trabalho ganhou forma de ferramenta na dissertação de Kapferer, que inclui recuperar mapas de sistemas existentes e desenhá-los [@kapferertese2020].

## Vizinhos deste assunto
A tradução por dentro está em [aula:tradutor], e a construção da camada diante de um sistema antigo, em [aula:acl]. Como um contexto acha a própria fronteira é o tema de [aula:contexto2]. O efeito do desenho dos times sobre o software está em [aula:conway], e os modos de interação entre times, em [aula:topologies]. Aqui fica a relação: quem influencia quem, e quem paga.

# imagine
O rio acerta na direção e na indiferença. A vila de cima não precisa ser má para sujar a água: ela pode nem saber que existe alguém abaixo.

Ele engana em dois pontos. No rio, a direção é da natureza. Entre times, ela pode **virar**. Um fornecedor com um cliente que paga metade das contas descobre que a água sobe.

E o rio leva tudo a todos. Entre sistemas, o efeito de uma mudança depende do que cada um deixou entrar. O filtro da terceira vila funciona contra o que ele conhece. Uma substância nova passa. Por isso a camada da aula *para* quando chega um código desconhecido, em vez de deixá-lo seguir.

# preveja
## Quem está abaixo sente, e quem está acima não percebe
No exemplo, `turmas` nem fica sabendo da mudança em `notas`. Essa diferença de visão aparece quando se pergunta a pessoas de verdade.

Andrew Begel, Christopher Poile e colegas estudaram, na Microsoft, um grupo de 300 pessoas que fazia um aplicativo e dependia de um time de plataforma. Fizeram 31 entrevistas e um levantamento com 775 pessoas da empresa. O time do aplicativo via a relação como menos útil do que o da plataforma via. A explicação das autorias é a mesma da aula: um lado consome o que o outro produz, sem ter o que oferecer em troca, e fica com a sensação de estar sempre pedindo [@begel2009, p. 1, 10].

Os números do levantamento mostram como isso vira rotina [@begel2009, p. 5]:

| Afirmação | Quanta gente |
|---|---|
| o trabalho de que dependo muda sem eu saber, ao menos de vez em quando | 67% |
| preciso cobrar notícias de quem dependo, com frequência | 49% |
| quem dependo me avisa por conta própria, com frequência | 34% |
| é difícil trabalhar com esses times porque os compromissos não estão alinhados | 60% concordam |

É uma empresa só, em 2009, com respostas voluntárias, e as entrevistas ouviram mais gente do aplicativo do que da plataforma [@begel2009, p. 10]. O dado que mais importa para o mapa é a assimetria: se você está acima e acha que a relação vai bem, essa opinião vale pouco. Pergunte a quem está abaixo.

## Até onde vai uma mudança
O palpite comum é que a mudança para no vizinho. O programa segue o caminho. Um conformista muda o próprio modelo, e por isso *repassa* a mudança a quem depende dele. Uma camada muda a tradução e guarda o modelo.

```python rodar
mapa = [
    ("fornecedor", "notas", "conformista"),
    ("notas", "boletim", "conformista"),
    ("notas", "bolsas", "camada"),
    ("boletim", "portal", "conformista"),
    ("bolsas", "pagamentos", "conformista"),
    ("portal", "aplicativo", "camada"),
]


def alcance(origem, mapa):
    mudam_modelo, mudam_traducao, fila = set(), set(), [origem]
    while fila:
        atual = fila.pop()
        for acima, abaixo, relacao in mapa:
            if acima != atual or abaixo in mudam_modelo:
                continue
            if relacao == "conformista":
                mudam_modelo.add(abaixo)
                fila.append(abaixo)
            else:
                mudam_traducao.add(abaixo)
    return sorted(mudam_modelo), sorted(mudam_traducao - mudam_modelo)


modelo, traducao = alcance("fornecedor", mapa)
print("mudam o modelo:", modelo)
print("mudam só a tradução:", traducao)

protegido = [(a, b, "camada" if a == "fornecedor" else r) for a, b, r in mapa]
modelo, traducao = alcance("fornecedor", protegido)
print("com camada logo na entrada:", modelo, traducao)
```

```svg alt="O fornecedor muda. Notas, boletim e portal, ligados por relações conformistas, mudam o modelo. Bolsas e aplicativo, com camada, mudam só a tradução. Pagamentos, abaixo de bolsas, não percebe nada" legenda="Desça pelas linhas. O traço amarelo é uma camada. A mudança segue por onde não há camada e para na primeira que encontra."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 43L200 67" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M200 43L200 67"/></circle><path d="M170 101L124 125" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M170 101L124 125"/></circle><path d="M230 101L280 125" stroke="#a9b7c6" stroke-width="2.5"/><path d="M237 113h36" stroke="#facc15" stroke-width="6" stroke-linecap="round"/><path d="M104 159L104 183" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M104 159L104 183"/></circle><path d="M104 217L104 241" stroke="#a9b7c6" stroke-width="2.5"/><path d="M86 229h36" stroke="#facc15" stroke-width="6" stroke-linecap="round"/><path d="M300 159L300 183" stroke="#a9b7c6" stroke-width="2.5"/><rect x="140" y="9" width="120" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="32" font-size="16" fill="#e6edf3" text-anchor="middle">fornecedor</text><rect x="140" y="67" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="90" font-size="16" fill="#e6edf3" text-anchor="middle">notas</text><rect x="44" y="125" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="104" y="148" font-size="16" fill="#e6edf3" text-anchor="middle">boletim</text><rect x="44" y="183" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="104" y="206" font-size="16" fill="#e6edf3" text-anchor="middle">portal</text><rect x="44" y="241" width="120" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="104" y="264" font-size="16" fill="#e6edf3" text-anchor="middle">aplicativo</text><rect x="240" y="125" width="120" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="300" y="148" font-size="16" fill="#e6edf3" text-anchor="middle">bolsas</text><rect x="240" y="183" width="120" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="300" y="206" font-size="16" fill="#e6edf3" text-anchor="middle">pagamentos</text><rect x="196" y="224" width="13" height="13" rx="3" fill="#fb8b8b"/><text x="216" y="236" font-size="15" fill="#e6edf3">muda o modelo</text><rect x="196" y="244" width="13" height="13" rx="3" fill="#facc15"/><text x="216" y="256" font-size="15" fill="#e6edf3">muda a tradução</text><rect x="196" y="264" width="13" height="13" rx="3" fill="#34d399"/><text x="216" y="276" font-size="15" fill="#e6edf3">não percebe</text></svg>
```

O portal não tem nenhuma relação com o fornecedor e muda o modelo. Pagamentos é conformista e não sente nada, porque depende de bolsas, que absorveu a mudança. **Ser conformista não é uma decisão só sua**: você passa a transmitir o que recebe.

A última linha do programa mostra o efeito de uma camada logo na entrada. Só notas trabalha. Essa conta vale para mudanças de *forma*. Se a escola muda o que "aprovada" significa, nenhuma tradução guarda o modelo de quem usa essa ideia. E uma camada não protege da *queda* do vizinho: isso é assunto de [aula:cascata].

# rodar
## Onde pôr a camada: um problema de corte
Traduzir em toda seta custa caro. Não traduzir em nenhuma deixa a mudança correr. Suponha que você saiba quanto custa escrever e manter uma tradução em cada seta, e que queira proteger alguns contextos de um fornecedor instável. Quais setas escolher?

Proteger um contexto quer dizer que *todo* caminho do fornecedor até ele passa por alguma tradução. Um conjunto de setas com essa propriedade é um **corte**, e procuramos o mais barato.

```python rodar
from itertools import combinations

# seta: (acima, abaixo), dias para escrever e manter uma tradução ali
custo = {
    ("fornecedor", "notas"): 9,
    ("notas", "boletim"): 3,
    ("notas", "bolsas"): 4,
    ("boletim", "portal"): 2,
    ("bolsas", "portal"): 5,
    ("bolsas", "pagamentos"): 3,
}


def chega(origem, setas):
    vistos, fila = {origem}, [origem]
    while fila:
        atual = fila.pop()
        for a, b in setas:
            if a == atual and b not in vistos:
                vistos.add(b)
                fila.append(b)
    return vistos


def melhor_corte(proteger):
    opcoes = []
    for k in range(len(custo) + 1):
        for camadas in combinations(custo, k):
            abertas = [s for s in custo if s not in camadas]
            if not chega("fornecedor", abertas) & proteger:
                opcoes.append((sum(custo[s] for s in camadas), camadas))
    return min(opcoes)


for proteger in ({"pagamentos"}, {"portal"}, {"portal", "pagamentos"}, {"notas"}):
    dias, camadas = melhor_corte(proteger)
    print(sorted(proteger), "->", dias, "dias:", "; ".join(" > ".join(c) for c in camadas))
```

Para proteger o portal, a melhor resposta são duas camadas, e nenhuma está encostada no fornecedor. Uma camada só, em `notas > boletim`, custaria 3 dias e não serviria: a mudança chegaria pelo lado de bolsas. Repare também que proteger portal e pagamentos juntos custa o mesmo que proteger só o portal.

O programa tenta todos os conjuntos, o que só funciona em mapas pequenos. Para os grandes existe um resultado clássico. L. R. Ford e D. R. Fulkerson provaram, em 1956, que o menor corte entre dois pontos de uma rede tem o mesmo valor que o maior fluxo que cabe nela [@ford1956, p. 400]. Achar o fluxo máximo é rápido, e o corte vem junto.

::: exemplo Conferir um corte sem tentar todos
Pense nos custos como a largura de canos. Do fornecedor ao portal cabem 2 por `notas > boletim > portal` e 4 por `notas > bolsas > portal`. São 6 ao todo, e o cano `fornecedor > notas`, de largura 9, aguenta. Se 6 unidades conseguem passar por caminhos abertos, nenhum conjunto de setas de custo menor que 6 pode fechar todos. Como o corte achado custa 6, ele é o melhor. A prova cabe em uma frase, e vale para qualquer pessoa que duvide do programa.
:::

O modelo supõe que os custos das camadas se somam e que uma tradução segura tudo. Ele responde *onde*. Se a camada vale o preço é a próxima conta.

## Conformar-se ou traduzir: a conta que decide
Seja $m$ o número de mudanças por ano que vêm de cima, $p$ o número de lugares do seu código que usam o modelo de fora e $h$ as horas para ajustar cada lugar. Conformar-se custa $m\,p\,h$ por ano. Uma camada custa $B$ horas para construir, diluídas em $Y$ anos, mais $M$ por ano para manter, mais $t$ horas por mudança. A camada compensa quando

$$ m\,(p\,h - t) > \frac{B}{Y} + M $$

```python rodar
def conformar(mudancas, lugares, horas_por_lugar=2):
    return mudancas * lugares * horas_por_lugar


def traduzir(mudancas, construir=40, anos=3, manter=6, horas_na_camada=3):
    return construir / anos + manter + mudancas * horas_na_camada


print("mudanças/ano  lugares  conformar  traduzir")
for mudancas, lugares in ((1, 4), (4, 4), (4, 10), (12, 10)):
    c, t = conformar(mudancas, lugares), traduzir(mudancas)
    print(f"{mudancas:12}  {lugares:7}  {c:9.0f}  {t:8.0f}")

for lugares in (1, 2, 4, 10):
    ganho = 2 * lugares - 3
    texto = f"{(40 / 3 + 6) / ganho:.1f} mudanças/ano" if ganho > 0 else "nunca"
    print(f"{lugares:2} lugar(es), empate: {texto}")
```

As horas são inventadas; a forma da conta é o que se aproveita. Com **um** lugar só usando o modelo, a camada nunca empata, porque cada mudança custa mais na tradução do que custaria direto. É a camada que copia campo por campo. Com dez lugares, pouco mais de uma mudança por ano já paga.

O número que quase ninguém tem é $p$, e ele se conta em minutos: procure no código os nomes que vieram de fora. A conta deixa de fora o dano de um erro silencioso, como a bolsa negada do exemplo. Quando ele é grande, a camada se justifica mesmo perdendo na soma de horas.

# linhas
## Que combinações fazem sentido
Com cinco marcas que uma relação de cima para baixo pode ter (cliente com voz, serviço aberto, linguagem publicada, camada, conformista) há 32 combinações. Kapferer e Zimmermann escreveram regras para separar as que fazem sentido [@kapferer2020, p. 302-303]. As principais viram um programa curto.

```python rodar
from itertools import product


def defeitos(cliente, aberto, publicada, camada, conformista):
    d = []
    if camada and conformista:
        d.append("protege ou se conforma, não os dois")
    if cliente and conformista:
        d.append("cliente tem voz, conformista não")
    if cliente and aberto:
        d.append("serviço aberto é igual para todos")
    return d


validas = avisos = 0
for combinacao in product([False, True], repeat=5):
    if not defeitos(*combinacao):
        validas += 1
        cliente, _, _, camada, _ = combinacao
        avisos += cliente and camada
print("combinações:", 2**5, " válidas:", validas, " com aviso:", avisos)

print(defeitos(cliente=True, aberto=True, publicada=True, camada=False, conformista=True))
```

Sobra metade. As duas com aviso são as de cliente com camada: possíveis, e fora do comum, porque quem tem voz em cima não deveria precisar de tanta proteção.

As razões das regras ensinam mais que o número:

- **Camada e conformista** são respostas opostas à mesma pergunta. Um contexto pode usar uma para cada vizinho, e não as duas para o mesmo.
- **Cliente e conformista** se excluem pela voz. O conformista aceita o que vier.
- **Cliente e serviço aberto** se excluem pela promessa. O serviço aberto é igual para todos. Quando se faz um campo especial para um cliente, ele deixa de ser aberto.

A terceira é a mais discutível, e a aula fica do lado da cautela. Muitas plataformas têm uma API igual para todos *e* um grupo de clientes que influencia o plano. Pode-se dizer que são duas relações com o mesmo time. O importante é não prometer as duas coisas à mesma pessoa sem perceber.

## Quando traduzir para cada um deixa de compensar
Com $n$ contextos que conversam todos entre si, cada um com o seu modelo, há $n(n-1)$ traduções, uma por par e por direção. Com uma linguagem publicada, cada contexto traduz para ela e a partir dela: $2n$.

| Contextos | Um a um, $n(n-1)$ | Com linguagem publicada, $2n$ |
|---|---|---|
| 2 | 2 | 4 |
| 3 | 6 | 6 |
| 4 | 12 | 8 |
| 6 | 30 | 12 |
| 10 | 90 | 20 |

O empate é em três, porque $n(n-1) = 2n$ só quando $n = 3$. A conta supõe conversa entre todos, o que é raro. Conte as setas do *seu* mapa.

Ela também deixa de fora um preço. Evans observa que usar o modelo interno de um dos lados como língua de troca o congela: ele já não pode mudar conforme a necessidade de quem é dono [@evans2015, p. 36]. A linguagem publicada precisa ser de ninguém, com alguém que cuide dela.

## O mapa se confere com o histórico
O mapa sai de conversa, e conversa erra. O histórico de mudanças oferece uma segunda opinião barata: se notas está acima de boletim, as mudanças de boletim devem vir *logo depois* das de notas, e não o contrário.

```python rodar
# dia em que cada contexto mudou, em um semestre inventado
mudou = {
    "notas": [5, 31, 60, 92, 130, 158],
    "boletim": [8, 33, 64, 95, 133, 161],
    "bolsas": [6, 47, 110],
    "turmas": [3, 58, 128],
}


def seguidas(primeiro, segundo, janela=5):
    return sum(any(0 < b - a <= janela for b in mudou[segundo]) for a in mudou[primeiro])


def por_acaso(segundo, janela=5, dias=180):
    dias_cobertos = {b - k for b in mudou[segundo] for k in range(1, janela + 1)}
    return len(dias_cobertos) / dias


for a, b in (("notas", "boletim"), ("boletim", "notas"), ("notas", "bolsas"), ("turmas", "notas")):
    total = len(mudou[a])
    print(f"{a} -> {b}: {seguidas(a, b)} de {total}", f"(por acaso, {total * por_acaso(b):.1f})")
```

A coluna do acaso é o que dá sentido à outra. Ela estima quantas mudanças seriam seguidas por outra em até cinco dias, se as duas não tivessem relação. De notas para boletim, seis de seis contra uma esperada: a influência tem direção. No caminho inverso, zero.

De notas para bolsas há uma só, perto do acaso, como se espera de quem tem uma camada. De turmas para notas, três de três: a relação existe, e o mapa diz que ela é combinada antes.

Duas cautelas. **Depois não quer dizer por causa.** Um prazo comum, como o começo do ano letivo, move todo mundo. E o silêncio engana: quem já desistiu de acompanhar o fornecedor também não muda. Use a tabela para escolher *que seta discutir primeiro*, e não para corrigir o mapa sem conversar.

## Dividir um pedaço ou copiar: a conta do núcleo compartilhado
O núcleo compartilhado parece econômico, porque evita escrever duas vezes. Evans o trata como uma intimidade cara: o pedaço deve ser pequeno, e ninguém o altera sem consultar o outro time [@evans2015, p. 31].

Dá para ver o preço. Suponha $T$ times, $m$ mudanças por ano no pedaço comum, $w$ horas para fazer uma mudança e $c$ horas que *cada um dos outros times* gasta para avaliar e testar. Dividido, o pedaço custa $m\,(w + (T-1)\,c)$. Copiado em cada time, e com todas as cópias acompanhando todas as mudanças, custa $m\,T\,w$. A diferença é

$$ m\,T\,w - m\,(w + (T-1)\,c) = m\,(T-1)(w - c) $$

O número de times some da decisão: **dividir compensa quando avaliar a mudança alheia custa menos do que fazê-la de novo.** Um cálculo de imposto é difícil de fazer e rápido de testar, e merece ser comum. Uma lista de situações com cinco palavras se escreve em minutos e rende uma reunião por alteração.

A conta supõe que as cópias precisem ficar iguais. Se elas *podem* divergir, copiar fica ainda melhor, e é provável que fossem dois conceitos. Essa pergunta é de [aula:abstracao].

## Ler um mapa em voz alta
Um mapa pronto se testa com frases. Para cada seta, complete:

1. "Quando ___ muda, ___ precisa ___."
2. "Quem está abaixo fica sabendo por ___, com ___ dias de antecedência."
3. "Se quem está abaixo pedir uma mudança, ___ decide, e a resposta costuma levar ___."
4. "Combinamos isso em ___."

A terceira separa *cliente* de *conformista* melhor do que qualquer definição. Se ninguém sabe completar, a relação é de conformista, com esperança. Evans descreve essa armadilha: quem está acima promete por boa vontade, quem está abaixo planeja contando com a promessa, e o atraso dura até aprender a viver com o que há [@evans2015, p. 33].

A quarta costuma ficar em branco. Um teste automático que roda do lado de quem está acima, escrito com quem está abaixo, preenche a lacuna: o fornecedor muda sem medo, e a quebra aparece antes de sair de casa [@evans2015, p. 32]. É o assunto de [aula:contrato].

## Um mapa para validar, e não para aplaudir
Célia é a referência técnica dos quatro times da escola. Ela junta as conversas, desenha o mapa com nove setas e manda no grupo: "o que acharam?". Em uma hora chegam onze respostas. "Ficou ótimo!" "Muito bom, parabéns." Ninguém corrige nada.

O elogio é sincero, e não conferiu coisa nenhuma. A pergunta pedia uma opinião sobre o desenho. Além disso, discordar em público de quem revisa o seu código custa um pouco, e concordar é de graça.

Na prática da autora, o mapa circula **em linhas**, e cada linha vem com uma marca: *confirmada*, se alguém dos dois lados disse; *suposta*, se foi deduzida. Cada pessoa recebe só as setas que tocam o seu trabalho e responde "certo" ou "muda para".

| seta | marca | quem responde | certo, ou muda para |
|---|---|---|---|
| notas → boletim, conformista | confirmada | Duda | certo |
| notas → bolsas, com camada | confirmada | Otto | certo |
| turmas → notas, cliente e fornecedor | confirmada | Nair | certo |
| boletim → bolsas, aviso de recuperação | suposta | Otto | muda: acabou no ano passado |
| notas → bolsas, frequência do mês | suposta | Otto | muda: não vem de notas |
| turmas → boletim, nome da turma | suposta | Duda | não sei |

No alto, uma frase: "o comentário que mais ajuda é o que derruba uma linha **suposta**". E uma data: "respondam até sexta. Linha sem resposta continua suposta. Silêncio não confirma". Vieram quatro correções. O mapa melhorou mais com elas do que com os onze elogios.

### Por que "o que acharam?" não funciona
Quem faz questionários conhece o problema: perguntas do tipo "concorda ou discorda?" puxam para o concordo. Scott Clifford e Andrew Engelhardt mostram que essa inclinação infla as respostas positivas e pode até inverter o sentido de relações entre medidas [@clifford2026]. Lemos o resumo. O estudo trata de atitudes políticas, e a passagem para um mapa de sistemas é nossa.

A pesquisa com entrevistas tem um costume parecido com o de Célia, o de devolver o resultado a quem foi ouvido. Linda Birt e colegas mandaram um resumo a 50 pessoas, com uma carta que dizia, em outras palavras, que aquilo ainda podia mudar. Voltaram 28, ou 56%. A maioria concordou, e poucas apontaram frases que não eram o caso delas [@birt2016, p. 16-17 do manuscrito]. Duas lições cabem no mapa. Diga que dá tempo de mudar. E conte quem **não** respondeu, porque o silêncio de uma parte do grupo também é um resultado.

### O mapa de assuntos não é o mapa de sistemas
A linha da frequência revelou uma confusão. "Frequência" tem dois sentidos na escola. Para `turmas`, é a chamada do dia: veio ou não veio. Para `bolsas`, é a porcentagem do mês que mantém o benefício. As duas moram no mesmo sistema, o Diário. Célia tinha desenhado uma caixa só, com o nome dele.

Ela tinha três saídas. Escolher um sentido para todo mundo. Desenhar por sistema, uma caixa por programa. Ou desenhar por **assunto** e aceitar que um sistema sirva a dois. Ficou com a terceira e fez uma segunda folha, pequena, que diz em que sistema mora cada assunto. O sistema será trocado um dia, e o assunto continua. O que se perde é a frase cômoda "um sistema, um dono". Como separar os dois sentidos sem briga é o tema de [aula:linguagem].

### Quando a correção expõe alguém
Otto tinha escrito "não vem de notas" e parado aí. Célia foi falar com ele, sem o grupo. A porcentagem chegava por uma planilha, que ele baixava toda sexta e guardava no próprio computador. Ele fazia isso havia dois anos. "Se você puser isso no mapa, vão dizer que o errado sou eu."

A preocupação era razoável. A planilha tem nomes de alunos, e a escola tem regra para isso. E sem a planilha, alguém perderia a bolsa por engano. Otto tapou um buraco que ninguém tinha visto.

| o que desenhar | a favor | contra |
|---|---|---|
| deixar de fora | Otto fica tranquilo | o mapa mente na seta mais frágil |
| "planilha do Otto" | exato | vira o nome de um culpado |
| "arquivo semanal, sem dono combinado; risco: dados de alunos" | diz o fato e o que falta | alguém vai perguntar quem baixa, e Otto terá de responder |

Célia propôs a terceira e perguntou se ele queria apresentar a linha. Ele quis: "eu mostro, e peço uma saída direta do Diário". Ela contou antes à coordenação, com Otto junto, porque dado de aluno em um computador pessoal não espera a reunião de sexta. O preço ficou com Otto, que respondeu a duas perguntas incômodas. O trabalho manual acabou em um mês.

**Trocar um pedaço do trabalho de quem ainda está no time começa assim:** pela falta que a pessoa cobria, e só depois pela regra que ela contornou.

::: exercicio Reescreva o pedido
Uma colega mandou o mapa dos sistemas de uma clínica com a mensagem: "segue o mapa, fiquem à vontade para comentar". Reescreva o pedido em até cinco frases, para que as pessoas corrijam em vez de elogiar.
:::
::: solucao
Uma versão: "Este mapa tem 12 setas, e 5 são suposições minhas, marcadas com S. Cada pessoa recebeu só as que tocam o seu trabalho. Para cada uma, responda *certo*, *muda para...* ou *não sei*, até quinta. O que mais me ajuda é derrubar uma linha com S. Quem não puder responder me avise, porque silêncio eu não vou contar como certo".

**Correção, de 0 a 5.** Pede resposta por linha (1). Mostra o que é suposto (1). Aceita "não sei" (1). Tem data e diz o que o silêncio significa (1). Convida a derrubar, sem se desculpar pelo mapa (1).
:::

**Um degrau acima.** Quem é principal guarda as correções ao lado do mapa: elas mostram onde o conhecimento da casa mora em uma pessoa só. Uma diretora olha a linha de Otto e vê um benefício que dependia de uma sexta-feira e de um computador. A pergunta dela é quantas outras linhas do mapa são assim.

# quebre
## O rio que sobe: quando o consumidor prende o fornecedor
A definição diz que o de baixo não afeta o de cima de modo relevante. A pesquisa mostra uma exceção frequente.

Alexander Lercher e colegas entrevistaram 17 profissionais de 11 empresas sobre como mudam suas APIs. Doze contaram a dificuldade de convencer consumidores a migrar para a versão nova: falta gente, ou ninguém quer mexer no que funciona [@lercher2024, p. 11]. Treze mantêm várias versões no ar ao mesmo tempo [@lercher2024, p. 8]. O fornecedor não consegue desligar a antiga, e o desenho da API piora. As autorias chamam isso de *aprisionamento pelo consumidor*, porque são os consumidores que obrigam o fornecedor a sustentar versões velhas [@lercher2024, p. 15].

No mapa, a seta aponta para baixo. No plano de trabalho, metade do esforço sobe.

O tamanho do problema cresce de um jeito que dá para calcular.

::: teorema Espera até o último consumidor
Se cada um de $n$ consumidores migra de forma independente, com tempo exponencial de média $\mu$, o tempo médio até *todos* migrarem é $\mu\,(1 + \tfrac{1}{2} + \cdots + \tfrac{1}{n})$.
:::

::: demonstracao
A distribuição exponencial não tem memória: quem ainda não migrou se comporta como se começasse agora. Com $k$ consumidores restantes, o próximo a migrar demora em média $\mu/k$, porque o menor de $k$ tempos exponenciais independentes de taxa $1/\mu$ é exponencial de taxa $k/\mu$. Depois dele restam $k-1$, e o raciocínio recomeça. Somando de $k=n$ até $k=1$, dá $\mu\sum_{k=1}^{n} 1/k$.
:::

```python rodar
from math import exp


def espera_media(consumidores, meses_de_cada=3):
    return meses_de_cada * sum(1 / k for k in range(1, consumidores + 1))


def todos_ate(prazo, consumidores, meses_de_cada=3):
    return (1 - exp(-prazo / meses_de_cada)) ** consumidores


print("consumidores  até o último  todos em 6 meses")
for n in (1, 5, 20, 100):
    print(f"{n:12}  {espera_media(n):6.1f} meses  {100 * todos_ate(6, n):15.1f}%")
```

```svg alt="Barras: com 1 consumidor, 3 meses; com 5, 6,8; com 20, 10,8; com 100, 15,6. Uma linha tracejada marca os 3 meses que cada um leva em média" legenda="A linha amarela é o tempo médio de um consumidor. A distância entre ela e o fim da barra é o que o fornecedor espera a mais por ter muitos."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6">consumidores e meses até o último migrar</text><text x="52" y="67" font-size="16" fill="#e6edf3" text-anchor="end">1</text><rect x="62" y="46" width="51.0" height="30" fill="#6aaeff"/><text x="121.0" y="67" font-size="16" fill="#e6edf3">3,0</text><text x="52" y="107" font-size="16" fill="#e6edf3" text-anchor="end">5</text><rect x="62" y="86" width="115.6" height="30" fill="#6aaeff"/><text x="185.6" y="107" font-size="16" fill="#e6edf3">6,8</text><text x="52" y="147" font-size="16" fill="#e6edf3" text-anchor="end">20</text><rect x="62" y="126" width="183.6" height="30" fill="#6aaeff"/><text x="253.6" y="147" font-size="16" fill="#e6edf3">10,8</text><text x="52" y="187" font-size="16" fill="#e6edf3" text-anchor="end">100</text><rect x="62" y="166" width="265.2" height="30" fill="#6aaeff"/><text x="335.2" y="187" font-size="16" fill="#e6edf3">15,6</text><path d="M113 40V208" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="113" y="228" font-size="15" fill="#facc15" text-anchor="middle">média de cada um: 3</text></svg>
```

Cada consumidor leva três meses em média, um número inventado. Com 20 deles, o fornecedor espera quase onze meses, e a chance de todos saírem em seis é de 5,5%. A média de cada um não mudou. **Quem manda no prazo é o último.** O modelo é otimista: supõe que todos vão migrar um dia, e no estudo havia quem não pretendesse.

## Quatro prazos, quatro divisões da conta
Daniel Lübke e colegas descrevem estratégias de quem oferece uma API [@lubke2019, p. 2, 4]. Vistas pelo mapa, cada uma reparte o custo de outro modo (a leitura das duas últimas colunas é da aula):

| Estratégia | Quem paga mais | Relação que ela cria na prática |
|---|---|---|
| nunca desligar uma versão publicada | quem está acima | o consumidor manda |
| garantir por prazo fixo | os dois, com data | cliente e fornecedor, mesmo sem reunião |
| manter duas versões no ar | os dois, em rodízio | serviço aberto com aviso |
| desligar o quanto antes | quem está abaixo | conformista |

A última existe. Seis das 17 pessoas entrevistadas por Lercher relataram problemas com serviços de governos, com mudanças em cima da hora e pouco contato. As autorias explicam: o serviço é oferecido como cortesia, sem contrato por trás. E notam a ironia: quem age assim escapa de quase todos os outros problemas da lista [@lercher2024, p. 13-14].

## Quem paga é uma escolha de cultura
Christopher Bogart e colegas compararam três comunidades de software aberto, com 28 entrevistas. O problema técnico é o mesmo, e a conta cai em lugares diferentes [@bogart2016, p. 6-7]:

- no **Eclipse**, o valor é a estabilidade, e quem muda aceita custos altos para não quebrar ninguém;
- no **R/CRAN**, o valor é a instalação consistente, e quem muda deve procurar os afetados, que têm poucas semanas para reagir;
- no **Node.js/npm**, o valor é a velocidade de quem publica, e a quebra é aceita quando o número da versão avisa.

Nenhuma é a certa. O estudo explica por que copiar a prática de outra empresa falha: ela veio com um valor que não foi copiado junto. Antes de escolher a relação, responda *o que se espera de quem está acima, aqui?*

## Poder, que o mapa não desenha
Dois projetos podem ter a mesma seta e o mesmo nome, e ser tratados de forma diferente. Iris Figalist e colegas estudaram dois ecossistemas de software industrial, com sete entrevistas e duas pessoas especialistas. Parceiros sentiam que a empresa central preferia os "importantes". A empresa central respondia que não consegue dar a mesma atenção a todos, e que os parceiros fazem pressão [@figalist2019, p. 192, 201].

"Cliente" no mapa quer dizer que as necessidades de baixo *entram* no plano de cima. Não quer dizer que todas entram. Se há dez clientes, anote como a fila é decidida. Uma relação de cliente sem critério de prioridade funciona como conformista para nove deles.

## O mapa ajuda mesmo? O que os dados não mostram
Aqui é preciso separar três afirmações.

**Que laços entre pessoas acompanham as dependências técnicas.** Há apoio em empresas. A revisão de Lyra Colfer e Carliss Baldwin, com 142 estudos, encontra o padrão com frequência em empresas e setores, e não em projetos abertos de colaboração [@colfer2016].

**Que alinhar as duas coisas melhora a qualidade.** Aqui o terreno balança. Wolfgang Mauerer e colegas analisaram 25 projetos abertos grandes e não acharam relação entre o alinhamento e a quantidade de defeitos ou de retrabalho no código, no mesmo período ou com atraso [@mauerer2021, p. 1, 17]. Eles releem um estudo influente, de Marcelo Cataldo e colegas, que havia achado efeito sobre o tempo de resolver pedidos: o coeficiente do alinhamento ali é de $-0{,}05$, contra $-0{,}4$ da prioridade do pedido. Concluem que a divergência é mais de interpretação do que de dado [@mauerer2021, p. 21]. O estudo cobre só projetos abertos, e a coordenação em empresas pode ser diferente.

**Que desenhar um mapa de contextos melhora alguma coisa.** Não encontramos medição disso nesta busca. A revisão de Özkan e colegas diz que as relações de cima para baixo foram citadas em poucos estudos e nunca analisadas a fundo [@ozkan2025, p. 31]. O argumento a favor do mapa continua sendo de bom senso e de relato: custa uma tarde, e revela a relação que ninguém tinha combinado.

::: limite O mapa envelhece
Rebecca Grinter acompanhou três organizações na tese de doutorado, em 1996, e chegou a uma frase que serve de vacina: decompor implica *recompor*. Dividir o sistema uma vez não encerra a coordenação; as dependências mudam conforme ele evolui, e juntar as partes é trabalho contínuo [@grinter1996, p. 122-123]. Um mapa sem data e sem dono vira enfeite. Ponha os dois no canto.
:::

# agora
::: exercicio Dê nome ao que existe
Para cada caso, diga quem está acima, a relação e o papel de cada lado. (a) O aplicativo de um ônibus municipal lê os horários de um arquivo que a prefeitura publica, com formato documentado, igual para todos; o aplicativo usa os mesmos nomes de campo. (b) Dois times lançam juntos uma tela que não funciona sem o serviço do outro, e o serviço só existe para essa tela. (c) O time de estoque aceita pedidos do time de vendas na reunião quinzenal, e um teste de vendas roda na esteira de estoque.
:::
::: solucao
(a) A prefeitura está acima. De um lado, serviço aberto e linguagem publicada. Do outro, conformista.

(b) Parceria. Os dois falham ou acertam juntos, ainda que a chamada tenha um sentido só. É o caso que Evans descreve: o sistema de que se depende tem pouco valor sem o outro.

(c) Estoque está acima, com cliente e fornecedor. O teste na esteira de quem está acima é a parte que transforma a boa vontade em combinado.
:::

::: exercicio Ache o corte
Fornecedor aponta para A (custo 5) e para B (custo 4). A aponta para C (custo 2) e para B (custo 1). B aponta para C (custo 6). Todos são conformistas. Qual é o conjunto de camadas mais barato que protege C? Prove que não há outro mais barato.
:::
::: solucao
Candidatos: fechar as entradas de C custa $2 + 6 = 8$. Fechar as saídas do fornecedor custa $5 + 4 = 9$. Fechar `A > C`, `A > B` e `fornecedor > B` custa $2 + 1 + 4 = 7$. Depois disso, a mudança chega a A e para ali.

Prova: passe 2 por fornecedor, A, C; 1 por fornecedor, A, B, C; e 4 por fornecedor, B, C. Os limites são respeitados: `fornecedor > A` leva 3 de 5, `fornecedor > B` leva 4 de 4, `B > C` leva 5 de 6. São 7 unidades. Todo corte tem de fechar essa passagem, logo custa pelo menos 7. O nosso custa 7.
:::

::: exercicio Vale a camada?
Você usa o modelo de um fornecedor em 6 lugares, 2 horas de ajuste em cada um. Ele muda 3 vezes por ano. A camada custa 60 horas para construir, deve durar 4 anos, pede 5 horas por ano de cuidado e 2 horas por mudança. Compensa? E se durar 2 anos?
:::
::: solucao
Conformar-se: $3 \cdot 6 \cdot 2 = 36$ horas por ano. Camada em 4 anos: $60/4 + 5 + 3 \cdot 2 = 26$. Compensa, com 10 horas de folga.

Em 2 anos: $60/2 + 5 + 6 = 41$. Não compensa em horas. A decisão depende de quanto tempo a relação vai durar, uma pergunta para quem negocia o contrato, e não para quem programa. Se um erro silencioso pode ferir alguém, some esse risco antes de decidir pela conta.
:::

::: exercicio Um prazo para desligar
Uma API tem 12 consumidores. Cada um migra com tempo exponencial de média 2 meses. Que prazo dá 90% de chance de todos terem saído? Compare com o tempo médio até o último.
:::
::: solucao
Queremos $(1 - e^{-T/2})^{12} = 0{,}9$. Então $1 - e^{-T/2} = 0{,}9^{1/12} \approx 0{,}99126$ e $T = -2\ln(0{,}00874) \approx 9{,}5$ meses.

A média até o último é $2 \cdot (1 + \tfrac12 + \cdots + \tfrac1{12}) \approx 6{,}2$ meses. Anunciar a média como prazo deixaria alguém de fora em quatro de cada dez vezes: $(1 - e^{-3{,}1})^{12} \approx 0{,}58$, isto é, 42% de falha. Prazo se escolhe pela cauda, como em [aula:cauda].
:::

::: exercicio Nível de qualificação
Uma empresa quer medir a "saúde" de um mapa pelo número de contextos que mudam o modelo quando um contexto sorteado muda. (a) Mostre que trocar uma relação conformista por uma camada nunca aumenta essa medida. (b) Dê um mapa em que essa troca não a diminui. (c) Explique por que minimizar a medida leva a uma recomendação ruim, e proponha um conserto.
:::
::: solucao
(a) A medida, para uma origem fixa, conta os contextos alcançáveis por caminhos feitos só de setas conformistas. Trocar uma seta por camada retira essa seta do grafo de propagação e não acrescenta nenhuma. Todo caminho que resta já existia, logo o conjunto alcançável só pode encolher ou ficar igual. Vale para cada origem, e portanto para a média entre elas.

Há um detalhe: isso supõe que a seta trocada não era a única causa do problema *medido*. A quantidade de contextos que mudam a *tradução* pode aumentar.

(b) A aponta para B e para C; B aponta para C; todas conformistas. Troque `A > C` por camada. A partir de A, C continua alcançável por B. A partir de B, nada mudou. A medida fica igual, e alguém pagou por uma tradução inútil.

(c) O mínimo é zero, com camada em toda seta: é o mapa mais caro de todos. A medida ignora o custo da tradução. Conserto: minimize a soma do custo anual das camadas com o custo esperado das mudanças que se propagam, cada origem com a sua frequência. Um segundo conserto, mais modesto: fixe a verba para camadas e pergunte qual conjunto protege mais, dentro dela.
:::

## Um roteiro de pesquisa que cabe em seis semanas
**Pergunta.** As duas pontas de uma seta dão o mesmo nome à relação?

**Método.** Escolha dez pares de times com dependência conhecida. Entregue às duas pontas, separadas, a lista de relações com uma frase de exemplo cada uma, e peça três coisas: o nome, quem decide quando há pedido de mudança, e a última vez que uma mudança chegou sem aviso. Calcule a concordância. Compare os pares que discordam com os que concordam no número de quebras registradas nos últimos doze meses.

**Ameaças à validade.** Dez pares não sustentam estatística: trate como estudo de casos. Quem lembra de uma quebra recente tende a dar um nome pior à relação, então peça o nome antes de falar de quebras. E o time de cima pode responder como gostaria que fosse.

# lembrar
::: debate Colaborar mais ou depender menos?
Quando uma relação dói, há dois conselhos opostos, e os dois têm evidência.

**Aproxime os times.** Quatorze das 17 pessoas ouvidas por Lercher colaboram de perto com quem consome a API, com prévia, conversa e teste conjunto [@lercher2024, p. 9]. No levantamento da Microsoft, 88% acham que o contato pessoal com o time de que dependem ajuda [@begel2009, p. 7].

**Afaste os sistemas.** O mesmo estudo de Lercher dá nome ao excesso: *acoplamento organizacional apertado*. A colaboração estreita desloca o esforço para reuniões e cria conhecimento que mora na cabeça de poucas pessoas [@lercher2024, p. 14-15].

A saída não é o meio do caminho para tudo. Colaborar custa por *mudança*; separar custa uma vez e por ano. Com poucas mudanças e poucos consumidores, conversar é mais barato. Quando os dois números crescem, a linguagem publicada, com prazo e teste, substitui a conversa. É a mesma forma da conta da camada, agora em horas de reunião.
:::

::: aberto Como avisar quem depende de você?
No estudo de Lercher, as 17 pessoas relataram canais informais, e 7 não sabiam ao certo quem eram seus consumidores [@lercher2024, p. 10, 12]. As autorias propõem dois caminhos de pesquisa: automatizar a análise do efeito de uma mudança e achar um modo de comunicação que funcione entre times [@lercher2024, p. 15].

**Como investigar.** Pergunta: um aviso gerado para cada consumidor, só com os campos que ele usa, faz migrar mais cedo do que um aviso geral? Dado: registros de chamadas, que mostram quem usa o quê. Método: sortear consumidores entre os dois tipos de aviso na próxima mudança e comparar o tempo até migrar. Ameaça: poucos consumidores por API; seria preciso juntar várias. Outra: quem recebe o aviso feito sob medida pode contar aos demais.
:::

::: aberto As pessoas reconhecem as relações do mapa?
A revisão de Özkan e colegas pede mais pesquisa sobre os padrões estratégicos, entre eles as relações de cima para baixo [@ozkan2025, p. 47]. Kapferer e Zimmermann dizem que não há consenso sobre como se combinam [@kapferer2020, p. 302]. Se nem as pessoas da área concordam, um mapa pode dar uma falsa sensação de precisão.

**O que mudaria a conclusão desta aula.** Um estudo em que times diferentes, diante dos mesmos casos, escolhessem nomes quase ao acaso. Nesse caso, valeria trocar os nomes pelas quatro frases da parte "Linha a linha", que perguntam por fatos. O roteiro de pesquisa acima é um primeiro passo.
:::
