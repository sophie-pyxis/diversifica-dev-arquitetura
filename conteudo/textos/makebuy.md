# ideia
## Três verbos escondem perguntas que podem ter respostas diferentes
Na primeira passada, a Caminho escolheu entre construir, comprar e alugar. Os três verbos são bons para começar uma conversa e ruins para terminá-la, porque juntam em uma palavra só quatro decisões independentes.

::: definicao Origem de um sistema, nesta aula
A origem de um sistema é a resposta a quatro perguntas. **Quem escreve** o programa? **Quem opera** no dia a dia? **Quem pode mudar** o que ele faz? **Quem mais usa** o mesmo programa? Construir, comprar e alugar são três combinações frequentes de respostas. Existem outras.
:::

A definição é da aula, e serve para ver o que os verbos apagam. Encomendar um programa a uma empresa contratada é construir ou comprar? Quem escreve é de fora, e o programa atende uma empresa só. Baixar um programa de código aberto e operá-lo em casa é comprar sem pagar licença, ou é construir sem escrever? Depende de quem vai mudá-lo.

| Arranjo | Quem escreve | Quem opera | Quem pode mudar | Quem mais usa |
|---|---|---|---|---|
| Construir | a equipe da casa | a casa | a casa | ninguém |
| Encomendar | contratada | a casa ou a contratada | depende do contrato | ninguém |
| Comprar e operar | fornecedor | a casa | o fornecedor; a casa configura | muitos clientes |
| Alugar como serviço | fornecedor | fornecedor | o fornecedor | muitos clientes |
| Código aberto | uma comunidade | a casa | qualquer pessoa, na própria cópia | qualquer pessoa |
| Compartilhar entre iguais | outra organização parecida | a casa | as duas, cada uma na sua cópia | organizações irmãs |

A última linha parece exótica e é brasileira. Universidades federais usam há anos sistemas escritos por outra universidade federal. A parte "Quebre de propósito" conta uma dessas histórias.

Uma organização grande costuma precisar de mais degraus do que três. A agência norueguesa de trabalho e bem-estar, a NAV, classificou seus sistemas em cinco modelos, do totalmente interno até o processo inteiro entregue a terceiros. Em todos eles, a agência continuava dona do sistema e responsável pela direção. O que mudava era quem desenvolvia, quem mantinha e quem respondia pela técnica [@lassenius2025, p. 22]. Guarde essa separação. Dá para terceirizar o trabalho. Ninguém consegue terceirizar a responsabilidade pelo resultado.

## A pergunta existe desde 1937, e não nasceu com computadores
Em 1937, Ronald Coase publicou um artigo com uma pergunta que parecia ingênua: se o mercado coordena tão bem, por que existem empresas? A resposta, como Klotz a resume, é que contratar no mercado também custa. Quando organizar por dentro sai mais barato do que contratar fora, nasce uma empresa [@klotz2026, p. 2-3].

Oliver Williamson transformou a ideia em algo que se pode examinar. Ele olhou para cada troca e perguntou três coisas. O que se investe nela serve para outra coisa ou só para esta relação? Quanta incerteza existe sobre o que vai acontecer? Com que frequência ela se repete? A primeira pergunta tem nome técnico, **especificidade do ativo**, e é a mais importante das três [@klotz2026, p. 3].

Leve isso ao balcão da Caminho. Um leitor de código de barras serve para qualquer loja, e comprá-lo não prende ninguém. Uma regra de troca escrita para a política da Caminho, ligada ao estoque da Caminho, conhecida por três pessoas da Caminho, não serve para mais nada. Quanto mais o sistema parece com a regra e menos com o leitor, mais frágil fica a relação com quem o fornece, porque os dois lados sabem que ninguém consegue sair de graça.

A teoria tem uma parte que quem defende construir costuma pular. Se fazer dentro permite controlar tudo, por que não fazer tudo dentro? Williamson responde com a impossibilidade da **intervenção seletiva**. Seria ótimo trazer uma atividade para casa, deixá-la funcionar tão bem quanto no mercado e só intervir quando ajudasse. Ele argumenta que isso não se sustenta: a promessa de intervir só para o bem não é crível, e a empresa maior fica mais exposta à disputa política interna [@williamson2009, p. 467-468]. Traduzindo para a reunião de Bento: a equipe própria também tem fila, prioridade disputada e chefe com pressa. Construir troca a negociação com o fornecedor pela negociação com o corredor.

O que acontece com a relação **depois** da assinatura, quando a disputa entre muitos vira conversa entre dois, está em [aula:tco] e em [aula:lockin]. Aqui fica a decisão que vem antes.

## Quem manda no que o contrato não previu?
Uma segunda escola olhou para o mesmo problema e pôs o dedo em outro lugar. Sanford Grossman e Oliver Hart partem de um fato que toda pessoa que já assinou um contrato conhece: é caro listar tudo o que pode acontecer. Sobram situações sem regra. Alguém terá o direito de decidir nelas, e eles chamam isso de **direito residual**. Para os dois autores, ser dono de algo é ter comprado esse direito. E a compra tem um preço que ninguém vê: quando um lado o ganha, o outro o perde, e a distorção aparece [@grossman1986].

Essa lente é a que mais ajuda em software, na leitura desta aula. Um contrato de serviço diz o que acontece quando o sistema cai. Ele raramente diz o que acontece quando a Caminho resolve aceitar troca sem etiqueta em janeiro. No sistema próprio, quem decide é a Caminho. No alugado, quem decide é o fornecedor, segundo o que os outros clientes dele também pedem.

Daí sai uma pergunta melhor do que "queremos controle?". Todo mundo quer controle. Pergunte: **qual é a decisão imprevista que não aceitamos deixar com outra empresa?** Se a reunião não consegue dar um exemplo, o controle está pesando por hábito.

Hart voltou ao tema com Andrei Shleifer e Robert Vishny, em um modelo sobre serviços públicos. Quem é contratado tem mais incentivo do que um funcionário para melhorar o serviço **e** para cortar custo. O problema é que o corte vai longe demais, porque o contratado ignora o estrago na qualidade que o contrato não consegue descrever. Daí saem duas condições opostas. O caso para fazer dentro é forte quando cortar custo pode ferir muito a qualidade de um modo que ninguém consegue escrever no contrato, e quando inovar importa pouco. O caso para contratar é forte quando o corte pode ser vigiado, por contrato ou por concorrência, e quando inovar importa muito [@hart1997].

Os três aplicaram o modelo a prisões, coleta de lixo e escolas. Vale para o balcão: tempo de resposta se vigia com um relógio, e cuidado com o dado de uma cliente não. A NAV conta uma versão de software: os contratos não mencionavam a qualidade interna do código, e quem visse algo a melhorar só tinha risco pela frente, porque pagaria o conserto se errasse [@lassenius2025, p. 19]. O fornecedor não era mau. O contrato pagava por outra coisa.

## O lugar do corte decide mais do que o verbo
As duas escolas supõem que a coisa a comprar já está recortada. Carliss Baldwin perguntou de onde vem o recorte. Ela enxerga a produção como uma rede de tarefas que passam material, energia e informação umas às outras. Transformar uma dessas passagens em compra dá trabalho: é preciso **definir** o que passa, **contar** ou medir, e **pagar**. Ela chama isso de custo mundano, para diferenciá-lo do custo da má-fé, que interessa a Williamson [@baldwin2007wp, p. 4 e 15-17].

Esse custo é baixo onde a passagem é fina e alto onde ela é grossa. Uma passagem é fina quando pouca coisa cruza e o que cruza se descreve em poucas palavras. As fronteiras entre módulos são, por definição, os lugares finos [@baldwin2007wp, p. 18-19]. A conclusão serve de regra de projeto: **compre na fronteira, nunca no meio de um módulo**. Onde a troca de informação é densa e muda toda hora, ela recomenda uma zona sem transações, feita por gente que trabalha junta [@baldwin2007wp, p. 4-5].

```svg alt="Dois grupos de tarefas, muito ligadas por dentro, com uma única seta entre eles; uma linha tracejada passa pela seta e outra atravessa o meio de um grupo" legenda="As duas linhas tracejadas são lugares possíveis para um contrato. A amarela cruza uma ligação. A vermelha cruza várias, e cada uma teria de ser descrita, medida e paga."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><rect x="24" y="30" width="136" height="128" rx="14" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="30" width="126" height="128" rx="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M120 56L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M56 130L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M56 130L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L56 130" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L56 130" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L118 122" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><circle cx="60" cy="70" r="8" fill="#6aaeff"/><circle cx="120" cy="56" r="8" fill="#6aaeff"/><circle cx="56" cy="130" r="8" fill="#6aaeff"/><circle cx="118" cy="122" r="8" fill="#6aaeff"/><circle cx="90" cy="96" r="8" fill="#6aaeff"/><path d="M345 76L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M296 128L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M296 128L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L296 128" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L296 128" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L350 134" stroke="#34d399" stroke-width="1.5" opacity=".7"/><circle cx="290" cy="60" r="8" fill="#34d399"/><circle cx="345" cy="76" r="8" fill="#34d399"/><circle cx="296" cy="128" r="8" fill="#34d399"/><circle cx="350" cy="134" r="8" fill="#34d399"/><circle cx="320" cy="100" r="8" fill="#34d399"/><path d="M160 96H246" stroke="#facc15" stroke-width="3"/><path d="M256 96l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 96H246"/></circle><path d="M208 34V158" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M92 40V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="4 4"/><text x="208" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">uma passagem</text><text x="92" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">muitas</text><text x="92" y="182" font-size="15" text-anchor="middle" fill="#fb8b8b">cortar aqui: cada</text><text x="92" y="202" font-size="15" text-anchor="middle" fill="#fb8b8b">mudança vira contrato</text><text x="290" y="182" font-size="15" text-anchor="middle" fill="#facc15">comprar aqui: pouco</text><text x="290" y="202" font-size="15" text-anchor="middle" fill="#facc15">a definir e contar</text></svg>
```

Repare no que isso faz com a pergunta inicial. "Construir ou comprar o sistema de trocas?" supõe que o sistema é uma peça só. Se ele tem cinco peças com fronteiras finas, há cinco decisões. Se as fronteiras são grossas, comprar qualquer uma das cinco vai doer, e a primeira obra é de arquitetura. Como achar essas fronteiras é assunto de [aula:contexto2] e de [aula:modular].

