# ideia
## Três motivos para manter dois sistemas, e cada um acaba de um jeito
"Vamos conviver por seis meses" parece um plano. Falta dizer para quê. Há três motivos diferentes para deixar o antigo ligado, e eles pedem provas, datas e orçamentos diferentes.

O primeiro é **comparar**. Os dois sistemas recebem o mesmo trabalho e alguém confere se as respostas batem. O segundo é **dividir**. Uma parte do trabalho já mora no novo, outra ainda mora no antigo, e as duas partes precisam conversar. O terceiro é **guardar**. O novo faz tudo, e o antigo espera, como caminho de volta ou como arquivo para consulta.

| Motivo | O que se compra | O que encerra | O que costuma dar errado |
|---|---|---|---|
| Comparar | Prova de que o novo calcula certo | A última diferença explicada | Comparar sem lista do que falta ver |
| Dividir | Mudança em pedaços menores | A saída da última onda | Uma onda sem data segura todas |
| Guardar | Volta rápida ou acesso ao histórico | O fim do direito ou do dever de guardar | Ninguém se lembra de encerrar |

Um projeto real mistura os três. Stefan Strobl, em tese de doutorado na Universidade Técnica de Viena, descreve a troca do sistema central de um aeroporto europeu, do qual dependiam 26 outros sistemas. Uma parada de mais de uma hora já fecharia uma das duas pistas; quatro horas fechariam o aeroporto [@strobl2019, p. 55]. A equipe moveu funções aos poucos, comparou as respostas dos dois lados e manteve a volta imediata ao antigo a qualquer momento. Strobl chama essa volta de apólice de seguro e registra o preço: o custo a mais foi substancial, e só a complexidade extra dos testes ele qualifica de enorme [@strobl2019, p. 56].

::: definicao Convivência, nesta aula
O período em que dois sistemas atendem à mesma necessidade do negócio e os dois geram custo. Começa quando o novo passa a cobrar e termina quando o antigo **deixa de cobrar**, e não quando deixa de ser usado. O **custo da convivência** é tudo o que se gasta nesse período e não se gastaria se a troca acontecesse em um instante.
:::

A definição tem uma consequência prática. Um sistema que ninguém abre há três meses, com contrato ativo, ainda está em convivência. A fatura não sabe que ele foi abandonado.

## Duas escolas brigam sobre a convivência desde os anos 1990
A ideia de trocar aos poucos tem nome e adversário. Michael Brodie e Michael Stonebraker propuseram um método incremental, com onze passos, para fugir do que chamavam de "Cold Turkey": trocar tudo em um corte só. Para isso, criaram peças que ficam no meio e traduzem pedidos e dados entre o antigo e o novo, os *gateways* [@strobl2019, p. 17-18]. É a escola da **convivência assumida**: ela aceita pagar pelos dois e por mais uma peça, para diminuir o tamanho de cada risco.

Bing Wu e colegas responderam com o método "Butterfly", que tenta **não ter** os dois em produção. O antigo segue sozinho no ar. Os dados dele são congelados e copiados; o que muda durante a cópia vai para um depósito temporário, que também é congelado e copiado, e assim por diante, até o último pedaço ficar pequeno o bastante para um corte rápido. Dispensa os *gateways* e poupa as pessoas de usar dois sistemas [@strobl2019, p. 19].

Quem tem razão? Strobl lê as duas e cobra as duas. Na primeira, os próprios autores admitem que não há solução geral para manter os dados iguais dos dois lados. Na segunda, o corte final continua acontecendo de uma vez, com boa parte dos riscos que ela queria evitar, e as peças que fazem a mágica são muito difíceis de construir [@strobl2019, p. 18 e 20].

A divergência é econômica, embora tenha sido escrita como técnica. A primeira escola gasta mais **durante** para gastar menos **se der errado**. A segunda faz o contrário. A escolha depende de quanto custa errar e de quanto tempo a dúvida leva para acabar. O resto desta aula põe números nessas duas coisas.

Manoel Mendonça, em dissertação na Universidade Federal de Pernambuco, acrescenta uma diferença que muda quem paga. Quando os dois rodam juntos, há dois arranjos. No primeiro, as pessoas alternam entre as telas conforme o lugar da informação. No segundo, continuam no antigo até o fim, e cada mudança precisa ser levada de novo para o outro lado [@mendonca2009, p. 8]. O primeiro cobra de quem atende. O segundo cobra de quem desenvolve.

E há a convivência que ninguém escolheu. Halil Kaplan, em dissertação na Middle East Technical University, em Ancara, descreve como ela nasce na compra de um pacote pronto que não serve à empresa: a adaptação demora mais que o previsto, o trabalho segue no sistema antigo e a organização acaba mantendo os dois por um tempo longo que não estava no plano [@kaplan2010, p. 29].

## Os hospitais têm a mesma conta, com outro nome
A saúde pública britânica fala em *double-running costs*: o custo de abrir um serviço novo enquanto o antigo continua atendendo. A Health Foundation e o King's Fund, duas instituições independentes que estudam o sistema de saúde, trataram disso em 2015, ao calcular um fundo para mudar o modelo de atendimento. Examinaram seis transformações anteriores e tiraram uma lição do fechamento dos hospitais psiquiátricos: é preciso financiar o tempo em que o novo é montado e o antigo encolhe aos poucos [@health2015, p. 17].

O relatório faz também uma observação que vale para qualquer comitê de investimento. É **particularmente difícil** conseguir dinheiro para a passagem de um modelo a outro, e os autores dizem não saber ao certo por quê [@health2015, p. 6]. Uma hipótese, que é desta aula: a obra nova tem foto, o serviço antigo tem defensores, e a travessia não tem dono.

Eles separam três fatores que decidem o tamanho da conta: quanto custa montar o novo, quanto tempo a demanda leva para sair do antigo e quanto o novo economiza de verdade [@health2015, p. 34]. Troque "demanda" por "apólices" e você está de volta à seguradora Farol. O segundo fator é o que as planilhas de tecnologia costumam esquecer: ligar o novo não esvazia o antigo.

## O que entra e o que fica fora da conta
A regra vem de [aula:vpl]: entra só o que muda por causa da decisão. Na convivência, ela corta para os dois lados.

**Entra**, e costuma faltar: a operação do novo antes de ele substituir alguém; a peça que mantém os dados iguais; o teste feito duas vezes; as horas de quem digita duas vezes; o contrato estendido; as pessoas que sabem mexer no antigo e precisam ficar; cada mudança de regra feita em dois lugares.

**Não entra** como custo da convivência: a mensalidade do antigo nos meses em que ele ficaria ligado de qualquer jeito, e a operação do novo depois do corte. São custos reais do sistema, e já estão em [aula:tco].

Cinco aulas vizinhas cuidam de partes deste assunto. Como desviar uma jornada por vez está em [aula:strangler]. Como comparar respostas sem afetar clientes, em [aula:sombra]. A volta do gasto, em geral, em [aula:payback]. O preço de cada mês de espera de qualquer projeto, em [aula:atrasocusto]. O valor de manter uma saída aberta, em [aula:opcoes]. Aqui fica o que nenhuma delas responde: quanto custa o meio do caminho e quem o encerra.

# imagine
## O que os dois aluguéis mostram e o que escondem
**Onde acerta.** Dois aluguéis custam mais do que qualquer um deles, e o alívio só chega com a chave devolvida. A casa vazia cobra igual à casa cheia. Um sistema quase vazio também.

**Onde engana.** A família decide sozinha, muda uma vez e conhece tudo o que tem. Numa empresa, há caixas que ninguém sabe de quem são. Um relatório anual, uma consulta do jurídico, um arquivo enviado a um parceiro: cada um pode ser descoberto depois da mudança. E a chave não está na mão de uma pessoa só. Quem paga o aluguel, quem ainda dorme lá e quem assinou o contrato costumam ser três áreas.

**O que esconde.** Alguém carrega as caixas à noite, depois do trabalho. A analogia fala do dinheiro do aluguel e cala sobre o cansaço. No sistema, são as pessoas da operação, que conferem duas telas e atendem o telefone ao mesmo tempo. Esse custo quase nunca chega ao slide, porque não vem com fatura.

# preveja
## Seis mais oito dá catorze, e a resposta era vinte e três
O erro de Paulo é muito natural. Ele tratou a convivência como **atraso**: a economia começa seis meses depois, então a volta chega seis meses depois. Esqueceu que, nesses meses, a dívida cresce. A convivência adia o começo e aumenta o que há para recuperar, ao mesmo tempo.

Dá para dizer exatamente quanto cada mês adia a volta. Chame de $o$ o custo mensal do antigo, de $n$ o do novo, de $K$ o gasto da migração e de $T$ os meses com os dois ligados. A fração economizada é $s = (o-n)/o$.

::: teorema Cada mês junto adia a volta em 1/s meses
Se $n < o$ e os custos são constantes, o gasto volta no instante
$$ V(T) = T + \frac{K + nT}{o-n} \qquad\text{e}\qquad V(T+1) - V(T) = \frac{o}{o-n} = \frac{1}{s} $$
:::

::: demonstracao
Compare com o mundo em que nada muda e se paga $o$ por mês. Até o mês $T$, o plano gastou a mais $K$ e, por mês, $n$. A dívida no mês $T$ é $K+nT$. Dali em diante, cada mês devolve $o-n$. São necessários $(K+nT)/(o-n)$ meses, contados a partir de $T$. Um mês a mais em $T$ soma $1$ na primeira parcela e $n/(o-n)$ na segunda. A soma é $1 + \frac{n}{o-n} = \frac{o}{o-n}$.
:::

Na Farol, $s = 40\%$, e cada mês junto adia a volta em 2,5. Com seis, $V = 22{,}5$; com nove, $V = 30$. Como a conta fecha no fim do mês, a primeira passada arredondou para 23 e 30.

O resultado tem uma leitura que surpreende. **Quanto menor a economia, mais cara é a convivência.**

