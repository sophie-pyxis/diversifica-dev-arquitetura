# ideia
## A palavra "rastrear" esconde quatro perguntas
Quando Helena diz "quero rastrear os 25%", cada pessoa da sala escuta uma coisa. Nádia pensa em tabelas de origem. Breno pensa na regra. Cícero pensa no contrato que mudou. Os três têm razão, e por isso a conversa começa torta.

| pergunta | quem costuma fazer | o que precisa estar guardado |
|---|---|---|
| **De onde veio?** | quem procura um erro | o caminho das tabelas até a origem |
| **Como estava no dia?** | quem audita ou julga uma decisão | as linhas conhecidas até a data de corte, e a regra daquele dia |
| **Quem pesou?** | quem vai agir | quanto cada contrato move o número |
| **Por que mudou?** | quem apresenta o próximo relatório | a diferença entre duas publicações, repartida por causa |

A primeira pergunta tem aula própria, [aula:catalogo]. Esta trata das outras três, que ficam em volta de **um** número publicado.

::: definicao Indicador rastreável
Um número publicado junto com quatro coisas: o dia a que se refere, o dia em que se sabia, a versão da regra e as linhas que entraram. Com as quatro, outra pessoa chega ao mesmo número sem perguntar nada a quem o fez.
:::

```svg alt="O número 25% no centro, ligado a quatro caixas: de que dia, sabido quando, qual regra, quais linhas" legenda="Cubra uma das caixas com a mão e tente refazer os 25%. Não dá, seja qual for a que falta."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O que viaja junto com o número</text><circle cx="200" cy="136" r="46" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="200" y="145" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><path d="M68 76L200 136" stroke="#6aaeff" stroke-width="2"/><path d="M332 76L200 136" stroke="#f472b6" stroke-width="2"/><path d="M68 200L200 136" stroke="#c084fc" stroke-width="2"/><path d="M332 200L200 136" stroke="#34d399" stroke-width="2"/><circle cx="200" cy="136" r="46" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="200" y="145" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><rect x="8" y="48" width="120" height="56" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">de que dia</text><text x="68" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">30/06</text><rect x="272" y="48" width="120" height="56" rx="9" fill="#3d2033" stroke="#f472b6" stroke-width="2"/><text x="332" y="72" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">sabido quando</text><text x="332" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">30/06</text><rect x="8" y="172" width="120" height="56" rx="9" fill="#2e2142" stroke="#c084fc" stroke-width="2"/><text x="68" y="196" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">qual regra</text><text x="68" y="217" font-size="15" text-anchor="middle" fill="#e6edf3">v3</text><rect x="272" y="172" width="120" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332" y="196" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">quais linhas</text><text x="332" y="217" font-size="15" text-anchor="middle" fill="#e6edf3">C1 C2 C3</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">Tire um, e ninguém refaz a conta.</text></svg>
```

A definição é desta aula. Ela é mais exigente do que "ter linhagem" em um ponto e menos em outro. Não pede o desenho de todos os sistemas do banco. Pede que **este** número possa ser refeito por alguém que não gosta de você.

## As duas datas têm nome, e a ideia tem idade
A pesquisa em bancos de dados separa há décadas dois eixos. O **tempo de validade** diz quando o fato vale no mundo: C3 estava com 100 dias em 30 de junho. O **tempo de transação** diz quando o banco de dados soube: 5 de julho. Uma tabela que guarda os dois se chama bitemporal. Christian Jensen e Richard Snodgrass, em um panorama de 1999, notavam que quase toda aplicação lida com informação que muda no tempo, e que os produtos da época ajudavam pouco [@jensen1999].

No Brasil, Solange de Souza defendeu na Escola Politécnica da USP, em 1998, um modelo de objetos em que cada valor leva quatro marcas: início e fim da validade, início e fim da transação [@souza1998]. A linguagem SQL só ganhou tabelas temporais no padrão no fim de 2011 [@kulkarni2012].

Na nossa folha há uma versão reduzida, com duas marcas por linha. A aula [aula:ibscbs] mostra o registro completo em um caso de imposto, em que a regra muda antes de a gente saber. Aqui a pergunta é outra: o que isso compra para quem **publica** um número?

## Faltam dois relógios, e um deles é o de quem decidiu
As duas datas falam do contrato e do banco de dados. Nenhuma fala do comitê. Ele se reuniu em 8 de julho, com um relatório impresso no dia 7, feito com o corte do dia 5. São mais duas datas, e a diferença entre elas já causou muita confusão.

| relógio | em C3 | quem escreve |
|---|---|---|
| quando o fato valeu | 30 de junho | a área de Crédito |
| quando o banco soube | 5 de julho | o relógio do banco de dados |
| até quando o relatório olhou | 5 de julho, 20h | a ficha da publicação |
| quando alguém decidiu com ele | 8 de julho | a ata |

Suponha que uma correção entre no dia 6. O banco já sabia quando o comitê decidiu. O **comitê** não. Dizer "o banco sabia" é verdade e, para julgar a decisão, é injusto. Dizer "o comitê não sabia" é verdade e levanta a pergunta certa: por que o relatório do dia 7 não trouxe o que entrou no dia 6?

Por isso a ficha vai grampeada à ata. É ela que liga o terceiro relógio ao quarto. Sem essa ligação, dois anos depois, alguém terá de adivinhar qual versão estava na mesa.

## A economia tropeçou nisso antes dos bancos
Governos publicam o crescimento do trimestre, corrigem no mês seguinte, corrigem de novo no ano seguinte, e refazem tudo quando o método muda. Por muito tempo, pesquisadores usaram a última versão para julgar previsões e decisões antigas. É como avaliar Breno pelo que se soube em julho.

Dean Croushore e Tom Stark, no banco central da Filadélfia, resolveram montar o que existia em cada data: a **safra** dos dados, como eles chamam. Digitaram estatísticas de publicações antigas por anos, com ajuda de estagiários. O difícil não foi digitar. Foi descobrir o que se sabia em cada mês, porque muitas publicações não diziam quando a revisão tinha saído [@croushore2000, p. 5 e 6]. Uma medida que eles acompanharam, o investimento das empresas americanas na primeira metade dos anos 1990, crescia 5,7% ao ano na safra de 1995. Na de 1999, 2,7% [@croushore2000, p. 9].

Athanasios Orphanides fez o passo seguinte. Refez as recomendações de uma regra conhecida de juros com o que o banco central americano sabia **na hora**. Elas diferiam bastante das que se obtêm com o dado revisado, e a versão revisada contava uma história enganosa sobre as decisões do passado [@orphanides2001].

Guarde a frase para a próxima auditoria. **Usar o dado corrigido para julgar a decisão antiga não é rigor. É outro erro, com aparência de rigor.**

## "Mais de 90 dias" é uma regra, e a regra tem dono
O indicador do Alameda soma saldos com mais de 90 dias de atraso. O número 90 não caiu do céu. Na regra brasileira de gestão de riscos, uma exposição vira **ativo problemático** quando passa de noventa dias de atraso **ou** quando há indicativo de que não será paga por inteiro sem recorrer a garantias [@cmn4557, art. 24]. A regra contábil dos bancos usa a mesma marca, e manda usar prazo **menor** se houver evidência de que a capacidade de pagar já caiu [@cmn4966, art. 3º, § 1º].

Leia o "ou" com atenção. Ele muda a aula inteira. Um contrato com 40 dias de atraso, renegociado porque a pessoa não consegue pagar, pode ser problemático pela regra e ficar **fora** do indicador de Breno. Os dois números podem estar certos. Eles respondem a perguntas diferentes, e o nome precisa dizer qual.

E há a porta de saída. Voltar a ficar em dia não devolve o contrato à lista dos saudáveis na mesma hora. É preciso não ter parcela vencida e ter pago em dia por um período que demonstre melhora, com critério escrito de antemão [@cmn4966, art. 3º, §§ 4º e 5º]. Um sistema que só olha "dias de atraso hoje" não tem como cumprir isso. Precisa de **história**.

::: limite Leitura de arquiteta
As duas resoluções foram lidas no portal do Banco Central em 30 de dezembro de 2026, nos artigos citados. A tradução para dados é nossa. Quem decide se um contrato é problemático na sua instituição é a área responsável, com a norma do dia na mão.
:::

## O que Basileia pede, e o que é escolha nossa
O documento de 2013 não fala em duas datas. Pede que todo processo de agregação seja documentado e explicado, automático ou manual; que haja um inventário das regras de validação; e que erros sejam identificados, reportados e explicados [@bcbs2392013, pars. 39 e 53]. Pede também um inventário dos itens de dado de risco, com referência aos conceitos usados nos relatórios [@bcbs2392013, par. 67].

