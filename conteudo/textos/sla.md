# ideia
## Um acordo de nível de serviço é uma promessa com condições
A primeira passada definiu o SLA por três peças: uma medida, uma meta e uma consequência. Um contrato de verdade tem mais peças, e as que faltam na definição são as que decidem quem recebe.

::: definicao Acordo de nível de serviço, nesta aula
Um conjunto de sete escolhas escritas. A **medida**: o que se conta e o que vale como falha. O **período**: em que janela se soma. A **meta**: o número que separa cumprido de descumprido. As **exclusões**: o que não entra na conta. A **prova**: quem mede, quem demonstra e até quando. A **consequência**: o que acontece depois. O **alcance**: se essa consequência é a única que existe ou se soma a outras.
:::

A definição é da aula. Ela serve para mostrar que "99,9%" preenche uma peça de sete. Dois contratos com o mesmo 99,9% podem prometer coisas tão diferentes quanto um seguro que cobre incêndio e outro que cobre incêndio às terças-feiras.

Os autores que definem o termo não concordam sobre o que é essencial, e a diferença muda o que você procura no papel.

| Quem define | O que é o SLA | O que fica de fora |
|---|---|---|
| Glossário da ITIL, edição de 2011 [@itil2011, p. 69] | Acordo entre um provedor de TI e um cliente: descreve o serviço, registra metas e divide responsabilidades | A consequência financeira não faz parte da definição |
| Mogul e Wilkes, do Google [@mogul2019, p. 1] | Um objetivo de nível de serviço mais as consequências, em geral dinheiro | Sem consequência, sobra um objetivo |
| Guia da Microsoft [@microsoft2026] | Um conjunto de compromissos condicionais: se o cliente cumpre certos requisitos, o provedor se compromete com um nível | Quem não cumpre o requisito não está coberto |

A ITIL olha o SLA como instrumento de relação: as partes combinam o que é um bom serviço. Mogul e Wilkes o olham como instrumento de cobrança. A Microsoft, que está do lado de quem promete, chama atenção para as condições. As três leituras cabem no mesmo documento, e a briga começa quando cada parte assinou pensando em uma delas.

As siglas próximas, como SLI e SLO, pertencem a [aula:slxkpi]. Aqui elas aparecem só quando a cláusula precisa delas.

Há ainda uma diferença de origem. Marco Comuzzi, Guus Jacobs e Paul Grefen entrevistaram seis especialistas de uma consultoria holandesa e validaram as conclusões com quatro executivos de TI. Eles separam o acordo **bilateral**, negociado, do acordo **unilateral**, que a nuvem pública põe em uma página e o cliente aceita ou não. No segundo, sobra ao cliente usar o texto para comparar ofertas, educar a própria equipe e vigiar o fornecedor [@comuzzi2013, p. 2-5]. É amostra pequena e antiga, e a distinção continua útil: antes de preparar uma negociação, descubra se existe alguém do outro lado com poder de mudar uma vírgula.

## O fornecedor sabe o que você não vê
Por que não confiar na boa vontade de quem vende? A resposta mais usada vem da **teoria da agência**, a parte da economia que estuda quem contrata alguém cujo esforço não consegue observar. Quem contrata se chama principal; quem é contratado, agente.

Mogul e Wilkes, dois engenheiros, usam exatamente essa teoria para explicar a nuvem. O provedor precisa dividir a mesma máquina entre muitos clientes para manter o preço baixo. O cliente quer previsibilidade. Os interesses se afastam, e o acordo existe para aproximá-los. Eles acrescentam uma observação incômoda: a maioria dos acordos comerciais fala de disponibilidade e deixa de lado justamente o efeito de dividir a máquina, que era o conflito inicial [@mogul2019, p. 1].

Bengt Holmström e Paul Milgrom mostraram por que isso é esperado. Quando um trabalho tem várias dimensões e só algumas podem ser medidas, o incentivo forte na parte medida desvia o esforço da parte que ninguém mede. O exemplo deles é o de professores pagos pela nota dos alunos em provas [@holmstrom1991, p. 25]. Troque a prova por disponibilidade. O fornecedor pago por ficar no ar vai ficar no ar. Resposta lenta, suporte confuso e relatório de falha mal escrito não aparecem na conta, e ficam para depois.

Isso não condena a medida. Avisa que o SLA dirige a atenção do fornecedor, e que escolher a medida é escolher o que vai ser esquecido.

## Uma consequência pode ter quatro funções, e cada uma pede um tamanho
Quando Ester, da loja Maré, pergunta se o crédito é "pequeno demais", ela supõe que ele sirva para pagar o prejuízo. Essa é uma função entre quatro.

1. **Compensar.** Devolver ao cliente o que ele perdeu. O tamanho certo é a perda do cliente.
2. **Incentivar.** Fazer valer a pena, para o fornecedor, evitar a falha. O tamanho certo depende do custo de evitar, e a parte sobre o acordo por dentro faz essa conta.
3. **Sinalizar.** Mostrar que o fornecedor aposta no próprio serviço. Mogul e Wilkes descrevem esse efeito: a promessa contratual diz ao mercado que o provedor acredita na meta a ponto de pôr dinheiro nela [@mogul2019, p. 2]. Para sinalizar, bastante dinheiro ajuda, e pouco dinheiro muito provável também informa.
4. **Abrir a porta.** Dar ao cliente um motivo combinado para sair, renegociar ou chamar a direção do fornecedor. O tamanho em dinheiro importa pouco. O que importa é a repetição: vários meses abaixo da meta em um ano, por exemplo.

A divisão em quatro é da aula. Ela resolve uma discussão comum. Um crédito de 10% é ruim para a primeira função e pode ser razoável para a terceira. Quem negocia sem dizer qual função procura gasta a tarde inteira pedindo a porcentagem errada.

```svg alt="Quatro caixas em duas linhas. Compensar pede o tamanho da perda. Incentivar pede o custo de evitar. Sinalizar pede dinheiro visível. Abrir a porta pede falha repetida" legenda="Cada caixa traz uma função e, embaixo, a régua que serve para ela. Antes de discutir a porcentagem, escolha a caixa."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="12" y="14" width="182" height="90" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="103" y="52" font-size="18" text-anchor="middle" fill="#f472b6" font-weight="700">Compensar</text><text x="103" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">tamanho: a perda</text><rect x="206" y="14" width="182" height="90" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="297" y="52" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">Incentivar</text><text x="297" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">o custo de evitar</text><rect x="12" y="116" width="182" height="90" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="103" y="154" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">Sinalizar</text><text x="103" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">dinheiro visível</text><rect x="206" y="116" width="182" height="90" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="297" y="154" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">Abrir a porta</text><text x="297" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">falha repetida</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">Uma porcentagem não serve às quatro.</text></svg>
```

## A devolução pode ter três naturezas jurídicas
A palavra "crédito" esconde uma pergunta que muda o resultado em um tribunal: o que é, juridicamente, esse dinheiro? No Brasil, há ao menos três respostas possíveis, e o texto do contrato pesa na escolha. O que segue foi lido no Código Civil atualizado pela Câmara dos Deputados em 28 de dezembro de 2026. É explicação de lei, e não orientação jurídica: quem diz qual regra vale para o seu contrato é uma pessoa da advocacia.

**Preço ajustado ao que foi entregue.** O serviço veio pior, então custa menos. Nessa leitura, o crédito não pune ninguém. É a lógica do instrumento de medição de resultado das contratações públicas brasileiras. A dissertação de Jéssica Szulzevski, na Universidade Federal de Santa Maria, reproduz a recomendação de dois autores da área: não chamar a redução de multa, sanção ou penalidade, porque os termos corretos são redução, adequação ou desconto [@szulzevski2021, p. 62].

**Cláusula penal.** É o valor combinado antes para o caso de descumprimento. O Código Civil brasileiro lhe dá regras próprias. Quem recebe não precisa alegar prejuízo (art. 416). O valor não pode passar o da obrigação principal (art. 412). O juiz deve reduzi-lo se a obrigação foi cumprida em parte ou se o valor for manifestamente excessivo (art. 413) [@cc2002].

**Indenização.** Sem valor combinado, quem sofreu o descumprimento cobra perdas e danos: o que perdeu e o que razoavelmente deixou de lucrar (art. 402). Precisa provar os dois [@cc2002].

O artigo que mais surpreende quem compra tecnologia é o parágrafo único do 416. Se o prejuízo for maior que a cláusula penal, o credor **não pode** pedir a diferença, a menos que isso tenha sido combinado. Tendo sido, a pena vale como mínimo, e ele prova o que passar dela. Se o crédito da Maré for tratado como cláusula penal e o contrato calar, os 25 mil podem ser o fim da conversa, e não o começo.

## Fazer valer na Inglaterra segue outra régua
A comparação ajuda porque muitos contratos de tecnologia escolhem lei estrangeira. Durante um século, a lei inglesa recusou cláusulas que servissem para ameaçar em vez de estimar o prejuízo. Em 2015, a Suprema Corte do Reino Unido refez o teste em *Cavendish contra Makdessi*. A pergunta passou a ser se a cláusula impõe, a quem descumpre, um peso fora de toda proporção com um interesse legítimo de quem contratou. O interesse pode ir além de ser indenizado, e punir por punir não conta como interesse [@makdessi2015, par. 32].

Os juízes acrescentaram uma presunção: em contrato negociado, entre partes bem assessoradas e de força parecida, elas mesmas são as melhores juízas do que é legítimo [@makdessi2015, par. 35]. A lei brasileira tem ideia próxima. Desde 2019, o artigo 421-A do Código Civil presume que contratos civis e empresariais são paritários e manda respeitar a divisão de riscos definida pelas partes, até que elementos concretos afastem a presunção [@cc2002].

As duas leis chegam perto e não são iguais. A brasileira obriga o juiz a reduzir o excesso. Uma página de jurisprudência do Tribunal de Justiça do Distrito Federal, lida na mesma data, reúne decisões desse tipo: em uma, 10% do valor total de um contrato foi considerado excessivo; em outra, o tribunal afirma que o juiz pode reduzir sem que ninguém peça e cita o Superior Tribunal de Justiça [@tjdft2026]. Os casos são de imóveis, eventos e dívidas, e não de tecnologia. O raciocínio é que interessa: uma multa enorme no papel pode encolher na sentença.

