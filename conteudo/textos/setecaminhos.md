# ideia
## A lista começou perguntando como ir, e não se havia motivo para ir
A primeira passada trouxe os sete caminhos como se fossem um catálogo neutro. Eles têm data de nascimento, autores e um ponto de vista. Vale conhecer os três antes de etiquetar qualquer coisa.

Em 16 de maio de 2011, a Gartner divulgou um comunicado com cinco opções para quem quer **levar** aplicações à nuvem: rehost, refactor, revise, rebuild e replace [@gartner2011]. Leia a pergunta de partida. O comunicado imagina um diretor que ordena "ponham algumas aplicações na nuvem" e uma equipe que precisa escolher o jeito. Por isso, nenhuma das cinco é desligar, e nenhuma é ficar. A mesma nota traz um alerta que as cópias posteriores perderam: nenhuma alternativa é bala de prata, e a decisão não pode ser tomada isolada da gestão da carteira [@gartner2011].

Em 1º de novembro de 2016, a AWS publicou a versão dela, com seis. O texto diz que parte da lista da Gartner. Entram **retire** e **retain**. No fim de 2017 veio a sétima, **relocate**, e a própria AWS conta por quê: foi o lançamento de um serviço de nuvem feito com a VMware [@orban2016; @allen2021]. Um dos sete caminhos, portanto, entrou na lista porque um produto passou a existir.

```svg alt="Linha do tempo: 1995 pergunta se vale a pena reformar; 1998 inclui a organização; 2011 traz cinco R; 2016, seis; 2017, sete" legenda="De cima para baixo. As duas primeiras linhas perguntavam se havia motivo para mexer. A partir da terceira, a pergunta virou como ir para a nuvem."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><path d="M78 24V330" stroke="#94a3b8" stroke-width="3"/><circle cx="78" cy="36" r="9" fill="#a9b7c6"/><text x="60" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">1995</text><text x="100" y="38" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">vale a pena reformar?</text><text x="100" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">reformar, refazer ou ficar</text><circle cx="78" cy="102" r="9" fill="#a9b7c6"/><text x="60" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">1998</text><text x="100" y="104" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">e a organização?</text><text x="100" y="124" font-size="15" text-anchor="start" fill="#a9b7c6">técnica, negócio e gente</text><circle cx="78" cy="168" r="9" fill="#6aaeff"/><text x="60" y="173" font-size="15" text-anchor="end" fill="#a9b7c6">2011</text><text x="100" y="170" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">cinco R, da Gartner</text><text x="100" y="190" font-size="15" text-anchor="start" fill="#a9b7c6">só jeitos de ir</text><circle cx="78" cy="234" r="9" fill="#34d399"/><text x="60" y="239" font-size="15" text-anchor="end" fill="#a9b7c6">2016</text><text x="100" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">seis R, da AWS</text><text x="100" y="256" font-size="15" text-anchor="start" fill="#a9b7c6">entram desligar e ficar</text><circle cx="78" cy="300" r="9" fill="#facc15"/><text x="60" y="305" font-size="15" text-anchor="end" fill="#a9b7c6">2017</text><text x="100" y="302" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">sete R</text><text x="100" y="322" font-size="15" text-anchor="start" fill="#a9b7c6">entra um produto novo</text></svg>
```

::: limite Confira a genealogia na fonte
Uma página da IBM de 2025 conta outra história: a AWS teria acrescentado retire em 2016 e retain em 2017 [@ibm7r2025]. O artigo de 2016 da AWS desmente a segunda parte, porque já lista os dois. A data da lista da Gartner também varia. O comunicado que lemos é de 2011, e a IBM fala em 2010, talvez pela data de um relatório pago que não abrimos.
:::

## Antes dos R, a pergunta era outra
Quinze anos antes da nuvem, a engenharia de software já tinha métodos para o sistema antigo. Eles começavam de um ponto diferente.

- Harry Sneed, em 1995, perguntava como saber se reformar compensa, em comparação com desenvolver de novo **ou deixar como está**, e propunha quantificar custos e benefícios [@sneed1995].
- Jane Ransom, Ian Sommerville e Ian Warren, em 1998, avaliavam o sistema por três lados: técnico, de negócio e **organizacional**. O método podia ser aplicado por alto e aprofundado onde a dúvida custasse caro [@ransom1998].
- Andrea De Lucia e colegas, em 2001, juntaram valor, risco e estimativa de custo em um roteiro de decisão, testado em uma grande empresa de software [@delucia2001].

Compare com a lista de sete. O eixo organizacional sumiu. O caminho "não faça nada" virou, no texto de 2016, um "revisite" ou "não faça nada (por enquanto)", com a previsão de que as razões para ficar diminuiriam conforme a nuvem crescesse [@orban2016]. A lista ficou mais fácil de lembrar e menos curiosa.

A pesquisa recente voltou a reclamar disso. Wesley Assunção e colegas, em artigo apresentado em Porto de Galinhas em 2024, observam que a abundância de estratégias pode desorientar quem precisa escolher. Entre os dez desafios que listam está justamente decidir entre substituir, manter, evoluir, reformar e migrar [@assuncao2024, p. 2, 3].

::: definicao Classificar aplicações, nesta aula
Uma **classificação** dá a cada aplicação um caminho, e guarda junto quatro coisas: o **fato** que decidiu, a **pessoa** que responde por ele, a **data** em que a decisão vence e o que a faria **mudar**. Sem as quatro, há uma etiqueta e não há decisão.
:::

## Quatro letras fazem outra pergunta: TIME
Enquanto a lista de R ganhava fama, outra sigla da mesma Gartner circulava na gestão de carteiras. O modelo **TIME** dá quatro destinos: tolerar, investir, migrar e eliminar. Uma monografia da USP, de Márcio Quelhas Alves, reúne esse modelo e vários parentes, e mostra que os autores não combinam nem os nomes nem a quantidade de destinos [@quelhas2016, p. 52-54].

As duas siglas parecem concorrentes e respondem a perguntas em alturas diferentes.

| | TIME | Os R |
|---|---|---|
| Pergunta | Quanto do nosso futuro cabe nesta aplicação? | Que obra ela vai sofrer? |
| Quem responde | O negócio, com a tecnologia | A tecnologia, com o negócio |
| Muda quando | A estratégia muda | O prazo, o contrato ou a técnica muda |
| Erro típico | Uma cor no quadrante sem fato por trás | Uma obra escolhida sem saber se vale a pena |

A ordem saudável é a de cima antes da de baixo. "Investir" pode levar a refazer. "Tolerar" combina com manter ou mover igual, e **não** com refazer. Quando a equipe chega com o R pronto e ninguém fez a primeira pergunta, a obra decide a estratégia.

A mesma monografia registra a crítica: há quem ache essas matrizes simplistas demais [@quelhas2016, p. 51]. São mesmo. Servem para começar a conversa, e não para encerrá-la.

## O que fica com as aulas vizinhas
O fim de um sistema, com arquivo, prazo legal e portões, é de [aula:racional]. A teoria dos pesos, com suas provas, está em [aula:tradeoff], e o mapa de todos os pesos para uma escolha só, em [aula:matrizestilo]. O caso do computador central, que calcula dinheiro há décadas, está em [aula:mainframe]. A ordem em que as aplicações saem é assunto de [aula:primeirajornada] e [aula:ondas]. O preço de poder voltar está em [aula:reversivel].

Esta aula fica com a etiqueta: de onde ela vem, o que cada fornecedor quer dizer com ela, quanto ela depende da ordem das perguntas e quando a melhor é "fica" ou "desliga".

# imagine
## A etiqueta obriga a abrir a caixa, e não diz quem a escreveu
**Onde acerta.** O valor da etiqueta está no gesto de olhar dentro uma vez. Uma casa inteira etiquetada "levar" em dez minutos é uma casa que ninguém olhou.

**Onde engana.** Caixas são separadas. Aplicações dividem banco, senha e arquivo da madrugada. Doar a caixa do vizinho sem querer é raro em uma mudança; desligar o banco de outra aplicação junto com a sua é comum.

**O que esconde.** Quem trouxe as etiquetas. Se o caminhão é de uma transportadora, o maço que ela distribui tem vários jeitos de escrever "vai" e poucos de escrever "fica". Isso não a torna desonesta. Torna necessário que a casa tenha a própria caneta.

# preveja
## A mesma palavra, em quatro fornecedores, cai em três lugares
Peça a quatro pessoas que estudaram em materiais diferentes para prever quanto tempo leva um "refactor". As respostas vão de semanas a anos, e todas podem estar certas.

- Na lista da **Gartner** de 2011, refactor é rodar a aplicação na plataforma do provedor, reaproveitando linguagens e componentes que a equipe já usa [@gartner2011].
- Na **AWS**, é refactor ou re-architect, em um item só, descrito como o mais complexo dos caminhos [@awsestrategias2026].
- Na **Microsoft**, muda o código e a arquitetura fica. Mudar a arquitetura tem outro nome, rearchitect [@microsoftcaf2026].
- No **Google**, é modificar para aproveitar a nuvem, e re-architect aparece como parente mais fundo [@googlemigrar2026].