O guia europeu de 2024 vai mais fundo em um ponto: quer linhagem completa e atualizada, no nível de atributo, para os indicadores de risco do escopo. E dá os motivos, entre eles achar depressa a origem de um problema e permitir que alguém de fora valide [@ecb2024, p. 10 e 11]. Em janeiro de 2026, o Comitê registrou que essa continua sendo uma das partes mais difíceis, por causa de sistemas antigos e de uma linhagem que muda o tempo todo [@bcbsnl2026].

A data do conhecimento, a versão da regra e o selo que veremos adiante são **o nosso jeito** de cumprir o "explicado". Há outros. O teste é o mesmo para todos: peça a alguém de fora para refazer o número de junho.

## O indicador como produto, com promessa por escrito
Na conversa de dados, chama-se produto aquilo que alguém consome com confiança porque há um dono e um combinado. Um indicador de risco merece esse tratamento mais do que muita tabela. O combinado do Alameda cabe em sete linhas.

| item | o que está prometido |
|---|---|
| nome | parcela do saldo com mais de 90 dias de atraso |
| **não é** | ativo problemático da norma; esse tem outra regra e outro dono |
| dona | Ivone, diretora de risco |
| sai quando | 5º dia útil, até as 10h |
| vem com | data do fato, data de corte, versão da regra, lista de contratos |
| muda como | regra nova só com 30 dias de aviso e o passado recalculado ao lado |
| republica quando | a correção cruza uma faixa do limite, ou move 1 ponto ou mais |

A linha "não é" evita metade das brigas. O resto da ideia de produto de dados está em [aula:dataproduct]. Os princípios que pedem isso estão na aula anterior, [aula:bcbs].

# imagine
## O diário guarda o engano, e é isso que o torna útil
**Onde acerta.** A posição errada das 10h continua legível. Se o barco bateu às 11h, quem investiga precisa saber onde a tripulação **achava** que estava. A correção das 14h explica o mar. A anotação das 10h explica a decisão.

**Onde engana.** No barco, a mesma pessoa vê o erro e escreve a correção. No banco, quem descobre é Cícero, quem publica é Breno e quem leu foi o comitê. A correção pode ficar guardada em perfeita ordem, e ninguém que decidiu com o número antigo ficar sabendo.

**O que esconde.** O diário tem uma página por dia, e o indicador tem duzentos mil contratos. Reler o diário inteiro é possível. Reler a carteira, não. Por isso não chega ter as linhas: é preciso que alguém tenha combinado **quais perguntas** o registro responde depressa.

Há ainda uma diferença de coragem. Ninguém arranca a página do diário porque seria visto. Trocar um valor em uma tabela não deixa buraco. O papel protegia por ser difícil de apagar. No sistema, essa proteção tem de ser construída.

# preveja
## Prevemos que julgaremos a decisão, e julgamos o resultado
Em junho, o comitê viu 25% e manteve a política de crédito. Em julho, com 50%, alguém pergunta: "como não perceberam?". Quem pergunta acha que está avaliando a decisão.

Jonathan Baron e John Hershey testaram isso em 1988. Descreveram decisões tomadas com incerteza, como um tratamento médico, e mudaram só o final. Com o mesmo raciocínio e a mesma informação, as pessoas acharam o raciocínio melhor quando o resultado foi bom. E, perguntadas, muitas diziam que o resultado **não** deveria contar [@baron1988].

O experimento original era pequeno. Sriraj Aiyer e colegas o repetiram em 2023, com registro prévio e 692 pessoas, e o efeito voltou, maior. Voltou inclusive entre quem afirmava que o resultado não deve pesar [@aiyer2023].

Isso dá um valor inesperado à data de corte. Ela não serve só à auditoria. **Ela protege pessoas.** Sem a linha "sabido em 30 de junho", a única defesa de Breno é dizer que não sabia, e essa frase soa mal até quando é verdade.

## Prevemos que as correções se cancelam
Três correções por mês, umas para cima, outras para baixo. No fim, dá na mesma. É uma suposição, e pode ser testada com o que a tabela bitemporal já guarda.

Conte as últimas correções que mexeram no indicador e anote só o sinal. Se cada uma tivesse a mesma chance de subir ou descer, oito correções seguidas para cima aconteceriam uma vez em $2^8 = 256$. Se foi o que você achou, não chame de azar. O processo de entrada erra para um lado: talvez o pagamento lançado no contrato errado seja descoberto só quando alguém reclama, e quem reclama é quem foi cobrado a mais.

**O sentido das correções é um indicador do indicador.** Quem grava por cima nunca vai conhecê-lo, porque jogou fora a primeira versão.

## Prevemos que o número sobe quando a carteira piora
Costuma subir. Mas ele é uma divisão, e o denominador também anda.

```svg alt="Três barras com a mesma parte vermelha de 50 e uma parte azul crescente. A parcela cai de 25% para 16,7% e 11,1%" legenda="Olhe o vermelho: ele não muda. A porcentagem melhora porque a barra fica mais comprida."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Crescer faz o número cair</text><rect x="20" y="50" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="50" width="93" height="36" fill="#6aaeff"/><text x="154.0" y="75" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">25%</text><rect x="20" y="112" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="112" width="155" height="36" fill="#6aaeff"/><text x="216.0" y="137" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">16,7%</text><rect x="20" y="174" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="174" width="248" height="36" fill="#6aaeff"/><text x="309.0" y="199" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">11,1%</text><text x="20" y="252" font-size="15" text-anchor="start" fill="#fb8b8b">vermelho: 50 em atraso, sempre os mesmos</text><text x="20" y="274" font-size="15" text-anchor="start" fill="#6aaeff">azul: empréstimos novos demais para atrasar</text></svg>
```

Se o banco empresta muito em um trimestre, a parcela em atraso **cai**. Empréstimo novo não teve tempo de atrasar noventa dias. A carteira velha pode estar igual, ou pior, enquanto a linha do gráfico desce e a diretoria comemora.

::: teorema Quanto um contrato move a taxa
Seja $r = B/T$ a taxa, com $B$ o saldo em atraso e $T$ o saldo total. Acrescentar um contrato de saldo $s$ muda a taxa em $\dfrac{s\,(b - r)}{T + s}$, em que $b$ vale 1 se ele passa do limite e 0 se não passa.
:::

::: demonstracao
A taxa nova é $\frac{B + s b}{T + s}$. Subtraindo $\frac{B}{T} = r$, o numerador fica $B + sb - r(T + s) = B + sb - B - rs = s(b - r)$, porque $rT = B$.
:::

Leia o resultado em voz alta. Um contrato bom sempre puxa a taxa para baixo, na proporção do tamanho dele. Um contrato grande e novo pode esconder dez pequenos em atraso. Por isso o indicador de Breno sai acompanhado de um segundo: a taxa **só dos contratos com mais de um ano**. Os dois juntos dizem mais do que qualquer um.

## Prevemos que a quantidade de dias é um fato
Dias de atraso parece uma medida de relógio. No fundo, depende de escolhas: a que parcela se aplica um pagamento parcial? Um feriado conta? Quando a renegociação zera a contagem? Duas equipes honestas chegam a dias diferentes para o mesmo cliente.

E depende de quem está olhando. Nos Estados Unidos, certos bancos estaduais são examinados em rodízio, ora pelo supervisor do estado, ora pelo federal, com calendário fixado antes. Sumit Agarwal e colegas usaram o rodízio como experimento. Sob o supervisor federal, que era mais severo, os **mesmos** bancos declaravam mais empréstimos em atraso [@agarwal2012]. A carteira não mudava com o crachá do visitante. O que mudava era o cuidado, ou a franqueza, de quem preenchia.

Quando você rastreia um indicador até a origem, chega a um campo preenchido por uma pessoa. Vale perguntar o que acontece com ela quando o número é ruim.

# rodar
## O número voltou, e a pessoa por trás dele é outra
A história da parte curta teve um terceiro ato. O pagamento lançado por engano em C3 pertencia a alguém. Em 12 de julho, Cícero descobriu a quem: C2. Com o pagamento no lugar certo, C2 nunca passou de 90 dias. Estava com 88.

O programa guarda as cinco linhas e responde à mesma pergunta de três datas.

