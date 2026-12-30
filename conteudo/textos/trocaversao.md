# ideia
## "Acabou o suporte" pode querer dizer sete coisas
A primeira passada separou o fim do suporte do fim do sistema: ele continua ligado no dia seguinte. Falta separar o que, exatamente, para. "Suporte" é um pacote de promessas, e elas costumam acabar em datas diferentes.

::: definicao Fim do suporte, nesta aula
O dia em que uma promessa do fornecedor sobre uma versão deixa de valer. As promessas mais comuns são sete: função nova, correção de defeito, correção de segurança, mudança exigida por lei, compatibilidade com banco de dados e sistema operacional, ferramenta para subir de versão e alguém que atenda. Diga sempre **qual** acabou.
:::

A lista é desta aula. Quatro fornecedores mostram por que ela importa. Lemos as páginas em 30 de dezembro de 2026; confira as suas, porque mudam.

| Fornecedor | O que promete para a versão mais antiga | O que sobra depois |
|---|---|---|
| SAP, Business Suite 7 | padrão até o fim de 2027; estendida, opcional e paga, até o fim de 2030 [@sapmanut] | manutenção específica do cliente, com limites maiores a partir de 2031 para banco de dados de terceiros e Java [@sap2026] |
| Oracle, E-Business Suite 12.2 | suporte principal até, pelo menos, dezembro de 2037, com atualizações contínuas [@oracle2026, p. 7] | suporte de sustentação sem data de fim, sem correção nova, sem alerta de segurança novo e sem mudança fiscal nova [@oracle2026, p. 2] |
| Microsoft, política fixa | no mínimo cinco anos de suporte principal, e estendido para alguns produtos [@msfixa]. No Dynamics AX 2012 R3, acabaram em outubro de 2021 e janeiro de 2023 [@msax] | a página do produto aponta para a migração |
| TOTVS, linha Protheus | correção e legislação no release corrente ou no anterior ainda não expirado [@totvs2026] | dúvidas atendidas, com contrato em dia; correção só com a Garantia Estendida, quando disponível [@totvs2026] |

Leia a terceira coluna de cima para baixo. Quem ouve "suporte vitalício" imagina alguém consertando defeitos para sempre. O texto da Oracle diz o contrário com clareza: há quem atenda, e não há correção nova. Para uma empresa brasileira, a palavra a procurar em qualquer contrato é **legislação**. Um relatório das Nações Unidas de 2012 descrevia a última fase da SAP como sem mudança legal [@jiu2012, p. 19]; pergunte, por escrito, como ela será para você em 2031. Um sistema sem mudança fiscal nova pode ficar ilegal funcionando perfeitamente.

```svg alt="Tabela de cinco promessas em três fornecedores depois do fim do suporte principal. Função nova: não nos três. Correção e segurança: limitadas na SAP. Lei: a perguntar na SAP. As três: não na Oracle e só pagas na TOTVS. Alguém atende: sim nos três" legenda="O que sobra na última fase: SAP a partir de 2031, Oracle em sustentação, TOTVS com release expirado. “Paga” é a Garantia Estendida, quando existe. “Limitada” resume a manutenção específica do cliente, cujo alcance se confirma no contrato. Lido em 30/12/2026."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="190" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">SAP</text><text x="190" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">2031</text><text x="270" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Oracle</text><text x="270" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">sustent.</text><text x="350" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Totvs</text><text x="350" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">expirado</text><text x="142" y="83" font-size="15" fill="#e6edf3" text-anchor="end">função nova</text><rect x="152" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="190" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><rect x="232" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><rect x="312" y="60" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="350" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><text x="142" y="125" font-size="15" fill="#e6edf3" text-anchor="end">correção nova</text><rect x="152" y="102" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="190" y="125" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">limitada</text><rect x="232" y="102" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="125" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><rect x="312" y="102" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="125" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paga</text><text x="142" y="167" font-size="15" fill="#e6edf3" text-anchor="end">segurança nova</text><rect x="152" y="144" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="190" y="167" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">limitada</text><rect x="232" y="144" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="167" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><rect x="312" y="144" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="167" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paga</text><text x="142" y="209" font-size="15" fill="#e6edf3" text-anchor="end">lei nova</text><rect x="152" y="186" width="76" height="36" rx="6" fill="#12253c" stroke="#6aaeff" stroke-width="2"/><text x="190" y="209" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">a ver</text><rect x="232" y="186" width="76" height="36" rx="6" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="209" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não</text><rect x="312" y="186" width="76" height="36" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="350" y="209" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">paga</text><text x="142" y="251" font-size="15" fill="#e6edf3" text-anchor="end">alguém atende</text><rect x="152" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="190" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="232" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="312" y="228" width="76" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="350" y="251" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><text x="200" y="296" font-size="15" fill="#a9b7c6" text-anchor="middle">Alguém atende. Quem conserta é outra pergunta.</text></svg>
```

## Quem marca a data, e por que ela existe
Há uma explicação técnica honesta para uma versão acabar. Cada versão viva precisa de testes, de gente que a conheça e de correções repetidas. Manter dez é caro, e o dinheiro sai do produto seguinte.

Economistas acrescentam outra. Jeremy Bulow mostrou, em um modelo, que um monopolista prefere produtos com vida mais curta do que seria eficiente, para vender de novo [@bulow1986]. Glenn Ellison e Drew Fudenberg trataram do caso do software e identificaram condições em que o fornecedor lança versões novas mesmo quando a sociedade, no conjunto, estaria melhor sem elas [@ellison2000]. São modelos: dizem o que é possível sob certas hipóteses, e não o que uma empresa fez. Lemos os resumos.

::: debate A data é cuidado ou é pressão?
**É cuidado.** Correção de segurança em código velho é difícil e arriscada. Uma data conhecida com anos de antecedência permite planejar.

**É pressão.** Em entrevistas e questionários com 23 grandes organizações, a maioria no Reino Unido e na Irlanda, cinco disseram atualizar mesmo sem melhora na versão nova, para não perder o suporte. Outras cinco ficaram na antiga e relataram atendimento demorado e preço alto [@feldman2016, p. 11 e 12 do manuscrito].

**O que pesa.** As duas coisas moram na mesma data. A pergunta produtiva é o que a sua empresa ganha, além de continuar atendida. Se a resposta for "nada", isso não autoriza a ignorar a data. Autoriza a gastar o mínimo.
:::

A data também se mexe. O fim da manutenção do ECC, o núcleo do Business Suite 7, era 2025 e passou para 2027 em fevereiro de 2020 [@mushayi2021, p. 16]. Quem tinha corrido pagou para chegar cedo; quem apostou no adiamento ganhou, daquela vez. Em outubro de 2026, a SAP escreveu que as datas atuais não mudaram [@sap2026]. Uma empresa pode torcer por outro adiamento. O plano dela não.

## Sistema grande vive mais, e isso não é elogio
Seria natural supor que o sistema mais pesado fosse o primeiro a sair. Burton Swanson e Enrique Dans examinaram 758 sistemas de 54 organizações e encontraram o contrário: quanto maior o sistema, **mais** anos de vida os gestores esperavam dele. Encontraram também um equilíbrio. O esforço de manutenção acompanha a expectativa de vida: cuida-se menos do que se pensa em aposentar [@swanson2000].

O segundo achado descreve uma armadilha, e a leitura a seguir é desta aula. A diretoria decide, sem anunciar, que o ERP sai "em algum momento". A manutenção encolhe. O sistema piora. A piora vira argumento para sair, e o prazo continua em aberto. Durante anos a empresa tem o pior dos dois mundos: um sistema descuidado e nenhum projeto. Quem trabalha nele percebe antes de todos, porque o seu pedido de conserto recebe sempre a mesma resposta: "isso vai ser trocado".

A saída é dar ao sistema antigo uma **data escrita e um orçamento até ela**. "Fica até junho de 2028, e até lá conserta-se o que para a fábrica." A frase protege as pessoas e obriga o projeto a existir.

## A lei brasileira tem um nome para isso
A Lei do Software, de 1998, usa a expressão **validade técnica**. O contrato de licença e o documento fiscal devem trazer, de forma legível, o prazo de validade técnica da versão vendida. Durante esse prazo, quem comercializa o programa no país deve prestar os serviços técnicos para que ele funcione, e a obrigação continua mesmo que o produto saia de circulação, salvo indenização justa [@lei9609, arts. 7º e 8º].

A TOTVS usa a mesma expressão na página do ciclo de vida [@totvs2026]. Muita gente que administra um sistema nunca procurou esse prazo no próprio contrato. Procure. O que a lei garante no seu caso, com contrato assinado e aditivos, é pergunta para quem cuida do jurídico. Lemos o texto publicado em 1998 e não verificamos como os tribunais o aplicam.