## O OLA carrega a promessa por dentro da casa
O glossário da ITIL põe três documentos em fila [@itil2011, p. 51, 69 e 84]:

- o **SLA** liga o provedor de TI ao cliente;
- o **OLA**, acordo de nível operacional, liga o provedor a outra parte da **mesma** organização, como a central de atendimento e o grupo que resolve o incidente;
- o **contrato de sustentação** liga o provedor a um **terceiro** e define as metas de que o SLA precisa.

A diferença entre os dois últimos é prática. Com um terceiro existe contrato, fatura, foro e possibilidade de processar. Entre duas áreas da mesma empresa não existe nada disso. Ninguém processa o time de redes. A força do OLA vem de outro lugar: de uma chefia comum, da reputação e do registro do que foi combinado.

Por isso um OLA copiado de um SLA costuma fracassar. A multa interna move dinheiro de um bolso para outro da mesma empresa, e a energia vai para provar que a culpa era do vizinho. Este é um juízo da aula. O tema de cobrar entre áreas, com o que a pesquisa encontrou, está em [aula:showback].

```svg alt="Fila de três elos. A pessoa que compra liga-se à loja pela promessa do site. A loja liga-se ao time de redes por um OLA e ao fornecedor de pagamento por um contrato" legenda="Leia de cima para baixo. Cada linha é uma promessa, e o rótulo diz o que a faz valer. A promessa de cima só se sustenta se as de baixo couberem dentro dela."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="110" y="12" width="180" height="46" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200.0" y="41" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Quem compra</text><path d="M200 124V68" stroke="#94a3b8" stroke-width="3"/><path d="M200 58l-7 12h14z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 124V68"/></circle><text x="214" y="97" font-size="15" text-anchor="start" fill="#f472b6">promessa do site</text><rect x="110" y="126" width="180" height="46" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="155" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Loja Maré</text><path d="M92 238L150 180M308 238L250 180" stroke="#94a3b8" stroke-width="3"/><path d="M155 174l-14 5l9 9zM245 174l14 5l-9 9z" fill="#94a3b8"/><text x="104" y="206" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">OLA</text><text x="296" y="206" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">contrato</text><rect x="12" y="240" width="176" height="46" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100.0" y="269" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Time de redes</text><rect x="212" y="240" width="176" height="46" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="300.0" y="269" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Pagamento</text><text x="100" y="310" font-size="15" text-anchor="middle" fill="#a9b7c6">mesma empresa:</text><text x="100" y="330" font-size="15" text-anchor="middle" fill="#a9b7c6">chefia comum</text><text x="300" y="310" font-size="15" text-anchor="middle" fill="#a9b7c6">outra empresa:</text><text x="300" y="330" font-size="15" text-anchor="middle" fill="#a9b7c6">lei e fatura</text></svg>
```

## Pagar por resultado nasceu na manutenção de aviões
A ideia de pagar pelo resultado, em vez de pagar por peça e hora, ficou conhecida na aviação. José Guajardo e colegas descrevem o modelo: a companhia aérea paga ao fabricante do motor em proporção às horas voadas. Motor parado não rende. No contrato tradicional, o fabricante ganhava com cada conserto [@guajardo2012, p. 2].

O setor militar dos Estados Unidos tornou esse desenho obrigatório para novos sistemas a partir de 2003, segundo Kim, Cohen e Netessine [@kim2007, p. 2]. A nuvem herdou a linguagem e mudou uma coisa importante. Na aviação, o pagamento inteiro depende do resultado. Na nuvem, depende uma fatia da fatura, e só quando o cliente pede. O nome é parecido, e a força do incentivo é outra. A parte sobre o que dá errado mostra o que a pesquisa achou nos motores e quanto disso serve para software.

# imagine
## O que a encomenda ensina e o que ela esconde
**Onde acerta.** O frete devolvido segue a tabela de quem transporta, e o vestido vale o que vale para quem ia usá-lo. São duas réguas. A transportadora nem sabe o que há na caixa, e por isso não teria como cobrar pelo risco certo.

**Onde engana.** Uma encomenda se perde uma vez. Um serviço digital falha um pouco toda semana, e a pergunta deixa de ser "chegou ou não chegou". Passa a ser quanto falhou, quando, para quem e por quanto tempo seguido. A analogia não tem nada parecido com o período de medição, que é onde mora boa parte da surpresa.

**O que esconde.** A cliente pode declarar o valor do vestido no balcão e pagar um pouco mais. O contrato de adesão da nuvem quase nunca tem esse balcão. E a história não mostra a costureira, a mãe que pagou parcelado, a amiga que emprestou os sapatos. Na loja Maré também: quem perdeu a compra na sexta-feira não assinou o SLA, não vai receber crédito e talvez nem saiba que ele existe.

# preveja
## Quatro previsões que costumam falhar
**"99,9% é muito."** A porcentagem fala do que funcionou. A loja vive o resto. Trocar a porcentagem por minutos muda a conversa: 99,9% de um mês de 30 dias deixa 43,2 minutos; 99,5%, 216; 99%, 432. Escreva sempre os minutos ao lado.

**"Se ele promete 99,9%, é o que costuma entregar."** Mogul e Wilkes avisam que a meta contratual fica longe do comportamento esperado, porque foi feita para cobrir o desastre. Poucos clientes ficariam satisfeitos com um serviço que só cumprisse o contrato [@mogul2019, p. 2]. O contrário também acontece. Haryadi Gunawi e colegas reuniram 597 paradas não planejadas de 32 serviços populares, entre 2009 e 2015, a partir de notícias e relatórios públicos. Na média anual, 25 dos 32 serviços ficaram abaixo de 99,9% [@gunawi2016, p. 1 e 4]. Os autores chamam o número de mínimo, porque nem toda parada vira notícia. E pedem que ele não seja usado para comparar serviços: os mais conhecidos aparecem mais na imprensa [@gunawi2016, p. 3-4]. São dados de uma década atrás, e servem para uma conclusão modesta: uma promessa de três noves não é retrato do que se entregava.

**"Mesma disponibilidade, mesmo prejuízo."** Esta é a mais traiçoeira, e tem uma demonstração limpa na tese de Axel Kieninger, no Instituto de Tecnologia de Karlsruhe. Ele imagina um depósito em que caminhões chegam a cada cinco minutos. Quanto mais longa a parada, maior a fila, e o custo cresce mais depressa que o tempo. Com o mesmo 99% no mês, ou 432 minutos parados, a conta fica assim [@kieninger2015, p. 43-44]:

| Forma da parada | Quantas no mês | Custo de cada uma | Custo do mês |
|---|---|---|---|
| 4 minutos | 108 | 2,81 euros | 303 euros |
| 8 minutos | 54 | 8,82 euros | 476 euros |
| 16 minutos | 27 | 30,42 euros | 821 euros |

Refizemos a conta com a função que ele publica, e ela confere. O mesmo número de disponibilidade vale por um prejuízo ou por quase o triplo dele. Os valores são de um exemplo construído pelo autor, e a lição é de forma: um percentual do mês soma minutos, e o negócio sente **episódios**.

Ulrik Franke achou a mesma variedade em empresas de verdade. Estudou o custo de paradas de TI em 11 transportadoras, 9 empresas de alimentos e 19 órgãos públicos da Suécia. Algumas organizações só tinham um custo fixo por parada, qualquer que fosse a duração. Outras perdiam quase só trabalho, ou quase só receita. No setor público, a receita perdida costuma ser desprezível [@franke2020]. Lemos o resumo, que não traz os valores. Ele já alcança para uma pergunta útil: na sua casa, uma parada custa por **vez** ou por **minuto**?

**"Alguém vai avisar e o crédito vem."** O guia da Microsoft é direto: os provedores em geral não aplicam o crédito sozinhos, não vigiam o descumprimento por você nem abrem o pedido. O prazo comum vai de 30 a 60 dias depois do fim do mês da falha [@microsoft2026]. Quem prevê que o dinheiro chega deixa de guardar a prova.

::: experimento Meça a sua previsão
Antes de abrir o contrato do serviço mais importante da sua equipe, peça a três pessoas que escrevam, sem conversar: a meta, o que conta como parada, o crédito máximo e o prazo para pedir. Depois leiam juntas. A quantidade de respostas diferentes diz mais sobre o risco do que a meta. Se ninguém souber o prazo para pedir, o crédito de vocês hoje vale zero.
:::

# rodar
## O crédito sobe em degraus e a perda sobe em rampa
A Maré perdeu 432 mil e receberia 25 mil. Esse foi um ponto. Para enxergar o contrato inteiro, calcule os dois valores para várias durações.

```python rodar
MES = 43_200  # minutos em 30 dias
FATURA = 100_000
PERDA_MINUTO = 800


def credito(minutos):
    disponivel = 1 - minutos / MES
    if disponivel < 0.99:
        return 0.25 * FATURA
    if disponivel < 0.999:
        return 0.10 * FATURA
    return 0


print("parada   crédito     perda  cobertura")
for m in [40, 44, 120, 432, 433, 540, 1440]:
    c, p = credito(m), m * PERDA_MINUTO
    print(f"{m:4} min {c:8,.0f} {p:9,.0f} {c / p:8.1%}")
```

Compare a segunda e a terceira coluna. A perda cresce a cada minuto. O crédito fica parado, salta e para de novo. Entre 44 e 432 minutos, ele não se mexe: a loja perde de 35 mil a 346 mil e recebe os mesmos 10 mil.

A última coluna traz algo que contraria a intuição. A **melhor** cobertura, 28,4%, aparece na parada mais curta que ainda conta. Depois, quanto pior o mês, menor a fatia coberta, com um respiro no degrau seguinte. O contrato protege mais no caso em que a loja menos precisa.

```svg alt="Gráfico de duas linhas contra os minutos parados. A perda sobe em rampa e sai do quadro. O crédito fica rente ao chão, em dois degraus, aos 43 e aos 432 minutos" legenda="Na horizontal, minutos parados no mês. A linha rosa é a perda da loja; a verde, em degraus, é o crédito. Procure o trecho em que a verde fica plana: ali, demorar mais não custa nada ao fornecedor pelo contrato."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 24V226H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52 158H386" stroke="#243041" stroke-width="1.5"/><text x="44" y="163.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M52 90H386" stroke="#243041" stroke-width="1.5"/><text x="44" y="95.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><path d="M52 226L95 30" stroke="#f472b6" stroke-width="4"/><path d="M52 224H78V192H311V141H386" fill="none" stroke="#34d399" stroke-width="4"/><text x="110" y="44" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">perda: 800 por minuto</text><text x="200" y="178" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">crédito parado</text><text x="78" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">43</text><text x="311" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">432</text><text x="219" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos parados no mês</text><text x="56" y="16" font-size="15" text-anchor="middle" fill="#a9b7c6">mil</text></svg>
```