```python rodar
linhas = [
    ("C1", "30/06", "30/06", 100, 0),
    ("C2", "30/06", "30/06", 50, 95),
    ("C3", "30/06", "30/06", 50, 10),
    ("C3", "30/06", "05/07", 50, 100),
    ("C2", "30/06", "12/07", 50, 88),
]


def ordem(dia):
    d, m = dia.split("/")
    return m, d


def indicador(fato, sabido, limite=90):
    vale = {}
    for contrato, f, s, saldo, atraso in linhas:
        if f == fato and ordem(s) <= ordem(sabido):
            vale[contrato] = (saldo, atraso)
    ruim = sum(s for s, a in vale.values() if a > limite)
    return ruim, sum(s for s, _ in vale.values())


for sabido in ["30/06", "05/07", "12/07"]:
    ruim, total = indicador("30/06", sabido)
    print(f"30/06 visto em {sabido}: {ruim}/{total} = {ruim / total:.0%}")
```

```svg alt="Grade de três contratos por três datas. Em 30 de junho só C2 passa de 90 dias, 25%. Em 5 de julho, C2 e C3, 50%. Em 12 de julho só C3, 25%" legenda="Leia primeiro a linha de baixo: 25, 50, 25. Depois compare a primeira e a última coluna. O número voltou; a pessoa por trás dele é outra."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O mesmo dia, visto em três datas</text><text x="112" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">30/06</text><rect x="62" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="112" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">até 90</text><rect x="62" y="116" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="112" y="141" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mais de 90</text><rect x="62" y="162" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="112" y="187" font-size="15" text-anchor="middle" fill="#a9b7c6">até 90</text><text x="112" y="244" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><text x="224" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">05/07</text><rect x="174" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="224" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">até 90</text><rect x="174" y="116" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="141" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mais de 90</text><rect x="174" y="162" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="187" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mais de 90</text><text x="224" y="244" font-size="26" text-anchor="middle" fill="#f472b6" font-weight="700">50%</text><text x="336" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">12/07</text><rect x="286" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="336" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">até 90</text><rect x="286" y="116" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="336" y="141" font-size="15" text-anchor="middle" fill="#a9b7c6">até 90</text><rect x="286" y="162" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="336" y="187" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mais de 90</text><text x="336" y="244" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><text x="18" y="95" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C1</text><text x="18" y="141" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C2</text><text x="18" y="187" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C3</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">Dois números iguais, dois clientes diferentes.</text></svg>
```

Vinte e cinco, cinquenta, vinte e cinco. Quem olha só o gráfico conclui que houve um susto e tudo voltou ao normal. Olhe as linhas. Em junho, o contrato ruim era C2. Em 12 de julho, é C3. **O mesmo 25% fala de outra pessoa.**

E houve doze dias em que C2 foi tratado como quem não paga, sem dever. Talvez tenha recebido uma ligação de cobrança. Talvez tenha tido um cartão recusado. O indicador nunca vai mostrar isso. A lista de contratos mostra.

Por essa razão a ficha do número leva a lista das linhas. Comparar duas publicações pelo valor é pouco. Compare os **conjuntos**.

## Por que só acrescentar funciona, e gravar por cima não
As duas frases seguintes parecem óbvias depois do exemplo. Vale prová-las, porque uma delas é o argumento que você vai usar contra a pressa.

::: teorema O que se publicou pode ser refeito para sempre
Se linhas só são acrescentadas, cada uma com a data $s$ em que se soube dela, e se a regra de cada publicação é guardada, então o número publicado com corte $k$ pode ser recalculado, igual, em qualquer data posterior.
:::

::: demonstracao
O cálculo com corte $k$ usa o conjunto $L_k = \{\text{linhas com } s \le k\}$ e a regra $g$. Depois de $k$, só entram linhas com $s > k$, e nenhuma sai. Logo $L_k$ é o mesmo em qualquer data posterior, e $g(L_k)$ também.
:::

::: teorema Gravar por cima apaga a pergunta, e não só a resposta
Se a tabela guarda apenas o valor atual, não existe procedimento que recupere o número publicado, por mais esperto que seja.
:::

::: demonstracao
Considere duas histórias. Na primeira, C3 tinha 10 dias e foi corrigido para 100. Na segunda, C3 teve 100 desde o começo. As publicações de junho são 25% e 50%. A tabela final é idêntica nas duas. Qualquer procedimento que leia só a tabela devolve a mesma resposta para ambas, e erra em ao menos uma.
:::

A primeira prova tem duas condições escondidas, e é nelas que os projetos falham. **"Nenhuma sai"** cai no dia em que alguém roda uma limpeza. **"A data em que se soube"** cai quando o sistema aceita que uma pessoa digite essa data. Ela precisa vir do relógio do banco de dados, e ninguém deve poder escrevê-la, nem com boa intenção.

## Guardar tudo custa quanto?
A objeção de Lauro, do Comercial, vem em toda reunião: "vamos pagar para guardar lixo". Faça a conta com ele.

Com 200 mil contratos e 1 em cada mil mudando por dia útil, são 200 linhas novas por dia. Em um ano de 252 dias úteis, 50.400 linhas a mais: **25%** sobre a tabela inicial. A foto completa diária guardaria $252 \times 200.000 = 50{,}4$ milhões, umas duzentas vezes mais.

O custo de verdade está em outro lugar: a consulta fica mais difícil, e gente nova erra. Quem esquece o filtro da data de corte soma as duas versões de C3 e publica 100 de saldo onde há 50. A defesa é uma visão pronta, "carteira como se sabia em…", que recebe a data e faz o filtro. A maior parte das pessoas nunca deveria encostar na tabela de baixo.

## Quanto junho ainda vai mudar?
Se as correções não se cancelam, dá para prever o tamanho delas. As seguradoras fazem isso há muito tempo, porque um acidente de junho continua gerando pedidos em agosto. Elas põem os dados em um triângulo: cada linha é um mês, cada coluna é quanto tempo passou desde a publicação. O método tradicional se chama *chain ladder* [@englandverrall2002]. Ele supõe uma coisa só: os meses novos vão amadurecer como os antigos amadureceram.

O programa usa seis meses inventados do indicador do Alameda, em porcentagem. Janeiro foi publicado com 21,0 e, três meses depois, valia 22,0.

```python rodar
publicado = {
    "jan": [21.0, 21.4, 21.9, 22.0],
    "fev": [22.0, 22.6, 23.0, 23.1],
    "mar": [23.1, 23.4, 24.1, 24.2],
    "abr": [23.8, 24.5, 24.9],
    "mai": [24.4, 24.8],
    "jun": [25.0],
}


def passo(atraso):
    linhas = [v for v in publicado.values() if len(v) > atraso + 1]
    antes = sum(v[atraso] for v in linhas)
    depois = sum(v[atraso + 1] for v in linhas)
    return depois / antes


fator = 1.0
for atraso in range(3):
    f = passo(atraso)
    fator *= f
    print(f"do mês {atraso} ao mês {atraso + 1}: x {f:.4f}")

print(f"junho publicado: 25,0; esperado depois de 3 meses: {25.0 * fator:.1f}".replace(".", ","))
sobe = [v[-1] > v[0] for v in publicado.values() if len(v) > 1]
print(f"revisões para cima: {sum(sobe)} de {len(sobe)}")
```

Os 25,0% de junho devem virar uns 26,2% depois de três meses, se nada de estranho acontecer. As cinco linhas com alguma revisão subiram, todas. O número recém-publicado é, de forma previsível, **otimista**.

Isso permite uma frase melhor do que "sujeito a revisão": "25,0% hoje; pelo histórico, algo perto de 26 em setembro". E permite uma pergunta melhor do que "quem errou?": por que o primeiro mês sempre vem baixo? A causa provável é prosaica, como pagamentos que entram antes de os atrasos serem conferidos.

::: limite O salto que o triângulo não vê
O método enxerga o amadurecimento **normal**. A correção de C3, que dobrou o número, não está em nenhuma linha do passado. Com seis meses de dado, a previsão é frágil, e um mês atípico muda os fatores. Mostre a faixa entre o menor e o maior caso já visto, e não só o ponto.
:::

## A partir de que tamanho vale publicar de novo?
Cada nova versão custa: alguém prepara, alguém confere, e um comitê inteiro relê. Chame esse custo de $F$. Não publicar também custa, porque alguém decide com o número velho. Suponha que esse dano cresça com o tamanho da correção, à razão de $h$ por ponto.

::: teorema O limiar de republicação
Com esses dois custos, vale publicar de novo quando a correção $|\Delta|$ passa de $F/h$.
:::

::: demonstracao
Republicar custa $F$. Não republicar custa $h\,|\Delta|$. O segundo é maior exatamente quando $|\Delta| > F/h$.
:::