```svg alt="Quadro com cinco graus de mudança e quatro listas. A palavra refactor aparece em ajustar a base na Gartner, em mudar o desenho na AWS e em mexer no código na Microsoft e no Google" legenda="Siga os quadrados amarelos: a mesma palavra em três alturas. Ponto azul: a lista tem outro nome para esse grau. Traço: não tem nome próprio. O encaixe é uma leitura da aula."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="172" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Gartner</text><text x="172" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2011</text><text x="232" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">AWS</text><text x="232" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="300" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Microsoft</text><text x="300" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="368" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Google</text><text x="368" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="12" y="73" font-size="15" text-anchor="start" fill="#e6edf3">Levar igual</text><circle cx="172" cy="68" r="7" fill="#6aaeff"/><circle cx="232" cy="68" r="7" fill="#6aaeff"/><circle cx="300" cy="68" r="7" fill="#6aaeff"/><circle cx="368" cy="68" r="7" fill="#6aaeff"/><text x="12" y="113" font-size="15" text-anchor="start" fill="#e6edf3">Ajustar a base</text><rect x="159" y="95" width="26" height="26" rx="5" fill="#facc15"/><text x="172" y="114" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><circle cx="232" cy="108" r="7" fill="#6aaeff"/><circle cx="300" cy="108" r="7" fill="#6aaeff"/><circle cx="368" cy="108" r="7" fill="#6aaeff"/><text x="12" y="153" font-size="15" text-anchor="start" fill="#e6edf3">Mexer no código</text><circle cx="172" cy="148" r="7" fill="#6aaeff"/><path d="M225 148H239" stroke="#64748b" stroke-width="3"/><rect x="287" y="135" width="26" height="26" rx="5" fill="#facc15"/><text x="300" y="154" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><rect x="355" y="135" width="26" height="26" rx="5" fill="#facc15"/><text x="368" y="154" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><text x="12" y="193" font-size="15" text-anchor="start" fill="#e6edf3">Mudar o desenho</text><path d="M165 188H179" stroke="#64748b" stroke-width="3"/><rect x="219" y="175" width="26" height="26" rx="5" fill="#facc15"/><text x="232" y="194" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><circle cx="300" cy="188" r="7" fill="#6aaeff"/><circle cx="368" cy="188" r="7" fill="#6aaeff"/><text x="12" y="233" font-size="15" text-anchor="start" fill="#e6edf3">Escrever de novo</text><circle cx="172" cy="228" r="7" fill="#6aaeff"/><path d="M225 228H239" stroke="#64748b" stroke-width="3"/><circle cx="300" cy="228" r="7" fill="#6aaeff"/><circle cx="368" cy="228" r="7" fill="#6aaeff"/><text x="200" y="272" font-size="15" text-anchor="middle" fill="#facc15">R: onde cada lista usa a palavra refactor</text></svg>
```

O guia do **governo britânico**, lido na mesma data, tem cinco nomes: retain, retire, re-host, repurchase e re-platform. Não há palavra para mexer no código [@govuklegado2026].

A previsão que sai errada é a do prazo. Duas empresas assinam um contrato para "refatorar vinte aplicações", uma pensa em ajustar código e a outra em redesenhar. O desacordo aparece na primeira fatura. O remédio custa uma tarde: um glossário de uma página, com o que **muda** e o que **não muda** em cada caminho, anexado ao contrato.

## "Cada aplicação cabe em um caminho" falha na primeira que tem banco de dados
Uma aplicação tem telas, programa, banco, integrações e gente. Cada parte pode ir por um caminho. Uma equipe de serviços do Google escreveu isso em 2021, com uma franqueza rara em material de fornecedor. Quase nenhuma aplicação cai inteira em uma das estratégias. O banco troca de plataforma, o programa vai igual, o balanceador é substituído. E os R, segundo o texto, não são bem estratégias: guardam o lugar de tudo o que **ainda não se sabe** sobre a aplicação [@mcwilliam2021].

A frase é útil porque dá outra função à etiqueta. No primeiro dia, "mover com ajustes" quer dizer "achamos que o banco é comum e ninguém conferiu". A etiqueta boa traz a dúvida junto, e o trabalho seguinte é resolver a dúvida, e não executar a etiqueta.

A mesma postagem afirma que as regras e as capacidades da organização pesam mais no caminho final do que o planejamento feito de cima [@mcwilliam2021]. Uma aprovação manual por aplicação, por exemplo, tira a vantagem de mover tudo em série. É opinião de quem faz o serviço, sem dado publicado. Ela combina com o que uma dissertação brasileira ouviu.

## Quem decide pensa em risco e em memória, e não só em técnica
Renato Teixeira, em mestrado na Universidade Tecnológica Federal do Paraná, em 2026, revisou a literatura e entrevistou profissionais de tecnologia de organizações da América Latina. A decisão de modernizar raramente vinha só da tecnologia. Pesavam a organização, a percepção de risco e a experiência acumulada de quem decide [@teixeira2026]. Lemos o resumo, que não diz quantas pessoas foram ouvidas.

Experiência acumulada corta para os dois lados. Um dos bancos estudados em [aula:mainframe] escolheu ficar porque lembrava de um fracasso. A lembrança era verdadeira. Se ainda valia, dez anos depois, com outra equipe e outra ferramenta, ninguém mediu.

## As pessoas concordam sobre o futuro e discordam sobre o presente
A reunião de classificação supõe que todos sabem o que cada aplicação faz. Uma pesquisa-ação em uma empresa multinacional de energia mediu isso. A equipe levantou requisitos para o sistema novo e pediu a várias pessoas que avaliassem a lista. A concordância sobre a clareza dos itens chegou a 0,94, e sobre a correção, a 0,90, em um índice cujo máximo é 1. Quando a pergunta foi se o sistema **antigo** já fazia cada coisa, a concordância caiu para 0,45. Nenhum item teve unanimidade [@karper2026].

É uma empresa e um projeto. O padrão, porém, muda a previsão sobre a reunião. A briga que você espera é sobre o destino. A que vai acontecer é sobre o que a aplicação faz hoje, e aparece disfarçada de briga sobre o destino. Quando duas pessoas defenderem etiquetas diferentes, pergunte primeiro: "o que você acha que ela faz às segundas-feiras?".

## Sucesso publicado não é amostra
Circula um número tentador: em 275 casos, levar igual reduziu o custo em 40%. Ele vem de um artigo de 2025 de pesquisadores de Kharkiv, na Ucrânia, e a origem dos dados está no método. Os casos são relatos de **sucesso** publicados nas páginas da AWS, do Google e da Microsoft. Quando um relato não trazia o custo, o valor foi preenchido por um modelo estatístico [@shutko2025, p. 25, 26].

Olhe os três resultados lado a lado: 40,06% de economia levando igual, 38,12% ajustando e 42% refazendo [@shutko2025, p. 23]. Se o caminho importasse, a economia deveria separá-los. Ela quase não separa. Uma leitura possível é que o número mede **o que uma empresa aceita publicar**, e isso não depende do caminho. É difícil imaginar que um caso em que a conta subiu ganhe página de divulgação.

Um estudo com desenho oposto mostra o que falta ali. Na Ericsson, na Suécia, pesquisadores calcularam quanto custaria pôr um produto em uma nuvem pública **mantendo a arquitetura**. O custo subiria até 50%, em boa parte por causa do banco de dados e das licenças dele [@sundelin2025, p. 2]. É um produto só, escolhido por conveniência, e é uma conta de antes da mudança. Vale por explicar o mecanismo: o que pesa na fatura pode ser a peça que ninguém pensou em mudar.

# rodar
## As mesmas respostas, em outra ordem, dão outro plano
A Rede Caminho Novo fez quatro perguntas em sequência, e o primeiro "sim" decidiu. A sequência parecia só organização. Ela é uma escolha com efeito medido em semanas.

Quatro perguntas podem ser feitas em 24 ordens. O programa abaixo aplica todas às quatro aplicações do caso, sem mudar nenhuma resposta.

```python rodar
from itertools import permutations

# o que cada aplicação responde com "sim", e as semanas do caso
casos = {
    "boletim": {"sem uso", "banco comum"},
    "catracas": {"presa"},
    "folha": {"produto", "banco comum"},
    "matrícula": {"banco comum"},
}
semanas = {"sem uso": 1, "presa": 2, "produto": 8, "banco comum": 10}


def plano(ordem):
    escolha = {}
    for app, sim in casos.items():
        escolha[app] = next(p for p in ordem if p in sim)
    return escolha["boletim"], escolha["folha"]


def contar():
    vezes = {}
    for ordem in permutations(semanas):
        chave = plano(ordem)
        vezes[chave] = vezes.get(chave, 0) + 1
    return vezes


for (boletim, folha), n in sorted(contar().items()):
    total = semanas[boletim] + semanas[folha] + 2 + 10
    print(f"{n} ordens, {total} semanas")
    print(f"   boletim: {boletim}; folha: {folha}")
```

São quatro planos diferentes, de 21 a 32 semanas. A distância entre o melhor e o pior é de 11 semanas, mais do que mover a matrícula inteira, e ninguém mudou um fato.

```svg alt="Quatro barras: 21, 23, 30 e 32 semanas, conforme a posição de duas perguntas. As pontas aparecem em 8 das 24 ordens cada" legenda="As mesmas quatro aplicações e as mesmas respostas. Só a ordem das perguntas mudou. À direita, em quantas das 24 ordens possíveis cada plano aparece."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">uso e produto cedo</text><rect x="14" y="38" width="168" height="22" fill="#34d399"/><text x="190" y="55" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">21 semanas</text><text x="388" y="30" font-size="15" text-anchor="end" fill="#a9b7c6">8 de 24</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">uso cedo, produto tarde</text><rect x="14" y="96" width="184" height="22" fill="#6aaeff"/><text x="206" y="113" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">23 semanas</text><text x="388" y="88" font-size="15" text-anchor="end" fill="#a9b7c6">4 de 24</text><text x="14" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">uso tarde, produto cedo</text><rect x="14" y="154" width="240" height="22" fill="#facc15"/><text x="262" y="171" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">30 semanas</text><text x="388" y="146" font-size="15" text-anchor="end" fill="#a9b7c6">4 de 24</text><text x="14" y="204" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">os dois tarde</text><rect x="14" y="212" width="256" height="22" fill="#fb8b8b"/><text x="278" y="229" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">32 semanas</text><text x="388" y="204" font-size="15" text-anchor="end" fill="#a9b7c6">8 de 24</text></svg>
```

Repare no que **não** mudou. As catracas e a matrícula recebem o mesmo caminho nas 24 ordens. O boletim e a folha é que oscilam. Há uma razão, e ela diz onde gastar a reunião.

::: teorema A ordem só importa para quem responde "sim" mais de uma vez
Em uma lista de perguntas em que o primeiro "sim" decide, uma aplicação recebe o mesmo caminho em **todas** as ordens se, e só se, responde "sim" a exatamente uma pergunta, ou a nenhuma.
:::

