# ideia
## O que precisa ser independente é a entrega
A definição mais citada cabe em uma linha: um estilo em que aplicações de interface, entregáveis de forma independente, são compostas em um todo maior [@jackson2019]. A palavra que carrega o peso é *entregáveis*. Dividir o código em pastas, ou em repositórios, não cria um micro-frontend.

::: definicao Micro-frontend, como esta aula usa o termo
Um pedaço da interface que cumpre três condições ao mesmo tempo:

1. **Dono.** Uma equipe responde por ele, do pedido até a operação.
2. **Entrega.** Essa equipe publica uma versão nova sem que as outras recompilem ou republiquem nada.
3. **Composição.** O pedaço encontra os outros na hora em que a página é montada, e não antes.
:::

A terceira condição exclui um arranjo muito comum: publicar cada pedaço como um pacote e deixar a casca juntar todos na compilação. O resultado é enxuto, porque a ferramenta elimina as cópias repetidas. Só que mudar uma vírgula em um pedaço obriga a recompilar e publicar o conjunto. Jackson desaconselha esse caminho com firmeza, porque ele devolve na publicação o acoplamento que se tirou do código [@jackson2019]. Silva, Rodrigues e Conte fazem a mesma ressalva ao tratar da montagem no servidor, que pode acontecer já na compilação: juntar pedaços como pacotes é o caminho mais simples e deixa de cumprir a entrega independente [@silva2025, p. 3].

Isso dá um teste de uma pergunta. **Se a equipe da biblioteca corrigir um erro hoje às 15h, quem mais precisa agir para a correção chegar à tela?** Se a resposta for "ninguém", a divisão existe. Se for "a gente abre um pedido para a casca", existe um pacote com outro nome.

## Os autores concordam na frase e discordam no tamanho do pedaço
| Fonte | O que chama de micro-frontend | O que isso muda |
|---|---|---|
| Jackson, 2019 | em geral, um pedaço por página, e uma aplicação contêiner em volta [@jackson2019] | uma equipe por tela; poucas conversas entre pedaços |
| Peltonen, Mezzalira e Taibi, 2021 | dois cortes possíveis: vários pedaços na mesma tela ou um por vez [@peltonen2021, p. 9-10] | a escolha do corte vem antes da ferramenta |
| Kojo e outros, 2025 | também vale quando a página inteira é de um pedaço só [@kojo2025, p. 11] | metade das pessoas da própria empresa não reconheceu o estilo |
| Männistö e outros, 2023 | componentes entregues junto com o serviço que os alimenta [@mannisto2023] | o motivo foi configurar por cliente, e não separar equipes |

A terceira linha merece atenção. Em um mercado brasileiro de artesanato pela internet, os oito profissionais ligados à interface responderam a um questionário depois da mudança. **Metade disse que aquilo não era micro-frontend** [@kojo2025, p. 11]. Os autores suspeitam das definições correntes, que falam em compor a tela com vários componentes, e ali cada página pertencia a um pedaço inteiro. Se nem quem construiu concorda com o nome, duas empresas que dizem "usamos micro-frontends" podem ter feito coisas opostas. Pergunte pelo corte.

## O corte por página conversa pouco; o corte por pedaço conversa sempre
```svg alt="Em cima, três páginas, cada uma com a casca e uma área. Embaixo, uma página só com a casca e as três áreas" legenda="A moldura roxa é a casca. Em cima, a pessoa baixa uma área por vez. Embaixo, baixa as três, e os estilos e as falhas de uma podem alcançar as outras."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">corte por página</text><rect x="16" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="24" y="66" width="100" height="58" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="74" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">casca</text><text x="74" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Matrícula</text><rect x="142" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="150" y="66" width="100" height="58" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">casca</text><text x="200" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Biblioteca</text><rect x="268" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="276" y="66" width="100" height="58" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="326" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">casca</text><text x="326" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bolsas</text><path d="M124 140C130 156 146 156 152 140" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M250 140C256 156 272 156 278 140" fill="none" stroke="#facc15" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M124 140C130 156 146 156 152 140"/></circle><text x="200" y="176" font-size="15" text-anchor="middle" fill="#facc15">trocar de equipe é trocar de página</text><text x="16" y="212" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">corte por pedaço</text><rect x="16" y="226" width="368" height="118" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="246" font-size="15" text-anchor="middle" fill="#c9d5e2">casca</text><rect x="26" y="256" width="170" height="78" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="111" y="300" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Matrícula</text><rect x="206" y="256" width="168" height="34" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="290" y="279" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Biblioteca</text><rect x="206" y="300" width="168" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="290" y="323" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bolsas</text><text x="200" y="368" font-size="15" text-anchor="middle" fill="#facc15">três equipes na mesma tela</text></svg>
```

No **corte vertical**, cada equipe é dona de telas inteiras. A pessoa troca de equipe quando troca de página. No **corte horizontal**, várias equipes dividem a mesma tela, e elas precisam coordenar o que aparece ali [@peltonen2021, p. 10].

A diferença aparece em quatro contas que voltam ao longo da aula.

| Conta | Corte por página | Corte por pedaço |
|---|---|---|
| cópias baixadas de uma vez | uma área por visita | todas as áreas da tela |
| conversa entre pedaços | pelo endereço da página | por eventos, no navegador |
| estilos que podem colidir | os da casca e os de um pedaço | os de todos |
| tela quebrada por um pedaço | aquela página | parte de uma página, se houver plano para isso |

A universidade da aula tem as três áreas na mesma página inicial, um corte por pedaço. Se cada área fosse uma página, boa parte do problema dos 710 KB sumiria da primeira visita. Guarde essa ideia: **antes de comprar uma ferramenta para dividir pacotes, veja se o corte por página resolve.**

## Quatro lugares onde a página pode ser montada
A casca da aula roda no navegador. Há outros lugares, e cada um muda quem paga e quem precisa combinar.

| Onde junta | Como | O que ganha | O que cobra |
|---|---|---|---|
| na compilação | pacotes unidos em um arquivo | nenhuma cópia repetida | todos publicam juntos |
| no servidor de origem | o servidor busca trechos de HTML e devolve a página pronta | a pessoa recebe conteúdo no primeiro pedido | o servidor espera os trechos e precisa aguentar a carga |
| na rede de distribuição | marcas no HTML são trocadas perto da pessoa | trechos ficam guardados perto de quem usa | cada fornecedor implementa a seu modo |
| no navegador | a casca carrega programas de cada equipe | troca de pedaço sem recarregar a página | bytes, colisões e falhas chegam ao aparelho |

Peltonen, Mezzalira e Taibi descrevem os três últimos e registram a reclamação da terceira linha: a linguagem das marcas não é implementada do mesmo jeito em todos os fornecedores [@peltonen2021, p. 11-13]. A primeira linha está na tabela porque muita gente a adota e depois se surpreende.

As quatro podem conviver. Uma página de notícias pode vir do servidor, e o carrinho, do navegador. O que não convém é escolher pelo que a ferramenta da moda faz melhor.

## A ideia é mais velha do que o nome
O nome apareceu em 2016, em um boletim de tecnologia de uma consultoria [@jackson2019]. A prática vem de antes, e conhecer os antecessores ajuda a separar o que é novidade do que é rótulo.

**2001.** Fornecedores de rede de distribuição e de servidores enviaram ao W3C a linguagem ESI, para montar páginas com pedaços guardados em lugares diferentes. O próprio documento avisa que é uma nota para discussão, sem endosso do W3C [@esi2001]. O motivo era aliviar o servidor de origem. Equipe não aparece na justificativa.

**2007.** Daniel e colegas compararam os modos de integrar aplicações na camada de apresentação. A observação de abertura continua atual: havia muita pesquisa sobre integrar dados e aplicações, e pouca sobre integrar telas [@daniel2007].

**2010.** O Facebook contou o BigPipe: a página é dividida em pedaços, chamados *pagelets*, que o servidor vai enviando à medida que ficam prontos. Sem isso, uma consulta lenta segurava todas as outras [@jiang2010]. De novo, a razão é velocidade.

**2015.** Uma varejista europeia de moda, a Zalando, quis sair de um sistema único e criou uma arquitetura de fragmentos com donos diferentes [@zalando2021]. Aqui a razão muda: autonomia de muitas equipes. O que aconteceu depois está em "Quebre de propósito".

A sequência mostra que **duas forças diferentes levam à mesma técnica**. Uma quer a página mais rápida. A outra quer a equipe mais livre. Elas às vezes puxam em sentidos opostos, e o caso da Edna no ônibus é esse conflito em miniatura.

## O que se compra é uma decisão que não precisa de reunião
Troque por um momento a pergunta técnica por outra: **quais decisões uma equipe passa a tomar sozinha?** A tela tem decisões de dois tipos, e o corte só liberta um deles.

| Decisão | De quem fica | Por quê |
|---|---|---|
| ordem dos campos do formulário de bolsas | da área | ninguém mais é afetado |
| dia de publicar o edital | da área | é o motivo da divisão |
| cor e nome do botão "Renovar" | do conjunto | a pessoa atravessa as três áreas |
| troca da versão da biblioteca visual | do conjunto, com prazo | o peso cai sobre a mesma página |
| onde a pessoa entra e sai do portal | da casca | um erro ali fecha tudo |

Conway escreveu que o desenho de um sistema fica limitado pela comunicação de quem o faz, e [aula:conway] mostra o que se sabe disso. Aqui cabe uma consequência. Se as três equipes já decidem quase tudo juntas, a divisão da tela não muda a conversa e acrescenta um contrato a ela. Se já trabalham separadas e se esbarram na publicação, a divisão formaliza o que existe. Para nomear o tipo de relação entre a casca e as áreas, use [aula:interacao].

## No aplicativo da loja, a segunda condição enfraquece
O estudo de campo citado adiante trata de um **aplicativo de celular** com mais de 40 pedaços [@silva2026]. Isso pede cuidado com o nome. Na web, publicar um pedaço é trocar um arquivo no servidor, e a pessoa o recebe na visita seguinte. Em um aplicativo instalado, o programa que está no aparelho saiu de uma compilação só. Se os pedaços foram unidos ali, cada equipe tem código e dono próprios, e a data de chegada ao público é uma só para todas.