Se uma versão nova custa 6 horas de trabalho somadas, e cada ponto de erro custa, na avaliação de Ivone, 5 horas de decisões a refazer, o limiar é 1,2 ponto. O Alameda arredondou para 1.

A conta é pequena de propósito. O valor dela está em obrigar as duas estimativas a aparecer. E ela mostra onde falha: perto do limite de 30%, o dano dá um **salto**, porque meio ponto muda a decisão inteira. Ali a reta não vale. É por isso que o combinado tem uma linha só para mudança de faixa, com qualquer tamanho.

Também dá para reduzir $F$ em vez de brigar por $h$. Se a ficha se preenche sozinha e a comparação de listas é automática, uma versão nova passa a custar uma hora, e o limiar cai para 0,2.

## Três causas, seis ordens
Em agosto, o indicador passou de 25,0% para 33,3%. Três coisas tinham mudado: C3 foi corrigido para 75 dias, C1 recebeu um empréstimo novo de 100 e a diretoria trocou a regra de 90 para 60 dias. Ivone quer uma frase: "quanto foi cada coisa?".

O programa aplica as três mudanças em todas as ordens possíveis.

```python rodar
from itertools import permutations


def taxa(contratos, limite):
    ruim = sum(s for s, a in contratos.values() if a > limite)
    return 100 * ruim / sum(s for s, _ in contratos.values())


def mundo(feitas):
    c = {"C1": (100, 0), "C2": (50, 95), "C3": (50, 10)}
    if "correção de C3" in feitas:
        c["C3"] = (50, 75)
    if "crescimento de C1" in feitas:
        c["C1"] = (200, 0)
    limite = 60 if "regra de 60 dias" in feitas else 90
    return taxa(c, limite)


causas = ["correção de C3", "crescimento de C1", "regra de 60 dias"]
parte = {c: [] for c in causas}
for ordem in permutations(causas):
    feitas = []
    for causa in ordem:
        antes = mundo(feitas)
        feitas.append(causa)
        parte[causa].append(mundo(feitas) - antes)

print(f"de {mundo([]):.1f}% para {mundo(causas):.1f}%")
for causa, v in parte.items():
    print(f"{causa:18} de {min(v):+.1f} a {max(v):+.1f}, média {sum(v) / len(v):+.1f}")
```

A correção de C3 vale zero ou vinte e cinco pontos, conforme a ordem. E é justo. Com a regra de 90 dias, sair de 10 para 75 não muda nada. Com a de 60, muda tudo. As duas causas só existem **juntas**.

O problema da ordem, com a solução da média, está em [aula:conflitonumero]. Para um indicador de risco, acrescento uma escolha que evita a maior parte das discussões: **separe a regra primeiro, sempre**. Recalcule o passado com a regra nova, mostre as duas séries lado a lado, e só então fale do que a carteira fez. No exemplo, junho com a regra de 60 continua em 25,0%. Os 8,3 pontos ficam para C3, que somou 25, e para o crescimento, que tirou 16,7.

Regra é decisão de gente de dentro. Carteira é o mundo. Quando os dois aparecem na mesma barra, alguém sempre lê a regra como melhora.

::: exemplo A frase que Breno levou
"Com a regra nova, junho seria os mesmos 25,0%. De lá para agosto, a correção de C3 somou 25,0 pontos, e o empréstimo novo de C1 diluiu 16,7. O que preocupa é C3. O que melhorou o número foi emprestar mais."
:::

## Um selo para o número publicado
Falta uma peça. Helena acredita em Nádia. A próxima auditora pode não acreditar. Como mostrar que a ficha de junho não foi arrumada em setembro?

```python rodar
import hashlib
import json


def selo(ficha):
    texto = json.dumps(ficha, sort_keys=True)
    return hashlib.sha256(texto.encode()).hexdigest()[:12]


regra = "saldo com mais de 90 dias / saldo total"
junho = {
    "numero": "25%",
    "fato": "2025-06-30",
    "sabido": "2025-06-30",
    "regra": regra,
    "linhas": [["C1", 100, 0], ["C2", 50, 95], ["C3", 50, 10]],
}
guardado = selo(junho)
print("selo de junho:", guardado)

junho["linhas"][2][2] = 100
print("confere depois da troca?", selo(junho) == guardado)
junho["linhas"][2][2] = 10
print("confere com a linha de volta?", selo(junho) == guardado)
```

A função de resumo transforma qualquer texto em uma sequência curta, e uma vírgula diferente muda a sequência inteira. Trocou 10 por 100, não confere. Voltou, confere. Ninguém precisa guardar uma cópia secreta da ficha: guarda-se o selo.

O detalhe que decide é **quem** o guarda. Se for o time de dados, em uma tabela do time de dados, quem alterar a ficha altera o selo junto. Mande-o na ata do comitê, que é assinada no dia e arquivada por outra área. O selo sai de graça, e a ata já existia.

::: limite O que o selo não prova
Ele prova que a ficha é a mesma. Não prova que estava certa. Um número errado, selado em junho, continua errado com muita segurança.
:::

# linhas
## A ficha de junho, preenchida
Cada linha da folha do caso traz quatro informações. A publicação precisa de mais algumas. Esta é a ficha que acompanha os 25%, do jeito que foi à ata.

| campo | valor | por que está aqui |
|---|---|---|
| indicador | parcela do saldo com mais de 90 dias de atraso | nome completo, sem sigla |
| valor | 25,0% (50 de 200) | com o numerador e o denominador |
| data do fato | 30 de junho | de que dia se fala |
| data de corte | 30 de junho, 20h | o que se sabia |
| regra | versão 3, em vigor desde fevereiro | com o texto anexado, e não um link que muda |
| linhas | 3 contratos, lista anexa | refazer sem perguntar |
| ajustes manuais | nenhum | "nenhum" escrito vale mais do que campo ausente |
| fora da conta | cartões da financeira, 4% do saldo | o que o número não vê |
| conferência | total bate com a contabilidade de 30 de junho | contra outra fonte |
| quem calculou, quem conferiu | Breno; Nádia | duas pessoas |
| selo | bece17c96565 | na ata do comitê |

O campo "ajustes manuais" merece um cuidado. Quando houver um, ele vira linha: valor, motivo, quem aprovou, até quando vale. O guia europeu pede exatamente trilha para mudanças e correções manuais enquanto elas existirem [@ecb2024, p. 12]. O ajuste não é vergonha. O ajuste **invisível** é.

## O que Helena faz com a ficha
Vale ver o trabalho do outro lado da mesa. Com a ficha na mão, Helena não começa pela conta.

Primeiro, ela confere o **selo** contra a ata. Se não bater, para ali. Depois, escolhe duas linhas da lista e segue as duas até a origem: uma que entrou no numerador e uma que ficou de fora. A segunda é a que mais ensina. Quem quer melhorar um número raramente mexe no que está dentro; deixa algo de fora.

Em seguida, procura o que a ficha **diz que não vê**. Os cartões da financeira são 4% do saldo. Ela pergunta quanto seria o atraso deles. Se ninguém souber, isso vai ao relatório dela, e não como falha de Breno: ele declarou a falta.

Só então refaz a conta, e leva dois minutos.

A ordem é a lição. Uma auditora experiente gasta o tempo no que **poderia** ter sido escolhido, e pouco no que é aritmética. Se a sua ficha responde às escolhas, a visita acaba cedo. Os oito degraus da prova, da mais fraca à mais forte, estão em [aula:tresLinhas].

## Seis palavras que descrevem qualquer origem
O consórcio que cuida dos padrões da web publicou, em 2013, um vocabulário para descrever de onde as coisas vêm. Ele cabe em três substantivos e alguns verbos: **entidades** são as coisas, **atividades** são o que aconteceu, **agentes** são os responsáveis. Uma entidade é gerada por uma atividade, que usou outras entidades e foi conduzida por um agente [@provdm2013, seção 2.1].

A correção de C3, escrita assim:

| frase | tipo de relação |
|---|---|
| a segunda linha de C3 **deriva** da primeira | revisão |
| ela foi **gerada** pela conferência de pagamentos de 5 de julho | geração |
| a conferência **usou** o extrato do core e a reclamação de um cliente | uso |
| a conferência foi **conduzida** por Cícero | associação |
| Cícero **agiu em nome** da área de Crédito | delegação |

A última linha parece detalhe e resolve uma briga. Cícero não corrigiu o contrato por conta própria. Quando alguém perguntar "quem mexeu nisto?", a resposta tem um nome **e** uma área que responde por ele.