| O novo economiza | Cada mês junto adia a volta em |
|---|---|
| 60% | 1,7 mês |
| 40% | 2,5 meses |
| 20% | 5 meses |
| 10% | 10 meses |

Um projeto que promete 10% de economia e prevê um ano de convivência já começou devendo dez anos. Ele pode valer por segurança, por prazo legal ou por falta de quem mantenha o antigo. Pela economia, não vale.

## Prever a economia é mais comum do que medi-la
O governo dos Estados Unidos tem um fundo para modernizar sistemas antigos. O órgão de auditoria do Congresso, o GAO, publicou em julho de 2026 o que aconteceu com o dinheiro. Dos 68 projetos, 24 prometiam economia: cerca de 1,06 bilhão de dólares. Até junho de 2025, tinham aparecido **13,5 milhões**, em 11 projetos. Os outros 13 ainda não haviam começado a economizar [@gao2026, p. 10 e 13].

São 1,3% do prometido. O número pede uma leitura justa. O próprio GAO diz que isso não é inesperado: quase toda a economia estava planejada para 2027 ou depois [@gao2026, p. 14]. É o desenho da aula em escala nacional. O gasto vem antes, e a economia mora do outro lado da travessia.

O que preocupa são os seis projetos que terminaram e já podiam ser cobrados. Dois cumpriram a meta ou estavam no caminho. Quatro, não [@gao2026, p. 14]. Seis projetos não fazem uma estatística. Fazem uma boa pergunta para o próximo comitê: "dos nossos que terminaram, quantos economizaram o que prometeram?".

## Rodar junto parece mais seguro, e também fabrica defeito
A intuição diz que dois sistemas protegem mais do que um. Protegem de um tipo de falha, a do novo calcular errado sem ninguém ver. Em troca, criam outro tipo, que não existia: o desacordo entre os dois.

Strobl reúne sinais disso. Em uma migração de grande porte publicada por outra equipe, a surpresa não veio da tradução do código, onde todos esperavam o problema. Veio da complexidade das pontes que mantinham os dois lados em operação paralela [@strobl2019, p. 93]. No caso de uma seguradora que ele acompanhou, um dos sistemas antigos continuou aceitando digitação enquanto o novo já valia. Os dados de cadastro passaram a morar em três lugares. Listas diárias de erros ocuparam uma equipe inteira, de tecnologia e de negócio, durante **meses**, até o antigo virar só receptor [@strobl2019, p. 101].

Guarde a diferença entre dois desenhos. Se só um lado escreve e o outro recebe, a divergência é atraso, e se resolve. Se os dois escrevem, a divergência é conflito, e alguém precisa decidir quem tem razão, registro por registro. A convivência em que **os dois aceitam digitação** é a mais cara de todas e costuma ser aprovada sem que ninguém a nomeie. A pergunta que a revela cabe em uma linha: "para cada dado, quem manda hoje?".

## O que faz alguém querer trocar, e o que faz desistir
Brent Furneaux e Michael Wade perguntaram a lideranças de tecnologia o que as leva a querer substituir um sistema. No estudo de 2011, com empresas dos Estados Unidos e do Canadá, pesavam as falhas do sistema, a falta de suporte e a pouca integração com os outros. O dinheiro já investido, ao contrário do que a teoria e as entrevistas sugeriam, **não** diminuiu de forma relevante a vontade de trocar [@furneaux2011].

Em 2017, os mesmos autores olharam para o que impede. Em 112 respostas, o risco percebido da troca reduzia a intenção. E o investimento feito e a complexidade aumentavam esse risco percebido [@furneaux2017].

Os dois resultados parecem brigar e se encaixam. O gasto passado não segura a decisão diretamente. Ele a segura por dentro do medo: quanto mais se construiu em cima do antigo, mais assustador parece sair. Para quem apresenta o plano, a lição é clara. Mostrar que o antigo é caro responde a uma objeção que poucas pessoas têm. **Mostrar como se volta atrás responde à que elas têm.** A convivência é a resposta mais comum, e por isso o preço dela precisa estar na mesma folha.

Há um limite sério: os dois estudos medem intenção declarada, em questionário. Não acompanham se alguém trocou, nem quanto tempo durou. Lemos os resumos, e não os artigos.

# rodar
## Um mês a mais custa o antigo inteiro
Na reunião, Caetano contou 60 por mês de convivência: é o que o novo cobra enquanto os dois rodam. A decisão registrada pela Farol diz outra coisa, que cada mês **além** do plano custa 100. As duas contas estão certas, e a diferença entre elas confunde muita gente.

::: teorema O preço de adiar o desligamento em um mês é a mensalidade do antigo
Fixe um horizonte de $H$ meses, com $T \le H$. O gasto total é
$$ G(T) = K + nH + oT $$
Logo, $G(T+1) - G(T) = o$. O custo mensal do novo não entra na diferença.
:::

::: demonstracao
O novo cobra durante os $H$ meses, com ou sem convivência: $nH$. O antigo cobra só durante os $T$ meses da convivência: $oT$. A migração custa $K$ uma vez. Some as três parcelas. Ao trocar $T$ por $T+1$, só a segunda muda, e ela cresce $o$.
:::

Compare com o que você teria. Quem olha para **antes** da troca vê 160 no lugar de 100 e conta 60 a mais. Quem olha para **depois** do corte vê 160 no lugar de 60 e conta 100 a mais. A primeira comparação serve para explicar o programa inteiro. A segunda serve para decidir **hoje** se o antigo fica mais um mês, porque a alternativa de hoje é desligar.

Daí sai um aviso para negociações. Espremer o fornecedor do novo não barateia a convivência. O que barateia é reduzir o que o antigo cobra: tirar módulos, baixar o nível de suporte, passar para só consulta. Na Farol, o modo consulta baixava 100 para 30, e cada mês de dúvida ficava 70% mais barato. Ele também comprava menos: sem calcular apólices novas, não havia o que comparar.

```svg alt="Três curvas de saldo. Sem convivência, o ponto mais fundo é 300 e a volta ao zero é no mês 7,5. Com 6 meses, 660 e mês 22,5. Com 9 meses, 840 e mês 30" legenda="Cada linha desce enquanto os dois sistemas cobram e sobe depois do desligamento. O ponto de baixo é a maior exposição; o de cima, a volta. A convivência piora os dois ao mesmo tempo. Valores em milhares."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M40 78H386" stroke="#a9b7c6" stroke-width="2"/><text x="34" y="83.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M40.0 129.0L40.0 129.0L160.0 44.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><circle cx="112.0" cy="78.0" r="5" fill="#34d399"/><circle cx="40.0" cy="129.0" r="5" fill="#34d399"/><path d="M40.0 129.0L97.6 190.2L304.0 44.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><circle cx="256.0" cy="78.0" r="5" fill="#facc15"/><circle cx="97.6" cy="190.2" r="5" fill="#facc15"/><path d="M40.0 129.0L126.4 220.8L376.0 44.0" fill="none" stroke="#f472b6" stroke-width="3.5" stroke-linejoin="round"/><circle cx="328.0" cy="78.0" r="5" fill="#f472b6"/><circle cx="126.4" cy="220.8" r="5" fill="#f472b6"/><text x="98.0" y="66.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">7,5</text><text x="240.0" y="66.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">22,5</text><text x="318.0" y="66.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="34.0" y="149.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">300</text><text x="87.6" y="198.20000000000002" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">660</text><text x="130.39999999999998" y="242.8" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">840</text><text x="386" y="250" font-size="15" fill="#a9b7c6" text-anchor="end">meses depois de ligar o novo</text><text x="386" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">quanto falta recuperar</text></svg>
```

## Quando parar de comparar
"Fique com os dois até ter certeza" não é regra, porque a certeza não chega. A engenharia de confiabilidade estuda um problema irmão desde o fim dos anos 1970: quando parar de testar um programa e entregá-lo. Amrit Goel e Kazu Okumoto foram os primeiros a tratá-lo como uma troca entre dois custos, o de testar mais e o de falhar com as pessoas usando [@nagaraju2020, p. 1]. A ideia cabe na convivência, com três ingredientes.

**Quantas diferenças ainda existem**, $a$. **Com que velocidade a comparação as encontra**: por mês, uma fração das que restam, com ritmo $b$. **Quanto custa a mais achar depois do corte**, $d$: refazer apólices, atender reclamação, pagar multa, procurar a causa sem ter com o que comparar.

::: teorema A regra de parada
Se até o mês $t$ a comparação encontra, em média, $a(1-e^{-bt})$ diferenças, se cada uma achada depois do corte custa $d$ a mais e se cada mês com o antigo custa $o$, o melhor momento para desligar é
$$ T^{*} = \frac{1}{b}\,\ln\frac{a\,b\,d}{o} $$
quando $abd > o$. Se $abd \le o$, comparar não se paga nem no primeiro instante.
:::

::: demonstracao
O que depende de $T$ no custo é $C(T) = oT + d\,a\,e^{-bT}$: o antigo ligado, mais as diferenças que sobraram. A derivada é $C'(T) = o - abd\,e^{-bT}$. Ela é crescente em $T$, portanto $C$ é convexa e tem um só mínimo. Igualando a zero, $e^{-bT} = o/(abd)$, e o logaritmo dá $T^{*}$. Se $abd \le o$, a derivada já começa maior ou igual a zero, e o mínimo está em $T=0$.
:::

O sentido é mais útil que a fórmula. **Pare no mês em que as descobertas esperadas valem menos do que a mensalidade do antigo.** Vamos à Farol, com números inventados: 40 diferenças escondidas, 60 mil a mais para cada uma que escapar e ritmo de 0,35 por mês.

