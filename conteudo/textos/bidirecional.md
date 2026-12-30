# ideia
## Duas setas no desenho podem esconder três projetos

A primeira passada mostrou uma venda de 3 sacos que sumiu sem erro nenhum. Antes de escolher uma regra que evite isso, é preciso saber se o caso é mesmo de sincronização nos dois sentidos. Muitas vezes não é.

Quando alguém desenha uma seta do sistema antigo para o novo e outra de volta, pode estar falando de três coisas:

| O que as setas levam | Exemplo no Mercado Ipê | Pode haver conflito? |
|---|---|---|
| Linhas diferentes | Arroz é gravado só na loja; feijão, só na entrega | Não, enquanto a divisão for respeitada |
| Colunas diferentes | A loja grava o preço; a entrega grava o peso | Não na mesma coluna, mas pode haver em regra que use as duas |
| O mesmo campo da mesma linha | Loja e entrega gravam a quantidade de arroz | Sim |

Só a terceira linha é bidirecional no sentido desta aula. As duas primeiras são dois fluxos de um sentido que passam pelo mesmo cano.

::: definicao Dado bidirecional
Um dado (uma linha e um campo, como *quantidade de arroz*) é bidirecional quando existe um momento em que os dois sistemas aceitam gravá-lo **antes** de saber da última gravação do outro. O que define é a permissão, e não o hábito. Se a entrega pode gravar o arroz e nunca gravou, o dado já é bidirecional; o conflito só ainda não aconteceu.
:::

Essa definição tem uma consequência prática: a pergunta certa em uma revisão nunca é "a cópia é nos dois sentidos?". É "para cada campo, quem consegue gravar hoje, e o que impede o outro?". Um acordo verbal não impede. Uma permissão retirada no banco impede.

Três palavras também costumam ser usadas como sinônimos e não são:

- **Conflito** é a causa: duas gravações no mesmo dado, em que nenhuma sabia da outra.
- **Divergência** é um sintoma possível: os dois lados mostram valores diferentes depois que toda a cópia chegou.
- **Perda** é o dano: uma mudança verdadeira deixou de contar no resultado.

O caso do arroz teve conflito e perda, e não teve divergência. Por isso ninguém viu. A maior parte das ferramentas mede divergência, porque é a única das três que aparece ao comparar duas telas.

## A classificação que organiza o assunto tem duas perguntas

Em 1996, Jim Gray, Pat Helland, Patrick O'Neil e Dennis Shasha separaram os esquemas de cópia por duas perguntas independentes [@gray1996, p. 174]. **Quem pode gravar?** Um dono por objeto (*master*), ou qualquer nó que tenha uma cópia (*group*, também chamado de "atualizar em qualquer lugar"). **Quando a mudança chega às outras cópias?** Dentro da mesma transação (*eager*), ou depois, em outra (*lazy*).

A sincronização de uma migração cai quase sempre no quadrante mais arriscado: qualquer lado grava, e a cópia chega depois. A tese dos autores sobre esse quadrante é dura. Um protótipo com dois nós e pouca carga funciona bem, e o problema só aparece quando crescem os nós, o tráfego, o tempo sem conexão ou o atraso das mensagens [@gray1996, p. 174]. Eles deram um nome ao ponto em que ninguém mais sabe como consertar as cópias: ***system delusion***, algo como o delírio do sistema. O banco está inconsistente e não há caminho óbvio de volta.

A saída que o artigo propõe é voltar a ter donos. Cada objeto pertence a um nó. Quem está longe registra uma mudança **provisória**, e o dono a executa de novo quando recebe. A mudança pode ser aceita ou recusada, com o motivo [@gray1996, p. 180]. É o desenho que a primeira passada escolheu para o Mercado Ipê, com outro nome.

## O plano de migração de 1993 já tinha o problema, e já escolheu um dono

A ideia de manter dois bancos vivos durante uma troca de sistema não nasceu com a nuvem. Um relatório técnico de março de 1993, assinado por Michael Brodie e Michael Stonebraker, descreve como trocar um sistema antigo em passos pequenos, com uma peça no meio que traduz chamadas nos dois sentidos [@brodie1993]. Eles a chamam de *gateway*. Quando as duas bases guardam o mesmo dado, essa peça precisa manter regras do tipo "se este item mudar aqui, o correspondente muda ali em até tanto tempo" [@brodie1993, p. 20].

Duas passagens do texto envelheceram muito bem.

A primeira é sobre dificuldade. Os autores dizem que coordenar atualizações entre as duas bases seria um dos desafios técnicos mais complexos da migração, que os produtos da época não faziam isso e que o trabalho deveria ficar com especialistas em bancos de dados [@brodie1993, p. 22].

A segunda é sobre propriedade. O relatório conta o plano feito para o sistema de gestão de caixa de um banco, com 1,7 milhão de linhas de código consideradas. No quarto passo, parte dos dados passa a viver no banco novo, em paralelo com o antigo. O texto então avisa que o ambiente antigo **continua sendo o sistema de registro**, e que garantir isso é trabalho do coordenador [@brodie1993, p. 29]. Havia duas cópias, dois caminhos de gravação e um dono.

::: limite O que esse relatório prova
É um plano escrito por quem o propôs, e não a medição de uma migração concluída. Ele mostra que o problema era conhecido e como duas pessoas experientes decidiram tratá-lo. Não mostra que o plano deu certo.
:::

## Dois estados não contam o que aconteceu

Suponha que a loja tenha um arquivo chamado `promoção` e a entrega não tenha. O que houve? Ou a loja criou o arquivo, ou a entrega apagou. Olhar as duas pastas agora não responde. Benjamin Pierce e Jérôme Vouillon, que especificaram o sincronizador de arquivos Unison, usam essa dúvida para mostrar por que todo sincronizador que compara estados guarda um terceiro dado: o **último estado em comum**, que eles chamam de arquivo de referência (*archive*) [@pierce2004, p. 4 e 5].

Com ele dá para definir mudança sem adivinhar: mudou o que está diferente do último estado comum. Dá também para definir conflito: os dois lados diferem entre si, e os dois diferem do último estado comum [@pierce2004, p. 7].

::: debate Comparar estados ou guardar operações?
**Pierce e Vouillon** partem do que uma ferramenta comum consegue enxergar: o estado dos dois lados e o que ela mesma guardou da última vez. A promessa principal deles é não destruir trabalho. Se há conflito, a ferramenta para naquele ponto e deixa os dois lados diferentes [@pierce2004, p. 3 e 7].

**Norman Ramsey e Előd Csirmaz** responderam que raciocinar por estados estreita a noção de conflito e embute uma única política na especificação. Eles propõem raciocinar sobre a sequência de operações de cada lado. Conflito vira uma propriedade verificável: duas operações conflitam quando trocar a ordem muda o resultado, ou quando uma impede a outra. O que sobra não é descartado; fica guardado para resolver depois [@ramsey2001, p. 175 e 180].

As duas escolas acham essencialmente os mesmos conflitos em arquivos, segundo os próprios Ramsey e Csirmaz. A diferença aparece em números. Com estados, 10, 7 e 15 são três números. Com operações, são uma venda de 3 e uma entrega de 5. Em uma migração em que o sistema antigo só entrega o valor final, você está na primeira escola, queira ou não.
:::

Uma observação dos dois últimos autores vale para qualquer regra de relógio. Mesmo com carimbos perfeitos, ordenar pela hora seria discutível, porque cada pessoa decidiu olhando só para a tela do próprio lado [@ramsey2001, p. 176]. Quem gravou depois não gravou *sabendo*.

```svg alt="Três caixas: em cima o último estado comum, 10; embaixo a loja com 7 e a entrega com 15; entre as duas, uma interrogação" legenda="Leia de cima para baixo. Só com os dois números de baixo, vê-se que são diferentes. Com o de cima, vê-se que os dois mudaram, e isso é um conflito."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="120" y="16" width="160" height="58" rx="8" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="38" font-size="15" fill="#a9b7c6" text-anchor="middle">último em comum</text><text x="200" y="63" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><path d="M160 76L104 140M240 76L296 140" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 76L104 140"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M240 76L296 140"/></circle><text x="74" y="112" font-size="15" fill="#6aaeff" text-anchor="middle">mudou</text><text x="326" y="112" font-size="15" fill="#facc15" text-anchor="middle">mudou</text><rect x="24" y="142" width="140" height="58" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="94" y="164" font-size="15" fill="#a9b7c6" text-anchor="middle">loja</text><text x="94" y="190" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">7</text><rect x="236" y="142" width="140" height="58" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="306" y="164" font-size="15" fill="#a9b7c6" text-anchor="middle">entrega</text><text x="306" y="190" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">15</text><text x="200" y="180" font-size="26" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="200" y="224" font-size="15" fill="#fb8b8b" text-anchor="middle">diferentes: e daí?</text></svg>
```

## Quatro vizinhos com que a sincronização é confundida

**Escrita dupla.** Um programa grava em dois lugares, e a queda no meio deixa um deles sem a gravação. É outro defeito, com outra prova, em [aula:duplaescrita]. Aqui há dois programas, cada um gravando em um lugar só, e nenhum deles cai.

**Réplica de leitura.** Há um só lugar para gravar, e a cópia chega atrasada. O problema é ler um valor antigo ([aula:replica]). Quando a réplica começa a aceitar gravação, ela vira o assunto desta aula.

**CRDT.** É um tipo de dado cuja união dá o mesmo resultado em qualquer ordem ([aula:crdt]). Resolve a divergência por construção. Escolher o tipo que perde menos continua sendo decisão de quem conhece o negócio.

**Relógio.** Se a regra de desempate usa a hora, tudo o que [aula:relogio] mostra sobre relógios errados passa a decidir quem tem razão.

Esta aula fica com o que sobra entre elas: o que acontece no encontro de dois sistemas que já existem, foram escritos por equipes diferentes e guardam o mesmo dado em formatos diferentes.

# imagine
## As irmãs acertam no silêncio e enganam em três pontos

A analogia da festa acerta no mais importante. A regra "vale a lista mexida por último" foi combinada de boa-fé, produz duas listas idênticas e leva embora uma mudança verdadeira. Ninguém mentiu e ninguém recebeu aviso.

Ela engana em três pontos.

**As irmãs conseguem conversar.** Uma olha para o nome riscado e pergunta por quê. Dois sistemas trocam valores, e a pergunta "por quê?" não tem campo na mensagem. Se o motivo importa para decidir, alguém precisa ter guardado o motivo antes.

**As irmãs têm a mesma folha.** Nos dois sistemas de uma migração, uma lista pode ter 14 colunas e a outra 40, com nomes cortados e datas em outro formato. Cada viagem é também uma tradução, e uma tradução que perde um pedaço devolve um valor que ninguém escreveu.

**A festa acaba.** Quem organiza uma festa aguenta uma lista ruim até sábado. A sincronização provisória de uma migração pode durar anos, e cada mês acrescenta conflitos que ninguém contou.

Há um conserto barato que a analogia sugere: guardar a lista de ontem. Com as duas listas de hoje e a de ontem, dá para ver que o Caio foi riscado por uma e que a Duda foi acrescentada pela outra. As duas mudanças cabem juntas. É o último estado comum, de papel.

Mas repare no limite. Se uma irmã trocou "Caio, 1 lugar" por "Caio, 2 lugares" e a outra trocou por "Caio, 3 lugares", a lista de ontem mostra que houve conflito e não diz quantas pessoas vêm. Para isso é preciso ligar para o Caio.

# preveja
## "Quase nunca acontece" depende de uma multiplicação

