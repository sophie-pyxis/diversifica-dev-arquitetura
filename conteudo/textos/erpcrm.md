# ideia
## Um documento é uma afirmação que alguém assina
A primeira passada mostrou seis documentos e seis datas. Dá para ir mais fundo com uma pergunta: o que cada um deles **afirma**, e o que acontece com a empresa se a afirmação for falsa?

::: definicao Registro de negócio, nesta aula
Uma afirmação guardada em um sistema, com cinco partes:
1. **quem afirma**, a pessoa ou o programa que responde por ela;
2. **o fato** afirmado, em uma frase que pode ser verdadeira ou falsa;
3. **a data** em que o fato aconteceu, que pode ser diferente da data em que foi digitado;
4. **a prova**, o que alguém de fora consultaria para conferir;
5. **quem perde** se ela for falsa.

O **documento** é o registro que outra área usa para agir. A definição é da aula.
:::

Com essas cinco partes, a corrente da Casa Jatobá fica assim.

| Documento | A frase que ele afirma | Prova que alguém de fora aceitaria | Quem perde se for falso |
|---|---|---|---|
| Oportunidade | "A escola talvez compre" | quase nenhuma: a lembrança de uma conversa | quem planejou com base nela |
| Pedido | "A escola se comprometeu a comprar" | proposta aceita, mensagem, assinatura | a fábrica, que cortou madeira |
| Remessa | "60 mesas saíram" | recibo de entrega, contagem do estoque | quem promete o que já não está lá |
| Fatura | "A escola deve 36 mil até 20 de abril" | a cobrança mais a prova da entrega | o caixa, que conta com o dinheiro |
| Pagamento | "36 mil entraram" | o extrato do banco | a escola, cobrada duas vezes |

Leia a terceira coluna de cima para baixo. A prova fica mais forte a cada linha, e sai da empresa: começa na memória de uma vendedora e termina no papel de um banco. É esse o eixo que separa os dois sistemas. O CRM guarda bem afirmações **fracas e úteis**. O ERP guarda afirmações **fortes, das quais outras áreas dependem**.

Isso explica uma briga comum. Quem pede "o CRM precisa ser tão exato quanto o ERP" pede que uma conversa tenha a prova de um extrato. O que se pode exigir do CRM é outra coisa: que a afirmação fraca seja marcada como fraca.

## CRM é o nome de um programa e também de uma estratégia
A sigla engana porque nomeia duas coisas. Adrian Payne e Pennie Frow propuseram tratar a gestão da relação com clientes como uma abordagem de estratégia. O resumo do artigo identifica três perspectivas em circulação e organiza cinco processos que atravessam áreas: desenvolver a estratégia, criar valor, integrar canais, gerir informação e avaliar desempenho [@payne2005]. O programa mora em um deles, o de informação.

Uma dissertação brasileira mostra o que acontece quando os outros quatro faltam. Mayumi Kawakami Fores estudou uma empresa média, de instrumentação analítica, antes e depois de implantar um CRM analítico, com uma técnica estatística que acompanha os mesmos clientes no tempo. Segundo o resumo, o valor médio por compra, a venda de outros produtos e a retenção subiram. Mas a implantação isolada da tecnologia apareceu ligada a resultado negativo na relação com o cliente, e a autora atribui isso à falta de pessoas e processos na mesma estratégia [@fores2015]. É um caso só, e lemos o resumo. Serve de aviso: melhorar depois de comprar o programa e melhorar **por causa** dele são duas afirmações.

O ERP tem a confusão inversa. O nome fala em *planejamento* de recursos, e o que a maioria das pessoas encontra é *registro* de transações. Lindomar Oliveira e Kazuo Hatakeyama perguntaram a responsáveis por tecnologia em trinta das cinquenta maiores indústrias do Brasil. A dificuldade mais marcada como grande foi adaptar o sistema aos processos do negócio, com 57%. Logo atrás veio a falta de visão de longo prazo, com 53% [@oliveira2012, p. 602-603]. O sistema que promete planejar registra muito bem e planeja menos do que o nome sugere.

## Antes dos dois, houve uma proposta de guardar o fato, e não a conta
Em 1982, William McCarthy publicou um modelo de contabilidade pensado para um ambiente em que contadoras e não contadoras usam os mesmos dados sobre os mesmos fenômenos. Ele modela três conjuntos, recursos, eventos e agentes, e as relações entre eles. Daí o nome REA. O resumo diz que os objetos da contabilidade tradicional, de partidas dobradas, podem ser reconciliados com essa representação [@mccarthy1982].

Aplicado à Casa Jatobá, o modelo fica assim. **Recursos**: mesas e dinheiro. **Eventos**: a entrega e o pagamento. **Agentes**: a escola, Ruben, Tomé. A venda é o par de eventos: a empresa entrega um recurso porque recebe, ou vai receber, outro. A aplicação ao caso é nossa.

```svg alt="Duas linhas de caixas: mesas, entrega, Ruben e a escola; dinheiro, pagamento, Tomé e a escola; uma ligação amarela une entrega e pagamento" legenda="Leia cada linha da esquerda para a direita. A ligação amarela é a venda: um evento existe por causa do outro. Nenhuma caixa se chama “a receber”, porque esse valor se calcula."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">recurso</text><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">evento</text><text x="334" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">agentes</text><rect x="14" y="62" width="104" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="66" y="89" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Mesas</text><rect x="148" y="62" width="104" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="89" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Entrega</text><rect x="282" y="42" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">Ruben</text><rect x="282" y="90" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="114" font-size="15" fill="#e6edf3" text-anchor="middle">a escola</text><path d="M118 84H148" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 78L282 62" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 90L282 106" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="14" y="198" width="104" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="66" y="225" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Dinheiro</text><rect x="148" y="198" width="104" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="200" y="225" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Pagamento</text><rect x="282" y="178" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">Tomé</text><rect x="282" y="226" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">a escola</text><path d="M118 220H148" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 214L282 198" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 226L282 242" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M200 106V198" fill="none" stroke="#facc15" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M200 106V198"/></circle><rect x="208" y="130" width="150" height="34" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="283" y="152" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">um pelo outro</text><text x="200" y="292" font-size="15" fill="#e6edf3" text-anchor="middle">A receber = entregas menos pagamentos</text></svg>
```

Repare no que falta no desenho: "clientes a receber". No modelo, essa conta não é uma coisa do mundo. Ela é um **cálculo**: as entregas feitas à escola menos os pagamentos dela. O saldo aparece quando alguém pergunta, em qualquer data.

Essa é a ideia mais útil desta parte. Se a empresa guarda os eventos com data, qualquer área calcula o próprio número. Se guarda só o resultado de uma área, as outras precisam perguntar a ela, como as quarenta mensagens por dia que chegavam a Inês. A seção "Veja acontecer" transforma isso em programa e em prova.

## A regra contábil separa quatro situações que a conversa junta
Na reunião de 31 de março, "a escola deve" parecia uma frase clara. A norma brasileira de receita, o CPC 47, mostra que ela pode querer dizer quatro coisas. O critério é cruzar dois fatos: a empresa já entregou? E o direito de cobrar depende só do tempo?

| O que aconteceu | Nome na norma | Exemplo na Casa Jatobá |
|---|---|---|
| Entregou, e só falta o vencimento chegar | **recebível** | as 60 mesas faturadas |
| Entregou, e o direito de cobrar ainda depende de algo mais | **ativo de contrato** | montagem feita, e o contrato só libera a cobrança quando toda a sala estiver pronta |
| Recebeu, ou já pode cobrar sem condição, e ainda não entregou | **passivo de contrato** | uma entrada paga pelas cadeiras |
| Nada foi entregue nem pago | em geral, nenhum saldo | as 20 mesas que faltam |

O recebível é o direito incondicional, aquele em que só a passagem do tempo é exigida [@cpc47, item 108]. O ativo de contrato vem do item 107, e o passivo, do item 106 [@cpc47]. A receita entra quando a empresa satisfaz a obrigação, transferindo ao cliente o **controle** do bem ou serviço [@cpc47, item 31]. Emitir a fatura, sozinho, não aparece nessa frase.

A consequência para quem integra sistemas é direta. "Faturado" e "receita" coincidem no caso da escola, porque a mercadoria saiu e a cobrança nasceu no mesmo dia. Eles se separam em entrada antecipada, serviço ao longo do tempo, consignação e venda faturada com entrega adiada. Quem copia o valor da fatura para um campo chamado "receita" acerta no caso simples e erra em silêncio nos outros. Quem decide a classificação é a contabilidade da empresa; quem desenha a integração precisa saber que existem quatro casos.

## Duas áreas, uma palavra, e nenhuma das duas errada
Dalva e Inês riram da palavra "conta". Vladik Khononov conta um caso igual com a palavra *lead*, o interesse de um possível cliente. Para o marketing de uma empresa de televendas, é um acontecimento: alguém deixou o contato. Para vendas, é um processo longo, com ligações, pausas e desfecho [@khononov2021, p. 34]. Ele recusa a saída mais tentadora, um modelo único que sirva a todas as áreas: modelos assim, diz, acabam servindo mal a cada uma [@khononov2021, p. 35].

