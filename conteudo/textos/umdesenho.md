# ideia
## Três retratos, duas passagens e uma lista de despedidas
Bento desenhou três quadros. Antes de discutir cor, forma ou ferramenta, vale dizer com precisão o que eles contêm, porque quase todo erro deste desenho nasce de uma dessas palavras mal contada.

::: definicao O desenho da direção
Uma **etapa** é um conjunto de peças e de ligações que funciona junto em um momento. Chame de $H$ o conjunto de ligações de hoje, de $P$ o da ponte e de $D$ o do destino. Uma ligação é **provisória** quando está na ponte e em nenhum dos outros dois: $P \setminus (H \cup D)$. Uma **passagem** é a lista do que entra e do que sai entre duas etapas. O **desenho da direção** mostra as três etapas, as duas passagens e, para cada ligação provisória, quem responde por ela e o que a faz sair.
:::

A conta serve para conferir a mão. No caso do Alameda, $P$ tem quatro ligações. Uma já existia hoje, duas ficam no destino, e sobra uma: a da entrada com o sistema antigo. Se o seu desenho tem ponte e a conta dá zero, das duas uma: a passagem é tão pequena que não precisa de ponte, ou alguém deixou a ligação incômoda de fora.

O vocabulário oficial é parecido. O padrão TOGAF chama de arquitetura de transição a descrição formal de **um** estado da arquitetura em um momento importante, e diz que uma ou mais delas podem mostrar o avanço da linha de base até o alvo [@togaf10, cap. 4]. Repare no que a definição pede: um estado. Ela não pede a lista do que entra e sai, nem a data de despedida. Essas duas partes são o que a banca pergunta.

## O meio ficou sem lugar até nas ferramentas
Seria cômodo dizer que as pessoas esquecem a ponte por descuido. A história é mais interessante: durante anos, os próprios métodos deixaram o meio mal desenhado.

Em 2009, Sabine Buckl e colegas, da Universidade Técnica de Munique, notaram que as práticas de arquitetura mostravam uma sequência de fotografias e omitiam os **projetos**, que são quem leva de uma foto à outra. Para enxergar a evolução, a pessoa precisava pôr os mapas lado a lado e descobrir sozinha a diferença [@buckl2009, p. 1 do PDF]. O grupo propôs um desenho que inclui as mudanças. E foi honesto sobre a prova: o tipo de figura era usado em duas empresas, e o modelo por trás dele ainda não tinha passado por validação prática [@buckl2009, p. 5 do PDF].

Cinco anos depois, em uma dissertação na Universidade de Twente, Iwan Kurniawan achou um buraco ainda mais estreito. A linguagem ArchiMate tem um elemento para representar uma etapa. Na versão que ele estudou, dava para dizer que uma **caixa** pertence a uma etapa, e não que uma **ligação** pertence [@kurniawan2014, p. ii]. Ora, a peça mais perigosa do desenho de Bento é uma ligação. A linguagem não tinha onde guardar justamente a seta que nasce e morre no meio. A linguagem mudou desde então, e esta aula não conferiu a edição atual. O aviso fica: **se a sua ferramenta não deixa marcar uma seta como provisória, escreva na seta**.

## Direção, destino e caminho são três promessas diferentes
As três palavras aparecem trocadas em reuniões, e cada uma compromete você com algo.

| Palavra | O que promete | Como alguém cobra |
|---|---|---|
| **Destino** | Um estado, com as ligações dele | "Chegou? O antigo está desligado?" |
| **Direção** | Uma regra para decidir o que não está no desenho | "Este sistema novo nasce usando a entrada?" |
| **Caminho** | As etapas, em ordem, com o que é provisório | "Em que etapa estamos, e o que sai agora?" |

O destino quase sempre muda antes de você chegar lá. A direção dura mais. Um bom desenho carrega as duas: o quadro da direita mostra o destino, e uma frase embaixo diz a regra. No Alameda, ela poderia ser: "nenhum canal fala direto com quem guarda os dados".

Há um jeito antigo de usar o futuro para organizar o presente: falar dele como se já tivesse acontecido. Tyrone Pitsis e colegas acompanharam uma grande obra dos Jogos de Sydney, em 2000, que não podia ser planejada por inteiro de antemão. Viram a liderança trabalhar com o **futuro perfeito**: imaginar o fim pronto, ensaiar esse fim em oficinas e perguntar o que terá sido preciso fazer. A obra deu certo no conjunto. Os problemas que apareceram eram mais de gente do que de construção, coisa que, segundo os autores, nem o plano mais estratégico prevê [@pitsis2003]. Li só o resumo. Guarde a frase de Bento em setembro de 2027: "a seta **terá saído** porque Cida e eu **teremos** feito o quê?".

## A folha conta tempo, e o tempo tem lado
Pôr hoje à esquerda e destino à direita parece natural. É natural para quem escreve nessa direção. Barbara Tversky conta um estudo em que crianças e adultos de três línguas colavam adesivos para representar café, almoço e jantar. Quase todo mundo usou uma linha horizontal. Quem escrevia em inglês costumava ir da esquerda para a direita, quem escrevia em árabe ia ao contrário, e falantes de hebraico se dividiam [@tversky2010, p. 512].

Em uma empresa com gente de vários lugares, escreva "hoje" e "destino" em letras grandes e numere os quadros. Custa duas palavras. Neste curso, os quadros ficam empilhados de cima para baixo por outro motivo: a página do celular é estreita.

## Uma folha que várias áreas usam sem concordar em tudo
Por que uma folha tão pobre consegue pôr banco, agência e tecnologia na mesma conversa? Elaine Yakura estudou linhas do tempo e gráficos de prazo em organizações e deu uma resposta. Eles tratam o tempo como se fosse um só e igual para todos. Mesmo assim, grupos que vivem o tempo de modos diferentes conseguem negociar em volta deles. O objeto é **firme** o bastante para ser reconhecido e **flexível** o bastante para cada um ler nele o que lhe interessa [@yakura2002]. Li só o resumo. A pesquisa chama isso de objeto de fronteira.

Na folha de Bento, "setembro de 2027" é uma linha de orçamento para Nuno, uma turma de treinamento para Cida e a última madrugada de plantão para a equipe do sistema antigo. A mesma palavra segura as três conversas. A força do desenho vem daí, e o perigo também: três pessoas podem sair da sala concordando com três setembros. Por isso cada seta provisória leva um "sai quando", que é a parte em que a flexibilidade precisa acabar.

## O que fica com as aulas vizinhas
As caixas, os níveis e a legenda são de [aula:c4] e [aula:notacao]. Consertar um desenho confuso é [aula:diagramaruim]. Contar a mesma coisa para a diretoria e para a equipe, em dois vocabulários, é [aula:doisdesenhos]. Quanto custa manter dois mundos está em [aula:dualrun]; quando avançar uma onda, em [aula:gateonda]; desviar uma jornada por vez, em [aula:strangler]; agrupar o trabalho em paradas que servem sozinhas, em [aula:fasee]. A ordem das iniciativas é de [aula:tresiniciativas], a decisão por trás do destino, de [aula:umadecisao], e o fio entre os slides, de [aula:narrativa]. O dossiê completo, em que esta folha é uma peça entre várias, aparece em [aula:projeto15] e em [aula:final].

Aqui o assunto é **uma folha, vista por um minuto, por gente que pode dizer não**.

# imagine
## A cozinha em obra esconde quem mora nela
A reforma com a família em casa é uma imagem quase perfeita. Ela mostra que o jantar de hoje não espera a obra. Mostra que o fogareiro da varanda é feio, útil e temporário. E mostra por que a planta da cozinha pronta não responde à pergunta de quem está com fome.

Ela engana em três pontos.

**Na cozinha, quem paga, quem sofre e quem decide são a mesma família.** No banco, quem aprova a folha não atende no balcão, e quem atende no balcão ouve falar da folha depois.

**O fogareiro incomoda.** Todo mundo tropeça nele até alguém levá-lo embora. Uma ligação provisória entre dois sistemas não ocupa lugar na sala. Ninguém tropeça. Ela só aparece na fatura, e a fatura vai para outra pessoa.

**O fogão velho não tem colegas.** Ninguém pergunta ao fogão o que ele vai fazer depois da obra. O sistema antigo tem uma equipe que passou anos cuidando dele, e ela lê o mesmo desenho que você.

# preveja
## Quatro apostas antes de mostrar a folha
Anote verdadeiro ou falso, e quanto você apostaria.

1. Se faltar uma seta no desenho, alguém da sala vai notar.
2. Um filme da mudança explica melhor do que três quadros parados.
3. Todo mundo sabe que linha tracejada quer dizer provisório.
4. A peça provisória sai perto da data escrita.

## 1. Uma falta não chama a atenção de ninguém
Quase sempre falso. A primeira passada já mostrou a agência que sumiu da cópia. O motivo é de fundo: um desenho mostra o que está nele. Uma ausência não tem cor nem forma.

Barbara Tversky faz uma distinção que ajuda. Quem **conta** um caminho com palavras pode pular pedaços, porque quem ouve completa. Quem **desenha** o caminho não pode: no mapa, as ligações precisam estar todas lá [@tversky2010, p. 518]. O desenho parece completo mesmo quando não está, e por isso a conferência não pode depender dos olhos. Ela precisa de uma lista feita **antes** do desenho, em outro papel. "Linha a linha" traz uma.

## 2. O filme agrada, e os quadros respondem
Em geral, falso, com uma exceção que interessa. Tversky, Julie Morrison e Mireille Betrancourt revisaram os estudos que comparavam animação com figura parada. Quando a animação ganhava, ela costumava trazer **mais informação** do que a figura, ou deixar a pessoa mexer. Com o mesmo conteúdo, a vantagem sumia. As autoras deram dois motivos: muitas animações são rápidas ou complexas demais para o olho, e muitas mudanças contínuas são pensadas em passos separados [@tversky2002, p. 247].

A passagem de um sistema a outro é um caso claro de passos separados. Dois estudos chegam mais perto do nosso problema, que é comparar redes de caixas e setas:

| Estudo | Compararam | O que acharam |
|---|---|---|
| Daniel Archambault, Helen Purchase e Bruno Pinaud [@archambault2011] | Quadros lado a lado e animação de redes que mudam | Os quadros foram mais rápidos em todas as tarefas. Mas houve **mais erros** com eles quando a pergunta era quais caixas ou setas tinham entrado juntas |
| Raja Sambasivan e colegas [@sambasivan2013, p. 2 e 8 do PDF] | Lado a lado, um desenho só com as diferenças marcadas, e animação, com 26 pessoas | Lado a lado foi o melhor para **entender o todo**, e não o melhor para achar nenhum tipo de diferença. A animação, com seu piscar, foi boa para mostrar o que entrou ou saiu |

Do primeiro li só o resumo. O segundo é pequeno, com gente de computação, e olhava registros de desempenho.

A leitura da aula junta os dois. **Quadros parados para entender, e a diferença escrita em palavras para não errar.** "Entram três, sai uma" foi a frase mais importante que Bento disse. Ela faz o trabalho em que os quadros são fracos.

## 3. O tracejado tem significado para você
Falso até alguém combinar. Nadia Boukhelifa e colegas testaram quatro modos de mostrar que uma linha é incerta: borrada, acinzentada, tracejada e com traço de mão. As pessoas **preferiram** o tracejado, embora gostar de um sinal seja diferente de entendê-lo [@boukhelifa2012]. Li só o resumo. E lá o tracejado queria dizer "não tenho certeza". Na sua folha ele quer dizer "tenho certeza de que sai". São sentidos quase opostos no mesmo traço. Escreva ao lado: "provisória, sai em setembro".

Já a seta fala sozinha, e isso é bom e perigoso. Julie Heiser e Barbara Tversky mostraram figuras de um freio, de uma bomba de bicicleta e de uma roldana a 67 estudantes. Sem setas, as pessoas descreviam **como a coisa é feita**. Com setas, descreviam **como ela funciona**: em média, 2,24 frases de funcionamento contra 1,26 [@heiser2006, p. 585]. Quem vê a sua folha vai ler cada seta como algo que acontece. Uma seta que só quer dizer "tem a ver com" será entendida como dado viajando.

## 4. O provisório costuma durar o quanto a casa deixa
Falso, e a medida mais recente mostra que a duração depende mais da casa do que da peça. Xhevahire Tërnava seguiu mais de 4.000 entradas e saídas de chaves temporárias, dessas que ligam e desligam uma função, em dois grandes programas abertos. No Kubernetes, metade das chaves ainda estava lá depois de **734 dias**. No GitLab, depois de **185**. Nos dois, entravam mais do que saíam. E uma parte pequena, 1,33% e 0,73%, já tinha passado do maior tempo que qualquer chave retirada tinha durado: na prática, ficou [@ternava2026, p. 1].

Chave dentro de um programa não é ligação entre sistemas de um banco. É mais barata de tirar, e mesmo assim fica. O trabalho é uma prévia, até onde vimos sem revisão por pares. Vale a conclusão dele: passado o tempo em que as outras saíram, a chance de sair cai muito [@ternava2026, p. 11].

# rodar
## Em quantas ordens ninguém fica sem atendimento?
Bento disse "um canal por vez". A frase soa prudente. Dá para medir quanto ela vale.

De hoje para a ponte há quatro mudanças: põe três setas, tira uma. Quatro mudanças podem acontecer em $4! = 24$ ordens. Em algumas, o app passa um tempo sem chegar a lugar nenhum. O programa testa todas e confere, depois de cada mudança, se o app e a agência ainda alcançam alguém que guarda dados.

```python rodar
from itertools import permutations

HOJE = {("app", "antigo"), ("agência", "antigo")}
DESTINO = {("app", "entrada"), ("agência", "entrada"), ("entrada", "novo")}
PONTE = {("app", "entrada"), ("agência", "antigo"), ("entrada", "antigo"), ("entrada", "novo")}


def atende(setas, canal):
    """O canal chega a algum lugar que guarda dados?"""
    vistos, fila = set(), [canal]
    while fila:
        no = fila.pop()
        vistos.add(no)
        fila += [b for a, b in setas if a == no and b not in vistos]
    return bool(vistos & {"antigo", "novo"})


def mudancas(de, para):
    return [("põe", s) for s in sorted(para - de)] + [("tira", s) for s in sorted(de - para)]


def conta(de, para):
    boas = total = 0
    for ordem in permutations(mudancas(de, para)):
        setas, bom = set(de), True
        for acao, seta in ordem:
            if acao == "põe":
                setas = setas | {seta}
            else:
                setas = setas - {seta}
            bom &= atende(setas, "app")
            bom &= atende(setas, "agência")
        boas += bom
        total += 1
    return boas, total


print("só na ponte:", PONTE - HOJE - DESTINO)
print("de hoje para a ponte:", conta(HOJE, PONTE))
print("da ponte para o destino:", conta(PONTE, DESTINO))
print("de hoje direto ao destino:", conta(HOJE, DESTINO))
```

De 24 ordens, **10** servem. Da ponte para o destino, 3 de 6. E quem quiser ir direto de hoje ao destino, no mesmo fim de semana, tem 120 ordens e só 16 seguras, 13%. O número não diz que ir direto é proibido. Diz que, sem um roteiro escrito, a sorte está contra você em mais de oito casos a cada dez.

Repare que o desenho de três quadros **não mostra** nada disso. Hoje está certo, a ponte está certa, o destino está certo, e o acidente mora entre dois quadros. Pesquisadores de redes descreveram esse fato com clareza. Mark Reitblatt, Nate Foster e colegas partem dele: mesmo quando a configuração inicial e a final estão corretas, a mudança costuma passar por estados intermediários que se comportam mal [@reitblatt2012, p. 1 do PDF].

## A regra que torna a ordem segura, com prova
::: teorema Ponha tudo antes de tirar qualquer coisa
Se todo canal chega a um lugar que guarda dados antes da passagem e também chega depois dela, então qualquer ordem que ponha **todas** as setas novas antes de tirar a primeira velha mantém todos os canais atendidos o tempo inteiro.
:::

::: demonstracao Duas metades
Enquanto se põem setas, o conjunto contém todas as setas de antes. Acrescentar uma seta nunca destrói um caminho, então quem chegava continua chegando.
Quando a última seta nova entra, o conjunto contém todas as de antes e todas as de depois. Daí em diante só se tiram setas que não pertencem ao depois. O conjunto continua contendo todas as setas de depois, e por elas todo canal chega.
Não existe um terceiro momento.
:::

Das 24 ordens, a regra garante $3! \times 1! = 6$. As outras 4 seguras existem, mas dependem do caso. A regra vale para qualquer desenho, e cabe em uma frase que se diz à banca: "**primeiro o novo inteiro, depois sai o velho**".

## O que a regra não garante: a mistura
A prova fala de **caminho**. Ela diz que o app chega a algum cadastro. Não diz que chega ao cadastro **certo**.

Durante a ponte, a entrada fala com o antigo e com o novo. Imagine que uma cliente muda o telefone às 10h. A entrada grava no novo. Às 10h05, ela vai a uma agência, que ainda lê o antigo, e o telefone é o velho. Todas as setas estão de pé e a resposta está errada.

Reitblatt e colegas pedem, para as redes deles, uma garantia mais forte: cada pacote é tratado inteiro pela configuração velha ou inteiro pela nova, **nunca por uma mistura das duas**. E provam que, com essa garantia, qualquer propriedade de caminho que valia antes e vale depois vale também durante a troca [@reitblatt2012, p. 2 do PDF]. É um resultado bonito, sobre pacotes. Um cadastro tem algo que o pacote não tem: memória. O que foi gravado no meio fica gravado.

Por isso a folha da ponte precisa de uma informação que não é seta: **em cada etapa, quem é o dono de cada dado?** Uma linha resolve.

| Dado | Hoje | Ponte | Destino |
|---|---|---|---|
| Telefone e endereço | antigo | **novo**, com cópia noturna para o antigo | novo |
| Saldo | antigo | antigo | fora desta folha |

Com ela, o caso da cliente deixa de ser surpresa. A agência pode mostrar o telefone de ontem por uma noite, e alguém decidiu que isso é aceitável. Como duas escritas se perdem uma da outra é assunto de [aula:duplaescrita].

## A ponte é uma palavra para muitos estados
O quadro do meio mostra **uma** ponte. Durante a troca das agências, existem muitas. Se cada uma das 60 pode estar no antigo ou na entrada, as combinações possíveis são $2^{60}$, mais de um quintilhão. Ninguém testa isso. Reitblatt e colegas apontam o mesmo problema nas redes: quem programa a troca precisaria pensar em cada estado intermediário, e eles crescem depressa demais para serem conferidos à mão [@reitblatt2012, p. 2 do PDF].

Há duas maneiras honestas de encolher o número.

**Mostrar que o estado de uma agência não muda nada para as outras.** Se a agência de Lavras no antigo e a de Itu na entrada nunca tocam o mesmo dado ao mesmo tempo, conferir dois casos resolve: uma agência antiga e uma nova. Só que o cliente anda. Quem abre conta em Lavras e saca em Itu liga as duas. É essa ligação que precisa ser testada, e ela raramente aparece no desenho.

**Trocar em ondas.** Com quatro ondas, existem cinco estados por onde se passa: nenhuma, uma, duas, três ou quatro ondas prontas. Cinco dá para ensaiar. O preço é que cada onda espera a sua agência mais lenta.

Para a banca, uma linha no quadro do meio: "**quatro ondas, cinco estados ensaiados; o cliente que usa duas agências é o caso de teste**". Quem escreve isso mostrou que sabe o que a palavra "ponte" escondia.

## Quanto dado velho a ponte mostra em um dia?
A cópia noturna parece um detalhe técnico. Ela decide quantas pessoas ouvirão "não é esse o seu telefone?" na frente do balcão. Dá para estimar com três números, inventados aqui: 1.800 clientes mudam o telefone por dia; 4% vão a uma agência nas 24 horas seguintes; a visita cai em qualquer hora do período com a mesma chance.