Na Europa, a regra mudou em 2026. A Comissão tornou obrigatórios compromissos da SAP, válidos no mundo por dez anos, sobre o software instalado na casa do cliente. Entre eles: esclarecer as condições para dividir o ambiente entre prestadores, permitir encerrar licenças de produtos que estão na fase final de manutenção, com serviço reduzido, e acabar com a taxa de quem volta depois de sair [@ce2026, p. 1]. A Comissão registrou uma preocupação preliminar, e não uma condenação. Para quem negocia, os compromissos são uma lista de pedidos que o fornecedor já aceitou por escrito.

## O que fica com as aulas vizinhas
Rodar o velho e o novo juntos, e desligar o velho, é de [aula:dualrun]. O tamanho da troca é de [aula:bigbang]. Quanto custa sair de um fornecedor é de [aula:lockin]. As edições da SAP e o ritmo de cada uma estão em [aula:sapmapa]. Aqui a pergunta é outra: **o que decidir quando outra empresa marcou a data, e quando decidir**.

# imagine
## O que o elevador mostra e o que ele esconde
**Onde acerta.** A cabine sobe no dia seguinte. O que mudou está em uma prateleira longe dali, e só se nota na primeira peça que falta. A tranquilidade dos moradores é real e não prova nada.

**Onde engana.** Uma peça de elevador pode ser copiada por uma boa oficina. Uma correção de segurança depende de quem conhece o código, e uma regra fiscal nova depende de alguém que a leia todo mês. A oficina alternativa existe para software também. Pergunte o que ela pode copiar.

**O que esconde.** O prédio tem um síndico que decide e uma moradora do décimo andar que não consegue descer pela escada. A reunião fala de preço. Quem mais depende do elevador costuma ser quem menos aparece na assembleia. Na Três Ribeiras, essa pessoa é quem recebe o leite às quatro da manhã.

# preveja
## A ameaça da data move menos gente do que se imagina
A previsão comum é que o fim do suporte empurra todo mundo. Precious Mushayi testou uma versão dessa ideia na África do Sul, com 84 respostas válidas de pessoas em empresas que usam SAP. A pressão coercitiva, que inclui o prazo do fornecedor, **não** apareceu como fator significativo, nem entre quem já tinha migrado nem entre quem não tinha. A imitação dos outros e as normas do meio apareceram [@mushayi2021, p. 30, 43, 48 e 49]. As empresas parecem olhar mais para o vizinho do que para o calendário.

Não leia isso como prova de que prazos não funcionam. A amostra foi escolhida por conveniência, só 26 de cada 100 pessoas convidadas chegaram ao fim, e a pesquisa é de 2021, com a data ainda distante. Ela serve para uma desconfiança útil: se o seu argumento na diretoria é só "acaba em 2027", talvez ele não mova ninguém.

## Três previsões que costumam sair erradas
- **"Converter é a opção sem mudança."** É a que muda menos o processo. Ainda assim troca o modelo de dados e o banco, exige limpar programas próprios e implantar simplificações obrigatórias [@sapconversao]. Quem promete "ninguém vai notar" será cobrado por isso.
- **"O usuário vai gostar das novidades."** Huoy Min Khoo, Daniel Robey e Srinivasan Rao acompanharam duas atualizações, uma de SAP e uma de Windows. Há dois custos essenciais em cada uma: implantar e **reaprender**. E nem todo mundo sente benefício; ele depende de a pessoa adotar de fato uma função nova que lhe sirva [@khoo2011].
- **"Se esperarmos, a ferramenta melhora."** Às vezes melhora. Às vezes acaba. A SAP avisou que a ferramenta de conversão para quem usa banco de dados de terceiros só estará disponível até o fim de 2030; depois disso, restará a implantação nova [@sap2026]. **Esperar pode apagar um dos caminhos da mesa.** A folha da Três Ribeiras não diz qual é o banco dela. É a primeira pergunta que falta.

# rodar
## Dois ensaios, uma reta e quantos anos de história cabem em 36 horas
Tales trouxe dois números: com 14 anos de dados, o ensaio parou o sistema por 60 horas; com dois anos, por 30. A reunião usou só a comparação. Há mais informação ali.

Suponha que a parada tenha uma parte fixa $f$, igual com qualquer volume, e uma parte $v$ para cada ano de história levado. Então $P(n) = f + v\,n$, e os dois ensaios dão duas equações:

$$ f + 14v = 60 \qquad f + 2v = 30 $$

Subtraindo, $12v = 30$. Cada ano pesa 2,5 horas, e a parte fixa é de 25 horas. **Mesmo sem levar história nenhuma, a fábrica para por 25 horas.** Quem tentasse resolver tudo cortando dados descobriria isso tarde.

Agora inverta. Quantos anos cabem no limite de 36 horas? $(36-25)/2{,}5 = 4{,}4$ anos. Como ninguém deve planejar no limite, reserve quatro horas para imprevistos: $(32-25)/2{,}5 = 2{,}8$ anos. A escolha de "dois anos" deixou de ser um palpite e ganhou uma razão. Eunice, que queria mais história, pode pedir o terceiro ano sabendo o que ele custa.

```svg alt="Reta que sobe de 25 horas, sem dados, passando por 30 horas com 2 anos e 60 horas com 14 anos. A linha do limite, 36 horas, cruza a reta em 4,4 anos" legenda="Os pontos amarelos são os dois ensaios. A faixa azul é a parada que existe mesmo sem levar história. O cruzamento com a linha tracejada diz quantos anos cabem, se a relação for mesmo uma reta."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 234H384M50 234V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="50" y="159" width="308" height="75" fill="#1b2f4a" opacity=".7"/><text x="259.0" y="204" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">25 h fixas</text><path d="M50 159L358 54" stroke="#34d399" stroke-width="3"/><path d="M50 126H384" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="382" y="144" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">limite: 36 h</text><circle cx="94" cy="144" r="7" fill="#facc15"/><circle cx="358" cy="54" r="7" fill="#facc15"/><text x="106" y="156" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">30 h</text><text x="344" y="50" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">60 h</text><path d="M146.8 126V234" stroke="#e6edf3" stroke-width="2"/><text x="153.8" y="226.5" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4,4 anos</text><text x="50" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="94" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="358" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">14</text><text x="12" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">horas de parada</text><text x="217" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">anos de história levados</text></svg>
```

::: limite Dois pontos sempre fazem uma reta
Com dois ensaios, qualquer reta passa pelos dois, e nada nos avisa se a relação for curva. Antes de confiar no 2,5, faça um terceiro ensaio, com cinco ou seis anos. A reta prevê 37,5 horas para cinco anos. Se der 45, a suposição caiu, e é melhor cair em um ensaio.
:::

Há um atalho que muda a conta em vez de a respeitar: **levar a história depois**. O sistema novo estreia com dois anos, e os outros entram aos poucos ou ficam em um arquivo de consulta. A parada diminui. Em troca, durante um tempo a pergunta "quanto compramos desse fornecedor desde 2015?" tem duas respostas parciais, e alguém precisa avisar quem pergunta.

## A opção de esperar vale alguma coisa, e tem data para acabar
Robert McDonald e Daniel Siegel mostraram que, quando um investimento não tem volta e o futuro é incerto, vale a pena esperar além do ponto em que ele começa a dar lucro. Em simulações com valores razoáveis, o melhor era esperar até o benefício chegar a **duas vezes** o custo [@mcdonald1986]. Ivone, que quer aguardar, tem a teoria das finanças do lado dela. O raciocínio completo mora em [aula:opcoes].

A mesma teoria mostra quando ela perde a razão. Esperar tem valor se três coisas forem verdadeiras: a espera traz informação nova, a opção continua disponível e ficar parado custa pouco. No caso do suporte, a segunda falha em uma data conhecida. E a primeira merece uma pergunta direta: **o que saberemos em 2029 que não sabemos hoje?** Se ninguém responde, não se está esperando. Está-se adiando.

::: teorema A última data segura para começar
Seja $D$ o prazo em que um caminho deixa de existir, $L$ a duração do projeto e $A$ o atraso, uma quantidade incerta. Começar em $s$ termina a tempo com probabilidade de pelo menos $p$ exatamente quando
$$ s \le D - L - A_p $$
em que $A_p$ é o menor atraso que não é ultrapassado com probabilidade $p$.
:::

::: demonstracao
O projeto termina a tempo quando $s + L + A \le D$, isto é, $A \le D - L - s$. A probabilidade desse evento é pelo menos $p$ se, e somente se, $D - L - s \ge A_p$, pela definição de $A_p$. Isole $s$.
:::

O teorema é quase uma subtração, e corrige um erro muito comum: usar a duração prometida e esquecer o termo $A_p$. O programa faz a conta para a Três Ribeiras, com chances de atraso inventadas: 40% de terminar no prazo, 25% de atrasar três meses, 20% seis, 10% um ano, 5% um ano e meio.

