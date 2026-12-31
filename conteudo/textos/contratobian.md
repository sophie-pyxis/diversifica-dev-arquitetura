# ideia
## "Aderente" é uma relação, e faltam dois dos três termos
A primeira passada trocou a palavra "aderente" por cinco itens: versão, operações, teste, prazo e consequência. Vale entender por que a palavra sozinha não se confere, porque o mesmo defeito reaparece em toda cláusula que cita um padrão.

"Pedro é mais alto" não é verdade nem mentira. Falta dizer mais alto que quem. Com "o produto é aderente" acontece igual. Jan Tretmans, em um dos textos que fundaram o teste formal de conformidade, define a coisa assim: conformidade é uma **relação** entre um modelo do que foi construído e uma especificação. Antes de testar, é preciso definir a relação, ou nenhum teste útil pode ser criado [@tretmans1996, p. 53].

::: definicao Aderência, nesta aula
Uma afirmação de aderência tem três termos: o **produto**, com a sua versão; a **especificação**, com a sua versão; e a **regra de comparação**, que diz o que precisa coincidir e como se confere. Sem os três, a frase não pode ser cumprida nem descumprida.
:::

O vendedor do Norte deu o primeiro termo e um pedaço do segundo. A regra de comparação ficou por conta da imaginação de cada um: para ele, três nomes iguais; para Lígia, uma consulta que não mexe em nada.

## O padrão poderia trazer a regra, e o BIAN não traz
Quem escreve um padrão pode incluir a regra de comparação dentro dele. O W3C, que cuida dos padrões da web, exige isso das suas próprias especificações: uma **cláusula de conformidade**, que diz o que pode ser conforme e como [@w3cqa2005, seção 2.1.1]. O documento recomenda ainda oferecer a frase pronta para quem for declarar conformidade, com versão, tipo de produto e data, porque declarações vão aparecer de qualquer jeito, inclusive em contratos de compra [@w3cqa2005, seção 2.1.2].

Procuramos algo assim no BIAN. No guia de 2020, a palavra "conforme" aparece como intenção: dois fornecedores que seguem o padrão deveriam poder ser trocados sem grande abalo [@bianguia, p. 56 e 75]. Não achamos, nas páginas lidas, uma lista do que é preciso cumprir para usar a palavra. Nas notas da versão 14.0 também não [@bian14]. Existe uma certificação de produto, conduzida por um grupo de trabalho da associação [@biancert]. As regras dela não estavam em página aberta que pudéssemos ler.

A conclusão é prática. **Se o padrão não traz a regra de comparação, o contrato precisa trazer.** Quem compra escreve a cláusula de conformidade que faltou.

## Quatro palavras que o vendedor troca sem avisar
| Palavra | O que afirma | O que não afirma |
|---|---|---|
| **Alinhado** | Alguém comparou o produto com o padrão e fez um mapa | Que o mapa está completo ou certo |
| **Conforme** | O produto cumpre uma lista de exigências, por um critério dito | Que funciona com o seu sistema |
| **Interoperável** | Trocou mensagens com **estes** outros produtos e deu certo | Que cumpre o padrão, nem que funciona com outros |
| **Certificado** | Alguém autorizado examinou uma versão, em uma data, com um escopo | Que a versão de hoje passaria |

A terceira linha surpreende. Dois autores ligados ao ETSI, o instituto europeu de padrões de telecomunicação, avisam nos dois sentidos: um componente conforme nem sempre conversa com os outros, e sistemas que conversam entre si podem não ser conformes. Os dois testes se completam. O de conformidade é minucioso e estreito; o de interoperabilidade é largo e menos minucioso [@etsi2008, p. 19 e 20].

```svg alt="Dois círculos que se cruzam: cumprir o padrão e conversar com o seu sistema. Há produtos só em um, só no outro e nos dois" legenda="À esquerda, um produto conforme que não conversa com você. À direita, um que conversa hoje e que não segue o padrão. O meio pede os dois testes."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><circle cx="146" cy="142" r="100" fill="#6aaeff" fill-opacity=".16" stroke="#6aaeff" stroke-width="2.5"/><circle cx="254" cy="142" r="100" fill="#34d399" fill-opacity=".16" stroke="#34d399" stroke-width="2.5"/><text x="110" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">cumpre o padrão</text><text x="292" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">conversa com você</text><text x="102" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">conforme,</text><text x="102" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">e trava no</text><text x="102" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">seu sistema</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">os dois</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">testes</text><text x="200" y="172" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">passaram</text><text x="300" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">funciona,</text><text x="300" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">e sai do</text><text x="300" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">padrão</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">Dois círculos, dois testes diferentes.</text></svg>
```

Em um contrato, escolha a palavra pela pergunta que você tem. "Vai ser possível trocar de fornecedor?" pede conformidade. "Vai conversar com a nossa conta corrente em março?" pede interoperabilidade. São duas cláusulas, com dois testes.

## "BIAN 14.0" ainda não diz qual arquivo
O segundo termo da relação é a especificação. A primeira passada pediu a versão, e isso resolve metade. Na versão 14.0, o repositório público traz **duas** famílias de arquivos REST para os mesmos domínios. Uma usa o modelo de objetos do BIAN. A outra é ampliada com o ISO 20022 e anotada para DDD [@bianrepo]. Comparamos as duas por programa, em 30 de dezembro de 2026.

| O que comparamos | Família do modelo de objetos | Família ampliada com ISO 20022 |
|---|---|---|
| Domínios | 258 | 258 |
| Operações, somando todos | 4.580 | as mesmas 4.580 |
| `PaymentOrderInitiation`: estruturas de dados | 137 | 52 |
| `PaymentOrderInitiation`: estruturas com o mesmo nome nas duas | 35 | 35 |
| `PaymentOrderInitiation`: propriedades declaradas | 522 | 317 |

Os endereços coincidem em todos os 258. O conteúdo das mensagens não. Um fornecedor pode entregar a primeira família, outro a segunda, e os dois escrevem "aderente ao BIAN 14.0" sem mentir. Os produtos não trocam um pedido de pagamento entre si.

A versão, portanto, vai para o contrato com três partes: o número, a **família** e o identificador do arquivo no repositório, que não muda depois de publicado.

## Quanto dois produtos conformes podem ser diferentes
O W3C dá nome ao espaço que sobra: **variabilidade**, o quanto implementações que cumprem a mesma especificação podem diferir entre si. Ele lista sete origens. Três explicam quase tudo o que aparece em uma compra com o BIAN: a **parte coberta** (um fornece três operações, outro sete), as **escolhas deixadas em aberto** e as **extensões**. O aviso mais importante é sobre a mistura: os efeitos se multiplicam [@w3cvar2005, seção 2].

A multiplicação cabe em uma conta. Suponha que o padrão deixe em aberto cinco escolhas para uma operação, com duas opções cada: ponto ou vírgula no valor, com ou sem fuso na data, reenviar tudo ou só o que mudou, 200 ou 201 ao criar, erro com código próprio ou geral. São $2^5 = 32$ produtos, todos conformes. Dois fornecedores que escolham no cara ou coroa coincidem em tudo com chance de 1 em 32, perto de 3%.

O número real de escolhas é maior, e ninguém escolhe no cara ou coroa: há costume no setor. A conta serve para ver a direção. **Cada escolha que o contrato fixa corta o espaço pela metade.** Fixar as cinco deixa um. É o trabalho desta aula, visto de longe.

A ideia é mais velha que as APIs. Os testes de conformidade cresceram com os protocolos de telecomunicação e de redes, onde aparelhos de fabricantes diferentes precisavam conversar desde o primeiro dia. Foi ali que se firmaram o formulário do implementador, o laboratório de teste e a separação entre conformidade e interoperabilidade [@tretmans1996, p. 49 e 50; @etsi2008, p. 19]. Quem compra software de banco está chegando a um problema que outros já estudaram.

## O que fica com as vizinhas
Pedir proposta e comparar notas é de [aula:rfp]. Verificar a empresa e ler um certificado, de [aula:duedil]. O que acontece quando o contrato cala, e as cláusulas de saída, dado, auditoria e reajuste, de [aula:clausulas]. Ensaiar a saída é de [aula:saida]. O que falta em uma operação do BIAN antes de rodar foi contado em [aula:bianapi]. Medir o aprisionamento é de [aula:lockin]. Verificar conformidade **dentro** da casa, durante a construção, é de [aula:faseg]. Aqui fica uma coisa só: transformar "segue o padrão" em algo que duas pessoas que discordam possam conferir. Nada nesta aula é orientação jurídica.

# imagine
## O provador acerta no gesto e esconde quem escolheu o tapete
O sapato com 40 na caixa ensina o essencial: o número é uma promessa, e andar até a porta é a prova. Acerta também em pedir a prova a **cada** pessoa, e não a uma só.

A imagem esconde três coisas. **O sapato não sabe que está sendo provado.** Um fornecedor sabe, e pode preparar o produto para aquela caminhada. **O tapete da loja é macio.** O ambiente de testes também. **Quem escolheu a caminhada?** Se o vendedor de um dos pares sugeriu o trajeto, o outro vendedor vai reclamar, e talvez com razão. As três viram seções desta aula.