Quem muda o telefone espera, em média, meio intervalo até a cópia seguinte. Com cópia a cada 24 horas, são 12 horas de espera. A chance de a visita cair antes da cópia é $\frac{12}{24} \times 4\% = 2\%$, ou **36 pessoas por dia**.

| Intervalo entre cópias | Espera média | Pessoas por dia que veem o dado velho |
|---|---|---|
| 24 horas | 12 horas | 36 |
| 6 horas | 3 horas | 9 |
| 1 hora | 30 minutos | 1 ou 2 |

A conta erra por supor visitas espalhadas. Quem acabou de mudar o telefone talvez vá à agência justamente por causa disso, no mesmo dia, e o número sobe. O que ela dá à banca é uma **escolha**, em lugar de um susto: "com cópia noturna, umas 36 pessoas por dia ouvem o telefone antigo, por nove meses. Com cópia de hora em hora, uma ou duas. A diferença custa tanto". Trinta e seis pessoas por dia, em nove meses, passam de nove mil. Alguém no balcão vai pedir desculpas a cada uma.

## Noventa e sete por cento prontas não desligam nada
Agora o tempo. O Alameda tem 60 agências. O sistema antigo só pode ser desligado quando **a última** trocar de tela. Suponha que cada uma tenha 97% de chance de estar pronta na data, sem depender das outras. Parece ótimo. A chance de **todas** estarem prontas é $0{,}97^{60} \approx 16\%$.

| Agências | Chance de cada uma | Chance de todas |
|---|---|---|
| 10 | 97% | 74% |
| 60 | 97% | 16% |
| 60 | 99% | 55% |
| 200 | 99% | 13% |

As contas supõem independência, que na vida real falha para os dois lados: um bom treinamento melhora todas juntas, e uma greve atrasa todas juntas. Os números são inventados.

```svg alt="Sessenta marcas: cinquenta e oito círculos verdes e dois quadrados vermelhos; embaixo, a conta da ponte continua em cem por cento e o sistema antigo segue ligado inteiro" legenda="Círculo é agência que já trocou de tela; quadrado é a que falta. A conta embaixo não olha para os círculos. Números inventados."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">58 agências prontas, 2 não</text><circle cx="36" cy="56" r="8" fill="#34d399"/><circle cx="59" cy="56" r="8" fill="#34d399"/><circle cx="83" cy="56" r="8" fill="#34d399"/><circle cx="106" cy="56" r="8" fill="#34d399"/><circle cx="130" cy="56" r="8" fill="#34d399"/><circle cx="153" cy="56" r="8" fill="#34d399"/><circle cx="176" cy="56" r="8" fill="#34d399"/><circle cx="200" cy="56" r="8" fill="#34d399"/><circle cx="223" cy="56" r="8" fill="#34d399"/><circle cx="247" cy="56" r="8" fill="#34d399"/><circle cx="270" cy="56" r="8" fill="#34d399"/><circle cx="293" cy="56" r="8" fill="#34d399"/><circle cx="317" cy="56" r="8" fill="#34d399"/><circle cx="340" cy="56" r="8" fill="#34d399"/><circle cx="364" cy="56" r="8" fill="#34d399"/><circle cx="36" cy="86" r="8" fill="#34d399"/><circle cx="59" cy="86" r="8" fill="#34d399"/><circle cx="83" cy="86" r="8" fill="#34d399"/><circle cx="106" cy="86" r="8" fill="#34d399"/><circle cx="130" cy="86" r="8" fill="#34d399"/><circle cx="153" cy="86" r="8" fill="#34d399"/><circle cx="176" cy="86" r="8" fill="#34d399"/><circle cx="200" cy="86" r="8" fill="#34d399"/><rect x="215" y="78" width="16" height="16" fill="#fb8b8b" stroke="#e6edf3" stroke-width="1.5"/><circle cx="247" cy="86" r="8" fill="#34d399"/><circle cx="270" cy="86" r="8" fill="#34d399"/><circle cx="293" cy="86" r="8" fill="#34d399"/><circle cx="317" cy="86" r="8" fill="#34d399"/><circle cx="340" cy="86" r="8" fill="#34d399"/><circle cx="364" cy="86" r="8" fill="#34d399"/><circle cx="36" cy="116" r="8" fill="#34d399"/><circle cx="59" cy="116" r="8" fill="#34d399"/><circle cx="83" cy="116" r="8" fill="#34d399"/><circle cx="106" cy="116" r="8" fill="#34d399"/><circle cx="130" cy="116" r="8" fill="#34d399"/><circle cx="153" cy="116" r="8" fill="#34d399"/><circle cx="176" cy="116" r="8" fill="#34d399"/><circle cx="200" cy="116" r="8" fill="#34d399"/><circle cx="223" cy="116" r="8" fill="#34d399"/><circle cx="247" cy="116" r="8" fill="#34d399"/><circle cx="270" cy="116" r="8" fill="#34d399"/><circle cx="293" cy="116" r="8" fill="#34d399"/><circle cx="317" cy="116" r="8" fill="#34d399"/><circle cx="340" cy="116" r="8" fill="#34d399"/><circle cx="364" cy="116" r="8" fill="#34d399"/><circle cx="36" cy="146" r="8" fill="#34d399"/><circle cx="59" cy="146" r="8" fill="#34d399"/><circle cx="83" cy="146" r="8" fill="#34d399"/><circle cx="106" cy="146" r="8" fill="#34d399"/><circle cx="130" cy="146" r="8" fill="#34d399"/><circle cx="153" cy="146" r="8" fill="#34d399"/><rect x="168" y="138" width="16" height="16" fill="#fb8b8b" stroke="#e6edf3" stroke-width="1.5"/><circle cx="200" cy="146" r="8" fill="#34d399"/><circle cx="223" cy="146" r="8" fill="#34d399"/><circle cx="247" cy="146" r="8" fill="#34d399"/><circle cx="270" cy="146" r="8" fill="#34d399"/><circle cx="293" cy="146" r="8" fill="#34d399"/><circle cx="317" cy="146" r="8" fill="#34d399"/><circle cx="340" cy="146" r="8" fill="#34d399"/><circle cx="364" cy="146" r="8" fill="#34d399"/><rect x="20" y="180" width="172" height="74" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="106" y="208" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">conta da ponte</text><text x="106" y="236" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">100% por mês</text><rect x="208" y="180" width="172" height="74" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="294" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">sistema antigo</text><text x="294" y="236" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">ligado inteiro</text></svg>
```

O desenho guarda a parte que mais surpreende quem paga. A maior parte do custo do sistema antigo é a mesma com 60 agências ou com 2: a máquina, a licença, a pessoa de plantão. Se a ponte custa 180 mil reais por mês, a diferença entre "97% prontas" e "100% prontas" não é 3% do dinheiro. São os 180 mil.

Isso muda a frase que se escreve na seta. "Sai em setembro" é uma data solta. **"Sai quando a última das 60 agências trocar; hoje faltam 23, e a previsão é setembro"** é uma condição, um placar e uma previsão. A banca consegue acompanhar as três.

# linhas
## A folha inteira, com as mesmas caixas no mesmo lugar
As seis frases de Bento viram esta folha.

```svg alt="Três quadros empilhados, hoje, ponte e destino, com as mesmas cinco caixas nos mesmos lugares; as setas mudam de um quadro para o outro, e a da entrada para o antigo, tracejada, só existe no quadro do meio" legenda="Leia de cima para baixo. As caixas nunca mudam de lugar, e assim o olho compara só as setas. Caixa apagada ainda não existe, ou já saiu."
<svg viewBox="0 0 400 446" font-family="system-ui"><rect width="400" height="446" fill="#0f1419"/><rect x="6" y="6" width="388" height="120" rx="10" fill="#121a23" stroke="#a9b7c6" stroke-width="2"/><text x="16" y="72" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">Hoje</text><rect x="96" y="16" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="37" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">app</text><rect x="96" y="86" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="107" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">agência</text><rect x="210" y="16" width="72" height="32" rx="8" fill="#17202c" stroke="#3a4757" stroke-width="2"/><text x="246.0" y="37" font-size="15" fill="#8494a6" text-anchor="middle" font-weight="400">entrada</text><rect x="316" y="86" width="70" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="351.0" y="107" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">antigo</text><rect x="316" y="16" width="70" height="32" rx="8" fill="#17202c" stroke="#3a4757" stroke-width="2"/><text x="351.0" y="37" font-size="15" fill="#8494a6" text-anchor="middle" font-weight="400">novo</text><path d="M170 42L313 102" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M313 102L307.0 95.3L304.0 102.5Z" fill="#a9b7c6"/><path d="M170 102L313 102" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M313 102L304.9 98.1L304.9 105.9Z" fill="#a9b7c6"/><rect x="6" y="136" width="388" height="120" rx="10" fill="#121a23" stroke="#facc15" stroke-width="2"/><text x="16" y="202" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Ponte</text><rect x="96" y="146" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="167" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">app</text><rect x="96" y="216" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="237" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">agência</text><rect x="210" y="146" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246.0" y="167" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">entrada</text><rect x="316" y="216" width="70" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="351.0" y="237" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">antigo</text><rect x="316" y="146" width="70" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="351.0" y="167" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">novo</text><path d="M170 162L207 162" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M207 162L198.9 158.1L198.9 165.9Z" fill="#34d399"/><path d="M170 232L313 232" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M313 232L304.9 228.1L304.9 235.9Z" fill="#a9b7c6"/><path d="M284 162L313 232" stroke="#facc15" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M313 232L313.5 223.0L306.3 226.0Z" fill="#facc15"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M284 162L313 232"/></circle><path d="M284 162L313 162" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M313 162L304.9 158.1L304.9 165.9Z" fill="#34d399"/><rect x="6" y="266" width="388" height="120" rx="10" fill="#121a23" stroke="#34d399" stroke-width="2"/><text x="16" y="332" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Destino</text><rect x="96" y="276" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="297" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">app</text><rect x="96" y="346" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="132.0" y="367" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">agência</text><rect x="210" y="276" width="72" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246.0" y="297" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">entrada</text><rect x="316" y="346" width="70" height="32" rx="8" fill="#17202c" stroke="#3a4757" stroke-width="2"/><text x="351.0" y="367" font-size="15" fill="#8494a6" text-anchor="middle" font-weight="400">antigo</text><rect x="316" y="276" width="70" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="351.0" y="297" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">novo</text><path d="M170 292L207 292" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M207 292L198.9 288.1L198.9 295.9Z" fill="#a9b7c6"/><path d="M170 362L207 292" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M207 292L199.8 297.3L206.7 301.0Z" fill="#34d399"/><path d="M284 292L313 292" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M313 292L304.9 288.1L304.9 295.9Z" fill="#a9b7c6"/><text x="16" y="410" font-size="15" fill="#34d399" text-anchor="start" font-weight="400">verde: entrou nesta etapa</text><text x="16" y="432" font-size="15" fill="#facc15" text-anchor="start" font-weight="400">tracejada: só existe na ponte</text></svg>
```