```python rodar
from math import ceil

PRAZO, PADRAO, PROJETO = 48, 12, 18  # meses contados de janeiro de 2027
ATRASOS = {0: 40, 3: 25, 6: 20, 12: 10, 18: 5}  # meses: chance em %


def cobertura(fim):
    return 200 * max(0, ceil((min(fim, PRAZO) - PADRAO) / 12))


print("início     cabe até 2030   cobertura média")
for nome, inicio in [
    ("jan 2027", 0),
    ("jan 2028", 12),
    ("jul 2028", 18),
    ("jan 2029", 24),
    ("jul 2029", 30),
]:
    chance = custo = 0
    for atraso, peso in ATRASOS.items():
        fim = inicio + PROJETO + atraso
        chance += peso if fim <= PRAZO else 0
        custo += peso * cobertura(fim) / 100
    print(f"{nome}   {chance:12}%   {custo:11.0f} mil")
```

A coluna do dinheiro cresce devagar e para em 600 mil, porque depois de 2030 a cobertura não está à venda. A coluna da chance fica em 100% por muito tempo e despenca em seis meses, de 85% para 40%. **O custo de esperar não aparece no orçamento. Ele aparece como a perda súbita de uma opção.** É por isso que esperar parece barato em toda reunião, até a última.

```svg alt="Barras da chance de terminar até o fim de 2030 por mês de início: 100% em janeiro de 2027 e de 2028, 95% em julho de 2028, 85% em janeiro de 2029 e 40% em julho de 2029" legenda="A chance quase não se mexe por dois anos e perde 45 pontos em um semestre. As chances de atraso são inventadas; a forma do degrau aparece com qualquer lista em que terminar no prazo seja o caso mais comum."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">chance de terminar até 2030</text><rect x="18" y="62.0" width="62" height="150.0" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="49" y="84.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">100%</text><text x="49" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">jan 27</text><rect x="93" y="62.0" width="62" height="150.0" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="124" y="84.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">100%</text><text x="124" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">jan 28</text><rect x="168" y="69.5" width="62" height="142.5" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="199" y="91.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">95%</text><text x="199" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">jul 28</text><rect x="243" y="84.5" width="62" height="127.5" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="274" y="106.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">85%</text><text x="274" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">jan 29</text><rect x="318" y="152.0" width="62" height="60.0" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="349" y="174.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">40%</text><text x="349" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">jul 29</text><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">mês de início</text></svg>
```

## Quatro futuros na mesma folha
A reunião comparou caminhos supondo que tudo correria como previsto. Outra forma de decidir é perguntar, para cada caminho, **o quanto a empresa se arrependeria** se o futuro fosse outro. A tabela traz o custo total de cada par, em milhões, com números inventados.

| Caminho | tudo como previsto | fábrica vendida em 2028 | atraso de um ano | conversão indisponível em 2031 |
|---|---|---|---|---|
| levar parte agora | 8,2 | 8,2 | 9,4 | 8,2 |
| converter agora | 7,5 | 7,5 | 8,5 | 7,5 |
| ficar e decidir em 2030 | 8,6 | 0,2 | 9,8 | 11,6 |

Em "converter", somou-se 1,3 milhão pela planilha de custo que continua e pelos 540 programas que seguem em teste. O 11,6 é o preço de recomeçar do zero, porque a ferramenta de conversão deixou de existir, mais a cobertura.

O arrependimento é a distância até o melhor de cada coluna:

| Caminho | previsto | vendida | atraso | sem conversão | maior arrependimento |
|---|---|---|---|---|---|
| levar parte agora | 0,7 | 8,0 | 0,9 | 0,7 | 8,0 |
| converter agora | 0 | 7,3 | 0 | 0 | 7,3 |
| ficar e decidir em 2030 | 1,1 | 0 | 1,3 | 4,1 | 4,1 |

Surpresa: pelo critério de reduzir o maior arrependimento, vence **ficar**. A causa é uma coluna só, a da venda. Se a chance de vender a fábrica for real, Ivone está certa, e o silêncio dela na reunião talvez escondesse essa conversa. Se a venda estiver fora de questão, tire a coluna. O maior arrependimento de ficar continua 4,1, o de levar parte cai para 0,9 e o de converter, para zero.

E converter? Ganha em quase tudo na tabela e foi recusado. **A tabela só tem dinheiro.** As 60 horas de parada não cabem nela, e a restrição vem antes da comparação. Se um novo ensaio com menos dados couber em 36 horas, converter volta à mesa com razão, como a primeira passada avisou.

Use a tabela para descobrir qual pergunta falta fazer, e a quem. Aqui era uma só, e cabia em um almoço: "a fábrica está à venda?".

## Reaprender também tem preço, e ele cai em semanas ruins
Khoo e colegas puseram o aprendizado das pessoas ao lado da implantação, como um dos dois custos essenciais de uma atualização [@khoo2011]. Nas propostas, ele costuma ser uma linha de "treinamento". Tente calculá-lo como o que é: horas de trabalho que rendem menos.

Suponha 120 pessoas usando o sistema da Três Ribeiras. Nas primeiras seis semanas, cada uma perde em média 40 minutos por dia procurando onde as coisas foram parar. São $120 \times 30 \times 40 = 144.000$ minutos, ou 2.400 horas, ou 300 dias de trabalho. Números inventados. O treinamento previsto era de um dia por pessoa: 120 dias. **O reaprendizado custa duas vezes e meia o treinamento**, e não está em proposta nenhuma.

A conta muda a escolha da data. Trezentos dias de lentidão em outubro, com a produção cheia e o fechamento do ano chegando, custam mais do que os mesmos trezentos em fevereiro. E muda a escolha do caminho. Converter mantém telas e regras, e talvez corte os 40 minutos pela metade; recomeçar pode dobrá-los. Ponha a linha na comparação, com a incerteza à vista, antes que alguém descubra o custo na folha de horas extras.

## Trocar o motor do ônibus antes que ele quebre
John Rust estudou uma decisão parecida e muito mais antiga: quando trocar o motor de um ônibus. Ele modelou as escolhas do responsável pela manutenção de uma empresa de Madison, nos Estados Unidos, que pesava o custo de manter um motor velho contra o de trocá-lo já, olhando para a frente [@rust1987]. O modelo serve porque o desgaste é medido em quilômetros, e o motor novo é igual ao velho.

Um sistema de gestão quebra as duas condições. O desgaste não está no hodômetro; vem de fora, quando a lei muda ou o fornecedor vai embora. E a versão nova é diferente da antiga. Celeste Ng chegou a isso por outro caminho. Em um estudo de caso, concluiu que os modelos de substituição feitos para programas próprios e para equipamento não dão conta do ERP comprado. Os clientes atualizam em busca de benefício. E a versão nova pode **reduzir** as alterações que o cliente mantém e os remendos legais. Em média, esses remendos custavam quase tanto quanto as melhorias pedidas pelos usuários [@ng2001].

Guarde a última frase para a conversa com Ivone. Parte do que a empresa gasta hoje mantendo a versão velha é o preço de ficar, e não aparece com esse nome.

# linhas
## Linhas 1 a 3: os caminhos têm nomes de vendedor e conteúdo de engenharia
"Brownfield", "greenfield" e "bluefield" aparecem em toda proposta. As palavras vieram da construção civil e escondem o que se decide. Traduza cada caminho pelo que ele **mantém**:

| Caminho | Dados | Programas próprios | Configuração | O que se decide de novo |
|---|---|---|---|---|
| converter | todos | todos, ajustados | mantida | o mínimo obrigatório |
| recomeçar | saldos e cadastros | nenhum, por regra | nova | tudo |
| levar parte, a partir da casca | escolhidos | escolhidos | mantida | o que ficou de fora |
| levar parte, a partir do zero | escolhidos | alguns | nova, com pedaços da antiga | a maior parte |

As duas últimas linhas estão no material da SAP. Na primeira, copia-se o sistema **sem os dados**, converte-se essa casca e depois se traz o que interessa; serve quando a maioria dos processos continua. Na segunda, instala-se um sistema novo e se transferem peças do antigo; serve quando a maioria será redesenhada [@sapseletiva]. A Três Ribeiras vai pelo primeiro: vendas e produção funcionam, e só o custo é refeito.

Antes da escolha existe outra distinção, mais antiga. Uma atualização pode ser **técnica**, para continuar atendida, com os mesmos processos, ou **funcional**, para trabalhar de outro jeito [@feldman2016, p. 6 do manuscrito]. A Organização Mundial da Saúde, com o suporte acabando no mesmo ano de uma grande reforma, separou: primeiro a técnica, depois os projetos de mudança. Os inspetores da ONU discordaram e recomendaram aproveitar a ocasião para simplificar processos [@jiu2012, p. 18 e 19]. Os dois conselhos são defensáveis. O primeiro reduz o que pode dar errado em um dia. O segundo evita pagar duas vezes pela mesma perturbação. O que não funciona é não dizer qual dos dois se está fazendo, e descobrir na estreia que cada área esperava um.

## Linha 4: "não rodou" depende de por quanto tempo você olhou
Dos 900 programas, 540 não rodaram em um ano. A primeira passada mandou conferir o fechamento anual. Dá para dizer quanto risco sobra.