E há uma quarta. No sapato, "serve" é julgado por quem calça. Em um contrato, quem usa é o atendimento, quem compra é outra área, quem assina é uma terceira, e o fornecedor discute com a quarta. Por isso a prova precisa estar escrita.

# preveja
## "O arquivo é oficial, então segui-lo é seguro"
É a previsão mais natural, e um caso concreto a derruba. Abrimos os 258 arquivos da família ampliada com ISO 20022, na 14.0, e olhamos o que cada operação declara para **sucesso**, o código 200. Em 1.160 das 4.580 operações, a resposta de sucesso aponta para a estrutura de **pedido inválido**, a mesma do erro 400. São todas de POST ou PUT, espalhadas por 237 dos 242 domínios que têm operações [@bianrepo].

Criar um pedido de pagamento é uma delas. Um fornecedor que gere o código direto desse arquivo devolverá, quando tudo der certo, uma mensagem com a forma de erro. E estará **conforme ao arquivo**. O sistema do banco, que espera os dados do pedido, receberá código, situação e texto.

Na outra família da mesma versão, contamos zero casos. Na versão 13.0, abrimos três arquivos da família ampliada, e o defeito já estava lá; em três da 12.0, não. Parece um tropeço da ferramenta que gera os arquivos, e essa explicação é palpite nosso. Se você usar a família, confira se foi corrigido e avise a associação.

A lição não é sobre o BIAN. Todo padrão publicado tem erros. A cláusula "conforme o arquivo" compra os erros junto. Mais adiante aparece a frase que evita isso.

## "Tem certificado, então está resolvido"
Uma empresa que passou pela certificação do BIAN contou o que encontrou. A SunTec, que vende sistemas de tarifas e cobrança a bancos, mapeou mais de 70 domínios e obteve conformidade com a versão 11.0 e depois com a 12.0. No relato publicado pela própria associação, ela lista quatro obstáculos. O quarto interessa aqui: a certificação testava a **forma rígida** do pedido e da resposta, e não se os dois lados queriam dizer a mesma coisa. O texto registra que o BIAN reconheceu o problema e que uma solução estava em discussão [@suntec2026, p. 3].

Isso é raro e valioso: quem ganhou o selo explica o que ele não olha. O defeito também não é exclusivo. A Ed-Fi, que mantém padrões de dados escolares nos Estados Unidos, escreve no próprio site que a sua certificação é uma verificação técnica e que não garante a consistência completa do significado, porque ligar um campo a outro é um ato de interpretação. O exemplo dela é ótimo: um aluno que perde a primeira aula esteve presente? Cada escola responde de um jeito, e o teste só consegue ver que um valor foi enviado [@edfi].

## "Passou nos três testes, então funciona"
Passar em três testes prova que passou em três testes. Suponha que o defeito apareça em 2 de cada 100 pedidos, sorteados ao acaso. A chance de ele aparecer ao menos uma vez em $n$ pedidos é $1-(1-p)^n$.

| O defeito aparece em | 20 pedidos | 50 pedidos | 150 pedidos |
|---|---|---|---|
| 10% dos casos | 88% | 99,5% | quase 100% |
| 2% dos casos | 33% | 64% | 95% |
| 0,5% dos casos | 10% | 22% | 53% |

Com 20 pedidos, um defeito de 2% escapa em duas de cada três vezes. A conta supõe casos sorteados e independentes. A regra para zero falhas em uma amostra está em [aula:saida].

Agora retire a suposição do sorteio. Se o fornecedor **conhece** os 50 pedidos antes, a chance de detectar um produto preparado para eles é zero. Escreva um palpite: isso acontece de verdade, em produtos sérios, com dinheiro público? A resposta está em "Quebre de propósito".

# rodar
## Três peneiras, e só a última pega quem decorou
A primeira passada comparou Norte e Sul. Entra um terceiro fornecedor fictício, o Leste. Ele usa os nomes do BIAN e recebeu o roteiro de testes com duas semanas de antecedência: criar um pedido de 100, alterar para 120, consultar três vezes.

O programa passa os três fornecedores por três peneiras: os nomes, o roteiro publicado e 50 casos sorteados. É uma imitação pequena, em memória, sem rede nem banco de dados.

```python rodar
import random


class Sul:
    """Nomes próprios, comportamento certo."""

    nomes = {"novo-pedido", "ajuste", "consulta"}

    def __init__(self):
        self.valor, self.estado = 0, "vazio"

    def criar(self, valor):
        self.valor, self.estado = valor, "criado"

    def alterar(self, valor):
        self.valor = valor

    def consultar(self):
        return self.valor, self.estado


class Norte(Sul):
    """Nomes do BIAN; consultar mexe no estado."""

    nomes = {"Initiate", "Update", "Retrieve"}

    def consultar(self):
        antes = self.valor, self.estado
        self.estado = "visto"
        return antes


class Leste(Sul):
    """Decorou os valores do roteiro publicado."""

    nomes = {"Initiate", "Update", "Retrieve"}

    def alterar(self, valor):
        if valor == 120:
            self.valor = valor


def prova(fornecedor, primeiro, segundo):
    p = fornecedor()
    p.criar(primeiro)
    p.alterar(segundo)
    vistas = {p.consultar() for _ in range(3)}
    return vistas == {(segundo, "criado")}


def sorteados(fornecedor, n=50):
    dado = random.Random(2026)
    casos = [dado.sample(range(1, 5000), 2) for _ in range(n)]
    return sum(prova(fornecedor, a, b) for a, b in casos)


pedidos = {"Initiate", "Update", "Retrieve"}
print("fornecedor  nomes  roteiro 100->120  sorteados")
for f in (Norte, Sul, Leste):
    nomes = "sim" if f.nomes == pedidos else "não"
    roteiro = "passa" if prova(f, 100, 120) else "falha"
    print(f"{f.__name__:<11} {nomes:<6} {roteiro:<17}", end=" ")
    print(f"{sorteados(f)} de 50")
```

Leia por coluna. A peneira dos nomes reprova o único que funciona. O roteiro publicado pega o Norte e deixa o Leste passar. Os sorteados pegam os dois. O Leste não é um monstro: alguém corrigiu o que o teste apontava, com o prazo apertado, e parou quando ficou verde.

Repare na forma do teste sorteado. Ele não guarda respostas prontas. Ele afirma uma **propriedade**: depois de alterar, três consultas devolvem o valor novo e o estado não muda. Uma propriedade vale para qualquer valor, e por isso dá para publicá-la inteira sem entregar o gabarito. O fornecedor fica sabendo exatamente o que será exigido, e não sabe com que números.

```svg alt="Tabela de três fornecedores e três peneiras. Norte passa só nos nomes. Sul falha nos nomes e passa no roteiro e no sorteio. Leste passa nos nomes e no roteiro e falha no sorteio" legenda="Leia uma coluna por vez. Certo quer dizer que passou; xis, que falhou. Compare Sul e Leste na segunda e na terceira."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="160" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">nomes</text><text x="250" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">roteiro</text><text x="340" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">sorteio</text><rect x="10" y="44" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="72" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Norte</text><circle cx="160" cy="66" r="14" fill="#34d399"/><path d="M154 66l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="250" cy="66" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M245 61l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><circle cx="340" cy="66" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M335 61l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><rect x="10" y="102" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="130" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Sul</text><circle cx="160" cy="124" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M155 119l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><circle cx="250" cy="124" r="14" fill="#34d399"/><path d="M244 124l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="340" cy="124" r="14" fill="#34d399"/><path d="M334 124l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><rect x="10" y="160" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="188" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Leste</text><circle cx="160" cy="182" r="14" fill="#34d399"/><path d="M154 182l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="250" cy="182" r="14" fill="#34d399"/><path d="M244 182l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="340" cy="182" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M335 177l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Só o sorteio separa o Sul do Leste.</text></svg>
```

::: limite O que a imitação não mostra
O sorteio encontra defeitos que aparecem em muitos valores. Um erro que só acontece no último dia do mês, ou com dois pedidos ao mesmo tempo, continua escondido. Para esses, escreva o caso de propósito: a virada do dia, o nome com acento, o valor zero, os dois cliques seguidos. Sorteio e caso escolhido a dedo se completam.
:::

## Uma escada de provas, do papel ao dia ruim
Nem toda operação merece a prova mais cara. A Jacarandá montou uma escada. Os dias são estimativas inventadas, para três operações.

| Degrau | O que se pede | O que prova | O que deixa passar | Esforço |
|---|---|---|---|---|
| 1 | Declaração preenchida: versão, família, operações, extensões, faltas | Que alguém olhou | Declaração errada | 1 dia de leitura |
| 2 | Comparação do arquivo do fornecedor com o do padrão, por programa | Nomes, caminhos e formas | Comportamento | 1 dia |
| 3 | Propriedades com casos sorteados, em ambiente de teste | Comportamento em casos comuns | Carga, falha, simultâneos | 4 dias |
| 4 | Troca real com o **seu** sistema | Interoperabilidade com você | Outros parceiros | 5 dias |
| 5 | Falha provocada: conexão cortada, pedido repetido, serviço fora | O dia ruim | O que ninguém imaginou | 5 dias |