Você não precisa adotar o padrão para usar a ideia. Precisa que cada linha corrigida responda às cinco perguntas. Lucas Veloso, em dissertação na UFMG, mostrou um caminho de baixo atrito para isso em sistemas de laboratório: a trilha é colhida perto do banco de dados, por um mecanismo separado do resto, para não atrapalhar quem usa a tela [@veloso2024, p. 65]. É uma boa regra para bancos também. **Trilha que depende de alguém lembrar de preencher tem buracos nos dias corridos**, que são os dias que a auditoria quer ver.

## Quem entrou na conta não é quem pesou nela
A lista de linhas diz quem participou. Para um filtro, isso resolve. Para uma soma ou uma taxa, fica faltando.

Yael Amsterdamer, Daniel Deutch e Val Tannen explicam por que agregações são um caso à parte. Se você quiser guardar de antemão o resultado para cada subconjunto de linhas que alguém possa retirar, os casos crescem de forma exponencial. A saída deles é anotar também **como o valor foi calculado**, e não só quais linhas sobraram [@amsterdamer2011, p. 1 e 2 do PDF].

Para a taxa de Breno, a versão de bolso é o teorema da parte "Preveja". Com $r = 25\%$ e $T = 200$, tirar C2 leva a taxa a zero, e tirar C1 a leva a 50%. **O contrato que mais segura o número para baixo é o que está em dia.** Na lista de linhas, os dois aparecem iguais.

Ester Livshits e colegas estudaram o jeito mais justo de repartir a responsabilidade entre linhas, com a mesma ideia de média sobre todas as ordens. Para consultas comuns, a conta exata pode ser intratável, e o quadro melhora muito quando se aceita uma aproximação com erro controlado [@livshits2021, p. 2]. Na prática de um banco, ninguém precisa disso para duzentos mil contratos. Os vinte maiores e "o resto" costumam dar conta de uma conversa honesta.

## O combinado de republicação, com número
A pergunta difícil do caso era quando republicar. Decidir na hora é o pior jeito, porque na hora todo mundo tem interesse. O Alameda escreveu isto em fevereiro, sem nenhum número ruim na mesa.

| o que aconteceu | o que se faz | em quanto tempo |
|---|---|---|
| a correção muda a **faixa** do limite | nova versão, com aviso individual a quem recebeu a primeira | mesmo dia |
| move 1 ponto ou mais, sem mudar de faixa | nova versão, ao lado da anterior | 2 dias úteis |
| move menos de 1 ponto | nota no relatório seguinte | até 30 dias |
| muda a lista de contratos sem mudar o número | aviso à área de Crédito, por causa dos clientes | mesmo dia |
| ninguém sabe quanto muda | aviso de que há correção em curso | mesmo dia |

A primeira linha segue a ideia de materialidade do documento de Basileia: importa o que mudaria o julgamento de quem decide [@bcbs2392013, par. 23]. As três correções de um mês comum caem na terceira linha, e o comitê não se cansa.

A **quarta** linha é a que quase ninguém escreve. Em 12 de julho o número voltou a 25%, e por qualquer critério de valor não haveria nada a dizer. Só que C2 estava sendo cobrado sem dever.

A quinta existe por causa do que vem a seguir.

## A regra também tem versão
Nádia guarda a regra como guarda os dados: só acrescenta. Cada versão leva o texto em português, a fórmula, quem aprovou, desde quando vale e **para quais datas do fato** ela se aplica.

A última informação evita uma confusão comum. Uma regra aprovada em agosto pode valer de agosto em diante, ou pode reescrever o passado. As duas escolhas são legítimas, e produzem gráficos muito diferentes. Se a diretoria disser "a partir de agora são 60 dias", pergunte: "o junho que vamos mostrar em dezembro é o de 90 ou o de 60?". Se ninguém souber, mostre os dois.

Dean Croushore e Tom Stark viram o efeito em escala nacional. Uma das maiores revisões da série americana não veio de dado novo. Veio da troca do **método** de cálculo, em 1996 [@croushore2000, p. 8 a 11].

## Sair do "grava por cima" sem parar o fechamento
O time de Nádia não começou do zero. Tinha uma tabela gravada por cima, dois relatórios por mês e ninguém sobrando. O caminho que funcionou teve cinco passos.

1. **Uma foto por mês, a partir de já.** Não resolve tudo, custa uma tarde e estanca a perda.
2. **Uma tabela de mudanças ao lado.** Toda alteração em contratos entra nela, com a hora do banco. A tabela antiga continua igual, e os relatórios nem percebem.
3. **Refazer o mês passado pelos dois caminhos.** Pela tabela antiga e pela de mudanças. Enquanto diferirem, ninguém troca nada. As diferenças costumam apontar alterações feitas por fora, por gente com boas razões.
4. **Trocar a fonte do indicador**, e só dele.
5. **Ensaiar um pedido de auditoria**, com cronômetro, antes de anunciar.

O passo 3 é o que dá vontade de pular. É nele que apareceu, no Alameda, uma rotina de fim de mês que arredondava dias de atraso para baixo. Ninguém a escondia. Ninguém lembrava dela.

O passado anterior à primeira foto não volta. Diga isso no primeiro dia, com a data, para que ninguém descubra em uma auditoria.

## O que não se guarda, mesmo podendo
Guardar tudo para sempre esbarra em gente. A linha de C2 diz que uma pessoa esteve em atraso, e ela não esteve. A lei de proteção de dados dá direito a corrigir, e pede que não se guarde além do necessário. O registro de risco pede que não se apague. As duas exigências cabem juntas com três cuidados.

- **O indicador não precisa do nome.** Guarde o código do contrato, e a ligação com a pessoa em outro lugar, com outro acesso.
- **A linha errada fica marcada como errada.** Quem consulta o histórico de C2 vê a correção junto, e não 95 dias soltos.
- **O prazo termina.** Quando acabar o período de guarda, apague as linhas e fique com a ficha, o selo e os totais. A partir desse dia, junho deixa de ser refazível, e isso deve estar escrito.

Prazo e base legal são decisão de quem responde por privacidade e pelo jurídico. O desenho está em [aula:lgpd].

## Um nome para a planilha, em quatro passos
A planilha de acordos não tinha dono. Pôr um nome em cima é tentador e costuma dar errado, porque a pessoa recebe a culpa sem receber nada mais.

1. **Descubra quem a abre.** O registro do servidor mostra: três pessoas de Cobrança e uma de Risco.
2. **Pergunte o que quebraria se ela sumisse.** Uma delas, Ondina, sabe responder em detalhe. É ela a dona de fato, e talvez ninguém tenha notado.
3. **Ofereça antes de pedir.** Meio dia por semana, um substituto treinado e o nome dela na ficha do indicador.
4. **Só então** combine versão guardada, quem altera e conferência com o core.

Se a chefia de Ondina não liberar o meio dia, a resposta honesta no mapa é "sem dono, risco aceito por Ivone até outubro". Um risco com nome e data é melhor do que uma dona de papel.

# quebre
## O octogésimo nono dia
Um limite em 90 dias cria um lugar estranho no calendário. No dia 89, um telefonema vale muito. Uma parcela mínima paga, um contrato novo que quita o velho, e a contagem volta a zero. O indicador fica quieto. O problema continua, com outro número de contrato.

Isso já foi medido fora do Alameda. Joe Peek e Eric Rosengren estudaram o Japão dos anos 1990 e acharam que empresas em **pior** situação tinham mais chance de receber crédito adicional. Bancos com dificuldades evitavam, assim, reconhecer a perda no próprio balanço. O comportamento era mais frequente em bancos perto do capital mínimo [@peek2005].

Laura Blattner, Luísa Farinha e Francisca Rebelo encontraram algo parecido em Portugal, depois de uma exigência europeia inesperada de capital. Os bancos afetados cortaram crédito e, ao mesmo tempo, o redirecionaram para empresas em dificuldade cujas perdas estavam **subdeclaradas**. As autorias criaram um método para detectar essa subdeclaração contrato a contrato. O custo não ficou nos bancos: elas calculam que a má distribuição respondeu por cerca de 22% da queda de produtividade do país em 2012 [@blattner2023].

Nenhum dos dois estudos fala de sistemas. Falam do que os sistemas de Nádia conseguem ver, se alguém pedir. Um histograma dos dias de atraso em que a coluna 85 a 90 é o dobro das vizinhas é um rastro. Um contrato que nasce no dia em que outro morre, com o mesmo cliente e o mesmo saldo, é outro.