O degrau também diz o que acontece com o fornecedor. Passados os 43 minutos, a próxima mudança de preço só vem quase 389 minutos depois. Nesse intervalo, consertar em uma hora ou em seis dá no mesmo, pela letra do contrato. Quem trabalha para consertar mais rápido trabalha por outros motivos: reputação, orgulho, medo de perder a conta. Eles existem e pesam. O contrato, sozinho, ficou mudo.

## O mesmo tempo parado paga créditos diferentes
Agora mude a **forma** das paradas e deixe o total esperado igual. Dois fornecedores imaginários ficam 40 minutos fora do ar por mês, em média. O primeiro tropeça oito vezes, por cinco minutos. O segundo cai uma vez a cada dois meses, por oitenta minutos.

O programa usa um modelo clássico, com números inventados: as paradas chegam ao acaso, em ritmo constante, e a duração varia em torno da média. O resultado é calculado por fórmula, sem sorteio.

```python rodar
from math import exp, factorial


def passar(limite, paradas, duracao):
    """Chance de a soma das paradas passar do limite.
    Número de paradas: Poisson. Duração: exponencial."""
    x, total = limite / duracao, 0
    for n in range(1, 120):
        chegam_n = exp(-paradas) * paradas**n / factorial(n)
        soma_passa = sum(x**k / factorial(k) for k in range(n))
        total += chegam_n * exp(-x) * soma_passa
    return total


casos = {"muitas curtas": (8, 5), "poucas longas": (0.5, 80)}
for nome, (paradas, duracao) in casos.items():
    faixa1 = passar(43.2, paradas, duracao)
    faixa2 = passar(432, paradas, duracao)
    ano = passar(43.2 * 12, paradas * 12, duracao)
    credito = 10_000 * faixa1 + 15_000 * faixa2
    print(f"{nome} | parada média: {paradas * duracao:.0f} min")
    print(f"  mês abaixo de 99,9%: {faixa1:.1%}")
    print(f"  ano abaixo de 99,9%: {ano:.1%}")
    print(f"  crédito médio por mês: {credito:,.0f}")
    print(f"  perda média por mês: {paradas * duracao * 800:,.0f}")
```

Três leituras.

**A perda média é idêntica, e o crédito médio não.** Neste modelo, em que cada minuto custa 800, os dois fornecedores causam 32 mil de perda por mês. O das paradas curtas paga cerca de 3,9 mil de crédito, e o das longas, 2,7 mil. O contrato reage à forma, e a perda aqui só reage ao total.

**A janela escolhe quem é punido.** Medido por mês, o das paradas curtas descumpre com mais frequência: 38,9% dos meses contra 25,9%. Medido por ano, a ordem se inverte: 27,2% contra 39,0%. Nenhum dos dois mudou de comportamento. Mudou o tamanho da janela.

**A meta não é o esperado.** Os dois ficam parados, em média, 40 minutos, menos que os 43,2 permitidos. Mesmo assim, descumprem em mais de um quarto dos meses. Quem promete exatamente o que costuma entregar vai falhar muitas vezes, por puro acaso.

A explicação da inversão é a variação relativa. Muitas paradas pequenas se compensam ao longo do ano, e a soma fica perto da média. Poucas paradas grandes não se compensam: em alguns anos caem três, em outros, oito. Janela longa ajuda quem falha pouco e sempre. Janela curta perdoa quem falha raramente e muito, porque os meses vazios não guardam nada para o mês ruim.

::: limite O que este modelo deixa de fora
Paradas reais não chegam em ritmo constante: elas se juntam depois de uma mudança grande e em dia de pico. A perda por minuto também não é constante. O modelo serve para mostrar que forma e janela importam, e não para prever o seu mês.
:::

## Três regras de medida, três respostas para o mesmo mês
A cláusula que define "indisponível" parece técnica. Ela muda o resultado mais do que a meta. O programa abaixo cria um mês fictício, minuto a minuto. Houve uma hora de movimento forte em que, por 30 minutos, 60% dos pedidos falharam. E houve 11 sustos de 40 segundos com o serviço todo fora.

```sql rodar
create table minuto as
select m,
  case when m between 1000 and 1029 then 900 else 100 end as pedidos,
  case when m between 1000 and 1029 then 540      -- 60% falham
       when m % 4000 = 5 then 67                  -- 40 s fora do ar
       else 0 end as falhas
from range(43200) t(m);

select 'nenhum pedido passa por 1 minuto' as regra,
  round(100 * avg((falhas < pedidos)::int), 3) as disponivel
from minuto
union all
select 'mais de 5% de erro no minuto',
  round(100 * avg((falhas <= 0.05 * pedidos)::int), 3) from minuto
union all
select 'pedidos atendidos sobre o total',
  round(100 * (1 - sum(falhas) / sum(pedidos)), 3) from minuto;
```

Com meta de 99,9%, o primeiro contrato diz que o mês foi perfeito. O segundo diz que foi cumprido por pouco. O terceiro diz que foi descumprido. Ninguém mentiu, e ninguém errou a conta.

As três regras têm parentes reais. O SLA de máquinas virtuais do Google, na versão de 20 de dezembro de 2026, só conta períodos de um minuto ou mais sem conexão externa ou sem acesso ao disco; o que durar menos de um minuto não entra [@gcpsla2026]. A equipe do próprio Google que cuida de medidas cita um acordo da casa, o do pacote de escritório, que dava como parado o período com mais de 5% de usuários com erro, e critica o corte: 5,1% de erro pesa igual a 99%, e 5% pesa igual a quase nada [@hauer2020, p. 3]. A razão entre pedidos atendidos e pedidos totais evita o corte e traz outro vício: os clientes mais ativos, que fazem até mil vezes mais pedidos que os menos ativos, mandam no resultado [@hauer2020, p. 1 e 3].

O estudo desses vieses, e a medida que os autores propõem, está em [aula:metricapix]. Para o contrato, fica uma regra de trabalho: **peça para calcular a meta com o seu último mês ruim**. Se a regra do fornecedor diz que aquele mês foi ótimo, a meta pode ser de cinco noves e não protege você.

## Pedir o crédito é um processo com prazo
A segunda-feira da Maré terminou com Nádia salvando o dia por causa de um caderno. Um caderno é sorte. O roteiro abaixo junta o que os textos da AWS, do Google e da Microsoft exigem, lidos em 28 de dezembro de 2026 [@awssla2026; @gcpsla2026; @microsoft2026].

1. **Antes.** Descubra que medida o acordo usa e registre essa medida, do seu lado. Se ele fala em conexão externa, teste a conexão de fora. Guarde o relógio em um fuso só.
2. **Antes, ainda.** Verifique se a sua configuração tem direito à meta que você cita. O 99,99% do Google e da AWS vale para máquinas espalhadas em mais de uma zona. Para uma máquina sozinha, o Google promete 99,9%, ou 99,95% na família de memória otimizada; a AWS, 99,5%.
3. **Durante.** Anote começo, fim, erro exato e identificador do recurso. Salve os avisos do fornecedor, porque a página de situação muda.
4. **Depois.** Faça a conta com a fórmula **deles**. Tire o que as exclusões tiram. Se a meta foi quebrada, siga; se não foi, guarde o registro para a conversa de renovação.
5. **No prazo.** O Google pede aviso em 60 dias. A AWS exige que o pedido chegue até o fim do segundo ciclo de cobrança depois do incidente, com um assunto escrito em palavras definidas por ela. Quem perde o prazo perde o crédito.
6. **Uma vez por trimestre.** Some o que foi pedido, o que foi pago e o que ninguém pediu. O terceiro número costuma ser novidade para a diretoria.

Vale a pena o trabalho? Faça a conta. Se a fatura do serviço é de 800 por mês, 10% são 80, e uma hora de alguém custa mais que isso. Automatize ou desista com consciência. Existe um motivo para pedir mesmo assim: o pedido é o registro formal de que a meta falhou, e três deles contam uma história na mesa de renovação.

# linhas
## Um SLA real lido cláusula por cláusula
O contrato da Maré tinha duas linhas. Os reais têm páginas. Os dois abaixo cobrem máquinas virtuais, são públicos e foram lidos em 28 de dezembro de 2026. Eles mudam: a página do Google lista mais de dez versões anteriores. Confira a sua antes de usar qualquer número daqui [@awssla2026; @gcpsla2026].

| Peça | AWS, máquinas virtuais | Google Cloud, máquinas virtuais |
|---|---|---|
| Meta em várias zonas | 99,99% por mês e região | 99,99% na rede premium; 99,9% na padrão |
| Meta de uma máquina | 99,5% | 99,9%; 99,95% na família de memória otimizada |
| O que é falhar, em várias zonas | **Todas** as suas máquinas, em duas ou mais zonas, sem conexão externa ao mesmo tempo | **Todas** as máquinas em uso sem conexão externa ou sem disco, por um minuto seguido ou mais |
| Crédito, em várias zonas | 10% abaixo da meta; 30% abaixo de 99%; 100% abaixo de 95% | 10% abaixo da meta; 25% abaixo de 99%; 100% abaixo de 95% |
| Forma do pagamento | Desconto em faturas futuras | Desconto em faturas futuras |
| Quem prova | O cliente, com registros | O cliente, com registros |
| Outros remédios | O crédito é o único, salvo se o contrato principal disser outra coisa | O crédito é o único |

Quatro linhas merecem parada.

**"Todas ao mesmo tempo."** Você espalha dez máquinas em duas zonas. Uma zona cai inteira. Cinco máquinas somem, o seu site fica lento, e o acordo por região continua cumprido, porque cinco ainda respondem. A cláusula protege da catástrofe e deixa a degradação com você. Ela também conta algo sobre a obra: o fornecedor está dizendo que perder uma zona é normal e que o seu desenho precisa aguentar. O guia da Microsoft propõe ler o SLA assim, como pista de engenharia, e não como garantia [@microsoft2026].