A Casa Jatobá tem ao menos cinco palavras desse tipo: conta, venda, cliente, entrega e fechado. "Fechado" é a mais perigosa. Para vendas, negócio fechado é o que foi **ganho**. Para o financeiro, mês fechado é o que **não se mexe mais**. Uma mensagem "o caso da escola está fechado" pode autorizar uma visita ou proibir uma correção.

A saída de Khononov é dar a cada palavra uma fronteira dentro da qual ela tem um sentido só. [aula:contexto2] trata de como desenhar essa fronteira. Aqui interessa uma consequência: a ligação entre CRM e ERP é uma **tradução**, e tradução precisa de alguém que conheça as duas línguas.

## Cada documento tem um gêmeo do outro lado
Até aqui olhamos só para a Casa Jatobá. A escola também tem sistemas. A venda dela é uma compra, a remessa é uma chegada, e o que a Casa Jatobá tem a receber é o que a escola tem a pagar.

| Na Casa Jatobá | Na escola Maré | Diferença normal entre os dois |
|---|---|---|
| pedido de venda | pedido de compra | nenhuma, depois de confirmado |
| remessa de 60 mesas | entrada de 60 mesas | o tempo da estrada, e o que quebrou |
| a receber, 36 mil | a pagar, 36 mil | fatura emitida que ainda não chegou |
| pagamento recebido | pagamento feito | um dia ou dois de banco |
| **oportunidade** | **não existe** | a escola não sabe que tem 70% de chance |

A última linha é a que melhor separa os dois sistemas. Quase tudo o que o ERP guarda tem um gêmeo fora da empresa, com quem dá para conferir. O funil não tem. Ninguém de fora assina uma chance.

As normas de auditoria usam a mesma ideia. O padrão dos Estados Unidos sobre evidência diz que, em geral, a informação vinda de uma fonte conhecedora e independente da empresa é mais confiável do que a obtida só dentro dela, e que o documento original vale mais do que a cópia [@pcaob1105]. É a terceira coluna da tabela lá do começo, dita por quem confere balanços. Por isso, quando dois números internos discordam e ninguém se entende, a saída mais curta costuma ser perguntar à cliente o que **ela** tem anotado.

Há uma assimetria incômoda nisso. A escola sabe quanto deve, e não sabe o que o CRM diz sobre ela. "Compradora indecisa, insiste em desconto" é um texto livre sobre uma pessoa identificável, escrito por alguém que não imaginava a leitora. Dado de pessoa em CRM tem regra própria no Brasil, que é assunto de [aula:lgpd]. O teste de convivência é mais antigo do que a lei: escreva o que você leria em voz alta para a pessoa.

# imagine
## O que os dois cadernos ensinam e o que eles escondem
**Onde a imagem acerta.** O caderno do balcão pode ter rasura, dúvida e apelido. O da cozinha não pode. A diferença não vem do capricho de quem escreve. Vem do que acontece depois: alguém compra ovos por causa do segundo.

**Onde engana.** Os dois cadernos ficam na mesma loja, e quem duvida grita por cima do balcão. Em uma empresa, as pessoas estão em prédios e horários diferentes, e a pergunta vira a mensagem de número quarenta e um na caixa de Inês. A distância transforma uma dúvida de cinco segundos em um projeto de integração.

**O que esconde.** A história não conta quem escreve em cada caderno, nem quem lê. Se a confeiteira só confere o próprio caderno, a conversa sobre o coco se perde. Se a dona passa a somar as conversas do balcão para cobrar metas, a atendente vai escrever menos conversas, ou conversas melhores do que as que teve. O caderno muda quando muda o uso que se faz dele. A seção "Quebre de propósito" traz pesquisa sobre isso.

Há ainda um terceiro caderno que ninguém menciona: o papelzinho no bolso da confeiteira, com a medida certa do forno velho. Toda empresa com ERP tem o equivalente, em geral uma planilha. Ele também volta adiante.

# preveja
## "Um sistema só acabaria com a discussão"
É a previsão mais comum diante das quatro respostas de Célia. Ela falha por um motivo que já estava no caso: Ruben e Inês usavam **o mesmo** sistema e deram respostas diferentes, 60 mesas e 36 mil. O banco de dados era um só. As perguntas eram duas.

A pesquisa de Oliveira e Hatakeyama traz um número curioso sobre isso. Entre os benefícios do ERP, só 17% dos respondentes marcaram o banco de dados único como de grande importância, e 30% o marcaram como de pouca. Já a integração dos processos recebeu 70% [@oliveira2012, p. 605]. E a confiabilidade dos dados apareceu como dificuldade grande para 44% [@oliveira2012, p. 602]. Quem respondeu foram responsáveis por tecnologia, em dados de 2006, sobre a própria empresa. Com essa ressalva, a leitura é: o que ajudou foi o trabalho passar de uma área a outra, e não o fato de os dados estarem no mesmo lugar.

## "O número maior é exagero de vendas"
Os 48 mil de Dalva não eram exagero. Eram a resposta certa a "quanto a escola se comprometeu a comprar?". Quem prevê má-fé procura um culpado. Quem prevê perguntas diferentes procura um nome. A segunda busca costuma acabar antes.

Existe um teste rápido. Pergunte à pessoa: "o que teria de acontecer amanhã para o seu número mudar?". Dalva dirá: "a escola cancelar uma parte". Ruben dirá: "sair outro caminhão". Inês: "eu emitir outra fatura". Tomé: "cair um pagamento". Quatro gatilhos, quatro números. Se duas pessoas dão o mesmo gatilho e números diferentes, aí sim existe um erro para procurar.

## "A diferença entre CRM e ERP é erro de integração"
Às vezes é. Antes de abrir um chamado, faça a conta. Toda diferença entre o que foi pedido e o que entrou no banco se divide em três pedaços, sem sobra:

$$ P - R = \underbrace{(P - E)}_{\text{a entregar}} + \underbrace{(E - F)}_{\text{a faturar}} + \underbrace{(F - R)}_{\text{a receber}} $$

$P$ é o valor pedido, $E$ o entregue, $F$ o faturado e $R$ o recebido, todos com o mesmo preço e na mesma data. A igualdade não depende da empresa: abra os parênteses, e $E$ e $F$ se cancelam. O que depende da empresa é cada pedaço ter **um dono e um prazo normal**.

| Pedaço | Escola Maré, 31 de março | Hotel Duna, 10 de maio | Quem responde | Quando deixa de ser normal |
|---|---|---|---|---|
| a entregar | 12 mil | 16 mil | estoque e fábrica | passou a data combinada |
| a faturar | 0 | 0 | faturamento | passou um dia da saída |
| a receber | 36 mil | 2 mil | financeiro | passou o vencimento |
| **pedido menos recebido** | **48 mil** | **18 mil** | | |

Um quarto pedaço aparece quando a comparação começa no CRM: oportunidades marcadas como ganhas que não viraram pedido, e pedidos cuja oportunidade ninguém marcou. Foi esse o caso da O-31. Se depois de preencher as linhas ainda sobrar diferença, essa sobra é o erro. Ela costuma ser muito menor do que o susto inicial.

::: limite O que a conta supõe
Mesmo preço do pedido ao recebimento, sem devolução, desconto, frete, imposto nem moeda estrangeira. Cada um desses vira uma linha a mais, com nome próprio. A conta continua fechando, porque é uma soma de diferenças vizinhas. O que ela não faz é dizer se os **fatos** são verdadeiros: uma remessa inventada fecha tão bem quanto uma real.
:::

# rodar
## As quatro respostas saem da mesma lista de fatos
A proposta de McCarthy cabe em poucas linhas de programa. A lista `eventos` tem um fato por linha, com data, tipo e valor em milhares. Ninguém guarda saldo nenhum. A função `total` soma o que já tinha acontecido até um dia, e cada coluna da saída é uma subtração.

```python rodar
eventos = [
    ("03-02", "chance", 48),
    ("03-10", "chance", -48),
    ("03-10", "pedido", 48),
    ("03-20", "entrega", 36),
    ("03-20", "fatura", 36),
    ("04-18", "dinheiro", 36),
]


def total(tipo, dia):
    return sum(v for d, t, v in eventos if t == tipo and d <= dia)


print("dia    chance entregar faturar receber recebido")
for dia in ("03-05", "03-10", "03-31", "04-18"):
    c, p, e, f, r = (total(t, dia) for t in ("chance", "pedido", "entrega", "fatura", "dinheiro"))
    partes = [p - e, e - f, f - r, r]
    assert sum(partes) == p
    print(dia, *(f"{x:7}" for x in [c, *partes]))
```

Procure a linha de 31 de março. A soma das quatro últimas colunas é 48: 12 a entregar, 36 a receber. Dalva, Inês e Tomé leem colunas diferentes da mesma linha, e a conta de Ruben é a de Dalva menos a primeira delas. O `assert` confere a soma em todas as datas. Se um dia ela não fechasse, o programa pararia.

A chance também tem um evento de saída, com valor negativo, no mesmo dia em que o pedido nasce. É a marcação de "ganha" que faltou no caso do slide. Apague esse par de eventos e a escola volta a aparecer duas vezes.

