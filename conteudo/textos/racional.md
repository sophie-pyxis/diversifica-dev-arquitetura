# ideia
## Racionalizar é decidir o fim de cada sistema, e não contar quantos existem
A primeira passada deu quatro destinos a cinco sistemas. Falta uma definição que aguente a pressão de uma diretoria com pressa, porque a palavra racionalizar circula com pelo menos dois sentidos.

No sentido de quem audita, racionalizar aplicações é ajustar o conjunto para ganhar eficiência, reduzir complexidade e repetição e baixar o custo de propriedade. O órgão de auditoria do Congresso dos Estados Unidos, o GAO, usa essa descrição e lista cinco caminhos: aposentar o que é velho e vale pouco, modernizar o que é velho e vale muito, eliminar o repetido, padronizar a tecnologia e consolidar [@gao2016, p. 4]. No sentido de quem apresenta o slide, racionalizar é baixar um número: de 120 sistemas para 80.

Os dois sentidos parecem iguais até o dia em que se chocam. Juntar três sistemas pequenos dentro de um grande baixa a contagem em dois e pode aumentar o custo, porque o grande agora precisa mudar com cuidado triplo. Separar um sistema em dois sobe a contagem e pode tirar um risco enorme do caminho.

::: definicao Racionalização de aplicações, nesta aula
Dada uma carteira de sistemas, escolher para cada um um destino, com responsável, data e condição de revisão, de modo que o **conjunto** cumpra as mesmas obrigações e entregue o mesmo valor, ou mais, com menos custo que sai do caixa ou menos risco. O número de sistemas é uma consequência. Quando ele vira a meta, a definição deixa de valer.
:::

A palavra **conjunto** é a parte exigente. Um sistema sozinho quase nunca explica a própria conta: ele divide servidor, equipe, contrato e dados com os vizinhos. A parte sobre a execução mostra, com números, que a soma das melhores decisões individuais pode ser uma decisão coletiva ruim.

## Quatro destinos cabem em três perguntas sobre o que fica
Manuais trazem listas com quatro, cinco, seis e sete destinos. O guia de março de 2026 do Departamento de Defesa dos Estados Unidos usa seis: reter, trocar de hospedagem, trocar de plataforma, refatorar, substituir e aposentar [@dow2026, p. 14]. Decorar listas ajuda pouco. O que separa um destino do outro é o que acontece com três coisas: a **função** que o sistema cumpre, os **dados** que ele guarda e a **peça** que está rodando.

| Destino | A função | Os dados | A peça |
|---|---|---|---|
| Manter | Continua | Continuam | Continua, sem projeto novo |
| Investir | Cresce | Crescem | Continua e muda |
| Migrar | Continua | Vão para outro lugar | Acaba |
| Aposentar | Acaba | Vão para um arquivo ou são eliminados | Acaba |

Leia a tabela pela última coluna. Migrar e aposentar terminam igual, com uma peça desligada. A diferença está na primeira: quem migra promete que alguém vai continuar conseguindo fazer o que fazia. Boa parte dos projetos que dizem aposentar um sistema está, sem perceber, migrando uma função que ninguém listou.

Leia agora a segunda coluna. Em nenhuma linha está escrito "somem". Dado sem destino é a pendência mais comum e a mais séria, e volta na parte sobre o que dá errado.

## A ideia dos dois eixos nasceu em outro lugar, e foi mudando de assunto
Cruzar valor com saúde técnica lembra as matrizes de carteira que a administração usa para produtos e negócios. A história dessas matrizes, e o risco de tomar cor por medida, está em [aula:mapacap]. Aqui interessa a versão para sistemas, que chegou por três estradas.

A primeira é a da **manutenção de software**. Nos anos 1990, pesquisadores passaram a tratar o sistema antigo como um problema de decisão, com métodos para escolher entre manter, reformar e trocar. A segunda é a da **carteira de aplicações**. O trabalho de Fabriek, Brinkkemper e van Dullemen, citado na primeira passada, já avisava em 2007 que racionalizar não traz retorno automático. A terceira é a do **governo**. Em 2012, os Estados Unidos criaram uma revisão anual da tecnologia comum dos órgãos federais e passaram a recomendar a racionalização como meio de economizar [@gao2016, p. 3-4].

A terceira estrada explica o sotaque de corte de despesa que a palavra carrega. Vale perguntar, antes de começar, por qual estrada a sua diretoria chegou.

## Aposentar tem uma teoria própria, e ela é jovem
Durante décadas, a pesquisa em sistemas de informação estudou como as organizações adotam tecnologia. O fim recebeu pouca atenção. Brent Furneaux e Michael Wade fizeram essa observação em 2011 e propuseram tratar a **descontinuação** como assunto próprio [@furneaux2011].

O estudo deles entrevistou gestores e depois aplicou um questionário a dirigentes de tecnologia de organizações dos Estados Unidos e do Canadá. Três fatores se ligaram a uma intenção maior de substituir: o sistema não dá conta do que se pede, o suporte está acabando e ele está pouco integrado aos outros. O terceiro é o mais instrutivo. A pouca integração facilita a saída. O inverso também vale como leitura: o sistema mais amarrado é o que fica, tenha ou não valor.

Há um resultado que contraria a intuição. O dinheiro já investido **não** apareceu reduzindo de forma significativa a intenção de trocar, embora a teoria e as próprias entrevistas sugerissem que sim [@furneaux2011]. Seis anos depois, os mesmos autores voltaram ao tema com 112 gestores, no estudo citado na primeira passada, e encontraram o investimento agindo por outro caminho: ele aumenta a percepção de **risco** da troca, e o risco segura a decisão. Os dois achados cabem juntos. Em voz alta, ninguém diz "já gastamos muito". Diz "é arriscado mexer".

::: limite O que se mede quando se mede intenção
Os dois trabalhos perguntam se a pessoa **pretende** substituir. Entre a intenção e a tomada desligada existe um projeto inteiro. Dos trabalhos que achamos, só um acompanha o processo até o fim, e com quatro empresas. Ele aparece mais adiante.
:::

## Vizinhas que respondem a outra pergunta
Cinco palavras aparecem na mesma reunião e pedem decisões diferentes.

| Palavra | Pergunta | Onde ela falha sozinha |
|---|---|---|
| Racionalizar | Que futuro cada sistema deve ter? | Vira lista sem execução |
| Consolidar | Dá para juntar os que fazem a mesma coisa? | Supõe que fazem mesmo a mesma coisa |
| Modernizar | Como trocar a tecnologia do que fica? | Moderniza o que deveria acabar |
| Aposentar | Como desligar sem deixar ninguém na mão? | Começa pelo mais simples, e não pelo que importa |
| Cortar custo | Quanto deixa de sair do caixa? | Troca despesa por risco sem avisar |

A primeira contém as outras. Uma boa racionalização pode terminar com zero sistemas a menos, se descobrir que os cinco são necessários e que o dinheiro faltava em um deles. Uma diretoria que não aceita esse resultado pediu um corte, e é mais honesto chamá-lo assim.

## Repetição pode ser desperdício e pode ser segurança
A lista de caminhos do GAO traz "eliminar o repetido" sem ressalva. Existe uma tradição que desconfia desse item desde 1969, quando o cientista político Martin Landau publicou um artigo sobre repetição e sobreposição na administração pública [@landau1969]. Só tivemos acesso à ficha da obra, então o argumento a seguir é desta aula, e a conta é conhecida de qualquer engenheira de confiabilidade.

Se um sistema falha em 1% dos dias e um segundo, independente, também, os dois juntos param em $0{,}01 \times 0{,}01 = 0{,}0001$ dos dias, ou um dia em dez mil. A repetição comprou cem vezes mais segurança. A palavra decisiva é **independente**. Dois sistemas no mesmo servidor, com o mesmo fornecedor e a mesma equipe, param juntos, e aí a segunda licença não compra nada.

Daí sai uma pergunta para cada par de sistemas parecidos: **o que precisa quebrar para os dois pararem no mesmo dia?** Se a resposta for "quase qualquer coisa", a repetição é desperdício. Se a resposta for "só um desastre", alguém já paga por um plano de emergência e talvez não saiba.

# imagine
## Onde a garagem ajuda e o que ela esconde
**Onde acerta.** A bicicleta enferrujada e o aluguel são contas separadas. Tirar uma não mexe na outra, e é assim que o servidor se comporta com a sua parte do rateio.

**Onde engana.** Quatro bicicletas não dependem umas das outras. Sistemas dependem. A comparação ficaria mais fiel se a bicicleta boa usasse, sem que ninguém soubesse, a corrente da enferrujada.

**O que esconde.** "Ninguém lembra de quem é" parece uma resposta e é uma pergunta em aberto. Alguém pode estar viajando. Pode ser a bicicleta do vizinho que usa a sua garagem uma vez por ano, no Natal. A história também não conta quem fez a vistoria. Se foi quem quer o espaço livre, a ferrugem parece maior.

# preveja
## Tirar é uma solução em que as pessoas pensam menos
Peça ideias para melhorar uma carteira de sistemas e conte quantas começam por acrescentar: uma integração, um painel, uma plataforma. Gabrielle Adams e colegas estudaram essa tendência em oito experimentos com objetos, textos e situações. As pessoas procuram primeiro o que somar e deixam passar melhorias que viriam de retirar. Elas percebiam melhor a opção de tirar quando a tarefa as lembrava disso, quando tinham mais de uma chance e quando estavam com a cabeça menos ocupada [@adams2021].

O estudo não tratou de sistemas. A aplicação aqui é da aula, e ela sugere um gesto barato: na oficina de notas, escreva no quadro "o que podemos deixar de fazer?" **antes** de abrir a rodada. A regra da primeira passada faz isso ao dar ao fim um lugar na lista de destinos.

## Quem cuida do sistema também se engana sobre o uso
A previsão mais arriscada desta aula é "ninguém usa isso". Uma equipe da Universidade Técnica de Munique foi conferir previsões assim na resseguradora Munich Re. O sistema estudado calculava danos, tinha 8 anos e atendia cerca de 150 especialistas em mais de dez países [@juergens2011, p. 5].

Três pessoas que trabalhavam nele disseram, em separado, de quanto em quanto tempo cada função era usada. Deram a mesma resposta para 8 de 76 funções. O índice de concordância que desconta o acaso ficou em 0,21, e subiu a 0,59 quando as respostas foram agrupadas em quatro faixas largas [@juergens2011, p. 6].

Depois veio a medição de cinco meses. Das 53 funções que puderam ser acompanhadas, 15 não foram usadas nenhuma vez, ou 28%. O uso real se afastou muito do previsto em 43% das funções para a pessoa responsável pelo produto, em 40% para quem desenvolvia dentro da empresa e em 55% para quem desenvolvia fora [@juergens2011, p. 7].

O detalhe que mais ensina está em uma tabela pequena. Das 15 funções paradas, 5 surpreenderam as três pessoas e outras 6 surpreenderam ao menos uma. Só em 4 as três já esperavam um intervalo de uso maior que o estudo [@juergens2011, p. 7-8]. Pergunte e **também** meça: as duas fontes erram, e erram em lugares diferentes.

::: limite Um sistema só
É uma empresa, um sistema e três pessoas. O percentual de 28% não é uma taxa do setor. O que se transporta é a forma do erro: gente experiente discorda sobre fatos que poderiam ser medidos.
:::

## "Sem uso" não é sinônimo de "sem necessidade"
A mesma equipe voltou ao sistema com um período maior. Em dois anos de observação, 25% dos métodos do programa nunca foram executados [@eder2012, p. 6]. Parece um convite à tesoura.

Então eles perguntaram por quê. Em uma amostra de 27 casos de código parado que mesmo assim tinha recebido manutenção, 9 eram de fato desnecessários e outros 4 já tinham sido apagados ou movidos [@eder2012, p. 6]. Nos demais havia razões, e parte do código parado cuida de erros: ele existe para o dia em que algo falha [@eder2012, p. 7]. Em alguns casos, a investigação descobriu um defeito. A função estava parada porque ninguém a tinha ligado direito à tela.

Traga isso para a carteira. Um sistema silencioso pode ser lixo, pode ser extintor de incêndio e pode ser uma porta que emperrou. O silêncio é igual nos três. O destino, não.

## O número de sistemas prevê mal o custo
Outra previsão comum: menos sistemas, menos despesa, na mesma proporção. Pouya Aleatrati Khosroshahi, Jannis Beese e Stephan Aier analisaram dados de 3.656 aplicações de uma montadora global. O que se associou ao custo de operação e ao número de incidentes foram características de cada aplicação: quantas interfaces ela mantém, quantos processos apoia, quantos dados de negócio usa e quantas pessoas atende. A força da associação mudou conforme o tipo de aplicação [@khosroshahi2016].