## Depender por falta de braço é diferente de depender por falta de saber
Charles Fine e Daniel Whitney, do MIT, estudaram a indústria e chegaram a uma distinção que cabe em um guardanapo. Uma empresa pode depender de um fornecedor por **capacidade**: ela sabe fazer, e prefere não fazer agora por tempo, dinheiro ou atenção. Ou por **conhecimento**: ela precisa da peça e não sabe fazê-la [@fine1996, p. 15].

O exemplo deles é um eixo de carro. Duas montadoras compram a mesma peça do mesmo fornecedor. Uma entrega os requisitos básicos. A outra entrega os testes detalhados que a peça precisa passar e, quando algo falha, ajuda a achar a resposta, porque também fabrica eixos parecidos. As duas "dependem do fornecedor". Só a primeira está nas mãos dele [@fine1996, p. 16].

A tese do artigo é que a habilidade de decidir e conduzir essa escolha é, ela mesma, uma competência central. Quem compra precisa continuar sabendo escrever uma boa especificação, achar quem a atenda e verificar o que chegou. Essas habilidades são necessárias tanto para quem faz quanto para quem compra [@fine1996, p. 14 e 18]. A figura deles traz duas perguntas que valem uma reunião inteira, aqui em paráfrase: qual é o mínimo de saber que compensa manter em casa? E, se você descer do ônibus, consegue subir de novo?

A NAV desceu e subiu. Levou anos, e a conta está mais adiante.

## "É o nosso diferencial" tem prazo de validade
A outra grande razão para construir vem da estratégia. Pela visão baseada em recursos, a vantagem duradoura nasce do que é valioso, raro e difícil de imitar. Se um sistema sustenta uma competência central, mantê-lo dentro protege o valor, mesmo que comprar fosse mais barato [@klotz2026, p. 3].

A frase é citada em toda reunião de arquitetura, e a pesquisa que a testou em tecnologia trouxe um resultado que quase ninguém cita. Klotz resume um estudo de Mata e colegas, de 1995: equipamento e **software próprio** costumam ser imitáveis, e por isso dificilmente dão vantagem que dure. O que resiste é a capacidade de conceber, desenvolver e usar tecnologia, porque ela depende de relações e de história [@klotz2026, p. 3]. O segredo está na cozinha, e não na receita.

Isso muda o teste do diferencial. Em vez de perguntar "este sistema nos diferencia?", pergunte três coisas:

1. A cliente escolheria outra loja se esta parte fosse igual à da concorrente?
2. Se a concorrente copiasse o sistema amanhã, o que ela ainda não teria?
3. Em três anos, isto ainda será raro?

A troca da Caminho falha na primeira. Se a rede competisse por aceitar qualquer devolução sem discussão, a resposta mudaria, e a condição está escrita no registro da primeira passada. A terceira pergunta ficou mais dura: se escrever sob medida ficar barato para todo mundo, ter um sistema sob medida deixa de ser raro. Klotz chama isso de paradoxo da raridade [@klotz2026, p. 7].

## Vizinhos que respondem a outras perguntas
| Pergunta | Aula |
|---|---|
| O mercado já resolve isto como coisa comum? | [aula:wardley] |
| Quanto custa cada opção em cinco anos? | [aula:tco] |
| Que peso dar a cada critério, e ele aguenta? | [aula:ponderar] |
| Depois de escolher, quão presos ficamos? | [aula:lockin] |
| Qual fornecedor, entre os que passaram? | [aula:rfp] |
| O que este fornecedor promete é verdade? | [aula:duedil] |
| Como provar que dá para sair? | [aula:saida] |

Esta aula fica com três coisas: o que separa as origens, como usar portas e pesos sem que um engula o outro, e o que a evidência diz sobre escolhas desse tipo.

# imagine
## O amendoim acerta em cheio, e a festa acaba cedo demais
**Onde acerta.** A alergia não é um ponto a menos no sabor. Ela muda quem pode sentar à mesa. É assim que uma exigência funciona, e a imagem mostra também que a pergunta certa ao buffet é "me mostre a cozinha separada", e não "vocês tomam cuidado?".

**Onde engana.** Uma festa dura uma noite. Um sistema dura dez anos, e em dez anos mudam a convidada, a receita e o dono do buffet. Na festa, quem cozinha tudo trabalha um sábado. Quem constrói um sistema cozinha todos os dias, inclusive quando a pessoa que sabia a receita vai embora.

**O que esconde.** A família sabe quem é alérgica porque ela é da família. Na empresa, quem tem a alergia costuma estar fora da sala: é a cliente que vai pedir para apagar os dados, a atendente do balcão, a pessoa que usa leitor de tela. Se ninguém perguntar, a comparação começa sem a porta, e a planilha sai bonita.

# preveja
## Quem constrói desconfia do que vem de fora, e a pesquisa não sabe ainda quanto
Existe um nome para a má vontade com o que outra pessoa fez: síndrome do **não inventado aqui**. David Antons e Frank Piller revisaram a literatura e a descrevem como atitude negativa diante de conhecimento vindo de fora, capaz de levar à rejeição de algo útil. O mesmo artigo avisa que a ideia é uma das mais citadas da área e que suas causas, atitudes e efeitos seguiam pouco entendidos [@antons2015].

Lemos o resumo, e ele pede cautela em dois sentidos. O viés existe como hipótese séria. E chamar alguém de "não inventado aqui" não prova que essa pessoa está errada. Bento queria construir. Júlia não o acusou de nada: perguntou o que a troca da Caminho tinha de diferente. A pergunta testa o argumento, e a etiqueta só encerra a conversa.

O viés contrário não tem nome consagrado, que saibamos. Chame-o de **não dá trabalho porque é pronto**. Ele faz a diretoria aprovar a licença e esquecer a integração, a migração, o treinamento e as duas pessoas que vão operar. A lista completa dessas linhas está em [aula:tco].

## Até quem escreve software erra a própria velocidade
A pergunta "em quanto tempo a nossa equipe faria?" decide muitas comparações, e as pessoas mais preparadas para respondê-la erram feio. Um experimento de 2025, do instituto METR, sorteou 246 tarefas reais de 16 pessoas experientes em projetos de código aberto que elas conheciam bem. Em metade das tarefas, podiam usar ferramentas de inteligência artificial.

Antes, elas previam gastar 24% menos tempo com a ferramenta. Depois de tudo, achavam ter gasto 20% menos. A medida mostrou 19% **a mais** [@becker2025, p. 1-2]. O intervalo de confiança vai de 2% a 39% a mais [@metr2026].

O resultado envelheceu, e a parte interessante é como. Em fevereiro de 2026, o próprio METR contou que repetiu o estudo com ferramentas novas e que a estimativa inverteu de sinal, com intervalos que incluem zero. Avisou também que não confia nela: muita gente se recusou a trabalhar sem a ferramenta, e isso contamina a amostra. O palpite dos autores é que o ganho em 2026 já seja maior do que o medido em 2025 [@metr2026]. Do outro lado, três experimentos em empresas, somando 4.867 pessoas, acharam 26% mais tarefas concluídas, com erro padrão de 10 pontos [@cui2026].

O que sobra para a sua reunião não é um número. É a distância entre sentir e medir. Quem fez o trabalho errou o sinal do efeito logo depois de fazê-lo. Então, quando alguém disser "com as ferramentas de hoje a gente faz em um mês", peça uma fatia pronta e um relógio.

## Três previsões para testar na sua empresa
1. **A primeira pessoa a falar define o verbo.** Se o pedido chega como "precisamos comprar um sistema de trocas", construir e reaproveitar somem da lista. Teste: conte quantas opções diferentes havia no primeiro documento e quantas no último.
2. **A exigência aparece depois do preferido.** Teste: olhe a data em que cada exigência foi escrita. As que nasceram depois das propostas costumam ter o formato de quem ia ganhar, ou de quem ia perder.
3. **O sistema que se quer trocar perde a voz.** Ninguém convida quem usa o caderno do balcão. Teste: pergunte que coisas o caderno faz e nenhuma opção faz.

As três são palpites desta aula, escritos para serem verificados. Não encontramos, nesta busca, estudo que as meça em escolhas de software.

# rodar
## A porta não é um peso grande
Júlia recusou a ideia de "descontar alguns pontos" do serviço alugado. Otávio pode insistir por outro caminho: e se a exigência entrar na soma com um peso enorme? Dá para calcular o tamanho desse peso, e o resultado encerra a discussão.

::: teorema Quando a soma respeita a exigência
As notas vão de $a$ até $b$. Na exigência, quem passa tem nota pelo menos $d$ acima de quem reprova. O peso da exigência é $w$, de 0 a 1, e os outros critérios dividem $1-w$. A soma nunca põe uma opção reprovada acima de uma aprovada se, e só se,
$$ w \ge \frac{b-a}{(b-a)+d} $$
:::

::: demonstracao
Chame de $r$ a média ponderada das outras notas de uma opção. A diferença entre a soma da aprovada e a da reprovada é $w$ vezes a distância na exigência, mais $(1-w)$ vezes a diferença entre os dois valores de $r$.

A distância na exigência é no mínimo $d$. A diferença entre os $r$ é no mínimo $-(b-a)$, quando a aprovada tira a nota mais baixa em todo o resto e a reprovada tira a mais alta. No pior caso, a diferença vale $wd-(1-w)(b-a)$.

Se esse valor é maior ou igual a zero, a reprovada nunca passa à frente. Se é negativo, o próprio pior caso é um exemplo em que ela passa. Isolando $w$, chega-se à fórmula.
:::

Na escala da Caminho, $b-a=4$ e $d=1$. O peso precisaria ser de **80%**. Sobrariam 20 pontos para dividir entre controle, custo, rapidez e equipe, e a comparação deixaria de existir. Se a escala aceitar décimos, $d$ vale 0,1 e o peso sobe para 97,6%. Uma porta é uma regra de outro tipo, e tentar imitá-la com números estraga os dois instrumentos.

O programa abaixo confere a fórmula contando. Ele monta todos os pares de uma opção que reprova com uma que passa e verifica quantas vezes a soma escolhe a errada.