Há arranjos no meio do caminho: telas da web abertas dentro do aplicativo, ou programas baixados depois da instalação, dentro do que as regras de cada loja permitem. Leia essas regras antes de desenhar. O ponto para a decisão é este: **em um aplicativo instalado, pergunte até onde vai a entrega independente.** Se ela para na compilação, os ganhos são os de módulos com dono, que são bons, e o argumento da fila de publicação deixa de valer. O teste das 15h responde de novo: a correção chega hoje a quem já instalou?

## Quatro vizinhos que não são a mesma coisa
- **Divisão de código.** A ferramenta corta um programa em arquivos que chegam quando são precisos. É um programa só, com uma entrega só. Resolve bytes e não resolve espera entre equipes.
- **Módulos em um repositório.** As fronteiras existem no código, com dono e regra conferida, como em [aula:modular]. A publicação é única. Muitas empresas param aqui, com razão.
- **Biblioteca de componentes.** Botões e campos iguais para todo mundo. Ela costuma acompanhar os micro-frontends e não divide nada sozinha.
- **BFF.** Um servidor feito para uma experiência, assunto de [aula:bff13]. Ele fica atrás da tela. Um pedaço de interface pode ter o seu, e pode não ter.

O irmão mais citado é o microsserviço. A analogia ajuda até certo ponto, e esse ponto é o aparelho da pessoa. Dois serviços podem morar em máquinas diferentes, com memória e processador próprios. Dois pedaços de tela dividem a mesma aba, o mesmo processador, a mesma folha de estilo e a mesma paciência. O preço de separar servidores está em [aula:micro].

# imagine
## A feira acerta no dono e esconde três coisas
A imagem acerta no essencial: a estrutura é comum, a barraca é de quem trabalha nela, e abrir não depende da vizinha. Acerta também no gerador repetido, que é o pacote baixado três vezes.

**Ela esconde quem carrega o peso.** Na feira, o gerador a mais fica na barraca, e o feirante paga o combustível. Na página, o gerador vai para a mochila de quem compra. A equipe que repete o pacote não sente nada. Esse deslocamento é o centro econômico da aula.

**Ela esconde que as paredes são finas.** Uma placa mal escrita não muda a letra da placa ao lado. Uma regra de estilo muda, e um programa com defeito pode travar a aba inteira. As barracas da tela dividem mais do que a lona.

**E ela sugere que toda feira precisa de barracas.** Uma família que vende queijo e pão monta uma mesa só. Se uma equipe cuida de tudo, a divisória só atrapalha a passagem.

# preveja
## A soma é visível; o que se erra é quem a enxerga
Quem errou a conta dos 710 KB costuma ter somado cada pacote uma vez. É um palpite razoável, porque dentro de um programa só a ferramenta faz isso sozinha. A repetição nasce no espaço **entre** os programas, onde nenhuma ferramenta de equipe olha.

Outros quatro palpites aparecem em reuniões. Todos têm alguma resposta em estudo, ainda que os estudos sejam pequenos.

**"Com pedaços menores, quem chega aprende mais rápido."** Em parte. No mercado de artesanato, contratação e chegada de gente nova ficou entre os aspectos mais prejudicados, ao lado dos testes. Aprender um pedaço ficou mais gradual, e entender o conjunto ficou mais difícil [@kojo2025, p. 10]. Em outro estudo brasileiro, os participantes concordaram em parte com a facilidade e apontaram a dificuldade de montar o ambiente [@antunes2024, p. 7].

**"Equipes independentes conversam menos."** Depende da mudança. No mesmo estudo, parte das pessoas disse que a independência pode **aumentar** a coordenação quando a mudança atravessa pedaços [@antunes2024, p. 8].

**"O pacote repetido já está guardado no navegador, de outro site."** Não mais. Desde a versão 86, o Chrome guarda os arquivos separados por site, para impedir que uma página descubra por onde a pessoa andou. Um arquivo baixado em um site é baixado de novo no seguinte [@chrome2020]. Entre os pedaços do **mesmo** site a reutilização continua possível, se o endereço do arquivo for idêntico. Três equipes que embrulham o mesmo pacote cada uma no próprio arquivo produzem três endereços.

**"Dividir vai deixar a página mais rápida."** Pode deixar, e pelo motivo errado. Se a comparação é com uma página que carregava tudo de uma vez, o ganho vem de carregar menos, coisa que uma interface única também sabe fazer. Os oito participantes do estudo da PUC-Rio não acharam que o estilo melhore, por si, a primeira carga. Eles lembraram as dependências repetidas [@antunes2024, p. 7]. A próxima seção faz essa conta.

# rodar
## O que Edna baixa depende de quantas áreas ela visita
Volte aos números da folha e suponha, agora, que cada área seja uma página. Edna abre a biblioteca, depois a matrícula, depois as bolsas. Três arranjos competem.

- **Pacote único**: a primeira página traz as três áreas e os dois pacotes comuns.
- **Pedaços soltos**: cada área traz tudo o que usa, com cópias próprias.
- **Pedaços com pacote comum**: cada área traz o que é seu, e o que é comum chega uma vez.

```svg alt="Barras do total baixado depois de cada área. Pacote único: 370 nas três. Pedaços soltos: 190, 470 e 710. Pedaços com pacote comum: 190, 330 e 370" legenda="Total acumulado em KB, com os tamanhos inventados da folha. Em cada trio, a ordem é a da legenda. Os pedaços soltos ganham do pacote único na primeira área e perdem da segunda em diante."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><path d="M44 210H388" stroke="#94a3b8" stroke-width="2"/><rect x="52" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="67" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="86" y="164.4" width="30" height="45.6" rx="3" fill="#fb8b8b" opacity=".85"/><text x="101" y="158.4" font-size="15" text-anchor="middle" fill="#fb8b8b">190</text><rect x="120" y="164.4" width="30" height="45.6" rx="3" fill="#34d399" opacity=".85"/><text x="135" y="158.4" font-size="15" text-anchor="middle" fill="#34d399">190</text><text x="101" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">biblioteca</text><rect x="166" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="181" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="200" y="97.2" width="30" height="112.8" rx="3" fill="#fb8b8b" opacity=".85"/><text x="215" y="91.2" font-size="15" text-anchor="middle" fill="#fb8b8b">470</text><rect x="234" y="130.8" width="30" height="79.2" rx="3" fill="#34d399" opacity=".85"/><text x="249" y="124.80000000000001" font-size="15" text-anchor="middle" fill="#34d399">330</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">+ matrícula</text><rect x="280" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="295" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="314" y="39.6" width="30" height="170.4" rx="3" fill="#fb8b8b" opacity=".85"/><text x="329" y="33.599999999999994" font-size="15" text-anchor="middle" fill="#fb8b8b">710</text><rect x="348" y="121.2" width="30" height="88.8" rx="3" fill="#34d399" opacity=".85"/><text x="363" y="115.2" font-size="15" text-anchor="middle" fill="#34d399">370</text><text x="329" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">+ bolsas</text><rect x="96" y="246" width="14" height="14" rx="3" fill="#94a3b8"/><text x="118" y="258" font-size="15" text-anchor="start" fill="#e6edf3">pacote único</text><rect x="96" y="268" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="118" y="280" font-size="15" text-anchor="start" fill="#e6edf3">pedaços soltos</text><rect x="96" y="290" width="14" height="14" rx="3" fill="#34d399"/><text x="118" y="302" font-size="15" text-anchor="start" fill="#e6edf3">pedaços, pacote comum</text></svg>
```

| Total baixado, em KB | biblioteca | + matrícula | + bolsas |
|---|---|---|---|
| pacote único | 370 | 370 | 370 |
| pedaços soltos | 190 | 470 | 710 |
| pedaços com pacote comum | 190 | 330 | 370 |

Quem abre uma área só e vai embora **ganha** com os pedaços soltos: 190 contra 370. Quem visita duas já perde. Jackson descreve esse efeito em palavras: compilar cada página à parte funciona como uma divisão de código, a primeira carga pode melhorar e as navegações seguintes podem piorar [@jackson2019].

A terceira linha é a que decide a discussão. Ela nunca é pior do que as outras duas nesta conta, e pode ser obtida **sem micro-frontend**, com uma interface única que divide o código por página. Então os bytes não servem de argumento a favor dos micro-frontends. No melhor caso, eles deixam de ser um argumento contra.

Um estudo de 2021 ilustra a confusão. Uma aplicação feita com micro-frontends recebeu nota 99 em uma ferramenta de medição, contra 86 da versão única. O próprio resumo atribui a melhora a carregar os pedaços sob demanda e avisa que falta tratar as bibliotecas comuns [@wanjala2021]. São duas aplicações simples, e o que variou não foi só o estilo.

## A cópia repetida tem dono, e ele não está na reunião
Economistas chamam de **externalidade** o custo que uma decisão joga sobre quem não participou dela. O pacote repetido é um caso limpo. A equipe economiza horas de combinação, e o público paga em espera e em dados.

Dá para pôr os dois lados na mesma folha. Os números de entrada são inventados: 60 mil visitas por mês, uma conexão que entrega 1,5 megabit por segundo e 24 horas mensais de trabalho para manter o acordo entre as três equipes.

```python rodar
kb_a_mais = 340
megabits_por_segundo = 1.5
visitas_por_mes = 60_000
horas_de_acordo = 24

espera = kb_a_mais * 8 / 1000 / megabits_por_segundo
horas_do_publico = espera * visitas_por_mes / 3600
gb = kb_a_mais * visitas_por_mes / 1e6

print(f"cada visita espera {espera:.1f} s a mais")
print(f"o publico espera {horas_do_publico:.0f} h por mes")
print(f"o publico baixa {gb:.1f} GB repetidos")
print(f"as equipes gastam {horas_de_acordo} h no acordo")
```

São 30 horas do público contra 24 das equipes. **Não some nem subtraia as duas.** Uma hora de salário e uma hora somada de esperas de 1,8 segundo são coisas diferentes, e nenhuma fórmula decide por você quanto uma vale em relação à outra. A conta serve para outra coisa: tornar visível o lado que ninguém representa. Quem decide passa a escrever "aceitamos 30 horas de espera do público para economizar 24 nossas", e essa frase pode ser contestada.