::: demonstracao
Se há um único "sim", ele é o primeiro em qualquer ordem, e o caminho é sempre o dele. Se não há nenhum, a aplicação volta para uma pessoa em qualquer ordem.

Agora suponha dois "sim", nas perguntas $A$ e $B$, com caminhos diferentes. Ponha $A$ na frente de todas: o caminho é o de $A$. Ponha $B$ na frente: o caminho é o de $B$. As duas ordens dão resultados diferentes, logo a ordem importa. ∎
:::

O uso é direto. Antes da reunião, conte quantos "sim" cada aplicação tem. As de um só não precisam de debate sobre método. As de dois ou mais são as que dependem de quem escreveu a lista, e é nelas que as pessoas devem gastar a hora.

## Perguntar em ordem é pesar, com pesos enormes
Há quem prefira a lista de perguntas porque "não precisa de pesos". Ela tem pesos. São os mais extremos que existem.

::: teorema Toda ordem de perguntas é uma soma com pesos que caem pela metade
Tome $k$ perguntas em ordem. Dê ao caminho da $i$-ésima pergunta a nota $2^{k-i}$ se a resposta for "sim" e $0$ se for "não". O caminho de maior nota é o do primeiro "sim". Além disso, a nota do primeiro "sim" supera a **soma** das notas de todos os que vêm depois.
:::

::: demonstracao
As notas $2^{k-1}, 2^{k-2}, \dots, 1$ são decrescentes, então a maior entre as não nulas é a do primeiro "sim". Se ele está na posição $i$, a soma de todas as seguintes é no máximo $2^{k-i-1} + \dots + 1 = 2^{k-i} - 1$, que é menor que $2^{k-i}$. ∎
:::

A segunda parte é a que surpreende. Em uma lista ordenada, **nada do que vem depois compensa o que veio antes**, nem que tudo aponte na mesma direção. Se "há produto pronto?" vem antes de "a equipe consegue adotar em 40 semanas?", um produto pronto ganha de qualquer dificuldade de adoção. Peter Fishburn reuniu, em 1974, a teoria desse tipo de regra, que chamou de lexicográfica, como a ordem das palavras em um dicionário: a segunda letra só conta quando a primeira empata [@fishburn1974].

Isso é bom ou ruim? Depende do critério. Para "a lei manda guardar", a rigidez é uma virtude, porque nenhuma economia deveria vencer a lei. Para "há produto pronto", é um exagero. A regra prática que sai daí: **em ordem, só o que é obrigação; em balança, o que é preferência.**

## Quando os pesos decidem, e quando não decidem nada
Suponha que a rede troque a lista por notas, em três critérios: cabe no prazo, melhora o sistema, é seguro. As notas são inventadas. O programa testa 171 combinações de pesos para três aplicações e conta quem vence.

```python rodar
# notas de 0 a 10, inventadas, na ordem: prazo, ganho, segurança
apps = {
    "matrícula": {
        "mover": (9, 3, 8),
        "ajustar": (7, 6, 7),
        "refazer": (2, 10, 3),
    },
    "biblioteca": {"manter": (10, 2, 9), "produto": (7, 7, 6)},
    "merenda": {
        "mover": (9, 4, 8),
        "ajustar": (7, 4, 7),
        "refazer": (2, 5, 3),
    },
}


def vitorias(opcoes):
    n = dict.fromkeys(opcoes, 0)
    for a in range(1, 20):
        for b in range(1, 20 - a):
            peso = (a, b, 20 - a - b)
            soma = {nome: sum(p * x for p, x in zip(peso, notas)) for nome, notas in opcoes.items()}
            n[max(soma, key=soma.get)] += 1
    total = sum(n.values())
    return {nome: f"{100 * v / total:.0f}%" for nome, v in n.items()}


for app, opcoes in apps.items():
    print(app, vitorias(opcoes))
```

Leia de baixo para cima. Na **merenda**, mover vence em 99% das combinações. Discutir pesos ali é teatro. Na **biblioteca**, ficar ou trocar por produto depende de um limiar: ficar vence enquanto o ganho pesa menos de três oitavos do total. Na **matrícula**, três caminhos têm região própria.

```svg alt="Triângulo de pontos com três regiões: em cima, onde o ganho domina, vence refazer; numa faixa no meio, ajustar; embaixo, mover" legenda="Cada ponto é uma combinação de pesos. Perto de um canto, só aquele critério conta. A matrícula muda de caminho conforme o lugar: a escolha depende do que se valoriza. Notas inventadas."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><circle cx="319.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="312.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="305.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="298.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="291.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="277.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="270.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="263.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="256.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="242.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="235.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="228.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="71.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="61.0" r="5.2" fill="#fb8b8b"/><circle cx="305.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="298.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="291.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="277.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="263.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="256.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="242.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="235.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="228.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="71.5" r="5.2" fill="#fb8b8b"/><circle cx="291.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="277.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="263.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="242.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="235.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="228.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="221.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="277.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="263.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="249.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="228.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="221.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="214.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="207.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="179.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="263.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="249.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="214.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="207.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="200.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="179.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="172.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="249.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="200.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="186.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="179.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="172.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="165.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="235.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="186.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="179.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="172.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="158.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="158.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="151.0" cy="134.5" r="5.2" fill="#34d399"/><circle cx="207.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="151.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="144.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="137.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="179.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="102.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="102.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="95.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="95.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="88.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="81.0" cy="239.5" r="5.2" fill="#6aaeff"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#e6edf3">só o ganho pesa</text><text x="12" y="276" font-size="15" text-anchor="start" fill="#e6edf3">só o prazo</text><text x="388" y="276" font-size="15" text-anchor="end" fill="#e6edf3">só a segurança</text><circle cx="36" cy="302" r="7" fill="#6aaeff"/><text x="49" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">mover 56%</text><circle cx="150" cy="302" r="7" fill="#34d399"/><text x="163" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">ajustar 24%</text><circle cx="270" cy="302" r="7" fill="#fb8b8b"/><text x="283" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">refazer 20%</text></svg>
```

Com pesos iguais, mover e ajustar **empatam** na matrícula, os dois com 20 pontos. A primeira passada escolheu ajustar, pela ordem das perguntas. As notas não desmentem a escolha e também não a sustentam sozinhas. Quem assina deveria escrever: "aqui o método não decide; decidimos ajustar porque o banco é comum e a equipe conhece".

A técnica de varrer os pesos e contar vitórias tem nome e literatura. Risto Lahdelma e Pekka Salminen a desenvolveram para grupos que não conseguem ou não querem declarar pesos: em vez de perguntar "quanto vale", mostram **que valores fariam cada opção ganhar** [@lahdelma2001]. A aula [aula:matrizestilo] desenha o mapa inteiro para uma escolha.

Em uma carteira, o ganho é outro. A varredura separa as aplicações em dois montes: as que não dependem de opinião e as que dependem. O segundo monte é o que merece reunião, investigação e, às vezes, um experimento. O primeiro pode andar.

Falta um aviso sobre as notas. Robyn Dawes mostrou, em 1979, que somar critérios com pesos iguais prevê melhor que a intuição de quem julga caso a caso, em problemas com resultado numérico a conferir [@dawes1979]. O achado anima a usar uma soma sem brigar pelos pesos. Ele não autoriza confiar em notas inventadas na hora: os estudos dele usavam medidas.

## Três sistemas reais do governo brasileiro, com os pesos trocados
É raro uma organização publicar as notas que usou. Breno Costa publicou, em mestrado na Universidade de Brasília. Ele criou um indicador de risco percebido para decidir a ordem de migração e o aplicou a três sistemas de um órgão federal. As equipes deram notas de 1 a 5 em seis tarefas, e a nota maior quer dizer risco menor [@costa2018, p. 33, 34].

| Tarefa | Peso | Sistema A | Sistema B | Sistema C |
|---|---|---|---|---|
| Custo da migração | 3 | 5 | 3 | 4 |
| Dependências | 3 | 4 | 3 | 4 |
| Cenário de migração | 1 | 4 | 4 | 5 |
| Contratar o provedor | 3 | 4 | 5 | 5 |
| Treinamento | 1 | 2 | 3 | 3 |
| Incompatibilidades | 1 | 5 | 5 | 5 |

O resultado publicado põe C na frente, com 4,37, depois A, com 4,11, e B, com 3,87. A dissertação diz com clareza de onde vieram os pesos: do conhecimento tácito e da experiência de quem pesquisou [@costa2018, p. 28, 34]. A pergunta desta aula é natural. **E se fossem outros?**

Refizemos a conta com 1.296 combinações de pesos. O sistema C fica em primeiro em 94% delas. O motivo está na tabela: C empata ou ganha de B em **todas** as linhas, e nenhum peso do mundo inverte isso. A disputa de verdade é entre A e B pelo segundo lugar, e entre A e C quando o custo pesa muito.

A recomendação "comece por C" não dependia dos pesos. Quem brigasse por eles perderia a tarde. A recomendação "B por último" é mais fraca: em cerca de um quinto das combinações, o último é A. O recálculo é da aula, com os números da dissertação.

::: limite Robusto quer dizer robusto aos pesos
As notas são percepções das próprias equipes. Se elas erraram a nota de "dependências", nenhuma varredura de pesos avisa. O teste mede se a conclusão depende do **gosto**. Se depende dos **fatos**, só investigando.
:::

## As etiquetas se amarram: ficar de um lado e ir do outro
Até aqui, cada aplicação recebeu a etiqueta sozinha. Duas aplicações que conversam muito não têm essa liberdade. O exemplo é uma conta de distância, com números inventados.

A tela da matrícula faz 400 consultas seguidas ao banco para abrir a ficha de um aluno. No mesmo prédio, cada ida e volta leva meio milésimo de segundo: 400 × 0,5 ms = 0,2 segundo. Ninguém nota. A classificação manda mover a tela e **manter** o banco no prédio até o ano que vem. Entre os dois lugares, cada ida e volta passa a levar 12 milésimos: 400 × 12 ms = 4,8 segundos. Nenhuma linha do programa mudou, e a tela ficou 24 vezes mais lenta.