A previsão errada mais comum aparece em toda reunião sobre o assunto: *a chance de os dois lados mexerem na mesma linha ao mesmo tempo é mínima*. Às vezes é verdade. Vale saber de onde vem o número e quando ele deixa de valer.

Um caso real em que foi verdade: James Kistler e M. Satyanarayanan mediram, no sistema de arquivos usado em sua universidade, quantas modificações eram feitas por alguém diferente de quem tinha mexido por último. Mais de 99% vinham da mesma pessoa. A chance de duas pessoas diferentes modificarem o mesmo objeto com menos de um dia de distância era de no máximo 0,75% [@kistler1992, p. 20]. Com esse número, eles escolheram deixar todo mundo gravar e tratar os conflitos depois.

Os próprios autores levantam objeções ao que observaram, entre elas a de que as pessoas podiam estar sendo cautelosas com um sistema experimental [@kistler1992, p. 20]. Há uma objeção maior para nós, que é desta aula: aquele número descreve **arquivos pessoais**. Um arquivo de trabalho tem uma dona. O saldo de um produto na prateleira não tem; ele existe para que muita gente mexa nele.

A conta que substitui o palpite cabe em uma linha. Se o lado A grava uma linha $\lambda_A$ vezes por hora, o lado B grava $\lambda_B$ vezes por hora, e cada mudança leva um tempo $d$ para chegar ao outro lado, então o número médio de pares que se cruzam por hora é

$$ 2\,\lambda_A\,\lambda_B\,d $$

A prova está em "Linha a linha". O que interessa agora é a forma: o número é um **produto**. Se o tráfego dos dois lados dobra, os conflitos quadruplicam. Se a cópia que levava 5 segundos passa a levar 60, multiplicam por 12. E, se um dos lados não grava, o resultado é zero, qualquer que seja o atraso. Esse zero é o argumento inteiro a favor de um só dono.

Há um segundo número, de outro mundo, que aponta para o lado contrário. Quando equipes de software juntam trabalhos feitos em paralelo, Gleiph Ghiotto e colegas citam relatos de que de 10% a 20% das tentativas de junção acabam em conflito que uma pessoa precisa resolver. O estudo deles olhou os conflitos de 2.731 projetos abertos em Java [@ghiotto2020]. As unidades são diferentes, e não se deve comparar 0,75% com 20% como se fossem a mesma medida. A lição é que a taxa depende de como o trabalho é repartido, e não da ferramenta. Uma equipe trabalha de propósito no mesmo arquivo; uma pessoa, no dela.

## A média esconde o arroz

A segunda previsão errada usa a média: *são 20 mil gravações por dia em 10 mil produtos, duas por produto; não vai dar conflito*.

Faça as contas com 30 segundos de atraso e metade das gravações de cada lado. Se todos os produtos forem iguais, cada um recebe uma gravação por dia de cada lado, e a soma dá **6,9 conflitos por dia**. Agora suponha que 100 produtos (o arroz, o feijão, o óleo) recebam metade de todas as gravações. O total continua em 20 mil. Os conflitos passam a **175 por dia**, 25 vezes mais, e quase todos nos 100 produtos que mais importam. São números inventados para a aula; a conta é exata para eles.

A causa está na forma do produto. O total de conflitos soma $\lambda_A\lambda_B$ de cada produto, e uma soma de quadrados cresce quando a carga se concentra, mesmo com o total parado. O modelo de Gray e colegas avisa que supõe acesso igual a todos os objetos, sem pontos quentes [@gray1996, p. 175]. Em um mercado, essa suposição está errada para o lado perigoso.

## Quem confere as telas conclui o contrário do que devia

A terceira previsão: *depois de um mês no ar, as duas bases batem; a sincronização está boa*.

Compare duas equipes. A primeira usa "vale a última gravação" e tem 175 conflitos por dia. As bases batem todos os dias, porque a regra existe para isso. A segunda não tem regra nenhuma e deixa cada lado aplicar o que chega. As bases dela divergem, alguém reclama e a causa é procurada. O relatório de comparação dá nota máxima à equipe que mais perde.

A medida que serve é outra: **quantas gravações foram descartadas, de quem e com que valor**. Ela só existe se a regra de desempate deixar registro do perdedor. Se você guardar uma coisa desta parte, guarde o pedido que se faz a qualquer ferramenta de sincronização: *mostre a lista do que foi descartado ontem*. Lista vazia pode ser ótima notícia ou falta de registro, e é preciso saber qual das duas.

## Prever a escala a partir do piloto

A quarta previsão troca o tamanho. O piloto com uma loja funcionou, então com dez funciona. No modelo de Gray e colegas, a taxa de reconciliações da cópia tardia com muitos donos cresce com o **cubo** do número de nós quando a base não cresce junto; dez vezes mais nós dão mil vezes mais reconciliações [@gray1996, p. 178]. Em uma migração há em geral dois nós, e o cubo assusta menos. O que cresce ali é o tráfego: a cada onda, mais gente grava dos dois lados, e o produto $\lambda_A\lambda_B$ chega ao máximo **no meio da migração**, quando cada lado tem metade.

Isso dá uma previsão que se pode conferir. Se uma fração $x$ das gravações de cada linha já chega pelo sistema novo, os conflitos são proporcionais a $x(1-x)$. Com 10% migrado, a conta dá 0,09. Com 50%, dá 0,25. A primeira onda mostra pouco mais de um terço do pior dia. Quem aprovou a sincronização por causa da primeira onda ainda não viu o problema.

# rodar
## Os mesmos três números, três verdades diferentes

A cópia de valores finais entrega à regra de desempate três números: o último estado comum e o que cada lado mostra agora. O programa abaixo monta três histórias do Mercado Ipê que entregam **exatamente os mesmos três números** e pedem respostas diferentes. Cada mudança é uma soma ("vendi 3") ou um valor fixo ("contei a prateleira e há 7").

```python rodar
base = 10
historias = {
    "venda de 3 e entrega de 5": (("soma", -3), ("soma", 5)),
    "contagem achou 7, entrega de 5": (("fixa", 7), ("soma", 5)),
    "venda de 3, contagem achou 15": (("soma", -3), ("fixa", 15)),
}


def aplicar(valor, mudanca):
    tipo, n = mudanca
    return valor + n if tipo == "soma" else n


for nome, (na_loja, na_entrega) in historias.items():
    telas = aplicar(base, na_loja), aplicar(base, na_entrega)
    loja_antes = aplicar(aplicar(base, na_loja), na_entrega)
    entrega_antes = aplicar(aplicar(base, na_entrega), na_loja)
    print(nome)
    print("  telas antes da cópia:", telas)
    print(
        "  loja primeiro:",
        loja_antes,
        "| entrega primeiro:",
        entrega_antes,
    )
```

As duas telas mostram 7 e 15 nas três histórias. O que muda é o que aconteceu:

- Na primeira, o certo é 12, em qualquer ordem. Duas somas não ligam para a ordem.
- Na segunda, a loja **contou** a prateleira e achou 7. Se contou antes de o caminhão descarregar, há 12 sacos. Se contou depois, há 7, porque os 5 já estavam na prateleira quando ela contou.
- Na terceira, quem contou foi a entrega, e o certo é 15 ou 12.

Uma regra que receba só 10, 7 e 15 vai responder a mesma coisa nas três. Logo, vai errar em alguma. Isso não é falta de esperteza da regra, e a próxima parte transforma a observação em prova.

Há uma lição a mais na segunda história. Nem as **operações** bastam. "Contei 7" e "chegaram 5" ainda deixam a dúvida sobre qual veio primeiro *no mundo*, e a resposta está na doca de carga. É por isso que uma contagem de estoque séria registra a que horas a contagem foi feita e quais entregas já estavam incluídas nela.

## A conta do cruzamento confere com a simulação

O segundo experimento testa a fórmula da parte anterior. Cada lado grava em momentos sorteados, sem ligar para o outro. Conta-se quantos pares, um de cada lado, ficaram a menos de $d$ de distância no tempo.

```python rodar
import random


def simular(por_hora_a, por_hora_b, atraso_s, horas, semente):
    sorteio = random.Random(semente)
    marcas = []
    for lado, taxa in (("A", por_hora_a), ("B", por_hora_b)):
        t = sorteio.expovariate(taxa)
        while t < horas:
            marcas.append((t, lado))
            t += sorteio.expovariate(taxa)
    marcas.sort()
    janela, pares = atraso_s / 3600, 0
    for i, (t, lado) in enumerate(marcas):
        j = i + 1
        while j < len(marcas) and marcas[j][0] - t <= janela:
            pares += marcas[j][1] != lado
            j += 1
    return pares


casos = ((2, 2, 5), (2, 2, 60), (20, 20, 5), (20, 20, 60))
for a, b, d in casos:
    conta = 2 * a * b * d / 3600 * 1000
    contado = simular(a, b, d, 1000, 7)
    print(f"{a:>2} e {b:>2} por hora, atraso {d:>2} s:", end=" ")
    print(f"conta {conta:>7.1f}, simulado {contado}")
```

São mil horas simuladas em cada linha, com semente fixa. Nas linhas com muitos eventos, a conta e a simulação diferem em menos de 5%. Na primeira, 11 esperados viraram 15, e isso também é esperado: um total médio de 11 costuma variar uns 3 para cima ou para baixo.

Leia as linhas em pares. Multiplicar o atraso por 12 multiplica os conflitos por 12. Multiplicar por 10 as gravações dos dois lados multiplica por 100.

::: limite O que a conta supõe
Ela supõe que os dois lados gravam sem combinar. A vida real erra essa suposição nos dois sentidos. Um cliente que usa o aplicativo e em seguida telefona para a loja cria cruzamentos a mais, porque o segundo gesto é provocado pelo primeiro. Turnos separados criam cruzamentos a menos. Trate a fórmula como a primeira estimativa e meça o seu caso com a consulta abaixo.
:::

## Meça os cruzamentos do seu sistema com uma consulta

Você não precisa ligar a sincronização para saber quantos conflitos ela teria. Precisa de um registro de gravações dos dois lados, com linha, lado e hora. A consulta junta o registro com ele mesmo e procura pares de lados opostos dentro da janela de atraso.

```sql rodar
create table gravacao (linha text, lado text, segundo integer);
insert into gravacao values
  ('arroz', 'loja', 100), ('arroz', 'entrega', 118),
  ('arroz', 'loja', 900), ('arroz', 'entrega', 1300),
  ('arroz', 'loja', 1750),
  ('feijão', 'loja', 400), ('feijão', 'entrega', 760),
  ('sal', 'loja', 50), ('sal', 'loja', 60), ('sal', 'loja', 70);
select j.janela, l.linha, count(*) as cruzamentos
from gravacao l
join gravacao e
  on e.linha = l.linha and l.lado = 'loja' and e.lado = 'entrega'
join (values (30), (600)) as j(janela)
  on abs(l.segundo - e.segundo) <= j.janela
group by all
order by j.janela, l.linha;
```

O arroz aparece uma vez com janela de 30 segundos e três vezes com janela de 10 minutos. O feijão só aparece na janela maior. O sal, gravado muitas vezes por um lado só, nunca aparece. A tabela tem dados inventados; troque pelos seus e varie a janela.

Dois cuidados. As horas vêm de dois relógios, e um erro de relógio entra direto na janela: some à janela o maior desvio que você conhece. E a consulta conta cruzamentos **possíveis**. Os que virariam perda dependem do que cada gravação fazia.