A escolha do degrau segue o dano. Consultar uma tabela de feriados para no 2. Criar pagamento sobe ao 5. A escada também organiza a conversa com um fornecedor pequeno: ele pode começar no 3 e ter data para o 5.

## A força de quem compra diminui a cada assinatura
A escada diz o que pedir. Falta o quando. A cada etapa, o comprador sabe mais e pode menos.

| Momento | O que ainda dá para pedir sem brigar | Se deixar para depois |
|---|---|---|
| Convite às empresas | A declaração, com a linha das faltas | Cada uma responde em um formato, e nada se compara |
| Duas finalistas | Propriedades, sorteio e a troca real com o seu sistema | Só a vencedora aceita testar, e já sem concorrente |
| Antes de assinar | Precedência, dono da tabela, mudança de versão, saída | Vira aditivo, com preço |
| Primeira entrega | Correção com prazo, pagamento ligado ao aceite | Resta reclamar |

O motivo está na posição das partes, e não no caráter delas. Antes da assinatura, um "sim" conquista o cliente. Depois, é custo. A Jacarandá pediu a declaração já no convite, e duas empresas desistiram na hora. Edgar achou ruim. Lígia lembrou que as duas teriam desistido também, só que em agosto.

## O dia do sorteio, minuto a minuto
O teorema da próxima parte pede que os valores saiam depois da entrega. Isso é um pequeno ritual, e ritual mal combinado vira briga. A Jacarandá fez assim com o Sul.

| Momento | O que acontece | Por que assim |
|---|---|---|
| Dez dias antes | As seis propriedades vão por escrito aos dois fornecedores, com a origem de cada uma | Todos sabem o que será exigido |
| Três dias antes | Cada um entrega a versão, e o identificador do pacote é anotado | O produto fica fixado |
| 9h | Uma pessoa de cada lado entra na chamada; alguém de fora da engenharia fala um número | O número vira a semente do sorteio |
| 9h05 | O programa gera os 150 casos na tela de todos | Ninguém escolheu os valores |
| 9h10 às 9h40 | A bateria roda; as falhas ficam gravadas com pedido e resposta | A discussão será sobre fatos |
| 9h40 | Quem falhou diz se reconhece a falha, ou se suspeita do ambiente | A dúvida é registrada na hora |
| Até o dia seguinte | Uma repetição, com a **mesma** semente | Separa defeito de acaso do ambiente |

A semente é o detalhe que resolve tudo. Com ela, qualquer pessoa refaz os mesmos 150 casos em casa. O teste é imprevisível antes e repetível depois.

Uma coisa deu errado, e vale contar. Na primeira vez, 11 casos falharam no Sul porque o ambiente de teste tinha um limite de 100 pedidos por minuto que ninguém anotara. A repetição mais devagar passou. O limite entrou na declaração, e a pergunta "ele existe em produção?" rendeu a conversa mais útil do dia.

## A declaração do fornecedor, preenchida
O W3C sugere que o padrão ofereça um formulário em branco, em que cada implementação marca o que cumpre, o que é opcional e o que acrescentou. Preenchido e com ligação para os testes, ele fica mais forte [@w3cqa2005, seção 2.1.2]. O BIAN tem uma ferramenta que compara APIs com as suas e dá nota [@bianportal]. Não a testamos, porque o portal pede cadastro. Enquanto a sua compra não depender dela, uma página resolve.

| Campo | Sul, preenchido |
|---|---|
| Produto e versão | Iniciação de pagamentos 6.2, publicada em 3 de março |
| Especificação | BIAN 14.0, família do modelo de objetos, `PaymentOrderInitiation`, com o identificador do arquivo |
| Operações cobertas | Initiate, Update e Retrieve do registro inteiro |
| Operações **não** cobertas | As duas operações sobre a ordem; consultas de conformidade e de confirmação |
| Nomes próprios | novo-pedido, ajuste, consulta; tabela anexa |
| Extensões | Cancelar pedido agendado, marcada como "local do Sul" |
| Onde nos afastamos do arquivo | Criar devolve 201, e não 200 |
| Erros conhecidos do padrão | Não se aplica a esta família |
| Quem declara e quando | Nome, cargo, 10 de março |
| Testes ligados | Propriedades 1 a 6, relatório anexo |

A linha mais importante é "não cobertas". Um vendedor treinado responde ao que foi perguntado. O formulário pergunta pela falta.

## A mesma cláusula, um ano depois
Suponha que a minuta diga "aderente ao BIAN em sua versão mais recente". Parece prudente. Veja o que ela compra, comparando os arquivos da 13.0 com os da 14.0 [@bianrepo].

| Domínio | Operações na 13.0 | Continuam iguais na 14.0 |
|---|---|---|
| `PartyAuthentication` | 19 | 19 |
| `CurrentAccount` | 34 | 25 |
| `PaymentInitiation` | 7 | 0: o domínio saiu, e entrou `PaymentOrderInitiation` |

Com "versão mais recente", no dia da publicação o fornecedor ficou em falta sem mexer em uma linha, e a financeira ganhou o direito de exigir uma mudança que quebra os próprios sistemas. Ninguém quis isso.

O W3C dá um conselho que serve a contratos: cite uma versão única e precisa; se quiser acompanhar as futuras, diga o que acontece quando elas mudarem [@w3cqa2005, seção 2.2.3]. Em cláusula: "Vale a 14.0. Quando sair outra, o fornecedor entrega em 60 dias a lista do que muda. A adoção depende de acordo, com convivência de 12 meses entre as duas". Os prazos são exemplo.

# linhas
## A cláusula da consulta, palavra por palavra
A primeira passada escreveu uma cláusula de cinco partes para o `Retrieve`. Agora ela passa pela mesa de quem vai querer escapar dela. Não é cinismo: é o que o advogado do outro lado fará, com educação, no dia do problema.

**"Versão: BIAN 14.0."** Qual família? Escreva o arquivo e o identificador. E escreva o que vale se o arquivo tiver erro.

**"Operação: Retrieve, a consulta do pedido."** O endereço pode mudar de nome no produto. A tabela de ligação resolve, desde que a tabela seja **anexo** do contrato, e não um documento que o fornecedor atualiza sozinho.

**"Consultar 3 vezes e comparar o estado antes e depois."** Que estado? Só o campo de situação, ou a data da última mudança também? Um serviço honesto pode registrar "última consulta em" e reprovar por isso. Escreva os campos comparados: valor, situação, data de execução, histórico.

**"Corrigida em até 10 dias úteis."** A partir de quando? Do aviso por escrito, com o registro do teste anexo. Em que ambiente? Corrigir em teste não é corrigir em produção.

**"Enquanto o teste falhar, a entrega não é aceita."** Quem roda o teste? Com que versão dele? E quem decide se a falha é do ambiente? Sem resposta, as duas partes rodam o próprio teste e cada uma está certa.

O curioso é que esta cláusula tem base no padrão. O guia do BIAN afirma que as operações de consulta e de aviso não mudam o estado do registro em nenhum aspecto [@bianguia, p. 37]. É uma das poucas frases dele sobre **comportamento**. Cite a página no contrato. Ela tira a exigência do campo "vocês inventaram isso".

## Três redações que parecem firmes e não são
Antes de aprovar uma cláusula, tente cumpri-la de má vontade. Se der, reescreva. Três frases comuns não passam nessa prova.

| A frase | Como alguém a cumpre sem entregar | Uma forma melhor |
|---|---|---|
| "O fornecedor manterá a aderência durante toda a vigência" | Diz que mantém | "Roda as propriedades antes de cada publicação e envia o relatório" |
| "A solução seguirá as melhores práticas do BIAN" | Escolhe uma prática e a chama de melhor | "Segue a declaração anexa; o que estiver fora dela é falta" |
| "Serão realizados testes de conformidade" | Faz um teste, seu, e aprova | "O comprador sorteia 150 casos por propriedade, com semente anotada; nenhum pode falhar" |

As três têm o mesmo defeito: o verbo descreve uma **intenção**, e quem julga se foi cumprida é quem a prometeu. A forma melhor troca a intenção por um acontecimento, com alguém de fora olhando. Ela fica mais longa e bem menos elegante. Um bom jurídico pode encurtá-la depois. O que não pode sumir é o acontecimento.

Vale também o cuidado contrário. "Nenhum pode falhar" em 150 casos, com um ambiente instável, reprova gente boa. Por isso o ritual do sorteio prevê a repetição com a mesma semente.