As duas etiquetas estavam certas em separado e erradas juntas. Há três saídas: mover as duas, manter as duas, ou reduzir as 400 consultas a poucas, o que já é outra etiqueta para a tela.

O remédio é desenhar as ligações **antes** de etiquetar, e marcar as que são conversadeiras. Cada grupo ligado por traços fortes recebe uma decisão só. O trabalho cai junto: trinta aplicações podem virar doze grupos. A dissertação de Brasília inclui essa mesma preocupação entre os riscos, e fala em avaliar a demora da rede quando a dependência fica para trás [@costa2018, p. 28, 29]. Escolher o melhor **conjunto**, com obrigações entre as peças, é problema da aula [aula:racional].

## Quando a soma não cabe, a conta é por semana extra
Classificar aplicação por aplicação ignora que a equipe é uma só. A Rede Caminho Novo ficou com 19 semanas de folga e uma lista de desejos. Cada melhoria troca o caminho barato por um mais caro. Os ganhos são notas inventadas pela sala.

| Melhoria | Semanas a mais | Ganho | Ganho por semana |
|---|---|---|---|
| Biblioteca: de manter para produto | 5 | 4 | 0,80 |
| Folha: de mover para produto | 4 | 3 | 0,75 |
| Matrícula: de ajustar para refazer | 14 | 9 | 0,64 |
| Agenda: de mover para produto | 10 | 5 | 0,50 |

Quem ordena pelo ganho escolhe a matrícula primeiro. Quem ordena pelo ganho **por semana** começa pela biblioteca e pela folha: gasta 9 semanas, soma 7, e não cabe mais a matrícula, só a agenda, que fecha em 19 semanas com ganho 12. A melhor combinação que cabe em 19 semanas é biblioteca mais matrícula, com ganho 13. Nenhuma das duas regras de bolso garante encontrá-la.

A lição não é decorar o método da mochila. São duas perguntas. **Quanto custa a mais** este caminho em relação ao mais barato que resolve? E **o que deixa de caber** se ele entrar? Uma lista de R sem a coluna "semanas a mais" convida cada área a pedir o melhor caminho para a sua aplicação, e a conta só aparece no fim.

O exemplo gasta a folga inteira, e a primeira passada mostrou o perigo disso. Reserve antes, e só então distribua.

## Quanto vale olhar mais uma vez?
Investigar custa. Classificar por cima também, quando se erra. Dá para decidir com uma conta de uma linha.

Seja $p$ a chance de a etiqueta estar errada, $D$ o prejuízo de descobrir isso tarde e $c$ o custo de investigar agora. Se investigar revela o erro sempre que ele existe, vale a pena quando

$$ c < p\,D $$

Para o boletim de 2009, digamos que a chance de alguém ainda precisar dele seja de 10%, e que religá-lo às pressas custe 6 semanas. O produto é 0,6 semana. Três dias perguntando às secretarias empatam com isso. Uma auditoria de duas semanas, não. Para a folha de pagamento, com 30% de chance de o produto não servir e 20 semanas de prejuízo, o produto é 6 semanas. Uma investigação de duas semanas se paga três vezes.

As chances são palpites, e por isso a conta serve para **comparar**, e não para prever. Ela ensina onde a hora rende. O mesmo cuidado gasto igualmente nas trinta aplicações é desperdício em vinte e escassez em cinco. A investigação que não muda a etiqueta, qualquer que seja o resultado, vale zero, e pode ser cortada sem culpa.

## O governo britânico trocou a nota por um veto
Existe um caso raro em que se vê uma instituição mudar de método, com os dois textos publicados.

**O primeiro método era uma nota.** Cada sistema recebia pontos em sete critérios de chance de problema, de 1 a 6, e seis de impacto, de 1 a 5. Em cada grupo, tirava-se a média entre a nota **média** e a nota **máxima**. Multiplicavam-se os dois resultados. De 16 para cima, o sistema era "vermelho" [@govukmarco2026].

O exemplo oficial, um sistema de pessoal fictício, dá 5,71 de chance e 4,67 de impacto, e o produto é 26,67. Refizemos a conta e ela confere.

Agora teste um caso que o exemplo não mostra. Um sistema vai bem em seis critérios, com nota 1, e em um deles já está no fundo: **não há mais ninguém que o entenda**, nota 6. O impacto é o máximo em um critério e mínimo nos outros.

| | Média | Máxima | Entre as duas |
|---|---|---|---|
| Chance: seis notas 1 e uma nota 6 | 1,71 | 6 | 3,86 |
| Impacto: uma nota 5 e cinco notas 1 | 1,67 | 5 | 3,33 |
| Produto | | | **12,9** |

Fica abaixo de 16. O sistema que ninguém entende não é vermelho. A nota máxima foi posta na fórmula para impedir isso, e a multiplicação desfez metade da proteção.

**O segundo método é um veto.** Em agosto de 2026, o governo publicou uma definição nova. Ela diz que legado é uma **classificação, sem nota**: falhou em qualquer um dos sete critérios, é legado e precisa de conserto. Há três resultados, e o do meio avisa que o sistema vai virar legado em até 12 meses se nada for feito [@govukdefinicao2026]. No caso da tabela, o sistema entra. O guia antigo avisa que está em revisão para se alinhar ao novo [@govukmarco2026].

O veto tem um custo, que o tempo vai mostrar. Quem marca tudo o que falha em alguma coisa pode acabar com uma lista longa demais para priorizar. A nota ordena e esconde; o veto revela e não ordena. Um bom processo usa os dois, na sequência certa: veto para entrar na lista, nota para a fila.

# linhas
## Linha 1: as quatro perguntas do caso, e as três que faltam
A lista da rede vai do mais barato ao mais trabalhoso. É um bom critério de ordem, porque um "sem uso" economiza todo o resto. A comparação com a seção anterior mostra que ela mistura uma obrigação, uma restrição física e duas preferências. Uma lista mais cuidadosa separaria.

| Pergunta | Tipo | Onde fica |
|---|---|---|
| Há lei, contrato ou processo que obrigue a manter? | Obrigação | Primeira, em ordem |
| Alguma parte está presa a um lugar ou aparelho? | Restrição | Segunda, em ordem |
| Alguém usa, e quem perde se acabar? | Fato a levantar | Terceira, com prazo para responder |
| Há produto que sirva **sem** mudar o produto? | Preferência | Na balança |
| A equipe consegue sustentar depois? | Preferência | Na balança |
| O que melhora para quem usa? | Preferência | Na balança |
| O que ainda não sabemos? | Dúvida | Ao lado de toda resposta |

A primeira pergunta teria poupado o susto do censo escolar, que a primeira passada usa como desafio.

## Linha 2: "o primeiro sim decide" precisa de uma porta de saída
A regra evita que cada pessoa defenda o caminho de que gosta. Ela precisa de duas peças para não virar uma máquina de erros.

- **A exceção escrita.** Quem quiser outro caminho escreve em cinco linhas que fato a regra não viu. A Microsoft recomenda desenho parecido: um caminho padrão para a carteira e exceções justificadas pelos responsáveis de cada aplicação [@microsoftcaf2026].
- **O contador de exceções.** Se metade das aplicações pede exceção, a regra é que está errada. Se nenhuma pede em trinta, provavelmente ninguém leu.

## Linha 3: "sem uso" é uma medida com janela, limite e dono
O boletim de 2009 está parado há 900 dias. É um caso claro. Os números que circulam para os outros casos dependem de como se mede.

| Fonte | O que conta como parado | Janela |
|---|---|---|
| AWS, "zumbi" [@awsestrategias2026] | Uso médio de processador e memória **abaixo de 5%** | Não informada nessa frase |
| AWS, "ociosa" [@awsestrategias2026] | Uso médio entre 5% e 20% | 90 dias |
| Koomey e Taylor, "comatoso" [@koomey2017, p. 2] | **Nenhum** sinal de rede, usuário, conexão, memória ou processador | Seis meses |

São réguas diferentes para palavras que soam iguais. Com a mais severa, Jonathan Koomey e Jon Taylor acharam cerca de um quarto dos servidores físicos parados, em empresas que ainda não tinham agido, e perto de 30% das máquinas virtuais em parte da amostra [@koomey2017]. Os dados vieram de uma fornecedora de ferramentas de medição: cinco instalações na primeira rodada e perto do dobro na segunda. A amostra não foi sorteada.

O melhor resultado do relatório é outro. Em um grupo acompanhado por dois anos, os parados caíram de 34% para 8% dos servidores depois que as empresas **viram a lista** [@koomey2017, p. 5]. Medir e mostrar resolveu a maior parte, sem projeto de modernização nenhum. Vale notar o que se perdeu no caminho: uma das cinco instalações do primeiro ano não liberou os dados do segundo.

Um servidor parado também pode ser o do censo, que acorda uma vez por ano. A aula [aula:racional] calcula a chance de uma janela deixar passar um uso anual. Aqui fica a regra curta: **a janela precisa ser maior que o ciclo mais longo do negócio.** Strobl dá o mesmo conselho em sua tese, e acrescenta outro: comece a guardar os registros de uso já, e só pare no dia em que o sistema for desligado [@strobl2019, p. 84].

## Duas listas, e o que só uma delas viu
O boletim tinha um registro claro. O servidor de relatórios da Rede Caminho Novo não tinha: guardava centenas de tabelas, e a mudança precisava saber quais alguém lia. Keila abriu o **código** dos relatórios e seguiu cada um até as tabelas. Achou 52. Em separado, Téo contou as **leituras reais** de oito semanas. Achou 38.

A primeira vontade da sala foi escolher a melhor lista. Sônia pediu para cruzá-las.

| | Está nas leituras | Não está nas leituras |
|---|---|---|
| **Está no código** | 31 | 21 |
| **Não está no código** | 7 | ? |