Mude os valores. Com 6 mil visitas, o público espera 3 horas, e talvez o acordo não valha a pena. Com 600 mil, são 302. A decisão muda de lado sem que nenhuma linha de código mude.

O remédio clássico para uma externalidade é fazer o custo voltar a quem decide. Na web, isso tem uma forma prática: um **limite de peso por página, conferido na esteira**, que reprova a entrega de quem o ultrapassa. Os 400 KB da universidade são esse preço. Sem ele, cada equipe age de modo sensato e a soma fica ruim.

## Quem escolhe a cópia é uma regra, e ela não procura o menor total
Para dividir um pacote entre programas compilados em dias diferentes, alguém precisa decidir a versão na hora da montagem. Uma técnica difundida, chamada federação de módulos, funciona assim: cada pedaço declara a versão que **traz** e a faixa de versões que **aceita**. Na página, cada um recebe a versão mais alta disponível que cabe na própria faixa [@webpackmf].

Parece que essa regra evita toda cópia inútil. Veja um caso em que ela não evita. A matrícula já trouxe a 20.1 e ainda aceita a 19. As outras duas só aceitam a 19.

```python rodar
trazem = {
    "matricula": (20, 1),
    "biblioteca": (19, 4),
    "bolsas": (19, 2),
}
aceita = {
    "matricula": ((19, 0), (21, 0)),
    "biblioteca": ((19, 0), (20, 0)),
    "bolsas": ((19, 0), (20, 0)),
}


def serve(versao, faixa):
    return faixa[0] <= versao < faixa[1]


def regra_da_ferramenta(trazem, aceita):
    disponiveis = set(trazem.values())
    return {area: max(v for v in disponiveis if serve(v, faixa)) for area, faixa in aceita.items()}


def menor_conjunto(trazem, aceita):
    disponiveis, faltam = set(trazem.values()), dict(aceita)
    escolhidas = []
    while faltam:
        tetos = regra_da_ferramenta(trazem, faltam)
        v = min(tetos.values())
        escolhidas.append(v)
        faltam = {a: f for a, f in faltam.items() if not serve(v, f)}
    return escolhidas


usa = regra_da_ferramenta(trazem, aceita)
for area, versao in usa.items():
    print(area, "usa", versao)
copias = set(usa.values())
print("a regra carrega", len(copias) * 140, "KB")
minimo = menor_conjunto(trazem, aceita)
print("o minimo seria", len(minimo) * 140, "KB:", minimo)
```

A matrícula pegou a versão mais nova porque podia. A biblioteca e as bolsas não podiam. Resultado: duas cópias, 280 KB, quando a 19.4 servia às três. A regra tem boa razão para ser assim, porque quem declara a versão mais nova provavelmente testou com ela. O preço são 140 KB por visita, e quem mantém a página pode evitá-lo: fixar a 19.4 até que todas aceitem a 20.

Repare na consequência prática. **Ampliar a faixa aceita não reduz o peso sozinho.** A matrícula foi flexível e, mesmo assim, saíram duas cópias. Alguém precisa olhar o conjunto.

## A repetição já foi medida, e quase ninguém sabia que a tinha
Lauinger e outros examinaram mais de 133 mil sites em busca de bibliotecas desatualizadas e tropeçaram na repetição. Na lista dos sites mais visitados, 4,2% dos que usavam a biblioteca jQuery carregavam a **mesma versão** duas ou mais vezes no mesmo documento. Outros 10,9% carregavam **versões diferentes** juntas [@lauinger2017, p. 11]. Em um site de governo, uma única página trazia treze cópias, doze delas injetadas por programas da própria casa [@lauinger2017, p. 11-12].

O estudo é de 2017 e trata de páginas em geral, sem perguntar quem usava micro-frontends. Três coisas dele servem aqui.

**A causa provável é a mesma.** Os autores dizem que só podem especular, e citam a junção, em um documento, de componentes feitos em separado [@lauinger2017, p. 12]. É a descrição de uma casca com pedaços.

**O defeito não avisa.** A repetição não quebra necessariamente nada, e por isso eles suspeitam que muita gente não saiba que a tem. Uma medida que só dispara quando algo quebra não a encontra.

**Duas versões podem disputar o mesmo lugar.** A jQuery se registra em uma variável da página inteira, e, sem cuidado especial, só a última cópia carregada fica acessível. Quando as cópias chegam em ordem incerta, pode ser difícil prever qual versão vence [@lauinger2017, p. 11]. É o título cinza outra vez, agora em um programa.

## Quanto da mudança precisa caber em uma área só
A divisão só devolve tempo quando a mudança mora **dentro** de um pedaço. Quando ela atravessa dois, sai mais cara do que antes, porque agora há duas entregas e um contrato no meio. Dá para achar o ponto de equilíbrio com cinco números.

Sejam $m$ as mudanças por mês, $q$ a parte delas que mexe em uma área só, $s$ as horas de espera que cada mudança dessas economiza, $k$ as horas a mais de cada mudança que atravessa, e $F$ o custo mensal de manter cada um dos $n$ pedaços. O saldo é

$$ qms - (1-q)mk - nF. $$

Ele fica positivo quando

$$ q > \frac{k + nF/m}{s + k}. $$

Com números inventados, $s = 6$ h, $k = 4$ h e $F = 10$ h:

| Pedaços | Mudanças por mês | Parte que precisa caber em uma área só |
|---|---|---|
| 3 | 20 | 55% |
| 6 | 20 | 70% |
| 3 | 8 | 77,5% |
| 6 | 8 | 115%: nunca compensa |

A última linha é a mais útil. Com muitos pedaços e poucas mudanças, **nem a divisão perfeita se paga**. E $q$ é um número que você já tem: leia as últimas vinte mudanças e conte quantas mexeram em uma área só. Se foram onze, o corte de três pedaços empata. Se foram oito, mude o corte antes de mudar a tecnologia.

O modelo é desta aula e deixa coisas de fora. Ele não conta os bytes, que caem sobre outra pessoa. E supõe que o corte não muda o jeito de trabalhar, quando uma fronteira nova costuma fazer as equipes proporem mudanças menores.

# linhas
## O menor número de cópias tem uma receita, e dá para provar
O programa anterior achou uma versão que servia às três equipes. A receita usada nele resolve qualquer caso desse tipo.

::: teorema Menor conjunto de versões
Cada pedaço aceita uma faixa contínua de versões, e há uma lista finita de versões disponíveis, com ao menos uma em cada faixa. Repita: para cada pedaço ainda sem versão, veja a mais alta disponível que ele aceita; entre essas, escolha **a menor**; entregue-a a todos que a aceitam. O número de versões escolhidas é o menor possível.
:::

::: demonstracao
Seja $t_i$ a versão mais alta disponível na faixa do pedaço $i$. Suponha que a receita escolheu $k$ versões, $v_1, \dots, v_k$, e chame de $p_j$ o pedaço que definiu a escolha $v_j$, isto é, $v_j = t_{p_j}$.

*As escolhas crescem.* Na rodada $j$, $v_j$ é o menor $t_i$ entre os que faltam. Quem sobra para depois tem $t_i \ge v_j$. Se fosse igual, o pedaço aceitaria $v_j$ e teria saído. Logo $v_1 < v_2 < \dots < v_k$.

*Dois desses pedaços nunca cabem na mesma versão.* Tome $j < m$. O pedaço $p_m$ sobrou depois da rodada $j$, então não aceita $v_j$. Ele aceita $v_m > v_j$, e sua faixa é contínua, portanto ela começa acima de $v_j$. Já $p_j$ não aceita nenhuma versão disponível acima de $v_j$, que é a mais alta para ele. Nenhuma versão disponível serve aos dois.

*Conclusão.* Os pedaços $p_1, \dots, p_k$ exigem $k$ versões diferentes, seja qual for o método. Ninguém consegue com menos, e a receita conseguiu com $k$. $\blacksquare$
:::

É um argumento conhecido em problemas de faixas: em vez de examinar todas as soluções, exibem-se $k$ testemunhas que não podem dividir nada. A aplicação a versões de pacote e a demonstração são desta aula.

::: teorema Quando a regra da ferramenta já é a melhor
Suponha que cada pedaço aceite da versão que trouxe até o fim da mesma versão principal, por exemplo de 19.2 até antes da 20. Então a regra "a mais alta que cabe" carrega exatamente uma cópia por versão principal presente, e nenhum método carrega menos.
:::

::: demonstracao
Olhe os pedaços da versão principal $m$. A mais alta disponível nesse grupo, $M$, foi trazida por um deles. Todos os outros trouxeram algo menor ou igual a $M$ e aceitam até o fim de $m$, portanto aceitam $M$. Todos a recebem: uma cópia. Pedaços de versões principais diferentes têm faixas que não se tocam, então cada grupo precisa da sua. $\blacksquare$
:::

O segundo resultado explica por que o desafio da parte curta manda contar versões, e não equipes. Ele também mostra de onde vem o desperdício do exemplo anterior: só aparece quando alguém aceita **duas** versões principais. Essa é justamente a situação de quem está no meio de uma migração.

**Onde a prova para.** Ela confia que a faixa declarada é verdadeira. O versionamento semântico promete que só a versão principal traz mudança incompatível [@semver]. A promessa é feita por pessoas. Decan e Mens foram medir o cumprimento em quatro ecossistemas de pacotes e encontraram diferenças entre eles e ao longo do tempo [@decan2021]. Uma cópia única que quebra um dos pedaços sai mais cara do que duas. E, para bibliotecas que guardam estado global, duas cópias na mesma tela podem nem funcionar: por isso existe a opção de exigir uma só, que avisa quando a versão escolhida não serve a alguém [@webpackmf].

## A última regra vence porque a norma manda
O título cinza da parte curta não foi capricho do navegador. A cascata de estilos compara as regras que atingem o mesmo elemento em uma sequência fixa de critérios. Quando origem, contexto, camada e especificidade empatam, vale a **última na ordem do documento**, e folhas ligadas separadamente contam como se tivessem sido coladas na ordem em que foram ligadas [@cascade5].

Leia isso com os olhos de quem monta a página. A ordem em que as folhas entram passou a depender de qual pedaço respondeu primeiro, ou de onde a casca o encaixou. Então a cor do título depende de algo que **nenhuma equipe controla**. O defeito pode aparecer só em rede lenta e sumir na máquina de quem investiga.