::: teorema Guardar fatos com data permite responder sobre qualquer dia passado
Seja $L$ uma lista de eventos com data, à qual só se acrescenta, e em que cada evento entra com a data em que aconteceu. Então todo saldo que seja soma de eventos até o dia $t$ pode ser calculado depois, para qualquer $t$. Se a empresa guarda só o saldo atual, isso não é possível em geral.
:::
::: demonstracao
**Primeira parte.** O saldo no dia $t$ é $S(t) = \sum_{d_i \le t} v_i$, com $d_i$ a data e $v_i$ o valor do evento $i$. Os termos dependem só de eventos com data até $t$. Como nada é apagado, todos estão em $L$ em qualquer momento posterior. Logo $S(t)$ pode ser refeito.

**Segunda parte.** Um contraexemplo é suficiente. Empresa A: entrega 36 em 20 de março e recebe 36 em 18 de abril. Empresa B: não entrega nem recebe nada. Em 30 de abril, o saldo a receber das duas é zero. Em 31 de março, era 36 em A e zero em B. O mesmo saldo atual corresponde a dois passados diferentes, e nenhuma conta sobre ele os distingue.
:::

A primeira parte tem uma condição escondida: "nada é apagado". Por isso o lançamento L-955 não apagou o L-801. E tem uma segunda, menos lembrada: a data de **acontecer** precisa ser guardada junto com a data de **registrar**. Uma remessa de 31 de março digitada em 2 de abril muda o março que já foi contado. As duas datas permitem responder "quanto era" e também "quanto achávamos que era". [aula:eventodominio] e [aula:extrato] continuam esse assunto.

```svg alt="Três barras de mesmo comprimento, 48 mil. Em 10 de março, tudo a entregar; em 31 de março, 12 a entregar e 36 a receber; em 18 de abril, 12 a entregar e 36 recebidos" legenda="Cada barra vale 48. Desça de uma data à outra: o comprimento não muda, e só a divisão muda. Uma barra de outro tamanho seria um erro para procurar."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">O pedido de 48 mil, dividido em três datas</text><text x="14" y="70" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">10/3</text><rect x="96" y="44" width="247.0" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="219.5" y="70" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">48</text><text x="372" y="70" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><text x="14" y="126" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">31/3</text><rect x="96" y="100" width="59.5" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="125.8" y="126" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12</text><rect x="158.5" y="100" width="184.5" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="250.8" y="126" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="372" y="126" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><text x="14" y="182" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">18/4</text><rect x="96" y="156" width="59.5" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="125.8" y="182" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12</text><rect x="158.5" y="156" width="184.5" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="250.8" y="182" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="372" y="182" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><rect x="14" y="222" width="18" height="18" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/><text x="40" y="236" font-size="15" fill="#e6edf3" text-anchor="start">a entregar</text><rect x="142" y="222" width="18" height="18" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="168" y="236" font-size="15" fill="#e6edf3" text-anchor="start">a receber</text><rect x="270" y="222" width="18" height="18" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="296" y="236" font-size="15" fill="#e6edf3" text-anchor="start">recebido</text></svg>
```

## O funil do CRM é uma soma de apostas
No outro sistema a aritmética muda. A oportunidade de 48 mil não vai virar 30 mil: vai virar 48 ou zero. O CRM costuma mostrar a **soma ponderada**, cada valor vezes a sua chance. A soma responde a uma pergunta, "quanto daria em média, se este mês se repetisse muitas vezes?". A direção costuma ouvir outra: "quanto vai entrar?".

O programa pega cinco oportunidades inventadas, em milhares, e percorre os 32 desfechos possíveis. Ele supõe que uma venda não influencia a outra.

```python rodar
from itertools import product

vendas = [(48, 0.7), (20, 0.5), (15, 0.6), (90, 0.2), (12, 0.8)]


def distribuicao(vendas):
    d = {}
    for caso in product((0, 1), repeat=len(vendas)):
        chance, valor = 1.0, 0
        for ganhou, (v, p) in zip(caso, vendas):
            chance *= p if ganhou else 1 - p
            valor += v * ganhou
        d[valor] = d.get(valor, 0) + chance
    return d


d = distribuicao(vendas)
media = sum(v * p for v, p in d.items())
print("soma do funil:", sum(v for v, _ in vendas))
print("soma ponderada:", round(media, 1))
perto = sum(p for v, p in d.items() if abs(v - media) <= 5)
print(f"chance de cair a 5 mil dela: {perto:.0%}")
abaixo = sum(p for v, p in d.items() if v < media / 2)
print(f"chance de vir menos da metade: {abaixo:.0%}")
moda = max(d, key=d.get)
print(f"total mais provável: {moda}, com {d[moda]:.0%}")
```

Leia a primeira linha da saída como o sonho, 185, e a segunda como a média, 80. A terceira é a que surpreende: existe 12% de chance de o mês terminar a até 5 mil da média. O total mais provável é 75, e mesmo ele só acontece em 13% dos casos. Há 18% de chance de vir menos da metade.

A culpa é da oportunidade de 90 mil, com 20% de chance. Ela põe 18 mil na soma ponderada, e em nenhum desfecho entram 18 mil. O desvio padrão do total, a distância típica entre o resultado e a média, é de 44 mil. Sem ela, a média cai para 62 e o desvio para 26.

Três regras de uso saem daí:
1. **Mostre uma faixa.** "Entre 40 e 125, com centro em 80" ajuda o caixa mais do que "80,2".
2. **Tire da soma o negócio que é grande demais para ela**, e trate-o como uma decisão à parte: "com ele" e "sem ele".
3. **Desconfie da independência.** Se as cinco clientes dependem do mesmo orçamento público, elas ganham ou somem juntas, e a faixa verdadeira é mais larga do que a calculada.

## De onde vem o 70%?
O programa aceitou as chances sem perguntar. Alguém as escreveu. Na documentação de ensino da Salesforce, cada etapa da oportunidade se liga a uma categoria de previsão, e a empresa pode ajustar essa ligação e a porcentagem de confiança de cada categoria [@trailhead2026]. Ou seja: em uma configuração comum, o 70% diz **em que etapa** a conversa está. Não foi medido naquela cliente.

Dá para medir se ele merece confiança. Junte as oportunidades encerradas do último ano, agrupe pela chance que tinham em uma data fixa e conte quantas foram ganhas.

::: exemplo O funil da Casa Jatobá em um ano, com números inventados
| Chance escrita | Oportunidades | Ganhas | Fração ganha | Esperado |
|---|---|---|---|---|
| 80% | 30 | 18 | 60% | 24 |
| 50% | 40 | 14 | 35% | 20 |
| 20% | 50 | 9 | 18% | 10 |
| **total** | **120** | **41** | **34%** | **54** |

A equipe esperava 54 vendas e teve 41. O erro não está espalhado: a etapa de 20% acertou, e as de 50% e 80% prometeram demais. Trocar 80 por 60 e 50 por 35 conserta a soma sem ninguém trabalhar mais.
:::

```svg alt="Gráfico com a chance escrita na horizontal e a fração ganha na vertical. Os pontos são 20% com 18%, 50% com 35% e 80% com 60%, os dois últimos abaixo da linha tracejada" legenda="Se cada ponto caísse no tracejado, a chance escrita seria honesta. O traço vermelho mostra quanto a etapa prometeu além do que entregou. Números inventados."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M70 30V220H370" fill="none" stroke="#475569" stroke-width="2"/><path d="M70 220L370 30" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="130.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="62" y="187.0" font-size="15" fill="#a9b7c6" text-anchor="end">20%</text><text x="220.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="62" y="130.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="310.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text><text x="62" y="73.0" font-size="15" fill="#a9b7c6" text-anchor="end">80%</text><circle cx="130.0" cy="185.8" r="8" fill="#facc15"/><text x="144.0" y="201.8" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18%</text><path d="M220.0 125.0V153.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="220.0" cy="153.5" r="8" fill="#facc15"/><text x="234.0" y="169.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">35%</text><path d="M310.0 68.0V106.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="310.0" cy="106.0" r="8" fill="#facc15"/><text x="324.0" y="122.0" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">60%</text><text x="220" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">chance escrita no CRM</text><text x="80" y="26" font-size="15" fill="#e6edf3" text-anchor="start">fração que foi ganha</text><text x="220" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">tracejado: promessa igual ao resultado</text></svg>
```

O exemplo tem três cuidados. As chances são as que estavam escritas em uma **data fixa** do passado. Se usarmos a última chance antes do fim, ela já se aproxima de zero ou de cem, e o acerto parece ótimo. Com 30 casos, a fração de 60% tem margem larga: algo como 42% a 78%, na conta usual de dois erros padrão. E a tabela mede a **etapa**, e não a pessoa. Fazer a mesma tabela por vendedora, com oito casos para cada uma, mede principalmente a sorte.

## A máquina acerta mais do que quem vende? Quase sempre, no caso publicado
Junchi Yan e colegas, da IBM, testaram isso com as oportunidades de serviços de uma grande empresa de tecnologia que vende para outras empresas. Compararam um modelo estatístico com a nota dada por quem vende, em oito recortes geográficos e dois trimestres. O artigo descreve o problema de partida sem rodeio: a classificação à mão traz viés pessoal, e fica difícil comparar equipes, porque umas superestimam e outras subestimam [@yan2015, p. 2].