## A escolha do dono muda o que a pessoa vê, e não só o que o banco guarda

O terceiro passo compara o caso do arroz em três desenhos, com o que Rosa, no balcão da loja, enxerga em cada um. Os tempos são inventados.

| Desenho | Rosa vende 3 e a tela mostra | Um minuto depois | Se a rede cair |
|---|---|---|---|
| Os dois gravam, vale a última | 7, na hora | 15, sem explicação | Ela continua vendendo, e a conta vem depois |
| Só o novo grava, a loja pede e espera | 12, depois de uma ida e volta | 12 | Ela não consegue vender |
| Só o novo grava, a loja registra um pedido provisório | "7, aguardando confirmação" | 12, confirmado | Ela continua, e alguns pedidos podem ser recusados |

O terceiro desenho é o de Gray e colegas, com mudanças provisórias que o dono executa de novo [@gray1996, p. 180]. Ele não elimina o conflito. Ele transforma uma perda silenciosa em uma **recusa com destinatário**: alguém fica sabendo que a venda não coube, enquanto o cliente talvez ainda esteja por perto.

Repare que nenhum dos três é de graça. O primeiro cobra em perda, o segundo em espera, e o terceiro em uma tela que precisa dizer "ainda não é certo". Escolher é decidir quem paga.

# linhas
## Quando os dois lados divergem: a condição exata

O código da previsão usa uma regra de desempate. Tire a regra por um momento e deixe cada lado aplicar tudo o que chega, na ordem em que chega. É o que faz uma replicação lógica comum sem tratamento de conflito: a documentação do PostgreSQL 19 avisa que uma atualização recebida é aplicada mesmo quando a linha foi mudada no próprio destino, e que isso só chega a ser detectado se o registro de horários de confirmação estiver ligado [@pgconflitos]. Quando esse arranjo termina com os lados diferentes?

Três suposições valem para toda a prova:

1. **Ordem por origem.** O que um lado grava chega ao outro na ordem em que foi gravado.
2. **Entrega completa.** Toda gravação chega, uma vez.
3. **Silêncio no fim.** As gravações param por tempo suficiente para tudo chegar.

Digo que uma gravação $x$ **viu** a gravação $y$ do outro lado quando $y$ já estava aplicada no lado de $x$ no momento em que $x$ foi feita. Duas gravações de lados opostos se **cruzam** quando nenhuma viu a outra.

::: teorema Quando os lados divergem
Seja $a$ a última gravação feita no lado A em um dado e $b$ a última feita no lado B, sem regra de desempate. Depois que tudo chegou, os lados mostram valores diferentes **se, e somente se**, $a$ e $b$ se cruzaram e gravaram valores diferentes. Nesse caso eles terminam trocados: A mostra o valor de $b$, e B mostra o de $a$.
:::

::: demonstracao
O valor final de um lado é o da última gravação aplicada nele. No lado A, são aplicadas as gravações de A, na hora em que são feitas, e as de B, quando chegam. Pela suposição 1, a última de B a chegar é $b$. Logo, o valor final de A é o de $a$ ou o de $b$: o que for aplicado por último ali. O mesmo vale para B.

*Caso 1: $a$ viu $b$.* Em A, $b$ já estava aplicada quando $a$ foi feita, e nada de B chega depois de $b$. Então a última aplicação em A é $a$. Em B, a gravação $b$ foi feita antes de $a$ existir, e por isso $a$ chega depois dela. Nada de A chega depois de $a$. Então a última em B também é $a$. Os lados terminam iguais.

*Caso 2: $b$ viu $a$.* É o caso 1 com os nomes trocados. Os dois terminam com $b$.

*Caso 3: nenhuma viu a outra.* Em A, $b$ não estava aplicada quando $a$ foi feita, logo chega depois, e a última aplicação em A é $b$. Pelo mesmo motivo, a última em B é $a$. Os lados terminam trocados, e são diferentes exatamente quando os valores são diferentes.

*Não há caso 4.* Se $a$ viu $b$ e $b$ viu $a$, então $b$ foi feita antes de $a$ e $a$ antes de $b$, o que é impossível.

Os três casos cobrem tudo, e só o terceiro, com valores diferentes, dá divergência.
:::

Se um dos lados nunca gravou aquele dado, não há o que cruzar, e o outro lado manda. É o caso de um só dono, que reaparece adiante.

O programa confere a prova por força bruta. Para poucas gravações, ele monta **todas** as histórias possíveis (quem viu o quê), executa a cópia em cada uma e compara com o que o teorema previu.

```python rodar
from itertools import combinations_with_replacement, product


def rodar_copia(vistos, minhas, dela):
    aplicadas, ja = [], 0
    for quantas, minha in zip(vistos, minhas):
        aplicadas += dela[ja:quantas] + [minha]
        ja = quantas
    return (aplicadas + dela[ja:])[-1]


def contar(n, m):
    a = [f"a{i}" for i in range(1, n + 1)]
    b = [f"b{i}" for i in range(1, m + 1)]
    casos = divergem = surpresas = 0
    for va, vb in product(
        combinations_with_replacement(range(m + 1), n),
        combinations_with_replacement(range(n + 1), m),
    ):
        ciclo = any(va[i] > j and vb[j] > i for i in range(n) for j in range(m))
        if ciclo:
            continue
        fim_a = rodar_copia(va, a, b)
        fim_b = rodar_copia(vb, b, a)
        cruzadas = va[-1] < m and vb[-1] < n
        casos += 1
        divergem += fim_a != fim_b
        esperado = (b[-1], a[-1]) if cruzadas else (fim_a, fim_a)
        surpresas += (fim_a, fim_b) != esperado
    return casos, divergem, surpresas


for n, m in ((1, 1), (2, 1), (2, 2), (3, 2), (3, 3)):
    casos, divergem, surpresas = contar(n, m)
    print(f"{n} em A, {m} em B: {casos:>3} histórias,", end=" ")
    print(f"{divergem:>2} divergem, {surpresas} contrariam a prova")
```

A coluna da direita precisa ser zero, e é. A do meio mostra outra coisa: com 3 gravações de cada lado, 75 das 175 histórias divergem. Isso não é uma probabilidade, porque as histórias não são igualmente prováveis. É um aviso de que a divergência não mora em um canto exótico.

```svg alt="Duas linhas do tempo, loja e entrega; cada uma grava uma vez e as setas da cópia se cruzam; no fim a loja mostra 15 e a entrega mostra 7" legenda="Leia da esquerda para a direita. As duas setas se cruzam: nenhuma gravação viu a outra. Sem regra, os valores trocam de lado."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="12" y="50" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">loja</text><text x="12" y="180" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">entrega</text><path d="M84 60H330" stroke="#6aaeff" stroke-width="3"/><path d="M84 160H330" stroke="#facc15" stroke-width="3"/><path d="M130 60L262 158M150 160L276 62" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 60L262 158"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 160L276 62"/></circle><circle cx="130" cy="60" r="8" fill="#6aaeff"/><circle cx="150" cy="160" r="8" fill="#facc15"/><text x="130" y="42" font-size="15" fill="#e6edf3" text-anchor="middle">grava 7</text><text x="150" y="188" font-size="15" fill="#e6edf3" text-anchor="middle">grava 15</text><rect x="336" y="38" width="54" height="44" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="363" y="67" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">15</text><rect x="336" y="138" width="54" height="44" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="363" y="167" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">7</text><text x="363" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">no fim</text><text x="200" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">nenhuma viu a outra: os valores trocam</text></svg>
```

## Três consequências que a prova entrega de graça

**A divergência não se conserta sozinha, e a próxima gravação a esconde.** Os lados ficam trocados até alguém gravar de novo. Quando a próxima gravação viaja sem cruzar com nada, os dois voltam a ficar iguais (caso 1), e o conflito anterior deixa de ser visível. Uma comparação feita uma vez por semana encontra só os conflitos dos dados que ninguém mexeu desde então.

**Convergir no fim não absolve o meio.** O teorema olha só para a última gravação de cada lado. Se $a_1$ e $b_1$ se cruzaram e depois veio $a_2$, que viu as duas, os lados terminam iguais. Se $a_2$ foi calculada sobre o valor que apareceu em A, a mudança que perdeu em A está perdida nos dois.

**O atraso não aparece no enunciado.** Reduzir o atraso torna o cruzamento mais raro, pela fórmula $2\lambda_A\lambda_B d$. Enquanto $d$ for maior que zero e os dois gravarem, o caso 3 existe. Copiar mais rápido diminui a conta e não muda o contrato.

## De onde vem o 2 da fórmula

::: teorema Taxa de cruzamentos
Suponha que A grave um dado em momentos independentes, com média de $\lambda_A$ por unidade de tempo, e B, com média $\lambda_B$, sem relação entre os dois. Se uma mudança leva $d_{AB}$ para ir de A a B e $d_{BA}$ para voltar, o número médio de pares cruzados por unidade de tempo é $\lambda_A\lambda_B(d_{AB}+d_{BA})$. Com atrasos iguais, é $2\lambda_A\lambda_B d$.
:::

::: demonstracao
Fixe uma gravação de A no instante $t$. Uma gravação de B no instante $s$ cruza com ela quando nenhuma viu a outra: a de A não tinha chegado a B em $s$, isto é, $s < t + d_{AB}$; e a de B não tinha chegado a A em $t$, isto é, $s > t - d_{BA}$. O intervalo de $s$ tem comprimento $d_{AB} + d_{BA}$. Como B grava sem ligar para A, o número médio de gravações de B nesse intervalo é $\lambda_B(d_{AB}+d_{BA})$. Em uma unidade de tempo há, em média, $\lambda_A$ gravações de A, e a média de uma soma é a soma das médias.
:::

A forma é a mesma do modelo de Gray e colegas para nós que passam um tempo sem conexão. Lá a taxa também cresce com o quadrado do tráfego, com o tempo desligado e com o inverso do tamanho da base [@gray1996, p. 178]. O teorema acima é a versão de um só dado, e por isso deixa somar dados quentes e frios em separado.

A cópia por lote noturno também cabe. Se os lados trocam tudo a cada período $P$, cruzam-se todas as gravações do mesmo período. A média é $(\lambda_A P)(\lambda_B P)$ pares por período, ou $\lambda_A\lambda_B P$ por unidade de tempo. É a fórmula com $d = P/2$, que é a espera média até o lote. Um lote diário equivale a um atraso de 12 horas: 1.440 vezes o de 30 segundos.

## Por que nenhuma regra acerta olhando só os valores

::: teorema Três números não bastam
Não existe função $f(\text{base}, x, y)$ que receba o último estado comum e os dois valores atuais e devolva o valor certo em todas as histórias.
:::

::: demonstracao
Considere estas duas histórias do Mercado Ipê, ambas com base 10, loja em 7 e entrega em 15.

*História 1.* A loja vendeu 3 sacos e a entrega recebeu 5. Há 12 sacos.

*História 2.* A entrega recebeu 5 sacos e registrou. Pouco depois, com esses 5 já na prateleira e antes de a cópia chegar, a loja contou e achou 7: havia sacos furados, que ninguém tinha lançado. Há 7 sacos.

Nas duas, $f$ recebe $(10, 7, 15)$. Uma função devolve um só valor para a mesma entrada. Se devolve 12, erra a história 2. Se devolve 7, erra a história 1. Se devolve qualquer outro número, erra as duas.
:::

A prova cabe em poucas linhas e derruba uma quantidade enorme de discussões. Quando duas pessoas defendem regras diferentes para o mesmo par de valores, muitas vezes as duas têm razão, cada uma pensando em uma história. A saída não é achar a regra mais esperta. É levar mais informação até quem decide (a operação, o motivo, a hora do fato) ou não deixar a pergunta nascer.