É correlação, em uma empresa só. Ainda assim, ela muda a pergunta. Aposentar dez sistemas isolados mexe pouco na conta se o custo mora nas ligações de outros três. Antes de prometer percentual, olhe para as ligações.

## Custos sobem depressa e descem devagar
A cascata da primeira passada mostrou 300 virando 90. Quem estuda custos conhece esse comportamento em escala de empresa. Otávio Ribeiro de Medeiros, Patrícia de Souza Costa e César Augusto Tibúrcio Silva, da Universidade de Brasília, examinaram 198 empresas brasileiras com dados de 1986 a 2002. Quando a receita subia 1%, as despesas de vendas, gerais e administrativas subiam 0,549%. Quando a receita caía 1%, elas caíam 0,30% [@medeiros2005, p. 53].

O padrão repete o que Anderson, Banker e Janakiraman tinham visto em empresas dos Estados Unidos. No Brasil houve uma diferença incômoda: a assimetria não diminuiu quando se olharam períodos mais longos [@medeiros2005, p. 53-54].

```svg alt="Barras: quando a receita sobe 1%, a despesa sobe 0,55%; quando a receita cai 1%, a despesa cai só 0,30%" legenda="Verde é a receita e amarelo é a despesa de vendas, geral e administrativa, em 198 empresas brasileiras. Compare a altura das duas barras amarelas: a descida é pouco mais da metade da subida."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="30" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Sobem juntas, descem separadas</text><path d="M30 160H370" stroke="#94a3b8" stroke-width="2"/><rect x="60" y="60" width="70" height="100" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="95" y="52" font-size="15" text-anchor="middle" fill="#34d399">+1%</text><rect x="140" y="105" width="70" height="55" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="175" y="97" font-size="15" text-anchor="middle" fill="#facc15">+0,55%</text><rect x="240" y="160" width="70" height="100" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="275" y="280" font-size="15" text-anchor="middle" fill="#34d399">-1%</text><rect x="320" y="160" width="60" height="30" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="348" y="210" font-size="15" text-anchor="middle" fill="#facc15">-0,30%</text><text x="95" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">receita</text><text x="175" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">despesa</text><text x="275" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">receita</text><text x="350" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">despesa</text></svg>
```

O estudo mede receita e despesa, e não desligamento de sistemas. A ponte é desta aula, e o mecanismo é o mesmo: contratos, equipes e prédios foram montados para crescer, e ninguém os desmonta no mesmo dia em que o motivo some. Quem promete economia precisa dizer **quem** vai cancelar **qual** pagamento, e **quando**.

# rodar
## Sessenta dias de silêncio dizem pouco sobre um uso anual
O Banco Alameda vai observar o relatório antigo por 60 dias, e exige que esse período inclua o fechamento do ano. Por que a exigência? Dá para medir o que 60 dias quaisquer deixam passar.

Imagine alguém que usa o sistema de tempos em tempos, a cada $T$ dias. Você não sabe em que ponto do ciclo essa pessoa está hoje. Se a janela de observação dura $w$ dias, a chance de o uso cair dentro dela é

$$ p(w) = \min\left(1, \frac{w}{T}\right) $$

A tabela traz essa chance para três ciclos. Cada casa é a espera dividida pelo ciclo, com teto de 100%.

| Quem usa | Ciclo | 30 dias | 60 dias | 90 dias | 365 dias |
|---|---|---|---|---|---|
| Uma vez por mês | 30 dias | 100% | 100% | 100% | 100% |
| Uma vez por trimestre | 91 dias | 33% | 66% | 99% | 100% |
| Uma vez por ano | 365 dias | 8% | 16% | 25% | 100% |

A segunda conta começa com um palpite: 30% de chance de existir um uso anual que ninguém mencionou. A cada janela sem sinal, o palpite é corrigido pela regra de Bayes, que diz quanto uma observação deve mudar uma crença. O silêncio tem duas explicações: o uso existe e escapou, ou o uso não existe. O palpite novo é a parte da primeira explicação no total das duas.

| Dias de silêncio | Chance de um uso anual escapar | Existe e escapou | Não existe | Palpite corrigido |
|---|---|---|---|---|
| 60 | 83,6% | 30% de 83,6% = 25,1% | 70% | 25,1 ÷ 95,1 = 26% |
| 180 | 50,7% | 30% de 50,7% = 15,2% | 70% | 15,2 ÷ 85,2 = 18% |
| 365 | 0% | 0% | 70% | 0 ÷ 70 = 0% |

Refaça a primeira linha no papel, com o seu próprio palpite no lugar dos 30%.

Sessenta dias quase não ensinam nada sobre quem aparece uma vez por ano: o palpite sai de 30% e chega a 26%. A janela serve bem para o uso mensal e deixa passar um terço dos trimestrais.

```svg alt="Dois calendários de doze meses. A janela que começa em março não toca o uso de janeiro; a que cruza dezembro e janeiro toca" legenda="As letras são os meses. As duas janelas azuis têm 60 dias. A de cima passa longe do ponto amarelo; a de baixo o encontra. Quando o calendário dá pistas, a data vale mais que a duração."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O mesmo tamanho, outra data</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">60 dias a partir de março</text><path d="M20 96H380" stroke="#64748b" stroke-width="3"/><rect x="79" y="76" width="59" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="35" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="65" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><text x="95" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="125" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="155" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="185" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="215" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="245" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="275" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><text x="305" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="335" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><text x="365" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><circle cx="34" cy="96" r="9" fill="#facc15"/><text x="250" y="86" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">não viu ninguém</text><text x="20" y="156" font-size="15" text-anchor="start" fill="#a9b7c6">60 dias que cruzam a virada do ano</text><path d="M20 192H380" stroke="#64748b" stroke-width="3"/><rect x="350" y="172" width="30" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><rect x="20" y="172" width="30" height="40" rx="5" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="35" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="65" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><text x="95" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="125" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="155" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><text x="185" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="215" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><text x="245" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><text x="275" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><text x="305" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="335" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><text x="365" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><circle cx="34" cy="192" r="9" fill="#facc15"/><text x="190" y="182" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">viu o uso anual</text><circle cx="34" cy="262" r="8" fill="#facc15"/><text x="50" y="267" font-size="15" text-anchor="start" fill="#e6edf3">uso anual, em janeiro</text><rect x="230" y="252" width="22" height="18" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="260" y="267" font-size="15" text-anchor="start" fill="#e6edf3">observação</text></svg>
```

Há uma saída que não exige esperar um ano inteiro: escolher **quando** observar. A fórmula supõe que a data do uso raro é desconhecida. Em um banco, muitas não são. Fechamento do ano, declaração de imposto, auditoria e campanha têm lugar no calendário. Sessenta dias que incluem dezembro e janeiro valem muito mais que sessenta dias a partir de março. A fórmula não sabe disso, e você sabe.

## Esperar pela metade costuma ser a pior escolha
Observar custa: enquanto o sistema fica no ar, a licença de 90 mil por ano continua sendo paga, 7,5 mil por mês. Desligar cedo demais também custa, se alguém ficar sem o que precisa. Quantos dias compensa esperar?

Chame de $c$ o custo por dia de espera, de $q$ a chance de existir o uso raro e de $D$ o dano se ele for cortado sem aviso. Para $w$ até $T$, o custo esperado é

$$ C(w) = c\,w + q\left(1 - \frac{w}{T}\right) D $$

::: teorema Com ciclo desconhecido, a melhor espera é nenhuma ou inteira
Se o uso raro acontece uma vez a cada $T$ dias, em data desconhecida e uniforme, o custo $C(w)$ no intervalo $[0, T]$ tem mínimo em $w = 0$ quando $qD < cT$ e em $w = T$ quando $qD > cT$.
:::

::: demonstracao
Reescreva o custo juntando os termos em $w$:

$$ C(w) = qD + \left(c - \frac{qD}{T}\right) w $$

É uma reta. Se a inclinação $c - qD/T$ é positiva, o menor valor está na ponta esquerda, $w = 0$. Se é negativa, está na ponta direita, $w = T$. A inclinação é positiva exatamente quando $qD < cT$. Se for zero, todas as esperas empatam. Esperar mais que $T$ só acrescenta custo, porque a chance de escapar já é zero.
:::

Ponha os números do relatório. A licença custa $c = 7{,}5/30 = 0{,}25$ mil por dia, o palpite é $q = 0{,}30$ e o ciclo é $T = 365$. A virada fica em $D = cT/q = 91{,}25/0{,}30 \approx 304$ mil. A tabela compara três esperas, em milhares de reais.

| Dano $D$ | Desligar já | Esperar 60 dias | Esperar 365 dias | Mais barato |
|---|---|---|---|---|
| 50 | 15,00 | 27,53 | 91,25 | Desligar já |
| 304 | 91,20 | 91,21 | 91,25 | Desligar já, por pouco |
| 305 | 91,50 | 91,46 | 91,25 | Esperar o ano, por pouco |
| 1.000 | 300,00 | 265,68 | 91,25 | Esperar o ano |

Para conferir a coluna do meio com dano de 50: a espera custa $60 \times 0{,}25 = 15$; o uso escapa com chance $0{,}30 \times 0{,}836 = 0{,}251$, que vezes 50 dá 12,53; a soma é 27,53.

A virada acontece em torno de 304 mil. Com dano menor, desligue já e resolva a reclamação. Com dano maior, espere o ciclo completo. O meio-termo de 60 dias, que soa prudente em qualquer reunião, perde nos dois casos: paga parte da espera e quase não reduz o risco.

::: limite Onde a reta deixa de valer
O teorema usa um único ciclo, uma data sem pista nenhuma e um dano fixo. Com vários usos raros de ciclos diferentes, a curva ganha dobras, e uma espera intermediária pode vencer. Com pistas do calendário, também. E a probabilidade de 30% é um palpite: refaça a conta com 10% e com 50% antes de decidir. O valor do resultado está na pergunta que ele obriga a fazer, "qual é o dano?", e não nos 304 mil.
:::

O caminho mais barato costuma ser mexer em $D$, e não em $w$. Se o relatório puder voltar ao ar em uma hora, o dano de cortar por engano encolhe, e a espera longa perde o sentido. **Tornar o desligamento reversível vale mais que observar por muito tempo.** A parte sobre os seis portões usa isso.

## O rateio ajuda a dividir a conta e atrapalha a escolher
Agora o servidor. O Alameda paga dois servidores, S1 por 360 mil ao ano e S2 por 60 mil. O S1 abriga o relatório antigo, a agenda de salas e um programa de etiquetas; repartido em três, dá os 120 mil que o slide atribuiu ao relatório. O S2 abriga um portal e uma fila. Um servidor só deixa de ser pago quando **todos** os inquilinos saem.

Aposentar cada sistema tem um custo líquido por ano, já somando o que se gasta para sair, o valor que as pessoas perdem e a licença que acaba. O do relatório é negativo: tirar esse sistema já dá lucro. Os números são inventados e estão em milhares de reais por ano. A primeira tabela traz os dados. A segunda compara três jeitos de decidir.

| Sistema | Servidor | Custo líquido de aposentar | Parte no rateio | Economia segundo o rateio |
|---|---|---|---|---|
| Relatório | S1 | −40 | 120 | 120 + 40 = 160 |
| Agenda | S1 | 25 | 120 | 120 − 25 = 95 |
| Etiquetas | S1 | 30 | 120 | 120 − 30 = 90 |
| Portal | S2 | 15 | 30 | 30 − 15 = 15 |
| Fila | S2 | 70 | 30 | 30 − 70 = −40 |

| Jeito de decidir | Quem sai | Prometido | O que acontece | Realizado |
|---|---|---|---|---|
| Um por um | Relatório | 160 | Nenhum servidor desliga | 0 + 40 = 40 |
| Pelo rateio | Relatório, Agenda, Etiquetas e Portal | 360 | Só o S1 desliga | 360 − 30 = 330 |
| Em conjunto | Relatório, Agenda e Etiquetas | 345 | O S1 desliga | 360 − 15 = 345 |

Em cada linha, o realizado é o preço dos servidores que desligam menos a soma dos custos líquidos de quem saiu. No rateio, essa soma é −40 + 25 + 30 + 15 = 30. Esvaziar também o S2 pioraria o resultado em 25, porque libera 60 e custa 15 + 70 = 85.

Três métodos, três listas. Olhar **um por um** aposenta só o relatório e deixa o servidor inteiro ligado. O **rateio** reparte o preço do servidor em partes iguais entre os inquilinos e trata cada parte como economia: manda aposentar também o portal, promete 360 e entrega 330, porque a fila continua e o S2 não desliga. A escolha **em conjunto** esvazia o S1, não toca no S2 e entrega os 345 que prometeu.