```python rodar
# nota da exigência: 1 ou 2 reprova, 3 ou mais passa
# "resto" é a média das outras notas, de 1 a 5
def trocas(peso):
    ruins = total = 0
    for falha in (1, 2):
        for passa in (3, 4, 5):
            for resto_f in range(1, 6):
                for resto_p in range(1, 6):
                    total += 1
                    fora = peso * falha + (100 - peso) * resto_f
                    dentro = peso * passa + (100 - peso) * resto_p
                    ruins += fora > dentro
    return ruins, total


for peso in (10, 25, 50, 70, 79, 80):
    ruins, total = trocas(peso)
    print(f"peso {peso}: a reprovada vence em {ruins} de {total}")
```

Com peso 10, o erro que a Caminho quase cometeu, a opção reprovada vence em 60 dos 150 pares. Com 50, ainda vence em 14. Só em 80 o erro some. Mude a escala para 1 a 10, trocando os dois limites `6` por `11`, e veja o limite subir para 90%.

O que perguntar para saber se um critério é porta ou peso está em [aula:ponderar]: existe algum desconto que tornaria esta falha aceitável?

## Portas demais escolhem ninguém
Se a porta é tão forte, por que não usar muitas? Porque elas se multiplicam. Suponha que cada opção passe em cada exigência com a mesma chance $p$, e que as exigências não tenham relação entre si. A chance de uma opção passar em $k$ portas é $p^k$. A de **nenhuma** das $n$ opções sobrar é $(1-p^k)^n$.

| Portas | Chance de cada opção passar em todas | Chance de não sobrar nenhuma, com três opções |
|---|---|---|
| 3 | 51% | 12% |
| 6 | 26% | 40% |
| 10 | 11% | 71% |

A tabela usa $p=80\%$, um número inventado. Na vida real as exigências andam juntas: fornecedor cuidadoso com privacidade costuma ser cuidadoso com registro de acesso. A conta exagera, e o sentido fica. Dez exigências razoáveis, cada uma defendida por uma área, eliminam o mercado inteiro. Aí a equipe faz uma de duas coisas: declara que "só construindo", ou abre uma exceção para a preferida. As duas costumam ser decisões que ninguém tomou de propósito.

Três perguntas mantêm a lista curta:

- **Que lei, contrato ou promessa a cria?** Se a resposta é "é boa prática", vire peso.
- **Quem se machuca se ela falhar?** Escreva o papel da pessoa, e não "a empresa".
- **Ela vale hoje, em uma data ou no contrato?** Uma exigência pode ser cumprida já, até um dia marcado ou como obrigação assinada. São três portas de larguras diferentes, e misturá-las elimina quem só precisava de prazo.

## "Vocês apagam?" tem quatro respostas possíveis
Bento fez uma pergunta e recebeu "acreditamos que sim". A nota ficou em 2. Uma escada de provas evita que essa nota dependa de quem atendeu o telefone.

| Degrau | O que se tem na mão | Serve para |
|---|---|---|
| 1. Afirmação | Uma frase de quem vende | Descobrir com quem falar |
| 2. Documento | Uma página que descreve o recurso | Entrar na lista |
| 3. Demonstração | Alguém apaga um registro na sua frente | Comparar |
| 4. Teste seu | Você cria uma pessoa fictícia, pede a exclusão e procura o rastro | Passar na porta |

O degrau exigido depende do estrago possível. Para a cor do botão, o primeiro chega. Para dado pessoal, a Caminho pediu o quarto. A lei brasileira manda eliminar dados pessoais ao fim do tratamento, com exceções como a obrigação legal [@lei13709, art. 16]. Contratar um serviço não faz a loja sumir da história: a cliente vai pedir a ela. O roteiro completo de verificação de um fornecedor é de [aula:duedil].

## Se escrever ficou mais rápido, construir ficou mais barato?
A pergunta do momento merece uma conta antes de uma opinião. O custo de um sistema na vida toda tem uma parte de **escrever a primeira versão** e outra de manter, operar, corrigir e adaptar. Uma regra repetida na área diz que a segunda parte fica entre 60% e 80% do total, e Klotz, que a cita, registra estimativas a partir de 40% [@klotz2026, p. 2-3].

Se a fatia de escrever é $f$ e a equipe entrega $g$ tarefas a mais no mesmo tempo, o tempo de escrita cai para $1/(1+g)$ do que era. O custo total cai

$$ f\left(1-\frac{1}{1+g}\right) $$

```python rodar
# parte = fatia do custo da vida toda gasta em escrever a 1a versão
def corte_total(parte, tarefas_a_mais):
    tempo = 1 / (1 + tarefas_a_mais)
    return parte * (1 - tempo) * 100


print("escrever   26% a mais   o dobro   dez vezes")
for parte in (0.20, 0.30, 0.40):
    linha = [corte_total(parte, g) for g in (0.26, 1.0, 9.0)]
    print(f"{parte:7.0%}", *(f"{x:10.1f}%" for x in linha))
```

Com 26% de tarefas a mais, o ganho médio do estudo de Cui e colegas, o custo da vida toda cai cerca de **6%** se escrever for 30% dele. Com o dobro de velocidade, cai 15%. Mesmo escrevendo dez vezes mais rápido, não chega a 30%. O teto é a própria fatia $f$.

A conta supõe que a ferramenta ajude só na escrita. Se ela também encurtar a manutenção, o ganho cresce. Se produzir código que ninguém entende, diminui. E há o outro lado da mesa: quem vende também usa as ferramentas, e o fornecedor reparte o custo entre muitos clientes. Klotz chama atenção para isso e conclui que a escrita rápida muda a resposta em utilitários comuns e em aplicações que diferenciam a empresa, e muda pouco em sistemas regulados e críticos [@klotz2026, p. 6 e 10-11]. É uma análise conceitual, sem medição, e o autor diz isso.

Para a Caminho, a frase útil é: a rapidez da escrita não resolve quem vai cuidar disto em 2031.

# linhas
## Linha 1: os pesos foram combinados antes, e isso é metade do trabalho
Por que combinar antes, como tirar pesos sem perguntar "o que é importante?" e como testar se a ordem aguenta estão em [aula:ponderar]. Uma observação cabe só aqui. Os quatro critérios da Caminho, controle, custo, rapidez e equipe, não são independentes nas origens. Construir tende a ganhar em controle e a perder em rapidez, sempre. Então o peso do controle quase decide sozinho entre construir e alugar, como o desafio da primeira passada mostra: a ordem vira perto de 40. Quando dois critérios andam em sentidos opostos por natureza, a discussão sobre o peso **é** a discussão sobre a escolha. Tenha essa conversa com exemplos, e não com porcentagens.

## Linha 2: uma exigência bem escrita cabe em cinco campos
"Precisa estar em conformidade com a lei" não elimina ninguém, porque ninguém sabe quando foi cumprida. Compare com a ficha que Júlia escreveu depois da reunião.

| Campo | Exigência da Caminho |
|---|---|
| O que precisa acontecer | Os dados de uma cliente são apagados quando ela pede e não há dever de guardar |
| De onde vem | Lei Geral de Proteção de Dados; a avaliação de quando se aplica é do jurídico |
| Como se verifica | Cadastro fictício, pedido de exclusão, busca em tela, relatório e cópia de segurança |
| Limite para passar | Nada encontrado nas telas e relatórios; prazo de expiração das cópias declarado por escrito |
| Quem pode mudar a exigência | Júlia propõe, a diretoria decide, com motivo na ata |

O último campo é o que protege a porta. Toda exigência será contestada pela pessoa que perdeu a opção preferida, e às vezes com razão. A ficha diz com quem ela fala. E repare no quarto campo: a cópia de segurança quase sempre guarda o dado por mais um tempo. Uma exigência que finge que isso não existe elimina os fornecedores honestos e deixa passar os que não contam.

## Linha 3: o que a pesquisa encontrou sobre fazer dentro de casa
A teoria dos custos de transação faz uma previsão testável: quanto mais específico o investimento, mais se faz dentro. Robert David e Shin-Kap Han quiseram saber se ela se confirma. Em vez de contar histórias, juntaram 63 artigos que continham **308 testes estatísticos** e olharam um por um [@david2004, p. 44].

| O que foi testado na escolha entre fazer e comprar | Testes | Na direção prevista | Na direção contrária |
|---|---|---|---|
| Especificidade do ativo | 45 | 58% | 4% |
| Incerteza | 37 | 24% | 16% |
| As duas juntas | 21 | 52% | 5% |
| Todos os testes da teoria, qualquer assunto | 308 | 47% | 10% |

Os números são da tabela deles [@david2004, p. 46 e 48]. Três coisas chamam atenção.

A especificidade aguenta razoavelmente bem. Quando o que é específico são **habilidades de pessoas**, o apoio sobe para 75%, em 12 testes [@david2004, p. 47]. Isso combina com a NAV e com o eixo de carro: o que prende é o saber.

A incerteza, sozinha, quase não ajuda a prever. A frase "o mercado muda muito, então vamos construir" tem apoio fraco. A teoria já dizia que incerteza só pesa junto com especificidade, e poucos estudos testaram as duas juntas.

E há um vazio incômodo. Os testes mostram o que as empresas **escolhem**. Sobre se a escolha dá certo, os autores escrevem que não havia evidência em nenhum sentido [@david2004, p. 52].

Outra metanálise, de Inge Geyskens, Jan-Benedict Steenkamp e Nirmalya Kumar, saiu em 2006 com um tom mais otimista. Encontrou apoio forte à teoria na escolha entre fazer e comprar, não achou a especificidade mais preditiva do que a incerteza e concluiu que o arranjo alinhado às características da troca melhora o desempenho [@geyskens2006]. Lemos só o resumo desta segunda.

Por que duas sínteses do mesmo assunto diferem? Uma conta quantos testes deram significativo. A outra combina tamanhos de efeito. A contagem castiga estudos pequenos, em que um efeito real não alcança significância. A combinação pode herdar o viés de publicar mais o que deu certo. A explicação é desta aula, e é um bom motivo para não citar nenhuma das duas sozinha.

Dois estudos de um setor ajudam a ver o mecanismo.