Cada casa conta uma história. As 31 estão confirmadas por dois caminhos. As 21 pertencem a relatórios que ninguém abriu em oito semanas: abandonados, ou anuais. As 7 são lidas e não aparecem em relatório nenhum: alguém as consulta à mão. **O achado está nas duas casas em que as listas discordam**, e quem escolhe a melhor lista joga uma delas fora.

A quarta casa também pode ser estimada. Se as duas buscas fossem independentes, a proporção de uma coluna valeria para a outra, e o número de tabelas que nenhuma viu seria $21 \times 7 / 31 \approx 4{,}7$. O manual do instituto de estatística da Holanda ensina essa conta, chamada de captura e recaptura, e uma versão corrigida para amostras pequenas, que aqui dá $21 \times 7 / 32 \approx 4{,}6$ [@cbs2026, p. 4]. Umas cinco tabelas, portanto, fora das 59 conhecidas.

::: limite Leia o cinco como "provavelmente mais de cinco"
A conta supõe buscas independentes. As nossas não são: um relatório muito usado aparece no código **e** nas leituras. Quando as fontes andam juntas, a coincidência sobe e a estimativa do que falta desce [@cbs2026, p. 5-6]. Ela também supõe que toda tabela tinha alguma chance de aparecer nas duas buscas, e uma leitura feita uma vez por ano não tinha chance nenhuma em oito semanas. O número serve para não escrever "a lista está completa". Não serve de orçamento.
:::

As 7 levavam a um nome. Eram consultas de Nair, da secretaria de uma escola. Na entrevista, semanas antes, ela tinha respondido: "Eu uso tudo". Valdir concluiu que ela exagerava para proteger o seu canto. Havia uma explicação mais próxima. Na mudança anterior, Nair respondeu com precisão, listou três relatórios, e o quarto, que ela esqueceu, foi desligado em plena matrícula. "Tudo" era o que ela tinha aprendido a dizer.

Esquecer, nesse caso, é o normal. Em uma revisão de 1984, Russell Bernard, Peter Killworth, David Kronenfeld e Lee Sailer reuniram estudos que comparavam o que as pessoas relatam do próprio comportamento com o que foi observado. A conclusão deles é que, em média, cerca de metade do que se relata está errada de algum modo. E dizem de quem é a responsabilidade: de quem pergunta [@bernard1984, p. 503, 513]. A revisão trata de alimentação, saúde e conversas, e não de tabelas. Mas a lição cabe: a entrevista serve para saber **por que** alguém usa. Para saber **o que** usa, meça.

Sônia recomenda e não manda em Nair, nem em Keila, que levou o cruzamento para o lado pessoal: "Então o meu rastreio estava errado". Não estava. Ele não enxerga consulta feita à mão, e a contagem não enxerga o que é anual. Ela escreveu os dois pontos cegos embaixo da tabela, com o mesmo destaque, para que nenhum método parecesse culpado.

Restava uma escolha com preço. Esperar o ciclo do ano inteiro daria a lista mais segura e estouraria as 40 semanas. Seguir com as 31 confirmadas caberia folgado e repetiria com Nair o que já tinha acontecido. A rede levou as 59, com uma promessa escrita: **quem descobrir uma tabela faltando a recebe em dois dias**, durante um ano, sem precisar justificar a ausência na lista. O preço foi guardar por esse ano uma cópia do que não foi levado, e carregar 21 tabelas que talvez ninguém abra.

::: exercicio A pergunta que Nair consegue responder
Troque "Que relatórios você usa?" por três perguntas que ajudem Nair a lembrar e não a punam por esquecer.
:::

::: solucao
"Em que semana do ano o seu trabalho aperta, e o que você abre nessa semana?" "O que alguém já te pediu com urgência e você precisou procurar?" "Vi sete consultas suas no registro. Me conta para que serve cada uma?" E, antes das três: "Se esquecermos algo, volta em dois dias. Não precisa listar tudo hoje".

**Critérios.** As perguntas usam datas e situações, e não categorias de sistema? Uma delas parte do que foi medido, e a pessoa sabe que houve medição? A consequência de esquecer foi retirada antes da pergunta? Quem começou por "o que podemos desligar?" vai ouvir "nada".
:::

Um degrau acima, quem é principal pede que os dois métodos rodem sempre, em todas as mudanças, e guarda as discordâncias como o resultado. Quem dirige aprende com o "eu uso tudo": a resposta exagerada de hoje costuma ser o preço de um corte malfeito de ontem.

## Linha 4: "manter" é o nome de cinco situações
As catracas ficam porque conversam com uma caixa parafusada. É uma das cinco razões que aparecem com a mesma etiqueta. Cada uma vence de um jeito.

| Por que fica | O que a faz vencer | O que escrever ao lado |
|---|---|---|
| Presa a um aparelho ou lugar | A troca do aparelho | A data da troca |
| Obrigação legal | O fim do prazo | O artigo e o último dia |
| Recém-reformada | O fim da vida do investimento | O ano |
| Ninguém entendeu ainda | A resposta | A pergunta, e quem vai responder |
| Está bem assim | Nada; é um destino | O que faria mudar de ideia |

A quarta é a perigosa, porque se disfarça das outras. O guia da AWS a chama de alto risco e a inclui entre os motivos legítimos para reter [@awsestrategias2026]. É legítima com prazo. Sem prazo, "manter" passa a querer dizer "não quisemos olhar". O da Microsoft pede uma data de revisão para tudo o que fica [@microsoftcaf2026].

A quinta é a esquecida. Uma aplicação estável, barata, com quem cuide dela, não está atrasada em relação a nada. Assunção e colegas reservam um quadrante para ela: boa qualidade técnica e pouco valor de negócio pedem manutenção comum, e não reforma [@assuncao2024, p. 2].

## Triagem é decidir qual erro você prefere
A classificação tem uma prima mais velha. No atendimento a acidentes, alguém decide na rua se a pessoa vai para um centro de trauma ou para o hospital mais próximo. Os dois erros têm nome. **Subtriagem** é mandar um caso grave para o lugar errado. **Sobretriagem** é ocupar o centro com um caso leve.

Os profissionais não tentam zerar os dois, porque reduzir um aumenta o outro. Eles declararam a preferência. Um documento do colégio americano de cirurgiões, citado em uma revisão sistemática italiana de 2021, aceita de 25% a 35% de sobretriagem para manter a subtriagem em 5% [@gianola2021]. A mesma revisão, com 15 estudos, viu a precisão das ferramentas variar muito.

Traga a pergunta para as aplicações. Aposentar o que ainda é necessário e manter o que já não serve são erros de tamanhos diferentes. O primeiro aparece em um dia e tem vítima. O segundo custa um pouco por mês, em silêncio. Se a sala aceita guardar três inúteis para não matar uma necessária, escreva isso **antes** de olhar a lista. Quem não declara a preferência descobre qual era no primeiro incidente.

A analogia tem limite. Na rua, a decisão leva minutos e não volta. Uma aplicação aceita um estágio intermediário: desligar por um mês, com os dados guardados, e religar se alguém gritar.

## "Vai acabar" é uma etiqueta que se cumpre sozinha
Etiquetas não descrevem de longe. Elas mudam o que as pessoas fazem no dia seguinte.

Burton Swanson e Enrique Dans estudaram 758 sistemas em 54 organizações. A hipótese deles é que quem gerencia **equilibra** o esforço de manutenção com o tempo de vida que espera do sistema. Os dados deram apoio a um modelo com essa relação. Apareceu também algo menos esperado: sistemas maiores tendiam a ter expectativa de vida **maior**, ao contrário do que parte da literatura recomendava [@swanson2000].

Leia com a etiqueta na mão. Se a lista diz que a aplicação acaba em dois anos, corta-se manutenção, a pessoa boa muda de equipe e ninguém corrige o que incomoda. Um ano depois, ela está pior, e a etiqueta parece ter acertado. Se o substituto atrasar, sobra um sistema essencial e abandonado. Foi parecido com o que o Brasil viveu na arrecadação previdenciária, caso contado em [aula:mainframe].

O estudo é de correlação e de percepção. Não prova que a etiqueta cause o abandono; a leitura é da aula. O cuidado custa pouco: toda etiqueta de fim traz um **piso de manutenção** até a data, e o piso só cai quando o sistema desliga.

## Linha 5: produto pronto resolve quando a organização aceita o jeito dele
"Há produto pronto?" é a pergunta mais otimista da lista. Produto para folha de pagamento existe às dezenas. A pergunta que decide é a seguinte: **a rede aceita trabalhar como o produto trabalha?**

A polícia da Dinamarca respondeu do jeito caro. Comprou um sistema baseado em um produto padrão para substituir o antigo, de casos e documentos. Durante o projeto, firmou-se a ideia de que o novo deveria fazer o que o antigo fazia. O produto foi sendo adaptado à polícia, e não o contrário. Terminou, nas palavras da auditoria, como uma solução sob medida feita em cima de um sistema padrão [@rigsrevisionen2013, p. 3]. O resto da história está na próxima parte.

Um teste barato: liste as dez coisas que a folha atual faz e que incomodariam se mudassem. Para cada uma, pergunte se é lei, acordo ou costume. Costume se troca. Se sobrarem mais de três que não são costume e o produto não faz, o caminho provavelmente não é trocar por produto.

## Linha 6: "mover com ajustes" esconde a conta do banco
A matrícula tem banco comum, e por isso recebe o caminho do meio. No estudo da Ericsson, o banco de dados e as licenças dele explicavam boa parte do aumento de custo [@sundelin2025, p. 2]. "Comum" quer dizer que há quem saiba operar. Não quer dizer que custe o mesmo em outro lugar.

O estudo encontrou mais uma coisa: quem usava o produto por programa fazia chamadas à toa, pelo menos 10% a mais que o necessário em muitos casos [@sundelin2025, p. 2]. Em servidor próprio e com folga, esse desperdício não aparece na conta. Na cobrança por uso, aparece todo mês. Antes de mover, olhe quem chama demais.