Pelas médias trimestrais das tabelas do artigo, o modelo ficou à frente em 13 das 16 comparações. A contagem é da aula [@yan2015, p. 4]. Em três, quem vende ganhou, e duas delas foram na mesma região. Os autores não explicam por quê.

::: limite O que esse resultado permite dizer
Uma empresa, uma linha de serviços, dois trimestres de 2014, autores que construíram o modelo. A medida usada avalia a **ordem** das oportunidades, quais merecem atenção primeiro, e não se 70% quer dizer 70%. O estudo não mostra que a previsão melhorou a venda. E a nota humana e o modelo leem a mesma base: se quem vende para de escrever no CRM, o modelo também fica sem assunto.
:::

## Quantas vezes a cópia da noite engana?
A decisão da aula aceitou até um dia de atraso no CRM. "Até um dia" é uma medida do relógio. O que interessa a Dalva é outra: em quantas consultas ela vai ler algo que já mudou?

Dá para estimar com os números do caso e três suposições. São 120 pedidos por mês, ou 5,5 por dia útil, com 22 dias. Cada pedido passa por três mudanças: saiu, foi faturado, foi pago. São 16,4 mudanças por dia. Suponha que um pedido fique aberto 30 dias úteis, do sim ao pagamento. Pela lei de [aula:little], há em média $5{,}5 \times 30 \approx 164$ pedidos abertos ao mesmo tempo.

No meio do expediente, metade das mudanças do dia já aconteceu: 8,2. A cópia desta noite não sabe delas. A fração de pedidos com situação velha na tela é $8{,}2 / 164 = 5\%$. Se as 12 pessoas fazem 60 consultas por dia, cerca de **3 mostram algo ultrapassado**, contra as 40 mensagens que Inês recebia.

A conta também diz o que faria a decisão mudar:
- **Consultas concentradas.** Quem visita uma cliente olha justamente o pedido que está andando. Se a chance de ele ter mudado hoje é o triplo da média, são 9 consultas, e não 3.
- **Ciclo curto.** Com pedidos abertos por 3 dias, há 16 abertos, e metade deles muda antes do meio do dia. A cópia da noite deixa de servir.
- **Custo de cada engano.** Três leituras velhas por dia são toleráveis quando a tela mostra a hora da cópia. Sem a hora, cada uma pode virar uma promessa.

A frequência da cópia, portanto, se escolhe pela razão entre a velocidade das mudanças e o tamanho da carteira, e não pela pressa de quem pede.

# linhas
## O instante em que a mesa muda de dono
A linha 5 da folha dizia que a regra da receita é da contabilidade. Vale conhecer o mecanismo, porque ele decide qual campo a integração deve levar.

Quando a obrigação se cumpre em um momento específico, o CPC 47 pede para achar o momento em que o cliente obtém o controle. Ele lista indicadores, sem dar peso fixo a nenhum: o direito presente a pagamento, a titularidade legal, a posse física, os riscos e benefícios da propriedade e o aceite do cliente [@cpc47, item 38]. A própria norma avisa que a posse física pode enganar. Na consignação, outra empresa tem a mercadoria e a vendedora ainda a controla. Na venda faturada com entrega adiada a pedido do comprador, acontece o contrário [@cpc47, item 38 e B77 a B79].

Agora releia a folha da Casa Jatobá com essa lista na mão. Cada indicador mora em um lugar diferente:

| Indicador | Onde costuma estar | O que a integração leva |
|---|---|---|
| direito a pagamento | condição de pagamento, no pedido | a condição, e não só o valor |
| titularidade e riscos | contrato: quem paga se o caminhão tombar | a cláusula de entrega |
| posse física | recibo assinado na escola | a data da **chegada**, e não só a da saída |
| aceite | conversa, mensagem, termo assinado | o anexo, muitas vezes no CRM |

O último item inverte uma suposição. O CRM, onde moram as afirmações fracas, às vezes guarda a única prova do aceite. Quem apaga o histórico de conversas de uma conta encerrada pode apagar a prova de uma receita. Antes de definir prazo de descarte, pergunte à contabilidade e ao jurídico.

E a remessa registra a **saída**. Se o contrato diz que o risco só passa na porta da escola, uma carga que sai em 31 de março e chega em 2 de abril pertence a abril. O programa da seção anterior tratou entrega e saída como o mesmo dia, porque no caso eram. Um sistema de verdade precisa das duas datas.

## As duas pernas do lançamento pegam um tipo de erro e deixam passar outro
O lançamento L-801 mexeu em duas contas pelo mesmo valor. A folha deixou de fora o segundo lançamento do dia, o do custo. Suponha que cada mesa custe 380 para fazer.

| Lançamento | Conta que recebe | Conta que cede | Valor |
|---|---|---|---|
| L-801, a venda | clientes a receber | vendas | 36.000 |
| L-802, o custo | custo do que foi vendido | estoque | 22.800 |
| L-955, o pagamento | banco | clientes a receber | 36.000 |

A margem dessas 60 mesas, 13.200, só aparece porque os dois primeiros existem. Quem leva ao CRM apenas o L-801 mostra a Dalva uma venda sem custo, e ela negocia desconto no escuro.

A regra das partidas dobradas diz que, em cada lançamento, o total das contas que recebem é igual ao das que cedem. Daí sai uma garantia e um limite.

::: teorema O balancete fecha sempre, e por isso prova pouco
Se todo lançamento tem os dois lados iguais, a soma dos dois lados de **todas** as contas é igual, em qualquer conjunto de lançamentos. Logo, o balancete fechado não distingue um conjunto certo de um conjunto em que falta um lançamento inteiro, em que um lançamento entrou duas vezes ou em que a conta escolhida foi a errada.
:::
::: demonstracao
Some a diferença entre os lados, lançamento por lançamento. Cada parcela é zero, e a soma de zeros é zero, para qualquer subconjunto, com qualquer repetição. Trocar a conta de um lado muda onde o valor cai, e não o valor. Nos três casos de erro, a diferença continua zero.
:::

O que o balancete pega é o lançamento com um lado só ou com valores diferentes. Hoje o ERP nem deixa gravar isso. Os erros que sobram são justamente os que ele não vê, e para eles a empresa precisa seguir o documento anterior, como faz [aula:pontaponta], ou perguntar ao gêmeo do outro lado.

## Um caminhão às 23h de 31 de março
A data parece o campo mais inocente do sistema. Três empresas com o mesmo caminhão podem ter marços diferentes.

A carga de 10 mesas, 6 mil, sai às 23h do dia 31. O motorista chega à escola às 9h do dia 1º. O conferente digita a saída às 8h do dia 1º, quando o turno começa. A fatura nasce às 8h05.

| Regra de data usada no número | Março | Abril |
|---|---|---|
| quando o caminhão saiu | 6 mil | 0 |
| quando alguém digitou | 0 | 6 mil |
| quando a escola recebeu | 0 | 6 mil |
| data da fatura | 0 | 6 mil |

Três regras concordam aqui, e por motivos distintos: se o turno da noite passar a digitar na hora, uma delas muda de lado. Quem audita chama isso de **corte**, a fronteira entre um período e o seguinte. A pergunta "qual data?" não tem resposta técnica. Para receita, decide a norma e o contrato. Para o frete, vale a saída. Para medir a pontualidade com a escola, a chegada. O sistema precisa guardar as quatro com nomes diferentes. Um campo chamado só `data` é uma briga marcada para o fim do mês.

## O pacote genérico também foi negociado, e a página acabou
Quando a consultoria diz "o padrão do sistema é assim", parece que fala uma lei da natureza. Neil Pollock, Robin Williams e Luciana D'Adderio foram ver como esse padrão nasce. Acompanharam dois pacotes para universidades, um deles um módulo da SAP. Em reuniões na Alemanha, gente de mais de uma dúzia de universidades explicava as próprias regras, e uma consultora tentava juntar tudo em transparências de retroprojetor [@pollock2007, p. 8-9].

Os autores deram nome ao trabalho: **generificação**. Uma necessidade só entrava no produto se outra universidade a reconhecesse. As participantes aprenderam a buscar aliadas, dizendo "nós fazemos o mesmo" [@pollock2007, p. 11]. O que era de uma só ficava para depois, por conta de quem pediu. Uma universidade precisava guardar o sobrenome anterior de quem se casou. O pedido foi classificado como específico e devolvido [@pollock2007, p. 11-12]. Em outro momento, quando um participante ia listar mais diferenças, a resposta foi que a página estava cheia [@pollock2007, p. 12].

O estudo é uma etnografia de dois produtos e não mede qualidade. Ele muda a pergunta que se faz diante de um campo que falta. Em vez de "por que somos tão esquisitos?", pergunte "quem estava na sala quando isto foi desenhado, e nós nos parecemos com eles?". Às vezes a resposta é que o costume da casa não faz falta a ninguém. Às vezes é que ele existe por uma lei brasileira. Oliveira e Hatakeyama registram a adaptação à economia e à legislação do país como dificuldade grande para 37% das indústrias [@oliveira2012, p. 602]. Decidir entre ajustar o processo e ajustar o sistema é a aula [aula:implantarerp].