Três escolhas fazem quase todo o trabalho.

**Nada muda de lugar.** O app está no alto à esquerda nos três quadros. Se a caixa andasse, o olho gastaria o minuto da banca achando a caixa, e não a mudança. O preço é um espaço vazio onde algo ainda não existe. Pague.

**O apagado continua desenhado.** O sistema antigo aparece no destino, apagado. Tirá-lo de vez deixa a folha mais limpa e apaga a promessa. Quem olha para o quadro de baixo vê o que **deixou** de existir.

**Uma cor por papel, e uma palavra por cor.** Verde entrou, tracejado sai. As duas linhas do rodapé dizem isso para quem não distingue as cores e para quem vai receber a folha por e-mail, sem você ao lado.

## Cada seta carrega cinco informações, e a folha mostra duas
Uma seta com nome e data já é melhor do que a maioria. Por trás dela, guarde uma tabela. É ela que você abre quando a banca aponta.

| Seta | O que viaja | Confirmada ou suposta | Quem responde | Sai quando |
|---|---|---|---|---|
| App → entrada | consulta de cadastro | confirmada em teste | Bento | fica |
| Entrada → novo | leitura e gravação | confirmada em teste | Bento | fica |
| Entrada → antigo | leitura do que não migrou | **suposta**: ninguém conferiu o cartão | Cida e Bento | última agência trocada e dado conferido |
| Agência → antigo | tudo | confirmada, em uso | Cida | agência trocada, uma a uma |
| Novo → antigo, à noite | telefone e endereço | **suposta** | Nuno aponta alguém até o dia 8 | junto com a última agência |

A terceira coluna vem da **prática da autora**: cada ligação leva a marca de confirmada ou suposta, e quem recebe o desenho responde "certo" ou "muda", linha por linha. Isso serve para fugir do "ficou ótimo" coletivo, em que ninguém conferiu nada. Não é resultado de pesquisa. O que a pesquisa oferece perto disso é o achado de [aula:doisdesenhos] e [aula:diagramaruim]: dúvida sobre um desenho raramente vira pergunta por conta própria.

Uma surpresa da tabela: a cópia noturna **não estava** nas seis frases. Ela apareceu quando alguém perguntou como a agência saberia do telefone novo. A primeira passada a menciona no desafio, como se fosse conhecida. Em um projeto real, é assim que a segunda seta provisória aparece: tarde, e pela boca de quem atende.

## Cinco tipos de peça provisória, e a que ninguém desenha
Nem toda ponte é uma seta. Conhecer os tipos ajuda a achar os que faltam na sua folha. A lista é da aula.

| Peça | Como aparece no desenho | O que costuma dar errado | O que a faz sair |
|---|---|---|---|
| **Tradutor** | Uma caixa pequena entre dois sistemas | Ganha regra de negócio e vira um terceiro sistema | O último que fala a língua antiga |
| **Cópia** | Uma seta com horário | O dado do destino é tratado como atual | O fim da última leitura |
| **Gravação dupla** | Duas setas saindo do mesmo lugar | Uma falha, e os dois lados discordam em silêncio | Um período inteiro sem diferença |
| **Tela dupla** | Uma pessoa com dois programas abertos | A pessoa escolhe a tela de que gosta | O treino e o corte da antiga |
| **Gente digitando duas vezes** | **Quase nunca aparece** | Cansaço, erro, hora extra | Alguém perguntar |

A quinta é a ponte mais comum e a menos desenhada. Quando dois sistemas ainda não conversam, uma pessoa lê em um e digita no outro. Para o projeto, custo zero. Para ela, duas horas por dia. Desenhe-a como as outras: uma seta tracejada, com um nome, uma quantidade de horas e uma data. Além de ser justo, é útil. É ela quem descobre primeiro quando os dois lados divergem.

## A conferência que os olhos não fazem
Liste quem atende hoje. Depois procure cada nome em cada etapa. Se uma casa ficar vazia, a folha não sai da sala.

| Quem precisa ser atendido | Hoje | Ponte | Destino |
|---|---|---|---|
| Cliente no app | antigo | entrada | entrada |
| Cliente na agência | antigo | antigo | entrada |
| Central de telefone | antigo | **?** | **?** |
| Relatório do dia 5 | antigo | **?** | **?** |
| Quem investiga fraude | antigo | **?** | **?** |

As duas primeiras linhas estão no desenho de Bento. As outras três não. Ninguém as escondeu: elas usam o antigo por uma porta que não tem nome de canal. **A lista de quem atende hoje não sai da cabeça de quem desenha. Ela sai do registro de acesso do sistema antigo e de uma tarde com quem cuida dele.** Este é um dos motivos pelos quais essa pessoa deveria ver a folha primeiro.

## Três tipos de data, e só um é promessa
| O que se escreve | O que quer dizer | O que a banca pode fazer |
|---|---|---|
| "Sai em setembro de 2027" | Promessa | Cobrar em setembro |
| "Sai quando a última agência trocar; previsão: setembro" | Condição com previsão | Acompanhar o placar todo mês |
| "A data sai no dia 10, com Cida" | Compromisso de ter uma data | Cobrar no dia 10 |
| "Provisória" | Nada | Descobrir pela fatura |

Uma quarta regra evita um erro comum de coerência: **nenhuma peça sai antes de quem depende dela**. Se a tela dupla lê o sistema antigo e só sai em outubro, a data de setembro da ligação está errada, mesmo que ninguém tenha mexido nela. Ponha as peças em fila, da que depende para a que sustenta, e confira se as datas nunca andam para trás.

A própria primeira passada tem um caso para você testar. Lá, a cópia noturna sai em junho e a ligação com o antigo, em setembro, e a correção avisa que as duas datas brigam. Veja por quê. Se essa cópia é a que leva o telefone novo até as agências, junho está errado: enquanto uma agência ler o antigo, ela precisa da cópia. Ou as duas datas andam juntas, ou alguém decidiu que as últimas agências trabalham com telefone velho por três meses. As duas respostas são possíveis. O que não pode é ninguém ter escolhido.

## O rodapé que faz a folha andar sozinha
A folha vai circular sem você. Seis linhas pequenas no pé evitam metade dos mal-entendidos. Este é o rodapé do Alameda, preenchido:

- **Regra da direção:** nenhum canal fala direto com quem guarda os dados.
- **O que muda em cada passagem:** da primeira para a segunda etapa, entram três e sai uma; da segunda para a terceira, entra uma e saem duas.
- **Provisória:** entrada → antigo. 180 mil por mês. Treino: Cida. Conferência do dado: Bento. Sai quando a última das 60 agências trocar; faltam 23; previsão, setembro de 2027.
- **Fora desta folha:** central de telefone, relatório do dia 5, investigação de fraude. Resposta no dia 14.
- **Em aberto:** o trabalho da equipe do sistema antigo depois da ponte. Decide: Helena, até o dia 20.
- **Versão:** 12 de março de 2027. A atual mora no registro de decisões; esta vence em 30 dias.

A quinta linha é a que mais dá vontade de tirar. Se ela sair, a pergunta continua existindo, e passa a ser feita no corredor.

## Noventa segundos de fala, com o dedo na folha
"**Hoje, os dois canais falam direto com o sistema antigo.**" *(Dedo no quadro de cima. Comece pelo que a sala conhece.)*

"**No destino, ninguém fala direto com quem guarda os dados. Todo mundo passa pela entrada.**" *(Pule para o quadro de baixo. Primeiro o fim, dito como regra.)*

"**Para chegar lá sem fechar nenhuma agência, passamos por uma ponte. Entram três ligações, sai uma. Um canal por vez.**" *(Agora o meio, com a diferença em palavras.)*

"**Esta seta tracejada é a que me preocupa. Ela existe só na ponte. Custa 180 mil por mês enquanto existir, e sai quando a última das 60 agências trocar de tela. Hoje faltam 23. Cida e eu respondemos por ela.**" *(O ponto fraco, apresentado por você.)*

"**O que não está na folha: a central de telefone e o relatório do dia 5. Eles usam o antigo por outra porta. Tenho a resposta no dia 14.**" *(O limite do desenho, com data.)*

Leia em voz alta com um cronômetro. A ordem **hoje, destino, ponte** não é a da folha. Quem ouve aguenta melhor a parte complicada quando já sabe onde ela termina. É escolha da aula: experimente as duas com alguém de fora e fique com a que a pessoa consegue recontar.

## A mesma folha, à mão e ao vivo, em quatro minutos
Em entrevista, o quadro está em branco e a banca olha você desenhar. A ordem de quem desenha é diferente da ordem de quem apresenta.

1. **Primeiro minuto: as caixas, sem seta nenhuma.** Diga os nomes enquanto escreve. Deixe à direita uma coluna vazia e diga para que serve: "aqui vão as coisas que têm data para sair".
2. **Segundo minuto: hoje, em uma cor.** Uma frase por seta. Pergunte: "falta alguém que usa este sistema?". Em um caso de entrevista, essa pergunta costuma render um fato que não estava no enunciado.
3. **Terceiro minuto: o destino, em outra cor, no mesmo desenho.** Diga a regra. Risque de leve o que sai, sem apagar. O risco fica visível, e a banca vê a troca.
4. **Quarto minuto: a ponte.** Desenhe a seta tracejada e escreva na coluna da direita: quem, quanto por mês, sai quando. Onde não souber, escreva um ponto de interrogação **com um nome ao lado**.

