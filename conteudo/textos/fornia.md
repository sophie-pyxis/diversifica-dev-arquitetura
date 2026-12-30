# ideia
## Três coisas que um contrato de programa não tinha
Quem já contratou um sistema de reservas conhece a conversa: funções, preço, suporte, disponibilidade. Um modelo de linguagem parece mais um item da mesma lista. Ele quebra três hábitos dessa conversa.

**Primeiro: o que você envia é matéria-prima.** Um sistema de reservas guarda os seus dados para devolvê-los. Um fornecedor de modelo pode querer os mesmos dados para melhorar um produto que outras pessoas usam. O uso tem valor para ele, e por isso precisa ser proibido ou permitido por escrito.

**Segundo: o produto não promete acertar.** Um sistema de reservas que soma errado tem defeito. Um modelo que inventa um horário está funcionando como foi vendido. Os contratos comerciais lidos para esta aula dizem isso com todas as letras: avaliar se a resposta está certa cabe a quem usa [@openaicontrato2026, item 4.3; @anthropiccontrato2025, item D.3].

**Terceiro: o produto muda e se aposenta.** O programa que você instalou em 2019 ainda faz a mesma coisa. O modelo que respondeu ontem tem data para sair do ar, e o substituto responde de outro jeito.

::: definicao Contratar IA, nesta aula
Comprar o **uso** de um modelo que outra empresa treina, hospeda e altera, e definir por escrito o que acontece com o que se envia, o que se recebe, o que muda e o que dá errado. O modelo é só uma parte da compra. As outras são as regras em volta dele.
:::

Esta aula cuida do contrato e dos dados. A escolha entre alugar, comprar e construir está em [aula:makebuy]. O desenho das cláusulas gerais, em [aula:clausulas]. O risco de um modelo que decide sobre crédito, em [aula:riscoia].

## "Vocês guardam?" é um pacote de seis perguntas
A primeira passada separou treinar de guardar. Guardar também se abre em pedaços, e cada um tem o seu relógio. Veja o que as páginas de dois fornecedores diziam em 28 de dezembro de 2026.

| Pedaço | O que é | O que estava escrito |
|---|---|---|
| Registro contra abuso | Cópia para investigar mau uso | Até 30 dias, por padrão, na OpenAI, salvo exigência legal ou necessidade de proteção |
| Memória do recurso | O que uma função precisa guardar para funcionar | "Até ser apagado" em conversas, arquivos e agentes da OpenAI |
| Mensagem sinalizada | Trecho que o sistema achou suspeito | Até 2 anos na Anthropic |
| Nota do classificador | O resultado da análise de segurança | Até 7 anos na Anthropic |
| Opinião enviada | O polegar para cima ou para baixo, com a conversa junto | 5 anos na Anthropic |
| Ordem de fora | O que a Justiça mandar guardar | Enquanto a ordem valer |

[@openaidados2026; @anthropicretencao2026]

```svg alt="Barras de duração: registro comum, 30 dias; mensagem sinalizada, até 2 anos; opinião enviada, 5 anos; nota do classificador, até 7 anos" legenda="Uma mensagem enviada a um fornecedor, com quatro prazos diferentes. A primeira barra é a que aparece na apresentação de vendas. Prazos lidos na página da Anthropic em 28/12/2026."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">registro comum</text><rect x="20.0" y="36" width="4.0" height="24" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="32.9" y="54" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">30 dias</text><text x="20" y="90" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">mensagem sinalizada</text><rect x="20.0" y="98" width="69.6" height="24" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="99.6" y="116" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">até 2 anos</text><text x="20" y="152" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">opinião enviada</text><rect x="20.0" y="160" width="174.0" height="24" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="204.0" y="178" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5 anos</text><text x="20" y="214" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">nota do classificador</text><rect x="20.0" y="222" width="243.6" height="24" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="273.6" y="240" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">até 7 anos</text></svg>
```

"Trinta dias" era uma resposta verdadeira e incompleta. A agência Maré Alta ouviu o número e parou de perguntar. O pedido correto tem seis linhas.

A segunda linha é a mais traiçoeira, porque depende do **seu** time. Quem programa escolhe um recurso que guarda a conversa inteira até alguém apagar, e ninguém avisa o jurídico. O contrato assinado continua ótimo. O dado fica lá para sempre por causa de um parâmetro.

## De quem é o papel de cada um
A lei brasileira de proteção de dados usa dois papéis. O **controlador** decide para que os dados servem. O **operador** trata os dados em nome dele, e deve seguir as instruções recebidas [@lgpd2018, art. 5º e 39]. No caso da agência, a Maré Alta decide atender clientes com um assistente: é controladora. O fornecedor que só processa as mensagens é operador. O conceito completo está em [aula:lgpdpapeis].

A linha se move com o uso. Se o fornecedor passa a usar as mensagens para um fim **dele**, como treinar, deixa de seguir instruções alheias naquele pedaço. É uma leitura da aula, e o enquadramento de um contrato real cabe ao jurídico. Ela explica por que a cláusula de treino vem primeiro: ela decide que tipo de relação é aquela.

## O mesmo modelo por cinco portas
A decisão que mais muda o contrato vem antes dele: por onde se entra. O modelo pode ser idêntico, e as regras, opostas.

| Porta | Que texto vale | O que se ganha | Onde aperta |
|---|---|---|---|
| Conta comum, gratuita ou paga | Termos de consumidor | Começa em um minuto | Treino costuma vir ligado; sem papel de operador |
| Interface de programação, direto | Contrato comercial e anexo de dados | Regras claras e configuração | Lei e foro de fora |
| Dentro de uma nuvem | Contrato da nuvem | Guarda e região sob o seu controle | Calendário e lista de modelos próprios |
| Revendedora local | O contrato dela | Português, foro próximo, uma pessoa que atende | Mais um elo, que também pode guardar |
| Modelo aberto em casa | A licença do modelo | Nada sai | Tudo o que quebra é seu |

A coluna do meio engana quem só compara preço. A segunda porta e a terceira podem custar o mesmo por mensagem e ter donos diferentes para o mesmo problema. Quando algo der errado, você vai ligar para quem está no contrato, e não para quem fez o modelo.

A quarta merece uma pergunta que quase nunca é feita: o contrato da revendedora **repassa** as garantias do fabricante, ou só as descreve? "Usamos a tecnologia tal, que não treina com os seus dados" é uma frase sobre outra empresa.

## Por que nenhum contrato vai cobrir tudo
Oliver Hart e John Moore estudam há décadas o que os economistas chamam de **contratos incompletos**: acordos que não conseguem prever todas as situações. O artigo de 1999 constrói um modelo para dar base rigorosa a essa ideia, que vinha sendo atacada por falta dela [@hart1999].

A inteligência artificial é quase um exemplo de sala de aula. Ninguém consegue listar, hoje, os recursos que o fornecedor lançará no ano que vem, nem o que eles farão com os dados. Quando a lista não fecha, a pergunta deixa de ser "o que está previsto?" e passa a ser "**quem decide** o que não está?". A leitura é da aula, e ela orienta o resto do texto.

Em um contrato por adesão, quem decide é o fornecedor. Três coisas devolvem uma parte da decisão: poder sair, precisar de menos e verificar. A saída tem uma aula, [aula:saida]. Precisar de menos é mascarar, reduzir e escolher o que não enviar. Verificar é o que quase ninguém faz.

## O serviço que cabe em todo lugar
Cobbe, Veale e Singh, de Cambridge e do University College London, descrevem como a inteligência artificial passou a ser vendida como serviço, por meio de poucas empresas grandes que controlam a produção e definem as condições de uso [@cobbe2023, p. 1-3]. Para eles, o arranjo tem um efeito sobre a responsabilidade: ela se espalha por uma cadeia, e cada elo pode apontar para o seguinte. Os fornecedores estruturam essa cadeia para manter o controle comercial e diminuir o próprio risco jurídico [@cobbe2023, p. 2].

O nome técnico que o mercado usa é "modelo de uso geral". Ele descreve uma vantagem e um problema de contrato. O mesmo serviço escreve poemas e responde a quem perdeu o voo. O fornecedor não sabe qual dos dois você faz, e escreve termos que servem para ambos: amplos no que proíbem, cautelosos no que prometem. O uso específico fica inteiro do seu lado. Descrever o seu uso por escrito, em três linhas, e pedir que o contrato o mencione é o primeiro jeito de trazer o fornecedor para perto do problema.

## O consumidor não lê, e a empresa também não
Yannis Bakos, Florencia Marotta-Wurgler e David Trossen acompanharam a navegação de 48.154 visitantes mensais em sites de 90 empresas de software. Um ou dois em cada mil abriram o contrato de licença, e a maioria deles leu só um pedaço [@bakos2014].

A esperança da teoria era que uma minoria atenta disciplinasse o mercado por todos. O estudo encontrou pouca minoria. Para quem contrata IA em uma empresa pequena, há um consolo prático nisso: ler o contrato inteiro uma vez já põe você em um grupo raro. Com o texto de um dos fornecedores desta aula, leva menos de uma hora.

# imagine
## Onde a gráfica ajuda, e o que ela não consegue mostrar
**Onde acerta.** Publicar, copiar, guardar e deixar alguém folhear são quatro atos diferentes. Uma promessa sobre o primeiro não diz nada sobre os outros três.

**Onde engana.** O caderno volta para a sua mão no fim do dia. A mensagem enviada a um modelo não "volta": ela vira cópias, em lugares com prazos diferentes. Pedir a devolução de um caderno faz sentido. Com uma mensagem, o que se pede é o apagamento, e quem confirma é a mesma empresa que guardou.

**O que esconde.** A família é dona das receitas. A agência não é dona da história do cliente que escreveu às duas da manhã porque perdeu o voo para um enterro. Quem deixa o caderno na gráfica é a Beatriz, e as receitas são de outras pessoas. Toda decisão desta aula é tomada por alguém que não é quem mais perde se der errado.