Suponha um programa usado, em média, uma vez a cada dois anos, sem data fixa: um relatório para uma fiscalização, uma correção de erro raro. A chance de ele não aparecer em um ano de observação é $e^{-0{,}5} \approx 61\%$. Em dois anos, 37%. Se é usado uma vez a cada cinco anos, a chance de não aparecer em um ano sobe para 82%. **Um ano de silêncio elimina bem o que é mensal e quase nada do que é raro.**

O modelo supõe usos independentes, sem calendário. Um programa que roda todo dezembro aparece com certeza em doze meses. O perigo mora no que é raro **e** irregular: sinistro, recolhimento de produto, processo judicial, auditoria. Em um laticínio, recolher um lote contaminado é o uso raro que não pode falhar.

Por isso os 540 merecem três destinos, e não um:

1. **Descartar**: ninguém reconhece, e nada chama. Guarda-se o código-fonte, que ocupa pouco.
2. **Desligar com campainha**: em vez de apagar, bloqueia-se com uma mensagem que diz a quem ligar. Seis meses de campainha muda valem mais do que um ano de registro.
3. **Levar por seguro**: poucos, escolhidos por quem responde por segurança do alimento, fiscal e jurídico.

A campainha funciona **no sistema antigo, antes da troca**, enquanto religar custa um minuto. É o trabalho mais barato de todo o projeto e pode começar amanhã, com qualquer caminho.

## Linha 5: guardar não é levar, e levar não é guardar
Os 14 anos têm três leitores com necessidades diferentes. A **operação** quer rapidez e dois anos. A **obrigação** quer o documento certo, inteiro, pelo prazo da lei. A **curiosidade** quer comparar 2016 com 2026.

James Mensching e Gail Corbitt estudaram o arquivamento em três grandes empresas e avisaram que retirar dados de um ERP é tarefa complexa e arriscada [@mensching2004]. O motivo está na forma como o sistema guarda: uma nota aponta para o cliente, que aponta para o endereço, que mudou. Tirar a nota sem o endereço da época deixa um documento que não se explica.

O teste do arquivo cabe em uma tarde. Peça a Eunice três documentos: um de doze anos atrás, um cancelado e um de um cliente que mudou de nome. Se ela conseguir **ler e explicar** os três sem o sistema antigo ligado, o arquivo serve. Se precisar de Raul para montar uma consulta, o arquivo ainda depende de uma pessoa que pode não estar lá.

Duas cautelas. O prazo de cada documento varia com o tipo e com a discussão que existir sobre ele: quem define é quem responde pelo fiscal, pelo trabalhista e pelo jurídico. E guardar para sempre também tem custo legal quando há dados de pessoas; as regras estão em [aula:lgpd] e em [aula:descarte].

## Linha 6: o que redesenhar, e o que deixar quieto
O custo do queijo é refeito em planilha todo mês. Todo mundo concorda que isso precisa mudar, e é aí que projetos de troca engordam. Já que vamos mexer no custo, por que não na precificação? E nas metas de venda?

Um critério para segurar a lista: **redesenhe agora o que falha hoje e já tem dono; o resto entra depois da estreia, com data.** O custo falha todo mês, e a dona é Ivone. A precificação incomoda, e ninguém respondeu quem decidiria a regra nova. Fica para depois.

Há uma segunda peneira, menos óbvia. Pergunte se o redesenho **precisa** acontecer dentro do ERP. A planilha de custo pode ter nascido porque o sistema guarda o leite em litros, e o custo depende da gordura. Se for isso, o problema está no dado que entra, e um cálculo novo com o mesmo dado repetirá a planilha dentro do sistema, mais cara. Quem refaz a planilha todo mês sabe a resposta. Sente ao lado dessa pessoa por uma manhã antes de desenhar.

## Os 360 que ficam também não vão iguais
"Levar 360 programas" parece uma mudança de endereço. Na conversão, o modelo de dados muda, e programa que lia uma tabela antiga pode ler outra coisa. A SAP põe a limpeza do código próprio como primeiro passo, antes de tudo [@sapconversao].

Separe os 360 em quatro montes, com a pessoa que usa e a que conhece o código:

- **o padrão já faz**: a versão nova pode ter a função que faltava em 2012. A regra de [aula:implantarerp] vale outra vez, com outro ponto de partida;
- **lê e mostra**: relatórios. Muitos podem sair do ERP e viver em uma camada de consulta;
- **grava pela porta da frente**: usa as interfaces publicadas. Testa-se e leva-se;
- **grava por baixo**: escreve direto em tabela do fornecedor. É pequeno em número e concentra o risco. Refaz-se, com a técnica de [aula:nucleo].

A conta que convence a diretoria é a do último monte. Se são 25 programas, o projeto tem 25 pontos em que a troca pode corromper dado sem avisar, e cada um merece um teste próprio e um nome.

## Linha 7: a operação dá o limite, e o fornecedor do fornecedor também
As 36 horas de Dalva são a restrição visível. Há outra, que não está na folha: **o sistema não vive sozinho**. Ele depende de um banco de dados, de um sistema operacional, de uma linguagem, de um certificado. Cada peça tem a sua data.

O aviso da SAP de outubro de 2026 é um exemplo raro de fornecedor explicando essa corrente em público. No fim de 2030 terminam, ao mesmo tempo, a manutenção estendida e os acordos que a empresa tem com fabricantes de bancos de dados e para o Java. Depois disso, nem a manutenção específica do cliente cobre por inteiro um problema nessas peças, porque o direito de consertá-las não é dela [@sap2026].

Vale para qualquer sistema. Uma tabela de cinco linhas, com peça, versão, dono, data e "o que acontece no dia seguinte", costuma revelar que o prazo verdadeiro não é o que está na apresentação. **O prazo de um conjunto é o da peça que acaba primeiro entre as que você não consegue trocar em separado.**

## Um ensaio responde a uma pergunta por vez
O plano da Três Ribeiras fala em "ensaio", no singular. Há pelo menos quatro perguntas diferentes, e um ensaio que tenta responder a todas não responde a nenhuma.

| Ensaio | Pergunta | O que pode ficar de fora |
|---|---|---|
| técnico | a ferramenta chega ao fim com os nossos dados? | as pessoas |
| de tempo | em quantas horas, no equipamento de verdade? | parte dos testes de tela |
| de trabalho | quem recebe leite, fatura e fecha o mês consegue? | o volume completo |
| geral | tudo junto, no relógio, com volta | nada |

O primeiro pode acontecer cedo, com uma cópia imperfeita, e o seu papel é falhar enquanto é barato. A HMRC põe uma prova assim, com o conjunto completo de dados, entre as suposições do plano [@hmrc2026, seção 1.6]. O segundo só vale no equipamento definitivo: 30 horas em uma máquina emprestada não dizem nada sobre as 36 de Dalva. O terceiro é o que mais se corta e o que mais acha surpresa. Ele pede o dia de alguém que tem outro trabalho para fazer.

Guarde de cada um três coisas: a duração de cada etapa, toda mensagem de erro copiada e **o que foi feito à mão para passar**. A última costuma sumir. É ela que falta às três da manhã do dia verdadeiro. O roteiro da noite está em [aula:corte].

## A linha que falta: quem ainda sabe
A folha tem programas, dados e horas. Não tem gente. Raul cuida dos 900 programas há dez anos. Se ele sair no meio dos 18 meses, a conta de 8 milhões deixa de valer.

A autoridade tributária do Reino Unido escreveu isso no próprio plano de troca: há risco de que o mercado leve as pessoas com o conhecimento necessário, e a primeira razão para rejeitar "não fazer nada" foi **perder o acesso a especialistas** que hoje resolvem os problemas do dia [@hmrc2026, seções 2.1 e 5.4]. O suporte que acaba primeiro, muitas vezes, está sentado na sua sala. O tema tem aula própria em [aula:pessoachave].

# quebre
## Uma autoridade tributária e o argumento dos 800 bilhões
Em julho de 2026, a autoridade tributária do Reino Unido, HMRC, publicou o resumo do caso de negócio para trocar o seu sistema central. É um ECC da SAP, de 2005, que processa mais de 800 bilhões de libras por ano. O documento é curto, público e trata dos mesmos caminhos da Três Ribeiras. Vale lê-lo com um lápis.

**O que foi recusado, e por quê** [@hmrc2026, seção 2.1]:

- *Ficar sem suporte*: perderia especialistas, e uma falha crítica poderia parar pagamentos nos dois sentidos.
- *Contratar suporte de terceiros e não migrar*: não resolve os riscos de continuar em uma plataforma antiga.
- *Trocar de fornecedor*: mais de 700 milhões de libras acima, e mais de dez anos.