## O que um teste pode provar, dito com cuidado
A definição de Tretmans permite dizer com precisão o que os testes dão. Um conjunto de testes é **sólido** quando só reprova quem de fato não cumpre. É **exaustivo** quando todo produto que não cumpre é reprovado. O ideal teria as duas propriedades. Em quase todo caso prático, avisa o autor, um conjunto assim seria infinito, e ficamos com os sólidos: eles detectam o descumprimento e não garantem o cumprimento [@tretmans1996, p. 54].

Com um pouco de cuidado dá para ver por quê, e tirar daí uma regra de contrato.

::: teorema Roteiro conhecido não separa o conforme do preparado
Seja uma operação que recebe um valor de um conjunto $V$ e deve devolver uma resposta certa para cada um. Seja $T$ um roteiro finito de valores de $V$, com $V$ maior que $T$. Se $T$ é conhecido, existe um produto que passa em $T$ e não cumpre a especificação.
:::

::: demonstracao
Como $V$ é maior que $T$, existe $v$ em $V$ fora de $T$. Construa o produto que devolve a resposta certa para todo valor de $T$ e uma resposta errada para $v$. Ele passa em $T$, porque o roteiro só olha valores de $T$. Ele não cumpre a especificação, porque erra em $v$.
:::

A prova não acusa ninguém. Ela diz que o **resultado** "passou no roteiro" é compatível com as duas histórias, e que o papel sozinho não as distingue. O que muda isso é o sorteio feito depois da entrega.

::: teorema O sorteio devolve a força ao teste
Se um produto erra em uma fração $p$ dos valores de $V$, e o comprador sorteia $n$ valores ao acaso, com reposição, depois que o produto foi entregue, a chance de o produto ser reprovado é $1-(1-p)^n$, qualquer que seja o conhecimento do fornecedor sobre o método.
:::

::: demonstracao
O produto já está fixado quando o sorteio ocorre, logo a fração $p$ não depende dos valores sorteados. Cada sorteio acerta um valor bom com chance $1-p$. Com reposição, os sorteios são independentes, e todos são bons com chance $(1-p)^n$. A reprovação é o complemento.
:::

A frase final é a que interessa à negociação: **o comprador pode publicar o método inteiro**. O que se guarda são os valores, até a entrega. Isso é mais justo do que um teste secreto, que o fornecedor não consegue nem preparar nem contestar.

## A linha do Sul, e o erro que mora no arquivo
O Sul usa nomes próprios e passou. Com a descoberta das respostas de sucesso, apareceu mais uma vantagem dele: afastou-se do arquivo onde o arquivo erra, e **disse isso** na declaração.

O programa abaixo é o embrião de uma revisão automática. Ele examina uma especificação pequena e inventada, com o mesmo tipo de tropeço, e devolve perguntas, e não uma nota.

```python rodar
arquivo = {
    "criar": {"200": "Erro", "400": "Erro"},
    "alterar": {"200": "Pedido", "400": "Erro"},
    "consultar": {"200": "Pedido", "400": "Erro"},
}
formas = {
    "Pedido": {"campos": ["valor", "data"], "exige": []},
    "Erro": {"campos": ["codigo", "texto"], "exige": []},
}


def examinar(arquivo, formas):
    achados = []
    for operacao, respostas in arquivo.items():
        for codigo, forma in respostas.items():
            if codigo.startswith("2") and forma == "Erro":
                achados.append(f"{operacao}: {codigo} devolve Erro")
    for nome, forma in formas.items():
        if forma["campos"] and not forma["exige"]:
            achados.append(f"{nome}: nenhum campo obrigatório")
    return achados


for achado in examinar(arquivo, formas):
    print("perguntar ao fornecedor ->", achado)
```

Três perguntas em uma dúzia de linhas de regra. A primeira acha o sucesso com forma de erro. As outras acham formas sem nenhum campo obrigatório, o que permite um pedido vazio. Como a aula das operações contou, os arquivos da 14.0 também não marcam campo obrigatório: [aula:bianapi].

O contrato precisa então de uma **ordem de precedência**, e ela cabe em três linhas:

1. Primeiro valem os testes de aceite anexos.
2. Depois, a declaração de afastamentos, assinada pelos dois.
3. Por último, o arquivo do BIAN, no que os dois anteriores calarem.

```svg alt="Três caixas em ordem: testes de aceite, afastamentos declarados e arquivo do BIAN" legenda="Em caso de choque, vale a caixa mais alta. O arquivo do padrão só fala onde as duas de cima se calam."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="75" y="14" width="250" height="54" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1. Testes de aceite</text><text x="200" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">o que combinamos medir</text><path d="M200 68V81" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 90l-7 -12h14z" fill="#a9b7c6"/><rect x="45" y="90" width="310" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="113" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">2. Afastamentos declarados</text><text x="200" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">onde saímos do arquivo, e por quê</text><path d="M200 144V157" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 166l-7 -12h14z" fill="#a9b7c6"/><rect x="15" y="166" width="370" height="54" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="189" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">3. Arquivo do BIAN</text><text x="200" y="209" font-size="15" text-anchor="middle" fill="#a9b7c6">versão, família e identificador</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">O de cima vence; o de baixo preenche.</text></svg>
```

Assim, um erro do padrão não vira obrigação. E um afastamento escondido vira falta, porque a declaração tinha lugar para ele.

## Por que escrever tanto, se ninguém prevê tudo
Há uma objeção séria: contrato detalhado custa caro, e a vida escapa dele. Oliver Hart parte disso. Todo contrato deixa coisas de fora, e a questão passa a ser quem decide no silêncio [@hart2017, p. 1732]. A teoria está em [aula:clausulas]. Três resultados ajudam a dosar.

**Detalhe e confiança andam juntos.** Laura Poppo e Todd Zenger examinaram contratos de serviços de informação, contra a ideia corrente de que uma coisa substitui a outra. Encontraram o contrário dela: contratos mais sob medida vinham com relações mais fortes, e a combinação acompanhava um desempenho melhor [@poppo2002]. Lemos o resumo. É associação, e não prova de que um cause o outro.

**O contrato guarda o que se aprendeu.** Kyle Mayer e Nicholas Argyres acompanharam 11 contratos entre as mesmas duas empresas de computadores, de 1989 a 1997. As cláusulas mudaram mais pelo que elas aprenderam trabalhando juntas do que pelo valor em jogo. O aprendizado foi aos poucos e de curto alcance [@mayer2004]. Também lemos o resumo. Para nós: a primeira versão dos testes será ruim. Reserve no contrato a data de melhorá-los.

**Prova cara também tem função.** Albert Choi e George Triantis mostram, com um modelo, que as partes podem preferir uma cláusula cara de verificar a uma barata. O custo filtra as queixas pequenas e deixa a ameaça séria de pé [@choi2008]. É teoria, lida no resumo. A consequência é que nem tudo precisa virar teste automático. A troca real com o seu sistema custa cinco dias, e o simples direito de pedi-la já muda o cuidado do outro lado.

## Até que degrau subir: uma conta com cinco linhas
A escada de provas custa dias. Vale subir enquanto o próximo degrau evita mais do que custa. Suponha, com números inventados, que haja 30% de chance de um defeito grave no produto, que ele custe 600 mil reais se passar, e que um dia de trabalho custe 4 mil. A coluna do meio é a chance de o defeito já ter sido apanhado naquele degrau.

| Degrau | Custo do degrau | Defeito apanhado até aqui | Perda evitada pelo degrau |
|---|---|---|---|
| Declaração | 4 mil | 10% | 18 mil |
| Arquivo | 4 mil | 25% | 27 mil |
| Sorteio | 16 mil | 65% | 72 mil |
| Troca real | 20 mil | 80% | 27 mil |
| Falha provocada | 20 mil | 90% | 18 mil |

A perda evitada é a chance do defeito, vezes o dano, vezes o que o degrau acrescenta. No sorteio: $0{,}30 \times 600 \times (0{,}65 - 0{,}25) = 72$. Os quatro primeiros se pagam. O quinto quase: evita 18 e custa 20.