```svg alt="Dois servidores. No S1, relatório, agenda e etiquetas saem e ele é desligado. No S2, o portal sai, a fila fica e o servidor continua ligado" legenda="Cada moldura é um servidor, com o preço por ano. Tracejado quer dizer que saiu. À esquerda, os três saíram e a conta acaba. À direita, sobrou um inquilino e a conta continua inteira."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O servidor sai com o último inquilino</text><rect x="12" y="44" width="182" height="204" rx="12" fill="#111a24" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><text x="103" y="70" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">S1: 360 mil</text><rect x="26" y="84" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="105" font-size="15" text-anchor="middle" fill="#a9b7c6">Relatório ✕</text><rect x="26" y="124" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="145" font-size="15" text-anchor="middle" fill="#a9b7c6">Agenda ✕</text><rect x="26" y="164" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="103" y="185" font-size="15" text-anchor="middle" fill="#a9b7c6">Etiquetas ✕</text><text x="103" y="236" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">desligado</text><rect x="206" y="44" width="182" height="204" rx="12" fill="#111a24" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="70" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">S2: 60 mil</text><rect x="220" y="84" width="154" height="32" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="297" y="105" font-size="15" text-anchor="middle" fill="#a9b7c6">Portal ✕</text><rect x="220" y="124" width="154" height="32" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="297" y="145" font-size="15" text-anchor="middle" fill="#e6edf3">Fila</text><text x="297" y="236" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">continua ligado</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">Sair do S2 pela metade não economiza nada.</text></svg>
```

Repare no portal. Pela planilha, ele "custa" 30 mil de servidor. Na realidade, tirar só o portal custa 15 mil e não economiza nada. O rateio não está errado como maneira de repartir uma despesa comum. Ele responde "quanto cabe a cada um?". A pergunta da racionalização é "o que muda se este sair?", e para ela o rateio não serve.

## Por que os sistemas valem mais juntos do que separados
O que aconteceu ali tem nome na pesquisa operacional. Em 1970, Rhys e Balinski estudaram, em trabalhos independentes, quais ligações abrir entre terminais de carga quando cada terminal tem custo fixo e serve a várias ligações. Uma ligação isolada pode não pagar os dois terminais, e várias juntas pagam. É o problema dos **custos fixos compartilhados** [@hochbaum2004, p. 709]. O nosso é o mesmo, lido ao contrário: em vez de abrir terminais, fechamos servidores.

Seja $S$ o conjunto de sistemas aposentados, $c_i$ o custo líquido de aposentar $i$, $A_j$ os inquilinos do recurso $j$ e $v_j$ o que se deixa de pagar por ele. O ganho é

$$ g(S) = \sum_{j\,:\,A_j \subseteq S} v_j \;-\; \sum_{i \in S} c_i $$

::: teorema Cada saída facilita a próxima
Se $S \subseteq R$ e o sistema $i$ não está em $R$, então aposentar $i$ depois de $R$ rende pelo menos tanto quanto aposentá-lo depois de $S$:

$$ g(R \cup \{i\}) - g(R) \;\ge\; g(S \cup \{i\}) - g(S) $$
:::

::: demonstracao
O custo $c_i$ aparece igual nos dois lados. Compare os recursos liberados. Ao juntar $i$ a $S$, libera-se o recurso $j$ quando $i \in A_j$ e todos os outros inquilinos de $j$ já estão em $S$. Como $S \subseteq R$, esses outros também estão em $R$, e $j$ ainda não tinha sido liberado por $R$, porque $i \notin R$. Logo, todo recurso que $i$ libera depois de $S$ ele também libera depois de $R$. Como cada $v_j \ge 0$, a soma à esquerda é maior ou igual.
:::

Essa propriedade, a supermodularidade, tem duas consequências práticas. A primeira é um aviso: **avaliar um por um sempre subestima o conjunto**, e nunca o contrário. Uma equipe que testa cada sistema isolado e conclui "não vale a pena desligar nada" pode ter errado por causa do método. A segunda é uma boa notícia. O número de grupos possíveis dobra a cada sistema, e com 100 deles nenhum computador testa todos. Mesmo assim, o problema tem solução rápida: ele se transforma em achar um corte mínimo em uma rede, coisa que se resolve em tempo razoável [@hochbaum2004, p. 710]. Muita gente supõe que seria intratável, porque ele se parece com o problema da mochila, que é.

::: limite O que quebra a solução rápida
A solução depende de duas suposições. Os custos de saída se somam, sem desconto por fazer juntos, e não há teto de orçamento. Com um limite de dinheiro ou de gente, a mochila volta, e com ela a dificuldade. Para os cinco sistemas daqui são $2^5 = 32$ grupos, e dá para conferir no papel. Para uma dúzia são 4.096, e uma planilha testa todos sem teoria nenhuma.
:::

# linhas
## Cada nota precisa dizer que fato a derrubaria
A tabela da primeira passada tem três colunas: valor, saúde e obrigação. As notas saíram de uma oficina. O que uma pessoa cética pode exigir delas é uma âncora: um fato que qualquer um possa conferir e que faria a nota mudar.

| Coluna | Nota 1 | Nota 3 | Nota 5 | Fato que derruba |
|---|---|---|---|---|
| Valor | Ninguém percebe a falta em um ciclo completo | Um trabalho atrasa e tem alternativa | O banco para de atender alguém no mesmo dia | Registro de uso e um dia de trabalho sem o sistema |
| Saúde | Sem suporte, e só uma pessoa sabe mexer | Suporte com data de fim conhecida | Mudança pequena entra em produção na mesma semana | Contrato, data da última mudança, tempo para corrigir a última falha |
| Obrigação | Nenhuma norma citada | Uso interno pede, sem norma | Norma, contrato ou processo judicial, com artigo e prazo | O texto da norma |

A terceira coluna merece uma mudança. Na primeira passada ela era sim ou não. Preencha com **qual** norma e **até quando**. "Obrigatório" sem artigo é a forma mais comum de salvar um sistema querido.

Como o uso das notas e das médias tem armadilhas próprias, a discussão completa está em [aula:mapacap]. Uma só importa aqui: a regra é um degrau. Suponha que cada nota de valor e de saúde possa estar um ponto acima ou abaixo, com 20% de chance para cada lado, e que os erros sejam independentes. Abertura de conta, relatório e contratos não mudam de destino em nenhum caso. O cálculo de tarifas passaria a "investir" com 20% de chance, e a agenda também. A chance de a lista inteira sair igual é $0{,}8 \times 0{,}8 = 0{,}64$. Em mais de um terço das oficinas, ao menos um destino seria outro. Os dois casos na beirada são os que pedem uma segunda conversa.

## Quem decide de verdade usa menos método do que admite
Uma equipe finlandesa entrevistou 29 pessoas que decidem, ou aconselham quem decide, sobre reformar e substituir sistemas. Eram 8 organizações, e a experiência média com essas decisões era de 8 anos [@saarelainen2006, p. 3]. Doze admitiram na hora usar intuição. Mais adiante na conversa, 20 das 29 deixaram isso claro. Ninguém soube descrever um método formal. O mais perto disso foi estimar custo, calcular retorno ou dar nota às opções [@saarelainen2006, p. 7].

As autorias não condenam a intuição. Condenam escondê-la. Quem encontra uma justificativa depois de já ter decidido impede o grupo de aprender com o erro [@saarelainen2006, p. 8]. O estudo é pequeno, de um país e do começo dos anos 2000, e o próprio texto avisa que pode não valer em outros lugares.

A consequência prática é escrever, antes da oficina, o palpite de cada pessoa sobre os destinos. Se depois das notas ninguém mudou de ideia sobre nada, ou a equipe já sabia tudo, ou as notas foram ajustadas para chegar onde ela queria. As duas hipóteses merecem uma conversa.

## O critério vem antes da lista
O Banco Alameda vai aposentar o servidor que alimenta os relatórios internos. Ele guarda 740 tabelas. A equipe de Nádia seguiu o código dos relatórios e chegou a 96. Depois contou as leituras de um trimestre e chegou a 41. As 41 estavam todas entre as 96.

Esse encaixe diz algo útil, e menos do que parece. Nenhuma tabela lida no trimestre escapou ao rastreio do código. Se as 41 fossem uma amostra ao acaso das tabelas em uso, zero falhas em 41 ainda permitiria que o rastreio perdesse até 7% delas, com 95% de confiança. E a amostra não é ao acaso: faltam as leituras anuais e as consultas à mão feitas fora do trimestre. Como cruzar listas que **não** se encaixam está em [aula:setecaminhos].

Das 96, oito não tinham origem em lugar nenhum. Eram calculadas dentro do próprio servidor, para o fechamento do ano, e por isso estavam paradas no trimestre. Levá-las seria copiar o resultado de uma conta sem levar a conta. Elas saíram da lista de tabelas e entraram na lista de **cálculos a refazer**, com o dono de cada regra. Restaram 88.

Até aqui é método. A disputa começou com o tamanho da lista. Breno, de finanças, queria as 41: "O resto ninguém lê, está medido". Celina, da controladoria, queria as 88, e mais algumas que lembrava de outros anos. Os dois tinham razão no que defendiam. Breno responde por uma economia já prometida ao conselho. Celina responde por um balanço que, se faltar um número em janeiro, sai com a assinatura dela. Cada um procurou Nádia em particular, e cada um saiu achando que ela concordava.

Nádia é a principal. Não chefia nenhum dos dois, e o cargo dela só vale enquanto os dois lados aceitarem a mesma régua. Neutralidade, na prática da autora, que é experiência e não pesquisa, não é ficar sem opinião. É ter o critério **escrito antes** e igual para todos.

Há um experimento que mostra o risco do contrário, em outro assunto. Eric Uhlmann e Geoffrey Cohen pediram a pessoas que avaliassem candidaturas para chefe de polícia. Quando o critério era definido depois de ver a pessoa, os homens que avaliavam favoreceram o candidato homem, e o critério se ajustava ao que ele tinha. No terceiro estudo, com 117 pessoas abordadas em uma praia e em uma feira, parte delas declarou antes o que importava para o cargo. Nesse grupo, a diferença desapareceu [@uhlmann2005, p. 477-479]. O estudo trata de discriminação, um dano muito mais grave do que uma lista de tabelas, e são poucas pessoas. O mecanismo é o que nos serve: **quem escreve a régua depois de ver o resultado tende a desenhá-la em volta do que já queria**, e sai convencido de que foi objetivo. No primeiro estudo, quem mais ajustou o critério foi também quem mais confiou na própria objetividade [@uhlmann2005, p. 479].

Vale para Breno, para Celina e para Nádia.

Ela parou a lista por dois dias e levou à mesa, primeiro, uma folha sem nenhum nome de tabela.

| Regra | Quem decide |
|---|---|
| Lida no trimestre: vai | Ninguém precisa decidir |
| Citada no código e não lida: vai, com data para sair em 14 meses se continuar parada | A dona do relatório |
| Fora das duas listas: não vai; volta em três dias úteis se alguém precisar | A equipe de Nádia |
| Exceção a qualquer linha acima | Breno e Celina, juntos, por escrito |
| Impasse entre os dois | A diretora que patrocina o projeto, em até cinco dias |

A coluna da direita é a **alçada**, e é ela que tira o peso da conversa particular. Nádia não ficou com o poder de decidir por ninguém. Ficou com a obrigação de dizer o que cada opção custa. A quarta linha põe os dois lados na mesma assinatura, e a quinta impede que o silêncio vire veto.

Breno e Celina discutiram a segunda regra por uma hora. Quatorze meses pareciam muito para ele e pouco para ela, que lembrou de um laudo pedido a cada dois anos. Ficou em 14, com uma lista curta de exceções de ciclo longo, assinada por ela. Só então a lista de tabelas foi aberta. Das 88, foram 88. Breno perdeu a economia imediata, e a folha diz de quanto: o custo de guardar 47 tabelas paradas por pouco mais de um ano. Em troca, ganhou uma data de saída que não depende de nova discussão.

Dois custos ficaram com Nádia. O projeto perdeu dois dias em uma semana apertada, e ela ouviu de Breno que "a arquitetura inventou mais um processo". Parte da crítica era justa: para doze tabelas, essa folha seria exagero. E um critério escrito antes pode estar errado. Quando estiver, muda-se a régua **para a próxima rodada**, com data e motivo, e não no meio da lista por causa de uma linha.

Havia uma última conversa, a do corredor. Nádia escreveu a mesma mensagem aos dois: "Conversei com cada um em separado e percebi que posso ter dado a impressão de concordar com os dois. A minha posição está na folha anexa. Se eu estiver errada em alguma linha, me digam nela, para o outro ver".