**O que foi escolhido**: estender o suporte do antigo **enquanto** se migra, por um custo entre 452,5 e 536,7 milhões de libras. A entrada em operação está prevista para maio de 2029, um ano e meio depois do fim da manutenção padrão [@hmrc2026, seções 2.3, 4.1 e 5.2]. É o desenho da Três Ribeiras: pagar para ficar, com um projeto andando.

Há boas práticas ali. O plano reduz o tamanho do banco antes de migrar. Uma conversão de teste, com o conjunto completo de dados, serve para derrubar suposições [@hmrc2026, seções 1.3 e 1.6]. O ensaio geral está marcado para novembro de 2028, seis meses antes da virada.

Agora o lápis. O documento põe, na lista de benefícios, a proteção dos 800 bilhões arrecadados por ano, "contra" um custo máximo de 536 milhões [@hmrc2026, seção 2.3]. Com essa divisão, qualquer projeto se paga mil vezes. O valor que passa pelo sistema não é o valor que o projeto salva. O benefício é a **redução da perda esperada**: a chance de uma parada grave sem o projeto, menos a chance com ele, vezes o que se perderia nessa parada. Imposto atrasado por uma semana não é imposto perdido.

::: exemplo O mesmo erro, no tamanho da fábrica
A Três Ribeiras vende 400 milhões por ano pelo ERP. Escrever "o projeto protege 400 milhões" encerra a conversa e não informa nada. Suponha que uma parada grave custe 3 milhões, que a chance anual suba de 2% para 10% sem suporte e que o projeto evite essa alta. O benefício é $0{,}08 \times 3 = 0{,}24$ milhão por ano, ou 240 mil. Números inventados.

Contra 8 milhões, é pouco. O projeto precisa de outra justificativa: a planilha de custo que some, os 540 programas que ninguém mais testa, a regra fiscal que não chegaria. É melhor descobrir isso ao escrever a proposta do que ouvir de Ivone.
:::

O mesmo resumo traz benefícios mais honestos, de 173,3 a 604 milhões em eficiência [@hmrc2026, seção 2.3]. A faixa é larga, e publicá-la larga é uma virtude. Ainda não se sabe o resultado: o projeto está começando.

## A frase "não fazer nada não é opção"
Outro programa britânico, que reúne quatro ministérios, afirma em cada versão do seu caso de negócio que **não existe** a opção viável de não fazer nada: a tecnologia de três deles chega ao fim do suporte [@synergy2026, seção 1.2]. Pode ser verdade. A frase merece cuidado porque muda a conversa: de "por que gastar" para "quanto gastar".

Escreva sempre a linha "ficar", com preço e consequência, mesmo que a recomendação seja sair. Ela é a régua das outras. E protege quem propõe: se o projeto for cortado ao meio em 2028, a empresa já sabe o que acontece com quem fica.

## A data comum que não juntou ninguém
Quando os prazos de muitos sistemas caem perto um do outro, aparece uma ideia sedutora: trocar todos juntos por um só. O governo britânico viu essa janela no começo da década, com os sistemas de vários ministérios chegando ao fim da vida ou do contrato, e desenhou cinco grupos para aproveitá-la [@nao2026, p. 14].

Em março de 2026, o balanço da auditoria foi misto. Faltava uma pessoa com mandato para garantir a entrada dos ministérios, e a adesão de dois deles, que já tinham sistemas modernos, não estava clara [@nao2026, p. 9 e 11]. Para quem acabou de investir, a data dos outros não é data nenhuma. Entrar significaria perder funções e pagar de novo.

A lição serve a grupos de empresas e a holdings. **Um prazo comum cria uma ocasião, e não um interesse comum.** Antes de propor "vamos aproveitar e unificar", liste quem acabou de investir. Essas unidades vão pagar pela sua economia. Ou recebem algo em troca, ou têm uma data própria, mais tarde, combinada desde o começo. A forma como cada grupo adotou o mesmo padrão e divergiu está em [aula:implantarerp].

## O que se sabe sobre rodar sem correção
Falta estudo público sobre ERPs sem suporte, e quem mais fala do assunto vende a solução. Duas medidas de fora ajudam a dar proporção.

A primeira trata de aparelhos ligados à internet, como roteadores. Dingding Wang e colegas reuniram 294 falhas de segurança em modelos já encerrados de um fabricante. Mais da metade, 182, foi descoberta **depois** do fim do suporte. Alguns consertos ainda saíram, sem regra e para parte dos modelos [@wang2021, p. 1 a 3 do manuscrito]. O fim do suporte não congela o número de falhas conhecidas. Um roteador exposto na rua, porém, não é um ERP atrás de três portas.

A segunda corrige o otimismo de quem está em dia. Raviv Murciano-Goroff, Ran Zhuo e Shane Greenstein seguiram os servidores de mais de 150 mil organizações dos Estados Unidos, de 2000 a 2018. Em 57% havia programa com falha grave **quando já existia versão corrigida** [@murciano2024]. Ter suporte e aplicar a correção são coisas diferentes. Se a sua empresa leva oito meses para instalar um pacote, parte da diferença entre "com suporte" e "sem suporte" já foi perdida, e recuperá-la é mais barato que qualquer projeto desta aula.

## Oficina de fora: o que ela conserta e o que ela não conserta
Há empresas que mantêm versões antigas por menos do que o fabricante cobra. A Comissão Europeia registrou que elas competem com a SAP, muitas vezes em condições comerciais melhores [@ce2026, p. 2]. Para uma empresa que vai fechar uma fábrica em três anos, pode ser a escolha certa.

Antes de assinar, passe as sete promessas da definição, uma a uma. Quem lê a lei e entrega a regra fiscal? Em quantos dias? Quem conserta o núcleo, se o código não é deles? O contrato atual permite que alguém de fora acesse o sistema? O que acontece com o direito a versões futuras? E a do dia da saída: se quisermos voltar ao fabricante, quanto custa? Com os compromissos de 2026, a última resposta melhorou para o software da SAP instalado na casa do cliente. A HMRC avaliou esse caminho e recusou, porque não resolvia o motivo da troca. O motivo dela pode não ser o seu.

Não encontramos, nesta busca, estudo independente que compare o resultado de quem saiu para um terceiro com o de quem ficou.

## A nuvem acaba com a data, e não com o trabalho
"Vá para a nuvem e nunca mais atualize" resume a promessa. O que some é a escolha do dia. No Dynamics 365 da Microsoft, por exemplo, saem quatro atualizações por ano, e a empresa precisa aceitar pelo menos duas [@msonever].

Elise Bjelland e Moutaz Haddara entrevistaram 15 usuários de dez organizações norueguesas, e funcionários do fornecedor, sobre um ERP em nuvem que se atualiza quatro vezes por ano. Ninguém queria voltar ao modelo antigo [@bjelland2018, p. 6 e 14]. E os problemas eram concretos: atualização dois dias antes do prazo do imposto, função que parava de funcionar, notas técnicas demais. Só sete dos 15 liam as notas da versão [@bjelland2018, p. 10, 13 e 16]. Uma pessoa comparou a situação a dirigir pelo retrovisor, e doze de 14 não se sentiam no controle [@bjelland2018, p. 15].

Uma das autoras trabalhava no fornecedor estudado, o que o artigo mostra na primeira página. Os resultados incômodos ganham peso por isso; os elogios pedem desconto.

A mudança é de forma. Uma obra de 18 meses a cada dez anos vira uma tarde por trimestre, para sempre. Alguém precisa ter essa tarde, um conjunto de testes que rode sozinho e um calendário que cruze a atualização com o fechamento. Empresa que muda para a nuvem e dispensa essa pessoa trocou uma data grande por quarenta pequenas.

## No Brasil: a versão nova chega, e o patrimônio reclama
Pesquisas brasileiras sobre atualização são poucas. Alexandre Rizzuto de Oliveira estudou a chegada da versão 12 do Protheus à área de patrimônio da Dataprev, empresa pública de tecnologia, em 2016. O impacto foi grande, positivo e negativo, e sobraram lacunas entre a rotina das pessoas e o que o sistema fazia [@oliveira2018]. Onivaldo Valentim, na Universidade Federal de São Carlos, partiu de uma pergunta que ainda vale: por que atualizar o R/3, a geração anterior da SAP, exige quase tanto esforço quanto implantar? [@valentim2010]. Os textos completos não abriram, e só relatamos o que os resumos dizem.

Os dois apontam para o mesmo lugar: a atualização é vendida como manutenção e vivida como implantação. Se o seu orçamento de treinamento para "só uma troca de versão" é zero, reabra a planilha.

## Quem fica cuidando do velho
Durante 18 meses a Três Ribeiras terá duas equipes: a do sistema novo e a que mantém o leite entrando pelo antigo. A primeira aprende, viaja, aparece na apresentação. A segunda atende telefone. No estudo de Mehrizi e colegas, manter as pessoas técnicas no produto antigo exigiu grande esforço de convencimento, porque elas viam os colegas trabalhando no novo e sentiam que estavam ficando para trás [@mehrizi2019, apêndice A].