**"Esforços comercialmente razoáveis."** O texto da AWS promete usar esforços desse tipo para alcançar a meta. Não promete a meta. O número serve para disparar o crédito, e a obrigação principal é de se esforçar. Se essa distinção muda algo no seu caso é pergunta para a advocacia, sob a lei que o contrato escolheu.

**"Remédio único e exclusivo."** Aqui o acordo fecha a porta da indenização. Faz o que o parágrafo único do artigo 416 já faria no Brasil com uma cláusula penal silenciosa, só que de propósito. Se esse fechamento resiste em um contrato de adesão sob lei brasileira é discussão jurídica em aberto para cada caso: o artigo 424 anula a renúncia antecipada a direito que resulta da natureza do negócio, e o 421-A manda respeitar a divisão de riscos entre empresas [@cc2002]. O teto de responsabilidade e a sua história recente nos tribunais estão em [aula:clausulas].

**Uma linha que funciona sozinha.** A AWS informa que não cobra a hora de uma máquina que ficou fora do ar por mais de seis minutos naquela hora, sem pedido do cliente. É a lógica do preço ajustado, aplicada por máquina e por hora. Mostra que o crédito automático é possível quando o fornecedor quer.

## Quanto deveria valer um minuto de falha
Suponha que você pudesse escolher qualquer multa. Qual seria a certa? A resposta clássica cabe em uma página e merece ser provada, porque quase toda negociação a contraria.

Chame de $x$ os minutos de parada esperados. Evitar parada custa dinheiro ao fornecedor: $c(x)$ é o custo de manter as paradas em $x$, e ele sobe cada vez mais depressa quando $x$ se aproxima de zero. O cliente perde $L$ por minuto. O contrato manda pagar $\pi$ por minuto.

::: teorema A multa por minuto que leva ao melhor resultado conjunto é a própria perda
Suponha $c$ derivável, decrescente e estritamente convexa, com $-c'$ assumindo os valores $L$ e $\pi$, e as duas partes indiferentes ao risco. Se $\pi = L$, o fornecedor escolhe o mesmo $x$ que minimiza o custo total das duas partes. Se $\pi < L$, escolhe mais parada do que isso; se $\pi > L$, menos.
:::

::: demonstracao
O custo total é $c(x) + Lx$. Como $c$ é estritamente convexa, o mínimo $x^*$ é único e satisfaz $-c'(x^*) = L$. O fornecedor, por sua vez, minimiza $c(x) + \pi x$ e escolhe $x_\pi$ com $-c'(x_\pi) = \pi$.

Com $\pi = L$, as duas condições são a mesma, e $x_\pi = x^*$. A função $-c'$ é estritamente decrescente, porque $c'$ é crescente. Logo, se $\pi < L$, então $-c'(x_\pi) < -c'(x^*)$ e $x_\pi > x^*$. O caso $\pi > L$ é igual, com o sinal trocado.
:::

O dinheiro da multa não aparece no custo total: o que um paga, o outro recebe. Ele age pela decisão que provoca.

Coloque números. Se $c(x) = K/x$, a escolha é $x_\pi = \sqrt{K/\pi}$. Na sexta-feira da Maré, o contrato pagou 25.000 por 540 minutos, ou 46 por minuto, contra uma perda de 800. A perda é cerca de 17 vezes maior. Neste modelo, um fornecedor movido só pelo contrato aceitaria $\sqrt{17} \approx 4{,}2$ vezes mais parada do que o melhor para os dois juntos. A forma $K/x$ é escolha da aula, e outra curva daria outro número. O sentido da conclusão não muda.

A ideia tem história. Charles Goetz e Robert Scott abriram a discussão moderna em 1977, e Aaron Edlin e Alan Schwartz contam o que veio depois. Os primeiros modelos chegavam ao multiplicador um: multa igual à perda. Os seguintes mostraram razões para menos e para mais. Menos que um pode ser eficiente quando clientes diferentes querem pagar por proteções diferentes, e pode ser abuso quando o cliente não percebeu o que aceitou. Mais que um pode ser necessário para que as partes invistam no que o contrato precisa, e pode ser manobra para afastar concorrentes. A conclusão deles é que o **tamanho** da multa, sozinho, não diz se ela é boa. É preciso perguntar para que ela serve [@edlin2003, p. 35-37].

## O que acontece quando a multa e a perda não coincidem
Kieninger levou o problema para a compra de TI e mostrou, com exemplos numéricos, dois efeitos menos óbvios.

O primeiro é escolher o fornecedor errado. No exemplo dele, uma parada longa custa 10 mil euros ao cliente. Com multa e prêmio de 10 mil, o cliente escolhe a proposta de menor custo total. Com 9 mil, os preços se movem um pouco e ele escolhe a outra, que é pior e parece melhor [@kieninger2015, p. 100-102].

O segundo é a mentira educada. Se a multa é menor que a perda, compensa ao fornecedor **prometer menos paradas do que espera** e embutir a multa no preço. O exemplo da tese: ele espera 5 paradas longas, o cliente perde 10 mil em cada uma, e a multa é de mil. Se declara as 5, o cliente enxerga um custo total de 100 mil. Se declara zero e sobe o preço em 5 mil, o cliente enxerga 55 mil. O serviço é idêntico [@kieninger2015, p. 104-106]. Uma meta agressiva acompanhada de crédito minúsculo pode ser exatamente isso: publicidade paga com multa barata.

Quando multa e perda coincidem, o truque deixa de render, porque esconder uma parada custa ao fornecedor o mesmo que revelá-la. O autor chama isso de regra de um para um e avisa sobre as condições: fornecedor indiferente ao risco, multa que não desequilibre o preço, e um método testado em um cenário construído, e não em contratos reais [@kieninger2015, p. 108 e 144].

## Por que quase ninguém assina a multa ideal
Se a conta é tão limpa, por que os contratos reais ficam tão longe dela? Há quatro motivos, e só o terceiro é má vontade.

**O fornecedor não conhece a sua perda.** Um minuto custa 800 à Maré e talvez 8 a um blog. Um contrato único para os dois erra para um deles. Declarar a perda em uma negociação também informa quanto você depende dele.

**O risco se soma no mesmo dia.** Kieninger lembra que um fornecedor grande dilui o risco entre muitos clientes diferentes [@kieninger2015, p. 144]. A diluição funciona se as falhas de cada cliente forem independentes. Em uma nuvem regional, elas não são. Em 19 e 20 de outubro de 2025, um defeito no sistema de nomes de um banco de dados da AWS, na região da Virgínia, afetou outros serviços da casa e os clientes que dependiam deles por boa parte de um dia [@aws2025]. Se o crédito cobrisse a perda de todos, todos cobrariam juntos. Esta ligação entre os dois textos é da aula. Ela explica por que o teto existe mesmo quando o fornecedor é honesto.

**O fornecedor tem mais força.** Em contrato de adesão, quem escreve escolhe a peça que o favorece.

**Quem está protegido pode se descuidar.** Guajardo e colegas chamam isso de risco moral dos dois lados: o cliente que não paga pelo conserto pode usar pior o equipamento [@guajardo2012, p. 9]. Uma loja com crédito integral teria menos motivo para construir a fila de pedidos.

O resultado prático é uma troca. Em vez de pedir 100% da perda, que ninguém dá, procure o que muda o comportamento e custa menos ao outro lado: direito de sair sem multa depois de repetição, relatório de causa em prazo curto, crédito automático, presença de alguém que decide na reunião do incidente. Nenhum deles aparece na porcentagem, e quase todos dão menos trabalho para conseguir.

## O orçamento de minutos divide a promessa entre as áreas
O exercício da primeira passada dividiu 43 minutos entre plataforma, rede e dados. Essa divisão tem uma justificativa que dispensa a hipótese de independência.

::: teorema A soma dos orçamentos é garantia suficiente
Seja um serviço que para sempre que parar qualquer uma de suas $n$ peças. Se a peça $i$ fica fora no máximo $b_i$ minutos no período, o serviço fica fora no máximo $b_1 + \dots + b_n$ minutos. Esse teto vale para qualquer relação entre as falhas.
:::

::: demonstracao
O conjunto de minutos em que o serviço está fora é a união dos conjuntos de minutos em que cada peça está fora. O tamanho de uma união é no máximo a soma dos tamanhos. Se nenhuma parada coincide, a igualdade acontece.
:::

A consequência é dura para quem tem fornecedor externo. O pagamento da Maré promete 99,9%. Isso são 43,2 minutos, **o orçamento inteiro** da promessa de 99,9% ao cliente. Sobra zero para plataforma, rede e dados. Ou a loja promete menos, ou arruma um jeito de o pagamento parar sem que a compra pare, que é o que a fila faz: tira uma peça do conjunto "qualquer uma que parar, para tudo".

O teorema também protege da conta de vaidade. Três OLAs de 99,9% assinados com orgulho somam até 130 minutos. O diretor vê três metas cumpridas, e o cliente vê duas horas paradas.

## Metas de prazo em fila não se compõem como parecem
Muito OLA fala de prazo, e não de minutos parados: a central encaminha o chamado, a rede investiga, o fornecedor conserta. Suponha que a central e a rede tenham, cada uma, a meta de resolver 90% dos casos em 2 horas. Dá para prometer ao cliente 90% em 4 horas?

Não. A garantia que sobra é menor. Um chamado passa das 4 horas só se ao menos uma das áreas passar das suas 2. Os casos em que a central falha são no máximo 10%; os da rede, no máximo 10%. Os dois juntos são no máximo 20%. O que se pode prometer com segurança é **80%** em 4 horas.

::: teorema Prazos em sequência
Se a etapa $i$ termina dentro de $t_i$ em ao menos uma fração $p_i$ dos casos, o caso inteiro termina dentro de $\sum t_i$ em ao menos $1 - \sum (1 - p_i)$ dos casos.
:::

::: demonstracao
Se o total passa de $\sum t_i$, alguma etapa passou do seu $t_i$. A fração de casos em que isso acontece é no máximo a soma das frações de cada etapa, $\sum (1-p_i)$.
:::

Com quatro áreas e 90% em cada uma, a promessa segura cai para 60%. O resultado real pode ser melhor, porque uma etapa rápida compensa uma lenta. Meça antes de prometer mais. A saída de desenho é outra: menos passagens de mão. Cada área a mais na fila cobra a sua fatia de incerteza, mesmo que todas cumpram o combinado.