::: exercicio Convite de um lado só
Breno escreve: "Vou fechar a lista com a diretora na quinta. Quer vir? A Celina complica tudo". Responda em até quatro linhas e diga o que você faz antes de quinta.
:::

::: solucao
"Obrigada pelo convite. A lista passa por uma regra que vocês dois combinaram, então prefiro que a conversa com a diretora tenha os dois. Se a Celina não puder na quinta, levo por escrito a posição dela, lida por ela antes. O custo de guardar as 47 tabelas entra na primeira página: é o seu argumento, e ele é bom."

**Antes de quinta.** Avisar a quem você responde que a reunião existe. Falar com Celina sobre a lista, e não sobre a frase de Breno. Pôr as duas opções na mesma folha, com o preço de cada uma.

**Critérios.** Recusou o lado sem recusar a pessoa? Levou o argumento de Breno com a mesma força que ele daria? Deixou a frase sobre Celina parada onde estava? Aceitar o convite pode ser certo, se houver um motivo técnico, desde que os dois saibam. Quem foi à reunião "para ajudar a acalmar" e não contou a Celina perdeu a neutralidade no caminho.
:::

Quem dirige lê a cena pelo começo. A economia foi prometida ao conselho antes de alguém contar as tabelas, e Breno passou meses defendendo um número que não escolheu. A régua resolve a disputa desta lista. A próxima se evita com uma pergunta feita mais cedo, na sala em que se promete: "com base em que medida?".

## Três bancos, três maneiras de ordenar a fila
H. Emre Hayretci acompanhou, para o mestrado na Universidade do Bósforo, a migração de sistemas antigos em três bancos grandes de varejo na Turquia, entre 2014 e 2020. Foram 19 reuniões individuais, 8 delas com a alta direção, e mais de 260 horas de oficinas [@hayretci2021, p. 17].

O tamanho das carteiras já ensina algo. O banco A tinha 305 bancos de dados centrais; o B, 3; o C, 9. Em compensação, o C tinha 8.800 telas, e os outros dois, menos de 1.700 cada [@hayretci2021, p. 25]. Quem comparasse os três pelo número de sistemas, ou de telas, ou de bancos, chegaria a três rankings diferentes.

Cada um ordenou a fila de um jeito. O A analisou projeto a projeto, de baixo para cima. O B pediu notas a quem cuidava de cada domínio. O C montou uma fórmula com valor, viabilidade, dependências e fase de vida [@hayretci2021, p. 31 e 39]. Os três chegaram ao mesmo lugar em um ponto: nenhum conseguiu cumprir o plano original, porque a prioridade mudava no caminho [@hayretci2021, p. 40].

Um detalhe serve de alerta. Dois dos três mediam o andamento sem ligá-lo aos objetivos do banco. Quem mede só tecnologia tem dificuldade de manter o apoio da direção; quem mede só negócio descobre tarde os problemas de qualidade [@hayretci2021, p. 32-34]. O autor não diz qual banco foi melhor, e a tese não tem dado para isso.

## A obrigação tem artigo, prazo e fim
A guarda de contratos ficou de pé por obrigação. Vale abrir a caixa, porque três regras diferentes costumam se esconder nessa palavra.

**Guardar por um tempo mínimo.** A Circular 3.978 do Banco Central, sobre prevenção à lavagem de dinheiro, manda conservar por no mínimo dez anos as informações colhidas para conhecer clientes. A contagem começa no primeiro dia do ano seguinte ao fim do relacionamento [@circ3978]. Preste atenção na data de partida. Para quem ainda é cliente, o prazo nem começou.

**Eliminar quando acaba o motivo.** A Lei Geral de Proteção de Dados vai na direção contrária. Terminado o tratamento, os dados pessoais devem ser eliminados, com exceções. A primeira exceção é cumprir obrigação legal ou regulatória [@lgpd]. Guardar tudo para sempre, "por segurança", descumpre a lei tanto quanto apagar cedo demais.

**Conseguir ler.** Um arquivo que ninguém consegue abrir não foi guardado. A obrigação recai sobre a **informação**, e quase nunca sobre o programa que a produziu.

A terceira regra abre uma porta que a primeira passada deixou entreaberta. O sistema de contratos está ali porque os documentos precisam existir, legíveis e localizáveis. Se eles forem para um arquivo que cumpra o mesmo papel, com prova, a obrigação deixa de proteger o sistema. "Manter por obrigação" é um destino provisório que depende de comparar dois preços: o de manter a peça e o de mudar os documentos de lugar.

::: exemplo A conta da guarda, com números inventados
O sistema de contratos custa 80 mil por ano. Levar os documentos para um arquivo custa 150 mil uma vez, e o arquivo custa 15 mil por ano. A diferença é de 65 mil por ano, e a mudança se paga em $150/65 \approx 2{,}3$ anos. Se faltam 9 anos de guarda, mudar compensa. Se faltam 2, espere acabar. O prazo que decide está na norma, e não na nota.
:::

As três regras valem para um banco brasileiro e foram lidas em 26 de dezembro de 2026. Outros prazos correm ao mesmo tempo: tributário, trabalhista, de defesa do consumidor, de processo em andamento. Quem fecha a lista é a área jurídica, e não a de arquitetura.

## Do nome na lista à tomada: seis portões
O desligamento falha quando é tratado como um dia. É um caminho, e a ideia que o organiza vem da conta sobre a espera: **manter a volta barata pelo maior tempo possível**. Os seis portões são proposta da aula, montada com as práticas citadas em cada um.

1. **Congelar.** Nenhum uso novo. Avisar não resolve: a experiência relatada no Google é que um aviso sem prazo reduz um pouco os usos novos e raramente faz alguém sair [@wright2020].
2. **Achar quem usa.** Registro de acesso, contas que ainda recebem o arquivo, entrevistas. Karper e colegas mostram por que uma fonte só não chega: em uma empresa de energia, as pessoas concordaram muito ao avaliar a lista de requisitos do sistema novo (0,90 e 0,94 em um índice que vai até 1) e pouco ao dizer o que o antigo já fazia (0,45) [@karper2026, p. 8].
3. **Dar destino à função e aos dados.** Uma linha para cada uso achado: para onde vai, ou quem aceitou perder.
4. **Desligar por pouco tempo, de propósito.** Uma hora, depois um dia, depois uma semana, com data anunciada. No Google, essas paradas planejadas costumam revelar dependências que ninguém conhecia [@wright2020].
5. **Desligar com volta.** O acesso acaba, e o sistema fica guardado por um ciclo completo. A licença já pode ser cancelada se o contrato permitir reinstalar.
6. **Apagar.** Dados eliminados ou arquivados com prova, contrato encerrado, linha do catálogo com data. Daqui não se volta.

```svg alt="Seis etapas numeradas de cima para baixo: congelar, achar quem usa, dar destino, parar um pouco, desligar com volta e apagar" legenda="Desça pelos números. Nos três primeiros, quem usa não percebe diferença. No quarto e no quinto, percebe, e ainda dá para voltar. O sexto é definitivo e merece outra assinatura."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Seis portões, e só o último não tem volta</text><rect x="50" y="42" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">congelar</text><circle cx="28" cy="60" r="14" fill="#34d399"/><text x="28" y="66" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><path d="M150 78V88" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="88" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">achar quem usa</text><circle cx="28" cy="106" r="14" fill="#34d399"/><text x="28" y="112" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><path d="M150 124V134" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="134" width="200" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="150" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">dar destino</text><circle cx="28" cy="152" r="14" fill="#34d399"/><text x="28" y="158" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><path d="M150 170V180" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="180" width="200" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="150" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">parar um pouco</text><circle cx="28" cy="198" r="14" fill="#facc15"/><text x="28" y="204" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><path d="M150 216V226" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="226" width="200" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="150" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">desligar com volta</text><circle cx="28" cy="244" r="14" fill="#facc15"/><text x="28" y="250" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><path d="M150 262V272" stroke="#94a3b8" stroke-width="2.5"/><rect x="50" y="272" width="200" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="150" y="296" font-size="15" text-anchor="middle" fill="#e6edf3">apagar</text><circle cx="28" cy="290" r="14" fill="#fb8b8b"/><text x="28" y="296" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">6</text><path d="M262 42h8V170h-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="280" y="102.0" font-size="15" text-anchor="start" fill="#34d399">nada mudou</text><text x="280" y="120.0" font-size="15" text-anchor="start" fill="#34d399">para quem usa</text><path d="M262 180h8V262h-8" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="280" y="217.0" font-size="15" text-anchor="start" fill="#facc15">alguém sente,</text><text x="280" y="235.0" font-size="15" text-anchor="start" fill="#facc15">e dá para voltar</text><path d="M262 272h8V308h-8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="280" y="295.0" font-size="15" text-anchor="start" fill="#fb8b8b">sem volta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M58 48V302"/></circle></svg>
```

O quarto portão precisa de cuidado. Uma parada de propósito em um sistema que alguém usa para pedir socorro machuca a pessoa para ensinar a equipe. Só entra nele o que passou pelos portões 2 e 3, e com telefone de plantão.

## Às vezes é preciso fortalecer o que vai acabar
Quem quer desligar um sistema costuma cortar tudo ao mesmo tempo: treinamento, melhorias, equipe. Mehrizi, Modol e Nezhad acompanharam o processo em quatro empresas de software e encontraram um padrão contrário. O fim raramente vem de enfraquecer cada apoio do sistema. Muitas vezes é preciso **reforçar alguns por um tempo**, para evitar um fim precoce e permitir que os outros sejam retirados [@mehrizi2019].

Um exemplo desta aula: para migrar o cálculo de tarifas, o Alameda precisa que alguém entenda as regras do sistema antigo. Se a pessoa que entende for realocada no primeiro mês, a migração vai copiar comportamento sem saber por quê. Pagar melhor, documentar mais e corrigir um defeito no sistema condenado parecem desperdício na planilha e são o que torna o fim possível.

O quadro a seguir separa o que cortar e o que proteger em cada fase. É uma leitura da aula, e não um resultado do estudo.

| Apoio do sistema antigo | Corte cedo | Proteja até o portão 5 |
|---|---|---|
| Usuários novos | Sim | |
| Funções novas | Sim, exceto exigência legal | |
| Correções de segurança | | Sim |
| Quem conhece as regras | | Sim, com reconhecimento e data para sair |
| Documentação | | Sim, e aumente |
| Orçamento de operação | | Sim; cortar antes vira pressão para apagar cedo |

## Quem paga a saída quase nunca é quem fica com a economia
Volte ao servidor S1. Para esvaziá-lo, a dona da agenda gasta 25 mil por ano em incômodo e adaptação, e a das etiquetas, 30 mil. Os 360 mil voltam para o orçamento de infraestrutura. Vistas de dentro de cada área, as duas saídas são prejuízo. O plano ótimo da parte sobre a execução não acontece, e ninguém precisou ser teimoso para isso.

Há um segundo nó. Mesmo que a economia fosse repartida, cada área só ganha se **as outras também saírem**. Suponha que a infraestrutura prometa 40 mil a cada uma, pagos no dia em que o servidor desligar. A dona da agenda pensa assim:

| O que as outras fazem | Se ela sai | Se ela fica |
|---|---|---|
| Todas saem | $40 - 25 = 15$ | 0 |
| Alguma fica | $-25$ | 0 |

Sair é a melhor resposta se ela confia nas outras. Ficar é a melhor resposta se desconfia. As duas situações se sustentam sozinhas: quando todas ficam, ninguém ganha nada saindo por conta própria. A teoria dos jogos chama isso de **problema de coordenação**. O remédio não é convencer cada uma de que o plano é bom. Elas já concordam. O remédio é reduzir o risco de sair primeiro.

Três maneiras de fazer isso, da mais barata à mais cara:

1. **Compromisso com data única.** Todas assinam no mesmo dia, e o plano só começa quando a última assina. Quem assina primeiro não corre risco.
2. **Pagar a saída na saída.** O dinheiro sai de um fundo comum quando cada área cumpre a sua parte, e não no dia do servidor. O risco passa para quem coordena.
3. **Uma equipe que faz a mudança para as outras.** É a escolha descrita no Google para desligamentos obrigatórios: um time especializado leva os usuários embora, porque exigir o trabalho sem dar gente é visto como ordem sem recurso [@wright2020].

O dinheiro existe para isso. A saída conjunta libera 360 e custa 25 mais 30 às duas áreas. Qualquer divisão que devolva a cada uma pelo menos o que ela gasta deixa todo mundo igual ou melhor, e ainda sobra. O fundo raramente é criado porque a economia aparece no orçamento de quem não teve o trabalho. Antes de discutir notas, combine essa regra com finanças.