Há três arranjos possíveis, e nenhum sai de graça. **Separar as equipes** dá foco e cria duas categorias de gente. **Todo mundo faz os dois** parece justo, e o telefone sempre ganha do projeto. **Revezar por trimestre** divide o aprendizado e custa passagem de serviço quatro vezes.

Tales leva o terceiro a Raul e à equipe, e ouve uma objeção que não tinha previsto: a pessoa que mais conhece o fechamento **não quer** ir para o projeto. Gosta do que faz e está a quatro anos de se aposentar. O rodízio vira convite, com uma condição que vale para todos: quem escolher ficar no antigo terá o mesmo acesso a curso e o nome na mesma apresentação. E a diretoria escreve, antes de começar, o que acontecerá com esses cargos na semana seguinte ao desligamento. Se a resposta for ruim, é melhor que venha da empresa do que do corredor.

## O erro que ninguém anotou e a mudança que ninguém pedira
A cena é composta e fictícia. Em março, o plano da Três Ribeiras ganhou uma linha nova: **"pré-requisito: atualizar o banco de dados da coleta de leite antes de julho"**. O sistema da coleta é outro. Roda nos caminhões, conversa com o ERP e pertence a Osmar, que atende os motoristas de madrugada.

Osmar soube pela ata e escreveu a Tales.

**De Osmar para Tales:** "Bom dia. Li que vou trocar o banco da coleta em junho. Junho é pico de safra: 140 caminhões. Quem decidiu, e por quê?"

A mensagem é seca e tem duas perguntas legítimas. Tales foi atrás da resposta antes de escrever. O ensaio de fevereiro tinha falhado ao ligar os dois sistemas. A consultoria concluiu que o banco da coleta era velho demais. O erro não foi copiado em lugar nenhum. A documentação do conector, aberta naquele dia, **não exigia** versão mínima.

Tales tinha três respostas possíveis. Defender o plano, que já estava aprovado, e ganhar a briga por hierarquia. Retirar a linha sem alarde, o que deixaria o projeto sem saber por que falhou. Ou reconhecer que o motivo não existia por escrito e propor uma prova.

**De Tales para Osmar:** "Osmar, você tem razão em perguntar. O pedido veio de um ensaio que falhou, e ninguém guardou a mensagem de erro. O manual não pede banco novo. Não vou pedir que você mexa em nada com base nisso. Proponho repetir o ensaio em uma cópia, com você olhando, na semana que for melhor. Se passar, a linha sai do plano. Se falhar, levo a você a mensagem, o caminho menor que existir e a data que cabe na safra. E, se um dia for preciso trocar, quem fica acordado naquela noite sou eu também."

Osmar ofereceu uma cópia e impôs uma condição: dados de rotas sem os telefones dos motoristas. O ensaio falhou de novo, em três minutos, e desta vez alguém copiou a mensagem. Era um certificado vencido **do lado do projeto**. Resolvido, a ligação funcionou com o banco antigo.

| | trocar o banco em junho | repetir a prova |
|---|---|---|
| quem ganha se der certo | o projeto | os dois |
| quem atende se der errado | Osmar, com 140 caminhões | ninguém: é uma cópia |
| custo certo | 25 dias de equipe | 4 dias |
| o que se aprende | nada, se funcionar por acaso | a causa |

**O preço da escolha.** Foram quatro dias, e a consultoria ficou exposta. Tales tratou disso em particular e pediu uma regra, e não uma desculpa: ensaio que falha gera mensagem copiada, hora e versão, no mesmo dia. A ata seguinte registra "causa: certificado do projeto; o banco da coleta permanece". Escrever a causa certa, mesmo quando é sua, é o que faz o próximo "preciso que você mude" ser ouvido.

É prática da autora: antes de pedir que outra equipe corra um risco, mostre que não há caminho sem ele. As cinco linhas de um pedido assim estão em [aula:partesplano]. Aqui havia um agravante próprio das trocas de versão. **A data do fornecedor empresta autoridade a qualquer pedido.** "É por causa do fim do suporte" encerra discussões que deveriam começar.

::: exercicio Responda ao pedido que chegou pela ata
Você cuida do sistema da folha de pagamento. A ata de um projeto de troca de ERP diz: "folha migra para a versão nova em novembro (pré-requisito)". Ninguém falou com você. Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Vi na ata que a folha entra como pré-requisito em novembro. Quero ajudar o prazo de vocês, e preciso entender o motivo: que teste falhou, com que mensagem, e o que o manual exige? Novembro tem a primeira parcela do décimo terceiro, e um erro ali atinge todo mundo de uma vez. Posso oferecer uma cópia do ambiente para repetir o teste na semana que vem. Se a troca for mesmo necessária, proponho fevereiro. Até lá, peço que a ata registre 'em avaliação com a folha'."

**Correção, de 0 a 5.** Reconhece o objetivo do outro (1). Pede evidência, e não justificativa (1). Explica o risco com um fato do calendário (1). Oferece um caminho concreto (1). Corrige o registro (1). Perde um ponto a resposta que só diz "não fui consultado": é verdade, e não move nada.
:::

**Um degrau acima.** Uma principal procura no plano toda tarefa cujo dono não estava na sala. Uma diretora repara que o projeto tem orçamento, e a coleta não. Enquanto for assim, todo pré-requisito será um custo empurrado para quem não foi ouvido, e a resposta será "não" até virar briga. Uma verba do projeto para as equipes vizinhas compra mais cooperação do que uma ordem.

## Quando a data vira argumento de venda
Quem vende a troca tem motivo para mostrar a data grande e o resto pequeno. Os inspetores da ONU já tinham notado que os fornecedores lançam versões a cada quatro ou cinco anos e param de atender as antigas pouco depois [@jiu2012, p. 6]. Você ouvirá do vendedor, da consultoria e, às vezes, da própria equipe de tecnologia, que também quer aprender o sistema novo.

Isso não faz ninguém desonesto. Faz de cada um uma fonte com interesse, inclusive quem vende suporte de terceiros e quem prefere não ter projeto nenhum. Quatro perguntas tiram a pressa da frase:

1. **Qual promessa acaba, e onde está escrito?** Peça o endereço da página, e não o slide.
2. **A data vale para a minha versão?** No caso da SAP, a página fala dos três pacotes de melhoria mais recentes [@sapmanut]. Quem está em um anterior precisa perguntar.
3. **O que muda se decidirmos em seis meses?** Se houver resposta, é um prazo. Se não houver, é um desconto de fim de trimestre.
4. **Que condição vem junto?** O documento da HMRC diz que a manutenção estendida existe para clientes que se comprometem a migrar [@hmrc2026, seção 1.1]. A página pública da SAP descreve o cliente que precisa de mais tempo para converter e não escreve essa condição [@sapmanut]. As duas frases não dizem a mesma coisa. O seu contrato é que decide.

## "Isso é um sótão": o trabalho de dez anos de alguém
Na reunião da Três Ribeiras, foi o próprio Raul quem chamou os 900 programas de sótão. Poucos repararam. Duas semanas depois, em uma apresentação para a diretoria, um consultor repetiu a palavra, com a foto de um cômodo cheio de caixas. Raul estava na segunda fila.

É a mesma palavra, e não é a mesma frase. Dita por ele, era cansaço e uma dose de humor. Dita por quem chegou há um mês, é um julgamento sobre dez anos de noites de fechamento.

Mohammad Mehrizi, Joan Rodon Modol e Milad Zafar Nezhad acompanharam quatro empresas de software que abandonaram uma tecnologia antiga. Em duas delas, desenvolvedores jovens ou recém-chegados tinham pressa em desacreditar **tudo** o que era velho. Os gestores precisaram gastar tempo separando o que estava obsoleto do que ainda servia [@mehrizi2019, p. 148 e 149]. E, para passar os dados ao sistema novo, foi preciso aprender **mais** sobre o antigo, e não menos [@mehrizi2019, p. 161]. O lado do desligamento está em [aula:dualrun]. O que interessa aqui é quem detém esse aprendizado: a pessoa que acabou de ver o seu trabalho em uma foto de depósito.

Tales percebe que Raul parou de responder às perguntas. Nada de hostil: respostas certas, curtas, no fim do dia. Ele cogita pedir ao chefe de Raul que cobre. Cogita um elogio público, que soaria a remendo. Escolhe outra coisa. Senta com Raul e pergunta: "destes 360 que ficam, quais você faria de novo do mesmo jeito?". São 41. Raul conta por que um deles existe: em 2019, o padrão arredondava o leite por tanque, e a cooperativa de produtores perdeu dinheiro até ele corrigir.

A lista dos 41 entra no plano com o nome de Raul e com o motivo de cada um. Os outros 319 viram trabalho comum. E a apresentação ganha uma correção de Tales, dita na mesma sala em que a foto apareceu: "aquele cômodo pagou o produtor certo por sete anos. Vamos levar o que ele sabe e deixar as caixas".