::: limite Renegociar não é esconder
Muita renegociação é a melhor coisa a fazer, para o banco e para quem deve. A norma trata disso: a reestruturação por dificuldade é, ela mesma, indicativo de problema, com qualquer número de dias [@cmn4966, art. 3º, § 2º]. O erro não está em renegociar no dia 88. Está em o número fingir que nada aconteceu.
:::

## Cinco dias até o comitê
**Quinta, 3 de julho, 11h.** Cícero acha o pagamento trocado. Avisa Nádia: C3 deve passar de 10 para 100 dias. Falta uma conferência, que fica pronta no sábado.

**11h40.** Nádia calcula, só para si. O indicador vai de 25% a 50%. O limite aprovado pelo conselho é 30%. O comitê se reúne na terça, dia 8, e na pauta está a renovação da linha de crédito que Lauro, diretor comercial, negociou por quatro meses. Acima de 30%, a linha não pode ser renovada.

**14h.** Lauro aparece na mesa dela. Soube por Cícero, no almoço. É gentil. "Isso ainda não está confirmado, certo? Então vamos fazer direito. Fecha a conferência com calma e grava na quarta. Ninguém está pedindo para mentir."

É verdade que ninguém está. A frase dele tem até um pedaço de razão: uma correção não confirmada não deveria mudar o número oficial.

**14h20.** Breno, que responde pelo indicador, fica pálido. Quer mandar um e-mail a todo mundo, já, com 50% no assunto. Há dois meses, ele foi cobrado em público por um erro. Desta vez quer ser o primeiro a avisar.

**15h.** Nádia pede uma hora. Nenhum dos dois é o chefe dela. Os dois vão precisar dela depois.

O que ela tem é a data do conhecimento. O banco **soube da dúvida** no dia 3. Vai saber do valor no dia 5. São dois fatos, e cada um pode ser escrito no dia em que aconteceu. Se ela gravar na quarta, dia 9, a linha dirá "sabido em 9 de julho", e será falsa, porque a conferência terminou no sábado. O relógio do sistema não discute. O registro da conferência, também não.

Isso tira a decisão do lugar em que Lauro a colocou. Ele falou de **calma**. O que está em jogo é uma data errada em um registro que existe para ter a data certa.

Restam caminhos honestos, com preços diferentes.

**Avisar hoje que existe uma dúvida, sem número.** "Há uma correção em conferência que pode mudar a faixa do indicador. Resposta no sábado." É a quinta linha do combinado. O preço: quatro dias de boato, e Lauro começa a reunião enfraquecido por algo que talvez não se confirme.

**Avisar primeiro Ivone, diretora de risco e dona do indicador, e deixar que ela decida como o comitê fica sabendo.** Respeita a alçada. O preço: se Ivone preferir esperar, Nádia terá de escolher de novo, em situação pior.

Ela faz as duas coisas, em ordem. Às 16h fala com Ivone, por dez minutos, com uma folha: o que se sabe, o que falta, quando fica pronto, o que muda se for confirmado. Leva junto o pedido de Lauro, dito com as palavras dele e sem adjetivo. Às 16h30 passa na sala de Lauro.

"Contei à Ivone que há uma conferência em curso. Quis que você soubesse por mim. O valor sai no sábado, e a linha entra no sábado, porque é quando a gente vai saber. O que eu posso fazer por você é uma coisa útil: se C3 confirmar, até segunda eu separo quanto do limite é C3 e quanto é o resto da carteira. Talvez dê para o comitê renovar com uma condição, em vez de negar."

Lauro não agradece. Pergunta se dá para ter a separação no domingo.

Na terça, o comitê viu 50% e a separação. Adiou a renovação por três semanas. No dia 12, o pagamento foi para o lugar certo, C2 caiu para 88 dias, e o indicador voltou a 25%. A linha foi renovada no dia 29, com um limite por cliente que antes não existia. Lauro perdeu três semanas. Ganhou um número em que o comitê acredita.

E se Nádia tivesse esperado até quarta? O número teria dobrado **depois** da aprovação, com a data errada no registro e o nome dela embaixo.

::: exercicio Quando não é mais política
Mude um fato. Na quinta, Lauro diz: "se isto aparecer antes de terça, eu lembro na avaliação de vocês. E não quero nada disso por escrito". O que muda na conduta de Nádia? Escreva o que ela faz nas próximas duas horas e o que ela **não** deve tentar resolver sozinha.
:::
::: solucao
Muda a natureza do caso. Antes havia uma pressão de prazo com um argumento defensável. Agora há ameaça e pedido para esconder informação de quem decide sobre risco. Isso não se negocia com uma boa frase.

Nas duas horas: anotar a conversa com data, hora e as palavras usadas; manter a conferência e a data como são; contar a Ivone ou, se houver dúvida sobre ela, à área de conformidade, à auditoria interna ou ao canal de denúncias. Não discutir com Lauro outra vez sem uma testemunha. Não copiar dados de clientes para se proteger. Não avisar o supervisor por conta própria antes de ouvir quem tem essa atribuição, a menos que os canais internos falhem; aí, procurar orientação jurídica.

**Correção, de 0 a 5.** Reconhece que o caso mudou de tipo (1). Preserva a data verdadeira (1). Registra fatos, e não julgamentos (1). Usa um canal que não passe por Lauro (1). Diz o que não fará sozinha (1). "Ceder agora e corrigir na quarta" vale zero: é exatamente o que se pediu.
:::

**Quem é principal** nota que a cena se resolveu em fevereiro, quando o combinado de republicação foi escrito sem ninguém com pressa. Em julho, Nádia não precisou de coragem para inventar uma regra. Precisou de um pouco para cumprir uma que já existia. **Quem está na diretoria** nota outra coisa, e ela é sobre o próprio comitê. Um limite único de 30%, que nega tudo de um lado e permite tudo do outro, dá a qualquer diretor comercial um motivo para brigar por uma casa decimal. Um limite com três faixas, e uma conversa em cada uma, compra mais verdade do que qualquer sistema.

## A ligação para C2
Falta uma pessoa nesta história. O contrato C2 é de Benedita, que tem uma papelaria. Ela pagou em dia. O pagamento caiu em C3, e por doze dias o banco a tratou como devedora de mais de noventa dias. Um fornecedor lhe negou prazo. Ela não sabe por quê.

Na segunda-feira, dia 14, Cícero tem o número corrigido, o relatório certo e uma lista de tarefas. "Avisar C2" não está nela. O sistema mostra o contrato em ordem, e o caso parece encerrado.

Lauro acha melhor não ligar: "ela nem percebeu. Vamos criar um problema". O argumento tem algo de prudente. Uma ligação mal feita assusta, e pode virar processo.

Cícero pensa no que a tabela mostra. Se um dia Benedita pedir os próprios dados, verá duas linhas: 95 dias, 88 dias, com o motivo. Vai ler sozinha que o banco soube e não contou. Ele leva o caso ao jurídico e à área de privacidade, com uma pergunta fechada, "o que somos obrigados a dizer, e a quem mais isso foi enviado?", e liga no mesmo dia.

"Dona Benedita, aqui é o Cícero, do Banco Alameda. A senhora pagou certo, e nós registramos no contrato de outra pessoa. Por doze dias, o seu apareceu em atraso. Já está corrigido. Quero saber se isso causou algum problema, e mandar por escrito que o erro foi nosso."

Ela conta do fornecedor. A carta sai naquela tarde, com o texto que o jurídico aprovou.

O que essa ligação tem a ver com o BCBS 239? A quarta linha do combinado, a que avisa quando muda a lista sem mudar o número, foi escrita depois dela. O indicador agrega pessoas. **Quem rastreia do número até a linha precisa, de vez em quando, dar mais um passo.** Que avisos são obrigatórios depende da lei e do caso, e a decisão é do jurídico.

## O caminho perfeito de um número errado
O time de Nádia mostra, orgulhoso, o mapa do indicador: da tela do comitê ao campo do contrato, sem um buraco. Uma visitante faz a pergunta que estraga a tarde: "e o campo está certo?".

Está rastreado. Vem do sistema de crédito, que o recebeu do core, que o recebeu de um arquivo, em que o pagamento foi associado ao contrato errado. Cada passo funcionou. O mapa mostra com nitidez por onde o erro andou.

Origem e exatidão são duas coisas, e uma das perguntas de "Para lembrar" já dizia isso. O que o caminho dá é **velocidade** quando algo está errado. Em 2023, supervisores ligavam as duas: sem linhagem completa, os bancos tinham mais dificuldade de detectar defeitos [@bcbs2023, p. 5]. Detectar continua sendo trabalho de conferência, com fonte de fora.