## Quando duas empresas se juntam, a lista de sistemas é lida como lista de pessoas
O Banco Alameda comprou a Financeira Ipê. Na primeira segunda-feira, Nádia, a principal, abre a planilha de sistemas repetidos. São duas contas, dois cálculos de tarifas, dois cadastros. Ela fala de peças. Do outro lado da mesa, as 25 pessoas da tecnologia da Ipê fazem outra leitura: *se fica o cálculo de tarifas do Alameda, fica a chefia que cuida dele*.

As duas leituras estão certas. Um sistema antigo vive na cabeça de quem o mantém. Escolher a peça escolhe também quem sabe, quem ensina e quem passa a perguntar. Quem apresenta a lista como assunto técnico não mente, e perde a sala do mesmo jeito.

| Quem | O que quer | O medo que raramente diz |
|---|---|---|
| Ivo, diretor de tecnologia do Alameda | Um banco só, com um custo só | Pagar dois times por anos e ouvir que "a compra não rendeu" |
| Lorena, diretora de tecnologia da Ipê | Que o trabalho bom da equipe sobreviva | Virar gerente de quem era seu par, ou nem isso |
| Jonas, que mantém as tarifas da Ipê | Saber se tem futuro ali | Ser o último a entender que não tem |
| Nádia, que recomenda | Uma escolha por critério | Emprestar o nome a uma decisão já tomada |

O cálculo de Jonas é o mais saudável da lista: nota 4, contra 2 do Alameda. E só ele o conhece. Ele recebeu uma proposta de fora na sexta.

**O que se sabe sobre quem foi comprado.** J. Daniel Kim comparou, com registros do censo dos Estados Unidos, pessoas que chegaram a uma empresa porque ela comprou a sua com pessoas parecidas que a mesma empresa contratou no mesmo ano. No primeiro ano, saíram 34% das primeiras e 12% das segundas [@kim2020, p. 21]. A explicação dele é a falta de escolha: quem é contratado decidiu ir; quem é comprado acordou em outro lugar. Entre as pessoas compradas, quem ganhava mais saiu mais, só que depois de dois anos [@kim2020, p. 24]. São empresas jovens de tecnologia, de 1990 a 2011. Aplicar a taxa à Ipê é um exercício, e não uma previsão: de 25 pessoas, 34% são oito ou nove; 12% são três.

**E o que contraria.** No Brasil, Thaís Guelfi comparou os valores de trabalho de 535 pessoas de um banco depois de uma compra. Quem veio do banco comprado e quem já estava no comprador não diferiam de forma significativa. Ela lê isso como sinal de uma integração bem feita [@guelfi2014]. Há outra leitura possível, que é desta aula: a pesquisa ouviu quem **ficou**. Quem não se reconhecia pode já ter saído. Lemos o resumo.

**Quanto juntar?** Julia Bodner e Laurence Capron revisaram a pesquisa sobre o que acontece depois de uma compra. O dilema central tem dois lados. Integrar permite coordenar, com sistemas e áreas comuns. Integrar também tira autonomia de quem foi comprado, com possível dano à inovação, à motivação e à permanência das pessoas [@bodner2018, p. 5]. Não existe um grau certo para todas as áreas.

| Caminho para a Ipê | O que se ganha | O que se perde |
|---|---|---|
| Absorver tudo em seis meses | Um custo, uma regra, uma resposta à diretoria | A chance de aprender o que a Ipê fazia melhor, e boa parte de quem sabia |
| Deixar separada | Gente e ritmo preservados | A economia prometida, e dois números para a mesma cliente |
| Separar as decisões: primeiro as pessoas, depois os sistemas, área por área | Quem escolhe a peça já sabe quem vai cuidar dela | Dois meses sem economia nenhuma, e Ivo explicando isso |

Nádia recomenda o terceiro, com três datas na mesma página. **Em 30 dias**, cada pessoa da Ipê sabe a quem responde e até quando o emprego está garantido, ou ouve com honestidade que ainda não há resposta e em que dia haverá. **Em 60**, saem os destinos dos sistemas, com o critério escrito antes e gente das duas casas avaliando as duas listas. **Em 90**, começa a primeira migração. Pelo critério, o cálculo que fica pode ser o da Ipê. Se em nenhuma linha vence a empresa comprada, a planilha está contando quem mandou preenchê-la.

O preço é real. Em dois meses, o banco paga os dois servidores. E Ivo terá de dizer a uma gestora do Alameda que o sistema dela é o que sai. Kim oferece um consolo modesto a quem compra pela segunda vez: a experiência anterior apareceu ligada a perder menos gente nos casos em que as empresas combinavam mal [@kim2020, p. 26].

::: exemplo Três cenas que o curso já mostrou, agora com duas empresas
**Dois cadastros iguais podem ser um só.** Em [aula:fonteverdade], a nota de relacionamento batia em dois sistemas porque um copiava o outro. Entre Alameda e Ipê é o contrário: "cliente ativo" tem o mesmo nome e duas contas diferentes. É a conversa das três definições de [aula:projeto4], com a diferença de que agora uma das partes acha que perdeu a guerra antes de falar.

**A data que se lê no cronograma.** Em [aula:doislagos], o lago antigo tinha dia para acabar, e quem cuidava dele merecia saber antes de ler. Aqui, 25 pessoas procuram o próprio nome em cada arquivo que vaza.

**A caixa que sai do desenho.** Nilo, de [aula:umponto], aceitou ficar de fora da figura porque alguém conversou com ele na véspera. Lorena também aceita perder uma linha. O que ela não aceita é descobrir na reunião.
:::

### O que a lei já decidiu por vocês
Duas regras chegam antes de qualquer opinião de arquitetura. Os textos foram lidos em 30 de dezembro de 2026, e a aplicação ao caso é trabalho do jurídico.

**Os contratos continuam.** Mudar a propriedade ou a estrutura jurídica da empresa não afeta os contratos de trabalho nem os direitos já adquiridos, e quem sucede responde pelas obrigações trabalhistas, inclusive as antigas [@clt1943, art. 10, 448 e 448-A]. "Agora vocês seguem a nossa regra" pode ser falso.

**Antes da aprovação, ainda são concorrentes.** Certas compras precisam passar pelo Cade, conforme o faturamento dos grupos. Nesses casos, é proibido consumar o negócio antes da decisão, e as condições de concorrência devem ser mantidas até lá, sob pena de nulidade e multa [@lei12529, art. 88, § 3º e 4º]. O guia do órgão lista o que pede cuidado: preços, principais clientes, planos e também **salários de funcionários**. Ele sugere dados agregados e uma equipe separada, com sigilo, para o que precisar ser visto [@cade2015, p. 7, 8, 11]. A planilha que Nádia adoraria preencher em outubro talvez só possa ser aberta em março.

## Separar também é integrar, ao contrário
Dois anos depois, o Alameda decide vender a área de seguros. A pergunta se inverte: o que ela usa hoje sem saber que é dos outros? O acesso, a folha, o cadastro, o contrato com o fornecedor, a pessoa que atende às 22h. Tudo isso estava na coluna "já existe". Agora tem preço e prazo.

Kevin Corley e Dennis Gioia acompanharam uma unidade de sucesso que virou empresa independente. O que encontraram no centro da mudança foi uma ambiguidade partilhada sobre **quem somos agora**, junto com a sensação de mudanças demais ao mesmo tempo [@corley2004]. É um caso, e lemos o resumo. Ele avisa que a festa da independência e a perda do nome acontecem na mesma semana, com as mesmas pessoas.

Três perguntas servem para empresas e também para duas áreas da mesma casa que vão se juntar ou se dividir.

1. **O que cada lado usa do outro sem pagar?** Vire a resposta em um serviço de transição, com preço, responsável e data de fim. Sem data, a separação dura para sempre.
2. **Quem atende os dois lados e vai ter de escolher um?** Converse com essa pessoa antes de desenhar a caixa.
3. **Que conversa vai ficar longe?** Toda divisão afasta alguém. [aula:gestor] traz a tabela, e [aula:conway], o efeito nos sistemas.

**Um degrau acima.** Uma principal cuida para que o critério das peças seja o mesmo para as duas casas. Uma diretora lê a cena pelo relógio: a economia foi prometida ao conselho com data, e a data das pessoas ninguém prometeu. Ela põe as duas no mesmo papel e aceita ser cobrada pela segunda. O anúncio a quem vai mudar de equipe, a chefia que some e a despedida estão em [aula:mudar].

## Por onde começar quando a equipe é uma só
Decididos os destinos, falta a ordem. Suponha três desligamentos que a mesma equipe faz um de cada vez, com os números do caso que aparece no fim desta aula: Cobrança leva 2 meses e libera 150 mil por ano; Tarifas, 4 meses e 180 mil; Conta, 8 meses e 250 mil. A tentação é começar pelo maior.

Enquanto um projeto espera na fila, o banco continua pagando por ele. O gasto evitável de uma ordem é a soma, para cada sistema, do mês em que ele termina vezes o valor mensal que liberaria.

| Ordem | Terminam nos meses | Pago durante a espera |
|---|---|---|
| Conta, Tarifas, Cobrança | 8, 12, 14 | 522 mil |
| Cobrança, Tarifas, Conta | 2, 6, 14 | 407 mil |

A segunda ordem custa 115 mil a menos, com o mesmo trabalho. A regra por trás dela é dividir a economia pelo tempo e começar pela maior razão: 75 mil por mês de trabalho na Cobrança, 45 nas Tarifas e 31 na Conta.

::: demonstracao Por que a razão decide
Tome dois projetos vizinhos na fila, X e Y, com durações $d_X$ e $d_Y$ e economias mensais $e_X$ e $e_Y$. Trocar os dois de lugar não muda o término de nenhum outro. Com X antes, Y espera $d_X$ a mais, e isso custa $e_Y d_X$. Com Y antes, X espera $d_Y$ a mais, e isso custa $e_X d_Y$. X deve vir antes quando $e_Y d_X < e_X d_Y$, isto é, quando $e_X/d_X > e_Y/d_Y$. Qualquer fila fora dessa ordem tem dois vizinhos trocados, e consertá-los reduz o custo. Logo a fila ordenada pela razão é a melhor.
:::

A regra supõe que nada impede a troca. Quase sempre algo impede. A Cobrança do caso só pode parar depois de fevereiro. Contratos têm data. Um sistema não sai antes de quem o consome. Use a razão para montar o primeiro rascunho e depois deixe o calendário corrigi-lo. Se a correção mudar tudo, o calendário é a sua restrição de verdade, e a nota de valor importa menos do que parecia.

# quebre
## O slide erra a soma, o prazo e a dona da economia
A cascata da primeira passada mostrou um erro: tratar rateio como caixa. Há mais dois, e eles sobrevivem mesmo quando a soma está certa.

O **prazo**. Uma licença anual paga em janeiro não devolve nada a quem desliga o sistema em março. A data que manda é a da renovação do contrato, menos o aviso prévio. O guia de 2026 do Departamento de Defesa americano registra como lição que as transições andam melhor quando coincidem com momentos de decisão que já existem, como a renovação de contratos [@dow2026, p. 7].

A **dona**. Horas liberadas não viram dinheiro sozinhas. Ou alguém redireciona essas horas para um trabalho com nome, ou elas evaporam em reuniões. A mesma lista de lições observa que as áreas aceitam melhor aposentar sistemas quando enxergam para onde vai o que foi poupado [@dow2026, p. 7].

| Linha da economia | Vira caixa quando | Quem assina |
|---|---|---|
| Licença | O contrato não é renovado | Compras |
| Parte do servidor | O servidor inteiro é desligado ou reduzido | Infraestrutura |
| Horas da equipe | Uma contratação prevista é cancelada, ou nunca | Quem chefia a equipe |
| Suporte do fornecedor | Um aditivo reduz o escopo | Compras e jurídico |
| Risco evitado | Nunca; é ganho real de outra natureza | Área de riscos |

A última linha protege a honestidade da conta. Reduzir a chance de uma falha grave tem valor, às vezes mais que tudo o que está acima. Some em outra coluna, com outro nome.

## Dez anos, três relatórios e o inventário outra vez
O Departamento de Defesa dos Estados Unidos é o caso público mais longo que encontramos.

**2016.** O GAO examinou 24 órgãos federais. Quatro cumpriam por inteiro as quatro práticas de um bom inventário de aplicações, e a Defesa era uma delas. Em seguida, olhou de perto como seis órgãos racionalizavam. Na Defesa, cerca de 1.200 sistemas não passavam pela revisão central. Havia um plano de reduzir os sistemas financeiros de 327 para 120 até 2019 [@gao2016, p. 14].