## O que o caso resolveu bem, e a pesquisa apoia
A frase mais importante da reunião foi de Sônia: "primeiro, alguém usa?". Strobl, que estudou quatro migrações grandes, trata isso como regra de ouro do momento certo. Descobrir que uma parte não é usada **antes** do levantamento economiza tudo. Descobrir depois de migrada custa duas vezes. E recomenda que toda função tenha ao menos uma pessoa que a defenda; a que não tem talvez não precise existir [@strobl2019, p. 83, 84].

O método dele junta quatro fontes: a conversa com as áreas, a leitura do programa, os registros de uso e o conteúdo do banco. Uma tabela vazia há anos é um depoimento.

# quebre
## A resposta única tem várias roupas
O slide de Téo dizia "refazer as quatro". É a versão mais visível do erro. Há outras, mais respeitáveis.

- **"Nuvem primeiro."** Toda aplicação vai, e a discussão é só como.
- **"Se funciona, não mexe."** Toda aplicação fica, e ninguém assina.
- **"Vamos de SaaS."** Todo sistema vira produto, inclusive o que só a organização faz.
- **"80% rehost."** A resposta única com casa decimal.

O sinal comum é a conclusão chegar antes da lista. Um teste rápido: peça ao autor da proposta três aplicações que **não** cabem nela. Quem olhou responde na hora.

A última merece cuidado, porque parece análise. Uma meta por caminho ensina a etiquetar para a meta. A aplicação que devia acabar vira "movida", porque mover conta e acabar dá trabalho com a dona. A aula [aula:goodhart] trata desse mecanismo.

## Quando a melhor decisão foi desligar o novo e ficar com o antigo
A polícia da Dinamarca tinha um sistema de casos e documentos chamado POLSAS. Achou que ele não aguentaria o futuro e contratou o substituto, POLSAG, em 2007. O projeto foi replanejado em 2009. Em dezembro de 2010, entrou em uso em um distrito, o da ilha de Bornholm, no Báltico [@rigsrevisionen2013, p. 1].

Os policiais trabalharam um ano com um sistema que, do ponto de vista deles, não funcionava bem. O treino foi pouco. O contrato não obrigava o fornecedor a corrigir de imediato os erros críticos [@rigsrevisionen2013, p. 2, 4].

Em fevereiro de 2012, o parlamento aprovou encerrar o projeto. Era o décimo ano, com custo total estimado em 567 milhões de coroas. Em março, Bornholm **voltou ao sistema antigo** [@rigsrevisionen2013, p. 1, 4].

O relatório da auditoria é duro com a condução do projeto. E aprova a forma como se decidiu parar: um comitê com presidente de fora, dados financeiros, técnicos e de risco do fornecedor, e a incerteza escrita. O comitê reconheceu que os tempos de resposta não estavam bem documentados, e disse isso [@rigsrevisionen2013, p. 2, 3].

Três coisas para guardar.

- **O piloto em uma ilha salvou o resto.** Doze meses ruins em um distrito, e nenhum nos outros.
- **O antigo ainda estava lá.** Voltar só foi possível porque ninguém o tinha desligado. A aula [aula:dualrun] mostra o preço de manter essa porta, e aqui está o que ela compra.
- **Ficar não resolveu o motivo original.** Segundo a auditoria, a polícia tinha trocado porque o antigo não atenderia às necessidades futuras, e essa necessidade continuou de pé. "Voltamos" é uma resposta para hoje.

::: limite O que não se sabe
Lemos o extrato em inglês do relatório. Ele não conta quanto custou manter o antigo depois, nem o que o substituiu. "Foi a melhor decisão" é uma leitura da aula, apoiada na aprovação da auditoria ao modo de decidir, e não em uma comparação com o que teria acontecido se o projeto seguisse.
:::

## Quando a melhor decisão foi desligar algo que funcionava
Em 2015, o governo britânico criou uma plataforma própria para hospedar serviços públicos. Sete anos depois, ela servia mais de 60 órgãos, com 172 serviços, tinha ficado no ar 99,95% do tempo e sofrido um único incidente grave. Em julho de 2022, a direção anunciou que ia **desligá-la** em 18 meses [@gds2022].

O motivo não foi defeito. O mercado tinha melhorado, os órgãos tinham aprendido a usar a nuvem por conta própria e o crescimento parou. A plataforma chegou a um ponto em que ou recebia uma reforma grande, ou acabava. Nos comentários da própria página, pessoas que a usavam lamentaram e pediram os números da queda [@gds2022].

O caso quebra duas intuições. Uma aplicação pode ter ótima saúde técnica e não ter futuro. E "aposentar" pode ser a resposta para um sistema **novo**, com sete anos, bem feito, querido. A pergunta da primeira linha, "alguém usa?", daria sim. A que decidiu foi outra: "se não existisse, nós a construiríamos hoje?".

O custo mudou de mãos, e a nota não o esconde nem o calcula. Cada um dos 60 órgãos precisou achar outra casa para os seus serviços.

## Quando ficar foi a melhor decisão, e como reconhecê-la
Casos de permanência bem-sucedida quase não são publicados. Ninguém escreve "não fizemos nada, e deu certo". Três documentos ajudam a ver quando a permanência foi uma escolha.

Os três bancos turcos estudados por H. Emre Hayretci usaram **vários** caminhos ao mesmo tempo. O banco A tinha como estratégia principal reter, com pequenos ajustes, e redesenhava só o que saía do computador central. O banco C reescrevia quase tudo, e mesmo ele reservou o caminho de manter para as aplicações de baixa criticidade e poucas transações [@hayretci2021, p. 28, 38]. Quem mais queria mudar também escolheu o que não mudar.

A Microsoft, que ganha quando se muda, descreve o caso de reter assim: a aplicação é estável, atende ao negócio, nada no curto prazo pede a mudança e o retorno é baixo [@microsoftcaf2026]. É uma boa lista. Transformada em perguntas, com duas acrescentadas pela aula:

1. Ela atende bem quem usa hoje?
2. Alguém prevê que a regra dela mude nos próximos dois anos?
3. Peça, suporte e contrato duram até a próxima revisão?
4. Pelo menos duas pessoas sabem mexer nela?
5. Sabemos quanto custa por ano, e esse número parou de subir?

Cinco respostas boas fazem de "manter" a melhor decisão da reunião, e ela merece o mesmo registro que uma obra: responsável, data e motivo. Uma resposta ruim na terceira ou na quarta transforma a permanência em contagem regressiva.

## Quando a resposta única mudou de roupa duas vezes
Strobl acompanhou um ministério europeu com mais de 5 milhões de linhas de programa em um computador central. A história passa por duas respostas únicas antes de chegar a uma mistura.

**Primeira: refazer tudo.** O programa de renovação começou pelas peças de base, que todos usariam. Consumiu recursos, e pouca coisa visível chegou a quem usava. A projeção para o resto passava de uma década [@strobl2019, p. 46].

**Segunda: traduzir tudo.** Com pressa de cortar custo, a direção deu meia-volta e abriu licitação para uma empresa converter o código inteiro, em menos de três anos. Durante a disputa surgiram dúvidas sérias sobre viabilidade e risco, e poucos concorrentes apareceram [@strobl2019, p. 46].

**Terceira: separar.** A proposta que o autor descreve dá três caminhos à mesma aplicação. A maior parte do código é recompilada em servidores comuns. O que está em linguagem de montagem, o controle dos lotes e a impressão vão para um computador central **dividido** com outros órgãos. E as partes são refeitas aos poucos, com quem usa por perto [@strobl2019, p. 49, 50].

Há nela uma ideia rara e útil. Cálculos antigos que a lei obriga a conservar por até dez anos, e que quase nunca mudam, **não** são migrados. O sistema novo chama o antigo quando precisa deles, e eles somem com o fim do prazo [@strobl2019, p. 50]. É "manter" com data de validade embutida, e poupa a prova de igualdade justamente onde ela não renderia nada.

As páginas que lemos descrevem o plano e os cenários alternativos, e não um resultado medido.

## Quando a conta mandava ir e as pessoas mandavam pensar
Ali Khajeh-Hosseini, David Greenwood e Ian Sommerville estudaram, em 2010, a mudança de um sistema da indústria de petróleo e gás para a nuvem. A infraestrutura custaria 37% menos em cinco anos. Cerca de 21% dos chamados de suporte desapareceriam. Em uma tabela com dois critérios, a decisão estaria tomada.

Eles fizeram então o que as listas de R não pedem: perguntaram a gerentes, a quem dá suporte e a quem vende como o trabalho de cada um mudaria. Listaram 12 benefícios e 18 riscos. Entre os maiores riscos estavam a piora do atendimento, a dependência de terceiros e a perda da parte interessante do trabalho [@khajeh2010, p. 1, 5].

O texto não conclui que a empresa devia ficar. Avisa contra otimizar um pedaço à custa do todo. O estudo é pequeno, com seis entrevistas em uma empresa de 30 pessoas, e a tecnologia envelheceu. O método continua bom e cabe em uma tarde. Para cada caminho, pergunte: *o que muda no dia de quem opera, de quem atende e de quem usa?*

## A lista também serve a quem a escreveu
Nenhum fornecedor que lemos mente. Cada um arruma a prateleira do seu lado.

| O que a lista faz | Efeito em quem lê |
|---|---|
| Dá quatro ou cinco nomes para ir e um para ficar | Ir parece ter nuances, e ficar parece falta de decisão |
| Descreve o caminho complexo como desaconselhado em mudanças grandes [@awsestrategias2026] | Chega-se mais depressa ao destino, e a reforma vem depois, já lá |
| Acrescenta um caminho quando um produto nasce [@allen2021] | O catálogo cresce sem que o problema tenha mudado |
| Chama ficar de "por enquanto" [@orban2016] | A decisão de ficar nasce provisória |

A recomendação contra refazer durante uma mudança grande é boa engenharia, pelos motivos que a primeira passada deu. Também é conveniente para quem vende a hospedagem. As duas coisas são verdade, e convém dizer as duas.