Três defesas, da mais barata à mais forte:

| Defesa | O que garante | O que não garante |
|---|---|---|
| prefixo da área no nome, escrito ou gerado | duas equipes nunca usam o mesmo nome | que uma regra para todos os títulos não vaze |
| camadas de estilo com ordem combinada | quem ganha, sem depender da ordem de chegada | nada, se alguém esquecer de usar a camada |
| Shadow DOM | seletores de fora não alcançam o que está dentro, e vice-versa | que as três áreas fiquem parecidas |

A última linha tem uma armadilha. A parede que barra a regra do vizinho também barra a folha comum, a que deixava os botões iguais. O que atravessa é o que se **herda**, como a fonte e a cor do texto. Por isso os valores combinados, como cores e espaços, costumam viajar em propriedades personalizadas do CSS, que também são herdadas. Isolar sem combinar esses valores troca o título de cor errada por três títulos diferentes.

## Um nome de elemento, um dono por documento
Há uma colisão mais dura do que a de estilo. O navegador deixa criar elementos próprios, como `uni-botao`. Cada nome vai para um registro, e a norma manda lançar o erro `NotSupportedError` se alguém tentar registrar um nome que já está lá [@htmlce].

Junte isso com o que você acabou de ver. A matrícula usa a versão 20 da biblioteca visual, e as outras, a 19. As duas versões registram `uni-botao`. A primeira a chegar registra. A segunda recebe um erro, e o pedaço dela pode parar ali. **As duas cópias não só pesam: elas brigam por um nome.**

O padrão atual já prevê uma saída, um registro com alcance limitado, criado para que várias bibliotecas convivam sem combinar nada [@htmlce]. Confira o suporte nos navegadores do seu público antes de contar com ela. Até lá, a solução comum é menos elegante: pôr a versão principal no nome do elemento.

## Dez pedaços, duas versões de cada, seis montagens
"Teste a página montada" é um bom conselho com um problema de tamanho. Durante uma troca, cada pedaço pode estar na versão nova ou na velha. Com dez pedaços, são $2^{10} = 1.024$ páginas possíveis. Ninguém testa isso a cada entrega.

O NIST reúne observações de que a maior parte das falhas vem de um fator só ou da combinação de **dois**, e cada vez menos falhas dependem de três ou mais [@kuhn2010, p. 5]. Se a meta for ver todas as combinações de cada **par** de pedaços, seis montagens bastam para dez pedaços.

```python rodar
from itertools import combinations

pedacos = [set(trio) for trio in combinations([2, 3, 4, 5, 6], 3)]
montagens = [["N" if m in trio else "V" for trio in pedacos] for m in range(1, 7)]
for m, linha in enumerate(montagens, 1):
    print(m, " ".join(linha))


def pares_vistos(a, b):
    return {(linha[a], linha[b]) for linha in montagens}


completos = sum(len(pares_vistos(a, b)) == 4 for a, b in combinations(range(10), 2))
print("pares de pedacos:", completos, "de 45 completos")
print("todas as combinacoes:", 2 ** len(pedacos))
```

```svg alt="Quadro de seis montagens por dez pedaços. A primeira tem todos na versão velha; em cada uma das outras, seis pedaços estão na nova" legenda="Cada linha é uma página a testar. Escolha duas colunas quaisquer e desça os olhos: as quatro combinações de novo e velho aparecem."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="218" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">pedaços</text><text x="92" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="122" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="152" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="182" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="212" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="242" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="272" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="302" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="332" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="362" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="62" y="73" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><rect x="79" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="109" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="139" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="169" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="199" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="229" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="259" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="289" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="319" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="349" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><text x="62" y="103" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><rect x="79" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="289" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="319" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="349" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><text x="62" y="133" font-size="15" text-anchor="end" fill="#a9b7c6">3</text><rect x="79" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="199" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="229" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="259" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><text x="62" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><rect x="79" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="139" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="169" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="259" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="349" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="62" y="193" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><rect x="79" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="109" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="169" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="229" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="319" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="62" y="223" font-size="15" text-anchor="end" fill="#a9b7c6">6</text><rect x="79" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="109" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="139" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="199" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">V</text><rect x="289" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="26" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 26 142)">montagens</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">N: versão nova.  V: versão velha.</text></svg>
```

::: demonstracao Por que funciona
A montagem 1 tem todos na versão velha. Cada pedaço recebe um trio diferente entre as montagens 2 a 6 e está novo nessas três. Existem $\binom{5}{3} = 10$ trios.

Pegue dois pedaços, com trios $A \ne B$. *Velho e velho* aparece na montagem 1. *Novo e novo*: dois trios tirados de cinco números têm pelo menos um em comum, porque $3 + 3 > 5$. *Novo e velho*: como os trios têm o mesmo tamanho e são diferentes, há um número em $A$ que não está em $B$. *Velho e novo*, pela mesma razão, trocando os papéis. As quatro combinações aparecem. $\blacksquare$
:::

O próprio NIST põe o limite: testar pares pode deixar passar de 10% a 40% dos defeitos, ou mais, e é insuficiente para sistemas críticos [@kuhn2010]. E a técnica escolhe **quais** páginas montar. Decidir se a página montada está certa continua sendo trabalho de quem escreve o teste.

## O acordo com a casca cabe em uma página
A casca é o único programa que todos têm de respeitar. Por isso o que ela promete precisa ser pequeno e escrito. Um modelo, preenchido para a universidade:

| Assunto | O que ficou combinado |
|---|---|
| Entrada | cada área publica um arquivo de endereço fixo, que aponta para a versão atual |
| O que a casca entrega | idioma, identificação da pessoa e o lugar onde desenhar |
| O que a área avisa | "terminei", "falhei" e "quero ir para outra área", por eventos com nome registrado |
| Prazo | cinco segundos; depois disso a casca mostra o aviso da área |
| Aviso | texto e telefone escritos pela dona da área, guardados na casca |
| Peso | 400 KB por página, conferidos na esteira de cada área |
| Pacotes comuns | uma versão principal, com duas semanas para acompanhar a troca |
| Mudança neste acordo | as três equipes aprovam; a versão antiga vale por mais 60 dias |

Duas linhas costumam faltar. O **aviso guardado na casca** é uma delas: se o texto do aviso mora dentro do pedaço que falhou, ele falha junto. A outra é a última. Mudar o acordo é a única entrega que volta a ser de todos, e ela precisa de um caminho mais lento do que as outras.

Quanto menos os pedaços conversarem, menor fica a tabela. Jackson recomenda que troquem o mínimo possível, porque a conversa traz de volta o acoplamento que se queria evitar [@jackson2019]. Silva, Rodrigues e Conte sugerem eventos com definições reunidas em um lugar só, para que ninguém dependa diretamente do vizinho [@silva2025, p. 7]. As duas posições se completam, com uma ressalva desta aula: **evento sem dono é dependência que ninguém vê.** Se a biblioteca escuta "matrícula concluída" e a matrícula muda o conteúdo do aviso, nada quebra na compilação.

## No servidor, o pedaço mais lento dita a página
Montar no servidor alivia o celular e cria outra dependência. Se a página só sai quando todos os trechos chegam, ela tem a pontualidade do conjunto. Suponha que cada trecho responda dentro do prazo em 99% das vezes, sem ligação entre eles. A página inteira cumpre o prazo em $0{,}99^n$ das vezes: 97% com três trechos, 90,4% com dez, 81,8% com vinte. É a mesma conta da cadeia de serviços de [aula:micro], vista da tela. Por que o pior caso domina quando se espera por muitos é assunto de [aula:cauda].

Há dois remédios antigos. O primeiro é **não esperar por todos**: enviar o esqueleto e completar à medida que os trechos ficam prontos, como o BigPipe [@jiang2010]. O segundo é **seguir sem o que faltou**. A linguagem ESI já previa, em 2001, um endereço alternativo para o trecho e a opção de continuar sem ele em caso de erro [@esi2001].

Os dois pedem uma decisão que não é técnica. Para cada trecho, alguém precisa responder: a página faz sentido sem ele? A lista de livros reservados pode faltar por um instante. O valor da bolsa, não. Mostrar a área de bolsas vazia, sem aviso, é pior do que atrasar, porque a pessoa conclui que não tem bolsa.

## A tela também guarda estado, e dois donos discordam
Edna troca o telefone na área de matrícula. A área de bolsas, aberta na mesma página, continua mostrando o antigo. Nenhum programa falhou. Cada pedaço guardou a própria cópia do mesmo dado, e só um soube da mudança.

Um dos participantes do estudo do Amazonas propôs esse caso como problema a acrescentar à lista: cada pedaço cuidando do estado por conta própria [@silva2025, p. 7]. Há três saídas, da mais solta à mais presa.

1. **Não repetir.** Cada dado aparece na área que o possui, e as outras mostram um caminho até ela. É a melhor quando o desenho permite.
2. **Avisar que mudou, sem dizer o valor.** O evento leva o identificador. Quem se interessa busca o dado de novo no servidor. O aviso atrasado ou repetido não estraga nada.
3. **Guardar em um lugar comum da página.** Funciona e amarra todos ao formato do que está guardado. Um campo renomeado passa a ser uma mudança de três equipes.

A Zalando escolheu um parente da segunda saída: as peças da plataforma nova não dividem estado entre si no navegador, e cada uma acompanha os dados pelo esquema comum [@zalando2021b]. A pergunta de quem manda no dado é a mesma de [aula:bancoserv], só que agora dentro de uma aba.

## Separar a primeira página: um roteiro com porta de saída
A decisão não precisa ser entre tudo e nada. Uma página separada ensina o que a apresentação não consegue ensinar, desde que a saída esteja combinada antes. Para a universidade, em oito semanas:

| Quando | O que se faz | Sinal para seguir |
|---|---|---|
| semana 1 | medir as últimas vinte mudanças, os dias de espera e o peso da página em um celular popular | a espera existe e está concentrada |
| semanas 2 e 3 | escrever o acordo da casca e nomear quem cuida dela | as três equipes assinam, inclusive a parte do prazo |
| semanas 4 e 5 | separar bolsas como página própria, com o conteúdo de hoje, sem função nova | a página nova pesa o mesmo ou menos |
| semana 6 | derrubar a página de propósito, em ambiente de teste | o aviso aparece, com telefone que alguém atende |
| semanas 7 e 8 | deixar a equipe de bolsas publicar sozinha | ao menos três entregas sem pedir nada a ninguém |