### Ser a cliente preferida tem preço
O outro pacote do estudo era de uma empresa menor, com mais de quarenta universidades clientes [@pollock2007, p. 6]. Ela dividia essas clientes em três grupos: estratégicas, consultivas e transacionais. As duas primeiras eram ouvidas sobre o futuro do produto. As últimas ficavam à distância, porque, nas palavras do diretor, não queriam gastar [@pollock2007, p. 14]. Contavam a data de chegada e a disposição de **mudar o próprio jeito de trabalhar** para caber no modelo. Quem aceitava ganhava voz no desenho [@pollock2007, p. 15].

Para a Casa Jatobá, isso vira três perguntas antes de assinar. Em que grupo o fornecedor nos põe? O que ele espera em troca de nos ouvir? E quem, dentro de casa, vai pagar por essa mudança? A resposta da terceira quase nunca é quem assina. Se vendas passar a registrar o motivo de cada perda porque o fornecedor precisa do campo cheio para vender um módulo novo, a equipe de Dalva está trabalhando pelo futuro do produto dos outros. Pode valer a pena. Precisa ser dito.

A consultoria ocupa um lugar entre os dois. Ela conhece o padrão, e a experiência de Otávio com dez empresas parecidas é útil de verdade. Ela também ganha por projeto entregue, e não por briga evitada. Pedir a ela "o que costuma dar errado depois que vocês vão embora?" costuma render mais do que pedir a lista de boas práticas.

## Onde pôr a fronteira, quando os dois produtos oferecem a mesma tela
O ERP da TOTVS citado nas fontes desta aula também registra oportunidades. Nada impede um CRM de emitir pedidos. A sigla no contrato não decide quem guarda o quê. Quatro perguntas decidem, e a ordem importa:

1. **Quem precisa agir por causa deste registro?** Se a fábrica corta madeira, o registro precisa morar onde a fábrica trabalha, ou chegar lá antes do corte.
2. **O que precisa ser verdade ao mesmo tempo?** Reservar o estoque e aceitar o pedido deveriam acontecer juntos. Separados em dois sistemas, alguém vende a última mesa duas vezes. O nome técnico do problema e as saídas estão em [aula:duplaescrita].
3. **Quem pode corrigir, e quem precisa saber que foi corrigido?** Um pedido alterado depois da remessa é outro assunto, com outra aprovação.
4. **Qual sistema continua de pé se o outro for trocado?** O contrato do CRM pode acabar em dois anos. O histórico contábil é guardado por obrigação legal.

A resposta pode variar por campo: o telefone da compradora nasce no CRM, e o limite de crédito, no ERP. Essa divisão campo a campo é a aula [aula:mestreerp]. E [aula:fonteverdade] mostra por que "quem manda" são vários poderes, que podem ficar em mãos diferentes.

## A ligação entre O-31 e P-207 vale mais do que os dois números
No conserto do slide, a peça decisiva foi uma linha: "O-31, ligada ao pedido P-207". Ela parece um detalhe de cadastro. Sem ela, três perguntas ficam sem resposta: quais oportunidades ganhas ainda não viraram pedido, quais pedidos nasceram sem conversa e quanto tempo passa entre o sim e o compromisso.

A ligação também não é sempre de um para um. A escola pode fechar uma conversa e fazer três pedidos, um por prédio. Um pedido anual de uma rede de hotéis pode reunir cinco conversas. Por isso a ligação merece ser guardada como registro próprio, com as duas pontas e a data, e não como um campo dentro de um dos lados. Um campo só aceita um valor, e a segunda ligação apagaria a primeira.

::: experimento Meça a ligação na sua empresa, em uma hora
Peça trinta oportunidades ganhas do trimestre passado, sorteadas. Para cada uma, procure o pedido. Anote quatro desfechos: achei pelo número; achei pelo nome e pelo valor; achei mais de um; não achei. Só o primeiro conta como ligação. Com 30 casos, um resultado de 60% quer dizer algo entre 42% e 78%. É pouco para um relatório e suficiente para decidir se vale investigar.
:::

# quebre
## O pedido era verdadeiro, e a data foi escolhida
O slide da primeira passada contou a mesma venda duas vezes. O caso a seguir é mais difícil: nenhum documento era falso.

Em 2021, a comissão de valores mobiliários dos Estados Unidos encerrou um processo contra a fabricante de roupas esportivas Under Armour, que aceitou pagar uma multa sem admitir nem negar os fatos descritos. Segundo a ordem, a empresa vinha anunciando crescimento de receita acima de 20% ao ano havia 26 trimestres. Em 2015, as previsões internas ficaram abaixo do que analistas esperavam. A direção mandou procurar pedidos que os clientes queriam receber **no trimestre seguinte** e pediu que aceitassem a entrega antes [@sec2021, p. 2-3].

Em seis trimestres, cerca de 408 milhões de dólares em pedidos mudaram de data. Sem isso, a empresa teria ficado abaixo da expectativa em todos eles [@sec2021, p. 2]. Em alguns casos, a cliente ganhou desconto e prazo maior para aceitar. Uma delas pediu 30% de desconto para receber ainda mais mercadoria cedo, e levou 25% [@sec2021, p. 6].

A nota de rodapé da ordem é a parte que mais interessa a esta aula. O documento **não** conclui que a receita foi registrada contra as regras contábeis [@sec2021, p. 2]. O pedido existia, a mercadoria saiu, a fatura foi emitida. O problema apontado foi outro: explicar o crescimento por novos produtos e pela força da marca, sem contar que uma parte vinha de vendas tiradas do futuro.

```svg alt="Dois trimestres lado a lado. Um bloco sai do próximo trimestre, que fica com um espaço vazio tracejado, e sobe em cima do trimestre atual" legenda="Siga a seta. Nada foi inventado: o mesmo bloco mudou de trimestre. Olhar uma coluna só mostra crescimento. Desenho sem escala."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="110" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">este trimestre</text><text x="290" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">o próximo</text><path d="M200 14V214" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/><rect x="40" y="110" width="140" height="90" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="110" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">pedidos dele</text><rect x="40" y="62" width="140" height="44" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="110" y="89" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">puxados</text><rect x="220" y="156" width="140" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="290" y="183" font-size="15" fill="#e6edf3" text-anchor="middle">pedidos dele</text><rect x="220" y="108" width="140" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="290" y="135" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">já não existe</text><path d="M290 104C290 60 240 50 190 78" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M182 82l9 -5v10z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M290 104C290 60 240 50 190 78"/></circle><text x="200" y="240" font-size="15" fill="#e6edf3" text-anchor="middle">O faturado sobe agora</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">e falta no trimestre seguinte</text></svg>
```

O que os nossos quatro números teriam mostrado? "Faturado" subiria. "A entregar" cairia junto, porque a reserva de pedidos do trimestre seguinte estava sendo consumida. Quem olha uma coluna vê crescimento. Quem olha as duas vê o mesmo trabalho mudando de lugar. A pergunta que uma arquiteta pode deixar pronta no painel é barata: **quanto do faturado deste mês tinha entrega pedida para o mês que vem?** Ela só existe se o sistema guardar a data que a cliente pediu, sem escrever por cima quando a data muda.

## A comissão puxa a data do documento
Por que alguém mudaria uma data? Muitas vezes, porque o próprio dinheiro depende dela.

Ian Larkin estudou os vendedores de uma grande empresa de software corporativo cuja comissão **acelerava**: quanto mais a pessoa vendia no trimestre, maior a porcentagem. O resumo do artigo publicado diz que os vendedores deslocavam o fechamento para aproveitar a regra e aceitavam preços bem menores nos trimestres em que fechar lhes rendia mais. O custo estimado para a empresa foi de 6% a 8% da receita [@larkin2014].

Um segundo texto dele, sobre a mesma empresa, permite ver a engrenagem. Uma venda de 250 mil dólares rendia 2% se fosse a única do trimestre, e 24% se viesse depois de outros 6 milhões [@larkin2011, p. 6]. São 5 mil ou 60 mil dólares pelo mesmo trabalho. O estudo usa 4.412 vendas feitas de 1998 a 2002 [@larkin2011, p. 11]. E traz uma surpresa: perto do corte para entrar no clube anual dos 10% que mais vendiam, vários vendedores abriram mão de comissão para antecipar a venda. O prêmio era uma viagem, um aviso para toda a empresa e uma estrela dourada no cartão. O valor médio que davam a ele foi estimado em 27 mil dólares, com margem de erro larga [@larkin2011, p. 1, 39].

O estudo de Paul Oyer olha de mais longe, para a indústria: as vendas são maiores no fim do ano fiscal e menores no começo, mesmo descontado o ciclo do calendário [@oyer1998]. É o que se esperaria se muita gente estivesse escolhendo datas.

::: limite O que esses estudos não autorizam
Eles não dizem que vendedoras e vendedores são desonestos. Dizem que uma regra que paga por data produz datas. Troque a regra, e o comportamento muda. As duas obras de Larkin tratam de uma única empresa, com vendas enormes e ciclos de um a dois anos. Na Casa Jatobá, que vende mesas em dez dias, o efeito pode ser bem menor. Lemos o artigo de 2014 e o de Oyer só pelo resumo.
:::

Para quem desenha a integração, sobra uma regra prática: **antes de escolher o evento que dispara um número, pergunte quem recebe por ele**. O campo mais disputado de um CRM não é o valor. É a data prevista de fechamento.