# preveja
## A média das promessas é pior do que a do seu fornecedor
Dois de quatro pedidos garantidos parece pouco. Diante do que as pesquisas acharam em termos de uso, até que é bastante.

John Newman e Andres Sawicki reuniram os termos públicos de 86 produtos de IA generativa, baixados entre janeiro e maio de 2025, e classificaram cada cláusula, com pelo menos duas pessoas por documento [@newman2026, p. 6-9]. Alguns números:

| Cláusula | Quantos dos 86 têm |
|---|---|
| Exclui ou limita garantias | 97,7% |
| Permite mudar os termos sem acordo prévio | 96,5% |
| Exclui tipos inteiros de indenização | 96,5% |
| Afasta pedidos por negligência | 84,9% |
| Fixa um teto para a indenização | 83,7% |

[@newman2026, p. 25-30]

Só dois dos 86 prometiam defender a pessoa usuária contra uma acusação de violar direito autoral por causa do que o sistema gerou [@newman2026, p. 21].

::: limite O que essa amostra é
Os autores buscaram produtos de uso amplo e deixaram de fora serviços de nuvem e ofertas empresariais que dependem de contratos privados [@newman2026, p. 7]. É um texto para discussão, analisado pelo direito dos Estados Unidos. Ele mostra o que se aceita ao **clicar**. A agência que assina um contrato comercial costuma conseguir mais, e é exatamente esse o argumento para não usar a conta comum.
:::

Harshvardhan Pandit e colegas olharam menos produtos com mais detalhe: seis serviços, 21 documentos, pelos olhos de um consumidor europeu. Nenhum dos seis dava garantia de exatidão. Todos permitiam mudar o serviço sem aviso [@pandit2026, p. 5].

## Três palpites que falham
**"Pagamos, então não treinam."** Costuma ser verdade em contrato empresarial, e o detalhe mora em qual conta foi usada. Nos termos da API do Gemini, o Google usa o que se envia pela cota gratuita para melhorar produtos, com possível leitura por pessoas, e pede que ninguém ponha ali informação pessoal ou confidencial. Na cota paga, diz que não usa. Para quem está na Europa, vale a regra da paga nos dois casos [@geminitermos2026]. Mesma empresa, mesmo modelo, mesma tela. A diferença é um cadastro de cobrança.

**"Se o dado fica no Brasil, estamos resolvidos."** Onde se guarda e onde se processa podem ser lugares diferentes. Na documentação da Microsoft, o tipo de implantação chamado Global permite processar em qualquer região onde o modelo exista, enquanto o que fica armazenado permanece na geografia escolhida [@azuredados2026]. As duas frases são verdadeiras ao mesmo tempo, e o vendedor costuma dizer só a segunda.

**"Mascaramos os nomes, então está anônimo."** Este palpite erra tanto que ganhou uma seção própria, na parte seguinte.

## O que as pessoas escrevem para uma máquina
Falta um palpite, sobre gente. A equipe da Maré Alta previu perguntas sobre bagagem. Clientes de uma agência também contam por que viajam: uma cirurgia, uma separação, um filho que não pode saber, um pedido de refúgio. Ninguém pediu esses dados. Eles chegam porque a caixa de texto aceita tudo.

A lei brasileira chama de sensível o dado sobre saúde, religião, opinião política, vida sexual, origem racial, entre outros [@lgpd2018, art. 5º, II]. Um formulário evita receber isso não perguntando. Uma conversa livre não tem esse recurso. A consequência para o contrato é direta: dimensione as cláusulas pelo que as pessoas **vão** escrever, e não pelo que você pretende perguntar.

# rodar
## Uma mensagem da Maré Alta, do envio ao último apagamento
São 23h40. Uma cliente escreve: "Meu voo de amanhã foi cancelado, preciso chegar ao Recife antes do velório do meu pai, meu CPF é tal". Samir desenhou o caminho dessa frase em uma folha.

1. **O celular envia ao servidor da agência.** Fica no registro da agência. Prazo: o que a agência definir. Ninguém tinha definido.
2. **A máscara age.** Troca o CPF por um código. Deixa "velório do meu pai", porque não é um padrão que ela conheça.
3. **O fornecedor recebe e responde.** Uma cópia entra no registro contra abuso.
4. **O recurso de conversa guarda o histórico**, para a próxima pergunta fazer sentido. Prazo: até alguém apagar.
5. **Uma ferramenta busca voos.** O trecho com cidade e data vai para uma terceira empresa, com outros termos.
6. **A agência guarda pergunta e resposta** para conferir a qualidade. Prazo: de novo, ninguém tinha definido.

A folha tem cinco cópias em três empresas, porque o passo 2 só transforma o texto. A reunião da primeira passada discutia uma: a do passo 3. Duas das cinco são da própria agência e não dependem de contrato nenhum. O passo 5 é o que os contratos chamam de serviço de terceiro. No da OpenAI, por exemplo, usar um deles depende também dos termos desse terceiro [@openaicontrato2026, item 3.4].

Faça esse desenho antes de ler qualquer cláusula. Ele diz **quais** cláusulas procurar.

## O pequeno que demora quase nunca entra na conta
No desafio da primeira passada, a conta era conversas por dia vezes dias guardados. Ela é um caso de uma relação geral: o que está em estoque é igual ao que entra por dia vezes o tempo que fica.

$$ \text{guardado} = \text{por dia} \times \text{dias} $$

Use a relação com **dois** relógios. A Maré Alta manda 2.000 conversas por dia, já mascaradas, com 10% que escapam. No registro comum, de 30 dias, ficam 6.000 com algum dado pessoal. Agora suponha que o fornecedor sinalize como suspeita uma em cada duzentas conversas, por engano na maioria das vezes, e guarde essas por dois anos. São 10 por dia, vezes 730 dias: 7.300 conversas inteiras, e uma pessoa pode ler cada uma. O registro comum inteiro tem 60 mil.

Meio por cento das mensagens forma um segundo estoque com 12% do tamanho do primeiro. A proporção tem um atalho: 730 dividido por 30 dá pouco mais de 24, então cada 1% de mensagens sinalizadas acrescenta 24% ao que está guardado. Com 4,1%, os dois estoques se igualam. Quem perguntou só "por quantos dias?" ficou com a parte que some depressa.

A máscara talvez não ajude nesse grupo, porque ninguém sabe o que faz uma mensagem parecer suspeita. A cliente que escreve "vou matar alguém se perder esse voo" pode estar nele.

A taxa de uma em duzentas é inventada, e nenhuma das páginas lidas informa a verdadeira. Pergunte. É uma pergunta que o fornecedor sabe responder, e quase ninguém faz: **que fração das mensagens de clientes como nós é sinalizada, e o que acontece com ela?**

## A máscara em números
A primeira passada supôs que 10% das conversas escapam. De onde sairia esse número? Do teste da máscara, e o teste conta de outro jeito: ele diz qual parte dos **dados** ela encontra, e não das conversas.

Marcelo Souza Filho, em dissertação na Universidade de Brasília, treinou um modelo com textos da Justiça, para uma ferramenta interna do Ministério Público Federal que acha dados pessoais e os troca por marcas. No teste feito com textos parecidos com os do treino, ele encontrou 96% dos dados, na média dos tipos. Em 105 documentos novos, anotados à mão, encontrou 72,5% [@souzafilho2025, p. 33-36]. Um modelo comercial grande, no mesmo teste, chegou a 79,7%.

O programa abaixo faz a pergunta que interessa ao cliente: qual a chance de **alguma coisa** escapar em uma conversa? Se a máscara acha cada dado com chance $r$ e os acertos são independentes, uma conversa com $k$ dados passa limpa com chance $r^k$.

```python rodar
# de cada 100 dados pessoais, quantos a máscara acha
acertos = {"no laboratório": 0.96, "em textos novos": 0.725}
conversas_por_dia = 2000


def escapa(acerto, dados):
    return 1 - acerto**dados


for onde, acerto in acertos.items():
    print(onde)
    for dados in (1, 3, 5):
        p = escapa(acerto, dados)
        n = round(conversas_por_dia * p, -1)
        print(f"  {dados} por conversa: {p:.0%}, ou {n:.0f} por dia")
```

Uma máscara que acerta 96% parece ótima, e deixa escapar algo em 12% das conversas com três dados. Com o desempenho medido em textos novos, são 62%. O número do laboratório e o número do mundo levam a decisões opostas.

```svg alt="Barras agrupadas. Com 96% de acerto por dado escapam 4%, 12% e 18% das conversas com 1, 3 e 5 dados. Com 72,5% escapam 28%, 62% e 80%" legenda="Compare as duas cores em cada grupo. Azul usa o acerto do laboratório; rosa, o acerto em textos novos. A altura é a parte das conversas em que pelo menos um dado passou."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M30 200H384" stroke="#a9b7c6" stroke-width="2"/><rect x="50.0" y="193.0" width="42.0" height="7.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="71" y="186.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">4%</text><rect x="98.0" y="151.0" width="42.0" height="49.0" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="119" y="144.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">28%</text><text x="95" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">1 dado</text><rect x="164.0" y="179.0" width="42.0" height="21.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="185" y="172.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12%</text><rect x="212.0" y="91.5" width="42.0" height="108.5" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="233" y="84.5" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">62%</text><text x="209" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">3 dados</text><rect x="278.0" y="168.5" width="42.0" height="31.5" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="299" y="161.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">18%</text><rect x="326.0" y="60.0" width="42.0" height="140.0" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="347" y="53.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">80%</text><text x="323" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">5 dados</text><text x="36" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">no laboratório</text><text x="36" y="50" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">em textos novos</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">dados pessoais por conversa</text></svg>
```

::: limite Três cuidados com essa conta
O estudo tratou de documentos jurídicos, com oito tipos de dado; conversas de viagem são mais curtas e mais desorganizadas. No primeiro teste, as marcas de referência foram extraídas por programa, o que favorece quem aprendeu com elas; no segundo, foram postas à mão, e os dados pessoais eram fictícios. E a independência é uma simplificação: um endereço escrito de forma estranha costuma vir ao lado de outro escrito do mesmo jeito. O número que serve para a agência é o que ela medir nas conversas dela.
:::