```svg alt="Cinco pares de barras. Custo e perda evitada, em mil reais: declaração 4 e 18, arquivo 4 e 27, sorteio 16 e 72, troca real 20 e 27, falha provocada 20 e 18" legenda="Em cada par, compare a barra de cima com a de baixo. Só na última o custo passa da perda evitada. Números inventados."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="12" y="12" width="14" height="14" fill="#facc15"/><text x="32" y="25" font-size="15" text-anchor="start" fill="#facc15">custo</text><rect x="150" y="12" width="14" height="14" fill="#34d399"/><text x="170" y="25" font-size="15" text-anchor="start" fill="#34d399">perda evitada</text><text x="12" y="56" font-size="15" text-anchor="start" fill="#e6edf3">Declaração</text><rect x="12" y="64" width="16" height="11" rx="3" fill="#facc15"/><rect x="12" y="77" width="72" height="11" rx="3" fill="#34d399"/><text x="388" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">4 : 18</text><text x="12" y="108" font-size="15" text-anchor="start" fill="#e6edf3">Arquivo</text><rect x="12" y="116" width="16" height="11" rx="3" fill="#facc15"/><rect x="12" y="129" width="108" height="11" rx="3" fill="#34d399"/><text x="388" y="108" font-size="15" text-anchor="end" fill="#a9b7c6">4 : 27</text><text x="12" y="160" font-size="15" text-anchor="start" fill="#e6edf3">Sorteio</text><rect x="12" y="168" width="64" height="11" rx="3" fill="#facc15"/><rect x="12" y="181" width="288" height="11" rx="3" fill="#34d399"/><text x="388" y="160" font-size="15" text-anchor="end" fill="#a9b7c6">16 : 72</text><text x="12" y="212" font-size="15" text-anchor="start" fill="#e6edf3">Troca real</text><rect x="12" y="220" width="80" height="11" rx="3" fill="#facc15"/><rect x="12" y="233" width="108" height="11" rx="3" fill="#34d399"/><text x="388" y="212" font-size="15" text-anchor="end" fill="#a9b7c6">20 : 27</text><text x="12" y="264" font-size="15" text-anchor="start" fill="#e6edf3">Falha provocada</text><rect x="12" y="272" width="80" height="11" rx="3" fill="#facc15"/><rect x="12" y="285" width="72" height="11" rx="3" fill="#34d399"/><text x="388" y="264" font-size="15" text-anchor="end" fill="#a9b7c6">20 : 18</text><text x="388" y="25" font-size="15" text-anchor="end" fill="#a9b7c6">mil reais</text></svg>
```

Agora troque o dano para 60 mil, o de um serviço secundário. Todas as perdas evitadas caem para um décimo: 1,8, 2,7, 7,2, 2,7 e 1,8 mil. Nenhum degrau se paga sozinho, nem a leitura da declaração. É por isso que "teste tudo" é conselho ruim.

Duas ressalvas mudam o resultado. As chances de apanhar são palpites; melhore-as com os seus incidentes. E o quinto degrau ensina a **sua** equipe a lidar com a queda, um ganho que a conta não vê. Decisão que depende de 2 mil reais em uma tabela de palpites se toma com juízo, e não com a tabela.

## O que o BIAN faz por você na saída
A primeira passada separou testes e saída. Eles se encontram em um lugar: a **tabela de ligação**. O guia do BIAN é realista sobre a troca de fornecedor. Espera algum trabalho de mapeamento na ligação física, e que o significado do negócio se mantenha [@bianguia, p. 75].

| No dia da saída | Com tabela e testes seus | Sem eles |
|---|---|---|
| Entender o que o sistema faz | Lista de operações com nome do setor | Entrevistar o fornecedor que está saindo |
| Pedir propostas novas | O mesmo anexo, com outro nome na capa | Escrever do zero, com pressa |
| Saber se o novo cumpre | Rodar as mesmas propriedades | Descobrir em produção |
| Recuperar os dados | O mapa ajuda a ler os campos; o formato ainda precisa de cláusula | Um arquivo que ninguém entende |

Então duas linhas no contrato valem mais do que parecem: **a tabela de ligação e os testes pertencem a quem compra**, e o fornecedor entrega a tabela atualizada a cada versão. O BIAN não devolve os dados. Ele dá um nome comum ao que precisa voltar. O ensaio continua sendo de [aula:saida].

## Os dados do teste também têm dono
Quase toda bateria começa com a mesma tentação: usar uma cópia da produção, porque "é mais real". São pessoas, e o ambiente do fornecedor costuma ser o menos vigiado da história toda. Gere os dados. O sorteio já resolve metade do trabalho, e os casos difíceis se inventam: nome com acento e com um caractere só, documento que começa com zero, valor de um centavo, data de 29 de fevereiro.

Três combinados evitam a briga do dia. O ambiente é o mesmo programa que irá para produção, com o identificador anotado. O relatório, com pedidos e respostas, fica com os dois lados. E quem apaga os dados do teste, e quando, está escrito, mesmo sendo dados inventados, porque o hábito serve para o dia em que não forem.

## Prova sem argumento não convence
Falta a cola entre o resultado e a conclusão. Quem certifica equipamento médico conhece o problema. Álvaro Sobrinho, em tese na Universidade Federal de Campina Grande, trabalha com **casos de garantia**: a afirmação, a evidência e o argumento que diz **por que** a evidência sustenta a afirmação. Ele aponta como erro recorrente deixar o argumento de fora [@sobrinho2016, p. 5 e 25].

Escreva a cola em uma frase por operação: "Os 150 pedidos sorteados sustentam que a consulta não altera o pedido **porque** foram sorteados depois da entrega, no mesmo programa que vai para produção, comparando os quatro campos; **não** sustentam nada sobre consultas simultâneas". A parte do "não" é o que um pacote de relatórios costuma esconder.

## No setor público, a lei já escreveu parte disso
Um banco público ou uma empresa pública brasileira contrata sob outras regras; a Lei 14.133 é a referência geral da administração, e quem é estatal deve conferir a lei própria com o jurídico. Mesmo para quem é privado, três ideias dela servem de modelo, na redação lida em 30 de dezembro de 2026 [@lei14133].

- **Compatibilidade é motivo aceito.** Na compra de bens, indicar marca é exceção e pede justificativa; manter compatibilidade com padrões já adotados é uma das hipóteses (art. 41, I). Pela mesma lógica, "exigimos BIAN" pede o porquê.
- **A prova tem momento.** Na fase de julgamento, a prova de conceito de bens é exigida só de quem está provisoriamente em primeiro, e precisa estar prevista no edital (art. 41, II e parágrafo único).
- **Receber em dois tempos.** O recebimento provisório vem antes do definitivo, e o que estiver em desacordo pode ser rejeitado (art. 140). A cláusula "não aceito enquanto falhar" é parente disso.

A prática fica atrás da lei. Graziela Guarda comparou editais de tecnologia de dois tribunais com os dez itens mínimos que a norma da época exigia. O edital de um tinha todos. Em dois do outro, de 2009, faltavam três: adequação orçamentária, critérios de sanção e critérios de seleção [@guarda2011, p. 50, 51, 56 e 61]. São poucos editais e outra norma; o critério de sanção, aliás, só passou a ser exigido em 2010. Mesmo assim, o tipo de falta soa familiar. O objeto estava descrito. Faltava dizer **o que acontece se não vier**.

# quebre
## Dezesseis remédios
Volte ao palpite de "Preveja". Alguém prepara um produto sério só para o roteiro de testes?

Nos Estados Unidos, o governo pagava incentivos a médicos que usassem prontuário eletrônico **certificado**. Um dos critérios era usar um vocabulário padronizado de remédios nas receitas. Os roteiros de teste eram públicos e pediam receitas de 16 remédios. Segundo a acusação do governo, a fornecedora eClinicalWorks leu o roteiro e gravou no programa os códigos daqueles 16, em vez de construir a busca no vocabulário inteiro. O produto foi certificado [@bassberry2017].

Em 31 de maio de 2017, a empresa e alguns funcionários aceitaram pagar 155 milhões de dólares para encerrar a ação [@oig2017]. O acordo não incluiu decisão sobre responsabilidade [@bassberry2017]. Trate os fatos como alegações, porque é o que são. A queixa alegava também defeitos mais comuns, como falhas no registro de ações e em certos pedidos de exame [@bassberry2017].

O caso é o teorema do roteiro com nome de remédio. Três lições para o contrato:

1. **O roteiro era público, e isso era bom.** O problema foi publicar os **valores**. Publique a propriedade: "qualquer remédio do vocabulário".
2. **O selo passou pela mão de outros.** Médicos declararam ao governo que usavam um produto certificado, e uma análise da queixa entende que o fizeram de boa-fé, confiando no registro oficial [@mwe2017]. Quem compra carrega o risco do teste que não fez.
3. **Os dados também entraram na história.** A queixa dizia que o produto falhava em permitir levar os dados a outro fornecedor [@bassberry2017]. A cláusula de saída de Tainá não era preciosismo.

## O caso de quem fez direito e mesmo assim tropeçou
Volte à SunTec, agora com os quatro obstáculos. O processo de certificação e o seu questionário mudavam enquanto a empresa passava por ele. O papel de que ela precisava não existia: em certos domínios, a função principal fica dividida entre vários sistemas, e ela propôs uma categoria nova. Faltavam operações em especificações de alguns domínios. E o teste olhava a forma [@suntec2026, p. 3].

Leia o que isso faz com a frase "exigimos produto certificado no BIAN". Um fornecedor honesto pode não ter certificado porque o papel dele ainda não existe na régua. E um certificado de 2024 foi emitido por uma régua que mudou. O relato é da própria empresa, publicado pela associação que certifica; os dois têm interesse em contar uma história de superação. Os obstáculos merecem mais crédito do que os ganhos, porque custa mais admiti-los.

Outra fornecedora, a Backbase, diz onde foi preciso ir além do padrão: ações do lado do usuário, como pôr um cartão na carteira do celular; paginação e ordenação nas APIs; e a profundidade desigual dos tipos de dados [@backbase2026]. É uma boa lista para a coluna "extensões" da sua declaração. Se um fornecedor afirma que não estendeu nada, pergunte como ele pagina.