## Vendas parou de escrever, e o motivo fazia sentido
Cheri Speier e Viswanath Venkatesh acompanharam 454 vendedores de duas empresas que implantaram ferramentas de automação de vendas, o parente próximo do CRM. Logo depois do treinamento, a impressão era boa. Seis meses mais tarde, a ferramenta tinha sido amplamente rejeitada, e as faltas e os pedidos de demissão tinham subido de modo significativo. Quem tinha compromisso profissional mais forte foi quem passou a ver o próprio trabalho de forma mais negativa [@speier2002].

O estudo é de 2002, mediu percepção por questionário, e lemos o resumo. Não há grupo sem ferramenta para comparar, ao menos no que o resumo conta. Mesmo assim, ele derruba duas explicações preguiçosas. Não foi falta de treinamento, porque a boa impressão veio logo depois dele. E não foi falta de profissionalismo, porque os mais comprometidos reagiram pior.

Uma leitura possível, da aula: quem vende construiu a carreira sobre conhecer pessoas. Um campo obrigatório chamado "motivo da perda", lido por alguém que nunca visitou a cliente, diz que esse conhecimento agora pertence à empresa. Às vezes ele deve mesmo pertencer: se Dalva sair, a escola não pode perder o histórico. Mas é uma transferência de poder, e merece ser combinada, e não embutida em uma tela.

## Ver tudo controla ou liberta? A pesquisa encontrou as duas coisas
O ERP põe na mesma tela o que antes ficava na gaveta de cada área. Siew Kien Sia e colegas estudaram um hospital de Singapura com questionário a 260 pessoas e entrevistas com 23. O resumo conta que o sistema permitia as duas direções, dar autonomia e vigiar. A direção resistiu de propósito à autonomia, para recuperar o poder que sentia perder com a implantação, e a vigilância apareceu quase sem ninguém planejar [@sia2002].

Sonia Decoster fez perguntas parecidas em uma multinacional, com 213 respostas em oito países, em dissertação na Universidade de São Paulo. O resultado foi outro. As pessoas não se sentiam mais controladas, e a informação visível aparecia ligada a mais autonomia [@decoster2008, p. 113].

Quem tem razão? As duas, cada uma no seu caso, e a própria autora ajuda a ver por quê. A amostra não foi sorteada, então vale para quem respondeu. A pesquisa mede associação, e não causa. E a gerência foi quem mais discordou de que o sistema controla, o que ela considera coerente com quem não sofre o controle vindo de cima [@decoster2008, p. 113, 115].

A tela é a mesma. O que muda é a regra sobre quem olha e o que faz depois. "Quem viu a remessa atrasada liga para o Ruben" é um uso. "A lista de remessas atrasadas por conferente vai para a diretoria" é outro, com os mesmos dados. Olga Volkoff, Diane Strong e Michael Elmes, em três anos dentro de uma implantação, propõem que rotinas e papéis ganham um lado material quando entram no sistema: passam a existir também na tela, e não só no combinado e na prática [@volkoff2007]. O combinado se muda em uma conversa. A tela, em um projeto.

## A planilha ao lado é uma informação
Rodrigo Angonese estudou três empresas brasileiras que trocavam de ERP, em tese de doutorado na Universidade Regional de Blumenau, com 17 entrevistas. Na primeira, a implantação não atingiu o objetivo, e o fator mais forte foi a **confiança**: a consultoria do fornecedor não conseguiu dar segurança a quem participava [@angonese2012, p. 131, 194]. Na segunda, o sistema entrou. A insegurança acompanhou o processo até os gestores verem que o sistema funcionava, e por um tempo eles mantiveram os próprios controles ao lado dos procedimentos novos [@angonese2012, p. 195].

Ele também procurou poder institucional como causa da resistência e **não** achou evidência em nenhum dos casos [@angonese2012, p. 193, 203]. Guarde isso para a próxima vez que alguém explicar uma planilha dizendo "é política". Pode ser. Nessas empresas, foi confiança, hábito, insegurança e falta de conhecimento.

A planilha paralela responde a uma pergunta que o sistema não responde, ou responde de um jeito em que a pessoa ainda não acredita. Proibir a planilha apaga o sintoma. Peça para vê-la. A coluna que existe nela e falta no ERP é o requisito que ninguém escreveu.

## Comprar os dois compensa? A resposta mudou com a sigla
| Estudo | O que olhou | O que achou |
|---|---|---|
| [@hitt2002] | empresas que investiram em ERP, vários anos | melhor desempenho em muitas medidas; queda de produtividade logo depois da implantação |
| [@hendricks2006] | anúncios de 186 implantações de ERP e 80 de CRM | alguma melhora de lucratividade com ERP, sem ganho nas ações; nenhum sinal de melhora com CRM |
| [@krasnikov2009] | bancos comerciais dos Estados Unidos | com CRM, a eficiência de custo caiu e a de lucro subiu; adotar mais tarde ajudou mais |

Lemos os três pelo resumo. Todos comparam empresas que **escolheram** comprar, e quem escolhe pode já ser diferente. Hendricks e colegas olham preço de ação e balanço, e Krasnikov e colegas, um setor só, o que ajuda a explicar a discordância sobre CRM. O que dá para levar: nenhum dos três sustenta "o sistema se paga sozinho", e dois avisam que a conta piora em alguma medida antes ou enquanto melhora em outra. Quem apresenta o projeto deveria prometer a queda junto com o ganho.

## Quem digita quase não aparece na conta
O conferente do turno da noite cria a remessa. É dele o dado que todo o resto usa. Ele raramente é ouvido quando o sistema é escolhido, e a pesquisa sofre do mesmo defeito.

Volte às trinta indústrias de Oliveira e Hatakeyama. Em 80% delas, a gerência e a alta direção participaram do projeto. Só 37% concordaram que os usuários-chave se comprometeram e participaram de verdade, e 57% **discordaram** de que os usuários conheciam plenamente o sistema. Em 67% houve resistência às mudanças [@oliveira2012, p. 604]. Repare em quem respondeu ao questionário: responsáveis pela área de tecnologia. A frase "houve resistência" é o relato de um lado.

O que o conferente diria? Talvez que a tela nova pede nove campos com luvas nas mãos, e que por isso ele anota no papel e digita tudo às oito. É a explicação mais simples para o caminhão das 23h ter aparecido em abril. Vinte minutos ao lado dele valem mais do que uma regra que proíbe digitar depois.

## A venda que volta
Em 25 de abril, a escola devolve 5 mesas com o tampo rachado. São 3 mil. Alguém pergunta se dá para "corrigir a fatura".

Em um ERP, a saída é registrar um fato novo: a entrada das 5 mesas, um crédito de 3 mil para a escola e o custo de volta ao estoque, ou à sucata. Os documentos de março ficam como estavam, porque em março aquilo era verdade. Quem recalcular o dia 31 de março continuará achando 36 mil a receber.

No CRM, a devolução costuma não chegar. A oportunidade O-31 segue "ganha, 48 mil". Dali a um ano, alguém calcula quanto vale a escola somando oportunidades ganhas, e o número sai maior do que o dinheiro que entrou. O conserto é decidir qual dos dois responde por "quanto esta cliente comprou": o ERP, com as devoluções dentro. O CRM pode mostrar esse número. Não deveria calculá-lo.

## Quando dois sistemas são demais
Uma oficina com três pessoas e quarenta clientes não precisa desta aula inteira. Um sistema só, ou um caderno, responde às quatro perguntas, porque todo mundo ouve a mesma conversa. O segundo sistema compensa quando quem conversa com a cliente e quem cumpre a promessa deixam de se encontrar. O sinal não é o número de clientes. É a frase "eu não sabia que faltavam vinte mesas".

# agora
## A tarde em que "venda" ganhou uma definição, e três pessoas perderam alguma coisa
Célia gostou das três perguntas no quadro e quis ir além: um painel mensal com **uma** linha chamada "vendas". Contratou uma consultoria para configurar. Otávio, o consultor, chega com o relatório padrão do ERP aberto e uma frase pronta: "no sistema, venda é o que foi faturado. É o padrão do mercado, e em duas semanas está no ar".

Ninguém discorda na hora. Dalva fica quieta e faz uma conta no verso da folha.

| Março, equipe de vendas | Valor | Comissão de 2% |
|---|---|---|
| Pedidos fechados | 400 mil | 8.000 |
| Faturado | 290 mil | 5.800 |

A comissão sempre foi paga pelo pedido. Se "venda" virar "faturado", a equipe recebe 2.200 a menos em março pelo mesmo trabalho. A diferença volta quando a fábrica entregar, em algum mês. Quem decide esse mês é Ruben.

**O que Ruben não diz em voz alta.** A meta dele é o custo do frete, e caminhão meio vazio estoura a meta. Por isso ele espera juntar carga. Ninguém nunca reclamou, porque ninguém fora do estoque pagava pela espera. Com a definição nova, doze pessoas vão pagar, e ligar para ele todos os dias.

**O que Inês diz.** Que comissão sobre pedido já fez a empresa pagar por mesas que nunca saíram: em fevereiro, uma cliente cancelou 30 mil em pedidos, e os 600 de comissão não voltaram. Ela tem razão.