## A cláusula de repetição é um teste estatístico disfarçado
Três meses ruins em doze dão direito de sair. A frase parece uma régua. Ela é um teste, e todo teste erra de dois jeitos: condena quem é bom e absolve quem é ruim. Mogul e Wilkes fazem essa comparação e pedem que se pense menos como advogado e mais como estatístico [@mogul2019, p. 1 e 4].

O programa calcula com que frequência a cláusula dispara para fornecedores de qualidade verdadeira diferente. As paradas duram 30 minutos em média e chegam ao acaso; a meta é 99,9% no mês.

```python rodar
from math import comb, exp, factorial


def mes_falho(paradas, duracao=30, limite=43.2):
    x, total = limite / duracao, 0
    for n in range(1, 60):
        chegam_n = exp(-paradas) * paradas**n / factorial(n)
        total += chegam_n * exp(-x) * sum(x**k / factorial(k) for k in range(n))
    return total


def pelo_menos(k, chance, meses=12):
    return sum(
        comb(meses, i) * chance**i * (1 - chance) ** (meses - i) for i in range(k, meses + 1)
    )


print("média/mês  mês falho  3 em 12  5 em 12")
for paradas in [0.2, 0.5, 1, 2, 3]:
    p = mes_falho(paradas)
    print(f"{paradas * 30:5.0f} min {p:10.1%} {pelo_menos(3, p):8.1%} {pelo_menos(5, p):8.1%}")
```

Olhe a terceira linha. Esse fornecedor fica parado 30 minutos por mês em média, melhor do que os 43,2 que prometeu. Mesmo assim, "três em doze" dispara em quase dois anos de cada três. Para ele, a cláusula não mede má qualidade. Mede azar. Um fornecedor que sabe fazer essa conta vai recusar a cláusula ou cobrar por ela, e tem razão.

"Cinco em doze" erra menos contra o bom e ainda pega o ruim, que fica parado 90 minutos por mês, quase sempre. O preço é esperar mais para agir. Não existe corte sem erro. Existe corte escolhido sabendo quanto se erra de cada lado, e o histórico do serviço ajuda a escolher.

Isso explica também por que a meta contratual fica tão abaixo do que o serviço costuma entregar. A distância é margem contra o acaso. Quando um fornecedor propõe uma meta igual à média dele, ou não fez a conta, ou já pôs a multa no preço.

## O relógio do acordo para na sexta, e o do cliente não
Uma meta de prazo tem uma peça que quase nunca é lida em voz alta: **em que horas o relógio anda**. "Em até 3 horas" pode querer dizer três horas de parede ou três horas de expediente. No meio da tarde de terça, as duas são iguais. A diferença mora no fim de semana.

A Maré promete no site: "devolução do dinheiro iniciada em até 3 horas". Por dentro, a área de Ester processa os pedidos em ciclos, nos dias úteis, às 8h, 10h, 12h, 14h, 16h e 18h. Cada ciclo leva meia hora. O caso e os números são inventados.

| Quando a pessoa pede | Quando o ciclo termina | Espera |
|---|---|---|
| Terça, 13h | Terça, 14h30 | 1 h 30 |
| Terça, logo depois das 8h | Terça, 10h30 | 2 h 30 |
| Sexta, logo depois das 18h | Segunda, 8h30 | 62 h 30 |

O acordo interno entre finanças e atendimento, o OLA, foi cumprido em 99% dos pedidos. O relógio dele para às 18h e volta às 8h. Nádia, no atendimento, tem 40 mensagens de quem pediu no sábado. **O relatório está verde, e a promessa está quebrada.** Os dois usam a palavra "3 horas" com relógios diferentes.

A prática da autora é testar uma promessa de tempo **no pior minuto da semana**, e não em um dia comum. Quem gosta da conta em outra cena encontra uma em [aula:atributos]. Aqui interessa o que se faz quando duas áreas assinaram papéis que não se encaixam.

### Quem abre mão de quê
Ester diz a verdade: a equipe tem três pessoas, e ninguém combinou trabalho no sábado. Se a promessa do site valer como está, são elas que pagam com o fim de semana. Nádia também: é ela quem lê "vocês roubaram meu dinheiro". E há a pessoa que escreveu a frase, em campanha, com uma meta de vendas. Ela não perguntou a ninguém, e ninguém lhe disse que havia uma pergunta.

| Caminho | Ganha | Perde |
|---|---|---|
| Ciclos todos os dias, dia e noite | A frase do site vira verdade | Plantão para poucos pedidos, e três pessoas pagam por uma campanha |
| Trocar a frase: "de segunda a sexta, das 8h às 18h, em até 3 horas; fora disso, até as 9h do próximo dia útil" | Promessa que se cumpre no pior minuto | Uma frase mais longa, e a concorrente parece mais rápida |
| Automatizar só os pedidos pequenos e sem dúvida, todos os dias; os outros seguem o ciclo | A maioria não espera o fim de semana | Seis semanas de trabalho, e um limite de valor para combinar com finanças |

Escolheram a segunda já, e a terceira com data. O ritmo e a promessa se discutem juntos, na mesma mesa: mudar um sem o outro foi o que criou o problema. E o acordo interno ganha uma segunda medida, em horas de parede, ao lado da primeira. Ester aceitou com uma condição: a medida nova não vale para avaliar a equipe dela, porque o que ela mostra é a escala, e não o esforço.

### Prometer um prazo ajuda? Depende de cumprir
Piyush Kumar, Manohar Kalwani e Maqbool Dada estudaram garantias de tempo de espera em experimentos de laboratório, com filas animadas na tela. Garantia cumprida aumentou a satisfação no fim da espera. Garantia quebrada deixou as pessoas **menos** satisfeitas do que as que esperaram sem garantia nenhuma [@kumar1997]. Lemos o resumo. São filas simuladas, de 1997, e não devolução de dinheiro. A direção, porém, serve de aviso: a frase curta do site podia estar piorando a espera de sábado, que sem ela seria só uma espera.

::: exercicio Qual relógio?
Uma assistência técnica promete "resposta em 8 horas". Ela atende de segunda a sexta, das 9h às 17h. Um pedido chega na quinta, às 16h, e recebe resposta na sexta, às 15h. Foi cumprido? Calcule nos dois relógios, reescreva a promessa e diga que medida cada lado deveria ver.
:::
::: solucao
No relógio de expediente: 1 hora na quinta e 6 na sexta, 7 ao todo, dentro das 8. No de parede: 23 horas. A frase deixa as duas leituras de pé, e quem lê escolhe a mais favorável a si. Uma versão: "respondemos no mesmo horário do dia útil seguinte, ou antes". Ela cobre o caso, porque 8 horas de expediente são um dia útil inteiro. A equipe vê as horas de expediente, para cuidar da própria fila. A direção vê também a espera de parede, para decidir se o horário de atendimento serve.

**Correção, de 0 a 5.** Faz as duas contas (2). Reescreve sem ambiguidade (1). Testa o fim de semana: pedido de sexta às 16h sai até segunda às 16h (1). Separa a medida da equipe da medida da escala (1).
:::

**Um degrau acima.** Quem é principal pede, em todo acordo, uma linha com o pior minuto da semana já calculado. Uma diretora pergunta quem podia prometer em nome de finanças. Se uma campanha pode criar uma obrigação sem falar com quem vai cumpri-la, haverá outra no mês que vem, e a próxima frase também estará curta e bonita.

## Um acordo de uma página, preenchido
Este modelo é da aula, para a Maré e o fornecedor de pagamento. Os números são inventados. Use como lista de perguntas, e leve à pessoa que cuida do jurídico.

| Peça | O que está escrito | Por que assim |
|---|---|---|
| Serviço | Autorizar pagamento com cartão, pela interface em uso | Suporte e relatório têm metas próprias |
| Falha | Minuto em que mais de 5% dos pedidos válidos terminam em erro ou levam mais de 10 segundos | Conta a lentidão, que também perde venda |
| Período | Mês, e também o pior dia do mês | O mês sozinho esconde o episódio |
| Meta | 99,9% no mês; nenhum dia com mais de 60 minutos | Duas metas, porque são duas dores |
| Exclusões | Manutenção avisada com 5 dias úteis, até 60 minutos por mês, fora das 8h às 23h | Exclusão sem limite vira franquia |
| Prova | As duas partes medem; se diferirem mais de 10 minutos, vale a medida de um terceiro escolhido antes | Ninguém é juiz do próprio jogo |
| Crédito | 10%, 25% e 50% da fatura, lançado sem pedido | O pedido deixa de ser armadilha |
| Repetição | Cinco meses de descumprimento em doze, ou dois dias seguidos fora, dão direito a sair sem multa, com ajuda na transição | É a consequência que mais pesa, e o número veio do teste acima |
| Deveres da loja | Avisar campanhas com 10 dias; não reenviar pedidos sem intervalo; manter um contato que responda | O serviço depende dos dois lados |
| Explicação | Causa provável em 2 dias úteis; relatório completo em 10 | Aprender vale mais que o desconto |
| Outros direitos | O crédito não substitui a indenização por dolo ou culpa grave | Limite a discutir com a advocacia |
| Revisão | Todo ano, com os episódios na mesa | A perda por minuto muda |

As metas de entrada também precisam caber no contrato público, para quem trabalha no governo. A Instrução Normativa 94, de 2022, manda o modelo de gestão de contratos de TI federais fixar níveis mínimos de serviço, a retenção ou glosa quando eles não são atingidos e, à parte, as sanções, proporcionais ao prejuízo [@in942022, art. 19]. A norma separa as duas coisas que a palavra "multa" costuma juntar.

# quebre
## Multiplicar metas é um chute, e dá para saber o tamanho dele
Ester trocou "a pior das três" por "o produto das três", e melhorou a estimativa. O produto, porém, supõe falhas independentes. O que dá para afirmar **sem** essa hipótese?

::: teorema Os limites da compra que depende de tudo
Se a peça $i$ fica fora uma fração $u_i$ do tempo e a compra precisa de todas, a disponibilidade $A$ da compra satisfaz

$$ 1 - \sum_i u_i \;\le\; A \;\le\; 1 - \max_i u_i $$
:::

::: demonstracao
A compra está fora na união dos períodos em que alguma peça está fora. Essa união tem no máximo o tamanho da soma, o que dá o limite de baixo. E contém o período em que a pior peça está fora, o que dá o limite de cima. O limite de baixo é atingido quando as paradas nunca coincidem; o de cima, quando todas cabem dentro da maior.
:::