**Sem função nova** é a linha que mais gente corta, e é ela que torna a medida honesta. Se a separação chega junto com um formulário melhor, ninguém saberá de onde veio o elogio.

A porta de saída também se escreve no começo: por três meses, a página antiga continua pronta para voltar, e quem dirige o portal sabe o número que a traria de volta. Por exemplo, se menos da metade das entregas de bolsas sair sem depender de outra equipe, o corte estava errado. Escolher qual página separar é a mesma escolha de [aula:primeirajornada].

## A troca termina quando a última equipe termina
A parte curta aceita 510 KB por algumas semanas. Quantas? O peso extra dura até a **última** equipe trocar, e a última demora mais do que a média.

Suponha que cada equipe leve em média 3 semanas, com tempos independentes e muito variáveis, no modelo exponencial. A espera média pela última é

$$ E[\max] = \mu \left(1 + \frac{1}{2} + \dots + \frac{1}{n}\right). $$

A razão é curta. Com $n$ equipes em andamento, a primeira termina em média depois de $\mu/n$. Restam $n-1$, e a próxima leva $\mu/(n-1)$, até a última, que leva $\mu$.

```python rodar
def espera_media(equipes, semanas):
    return semanas * sum(1 / i for i in range(1, equipes + 1))


for equipes in (1, 3, 10, 40):
    print(equipes, "equipe(s):", round(espera_media(equipes, 3), 1))
```

Com três equipes, 5,5 semanas; com dez, quase nove; com quarenta, perto de treze. O modelo é otimista em um ponto: supõe que toda equipe um dia troca. Na vida real, há a equipe que foi desfeita e deixou o pedaço no ar, e aí a espera não tem fim. Em um aplicativo com mais de 40 pedaços e 10 milhões de pessoas usuárias, a lentidão para atualizar dependências comuns apareceu entre as frustrações relatadas [@silva2026]. O prazo do acordo existe para trocar a média por um teto.

# quebre
## Deu certo, e não era necessário
O estudo mais útil para quem está decidindo é também o mais desconfortável. Kojo e outros, da Universidade de São Paulo, acompanharam um mercado de artesanato com mais de 7 milhões de produtos. A tela morava dentro de um sistema antigo em Java, ao lado de um segundo programa de interface feito com bibliotecas abandonadas [@kojo2025, p. 5-6].

A empresa criou uma porta de entrada para os pedidos, um conjunto visual comum e micro-frontends por página. Funcionou. As vantagens citadas pelos participantes superaram as desvantagens. E a conclusão dos autores foi esta: a adoção teve êxito e **não era estritamente necessária**. Uma interface única, separada do sistema antigo e com tecnologia atual, poderia ter chegado a resultados comparáveis [@kojo2025, p. 12, 14].

Dois detalhes sustentam essa leitura. Só uma das oito pessoas mencionou escala, o benefício que mais aparece na propaganda do estilo. E os autores avisam que parte das queixas podia vir da **tecnologia usada**, e não da arquitetura [@kojo2025, p. 10, 12]. O que tornou o caminho conveniente foi a empresa já ter microsserviços, com infraestrutura e hábito prontos.

É um caso, com oito respostas, sem comparação com outra empresa. Ainda assim, a pergunta que ele deixa vale para qualquer proposta: **quanto do ganho viria de trocar a tecnologia e manter uma interface só?** Se ninguém calculou, a proposta está comparando o velho com o novo, e não dois jeitos de fazer o novo.

## Voltar à versão de ontem só resolve se o dado deixar
A parte curta oferece voltar bolsas em dez minutos e avisa sobre os dados. Vale abrir esse aviso, porque ele é o ponto em que a independência da tela costuma acabar.

O formulário novo gravou um campo a mais: a renda da família dividida por pessoa. A versão de ontem não conhece o campo. Três coisas podem acontecer. Ela o ignora, e tudo segue. Ela o apaga ao salvar de novo, e quem já preencheu perde a informação sem saber. Ou ela recusa o registro, e a tela quebra para essas pessoas e para mais ninguém.

**A entrega do pedaço é independente só enquanto o contrato com o servidor aceita as duas versões.** Isso pede uma ordem: primeiro o servidor aprende a aceitar o campo e a preservá-lo quando não vier; depois a tela passa a enviá-lo; por último, quando nenhuma versão antiga estiver no ar, o campo vira obrigatório. É a mudança em etapas de [aula:paralela].

E lembre quem fica com a versão antiga aberta. Uma pessoa que carregou a página às 8h ainda está usando o programa das 8h ao meio-dia, com as três áreas daquele momento. Por algum tempo, **todas** as combinações de versões estão no ar, inclusive as que você já desfez. Um registro da versão de cada pedaço em cada erro relatado poupa horas de investigação.

## Oito pessoas gostaram e hesitaram
Antunes e colegas, da PUC-Rio, migraram uma aplicação usada por geofísicos em uma grande empresa de energia, sem tocar na versão em uso. Depois levaram oito pessoas das duas equipes a um exercício e a uma longa conversa em grupo, com 21 afirmações para concordar ou discordar [@antunes2024, p. 5-6].

O exercício era acrescentar um campo a um formulário, com ajuda permitida. Duas das oito não terminaram por problemas ao preparar o ambiente [@antunes2024, p. 8]. Ninguém deveria tirar uma porcentagem disso. Mas guarde o motivo: a dificuldade foi **montar o conjunto**, e não escrever o campo.

No questionário final, as pessoas acharam a arquitetura útil e razoavelmente usável, e a intenção de adotá-la ficou neutra, com leve tendência negativa. Os autores oferecem uma explicação: as equipes já trabalhavam em aplicações e repositórios separados, então o problema que o estilo resolve quase não existia ali [@antunes2024, p. 8]. Parece contradição, e é coerência. Uma ferramenta pode ser boa e desnecessária na mesma sala.

## A empresa que voltou a juntar a entrega
A Zalando publicou o próprio percurso. Em 2015, a arquitetura de fragmentos permitiu que muitas equipes trabalhassem na loja sem esperar umas às outras. Alguns anos depois, a lista de problemas era outra [@zalando2021]:

- tecnologias, empacotamento e publicação diferentes em cada fragmento, com experiência desigual para quem compra;
- barreira alta para contribuir, porque cada novidade exigia construir e operar um fragmento, com servidor e tela;
- medição de uso e testes de comparação refeitos por equipe.

Em 2018, a empresa começou uma plataforma que unificou a tecnologia e **centralizou a publicação e a operação**. As equipes continuaram organizadas por função do produto e passaram a escrever peças em um repositório único. Em março de 2021, cerca de 90% do tráfego já passava por ela. Um detalhe raro nesse tipo de texto: os autores admitem que as linhas de posse ficaram borradas, com várias equipes contribuindo para a mesma peça [@zalando2021].

A empresa manteve "micro frontends" no título do artigo. Pelas três condições desta aula, as peças novas falham na segunda, porque a publicação é uma só. O nome sobreviveu à propriedade que o definia.

::: debate O que esse caso prova?
**A favor da volta.** A dor da varejista era exatamente a que a teoria prevê: a independência multiplicou custo fixo e desigualdade na tela. Quando o conjunto visual e a medição passaram a ser comuns, a divisão de entrega perdeu parte do valor.

**Contra a generalização.** Quem conta é a equipe que construiu a plataforma nova, em um blog que também recruta. Não há medida de antes e depois. E uma empresa com gente para manter uma plataforma própria não é a sua.

**O que sobra.** A ordem dos fatos. Primeiro a empresa precisou de equipes soltas para sair do sistema único. Depois precisou de coerência. Um estilo pode ser certo por cinco anos e deixar de ser, sem que ninguém tenha errado. Quando voltar vale a pena é assunto de [aula:monolito].
:::

## Doze problemas com nome, e o mais frequente é o cruzamento
Silva, Rodrigues e Conte, da Universidade Federal do Amazonas, reuniram doze problemas típicos e pediram a 20 profissionais que dissessem se já os tinham visto e quanto mal fazem, de 1 a 10 [@silva2025, p. 4-5].

| Problema | Já viram | Dano (mediana) | Na universidade da aula |
|---|---|---|---|
| tela que junta pedaços de muitos donos | 95% | 8 | a página inicial, com as três áreas |
| sem esteira automática | 90% | 10 | cada área publicaria à mão, com três jeitos |
| pedaço grande demais | 90% | 7 | matrícula, biblioteca e bolsas voltam a um só |
| dependência em círculo | 85% | 8 | matrícula espera bolsas, que espera matrícula |
| sem controle de versão dos pedaços | 70% | 9 | a casca não sabe para onde voltar |
| uma equipe dona de tudo | 55% | 8 | três pedaços, as mesmas quatro pessoas |
| pedaços pequenos demais | 35% | 7 | um para o botão de renovar |

Leia a primeira linha com cuidado. Vários participantes discordaram da solução proposta, evitar telas que agregam, porque **juntar pedaços é o propósito do estilo** [@silva2025, p. 7]. A versão final do catálogo mudou o conselho: a tela agrega, e cada pedaço trata a própria falha.

E leia a última coluna de dano sem exagero. Foram 20 pessoas, convidadas em parte diretamente, e os testes estatísticos separaram poucos pares de problemas uns dos outros [@silva2025, p. 5]. A ordem entre um 7 e um 8 não quer dizer nada. O 10 para a falta de esteira é o sinal mais firme, e combina com a conta desta aula: sem automação, cada pedaço a mais é trabalho manual a mais.

O mesmo grupo foi depois a campo, em uma empresa cujo aplicativo junta mais de 40 pedaços. Entre os cinco fatores ligados aos problemas estavam fronteiras mal definidas e **trocas feitas de propósito** [@silva2026]. O segundo fator é um bom lembrete. Parte do que parece erro foi escolha, e a pergunta certa é se ela ainda vale.