Faltam nas listas quatro caminhos que esta aula encontrou em documentos. **Conviver**, pondo uma camada na frente. **Consolidar** duas aplicações que fazem o mesmo; uma monografia da USP observa que esse destino aparece em um autor e some em outros, e que por isso cada organização precisa definir os próprios termos [@quelhas2016, p. 54]. **Dividir**, dando caminhos diferentes às partes. E **parar o projeto em curso**, que a Dinamarca usou.

## Quem recusou os extremos também fez uma regra única
O Serpro, com cerca de 400 soluções no computador central, declara que não trabalha com a simples troca de lugar nem com a substituição total [@serpro2026]. Os motivos são sensatos: uma muda pouco, a outra arrisca demais.

Repare no que é isso. É uma regra para a carteira inteira. Funciona bem como **caminho padrão**. Vira resposta única se não houver porta para a exceção: uma aplicação isolada, com produto pronto e regra comum, talvez mereça justamente a substituição. A mesma notícia mostra o antídoto. O plano prevê **desativar** os sistemas de menor impacto, e a empresa diz que só conseguiu montá-lo depois de amadurecer o inventário, com tecnologia, tamanho, dependências e custo de cada sistema [@serpro2026]. A etiqueta veio depois de abrir a caixa.

## O que sobra para quem não estava na sala
Uma classificação distribui incômodo. O caminho "trocar por produto" transfere o esforço de adaptação para quem usa. "Manter" deixa quem opera com a ferramenta velha. "Aposentar" tira algo de quem usava pouco, e quem usa pouco costuma ter pouca voz.

Quem classifica raramente é quem paga esse preço. Uma medida pequena corrige boa parte: ao lado de cada etiqueta, escreva **quem vai ter mais trabalho por causa dela**, com o nome de uma pessoa ou de um grupo, e avise antes de publicar a lista. Se a resposta for "ninguém", alguém ainda não foi perguntado.

# agora
## A ficha de classificação, preenchida
Uma linha por aplicação cabe em uma planilha. A ficha abaixo é a versão longa, para as que têm mais de um "sim". Os dados são do caso fictício.

| Campo | Matrícula |
|---|---|
| Etiqueta de hoje | Mover com ajustes |
| O que muda, o que fica | Muda o serviço de banco. Ficam telas, regras e integrações |
| Fato que decidiu | Banco comum, conhecido por duas pessoas da equipe |
| O que ainda não sabemos | Quantas rotinas da secretaria leem o banco direto |
| Quem descobre, até quando | Keila, em duas semanas, pelos registros de conexão |
| O método decide sozinho? | Não. Com pesos iguais, empata com mover |
| Quem terá mais trabalho | As secretarias, na semana da troca |
| Responsável | Nair |
| Vence em | Seis meses, ou no fim do aluguel |
| O que faria mudar | Mais de dez rotinas lendo o banco direto |

Duas linhas fazem quase todo o serviço: "o que ainda não sabemos" e "o que faria mudar". Sem elas, a ficha é um carimbo.

## O glossário de uma página, pronto para adaptar
Copie, troque os nomes pelos da sua organização e anexe ao contrato. A coluna do meio é a que evita briga.

| Caminho | O que **não** muda | O que precisa ser provado |
|---|---|---|
| Aposentar | Os dados que a lei manda guardar | Que ninguém perde uma função |
| Manter | Tudo | Que peça, contrato e gente duram até a data |
| Conviver, com camada na frente | O sistema antigo | Que a camada mostra o mesmo que ele |
| Mover igual | Código, banco, telas | Que o tempo de resposta continua bom |
| Transferir em bloco | O conjunto de servidores | Que as ligações com quem ficou funcionam |
| Mover com ajustes | Código e telas | Que o serviço novo de banco responde igual |
| Trocar por produto | O objetivo do trabalho | Que as exceções da casa cabem no produto |
| Reformar o código | Arquitetura, banco, integrações | Que as regras deram o mesmo resultado |
| Redesenhar | As regras de negócio | Regras, tempo e operação |
| Refazer | A necessidade | Tudo |
| Consolidar em outra | A função, para os dois públicos | Que os dois públicos cabem |
| Parar o projeto em curso | O sistema atual | Que ele aguenta, e até quando |

São doze linhas, e provavelmente você usa cinco. Apague as outras. Uma lista curta que todos entendem igual vale mais que uma completa.

## Uma manhã para classificar trinta aplicações
Funciona com quatro a seis pessoas: quem opera, quem atende, quem paga e quem conhece os dados.

1. **Antes, sem reunião.** Para cada aplicação, responda sim, não ou não sei às quatro perguntas. Uma pessoa faz o rascunho.
2. **Primeira meia hora: as de zero ou um "sim".** Leia em voz alta. Quem discordar levanta a mão. A ordem não importa para elas, e por isso não se discute método.
3. **Uma hora e meia: as de dois ou mais.** Cinco minutos cada. Diga quais caminhos competem e que fato resolveria.
4. **Meia hora: os "não sei".** Cada um ganha dona e data. Se passarem de um terço, pare: o que falta é inventário, e não classificação.
5. **Meia hora: obrigações.** Alguém do jurídico ou do arquivo olha a lista dos que vão acabar.
6. **Última meia hora: soma e exceções.** Some semanas e pessoas. Conte quantas aplicações caíram em cada caminho. Se uma coluna tem mais de oito em cada dez, volte à lista e procure três que não cabem.

O tempo é sugestão da aula, e não resultado de estudo.

## Uma conversa com quem já sabe a resposta
**Valdir:** "O consultor disse que o padrão de mercado é levar tudo igual e depois otimizar."

**Sônia:** "Para a maior parte, concordo. Posso mostrar as três em que isso dá errado?"

**Valdir:** "Pode, rápido."

**Sônia:** "A catraca não funciona longe do portão. O boletim ninguém abre desde 2024, e levar custa dez semanas. E a folha tem produto pronto. São três em quatro."

**Valdir:** "Então o padrão está errado?"

**Sônia:** "Ele é um bom começo para quem não olhou. Nós olhamos."

A frase final serve para quase toda conversa sobre padrão de mercado.

## Exercícios
::: exercicio 1. Traduza o contrato
Um contrato prevê "refactor de 12 aplicações em 9 meses". Uma equipe aprendeu com material da Microsoft; a outra, com o da AWS. O que cada uma entende? Escreva a cláusula que evita a briga.
:::

::: solucao
Pelo material da Microsoft, refactor muda o código e mantém a arquitetura. Pelo da AWS, inclui redesenhar. Em nove meses, a primeira leitura pode caber; a segunda, dificilmente.

Uma cláusula possível: "Neste contrato, *refatorar* significa alterar o código sem mudar a divisão em componentes, o banco de dados nem as integrações. Qualquer mudança nesses três itens é um serviço separado, com preço próprio."
:::

::: exercicio 2. Quem depende da ordem?
Cinco aplicações respondem "sim" assim: A, a sem uso; B, a sem uso e produto; C, a nenhuma; D, a presa e banco comum; E, a produto. Quais mudam de caminho conforme a ordem? O que acontece com C?
:::

::: solucao
B e D, que têm dois "sim". A e E têm um só e recebem o mesmo caminho em qualquer ordem. C não recebe nenhum: volta para uma pessoa, em todas as ordens. Isso é desejável, porque mostra que as perguntas não cobriram o caso.
:::

::: exercicio 3. O limiar da biblioteca
Na biblioteca, manter tem notas 10, 2 e 9 em prazo, ganho e segurança. O produto tem 7, 7 e 6. Os pesos somam 1. Mostre que manter vence se, e só se, o peso do ganho for menor que 3/8.
:::

::: solucao
Sejam $a$, $b$ e $c$ os pesos de prazo, ganho e segurança. A diferença entre manter e produto é
$$ (10-7)a + (2-7)b + (9-6)c = 3a - 5b + 3c $$
Como $a + c = 1 - b$, isso vale $3(1-b) - 5b = 3 - 8b$. É positivo exatamente quando $b < 3/8$.

O resultado diz algo útil: a discussão entre prazo e segurança é **irrelevante** para essa aplicação. Só interessa se o ganho vale mais ou menos que 37,5% do total. Uma pergunta resolve a reunião.
:::

::: exercicio 4. A nota que esconde
No método britânico antigo, um sistema tem nota 6 em um critério de chance e 1 nos outros seis. Qual o menor impacto combinado, de 1 a 5, que o tornaria vermelho? O que isso diz do método?
:::

::: solucao
A chance combinada é a média entre $12/7 \approx 1{,}714$ e $6$, isto é, $3{,}857$. Para o produto chegar a 16, o impacto precisa ser pelo menos $16/3{,}857 \approx 4{,}15$.

O impacto combinado é a média entre a média e a máxima. Com máxima 5, a média dos seis critérios precisa ser pelo menos $3{,}30$. Ou seja: um sistema que já não tem quem o entenda só fica vermelho se fizer estrago em **quase todos** os tipos de impacto ao mesmo tempo. O método supõe que os problemas se compensam. Falta de gente não se compensa com hardware bom.
:::

::: exercicio 5. Prove
Suponha uma lista de $k$ perguntas em que cada aplicação responde "sim" a no máximo $m$ delas. Mostre que, entre todas as ordens, uma aplicação pode receber no máximo $m$ caminhos diferentes, e que esse número é atingido.
:::

::: solucao
O caminho recebido é sempre o de uma pergunta com resposta "sim". Se a aplicação tem $j \le m$ respostas "sim", há no máximo $j$ caminhos possíveis, logo no máximo $m$.

O número $j$ é atingido: para cada pergunta com "sim", tome uma ordem que a coloque em primeiro lugar. Ela decide, e o caminho é o dela. Fazendo isso para as $j$ perguntas, aparecem $j$ caminhos, se forem distintos. Com $j = m$, o limite é alcançado. ∎

Em uma carteira de $n$ aplicações, o número de **planos** é limitado pelo produto dos $j$ de cada uma, e também pelo número de ordens, $k!$. No caso da rede, o produto é $2 \cdot 1 \cdot 2 \cdot 1 = 4$, e os quatro planos aparecem.
:::