## Por que o eco não para sozinho

A cópia costuma ler o diário de gravações do banco (é o que se chama de captura de mudanças, ou CDC). O programa que copia também grava, e a gravação dele entra no mesmo diário. Se a captura não souber distinguir, ela lê o que o próprio copiador escreveu e manda de volta.

::: teorema A marca de origem para o eco entre dois sistemas
Dois sistemas trocam mudanças. Cada um envia ao outro só as mudanças **feitas nele**, e nunca as que recebeu. Se cada envio chega exatamente uma vez, então cada mudança é aplicada exatamente uma vez em cada lado. Sem essa restrição, uma única mudança gera um número ilimitado de envios.
:::

::: demonstracao
Com a restrição, uma mudança feita em A é aplicada em A ao ser feita, é enviada a B e é aplicada em B ao chegar. Em B ela é uma mudança recebida, logo não é enviada. Total: uma aplicação em cada lado e um envio. O mesmo vale para as de B.

Sem a restrição, cada aplicação gera um envio, e cada envio gera uma aplicação do outro lado. Depois de $k$ envios há o envio $k+1$, para todo $k$.
:::

O "exatamente uma vez" da hipótese não vem de graça. Redes repetem mensagens. Para valores finais a repetição é inofensiva; para somas ela conta em dobro. Quem copia operações precisa de um identificador por operação e de memória do que já aplicou ([aula:duplaescrita]).

Os produtos implementam a mesma ideia com nomes diferentes. O PostgreSQL deixa pedir só as mudanças que **não têm origem**, isto é, as que nasceram no próprio servidor (`origin = none`) [@pgassinatura]. O MariaDB põe o número do servidor em cada evento, e um servidor pula, por padrão, os eventos que têm o número dele; a documentação diz que é para quebrar laços sem fim na replicação circular [@mariavars]. O AWS DMS grava uma marca em uma tabela auxiliar dentro da mesma transação, e a tarefa contrária ignora toda transação que toca nessa tabela [@dmscdc].

## Por que comparar valores não substitui a marca

Um atalho comum: "só reenvie se o valor recebido for diferente do que já está aqui". Com uma mudança por vez, funciona: a mudança volta, encontra o mesmo valor e morre. Com duas mudanças próximas, não. O programa abaixo muda um endereço duas vezes seguidas em A. Cada par de letras mostra o número da rua em A e em B, rodada por rodada.

```python rodar
def rodar(marca_origem, rodadas):
    a = b = "Rua 1"
    para_b, para_a, historia = [], [], []
    for endereco in ("Rua 2", "Rua 3"):
        a = endereco
        para_b.append((a, "A"))
    for _ in range(rodadas):
        if para_b:
            novo, origem = para_b.pop(0)
            if novo != b:
                b = novo
                if not (marca_origem and origem == "A"):
                    para_a.append((b, origem))
        if para_a:
            novo, origem = para_a.pop(0)
            if novo != a:
                a = novo
                para_b.append((a, origem))
        historia.append(a[-1] + b[-1])
    return " ".join(historia), len(para_a) + len(para_b)


for marca in (False, True):
    telas, na_fila = rodar(marca, 10)
    print(
        "com origem:" if marca else "sem origem:",
        telas,
        "| na fila:",
        na_fila,
    )
```

Sem a marca, os dois lados piscam juntos entre Rua 2 e Rua 3, para sempre. As duas mudanças correm atrás uma da outra no circuito, e cada uma encontra sempre o valor da outra, que é diferente. A comparação nunca segura nenhuma. Repare no detalhe cruel: ao fim de cada rodada as duas telas estão **iguais**.

Isso não é só um exercício. A documentação do Heroku Connect, que liga um banco PostgreSQL ao Salesforce nos dois sentidos, descreve o comportamento com esse nome (*flip-flop*) quando o mesmo campo muda várias vezes em pouco tempo: o valor antigo volta, some e o novo reaparece segundos ou minutos depois. A mesma página lista registros apagados que revivem por um tempo, contadores que param em 2 quando deveriam chegar a 3 e uma atualização que se perde de vez [@herokurapido]. No caso descrito ali o vaivém termina no valor novo. O dano fica por conta do que alguém gravou durante a piscada.

## Uma tradução que perde um pedaço também é um eco

Até aqui, os dois lados guardavam o mesmo valor. Em uma migração, cada viagem traduz. O novo guarda o nome completo; o antigo guarda 14 letras maiúsculas.

```python rodar
def para_antigo(nome, limite=14):
    return nome.upper()[:limite]


def para_novo_ingenuo(antigo, novo):
    return antigo.title()


def para_novo_com_memoria(antigo, novo):
    return novo if para_antigo(novo) == antigo else antigo.title()


for volta in (para_novo_ingenuo, para_novo_com_memoria):
    novo = "Maria da Conceição Prado"
    print(volta.__name__)
    for viagem in (1, 2, 3):
        antigo = para_antigo(novo)
        novo = volta(antigo, novo)
        print(f"  viagem {viagem}: antigo {antigo!r}, novo {novo!r}")
    print("  o antigo corrige:", volta("MARIA C PRADO", novo))
```

```svg alt="Um nome completo desce para o sistema antigo cortado em 14 letras maiúsculas e volta ao novo cortado" legenda="Siga as setas. Nenhuma pessoa mudou o nome. A ida cortou, e a volta tratou o corte como correção."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="20" y="20" width="360" height="50" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="40" font-size="15" fill="#34d399" text-anchor="start">novo</text><text x="34" y="61" font-size="16" fill="#e6edf3" text-anchor="start">Maria da Conceição Prado</text><path d="M120 72V108" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M120 72V108"/></circle><text x="134" y="95" font-size="15" fill="#a9b7c6" text-anchor="start">traduz: 14 letras maiúsculas</text><rect x="20" y="110" width="220" height="50" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="34" y="130" font-size="15" fill="#facc15" text-anchor="start">antigo</text><text x="34" y="151" font-size="16" fill="#e6edf3" text-anchor="start">MARIA DA CONCE</text><path d="M120 162V198" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M120 162V198"/></circle><text x="134" y="185" font-size="15" fill="#a9b7c6" text-anchor="start">volta ingênua</text><rect x="20" y="200" width="360" height="42" rx="8" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="34" y="227" font-size="16" fill="#e6edf3" text-anchor="start">Maria Da Conce</text><text x="366" y="227" font-size="15" fill="#fb8b8b" text-anchor="end">ninguém escreveu isto</text></svg>
```

A primeira volta destruiu o nome. Nenhuma pessoa mexeu em nada: a mudança foi ao antigo, voltou traduzida e parecia uma correção. A segunda função resolve com uma pergunta antes de gravar: *o que veio do antigo é só a tradução do que eu já tenho?* Se é, não houve mudança. Quando o antigo corrige o nome de verdade, a correção passa, e aparece o preço honesto: o novo perde os acentos, porque o antigo nunca os teve.

Nate Foster e colegas deram nome às duas leis que evitam o estrago. Eles chamam de **lente** um par de funções: uma tira a visão reduzida, a outra devolve essa visão ao original. A primeira lei diz que devolver sem mudar nada não muda o original. A segunda diz que o que foi devolvido aparece por inteiro na próxima leitura [@foster2007, p. 6 da versão das autoras e autores].

Há um detalhe que muda a conversa com o negócio: para a mesma ida existem **muitas voltas possíveis**. Se o antigo só tem o nome e o novo tem nome e apelido, uma correção do nome no antigo deve manter o apelido, apagar ou sugerir outro? François Bancilhon e Nicolas Spyratos trataram disso em 1981, para visões de banco de dados. A mudança na visão é traduzida mantendo parada a parte que a visão não mostra, e a escolha dessa parte **determina a política de atualização** [@bancilhon1981]. Escolher a função de volta parece um detalhe de programação e é uma regra de negócio.

::: teorema Uma tradução bem comportada não faz eco
Sejam $p$ a tradução do novo para o antigo e $r(\text{antigo}, \text{novo})$ a volta. Se $r(p(n), n) = n$ para todo $n$, então uma mudança feita no novo, levada ao antigo e trazida de volta não altera o novo.
:::

::: demonstracao
O novo grava $n$. O antigo recebe $p(n)$. A volta calcula $r(p(n), n)$, que por hipótese é $n$. O novo já tem $n$, logo nada muda e nada é reenviado.
:::

A função ingênua quebra a hipótese, porque ignora o segundo argumento. Esse é o teste que se deve escrever antes de ligar qualquer sincronização: para cada tabela, pegue mil linhas reais do novo, faça ida e volta sem tocar em nada e conte quantas mudaram. O número certo é zero. É um teste de uma tarde, e ele encontra acento, fuso horário, centavo, campo vazio que vira zero e zero à esquerda que some.

## Um só dono: o que a prova garante e o que ela não diz

::: teorema Com um dono, a cópia termina igual
Um dado tem um só dono. O dono numera cada gravação aceita: 1, 2, 3 e assim por diante. A cópia guarda o número da versão que tem e só aplica uma mudança com número maior. Então, assim que a última versão chegar, a cópia fica igual ao dono, mesmo que as mensagens cheguem repetidas e fora de ordem. Além disso, toda condição que o dono confere ao gravar vale em todos os valores que a cópia mostra.
:::

::: demonstracao
A versão guardada na cópia nunca diminui, porque só números maiores são aplicados. Seja $v$ a última versão numerada pelo dono. Quando $v$ chega, ou a cópia tem uma versão menor e aplica $v$, ou já tinha $v$. Nenhum número maior existe, logo ela fica em $v$ dali em diante, qualquer que seja a ordem do que ainda chegar. Todo valor mostrado pela cópia foi, em algum momento, um valor aceito pelo dono (ou o valor inicial), e por isso cumpre a condição conferida.
:::

```python rodar
from itertools import permutations


def dono_recebe(pedidos, minimo=0, inicio=10):
    valor, vistos, registro = inicio, set(), []
    for codigo, soma in pedidos:
        if codigo in vistos:
            continue
        vistos.add(codigo)
        if valor + soma >= minimo:
            valor += soma
            registro.append((len(registro) + 1, valor))
    return valor, registro


def copia_recebe(registro):
    versao, valor = 0, 10
    for nova, v in registro:
        if nova > versao:
            versao, valor = nova, v
    return valor


def testar(pedidos):
    total = iguais = negativos = 0
    finais = set()
    for chegada in set(permutations(pedidos)):
        valor, registro = dono_recebe(chegada)
        finais.add(valor)
        negativos += min(v for _, v in registro) < 0
        for entrega in permutations(registro + registro[:1]):
            total += 1
            iguais += copia_recebe(entrega) == valor
    return total, iguais, negativos, sorted(finais)


pedidos = [("p1", -3), ("p2", 5), ("p3", -9), ("p1", -3)]
total, iguais, negativos, finais = testar(pedidos)
print("entregas testadas:", total)
print("cópia igual ao dono:", iguais)
print("vezes em que o estoque ficou negativo:", negativos)
print("resultados possíveis no dono:", finais)
```

O programa testa todas as ordens de chegada dos pedidos ao dono, com um pedido repetido, e todas as ordens de entrega à cópia, com uma mensagem repetida. A cópia termina igual ao dono nas 198, e o estoque nunca fica negativo.