- **Aviões.** Silke Forbes e Mara Lederman olharam empresas aéreas dos Estados Unidos que entregam trechos a companhias regionais, próprias ou contratadas. A propriedade aparece mais onde o tempo é ruim e onde o trecho é mais ligado ao resto da malha, ou seja, onde é preciso readaptar o combinado o tempo todo e onde errar custa caro [@forbes2009].
- **Tecnologia.** Michael Leiblein, Jeffrey Reuer e Frédéric Dalsace mostraram que comparar o desempenho de quem faz com o de quem compra engana. Quando o modelo considera as características da empresa e da troca, nem terceirizar nem internalizar ganha por si. O que conta é o alinhamento entre o arranjo e o risco do contrato [@leiblein2002].

Guarde a segunda para quando alguém trouxer um gráfico de "empresas que constroem crescem mais". Empresas que constroem são diferentes em muitas outras coisas.

::: limite Avião não é software
Nenhum desses estudos mede sistemas de trocas de loja. David e Han acharam 27 medidas diferentes para especificidade [@david2004, p. 47], o que torna perigoso transportar porcentagens. Use a direção, e não o número.
:::

## Linha 4: comprar pronto é aceitar o jeito de trabalhar de outra empresa
A nota média de "comprar" esconde a decisão mais cara, que vem depois da assinatura. O produto espera um processo. A Caminho tem outro. Alguém cede.

| O que se faz | Exemplo na Caminho | O que acontece na próxima atualização |
|---|---|---|
| **Adotar** o processo do produto | A loja passa a exigir o motivo da troca em lista fechada | Nada |
| **Configurar** dentro do previsto | Prazo de 30 dias em vez de 15 | Conferir |
| **Estender** pela porta que o produto oferece | Um programa próprio avisa o estoque pela API | Testar a porta |
| **Modificar** o produto por dentro | Mudar a tela e a regra no código do fornecedor | Refazer, a cada versão |

Ben Light estudou dois projetos de sistemas integrados com modificações. A conclusão resume bem o equilíbrio: modificar pode trazer benefício real, e cada caso precisa ser pesado pelo efeito na manutenção futura [@light2001].

Esse efeito tem conta. Se há $m$ modificações, cada uma custa $h$ horas para refazer e testar, e chegam $u$ versões por ano, o pedágio anual é $m \times h \times u$. Doze modificações de seis horas, com duas versões por ano, somam 144 horas anuais e 720 em cinco anos. Os números são inventados. A fórmula ensina que a **quantidade de versões** multiplica a dívida, e que o produto atualizado toda semana pelo fornecedor não aceita modificação nenhuma.

A Universidade Federal da Paraíba viveu a conta. Ela adotou o sistema de outra universidade e passou a alterar o código, enquanto a origem continuava lançando versões. Juntar as duas linhas virou uma atividade opcional, feita com pouca frequência porque era árdua, cheia de conflitos, e não raro quebrava outro módulo [@araujo2013, p. 71]. Quem para de juntar ganhou, sem decidir, um sistema próprio.

O autor da dissertação registra também onde a pressão nasceu. O módulo acadêmico era bastante modificado, porque cada universidade tem autonomia para definir suas regras. Os módulos de pessoal e de patrimônio seguiam leis federais e quase não precisavam mudar [@araujo2013, p. 82]. É a especificidade de Williamson, vista do balcão da secretaria: onde a regra é a mesma para todo mundo, comprar serve. Onde a regra é sua, o produto briga com você.

## Linha 5: alugar entrega a operação e também o calendário
A maior soma da Caminho era a do serviço alugado, e as vantagens são reais. Ninguém instala, ninguém troca disco, a versão nova chega sozinha. O outro lado da frase é que **a versão nova chega sozinha**. A tela do balcão muda em uma terça de dezembro porque o fornecedor publicou.

Três perguntas mostram o que se está alugando de verdade:

1. **Quem escolhe o dia da mudança?** Pergunte se existe aviso, ambiente de teste e prazo para adiar.
2. **O que acontece com um pedido que só nós temos?** Vai para uma lista pública, vira projeto pago ou não existe.
3. **Quem vê o nosso dado, e onde?** A resposta alimenta a porta de privacidade.

## Cinco perguntas da NAV aplicadas ao balcão
Para distribuir seus sistemas entre os cinco modelos, a NAV olhou cinco fatores: o quanto a necessidade é única, se o sistema resolve uma tarefa central, a criticidade, a complexidade e se usa tecnologias que a casa quer manter. Quanto mais fortes, maior a razão para trazer para dentro. Peças prontas e serviços alugados seriam usados sempre que possível no restante [@lassenius2025, p. 22].

| Fator | Trocas da Caminho | Aponta para |
|---|---|---|
| Necessidade única? | Não; Bento respondeu "nada" | comprar ou alugar |
| Tarefa central? | Importa, e não é por isso que a cliente escolhe a loja | comprar ou alugar |
| Crítico? | Aos sábados e no Natal, sim | exigir disponibilidade de quem fornecer |
| Complexo? | Pouco, com uma exceção: a ligação com o estoque | manter essa ligação em casa |
| Tecnologia que se quer manter? | A API do estoque é da casa | manter essa ligação em casa |

As respostas são do caso fictício. O interessante é a quarta e a quinta linha: elas não apontam para o sistema, e sim para **um pedaço** dele.

## Encomendar: de quem é o programa que a contratada escreveu?
A tabela de arranjos deixou uma célula aberta: no sistema encomendado, quem pode mudar "depende do contrato". No Brasil, há uma regra para quando o contrato se cala. A Lei 9.609, de 1998, diz que, salvo estipulação em contrário, os direitos sobre o programa desenvolvido durante o contrato, quando o desenvolvimento é o objeto dele, pertencem a quem contratou [@lei9609, art. 4º].

É um bom começo e não resolve o problema prático. Ter o direito sobre um programa é diferente de conseguir mudá-lo. Falta receber o código, com o histórico. Falta conseguir montar e publicar sem a contratada. E falta saber o que ela já trouxe de casa: bibliotecas e peças dela, usadas em muitos clientes, costumam ficar fora do acordo. Três perguntas no primeiro mês valem mais do que uma cláusula bonita no último:

- O código vive em um repositório nosso desde o primeiro dia?
- Alguém daqui já publicou uma versão sozinho?
- Qual é a lista do que não é nosso?

A redação de cláusulas é de [aula:clausulas], e a leitura de um contrato real é trabalho de advogada.

## O que precisa continuar em casa quando se compra
Fine e Whitney desenharam uma escada de habilidades. No alto ficam as que qualquer pessoa que compra precisa ter. Descendo, aparecem as que exigem cada vez mais conhecimento da coisa em si [@fine1996, p. 17-18]. Traduzida para software, ela mostra em que degrau a sua equipe está.

```svg alt="Escada com nove habilidades, de achar quem forneça até fazer em casa; as quatro primeiras são o mínimo para comprar" legenda="Cada degrau exige mais conhecimento da coisa comprada. As barras azuis são o mínimo para comprar bem. Quanto mais abaixo a equipe chega, mais curto é o caminho de volta. Adaptada de Fine e Whitney."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="14" width="170" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="14" width="5" height="22" fill="#6aaeff"/><text x="26" y="30" font-size="15" text-anchor="start" fill="#e6edf3">achar quem forneça</text><rect x="12" y="41" width="194" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="41" width="5" height="22" fill="#6aaeff"/><text x="26" y="57" font-size="15" text-anchor="start" fill="#e6edf3">escrever o que precisa</text><rect x="12" y="68" width="218" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="68" width="5" height="22" fill="#6aaeff"/><text x="26" y="84" font-size="15" text-anchor="start" fill="#e6edf3">comparar propostas</text><rect x="12" y="95" width="242" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="95" width="5" height="22" fill="#6aaeff"/><text x="26" y="111" font-size="15" text-anchor="start" fill="#e6edf3">verificar o que chegou</text><rect x="12" y="122" width="266" height="22" rx="4" fill="#facc15" opacity=".28"/><rect x="12" y="122" width="5" height="22" fill="#facc15"/><text x="26" y="138" font-size="15" text-anchor="start" fill="#e6edf3">melhorar a proposta</text><rect x="12" y="149" width="290" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="149" width="5" height="22" fill="#34d399"/><text x="26" y="165" font-size="15" text-anchor="start" fill="#e6edf3">ajudar na técnica</text><rect x="12" y="176" width="314" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="176" width="5" height="22" fill="#34d399"/><text x="26" y="192" font-size="15" text-anchor="start" fill="#e6edf3">ajudar na operação</text><rect x="12" y="203" width="338" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="203" width="5" height="22" fill="#34d399"/><text x="26" y="219" font-size="15" text-anchor="start" fill="#e6edf3">melhorar depois</text><rect x="12" y="230" width="362" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="230" width="5" height="22" fill="#34d399"/><text x="26" y="246" font-size="15" text-anchor="start" fill="#e6edf3">fazer em casa</text><text x="392" y="30" font-size="15" text-anchor="end" fill="#6aaeff">mínimo para</text><text x="392" y="49" font-size="15" text-anchor="end" fill="#6aaeff">comprar bem</text><text x="392" y="278" font-size="15" text-anchor="end" fill="#34d399">dá para voltar a fazer</text></svg>
```

A aplicação à Caminho é desta aula. A equipe de duas pessoas consegue os quatro primeiros degraus: achar quem forneça, escrever o que precisa, comparar respostas e verificar o que chegou. Consegue o quinto, melhorar a proposta, na parte do estoque. Não consegue ajudar o fornecedor tecnicamente, e não precisa. Em pagamentos, ela só chega ao terceiro, e isso é um risco que vale escrever.

A escada também mostra como se perde o caminho de volta. Ninguém decide esquecer. A pessoa que escrevia requisitos sai, a vaga vira uma assinatura de serviço, e dois anos depois a especificação é escrita pelo próprio fornecedor. O sinal mais simples de vigiar: **quem escreveu o último pedido de mudança, nós ou eles?**

## Uma decisão por peça
Bento e Otávio separaram o sistema em peças e discutiram uma por uma.