```python rodar
from math import exp

ESCONDIDAS = 40  # diferenças no começo
RITMO = 0.35  # fração encontrada por mês
ESCAPAR = 60  # custo a mais se passar do corte
ANTIGO = 100  # mensalidade do antigo


def restam(mes):
    return ESCONDIDAS * exp(-RITMO * mes)


for mes in range(1, 9):
    achadas = restam(mes - 1) - restam(mes)
    vale = achadas * ESCAPAR
    decisao = "fica" if vale > ANTIGO else "desliga"
    print(f"mês {mes}: acha {achadas:4.1f}, evita {vale:3.0f} -> {decisao}")

print(f"escondidas no fim do mês 6: {restam(6):.1f}")
```

O sexto mês ainda se paga, por pouco. O sétimo, não. A fórmula dá $T^{*} = 6{,}1$. Repare na última linha: no melhor momento de desligar, ainda sobram quase cinco diferenças que ninguém viu. **A melhor data de corte é uma data com erros vivos.** Quem promete desligar com zero erro prometeu nunca desligar, ou não vai contar o que achou.

A regra também mostra o que move a data, e em quanto.

| Se mudar | A data vai de 6,1 para |
|---|---|
| Erro escapado custa 200 em vez de 60 | 9,5 meses |
| Há 10 diferenças, e não 40 | 2,1 meses |
| O antigo cobra 50 em vez de 100 | 8,1 meses |
| A comparação encontra no dobro da velocidade | 4,0 meses |

A última linha merece destaque. Comparar mais depressa encurta a convivência **sem** abrir mão de segurança. É o único item da tabela que a equipe controla sozinha.

::: limite O que a regra não sabe
Ninguém conhece $a$ antes de começar. Vidhyashree Nagaraju e Lance Fiondella criticam exatamente isso: muitos desses modelos calculam a melhor data com os dados completos, quando já não dá para voltar no tempo. Ao refazer a estimativa período a período, concluíram que entregar na primeira vez que o modelo diz "pode" costuma sair pior do que esperar que ele repita a recomendação em várias observações seguidas [@nagaraju2020, p. 1].

A tradução para a reunião é modesta: não desligue no primeiro mês bom. Combine antes quantos meses seguidos abaixo do limite bastam. O modelo supõe ainda que as diferenças têm todas o mesmo peso e a mesma facilidade de aparecer. A próxima seção mostra por que a segunda suposição é perigosa.
:::

## O ponto mais fundo da curva é o que o caixa sente
A data da volta interessa a quem justifica o projeto. Quem cuida do caixa olha outro ponto da mesma curva: o mais fundo. Na Farol, ele cai no mês do desligamento e vale $K + nT$. Sem convivência, 300. Com seis meses, 660. Com nove, 840.

Duas empresas com o mesmo plano podem precisar de respostas diferentes. Uma aguenta 840 parados e pode comprar mais comparação. Outra tem 700 disponíveis no ano, e para ela nove meses não são caros: são impossíveis. O limite do caixa dá uma duração máxima, $T \le (C-K)/n$, em que $C$ é o que ela pode deixar parado. Com 700, dá $400/60 = 6{,}7$ meses.

Quando essa duração máxima é menor que a pedida pela regra de parada, há um conflito verdadeiro, e nenhuma das duas contas o resolve. Restam três saídas: comparar mais depressa, trocar uma parte menor de cada vez ou não começar ainda. A quarta saída, aprovar assim mesmo e ver no que dá, é a que produz os casos da parte seguinte.

## O erro que só aparece em janeiro
Uma seguradora calcula apólices todo dia. Uma vez por mês, fecha. Uma vez por ano, reajusta, declara e renova em massa. Seis meses de comparação podem ver 180 dias comuns, seis fechamentos e **nenhum** reajuste anual.

Tempo de calendário e cobertura são coisas diferentes. Se um evento acontece uma vez por ano, em data que você não escolheu, uma janela de $T$ meses o contém com chance $T/12$. Seis meses dão cara ou coroa. O remédio caro é conviver por um ano. O remédio barato é **trazer o evento para dentro da janela**: rodar o reajuste do ano passado nos dois sistemas.

Dois trabalhos mostram isso feito. Na Secretaria da Fazenda de Pernambuco, a troca do sistema que controla mercadorias em trânsito definiu um critério de aceitação com história: os extratos dos contribuintes precisavam sair iguais nos dois sistemas em, pelo menos, os últimos **24 meses** já fechados [@mendonca2009, p. 83]. Dois anos de fechamentos foram comparados sem esperar dois anos.

No aeroporto de Strobl, a entrada de dados de voo foi desviada para uma cópia de teste do sistema novo, e o resultado, comparado com o do antigo. Equivalia a rodar **800 casos de teste novos por dia**. O ganho maior veio dos casos raros, como o avião que decola e volta ao aeroporto de origem; alguns nem os analistas de negócio tinham imaginado [@strobl2019, p. 65-66].

A regra que fica: **compre cobertura, e não meses.** Antes de perguntar "quanto tempo juntos?", faça a lista dos eventos que o novo precisa atravessar. Para cada um, escreva se vai esperar por ele, repetir um do passado ou aceitar o risco. A técnica de repetir tráfego e comparar está em [aula:sombra].

## O antigo também erra
Doze diferenças em cada mil apólices. A frase sugere doze erros do sistema novo. A comparação não diz isso. Ela diz que os dois discordam.

Há quatro explicações para cada diferença, e só uma delas pede conserto no novo:

1. O novo está errado.
2. O antigo está errado, talvez há anos.
3. Os dois estão certos e a regra mudou de propósito.
4. Os dois receberam dados diferentes, e a falha é da peça que os sincroniza.

A quarta é a mais injusta com a equipe, porque é uma falha que só existe **por causa** da convivência. A terceira também complica. No aeroporto, o sistema novo passou a registrar o avião que volta como um voo novo, o que era mais correto. A comparação deixou de casar os dois lados, e foi preciso fazer, no sistema que ia ser aposentado, a maior mudança funcional em anos [@strobl2019, p. 82].

Existe um caso pior: os dois erram **igual**. John Knight e Nancy Leveson testaram uma esperança parecida em 1986. Vinte e sete versões de um programa, feitas separadamente a partir da mesma especificação, passaram por um milhão de testes. Eram muito confiáveis, e mesmo assim as falhas em que duas ou mais versões erravam juntas foram bem mais numerosas do que a independência faria esperar [@knight1986]. Um sistema novo costuma ser escrito olhando para o antigo. Quando a regra é mal entendida, o mal-entendido passa de um para o outro, e a comparação comemora.

Por isso a lista de diferenças precisa de quatro colunas, e a frase "zero diferenças" pede uma pergunta: **quem conferiu alguns casos à mão, sem olhar para nenhum dos dois?**

# linhas
## A folha da Farol, com as linhas que ninguém trouxe
O plano da Farol tinha cinco linhas. Uma folha que resiste a perguntas tem mais, e o melhor jeito de descobrir quais é percorrer um dia comum da operação, com quem trabalha nela. Esta versão está preenchida com valores inventados, em milhares de reais, para seis meses.

| Linha | Quem paga | Valor | De onde veio |
|---|---|---|---|
| Operação do novo antes do corte | Tecnologia | 360 | contrato, 60 × 6 |
| Peça que mantém os dados iguais | Tecnologia | 90 | estimativa de duas pessoas |
| Conferir e explicar diferenças | Operações | 72 | 2 pessoas, metade do tempo |
| Mudança de regra feita duas vezes | Tecnologia | 40 | 4 mudanças previstas |
| Reter quem conhece o antigo | Pessoas | 30 | gratificação até o corte |
| Encerrar contrato e guardar histórico | Jurídico, Tecnologia | 25 | proposta pedida |
| **Total** | | **617** | |

A conta da primeira passada tinha 360. Com as outras linhas, a dívida no mês 6 vai de 660 para 917, e a volta, do mês 23 para o 29. Nenhuma linha nova é exótica. Todas existiam no projeto; faltavam na folha.

Duas colunas fazem o trabalho pesado. **"Quem paga"** mostra que a convivência espalha custo por áreas que não estavam na reunião. **"De onde veio"** separa contrato de palpite.

A linha das pessoas é a mais subestimada, e há um estudo que mediu quanto. Caroline Clarke e colegas calcularam o custo de reorganizar a cirurgia especializada de quatro tipos de câncer em uma parte de Londres, em quatro anos. O total foi de 7,2 milhões de libras. A equipe tentou, primeiro, contar as horas pelas atas de reunião e viu que não bastava, porque as pessoas centrais trabalhavam muito fora delas [@clarke2021]. Pela tabela de valores ajustados do artigo, o tempo de 19 pessoas-chave custou 837 mil libras, e o das reuniões, 178 mil: **4,7 vezes mais fora da sala do que dentro** (a divisão é desta aula). É um caso só, em um sistema público de saúde, com percentuais de dedicação estimados em conversa. Serve como aviso, e não como multiplicador.

## Retirar noventa por cento não retira noventa por cento da conta
O plano da Farol fala em três ondas. É tentador imaginar que a mensalidade do antigo desce junto com cada uma. Quase nunca desce.

Separe o custo do antigo em duas partes. Uma depende de quanto trabalho ele faz: processamento, armazenamento, horas de atendimento. A outra existe enquanto ele existir: licença mínima, máquina, plantão, segurança, auditoria, a pessoa que sabe religá-lo. Chame de $f$ a fração fixa.

::: teorema O último pedaço carrega o custo fixo
Depois de mover uma fração $x < 1$ do trabalho, o antigo ainda custa $o\,(1 - (1-f)\,x)$. A economia obtida é $(1-f)\,x\,o$. O último pedaço, por menor que seja, libera de uma vez pelo menos $f\,o$.
:::

::: demonstracao
A parte fixa vale $fo$ e não muda enquanto o sistema existir. A parte variável vale $(1-f)o$ e cai na proporção do trabalho movido: sobra $(1-f)(1-x)o$. A soma é $o\,(f + (1-f)(1-x)) = o\,(1-(1-f)x)$. Em $x=1$ o sistema é desligado e o custo passa a zero. Logo antes, quando $x$ se aproxima de $1$, ele ainda vale $fo$. O salto é esse.
:::