**2022.** Novo relatório. O departamento ainda estava no primeiro dos seis passos recomendados pelo governo. Um grupo de trabalho criado para isso foi desfeito dois meses depois de ganhar mandato formal, porque a direção preferiu uma abordagem mais ampla [@gao2022, p. 29]. Não estava definido quem respondia pelo sucesso, nem que medida o indicaria [@gao2022, p. 30].

**2026.** Sai a versão 1.0 de um guia de racionalização. Entre as lições aprendidas, uma diz que inventários incompletos derrubam a execução, e outra, que o trabalho é permanente, e não um projeto com fim [@dow2026, p. 7].

Não encontramos, nesta busca, um balanço público do plano de chegar a 120. A lição não é que aquelas pessoas trabalharam mal. O departamento tinha dinheiro, ordem superior, auditoria externa e um bom inventário. Faltou dona com poder de decidir entre áreas, e cada mudança de direção zerou o relógio. Uma carteira de 40 sistemas pode ter o mesmo problema em miniatura.

## Avaliar tudo também custa, e o outro lado tem razão em parte
O GAO recomendou coletar custo, saúde e valor de cada aplicação. Dois departamentos responderam com uma objeção que merece ser levada a sério. A Defesa disse que o custo de juntar e manter mais dados, em detalhe maior, poderia superar o benefício [@gao2016, p. 14]. O de Segurança Interna disse que não estava claro se o esforço se pagaria [@gao2016, p. 16].

O próprio relatório dá munição aos dois lados. Há exemplos grandes: 202 milhões de dólares acumulados até 2015 com a reorganização do suporte ao usuário [@gao2016, p. 16]. Repare que ali se juntou um **serviço**, e não uma lista de programas. E há exemplos modestos: a troca do correio eletrônico de uma agência de ciência evitou 60 mil dólares em 2014 [@gao2016, p. 20].

A saída desta aula é avaliar em duas passadas. Na primeira, meia hora por sistema e três perguntas: quanto custa por ano em caixa, quando vence o contrato, quem sentiria falta. Só passam para a avaliação completa os que têm muito dinheiro, muito risco ou muita dúvida. O pior desperdício possível é gastar mais avaliando do que o sistema custa.

## O papel sem valor que passou a valer tudo
Este caso trata de pessoas que perderam direitos, e a tecnologia tem nele um papel pequeno e sério.

Entre 1948 e 1973, muita gente de países da Comunidade Britânica se mudou para o Reino Unido. Uma lei de 1971 deu a quem já vivia lá o direito de permanecer. Muitos nunca receberam documento, e o ministério do interior não guardou registro que confirmasse a situação de cada pessoa [@nao2018, p. 5].

Em junho de 2009, a agência de fronteiras aprovou o descarte de milhões de registros em papel. Entre eles estavam fichas de desembarque antigas. A justificativa citava a obrigação de não guardar dados pessoais além do necessário, e a agência julgou que as fichas tinham valor limitado. A destruição veio depois [@channel42018].

A partir de 2014, novas leis passaram a exigir prova de situação regular para abrir conta em banco, tirar carteira de motorista e receber benefícios [@nao2018, p. 5]. A ficha que quase não tinha uso virou, para algumas pessoas, o único registro da data de chegada. Dois advogados ouvidos pela imprensa disseram que ela não bastaria sozinha e ajudaria muito junto com outras provas. Um deles estimou que o número de pessoas para quem a ficha mudaria o resultado era muito baixo, e não zero [@channel42018].

```svg alt="Linha do tempo: o valor do registro é baixo em 2009, quando o descarte é aprovado, e salta em 2014, quando a lei passa a exigir prova" legenda="Desenho ilustrativo, sem escala medida. A linha amarela é o valor do registro para quem precisava dele. Ela sobe por causa de uma regra que veio depois da decisão de descartar."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O papel não mudou. A regra mudou.</text><path d="M40 60V200H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M40 176H244V84H376" fill="none" stroke="#facc15" stroke-width="4"/><path d="M130 60V200" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M244 60V200" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="5 5"/><text x="130" y="222" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">2009</text><text x="130" y="242" font-size="15" text-anchor="middle" fill="#fb8b8b">descarte aprovado</text><text x="262" y="222" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2014</text><text x="262" y="242" font-size="15" text-anchor="middle" fill="#6aaeff">lei exige prova</text><text x="310" y="74" font-size="15" text-anchor="middle" fill="#facc15">muito valor</text><text x="70" y="166" font-size="15" text-anchor="middle" fill="#facc15">valor</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">A nota de valor é uma foto de um dia.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 176H244V84H376"/></circle></svg>
```

O dano maior veio da política que exigiu prova de quem nunca recebeu documento, e não do descarte. Para esta aula, porém, há três lições sobre a coluna "valor".

1. **A nota de valor é uma foto.** Ela foi razoável em 2009 pelas regras de 2009. O valor de um registro depende de perguntas que ainda serão feitas.
2. **Quem dá a nota não é quem precisa do papel.** Para a agência, a ficha era caixa em um porão. Para a pessoa, era a história dela. Ninguém dessa segunda ponta estava na sala.
3. **As duas obrigações eram verdadeiras.** Guardar para sempre também fere direitos. A saída não é "nunca apagar". É perguntar, antes, quem mais pode provar o mesmo fato, e avisar quem depende daquilo.

## O uso raro tem dono, e às vezes ele é sempre o mesmo grupo
No navegador Chrome, uma função pode ser candidata à retirada quando aparece em menos de 0,03% das páginas carregadas [@mirian2019, p. 4]. É um critério claro, público e muito melhor que opinião. As próprias autorias da pesquisa mostram o seu furo. Em um caso, o uso somado de todas as plataformas estava bem abaixo do limite. Olhando só os celulares Android, ele era de 0,23%, mais de sete vezes o limite [@mirian2019, p. 7].

A média escondeu um grupo. Em uma carteira de banco, o grupo pode ser a agência do interior com internet ruim, quem usa leitor de tela, a pessoa idosa que só confia no extrato impresso, o cliente que recebe por ordem judicial. Um sistema com 0,5% de uso pode ser 100% do atendimento de alguém.

::: exemplo Uma pergunta a mais no portão 2
Ao lado de "quantos usam", escreva "**quem** usa e o que essa pessoa faz se isto acabar". Se a resposta for "vai à agência", pergunte a que distância fica a agência. A lei brasileira de inclusão e a de defesa do consumidor podem ter o que dizer sobre a alternativa oferecida, e essa leitura é da área jurídica.
:::

## Voltar atrás faz parte do método
Em 2017, o Chrome passou a impedir que vídeos tocassem som sozinhos. O alvo eram anúncios barulhentos. Jogos feitos para a internet dependiam do mesmo recurso e quebraram. O efeito foi tão grande que a equipe adiou a mudança para uma versão posterior [@mirian2019, p. 3].

Leia o episódio sem ironia. Era uma equipe com medição em escala mundial, regra escrita, aviso público e gente dedicada ao assunto. Mesmo assim, um grupo de usos legítimos só apareceu quando a coisa parou. A diferença entre um susto e um desastre foi poder adiar.

A pesquisa examinou 117 retiradas e as separou pelo motivo: segurança, padrão que mudou, recurso que nunca virou padrão, comportamento inconsistente, limpeza [@mirian2019, p. 4]. As autorias defendem que motivos diferentes merecem limites diferentes. Uma falha de segurança justifica cortar com mais gente reclamando; uma faxina, não. Leve a ideia para a ficha de cada sistema: escreva o **motivo do fim** e deixe que ele defina quanto incômodo é aceitável e quanto tempo de aviso as pessoas merecem.

## Em três bancos brasileiros, o corte de custo foi o resultado mais fraco
Fusão de bancos é uma racionalização com prazo e plateia: duas carteiras viram uma. Marcel Ginotti Pires e Reynaldo Cavalheiro Marcondes estudaram três dos maiores compradores do país, com 6 entrevistas de executivos e 72 questionários de profissionais que participaram das integrações [@pires2017, p. 171]. Nos casos em que o comprador impunha seus sistemas, os do banco comprado eram descontinuados.

As pessoas relataram ganho de eficiência e de capacidade. A redução de custos de tecnologia recebeu uma das menores avaliações, e os autores registram a surpresa, porque ela contraria a literatura. Do lado negativo aparecem duas perdas: quase não houve registro do que se aprendeu, e profissionais com grande conhecimento dos sistemas foram embora [@pires2017, p. 177].

Leia com os limites à vista. São opiniões de quem fez o trabalho, a amostra é pequena, e o fator explicado pelo modelo ficou em 0,235, um valor moderado [@pires2017, p. 173]. Mesmo assim, a mensagem é útil para quem vai prometer 30% à diretoria: no Brasil, gente que passou por isso em três grandes bancos viu eficiência e capacidade antes de ver dinheiro.

## Contar endereços desativados não diz se o serviço melhorou
Em 2019, um decreto criou o portal único do governo federal. Os órgãos tinham até 31 de dezembro de 2020 para levar o conteúdo de seus portais e desativar os endereços antigos ou redirecioná-los [@decreto9756]. A empresa pública de tecnologia divulgou a expectativa de economizar cerca de 100 milhões de reais por ano com um site só [@serpro2019]. A página oficial informava um investimento previsto de cerca de 43 milhões até o fim de 2020 [@govbr].

A regra acertou em um ponto que muita empresa esquece: **desativar ou redirecionar**. Quem tinha o endereço antigo guardado não precisava bater em porta fechada. Acertou também ao fechar a torneira, porque registrar endereço novo passou a depender de autorização.

O que falta é o depois. Não encontramos, nesta busca, avaliação independente que compare os 100 milhões esperados com a despesa medida, nem que diga se as pessoas passaram a achar o que procuravam. A previsão pode ter se confirmado. Quem lê hoje não tem como saber, e esse é o defeito que a sua ficha de desligamento pode evitar com uma linha: "conferir a economia em tal data".

## A medicina também tem dificuldade de parar, e testou remédios
Médicas e médicos conhecem o problema de abandonar uma prática que não ajuda, como receitar antibiótico para virose. Uma revisão de 2025 reuniu 140 ensaios com sorteio, feitos na atenção primária, que testaram maneiras de reduzir esse tipo de cuidado [@raudasoja2025].

Ensinar os profissionais **e** mostrar a cada um os próprios números reduziu o cuidado de baixo valor, com razão de chances de 0,73 e intervalo de 95% entre 0,63 e 0,84. As autorias dão confiança moderada a esse resultado. Cada medida sozinha pode ter efeito menor, com confiança baixa. Só 17 dos 140 estudos conferiram se o cuidado necessário também caiu, e em 16 deles isso não aconteceu [@raudasoja2025].

O que dá para trazer, com a ressalva de que uma carteira de sistemas não é um consultório: **aviso geral rende pouco, e número próprio, devolvido a quem decide, rende mais.** Mande a cada área o custo, o uso e a data de renovação dos sistemas dela, todo trimestre. E confira o efeito colateral, porque quase ninguém confere: alguma coisa necessária deixou de ser feita?

## O dinheiro já gasto pesa, embora menos do que se conta
"Investimos 20 milhões nisso" é a frase que mais aparece para salvar um sistema. O dinheiro já saiu e não volta com nenhuma das escolhas. A decisão deveria olhar daqui para a frente.

O efeito existe e foi medido muitas vezes. Uma equipe repetiu, com 821 pessoas, três estudos de um trabalho clássico de 2001. O efeito do dinheiro gasto apareceu, menor que no original. Apareceu também o do **tempo** gasto, que o original não tinha encontrado [@petrov2023]. São cenários imaginados em questionário, longe de um comitê de verdade.

Cuidado com a acusação fácil. Uma área que defende o seu sistema pode estar presa ao passado ou pode saber de um risco que você não viu. Os gestores do estudo de Furneaux e Wade citado na primeira passada falavam em risco. Trate como informação primeiro. Pergunte: "se este sistema fosse oferecido hoje, pelo custo que ainda falta pagar, você o aceitaria?". A pergunta tira o passado da mesa sem chamar ninguém de teimoso.

## Uma meta de quantidade ensina a esconder
Diga a uma organização que 30% dos sistemas precisam sumir e observe o que acontece com a contagem.

| Manobra | O que aparece | O que aconteceu |
|---|---|---|
| Juntar nomes | Três sistemas viram "módulos" de um | Nada foi desligado |
| Mudar de lista | O sistema vira "planilha" ou "automação" | Saiu do catálogo e perdeu a revisão de segurança |
| Escolher os leves | Vinte desligamentos em um trimestre | Os três que custam dinheiro continuam |
| Desligar sem destino | A meta é cumprida em dezembro | Em março, alguém refaz o trabalho à mão |