Para a Maré, os números são 99,75% e 99,9%. Em minutos: entre 43 e 108 por mês. O produto deu quase 108, e fica colado no limite pessimista. Não é coincidência. Com frações pequenas, produto e soma quase empatam.

Agora repare em um ponto que costuma ser contado ao contrário. Diz-se que falhas correlacionadas tornam a conta otimista. Para peças **em sequência**, o efeito é o oposto. Com duas peças, a chance de as duas estarem no ar é $A_1 A_2$ mais a covariância entre elas. Se elas costumam cair juntas, a covariância é positiva, e a compra fica disponível **mais** tempo do que o produto diz: as paradas se sobrepõem em vez de se somar.

Onde a correlação machuca é na **redundância**. Dois fornecedores de pagamento com 99,9% cada um dariam, se fossem independentes, 0,1% de 0,1%, uma parada conjunta de segundos por mês. Se os dois usam a mesma região da mesma nuvem, a queda da região leva ambos, e a reserva não estava lá.

O guia da Microsoft desaconselha multiplicar SLAs e diz que o resultado costuma fazer o sistema parecer mais confiável do que é [@microsoft2026]. A conclusão se sustenta, e o motivo mais forte está na segunda metade do argumento deles: cada SLA tem definições, condições e exclusões próprias. O 99,9% do contrato não é a disponibilidade da peça. É o ponto em que se paga, medido de um jeito que ignora a parada parcial, o minuto quebrado e a manutenção. A álgebra acima vale para disponibilidades medidas. Alimentada com metas de contrato, ela calcula com precisão uma coisa que não existe. A distinção entre sequência e redundância é da aula.

## A frase no site também promete
Ester escreveu "a loja funciona 99,9% do tempo" como quem escreve um slogan. No Brasil, a frase pode valer como contrato. O Código de Defesa do Consumidor diz que informação ou publicidade suficientemente precisa obriga o fornecedor que a faz veicular e integra o contrato (art. 30). O consumidor pode exigir o cumprimento, aceitar algo equivalente ou desfazer o negócio, com devolução e perdas e danos (art. 35). E o fornecedor de serviço responde pelos danos causados por defeito na prestação, mesmo sem culpa, com as exceções que a própria lei lista (art. 14) [@cdc1990]. Se uma porcentagem de disponibilidade é "suficientemente precisa" em um caso concreto, quem decide é o Judiciário, e quem orienta é a advocacia.

O contraste vale a atenção. Entre a Maré e o fornecedor de pagamento, as duas são empresas, e a divisão de riscos escrita tende a ser respeitada. Entre a Maré e a pessoa que comprou o presente, há consumo, e a loja não pode repassar para ela a cláusula de remédio único que aceitou. A lei proíbe cláusula contratual que impossibilite, exonere ou atenue a obrigação de indenizar (art. 25) [@cdc1990]. A loja fica no meio: responde inteira para baixo e recebe um crédito pequeno de cima. Esse descasamento é o risco verdadeiro do SLA, e nenhuma das duas pontas o enxerga sozinha.

## O contrato por percentil ensina a abandonar quem já esperou
Joseph Milner e Tava Olsen partiram de um caso estranho. Uma central de atendimento tinha clientes com contrato, que pagavam por prioridade, e clientes sem contrato. Ela dava prioridade aos primeiros só fora do horário de pico, justamente quando a prioridade valia menos.

Eles perguntaram se aquilo era desleixo ou cálculo. Mostraram, com um modelo de filas em situação de carga alta, que o comportamento é **racional** quando o contrato mede um percentil do tempo de espera, o tipo mais comum no setor. E propuseram outros contratos, em que o termo sobre a variação da espera protege melhor o cliente [@milner2008].

Um exemplo da aula mostra o mecanismo. O contrato exige que 80% das ligações sejam atendidas em 20 segundos. Uma pessoa já espera há 21. Para a meta, ela está perdida: atendê-la agora ou em dez minutos conta igual. A próxima, que acabou de ligar, ainda pode salvar o número. Quem obedece ao contrato atende a segunda. A meta foi cumprida **por causa** do abandono da primeira.

O remédio não é jogar fora o percentil. É acompanhar a meta de um limite para o resto: 80% em 20 segundos **e** ninguém acima de 3 minutos. A discussão geral sobre medidas que viram alvo está em [aula:goodhart].

::: limite O que lemos deste estudo
Lemos o resumo publicado, e não o artigo inteiro. O exemplo das ligações de 21 segundos é nosso, para explicar o mecanismo, e não um dado dos autores.
:::

## Quem mede a própria falha tem um conflito
Mogul e Wilkes, que trabalhavam em um provedor, escrevem sem rodeio: o cliente não deveria confiar no provedor para dizer se a meta foi cumprida, e deveria preferir medidas que possa conferir sozinho [@mogul2019, p. 3].

O que se sabe sobre a distância entre as duas visões? Sacheendra Talluri e colegas, da Universidade Livre de Amsterdã, reuniram relatos de falha de provedores e de usuários de nuvens, sites e jogos. As falhas grandes aparecem nas duas fontes. Olhando para **todas** as falhas, a sobreposição é pequena [@talluri2025, p. 5]. Isso não prova que alguém esconda. O provedor registra falhas que quase ninguém sentiu. Em um operador global de redes, 18 meses de medição acharam 700 mil incidentes, e só 2.855 chamados de clientes [@evang2024, p. 80]. Do outro lado, as pessoas reclamam de problemas que podem ser da própria rede. As duas listas respondem a perguntas diferentes, e o contrato precisa dizer qual delas vale. O artigo é uma versão preliminar, publicada em 2025.

Há pesquisa tentando resolver o conflito com técnica. João Pedro Curvelo, na Universidade Federal do Paraná, construiu um monitor que coleta uso de processador e de memória dentro de uma área protegida do processador, para que nem o dono da máquina altere os números. Funcionou, com custo de desempenho considerável [@curvelo2025, p. 49]. Fernando Castillo e colegas, de Berlim e Tartu, somam a isso provas criptográficas: alguém confere que a meta foi quebrada sem ver os dados por trás [@castillo2025, p. 1-2].

As duas propostas garantem que o número não foi adulterado **depois** de medido. Nenhuma garante que a medida escolhida represente o que o cliente sente. O problema da seção anterior continua de pé, agora com assinatura digital.

## Milhares de metas cumpridas e um serviço ruim
No começo dos anos 2000, a operadora de telefonia holandesa KPN passou mais de 40 sistemas críticos para a Atos. Henk Akkermans, Willem van Oppen, Finn Wynstra e Chris Voss contam o que veio depois. Existiam **milhares** de acordos de nível de serviço, todos técnicos e estreitos. Se um servidor cumpria o seu, não havia o que cobrar, mesmo com as reclamações subindo [@akkermans2019, p. 28 e 31].

E elas subiam. No fim de 2003, 15% dos pedidos simples, como mudar de endereço, viravam queixa. A central resolvia de primeira 82% das ligações, contra uma norma de 95%. A satisfação interna com o fornecedor era de 3,9 em 10. O contrato ainda garantia uma receita mínima à Atos, com multa para a KPN se comprasse menos. A operadora chegou a contratar serviços de que duvidava, para escapar da multa [@akkermans2019, p. 28-29].

```svg alt="Dois quadros. À esquerda, uma grade de servidores, todos com sinal de cumprido. À direita, a pessoa que mudou de endereço, com 15 por cento de reclamações" legenda="À esquerda, o que os acordos mediam. À direita, o que a cliente vivia. Os dois quadros falam do mesmo contrato: a soma de peças boas não é um serviço bom."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="10" y="12" width="184" height="216" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="206" y="12" width="184" height="216" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="102" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">O que se media</text><text x="298" y="38" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">O que se vivia</text><rect x="26" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="26" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="26" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><text x="102" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">servidores na meta</text><text x="102" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6"></text><circle cx="252" cy="82" r="14" fill="#e6edf3"/><path d="M228 140q0 -38 24 -38t24 38z" fill="#6aaeff"/><path d="M306 100l26 -22l26 22v38h-52z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="325" y="116" width="14" height="22" fill="#facc15"/><text x="298" y="170" font-size="15" text-anchor="middle" fill="#e6edf3">mudar de endereço:</text><text x="298" y="192" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">15% reclamam</text><text x="298" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">em 2003</text></svg>
```

A saída mudou a pergunta. Em vez de "o servidor cumpriu?", "a cliente foi atendida?". Os dois lados desenharam juntos poucos indicadores do serviço inteiro, e **os dois** passaram a ser medidos. A KPN também pagava quando não fazia a sua parte, porque a Atos dependia dela para trabalhar bem. As reclamações caíram de 15% para 5% em dois anos, e a resolução de primeira subiu para 95%. Dos 17,9 milhões de euros pagos à Atos, 3,2 milhões vieram de falhas da própria KPN [@akkermans2019, p. 30-32].

::: limite Quem conta a história
Dois dos quatro autores conduziram a mudança, e um deles era o diretor de compras da KPN. É uma pesquisa de intervenção, em que quem estuda também age, repetida depois em outros dois lugares. Não há grupo de comparação. A retirada da receita garantida e uma ameaça de trocar de fornecedor aconteceram junto com os indicadores novos [@akkermans2019, p. 29-30], e ninguém consegue separar os efeitos.
:::

Fica uma pergunta barata para fazer hoje: existe alguma meta do contrato que fale do que a pessoa atendida queria fazer? Se todas falam de servidor, o painel verde não prova nada.

## O TSB leu o descumprimento como um soluço
Em abril de 2018, o banco britânico TSB trocou de plataforma. Todas as agências e boa parte dos 5,2 milhões de clientes foram afetadas no começo, e a operação só voltou ao normal em dezembro [@fcarelease2022]. O caso aparece em outras aulas, como [aula:cobit] e [aula:bancocanais], por outros ângulos. Aqui interessa uma linha do processo do regulador: a dos acordos de nível de serviço.

O banco tinha dois contratos com uma empresa de tecnologia do próprio grupo. Um cobria a construção e a mudança; o outro, a operação, com metas de desempenho combinadas. Antes do dia da mudança, partes do serviço já estavam no ar, e algumas descumpriram as metas. O regulador registra que o banco não questionou o suficiente a prontidão da fornecedora e se consolou com a ideia de que a plataforma amadureceria até a data. Os descumprimentos foram tratados como quedas esperadas [@pra2022, p. 11-12].