## O benefício que a pesquisa anuncia nem sempre é o que as pessoas marcam
Uma dissertação da Universidade de Brasília acompanhou um projeto-piloto em uma grande empresa brasileira de dados de crédito e ouviu oito profissionais. A discussão destaca o desenvolvimento em paralelo entre os impactos positivos. No questionário, **uma pessoa em oito** marcou esse item. Cinco marcaram a manutenção do código [@amorim2025, p. 106-107]. Entre os desafios, cinco citaram integrar tecnologias diferentes, e três, desempenho no aparelho de quem usa [@amorim2025, p. 105-106].

Não é um caso de má-fé. O autor descreve três equipes trabalhando em partes diferentes, e as pessoas responderam sobre o que sentiram. As duas coisas podem ser verdade. O episódio ensina a ler estudos deste assunto: compare o texto da conclusão com a tabela de respostas.

O mesmo cuidado vale para a revisão que todos citam. Ela partiu de 173 fontes, e **43** traziam motivos, benefícios ou problemas [@peltonen2021, p. 1]. Dessas, só 3 eram artigos revisados por pares. As outras 40 eram textos de blog, vídeos, livros e podcasts [@peltonen2021, p. 25]. A maioria dos números que circulam conta quantas fontes *mencionam* algo. Que 22 citem a liberdade de tecnologia e 2 citem ganho de desempenho [@peltonen2021, p. 32] mostra do que se fala. O quanto se ganha, nenhuma tabela dali mede. Um dos autores trabalhava em uma das empresas citadas como adotantes, dado que o próprio artigo informa na primeira página.

## Tecnologia livre em cada pedaço é o benefício mais citado e o mais caro
A liberdade de cada equipe escolher a própria tecnologia lidera a lista da revisão. Quem a usa por inteiro paga o maior peso, porque pacotes diferentes não se dividem.

Uma dissertação da Universidade Federal de Santa Maria mostrou que é possível: integrou peças em Angular, React e Vue na plataforma de defesa sanitária animal do Rio Grande do Sul. O resultado é de **viabilidade**. O tamanho dos arquivos gerados ficou para trabalhos futuros [@perlin2024, p. 42]. Que funcione não responde quanto custa.

Há um uso em que misturar faz sentido claro: a **passagem**. Uma tela antiga convive com a nova enquanto a troca acontece, página por página, como em [aula:strangler]. A mistura tem data para acabar. Como estado permanente, ela divide a contratação, os testes e a biblioteca visual por três.

Um motivo parecido, e menos falado, aparece na pecuária. A plataforma +Precoce, da Embrapa e da Universidade Federal de Mato Grosso do Sul, tinha módulos prontos que nunca chegavam ao sistema, por conflito de versões e pelo trabalho de reavaliar o código. A federação de módulos foi usada para levá-los até quem produz [@schio2023]. Ali o pedaço independente resolveu uma fila de coisas prontas, e não uma briga entre equipes.

## Time pequeno: três respostas que não combinam
::: debate Uma equipe de quatro pessoas deve usar?
**Não.** Pavlenko e colegas, resumidos na revisão, contam que a equipe pequena gastou mais tempo com arquitetura e ferramentas do que com funções, e consideram o estilo inadequado para times pequenos ou com pouca experiência [@peltonen2021, p. 18].

**Sim, por outro motivo.** Männistö e colegas relatam que uma organização pequena pode se beneficiar. A razão deles era configurar a tela para cada cliente e baratear isso, e **não** a independência entre equipes. Usaram os recursos do próprio navegador, sem uma biblioteca de interface por cima [@mannisto2023].

**Já usam.** Em um levantamento com 200 profissionais, 39% das pessoas de empresas nascentes disseram ter implantado o estilo, e 53,84% de quem adotou apontou a complexidade como barreira importante [@sutharsica2025]. Quem responde a uma pesquisa sobre o tema tende a se interessar por ele, então a proporção real deve ser menor.

**A leitura desta aula.** As respostas mudam porque o problema muda. Sem espera entre equipes, a razão principal desaparece. Se sobrar outra razão, como montar telas diferentes por cliente, compare o estilo com a solução mais barata para **essa** razão, que muitas vezes é configuração.
:::

## Igual em tudo é uma meta ruim; igual no que importa é norma
A diferença de aparência é o segundo problema mais citado na revisão, em 10 das 43 fontes [@peltonen2021, p. 37]. A reação comum é exigir tudo idêntico. Grudin, em 1989, já argumentava contra: a consistência é um guia pouco confiável, e quem projeta faria melhor em olhar para o ambiente de trabalho das pessoas [@grudin1989].

Uma tela de matrícula, usada duas vezes por ano por quem tem pressa, e uma de catálogo, usada toda semana, podem ter desenhos diferentes por bons motivos. Mas há um piso. As diretrizes de acessibilidade do W3C pedem, no nível AA, que a navegação repetida apareça na mesma ordem relativa e que componentes com a mesma função sejam **identificados** do mesmo jeito em um conjunto de páginas [@wcag22]. Para quem usa leitor de tela, "Renovar" em uma área e um ícone sem nome em outra são duas coisas diferentes.

Isso dá um critério de corte. A equipe decide a disposição da própria área. São do conjunto: nome das ações, ordem da navegação, foco do teclado, contraste e mensagens de erro.

No Brasil, isso tem força de lei. O artigo 63 da Lei Brasileira de Inclusão torna obrigatória a acessibilidade nos sites de empresas com sede ou representação no país e de órgãos de governo, conforme as melhores práticas internacionais [@lbi2015]. O que ela exige do seu caso, uma advogada deve dizer.

Há também uma falha que só existe na página montada. A conformidade vale para a página inteira e não pode ser obtida deixando uma parte de fora [@wcag22]. Três pedaços aprovados sozinhos podem formar uma página com três títulos principais, identificadores repetidos e uma ordem de teclado que pula a área do meio. A revisão encontrou a acessibilidade citada como problema em **uma** das 43 fontes [@peltonen2021, p. 37]. O silêncio provavelmente fala mais de quem escreve do que da ausência do problema; essa suposição é da aula.

E quem mantém a biblioteca comum? Lamine e Cheng entrevistaram nove líderes de projetos conhecidos desse tipo. Eles descrevem a tensão entre permitir ajustes e manter o padrão, e defendem fazer a biblioteca crescer **de baixo para cima**, a partir de peças que já deram certo nos produtos [@lamine2022, p. 3]. Jackson diz o mesmo pela prática: criar cedo demais uma coleção comum é um dos erros mais frequentes, e a coleção precisa de alguém que a guarde, mesmo aceitando contribuições de todos [@jackson2019].

## O pedaço do vizinho está dentro da sua casa
Um programa carregado na página tem acesso a tudo o que há nela: ao que a pessoa digita, ao que os outros pedaços mostram e, se estiver guardada ali, à identificação de quem entrou. Nikiforakis e colegas estudaram esse poder em mais de três milhões de páginas e mostraram que sites importantes confiavam em fornecedores de programas que um atacante determinado conseguiria comprometer [@nikiforakis2012].

Entre equipes da mesma empresa, a confiança é maior, e a consequência é a mesma. **A segurança da página inteira é a do pedaço com a esteira mais fraca.** Se a equipe de bolsas publica sem revisão, ela consegue ler o formulário de matrícula, por acidente ou por invasão.

Há como levantar uma parede de verdade: o quadro embutido, `iframe`, servido de outra origem. Ele isola estilo, memória e acesso. Jackson nota que por isso mesmo dificulta a navegação, os endereços diretos e o ajuste ao tamanho da tela [@jackson2019]. Reserve-o para o que pede a parede, como um pagamento ou o pedaço de um fornecedor. Para o resto, trate a permissão de publicar em qualquer pedaço como permissão de publicar em todos.

## A casca e a biblioteca comum são de todos, e isso é um risco
Lorena perguntou o que aconteceria se a casca caísse, e o silêncio respondeu. O silêncio tem uma lógica. Cada equipe ganha com uma casca boa e perde tempo quando a melhora. Se ninguém cobra, cada uma espera que outra faça, e a peça mais crítica fica sendo a menos cuidada. Jackson descreve a versão disso para a biblioteca visual: dizer que é de todos costuma significar que não é de ninguém [@jackson2019].

Três arranjos resolvem, e cada um tem o seu preço.

- **Guarda rotativa.** Cada equipe cuida da casca por um mês. Sai barato e espalha conhecimento. Mudanças longas ficam pela metade na troca do turno.
- **Uma equipe de plataforma.** Dá continuidade. Exige escala que justifique gente dedicada e pode virar uma fila nova, justamente o que a divisão queria evitar. Quando essa equipe se paga é assunto de [aula:plataformatime].
- **Uma dona entre as três, com horas reservadas.** Funciona bem em casos pequenos. As horas precisam aparecer no plano, ou a casca perde para o edital toda semana.

O caso da Zalando pode ser lido por aqui. Ela escolheu a segunda opção até o fim, e a plataforma cresceu tanto que absorveu a publicação. **Quanto mais a casca faz, menos independentes são os pedaços.** Por isso o tamanho da casca é uma medida a acompanhar, tanto quanto o peso da página.

## Quando a página fica lenta, o alarme toca para quem?
Às 9h de uma segunda-feira, a página inicial da universidade passa a levar oito segundos. Matrícula olha o próprio painel: tudo verde. Biblioteca, também. Bolsas, também. Cada pedaço carrega depressa na medição da sua equipe, feita com o pedaço sozinho na tela.

A lentidão mora na soma: três programas disputam um processador de celular. A revisão encontrou o acompanhamento em uso citado como problema por uma única fonte [@peltonen2021, p. 37], e os participantes do estudo da PUC-Rio acharam mais trabalhosa a investigação de erros, sobretudo nas interações entre pedaços [@antunes2024, p. 8].

Três combinações tiram o problema do limbo. A **página inteira** tem medida e dono próprios, e esse dono é quem cuida da casca. Cada registro de erro leva o nome e a versão de todos os pedaços presentes, e não só do que falhou. E o tempo de processador é repartido como o peso: um limite por pedaço, conferido em aparelho modesto. Sem a primeira, as outras duas produzem dados que ninguém lê.