Inverta a conta para saber o que exigir. Para que no máximo 10% das conversas com três dados deixem escapar algo, cada dado precisa ser achado com chance $\sqrt[3]{0{,}90} \approx 96{,}5\%$. Para 1%, com chance de 99,7%. É um pedido alto, e ele mostra por que a máscara não pode ser a única defesa.

## O que sobra depois da máscara perfeita
Suponha agora que ela acerte tudo. Robin Staab e colegas, do instituto ETH de Zurique, testaram se modelos de linguagem conseguem deduzir quem escreveu um texto. Usaram perfis públicos de uma rede social. O melhor modelo acertou características como lugar, renda e idade em cerca de 85% das vezes na primeira tentativa [@staab2024, p. 1-2].

Depois passaram os textos por uma ferramenta comercial de anonimização, que removeu as menções diretas. A dedução do lugar caiu de 86% para 55%. Mais da metade continuou possível [@staab2024, p. 8-9]. O exemplo dos autores é uma pessoa que reclama de um tipo de cruzamento no caminho do trabalho. O nome da manobra só é comum em Melbourne.

A cliente do velório não deu o nome. Disse a cidade, o dia, o voo e que o pai morreu. Quem tiver a lista de passageiros sabe quem é.

A lei brasileira já pensou nisso. Dado anonimizado deixa de ser dado pessoal, **salvo** quando o processo puder ser revertido com esforços razoáveis, considerando custo, tempo e a tecnologia disponível [@lgpd2018, art. 12]. A última condição muda com os anos. Os modelos que Staab testou baratearam a dedução em cem vezes, segundo ele. Um texto anônimo em 2020 pode não ser mais.

## Trocar de modelo com a mesma nota
O quarto pedido da agência ficou sem resposta: avisar antes de trocar de modelo. Por que isso importa, se o novo é melhor?

Lingjiao Chen, Matei Zaharia e James Zou compararam as versões de março e de junho de 2023 de dois modelos muito usados. Em uma tarefa de dizer se um número é primo, um deles caiu de 84% para 51% de acerto; o outro subiu de 50% para 76%. Em gerar código que roda sem retoque, o primeiro foi de 52% para 10%, em parte porque passou a embrulhar a resposta em marcas de formatação [@chen2023, p. 1-3]. O nome do serviço continuou igual.

::: limite O que Chen e colegas mediram
São duas fotos, com três meses de distância, de modelos que já saíram de linha. Metade dos números da primeira tarefa era primo, de modo que 51% é quase uma moeda, e os autores ligam parte da queda ao modelo ter parado de explicar o raciocínio antes de responder. O estudo mostra que o comportamento **pode** mudar muito sob o mesmo nome. Não diz com que frequência isso acontece hoje.
:::

A média esconde mais uma coisa. Suponha que Samir tenha 200 perguntas guardadas, com a resposta certa ao lado. O modelo antigo acerta 180. O novo também. Trocou-se seis por meia dúzia?

```svg alt="Dois modelos com 180 acertos em 200. Entre os dois, 171 perguntas certas em ambos, 9 que o antigo acertava e o novo erra, 9 que o antigo errava e o novo acerta e 11 erradas em ambos" legenda="A nota dos dois é a mesma, 90%. O trecho rosa são nove respostas que funcionavam ontem e quebram hoje. Só aparece para quem compara pergunta por pergunta. Números inventados."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">modelo antigo</text><text x="380" y="28" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">180 de 200</text><text x="20" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">modelo novo</text><text x="380" y="52" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">180 de 200</text><rect x="20.0" y="72" width="266.0" height="44" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="153.0" y="100" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">171</text><rect x="286.0" y="72" width="30.0" height="44" rx="5" fill="#5a1f40" stroke="#f472b6" stroke-width="2"/><text x="301.0" y="100" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">9</text><rect x="316.0" y="72" width="30.0" height="44" rx="5" fill="#1c3a5c" stroke="#6aaeff" stroke-width="2"/><text x="331.0" y="100" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><rect x="346.0" y="72" width="34.0" height="44" rx="5" fill="#2a3442" stroke="#a9b7c6" stroke-width="2"/><text x="363.0" y="100" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11</text><rect x="20" y="134" width="14" height="14" rx="3" fill="#34d399"/><text x="44" y="146" font-size="15" fill="#34d399" text-anchor="start">os dois acertam</text><rect x="20" y="160" width="14" height="14" rx="3" fill="#f472b6"/><text x="44" y="172" font-size="15" fill="#f472b6" text-anchor="start">funcionava e quebrou</text><rect x="20" y="186" width="14" height="14" rx="3" fill="#6aaeff"/><text x="44" y="198" font-size="15" fill="#6aaeff" text-anchor="start">errava e agora acerta</text><rect x="20" y="212" width="14" height="14" rx="3" fill="#e6edf3"/><text x="44" y="224" font-size="15" fill="#e6edf3" text-anchor="start">os dois erram</text></svg>
```

Nove perguntas que funcionavam pararam de funcionar. Se uma delas for "posso remarcar depois do embarque?", a nota igual não consola ninguém. Compare **pergunta por pergunta**, e olhe primeiro para as que pioraram.

Para saber se uma piora é maior do que o acaso, conte as que mudaram de lado. Com 14 que pioraram e 4 que melhoraram, a chance de um desequilíbrio desses vir do acaso é de cerca de 3%. Com 12 e 6, de 24%, e aí 200 perguntas são poucas para decidir. A conta usa a moeda honesta: se nada mudou de verdade, cada mudança cai para um lado ou para o outro com a mesma chance.

Tanay Dixit e colegas, da Universidade de Illinois e da Adobe, construíram uma ferramenta para esse trabalho e relatam que quem a usou achou o dobro de erros em comparação com a leitura manual [@dixit2024, p. 1]. A versão artesanal, uma planilha com pergunta, resposta antiga, resposta nova e uma coluna "piorou?", já põe a agência à frente da maioria.

## Qual taxa de erro a agência aguenta
As contas de dados respondem "o que pode vazar". Falta a outra: quantas respostas erradas cabem no negócio? Todos os valores abaixo são inventados, e a forma da conta serve para os seus.

São 60 mil conversas por mês. Atender só com pessoas exigiria um reforço de 9.000 por mês. O assistente custa 1.200 de fatura e 2.500 de conferência, ou 3.700. A economia é de 5.300. Uma resposta que faz alguém perder a viagem custa 3.600. Então o assistente compensa enquanto os erros graves, por mês, ficarem abaixo de

$$ \frac{5\,300}{3\,600} \approx 1{,}5 $$

Um erro grave e meio em 60 mil conversas é **um em cada 41 mil**. Nenhum teste de 200 perguntas consegue enxergar uma taxa dessas. Pela conta de [aula:saida], zero erros em 200 ainda permite 1,5%, ou 900 por mês.

A conclusão muda o projeto. Se o teste não consegue provar que o modelo é bom o bastante, o desenho precisa impedir que o erro grave passe por ele. Horário e valor saem do sistema de voos, e não da memória do modelo. Remarcação exige confirmação na tela. O que sobra para o modelo é o texto em volta, onde errar custa um pedido de desculpas.

Duas correções honestas. Pessoas também erram, e o certo é comparar com a taxa de erro da equipe cansada no feriado, que ninguém mediu. E o dinheiro não conta tudo: quem perdeu o velório não recebe de volta por 3.600.

# linhas
## Linha 1, treinar: a palavra "melhorar" é maior do que "treinar"
Leia as duas frases. "Não treinamos com os seus dados." "Não usamos o seu conteúdo para desenvolver nem melhorar os serviços, salvo se você concordar." A segunda cobre mais: ajustar filtros, montar testes, avaliar versões. É a forma que aparece no contrato da OpenAI para empresas [@openaicontrato2026, item 4.2]. O da Anthropic proíbe a própria empresa de treinar modelos com o conteúdo do cliente [@anthropiccontrato2025, item B].

Três frestas merecem uma linha cada na sua lista.

**O botão de opinião.** Quem clica no polegar para cima ou para baixo pode estar enviando a conversa por outra porta. Na página da Anthropic, o que acompanha uma opinião fica guardado por 5 anos [@anthropicretencao2026]. Decida se a sua equipe terá esse botão.

**A conta errada.** Uma pessoa apressada cola a mensagem do cliente na versão gratuita. Jennifer King e Kevin Klyman, com três colegas de Stanford, leram as políticas de seis empresas americanas: todas pareciam usar as conversas de consumidores para treinar por padrão, enquanto clientes empresariais costumavam ficar de fora [@king2025]. O contrato protege a conta contratada, e não a pessoa.

**O "salvo se você concordar".** Quem, na agência, pode concordar? Se a resposta for "qualquer pessoa com acesso ao painel", a cláusula vale até o primeiro clique distraído.

## O que se teme quando se teme o treino
O medo tem base. Um dos trabalhos citados na primeira passada extraiu trechos do GPT-2. Milad Nasr e colegas foram adiante em 2023: com cerca de 200 dólares em consultas, recuperaram mais de dez mil exemplos de treino de um modelo comercial em produção, com um truque que o fazia abandonar o jeito de assistente [@nasr2023, p. 1]. Os autores avisaram o fornecedor antes de publicar e disseram que aquele ataque era específico daquele modelo [@nasr2023, p. 2].

Repare no que o estudo mostra e no que ele não mostra. Ele mostra que modelos guardam trechos do que leram e que é possível tirar alguns. Os trechos vinham de textos da internet, e não de mensagens de clientes empresariais. O risco para a agência é uma possibilidade com caminho conhecido, e não um acontecimento medido. Uma cláusula resolve bem riscos assim, porque custa pouco dos dois lados.

## Linha 2, guardar: o ano em que a promessa mudou duas vezes
Há clientes que negociam **retenção zero**: o fornecedor processa e não guarda. Bancos e hospitais costumam exigir. O ano de 2026 mostrou o quanto essa promessa depende de quem a faz.