```svg alt="Cinco peças do sistema de trocas: telas do balcão, comprar; regras, configurar; ligação com o estoque, construir; devolver o dinheiro, usar o que existe; relatório, construir pequeno" legenda="Azul é do fornecedor, verde é da casa, roxo já existia. A equipe própria fica nas duas peças verdes, e não no sistema inteiro."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="14" y="16" width="176" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="102.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">telas do balcão</text><text x="102.0" y="56" font-size="15" text-anchor="middle" fill="#6aaeff">comprar</text><rect x="210" y="16" width="176" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="298.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">regras de troca</text><text x="298.0" y="56" font-size="15" text-anchor="middle" fill="#6aaeff">configurar</text><rect x="112" y="108" width="176" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="129" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">ligação c/ estoque</text><text x="200.0" y="148" font-size="15" text-anchor="middle" fill="#34d399">construir</text><rect x="14" y="200" width="176" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="102.0" y="221" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">devolver o dinheiro</text><text x="102.0" y="240" font-size="15" text-anchor="middle" fill="#c084fc">usar o que existe</text><rect x="210" y="200" width="176" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="298.0" y="221" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">relatório compras</text><text x="298.0" y="240" font-size="15" text-anchor="middle" fill="#34d399">construir pequeno</text><path d="M190 41L210 41" stroke="#94a3b8" stroke-width="2.5"/><path d="M120 66L160 108" stroke="#94a3b8" stroke-width="2.5"/><path d="M170 158L120 200" stroke="#94a3b8" stroke-width="2.5"/><path d="M230 158L280 200" stroke="#94a3b8" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M120 66L160 108"/></circle></svg>
```

| Peça | Origem | Motivo |
|---|---|---|
| Registro da troca e telas do balcão | Comprar | Toda loja faz igual |
| Regras da política de troca | Configurar no produto | Prazo e motivo mudam; o formato é comum |
| Ligação com o estoque | Construir | É o lugar onde a rede é diferente de verdade |
| Devolução do dinheiro | Usar o serviço de pagamento que já existe | Regulado, e erro custa caro |
| Relatório para as compras | Construir pequeno, sobre dados exportados | Pergunta própria, vida curta |

A decisão de comprar continua de pé, e agora se sabe onde fica a equipe de duas pessoas: na ligação com o estoque. Klotz descreve o mesmo movimento em escala maior. Em vez de trocar a plataforma inteira, a empresa mantém a base comprada e constrói os módulos em que é diferente [@klotz2026, p. 12]. O risco desse desenho é fingir fronteira onde não há. Se a tela do balcão precisa perguntar ao estoque dez vezes por troca, a passagem é grossa, e o corte está no lugar errado.

## A menor peça também pede uma origem: o relatório das compras
Na tabela da Caminho, a última linha diz "construir pequeno". Peças pequenas recebem pouca discussão, e são elas que ficam anos no ar sem dona. Vale abrir esta.

Lara cuida das compras. Ela quer saber **por que as devoluções sobem**: o tamanho veio errado, a costura abriu, a foto enganou. O produto comprado já traz um painel, que mostra totais por loja e por semana. Não separa causas nem deixa escrever uma observação. Bento oferece um aplicativo próprio, com as causas calculadas e um campo de comentário. Os valores são inventados.

| Opção | Custo por mês | Ganha | Perde |
|---|---|---|---|
| Só o painel do produto | 0 | Está no ar hoje | Lara vê a subida e não sabe o motivo |
| Aplicativo ligado o tempo todo | 310 | Causas e comentários a qualquer hora | Paga 720 horas por mês para uma leitura de segunda-feira |
| Aplicativo aberto na segunda e na terça, em horário de trabalho; painel no resto do tempo | 35 | Causas na hora em que se decide | Duas telas para manter, e uma delas às vezes fechada |
| Os dois, cada um com o seu cálculo | 310 | Cada área fica com a sua | Dois totais de devolução para a mesma semana |

A quarta opção raramente é proposta em voz alta. Ela acontece, quando as duas telas nascem em meses diferentes. Por isso a primeira decisão de Bento e Lara não é sobre a tela: **uma conta só, publicada em um lugar, e as telas leem dali**. Com ela, a escolha da tela fica barata de desfazer. O mesmo recurso, com outra cena, aparece em [aula:reversivel].

Escolheram a terceira. O ritmo da decisão definiu a hospedagem: as compras são fechadas na terça, e na quinta ninguém precisa das causas. Para os dias em que o aplicativo está fechado, um resumo de cinco linhas sai por mensagem.

### O que Bento não disse, e o que Lara notou
Bento perdeu a disputa pelo sistema inteiro. Este aplicativo é o que sobrou para ele construir, e a equipe tem duas pessoas. Ele defende a ideia com argumentos bons e fala um pouco rápido demais. Lara percebe, e tem o próprio interesse: se elogiar demais, vira a única usuária de uma ferramenta que não sabe manter. Otávio, que paga a hospedagem, ouve "aplicativo" e pensa em mais um sistema para sempre.

A conversa muda quando Lara pergunta: "como a gente vai saber que pode desligar?". Escrevem na mesma hora:

- **Fica** se, em quatro meses, pelo menos três pedidos a fornecedores tiverem mudado por causa de uma causa mostrada ali.
- **Sai** se as pessoas só olharem o total. Nesse caso, o painel do produto responde.
- **Quem conta:** Lara anota os pedidos. **Quem decide:** Otávio, em maio, e não Bento.

A prática da autora é escrever o **critério de aposentadoria no dia em que a peça nasce**. Combinar antes um mínimo a atingir ficou entre as três técnicas mais eficazes de um experimento sobre largar projetos que vão mal [@simonson1992]. E a última linha tem outro apoio. Mark Keil e Daniel Robey entrevistaram 42 auditores de sistemas sobre projetos em apuros. Na maioria dos casos, quem fez a organização mudar de rumo foi alguém como uma gerente sênior, a auditoria interna ou uma consultoria de fora. Nenhum fator virava o jogo sempre [@keil1999]. Lemos os dois resumos. O segundo ouviu só auditores, que tendem a lembrar do papel da auditoria, e trata de projetos grandes. Para um aplicativo pequeno, a lição que sobra é modesta: não peça a quem construiu que seja a única pessoa a decidir o fim.

O arranjo tem um custo humano. Bento trabalhará quatro meses em algo que pode acabar. Otávio diz isso a ele antes, e não em maio: "se sair, não foi trabalho perdido. Vamos saber quais causas importam, e isso entra no pedido ao fornecedor do produto".

::: exercicio Dê uma origem e um fim a uma peça pequena
O refeitório de uma empresa quer avisar quando a fila está curta. As opções: um cartaz com os horários mais vazios, um aplicativo com câmera, um formulário que o caixa preenche. Escolha a origem, diga em que horas ela precisa funcionar e escreva o critério de aposentadoria.
:::
::: solucao
Uma resposta defensável começa pelo cartaz, com a contagem de duas semanas. Custa uma tarde, e a fila só importa das 11h30 às 14h. Se o cartaz não mudar os horários em um mês, o formulário entra por mais um, só nesse intervalo. A câmera fica de fora: grava pessoas para responder a uma pergunta que uma contagem resolve. Aposentadoria: "sai se a espera do meio-dia não cair de 12 para 8 minutos em dois meses. Quem mede é o caixa; quem decide é a gerente do refeitório".

**Correção, de 0 a 5.** A origem segue o tamanho da pergunta (1). O horário vem da decisão (1). O critério tem número e data (2). Quem decide o fim não é quem construiu (1).
:::

**Um degrau acima.** Quem é principal mantém uma lista das peças pequenas, com a data em que cada uma deveria ter saído. Uma diretora lê nessa lista outra coisa: por que uma pessoa boa precisa de um aplicativo próprio para ter algo seu? Talvez falte a Bento um pedaço do sistema em que a contribuição dele apareça, e isso se resolve em outra conversa.

## A origem certa de hoje pode ser a errada em três anos
A escolha tem idade. A Toyota desenvolvia e fabricava praticamente todos os seus motores, projetava os câmbios e terceirizava 70% da produção deles, e dependia de fornecedores para a eletrônica inteira. Quando a eletrônica cresceu em valor e em importância no carro, ela começou a trazer esse saber para dentro [@fine1996, p. 15-16]. A NAV fez o movimento oposto em uma parte da carteira: sistemas centrais presos a tecnologia antiga ou perto do fim ficaram com os fornecedores, porque não compensava aprender a cuidar deles [@lassenius2025, p. 22].

Uma sequência comum em organizações pequenas, na leitura desta aula, é alugar para aprender, comprar ou construir quando a necessidade ficar clara e voltar a alugar quando a coisa virar comum. Ela só funciona se duas condições forem cuidadas desde o começo: os dados saem inteiros, e alguém anota o que se aprendeu com o serviço alugado. Sem a primeira, a sequência trava. Sem a segunda, a empresa constrói uma cópia do serviço que queria abandonar.

Por isso o registro de decisão pede um evento, e não só uma data. "Reler quando a troca virar diferencial" é bom. "Reler se mais de 10% das trocas saírem da regra do produto" é melhor, porque alguém consegue contar.

# quebre
## Um bilhão de dólares para comprar pronto e mudar tudo
O caso mais instrutivo sobre comprar terminou em uma subcomissão do Senado dos Estados Unidos. Entre 2004 e 2012, a Força Aérea tentou trocar centenas de sistemas antigos de logística por um produto comercial integrado. Gastou 1,1 bilhão de dólares, e nada entrou em uso. No cancelamento, estimava-se que mais 1 bilhão entregaria um quarto do que se queria no começo [@senado2014, p. 1 e 8].

A decisão de comprar tinha um bom motivo. O produto já trazia práticas testadas, e a expectativa era reduzir a necessidade de adaptação. Em 2006, a estratégia do programa dizia isso com todas as letras: **não modificar o software comercial**, testar bastante, ter uma governança só e cuidar da mudança com as pessoas. Na autópsia de 2012, a própria Força Aérea concluiu que o programa tinha feito o oposto nos quatro itens [@senado2014, p. 2 e 10-11].

O que houve entre um documento e o outro? Quando a empresa contratada propunha mudar o processo para caber no produto, o pessoal pedia para mudar o produto. O relatório acrescenta seis gerentes de programa em oito anos, treinamento ruim e risco identificado em 2004 que ninguém tratou [@senado2014, p. 2-3 e 9]. Há também um erro de compra pura: a licitação não distinguia software **integrado** de software **integrável**. Chegaram três peças que ainda não funcionavam juntas, e dois anos se foram tentando uni-las [@senado2014, p. 6].