## Cinco painéis verdes e uma cliente com a tela impressa
Nair chega ao balcão de uma ótica com uma folha na mão. A página dizia R\$ 389 e "pronto em 2 dias". O caixa diz R\$ 742 e nove dias. Percival, que vende ali há onze anos, já sabe o que houve: o preço era da armação sem as lentes, e o prazo também. Ele dá um desconto do próprio limite e pede desculpas por uma página que nunca viu por dentro. A rede de óticas, as pessoas e os números desta cena são fictícios.

A página do produto tem cinco pedaços, de cinco equipes: armação, grau, preço, prazo e loja. À tarde, os cinco responsáveis se reúnem, e cada um abre o próprio painel.

**Teodora, do preço:** O meu mostrou o valor certo da armação.

**Wanderley, do grau:** O meu gravou a receita sem erro.

**Teodora:** Só que gravou depois de eu mostrar.

**Wanderley:** Ninguém me disse que havia um "depois".

Os dois dizem a verdade. O defeito mora entre os pedaços: quando a receita chega, o preço não é avisado.

### A parte que nenhum painel mostra
Os painéis marcam, na ordem, 99,2%, 98,5%, 99,0%, 98,8% e 99,4% de visitas sem erro. Se as falhas fossem independentes, a página inteira funcionaria em 95,0% das visitas. Júnia, analista, assistiu a gravações de visitas anônimas e contou outra coisa: 91,2%.

Em dez mil visitas, 880 terminam mal, e os cinco painéis explicam 500. As outras 380 falharam **sem que pedaço nenhum falhasse**. Percival atendia esse número sem saber que era um número.

Por que ninguém o tinha visto? Cada equipe é avaliada pelo próprio painel, e quem fez essa regra queria clareza: dono, medida, cobrança. Olhar a emenda gasta horas de uma equipe para melhorar o resultado de outra. Não é preguiça. É o que a regra paga.

### Quem aceita ser dona da página
Aparecem três propostas, e a primeira parece bom senso.

*Uma meta comum para as cinco.* É barata e parece justa. Tobias Kretschmer e Phanish Puranam estudaram a ideia em um modelo formal: premiar a colaboração sem resolver a dificuldade de coordenar pode deixar a organização **pior** do que se o ganho conjunto fosse ignorado [@kretschmer2008]. Lemos o resumo, e é um modelo, sem dados de empresas. A tradução é nossa: com meta comum e mais nada, cinco equipes passam a responder por algo que nenhuma enxerga.

*Uma equipe dona da página inteira.* Resolve a visão e cria uma porta por onde tudo passa. Teodora recusa: a equipe dela levou um ano para publicar sem pedir licença.

*Uma pessoa dona da página, com poder curto.* Ela assiste a dez visitas por semana, mantém o número da página inteira e pode exigir uma coisa só: que duas equipes sentem juntas em até três dias.

Ficaram com a terceira. Júnia aceitou, com uma condição e um custo à vista. A condição: um dia por semana, tirado do trabalho atual, e não somado a ele. O custo: a melhoria que ela preparava para a busca de lojas atrasa dois meses, e a equipe de loja, que esperava por isso, não foi quem criou o problema.

Katherine Kellogg, Wanda Orlikowski e JoAnne Yates observaram uma organização de marketing interativo em que comunidades de ofícios diferentes trabalhavam juntas e depressa. Tornar o trabalho visível e legível para os outros permitia ajustar o conjunto no caminho. O mesmo estudo diz o que isso não fez: os conflitos de território continuaram, e apareceram retrabalho e pressa no lugar de qualidade [@kellogg2006]. Também aqui lemos o resumo. É um bom aviso para Júnia: mostrar a página inteira não fará Teodora e Wanderley concordarem sobre quem espera quem.

Eles não concordaram. O acordo durou uma linha: enquanto não houver receita, o preço aparece como "armação, sem lentes". Teodora não gostou. O preço sozinho rendia mais cliques, e ela vai ver o painel dela cair.

**Um degrau acima.** Uma principal desenha a medida da página junto com o corte, e não um ano depois. Uma diretora pergunta quem escreveu cinco metas que podem ser cumpridas ao mesmo tempo em que a cliente é enganada. A resposta costuma ser ela. E pergunta quanto Percival gastou em descontos: a conta da emenda estava no caixa da loja, lançada como simpatia.

::: exercicio O convite para olhar junto
Você é Júnia. Escreva a mensagem às cinco equipes que apresenta os 380 casos e pede a primeira reunião, em até sete frases, sem apontar culpada.
:::
::: solucao
Uma versão: "Assisti a gravações de visitas à página do produto. Em cada dez mil, 880 terminam mal. Os painéis de vocês explicam 500, e estão certos. As outras 380 acontecem com os cinco pedaços funcionando: o mais comum é o preço aparecer sem as lentes, porque a receita chega depois. Na loja, isso vira desconto dado pelo vendedor. Quero mostrar três gravações na quinta, por vinte minutos, e sair com a ordem entre receita e preço combinada. Se alguma equipe achar que essa ordem piora o número dela, traga o número, porque ele entra na decisão."

**Correção, de 0 a 5.** Separa o que os painéis explicam do que não explicam, com números (2). Mostra o efeito em uma pessoa de fora da sala (1). Pede uma decisão pequena, com data (1). Abre espaço para quem perde com ela (1). Perde ponto a frase "a equipe do grau quebrou o preço".
:::

## Quem fica com a conta no Brasil
Na pesquisa TIC Domicílios 2025, 65% das pessoas que usam a internet no Brasil o fazem **só pelo celular**. Nas classes D e E, são 87%. Entre pessoas pretas, 73%; entre pardas, 69%. Mais da metade de quem tem celular, 52%, usa plano pré-pago [@ticdom2025, p. 4].

Ponha isso ao lado da conta anterior. Os 340 KB repetidos não caem por igual sobre o público. Eles pesam mais em quem tem o aparelho mais simples e o plano mais curto. Um estudo com 1.900 sites de serviço público, em países em desenvolvimento e desenvolvidos, concluiu que, nos primeiros, esses sites em geral ultrapassam a meta de custo acessível adotada pela comissão de banda larga da ONU, e que reduzir o tamanho das páginas aproximaria vários países da meta [@habib2023].

O ponto de partida já é pesado. A página mediana no celular carregava 646 KB de JavaScript em 2025, e 251 KB do que chegava, medidos depois de descompactados, não eram usados [@almanac2025]. Em 15 mil páginas populares, metade dos arquivos de JavaScript tinha pelo menos 70% de funções sem uso [@kupoluyi2022]. Micro-frontends não inventaram esse desperdício. Eles podem acrescentar a ele um tipo que nenhuma equipe enxerga sozinha.

De onde tirar o número? Um caminho é partir do tempo e do aparelho. Russell faz essa conta todo ano para um público mundial, com um celular Android modesto e uma conexão de 9 megabits por segundo. Para carregar o essencial em três segundos, uma página com pouco programa pode pesar 2 MiB, com 0,3 MiB de JavaScript. Uma página em que metade do essencial é JavaScript cai para 1,2 MiB [@russell2025]. A diferença ensina: **um KB de programa custa mais do que um KB de imagem**, porque o aparelho precisa lê-lo e executá-lo. Repetir uma biblioteca repete o tipo mais caro de byte. Os valores são a recomendação de um especialista, e um quarto dos aparelhos e redes fica abaixo da referência dele. Se o seu público usa conexão mais lenta, refaça a conta.

Por isso a aula põe o limite de peso no acordo, e não na lista de melhorias futuras. **Quem não está na sala precisa de um número que fale por ele.**

# agora
## Exercícios, da folha de pesos à decisão
::: exercicio 1. Duas visitas, três arranjos
No portal da universidade, com uma página por área, Kenji abre matrícula e depois bolsas. Calcule o total baixado com pacote único, com pedaços soltos e com pedaços que dividem os pacotes comuns. Qual dos três você escolheria se 80% das visitas abrissem uma área só?
:::

::: solucao
**Pacote único:** 370 KB na primeira página e zero na segunda. **Soltos:** 80 + 140 + 60 = 280 na matrícula e 40 + 140 + 60 = 240 nas bolsas, total 520. **Com pacote comum:** 280 na primeira e 40 na segunda, total 320.

Com 80% de visitas a uma área só, os pedaços soltos empatam com os de pacote comum nessas visitas e perdem nas outras 20%. Nunca ganham. O pacote comum é a escolha pelos bytes, e falta pôr na balança o trabalho de manter a versão combinada. Repare que uma interface única com divisão por página teria os mesmos 320 KB. O exercício não dá motivo para dividir equipes.
:::

::: exercicio 2. A regra e o mínimo
Quatro pedaços usam a mesma biblioteca. Trazem e aceitam: A traz 3.0 e aceita de 1.0 até antes de 4.0; B traz 1.5 e aceita de 1.0 até antes de 2.0; C traz 2.2 e aceita de 2.0 até antes de 3.0; D traz 2.6 e aceita de 2.4 até antes de 4.0.

Quantas cópias a regra "a mais alta que cabe" carrega? Qual é o mínimo? Mostre as testemunhas.
:::

::: solucao
Disponíveis: 1.5, 2.2, 2.6 e 3.0. Pela regra, A usa 3.0, B usa 1.5, C usa 2.6 e D usa 3.0. São **três** cópias.

Pela receita: os tetos são A 3.0, B 1.5, C 2.6 e D 3.0. O menor é 1.5, que serve a B e a A. Restam C e D, com tetos 2.6 e 3.0. O menor é 2.6, e serve aos dois. São **duas** cópias: 1.5 e 2.6.

Testemunhas: B e C. B só aceita abaixo de 2.0, e C, de 2.0 em diante. Nenhuma versão serve aos dois, então duas é o mínimo.
:::

::: exercicio 3. Quatro montagens bastam para quatro pedaços?
Cada pedaço pode estar na versão velha ou na nova. Você quer ver as quatro combinações de cada par. Mostre que quatro montagens bastam para três pedaços e que **não** bastam para quatro.
:::

::: solucao
**Três pedaços.** VVV, VNN, NVN e NNV. Em qualquer par de colunas aparecem VV, VN, NV e NN, uma vez cada.