## A versão que ficou na gaveta de alguém
O relatório de junho foi para onze pessoas do comitê. Em 5 de julho, as onze receberam a segunda versão. Três semanas depois, uma apresentação a investidores trazia "atraso de 25% em junho". Ninguém do comitê a tinha feito. Uma analista de Planejamento copiara o número de um colega que o recebera de um membro do comitê.

O Comitê de Basileia trata da distribuição como princípio à parte: o relatório chega às pessoas certas, com sigilo, e o banco confirma de tempos em tempos que elas o recebem [@bcbs2392013, pars. 72 e 73]. O texto pensa em quem **deveria** receber. A vida acrescenta quem recebeu sem dever.

Correr atrás de cópias não funciona. O que ajuda é fazer o número andar com a própria identificação. "25% (junho, sabido em 30/06, v3)" é feio e sobrevive a duas cópias. A analista teria visto a data e perguntado se havia outra. E um endereço curto ao lado, que sempre leva à versão mais nova com a lista das anteriores, resolve o resto.

A regra de bolso: **se um número pode ser copiado, a data vai colada nele.** O rodapé fica para trás na primeira cópia.

## O registro que ninguém consegue usar
Há o excesso contrário. Três datas por linha, versão de tudo, uma tabela de seis bilhões de registros, e a consulta de junho leva quarenta minutos. Uma pessoa só sabe escrevê-la. Quando ela sai, o banco volta para o PDF.

Sinais de que passou do ponto:

- a pergunta "junho como era" foi feita duas vezes em três anos, e o time mantém a estrutura para todas as tabelas;
- gente experiente erra o filtro da data de corte;
- ninguém ensaiou refazer uma publicação antiga desde a implantação.

O conserto é estreitar. Dupla data para as poucas tabelas que sustentam números publicados e decisões que alguém pode contestar. Foto mensal para o resto. E um ensaio por semestre: sorteie uma publicação velha e refaça.

## Quem paga pela conta rastreável
- **O cliente que esteve na lista por engano.** C2 merece ouvir do banco, sem precisar perguntar. Inclua isso na quarta linha do combinado, ou ela vira higiene interna.
- **Quem corrige.** Cícero achou o erro, e o indicador piorou no dia em que ele trabalhou bem. Se a área dele é medida pelo indicador, ele aprendeu a não procurar. Meça correções encontradas como mérito.
- **Quem publicou o primeiro número.** Breno não errou, e vai ouvir que errou. A data de corte o defende se alguém a ler em voz alta.
- **Quem consulta.** Duas datas dobram a chance de errar o filtro. O tempo de ensinar é custo do projeto.

## Quando não usar esta receita
**O número não decide nada e ninguém o contesta.** Uma foto por mês resolve.

**O dado nunca muda depois de registrado.** Leitura de sensor, por exemplo. Uma data só já conta a história.

**A lei manda apagar.** Se uma eliminação foi pedida e é devida, o registro perfeito não é desculpa. Veja [aula:apagardelta].

**Falta o básico.** Se ninguém concorda sobre a regra do indicador, versionar cinco regras diferentes preserva a confusão com muito cuidado.

# agora
## Uma hora na segunda-feira
1. **Escolha um número publicado há três meses** e tente refazê-lo, sem ajuda de quem o fez. Trinta minutos, com relógio.
2. **Anote onde parou:** faltou a data, a regra, as linhas ou a permissão?
3. **Pergunte a quem publicou** se o número mudaria com o que se sabe hoje. Se a resposta for "não sei", você achou o seu projeto.
4. **Olhe as últimas oito correções** e escreva só o sinal de cada uma.
5. **Preencha uma ficha** para a próxima publicação, com "fora da conta" e "ajustes manuais".
6. **Proponha o combinado de republicação** enquanto não há número ruim na mesa.

::: exemplo O que Nádia encontrou na primeira tentativa
"Tentei refazer março. Parei aos 12 minutos: a regra mudou em fevereiro, e o relatório não diz qual das duas usou. Com a antiga, dá 22,4%. Com a nova, 23,1%. O publicado foi 23,1%, então foi a nova. Só soube por sorte: se as duas dessem igual, eu teria acertado sem saber por quê. Proponho pôr a versão da regra no rodapé a partir deste mês. Custo: uma linha."
:::

## Frases para quando o número muda
- **"Vocês erraram em junho?"** "Em junho, com o que se sabia, dava 25%. Aqui estão as linhas. Em 5 de julho soubemos de C3."
- **"Qual é o número certo, afinal?"** "Certo para qual pergunta? O que vocês viram ao decidir, ou o que sabemos hoje?"
- **"Não dá para esperar a reunião passar?"** "A data em que soubemos é a que entra. O que eu posso adiantar é a separação por causa."
- **"Põe só a taxa, o resto confunde."** "Ponho a taxa grande e uma linha embaixo: de que dia, sabido quando, qual regra."
- **"Quem foi que mudou isto?"** "A área de Crédito, em 5 de julho, por causa de um pagamento trocado. Está na linha."

## Exercícios
::: exercicio 1. Que pergunta é esta?
Diga se é origem, estado no dia, peso ou mudança. (a) "Por que julho subiu três pontos?" (b) "Que contratos o comitê via quando aprovou?" (c) "Este saldo vem do core ou da planilha?" (d) "Se eu resolver um cliente, qual resolve mais?"
:::
::: solucao
(a) Mudança. (b) Estado no dia, e a palavra que decide é "via". (c) Origem. (d) Peso. Em (b), responder com a lista de hoje é o erro da parte "Quebre de propósito": a tabela atualizada responde a outra pergunta.
:::

::: exercicio 2. Três datas
O contrato D tem saldo 80. O banco soube em 30 de setembro que ele tinha 20 dias de atraso; em 4 de outubro, que eram 95; em 9 de outubro, que eram 60. Os outros contratos somam 320, com 40 em atraso superior a 90 dias. Calcule o indicador de 30 de setembro visto em 30 de setembro, 5 de outubro e 10 de outubro.
:::
::: solucao
O total é 400 nas três datas. Em 30 de setembro, D não conta: $40/400 = 10\%$. Em 5 de outubro, vale a linha do dia 4: $120/400 = 30\%$. Em 10 de outubro, vale a do dia 9: $40/400 = 10\%$. A primeira e a última são iguais, e ainda assim houve quase uma semana em que o cliente D pareceu devedor de mais de 90 dias. A ficha precisa contar essa semana.
:::

::: exercicio 3. Quanto pesa um contrato
Uma carteira tem saldo total de 1.000 e taxa de 6%. (a) Entra um contrato novo de 200, em dia. Qual é a taxa? Use o teorema e confira pela conta direta. (b) Quanto precisaria entrar de crédito novo, em dia, para a taxa cair a 4% sem ninguém pagar nada? (c) O que você põe no relatório ao lado da taxa?
:::
::: solucao
(a) $\frac{200\,(0 - 0{,}06)}{1.200} = -0{,}01$, então 5%. Direto: $60/1.200 = 5\%$. (b) $60/(1.000 + x) = 0{,}04$ dá $x = 500$. (c) O saldo em atraso em valor, 60, que não mudou, e a taxa só dos contratos com mais de um ano. Um relatório que mostra a queda de 6% para 4% sem isso diz a verdade e engana.
:::

::: exercicio 4. O sinal das correções
Nas últimas dez correções, nove aumentaram o indicador. (a) Se subir e descer fossem igualmente prováveis, qual a chance de nove ou mais no mesmo sentido, para cima? (b) O que isso prova? (c) Dê duas explicações que não envolvam má-fé.
:::
::: solucao
(a) $\frac{10 + 1}{2^{10}} = \frac{11}{1.024} \approx 1{,}1\%$. (b) Que o equilíbrio é uma suposição ruim aqui. Não prova intenção. E, se você olhou vinte indicadores e trouxe o mais estranho, a chance de achar um assim cresce muito. (c) O erro que aumenta atraso é descoberto depressa, porque o cliente reclama, e é corrigido antes da publicação; sobram para depois os que diminuem. Ou o arquivo de pagamentos chega em lote, e o último lote do mês é sempre conferido na semana seguinte.
:::

::: exercicio 5. Demonstre a condição que falta
O teorema da reprodução supõe que nenhuma linha saia. Suponha que uma rotina apague linhas com data de conhecimento anterior a cinco anos. (a) Quais publicações deixam de ser refazíveis? (b) Mostre que guardar os totais por faixa de atraso permite refazer o número, mas não responder a uma mudança de regra.
:::
::: solucao
(a) As de corte $k$ para as quais alguma linha com $s \le k$ foi apagada. Isso inclui publicações **recentes**, se um contrato antigo tinha a sua última linha há mais de cinco anos. É a armadilha: a rotina precisa preservar a última linha vigente de cada contrato. (b) Com totais nas faixas "até 90" e "mais de 90", a taxa é uma divisão entre eles. Para 60 dias, seria preciso saber quanto da faixa "até 90" passa de 60, e duas carteiras diferentes têm os mesmos totais. Nenhum cálculo as separa.
:::