A última linha merece atenção. O dono pode terminar com 3, 6 ou 12 sacos, conforme a ordem em que os pedidos chegam. **Ter um dono não elimina a corrida; elimina a dúvida.** Há uma ordem, ela foi escolhida em um lugar só, e quem teve o pedido recusado ficou sabendo.

O teorema também não diz três coisas: que a cópia está atualizada agora, que uma regra envolvendo dois dados com donos diferentes está protegida, e o que acontece no dia em que o dono muda. A troca de dono é o assunto de [aula:fonteverdade].

# quebre
## Num anel, quem sai de cena deixa mensagens sem dono

A marca de origem resolve o eco entre dois sistemas. Migrações raramente têm só dois: há o antigo, o novo, o aplicativo de vendas e a base de relatórios. Com três ou mais, aparece uma escolha.

Se cada par tem ligação direta, a regra "só envio o que nasceu aqui" continua valendo. Se as mudanças passam por um vizinho para chegar ao outro, o vizinho precisa repassar o que não é dele, e quem encerra a viagem é a origem, quando a mensagem dá a volta completa. O programa mostra o que acontece quando a origem deixou o anel.

```python rodar
def voltas(anel, origem, ignorar=(), limite=12):
    aplicadas = {servidor: 0 for servidor in anel}
    i = anel.index(origem) if origem in anel else 0
    for viagem in range(1, limite + 1):
        i = (i + 1) % len(anel)
        servidor = anel[i]
        if servidor == origem or origem in ignorar:
            return aplicadas, f"parou na viagem {viagem}"
        aplicadas[servidor] += 1
    return aplicadas, f"ainda gira depois de {limite} viagens"


print("anel inteiro:     ", *voltas([1, 2, 3, 4], origem=3))
print("servidor 3 saiu:  ", *voltas([1, 2, 4], origem=3))
print(
    "3 na lista ignora:",
    *voltas([1, 2, 4], origem=3, ignorar=(3,)),
)
```

```svg alt="Anel de quatro servidores em que o 3 saiu; uma ligação nova vai do 2 ao 4, e um ponto amarelo gira entre 1, 2 e 4" legenda="O ponto amarelo é uma mudança criada pelo servidor 3. Quem deveria encerrá-la não está mais no caminho."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M92 58H172M204 88V136M172 166H92M60 136V88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M204 88V136M172 166H92" stroke="#0f1419" stroke-width="4"/><path d="M204 88V136M172 166H92" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6" fill="none"/><path d="M182 84L84 144" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M60 136V88L60 58H204L60 166V136"/></circle><rect x="30" y="32" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><rect x="174" y="32" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="204" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><rect x="174" y="140" width="60" height="52" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="173" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><rect x="30" y="140" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="173" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="204" y="214" font-size="15" fill="#fb8b8b" text-anchor="middle">saiu</text><text x="320" y="70" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">+5</text><text x="320" y="92" font-size="15" fill="#e6edf3" text-anchor="middle">criado pelo 3</text><text x="320" y="112" font-size="15" fill="#e6edf3" text-anchor="middle">só o 3 sabe</text><text x="320" y="132" font-size="15" fill="#e6edf3" text-anchor="middle">encerrar</text><text x="132" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">a mensagem gira entre 1, 2 e 4</text></svg>
```

Com o servidor 3 fora, ninguém reconhece a mensagem dele. Ela gira para sempre, e o limite de 12 viagens é só do exemplo. Se a mensagem for uma soma, cada volta soma de novo.

O MariaDB, por exemplo, quebra o laço porque cada servidor pula os eventos que têm o próprio número [@mariavars]. A proteção mora no servidor de origem, e some com ele. O produto também deixa configurar uma lista de servidores cujos eventos devem ser ignorados: eles não são guardados nem aplicados [@mariaignora]. Usar essa lista ao retirar alguém do anel é a leitura da aula. A lição serve para qualquer produto: **o roteiro de desligar um sistema precisa incluir as mensagens dele que ainda estão em viagem**. O dia do desligamento do antigo é o dia em que esse defeito nasce.

## Cada regra de desempate perde alguma coisa, e dá para dizer o quê

O programa aplica cinco regras a quatro casos. Em cada caso, a resposta certa é conhecida porque a história foi inventada. "Soma dif." é a regra que soma as diferenças dos dois lados em relação ao último estado comum.

```python rodar
casos = {
    "venda e entrega": dict(base=10, A=(1, "soma", -3), B=(2, "soma", 5), certo=12),
    "venda e contagem": dict(base=10, A=(1, "soma", -3), B=(2, "fixa", 9), certo=9),
    "relógio de A atrasado": dict(base=10, A=(1, "fixa", 8), B=(2, "fixa", 9), certo=8),
    "duas vendas do mesmo saco": dict(base=1, A=(1, "soma", -1), B=(2, "soma", -1), certo=0),
}


def valor(base, mudanca):
    _, tipo, n = mudanca
    return base + n if tipo == "soma" else n


def ultima(c, a, b):
    return b if c["B"][0] > c["A"][0] else a


regras = {
    "última": ultima,
    "A manda": lambda c, a, b: a,
    "maior": lambda c, a, b: max(a, b),
    "menor": lambda c, a, b: min(a, b),
    "soma dif.": lambda c, a, b: a + b - c["base"],
}
print(f"{'':<26}" + "".join(f"{r:>10}" for r in regras) + "   certo")
for nome, c in casos.items():
    a, b = valor(c["base"], c["A"]), valor(c["base"], c["B"])
    saidas = [f(c, a, b) for f in regras.values()]
    marcas = [f"{s}{' ok' if s == c['certo'] else '   '}" for s in saidas]
    print(
        f"{nome:<26}" + "".join(f"{m:>10}" for m in marcas),
        end="",
    )
    print(f"{c['certo']:>8}")
```

Nenhuma coluna tem quatro acertos que se sustentem. Leia caso a caso:

- **Venda e entrega.** Só somar as diferenças acerta. Todas as outras escolhem um lado e jogam fora o trabalho do outro.
- **Venda e contagem.** A contagem foi feita depois da venda e já a inclui. Somar as diferenças desconta a venda duas vezes.
- **Relógio de A atrasado.** Os dois lados fixaram um valor, e o de A foi o último de verdade, mas o relógio dele marca antes. "A última" erra por causa do relógio. "A manda" acerta por sorte.
- **Duas vendas do mesmo saco.** Quatro colunas mostram zero e recebem "ok". Mesmo assim, duas pessoas pagaram pelo único saco. O número está certo e o serviço está errado. A única regra que denuncia o problema é a que "errou": o −1 diz que falta um saco.

O último caso é o mais importante da tabela. Uma regra de desempate conserta **o dado**. A promessa feita a alguém fora do sistema continua feita.

| Regra | O que ela perde sempre | Quando é aceitável |
|---|---|---|
| Vale a última gravação | A outra gravação, inteira; e, com relógio errado, a mais nova | O valor novo substitui o antigo sem depender dele, como a preferência de idioma |
| Um lado tem prioridade | Tudo o que o lado fraco mudou durante o cruzamento | O lado fraco é cópia que não deveria gravar, e a regra só limpa exceções |
| Fica o maior (ou o menor) | O sentido: uma correção para baixo nunca vence | O dado só anda em uma direção, como a data do último acesso |
| Somar diferenças | A garantia de limite e o sentido de uma contagem | Contador sem limite, com cada operação identificada |
| Juntar campo a campo | As regras que ligam um campo a outro | Os campos são mesmo independentes |
| Guardar as duas versões | O tempo de quem vai escolher, e a clareza de quem lê antes disso | Há uma pessoa com prazo para escolher |
| Recusar a segunda | A autonomia do lado que recebeu a recusa | O dono está no ar, ou a pessoa pode esperar |

Quando Gray e colegas escreveram, em 1996, um banco comercial já oferecia doze regras prontas, com prioridade por local, por hora ou por valor, além de regras escritas por quem usa [@gray1996, p. 179]. A abundância diz algo. Se houvesse uma regra boa para todos os casos, o menu teria um item.

## Juntar campo a campo cria uma linha que ninguém escreveu

Juntar por campo parece prudente: se a loja mudou o preço e a entrega mudou o peso, guarde os dois. Muitas ferramentas oferecem isso. O defeito aparece quando os campos se explicam um ao outro.

Marcos se mudou. O balcão corrigiu a rua, e o aplicativo, no mesmo minuto, corrigiu o CEP para o de outro endereço, onde ele recebe encomendas. Cada lado tinha um endereço completo e possível. A união tem a rua de um e o CEP do outro, e nenhuma entrega chega. Outro exemplo: a análise baixou o limite de Rosa para 500 e, do outro lado, o atendimento marcou a conta como "sem restrição" com base no limite antigo.

A proteção é decidir a **unidade de conflito** antes: quais campos mudam juntos ou não mudam. Endereço é uma unidade. Limite e situação da conta, também. Douglas Terry e colegas chegaram a essa conclusão construindo o Bayou, um sistema para aparelhos que passavam muito tempo sem conexão. Em uma agenda de salas, olhar o arquivo inteiro acusa conflito demais; olhar cada linha acusa de menos. O conflito de verdade é duas reuniões na mesma sala com horários que se sobrepõem, e só quem conhece agenda sabe disso [@terry1995, p. 3].

Eles levaram a ideia ao fim. Cada gravação viaja com três partes: a mudança, uma **pergunta de conferência** com a resposta esperada e um procedimento para o caso de a resposta ser outra [@terry1995, p. 4]. Uma transferência de 100 não pergunta se o saldo continua em 150. Pergunta se ainda há pelo menos 100, que é o que importa [@terry1995, p. 5]. Dá para copiar isso sem copiar o sistema: *no lugar do valor, envie o pedido e a condição para que ele ainda faça sentido*.

## Apagar, criar e numerar: três conflitos que não são de valor

**Apagar contra mudar.** A loja apagou o produto, e a entrega mudou o preço dele. Se a mudança chega depois, o que fazer? O PostgreSQL 19 pula a atualização quando a linha não existe mais, e só distingue "foi apagada por outra origem" de "nunca existiu" se duas opções estiverem ligadas para guardar as linhas mortas [@pgconflitos]. Ferramentas que inserem quando não encontram fazem o contrário: o produto renasce. As duas escolhas são defensáveis, e a pior situação é não saber qual está em uso.

**Criar contra criar.** Duda se cadastrou na loja e no aplicativo na mesma tarde. São dois registros, com dois números, e nenhuma regra de desempate os enxerga, porque as chaves são diferentes. Não há conflito no banco. Há um problema de identidade, que se resolve com uma chave do mundo real e com alguém decidindo se duas linhas são a mesma pessoa.

**Numerar contra numerar.** Os dois lados criam o pedido 1001. Aqui a chave é igual e as coisas são diferentes. No PostgreSQL, uma inserção que viola uma chave única gera erro e **para a replicação** até alguém resolver [@pgconflitos]. O MariaDB oferece um passo e um deslocamento de numeração, pensados para replicação entre servidores que gravam: com passo 2, um gera ímpares e o outro, pares [@mariavars]. Em uma migração, uma faixa de números para cada lado, combinada antes do primeiro dia, resolve por muito menos do que qualquer conserto posterior.

## O que os produtos prometem, com as palavras certas

As páginas abaixo foram lidas em 29 de dezembro de 2026. Produtos mudam; confira a versão que você usa.