```svg alt="Linha do tempo de 2026: 9 de junho, a Anthropic exige guardar 30 dias em certos modelos; 19 de agosto, a OpenAI anuncia que mantém a retenção zero; 1 de setembro, a Anthropic anuncia guarda na nuvem do cliente; 22 de setembro, a OpenAI começa a liberar o seu sistema" legenda="Leia da esquerda para a direita. Em menos de quatro meses, dois fornecedores mudaram o que ofereciam sobre guardar mensagens. Datas das páginas oficiais, lidas em 28/12/2026."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><path d="M30 130H376" stroke="#a9b7c6" stroke-width="3"/><path d="M50 130L76 92" stroke="#facc15" stroke-width="1.5"/><circle cx="50" cy="130" r="7" fill="#facc15"/><text x="76" y="48" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">9 jun</text><text x="76" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">Anthropic</text><text x="76" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">exige 30 dias</text><path d="M245 130L250 92" stroke="#6aaeff" stroke-width="1.5"/><circle cx="245" cy="130" r="7" fill="#6aaeff"/><text x="250" y="48" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">19 ago</text><text x="250" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">OpenAI</text><text x="250" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">mantém o zero</text><path d="M281 130L168 158" stroke="#facc15" stroke-width="1.5"/><circle cx="281" cy="130" r="7" fill="#facc15"/><text x="168" y="174" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1 set</text><text x="168" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">Anthropic: guarda</text><text x="168" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">na nuvem do cliente</text><path d="M339 130L336 158" stroke="#6aaeff" stroke-width="1.5"/><circle cx="339" cy="130" r="7" fill="#6aaeff"/><text x="336" y="174" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">22 set</text><text x="336" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">OpenAI</text><text x="336" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">começa a liberar</text></svg>
```

Em 9 de junho, a Anthropic passou a exigir guarda de 30 dias para usar certos modelos mais capazes, inclusive de quem tinha acordo de retenção zero. A razão declarada foi de segurança: alguns abusos só aparecem quando se comparam muitas mensagens ao longo do tempo [@anthropiccobertos2026]. Em 19 de agosto, a OpenAI anunciou que manteria a retenção zero, com um sistema que analisa padrões em conteúdo guardado na infraestrutura do próprio cliente [@openaizdr2026]. Em 1º de setembro, a Anthropic anunciou um arranjo parecido, em que os dados ficam na nuvem controlada pelo cliente [@anthropicefs2026]. Na leitura de 28 de dezembro, esse arranjo estava em teste público para clientes elegíveis. A lista de modelos com guarda obrigatória tinha crescido, com uma exceção para certos usos internos [@anthropiccobertos2026].

As duas empresas tinham razões defensáveis. A lição para quem contrata é outra: **a cláusula valia para os modelos que existiam**. Quem quisesse o modelo novo aceitava a regra nova. Na documentação da OpenAI, a empresa também se reserva o direito de tornar um modelo inelegível para retenção zero, com aviso por escrito [@openaidados2026].

O pedido que nasce daqui: "a regra de guarda vale para **todo modelo que usarmos**, e uma exceção depende de aceite nosso, por escrito, antes de ligar". Se o fornecedor recusar, você ao menos sabe que cada modelo novo é uma nova contratação.

Quem usa modelos por meio de uma nuvem tem mais uma camada para olhar. No serviço Bedrock, da AWS, a guarda é um modo escolhido pelo cliente, por região; no modo sem retenção, um modelo que exija guardar é recusado com erro [@bedrockretencao2026]. É um bom desenho: a regra vira trava. Repare no "por região": configurar São Paulo não configura as outras.

### Três jeitos de trocar um nome
Se o dado não precisa ir, a troca se faz antes do envio. Há três maneiras, e elas não são equivalentes.

**Apagar.** "Meu CPF é [removido]." É a mais segura e a que mais atrapalha a resposta, porque o assistente perde o fio quando há duas pessoas na conversa.

**Trocar por código.** "PESSOA_1 viaja com PESSOA_2." A conversa continua fazendo sentido, e a agência recoloca o nome quando a resposta volta. A tabela que liga código e nome fica com a agência, e nunca vai junto. Enquanto essa tabela existir, o dado continua sendo pessoal para ela, porque a volta é possível com meios próprios [@lgpd2018, art. 12].

**Trocar por um dado inventado.** "Rosa Lima" vira "Célia Prado". A resposta sai natural, e o risco é outro: um nome falso que escapa para o cliente, ou que coincide com o de alguém de verdade.

A segunda costuma ser a melhor para atendimento. Ela tem um detalhe que derruba projetos: o código precisa ser **o mesmo** dentro da conversa e **diferente** entre conversas. Se Rosa for PESSOA_1 em todas, o fornecedor consegue juntar o histórico dela sem saber o nome, e aí o conteúdo faz o resto.

## Linha 3, lugar: três respostas e uma papelada
"Onde" se divide em guardar, processar e **ver**. Uma equipe de suporte em outro país que abre a sua mensagem também está em algum lugar.

Se o dado pessoal sai do Brasil, a lei pede uma base para isso [@lgpd2018, art. 33]. A mais usada em contratos são as **cláusulas-padrão** aprovadas pela autoridade nacional em 2024. Elas precisam entrar no contrato inteiras, sem alteração [@anpd2024, art. 16]. E trazem um dever que pouca empresa pequena conhece: publicar no site, em português e em linguagem simples, a finalidade, o país de destino e como a pessoa exerce seus direitos [@anpd2024, art. 17, § 2º].

Na prática, a pergunta ao fornecedor é curta: "o seu contrato de tratamento de dados traz as cláusulas-padrão brasileiras, ou só as europeias?". Modelos de contrato feitos para a Europa citam a lei europeia. A resposta pode ser boa, e precisa ser vista pelo jurídico.

## Linha 4, trocar: aposentadoria com data
O silêncio do fornecedor da Maré Alta sobre troca de modelo tem uma resposta pública, em geral boa. O que as páginas diziam em 28 de dezembro de 2026:

| Fornecedor | Aviso mínimo antes de aposentar um modelo |
|---|---|
| OpenAI, modelo disponível a todos | 6 meses, salvo segurança ou conformidade |
| OpenAI, variantes especializadas | 3 meses |
| OpenAI, modelo em prévia | Pode ser de 2 semanas |
| Anthropic, modelo público | 60 dias |

[@openaiaposenta2026; @anthropicaposenta2026]

Três detalhes mudam o significado da tabela. Esses prazos estão em uma página de documentação. É o monte da direita, o do "está no site". O prazo pode ser diferente quando o mesmo modelo é contratado por uma nuvem: a Anthropic avisa que as plataformas operadas por parceiros têm calendário próprio [@anthropicaposenta2026]. E existe a troca **sem** aposentadoria: um nome que aponta para "a versão mais recente" muda de conteúdo sem mudar de nome. Peça e use o nome com data.

A conta que interessa é a do seu lado. Se testar e ajustar o assistente leva quatro meses, um aviso de 60 dias é curto, como na parede de [aula:saida]. O modelo gpt-4.1, lançado com a data de abril de 2025 no nome, tinha desligamento marcado para 14 de janeiro de 2027 [@openaiaposenta2026]. Pouco menos de dois anos. Quem contrata um modelo contrata uma migração a cada dois anos, e ela precisa de dono e de orçamento.

### Quanto custa a migração que vem embutida
Suponha que cada troca peça três semanas de uma pessoa: rodar as 200 perguntas, ler as que mudaram, ajustar o texto, repetir. A 2.500 por semana, são 7.500. Dividido por 21 meses de vida do modelo, dá cerca de 357 por mês, ao lado de uma fatura de 1.200. Quase 30% a mais, todo mês, em dinheiro que não aparece na proposta. Os valores são inventados. A parcela existe em qualquer caso, e cresce com a quantidade de textos ajustados para um modelo específico.

Dois hábitos a diminuem. Guardar as perguntas de teste desde o primeiro dia. E escrever as instruções do assistente em termos do que ele deve fazer, com exemplos, evitando truques que só funcionam em um modelo.

## Linha 5, responder: a agência fica no meio
Alguém perde o voo porque o assistente disse o horário errado. Siga o dinheiro nas duas direções.

**Do lado do cliente**, a regra brasileira é dura com quem vende. O fornecedor de serviços responde por defeito e por informação inadequada **sem que se precise provar culpa** [@cdc2025, art. 14]. Uma informação suficientemente precisa sobre o serviço obriga quem a divulgou e passa a fazer parte do contrato [@cdc2025, art. 30]. E uma cláusula que tente afastar essa responsabilidade, em relação de consumo, é nula [@cdc2025, art. 25 e 51, I]. Escrever "o assistente pode errar" no rodapé informa. Não é um escudo.

**Do lado do fornecedor**, o contrato diz o contrário. Quem usa responde por avaliar a resposta. E há um teto: o que se pagou nos doze meses anteriores, nos dois contratos comerciais lidos, com algumas exceções [@openaicontrato2026, item 14.2; @anthropiccontrato2025, item L.3].

```svg alt="Três caixas em linha: passageira, agência e fornecedor do modelo. Entre passageira e agência, sem teto; entre agência e fornecedor, teto de 12 meses de fatura" legenda="A agência responde inteira para um lado e cobra só uma parte do outro. O espaço entre os dois é o risco que fica com ela, por melhor que seja o fornecedor."
<svg viewBox="0 0 400 190" font-family="system-ui"><rect width="400" height="190" fill="#0f1419"/><rect x="12.0" y="64" width="108.0" height="56" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="66" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">passageira</text><rect x="146.0" y="64" width="108.0" height="56" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">agência</text><rect x="280.0" y="64" width="108.0" height="56" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="334" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fornecedor</text><path d="M146 92H124" stroke="#a9b7c6" stroke-width="3"/><path d="M120 92l11 -6v12z" fill="#a9b7c6"/><path d="M280 92H258" stroke="#a9b7c6" stroke-width="3"/><path d="M254 92l11 -6v12z" fill="#a9b7c6"/><text x="133" y="34" font-size="15" fill="#fb8b8b" text-anchor="middle">responde</text><text x="133" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">por tudo</text><text x="267" y="34" font-size="15" fill="#6aaeff" text-anchor="middle">responde até</text><text x="267" y="52" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12 faturas</text><text x="200" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">o que sobra no meio</text><text x="200" y="172" font-size="15" fill="#e6edf3" text-anchor="middle">fica com a agência</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M280 108H254"/></circle></svg>
```