**Quatro pedaços.** Com quatro montagens e quatro combinações a cobrir, cada par precisa mostrar cada combinação exatamente uma vez. Troque V por $-1$ e N por $+1$. Cada pedaço vira um vetor com quatro posições. Em cada coluna, metade é $-1$ e metade é $+1$, então ela é perpendicular ao vetor $(1,1,1,1)$. Dois pedaços diferentes têm produto interno $1 + 1 - 1 - 1 = 0$, então também são perpendiculares entre si.

Quatro pedaços dariam cinco vetores não nulos, todos perpendiculares dois a dois, em um espaço de quatro dimensões. Isso é impossível. Logo quatro montagens cobrem no máximo três pedaços. $\blacksquare$
:::

::: exercicio 4. A equipe que não troca
A biblioteca visual lançou a versão 21. Há oito equipes, com média de 3 semanas para acompanhar. Pelo modelo da aula, qual a espera média pela última? O contrato fixa quatro semanas. O que você propõe para quem passar do prazo, sem tirar a área do ar?
:::

::: solucao
A soma $1 + 1/2 + \dots + 1/8$ dá 2,718. Vezes 3, são **8,2 semanas**, o dobro do prazo. Avisar que o prazo existe não vai fazê-lo ser cumprido.

Uma proposta defensável tem três partes. A equipe que mantém a biblioteca oferece a troca pronta, como mudança para revisar, no lugar de um comunicado. O limite de peso da página abre uma exceção com data para a versão antiga, visível no painel. Vencida a data, novas funções daquela área esperam a troca; correções continuam passando. Quem não tem equipe ativa vira decisão de quem dirige o portal: passar a área a outra equipe ou desligá-la.

Uma resposta que só mande cobrar as equipes não ataca a causa, que é o trabalho de trocar cair oito vezes sobre gente que não ganha nada com ele.
:::

::: exercicio 5. Prova de qualificação: o portal do município
Um município fictício tem um portal com IPTU, saúde e matrícula escolar. Uma equipe cuida de cada área. Proposta na mesa: três micro-frontends na mesma página inicial. Os dados que chegaram:

- Das últimas 24 mudanças, 10 mexeram em uma área só. As outras 14 mexeram também na identificação da pessoa ou no menu.
- A área de saúde ficou parada 9 dias, em março, por causa de um defeito do IPTU.
- 78% das visitas vêm do celular. A página inicial pesa 410 KB hoje. A proposta foi medida em 640 KB, em um notebook, com rede da prefeitura.
- A secretária quer "começar pela saúde ainda neste semestre".
- A equipe do IPTU tem duas pessoas, e uma sai em agosto.

Escreva a recomendação em até uma página. Diga o que faria primeiro, o que recusa, que dado falta e o que mudaria a sua resposta.
:::

::: solucao
**Há mais de uma resposta boa.** Esta é uma.

*Recomendação.* Não dividir a página inicial agora. Separar a **entrega da saúde** como páginas próprias, um corte vertical, com o menu e a identificação publicados à parte e com dono nomeado.

*Por quê.* Dez de 24 mudanças, 42%, cabem em uma área. As outras passam por identificação ou menu, que são da casca. Dividir as três áreas não toca na causa: a peça comum é que muda o tempo todo. Já os 9 dias da saúde são reais, e um corte por página os resolve sem somar os pacotes das três áreas na mesma tela.

*O que recuso.* A medida de 640 KB como prova de que "ficou aceitável". Ela já é 56% maior e foi feita no aparelho e na rede errados. Recuso também criar um pedaço para o IPTU, que em agosto terá uma pessoa.

*O que falta.* Por que o menu e a identificação mudam tanto: se for um projeto que acaba em junho, os 42% mudam. Quantas visitas abrem uma área só. Quanto tempo a página leva em um celular popular.

*O que me faria mudar.* Se, três meses depois de a casca se estabilizar, mais de 60% das mudanças couberem em uma área e as equipes continuarem esperando umas pelas outras, o corte por pedaço volta à mesa.

**Critérios de correção (10 pontos).**

| Critério | Pontos |
|---|---|
| usa 10 de 24 e identifica a casca como causa | 3 |
| trata os 9 dias como problema real, com solução para ele | 2 |
| recusa a medida feita em notebook e pede outra | 2 |
| considera a equipe do IPTU como limite, sem culpar ninguém | 1 |
| declara o que mudaria a decisão, com número | 2 |

Uma resposta a favor da divisão pode receber nota máxima. Ela precisa separar primeiro a identificação, mostrar um limite de peso que caiba no celular e dizer quem opera o IPTU em setembro. Perde pontos a resposta que decide pelo estilo e só depois procura os dados.
:::

## Uma pesquisa pequena: quantas páginas carregam a mesma biblioteca duas vezes?
**Pergunta.** Em páginas que usam federação de módulos, com que frequência a mesma biblioteca chega em mais de uma cópia, e quanto isso pesa?

**Por que vale.** A medida que temos é de 2017 e não separa quem usa micro-frontends [@lauinger2017]. Não encontramos nesta busca um levantamento que conte cópias em páginas reais montadas com micro-frontends.

**Dados.** Páginas públicas cujo código exponha os nomes do ambiente de federação. Defina a lista de partida antes de olhar os resultados. Respeite as regras de cada site e visite cada página poucas vezes.

**Método.** Abra a página em um navegador automatizado, com tela e rede de celular. Registre os arquivos, os bytes transferidos e as versões que o ambiente de compartilhamento declara. Conte cópias por biblioteca e separe as da mesma versão das de versões diferentes. Calcule o mínimo com a receita desta aula. A diferença entre o que foi carregado e o mínimo é a medida que interessa.

**Piloto.** Dez páginas, duas pessoas conferindo à mão se as cópias são mesmo da mesma biblioteca.

**Ameaças.** Quem deixa os nomes visíveis pode ser menos cuidadoso do que quem os esconde. A página inicial pode não representar o uso. E a mesma biblioteca, embrulhada sem declarar, não aparece no ambiente e fica fora da conta, para baixo.

**O que mudaria a conclusão.** Se a diferença para o mínimo for pequena na maioria das páginas, o alarme desta aula é exagerado para quem já usa a ferramenta, e o cuidado deveria ir para os outros bytes.

# lembrar
## O que está firme, o que é opinião e o que falta medir
| Afirmação | Que tipo de apoio existe |
|---|---|
| a última regra de estilo vence quando as outras empatam | norma |
| um nome de elemento só pode ser registrado uma vez no registro comum | norma |
| sites diferentes não aproveitam o arquivo um do outro no Chrome | documentação do fabricante |
| a receita acha o menor número de versões | prova, com as premissas ditas |
| a complexidade é o problema mais citado | contagem de fontes, 13 de 43 [@peltonen2021, p. 37] |
| equipes entregam mais depressa depois da divisão | relatos de quem adotou, sem grupo de comparação |
| a página fica mais leve | depende do que havia antes |

A linha das entregas é a que mais pesa em uma apresentação e a que tem menos apoio. Não encontramos nesta busca um estudo que medisse o tempo de entrega antes e depois, com equipes parecidas que não mudaram.

## Problemas em aberto
::: aberto Compartilhar tipos sem amarrar a compilação
Quando a casca chama um pedaço compilado por outra equipe, a ferramenta de tipos não vê os dois lados. Lando e Hasselbring descrevem a evolução da federação de módulos nessa direção e tratam segurança de tipos, desempenho e consistência entre ambientes como desafios que continuam [@lando2025, p. 1]. **Método:** gravar as falhas de integração de um semestre e classificar quantas um contrato de tipos teria pego antes. **Ameaça:** defeito encontrado na própria máquina não é registrado. **O que mudaria a conclusão:** se a maioria das falhas for de comportamento, e não de forma, o esforço em tipos rende pouco.
:::

::: aberto Detectar os problemas sem depender de alguém reparar
Silva, Rodrigues e Conte pedem métodos automáticos para achar os problemas do catálogo e reconhecem que ele ainda não cobre diferença de aparência, estado global e escolha ruim do modo de montar [@silva2025, p. 9]. **Método:** escrever um detector para dois deles, círculo entre pedaços e falta de versão, e comparar com a avaliação de quem mantém o sistema. **Ameaça:** quem mantém pode ter se acostumado ao problema. **O que mudaria a conclusão:** muitos alarmes que a equipe considera escolha consciente.
:::

::: aberto O ganho vem da divisão ou da reforma?
Kojo e outros suspeitam que uma interface única, com tecnologia atual, teria chegado perto do mesmo resultado [@kojo2025, p. 12]. **Método:** acompanhar duas áreas parecidas da mesma empresa, uma reformada em interface única e outra em pedaços, com as mesmas medidas de entrega e de peso. **Ameaça:** a equipe mais animada costuma ficar com o estilo novo. **O que mudaria a conclusão:** vantagem clara dos pedaços mesmo com tecnologia igual dos dois lados.
:::

## Uma folha para a segunda-feira
1. Pegue as últimas vinte mudanças da interface. Quantas mexeram em uma área só?
2. Dessas, quantas esperaram outra equipe para ir ao ar? Quantos dias?
3. Abra a página mais usada em um celular popular, fora da rede da empresa. Quanto ela pesa? Há biblioteca repetida?
4. Pergunte quem é o dono da casca. Se a resposta demorar, resolva isso antes de dividir.
5. Tente a solução mais barata: divisão de código por página e módulos com dono, como em [aula:modular].
6. Se ainda houver fila, separe **uma página**, a que mais espera, com o acordo escrito.
7. Marque a data da avaliação e o número que faria voltar atrás.

**Não use** quando uma equipe só cuida de tudo, quando a maioria das mudanças atravessa áreas ou quando ninguém pode manter a casca. E desconfie quando o motivo for que outras empresas usam: a revisão encontrou exatamente essa razão entre as declaradas por quem adotou [@peltonen2021, p. 27].

## O que faria esta aula mudar de opinião
Três resultados mudariam o tom. Um estudo com comparação mostrando entrega mais rápida **sem** página mais pesada. Navegadores em que o registro com alcance limitado e o isolamento de estilo funcionem para todo o público, o que baixaria o preço do corte por pedaço. E uma forma de compilação que elimine cópias entre equipes sem obrigá-las a publicar juntas.

Para comparar este estilo com os outros da mesma família, vá a [aula:outrosestilos]. Para decidir com critérios e pesos, a [aula:matrizestilo].