| Produto | O que acontece no conflito | O que fica registrado |
|---|---|---|
| PostgreSQL 19, replicação lógica | A atualização que chega é aplicada; violação de chave única para tudo | Registro no log e contagem por tipo; alguns tipos exigem opções ligadas [@pgconflitos] |
| AWS DMS, nos dois sentidos | Não detecta nem resolve; o uso indicado é para dados que só um lado altera | A documentação manda usar a validação de dados para achar diferenças [@dmscdc] |
| DynamoDB, tabelas globais com consistência eventual | Vale a última gravação | A orientação é escolher por onde se grava, para evitar o conflito [@dynamomodos] |
| CouchDB | Guarda as duas versões e escolhe uma vencedora igual em todos os lados | A versão escondida só aparece para quem pergunta por ela [@couchconflitos] |
| Azure SQL Data Sync | O centro vence ou o membro vence, para o grupo inteiro | Serviço com retirada marcada para 30 de setembro de 2027 [@azuresync] |

A linha do DMS costuma surpreender. A página diz com clareza que o recurso não pretende ser uma solução completa com vários donos e descreve o uso para o qual foi feito: um dado alterado por uma aplicação em um nó **nunca** é alterado por outra no outro nó [@dmscdc]. Ou seja, a ferramenta "bidirecional" foi desenhada para dois fluxos de um sentido só.

A linha do CouchDB merece o elogio e o aviso. Nenhuma versão é destruída. Mas a leitura comum devolve a vencedora sem indicar que há outra, e a própria documentação diz que, se ninguém juntar as versões, a mudança escondida estará perdida na prática [@couchconflitos]. Guardar o perdedor só ajuda se alguém olhar.

A linha da Azure traz uma lição de outro tipo. A sincronização provisória pode durar mais do que o produto que a faz.

## 954 gravações, e uma equipe para olhar

Em outubro de 2018, uma interrupção de rede fez dois centros de dados do GitHub aceitarem gravações que o outro não tinha. A aula [aula:replica] conta o episódio. Interessa aqui o que sobrou. Em um dos conjuntos de bancos mais movimentados, 954 gravações ficaram só de um lado. A empresa descreveu o trabalho seguinte: analisar os registros e separar o que podia ser reconciliado por programa do que exigiria falar com as pessoas. Uma parte já tinha sido resolvida por quem usava o serviço, que notou a falta e refez a ação [@github2018].

Três coisas para levar. O tempo de cruzamento foi curto e a lista mesmo assim teve centenas de itens. Só havia lista porque os registros foram preservados. E parte do conserto foi feita de graça pelas pessoas prejudicadas, o que raramente aparece na conta do projeto.

## O Pix escolheu um dono e escreveu a regra

No Pix, a chave de uma pessoa fica em um diretório central do Banco Central, o DICT. Cada instituição mantém também uma base própria. São centenas de cópias, com programas diferentes. O manual operacional não deixa espaço para "vale a última": o que existe só no diretório deve ser incluído na base do participante; o que existe só no participante deve ser removido; e, se os valores divergem, a correção é feita na base do participante, **exatamente como consta no DICT** [@dict2026, p. 62].

O fluxo de exclusão mostra a ordem que acompanha essa escolha. A instituição pede a exclusão ao DICT, o DICT confere e exclui, e só depois da confirmação ela atualiza a própria base [@dict2026, p. 18]. Primeiro o dono, depois a cópia. A conferência entre as bases, que é engenhosa, está em [aula:reconciliar].

O caso tem uma condição que a sua empresa pode não ter: um regulador com autoridade para dizer quem manda. Dentro de uma empresa, essa autoridade precisa ser combinada, e é mais difícil do que instalar a cópia.

## Quando o dono custa mais do que o conflito

Preferir um dono não é um dogma, e dá para fazer a conta que o derruba. Chame de $w$ o custo de uma gravação que precisa esperar pelo dono: o segundo a mais, a tela que não responde quando ele cai. Chame de $L$ o custo de uma mudança perdida em um cruzamento. O lado que não é dono grava $\lambda_B$ vezes por dia, e o lado dono, $\lambda_A$ vezes.

Com um dono, paga-se $\lambda_B w$ por dia. Com os dois sentidos, paga-se $2\lambda_A\lambda_B d\,L$. O dono sai mais barato quando

$$ \frac{L}{w} > \frac{1}{2\,\lambda_A\,d} $$

O $\lambda_B$ desapareceu. Não importa quanto o outro lado grava; importam a frequência do dono e o atraso. Dois exemplos, com 30 segundos de atraso:

- **Arroz**, gravado 50 vezes por dia no lado dono: o limite é 28,8. Se uma venda perdida custa mais do que 29 esperas, o dono compensa. Quase sempre custa.
- **Telefone**, gravado uma vez por ano no lado dono: o limite passa de 525 mil. Perder uma mudança de telefone precisaria custar mais do que meio milhão de esperas.

A segunda conta parece absolver os dois sentidos para dados parados. Ela absolve com uma condição: as mudanças precisam ser independentes. Quando a mesma pessoa avisa os dois canais no mesmo dia, o cruzamento deixa de ser raro. A conta também supõe um valor médio para $L$, e há perdas que não se compensam com média, como a alergia que sumiu de um prontuário. Use a desigualdade para achar os campos em que **não vale a pena brigar**, e gaste a energia nos outros.

## E se os dois esquemas usarem um banco só?

Há uma saída que quase nunca é lembrada na reunião. Kai Herrmann e colegas construíram um protótipo em que duas versões do esquema convivem sobre **um** conjunto de dados. Cada aplicação enxerga as suas tabelas, que são visões, e gatilhos gerados por programa traduzem as gravações. O dado fica guardado de um lado só, e quem administra pode trocar esse lado depois [@herrmann2017, p. 1 e 4 da versão no arXiv].

Sem duas cópias não há cruzamento. O problema que sobra é o da tradução, tratado com as leis das lentes. O limite é evidente: as duas versões precisam caber no mesmo banco. Um sistema antigo em outro tipo de máquina fica de fora. Quando a "migração" é uma mudança de esquema dentro do mesmo banco, vale fazer a pergunta antes de instalar qualquer cópia; o caminho com duas versões no ar está em [aula:expandir].

## Quem paga pela mudança que sumiu

A perda silenciosa tem endereço. Quem perde quase sempre é quem estava no lado mais fraco: a pessoa atendida por telefone, a loja com internet ruim, quem corrigiu o cadastro no balcão porque não usa o aplicativo. Se a regra é "o digital vence", ela decide contra um grupo de pessoas sem nunca dizer isso.

Pierce e Vouillon tocam na mesma questão ao comentar um sistema que escolhia pela hora. Se um arquivo muda ao mesmo tempo em Calcutá e em São Francisco, e as versões se encontram de madrugada em Joanesburgo, **a quem se avisa?** [@pierce2004, p. 6]. Eles reconhecem que, com dezenas de milhares de cópias, fazer alguma coisa pode ser melhor do que parar. Mas a pergunta fica de pé, e em uma migração a resposta costuma ser um nome e um telefone que ninguém anotou.

Duas obrigações saem daí, e as duas são desta aula. Primeira: toda gravação descartada fica guardada com o valor, a hora, a origem e o motivo. Uma dissertação da USP propõe um modelo nessa direção, com metadados e várias versões do dado, para que uma resolução errada possa ser auditada e corrigida depois, sem destruir nada; o resumo relata o uso na integração de dois sistemas reais [@duarte2011]. Segunda: se a mudança descartada veio de uma pessoa, ela é avisada. Um "não conseguimos gravar sua alteração" incomoda muito menos do que uma entrega na rua antiga.

# agora
## Um inventário de uma página, antes de escolher qualquer ferramenta

Separe uma tarde e uma pessoa de cada sistema. Para cada campo que aparece dos dois lados, preencha uma linha. Esta é a folha do Mercado Ipê, com dados inventados:

| Campo | Quem grava hoje | Cruzamentos em 7 dias (janela de 60 s) | Se perder uma mudança | Decisão |
|---|---|---|---|---|
| Quantidade | Loja e entrega | 212 | Vende o que não existe | Dono: novo. A loja envia pedido |
| Preço | Loja | 0 | Cobra errado | Dono: antigo. Retirar a permissão da entrega |
| Peso | Entrega | 0 | Frete errado | Dono: novo |
| Telefone do cliente | Loja e aplicativo | 3 | Não consegue avisar | Dono: novo. A loja grava por uma tela do novo |
| Observação | Loja e entrega | 9 | Pouco | Duas colunas, uma por lado |

A última linha mostra o conserto mais barato de todos: **não era o mesmo dado**. A loja anotava sobre o produto, e a entrega, sobre o caminho. Com uma coluna para cada, o conflito deixa de existir. Procure esse caso antes de discutir regra.

A coluna do meio sai da consulta de "Veja rodar". Se não houver registro para fazer a consulta, essa é a primeira tarefa, e ela não depende de nenhuma ferramenta nova.

## Uma coluna a mais: de onde vem cada valor

O eco técnico, que a marca de origem detém, tem um parente que nenhuma ferramenta detém. Uma equipe calcula um número, grava em outro sistema e, meses depois, outra pessoa da mesma equipe lê aquele campo como se fosse notícia de fora. A mudança não ficou girando entre dois bancos. Ficou girando entre duas pessoas que não se falaram.

Na prática da autora, que é experiência e não pesquisa, a folha do Mercado Ipê ganha uma coluna antes de qualquer debate sobre dono: o **sentido** do campo, visto de quem está lendo. São três marcas.

| Marca | O que quer dizer | O que se pode fazer com o campo |
|---|---|---|
| **Nasce lá** | Alguém digita ou mede naquele sistema | Ler como fonte |
| **Passa por lá** | Veio de um terceiro sistema | Ir ao terceiro |
| **É nosso** | Um processo desta equipe gravou | Não ler de volta. Usar os dados que o formaram |

A norma do W3C para descrever procedência separa ideias parecidas com estas: a geração, que é produzir algo novo; a derivação, que liga o resultado ao que foi usado; e a atribuição, que liga o resultado a um responsável [@provdm]. A folha pergunta as três coisas em linguagem de reunião. Quem produziu? A partir de quê? Quem responde?

Preencher levou uma tarde. Quatro campos saíram em dez minutos. O quinto travou a sala.

O campo se chamava **classe do cliente**: A, B ou C. Jonas, da loja, usa a classe para decidir quem paga a prazo. Noemi, da entrega, usa para escolher quem recebe primeiro. Jonas disse que quem grava é a entrega. Noemi disse que é a loja. Os dois falavam a verdade sobre o que sabiam. E nenhum dos dois queria o campo, porque **quem aparece como dono passa a receber a reclamação** do cliente que caiu de A para C.

Marshall Van Alstyne, Erik Brynjolfsson e Stuart Madnick estudaram por que tantos esforços de padronizar bancos falham. Uma razão típica, dizem, é que as áreas não tinham incentivo ou precisavam de mais autonomia local [@vanalstyne1993]. Lemos o resumo do texto de trabalho. Ele ajuda a ler a cena sem acusar ninguém: Jonas e Noemi não fugiam do trabalho. Recusavam um custo que vinha sem nada em troca.

Iolanda, que recomenda a arquitetura e não chefia nenhum dos dois, viu três saídas.

- **Nomear um dono ali mesmo.** Resolve a folha e cria um dono no papel, que não sabe corrigir o valor.
- **Copiar o campo como está, por enquanto.** O relatório sai no prazo, com um número que ninguém defende.
- **Deixar o campo de fora, com data**, até alguém descobrir quem o grava.

Ela escolheu a terceira. O relatório por classe atrasou três semanas, e Noemi, que precisava dele, ficou insatisfeita com razão. Iolanda escreveu o motivo na folha e o nome de quem investigaria: o dela.