Havia mais. A fornecedora dependia de outras 85 empresas, 11 delas para funções críticas ou importantes. O banco não tinha contrato com nenhuma das 85. Pediu conforto por escrito sobre a capacidade de cumprir as metas. Recebeu uma carta que, segundo o regulador, trazia em parte boas intenções e expectativas, e não fatos sobre o que já estava pronto [@pra2022, p. 67-70].

Os dois reguladores multaram o banco em 48,65 milhões de libras: 18,9 milhões de um, o que escreveu o aviso citado acima, e o restante do outro [@pra2022, p. 1; @fcarelease2022]. O banco pagou ainda 32,7 milhões em reparação a clientes até abril de 2019 [@fca2022, p. 19].

Três lições para quem assina.

1. **Descumprimento cedo é informação.** O crédito trata a falha como conta a pagar. Ela era também o melhor aviso disponível sobre o que viria. Alguém precisa ler a série de descumprimentos e ter poder para parar o projeto.
2. **"Vamos cumprir" não é "testamos e cumprimos".** Peça fatos com data: o que foi testado, com que carga, por quem, com que resultado.
3. **A responsabilidade não vai junto.** O regulador cobrou o banco, e não a fornecedora. No Brasil, a Resolução CMN 4.893 diz o mesmo para serviços relevantes de nuvem: quem contrata responde pela disponibilidade e pelo sigilo [@cmn4893, art. 14].

::: limite De onde vem esta história
A fonte é o aviso final dos reguladores, escrito para justificar multas e aceito em acordo pelo banco. Ele não traz os valores de crédito entre as empresas do grupo. Que o acordo existia e não segurou a mudança está documentado. Que um acordo mais duro teria evitado a crise, não está.
:::

## O que se sabe sobre pagar por resultado
A pergunta de fundo é se contratos por desempenho melhoram o desempenho. Um dos raros estudos com dados reais é o de Guajardo e colegas, com motores da Rolls-Royce entre 2002 e 2007. A amostra principal tem 305 motores que sofreram ao menos uma retirada não planejada, tirados de 763. Cerca de 79% estavam em contrato por desempenho [@guajardo2012, p. 10-11].

A comparação crua mostra pouco: o tempo médio entre retiradas não planejadas é uns 10% maior nos contratos por desempenho [@guajardo2012, p. 14]. Só que as companhias escolheram o contrato, e quem escolhe pode ser diferente de quem não escolhe. Corrigido esse efeito, a melhora estimada fica entre 25% e 40% [@guajardo2012, p. 27]. Os resultados combinam com duas explicações: manutenção planejada mais frequente e mais cuidado em cada uma.

O que isso autoriza dizer sobre a sua nuvem? Menos do que parece. O estudo é de um fabricante, com um equipamento caro, regulado e vigiado. Não mede custo, porque os dados não foram cedidos. Não vê o texto dos contratos. E ali o pagamento **inteiro** dependia do uso, enquanto o crédito de nuvem é uma fatia. O estudo mostra que incentivo forte pode funcionar. Não mostra que 10% de desconto funcione. Não encontramos, nesta busca, um estudo que meça o efeito do tamanho do crédito de SLA sobre a confiabilidade de um provedor de nuvem.

## Bônus e multa não são o mesmo dinheiro com sinal trocado
Para a conta da seção anterior, um prêmio de 100 e uma multa de 100 empurram igual. As pessoas não reagem assim.

Torsten Steinbach, Carl Marcus Wallenburg e Florian Urmetzer perguntaram a gestores de empresas alemãs de logística sobre um contrato que conheciam bem. Quanto maior o bônus possível, maior o esforço declarado de melhorar por iniciativa própria. O tamanho da multa não mostrou efeito, e as multas eram em média o dobro dos bônus [@steinbach2017, p. 12-13]. A explicação dos autores: a multa leva o fornecedor até o padrão combinado, e nada o leva além. Rever as metas com frequência também apareceu ligado a mais iniciativa.

Leia com três cuidados. São 114 contratos, de 231 respostas a 2.203 convites. Os efeitos do bônus e da revisão de metas só passam em um critério frouxo, de 10%. E quem respondeu foi o fornecedor, falando de si [@steinbach2017, p. 8-15].

Dennis Fehrenbacher testou a moldura em um experimento com cenários, com profissionais e novatos. O mesmo acordo descrito como multa, e não como bônus, reduziu a disposição de compartilhar conhecimento e parte do compromisso, e aumentou o compromisso voltado ao cliente [@fehrenbacher2016]. A multa faz olhar para o cliente e fechar a boca. Para um serviço em que o seu time depende de o fornecedor contar cedo que algo vai mal, é uma troca ruim.

Resta saber se as empresas já sabem disso. David Fitoussi e Vijay Gurbaxani estudaram contratos reais de terceirização de TI e acharam o que Holmström e Milgrom previam. Onde há objetivos difíceis de medir, o incentivo direto sobre o que dá para medir é mais fraco [@fitoussi2012]. Um contrato de incentivo morno, portanto, pode ser prudência, e não preguiça de quem negociou.

A parte da relação também foi estudada. Jahyun Goo, Rajiv Kishore, Raghav Rao e Kichan Nam ouviram executivos de TI da Coreia do Sul. SLAs bem estruturados andavam junto com mais confiança e compromisso, o que contraria a ideia de que contrato detalhado estraga a parceria. Houve uma exceção: as cláusulas que tentam prever mudanças pareciam **substituir** a relação e reduzir a confiança [@goo2009]. É pesquisa de opinião, em um país, com um lado da mesa. O estudo alemão achou o contrário para um tipo de mudança: ajustar metas com frequência andou com mais iniciativa. As duas coisas talvez não briguem. Escrever hoje todas as mudanças futuras é uma coisa; sentar a cada trimestre para mudar a meta é outra. Detalhe o que se mede e quem decide, e deixe a mudança para uma conversa com hora marcada. Essa leitura conjunta é da aula.

## No papel e na prática
O Brasil tem uma experiência grande e pouco contada com medir resultado em contrato. Desde 2017, contratos de serviços do governo federal podem usar um instrumento que liga o pagamento ao resultado. Szulzevski ouviu 10 gestores e 94 fiscais de contratos de instituições federais de ensino, no começo de 2021. Disseram usar o instrumento 52% dos fiscais. Outra pergunta media o conhecimento: 34% não o conheciam e 24% conheciam um pouco. A conclusão da dissertação troca os dois números e fala em 24% que o desconhecem; ficamos com a seção de resultados. Um gestor contou que ele existia no edital e não na prática [@szulzevski2021, p. 85-86, 103 e 112].

O motivo não era má vontade. A maioria dos fiscais cuidava de três ou mais contratos. Quase metade só foi treinada depois de assumir, e 91% não recebiam nada a mais pela função. Um SLA sem alguém com tempo, preparo e dado para medir é decoração. A amostra é de voluntários e de um só setor, e não estima o país. A pergunta que ela deixa serve em qualquer empresa: **quem, com nome, vai medir isto no mês que vem?**

## Quem fica fora da conta
O SLA protege quem assina. Vale perguntar por três ausentes.

**Quem usa.** A pessoa que não conseguiu pagar o remédio não recebe o crédito que a loja recebeu. Se a sua empresa recebe compensação e o cliente não recebe nem explicação, a parada virou receita.

**Quem trabalha no turno.** A multa contratual pode chegar à ponta como pressão sobre quem está de plantão, que raramente escolheu o desenho que falhou. Não encontramos, nesta busca, um estudo que meça essa passagem em TI. Trate como risco a vigiar: pergunte ao fornecedor como ele escala plantão e o que faz depois de um incidente.

**O fornecedor pequeno.** Uma multa que um gigante absorve quebra uma empresa de doze pessoas. Quem exige do pequeno o contrato que não consegue do grande está mirando em quem não pode recusar.

# agora
## Exercícios, do básico à qualificação
::: exercicio 1. Porcentagem em minutos
Um serviço promete 99,95% por mês. (a) Quantos minutos isso deixa em um mês de 30 dias? (b) E em um ano de 365 dias, se a meta fosse anual? (c) Uma parada única de 90 minutos descumpre a meta mensal? E a anual?
:::
::: solucao
(a) 0,05% de 43.200 são 21,6 minutos. (b) 0,05% de 525.600 são 262,8 minutos. (c) Descumpre a mensal, porque 90 passa de 21,6, e cumpre a anual, porque 90 é menor que 262,8. A mesma parada é falha ou sucesso conforme a janela. Se o fornecedor propõe trocar mês por ano "porque é mais simples", peça algo em troca.
:::

::: exercicio 2. O orçamento que não fecha
A Maré promete 99,9% por mês ao cliente. A compra depende do aplicativo, da rede e do pagamento. O fornecedor de pagamento garante 99,95%. (a) Quantos minutos sobram para aplicativo e rede, sem supor independência? (b) A direção quer dividir por igual. Quanto cabe a cada um? (c) A equipe de rede diz que só consegue prometer 15 minutos. Liste três saídas.
:::
::: solucao
(a) A promessa permite 43,2 minutos. O pagamento pode gastar 21,6. Sobram 21,6. (b) 10,8 minutos para cada área. (c) Primeira: reduzir a promessa. Com 15 da rede, 10,8 do aplicativo e 21,6 do pagamento são 47,4 minutos, ou 99,89%; prometa 99,8% e fique com folga. Segunda: tirar uma peça da sequência, com a fila que guarda o pedido. Terceira: pagar por rede redundante, conferindo se os dois caminhos não compartilham o mesmo ponto. O que não resolve é escrever 10,8 no OLA da rede e torcer.
:::

::: exercicio 3. A correlação ajuda ou atrapalha?
Duas peças têm 99% de disponibilidade cada uma. (a) Se a compra precisa das duas, qual a menor e a maior disponibilidade possível? (b) E se uma delas for suficiente, como em uma reserva? (c) Em cada caso, você prefere que elas falhem juntas ou separadas?
:::
::: solucao
(a) Entre $1 - 0{,}02 = 98\%$, se nunca falham juntas, e 99%, se falham sempre juntas. (b) A compra para só quando as duas param. Se nunca falham juntas, 100%. Se falham sempre juntas, 99%, e a reserva não serviu para nada. (c) Em sequência, juntas: os prejuízos se sobrepõem. Em reserva, separadas. A mesma correlação é boa em um desenho e péssima no outro. Por isso "as falhas são correlacionadas?" não tem resposta útil antes de "como as peças estão ligadas?".
:::