Ponha números inventados. A agência paga 1.200 por mês, e o teto é de 14.400. Uma viagem perdida custa, em média, 3.600. O teto acaba na **quarta** reclamação. São 730 mil conversas por ano. Se uma em cada dez mil acabar em uma viagem perdida, serão 73 casos. O contrato cobre quatro, e só se o fornecedor tiver descumprido alguma coisa. Uma resposta errada, por si, não é descumprimento.

A proteção de que o fornecedor fala com orgulho costuma ser outra: a defesa contra acusações de violar **direitos autorais** [@openaicontrato2026, item 13.1; @anthropiccontrato2025, item K.1]. É valiosa para quem publica textos e imagens. Para quem informa horários de voo, protege contra o problema errado.

::: definicao Risco residual, nesta aula
O dano que sobra para quem contrata depois de somar o que o fornecedor paga, o que o seguro cobre e o que o desenho evita. Ele não some por falta de cláusula. Aparece no primeiro caso.
:::

O que reduz esse espaço não está no contrato. Está no desenho. O assistente **busca** o horário no sistema de voos e o mostra com o link, em vez de lembrar dele. Dinheiro e cancelamento passam por uma pessoa. A resposta fica registrada, para se saber o que foi dito. A seção sobre a pessoa que confere mostra por que a segunda medida precisa de cuidado.

## Linha 6, a que faltava na lista: conseguir provar
Suponha que tudo esteja assinado. Como a agência saberia se o fornecedor descumpriu? Jennifer Cobbe, Michael Veale e Jatinder Singh descrevem o problema em cadeias de serviços de algoritmos: cada empresa enxerga o vizinho, talvez o vizinho do vizinho, e nada além. Chamam esse limite de **horizonte de responsabilidade** [@cobbe2023, p. 8-9].

Quase nenhum cliente vê apagar. O que se consegue é prova indireta: o relatório de auditoria independente, que o contrato da OpenAI promete entregar a pedido, uma vez por ano [@openaicontrato2026, item 5.2]; a configuração mostrada no painel, com captura de tela datada; e o teste com isca, em que a agência inventa um cliente com nome improvável, pede a exclusão e confere se ele ainda aparece onde ela consegue olhar. [aula:duedil] ensina a ler o relatório.

O horizonte também esconde **quem responde a chamada**. Yage Zhang e colegas auditaram intermediários que revendem acesso a modelos famosos por preço menor. Em 45,83% dos testes de identificação, o modelo por trás não batia com o anunciado, em parte dos serviços examinados [@zhang2026, p. 1]. Preço muito abaixo da tabela oficial é uma pergunta, e não uma sorte.

## Quatro cláusulas que a agência nem perguntou
Os quatro pedidos de Samir cuidavam dos dados e do modelo. O contrato comercial trata de outras coisas que podem parar o serviço em uma tarde. Lidas em 28 de dezembro de 2026:

| Assunto | OpenAI, contrato de serviços | Anthropic, termos comerciais |
|---|---|---|
| Preço | Mudança vale 14 dias depois de publicada | Vale 30 dias depois de publicada ou avisada |
| Mudar os termos | A empresa pode, com aviso razoável; ao menos 30 dias se ela julgar que a mudança afeta direitos do cliente | A empresa pode, com 30 dias |
| Suspender | Por lei, violação ou emergência de segurança, até sem aviso prévio | Também se um fornecedor dela parar |
| Encerrar | Descumprimento não corrigido em 30 dias, ou insolvência | A empresa pode sem motivo, com 30 dias |

[@openaicontrato2026, itens 6.6, 8.2, 11.2 e 16.13; @anthropiccontrato2025, itens H.1, I.2, I.3 e M.3]

Ponha a última linha ao lado do que se viu em [aula:saida]. Trinta dias é o tempo que a agência teria para trocar de fornecedor em um dos contratos. O teste de 200 perguntas, sozinho, pede três semanas. Quem depende do assistente precisa de um segundo caminho pronto antes, nem que seja a página de respostas prontas que Joana escreveu no feriado.

A suspensão por violação merece uma leitura do ponto de vista de Joana. Um cliente furioso escreve uma ameaça. O sistema de segurança sinaliza. A conta que pode ser limitada é a da agência, porque ela responde por tudo o que passa por ali [@anthropiccontrato2025, item D.5]. Pergunte como se contesta um engano, com quem se fala em um domingo e se a suspensão atinge a conta inteira.

## A resposta é sua, e ninguém sabe bem o que isso quer dizer
Os dois contratos dizem que o cliente fica com o que o modelo gera [@openaicontrato2026, item 4.1; @anthropiccontrato2025, item B]. É uma cláusula boa e mais fraca do que soa. O próprio texto da OpenAI avisa que outra pessoa pode receber algo parecido [@openaicontrato2026, item 4.4].

Peter Henderson e Mark Lemley analisaram as restrições que os fornecedores põem sobre o uso das respostas, como a proibição de treinar um concorrente. Argumentam, pelo direito dos Estados Unidos, que boa parte delas tem base jurídica duvidosa, em especial porque o que o modelo gera em grande medida não teria direito autoral. E notam que nenhum criador de modelo tinha ido à Justiça cobrar por elas, fora suspensões de conta [@henderson2025, p. 1327].

Para a agência, o resumo prático é curto. Use as respostas no atendimento. Não conte com exclusividade sobre um texto de campanha feito assim. E se um dia quiser usar as respostas guardadas para treinar um modelo próprio, volte ao contrato antes: é o tipo de uso que costuma estar vedado.

## Bancos e governos têm uma lista a mais
Duas referências ajudam mesmo quem não é obrigado a segui-las.

Uma instituição financeira que chama um modelo pela internet contrata, em geral, um serviço de computação em nuvem. Se ele for relevante, valem as regras do Conselho Monetário Nacional: verificar antes a capacidade do fornecedor, prever no contrato os países, a devolução e a exclusão dos dados, o acesso a auditorias e o aviso de subcontratação, e comunicar ao Banco Central em até dez dias [@cmn4893, art. 12, 15 e 17]. A norma não fala em modelo de linguagem. O enquadramento é leitura da aula, e cabe à área de conformidade confirmar.

Na Europa, uma comunidade de compradores públicos mantém cláusulas-modelo para comprar inteligência artificial, com uma versão completa, para sistemas de alto risco, e uma leve. Um escritório que as comentou lembra que são um documento de trabalho, sem posição oficial da Comissão, e que não tratam de direitos autorais, preço, prazo nem responsabilidade [@cooley2025]. Servem como lista de conferência do que perguntar sobre dados, documentação e auditoria. Não substituem o contrato.

## Quanto do contrato ainda é do tamanho da agência
Uma agência de vinte pessoas não negocia de igual para igual com uma das maiores empresas de tecnologia do mundo. O que dá para fazer, em ordem de esforço:

1. **Escolher a porta certa.** Conta empresarial, com contrato comercial e termo de tratamento de dados. Custa um cadastro.
2. **Escolher a configuração.** Não gravar conversas, prazo menor, região. Custa uma tarde.
3. **Comprar por um intermediário que negocia.** Uma nuvem ou revendedora local pode oferecer contrato em português, foro no Brasil e o próprio teto. Custa uma margem, e acrescenta um elo na cadeia.
4. **Pedir por escrito.** Mande as seis perguntas por e-mail e guarde a resposta. Uma resposta escrita vale menos que uma cláusula e mais que uma conversa. Atenção: o contrato da OpenAI diz que ele é o acordo inteiro e que condições postas em uma ordem de compra do cliente não valem [@openaicontrato2026, item 16.1]. A resposta precisa entrar no formulário de pedido aceito pelos dois lados.
5. **Mudar o que se envia.** Não depende de ninguém.

O item 5 aparece por último e deveria ser feito primeiro. Toda cláusula é uma promessa de outra pessoa. O dado que não saiu não precisa de promessa.

# quebre
## A companhia aérea que disse que o robô era outra pessoa
Um passageiro canadense em luto entrou no site da Air Canada para comprar uma passagem de última hora. O assistente de conversa informou que ele poderia viajar e pedir depois o desconto por luto. Outra página do mesmo site dizia o contrário. A empresa negou o desconto, e o caso foi a um tribunal de pequenas causas da Colúmbia Britânica, decidido em fevereiro de 2024.

A empresa argumentou que não respondia pelo que o assistente dizia e que a informação correta estava em outra página. O tribunal tratou a primeira ideia como se a empresa dissesse que o robô era uma entidade separada, responsável pelos próprios atos, e a recusou. O assistente é parte do site, e a empresa responde pelo site inteiro. Também perguntou por que alguém deveria conferir uma página do site com outra página do mesmo site [@sookman2024].

::: limite O que esse caso prova
A decisão foi lida por meio do comentário de um advogado canadense, porque o texto oficial não abriu na leitura automática. É um tribunal de pequenas causas, de outro país, com valor pequeno, e não obriga ninguém no Brasil. A empresa não explicou como o assistente funcionava, e o próprio comentarista nota que uma defesa mais bem preparada poderia ter levado a discussão para outro lado [@sookman2024]. Não encontramos, nesta busca, uma decisão brasileira equivalente.
:::