O registro de gravações deu a resposta. Em trinta dias, a classe tinha mudado 412 vezes, sempre às 2h, sempre pela mesma conta: uma rotina da própria equipe de integração, feita dois anos antes, que calculava a classe a partir das entregas atrasadas. **O campo era nosso.** A loja negava prazo a clientes porque a entrega tinha atrasado com eles, e ninguém na cooperativa havia decidido isso.

A reunião seguinte foi mais curta. Já não se discutia quem ficava com um problema, e sim que regra a cooperativa queria. Jonas e Noemi descobriram que precisavam de duas classes, com dois nomes. Como a observação da folha, também aqui **não era o mesmo dado**.

::: exercicio A linha que ninguém quer
Em uma reunião, duas áreas dizem que a outra grava o campo "situação do fornecedor". O prazo do projeto é sexta-feira. Escreva o que você diz na sala, em até quatro frases, e o que põe na folha.
:::

::: solucao
**Na sala.** "Então hoje não sabemos quem grava, e isso já é um achado. Não vou pôr o nome de ninguém sem que a pessoa possa corrigir o valor. O campo fica fora da entrega de sexta. Eu procuro no registro de gravações e volto na quarta com a conta que o altera."

**Na folha.** Sentido: desconhecido. Dono: em aberto. Quem investiga e até quando. O que fica sem o campo, e quem foi avisado.

**Critérios.** Tratou as duas respostas como sinceras? Recusou o dono de fachada? Assumiu a investigação com data, em vez de deixá-la "para as áreas"? Avisou quem perde com a espera? Quem escreveu "dono: a definir" e parou aí criou a linha que vai continuar igual daqui a um ano.
:::

Quem é principal guarda desse caso uma regra para o desenho seguinte: todo campo calculado leva no nome, ou na descrição, o processo que o calcula. Quem dirige se preocupa com outra parte. Durante dois anos, uma regra de crédito valeu para os cooperados sem que alguém a tivesse aprovado.

## Se os dois sentidos forem inevitáveis, sete itens

1. A razão está escrita, com data para acabar. "Provisório" sem data não é provisório.
2. A mudança carrega origem, identificador e hora do fato.
3. A ida e volta de mil linhas reais, sem mudar nada, altera zero linhas.
4. A unidade de conflito está definida para cada grupo de campos.
5. O perdedor fica guardado e há uma lista diária do que foi descartado.
6. A lista tem uma pessoa responsável e um prazo.
7. O roteiro de desligar trata as mensagens do sistema que sai.

Se a equipe não consegue cumprir o item 5, a regra é "perder em silêncio", qualquer que seja o nome na tela de configuração.

## A lista do que foi descartado chega com o nome de quem perdeu
O item 5 pede uma lista diária. Esta é a primeira que o Mercado Ipê recebeu, em uma terça-feira, com os números inventados resumidos:

| Quem gravou | Gravações no dia | Descartadas |
|---|---|---|
| Balcão, usuária Rosa | 310 | 19 |
| Balcão, outras pessoas | 190 | 12 |
| Aplicativo | 640 | 6 |

Ulisses, que cuida do aplicativo, lê e conclui em voz alta: "A Rosa precisa de treinamento". Lourdes, que coordena o balcão, pede que a lista pare de circular.

### Refaça a conta antes de tomar partido
Rosa perdeu 19 de 310, ou 6,1%. O resto do balcão perdeu 12 de 190, ou 6,3%. Ela aparece mais porque **trabalha mais**. E o balcão inteiro perde 6,2%, contra 0,9% do aplicativo, por um motivo que a tabela não conta: a regra em vigor diz que, no cruzamento, o aplicativo vence. As 31 mudanças de telefone e endereço foram descartadas por uma decisão de projeto. Rosa digitou certo. As 6 do aplicativo perderam para outra gravação do próprio aplicativo.

A lista era verdadeira em cada linha. Faltava a coluna que explicava as outras.

Derek Heraghty, Sidney Dekker e Andrew Rae mostraram como isso muda a decisão de quem lê. Contaram o mesmo acidente de obra de três maneiras a 93 pessoas do setor de construção e pediram três recomendações a cada uma. No relato tradicional, centrado no erro humano, 27,6% das propostas miravam pessoas. No que descrevia o sistema, 8%; no que trazia várias versões, 5,2%. Só leitores do primeiro pediram punição, e foram quatro propostas [@heraghty2018, p. 3 e 5-6]. Há um limite sério: os outros dois relatos traziam também mais informação. Estilo e conteúdo vieram misturados. E responder a um questionário não é decidir na própria empresa [@heraghty2018, p. 7-8].

Ulisses leu um relato de uma linha só. Concluiu o que ele convidava a concluir.

### Três interesses, e uma lista que serve mal a todos
**Ulisses** responde por um indicador de conflitos por dia. Escolheu "o aplicativo vence" porque era a regra mais curta de explicar, e ninguém lhe mostrou o que ela custava.

**Lourdes** já viu relatório virar ranking. Quer esconder os nomes para proteger a equipe. Se conseguir, some também a única pista de quem precisa ser chamado de volta.

**Rosa** quer a lista mais do que os dois. Na terça, ela disse a dezenove pessoas "pronto, corrigi". Era mentira, e ela não sabia.

Iolanda, que recomenda a arquitetura, propõe duas folhas no lugar de uma. A da gestão traz regra, campo, canal e quantidade, sem usuário. A outra vai para quem gravou, só com as próprias perdas e o contato de cada cliente, para consertar no mesmo dia. Se a taxa de alguém for três vezes a dos colegas, Lourdes conversa com a pessoa, a sós.

Falta decidir quem paga. São 31 ligações de seis minutos: 186 minutos, um pouco mais de três horas por dia. Iolanda sugere que elas saiam das horas **da área que escolheu a regra**. Ulisses protesta. Duas semanas depois, é ele quem traz uma regra nova: o endereço passa a ter um dono, e o balcão envia um pedido.

**O que se perdeu.** Um erro de digitação de verdade, espalhado por várias pessoas, vai demorar mais a aparecer na folha da gestão. E o aplicativo ficou duas semanas com três horas a menos por dia.

::: exercicio Que coluna falta?
Uma central de atendimento recebe todo dia: "alterações rejeitadas por atendente: Davi 22, Marli 9, Jonas 4". Diga que duas colunas você pede antes de qualquer conclusão e reescreva a frase de abertura do relatório.
:::
::: solucao
Colunas: o total de alterações de cada pessoa, para virar taxa, e a regra que rejeitou cada uma. Sem a primeira, a lista mede volume. Sem a segunda, ela dá à pessoa a autoria de uma decisão do sistema. Abertura possível: "Ontem o sistema descartou 35 alterações. Em 30 delas, a regra foi 'vale o cadastro central'. Quem atendeu já recebeu a sua lista para avisar os clientes".

**Correção, de 0 a 5.** Pede o total por pessoa (1). Pede a regra (1). A frase tem o sistema como sujeito do descarte (1). Diz quem avisa o cliente (1). Mantém um caminho reservado para o caso em que o problema é mesmo da pessoa (1).
:::

**Um degrau acima.** Quem é principal lê "o aplicativo vence" como uma frase sobre pessoas: o telefone de quem não usa aplicativo vale menos. Pede que toda regra de desempate traga, ao lado, quem perde com ela. Quem dirige reconhece duas coisas suas na lista: o lema "digital primeiro", aprovado em um slide, e um indicador que premiava Ulisses por ter poucos conflitos, e não poucas perdas.

## Exercícios, do reconhecimento à qualificação

::: exercicio 1. É bidirecional?
Diga se há dado bidirecional em cada caso. (a) O antigo grava clientes com número par, e o novo, com número ímpar; um filtro na entrada garante isso. (b) Os dois lados gravam o e-mail, e "na prática só o novo usa". (c) O antigo grava o limite; o novo grava a situação da conta; uma regra proíbe situação "livre" com limite zero.
:::

::: solucao
(a) Não. São dois fluxos de um sentido, enquanto o filtro existir. (b) Sim. O que conta é a permissão. Retire a do antigo, e deixa de ser. (c) Nenhum campo é bidirecional, mas a **regra** é: cada lado pode fazer uma mudança válida pelo que vê, e a combinação violar a regra. Ou os dois campos ganham o mesmo dono, ou alguém confere a regra depois e trata as violações.
:::

::: exercicio 2. A conta do telefone
O telefone de cada cliente muda, em média, uma vez por ano em cada lado, sem combinação. São 2 milhões de clientes, e a cópia leva 10 segundos. Quantos cruzamentos por ano se espera? E se a cópia for um lote diário?
:::

::: solucao
Um ano tem 31.536.000 segundos. Por cliente, $2 \times 1 \times 1 \times 10/31.536.000 \approx 6{,}34 \times 10^{-7}$. Para 2 milhões, cerca de **1,27 por ano**. Com lote diário, o atraso médio é de 12 horas, 4.320 vezes maior, e a conta dá cerca de **5.479 por ano**.

A suposição de independência é a parte fraca. Quem troca de número avisa os dois canais no mesmo dia, e isso cria cruzamentos que a fórmula não vê. A diferença é que, nesse caso, os dois lados costumam gravar o mesmo valor.
:::

::: exercicio 3. Preveja o final
Sem regra de desempate, A grava 1, depois 2. B grava 9. A cópia de 1 chega a B antes de B gravar 9. A cópia de 9 chega a A depois de A gravar 2. O que cada lado mostra no fim?
:::

::: solucao
As últimas são $a$ = 2 e $b$ = 9. A gravação 2 não viu a 9, que chegou depois. A 9 viu a 1; e a 2? A cópia de 2 chega a B depois da de 1, e falta saber se 2 já estava em B quando B gravou. O enunciado não diz, e é isso que decide. Se 2 já tinha chegado a B, então 9 viu 2, e os dois terminam em 9. Se não, as últimas se cruzaram, e eles terminam trocados: A com 9 e B com 2.

O exercício tem uma informação faltando de propósito. Em um incidente real, ela é a hora em que cada mudança **chegou**, e não só a hora em que foi feita. Guarde as duas.
:::

::: exercicio 4. Teste a volta
Escreva a tradução de um valor em reais com quatro casas decimais (novo) para centavos inteiros (antigo) e a volta. Mostre um valor em que a volta ingênua altera o novo. Depois escreva a volta que obedece à primeira lei.
:::

::: solucao
Com $p(n)$ igual a $n$ arredondado para centavos e a volta ingênua $r(c, n) = c$, o preço por quilo 3,4567 vai como 3,46 e volta como 3,46. O novo mudou sem ninguém pedir. A volta correta é: se $p(n) = c$, devolva $n$; senão, devolva $c$. Assim, 3,4567 fica como está, e uma correção do antigo para 3,50 passa.

Resta um caso para discutir com o negócio: o antigo "corrigiu" para 3,46, querendo mesmo 3,4600. A função não percebe, porque 3,46 já é a tradução do que existe. Essa perda é inerente a um formato mais pobre. Ela precisa ser aceita por escrito ou evitada retirando do antigo a permissão de gravar.
:::

::: exercicio 5. Três sistemas
Loja, entrega e aplicativo trocam mudanças. A entrega fica no meio: loja e aplicativo só falam com ela. A regra "só envio o que nasceu aqui" serve? Proponha uma que sirva e prove que ela termina.
:::

::: solucao
Não serve. Uma mudança da loja chega à entrega, que não a repassa, e o aplicativo nunca fica sabendo.