Suponha que 70 dos 100 do antigo sejam fixos. Com 90% das apólices movidas, ele ainda custa $100 \times (1 - 0{,}3 \times 0{,}9) = 73$. Somando os 60 do novo, a Farol paga 133 por mês com nove décimos do trabalho feito. O último décimo vale mais do que os nove anteriores.

```svg alt="Linha azul desce de 100 para 70 enquanto o trabalho movido vai de zero a quase 100%, e então cai de 70 para zero no desligamento. Uma linha tracejada mostra a queda reta que se costuma imaginar" legenda="A linha cheia é o que o antigo cobra quando 70% do custo é fixo. A tracejada é o que o painel de progresso faz imaginar. Quase toda a economia está na queda vertical do fim."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M50 204H372" stroke="#a9b7c6" stroke-width="2"/><path d="M50 54L350 99" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M350 99V204" stroke="#facc15" stroke-width="3" stroke-dasharray="6 6"/><path d="M50 54L350 204" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 6" fill="none"/><circle cx="350" cy="99" r="6" fill="#6aaeff"/><circle cx="350" cy="204" r="6" fill="#facc15"/><text x="42" y="59.0" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="362" y="104.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">70</text><text x="362" y="196" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0</text><text x="200" y="53.0" font-size="15" fill="#6aaeff" text-anchor="middle">o que o antigo cobra</text><text x="120" y="176" font-size="15" fill="#a9b7c6" text-anchor="middle">o que se imagina</text><text x="338" y="150" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">desligar</text><text x="50" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="350" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">trabalho movido</text></svg>
```

Isso muda o jeito de ordenar as ondas. Se quase tudo fosse variável, faria sentido mover primeiro a maior onda, para economizar cedo. Quando quase tudo é fixo, começar pela maior economiza pouco, e a ordem fica livre para outro critério: **comece pela onda que mais ensina**, enquanto errar custa barato. E trate a menor onda como o que ela é, a dona da economia inteira.

Muda também o painel de acompanhamento. "87% migrado" é verdade e não informa nada sobre dinheiro. Peça outra frase: "faltam três consumidores para desligar; o mais difícil é o relatório anual do jurídico".

## Três ondas confiáveis, um conjunto pouco confiável
A data de desligar é a data da **última** onda. Se cada uma das três tem 80% de chance de sair no prazo, e uma não depende da outra, a chance de as três saírem é $0{,}8^3 = 51\%$. Uma equipe pode ter razão ao dizer que cada onda está sob controle, e a direção também ao desconfiar da data final.

Com ondas que atrasam juntas, porque usam as mesmas pessoas, a conta muda. O mecanismo está em [aula:dependencia], e o efeito de juntar caminhos, em [aula:pert]. Para a folha de custos, a consequência é direta: use a data provável do **conjunto** e escreva quanto custa cada mês depois dela.

## O contrato transforma um mês em um ano
O exercício da primeira passada mostrou o degrau: sair no mês 13 custa um ano inteiro. Falta a pergunta mais comum na vida real. O prazo de aviso chega antes de você saber se vai dar tempo. O que fazer?

Suponha que a Farol precise avisar o fornecedor no mês 9 se renova por mais 12 meses. O plano é desligar no mês 12, e a equipe avalia assim as chances de atraso:

| Atraso depois do mês 12 | Chance |
|---|---|
| nenhum | 50% |
| 1 mês | 20% |
| 3 meses | 15% |
| 6 meses | 10% |
| 12 meses | 5% |

O atraso médio é $0{,}2 + 0{,}45 + 0{,}6 + 0{,}6 = 1{,}85$ mês. Renovar custa 1.200, com ou sem atraso. A outra saída é negociar **agora** o direito de continuar mês a mês, mais caro: 150 em vez de 100. O custo médio é $1{,}85 \times 150 = 278$.

::: teorema Quanto vale a pena pagar pelo mês avulso
Seja $D$ o atraso, no máximo 12 meses, e $m$ o preço do mês avulso. Em média, o avulso ganha da renovação anual quando $m\,\mathrm{E}[D] < 12\,o$, isto é, quando $m/o < 12/\mathrm{E}[D]$.
:::

A demonstração é a própria comparação das duas médias. O que surpreende é o tamanho da folga. Com atraso médio de 1,85, compensa pagar até $12/1{,}85 = 6{,}5$ vezes o preço normal pelo mês avulso. Equipes recusam esse contrato por parecer um abuso, e assinam a renovação por parecer desconto.

Dois cuidados. A média esconde o pior caso: com 12 meses de atraso, o avulso custa 1.800 e perde. Quem não aguenta esse susto pode negociar um teto. E o preço do avulso é negociado **antes** do aviso, enquanto o fornecedor ainda acha que você pode renovar. Depois, você precisa dele e ele sabe. Em [aula:tco], a seção sobre renovação mostra por que os concorrentes já foram embora nessa hora. Prazo, multa e renovação automática são leitura para o jurídico, com o contrato na mão.

## "Desligado" tem cinco degraus, e a conta só para no último
Uma equipe diz que desligou. Outra ainda recebe a fatura. As duas podem estar dizendo a verdade, porque a palavra cobre fases diferentes.

```svg alt="Cinco degraus que descem: sem entrada nova, sem cálculo, sem consulta, sem contrato, sem dados. Ao lado, a barra do custo que resta encolhe até zero" legenda="Desça a escada. A barra mostra, sem escala exata, o que o sistema ainda custa em cada degrau. Parar no segundo degrau e dizer que desligou deixa mais da metade da conta."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="22" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="90" y="43" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem entrada nova</text><rect x="272" y="28" width="106" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="36" y="64" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem cálculo</text><rect x="272" y="70" width="69" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="58" y="106" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="134" y="127" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem consulta</text><rect x="272" y="112" width="39" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="80" y="148" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="156" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem contrato</text><rect x="272" y="154" width="9" height="20" rx="4" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="102" y="190" width="152" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="178" y="211" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem dados</text><text x="272" y="211" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">zero</text><text x="272" y="250" font-size="15" fill="#facc15" text-anchor="start">o que ainda custa</text><text x="14" y="250" font-size="15" fill="#6aaeff" text-anchor="start">degrau</text></svg>
```

| Degrau | O que mudou | O que ainda custa |
|---|---|---|
| Sem entrada nova | Ninguém registra nada nele | Quase tudo |
| Sem cálculo | Só responde consultas | Máquina, licença, plantão |
| Sem consulta | O histórico foi levado para outro lugar | Contrato, segurança, auditoria |
| Sem contrato | Fornecedor avisado, conta encerrada | Guarda do histórico |
| Sem dados | Descarte feito e registrado | Nada |

Cada degrau tem dono, prova e data próprios. O quinto pode demorar anos, por dever de guarda, e não há problema nisso: arquivo guardado custa pouco. O problema é parar no segundo e comemorar.

A dissertação de Mendonça mostra o quarto degrau mandando no projeto. A equipe terceirizada tinha contrato até junho de 2008, sem previsão de verba para renovar [@mendonca2009, p. 84]. A migração prevista para oito meses levou dezoito [@mendonca2009, p. 101]. Ali, quem sabia trabalhar no antigo tinha data para ir embora, e o sistema não.

## O caminho de volta também vence
"Guardar o antigo para poder voltar" é o motivo mais citado e o menos conferido. A volta não é uma propriedade do sistema antigo. É uma propriedade dos **dados**. No dia do corte, os dois sabem o mesmo. Uma semana depois, o novo tem apólices, endereços e pagamentos que o antigo nunca viu. Voltar significa perder essa semana ou digitá-la de novo.

Na universidade estudada por Strobl, ninguém tinha construído um caminho de volta. Depois de alguns dias ou semanas com todo mundo usando o novo, retornar ficou, na prática, impossível, com o antigo intacto [@strobl2019, p. 78]. No aeroporto, a volta existia porque o novo escrevia também no antigo a cada mudança. Por isso custou o que custou.

Dá para pôr preço. Seja $p$ a chance de precisar voltar no próximo mês, $L$ a perda se não houver volta e $q$ a fração dessa perda que a volta ainda evita. Vale manter o antigo como reserva por mais um mês enquanto $p\,q\,L > o$. As três quantidades caem com o tempo: $p$, porque as falhas graves aparecem cedo; $q$, porque os dados se afastam. Com $o = 100$, $L = 4.000$ e $p = 5\%$, a reserva se paga enquanto $q$ passar de 50%. Sem escrita de volta, $q$ pode cair abaixo disso em poucas semanas.

Então a reserva tem duas versões honestas: **curta**, de dias ou poucas semanas, ou **viva**, com o novo alimentando o antigo e alguém ensaiando a volta. A versão comum, um antigo parado e pago por seis meses "por via das dúvidas", não é nenhuma das duas. Peça a data do último ensaio de retorno. Se não houve ensaio, o que se está pagando é arquivo, e arquivo tem preço de arquivo.

## As pessoas do antigo fazem três trabalhos
A folha tem uma linha para reter quem conhece o sistema antigo. O valor é pequeno, e o risco por trás dela, grande.

Na mesma universidade, boa parte da equipe do antigo foi treinada na tecnologia nova e posta no projeto. Ela continuou, ao mesmo tempo, mantendo o antigo e sendo a fonte de respostas sobre ele. Três trabalhos: desenvolver, manter, explicar. Só uma pessoa aguentou. As outras foram deixando a organização aos poucos, e o conhecimento foi junto. No aeroporto, quem mantinha o antigo entrou no projeto como consultoria interna, com tempo para explicar o que cada regra fazia e por que existia [@strobl2019, p. 100].

A comparação envolve dois projetos que diferem em muitas outras coisas, e não prova que o arranjo fez o resultado. Ela sugere três perguntas para a folha. Quem conhece o antigo tem **um** papel escrito na convivência, ou três sem escrever? O que acontece com essa pessoa no dia seguinte ao corte, e ela já sabe? Quem mais consegue responder às dúvidas se ela adoecer em março?