::: exercicio 6. Leia o estudo
"Pesquisa com 275 empresas mostra que levar igual economiza 40%." Liste três perguntas que derrubam ou sustentam a frase, e a resposta que a aula deu para cada uma.
:::

::: solucao
**De onde vieram os casos?** De relatos de sucesso publicados pelos provedores. Quem perdeu dinheiro não está lá.

**O custo foi medido em todos?** Não. Valores ausentes foram estimados por um modelo.

**Os outros caminhos economizaram menos?** Quase nada: 38% e 42%. Se três caminhos tão diferentes dão o mesmo número, é provável que o número descreva a seleção dos casos.

A frase correta seria: "em relatos de sucesso escolhidos pelos provedores, a economia divulgada gira em torno de 40%, qualquer que seja o caminho".
:::

## Um caso de qualificação: as nove aplicações do Hospital Boa Vista
::: exercicio 7. Classifique, some e defenda
O Hospital Boa Vista, fictício, precisa esvaziar uma sala de servidores em 60 semanas, por causa de uma obra. Uma equipe faz o trabalho em sequência. As semanas por caminho são: aposentar 2, manter com sala nova 6, mover igual 4, mover com ajustes 9, trocar por produto 14, refazer 30.

| Aplicação | O que se sabe |
|---|---|
| Prontuário | Uso contínuo. Contrato proíbe mudar de versão por 2 anos |
| Laudos de imagem | Ligada a três aparelhos. Fabricante só garante no local |
| Agenda | Feita em casa, 12 anos. Há produto. A equipe médica gosta da atual |
| Farmácia | Banco comum. Uma pessoa conhece, e está de licença |
| Folha | Há produto. O acordo coletivo tem 14 regras próprias |
| Doação de sangue | Uso de 2%. Último acesso há 5 meses |
| Portal do paciente | Refeito no ano passado |
| Estatística de 2011 | Sem uso há 3 anos. Guarda dados de pesquisa com pacientes |
| Integrador | Ninguém sabe ao certo o que passa por ele |

A direção quer "levar tudo igual, que é mais rápido". Classifique, some as semanas, diga o que não dá para decidir hoje e escreva a frase de abertura para a direção.
:::

::: solucao Uma resposta defensável, comentada
**Primeiro, o que não dá para decidir hoje.** O integrador. Sem saber o que passa por ele, qualquer etiqueta nas outras oito é provisória. Duas semanas de registro antes de tudo. E a doação de sangue: 2% de uso e cinco meses de silêncio não dizem que ela pode acabar. Campanhas são sazonais, e o assunto é a vida de alguém. Pergunte a quem cuida do banco de sangue.

**A classificação de hoje.**

| Aplicação | Caminho | Semanas | Por quê |
|---|---|---|---|
| Prontuário | Mover igual | 4 | O contrato proíbe mudar a versão; conferir se permite mudar o local |
| Laudos | Manter, sala nova | 6 | Presa a aparelho |
| Agenda | Mover igual | 4 | O produto existe, e trocar durante uma obra junta dois incômodos |
| Farmácia | Mover igual | 4 | Ajustar exige quem conhece, e essa pessoa está de licença |
| Folha | Mover igual | 4 | 14 regras próprias: "há produto" ainda não foi respondido |
| Doação | Mover igual | 4 | Barato, enquanto se pergunta |
| Portal | Mover igual | 4 | Recém-reformado |
| Estatística | Aposentar, com arquivo | 2 | Ouvir antes o comitê de ética e quem cuida da proteção de dados |
| Integrador | Mover igual, por último | 4 + 2 | As duas semanas são de registro |

**Total:** 4 + 6 + 4 + 4 + 4 + 4 + 4 + 2 + 6 = 38 semanas. Sobram 22.

**Repare na ironia.** O resultado é quase o que a direção pediu. A diferença está nas duas exceções, no levantamento do integrador e no motivo escrito de cada linha. Recusar a resposta única não quer dizer que as etiquetas precisem ser variadas. Quer dizer que cada uma foi obtida.

**A frase de abertura.** "Vamos levar quase tudo igual, como a direção sugeriu. Duas não vão, uma nós ainda não entendemos, e em cinco linhas está o que acontece se errarmos essa."

**Outra resposta defensável** usa a folga para trocar a agenda por produto, somando 10 semanas. O total vai a 48, e sobram 12. Precisa mostrar que a equipe médica aceita o jeito do produto, e que a troca não cai na mesma semana da mudança de sala.

**Como corrigir** (10 pontos): trata o integrador como dúvida, e não como etiqueta (2); não aposenta a doação pelo uso (2); soma certo e declara a folga (2); reconhece que "há produto" não responde à folha (1); cuida dos dados de pesquisa antes de aposentar (1); não refaz nada durante a obra, ou justifica (1); diz quem terá mais trabalho (1).
:::

## Uma pesquisa pequena e viável
**Pergunta.** Pessoas diferentes dão a mesma etiqueta à mesma aplicação?

**Método.** Descreva dez aplicações em meia página cada, com os fatos que uma equipe real teria. Entregue a doze pessoas que trabalham com arquitetura ou operação, em separado. Metade recebe a lista de um fornecedor; a outra metade, uma lista escrita pela própria organização, com o que muda e o que fica em cada caminho.

**Medida.** A concordância dentro de cada grupo, com um índice para vários avaliadores, como o alfa de Krippendorff. Anote também quantas vezes alguém escreveu "falta informação".

**O que se espera.** Se a definição importa, o segundo grupo concorda mais. Se a dúvida é sobre os fatos, os dois discordam igual, e o remédio é inventário.

**Ameaças.** Descrições escritas são mais limpas que sistemas de verdade. Doze pessoas permitem ver um efeito grande, e não um pequeno. Publique as descrições, para que outra equipe repita.

## Para a segunda-feira
1. Pegue a lista de caminhos que a sua organização usa e escreva o que **não muda** em cada um.
2. Conte os "sim" de cada aplicação. Marque as que têm dois ou mais.
3. Procure as etiquetas "manter" sem data e dê uma a cada uma.
4. Pergunte de uma aplicação saudável: se não existisse, nós a construiríamos hoje?
5. Publique a lista das paradas. Mostrar já resolve uma parte.

# lembrar
## O que está firme, o que é indício e o que é opinião
| Afirmação | Força | De onde vem |
|---|---|---|
| A lista de 2011 não tinha desligar nem ficar; a de 2016 trouxe os dois | Firme | Os textos originais |
| "Refactor" quer dizer coisas diferentes | Firme | As quatro documentações, lidas em 29/12/2026 |
| A ordem das perguntas pode mudar o plano | Provado | A demonstração desta aula |
| A economia não depende do caminho | Não se sabe | Relatos de sucesso escolhidos por quem vende |
| Medir e mostrar reduz servidores parados | Indício | Um grupo, com dados de um fornecedor |
| Escrever quem terá mais trabalho melhora a decisão | Opinião da aula | Raciocínio a partir dos casos |

## Um debate vivo: classificar antes ou descobrir andando?
::: debate Vale a pena etiquetar a carteira inteira?
**A favor de etiquetar antes.** O que se aposenta no começo não gasta avaliação nem mudança. A Microsoft usa esse argumento para pôr a triagem em primeiro lugar [@microsoftcaf2026]. O inventário fica para sempre, e foi ele que permitiu ao Serpro montar um plano [@serpro2026].

**Contra.** A equipe do Google conta de clientes que gastam horas sem fim classificando de cima para baixo, enquanto o caminho real acaba decidido pelas regras e capacidades da casa [@mcwilliam2021]. As etiquetas envelhecem antes de serem usadas.

**O que separa os dois lados** é o custo de errar a etiqueta. Se trocá-la depois é barato, etiquete por alto e corrija andando. Se ela vira contrato, demissão ou obra, gaste antes. Ransom e colegas já propunham isso em 1998: começar com uma avaliação rápida e aprofundar só onde o erro pesa [@ransom1998].
:::

## Problemas em aberto, e como investigar
::: aberto O caminho escolhido explica o resultado?
**Por que está aberto.** O maior conjunto de casos que achamos só tem sucessos [@shutko2025, p. 25]. A revisão de Jamshidi e colegas, de 2013, já via um campo pouco maduro [@jamshidi2013].
**Método.** Acompanhar uma carteira inteira, com fracassos, por três anos: etiqueta inicial, etiqueta final, custo antes e depois.
**Ameaça.** As aplicações não são sorteadas para os caminhos. As mais difíceis são refeitas, e a comparação crua culparia o caminho.
:::

::: aberto Quantas etiquetas mudam entre a triagem e o fim?
**Por que está aberto.** Todos os guias dizem que a escolha é provisória. Não encontramos, nesta busca, quem medisse quanto.
**Método.** Guardar a lista do primeiro dia e comparar com a do último, em três organizações.
**Ameaça.** Listas antigas costumam ser sobrescritas. Peça a cópia antes de começar.
:::

::: aberto O veto funciona melhor que a nota?
**Por que está aberto.** O Reino Unido trocou de método em agosto de 2026, e ainda não há balanço [@govukdefinicao2026].
**Método.** Aplicar os dois à mesma carteira e ver, dois anos depois, que sistemas falharam.
**Ameaça.** Quem entra na lista recebe dinheiro e falha menos por causa disso.
:::

## O que faria esta aula mudar de conselho
Um estudo com fracassos incluídos, mostrando que um caminho economiza mais que outro em aplicações parecidas, justificaria um padrão mais forte. Um provedor que publicasse as migrações que não valeram a pena ganharia mais crédito nesta página do que qualquer lista nova. E uma ferramenta que respondesse sozinha "quem usa e quando" encurtaria a manhã de classificação para uma hora.

## Se você guardar quatro frases
- A lista veio de alguém que queria que você fosse; escreva a sua, com "ficar" e "desligar" no mesmo tamanho.
- Conte os "sim": só quem tem dois depende do método.
- Obrigação vai em ordem, preferência vai na balança.
- Etiqueta sem dúvida anotada é carimbo.