Um quadro só, com três cores, é pior para ler do que três quadros. Ao vivo, ganha por outro motivo: a sala acompanhou cada traço, e a sua voz fez o papel da legenda. Se sobrar tempo, refaça em três quadros pequenos no canto. Se alguém fotografar o quadro, peça para fotografar os três. O rabisco de três cores, sem a sua voz, vira o desenho confuso que [aula:diagramaruim] ensina a consertar. O roteiro inteiro da conversa de 45 minutos está em [aula:metodosd].

## Seis perguntas que a banca faz com a folha na mão
**"Por que não ir direto?"** "Porque 60 agências trocariam de tela no mesmo dia. Se cada uma tiver 97% de chance de estar pronta, a chance de todas estarem é 16%. Com um canal só e dez agências, eu iria direto." *Mostre também quando a resposta seria outra.* [aula:bigbang] *trata da escolha inteira.*

**"Quanto custa este meio?"** "180 mil por mês, quase tudo fixo. Os dois últimos meses custam o mesmo que os dois primeiros." *Se não souber o valor, diga quem sabe e quando.*

**"E se a verba acabar aqui?"** *(dedo na ponte)* "O app já funciona melhor e a agência funciona como hoje. Dá para ficar parado, pagando os 180 mil. Não é um bom lugar para morar." *Toda ponte precisa aguentar essa pergunta.*

**"Quem mais usa o antigo?"** "Achei cinco usos no registro de outubro. Dois estão na folha." *A pior resposta é "só esses".*

**"E se o novo não aguentar?"** "Até a primeira agência trocar, volto o app em uma hora. Depois da décima, voltar exige copiar os dados de volta, e isso leva um fim de semana." *A volta também tem prazo de validade.*

**"Você tem certeza do destino?"** "Da regra, sim. Da caixa 'cadastro novo', tenho 80%: a escolha do produto fecha em março. A ponte é a mesma nos dois casos que estou comparando." *Separe o que é firme do que é aposta, como em* [aula:umadecisao].

## A mesma folha, lida como principal e como diretora
| | **Principal** | **Diretora** |
|---|---|---|
| O que procura na folha | A ligação que falta e o dado com dois donos | Quem perde o quê, e em que mês |
| A pergunta | "O que acontece entre os quadros?" | "Quem concordou em pagar o meio?" |
| Sinal de maturidade | Mostra a própria suposição marcada | Mostra a conversa com a equipe que cuida do antigo |
| O que não aceita | Seta sem verbo e sem dono | Caixa que some sem que alguém tenha sido avisado |

Se você quer ser vista nos dois papéis, a folha tem de aguentar as duas leituras, e a fala precisa passar pelas duas em noventa segundos.

# quebre
Um erro de cópia tirou a agência do desenho. Os casos abaixo são de pontes desenhadas sem erro de cópia nenhum.

## O plano da internet que não tinha último dia
Em julho de 2008, um documento público propôs um plano para a internet inteira trocar de sistema de endereços, do IPv4 para o IPv6. Ele tem a estrutura da folha de Bento. **Preparação** até dezembro de 2009. **Transição** de janeiro de 2010 a dezembro de 2011, com os dois sistemas funcionando em serviço de verdade. **Depois da transição** a partir de janeiro de 2012, com a rede apoiada sobretudo no novo [@rfc5211, seções 2 e 3].

O próprio texto avisa que não obriga ninguém e que existem outros planos possíveis. A nota de abertura diz que ele não é candidato a padrão. Ainda assim, é um plano com três etapas, regras por etapa e datas.

O que aconteceu? Em 28 de março de 2026, mais de catorze anos depois da data, o acesso aos serviços do Google por IPv6 passou de metade pela primeira vez: **50,10%**. A diferença entre países era enorme, com 73% na França e 10% na Espanha, e a média das fontes que a Internet Society acompanha estava em 43% [@isoc2026].

Seria injusto chamar o plano de fracasso, porque ninguém tinha poder de cumpri-lo. O que ele ensina está na última regra da última fase: quem quisesse **podia continuar** oferecendo IPv4 [@rfc5211, seção 2.3]. O plano marcou o dia em que o novo chegaria. Não marcou o dia em que o velho sairia, nem quem o tiraria. E o autor anotou a causa provável: a mudança pedia esforço de organizações que não ganhavam quase nada com ela [@rfc5211, seção 2].

**A pergunta para a sua folha:** quem ganha com o fim da ponte é a mesma pessoa que precisa trabalhar para acabar com ela? Se não é, a data é um desejo.

## Dezenove anos e meio de televisão em dobro
O Brasil fez a ponte mais demorada que quase todo mundo aqui atravessou sem saber o nome. Em 29 de junho de 2006, um decreto criou a televisão digital aberta. Cada emissora ganhou um segundo canal, para transmitir em digital **sem interromper** o analógico, e o mesmo programa passou a ir ao ar duas vezes. O período de transição seria de dez anos, e no fim os canais antigos voltariam para a União [@decreto5820, art. 7º e 10].

É uma folha exemplar: hoje, ponte e destino, a peça provisória com nome (o canal analógico), data (junho de 2016) e o motivo para sair. Veja o que houve com a data.

```svg alt="Linha do tempo de 2006 a 2025: quatro atos marcam o fim do sinal analógico para 2016, 2018, 2023 e junho de 2025; o fim aconteceu em 30 de dezembro de 2025" legenda="Cada barra vai do dia em que a regra saiu até o fim que ela prometia. A verde é o que aconteceu. Fontes no texto."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A última data mudou quatro vezes</text><text x="24" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="400">decreto de 2006</text><path d="M33 76H209" stroke="#6aaeff" stroke-width="7" stroke-linecap="round"/><text x="219" y="81" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2016</text><text x="24" y="110" font-size="15" fill="#c084fc" text-anchor="start" font-weight="400">decreto de 2013</text><path d="M157 124H253" stroke="#c084fc" stroke-width="7" stroke-linecap="round"/><text x="263" y="129" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">2018</text><text x="24" y="158" font-size="15" fill="#f472b6" text-anchor="start" font-weight="400">portaria de 2016</text><path d="M202 172H341" stroke="#f472b6" stroke-width="7" stroke-linecap="round"/><text x="192" y="177" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">2023</text><text x="24" y="206" font-size="15" fill="#facc15" text-anchor="start" font-weight="400">portaria de 2023</text><path d="M340 220H367" stroke="#facc15" stroke-width="7" stroke-linecap="round"/><text x="330" y="225" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">jun 2025</text><path d="M33 268H376" stroke="#34d399" stroke-width="9" stroke-linecap="round"/><text x="24" y="254" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">o que aconteceu: 30 dez 2025</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M33 268H376"/></circle><path d="M24 290H376" stroke="#3a4757" stroke-width="1.5"/><text x="24" y="310" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">2006</text><text x="94" y="310" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">2010</text><text x="182" y="310" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">2015</text><text x="270" y="310" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">2020</text><text x="358" y="310" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">2025</text></svg>
```

| Quando | O que mudou |
|---|---|
| 2013 | Um decreto troca a data única por um cronograma, de 2015 até o fim de 2018 [@decreto8061] |
| 2016 | Outro decreto deixa o cronograma com o ministério, sem data final no texto [@decreto8753]. Uma portaria leva o desligamento completo até 2023 [@set2026, p. 9] |
| 2023 | Nova portaria empurra 1.005 cidades para junho de 2025, para não deixar sem sinal municípios pequenos em que a recepção digital ainda não era satisfatória [@agenciagov2023] |
| 2025 | As últimas 74 cidades, no Rio Grande do Sul, ganham prazo por causa de eventos climáticos. A última transmissão analógica para em 30 de dezembro [@teletime2026] |

De dez anos planejados para dezenove e meio. Foi um fracasso? Olhe por dentro antes de responder.

**A ponte dependia de uma peça que não estava no desenho: o aparelho de cada casa.** Uma dissertação da Universidade de Brasília, de 2008, já registrava o problema. O governo falava em um conversor de 200 reais, e os vendidos no começo custavam de 500 a 1.100 [@rodrigues2008, p. 42]. A emissora podia estar pronta, e a sala da casa não.

**O destravamento veio de outra pessoa que ganhava com o fim.** As operadoras de telefonia queriam a faixa que a televisão antiga ocupava, para o 4G. O leilão criou uma entidade, formada por elas, para distribuir mais de 13 milhões de kits de conversor e antena a famílias de baixa renda [@set2026, p. 10]. Quem ganhava com o fim passou a pagar por ele. Compare com a internet, em que isso não aconteceu.

**A primeira cidade mostrou que a régua também se negocia.** Em Rio Verde, em Goiás, o sinal foi desligado em março de 2016 com cerca de 85% das casas prontas, e a previsão era de 93% [@set2026, p. 10]. A fonte é a revista da própria entidade do setor, que chama o índice de suficiente para um teste. Pode ter sido. Quem estava nos 15% não foi ouvido na reportagem.

A lição é mais fina do que "cumpra a data". Cada adiamento tinha um motivo dito em público, e o último protegia cidades atingidas por um desastre. **O defeito não era adiar. Era ter desenhado a ponte sem a sala de estar.** Quando a peça que faltava ganhou dono e dinheiro, a ponte começou a acabar.

## O que as duas pontes ensinam à folha do Alameda
Ponha a internet e a televisão lado a lado e faça ao desenho de Bento três perguntas. A comparação é da aula, com dois casos escolhidos por ela. Serve para achar perguntas, e não para provar regras.

| Pergunta | Internet | Televisão | Alameda |
|---|---|---|---|
| Que peça necessária está fora do desenho? | A vontade de milhares de redes | O aparelho de cada casa | O treino de cada agência, e a tela da central de telefone |
| Quem ganha com o fim paga por ele? | Não | Só depois do leilão | Nuno ganha com o fim, e o treino sai da verba de Cida |
| Existe um último dia, com alguém que desliga? | Não | Sim, e mudou quatro vezes | Uma data, dois nomes e nenhuma condição |