A segunda pergunta é a mais adiada. Pedir a alguém que ajude a encerrar o próprio trabalho, sem dizer o que vem depois, é injusto. E é um jeito eficiente de perder a única pessoa que sabia fazer isso bem.

## O gasto passado não vota
No mês 6, alguém dirá: "já gastamos 660, não dá para parar". Ou o contrário: "já gastamos 660, corta logo". As duas frases usam um número que nenhuma decisão muda. O que está em jogo é o próximo mês: 100 para continuar comparando, contra o valor do que ainda pode ser achado.

O argumento contábil também costuma aparecer: "o sistema antigo ainda não foi depreciado". O que resta no balanço não é dinheiro a sair, e desligar não o faz sair de novo. Pode haver efeito no resultado do ano, e a controladoria precisa saber cedo da data, porque a vida útil estimada do ativo muda. O tratamento está em [aula:depreciar].

# quebre
## O caso de negócio que esqueceu o sistema antigo
Em 2014, o ministério do interior britânico começou a trocar dois sistemas usados na fronteira. Um deles, criado em 1995, avisa quando alguém que está chegando aparece em uma lista de vigilância. O outro analisa os dados que as companhias enviam antes da viagem. A troca acabaria em março de 2019.

O caso de negócio de outubro de 2014 estimava 189 milhões de libras para construir os sistemas novos. E, segundo a auditoria britânica, **não trazia nenhuma informação** sobre o custo de operar os novos nem sobre o de continuar rodando os antigos. Nos anos seguintes, as revisões trataram o assunto de formas diferentes; algumas deixaram os antigos inteiramente de fora [@nao2020, p. 22].

Em março de 2019, só um dos três sistemas planejados estava funcionando. O programa foi replanejado para 2022. A conta da travessia apareceu: **145 milhões** para manter os antigos de 2019-20 a 2021-22. Descontado o que se deixou de gastar, o atraso custou, pela estimativa do ministério, 173 milhões [@nao2020, p. 29].

```svg alt="Barras do custo anual dos sistemas antigos de 2014-15 a 2029-30: 77 no primeiro ano, cerca de 45 perto de 2019, 145 somados nos três anos de atraso e 143 somados nos oito anos seguintes, terminando em 13 por ano" legenda="Cada barra é um ano. Azul: até a data original. Amarelo: os três anos de atraso, 145 somados. Roxo: depois do novo fim, 143 somados, porque um dos antigos continua. Elaboração desta aula com a figura 9 da auditoria."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M24 200H384" stroke="#a9b7c6" stroke-width="2"/><rect x="28.0" y="65.2" width="17" height="134.8" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="50.2" y="98.5" width="17" height="101.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="72.4" y="124.8" width="17" height="75.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="94.6" y="126.5" width="17" height="73.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="116.8" y="128.2" width="17" height="71.8" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="139.0" y="121.2" width="17" height="78.8" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="161.2" y="109.0" width="17" height="91.0" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="183.4" y="116.0" width="17" height="84.0" rx="2" fill="#3b3213" stroke="#facc15" stroke-width="2"/><rect x="205.6" y="117.8" width="17" height="82.2" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="227.8" y="168.5" width="17" height="31.5" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="250.0" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="272.2" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="294.4" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="316.6" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="338.8" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><rect x="361.0" y="177.2" width="17" height="22.8" rx="2" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="36.5" y="58" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">77</text><text x="324.59999999999997" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">13</text><text x="80" y="222" font-size="15" fill="#6aaeff" text-anchor="middle">previsto</text><text x="172" y="222" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">145</text><text x="294" y="222" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">143</text><text x="80" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">até 2019</text><text x="172" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">atraso</text><text x="294" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">depois do fim</text><text x="384" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">Antigos: milhões de libras por ano</text></svg>
```

Some a figura inteira, de 2014-15 a 2029-30. Construir os novos: 311 milhões. Operá-los: 153. Manter os antigos: **549**, mais da metade do total [@nao2020, p. 33]. A linha que faltava no caso de negócio era a maior de todas.

Olhe também para a direita do gráfico. Depois de 2022, um dos antigos continua lá, a 13 milhões por ano, porque a peça que o substituiria foi para outro programa. São 143 milhões previstos entre 2022-23 e 2029-30, quase o mesmo que os 153 dos novos [@nao2020, p. 32]. Um programa pode terminar no prazo revisto e deixar a convivência ligada, com outro nome no organograma.

Uma leitura justa inclui o número que defende o programa. O ministério estimou que parar tudo em 2019 e ficar com os antigos sairia por 1.150 milhões no mesmo período, contra 1.013 [@nao2020, p. 32]. Mesmo atrasada e mal contada, a troca ainda parecia melhor que a desistência. A auditoria avisa que não verificou esses dados. O erro de 2014 não foi trocar. Foi aprovar sem saber o preço.

## O plano que mostrava só o que ia nascer
O caso da fronteira esqueceu o antigo na planilha. É comum esquecê-lo também no cronograma. No projeto da seguradora, o plano de nove entregas listava apenas funções do sistema **novo**. Não dizia o que mudava nos sistemas em volta. O exemplo que Strobl dá é o desligamento: se uma entrega tornasse dispensável uma parte do antigo, ninguém veria isso no plano [@strobl2019, p. 35].

O efeito é previsível. O que não está no plano não tem esforço estimado, não tem dono e não atrasa, porque nunca foi prometido. O desligamento some sem que alguém o cancele.

O conserto custa uma coluna. Ao lado de "o que entra no ar", escreva **"o que sai do ar"**. Uma entrega que não tira nada do antigo pode ser ótima. Três entregas seguidas com a coluna vazia dizem que o projeto mudou de assunto: deixou de ser troca e virou construção.

Há um motivo político para a coluna faltar. Projetos aprovados com a promessa de um sistema melhor vendem funções, e desligar não é função. Os dois projetos de Strobl que sofreram mais tinham sido apresentados assim. O que correu melhor foi apresentado, desde o primeiro dia, como migração, com a regra de não acrescentar nada que não fosse inevitável [@strobl2019, p. 101]. Dizer o nome certo do projeto já é parte da conta.

## A economia de 46% que virou 12% porque um ficou
O mesmo ministério tinha outro projeto: um sistema novo no lugar de dois, usados pela polícia. Um guarda registros criminais desde 1974. O outro reúne informações de inteligência. Desligar os dois traria, pela previsão de 2016, uma economia de 46% ao ano.

O projeto atrasou, o dinheiro encurtou, e em 2020 um dos dois saiu do escopo. Ele continua ligado. A nova conta: 30 milhões por ano, no lugar de 34. A economia caiu para **12%** [@nao2021, p. 26].

O teorema do último pedaço está inteiro aqui. A equipe não ficou com metade do benefício por entregar metade do trabalho. Ficou com um quarto. Ponha os 12% na tabela da parte sobre previsão: a essa taxa, cada mês a mais de convivência adia a volta em mais de oito.

E há quem pague sem ter decidido. O programa recupera cerca de 97% do custo da polícia e de outros usuários. Como a manutenção dos antigos entra na mesma cobrança, cada atraso aparece direto no orçamento das forças policiais [@nao2021, p. 26]. Quem dirige o projeto e quem financia a convivência são grupos diferentes. O primeiro sente o prazo. O segundo sente a fatura.

## A travessia comeu a economia
No relatório do GAO, o maior dos projetos concluídos que esperavam economizar era a saída de um mainframe no departamento de habitação dos Estados Unidos. Prometia 48,16 milhões de dólares. O custo anual **caiu mesmo** depois da migração. Ainda assim, em março de 2026, os responsáveis disseram que não houve nem haverá economia em relação ao ponto de partida: a mudança para a nuvem saiu mais cara, e os custos de transição também cresceram [@gao2026, p. 15].

As duas frases são verdadeiras ao mesmo tempo. "O novo é mais barato" e "a troca não economizou" não se contradizem. A primeira olha o mês depois do corte. A segunda soma o caminho. Quando alguém disser só a primeira, peça a segunda.

O relatório não separa quanto desse custo foi convivência e quanto foi obra. É a lacuna mais comum nas fontes desta aula: quase ninguém publica a linha.

## A última milha não tem plateia
Por que o fim demora? Strobl acompanhou a troca do sistema de uma universidade e viu a resposta de dentro. O projeto tinha um grande marco: pôr no ar, no começo do ano letivo, a parte que substituía o coração do antigo. Deu certo. A equipe provou o que precisava provar.

Foi então que o desligamento parou. O marco levou embora a atenção da direção. As versões seguintes quase imediatamente trocaram de assunto: em vez de substituir o que restava do antigo, entregaram funções novas. Os benefícios que todos veem, como a tela melhor, já tinham chegado. O que faltava, o custo menor de operação, só chega quando o sistema é **completamente** desligado, e interessa a quem fala mais baixo na reunião. Strobl chama o trecho de última milha e compara o que sobra a brasas depois de um incêndio, que podem acender de novo onde ninguém espera [@strobl2019, p. 77].

Repare que ninguém errou. Cada decisão de priorizar uma função nova era razoável naquela semana. A soma delas é um sistema que não morre. É o mesmo desenho da fila em que o urgente passa sempre à frente, com um agravante: aqui, o item que fica para trás cobra aluguel.

::: exemplo Três frases que anunciam uma convivência sem fim
**"Isso a gente desliga depois."** Falta o nome e o mês.

**"Só tem duas pessoas usando."** Então duas pessoas custam a mensalidade inteira. Vale ir falar com elas.

**"Deixa ligado, é só consulta."** Pode ser uma decisão boa. Vira problema quando não tem preço, prazo e responsável pela renovação.
:::

## Como o Brasil desligou uma declaração de importação
Um sistema federal registra as importações brasileiras desde 1997 [@fazcomex2026]. A troca por uma declaração única, em um portal novo, trouxe o problema desta aula em escala nacional: empresas, despachantes, a Receita Federal e mais de uma dezena de órgãos que precisam autorizar produtos. Cortar tudo em um dia pararia portos.