## "97% aderente" esconde qual parte falta
Uma nota parece mais verificável do que a palavra. Faça a conta antes de aceitar. `CurrentAccount` tem 34 operações na 14.0 [@bianrepo]. Um fornecedor que cubra 33 anuncia 97%. Se a que falta for a de fazer um pagamento sair da conta, o produto não serve. O Sul cobre 3 das 7 operações de `PaymentOrderInitiation`: 43%. E entrega tudo o que a Jacarandá pediu.

A porcentagem tem três perguntas embutidas, e quem a apresenta raramente responde às três.

- **Porcentagem de quê?** Operações, campos, domínios ou testes dão números diferentes para o mesmo produto.
- **Quem escolheu o denominador?** Se for a lista do próprio fornecedor, 100% é o resultado esperado.
- **Todas as partes pesam igual?** Uma média trata a consulta ao histórico e o pagamento como iguais.

Troque a nota por uma lista curta: as operações de que você precisa, com sim ou não ao lado. A nota pode ficar no slide.

## Um certificado com data de validade, e quem o emite
O Open Finance brasileiro escolheu outro arranjo. O guia de certificação de 2021 dizia que uma API só entrava em produção depois de passar por testes de segurança e por testes funcionais. O certificado funcional tinha validade, e era preciso refazê-lo quando a API mudasse de versão; troca interna de sistema pedia que a instituição avaliasse a necessidade [@guiaconf2021, p. 1, 4 e 5]. O manual do Banco Central em vigor prevê que ele pode definir o cronograma de certificação das instituições [@in615, seção 4.2]. O guia é antigo, e não conferimos a regra atual de validade.

Compare os dois desenhos. No BIAN, a adesão é voluntária, e o selo ajuda a vender. No Open Finance, o teste é uma catraca. O segundo só existe porque há uma autoridade. O **seu contrato** pode criar uma catraca pequena: sem relatório do mês, a versão nova não sobe.

E quem paga o examinador? Esther Duflo e colegas mostraram em um experimento, em outro setor, que o mesmo auditor relata de modo diferente conforme quem o escolhe e paga [@duflo2013, p. 4]. A história está em [aula:duedil]. Aqui a consequência é curta: o relatório de testes feito pelo fornecedor é um começo. O sorteio é seu.

## Adotar no papel
Konstantinos Iatridis e Effie Kesidou entrevistaram 45 empresas gregas com certificado ambiental ISO 14001, durante a crise econômica. Quando a pressão de fora era fraca, algumas mantinham o certificado sem mudar a rotina: ele bastava para a legitimidade no mercado local. Outras mudaram de verdade, porque queriam competir fora do país [@iatridis2016]. O mesmo selo, duas realidades. Um padrão ambiental na Grécia não é o BIAN, e a passagem é nossa.

O contrato consegue puxar para um dos lados. Se ele pergunta "tem certificado?", paga pelo papel. Se pergunta "mostre a propriedade 3 com estes valores", paga pelo comportamento.

## O teste que o concorrente diz que foi escrito para ele perder
A Jacarandá refez a disputa entre Norte e Sul com seis propriedades. O Norte corrigiu a consulta e passou em cinco. Falhou em uma: **mudar só a descrição do pedido, sem reenviar o valor**. A regra dizia que toda propriedade tinha piso. O Norte estava fora.

Na quinta-feira chega uma carta à diretoria: "O teste 4 descreve uma característica do nosso concorrente. Pedimos a revisão do processo". A cena é composta e fictícia.

Rute, arquiteta principal, chama Lígia. "De onde veio o 4?" Lígia abre o caderno e fica quieta por um tempo. Ela tinha lido a tabela do Sul numa terça e escrito os testes na quarta. O ajuste parcial estava lá, bem explicado, e pareceu uma boa ideia. Ninguém do atendimento tinha pedido isso. O BIAN não diz qual das duas formas é a certa. O Norte exige reenviar tudo, e muita gente séria faz assim.

O Norte tem razão em um ponto. Isso não faz dele um bom fornecedor, nem de Lígia uma pessoa injusta. Ela tinha dois dias, porque a diretoria queria a resposta na semana. Edgar, de compras, precisa fechar no trimestre e enxerga a carta como manobra. Renato, diretor comercial, apresentou o Norte à casa e liga para Rute: "não quero interferir, só quero ter certeza de que foi justo". O Sul ainda não sabe de nada, e está ganhando.

**A conta que Rute faz antes de responder.** Para cada teste, de onde ele veio?

| Propriedade | Origem | Fica com piso? |
|---|---|---|
| 1. Criar devolve o que foi enviado | Pedido do atendimento | Sim |
| 2. Alterar o valor aparece na consulta | Pedido do atendimento | Sim |
| 3. Consultar não altera | BIAN, guia, p. 37 | Sim |
| 4. Alterar só a descrição | Tabela do Sul | Não: ninguém daqui precisa |
| 5. Pedido repetido não paga duas vezes | Risco | Sim |
| 6. Valor com centavos volta igual | Erro que a casa já teve | Sim |

Sem o piso no 4, os dois empatam em cinco de cinco. A decisão passa a depender do preço e da saída, em que o Norte é melhor.

Agora o Sul vai reclamar, e **também** terá razão em um ponto: a regra mudou depois do resultado. Rute não tem saída limpa. Manter o 4 é estável e premia quem foi lido primeiro. Tirar o 4 corrige a origem e parece favor a quem reclamou, com um diretor ao telefone. Recomeçar do zero é o mais limpo e custa três semanas, que os dois fornecedores pequenos também pagam.

Ela decide assim. O 4 perde o piso e continua como informação. Os seis testes ganham a coluna "origem", publicada para os dois na mesma hora. Quem roda de novo, com valores sorteados, é uma colega que não leu nenhuma das tabelas. Os dois recebem cinco dias úteis. E a carta da diretoria diz a frase difícil: "o teste 4 nasceu da leitura da proposta do Sul, e isso foi falha nossa".

O preço: o Sul perde uma vantagem que conquistou de boa-fé, e escreve uma resposta dura. O trimestre de Edgar escapa. Lígia passa a reunião inteira olhando para a mesa, até Rute dizer, na frente de todos, que ela mostrou o caderno sem que ninguém precisasse pedir duas vezes. E se o Norte ganhar, sempre haverá quem diga que foi o telefonema.

**O que a pesquisa ajuda a ver.** Uma metanálise de 183 estudos sobre justiça nas organizações separa a justiça do resultado e a do processo. No processo, ter voz conta. Conta mais um conjunto de critérios: tratar todos com a mesma regra, afastar interesse próprio, usar informação correta e **poder ser corrigido** [@colquitt2001, p. 426 e 435]. Rute mexeu nos quatro. Sobre a ligação de Renato, ela fez o que podia: registrou a conversa e pediu que ele declarasse por escrito que apresentou o Norte. Os estudos são de relações de trabalho, e a passagem para fornecedores é nossa. Eles também não prometem gratidão. Quem perde continua descontente com o que perdeu.

Se a carta trouxesse indício de vantagem pessoal, o caminho não seria uma tabela bem-feita. Seria o canal de integridade, sem Rute investigar por conta própria.

**Um degrau acima.** Quem dirige deveria reconhecer a própria assinatura nesse problema. "Resposta nesta semana" foi uma frase da diretoria, e fez com que uma pessoa só, em dois dias, escrevesse a prova que valia um contrato de anos. A diretora que lê bem a cena não pergunta a Rute se o processo foi justo. Pergunta quanto tempo teria sido preciso para que duas pessoas o escrevessem, e por que esse tempo não foi dado. E pede que toda apresentação de fornecedor feita por diretor seja declarada **antes** da disputa.

## O produto que era conforme em março
Aceitar é um retrato. O produto continua mudando. Uma versão nova, em julho, corrige um relatório e, sem querer, volta a registrar a consulta como alteração. Ninguém mentiu, e o contrato foi cumprido no dia da assinatura.

Três cláusulas pequenas cuidam do filme, e não só da foto. O fornecedor roda as propriedades **antes de cada publicação** e guarda o relatório. O comprador sorteia de novo a cada trimestre, ou quando algo estranho aparecer. E uma mudança que altere qualquer linha da declaração é avisada com prazo. Bank Albilad e Keppri relatam a versão interna desse cuidado: testes de contrato que rodam a cada mudança, dentro da esteira de publicação [@albilad2026, p. 1; @keppri2026, p. 2]. Levá-lo para o contrato é estender a esteira até o fornecedor.

## Exigir demais também quebra
**O fornecedor pequeno.** Cinco degraus de prova custam o mesmo para quem tem cinco pessoas e para quem tem cinco mil. O resultado pode ser um único concorrente. Pague os dias de teste do pequeno, ou comece pelo degrau 3.