A segunda linha é a mais útil. No Alameda, cada mês de ponte custa 180 mil a finanças. O treino que encurta a ponte custa horas às agências, que não economizam nada. Se Cida atrasa o treino para atender melhor em dezembro, ela age bem **do ponto de vista da área dela**, e a ponte ganha um mês. Nenhuma cobrança conserta isso. Conserta-se mudando quem paga: Nuno cede a Cida parte da economia, e o treino passa a ter dinheiro. Essa conversa cabe em uma linha da folha: "treino pago pela economia do antigo".

## A caixa que some tem gente dentro
Esta cena é fictícia e junta várias situações.

Bento mostra a folha pela primeira vez, na sala grande. No quadro de baixo, a caixa "sistema antigo" está vazia. Silêncio. Dário, que cuida desse sistema há dezesseis anos, com uma equipe de cinco pessoas, diz: "Esse desenho tem erro. O antigo faz trinta coisas que não estão aí". Bento responde que os detalhes vêm depois. Na semana seguinte, os pedidos de acesso ao sistema antigo começam a demorar.

```svg alt="À esquerda, a caixa do sistema antigo vira um espaço vazio na folha; à direita, a mesma caixa tem cinco pessoas dentro, e elas continuam ali quando a caixa some" legenda="A mesma mudança, vista por quem desenha e por quem trabalha na caixa."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="100" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">na folha</text><text x="300" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">na sala</text><rect x="20" y="44" width="160" height="56" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sistema antigo</text><rect x="220" y="40" width="160" height="78" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="60" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sistema antigo</text><circle cx="240" cy="80" r="8" fill="#6aaeff"/><path d="M228 104q0-14 12-14t12 14z" fill="#6aaeff"/><circle cx="270" cy="80" r="8" fill="#6aaeff"/><path d="M258 104q0-14 12-14t12 14z" fill="#6aaeff"/><circle cx="300" cy="80" r="8" fill="#6aaeff"/><path d="M288 104q0-14 12-14t12 14z" fill="#6aaeff"/><circle cx="330" cy="80" r="8" fill="#6aaeff"/><path d="M318 104q0-14 12-14t12 14z" fill="#6aaeff"/><circle cx="360" cy="80" r="8" fill="#6aaeff"/><path d="M348 104q0-14 12-14t12 14z" fill="#6aaeff"/><path d="M100 104L100 146" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M100 146L103.9 137.9L96.1 137.9Z" fill="#facc15"/><path d="M300 122L300 146" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M300 146L303.9 137.9L296.1 137.9Z" fill="#facc15"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 122L300 146"/></circle><rect x="20" y="154" width="160" height="56" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="100" y="188" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">nada</text><rect x="220" y="150" width="160" height="70" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><circle cx="240" cy="176" r="8" fill="#fb8b8b"/><path d="M228 200q0-14 12-14t12 14z" fill="#fb8b8b"/><circle cx="270" cy="176" r="8" fill="#fb8b8b"/><path d="M258 200q0-14 12-14t12 14z" fill="#fb8b8b"/><circle cx="300" cy="176" r="8" fill="#fb8b8b"/><path d="M288 200q0-14 12-14t12 14z" fill="#fb8b8b"/><circle cx="330" cy="176" r="8" fill="#fb8b8b"/><path d="M318 200q0-14 12-14t12 14z" fill="#fb8b8b"/><circle cx="360" cy="176" r="8" fill="#fb8b8b"/><path d="M348 200q0-14 12-14t12 14z" fill="#fb8b8b"/><text x="300" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">e nós, vamos para onde?</text><text x="100" y="242" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">ficou limpo</text></svg>
```

Antes de escrever "Dário resiste à mudança", separe o que se sabe do que se imagina.

| Pessoa | O que se viu | O que pode estar em jogo | O que o desenho não disse a ela |
|---|---|---|---|
| **Dário** | Apontou um erro em público; depois, demora | Ele pode ter razão sobre as trinta coisas. A equipe dele pode ter perguntado, no corredor, se ainda terá trabalho. E pode estar com serviço demais | O que acontece com as cinco pessoas, e em que mês |
| **Bento** | "Os detalhes vêm depois" | Medo de perder a sala no primeiro slide | Que a folha era a primeira notícia |
| **Cida** | Não falou | Ela depende de Dário toda madrugada | Que a data dela depende do ânimo dele |
| **A equipe de Dário** | Não estava na sala | Emprego, orgulho, um saber que ninguém escreveu | Tudo |

A explicação mais simples para a demora é volume: a equipe tem o serviço de sempre e mais os pedidos do projeto. Bento só saberá perguntando.

Três respostas têm defesa.

| Resposta | O que protege | O que custa |
|---|---|---|
| **Manter a folha e conversar com Dário depois** | O calendário da apresentação | A primeira versão já circulou. Cada dia de silêncio é preenchido pela imaginação de alguém |
| **Tirar a caixa vazia e mostrar só "depois: a definir"** | Ninguém se assusta | É meia verdade. Nuno vai perguntar quando o custo acaba, e Dário descobrirá que você sabia |
| **Levar a folha a Dário, a sós, antes da próxima reunião, com duas perguntas: "o que falta?" e "o que a sua equipe vai fazer na ponte e depois?"** | A verdade do desenho e o respeito por quem o sustenta | Uma ou duas semanas. E a segunda pergunta talvez não tenha resposta que Bento possa dar |

A aula fica com a terceira, com uma condição difícil: **Bento não promete o que não é dele**. Se ninguém decidiu o destino das cinco pessoas, a frase honesta é: "Eu não decido isso, e hoje ninguém decidiu. Pedi à Helena uma resposta até o dia 20, e a pergunta está na folha, com o nome dela". Helena é a diretora. Agora a caixa vazia tem dono.

O que se perde? Bento pode ouvir trinta coisas verdadeiras, e então a data de setembro cai antes de ser anunciada. Também se perde a surpresa do slide limpo. E pode acontecer de a resposta de Helena ser ruim para a equipe. Dizer cedo não torna boa uma notícia ruim. Dá às pessoas tempo para agir.

**O que a pesquisa diz.** David Schweiger e Angelo DeNisi fizeram um experimento de campo quando duas empresas anunciaram uma fusão. Uma fábrica recebeu um programa de comunicação realista sobre o que ia mudar. Outra recebeu a informação limitada de costume. Na fábrica informada, os efeitos ruins da fusão foram menores [@schweiger1991]. Só li a descrição do resumo, e são duas fábricas, de 1991. O sentido combina com o que a justiça de processo mostra, contado em [aula:tresdesafios]: diante de notícia ruim, o modo pesa mais.

Há uma leitura que contraria o conforto da aula. Se o fim da caixa significa mesmo perder o emprego, uma boa conversa de Bento pode servir para **obter cooperação de quem será dispensado**. O que separa respeito de manipulação aqui é o que se conta, e a quem se deixa escolher. Se Dário souber que o conhecimento dele é o que segura a data, ele pode negociar com isso. É um direito dele. [aula:resistencia] trata a objeção como informação, [aula:mudar] cuida da mudança inteira, e a conversa sobre desligamento, quando existir, tem regras próprias em [aula:desligar].

**Um degrau acima.** Quem é principal ouve "faz trinta coisas que não estão aí" e pede a lista: é o melhor teste que o desenho vai receber. Quem é diretora ouve outra coisa: a data de setembro está nas mãos de cinco pessoas que acabaram de saber, por uma caixa vazia, que o trabalho delas acaba. Ela resolve o destino das cinco **antes** de aprovar a folha, porque isso é parte do custo da ponte, e a única parte que pode fazê-la dobrar de tamanho.

## Escrever o nome de alguém na seta é um pedido, e pode ser recusado
A aula manda pôr um nome em cada peça provisória. Feito sem cuidado, isso vira uma armadilha. Bento escreveu "sai em setembro de 2027, Cida e eu" e projetou na parede. Cida leu ali, junto com quinze pessoas, que respondia por uma data.

O que ela podia fazer? Contestar em público e parecer pouco comprometida. Ou calar e herdar uma promessa que não fez. As duas saídas são ruins, e quem as criou foi o desenho.

Três cuidados resolvem quase tudo:

- **Pergunte antes, e aceite não.** "Posso pôr o seu nome aqui? O que você precisa para que essa data seja sua?" A segunda pergunta importa mais. Se a resposta for "de treinadores que não tenho", o nome certo na seta é o de quem pode dar os treinadores.
- **Escreva pelo que a pessoa responde.** "Cida: treino das agências. Bento: conferência do dado. Nuno: aviso ao fornecedor." Três pedaços com dono valem mais do que um setembro com dois.
- **Deixe a recusa visível.** "Dono: a definir por Helena até o dia 20" é uma linha honesta. Um nome posto à força produz uma folha completa e um buraco no lugar de sempre.

Há um uso ruim disso, e convém reconhecê-lo. Pôr o nome de alguém em uma data impossível é um jeito conhecido de preparar um culpado. Se você perceber que uma folha faz isso com outra pessoa, diga em voz alta: "acho que essa data não é dela". Se fizer com você, responda no mesmo dia, por escrito e sem drama: "vi o meu nome em setembro. Assumo o treino se tiver quatro treinadores até março. Sem eles, a data é outra, e proponho falarmos disso na quinta". [aula:acordoescrito] e [aula:expectativa] continuam daqui.

## Quando deixar uma parte borrada, e quando isso cobra juros
Às vezes a sala concorda porque a folha é vaga. "Entrada comum" quer dizer uma coisa para o time do app e outra para as agências, e as duas áreas aplaudem. Chahrazad Abdallah e Ann Langley estudaram o plano estratégico de uma organização cultural escrito assim. No começo, a ambiguidade **ajudou**: cada grupo achou lugar para o que queria fazer, e as pessoas se mexeram. Com o tempo, as interpretações se chocaram, e a organização se esticou além do que podia [@abdallah2013]. Li só o resumo, e é um caso.