O governo publicou um cronograma de **desligamento**, e não só de ligamento. O documento oficial, lido em 28 de dezembro de 2026, lista dez datas, de 17 de novembro de 2025 a 10 de dezembro de 2026. Cada uma diz que operações deixam de poder usar o caminho antigo, por tipo de regime, por meio de transporte e por órgão. Nove aparecem com a marca "já desligado" [@siscomex2026].

Três escolhas merecem ser copiadas.

**A unidade da onda é a operação, e não a tela.** O importador descobre se a operação *dele* mudou. Um plano dito em módulos de sistema serviria só a quem programa.

**As exceções estão escritas.** O documento traz uma coluna de casos em que ainda não é possível usar o novo, com 17 itens nas primeiras datas: transporte terrestre, carga especial, operações amparadas por processo judicial. Elas encolhem de uma data para a outra. É a lista de consumidores que falta desligar, à vista de todos.

**A última linha é uma vassoura.** Em 10 de dezembro entram os casos difíceis e, no fim, "todas as demais operações" que ainda não foram desligadas. O resto tem data mesmo sem ter nome.

O cronograma também se mexeu. A carga a granel, prevista para 31 de agosto, foi adiada para 11 de outubro, com o motivo de dar tempo de adaptação a quem participa da operação [@fazcomex2026]. Uma onda escorregou e as outras seguiram. É para isso que existem ondas.

O que não sabemos: quanto custou manter os dois, para o governo e para as empresas. Não encontramos esse valor publicado. Também não sabemos se todas as operações saíram na última data; o documento que lemos ainda não trazia essa confirmação.

## O sistema antigo fica enquanto for opcional
O Reino Unido fez uma troca parecida na alfândega. O antigo tinha mais de 30 anos. Em 2018, a auditoria registrou o plano de rodar os dois em paralelo, para não deixar ninguém sem caminho, e um receio do próprio órgão: com a porta antiga aberta, algumas empresas escolheriam continuar nela por mais tempo que o necessário, e isso atrasaria o fim [@nao2018, p. 19].

O plano previa o novo em plena operação em janeiro de 2019. O antigo foi totalmente desativado em **dezembro de 2024**. O órgão defende a convivência: ela deixou cada empresa planejar a mudança no seu ritmo e reduziu a perturbação no comércio. Reconhece, ao mesmo tempo, que os custos subiram, entre outros motivos, pelo apoio extra a quem migrava [@hmrc2025].

Seria injusto pôr os seis anos na conta da porta aberta. No meio do caminho houve a saída da União Europeia, uma pandemia e mudança de escopo. O que o caso mostra é o mecanismo, descrito antes de acontecer: **para quem usa, mudar custa hoje e ficar não custa nada.** Quem paga a convivência é outro. Enquanto for assim, a data é uma sugestão. Avisos ajudam; o que decide é a porta fechar para um grupo de cada vez, como no cronograma brasileiro.

## Um país inteiro em convivência, com data na Constituição
Uma convivência que toca quase toda empresa do Brasil começou em 2026, e não é de software. A Emenda Constitucional 132 troca tributos sobre o consumo por um novo desenho, e mantém o velho e o novo juntos por sete anos [@ec132, arts. 125 a 129 do ADCT].

```svg alt="Barras de 2026 a 2033 com a parte mantida das alíquotas de ICMS e ISS: dez décimos até 2028, depois nove, oito, sete e seis, e fim em 2033. Embaixo, as fases teste, primeira onda, divisão e corte" legenda="Leia como um plano de migração: testar em 2026, tirar uma parte em 2027, dividir de 2029 a 2032 e cortar em 2033. Os nomes das fases são desta aula; as proporções estão na Emenda 132."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M20 176H384" stroke="#a9b7c6" stroke-width="2"/><rect x="24" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="42" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="42" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’26</text><rect x="69" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="87" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="87" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’27</text><rect x="114" y="66" width="36" height="110" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="132" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10/10</text><text x="132" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’28</text><rect x="159" y="77" width="36" height="99" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="69" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9/10</text><text x="177" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’29</text><rect x="204" y="88" width="36" height="88" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="222" y="80" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">8/10</text><text x="222" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’30</text><rect x="249" y="99" width="36" height="77" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="267" y="91" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7/10</text><text x="267" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’31</text><rect x="294" y="110" width="36" height="66" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="312" y="102" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">6/10</text><text x="312" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’32</text><text x="357" y="168" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">fim</text><text x="357" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">’33</text><path d="M24 208H60" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><text x="42.0" y="230" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">teste</text><path d="M69 208H150" stroke="#f472b6" stroke-width="5" stroke-linecap="round"/><text x="109.5" y="230" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">1ª onda</text><path d="M159 208H330" stroke="#c084fc" stroke-width="5" stroke-linecap="round"/><text x="244.5" y="230" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">divisão</text><path d="M339 208H375" stroke="#34d399" stroke-width="5" stroke-linecap="round"/><text x="357.0" y="230" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">corte</text><text x="200" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">ICMS e ISS: parte da alíquota mantida</text></svg>
```

O texto pode ser lido como um plano de migração. Em **2026**, os tributos novos são cobrados com alíquotas de teste, 0,9% e 0,1%, e o valor é compensado com os antigos: é a fase de comparar. Em **2027**, uma parte dos antigos acaba: é a primeira onda. De **2029 a 2032**, ICMS e ISS caem para nove, oito, sete e seis décimos das alíquotas: é a fase de dividir. Em **2033**, são extintos [@ec132].

Duas coisas distinguem esse plano do da Farol. A data final não depende de alguém se lembrar: está na Constituição, e adiar exige outra emenda. E o custo de rodar os dois mundos cai sobre quem não desenhou a transição. Toda empresa que vende precisa calcular, declarar e guardar prova nos dois regimes durante anos. Procuramos um estudo independente que medisse esse custo e não encontramos nesta busca; os números que circulam são de consultorias e de vendedores de sistema. Se a sua empresa está nessa travessia, ela merece uma folha própria, feita com quem cuida da contabilidade. Esta aula explica o desenho, e não a sua obrigação fiscal.

## Quando o antigo é uma pessoa sendo cuidada
A palavra "legado" facilita esquecer que alguém depende dele. O fechamento dos hospitais psiquiátricos no Reino Unido devolve o peso.

A passagem é, no geral, considerada um sucesso. Esvaziou instituições onde tinham vivido cerca de 100 mil pessoas [@health2015, p. 3]. Mas três previsões de planilha falharam. O ímpeto era dos anos 1960, e os fechamentos só começaram nos 1980. O dinheiro da venda dos prédios raramente chegou no prazo. E, no total, **não houve redução de gasto**, porque o cuidado melhor na comunidade muitas vezes custava mais. Análises posteriores apontaram ainda efeitos que ninguém queria, entre eles maior mortalidade em alguns grupos [@health2015, p. 10].

O mesmo relatório simulou a conta para mudanças futuras. No cenário central, a convivência custaria 2,5 bilhões de libras por ano durante quatro anos e seria recuperada em 13. No melhor, em quatro anos. No pior, **nunca** [@health2015, p. 36]. Os autores chamam a simulação de altamente especulativa. E dizem que nem o pior caso encerra a discussão: a mudança pode valer pela qualidade.

O caso ensina duas coisas que servem à tecnologia. Uma troca pode ser certa e não economizar; nesse caso, diga isso na primeira página e não prometa a economia. E fechar cedo para cumprir a planilha transfere o custo para quem tem menos voz.

## O custo que não tem fatura
Quem trabalha nos dois mundos paga em atenção. Lacey Colligan e colegas acompanharam 74 enfermeiras e enfermeiros de pediatria enquanto o hospital saía de um arranjo misto, parte eletrônico e parte papel, para um prontuário único. A carga mental subiu de forma importante no primeiro e no quinto plantão depois da virada e recuou depois, em ritmos diferentes para cada pessoa. O grupo recomenda apoio por mais tempo para quem precisar, no lugar de um treinamento igual para todos [@colligan2015]. O estudo mede a chegada do novo, e não a convivência em si. Mesmo assim, traz um dado útil para o plano: a pior semana é a primeira, e nela não dá para pedir que as mesmas pessoas também confiram diferenças.

E o antigo volta por baixo da porta. Jason Saleem e colegas ouviram 20 pessoas em um hospital de veteranos dos Estados Unidos, com prontuário eletrônico **totalmente** implantado. Acharam onze categorias de uso de papel, por motivos como eficiência, memória, confiança e segurança. Em alguns casos, o papel ajudava. Em outros, abria lacunas no registro e caminhos para erro [@saleem2009]. Um sistema desligado pode continuar vivo em planilhas e cadernos. Antes de chamar isso de resistência, pergunte o que o papel faz que o novo não faz. Dos dois estudos, lemos só o resumo.

## Para encerrar, às vezes é preciso reforçar
O conselho mais comum para matar um sistema é deixá-lo minguar: cortar verba, tirar gente, parar de corrigir. Mohammad Mehrizi, Joan Rodon Modol e Milad Zafar Nezhad estudaram quatro empresas de software que aposentaram os próprios produtos, com 49 entrevistas e documentos, e encontraram um caminho menos óbvio [@mehrizi2019, p. 146-147].

Na menor, com uma dezena de clientes, minguar funcionou. Nas outras três, com muitos clientes ou muitas peças ligadas umas às outras, houve uma fase em que o antigo recebeu **mais** investimento. Foi melhorado para aguentar até o novo ficar pronto. E houve outra, de passagem, em que as pessoas mais experientes precisaram aprender **mais** sobre ele, para construir a ponte dos dados. Sem isso, o cliente voltava para o produto velho [@mehrizi2019, p. 155].