A tabela é da aula, com base em prática conhecida, e não em estudo. O segundo item é o perigoso, porque a meta piora aquilo que o catálogo protegia. Como montar e manter esse catálogo é assunto de [aula:catalogos].

Se a diretoria quer um número, ofereça três que resistem melhor: dinheiro que saiu do caixa e foi conferido por finanças, sistemas sem suporte que ainda guardam dado sensível e tempo médio para mudar uma regra de negócio. Os três pioram quando alguém faz de conta.

## Quando vale mais deixar quieto
O Reino Unido estimou que 28% dos sistemas dos ministérios centrais eram antigos demais em 2024, contra 26% um ano antes. A maior parte dos órgãos não tinha registro completo do risco [@dsit2025]. Nos Estados Unidos, dos dez sistemas críticos apontados em 2019 como os que mais precisavam de reforma, três estavam prontos em fevereiro de 2025. Em uma nova lista de 11, só 3 tinham um plano que dizia por inteiro o que fazer com o sistema antigo [@gao2025].

Os números costumam ser lidos como falta de coragem. Mostram também que a troca é difícil e que começar sem terminar é um estado comum. Pagar pelos dois sistemas durante anos pode ser pior que pagar pelo velho.

Deixe quieto quando a peça é isolada, barata, com suporte, e ninguém precisa mudá-la. O capítulo do Google sobre o tema diz com clareza que idade, sozinha, não justifica aposentar [@wright2020]. Deixe quieto também quando não houver gente para chegar ao último portão. Uma organização aguenta um número limitado de desligamentos ao mesmo tempo, lembra o mesmo capítulo, como uma cidade que não pode recapear todas as ruas no mesmo mês.

::: debate Menos sistemas é um bom objetivo?
**A favor:** cada sistema a menos reduz superfície de ataque, contratos, conhecimento a manter e ligações a testar. Uma meta simples move gente que não leria um relatório.

**Contra:** a contagem ignora tamanho, ligações e função. Os dados da montadora sugerem que o custo acompanha interfaces, processos e pessoas atendidas. E repetição independente compra segurança.

**Em que condição cada lado acerta:** com muitos sistemas pequenos, isolados e sem dona, cada fim é ganho quase puro, e contar ajuda. Quando o custo está concentrado em poucos sistemas muito ligados, a meta de quantidade distrai. Descubra em qual situação você está antes de escolher o indicador: ordene os sistemas por gasto em caixa e veja quantos somam 80%.
:::

# agora
## Uma ficha de desligamento que outra pessoa consegue conferir
A lista de destinos cabe em uma planilha. Cada sistema que vai acabar precisa de uma folha própria. Esta é a do relatório antigo, preenchida. O caso e os números são fictícios.

| Campo | Relatório antigo |
|---|---|
| Destino | Aposentar |
| Função que ele cumpre | Lista de clientes sem movimento, usada pela área de cobrança até 2024 |
| Quem usa hoje | Nenhum acesso em 60 dias. Ciclo anual ainda não observado: falta o fechamento de janeiro |
| O que cada pessoa faz depois | Cobrança usa a consulta nova desde 2024; controladoria confirma em janeiro |
| Dados | Cinco anos de listas. Arquivar as de clientes com processo; eliminar as demais |
| Norma que obriga | Nenhuma para o relatório. Os cadastros de origem têm guarda própria |
| Sai do caixa | 90 mil por ano, a partir de 1º de março, se o aviso for dado até 1º de dezembro |
| Não sai do caixa | 120 mil de servidor; 90 mil de horas, que passam para o projeto de tarifas |
| Como volta | Cópia do servidor por 12 meses; volta em até 4 horas |
| Portão atual | 4: parada de um dia marcada para 14 de janeiro |
| Responde pelo fim | Uma pessoa com nome, na área de cobrança |
| Conferir a economia em | 30 de abril, com finanças |

Três linhas quase nunca aparecem nas planilhas que circulam: **o que cada pessoa faz depois**, **como volta** e **conferir a economia em**. A primeira protege gente, a segunda protege a decisão e a terceira protege a próxima racionalização, que será mais fácil de aprovar se esta tiver prova.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Cinco sistemas de uma rede de escolas
Dê um destino provisório a cada um e escreva o fato que falta para confirmar: (a) boletim eletrônico, usado por todas as famílias, com suporte acabando em 8 meses; (b) controle de mimeógrafos, sem acesso há 3 anos; (c) cadastro de alergias da merenda, feito por uma nutricionista em um banco de dados pessoal; (d) sistema de matrículas novo e estável, aberto uma vez por ano; (e) histórico escolar de alunos dos anos 1990, lento e consultado duas vezes por mês.
:::

::: solucao
(a) Migrar. Falta saber quanto tempo a troca leva: se passar de 8 meses, o primeiro passo é negociar a extensão do suporte. (b) Aposentar. Falta confirmar que o patrimônio não o usa como registro de bens. (c) Migrar com urgência. O valor é altíssimo, porque protege crianças, e a saúde é a pior possível: um arquivo e uma pessoa. Nenhuma lista de "sistemas" o teria mostrado. (d) Manter. O uso raro é o esperado, e a observação de 60 dias o condenaria se começasse em maio. (e) A obrigação é com o **histórico**, e não com o programa. Falta comparar o preço de manter com o de levar os documentos para um arquivo legível.
:::

::: exercicio 2. O tamanho da janela
Um sistema tem dois possíveis usos raros, independentes, cada um uma vez por ano em data desconhecida. Você observa 90 dias. Qual é a chance de os dois existirem e você não ver nenhum? E se um deles for trimestral, com ciclo de 91 dias, e a janela for de 45 dias, qual é a chance de vê-lo?
:::

::: solucao
Para cada uso anual, a chance de escapar é $1 - 90/365 \approx 0{,}753$. Os dois escapam com $0{,}753^2 \approx 0{,}57$. Mais da metade das vezes, noventa dias de silêncio convivem com duas pessoas que vão reclamar. Para o trimestral, $45/91 \approx 0{,}49$: quase cara ou coroa. A conta supõe independência. Se os dois usos forem do mesmo fechamento, eles aparecem ou somem juntos, e a chance de escaparem os dois sobe para 0,75.
:::

::: exercicio 3. A data que vale dinheiro
A licença de um sistema custa 120 mil por ano e se renova sozinha em 1º de março, salvo aviso com 90 dias de antecedência. A equipe desligou o sistema em 15 de janeiro e comemorou. Quanto foi economizado naquele ano?
:::

::: solucao
Nada. O aviso deveria ter sido dado até 1º de dezembro. O contrato se renovou por mais doze meses, e o banco vai pagar 120 mil por um programa desligado. Vale ainda assim ler o contrato: alguns permitem reduzir quantidade ou trocar por outro produto. A lição é de ordem: a consulta ao calendário de contratos vem **antes** da oficina de notas, porque ela diz quais decisões têm prazo e quais podem esperar.
:::

::: exercicio 4. Dois servidores e uma ponte
O servidor X custa 90 por ano e abriga A, B e C. O servidor Y custa 40 e abriga C e D. Os custos líquidos de aposentar são: A 20, B 50, C 30, D 5. Calcule o ganho de {A, B, C}, de {C, D} e de {A, B, C, D}. O que a equipe do servidor X concluiria se trabalhasse sozinha?
:::

::: solucao
{A, B, C}: $90 - 100 = -10$. {C, D}: $40 - 35 = 5$. Os quatro: $130 - 105 = 25$. A equipe do X, sozinha, concluiria que não vale a pena. A do Y ficaria satisfeita com 5. Só quem olha os dois vê 25, porque C está nos dois servidores e seu custo de saída é pago uma vez. É um argumento concreto para existir alguém que olhe a carteira inteira. Repare também que o resultado depende de C. Se tirar C custar 56 em vez de 30, os quatro juntos dão $-1$, e a recomendação muda.
:::

::: exercicio 5. A união de duas boas respostas
Suponha que $S$ e $R$ sejam, os dois, conjuntos de ganho máximo $M$. Mostre que aposentar todos os sistemas de $S \cup R$ também dá ganho $M$. O que isso diz a uma diretoria dividida entre as duas propostas?
:::

::: solucao
Comece mostrando que $g(S \cup R) + g(S \cap R) \ge g(S) + g(R)$. Tome os sistemas de $S$ que não estão em $R$ e acrescente-os um a um. Partindo de $S \cap R$, chega-se a $S$, com variação total $g(S) - g(S \cap R)$. Partindo de $R$, chega-se a $S \cup R$, com variação $g(S \cup R) - g(R)$. Em cada passo, o conjunto de partida da segunda sequência contém o da primeira. Pelo teorema da parte sobre a execução, cada acréscimo rende ali pelo menos o mesmo. Somando os passos, $g(S \cup R) - g(R) \ge g(S) - g(S \cap R)$.

Agora use $g(S) = g(R) = M$. O lado direito vale $2M$. Nenhum conjunto passa de $M$, então a soma da esquerda só chega a $2M$ se $g(S \cup R) = M$ e $g(S \cap R) = M$.

Para a diretoria: se as duas propostas são ótimas de verdade, não é preciso escolher. Fazer as duas é tão bom quanto. Fazer só o que elas têm em comum também é, e é por aí que convém começar, porque ninguém discorda.
:::

::: exercicio 6. "É obrigatório"
Uma gerente diz que o sistema dela não pode entrar na lista porque é exigência do regulador. Escreva três perguntas que respeitem a possibilidade de ela estar certa.
:::

::: solucao
"Qual norma e qual artigo? Quero pôr na ficha para ninguém perguntar de novo." "A regra pede este programa, estes dados ou este resultado?" "Até que data ela vale para os dados que já temos?" A primeira pode encerrar a conversa em favor da gerente. A segunda costuma mostrar que a obrigação é com a informação. A terceira transforma "para sempre" em um prazo. Evite "tem certeza?", que pede defesa e não traz fato.
:::

## Um caso de qualificação: 30% até dezembro
::: exercicio 7. A carteira somada
O Banco Alameda comprou a Financeira Ipê. As duas são fictícias, e os valores estão em milhares de reais por ano. Em 1º de outubro, a diretoria pede "30% dos sistemas desligados até 31 de dezembro". São oito na lista.

| Sistema | Custo na planilha | Sai do caixa se acabar | Renova em | Pessoas por mês | Valor | Saúde |
|---|---|---|---|---|---|---|
| Conta, Alameda | 900 | 300 | junho | 2.100 | 5 | 4 |
| Conta, Ipê | 400 | 250 | fevereiro | 340 | 4 | 2 |
| Tarifas, Alameda | 500 | 120 | sem contrato | 60 | 4 | 2 |
| Tarifas, Ipê | 300 | 180 | setembro | 25 | 3 | 4 |
| Cobrança, Ipê | 200 | 150 | janeiro | 0 em 60 dias | 1 | 1 |
| Contratos, Ipê | 80 | 60 | dezembro | 3 | 1 | 2 |
| Agenda, Alameda | 40 | 10 | sem contrato | 400 | 2 | 4 |
| Extrato em braile, Ipê | 30 | 30 | março | 11 | 1 | 3 |

O escritório de projetos propõe desligar Cobrança, Contratos e Extrato em braile: "três sistemas, 37,5% da lista, economia de 310". Uma advogada comenta que usa a Cobrança todo mês de fevereiro, para uma ação coletiva. A pessoa que mantém Tarifas da Ipê recebeu proposta de outra empresa. O presidente já anunciou o percentual aos empregados.

Escreva a resposta à diretoria em até duas páginas. Trate de: (1) o que está errado na proposta, com números; (2) o que cada desligamento proposto causaria; (3) o seu plano, com datas e dinheiro; (4) o que dizer sobre os 30%.
:::

::: solucao Uma resposta defensável, comentada
**(1) Números.** Três de oito são 37,5%, e a conta de 310 soma a planilha. O que sai do caixa é $150 + 60 + 30 = 240$. Nem isso está garantido: Contratos renova em dezembro, e o prazo de aviso pode já ter passado.

**(2) Efeitos.** A Cobrança tem zero acesso em 60 dias e uso certo em fevereiro. É a janela da aula. Desligar em dezembro deixa a advogada sem prova em uma ação. Contratos tem prazo de guarda que nem começou para clientes ativos; o programa pode sair quando os documentos estiverem em outro lugar, legíveis. O extrato em braile atende 11 pessoas, e a nota 1 mediu quantidade. Para elas, o valor é 5. A função precisa existir no banco que fica, e a área jurídica deve dizer o que a lei exige.