**O parceiro sem motivo.** O Bank Albilad conta que os parceiros tinham pouca razão para mudar as próprias interfaces. A resposta foi dupla: a exigência entrou na regra de entrada **e** foi junto com um kit pronto para usar [@albilad2026, p. 2]. Exigência sem ajuda é um pedágio.

**A equipe de dentro.** Cada propriedade é um programa que alguém mantém. Trinta testes sem dono, em dois anos, são trinta alarmes ignorados.

## Quem perde quando a cláusula é boa no papel
**Quem atende.** Se as propriedades vieram só da engenharia, a falha que mais gera ligação pode não estar entre elas. Na tabela de Rute, duas das seis nasceram no atendimento. Pergunte lá antes de escrever.

**Quem opera do lado do fornecedor.** "Correção em 10 dias úteis" cai em cima de alguém. Um prazo que só se cumpre com noites seguidas produz um conserto ruim e gente esgotada, e o contrato volta a falhar. Pergunte como eles se organizam, e aceite prazos diferentes para gravidades diferentes.

**Quem é cliente dos dois.** Enquanto comprador e fornecedor discutem se a falha é de um ou de outro, alguém espera o dinheiro. Escreva o que acontece com a pessoa afetada **antes** de se descobrir a culpa.

## Quando a frase curta serve
- **O produto troca em um dia.** Um serviço sem dados seus e com substituto pronto não paga cinco degraus.
- **A regra vem de fora.** Se existe uma especificação obrigatória com certificação, exija essa. O BIAN pode ficar só na tabela interna.
- **Você quer vocabulário, e não troca.** Para que os dois times se entendam, a tabela de ligação é suficiente. Diga no contrato que ela é informativa.
- **Ninguém vai rodar o teste.** Uma cláusula verificável que ninguém verifica cria a pior situação: todos acham que está protegido.

# agora
## Um anexo técnico em nove itens
O texto abaixo é um modelo de trabalho para levar ao jurídico, e não uma redação final. Os prazos e números são exemplo. Preencha para **uma** operação crítica antes de tentar o contrato inteiro.

| Item | Texto de trabalho |
|---|---|
| 1. Referência | BIAN 14.0, família do modelo de objetos, arquivo `PaymentOrderInitiation`, identificador do repositório |
| 2. Cobertura | Initiate, Update e Retrieve do registro inteiro. O resto está na lista de não cobertos |
| 3. Ligação | Tabela de operações e de campos. Pertence à contratante; atualizada a cada versão |
| 4. Escolhas fixadas | Valor com ponto e duas casas; data com fuso; criar devolve 201; alterar reenvia tudo |
| 5. Afastamentos | Lista assinada. O que não estiver nela é falta |
| 6. Propriedades | Seis, com origem. Casos sorteados depois da entrega, com semente anotada |
| 7. Precedência | Testes, depois afastamentos, depois o arquivo do padrão |
| 8. Mudança de versão | Lista do que muda em 60 dias; adoção por acordo; 12 meses de convivência |
| 9. Falha | Aviso por escrito com o relatório; correção em 10 dias úteis, em produção; entrega não aceita até passar |

Saída, dado pessoal, auditoria e continuidade ficam em cláusulas próprias. Nenhuma delas é coberta por aderir ao BIAN.

## Uma conversa de dez minutos com o vendedor
**Vendedor:** "Somos 100% aderentes."

**Você:** "Que bom. A qual arquivo? Preciso anotar a família e a versão."

**Vendedor:** "À 14.0. Posso confirmar a família com o time."

**Você:** "Por favor. E o que vocês **não** cobrem nesse domínio?"

**Vendedor:** "Acho que nada relevante."

**Você:** "Em geral há algo, e não é problema. Outra empresa do ramo publicou onde precisou estender o padrão. Se você me mandar a lista de vocês até sexta, ela entra a favor na avaliação."

**Vendedor:** "E o teste, posso ver antes?"

**Você:** "As propriedades, hoje. Os valores, a gente sorteia juntos na chamada."

Repare no tom. Nenhuma pergunta acusa. A pergunta pela falta vem com um motivo para responder com verdade. Quem pune a primeira falta declarada nunca mais recebe outra.

## Exercícios
::: exercicio 1. Ache o termo que falta
Diga qual dos três termos da relação falta em cada frase. (a) "O sistema é compatível com o BIAN 14.0, família ampliada." (b) "Nossa versão 6.2 passou em todos os testes." (c) "O módulo de tarifas 3.1 cumpre as propriedades 1 a 6 do anexo B, contra o arquivo tal da 14.0, em 10 de março."
:::

::: solucao
(a) Falta a versão do produto e a regra de comparação: "compatível" como? (b) Falta a especificação e a regra: testes de quem, sobre o quê? (c) Não falta nenhum. Isso não a torna verdadeira. Torna-a **conferível**, e é o que se pede de uma cláusula.
:::

::: exercicio 2. Escolha o tamanho do sorteio
Você quer ao menos 90% de chance de apanhar um defeito que apareça em 3% dos pedidos. Quantos casos sorteia? O que muda se o defeito só aparece em pedidos com valor acima de 10 mil, que são raros?
:::

::: solucao
É preciso que $(0{,}97)^n \le 0{,}10$, ou seja, $n \ge \ln 0{,}10 / \ln 0{,}97 \approx 75{,}6$. São 76 casos.

Se o defeito mora em valores raros, o sorteio comum quase não os visita. Sorteie **dentro** do grupo: 76 casos acima de 10 mil, além dos gerais. O número da fórmula vale para o grupo sorteado, e não para o que você esqueceu de incluir.
:::

::: exercicio 3. A propriedade em vez do exemplo
Transforme em propriedade: "Enviar o pedido 555 duas vezes e verificar que só um pagamento saiu". Diga o que você publicaria e o que guardaria até o dia.
:::

::: solucao
**Propriedade:** para todo pedido, enviá-lo duas ou mais vezes com o mesmo identificador produz um só pagamento, e a segunda resposta informa o mesmo resultado. Com o mesmo identificador e valor diferente, o pedido é recusado.

**Publicar:** a propriedade inteira, inclusive a parte do valor diferente, e o intervalo entre os envios (de zero a 24 horas). **Guardar:** quais pedidos, quantas repetições e em que momentos, tirados da semente. A segunda frase da propriedade é a que mais fornecedores esquecem. Colocá-la à vista é ajudar, e não facilitar.
:::

::: exercicio 4. Duas cartas na mesma hora
Escreva, em até 90 palavras cada, os avisos de Rute ao Norte e ao Sul sobre o teste 4. Os dois avisos precisam ter os **mesmos fatos**. O que pode ser diferente?
:::

::: solucao
**Núcleo comum:** "O teste 4 deixou de ser eliminatório. Ele nasceu da leitura de uma das propostas, e nenhuma área nossa precisa dele. A falha foi nossa. Os outros cinco continuam, com a origem de cada um no anexo. Uma pessoa que não leu as propostas vai repetir a bateria, com valores sorteados na chamada, no dia 18. Vocês podem enviar uma versão nova até o dia 15."

**Para o Norte, ao final:** "A revisão que vocês pediram foi feita nesse ponto. Nos demais, mantivemos o processo."

**Para o Sul, ao final:** "Vocês cumpriram o teste como ele estava. A mudança não é um defeito de vocês, e entendemos que incomode."

**Correção, de 0 a 5.** Um ponto por item: mesmos fatos nas duas; reconhece a falha sem nomear Lígia; diz o que continua; mesma data e mesma chance; a frase própria acolhe sem prometer. Tire dois pontos se uma carta contar algo que a outra não conta.
:::

::: exercicio 5. O piso e a soma
Um avaliador propõe trocar todos os pisos por pesos altos: "se a consulta que altera pesar 40%, ninguém passa sem ela". Mostre com números que isso pode falhar. Depois diga quando o peso é melhor do que o piso.
:::

::: solucao
Peso de 40 para a consulta e 60 para o resto, com aprovação em 60. Um produto com zero na consulta e nota máxima no resto faz 60 e passa. Subir o corte para 61 resolve este caso e cria outro: um produto que cumpre a consulta (40) e faz 20 de 60 no resto soma 60 e é reprovado, com a mesma nota de quem nem consulta direito.

O peso é melhor quando uma qualidade **compensa** outra de verdade: preço e prazo de implantação, por exemplo. O piso é melhor quando nada compensa: uma consulta que altera o pedido não fica aceitável porque o suporte é ótimo.
:::

::: exercicio 6. Prove a versão de dois fornecedores
Dois fornecedores são conformes ao mesmo arquivo. O arquivo deixa $k$ escolhas em aberto, com duas opções cada, e o contrato fixa $m$ delas. Quantos comportamentos conformes diferentes restam? Quantas cláusulas são necessárias para que os dois sejam obrigados a coincidir? O que a conta ignora?
:::

::: solucao
Restam $2^{k-m}$. Para que só reste um, é preciso $2^{k-m}=1$, isto é, $m=k$: todas as escolhas fixadas. Com uma só em aberto, ainda há dois produtos conformes que discordam.