::: debate Cortar o antigo acelera o fim?
**Acelera.** Sem verba, ninguém constrói mais nada em cima dele, e a pressão para sair cresce. Strobl observa que muitas aposentadorias começam assim, sem decisão explícita: corta-se o orçamento ou mudam-se as pessoas de lugar [@strobl2019, p. 5].

**Atrasa ou quebra.** Mehrizi e colegas chamam de abandono prematuro o corte feito enquanto há compromissos e dependências. Quem conhecia o sistema vai embora, e é essa pessoa que sabe tirar os dados dele [@mehrizi2019, p. 155].

**Onde cada um tem razão.** Conte dependências. Com poucas, minguar é barato. Com muitas, corte o que **aumenta** o antigo, como função nova e cliente novo, e proteja o que o **esvazia**: quem conhece, quem extrai, quem corrige o que impede a saída. As duas coisas cabem no mesmo orçamento, em linhas separadas.
:::

São quatro empresas do mesmo mercado, vistas pelo lado de quem vende o software. As autoras e os autores avisam que o lado de quem usa pode funcionar de outro jeito [@mehrizi2019, p. 162].

## Quando a convivência é a escolha errada
**Quando os dois não podem coexistir.** Se um número só pode ser emitido por um sistema, ou se um saldo não pode existir em dois lugares, a convivência cria o erro que deveria evitar. Prefira congelar, copiar e cortar.

**Quando dá para repetir o passado.** Se a comparação pode ser feita com dados de meses fechados, boa parte da convivência é dispensável.

**Quando o antigo é o risco.** Sistema sem suporte, com falha de segurança conhecida, cobra um preço que não está na mensalidade. Em janeiro de 2021, uma perda de dados atingiu 112.697 registros de pessoas no sistema policial britânico que esperava substituição, e a tecnologia velha dificultou a recuperação [@nao2021, p. 8].

**Quando ninguém vai olhar as diferenças.** Comparar sem quem analise é pagar dois sistemas para produzir uma lista que ninguém lê.

# agora
## A folha do desligamento, em uma página
Esta folha cabe em qualquer plano de troca. Está preenchida com o caso da Farol, no mês 6. Os valores são inventados, em milhares de reais.

| Campo | Resposta |
|---|---|
| Por que os dois estão ligados? | Comparar cálculo. Não é volta, não é arquivo. |
| O que ainda falta ver? | Causa de 12 diferenças em 1.000; reajuste anual |
| Como ver sem esperar? | Rodar o reajuste do ano passado nos dois, até dia 20 |
| Quem ainda usa o antigo? | Consultas do jurídico; relatório do órgão regulador |
| Quanto custa cada mês a mais? | 100, e a volta anda 2,5 meses |
| Regra para desligar | Dois fechamentos seguidos sem diferença acima de 5 reais |
| Data | 31 de agosto; se falhar, 30 de setembro em modo consulta |
| Quem assina | Iolanda, pela operação; Renata, pela direção |
| Aviso ao fornecedor | Até 31 de maio, com opção de mês avulso |
| Último degrau previsto | Sem contrato em 30 de setembro; dados guardados até o prazo do jurídico |

Duas linhas costumam ficar vazias na primeira tentativa: "o que ainda falta ver" e "regra para desligar". Se ficarem, a convivência ainda não tem motivo. Tem hábito.

## Uma hora para começar, na segunda-feira
1. **Dez minutos.** Peça a finanças a lista de contratos de sistemas que foram "substituídos" nos últimos dois anos. Marque os que ainda têm fatura.
2. **Dez minutos.** Escolha um. Escreva em qual dos cinco degraus ele parou.
3. **Vinte minutos.** Procure quem entrou nele no último mês. Fale com uma dessas pessoas: "o que você faz aqui que não consegue fazer no outro?".
4. **Dez minutos.** Escreva o preço de cada mês, com a regra do teorema: é a mensalidade do antigo, inteira.
5. **Dez minutos.** Proponha uma data e um nome. Mande para quem paga, com cópia para quem usa.

Antes de desligar por ausência de uso, espere passar um fechamento de mês e pergunte sobre o do ano. Ninguém acessou no último mês não quer dizer que ninguém vai precisar em janeiro.

## Uma conversa com quem não quer sair
A última pessoa a usar o antigo costuma receber três e-mails com ameaça de corte. Uma conversa de vinte minutos rende mais. Este é um roteiro, com pessoas fictícias: Davi cuida da troca, e Célia, do jurídico, ainda abre o sistema toda semana.

**Davi:** "Célia, vi que você usa o antigo às quintas. Posso ver com você o que faz lá?"

**Célia:** "Busco apólices encerradas. O juiz pede a versão que valia no dia do acidente. No novo só aparece a última."

**Davi:** "Então falta ver a apólice como ela era em uma data. Quantas vezes por mês?"

**Célia:** "Umas doze. E não posso errar a data."

**Davi:** "Hoje essas doze consultas custam cem mil por mês, porque o sistema inteiro fica de pé por elas. Se eu levar o histórico com as datas para uma consulta separada, e você conferir vinte casos já julgados, isso resolve?"

**Célia:** "Se os vinte baterem, resolve. Mas eu quero o antigo ligado até terminar a conferência."

**Davi:** "Combinado. Vinte casos, até dia 15. Fechou, você assina a saída."

O que fez a conversa andar: ele perguntou antes de avisar, descobriu uma necessidade que o projeto não tinha visto, disse o preço sem acusar e deixou com ela o critério de aceite. Célia não estava resistindo. Estava cumprindo um prazo judicial com a ferramenta que funcionava.

## Se você é a equipe inteira
Em um negócio pequeno, a convivência é uma planilha e um aplicativo, ou duas maquininhas de cartão. As mesmas regras valem, menores. Escolha **uma** data em que o caderno antigo para de receber anotação. Antes dela, refaça no novo o último mês fechado e compare o total. Marque no calendário o dia de cancelar a assinatura velha, com lembrete uma semana antes. E escreva em um papel onde o histórico ficou guardado. São quatro linhas, e a terceira é a que mais gente esquece.

## Exercícios
::: exercicio 1. O mês da volta
Um sistema de reservas custa 80 por mês. O novo custa 50. A migração custa 240. O plano prevê 4 meses com os dois. Em que mês o gasto volta? E se forem 5?
:::
::: solucao
A economia é 30. A dívida no mês 4 é $240 + 4 \times 50 = 440$. São $440/30 = 14{,}7$ meses, e a volta cai no instante $18{,}7$, isto é, no mês 19. Com 5 meses, $240+250=490$, mais $16{,}3$: instante $21{,}3$, mês 22. A diferença entre os instantes é $80/30 = 2{,}67$, como diz o teorema.
:::

::: exercicio 2. Dois jeitos de economizar
No caso anterior, o fornecedor do novo oferece 10% de desconto durante a convivência. O do antigo oferece 10% de desconto no mesmo período. Qual vale mais? E se a dúvida for apenas "ficamos mais um mês"?
:::
::: solucao
Em 4 meses, o desconto do novo vale $4 \times 5 = 20$, e o do antigo, $4 \times 8 = 32$. O antigo é maior, e o desconto sobre ele vale mais. Para "mais um mês", o desconto do novo é irrelevante, porque ele será pago com ou sem convivência: o preço do mês é a mensalidade do antigo, 80 sem desconto e 72 com.
:::

::: exercicio 3. A derivada na mão
No modelo da regra de parada, um consultor diz que, se o antigo for **duas vezes** mais caro, a convivência deve ser cortada pela **metade**. Está certo?
:::
::: solucao
Não. $T^{*} = \frac{1}{b}\ln\frac{abd}{o}$. Dobrar $o$ **subtrai** $\frac{\ln 2}{b}$ da data, seja ela qual for. Na Farol, são $0{,}69/0{,}35 = 2$ meses: de 6,1 para 4,1. A relação é com o logaritmo, e por isso os custos precisam mudar muito para mexer pouco na data. O ritmo $b$ divide tudo e mexe muito. É mais um motivo para investir em comparar depressa.
:::

::: exercicio 4. A ordem das ondas
O antigo custa 100, com fração fixa $f$. Há duas ondas: uma leva 80% do trabalho, a outra, 20%. Cada uma demora 4 meses. Calcule quanto se economiza no antigo durante os meses 5 a 8 em cada ordem, com $f=0{,}2$ e com $f=0{,}8$.
:::
::: solucao
Nos meses 5 a 8, só a primeira onda saiu. A economia mensal é $(1-f)\times x \times 100$.

Com $f = 0{,}2$: a maior primeiro economiza 64 por mês, 256 em quatro meses; a menor primeiro, 16 por mês, 64 no total. A diferença é 192.

Com $f = 0{,}8$: 16 por mês contra 4. São 64 e 16, e a diferença cai para 48.

Quando quase tudo é fixo, a ordem vale pouco dinheiro. Se a onda pequena ensinar a fazer a grande sem erro, 48 é um preço baixo.
:::

::: exercicio 5. O mês avulso
Com as chances de atraso da tabela do contrato, qual é o maior preço mensal avulso que ainda ganha da renovação anual de 1.200, em média? A direção não aceita gastar mais de 1.500 em nenhum caso. O que muda?
:::
::: solucao
Em média: $1.200/1{,}85 = 649$ por mês. Com a restrição do pior caso, 12 meses avulsos precisam custar até 1.500, e o preço cai para 125. São perguntas diferentes: a primeira supõe que a empresa aguenta o azar. Uma terceira saída atende às duas: avulso a 150 com teto de 1.500 no contrato. Peça o teto antes de discutir o preço.
:::

::: exercicio 6. Leia a tabela da fronteira
Use os totais publicados: construir 311, operar os novos 153, manter os antigos 549, parar tudo 1.150. (a) Que fração do gasto total é o antigo? (b) Quanto o programa economiza diante de parar? (c) Dê dois motivos para desconfiar do item (b).
:::
::: solucao
(a) O total é $311+153+549 = 1.013$, e $549/1.013 = 54\%$. (b) $1.150 - 1.013 = 137$ milhões, em 16 anos. (c) A hipótese de parar supõe que o gasto com os antigos voltaria ao nível de 2014-15, quase o dobro do que vinha sendo gasto; se ele ficasse em 50 por ano, a vantagem sumiria. E os dados são estimativas do próprio ministério, que a auditoria declara não ter verificado. Há um terceiro: nenhum dos valores está descontado, e a economia mora nos anos finais.
:::