**O que Otávio não conta.** Que o relatório de pedidos e o de faturado podem conviver, e que isso são mais duas semanas fora do contrato. Não é má-fé. É o escopo que ele vendeu, por um preço que a própria empresa negociou.

A reunião parece técnica, uma escolha de campo. Lynne Markus descreveu três explicações para a resistência a um sistema: o problema está nas pessoas, o problema está no desenho, ou está no **encontro** entre o desenho e a organização em que ele cai. Em um caso estudado por ela, a terceira serviu melhor a quem implanta [@markus1983]. A cena cabe na terceira. Dalva não é avessa a mudança, e o relatório de Otávio funciona. O que não funciona é colocar aquele campo no meio daquela regra de comissão e daquela meta de frete.

Keiko pede dez minutos e escreve o que cada escolha faz com o risco do atraso:

- **Pagar pelo pedido.** O risco fica com a empresa. Vendas pode prometer uma data impossível e receber mesmo assim. Inês continua sem poder reaver comissão de cancelamento.
- **Pagar pelo faturado.** O risco vai para vendas, que não manda no caminhão. Dalva tende a oferecer o que está em estoque, e não o que a escola precisa.
- **Metade em cada um, com os dois números no painel.** Março paga 4.000 mais 2.900, ou 6.900. Quem fecha recebe logo uma parte, e tem motivo para acompanhar a entrega. O preço: duas apurações por mês, uma regra a mais para explicar, e a briga de Ruben com o frete continua sem solução.

Ela recomenda a terceira, com uma condição que não é de sistema: Célia precisa rever a meta de Ruben **antes** de o painel entrar no ar. Sem isso, a definição nova só escolhe quem vai sofrer com a meta velha.

Há pesquisa que aponta para a mistura. Em um banco de microcrédito, Minkyung Kim e colegas viram que pagar só por novos clientes levava o pessoal de vendas a trazer clientes ruins, sobre os quais sabia mais do que o banco. Um incentivo pela manutenção da carteira moderava o efeito [@kim2018]. Lemos o resumo. É crédito, e não móvel, e o estudo não testa a divisão meio a meio, que é uma escolha da aula.

::: exercicio Escreva para quem não estava na sala
Célia saiu antes do fim. Escreva para ela, em até 150 palavras, o que está sendo decidido, a recomendação, o que se perde e o que você precisa dela, com data. Não diga que alguém está "resistindo". Depois compare com o modelo.
:::
::: solucao
"Célia, a escolha da linha 'vendas' muda a comissão, e não só o painel. Pelo faturado, a equipe recebe 2.200 a menos em março por atraso que não controla. Pelo pedido, seguimos pagando por venda cancelada: foram 600 em fevereiro.

Recomendo mostrar os dois números, com nome, e pagar metade em cada um. Perdemos simplicidade: duas apurações por mês, e duas semanas a mais de consultoria.

Isso só funciona se a meta de frete do Ruben mudar. Hoje ele ganha quando espera encher o caminhão, e a espera passaria a custar a vendas. Falei com ele e com a Dalva, e os dois leram esta mensagem.

Preciso de você até quinta, dia 9: sim ou não para os dois números, e meia hora com o Ruben sobre a meta. Sem resposta, abril segue com a regra atual, e o painel espera."

**Correção, um ponto cada.** Diz que a comissão está em jogo na primeira frase? Mostra o interesse de vendas **e** o do financeiro sem acusar? Nomeia o que se perde com a própria recomendação? Pede uma decisão com data e diz o que acontece no silêncio? As pessoas citadas souberam antes? Quem chegou a 5 com 300 palavras fica com 4: Célia não vai ler.
:::

**Um degrau acima.** Quem é principal percebe que a discussão sobre o campo começou porque três metas foram escritas em salas separadas. Quem dirige pode ir mais longe e reconhecer a própria parte. Foi Célia quem pediu **uma** linha, para ter uma resposta rápida, e quem aprovou a meta de frete no ano anterior. O sistema não criou o conflito. Ele tirou o conflito do estoque, onde ninguém via, e o pôs no contracheque de doze pessoas.

## A folha dos números, para preencher na segunda-feira
A definição de um número cabe em sete linhas. Este é o modelo, preenchido para o "faturado" da Casa Jatobá:

| Campo | Resposta |
|---|---|
| Nome | Faturado no mês |
| Frase que ele afirma | "Emitimos cobrança neste valor, por mercadoria que saiu" |
| Documento e data | fatura, pela data de emissão |
| Fica de fora | cancelada no mesmo mês, frete, imposto |
| Não serve para | prever caixa; medir o trabalho de vendas |
| Quem responde | Inês; na falta dela, Tomé |
| Quem recebe por ele | metade da comissão de vendas, a partir de maio |

A última linha é a menos comum, e a mais útil. Ela avisa a quem lê que o número está sob pressão. Faça a folha para os quatro números que mais geram discussão. Se duas pessoas preencherem a segunda linha de jeitos diferentes, o trabalho já valeu.

## Exercícios
::: exercicio 1. Classifique
Diga se cada frase descreve chance, compromisso, entrega, cobrança ou dinheiro: (a) "a rede de hotéis assinou a proposta"; (b) "a compradora disse que o orçamento sai em junho"; (c) "o canhoto voltou assinado"; (d) "o boleto venceu ontem"; (e) "o extrato mostra 4 mil da cliente".
:::
::: solucao
(a) compromisso. (b) chance: há uma data, e nenhuma obrigação. (c) entrega, e com a melhor prova dela, porque alguém de fora assinou. (d) cobrança: o vencimento diz que a dívida existe e passou do prazo, e não que alguém pagou. (e) dinheiro. Falta saber **de qual fatura**: até alguém ligar os dois, a cliente ainda aparece devendo.
:::

::: exercicio 2. A entrada muda a conta
Uma creche pede 30 cadeiras de 400 reais e paga 30% na assinatura, em 3 de junho. Em 20 de junho saem 10 cadeiras, faturadas no dia, e a entrada é abatida por inteiro dessa primeira fatura. Em 30 de junho, quanto a creche deve? O que a empresa deve a ela? Use as palavras da tabela das quatro situações.
:::
::: solucao
O pedido vale 12 mil, e a entrada, 3,6 mil. De 3 a 20 de junho, a empresa recebeu e não entregou: um **passivo de contrato** de 3,6 mil. A primeira fatura vale 4 mil. Abatida a entrada, restam 400 a pagar: um **recebível** de 400, e o passivo zera. Faltam 20 cadeiras, 8 mil, sem saldo de nenhum dos lados.

A conta das diferenças confirma: pedido menos recebido é $12 - 3{,}6 = 8{,}4$ mil, ou seja, 8 mil a entregar, zero a faturar e 0,4 a receber. Se o contrato mandasse abater a entrada em partes iguais, 1,2 mil por lote de 10 cadeiras, a creche deveria 2,8 mil, e sobrariam 2,4 mil de passivo. A regra do abatimento precisa estar no pedido, e quem a escolhe é o contrato.
:::

::: exercicio 3. Ache o número que falta
Um painel mostra, para o mês: pedidos novos, 500 mil; faturado, 460 mil; a entregar no início, 220 mil; a entregar no fim, 190 mil. Não houve cancelamento, e tudo o que sai é faturado no dia. Os números fecham?
:::
::: solucao
O que estava por entregar mais os pedidos novos, menos o que saiu, deveria dar o que ficou por entregar: $220 + 500 - 460 = 260$. O painel mostra 190. Faltam 70 mil. Três explicações, da mais simples à mais séria: um pedido cancelado que o enunciado garante não existir e alguém esqueceu de contar; remessas que saíram sem fatura; pedidos reduzidos por alteração, sem registro da mudança. A primeira busca é por remessa sem fatura, que é o assunto de [aula:pontaponta].
:::

::: exercicio 4. Uma prova curta
Mostre que, se a mesma venda aparece no funil do CRM com chance $p$ e também no pedido, a soma "funil ponderado mais pedidos" conta $1 + p$ vezes o valor. Que valor de $p$ esconde melhor o erro?
:::
::: solucao
A venda de valor $v$ contribui com $pv$ no funil e com $v$ nos pedidos. A soma é $(1+p)v$, e o excesso é $pv$. O excesso é pequeno quando $p$ é pequeno: uma oportunidade esquecida na etapa inicial, com 10%, infla o total em um décimo do valor e passa despercebida. No slide da primeira passada, a soma usava o valor cheio, que equivale a $p = 1$. Por isso o erro saltou aos olhos, com 48 mil a mais. A ponderação disfarça a contagem dupla, sem a corrigir.
:::

::: exercicio 5. Desenhe a pergunta do trimestre
Escreva, em palavras, como calcular "quanto do faturado deste mês tinha entrega pedida para depois". Diga que campos são necessários, quem poderia não gostar da resposta e uma razão legítima para o número ser alto.
:::
::: solucao
Para cada fatura do mês, siga até a remessa e o pedido. Se a data de entrega **pedida originalmente** é posterior ao fim do mês, some o valor. Campos: data pedida original, data pedida atual, data da saída e a ligação entre os documentos. Se o sistema só guarda a data atual, a pergunta não tem resposta, e o primeiro passo é passar a guardar a original.