Uma ressalva sobre a fonte. O relatório é de uma investigação política e se apoia bastante na versão da empresa contratada, que tinha interesse em mostrar o cliente como resistente. "Resistência cultural" é um diagnóstico confortável para quem vendeu. A pergunta que o texto deixa sem resposta é se as pessoas da base tinham razão em alguma recusa. Quem conserta avião sabe coisas que o produto não sabe.

O que levar: **comprar é uma decisão sobre o seu processo**. Se a organização não aceita mudar o jeito de trabalhar, ela não está comprando. Está construindo em cima do código de outra empresa, no lugar mais caro que existe. E a regra "não modificar" escrita em um documento não vale nada se ninguém tem poder para dizer não ao quinquagésimo pedido razoável.

## Uma agência que trouxe tudo de volta, e o que o balanço mostrou
A NAV administra um terço do orçamento do Estado norueguês. Nasceu em 2006 com cerca de 300 sistemas e 600 contratos, e decidiu entregar a fornecedores o desenvolvimento da maioria. A justificativa era que o melhor conhecimento está no mercado, e que não caberia a ela competir por ele. A escolha foi feita pela área de tecnologia e **não foi tratada como estratégica** na época [@lassenius2025, p. 7-8].

Dez anos depois, começou o caminho contrário. O motivo declarado era custo. Junto vinham a falta de controle, a lentidão e uma queixa recorrente: a discussão sobre o que era defeito, já pago, e o que era mudança, cobrada à parte. Trocar de fornecedor também saía caro, porque o conhecimento se acumulava neles, e não na agência [@lassenius2025, p. 17-18]. Em cerca de três anos, a maior parte voltou para casa. As pessoas que desenvolviam foram de 90 para 309 [@lassenius2025, p. 25].

O resultado é uma lição sobre honestidade de balanço:

| O que se esperava | O que se mediu |
|---|---|
| Gastar menos | O gasto total com pessoal de tecnologia ficou parecido |
| "O dobro pela metade do preço" | Não havia dado de produtividade, nem antes nem depois |
| Mais trabalho feito | De 1.400 para 1.750 pessoas-ano, com o mesmo dinheiro |
| Entregar mais rápido | De quatro versões grandes por ano para publicação contínua |
| Usar mais serviços alugados | Não aconteceu; havia otimismo demais em 2016 |

As linhas vêm do estudo [@lassenius2025, p. 38-41]. O custo médio de uma pessoa-ano caiu de 1,8 para 1,1 milhão de coroas. O artigo fala em 34%; com os valores arredondados que ele mostra, a conta dá 39%. A diferença deve vir do arredondamento, e citamos os dois.

Três cuidados antes de usar o caso como bandeira. Uma das autoras trabalhava na agência durante a pesquisa. As 61 pessoas entrevistadas eram, na maioria, participantes da mudança, e os próprios autores avisam que o retrato pode estar idealizado [@lassenius2025, p. 12 e 51-52]. E tudo aconteceu junto com a adoção de um jeito novo de trabalhar, então ninguém consegue dizer quanto da velocidade veio de trazer para casa. Os contratos de quatro anos foram respeitados até o fim, e os fornecedores ajudaram na passagem, pagos por isso. Sem essa colaboração, talvez a história fosse outra.

A revisão de literatura dos mesmos autores achou um caso só de retorno fracassado, e eles suspeitam que fracassos não sejam publicados [@lassenius2025, p. 4].

## Construído por trinta anos, trocado por um produto, e agora?
O caso inverso também existe. O departamento que cuida de ex-combatentes nos Estados Unidos usa há mais de trinta anos um prontuário eletrônico tecnicamente complexo, caro de manter e ruim para trocar dados com outros serviços. Três tentativas de substituí-lo desde 2001 não deram certo. A quarta, de 2017, foi comprar o mesmo produto comercial escolhido pelas forças armadas, para que os dados de uma pessoa vivessem em um sistema só [@gao2025, p. 1 e 5-6].

O motivo é bom, e nenhuma soma de notas o capturaria: a integração com um vizinho específico. A execução foi difícil. O sistema entrou em cinco hospitais entre 2020 e 2022, e a implantação parou em abril de 2023, por segurança de pacientes e queixas de quem usa. Até meados de 2024 havia 12,7 bilhões de dólares comprometidos. Uma estimativa independente de 2022 falava em 49,8 bilhões para a vida toda, e o órgão de controle cobrava a atualização desse número. Segundo a página de destaques do relatório, em setembro de 2024, 75% de 1.670 pessoas usuárias discordavam de que o sistema novo as tornasse tão eficientes quanto possível [@gao2025, p. 6-9].

O que não dá para concluir: que o sistema antigo era melhor escolha. Ninguém mediu o mundo em que ele continuou. O relatório cobre os cinco primeiros hospitais e registra melhora desde 2022. Em dezembro de 2024, o departamento anunciou a retomada, com quatro unidades previstas para meados de 2026 [@gao2025, p. 9]. Não verificamos o que aconteceu depois. O que dá para concluir é modesto e útil. **Um sistema feito em casa por décadas guarda milhares de decisões que ninguém escreveu.** Quem compara o produto novo com a lista de funções do antigo compara duas listas, e não dois trabalhos.

## O quarto caminho: usar o sistema da vizinha
A Universidade Federal da Paraíba tinha sistemas antigos, frágeis e sem quem os entendesse. Por volta de 2010, a equipe estudou duas saídas: desenvolver ou adotar um sistema bem-sucedido de outra instituição. Visitou a Universidade Federal do Rio Grande do Norte, que tinha escrito o seu, estimou o custo de desenvolver com base em médias de mercado e concluiu que adotar era bem mais viável em dinheiro. O acordo de cooperação saiu em novembro de 2010 [@araujo2013, p. 48-49].

É uma origem que os três verbos não alcançam. Quem escreve é uma igual, com os mesmos problemas e sem interesse em vender. O código vem junto, então dá para mudar. E dá para mudar **demais**, como a parte anterior mostrou com a junção de versões.

A fonte é um relato do próprio analista que participou da implantação, sem comparação com o caminho não escolhido. Serve para mostrar que a opção existe e onde ela dói.

No governo federal brasileiro, procurar essa opção é obrigação. A Instrução Normativa 94, de 2022, manda que o estudo preliminar compare soluções observando o que outros órgãos com necessidade parecida adotaram, as alternativas de mercado, os softwares públicos disponíveis, os diferentes modelos de prestação e a possibilidade de adquirir como bem ou contratar como serviço. As soluções inviáveis ficam registradas [@in94, art. 11]. É, em linguagem de norma, o que esta aula defende: abra a lista antes de abrir a planilha, e guarde o motivo de cada recusa. Lemos o texto publicado no portal do governo; confira se houve alteração antes de usar.

## Nove a sete: quem decidiu ficou satisfeito?
Kai Petersen e colegas reuniram 22 casos da indústria em que se escolheu a origem de uma parte do software. A decisão final foi vista como negativa em nove, positiva em sete e neutra nos demais. O estudo também notou que os métodos publicados para essa escolha são quase todos de otimização, com respostas determinadas, e que os processos usados para decisões de arquitetura em grupo pareciam servir melhor [@petersen2018].

O que os nove querem dizer? Menos do que parece. "Vista como negativa" é percepção, medida depois, por quem viveu o resultado. São 22 casos escolhidos, e não sorteados. E ninguém sabe se as outras opções teriam sido melhores. Mesmo assim, o placar derruba uma expectativa comum: a de que uma decisão com método costuma terminar bem.

A observação sobre os métodos tem consequência prática. A planilha com pesos parte do princípio de que as opções estão dadas, as notas são conhecidas e falta calcular. Nos casos reais, as opções mudam durante a conversa. Foi o que aconteceu na Caminho quando alguém perguntou "e se o fornecedor trouxer a prova?".

## Vinte anos de terceirização estudada, e o que ela explica
A pesquisa sobre entregar tecnologia a terceiros é grande. Mary Lacity e colegas reuniram 164 artigos empíricos publicados entre 1992 e 2010 e codificaram 741 relações entre causas e efeitos. Saíram dois modelos separados. Um explica a **decisão**: motivos, características da troca, da empresa e as influências que ela sofre. O outro explica o **resultado**: capacidades de quem contrata e de quem fornece, características da relação, contrato e a forma como se decidiu [@lacity2010].

Repare no que muda de um para o outro. As capacidades dos dois lados e a qualidade da relação aparecem no resultado. A leitura desta aula: gasta-se quase toda a energia na escolha e quase nenhuma em quem vai conduzir a relação depois. Lemos o resumo, que não traz tamanhos de efeito, e o período termina antes dos serviços alugados de hoje.

## A decisão que passou a ser tomada dentro do editor
Há uma mudança recente que poucas empresas perceberam. Quando uma ferramenta de programação com inteligência artificial recebe um pedido, ela decide sozinha se escreve a função ou se traz uma biblioteca pronta. É construir ou comprar, em miniatura, centenas de vezes por semana, muitas vezes sem avisar.

Um protocolo de pesquisa registrado em 2026 para estudar isso reúne o que já foi observado: em uma análise de 2.430 pedidos, a ferramenta construiu solução própria em 12% dos casos, e a biblioteca preferida mudou de uma versão do modelo para outra [@lulla2026, p. 2]. O protocolo ainda não tem resultados. Ele vai testar quais instruções conseguem conduzir essas escolhas.

Enquanto o resultado não vem, a precaução é barata: a lista de componentes que entram no sistema precisa de dono e de revisão, venha a escolha de gente ou de máquina.

## Um país também decide se constrói, e a resposta dele é plural
Uma escolha recente mostra a mesma estrutura em outro tamanho. Governos se perguntam se devem comprar acesso a modelos de linguagem, normalmente de empresas estrangeiras, ou construir os seus. Um grupo que inclui pessoas à frente dos modelos públicos de Singapura e da Suíça escreveu um guia para essa decisão [@lu2026, p. 1].