Dá para usar o borrão com honestidade, desde que ele tenha moldura. Escreva na folha: "**em aberto: quem cuida da entrada. Decide: Helena, dia 20**". O que não pode é saber que duas pessoas estão aplaudindo coisas diferentes e deixar passar. Quem segura o arquivo decide o que entra e o que sai dele, poder que [aula:narrativa] mostra em dois estudos. Uma caixa ambígua de propósito é uma decisão tomada por você, sozinha, em nome de todo mundo.

## Quando a folha está certa e o destino está errado
Uma folha boa tem um efeito perigoso: dá vontade de defendê-la. Depois de mostrar a mesma figura vinte vezes, quem desenhou começa a proteger a figura. A cada notícia contrária, ajusta a ponte e nunca o quadro de baixo.

Combine consigo, por escrito e antes, **o que faria o destino mudar**. No Alameda, três coisas bastariam: o cadastro novo não aguentar o dia de pagamento em teste; o preço dele dobrar na renovação; ou uma lei mudar quem pode guardar o dado. Ponha a lista atrás da folha. Quando a banca perguntar "e se vocês estiverem errados?", leia-a em voz alta.

Existe também o custo social de mudar. Cida já treinou 37 agências. Nuno já prometeu a economia. Mudar o destino em março desmente os dois. Quem é diretora sabe que essa conta não aparece na folha, e que ela explica por que tantos destinos ruins são alcançados com capricho. O jeito de baixar esse custo é ter dito, desde o primeiro dia, que o quadro de baixo tem uma data de revisão, e cumprir essa data mesmo quando tudo vai bem.

## Seis folhas que mentem sem nenhuma seta errada
1. **A ponte do tamanho do destino.** Três quadros iguais sugerem três períodos iguais. Se a ponte dura 26 meses e a troca final dura um fim de semana, escreva a duração em cada quadro.
2. **A ponte única.** Duas ondas de agências são duas pontes. Uma só, "para simplificar", esconde o mês em que as três telas convivem.
3. **O destino com produto.** Uma marca no quadro de baixo vira contrato na cabeça de quem ouve. Se a escolha não foi feita, escreva a função.
4. **A seta com data e sem dono.** Em setembro, todo mundo vai achar que era de outra pessoa.
5. **A versão antiga que circula.** A folha de março continua em doze apresentações. Ponha a data no canto, e um endereço onde mora a atual.
6. **O verde antecipado.** A seta foi "entregue" e ninguém usa. Verde quer dizer que alguém é atendido por ela.

## Quando não fazer esta folha
- **Quando não há ponte.** Uma troca pequena, feita e desfeita em uma hora, pede um roteiro, e não um desenho de direção.
- **Quando o destino ainda está em disputa.** Uma folha bonita encerra uma discussão que não terminou. Leve duas, lado a lado, e diga que são duas.
- **Quando há mais de uns sete elementos por quadro.** Divida por canal. O estudo que a primeira passada cita, de Harald Störrle, liga o tamanho do desenho e os defeitos de traçado à dificuldade de entendê-lo [@storrle2016].
- **Quando a banca pediu a decisão.** A folha responde "para onde e por onde". "Por quê" é outro slide.

# agora
## Uma tarde para desenhar a sua, com quatro pessoas
Convide quem cuida do antigo, quem atende o público, quem paga e quem vai construir. Os tempos são da aula.

1. **A lista antes do desenho (30 minutos).** Quem é atendido hoje? Uma linha por canal, relatório e pessoa. Quem cuida do antigo fala primeiro.
2. **O quadro de hoje (15 minutos).** Só com a lista. Se uma linha não couber em nenhuma seta, falta uma seta.
3. **O destino e a regra (20 minutos).** Uma frase que decide o que não está no desenho. Depois, as setas.
4. **A ponte (40 minutos).** O que entra, o que sai, e quem é dono de cada dado nesse período.
5. **A conta das despedidas (15 minutos).** Quais ligações existem só no meio? Se deu zero, desconfie.
6. **A conferência (20 minutos).** A lista do passo 1 contra as três etapas, em voz alta.
7. **As pessoas (20 minutos).** Para cada caixa que some: quem trabalha nela, quem decide sobre isso e em que dia responde.
8. **O teste do corredor (10 minutos).** Mostre a folha a alguém de fora por um minuto, tire-a da frente e peça que a pessoa conte. O que ela não contar não está no desenho.

## Exercícios
::: exercicio 1. A conta das provisórias
Hoje: A fala com X, B fala com X. Ponte 1: A fala com E, B fala com X, E fala com X, X manda cópia para N. Ponte 2: A fala com E, B fala com E, E fala com X e com N. Destino: A e B falam com E, E fala com N. Quais ligações são provisórias? Em que etapa cada uma sai?
:::
::: solucao
Hoje tem A→X e B→X. O destino tem A→E, B→E e E→N. Tudo o que aparece no meio e não está em nenhum dos dois é provisório: **E→X** (pontes 1 e 2) e **X→N** (só na ponte 1).
E→X sai na passagem da ponte 2 para o destino. X→N sai na passagem da ponte 1 para a 2. As duas precisam de dono e condição.
**Erro comum:** chamar B→X de provisória na ponte 1. Ela já existia hoje. É uma ligação que **ainda não saiu**, e o dono dela é quem cuida de B.
:::

::: exercicio 2. Uma regra mais dura
Na passagem de hoje para a ponte, o programa aceitou ordens em que o app chega à entrada e a entrada chega só ao cadastro novo. Mas os dados ainda estão no antigo. Se o app precisa alcançar **o antigo** em todos os momentos, quantas das 24 ordens servem?
:::
::: solucao
Para o app alcançar o antigo depois de perder a seta direta, precisam existir app→entrada **e** entrada→antigo. Então a retirada tem de vir depois das duas. Entre essas três mudanças, a retirada é a última em uma de cada três arrumações: $24 / 3 = 8$.
As ordens caem de 10 para 8. As duas que saíram são as traiçoeiras: todas as setas de pé, e o app perguntando a um cadastro vazio. O programa não estava errado. **A pergunta que fizemos a ele é que era fraca.**
:::

::: exercicio 3. A última que falta
São 40 lojas. Cada uma tem 95% de chance de estar pronta na data, sem depender das outras. A ponte custa 90 mil por mês. (a) Qual a chance de desligar no dia? (b) Alguém propõe treinar todas até 99%, por 60 mil. Vale? Suponha que, se não der, o atraso seja de dois meses.
:::
::: solucao
(a) $0{,}95^{40} \approx 13\%$.
(b) Com 99%, $0{,}99^{40} \approx 67\%$. O custo esperado do atraso é a chance de não dar vezes 180 mil. Antes: $0{,}87 \times 180 \approx 157$ mil. Depois: $0{,}33 \times 180 \approx 60$ mil. A economia esperada é de uns 97 mil, contra 60 mil de treino. Vale, com folga de 37 mil.
**O que pode derrubar a conta:** o treino não chegar a 99%. Se chegar só a 97%, a chance é de 30%, o atraso esperado custa uns 127 mil, e a economia de 30 mil não paga o treino. Então a pergunta para quem propôs é: "de onde vem o 99?".
:::

::: exercicio 4. Grave dois minutos
Dário acaba de dizer, na sala, que o seu desenho tem erro. Grave a sua resposta de 30 segundos. Depois escreva a mensagem que manda a ele no mesmo dia.
:::
::: solucao
**Na sala:** "Obrigado, Dário. É bem possível. Eu desenhei os dois canais que conheço. Trinta coisas mudam esta data, então prefiro ouvir você antes de defender setembro. Posso passar aí amanhã? Para todos: tratem a data como rascunho até sexta."
**A mensagem:** "Dário, errei na ordem: você devia ter visto a folha antes da sala. Queria duas coisas de você: a lista do que o antigo faz e não está lá, e a sua opinião sobre o que a equipe vai fazer durante a ponte. Sobre depois da ponte, eu não decido e hoje não há resposta. Pedi uma à Helena até o dia 20 e conto a você no mesmo dia, seja qual for."
**Critérios (2 pontos cada):** aceita a possibilidade do erro sem teatro; rebaixa a data na frente de todos; reconhece a ordem errada; não promete o que não é seu; dá um dia.
**Perde pontos:** "vamos levar isso para fora da reunião", dito para encerrar; "ninguém vai perder o emprego", se você não sabe.
:::

::: exercicio 5. Encolha para um minuto
Pegue a folha do Alameda e corte a fala de 90 para 45 segundos. O que sai primeiro?
:::
::: solucao
Sai o quadro de hoje, se a banca é da casa: ela vive nele. Encurta-se a ponte para uma frase ("entram três ligações, sai uma, um canal por vez"). **Não sai** a seta tracejada, com custo, condição e dono: é o motivo de a folha existir. E não sai a frase sobre o que falta no desenho. Quem corta o limite para ganhar tempo gasta o tempo depois, em perguntas.
:::

::: exercicio 6. O seu nome na seta dos outros
Na reunião de segunda, a folha projetada diz: "relatório do dia 5: novo caminho pronto em maio". Ao lado, o seu nome. Ninguém falou com você. Você acha que agosto é possível, com ajuda da área de dados. Escreva a sua fala na hora (até 40 palavras) e a mensagem de depois (até 80).
:::
::: solucao
**Na hora:** "Vi o meu nome em maio, e é a primeira vez que leio isso. O relatório pode ser meu. Maio, hoje, não é. Trago uma data na quinta. Podemos marcar como 'a confirmar' na folha agora?"
**Depois:** "Confirmo: assumo o relatório do dia 5. Com uma pessoa da área de dados por seis semanas, fica pronto em agosto. Sem ela, em novembro. Maio só seria possível entregando sem a conferência com a contabilidade, e eu não recomendo. Preciso de um sim ou não sobre a pessoa até sexta. Enquanto isso, a ponte não pode fechar antes de agosto: a data da seta tracejada muda junto."
**Critérios (2 pontos cada):** aceita o que é seu; recusa a data sem acusar ninguém de má-fé; muda a folha na frente de todos; oferece duas datas com condição; percebe que **outra data do desenho cai junto**. O último é o que separa quem cuida da própria parte de quem lê a folha inteira.
:::