Pode não gostar quem recebe por faturado e quem anunciou o crescimento. Razões legítimas: a cliente pediu para antecipar por causa de uma reforma; a fábrica ofereceu antecipar para liberar espaço. O número alto pede uma conversa, e não uma acusação. Comparar com o mesmo mês do ano anterior ajuda.
:::

## Um caso de qualificação: a distribuidora que cresceu 18%
A Lumina, fictícia, distribui material elétrico e quer empréstimo para um galpão novo. O banco recebeu este quadro, em milhares, e você foi chamada para dar um parecer de duas páginas.

| | 1º trim. | 2º trim. | 3º trim. | 4º trim. |
|---|---|---|---|---|
| Faturado | 1.000 | 1.050 | 1.110 | 1.180 |
| Pedidos novos | 1.020 | 1.000 | 980 | 940 |
| A entregar, no fim | 600 | 550 | 420 | 180 |
| A receber, no fim | 500 | 560 | 680 | 870 |
| Funil ponderado do CRM | 700 | 820 | 1.000 | 1.300 |

A diretora comercial diz: "crescemos 18% no ano, e o funil quase dobrou". O diretor financeiro diz: "o recebimento atrasou por causa de duas clientes grandes". O gerente do CRM conta que, em julho, as chances padrão das etapas foram revistas "para refletir melhor a realidade". Antes de ler a solução, escreva o que você conclui, o que não pode concluir e os três documentos que pediria.

::: solucao
**O que os números mostram.** O faturado cresce 18% do primeiro ao quarto trimestre. Os pedidos novos caem 8%. A empresa fatura mais do que vende consumindo a reserva por entregar, que foi de 600 para 180.

**Uma conta que vale conferir.** Do primeiro para o segundo trimestre, $600 + 1.000 - 1.050 = 550$. Fecha. Do segundo para o terceiro, $550 + 980 - 1.110 = 420$. Fecha. Do terceiro para o quarto, $420 + 940 - 1.180 = 180$. Fecha também. Os números são coerentes entre si, e é isso que dá força à conclusão: se nada mudar, a reserva acaba no trimestre seguinte, e o faturado terá de cair para perto dos pedidos novos, uns 940.

**O recebimento.** O a receber sobe 370 no ano. Do primeiro ao quarto trimestre, entraram $1.050 + 1.110 + 1.180 - 370 = 2.970$ para 3.340 faturados. Duas clientes grandes podem explicar. Prazo maior em troca de receber antes também explicaria, e as duas coisas podem ser a mesma.

**O funil.** A maior parte da subida vem depois que as chances padrão mudaram. Sem recalcular o ano inteiro com uma régua só, o crescimento não diz nada.

**O que não se conclui.** Que houve manipulação. Antecipar entrega é permitido, a queda de pedidos pode ser do setor, e a régua nova pode ser melhor que a antiga. O caso da Under Armour ensina a perguntar, e não a condenar por semelhança.

**Três documentos.** Pedidos faturados no quarto trimestre, com data de entrega pedida original e data de saída. A lista do que está a receber por idade e por cliente, com o prazo combinado em cada venda. As oportunidades encerradas no ano, com a chance que tinham em 30 de junho e o desfecho.

**Correção, de 0 a 10.** Percebe que pedidos caem enquanto o faturado sobe (2). Confere a conta da reserva e diz o que ela prevê (2). Trata as duas explicações do recebimento como possíveis (1). Suspende o juízo sobre o funil pelo motivo certo (2). Não acusa (1). Pede documentos que decidem entre hipóteses, e não "mais informação" (2). Uma recomendação de emprestar com condição e outra de esperar um trimestre valem o mesmo, se a condição for verificável.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em empresas pequenas brasileiras, que parte da diferença entre o total do CRM e o do ERP tem nome depois de uma tarde de trabalho?

**Método.** Seis empresas que usem dois sistemas. Em cada uma, um mês encerrado. Duas pessoas separadas preenchem a tabela dos pedaços, sem conversar. Registre a diferença inicial, a parte explicada em cada linha, a sobra e a concordância entre as duas.

**Dado.** Valores em porcentagem do total, e nunca os originais. Nomes de clientes não saem da empresa.

**Ameaças à validade.** Quem aceita participar talvez já tenha os números em ordem. Seis casos não estimam uma média para o país; mostram que pedaços aparecem. Um mês com fechamento de ano distorce. Preço, imposto e devolução precisam de linhas próprias, combinadas antes.

**O que mudaria esta aula.** Se a sobra sem nome ficar acima de um terço em várias empresas, o conselho "dê nome à diferença antes de procurar erro" está invertido.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**Firme, por conta ou por norma.** A diferença entre pedido e recebido se divide em três pedaços sem sobra. Fatos com data permitem refazer o saldo de qualquer dia, e o saldo sozinho não. O balancete fechado não prova que nada falta. O CPC 47 separa recebível, ativo de contrato e passivo de contrato, e liga a receita à transferência do controle.

**Medido, com limite.** Regras de comissão por data mudam datas e preços, em uma empresa de software dos Estados Unidos. Ferramentas de vendas podem ser rejeitadas meses depois de um treinamento bem recebido, em duas empresas. O efeito do ERP sobre autonomia e vigilância muda com a organização. O ganho financeiro de um CRM não aparece em todos os estudos.

**Escolha desta aula.** As cinco partes do registro de negócio, a folha de sete linhas, as quatro perguntas da fronteira e a comissão meio a meio. São propostas para discutir, e nenhuma foi testada em experimento.

**Até onde lemos.** Das 25 obras desta aula, 13 foram lidas só no resumo: McCarthy; Payne e Frow; Fores; Larkin (2014); Oyer; Speier e Venkatesh; Sia e colegas; Volkoff e colegas; Markus; Kim e colegas; Hitt e colegas; Hendricks e colegas; Krasnikov e colegas. É pouco mais da metade da lista, e várias são estudos centrais. Delas afirmamos o que o resumo afirma. As outras 12 foram lidas em parte ou por inteiro, como a lista de obras informa.

## O debate de fundo: integrar tudo ou traduzir bem
O ERP nasceu de uma promessa: um registro só, usado por todas as áreas. O CRM lembra que uma parte importante do negócio não cabe nesse registro, porque ainda não aconteceu. As duas posições extremas têm defensores no mercado. Uma quer tudo no mesmo produto. A outra quer um sistema por área, ligados por mensagens.

McCarthy e Khononov dão a cada lado o seu melhor argumento. Se os fatos são os mesmos, por que guardá-los duas vezes? Se as palavras mudam de sentido entre áreas, por que fingir que o registro é um só? A saída desta aula fica no meio: **compartilhe o fato, traduza a palavra**. A entrega de 60 mesas é um fato só, com um dono. "Venda" é uma palavra de cada área, com definição escrita. É uma posição defensável, e não uma lei.

## Perguntas em aberto
::: aberto Como guardar um objeto que muda, para que outro programa o entenda?
Um grupo de pesquisa e empresas tenta padronizar dados de eventos ligados a vários objetos, como pedido, item e fatura. O núcleo é pequeno e teve acordo. Fora dele, continuam em discussão a mudança de um objeto ao longo do tempo, a mudança das ligações entre objetos e o modo de quem produz e quem consome lerem o dado do mesmo jeito [@fahland2024, p. 14-18]. **Como investigar:** dar o mesmo mês de documentos a duas equipes, pedir a exportação no formato proposto e comparar os saldos que cada uma calcula. **Ameaça:** equipes treinadas pelos mesmos autores tendem a concordar.
:::
::: aberto Saber que o número está sob pressão muda a leitura?
Propomos escrever, ao lado de cada número, quem recebe por ele. Não encontramos, nesta busca, estudo que teste isso. **Como investigar:** dois grupos de gestoras recebem o mesmo painel, e só um traz a linha "quem recebe por ele". Compare que perguntas fazem e que decisão tomam. **Ameaça:** em laboratório, ninguém tem a própria comissão em jogo.
:::
::: aberto O que se perde quando o modelo dá a chance no lugar da pessoa?
Yan e colegas compararam as notas, e não o que acontece depois [@yan2015]. Se quem vende deixa de opinar, pode também deixar de escrever o que ouviu, e o modelo depende disso. **Como investigar:** acompanhar o tamanho e a frequência das anotações antes e depois da troca, com equipes que mudam em datas sorteadas. **Ameaça:** texto mais longo não quer dizer texto melhor.
:::

## O que faria esta aula mudar de conselho
- Se um estudo com sorteio mostrasse que um painel de um número só leva a decisões melhores do que o de três, a folha de definições viraria custo sem retorno.
- Se a regra de receita passasse a seguir a emissão da fatura, metade da seção sobre o controle perderia o uso.
- Se os produtos passassem a guardar toda data original por padrão, a pergunta sobre pedidos antecipados deixaria de precisar de projeto.

## Quatro frases para levar
1. Pergunte o que cada documento **afirma** e quem perde se for falso.
2. Uma diferença com três nomes é um mês normal; uma sobra sem nome é um erro.
3. Antes de escolher a data de um número, descubra quem recebe por ela.
4. Compartilhe o fato e traduza a palavra.