::: exercicio 7. Prove que o modo consulta tem um limite
O antigo completo custa $o$. Em modo consulta, custa $c < o$, mas a comparação encontra diferenças com ritmo menor, $b_c < b$. Mostre em que condição vale a pena passar para o modo consulta no instante $T$, se a comparação ainda deve encontrar valor.
:::
::: solucao
No instante $T$ restam $r = a e^{-bT}$ diferenças. Em um intervalo pequeno, o modo completo rende $r\,b\,d - o$ e o modo consulta, $r\,b_c\,d - c$. A consulta é melhor quando
$$ r\,d\,(b - b_c) < o - c $$
O lado esquerdo cai com o tempo, porque $r$ cai. Portanto existe, no máximo, uma troca, e sempre na mesma direção: primeiro completo, depois consulta. Isso confirma a ordem dos degraus. Se $b_c = 0$, a consulta só se justifica por outro motivo, como responder a quem pede histórico, porque ela não encontra nada.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 8. Questão de qualificação: o prontuário da Rede Ipê
A Rede Ipê tem nove clínicas e é fictícia. Trocou o prontuário eletrônico e está no mês 10 de uma convivência prevista para 6. Seis clínicas usam só o novo. Três ainda registram nos dois.

**Os fatos.** O antigo custa 90 mil por mês, e o fornecedor diz que o preço não muda com o número de clínicas. O novo custa 70. O contrato do antigo renova por 12 meses em 25 dias. Na comparação, 3 em cada 1.000 prescrições diferem. Quase todas são doses de crianças, e todas estão nas três clínicas que faltam. A causa é desconhecida. Quem trabalha na enfermagem dessas clínicas digita duas vezes e calcula 80 minutos por plantão.

**As pessoas.** O diretor financeiro quer desligar agora: "seis clínicas já provaram". A coordenadora de enfermagem quer desligar agora também, por outro motivo: "vamos errar de cansaço". O médico responsável pela pediatria recusa. O fornecedor do antigo oferece modo consulta por 25 mil, sem fidelidade, e mês avulso completo por 160 mil.

Escreva a recomendação em até uma página, com a decisão, a data, o custo e o que faria você mudar de ideia.
:::
::: solucao
**O que os dados dizem.** O argumento "seis clínicas provaram" é fraco: as diferenças estão onde há crianças, e as seis podem atender poucas. É amostra que não contém o caso difícil. O custo fixo é total, então seis clínicas fora não economizaram nada: o antigo ainda cobra 90. A economia do projeto é de 20 em 90, 22%, e cada mês junto adia a volta em 4,5. Ela já não justifica a troca sozinha. A renovação custaria $12 \times 90 = 1.080$ mil.

**Uma resposta defensável.** Não renovar. Contratar o avulso completo por um mês, 160 mil, só para as três clínicas. Nesse mês, repetir nos dois sistemas as prescrições infantis do último ano, sem digitação dupla de ninguém, com farmácia e pediatria classificando cada diferença. Enquanto isso, uma segunda pessoa confere à mão toda dose infantil. Se a causa for achada e corrigida, passar ao modo consulta por 25. Custo provável: 160 mais três meses de 25, ou 235 mil, contra 1.080.

**Outra resposta defensável.** Passar as três clínicas para o modo consulta já, com conferência humana de toda dose infantil, e procurar a causa no histórico. Custa menos e acaba com a digitação dupla amanhã. Depende de a causa estar em prescrições passadas. Se estiver no cálculo de novas doses, a consulta não mostra.

**Respostas que não passam.** Desligar tudo com causa desconhecida em dose de criança: a economia de um mês não paga o dano possível, e a decisão transfere o risco a quem não está na reunião. Renovar por 12 meses "para garantir": compra tempo sem dizer o que será visto. Manter a digitação dupla "por mais algumas semanas": usa o cansaço de quem cuida como ferramenta de teste.

**Critérios de correção.** Usou o custo do mês certo (o do antigo, ou o avulso que o substitui)? Viu que a amostra das seis clínicas não responde à dúvida? Tratou os 80 minutos como custo e como risco? Separou comparar de guardar? Deu data, nome e regra de parada? Disse o que mudaria a decisão? Uma recomendação de adiar também pode ter nota máxima se responder às seis.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto tempo passa entre o último uso relevante de um sistema substituído e a última fatura dele, e o que explica a diferença?

**Método.** Estudo de casos múltiplos em uma organização ou em órgãos públicos com contratos abertos. Escolha de 8 a 12 sistemas substituídos nos últimos cinco anos. Para cada um, levante quatro datas: entrada do novo, último registro no antigo, último acesso e último pagamento. Entreviste quem pagava, quem usava e quem decidiu.

**Dado.** Contratos e aditivos, registros de acesso, atas. No setor público brasileiro, parte disso pode ser pedida pela lei de acesso à informação.

**Ameaças à validade.** Sistemas que nunca foram desligados precisam entrar, ou o estudo só verá os sucessos. Datas de acesso podem incluir robôs. Quem decidiu tende a lembrar motivos melhores do que os da época; compare com a ata.

**O que já seria uma contribuição.** Uma tabela com as quatro datas de dez sistemas. Não encontramos nenhuma publicada.

# lembrar
## O que está firme e o que é aposta
**Firme**, porque é aritmética: cada mês junto adia a volta em $1/s$ meses; o mês a mais custa o antigo inteiro; a parte fixa só sai no fim.

**Razoável**, porque casos independentes apontam para o mesmo lado: a convivência fica fora do caso de negócio, o fim demora mais que o começo e quem paga nem sempre é quem decide.

**Aposta**, porque ninguém mediu bem: qual é a duração certa, se conviver reduz falhas o bastante para se pagar e qual é o melhor jeito de encerrar.

## O que ainda se discute
::: debate Dizer a data em público ajuda?
**Ajuda.** Sem data, ficar não custa nada a quem usa. O cronograma brasileiro de importação e a emenda tributária têm em comum uma data que todos conhecem e que é difícil mudar em silêncio.

**Atrapalha.** Data fixa empurra a equipe a desligar com diferença aberta. A pressão de prazo aparece em boa parte dos fracassos contados em [aula:atrasocusto] e [aula:dod].

**Um caminho do meio.** Publique a data **e** a regra que a adia, antes de precisar dela. "31 de agosto, se houver dois fechamentos limpos." Assim, adiar vira aplicação de uma regra, e não derrota de alguém.
:::

A medicina estuda o encerramento de práticas com mais rigor do que a tecnologia. Uma revisão de 2025 reuniu 140 ensaios sorteados que tentavam reduzir cuidados de pouco valor na atenção primária. Ensinar os profissionais **e** mostrar a cada um os próprios números reduziu o uso, com certeza moderada: razão de chances de 0,73, com intervalo de 0,63 a 0,84. Cada medida sozinha teve efeito menor e mais incerto [@raudasoja2025]. Parar de prescrever não é desligar um servidor. A pista, que é inferência desta aula, serve para testar: avisar que o sistema vai acabar talvez funcione menos do que mostrar a cada área quanto ela, em particular, ainda o mantém ligado.

## Problemas em aberto, e como investigar
::: aberto Qual é a duração certa?
**Pergunta.** Projetos com convivência mais longa têm menos falhas depois do corte, comparados a projetos parecidos? **Método.** Registro de projetos com duração planejada, duração real, diferenças achadas por mês e incidentes nos seis meses seguintes. **Ameaça.** Projetos arriscados convivem mais **e** falham mais, o que faria a convivência parecer culpada. É preciso registrar o risco antes da decisão. **Mudaria a conclusão:** curvas de descoberta que não caem com o tempo, porque a regra de parada desta aula depende dessa queda.
:::

::: aberto Por que o último pedaço não sai?
**Pergunta.** O fim atrasa por dificuldade técnica, por falta de prioridade ou porque alguém prefere que fique? O assunto está em movimento: Magne Jørgensen publicou em 2026 um texto cujo título pergunta por que é tão difícil desativar sistemas legados [@jorgensen2026]. Não conseguimos abri-lo e não sabemos o que conclui. **Método.** Acompanhar desligamentos em andamento, com entrevista mensal sobre o que impediu o próximo passo. **Ameaça.** Perguntar todo mês já é uma cobrança, e pode acelerar o que se quer medir.
:::

::: aberto Quanto custa a quem usa?
**Pergunta.** Quantas horas e quantos erros a digitação dupla e a alternância de telas acrescentam? **Método.** Medida antes, durante e depois, com escala de carga mental e contagem de retrabalho, como no estudo da pediatria, estendida até o desligamento. **Ameaça.** A chegada do novo e a convivência acontecem juntas; separar as duas pede áreas que entraram em momentos diferentes.
:::

## O que faria esta aula mudar de ideia
Um conjunto de projetos em que a convivência foi curta por decisão, e não por sorte, com o mesmo número de falhas dos longos. Isso diria que comparamos demais. Ou o contrário: um registro de cortes rápidos que causaram dano grande e raro, fora do que a média mostra. A regra de parada usa valor médio. Quando o pior caso é uma pessoa sem remédio ou sem salário, a média não deveria decidir sozinha, e [aula:risco] mostra o que usar no lugar.

## Se você guardar quatro frases
1. **O mês a mais custa o antigo inteiro.** Negocie com ele.
2. **A economia mora no último pedaço.** Migrado não é desligado.
3. **Compre cobertura, e não meses.** Repita o janeiro passado.
4. **Convivência tem motivo, preço, regra de parada, data e nome.** Se faltar um, ela já começou a virar permanente.