::: exercicio 4. A multa certa e o preço dela
Um fornecedor pode reduzir as paradas esperadas a $x$ minutos por mês gastando $c(x) = 72.000/x$. O cliente perde 80 por minuto. (a) Que $x$ é melhor para os dois juntos? (b) Que $x$ o fornecedor escolhe com multa de 5 por minuto? (c) Quanto o conjunto perde, por mês, com a multa baixa? (d) Se o cliente passa a exigir multa de 80, o que acontece com o preço?
:::
::: solucao
(a) $x^* = \sqrt{72.000/80} = 30$ minutos. (b) $x = \sqrt{72.000/5} = 120$ minutos. (c) Com 30 minutos, o custo total é $2.400 + 2.400 = 4.800$. Com 120, é $600 + 9.600 = 10.200$. O conjunto perde 5.400 por mês. (d) O fornecedor gasta 1.800 a mais em prevenção e paga em média 2.400 de multa, em vez de 600. Precisa cobrar 3.600 a mais por mês para ficar igual. O cliente perde 7.200 a menos em paradas e recebe 1.800 a mais de multa. Sai ganhando 5.400 depois de pagar o aumento. Se alguém oferecer multa alta **sem** mexer no preço, desconfie: ou a margem era grande, ou há exclusões que tornam a multa rara.
:::

## Caso de qualificação: a clínica e as duas verdades
A rede de clínicas Aurora, fictícia, usa um serviço externo de agendamento. A fatura é de 60.000 por mês. O contrato diz:

- meta de 99,9% por mês, com mês de 30 dias;
- indisponível é o período de **cinco minutos seguidos ou mais** em que **nenhum** pedido é atendido;
- fica fora da conta a manutenção avisada com 48 horas de antecedência;
- o crédito é de 10% abaixo de 99,9% e de 25% abaixo de 99,5%, a pedido, em 30 dias;
- o crédito é o único remédio para indisponibilidade.

O registro da clínica mostra, no mês:

| Dia | O que aconteceu | Duração |
|---|---|---|
| 4 | Serviço todo fora | 22 minutos |
| 11 | 40% dos acessos falhando | 90 minutos |
| 19 | Doze quedas totais de 3 minutos | 36 minutos |
| 27 | Manutenção, avisada 30 horas antes | 60 minutos |

O relatório do fornecedor traz 99,95%. A diretora médica diz que o mês foi de 99,5% e que "eles estão mentindo". Cada minuto de parada total custa 150 à rede, em remarcação e horário vago. Um agendamento reserva, em planilha compartilhada com treino, custaria 4.000 por mês.

::: exercicio 5. Escreva o parecer, em até duas páginas
(a) Refaça as duas contas e explique de onde vem a diferença. (b) Qual o valor a pedir, e com que argumento? (c) Compare com a perda. (d) O fornecedor está mentindo? (e) O que você renegocia, em ordem? (f) Você contrata a reserva?
:::

::: solucao Uma resposta defensável, com o que uma banca discutiria
**(a)** A diretora soma tudo: $22 + 90 + 36 + 60 = 208$ minutos, ou 99,52%. O fornecedor conta só os 22 do dia 4: 99,95%. Nenhum dos dois aplicou o contrato inteiro. O dia 11 não conta, porque 60% dos acessos funcionaram. O dia 19 não conta, porque nenhuma queda chegou a cinco minutos. O dia 27 **conta**, porque o aviso saiu com 30 horas, e não 48. Pelo texto, são $22 + 60 = 82$ minutos, ou 99,81%.

**(b)** 99,81% fica abaixo de 99,9% e acima de 99,5%: 10%, ou 6.000. O pedido cita a cláusula de manutenção e anexa o aviso com data e hora. Não peça pelos dias 11 e 19 como se o contrato os cobrisse. Mencione-os em carta separada, para a revisão.

**(c)** Em minutos equivalentes de parada total: $22 + 0{,}4 \times 90 + 36 + 60 = 154$. A 150 cada um, são 23.100. O crédito cobre 26%. O peso de 0,4 supõe que a perda acompanha a fração de acessos que falhou; se quem falhou desistiu de vez, a perda é maior.

**(d)** Não há sinal de mentira nos dias 11 e 19: o fornecedor aplicou a definição que os dois assinaram. O dia 27 é erro dele, ou aposta de que ninguém confere. A palavra "mentindo" custa caro e não ajuda a cobrar os 6.000.

**(e)** Primeiro a definição de falha, porque 126 dos 208 minutos escaparam por ela. Depois, manutenção com teto mensal e fora do horário de atendimento. Depois, crédito automático e direito de saída por repetição. A porcentagem vem por último.

**(f)** A reserva custa 48.000 por ano. Se todos os meses fossem assim, a perda seria de 277.200, e a reserva se pagaria evitando 17% dela. Se este mês se repete três vezes por ano, a perda é de 69.300, e ela precisaria evitar 69%. A resposta depende da frequência, que ninguém informou. Uma boa resposta pede doze meses de registro e propõe um teste de baixo custo enquanto isso. Há também um argumento que não cabe na conta: um agendamento perdido em uma clínica pode ser um tratamento atrasado.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Conta | Usa um dos dois números prontos | Chega a 82 minutos e 6.000 | Mostra que cláusula pesa em cada dia |
| Uso do texto | Discute quem tem razão | Cita a cláusula de cada incidente | Separa o que se cobra do que se renegocia |
| Incerteza | Afirma a perda como fato | Declara a hipótese do peso de 0,4 | Refaz a decisão com outra frequência |
| Pessoas | Acusa ou ignora | Fala com respeito com o fornecedor | Traz quem foi atendido mal para a decisão |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que parte das falhas percebidas por uma organização entra na conta do SLA do fornecedor?

**Método.** Escolha três serviços externos e uma organização que aceite participar. Por 90 dias, registre toda falha sentida: testes automáticos de fora e chamados de usuários. Para cada episódio, duas pessoas aplicam a definição do contrato, em separado, e classificam em "conta", "não conta" e "o texto não permite decidir". Compare as classificações e conte os minutos de cada grupo.

**Dado.** Registros próprios, contratos públicos de adesão e página de situação do fornecedor.

**Ameaças à validade.** Três serviços não representam o mercado. O teste automático pode medir a sua rede em vez do serviço: use dois pontos de medição. Quem classifica sabe o que se espera achar: peça que uma das duas pessoas não conheça a hipótese.

**O que mudaria a conclusão.** Se quase tudo o que as pessoas sentem entra na conta, a crítica desta aula à definição de falha vale menos do que ela sugere. A terceira categoria, a do texto que não decide, talvez seja o achado mais útil.

# lembrar
## O que está em debate
**Prometer resultado ou declarar risco?** Mogul e Wilkes acham que a área pode estar resolvendo o problema errado. Propõem que o contrato cubra só o que está inteiramente nas mãos do provedor, e que o resto vire uma **expectativa** dos dois lados: o que o cliente pode esperar do serviço e o que o provedor pode esperar do uso. A garantia só vale se o uso combinado foi respeitado [@mogul2019, p. 4-5]. O ganho é honestidade sobre o que depende de quem. O custo é mais cláusula e uma porta nova para o fornecedor dizer que a culpa foi do cliente. Os próprios autores apresentam a ideia como proposta para discussão, sem teste.

**Contrato forte ou relação forte?** O levantamento coreano sugere que as duas crescem juntas, menos nas cláusulas de mudança [@goo2009]. A teoria do incentivo sugere que a medida forte empurra para o canto o que não se mede [@holmstrom1991, p. 25]. As duas coisas podem ser verdade. A primeira fala da clareza do acordo; a segunda, da força do prêmio. Um acordo muito claro com prêmio moderado escapa das duas armadilhas. Esta conciliação é uma hipótese da aula.

**Quem deveria segurar o risco grande?** Se o fornecedor não aceita e o cliente não aguenta, sobra o seguro. Franke liga o formato do custo das paradas à cobertura do seguro cibernético [@franke2020]. Castillo e colegas apontam que a seguradora sofre com o mesmo problema da prova: relatórios feitos por quem tem interesse neles [@castillo2025, p. 2].

## Problemas em aberto e como atacar cada um
::: aberto Uma medida que o cliente entenda e o fornecedor consiga cumprir
**Quem trata como aberto.** Mogul e Wilkes, no próprio texto [@mogul2019, p. 3-6].

**Como investigar.** Mostrar a pessoas que contratam o mesmo mês descrito por três medidas e pedir que prevejam o prejuízo. A medida que levar às previsões mais próximas do real é a mais útil. Ameaça: previsão em laboratório não é decisão com o próprio dinheiro.
:::

::: aberto Prova que nenhum dos lados controla
**Quem trata como aberto.** Curvelo deixa para trabalhos futuros a garantia de que o dado é autêntico no momento da coleta [@curvelo2025, p. 49].

**Como investigar.** Instalar o monitor protegido ao lado do monitor comum em um contrato real e contar as disputas que cada um resolve. Ameaça: quem aceita participar já confia no parceiro.
:::

## Para a segunda-feira
1. Abra o acordo do serviço que mais dói quando para. Procure a definição de indisponível e aplique ao seu último incidente.
2. Escreva os minutos ao lado da porcentagem, no mês e no pior dia.
3. Some as metas de tudo o que a sua promessa precisa. Se a soma passa do que você prometeu, a promessa está errada hoje, e não no dia da falha.
4. Descubra o prazo para pedir o crédito e quem, com nome, pede.
5. Leve três perguntas à próxima reunião com o fornecedor: o que vocês contam como falha, o que descobriram na última e o que mudou depois dela.
6. Pergunte à área que atende o público o que **ela** chama de parada. Compare com o contrato.

**Quando não gastar tempo com isto.** Serviço de fatura pequena, com substituto a um dia de distância e sem dado sensível: aceite o contrato padrão e invista na troca. Serviço sem o qual a empresa para: o SLA é a parte menor da conversa, e a maior está no desenho e em [aula:saida].

O que mudaria a mensagem desta aula? Um estudo que mostrasse provedores com crédito maior falhando menos, controlado o tamanho e o preço. Se ele existir, a porcentagem merece mais atenção do que demos aqui.