**(3) Plano.** O dinheiro está nos pares repetidos. Migrar a conta da Ipê para a do Alameda libera 250. Ficar com um só cálculo de tarifas libera 180 ou 120. O da Ipê tem saúde 4 e só uma pessoa que o conhece; o do Alameda tem saúde 2 e mais gente. Decida em 60 dias, com um teste de cálculo nos dois. Nesta semana, converse com a pessoa que pode sair: reconhecimento, prazo e uma dupla para aprender.

Datas: em outubro, avisar o fornecedor da conta da Ipê e pedir extensão de seis meses, porque migrar 340 usuárias e usuários até fevereiro é apostar. Em março, depois do uso da advogada, parada de teste da Cobrança. Se ela renovar por ano em janeiro, negocie renovação curta. Em junho, extrato em braile produzido pelo Alameda, com as 11 pessoas testando antes. Até outubro do ano seguinte, terminam Conta Ipê, um dos cálculos de tarifas e Cobrança. Sai do caixa, por ano, $250 + 180 + 150 = 580$ se o cálculo da Ipê for o que acaba, ou 520 se for o do Alameda. É mais que o dobro dos 240, com o mesmo número de desligamentos.

**(4) Os 30%.** Três de oito são os mesmos 37,5%, dez meses depois. Ofereça à diretoria uma frase que ela possa dizer sem se desmentir: "em dezembro, os três destinos estão decididos, com data e responsável; o dinheiro sai em 2027". Mostre o preço da pressa: fevereiro sem prova na ação coletiva e onze pessoas sem extrato.

**Outra resposta também se sustenta.** Desligar a Agenda e o Extrato em dezembro com substituto pronto, para cumprir parte do anúncio, e proteger a credibilidade do presidente. Custa pouco dinheiro e pode comprar paciência para os pares caros. Só é defensável se o substituto do extrato existir de verdade no dia do corte.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Dinheiro | Aceita 310 | Chega a 240 e separa rateio | Mostra 580 contra 240 e liga cada valor a uma data |
| Uso raro | "Ninguém usa" | Cita fevereiro | Relaciona com o tamanho da janela e muda a data |
| Pessoas | Não aparecem | Cita as 11 e a advogada | Questiona como a nota de valor foi feita e cuida de quem pode sair |
| Decisão | Cumpre ou recusa os 30% | Propõe os pares repetidos | Dá à diretoria uma saída honrosa e uma alternativa com preço |

## O critério, a banca e a dona do sistema que perde
::: exercicio 8. Quatro votos contra um
Ivo monta o grupo que escolherá o cálculo de tarifas: quatro pessoas do Alameda e Jonas. Vilma, que cuida há nove anos do cálculo do Alameda, está entre as quatro. Fatos: saúde 2 no Alameda e 4 na Ipê; três pessoas conhecem o do Alameda, e só Jonas conhece o outro; o do Alameda atende 60 pessoas por mês, e o da Ipê, 25. Ivo escreve: "são cinco técnicos, eles se entendem". Escreva: (a) a sua resposta a Ivo, em até seis linhas; (b) o critério, em até cinco linhas, para circular antes de qualquer nota; (c) o que você diz a Vilma se o sistema dela perder.
:::

::: solucao Uma resposta defensável, comentada
**(a)** "O grupo tem quatro votos de um lado e um do outro, e duas pessoas avaliando o próprio trabalho. Se o Alameda vencer, a Ipê não vai acreditar, mesmo que a escolha esteja certa. Proponho duas pessoas de cada casa e uma de fora, das finanças. Vilma e Jonas explicam os sistemas, respondem a perguntas e não dão nota. Custa uma semana."

**(b)** *1. O cálculo acerta os mesmos cem casos, escolhidos pelas duas casas? Se errar, sai. 2. Quanto custa mudar uma regra, em dias, medido na última mudança real? 3. Quantas pessoas saberão mantê-lo em seis meses, com treino? 4. Quanto deixa de sair do caixa quando o outro acabar? 5. Empate: fica o que obriga menos clientes a mudar.* O tamanho de cada casa não entra. A terceira linha pesa contra o da Ipê, e é honesto que pese.

**(c)** "O cálculo da Ipê ganhou nas linhas 1 e 2. O seu segurou o banco por nove anos, e isso vai escrito no relatório. Você está fora da lista de cortes desta migração: Ivo confirmou hoje. Preciso de você para achar as regras que ninguém documentou, e quero que escolha o que fazer depois." Diga a terceira frase só se Ivo confirmou de verdade.

**O que se perde.** Uma semana, e parte da boa vontade de Ivo, que vai ouvir que o grupo dele era torto. Se os dois cálculos empatarem no caro e no lento, a semana terá comprado só confiança.

**Também se sustenta** manter as cinco pessoas, com notas dadas em separado e publicadas com o motivo. **Não se sustenta** escolher o da Ipê "para dar um sinal": é o mesmo erro, com a simpatia do outro lado.

**Critérios de correção (10 pontos).** Mostra o conflito de interesse sem acusar ninguém (3). O critério pode ser conferido por quem não estava lá (3). Trata o risco de uma pessoa só como fato, e não como argumento de ocasião (2). Dá a Vilma a verdade, o motivo e um lugar confirmado (2).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** De cada tamanho de janela de observação, quantos sistemas declarados sem uso voltam a ser usados dentro de um ano?

**Método.** Estudo retrospectivo com registros de acesso. Escolha uma organização que guarde pelo menos dois anos de registros de entrada em seus sistemas; universidades e órgãos públicos são bons candidatos. Para cada sistema e cada dia do primeiro ano, simule janelas de 30, 60, 90, 180 e 365 dias. Marque quando a janela sai vazia e verifique se houve uso nos 365 dias seguintes.

**Dado.** Data de acesso e identificador do sistema. Não é preciso saber quem acessou. Agregue por dia antes de receber o arquivo, para não tratar dado pessoal sem necessidade.

**Análise.** Taxa de alarme falso por tamanho de janela e por mês de início, com intervalo obtido por reamostragem de sistemas, e não de dias, porque dias do mesmo sistema se parecem. Compare com a fórmula $1 - w/T$ desta aula.

**Ameaças à validade.** Robôs e testes automáticos contam como uso; separe-os. Sistemas acessados por arquivo ou por outro sistema não aparecem no registro de entrada. E o que já foi desligado sumiu da amostra: o estudo só vê sobreviventes.

# lembrar
## O que está firme, o que é razoável e o que ninguém mediu
**Firme, porque é conta ou prova.** Rateio não é economia. A melhor escolha em conjunto pode ser invisível a quem avalia um por um. Sessenta dias não veem um uso anual em data desconhecida.

**Medido, com limites.** Gente experiente erra sobre o uso dos próprios sistemas, em um estudo de caso cuidadoso. Despesas caem menos do que sobem, em 198 empresas brasileiras. O custo de operação acompanha interfaces e usos, em uma montadora. Mostrar às pessoas os próprios números ajuda a abandonar práticas, em medicina.

**Opinião de quem faz.** Os seis portões, as duas passadas de avaliação e a tabela do que cortar e proteger são propostas da aula, apoiadas em relatos e não em comparação.

**Sem medida que tenhamos encontrado.** Quanto uma organização economiza, depois de um ano, com um programa de racionalização, comparada a outra parecida que não fez. Todos os números de economia que achamos foram declarados por quem tinha interesse no resultado, e o GAO avisa que os exemplos de seu relatório são estimativas dos próprios órgãos.

## A discussão de fundo: carteira ou jardim?
A palavra **carteira** vem das finanças e traz uma suposição: os itens podem ser comprados e vendidos quase sem atrito, e o que importa é o conjunto de risco e retorno. Quem pensa assim procura a composição ideal e chega nela por movimentos grandes.

Quem mantém sistemas costuma falar outra língua. Os itens crescem uns sobre os outros, a saída custa caro e muda o vizinho, e o cuidado não acaba. O estudo de Mehrizi e colegas está mais perto dessa imagem: terminar é um processo com vaivém, que às vezes fortalece o que vai acabar [@mehrizi2019]. Os teoremas desta aula ficam no meio. Eles tratam a carteira como conjunto, e o que mostram é justamente que os itens não são independentes.

A escolha da imagem muda o orçamento. Quem vê uma carteira financia um projeto com fim. Quem vê um jardim financia uma rotina. O guia americano de 2026, depois de dez anos de tentativas, escreve que racionalizar é disciplina permanente [@dow2026, p. 7]. Uma organização pequena pode ter os dois: uma limpeza com data para começar e um dia por trimestre para o resto da vida.

## Três perguntas abertas e como investigar cada uma
::: aberto Quanto da economia prometida aparece no caixa?
**Por que está aberta:** Pires e Marcondes sugerem medir o retorno financeiro da integração de sistemas como próximo passo, porque ele é difícil de obter com as áreas técnicas [@pires2017, p. 178].
**Método:** acompanhar uma amostra de desligamentos desde a aprovação e comparar a promessa com pagamentos de fato encerrados 12 e 24 meses depois.
**Dado:** ficha de aprovação, contratos, pagamentos e quadro de pessoas.
**Ameaça:** quem abre os livros costuma ser quem foi bem. Peça a lista completa de aprovações antes de escolher os casos.
**O que mudaria a conclusão:** se a razão entre realizado e prometido ficar perto de 1 mesmo quando há rateio, o alerta central desta aula é exagerado.
:::

::: aberto A evidência do sistema melhora a decisão, ou só a confiança nela?
**Por que está aberta:** Karper e colegas concluem que a conversa com as pessoas é necessária e não é suficiente, e pedem práticas que juntem relato e evidência extraída do sistema [@karper2026, p. 9].
**Método:** duas equipes avaliam a mesma carteira, uma só com entrevistas e outra com entrevistas e registros de uso. Um ano depois, contam-se os desligamentos que precisaram voltar atrás.
**Ameaça:** desligamentos errados são raros, e uma empresa só não dá casos suficientes. Será preciso juntar várias.
**O que mudaria a conclusão:** se a taxa de arrependimento for igual, a coleta cara de registros precisa de outra justificativa.
:::

::: aberto Quem fica sem quando um serviço de pouco uso acaba?
**Por que está aberta:** os critérios que lemos medem volume. O estudo do Chrome mostra um caso em que a média escondeu uma plataforma inteira [@mirian2019, p. 7]. Não encontramos trabalho que siga as pessoas depois do desligamento.
**Método:** antes de encerrar serviços públicos digitais de baixo uso, convidar quem os utiliza e entrevistar as mesmas pessoas três e nove meses depois.
**Ética:** consentimento, linguagem acessível e devolução do resultado. Quem perdeu o serviço não pode ser só fonte de dado.
**O que mudaria a conclusão:** se a maioria encontrar alternativa equivalente sozinha, o portão 3 pode ser mais leve para serviços parecidos.
:::

## O que faria esta aula mudar de conselho
Três achados bastariam. Um estudo com comparação mostrando que metas de quantidade reduzem despesa conferida tanto quanto metas de caixa derrubaria a tabela das manobras. Uma série de desligamentos em que janelas de 60 dias quase não produzem arrependimento diria que usos anuais são mais raros do que o palpite de 30%. E dados de custo mostrando que a despesa de servidores cai aos poucos, sistema a sistema, como na cobrança por uso da nuvem, enfraqueceria o argumento do conjunto: ali o rateio se aproxima do caixa.

Este último já é parcialmente verdade. Quando cada sistema paga pelo que consome, desligar um libera o seu consumo no mesmo mês. O servidor compartilhado some da história e deixa parentes: a licença por faixa, a equipe, o contrato mínimo com o provedor. Procure o que ainda é dividido, porque é ali que a planilha mente.

## Leve isto para a segunda-feira
1. Peça a finanças a lista de contratos de tecnologia com a data de renovação e o prazo de aviso. Marque os que vencem em até seis meses.
2. Ordene os sistemas pelo dinheiro que **sai do caixa** se acabarem. Trate primeiro os que somam 80%.
3. Para cada candidato ao fim, pergunte quem o usa uma vez por ano e em que mês.
4. Desenhe quem divide servidor, licença ou equipe com quem. Decida por grupo, e não por linha.
5. Dê a cada fim uma pessoa responsável, um jeito de voltar e uma data para conferir a economia.

**Quando não usar.** Com uma dúzia de sistemas conhecidos por todo mundo, uma tarde de conversa resolve. Quando a decisão de cortar já foi tomada, a racionalização vira cobertura: diga o que está sendo cortado e o que se perde. E quando o problema é um sistema só, grande e doente, cuide dele; a carteira pode esperar.

A decisão tomada aqui vai precisar ser contada a pessoas que querem saber coisas diferentes. É o assunto de [aula:visoes].