**O que isso custou.** Uma semana de Tales e alguma irritação do consultor. E não resolveu a pergunta que Raul não fez em voz alta: **o que eu vou fazer depois?** Se a empresa ainda não sabe, a resposta honesta é "não sei, e até março vou saber". Pedir a alguém que ajude a encerrar o próprio trabalho, sem falar do dia seguinte, é pedir demais.

::: exercicio Corrija na mesma sala
Em uma apresentação, alguém da sua equipe chamou de "gambiarra" uma solução mantida há anos por uma pessoa presente. Você conduz a reunião. Escreva o que diz naquele minuto, em até três frases, e o que faz no dia seguinte.
:::
::: solucao
Na hora: "Um ajuste: essa solução segurou o fechamento por seis anos, com o que havia. Ela tem limites, e vamos falar deles. Bete, o que não pode se perder quando a gente trocar?" No dia seguinte: conversa com quem falou, sem plateia, sobre o efeito da palavra; e com Bete, sobre o que ela quer fazer no sistema novo.

**Correção, de 0 a 5.** Corrige no mesmo lugar em que aconteceu (2). Não nega os limites da solução (1). Dá à pessoa um papel de conhecimento, e não de homenagem (1). Trata de futuro com ela, sem prometer o que não pode (1).
:::

**Um degrau acima.** Uma principal inclui no plano a coluna "quem sabe" e trata a saída dessa pessoa como risco do projeto. Uma diretora pergunta por que o conhecimento de 900 programas ficou com uma pessoa durante dez anos. Alguém economizou uma segunda contratação todo ano. A conta chegou agora, e não é de Raul.

# agora
## A folha da data, preenchida
Uma página, atualizada uma vez por semestre, com dono. Esta é a da Três Ribeiras; o que não é da SAP foi inventado.

| Pergunta | Resposta |
|---|---|
| Que promessa acaba, e quando? | manutenção padrão, no fim de 2027; estendida, no fim de 2030 |
| Onde está escrito, e quando foi lido? | página de manutenção da SAP, em 30/12/2026; confirmação pedida por carta |
| Que peça acaba antes, entre as que sustentam o sistema? | a confirmar: fabricante e versão do banco de dados |
| Que caminho deixa de existir, e em que data? | conversão, no fim de 2030, se o banco for de terceiros |
| Quanto a operação aguenta parada? | 36 horas; 32 no plano |
| O que é usado? | 360 programas; 540 em observação, com campainha |
| Última data segura para começar | janeiro de 2029 menos o atraso que não queremos arriscar |
| O que nos faria mudar de caminho? | venda da fábrica; ensaio de conversão em até 32 horas |
| Quem sabe, e o que vai fazer depois? | Raul; conversa marcada para março |

A sétima linha usa o teorema da parte 4. Dezoito meses antes do fim de 2030 é julho de 2029. Com seis meses de atraso possíveis, a chance fica em 85% começando em janeiro de 2029. Para 95%, julho de 2028. A diretoria escolhe a chance; a data sai dela.

## Os primeiros trinta dias
1. **Semana 1. Leia.** O contrato, os aditivos e a página do fornecedor. Anote as sete promessas e o prazo de validade técnica.
2. **Semana 1. Ligue o contador.** O registro de uso de programas precisa de tempo, e cada mês perdido não volta.
3. **Semana 2. Monte a tabela das peças**: banco, sistema operacional, Java, certificados, conectores, com dono e data.
4. **Semana 2. Pergunte à operação** quantas horas ela aguenta e em que semanas do ano a resposta é zero.
5. **Semana 3. Meça uma parada**, mesmo que com uma cópia velha. Um número ruim é melhor que um adjetivo.
6. **Semana 4. Escreva os caminhos em uma folha**, com a linha "ficar" preenchida, e leve três perguntas à diretoria, e não uma proposta.

Nada disso compromete a empresa com um caminho, e quase nada precisa de fornecedor. Uma proposta comercial recebida depois desses trinta dias é lida de outro jeito.

## Quando pagar para ficar é a resposta certa
- **A empresa ou a fábrica será vendida, unida ou fechada**, e isso tem data.
- **Outra troca grande está no meio.** No Brasil, os dois sistemas de tributos sobre o consumo convivem por anos; duas mudanças fiscais e de versão no mesmo semestre disputam as mesmas pessoas. Veja [aula:ibscbs].
- **Falta gente agora, e há contratação com nome e mês.**
- **O sistema é pequeno, isolado e sem regra que mude**, e uma cópia para consulta resolveria se ele parasse.

Em todos os casos, a decisão de ficar leva três coisas escritas: o motivo, a data em que será revista e o fato que a derrubaria antes. Sem as três, é adiamento com nome bonito.

## Uma conversa com quem paga
Ivone abre: "Me convença de que não é medo do fornecedor".

Uma resposta possível, em um minuto: "O sistema não para em janeiro de 2028. O que para é a mudança de lei incluída no preço normal, e isso custa 200 mil por ano até 2030. O que me preocupa é outra data: no fim de 2030, dependendo do nosso banco, um dos caminhos some, e o que resta custa 11 milhões. Para chegar lá com folga, precisamos começar até meados de 2028. Hoje eu não peço os 8 milhões. Peço 90 mil e trinta dias para medir quatro números. Se eles disserem que podemos esperar, eu mesmo defendo a espera."

Repare no que ela faz. Dá o custo de ficar antes de ser perguntada. Troca a data do fornecedor pela data que importa. Pede pouco. E diz o que a faria concordar com Ivone. A pergunta seguinte costuma ser "e se for vendida?", que é a que Tales queria ouvir.

## Se você é a equipe inteira
Em uma empresa pequena, o ERP costuma ser alugado ou mantido por um parceiro, e a data chega por e-mail. Três coisas resolvem quase tudo. Peça ao parceiro, por escrito, **até quando a legislação será entregue** para a sua versão. Exporte uma vez por ano os seus cadastros, saldos e notas em um formato que outra pessoa consiga abrir, e abra. E escolha na agenda a pior semana do ano para uma mudança, para poder dizer não a ela em janeiro.

## Exercícios
::: exercicio 1. Qual promessa acabou?
Diga qual das sete promessas falhou em cada caso e quem deveria ser chamado: (a) a nota fiscal passou a ser recusada depois de uma mudança de regra; (b) o servidor novo não aceita instalar o sistema; (c) um pesquisador publicou uma falha, e não há correção; (d) o atendimento responde "isso foi resolvido na versão seguinte".
:::
::: solucao
(a) Mudança exigida por lei: fiscal e fornecedor, com prazo de horas. (b) Compatibilidade: infraestrutura; talvez uma máquina virtual antiga ganhe meses. (c) Correção de segurança: segurança da informação decide o que isolar já. (d) Correção de defeito: existe quem atenda, e a promessa de consertar acabou. Muita gente confunde (d) com "ainda temos suporte".

**Correção:** um ponto por item, e um por dizer que (a) é o único que pode parar o faturamento no mesmo dia.
:::

::: exercicio 2. Quantos anos cabem?
Com 10 anos de dados, um ensaio parou 44 horas. Com 4 anos, 26 horas. O limite é 30, e o plano quer 3 horas de reserva. Quantos anos levar? O que um terceiro ensaio deveria testar?
:::
::: solucao
Cada ano pesa $(44-26)/(10-4) = 3$ horas; a parte fixa é $26 - 12 = 14$. No plano, $14 + 3n \le 27$, então $n \le 4{,}33$: quatro anos, com 26 horas, que já foram medidas. O terceiro ensaio testa se a relação é reta: com sete anos, a previsão é 35 horas. **Correção:** inclinação (1), parte fixa (1), reserva usada (1), escolha de quatro (1), terceiro ponto fora dos dois primeiros (1).
:::

::: exercicio 3. O programa que não apareceu
Um programa é usado em média uma vez a cada três anos, sem calendário. Qual é a chance de não aparecer em 18 meses de registro? Quantos anos de registro seriam precisos para essa chance cair a 5%? O que você faria em vez de esperar?
:::
::: solucao
A chance é $e^{-1{,}5/3} = e^{-0{,}5} \approx 61\%$. Para 5%, $e^{-t/3} = 0{,}05$ dá $t = 3\ln 20 \approx 9$ anos. Ninguém vai esperar nove anos. Pergunta-se a quem cuida de emergência, fiscal e jurídico, e usa-se a campainha: bloquear com aviso, enquanto religar é barato. **Correção:** as duas contas (2), dizer que o registro não resolve o caso raro (1), propor as pessoas certas (1) e um mecanismo reversível (1).
:::

::: exercicio 4. Demonstre quando esperar não vale
Um caminho custa $C$ hoje e continuará custando $C$ no ano que vem, com probabilidade $1-q$. Com probabilidade $q$, deixa de existir, e o substituto custa $C + X$. Ficar um ano custa $m$. Esperar traz uma informação que, em média, economiza $I$. Mostre quando esperar compensa. Aplique a $q = 0$ e a $q = 1$.
:::
::: solucao
Começar hoje custa $C$. Esperar custa, em média, $m + (1-q)C + q(C+X) - I = C + m + qX - I$. Esperar compensa exatamente quando $I > m + qX$.