::: exercicio 6. Reescreva a nota de rodapé
O relatório traz: "Dados sujeitos a revisão". Escreva uma nota de até três linhas que uma pessoa consiga usar.
:::
::: solucao
Uma possível: "Situação de 30 de junho, com o que se sabia às 20h desse dia; regra versão 3. Não inclui os cartões da financeira, 4% do saldo. Nos últimos doze meses, as correções posteriores mudaram este número em 0,6 ponto em média, e a maior foi de 25 pontos."

**Correção, de 0 a 4.** Data de corte (1). O que ficou fora, com tamanho (1). O histórico das revisões em número (1). Uma pessoa de fora entende sem ajuda (1). "Sujeitos a revisão" vale zero: protege quem escreve e não informa quem lê.
:::

## Um caso de qualificação: a taxa que caiu na hora certa
::: exercicio 7. O que você diz ao conselho?
A Cooperativa Barro Alto, fictícia, empresta a produtores rurais. Você foi chamada para olhar a taxa de atraso, que caiu de 9,0% para 5,8% em dois trimestres. Os fatos:

1. O saldo total foi de 400 para 560 milhões no período.
2. O saldo com mais de 90 dias de atraso foi de 36 para 32,5 milhões.
3. Houve 214 renegociações, somando 21 milhões; 160 delas foram assinadas quando o contrato tinha entre 80 e 90 dias de atraso.
4. Em abril, a regra passou a excluir do atraso os contratos "em negociação". Não há registro de quem aprovou.
5. A seca no período foi a pior em dez anos.
6. O gerente comercial diz que a renegociação salvou famílias. A presidente da cooperativa vai anunciar a queda na assembleia, em 12 dias.
7. A tabela é gravada por cima. Existem fotos mensais desde janeiro.

Escreva uma página à presidente: o que o número diz, o que não diz, o que dá para refazer e em quanto tempo, e a frase que você sugere para a assembleia.
:::
::: solucao
**O que um bom texto percebe.** A queda tem três partes misturadas. *Crescimento:* se o atraso tivesse ficado em 36, a taxa já seria $36/560 = 6{,}4\%$; de 9,0% para 6,4% foi só diluição. *Regra:* os "em negociação" saíram, e o tamanho disso não está nos fatos. *Renegociação:* 21 milhões, com três quartos assinados na beirada dos 90 dias. A soma de 32,5 com 21 daria 53,5 milhões, ou 9,6%, e **essa conta também seria errada** se parte dos 21 já estivesse em atraso ou voltou a pagar. É um teto, e serve para mostrar que o sinal não é certo.

**Uma página defensável.** *O que o número diz:* a parcela em atraso pela regra atual é 5,8%. *O que não diz:* se os produtores estão melhores. *O que dá para refazer:* com as fotos mensais e as duas regras, a série desde janeiro, em cinco dias úteis; o passado antes de janeiro, não. *O que falta:* saber quantos dos 214 pagaram as duas primeiras parcelas depois de renegociar. *Pedido:* quem aprovou a mudança de abril, e por quê.

**Sobre as pessoas.** O gerente pode ter toda a razão: em uma seca, renegociar é o trabalho dele. Diga isso antes de falar da beirada. O problema não é ele ter ligado no dia 85. É o indicador não mostrar que ele ligou.

**Uma frase para a assembleia:** "A parcela em atraso caiu para 5,8%, em grande parte porque emprestamos mais. No ano da seca, renegociamos 214 contratos, e vamos contar na próxima assembleia quantos estão em dia."

**Também é defensável** pedir que o anúncio espere, se a presidente aceitar. Custa a festa, e evita uma correção pública depois.

**Critérios, de 0 a 10.** Separa a diluição com conta (2). Trata a mudança de regra como parte da queda (2). Não soma 32,5 com 21 sem ressalva (1). Reconhece o mérito possível da renegociação (1). Diz o que dá e o que não dá para refazer, com prazo (2). Oferece à presidente uma frase verdadeira que ela consiga dizer (2). Falar em fraude com estes fatos tira três pontos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar a data de corte ao lado do número reduz a culpa atribuída a quem publicou, quando a correção chega?

**Método.** Todas as pessoas leem o mesmo caso: um relatório com 25%, uma correção para 50% e uma decisão que deu errado. Por sorteio, o relatório traz o número sozinho, o número com a data de corte, ou com a data e o histórico de revisões. Peça uma nota para a qualidade do trabalho de quem publicou e uma decisão: manter, orientar ou afastar.

**Dado.** Cerca de 300 respostas, 100 por versão. Registre o desenho antes.

**Ameaças.** Caso de papel é mais frio que a vida. Pessoas de auditoria e de outras áreas podem reagir de modo diferente; sorteie dentro de cada grupo. E, se todos derem nota alta, a escala não deixou espaço para o efeito aparecer: teste antes com vinte pessoas.

# lembrar
## O que está firme e o que é escolha
**Firme.** Só acrescentar, com data de conhecimento e regra guardada, permite refazer o que se publicou; gravar por cima, não: há prova das duas. O peso de um contrato na taxa tem fórmula. As duas resoluções brasileiras usam noventa dias **ou** indicativo de que não haverá pagamento integral [@cmn4557, art. 24; @cmn4966, art. 3º].

**Medido.** O resultado contamina o julgamento sobre a decisão, em um experimento repetido com 692 pessoas [@aiyer2023]. Bancos declaram mais atrasos sob um supervisor mais severo [@agarwal2012].

**Escolha da aula.** Duas datas por linha, o selo na ata, o combinado em cinco linhas, a regra separada antes da carteira. Basileia pede que o processo seja documentado e explicado, e deixa o como em aberto.

**Até onde lemos.** Das 21 obras desta aula, 9 foram lidas só no resumo, entre elas os estudos sobre supervisores, sobre o Japão e sobre Portugal. Não descrevemos deles mais do que o resumo traz.

## A discussão: um número oficial ou uma série de versões?
Há quem defenda que republicar destrói a confiança. Um comitê que recebe três versões de junho para de acreditar em todas. O argumento é sério, e a experiência das estatísticas de governo responde em parte: revisões com calendário conhecido viram rotina. O que assusta é a revisão sem aviso.

Do outro lado, quem quer tudo aberto pede que cada correção apareça no painel, na hora. O painel vira um sismógrafo, e ninguém distingue tremor de terremoto.

A saída que escolhemos fica no meio e depende de um acordo escrito antes: pouca versão, com motivo, e o histórico das revisões sempre à vista. **Confiança não vem de nunca mudar. Vem de mudar do jeito combinado.**

## Problemas em aberto
- **Repartir a responsabilidade entre milhões de linhas.** Para somas e contagens sobre consultas comuns, há resultados sobre quando a conta é viável e quando só a aproximação é. Para outras agregações, os próprios autores dizem que o quadro está bem menos completo [@livshits2021, p. 2 e 3].
- **Quanto revisar é normal?** Não encontramos um levantamento público de quanto os indicadores de risco de bancos mudam depois de publicados. As estatísticas de governo têm séries inteiras sobre isso.
- **Refazer um número que veio de um modelo.** Se a regra é um modelo estatístico treinado, guardar a regra é guardar o modelo, os dados de treino e o programa. Quanto disso é preciso para "refazer" ainda se discute.
- **Detectar a beirada sem acusar.** Uma consulta acha o acúmulo no dia 89 em segundos. Separar a boa renegociação do adiamento pede olhar o que aconteceu **depois**, e isso leva meses.

## O que faria esta aula mudar de conselho
Um estudo mostrando que equipes com fotos mensais resolvem disputas tão bem quanto as que guardam duas datas, a uma fração do custo. Parece possível em carteiras que mudam pouco. Ou uma regra do supervisor que fixe quando e como republicar: ela passaria na frente do nosso combinado.

## Para levar
- Todo número publicado precisa dizer **de que dia** fala e **em que dia** se sabia.
- Compare as listas, e não só os valores. O 25% de volta era outra pessoa.
- Separe a regra da carteira antes de contar qualquer história.
- Escreva quando republicar no dia em que ninguém precisa disso.
- Uma data verdadeira resolve brigas que a coragem sozinha não resolve.