## Um caso de qualificação: as passagens da Viação Serra Azul
**Este caso é fictício.** A viação vende passagens em quatro lugares: guichê, aplicativo, totem da rodoviária e agências parceiras. Tudo passa por uma central de reservas antiga, cuidada por seis pessoas. O destino é um sistema de vendas novo, atrás de uma porta única. A arquiteta anterior deixou esta tabela.

| Ligação | Hoje | Ponte 1 (jan a abr) | Ponte 2 (mai a jul) | Destino (ago) |
|---|---|---|---|---|
| Guichê → central | sim | sim | | |
| App → central | sim | | | |
| Totem → central | sim | | | |
| Parceiros → central | sim | sim | sim | |
| App → porta | | sim | sim | sim |
| Guichê → porta | | | sim | sim |
| Totem → porta | | | sim | sim |
| Parceiros → porta | | | | sim |
| Porta → central | | sim | sim | |
| Porta → vendas | | sim | sim | sim |
| Central → vendas, cópia à noite | | sim | | |

O que mais se sabe: o contrato da central termina em 31 de julho e pode ser estendido por 210 mil reais ao mês. O contrato com os parceiros pede aviso de 90 dias para qualquer mudança técnica, e ninguém avisou. Já é 20 de abril. Os parceiros vendem 18% das passagens. A folha mostra a central vazia em agosto, e nenhuma nota sobre as seis pessoas.

**Tarefa.** Ache os defeitos da ponte, redesenhe, e escreva o que diz em dois minutos à diretoria.

::: solucao Uma leitura do caso
**A conta das despedidas.** Só no meio existem porta → central e central → vendas. Duas ligações provisórias, nenhuma com dono.

**Defeito 1: o totem some.** Na ponte 1, ele não aparece em nenhuma linha. Na tabela isso é uma casa vazia. Na rodoviária, é um totem desligado por quatro meses, ou ligado em um sistema que o plano diz que ele não usa. Primeiro passo: perguntar o que está acontecendo **hoje** com o totem, porque a ponte 1 já está em abril.

**Defeito 2: a mesma poltrona pode ser vendida duas vezes.** Na ponte 2, os parceiros ainda gravam na central, e a cópia noturna acabou. O app lê vendas, pela porta. Uma poltrona vendida por parceiro não chega a quem compra no app. Todas as setas estão de pé, e o dado tem dois donos. É o caso da "mistura", e com 18% das vendas ele acontece toda noite.

**E a cópia noturna resolveria?** Só em parte. Ela atrasa um dia, e a poltrona se vende em minutos. Durante a ponte, **a reserva precisa ter um dono só**. O mais simples é a central continuar dona das poltronas até o último parceiro sair, com a porta perguntando a ela.

**Defeito 3: a data não cabe no contrato.** Avisar os parceiros hoje libera a mudança em 19 de julho. Sobram doze dias até o fim da central, para um número de parceiros que a tabela não diz. Setembro é mais provável do que agosto.

**Defeito 4: seis pessoas sem uma linha.** Elas são quem sabe como a poltrona é reservada. Se começarem a procurar emprego em maio, a ponte cai antes do contrato.

**Três saídas defensáveis:**

| Saída | Custa | Serve se |
|---|---|---|
| Avisar hoje e estender a central por dois meses | 420 mil | Os parceiros são poucos e cooperam |
| Pôr um adaptador: os parceiros continuam falando do jeito antigo, e a porta traduz | Um trabalho a mais, que também é provisório | O contrato permite mudar por trás sem aviso. Quem confirma é o jurídico |
| Tirar app e guichê da ponte 2 e parar na ponte 1 até resolver os parceiros | Adia o ganho | O defeito 2 já causou venda dupla |

**Dois minutos à diretoria:** "A folha que vocês aprovaram tem quatro furos, e um deles vende a mesma poltrona duas vezes a partir de maio. Peço para não entrar na ponte 2 no dia 1º. Preciso de três respostas nesta semana: do jurídico, se um adaptador dispensa o aviso de 90 dias; da operação, como o totem funciona hoje; e de vocês, o que acontece com as seis pessoas da central depois de agosto. Com elas, trago na sexta uma data que eu consiga defender. A minha aposta é setembro, com até 420 mil a mais."

**O que muda a resposta:** uma extensão do contrato mais barata; um registro de que a venda dupla já é tratada por outra regra; parceiros que aceitem abrir mão do prazo por escrito.
:::

::: exemplo Como corrigir, em 20 pontos
| Critério | Pontos |
|---|---|
| Acha o totem pela conferência, e não por sorte | 3 |
| Explica a venda dupla como dado com dois donos | 5 |
| Percebe que a cópia noturna é insuficiente | 2 |
| Faz a conta dos 90 dias contra o fim do contrato | 3 |
| Trata as seis pessoas como parte do plano, com dono e dia | 4 |
| Pede uma decisão clara, com o que falta saber | 3 |

Quem acha os quatro defeitos e culpa a arquiteta anterior perde 2 pontos. Ela deixou uma tabela completa o bastante para que os furos fossem achados.
:::

## Para usar na segunda-feira
- Pegue o desenho de futuro mais recente da sua casa. **Ele tem meio?** Se não, desenhe só o meio.
- Conte as ligações que existem só na ponte. Ao lado de cada uma, um nome e um "sai quando".
- Escolha uma caixa que some e pergunte a quem trabalha nela o que o desenho não mostra.
- Peça o registro de acesso do sistema antigo do último mês. Compare com os canais da folha.
- Cubra o desenho e conte-o em 45 segundos a alguém de outra área. Depois peça que a pessoa conte de volta.

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Três quadros parados com a diferença escrita em palavras fazem as pessoas acharem mais ligações esquecidas do que os mesmos quadros sem palavras?
**Método.** Noventa pessoas de tecnologia e de negócio, repartidas por sorteio em três grupos: só quadros; quadros com a lista "entra, sai"; quadros com a lista de quem precisa ser atendido. Todas veem quatro casos, dois com um canal esquecido.
**Medidas.** Se a pessoa acha a falta, em quanto tempo, e quantas vezes acusa uma falta que não existe.
**O que esperar.** Pelo estudo de Archambault e colegas, os quadros são rápidos e fracos para ver o que entrou [@archambault2011]. A aposta da aula é que a lista de atendidos ganha da lista de setas, porque só ela tem a linha do que **deveria** estar ali.
**Ameaças à validade.** Trinta pessoas por grupo só mostram diferenças grandes. Quem sabe que há erro procura mais. E o caso no papel não tem um Dário na sala.

# lembrar
## O que está firme, o que se discute e o que é da aula
| Afirmação | Situação |
|---|---|
| Pôr tudo antes de tirar mantém todo canal com caminho | Provado aqui, em duas metades |
| Um caminho de pé garante o dado certo | Falso; é preciso dizer quem é dono do dado em cada etapa |
| Quadros parados ajudam a entender o todo | Dois estudos pequenos, com redes de outros assuntos |
| Quadros parados ajudam a achar o que entrou | Pior do que a animação em um deles; escreva a diferença |
| Setas fazem ler funcionamento | Experimento com 67 estudantes e máquinas simples |
| O provisório tende a ficar | Medido em chaves de programas; em ligações entre sistemas, temos casos |
| A ponte acaba quando quem ganha com o fim paga por ele | Leitura da aula, a partir de dois casos |

## Três discussões que continuam
**Desenhar o destino ou só o próximo passo?** Uma tradição parte do futuro desejado e volta até hoje. Outra desconfia de futuros detalhados e prefere uma regra e um passo curto. O caso da internet favorece a segunda: o destino era claro, e a data não se cumpriu. O da televisão favorece a primeira: sem um fim escrito em decreto, talvez ninguém tivesse comprado os conversores. A aula fica com o destino como **regra** e a ponte como **detalhe**.

**Clareza sempre?** Abdallah e Langley viram a ambiguidade pôr um grupo em movimento antes de atrapalhá-lo [@abdallah2013]. Quem só ouve a segunda metade perde algo verdadeiro: um desenho cedo demais e claro demais pode criar inimigos de uma decisão que ainda ia mudar. O meio-termo desta aula, o borrão com moldura, é uma proposta e não foi testado.

**Quem deve ver primeiro?** Mostrar antes a quem perde protege o respeito e a qualidade do desenho. Também dá tempo para uma articulação contra. As duas coisas são verdade. O que se tem é um experimento em duas fábricas a favor de contar cedo [@schweiger1991] e muita opinião.

## O que ainda não sabemos
- **Quanto tempo vivem as ligações provisórias entre sistemas?** Para chaves dentro do código há medida [@ternava2026]. Para pontes entre sistemas de empresas, não encontramos nesta busca. Um caminho: seguir os registros de decisão de vinte organizações por três anos. A ameaça é que só as organizadas têm registro.
- **O que a banca lembra da folha no dia seguinte?** O destino, a seta tracejada ou a pessoa que falou? Um teste barato: pedir a cada avaliador que redesenhe de memória.
- **Desenhar as pessoas ajuda?** Pôr "cinco pessoas" dentro da caixa que some torna a conversa mais honesta ou mais defensiva? Não achamos estudo.

## O que faria esta aula mudar de conselho
Se um experimento com desenhos de arquitetura mostrasse que a animação faz achar mais canais esquecidos do que os quadros com lista, a aula recomendaria o filme. Se pontes com condição ("sai quando") durassem tanto quanto as com data solta, a condição seria só uma frase mais comprida. E, se mostrar a folha antes a quem perde atrasasse os projetos sem melhorar o desenho nem o destino das pessoas, o argumento que restaria seria o da decência. Ele bastaria para nós, e seria honesto dizer que é outro argumento.

## Leve isto
1. Hoje, ponte e destino na mesma folha, com as caixas sempre no mesmo lugar.
2. Conte o que existe só no meio. Cada uma dessas setas tem dono e "sai quando".
3. Primeiro o novo inteiro, depois sai o velho. E um dono por dado.
4. A lista de quem é atendido vem antes do desenho, e quem cuida do antigo fala primeiro.
5. Toda caixa que some tem gente dentro.