O caso serve à Maré Alta por três motivos. O setor é o dela. O erro não foi um absurdo: era uma resposta plausível. E a defesa que falhou é a primeira que ocorre a qualquer empresa: "foi o sistema". Ana Luísa Nunes, em tese de doutorado na Universidade de Brasília, chega por outra via a uma ideia vizinha para o Brasil: a inteligência artificial é um **instrumento** de quem a emprega, e as regras atuais de responsabilidade dão conta dela [@nunes2023].

## A ordem judicial que passou por cima dos trinta dias
Em 2025, no processo do New York Times contra a OpenAI, a Justiça americana mandou a empresa guardar conversas que normalmente seriam apagadas. A ordem atingiu usuários comuns e clientes da API sem acordo de retenção zero. Não atingiu quem tinha esse acordo, nem os planos Enterprise e Edu. A obrigação de guardar dados novos terminou em 26 de setembro de 2025. Uma parte do que foi guardado entre abril e setembro continuou retida, em separado [@openainyt2025]. O relato é da própria empresa, que é parte no processo.

Empresas que não tinham nada com a briga viram o prazo do contrato ser suspenso. Nenhum fornecedor descumpriu nada: todo contrato lido para esta aula tem a ressalva "salvo exigência legal".

Tire daqui uma distinção que vale mais do que o caso. Existem três jeitos de um dado não estar lá:

1. **Prometeram apagar.** Depende da promessa e de ninguém mandar o contrário.
2. **Nunca foi guardado.** Uma ordem de preservação não alcança o que não existe.
3. **Nunca foi enviado.** Não depende de ninguém.

A escada sobe em força e em custo. A primeira passada recomendou mascarar antes de encurtar o prazo, porque mascarar depende só da agência. Aqui está um motivo mais fundo para a mesma ordem.

## Quando a política mudou para 102 milhões de pessoas
Em 26 de junho de 2024 entrou em vigor uma nova política de privacidade da Meta, que permitia usar publicações de pessoas para treinar inteligência artificial. Em 2 de julho, a autoridade brasileira de proteção de dados suspendeu a política no país, com multa diária de 50 mil reais. Só o Facebook tinha então cerca de 102 milhões de usuários ativos aqui [@anpdmeta2024].

Os motivos preliminares servem de lista para qualquer contratante: base legal inadequada, informação pouco clara sobre a mudança, obstáculos para quem quisesse se opor e dados de crianças e adolescentes sem salvaguarda. A autoridade observou também que as pessoas tinham publicado para amigos, muitos anos antes de existir aquele uso [@anpdmeta2024].

Em 30 de agosto, a suspensão caiu, com um plano de conformidade: avisos por e-mail e no aplicativo, oposição facilitada, inclusive para quem não é usuário, e nenhum dado de menores de 18 anos até a decisão final [@anpdmeta2024b]. O Idec, instituto de defesa de consumidores, criticou a volta e disse que o plano era insuficiente e que a base legal nem tinha sido bem analisada [@idec2024].

O episódio trata de rede social, e não de contrato entre empresas. Leve dele a cena para dentro da agência. Um cliente escreveu em março para perguntar da bagagem. Em outubro, a agência decide usar as conversas antigas para melhorar o assistente. Ela mudou o uso de um dado que já tinha, do mesmo jeito. A pergunta da autoridade serve igual: **a pessoa esperava por isso quando escreveu?**

## Encurtar o prazo também tem preço
Seria cômodo concluir que guardar menos é sempre melhor. Uma situação da agência mostra o outro lado. Um cliente reclama: "o assistente me disse que o reembolso era total". Sem o registro, a Maré Alta não tem como saber. Em uma ação por dano com dados pessoais, o juiz pode inverter o ônus da prova a favor da pessoa [@lgpd2018, art. 42, § 2º]. Quem não guarda nada pode ficar sem defesa.

A saída está em separar **quem** guarda e **o quê**. A agência guarda, com ela, a resposta dada, a data, a versão do modelo e o que o sistema de voos informou, por um prazo escrito. O fornecedor não precisa guardar nada disso. São dois prazos, com dois donos, e a primeira passada tratava de um.

## A pessoa que confere vira a pessoa que leva a culpa
A decisão da agência diz que uma pessoa confere respostas sobre dinheiro. Joana lê 300 por dia. Depois de duas semanas certas, ela aprova em quatro segundos cada. Na terceira semana, passa uma errada. Quem errou?

Madeleine Elish estudou acidentes com sistemas automatizados e a forma como a imprensa os contou. Chamou de **zona de deformação moral** o que acontece com a pessoa que tinha pouco controle sobre o sistema e absorve a culpa quando ele falha, como a frente de um carro absorve a batida para proteger quem está dentro. No caso dela, a pessoa protege a tecnologia [@elish2019, p. 40-41].

A cláusula "revisão humana" pode ser isso: um lugar para pôr a culpa. Três testes separam uma revisão de verdade de um para-choque.

- **Ela tem tempo?** Divida as horas pelas respostas. Quatro segundos não é revisão.
- **Ela tem com o que comparar?** Quem confere vê a regra da tarifa ao lado da resposta, ou só a resposta?
- **Ela pode dizer não?** E quantas vezes disse no último mês? Se foram zero, ou o modelo é perfeito ou ninguém está olhando.

Joana foi quem fez a pergunta certa na reunião. Seria uma ironia triste que o contrato a transformasse em culpada.

## O contrato bom que ninguém configurou
Cenas fictícias, montadas com peças que as documentações mostram possíveis.

**A região que faltou.** Samir desligou a guarda em São Paulo. Em um dia de sobrecarga, o programa passou a chamar outra região, onde ninguém tinha configurado nada. O padrão de lá era o do modelo.

**O recurso novo.** Alguém ligou a busca na internet para o assistente saber de greves. No serviço do Google em nuvem, usar a busca faz com que consultas derivadas das perguntas fiquem guardadas por até três dias, sem opção de desligar; para retenção zero, a empresa indica outro recurso [@vertexretencao2026]. O contrato previa isso. Quem ligou o botão não leu.

**O reserva.** O fornecedor caiu, e o plano de contingência mandou as mensagens para um segundo, contratado com cartão de crédito em cinco minutos. A documentação da AWS avisa desse risco com clareza: uma regra de reserva pode levar o pedido para fora, e então valem os termos de quem recebeu [@bedrockretencao2026].

Nenhuma dessas falhas é de cláusula. O dado saiu por uma decisão técnica de cinco minutos, tomada por alguém que não sabia que estava contratando. A regra que ajuda cabe em uma linha: **todo destino novo de mensagem é um contrato novo**.

Uma regra de uma linha também é esquecida às seis da tarde. Na prática da autora, que é experiência e não pesquisa, um catálogo de instruções para o modelo, os *prompts*, em formulário acaba contornado: preencher dá trabalho e não ajuda quem preenche. O mesmo conteúdo, como modelo de repositório, é usado, porque adianta o serviço. Na Maré Alta, o modelo teria três peças: a lista de destinos permitidos, com o contrato de cada um; a instrução do assistente, com a máscara já ligada; e uma verificação automática, que barra a publicação quando aparece um destino fora da lista. Samir não precisa lembrar da regra. Ele recebe o aviso na hora em que ia quebrá-la.

## Quando o assistente para de falar e começa a fazer
A Maré Alta gostou do resultado e quer o próximo passo: o assistente remarca o voo sozinho. A frase muda pouco, e o contrato muda muito. Uma resposta errada pode ser corrigida por quem a lê. Uma ação errada já aconteceu.

Três perguntas novas aparecem, e nenhum dos contratos lidos as responde pela agência. As três são da aula.

**Com que poder ele age?** O assistente que só lê reservas não consegue cancelar nenhuma. O limite de permissão é uma cláusula que o sistema cumpre sozinho.

**Quem mandou?** Um texto escondido em um e-mail encaminhado pode conter uma ordem, e o modelo pode obedecer a ela. A cliente não pediu. A agência não pediu. O registro precisa mostrar de onde veio a instrução.

**Dá para desfazer?** Separe as ações que voltam atrás em uma hora das que não voltam. As segundas pedem confirmação da própria cliente, na tela, com o valor escrito.

O contrato do fornecedor continua dizendo que a responsabilidade pelo uso é de quem usa. Quanto mais o assistente faz, maior é a parte da frase que cabe à agência.

## O que o contrato não alcança
**Quem não assinou.** A cliente do velório não leu nada, não escolheu o fornecedor e não sabe que ele existe. A lei a protege, e o contrato foi escrito entre outras duas partes. Dizer a ela, na primeira tela, que uma máquina responde, que empresa processa e como falar com uma pessoa custa duas frases.

**Quem não pode recusar.** Se o assistente for o único canal, "ao continuar, você concorda" deixa de ser uma escolha. Pessoas idosas, com deficiência visual, com pouca leitura ou em pânico pagam primeiro por um canal único. Um telefone que atende é também uma cláusula de proteção de dados: é por ele que passa quem não quer escrever o que aconteceu.

**O poder de quem vende.** Pandit e colegas descrevem termos em que a pessoa responde pelo que o sistema gera, sem receber informação nem controle sobre como ele gera [@pandit2026, p. 5-6]. Uma agência pequena está nessa posição diante do fornecedor e, ao publicar o próprio aviso, pode colocar os clientes na mesma posição diante dela. Repare no que você está prestes a repassar.

**Quem trabalha.** O assistente registra também o que Joana escreve, em quantos segundos e com que correções. Esse registro nasce para melhorar o sistema e pode acabar em uma avaliação de desempenho. Se a agência não pretende fazer isso, escreva que não fará, e apague o que não for usar. Se pretende, a conversa é outra, e precisa acontecer antes, com as pessoas e com quem cuida de relações de trabalho.

## Em defesa do teto
É tentador ler o teto de doze meses como má-fé. Tente o lado de lá. O fornecedor vende por centavos um serviço usado para fazer poema e para orientar quem perdeu o voo. Ele não vê o uso, não escolhe o cliente e não sabe quanto vale uma resposta errada em cada lugar. Se respondesse por tudo, teria de cobrar de todos como se todos fossem hospital, ou recusar quem parecesse arriscado. A agência pequena seria a primeira recusada.