Três pontos do texto servem a qualquer empresa. O primeiro: entre comprar e construir há uma escala, e não um muro. Vai de usar uma interface alheia, passa por hospedar um modelo licenciado ou ajustar um modelo aberto e chega a treinar do zero, com custo e autonomia crescendo juntos [@lu2026, p. 4-5]. O segundo: construir quer dizer ter **controle sobre a evolução**, e não executar tudo com as próprias mãos. Pode ser feito por universidade, laboratório ou empresa controlada [@lu2026, p. 4]. O terceiro: nos dois países, o modelo próprio convive com modelos comprados, usados no que é comum ou pouco sensível [@lu2026, p. 16].

O interesse de quem escreve está à vista. Quem construiu conta por que construir fazia sentido. A motivação que o texto dá para Singapura é formar capacidade, o que bate com Fine e Whitney: às vezes se constrói para continuar sabendo, e o produto é o saber. Se for esse o motivo, escreva-o assim no registro, porque o sistema será cobrado por outra régua. Contratar inteligência artificial tem aula própria em [aula:fornia].

## Quem recomenda ganha com a resposta
Procure o interesse de cada voz. A consultoria que implanta produtos escreve sobre os riscos de construir. A que aluga gente escreve sobre os riscos do produto. Um dos artigos recentes sobre o tema, com um método de apoio à decisão, é de quatro pessoas da Accenture, que vende os dois lados, e o ilustra com um único caso [@misra2026, p. 1-2]. O framework de uma dissertação finlandesa de 2026, sobre construir ou comprar agentes de venda, nasceu em uma consultoria e foi validado em uma oficina [@nurmi2026]. Isso não os torna falsos. Torna obrigatório perguntar o que não entrou.

Dentro de casa também há interesse. Quem programa prefere construir, quem opera prefere que outra pessoa opere, quem responde pelo orçamento prefere a linha que cabe neste ano. Na reunião da Caminho, cada pessoa protegia algo legítimo. O método serve para pôr esses interesses na mesa, e não para fingir que ninguém os tem.

E há quem pague sem estar na sala. Na volta da NAV, pessoas em funções de ligação com os fornecedores ficaram sem lugar. Uma liderança contou que muita gente ficou meses sem função, frustrada. Com a saída delas, a agência perdeu conhecimento do negócio [@lassenius2025, p. 27]. No departamento de ex-combatentes, quem pagou foi quem atende. Uma linha do registro de decisão deveria ter este título: **quem trabalha diferente na segunda-feira, e quem perguntou a essas pessoas**.

# agora
## O registro da decisão, preenchido
Uma escolha de origem dura mais do que a memória de quem a fez. O modelo abaixo cabe em uma página. Está preenchido com a Caminho e serve de base para o seu.

| Campo | Decisão da Caminho |
|---|---|
| Problema, sem citar solução | Aos sábados, a fila de trocas dobra, e o caderno não responde quem trocou o quê |
| Decisão imprevista que não entregamos | Aceitar ou recusar uma troca fora da regra |
| Portas | Apagar dados quando pedido, com teste nosso. Só esta |
| Opções examinadas | Construir, comprar e operar, alugar, aderir ao sistema de outra rede |
| Fora, e por quê | Alugar: sem prova de exclusão. Aderir: nenhuma rede parecida aceitou conversar |
| Origem por peça | Balcão comprado; ligação com estoque construída; pagamento no serviço atual |
| O que não vamos modificar | O código do produto. Quem pode abrir exceção: Bento, com motivo escrito |
| Quem trabalha diferente | Atendentes do balcão; duas ouvidas antes da escolha, outras seis no piloto |
| O que faria voltar atrás | Teste de exclusão aceito; troca virar diferencial; perder as duas pessoas que operam |
| Data de releitura | Fevereiro, depois das trocas de Natal |

O quinto campo é o que mais economiza tempo depois. Em um ano alguém perguntará por que não alugaram, e a resposta estará ali, com a condição que a mudaria. Registros desse tipo têm aula própria em [aula:adr].

## Noventa minutos para uma decisão deste tamanho
Os tempos são sugestão da aula.

1. **Dez minutos sem solução na mesa.** Cada pessoa escreve o problema em uma frase, sem citar produto. Se as frases discordam, a reunião é sobre isso.
2. **Dez minutos para abrir a lista.** Leia a tabela de arranjos do começo desta aula e pergunte de cada um: "existe aqui?".
3. **Quinze minutos para as portas.** No máximo três. Cada uma com origem, teste e dono.
4. **Quinze minutos para cortar em peças.** Desenhe o que passa entre elas. Setas grossas não se cortam.
5. **Vinte minutos para comparar**, peça por peça, só o que passou.
6. **Dez minutos de defesa trocada.** Quem prefere construir argumenta por comprar, e o contrário. O argumento que ninguém consegue defender com sinceridade é fraco.
7. **Dez minutos para escrever** o registro, com as recusas e a data de releitura.

Uma decisão pequena e reversível não merece noventa minutos. Se trocar depois custa uma semana, escolha e siga.

## Quando a equipe inteira é você
Muita gente decide origem de sistema sozinha, entre um chamado e outro. Uma versão honesta para esse tamanho cabe em quatro linhas.

1. **Alugue ou use pronto por padrão.** Sua hora é o recurso mais escasso, e operar custa horas toda semana, inclusive nas férias.
2. **Uma porta só:** consigo tirar meus dados em um arquivo que outro programa abre? Teste hoje, com os dados de verdade.
3. **Construa só a cola.** Um pequeno programa que leva dados de um serviço ao outro é seu, cabe na cabeça e pode ser jogado fora.
4. **Escreva onde estão as senhas, o contrato e a cola.** A pessoa que vai precisar disso não é você.

O argumento contra construir, aqui, não é técnico. É que não existe segunda pessoa.

## Uma conversa com quem perdeu
Bento queria construir e ouviu não. A decisão está certa, e a relação com ele também importa: é ele quem vai operar o produto. Compare duas conversas.

**A que fecha a porta.** "A gente já decidiu, os números foram claros." Os números foram 3,25 e 2,45, e Bento sabe que as notas de controle e rapidez foram escolhidas por pessoas.

**A que deixa trabalho.** "Você tinha razão em uma coisa: a ligação com o estoque é nossa e vai ser construída. Quero que você cuide dela. E quero que você escreva o que faria a gente rever a compra. Se esse dia chegar, a discussão começa do seu papel." Bento sai com uma parte do que queria, e a empresa sai com a condição de retorno escrita pela pessoa mais motivada a vigiá-la.

O mesmo vale para o fornecedor recusado. Diga qual porta faltou e o que a abriria. É justo, custa um e-mail, e mantém uma alternativa viva para a próxima renovação.

## Exercícios
::: exercicio 1. Classifique sem usar os três verbos
Uma clínica usa um programa de agenda de código aberto, instalado e atualizado por uma empresa contratada. A clínica pediu uma tela nova, e a empresa a escreveu. Responda às quatro perguntas da definição. Quem fica em apuros se a empresa fechar?
:::

::: solucao
Quem escreve: a comunidade, mais a empresa na tela nova. Quem opera: a contratada. Quem pode mudar: qualquer pessoa com acesso ao código, o que na prática quer dizer a contratada, porque a clínica não programa. Quem mais usa: outras clínicas, menos a tela nova.

Se a empresa fechar, o programa continua existindo e outra pode assumir. A tela nova depende de a clínica ter o código dela e o direito de usá-lo. A pergunta que faltou no contrato é essa. Código aberto muda **quem pode** mudar. Não garante **quem sabe**.
:::

::: exercicio 2. O peso que imitaria a porta
Uma escola compara sistemas com notas de 0 a 10. Na exigência de funcionar com leitor de tela, 7 ou mais passa. As notas são inteiras. Que peso mínimo faria a soma nunca preferir um reprovado? E se só existirem três níveis de nota, 0, 5 e 10, com 5 reprovando?
:::

::: solucao
Primeiro caso: $b-a=10$ e $d=1$, porque 6 reprova e 7 passa. O peso é $10/11 \approx 91\%$.

Segundo caso: $d=5$, da reprovada 5 para a aprovada 10. O peso é $10/15 \approx 67\%$. Escala mais grossa exige peso menor, e mesmo assim sobra um terço para todo o resto. A conclusão não muda: ponha a exigência fora da soma.
:::

::: exercicio 3. Quantas portas a lista aguenta
Quatro fornecedores, e cada um passa em cada exigência com chance de 90%, de modo independente. Com quantas exigências a chance de não sobrar ninguém passa de 10%? A hipótese de independência torna o resultado pessimista ou otimista?
:::

::: solucao
Procure o menor $k$ com $(1-0{,}9^k)^4 > 0{,}10$. A raiz quarta de 0,10 é 0,562, então é preciso $0{,}9^k < 0{,}438$. Com $k=7$, $0{,}9^7=0{,}478$ e a chance é 7,4%. Com $k=8$, $0{,}9^8=0{,}430$ e a chance é 10,5%. A resposta é **oito**.

Se as aprovações andam juntas, quem passa em uma tende a passar nas outras. Fica mais provável que ao menos um passe em tudo. A independência é, neste caso, pessimista. O contrário também existe: uma exigência de instalação própria e outra de operação pelo fornecedor quase se excluem, e aí a conta é otimista.
:::

::: exercicio 4. A ferramenta que dobra a velocidade
Um sistema custaria 2 milhões ao longo de oito anos se construído, dos quais 25% para escrever. Alugado, custaria 1,8 milhão no mesmo período. A equipe diz que, com ferramentas novas, entrega o dobro de tarefas ao escrever. A comparação vira? E se o ganho também alcançar um terço do custo restante, com a mesma intensidade?
:::

::: solucao
Escrever custa 0,5 milhão. Com o dobro de velocidade, cai para 0,25. O total vai a 1,75 milhão, abaixo de 1,8. A comparação vira por 0,05 milhão, ou 3%, bem menos do que a incerteza das estimativas. Diga "empate".

No segundo caso, um terço de 1,5 milhão é 0,5, que cai para 0,25. O total vai a 1,5 milhão, com 0,3 de vantagem. O que decide é uma suposição sobre manutenção, e não a velocidade de escrever. É sobre ela que vale fazer um piloto. E falta perguntar se o fornecedor, com as mesmas ferramentas, vai baixar o preço.
:::

::: exercicio 5. Onde passar a tesoura
Um sistema tem três partes. Entre A e B passam 4 tipos de mensagem, estáveis há dois anos. Entre B e C passam 30 tipos, e 12 mudaram no último trimestre. O mercado oferece um produto que faz B, um que faz A e um que faz B e C juntos. Só uma compra cabe no orçamento. O que você recomenda examinar primeiro, e por quê?
:::