A conta ignora três coisas: escolhas que ninguém listou, que não entram em $k$; escolhas com mais de duas opções, em que o corte é maior; e erros, já que um produto pode discordar por não cumprir. O valor de $k$ é a parte difícil. Descobri-lo é o que a troca real com o seu sistema faz.
:::

## Um caso de qualificação
::: exercicio 7. O fornecedor único que tem o selo
A Cooperativa Ipê, com seis pessoas de tecnologia, precisa trocar o sistema de tarifas em oito meses, quando o contrato atual vence. Todos os fatos são inventados.

- **Alfa** tem certificado de produto do BIAN para a versão 12.0, emitido há dois anos. O produto atual segue a 13.0. Recusa testes com valores sorteados: "já somos certificados". Preço: 100.
- **Beta** é pequena, tem mapa próprio e completo para a 14.0, nenhum certificado. Aceita os testes, falhou em duas de seis propriedades e pede 20 dias. Preço: 80. Três clientes.
- O presidente da Ipê participou de um evento da Alfa e gostou.
- O regulador pergunta à Ipê sobre continuidade e acesso aos dados. Nenhuma das duas propostas responde.
- Escrever e rodar os testes toma 10 dias de duas das seis pessoas.

Escreva a recomendação à diretoria em até uma página: o que decidir agora, o que pedir a cada uma, o que o certificado vale, e como falar com o presidente.
:::

::: solucao
Não há resposta única. Uma defensável:

**Agora:** nenhuma assinatura, e um calendário que cabe em oito meses: quatro semanas até a decisão. Pedir ao fornecedor atual o preço de três meses de extensão, para que o prazo não negocie no lugar da Ipê.

**O certificado da Alfa** prova que uma versão anterior foi examinada por uma régua anterior. Vale como sinal de que a empresa conhece o padrão. Não cobre o produto atual. Peça o escopo, a data e a diferença entre as duas versões.

**À Alfa:** a declaração preenchida e a bateria nos mesmos termos. A recusa é informação, e não prova de defeito. Pergunte o motivo: pode haver uma razão razoável, como o custo de um ambiente. Ofereça rodar no ambiente deles, com a semente dita pela Ipê.

**À Beta:** os 20 dias, iguais para as duas. E a pergunta que os testes não fazem: o que acontece se ela fechar? Três clientes é pouco. Trate disso em [aula:duedil] e em garantia de acesso ao código e aos dados.

**Às duas:** continuidade, acesso aos dados e saída, por escrito, antes do preço final. O BIAN não responde por isso.

**A equipe:** vinte dias de pessoa em um time de seis é muito. Comece por três propriedades, as que mexem com dinheiro. Diga o que vai parar enquanto isso.

**O presidente:** conte antes da reunião, a sós. "O senhor gostou da Alfa, e ela pode ganhar. Para que a escolha se sustente diante do regulador, preciso que as duas façam a mesma prova. O senhor pode registrar que esteve no evento?" Não o corrija em público e não esconda o contato.

**Critérios de correção.** Dizer o que o certificado prova e o que não prova (2 pontos); dar às duas as mesmas condições (2); separar aderência de continuidade, dados e saída (2); tratar o prazo como risco de negociação (1); caber no tamanho da equipe (1); cuidar do contato do presidente com respeito e registro (1); dizer o que mudaria a decisão (1). Perde ponto quem aprova pelo selo ou reprova pela falta dele.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Quantas cláusulas que citam um padrão podem ser conferidas por duas pessoas que discordam?

**Método.** Reúna 30 cláusulas de contratos ou editais públicos que citem um padrão técnico. Duas pessoas marcam, sem conversar, se há versão, escopo, regra de comparação, quem confere e consequência. Calcule a concordância e a frequência de cada parte.

**O que esperar.** Versão em parte delas; regra de comparação em poucas; consequência quase sempre genérica, longe da cláusula.

**Ameaças.** Editais públicos são mais formais que contratos privados. A regra pode estar em um anexo que você não viu. E cláusula vaga pode ser escolha consciente das partes, e não descuido.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Grau | Por quê |
|---|---|---|
| Aderência é relação entre produto, especificação e regra de comparação | Firme | Definição usada no teste formal |
| Roteiro conhecido não distingue o conforme do preparado | Provado | Teorema da aula, com premissas ditas |
| A 14.0 tem duas famílias com mensagens diferentes | Firme | Contagem que qualquer pessoa repete |
| 1.160 respostas de sucesso com forma de erro, em uma das famílias | Firme em 30/12/2026 | Pode ser corrigido a qualquer momento |
| A certificação do BIAN olhava a forma, e não o significado | Relato de uma empresa | Publicado pela própria associação; pode ter mudado |
| Contrato detalhado e boa relação andam juntos | Boa evidência, por associação | Serviços de informação, 2002 |
| Pedir estas cláusulas reduz o custo de trocar de fornecedor | Aposta | Não encontramos medida |

**Até onde lemos.** Das 30 obras desta aula, 3 foram lidas só no resumo: Poppo e Zenger, Mayer e Argyres, Choi e Triantis. São as três que sustentam a parte econômica; trate-as como ponto de partida. Do caso dos 16 remédios, lemos o aviso oficial do acordo e duas análises de escritórios de advocacia que citam a queixa. A página do Departamento de Justiça não abriu o texto na nossa leitura, e não lemos a queixa.

## Certificar mais ou testar mais?
**A favor do selo.** Cada comprador que escreve a própria bateria repete o trabalho do vizinho. Um examinador comum, com régua pública, custa menos a todos e alcança quem não tem equipe para testar. A Ipê, com seis pessoas, precisa disso mais do que o Alameda.

**A favor do teste próprio.** O selo examina o que é comum. O que derruba a sua operação costuma ser o particular: o centavo, o fuso, a consulta que altera. E o examinador tem os seus incentivos.

**Onde cada lado tem razão.** O selo é bom **primeiro filtro** e mau último. O caminho que parece mais promissor é o que o Open Finance já usa em parte: a régua e a ferramenta são públicas, e cada um pode rodá-las. O repositório de testes de conformidade do Open Finance Brasil é aberto [@ofconf]. Se o BIAN publicasse propriedades executáveis por domínio, metade desta aula viraria um anexo pronto. É desejo nosso, e não um plano que tenhamos visto anunciado.

## Quando uma máquina lê o contrato e escreve o teste
Um assistente pode transformar "consultar não altera" em um programa, e isso já economiza o dia mais chato da escada. Dois cuidados. Quem escreve o teste a partir do **arquivo** herda os erros do arquivo: diante da resposta de sucesso com forma de erro, a máquina pode concluir que o certo é devolver erro. E, se os dois lados usarem o mesmo assistente com o mesmo texto, o produto e o teste podem errar juntos, e tudo fica verde. Peça as propriedades a uma pessoa que conhece a operação. Deixe a máquina gerar os casos. O conselho é da aula, sem medida que o sustente.

## Problemas em aberto
::: aberto Dá para testar significado?
**Pergunta.** Que propriedades executáveis separam dois sistemas que têm a mesma forma e entendem coisas diferentes?
**Método.** Pegar pares de sistemas com desentendimentos conhecidos e procurar a menor propriedade que os distingue.
**Ameaça.** Os casos conhecidos são os que alguém percebeu. O exemplo da presença escolar mostra que às vezes a diferença só existe na regra local [@edfi].
:::

::: aberto Publicar o método enfraquece o teste?
**Pergunta.** Fornecedores que conhecem as propriedades, e não os valores, entregam produtos melhores do que os que não conhecem nada?
**Método.** Sortear fornecedores entre os dois arranjos e medir falhas em produção por seis meses.
**Ameaça.** Poucos fornecedores e contratos muito diferentes. Seria preciso juntar várias organizações.
:::

::: aberto Quanto vale a declaração de faltas?
**Pergunta.** Contratos com lista de "não cobertos" têm menos disputa e menos aditivo?
**Método.** Comparar contratos da mesma organização, antes e depois do formulário.
**Ameaça.** O formulário costuma chegar com gente nova em compras, e o efeito pode ser dela.
:::

São perguntas da aula. Não achamos, nesta busca, trabalho que as responda para o BIAN.

## Para a segunda-feira
1. Procure "aderente", "compatível" e "conforme" em um contrato vigente. Para cada uma, escreva os três termos ou marque o que falta.
2. Peça a um fornecedor a lista do que ele **não** cobre.
3. Troque um exemplo do seu roteiro por uma propriedade.
4. Pergunte de onde veio cada teste eliminatório. Se veio de uma proposta, conte aos dois lados.
5. Confira de quem é a tabela de ligação.

## O que faria esta aula mudar de opinião
Se o BIAN publicar uma cláusula de conformidade com testes executáveis, o contrato pode apontar para ela, e o anexo encolhe. Se as respostas de sucesso forem corrigidas, aquele exemplo vira história, e a ordem de precedência continua valendo. E se aparecer um estudo mostrando que cláusulas curtas com boa relação trocam de fornecedor tão bem quanto as longas, a conta dos degraus terá de ser refeita.