O argumento é bom, e tem um limite. Ele justifica não cobrir o que o fornecedor não pode ver nem controlar. Não justifica limitar o que só ele controla: vazar o que estava guardado com ele, treinar depois de prometer que não, trocar o modelo sem avisar. Repare que o contrato da OpenAI tira do teto alguns casos, como culpa grave [@openaicontrato2026, item 14.2].

Daí sai um pedido que um fornecedor razoável consegue ouvir: "aceito o teto para erro de resposta, que é nosso. Quero um teto maior, ou nenhum, para o que acontecer com os dados **enquanto estiverem com vocês**". Pedir tudo ilimitado encerra a conversa. Pedir o que segue o controle a começa.

## A crítica de quem acha que contrato é distração
Há quem diga que toda essa conversa serve para dormir tranquilo. A cláusula não impede nada, o fornecedor é grande demais para ser cobrado e o caminho seria rodar um modelo aberto em casa.

A crítica acerta no diagnóstico. Um teto de doze meses de fatura não assusta ninguém, e verificar é difícil. Ela pula o preço da alternativa. Rodar em casa troca um risco de contrato por riscos de operação: atualizar, proteger, medir, atender à noite. A primeira passada recusou essa opção por falta de equipe, e a razão continua boa.

As duas posições têm a sua condição. Quando o dado é tão sensível que não deveria sair por promessa nenhuma, como prontuário ou denúncia, o contrato é a ferramenta errada, e o modelo local, mesmo pior, pode ser a certa. O modelo da dissertação da UnB foi feito com essa ideia: acha menos dados do que os grandes, e roda dentro de casa [@souzafilho2025, p. 36]. Quando o dado é comum e pode ser reduzido, contrato mais máscara mais desenho resolvem a maior parte, por menos.

Existe ainda a terceira opção, a de não usar. Se o assistente responde a perguntas que uma página bem escrita responderia, a página não guarda nada, não inventa e não se aposenta.

# agora
## As seis perguntas, prontas para enviar
Copie, troque os nomes e mande por escrito. A terceira coluna diz o que uma boa resposta traz.

| Pergunta | Por que perguntar assim | Sinal de boa resposta |
|---|---|---|
| Vocês usam o que enviamos para treinar, avaliar ou **melhorar** qualquer produto? | "Treinar" é estreito | Cita o item do contrato e diz quem pode autorizar exceção |
| Que cópias existem, onde, por quanto tempo, e o que faz cada prazo aumentar? | "Por quanto tempo guardam?" recebe um número só | Uma tabela por tipo de cópia e por recurso |
| Em que situações uma pessoa pode ler, de que empresa e de que país? | Suporte e revisão de abuso são pessoas | Diz quem, com que registro, e como desligar |
| Em que países se guarda e se processa, e que base a lei brasileira tem ali? | São dois lugares | Traz as cláusulas-padrão brasileiras |
| Com quanto tempo avisam antes de trocar ou aposentar o modelo, e onde isso está escrito? | A página pode mudar | Prazo no contrato e nome de modelo com data |
| Se uma resposta errada causar dano, o que vocês pagam, até quanto e em que casos? | A resposta honesta costuma ser "nada" | Diz o teto e o que fica de fora |

Uma resposta "não sabemos" com data para saber vale mais do que um "sim" sem documento.

## A folha de uma decisão, preenchida
Caso fictício, no formato que cabe em uma página.

**Uso.** Responder dúvidas sobre bagagem, horário e remarcação. **Não faz:** negar reembolso, falar de saúde, dar preço final.

**Dados.** Entra texto livre. A máscara troca CPF, passaporte, telefone e e-mail. Medida em 400 conversas conferidas por duas pessoas: passou algum dado em 9%. **Se passar de 12%,** desliga.

**O que está garantido.** Não treinar nem melhorar: item 4.2. Guarda de 30 dias: anexo de dados. Região: configuração, com captura de tela de 12 de janeiro. Troca de modelo: 90 dias, no pedido assinado.

**O que não está.** Dano por resposta errada: teto de 14.400, e resposta errada não é descumprimento. **Fica conosco.** Tratamos com busca no sistema de voos, conferência de respostas sobre dinheiro e uma reserva no orçamento.

**Quem assina o risco.** Beatriz. **Revisão.** Em 90 dias, ou a cada modelo novo, recurso novo ou destino novo.

A linha "o que não está" é a mais útil da folha. Uma decisão que só lista garantias não foi lida até o fim.

## O aviso da primeira tela
A mensagem que o cliente lê antes de escrever é a única parte deste trabalho que ele vê. Este modelo tem quatro frases, no caso fictício:

::: exemplo Texto do aviso
Você está falando com um assistente automático da Maré Alta. Ele pode errar: horário e valor valem quando aparecem com o link da reserva. Para responder, usamos o serviço de outra empresa, que guarda a conversa por até 30 dias; não envie documentos por aqui. Para falar com uma pessoa, escreva "pessoa" a qualquer momento.
:::

Cada frase faz um serviço: diz que é máquina, diz em que confiar, diz para onde vai e dá uma saída. O aviso não afasta a responsabilidade da agência. Ele evita parte dos danos, o que é melhor.

Teste-o com três pessoas que não trabalham ali. Peça que expliquem, com as palavras delas, o que acontece com a mensagem. Se alguém disser "fica só entre nós", reescreva.

## Uma conversa sobre o desconto
Cena fictícia. O fornecedor oferece 20% se puder usar as mensagens para "melhorar o serviço". Beatriz quer aceitar; Samir pede dez minutos.

**Beatriz:** "São 240 por mês. Todo mundo faz."

**Samir:** "Posso perguntar o que é melhorar?"

**Beatriz:** "Pergunta para ele."

**Samir, por escrito:** "Que uso, por quem, por quanto tempo, e como retiramos uma mensagem depois?"

**Fornecedor:** "Avaliação de qualidade e desenvolvimento. Depois de incorporada, a mensagem não pode ser retirada."

**Beatriz:** "Não pode ser retirada?"

**Samir:** "Se a cliente do velório pedir para apagar, a gente vai ter de dizer que vendeu por 240 reais e que não volta."

**Beatriz:** "E se a gente mandasse conversas inventadas?"

**Samir:** "Aí eu topo. Escrevo duzentas, com a Joana. Ele ganha exemplo de viagem, e ninguém perde nada."

Samir não disse que era ilegal, porque não sabia. Perguntou, e a resposta fez o trabalho. Também havia algo de bom para propor no lugar.

## Na segunda-feira, em uma hora
1. Liste todo lugar da empresa para onde texto de cliente é enviado a um modelo, inclusive a conta pessoal de alguém. Pergunte sem ameaça, ou a lista virá curta.
2. Para cada um, escreva que contrato vale. "Nenhum" é uma resposta frequente.
3. Pegue o mais usado e abra a página de guarda de dados. Anote a data da leitura.
4. Leia vinte mensagens reais, com quem atende. Conte quantas trazem algo que você não pediu.
5. Escolha uma coisa para parar de enviar ainda nesta semana.

## Exercícios

::: exercicio 1. Três frases de vendas
Reescreva cada frase como pergunta que não aceita "sim" como resposta: (a) "Seus dados são 100% seguros." (b) "Somos aderentes à LGPD." (c) "O modelo nunca muda sem aviso."
:::
::: solucao
(a) "Que incidentes vocês tiveram nos últimos dois anos, em quanto tempo avisaram os clientes, e posso ver o último relatório de auditoria?" (b) "Em que papel vocês atuam em cada tratamento, que cláusulas-padrão usam para a transferência e quem é a pessoa encarregada?" (c) "Qual foi a última mudança, quando avisaram, por que canal, e em que item do contrato está o prazo?"

Uma pergunta boa pede um fato com data ou um documento. Aceite outras formulações que façam isso.
:::

::: exercicio 2. Quanto a máscara precisa acertar
Uma clínica quer que no máximo 5% das mensagens com quatro dados pessoais deixem passar algum. (a) Que acerto por dado é preciso, supondo independência? (b) Com 98% por dado, quantas de 1.000 mensagens dessas escapam? (c) Diga um motivo para o resultado real ser pior.
:::
::: solucao
(a) $r^4 \ge 0{,}95$, logo $r \ge \sqrt[4]{0{,}95} \approx 0{,}987$, ou 98,7%. (b) $1 - 0{,}98^4 \approx 0{,}078$, cerca de 78. (c) Os acertos não são independentes: a pessoa que escreve de um jeito que a máscara não conhece escreve assim a mensagem toda. Também vale: a máscara foi medida em textos diferentes dos da clínica.
:::

::: exercicio 3. A nota igual
O modelo A acerta 170 de 200, e o B acerta 172. Comparando uma a uma, 16 que A acertava B erra, e 18 que A errava B acerta. (a) Confira que os números fecham. (b) A troca é segura? (c) Que informação falta?
:::
::: solucao
(a) $170 - 16 + 18 = 172$. (b) A nota não diz. Trinta e quatro respostas mudaram, 17% do total. A diferença entre 16 e 18 é compatível com acaso, então não há sinal de que B seja melhor nem pior **na média**. (c) Quais são as 16. Se estiverem todas em remarcação, o assistente piorou no assunto que mais custa. Falta também saber a gravidade de cada erro e se o conjunto de 200 se parece com as perguntas de hoje.
:::

::: exercicio 4. Quem guarda o quê
Para cada item, diga quem deveria guardar, por quê e até quando, em uma frase: (a) a pergunta da cliente; (b) a resposta do assistente; (c) a versão do modelo; (d) o CPF digitado por engano; (e) a tarifa mostrada.
:::
::: solucao Uma resposta possível
(a) A agência, mascarada, pelo prazo em que uma reclamação ainda pode chegar, definido com o jurídico. (b) Idem, porque é a prova do que foi dito. (c) A agência, junto da resposta, senão ninguém reproduz o erro. (d) Ninguém: trocar por código na entrada e não gravar o original. (e) A agência, com hora e origem, porque a tarifa muda. O fornecedor não aparece em nenhuma linha. Se ele guarda alguma, é por necessidade dele, e o contrato precisa dizer qual.
:::