Com $q = 0$, a condição é $I > m$: vale esperar se a informação paga a cobertura. Com $q = 1$, é $I > m + X$, e $X$ costuma ser grande. Na Três Ribeiras, $m = 0{,}2$ e $X = 11 - 6 = 5$ milhões. No último ano antes do fim da ferramenta, só uma informação que valha mais de 5,2 milhões justifica esperar. **Limite:** o modelo tem uma decisão só e ignora desconto no tempo e a chance de atraso.
:::

::: exercicio 5. O benefício que não é benefício
Uma proposta diz: "o projeto de 5 milhões protege uma receita de 600 milhões por ano". Reescreva a frase com perda esperada. Use: parada grave custa 4 milhões; sem projeto, chance de 12% ao ano; com projeto, 3%.
:::
::: solucao
"O projeto custa 5 milhões e reduz a perda esperada com paradas graves em 360 mil por ano: 9 pontos de chance vezes 4 milhões. Sozinho, isso não o paga em dez anos. Ele se justifica se somarmos..." e aí entram os outros benefícios, com número. **Correção:** a conta (2), admitir que ela sozinha não paga o projeto (2), dizer de onde vieram as probabilidades (1). Se ninguém souber, apresente uma faixa e diga em que chance a decisão vira.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 6. A rede de hemocentros
A Rede Ipê, fictícia, tem 11 hemocentros públicos e um sistema de gestão cuja versão perde o suporte em 14 meses. Os dados do caso discordam, de propósito.

- O fornecedor diz que a versão nova "é a mesma, com outra cara". A lista de mudanças tem 212 páginas.
- A tecnologia pede 9 meses. Na última atualização, prometeu 6 e levou 11.
- A diretora médica diz que não aceita parada maior que 4 horas. O registro mostra duas paradas de 7 horas no ano passado, com operação em papel.
- Um prestador de fora oferece manter a versão antiga por 40% do preço. O contrato dele não fala em mudanças exigidas pela vigilância sanitária.
- Nilza, que mantém as ligações com os laboratórios, se aposenta em 10 meses. Ninguém mais conhece o código.
- O registro de uso mostra 70% dos relatórios parados. Entre eles está o de rastreio de bolsas em caso de contaminação.
- A verba deste ano precisa ser usada em 5 meses. A do ano que vem não está garantida.
- Uma enfermeira avisou, por e-mail, que a tela de liberação de bolsas mudou de ordem na versão nova. O e-mail foi respondido com "será coberto no treinamento".

O que você recomenda? Escreva uma página: o caminho, as duas primeiras ações e o que faria você mudar de ideia.
:::
::: solucao
**O que precisa aparecer em qualquer resposta.** O rastreio de bolsas é o uso raro que não pode falhar: parado no registro e obrigatório. A ordem da tela de liberação é risco para paciente, e a resposta dada à enfermeira não serve; ela precisa testar com casos reais, e alguém com autoridade clínica precisa aprovar a tela. Nilza é o prazo mais curto: 10 meses, antes dos 14.

**Caminho A: atualizar, começando agora.** Usa a verba, aproveita Nilza e termina no limite: 9 meses prometidos e 11 pelo histórico deixam três de folga. Exige acordo sobre a parada, e o número honesto talvez fique entre as 4 horas pedidas e as 7 vividas em papel, com um plano de papel ensaiado.

**Caminho B: ficar com o prestador por um ano, com projeto.** Defensável se o contrato passar a incluir as mudanças da vigilância sanitária e se Nilza começar a passar o conhecimento já. Perde a verba do ano, e o segundo ano pode não vir.

**Resposta fraca:** escolher B pelo preço, sem notar a lacuna sanitária; ou A pelo prazo, sem notar a tela.

**Duas primeiras ações possíveis:** sentar a enfermeira diante da versão nova ainda nesta semana, e combinar com Nilza uma pessoa ao lado dela dois dias por semana, com a concordância dela e sem pedir que adie a aposentadoria.

**Critérios, de 0 a 10.** Protege o rastreio (2). Leva a sério o aviso da enfermeira (2). Usa o histórico, e não a promessa (1). Percebe o prazo de Nilza e trata a pessoa com respeito (2). Vê a lacuna no contrato do prestador (1). Diz o que faria mudar de ideia (2). Em um caso real, a decisão clínica é de quem responde por ela.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto tempo antes do fim do suporte as empresas começam a trocar de versão, e o que distingue quem começa cedo?

**Método.** Entrevistas curtas com 20 empresas brasileiras do mesmo porte, com reconstrução de datas a partir de documentos: primeira menção em ata, orçamento aprovado, contrato, estreia.

**Dado.** As quatro datas, a versão, a quantidade de programas próprios e quem levou o assunto à diretoria.

**Análise.** Distribuição da antecedência e comparação qualitativa entre as cinco mais cedo e as cinco mais tarde.

**Ameaças.** Quem se atrasou muito aceita menos o convite. A memória arruma as datas; por isso o documento vale mais que a lembrança. Vinte empresas servem para levantar hipóteses, e não para estimar o país.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** A última data segura para começar é o prazo menos a duração menos o atraso que se aceita. Com dois ensaios se estima a parte fixa e a variável da parada, e só um terceiro testa a reta. Esperar compensa quando a informação vale mais que a cobertura somada ao risco de perder o caminho.

**Lido na fonte, em 30 de dezembro de 2026.** As datas e condições de SAP, Oracle, Microsoft e TOTVS. Elas mudam. Leia de novo antes de decidir.

**Observado, com limites.** Fornecedores influenciam a decisão ao retirar o suporte, em 23 organizações [@feldman2016]. O prazo não apareceu como fator significativo em 84 respostas na África do Sul [@mushayi2021]. Ter correção disponível não garante que ela seja aplicada [@murciano2024].

**Aposta desta aula.** Medir uso, parada e peças antes de pedir proposta melhora a decisão. Parece sensato, e não encontramos, nesta busca, um estudo que compare empresas que fizeram e que não fizeram isso.

**Até onde lemos.** Das 32 obras desta aula, 12 foram lidas só no resumo. Delas dissemos só o que o resumo diz. As páginas dos fornecedores foram lidas inteiras ou nas partes citadas.

## O que ainda se discute
::: debate A decisão é técnica ou é do negócio?
**É do negócio.** Em dois casos de uma grande empresa, a necessidade do negócio foi um dos principais motivos internos, ao lado da política de risco, e a falta de recursos adiou o que podia ser adiado [@khoo2007].

**É imposta de fora.** O mesmo estudo mostra que depender do pacote dá ao fornecedor influência sobre a decisão [@khoo2007].

**Como juntar.** O fornecedor marca o **quando não mais**. O negócio decide o **para quê**. Projetos em que só a primeira metade foi respondida entregam um sistema novo que faz o mesmo que o velho.
:::

::: debate Muitas mudanças pequenas são melhores que uma grande?
**Sim.** Quem se atualiza sempre nunca enfrenta a obra de 18 meses, e a equipe não perde a prática.

**Depende de quem absorve.** Os contadores noruegueses preferiam a nuvem e perdiam noites perto do prazo do imposto [@bjelland2018].

**O que decide.** Se a empresa tem testes que rodam sozinhos e alguém com essa tarefa no cargo, pequenas. Se não tem, a primeira obra é construir isso.
:::

## Problemas em aberto
::: aberto Quanto custa, de fato, rodar um ERP sem suporte?
Há opiniões de quem vende e pouca medida independente. **Como investigar:** com seguradoras ou auditorias, comparar incidentes e multas em empresas do mesmo setor, com e sem cobertura, controlando porte e idade do sistema. **Ameaça:** quem fica sem suporte costuma ser diferente em muitas outras coisas.
:::

::: aberto O que a empresa perde quando descarta os 540?
Projetos contam os programas eliminados e raramente voltam para ver o que fez falta. **Como investigar:** registrar por dois anos cada chamado causado por algo descartado. **Ameaça:** a pessoa que sente falta pode refazer em planilha e não contar.
:::

## O que faria esta aula mudar de conselho
Fornecedores que tornassem a conversão reversível, ou contratos que garantissem a ferramenta sem data de fim: esperar voltaria a ser barato. Um estudo independente mostrando que empresas com suporte de terceiros vão tão bem quanto as outras, inclusive em mudanças de lei. Ou ferramentas que reescrevessem e testassem programas próprios com tão pouca conferência humana que o sótão deixasse de pesar.

## Se você guardar quatro frases
1. Pergunte qual promessa acaba. "Suporte" são sete.
2. A data que importa é a do caminho que some, e não a do cartaz.
3. O que não rodou em um ano pode ser o que você não pode perder; ponha campainha antes de apagar.
4. Só fique se souber dizer o que saberá depois que não sabe hoje.