Regra nova: cada mudança leva a origem; quem recebe repassa a todos os vizinhos **menos ao que a enviou**. A ligação entre os três é uma linha: loja, entrega, aplicativo. Em um desenho sem ciclos, uma mensagem que nunca volta por onde veio só pode se afastar da origem. Como há um número finito de sistemas e nenhum caminho passa duas vezes pelo mesmo, ela para. E chega a todos, porque há caminho até cada um.

A prova usa a ausência de ciclos. Se alguém ligar a loja diretamente ao aplicativo "para ir mais rápido", surge um triângulo, a mensagem pode girar, e volta a ser necessário que a origem a encerre, ou que cada um guarde o que já aplicou.
:::

::: exercicio 6. A pior divisão
Prove que dividir as gravações de um dado em partes $x$ e $1-x$ entre os dois lados, com o total fixo, dá o máximo de cruzamentos em $x = 1/2$.
:::

::: solucao
Com total $\lambda$, a taxa é $2\,x\lambda\,(1-x)\lambda\,d = 2\lambda^2 d\,x(1-x)$. Escreva $x = 1/2 + e$. Então $x(1-x) = 1/4 - e^2$, que é máximo quando $e = 0$. O máximo é $\lambda^2 d/2$, e a taxa é zero em $x=0$ e $x=1$, os dois casos de um só dono.
:::

## Um caso de qualificação: a cooperativa que não quer escolher

::: exercicio A decisão sobre três campos
A Cooperativa Jatobá, fictícia, tem 40 mil associadas. O sistema antigo atende 60 postos no interior; o novo atende o aplicativo. A migração vai durar 18 meses. Um levantamento de 30 dias, com janela de 2 minutos, trouxe:

| Campo | Gravações no antigo | Gravações no novo | Cruzamentos medidos | Cruzamentos pela fórmula |
|---|---|---|---|---|
| Endereço | 900 | 700 | 41 | menos de 1 |
| Limite de crédito | 1.200 | 1.100 | 6 | menos de 1 |
| Pontos do programa | 210.000 | 190.000 | 5.300 | 92 |

Doze postos ficam sem conexão por algumas horas toda semana. A diretora de atendimento quer os dois sentidos em tudo, "para ninguém ficar parado". O diretor de risco quer o antigo parado já. A equipe de dados avisa que o relógio de alguns postos erra até 40 segundos.

Escreva uma recomendação de uma página: a decisão por campo, o que os números sustentam e não sustentam, o que você mediria antes e o que diria a cada diretor.
:::

::: solucao Uma resposta defensável, com critérios de correção
**O que os números dizem.** A coluna da fórmula supõe independência e carga igual entre associadas. Confira a dos pontos: por associada, em 30 dias, são 5,25 e 4,75 gravações; $2 \times 5{,}25 \times 4{,}75 \times 2/43.200 \times 40.000 \approx 92$. O medido é 57 vezes maior. A diferença não é ruído. Ou há poucas associadas muito ativas, ou uma mesma compra grava dos dois lados. As duas causas pedem consertos diferentes, e a primeira medição é separar uma da outra. No endereço, a explicação provável é a pessoa que corrige no aplicativo enquanto fala com o posto.

**Uma decisão possível.** *Pontos*: enviar operações com identificador ("mais 30, compra 881"), e não o total. Somas aceitam qualquer ordem. O resgate, que não pode deixar o saldo negativo, vai a um dono só. *Limite*: um dono, desde o primeiro dia. Seis cruzamentos em 30 dias parecem pouco, mas cada um pode liberar crédito indevido, e o posto sem conexão trabalha com um teto pequeno, combinado antes. *Endereço*: dono no novo; o posto registra um pedido provisório, e o endereço inteiro é a unidade.

**O que não se sustenta.** "Os dois sentidos em tudo" perde pontos e limites em silêncio. "Parar o antigo já" deixa sem atendimento os postos sem conexão. "Vale a última gravação" com relógios que erram 40 segundos em uma janela de 120 decide errado uma parte dos casos.

**Outra resposta defensável** mantém o antigo como dono de tudo nos primeiros meses, com o aplicativo enviando pedidos, e inverte por posto. Custa espera no aplicativo e simplifica a operação. É melhor se a equipe for pequena.

**Critérios.** (1) Decide por campo, e não para o sistema inteiro. (2) Nota que medido e calculado discordam e não descarta nenhum sem motivo. (3) Trata a falta de conexão como restrição real. (4) Diz o que se perde na opção escolhida. (5) Define quem recebe a lista de descartes. (6) Marca data para acabar. Uma resposta que escolhe uma ferramenta e não cita uma perda não passa.
:::

## Um projeto de pesquisa que cabe em um semestre

**Pergunta.** Em que medida a fórmula $2\lambda_A\lambda_B d$, com independência, subestima os cruzamentos de edições reais?

**Dado.** O histórico público de edições de uma base colaborativa, com linha, pessoa e hora. Separe as pessoas em dois grupos fixos por sorteio e trate cada grupo como um "lado". Não há sincronização real; há a simulação do que ela encontraria.

**Método.** Para cada objeto, calcule a taxa de cada lado e o previsto para várias janelas. Compare com o contado. Depois acrescente, uma por vez, duas correções: a taxa que varia ao longo do dia e a que varia entre objetos. Registre quanto da diferença cada uma explica. O que sobrar é candidato a "uma edição provoca a outra".

**Ameaças à validade.** O sorteio de pessoas não reproduz a divisão entre loja e aplicativo. Robôs que editam em lote podem dominar a contagem e precisam ser contados à parte. Edições revertidas em seguida são, por si, uma forma de conflito já resolvido. E uma base colaborativa não é um estoque: o resultado fala do método de previsão, e não do seu negócio.

**O que faria diferença.** Se as duas correções explicarem quase tudo, a consulta de "Veja rodar" e a fórmula por objeto bastam para planejar. Se não explicarem, a estimativa antes da migração precisa vir de medição, e a fórmula serve só como piso.

# lembrar
## O que está provado, o que foi medido e o que é escolha

**Provado nesta aula, com as hipóteses escritas.** Sem regra, os lados terminam diferentes exatamente quando as últimas gravações se cruzaram com valores diferentes, e terminam trocados. Nenhuma regra que receba só o último estado comum e os dois valores acerta em todas as histórias. A marca de origem encerra o eco entre dois sistemas. Com um dono que numera as versões, a cópia termina igual a ele em qualquer ordem de entrega.

**Medido por outras pessoas.** Em arquivos de uma universidade, a gravação do mesmo objeto por duas pessoas em menos de um dia ficou em no máximo 0,75% [@kistler1992, p. 20]. Não encontramos, nesta busca, um estudo que meça a taxa de conflitos em sincronizações provisórias entre um sistema antigo e um novo. É uma lacuna da nossa leitura, e não uma afirmação de que ninguém mediu.

**Escolha.** Preferir um só dono é uma recomendação da aula. Ela troca uma perda que ninguém vê por uma dependência que todo mundo vê. Em um lugar onde a dependência é inaceitável, a troca é ruim.

## Quando os dois sentidos são a escolha certa

O debate que atravessa trinta anos de textos é este. Gray e colegas dizem que cópia livre com muitos donos é instável e pedem donos [@gray1996]. Terry e colegas construíram um sistema em que qualquer cópia grava, porque as pessoas trabalhavam longe da rede, e puseram na aplicação a tarefa de reconhecer e resolver o conflito [@terry1995, p. 3].

As duas posições são mais próximas do que parecem. No Bayou, as gravações começam provisórias, e **um servidor designado como primário** decide a ordem definitiva [@terry1995, p. 6]. No desenho de Gray, as mudanças provisórias são refeitas no dono. Os dois grupos deixam a pessoa trabalhar longe, e os dois têm um lugar que dá a palavra final. A discordância é sobre o que se mostra antes dela.

A orientação da AWS para o DynamoDB chega a uma divisão parecida por outro caminho. Gravar em qualquer região serve para operações que se podem repetir sem dano e quando o próximo valor não depende do atual. Para o resto, a página indica gravar em uma região só, ou dar a cada item uma região de casa [@dynamomodos].

Fica assim um critério curto. Os dois sentidos servem quando **pelo menos uma** destas frases é verdadeira, e a equipe consegue prová-la:

- o valor novo não depende do antigo, e perder o antigo não machuca ninguém;
- as operações se somam em qualquer ordem, têm identificador e não há limite a respeitar;
- a pessoa precisa trabalhar sem conexão, e existe um dono que confirma depois.

## Problemas em aberto, e como começar

::: aberto Resolver vários conflitos ligados entre si
Előd e Laszlo Csirmaz lembram que os sincronizadores resolvem um conflito por vez, sem considerar o efeito de cada decisão sobre os conflitos seguintes. Em 2022 eles deram uma descrição completa para **duas** cópias de um sistema de arquivos teórico: todos os resultados aceitáveis e a ordem em que as decisões se afetam. Deixam em aberto partes do caso com atributos de pastas e com ligações entre arquivos, e discutem a extensão para três ou mais cópias [@csirmaz2022, p. 1, 20 e 21].

*Como investigar.* Traduza o modelo para tabelas com chave estrangeira. Pergunta: quais conflitos entre pai e filho são afetados pela decisão sobre o pai? Método: enumerar casos pequenos por programa, como fizemos com as histórias, antes de tentar provar. Ameaça: regras de negócio que não são chaves ficam fora do modelo.
:::

::: aberto Duas versões de esquema com partes que não se sincronizam
Jumpei Tanaka e colegas tratam de esquemas que convivem e guardam, cada um, dados que o outro não tem. Em um relatório preliminar, eles mostram que as leis de ida e volta não chegam: é preciso também que toda atualização possível em um lado tenha tradução definida no outro, e isso exige funções a mais [@tanaka2019, p. 1]. Falta saber quanto disso se consegue gerar automaticamente em esquemas de empresa.

*Como investigar.* Pegue dez tabelas de uma migração real, escreva as traduções e conte quantas satisfazem as duas leis e quantas têm atualizações sem tradução. O resultado útil é a lista dos motivos.
:::

::: aberto Traduzir quando os lados discordam do formato
O ensaio do projeto Cambria mostra o caso de um campo que era "uma pessoa responsável" e virou "várias". Se o programa antigo apaga a pessoa, o que acontece com as outras? Limpar todas desfaz trabalho de quem nem aparece na tela antiga; retirar só a primeira faz surgir um nome que ninguém escolheu [@litt2020]. Os autores descrevem as opções e não apontam uma certa para todos os casos.

*Como investigar.* É uma pergunta sobre pessoas. Mostre as opções a quem usa a tela antiga, peça a previsão do que vai acontecer e meça qual surpreende menos.
:::

## O que faria esta aula mudar de conselho

Um estudo com várias migrações reais, medindo perdas antes e depois de adotar um dono, poderia mostrar que o custo das esperas e das indisponibilidades supera o das mudanças perdidas. Seria uma boa notícia para quem defende os dois sentidos, e a recomendação passaria a depender desse número.

Também mudaria o conselho uma ferramenta que mostrasse, sem trabalho extra, cada gravação descartada a quem a fez. Boa parte do argumento contra a sincronização nos dois sentidos é um argumento contra o silêncio.

## Quatro frases para levar

1. Telas iguais dizem que a cópia funcionou, e não que o número está certo.
2. O conflito é um produto: zere um lado, e ele acaba.
3. A marca de origem para o eco; ela não escolhe quem tem razão.
4. Se a ferramenta não mostra o que descartou ontem, ela descartou em silêncio.