::: exercicio 5. Desenhe o incentivo
Um fornecedor pode proteger melhor os dados por um custo $c$. Se não proteger, um vazamento acontece com chance $p$ e causa um dano $D$ aos clientes finais. O contrato limita o que ele paga a $T$, menor que $D$. (a) Quando ele protege por interesse próprio? (b) Quando seria bom para todos que protegesse? (c) Em que faixa de custos o contrato falha? (d) Diga dois jeitos de encolher essa faixa sem aumentar $T$.
:::
::: solucao
(a) Protege se o que gasta é menor do que o que deixaria de pagar: $c < pT$. (b) É bom para o conjunto se $c < pD$. (c) Na faixa $pT < c < pD$, proteger compensaria para todos, e ele não protege. A faixa é tanto maior quanto mais baixo o teto em relação ao dano.

(d) Diminuir $D$, enviando menos dados: o lado direito encolhe até perto do esquerdo. Acrescentar perdas que não passam pelo contrato, como sanção de autoridade, reputação, ou a saída fácil do cliente, que funciona como um $T$ maior sem mexer na cláusula. Exigir a proteção como **ato**, e não como resultado, com auditoria: a obrigação deixa de depender da conta dele. O modelo ignora que o próprio cliente também pode reduzir $p$, e que um $T$ muito alto encarece o preço ou afasta o fornecedor.
:::

::: exercicio 6. Caso de qualificação: a ouvidoria da cidade
Uma prefeitura fictícia, com 300 mil habitantes, quer um modelo de linguagem para resumir e encaminhar as mensagens da ouvidoria. Os fatos:

- Chegam 900 mensagens por dia. A fila atual é de 11 dias.
- Uma amostra de 200 mostrou que 14% falam de saúde, 6% trazem denúncia contra servidor e 3% citam criança.
- O fornecedor A é estrangeiro, com o melhor modelo. Guarda 30 dias, oferece retenção zero em uma lista de modelos, processa fora do Brasil, tem teto de 12 meses e avisa 60 dias antes de aposentar.
- O fornecedor B é brasileiro, revende o modelo de A em português, com foro local e teto de 24 meses. Não respondeu se guarda cópia própria.
- A equipe técnica, de duas pessoas, testou um modelo aberto em casa: acerta o encaminhamento em 81% das mensagens. O de A acerta 90%.
- O sindicato teme que as denúncias identifiquem quem denunciou.
- A secretária quer anunciar o serviço em 40 dias.

Recomende em até uma página. Diga o que faz com as denúncias.
:::
::: solucao Uma resposta defensável, comentada
**Recomendação.** Separar o fluxo antes de escolher fornecedor. A tela pergunta o assunto. Denúncia e assunto com criança **não passam por modelo externo**: vão direto a uma pessoa, em fila própria. Para o resto, usar o modelo aberto em casa por 60 dias, como sugestão de encaminhamento, com quem atende confirmando. Em paralelo, mandar as seis perguntas a A e B. O anúncio em 40 dias fala da nova fila de denúncias e do prazo menor, e não de inteligência artificial.

**Por quê.** O problema da cidade é a fila de 11 dias, e não a falta de um modelo. Com 900 mensagens, 81% de acerto encaminham bem cerca de 729 por dia; 90%, cerca de 810. A diferença é de 81 mensagens, que uma pessoa corrige porque alguém já ia ler. Em troca, nada sai. Uma denúncia identifica pelo conteúdo mesmo sem nome: o setor, o turno, o que foi visto. A máscara não resolve isso, como o estudo de Zurique mostrou para outros textos.

**O que se aceita perder.** Nove pontos de acerto, e a manutenção de um sistema por uma equipe de duas pessoas. O segundo é o risco sério desta resposta. Se uma das duas sair, o plano muda.

**O que faria mudar de ideia.** B responder por escrito que não guarda cópia, com retenção zero contratada para o modelo usado e cláusulas-padrão brasileiras. Aí as mensagens comuns podem ir para fora.

**Outra resposta defensável.** Contratar B já, só para as mensagens comuns, com máscara medida, porque uma equipe de duas pessoas operar um modelo é o elo mais fraco. Depende da resposta que falta, e por isso não pode começar antes dela.

**Critérios de correção.** Vale mais quem: trata a denúncia como caso à parte; percebe que até 23% das mensagens têm tema delicado (os três grupos podem se sobrepor), e que a separação depende de as pessoas marcarem o assunto certo; nota a pergunta sem resposta de B; compara o ganho de acerto com quem vai conferir de todo modo; inclui o sindicato; e diz o que anuncia. Vale menos quem escolhe por acerto ou por nacionalidade, supõe que retenção zero resolve a denúncia ou promete os 40 dias sem dizer para quê. Contratação pública tem regra própria, e a resposta deve dizer que o jurídico e o controle interno entram no começo.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** O que muda, e com que frequência, nas páginas de fornecedores de IA que descrevem guarda de dados e aposentadoria de modelos?

**Método.** Escolha seis fornecedores e as páginas correspondentes. Salve uma cópia por semana durante quatro meses. Classifique cada mudança: mais proteção, menos proteção, esclarecimento ou forma. Duas pessoas classificam em separado e comparam.

**Dado.** As páginas públicas e, onde houver, cópias antigas em arquivos da internet.

**Ameaças.** A página não é o contrato, e uma mudança de texto pode não mudar a prática. O arquivo tem buracos. Seis fornecedores não representam o mercado. E quem classifica tende a ver piora em texto confuso: por isso a segunda pessoa.

# lembrar
## O que está firme, o que é indício e o que é aposta
**Está escrito.** Treinar, guardar, ler, processar e aposentar são cláusulas diferentes, com prazos diferentes. Nos contratos comerciais lidos, conferir a resposta cabe a quem usa, e há teto. Para o consumidor brasileiro, a empresa que atende não se livra com um aviso.

**Foi medido.** Modelos podem devolver trechos do treino. Podem deduzir quem escreveu a partir de um texto sem nomes. O mesmo nome de serviço já mudou de comportamento em três meses. Uma máscara que vai muito bem no próprio teste pode ir bem pior em textos novos. Cada medida vale para os modelos e os textos daquele estudo.

**É indício.** Termos de adesão são, em geral, favoráveis a quem os escreve. As amostras são de produtos abertos ao público e de um período só.

**É aposta.** Que o seu fornecedor cumprirá o que assinou. Costuma ser uma boa aposta. Continue chamando pelo nome.

## Três desacordos que ainda não terminaram
**Guardar para proteger ou não guardar para proteger?** Fornecedores dizem que certos abusos só aparecem quando se olham muitas mensagens juntas. Clientes regulados dizem que não podem deixar cópia fora. A resposta de 2026, guardar na nuvem do cliente com análise automática, atende os dois lados em parte. Falta saber quão bem a análise funciona e quem a audita. Os anúncios são dos próprios fornecedores [@openaizdr2026; @anthropicefs2026].

**Quem deveria pagar pelo erro do modelo?** Uma posição diz: quem usa, porque escolheu onde usar. Outra diz: quem fabrica, porque só ele pode melhorar. Cobbe e colegas observam que os dois enxergam pedaços: o fornecedor não conhece o uso, e quem usa não conhece o modelo [@cobbe2023, p. 8-9]. A resposta provável é uma divisão, e os contratos de hoje dividem de um jeito só.

**Lei nova ou lei que já existe?** No Brasil, a Câmara aprovou em 16 de dezembro de 2026 a urgência para votar o projeto do marco legal da inteligência artificial, com deputados reclamando de não conhecer o texto final [@mobiletime2026]. Até 28 de dezembro, não encontramos notícia de votação do mérito. Nunes sustenta que as regras atuais de responsabilidade já alcançam o dano causado com IA [@nunes2023]. Para quem assina um contrato nesta semana, valem a lei de dados e a de consumo, e uma cláusula que mande rever o texto quando houver lei nova.

## Problemas em aberto, e como investigar
**Alguém consegue provar o apagamento?** Hoje se confia em auditoria e em declaração. *Pergunta:* que evidência técnica convenceria um terceiro? *Método:* isca com dado inventado e pedido de exclusão, repetido em vários serviços. *Ameaça:* não achar a isca não prova que ela sumiu.

**Quanto a revisão humana pega?** Quase toda decisão de contratação promete uma pessoa conferindo. *Método:* plantar erros conhecidos em uma fração das respostas e medir quantos são pegos por hora de trabalho e por hora do dia. *Ameaça:* quem sabe que há erro plantado olha melhor. E é preciso combinar com as pessoas, e nunca usar o resultado para puni-las.

**Os contratos negociados são melhores?** As pesquisas leem termos públicos. Os contratos fechados entre empresas ficam em gavetas. *Dado possível:* contratações públicas, que precisam ser divulgadas. *Ameaça:* o setor público negocia de um jeito próprio.

## O que faria esta aula mudar de ideia
Se fornecedores passassem a responder por erro de resposta, com teto ligado ao dano, a seção sobre a agência no meio perderia a força. Se aparecesse uma máscara que resistisse à dedução, e não só à busca de padrões, a ordem "envie menos" poderia ceder lugar a "envie mascarado". Se a lei brasileira fixar deveres na cadeia, metade das perguntas vira obrigação, e sobram as que só a sua empresa pode responder. As páginas citadas mudam: antes de usar um prazo desta aula em uma reunião, abra a página e anote a data.

## Para quem está começando
Você não precisa entender de redes neurais para fazer diferença aqui. Precisa da pergunta de Beatriz: **onde está escrito?** Faça-a com curiosidade, e não como acusação. Quem vende costuma gostar de um cliente que lê.

E guarde a imagem da mensagem das 23h40. Por trás de "dado pessoal" há alguém com pressa, contando mais do que queria a uma máquina, porque precisa de ajuda. O contrato é a parte do cuidado que ela nunca vai ver.