::: solucao
A fronteira entre B e C é grossa e muda muito. Comprar B sozinho põe um contrato bem em cima dela, e cada mudança vira negociação. É a pior das três, na lógica de Baldwin.

Comprar A corta na passagem fina. Comprar B e C juntos também: a única fronteira que sobra é a mesma passagem fina, do outro lado. Entre as duas, o critério deixa de ser a fronteira e passa a ser o resto: onde a organização é diferente, onde dói mais hoje, qual produto passa nas portas. Uma ressalva: 30 tipos de mensagem podem ser sinal de que B e C são um módulo só que alguém separou por engano. Se for isso, redesenhar pode render mais do que comprar.
:::

## Caso de qualificação: a central de vagas da Rede Umbu
A Rede Umbu, fictícia, reúne 60 creches comunitárias. Quer um sistema de fila de vagas. A lei municipal define os critérios de prioridade, e a câmara os mudou três vezes em quatro anos. Os números são inventados.

| Fato | Construir | Comprar e operar | Alugar |
|---|---|---|---|
| Custo em seis anos | 3,1 milhões | 2,4 milhões | 1,9 milhão |
| Pronto em | 14 meses | 6 meses | 2 meses |
| Mudar um critério de prioridade | 2 semanas | 2 meses e pago à parte | "no próximo ciclo", sem data |
| Mostra por que uma criança passou à frente | sim, se for feito assim | relatório parcial | não mostra |
| Equipe hoje | 2 pessoas, uma sai em março | igual | igual |

Mais três fatos. O próximo período de matrícula abre em cinco meses. Uma cooperativa de creches de outra cidade tem um sistema próprio e aceita ceder o código, sem suporte. E a defensoria pública já pediu, duas vezes, explicação sobre a ordem da fila.

::: exercicio 6. Recomende e defenda
Escreva uma recomendação de até uma página. Diga quais são as portas, como corta o sistema, que origem cada peça tem, o que acontece daqui a cinco meses, o que faria você mudar de ideia e que informação falta.
:::

::: solucao Solução comentada
Não há resposta única. Uma defensável segue abaixo.

**Porta.** Explicar a ordem da fila. Famílias têm direito a entender por que esperam, e a defensoria já perguntou. Alugar sai enquanto não mostrar isso. "Mudar critério em tempo compatível com a lei" é a segunda porta, com um limite: antes do período de matrícula seguinte à mudança. "Estar pronto em cinco meses" **não** é porta. É desejo forte, com alternativa: abrir o período com o processo atual, reforçado.

**Corte.** A regra de prioridade é a parte específica, instável e que precisa ser explicada. Cadastro de famílias, documentos e avisos são iguais em qualquer rede. O corte passa entre a regra e o resto. O que cruza é pouco: a lista de crianças com seus dados de prioridade, e a lista ordenada com o motivo de cada posição.

**Origem.** Regra: construída, pequena, com testes escritos a partir da lei. Restante: comprado, se o produto aceitar receber uma ordem calculada fora dele. Essa condição precisa ser testada antes de qualquer assinatura, e ela decide o caso.

**O código da cooperativa** merece uma visita. Ele pode servir de base para a regra. Sem suporte e com uma pessoa de saída, adotá-lo inteiro é construir com um começo adiantado e a mesma conta de manutenção.

**Em cinco meses.** Período aberto com o processo atual, com uma planilha da regra conferida por duas pessoas e a explicação da ordem impressa. É pouco elegante e cumpre a porta.

**O que mudaria a recomendação.** O produto não aceitar ordem de fora. O fornecedor do serviço mostrar a explicação e um prazo contratual para mudar critérios. A pessoa que sai em março não ser substituída: aí construir qualquer coisa fica fora.

**O que falta saber.** Quem mantém a regra em três anos. Quanto custa a família esperar. O que as creches fazem hoje fora da fila, por conhecerem o bairro.

**Critérios de correção.** (1) Separa porta de desejo e justifica cada uma. (2) Não trata os três números de custo como decisivos: a diferença entre 2,4 e 1,9 compra uma obrigação não cumprida. (3) Corta o sistema em vez de escolher um verbo. (4) Reconhece o risco da equipe de uma pessoa. (5) Diz o que acontece na data. (6) Nomeia quem é afetado. Uma recomendação de construir tudo pode tirar nota alta se resolver o item 4. Uma de alugar também, se transformar as duas portas em cláusulas com teste **antes** da assinatura. Escolher pela menor linha de custo reprova.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Abrir a lista de origens, antes de comparar, muda a escolha?

**Método.** Vinte equipes reais, com uma decisão pendente. Metade recebe a tabela de seis arranjos e a pergunta por peça. Metade segue o processo habitual. O sorteio é feito por equipe.

**Dado.** Quantas opções entram no registro, quantas peças têm origens diferentes, qual foi a escolha. Seis meses depois, a mesma pergunta às pessoas afetadas: "o que você faz hoje que não fazia?".

**Ameaça à validade.** Equipe que aceita participar já é mais cuidadosa. Seis meses não mostram a manutenção. E mais opções podem indicar confusão, e não qualidade. Por isso a escolha é descrita, e não pontuada.

# lembrar
## Onde as pessoas que estudam o assunto discordam
::: debate O que decide: o custo de contratar ou o saber que se quer guardar?
A linha de Williamson responde pelo custo: faça dentro quando a relação é específica e arriscada demais para um contrato. Os testes dão a essa previsão um apoio real e parcial, 58% na forma mais direta [@david2004, p. 48].

A linha da competência responde pelo saber: faça dentro aquilo que você não pode esquecer. Fine e Whitney põem no centro a capacidade de decidir e de conduzir, e não a peça [@fine1996].

Elas discordam em um caso concreto. Uma atividade específica e **sem importância estratégica** fica dentro, segundo a primeira, para fugir do risco do contrato. Segundo a outra, pode sair, desde que alguém continue sabendo especificar e conferir. A leitura desta aula é que a segunda ajuda mais em software, porque o que se perde primeiro é a capacidade de entender o que foi entregue. A NAV é um exemplo: não conseguia contestar propostas que não entendia [@lassenius2025, p. 18].
:::

::: debate Escrever software ficou barato a ponto de mudar a resposta?
Em 2026, parte do mercado apostou que sim, e que muitos serviços alugados perderiam a razão de existir. Klotz examina sete fatores e conclui que a tese é exagerada para a maioria das categorias. Ele acrescenta um ponto que costuma faltar: construir com inteligência artificial alugada cria outra dependência, a do fornecedor do modelo. A empresa é dona do código e aluga a mão que o escreve [@klotz2026, p. 1, 7 e 9-10].

Os experimentos apontam para lados diferentes conforme a data, a tarefa e a experiência de quem participa [@becker2025; @cui2026; @metr2026]. Todos medem tarefas de escrever. Nenhum mede oito anos de vida de um sistema.
:::

## O que continua sem resposta
::: aberto A escolha alinhada dá certo?
**Por que está aberta:** David e Han não acharam testes que comparassem o desempenho dos arranjos nas condições em que a teoria os recomenda [@david2004, p. 52]. A metanálise de 2006 vê melhora com o alinhamento [@geyskens2006]. Em software, não encontramos nesta busca um estudo com essa comparação.
**Método:** acompanhar decisões desde o início, com registro das características antes da escolha, em organizações que decidiram coisas parecidas de modos diferentes.
**Dado:** custo e prazo previstos e reais, uso, pedidos atendidos, decisão revista ou não.
**Ameaça:** quem escolhe construir costuma ter equipe melhor; o efeito da equipe se confunde com o da escolha.
**O que mudaria a conclusão:** se decisões desalinhadas forem tão bem quanto as alinhadas, a competência de conduzir importa mais do que a origem.
:::

::: aberto Trazer de volta compensa?
**Por que está aberta:** o estudo da NAV não achou economia clara e avisa que os trabalhos anteriores medem sucesso pela percepção de quem participou [@lassenius2025, p. 6 e 38-40].
**Método:** antes e depois, com um grupo de sistemas que continuou fora como comparação.
**Dado:** custo por sistema, tempo de mudança, incidentes, saída de pessoas.
**Ameaça:** os sistemas trazidos são os mais importantes, e recebem mais atenção.
**O que mudaria a conclusão:** se o ganho aparecer também onde o jeito de trabalhar não mudou, ele é da origem, e não do método novo.
:::

::: aberto Quem escolhe quando a ferramenta escolhe?
**Por que está aberta:** o protocolo de Lulla e colegas registra que não havia experimento controlado sobre o que governa essas escolhas [@lulla2026, p. 1].
**Método:** o deles, com tarefas em que construir e trazer pronto são ambos possíveis, variando as instruções dadas à ferramenta.
**Dado:** escolha feita, aviso dado ou não, licença e manutenção do componente escolhido.
**Ameaça:** o modelo muda a cada poucos meses, e o resultado envelhece junto.
**O que mudaria a conclusão:** se uma proibição escrita for obedecida quase sempre, a governança pode ser um arquivo de texto. Se não, precisa de uma barreira na entrega.
:::

## Quando não usar nada disto
Se a escolha é barata de desfazer, experimente. Se uma lei já determina a origem, discuta como cumpri-la bem. Se a organização não tem quem opere nem quem confira, a primeira decisão é sobre gente, e qualquer verbo vai falhar sem ela. E se a decisão já foi tomada e falta "o documento", recuse o papel de enfeite: escreva que foi uma escolha da direção, com o motivo que ela deu. Um registro honesto de uma preferência vale mais do que uma planilha encomendada.

## Seis perguntas para levar na segunda-feira
1. Qual é o problema, dito sem o nome de um produto?
2. Que decisão imprevista não aceitamos deixar com outra empresa?
3. Quais são as portas, e que teste nosso prova cada uma?
4. Onde a passagem entre as peças é fina?
5. Se comprarmos, quem tem poder para dizer não ao próximo pedido de modificação?
6. Depois de assinar, quem aqui ainda saberá dizer se o que chegou está certo?

A pergunta seguinte, "e quão presos ficamos?", é a de [aula:lockin].
