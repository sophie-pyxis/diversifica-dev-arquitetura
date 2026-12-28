# ideia
## Três palavras para a margem, e cada uma responde a outra pergunta
A primeira passada levou dois centavos até o resultado do banco. No caminho apareceu a palavra margem, e ela costuma causar metade das discussões. Há pelo menos três medidas com nomes parecidos.

O **spread** é uma diferença de taxas: quanto o banco recebe por cento, menos quanto paga por cento. A **margem financeira** é dinheiro: juros recebidos menos juros pagos no ano. A **NIM**, margem líquida de juros, é a margem financeira dividida pelos ativos que rendem juros. Todas falam da mesma atividade, e só se comparam depois de uma conta.

Chame de $A$ os ativos que rendem juros, de $L$ as dívidas que pagam juros, de $r_A$ a taxa recebida e de $r_L$ a taxa paga.

::: teorema A NIM é o spread mais o valor do dinheiro que não custa juros
$$ \text{NIM} = (r_A - r_L) + r_L\left(1 - \frac{L}{A}\right) $$
:::

::: demonstracao
A margem financeira é $r_A A - r_L L$. Divida por $A$: $\text{NIM} = r_A - r_L \frac{L}{A}$. Some e subtraia $r_L$: $\text{NIM} = r_A - r_L + r_L - r_L\frac{L}{A}$. Junte os dois últimos termos e o resultado aparece.
:::

A segunda parcela é a parte esquecida. Ela mede o que o banco ganha por financiar uma fatia dos ativos com dinheiro que não paga juros: capital dos sócios e saldo parado em conta corrente. No Banco Alameda, fictício, os ativos são 6.000 e rendem 15%; as dívidas são 4.800 e custam 10%. O spread é de 5 pontos. A outra parcela é $10\% \times (1 - 0{,}8) = 2$ pontos. A NIM é 7%, como na primeira passada.

Agora repita com os juros mais altos do desafio. O spread cai para 4,4 pontos. A segunda parcela **sobe** para 2,2, porque o dinheiro sem juros vale mais quando os juros sobem. A NIM fica em 6,6%. A queda do spread foi de 0,6 ponto, e a da NIM, de 0,4. Quem olha só o spread exagera a perda deste banco.

A literatura chama essa segunda parcela de **efeito dotação**. O capital dos sócios não paga juros, então o que ele rende cai junto com a taxa. Com os depósitos acontece algo parecido: eles costumam pagar menos que o mercado, e esse desconto encolhe quando a taxa chega perto de zero [@borio2015, p. 6]. É a mesma álgebra do teorema, com nome e história.

::: definicao Margem e eficiência, nesta aula
**Margem** é o que sobra entre receber e pagar pelo dinheiro. **Eficiência** é quanto o banco gasta para fazer isso funcionar. O custo por transação vive na segunda. O resultado precisa das duas, e a decisão sobre uma mexe na outra. O índice que as põe na mesma fração é o assunto de [aula:eficiencia], e o retorno sobre o capital, o de [aula:roebanco].
:::

## A mesma sigla com dois denominadores
Até a NIM, que parece padronizada, muda de um relatório para outro. O banco britânico TSB, que volta na parte sobre o que dá errado, publicou NIM de 2,87% em 2018. Uma nota de rodapé avisa que a margem foi dividida pela média dos **empréstimos a clientes** [@tsb2019]. O Banco Central do Brasil, em seu relatório, usa NIM para falar da margem **de crédito** [@refoutubro2026, p. 40]. Esta aula divide pelos ativos que rendem juros, inclusive títulos.

::: exemplo O banco que melhora em um relatório e piora no outro
Números fictícios. Dos 6.000 do Banco Alameda, 4.200 são empréstimos e 1.800 são títulos. A margem é 420. Dividida por todos os ativos, dá 7%. Dividida só pelos empréstimos, dá 10%.

O banco vende 600 em títulos, usa o dinheiro para pagar dívida, e a margem cai para 400. Pela primeira conta, a NIM **sobe**: $400/5.400 = 7{,}4\%$. Pela segunda, ela **cai**: $400/4.200 = 9{,}5\%$. Os dois relatórios são honestos.
:::

A nota de rodapé vale mais que o número. Antes de comparar duas NIMs, copie as duas definições para o mesmo papel. A primeira passada pediu isso para o custo por transação, e a regra é a mesma.

## O que um banco produz? Duas respostas que mudam a conta
A discussão entre Teo e Aiko repete um debate antigo da economia bancária. Para medir eficiência, é preciso dizer o que o banco **produz**. Há duas tradições.

A primeira vê o banco como uma **fábrica de serviços**. Ele produz pagamentos, saques, contas abertas. O custo por transação é a medida natural. A segunda vê o banco como **intermediário**. Ele transforma o dinheiro de uns no empréstimo de outros. O produto é o saldo emprestado e aplicado, e os depósitos entram como matéria-prima.

David Humphrey e colegas explicam a diferença ao estudar pagamentos na Europa. O caminho usual relaciona o custo do banco ao **saldo** de empréstimos e depósitos, supondo que o saldo reflete o serviço prestado. Eles contaram transações, caixas eletrônicos e agências, e deixaram os juros de fora, para enxergar que serviço custa mais [@humphrey2003, p. 2-3].

A escolha muda o julgamento sobre o mesmo cliente. Na fábrica, quem paga muitas contas e deixa saldo é caro. No intermediário, é fonte de dinheiro barato. Nenhuma das duas visões está errada, e cada uma esconde o que a outra mostra. Teo fala a língua da fábrica. Aiko fala a do intermediário. Lúcia, de finanças, faz o papel de tradutora, e a folha da primeira passada funciona porque põe as duas na mesma soma.

## De onde vem a margem, segundo quem tentou explicá-la
Por que um banco cobra mais do que paga? A resposta mais citada é de Thomas Ho e Anthony Saunders, de 1981, uma das fontes desta aula. Eles veem o banco como um comerciante que fica no meio: os depósitos e os pedidos de empréstimo chegam em horas diferentes, e o banco carrega o risco de os juros mudarem no intervalo. A margem paga por essa espera [@hosaunders1981].

A ideia foi testada no Brasil. Fernando Bignotto e Eduardo Rodrigues, em trabalho do Banco Central, estudaram bancos entre 2001 e 2004 e acharam três fatores que aumentam o spread: risco de crédito, risco de juros e **custos administrativos** [@bignotto2006, p. 3]. O terceiro interessa a esta aula. Ele diz que o custo de operar não some no fim da conta: uma parte chega a quem toma emprestado. A amostra era pequena para o método usado, e os autores avisam disso [@bignotto2006, p. 21].

Lívia Pirtouscheg, em dissertação na Universidade Federal de Uberlândia, acompanhou os 25 maiores bancos entre 2009 e 2013 e defendeu que as duas explicações precisam andar juntas. A taxa básica de juros define o piso do spread, e a **concorrência**, o teto. Estudar uma sem a outra leva a conclusões erradas [@pirtouscheg2014, p. 6, 72]. Tarciso Gouveia da Silva, na UFRJ, trouxe um terceiro ângulo, o das expectativas. Com 135 bancos entre 2003 e 2011, achou que a margem responde à inflação e aos juros que o mercado **espera**, e não só aos que já aconteceram [@silva2012, p. 112-113].

Postos lado a lado, os três estudos brasileiros concordam menos do que parece.

| Estudo | Amostra | Inadimplência ou risco de crédito |
|---|---|---|
| Bignotto e Rodrigues [@bignotto2006, p. 3] | bancos, 2001 a 2004 | mais risco, spread **maior** |
| Silva [@silva2012, p. 112] | 135 bancos, 2003 a 2011 | a provisão ajuda a explicar a margem |
| Pirtouscheg [@pirtouscheg2014, p. 72] | 25 bancos, 2009 a 2013 | mais inadimplência, spread **menor** |

O terceiro resultado contraria a intuição de que o bom pagador paga pelo mau. Há explicações que não exigem erro de ninguém, e as que seguem são desta aula. Os três medem coisas diferentes: um olha a provisão que cada banco fez, outro a inadimplência das pessoas no país inteiro. A margem de Silva é a que **sobrou** no balanço, e a de Pirtouscheg parte da taxa **cobrada** no crédito pessoal. E um banco assustado pode recusar os clientes mais arriscados, que pagariam mais, o que baixa a taxa média justamente quando a inadimplência sobe.

A consequência prática é de humildade. Se três pesquisas cuidadosas, no mesmo país, divergem sobre o sinal de um fator tão óbvio, um slide que explica a margem do trimestre com uma causa só merece perguntas.

Asli Demirgüç-Kunt e Harry Huizinga, também citados na primeira passada, compararam bancos de 80 países. Margem e lucro variavam com características do banco, com a economia, com os impostos e com as regras de cada lugar [@demirguc1999]. Por isso, comparar a NIM do seu banco com a de um banco estrangeiro quase nunca informa sobre a gestão de nenhum dos dois.

São quatro candidatas principais para a mesma diferença: risco, custo, poder de mercado e expectativa. Um projeto de tecnologia mexe diretamente em uma. Guarde isso para quando alguém prometer que a plataforma nova "melhora a margem".

## Quanto do juro brasileiro é custo de operar
O Banco Central publica a conta por dentro. O **ICC**, indicador do custo do crédito, mede quanto custam em média os empréstimos em aberto no país. Em 2025, foram 20,93% ao ano. A decomposição está na edição de maio de 2026 do Relatório de Estabilidade Financeira [@refmaio2026, p. 62].

| Parte do custo do crédito em 2025 | Pontos percentuais | Fatia do total |
|---|---|---|
| Custo de captar o dinheiro | 8,32 | 40% |
| Inadimplência | 4,61 | 22% |
| Despesas administrativas | 2,89 | 14% |
| Tributos e fundo garantidor | 2,59 | 12% |
| Margem financeira do ICC | 2,52 | 12% |

Repare no nome da última linha. "Margem financeira do ICC" é o que sobra para o banco **depois** de tudo, inclusive de inadimplência e despesas. É outra coisa, menor que a margem financeira do Banco Alameda, que vem **antes** dessas contas. A mesma palavra, no mesmo assunto, em dois degraus diferentes da escada.

Faça a conta que o projeto de Teo provoca. Se todas as despesas administrativas do sistema caíssem 17% e a economia fosse inteira para quem deve, o custo médio cairia cerca de meio ponto: de 20,93% para 20,45%. É dinheiro de verdade em escala nacional. Compare com o que os outros pedaços fizeram sozinhos em um ano: de 2024 para 2025, a inadimplência somou 0,45 ponto, e a captação, 0,79. Um corte enorme e improvável em todos os bancos seria apagado por um ano comum do resto da conta. O cálculo é desta aula e supõe que tudo o mais fique parado. A mesma tabela, vista pelo lado de quem capta, está em [aula:roebanco].

```svg alt="Cinco barras com as partes do custo do crédito: captar 8,32, inadimplência 4,61, operar 2,89, tributos 2,59 e sobra 2,52" legenda="Compare os comprimentos, em pontos percentuais por ano. O trecho tracejado é o efeito de cortar 17% de todas as despesas administrativas do sistema. Dados do Banco Central; o trecho tracejado é conta da aula."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">custo médio do crédito em 2025: 20,93%</text><text x="150" y="65" font-size="15" text-anchor="end" fill="#e6edf3">captar o dinheiro</text><rect x="160" y="44" width="175" height="30" rx="4" fill="#6aaeff"/><text x="342.72" y="65" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">8,32</text><text x="150" y="107" font-size="15" text-anchor="end" fill="#e6edf3">inadimplência</text><rect x="160" y="86" width="97" height="30" rx="4" fill="#fb8b8b"/><text x="264.81" y="107" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4,61</text><text x="150" y="149" font-size="15" text-anchor="end" fill="#e6edf3">operar: despesas</text><rect x="160" y="128" width="61" height="30" rx="4" fill="#facc15"/><text x="228.69" y="149" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2,89</text><text x="150" y="191" font-size="15" text-anchor="end" fill="#e6edf3">tributos e fundo</text><rect x="160" y="170" width="54" height="30" rx="4" fill="#94a3b8"/><text x="222.39" y="191" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2,59</text><text x="150" y="233" font-size="15" text-anchor="end" fill="#e6edf3">sobra do banco</text><rect x="160" y="212" width="53" height="30" rx="4" fill="#34d399"/><text x="220.92000000000002" y="233" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2,52</text><rect x="211" y="128" width="10" height="30" fill="#0f1419" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15">tracejado: o que 17% a menos tiraria</text></svg>
```

## A média do país esconde dois mundos
O mesmo relatório separa o crédito **livre**, em que o banco negocia a taxa, do **direcionado**, com regras de governo, como parte da habitação e do campo. Os números de 2025 são muito diferentes [@refmaio2026, p. 64].

| Em pontos percentuais | Livre | Direcionado |
|---|---|---|
| Despesas administrativas | 4,33 | 0,86 |
| Margem financeira do ICC | 3,89 | 0,27 |
| Custo total do crédito | 29,30 | 9,59 |

Operar um real de crédito livre custa cinco vezes mais. Empréstimos menores, mais curtos e mais numerosos pedem mais trabalho por real. Um banco que troca de mistura, saindo do direcionado para o livre, vê a margem **e** o custo subirem sem que ninguém tenha mudado a eficiência de nada.

Há também um aviso de método, raro e bem-vindo. O relatório diz que a última linha da decomposição junta a remuneração dos acionistas e "outros fatores não mapeados", com erros e omissões das estimativas [@refmaio2026, p. 66]. O que sobra de uma conta herda os erros de todas as parcelas. Vale para o país, e vale para o resultado do seu projeto, que também costuma ser uma sobra.

## O custo fixo que protege a margem
Fica a impressão de que margem é assunto da tesouraria e custo é assunto da tecnologia. Um estudo muito discutido liga os dois.

Itamar Drechsler, Alexi Savov e Philipp Schnabl notaram algo estranho nos bancos americanos. Desde 1955, os juros de curto prazo foram de 0% a 16%. A NIM do sistema ficou entre 2,2% e 3,8% [@drechsler2021, p. 1093]. Os bancos emprestam a prazo longo e captam a prazo curto, então deveriam sofrer a cada alta. Não sofrem tanto porque muitos depositantes aceitam receber pouco mesmo quando os juros sobem.

Essa tolerância tem preço. O banco a compra com agências, aplicativo, atendimento e tecnologia, um gasto de 2% a 3% dos ativos que muda pouco de ano para ano [@drechsler2021, p. 1094]. Leia de novo com olhos de arquiteta: **o custo de operar bem é o que mantém o depósito barato**, e o depósito barato é parte da margem. Um corte que piora o serviço pode economizar centavos na operação e perder pontos na captação.

O resultado é dos Estados Unidos, com depósitos e concorrência próprios. No Brasil, o ciclo recente foi diferente. A taxa básica voltou a subir no segundo semestre de 2024, e a margem de crédito encolheu aos poucos desde então. O Banco Central dá duas razões: a maior parte da captação acompanha a taxa do dia, e o prazo dela é mais curto que o do crédito [@refmaio2026, p. 34]. É o Banco Alameda do desafio, em escala de país. Quanto do depósito brasileiro ainda se comporta como o americano é uma pergunta aberta, e ela volta no fim da aula.

# imagine
## O que o pastel ensina e onde ele engana
**Onde acerta.** O lucro de cada pastel é uma fatia fina, então um centavo a mais ou a menos muda muito a fatia. É por isso que 17% do custo viraram 30% do resultado.

**Onde engana.** A dona da barraca paga o guardanapo por unidade. Se usa menos, paga menos no mesmo dia. No banco, grande parte do custo de uma transação é contrato, equipe e máquina já pagos. Usar menos não devolve o dinheiro. Alguém precisa encerrar o contrato, e isso é outra decisão, com data e nome.

**O que esconde.** O freguês da barraca vem pelo pastel. Muitos clientes do banco vêm pela conta que funciona, e deixam nela um dinheiro que o banco usa para emprestar. Medir a transação sozinha é como medir só o guardanapo. A barraca também não mostra a concorrente da esquina: se ela economizar os mesmos dois centavos e baixar o preço, a dona baixa também, e a economia vai para quem come.

# preveja
## A regra que transforma 17% em 30%
A primeira pergunta da aula tem uma forma geral, útil em qualquer reunião de orçamento. Se só o custo $C$ muda, e o resultado hoje é $\pi$, então

$$ \frac{\Delta \pi}{\pi} = -\frac{C}{\pi}\cdot\frac{\Delta C}{C} $$

A fração $C/\pi$ é o amplificador. No Banco Alameda, $180/100 = 1{,}8$. Uma queda de 16,7% no custo vezes 1,8 dá 30%. Quanto **menor** o resultado, maior o amplificador, e isso leva a duas leituras opostas do mesmo número. Para quem defende o projeto, "30% a mais de resultado". Para quem conhece o balanço, "este banco ganha pouco, e qualquer coisa o balança".

O amplificador não tem lado. Se o custo da operação subir 16,7%, o resultado cai 30%. Um projeto apresentado só com a primeira frase omite metade da conta.

## Quatro previsões que costumam falhar
**"Se o volume cair pela metade, o custo cai pela metade."** Mark Anderson, Rajiv Banker e Surya Janakiraman examinaram 7.629 empresas ao longo de 20 anos. Quando as vendas subiam 1%, as despesas de vendas e administração subiam 0,55%. Quando as vendas **caíam** 1%, as despesas caíam 0,35% [@anderson2003]. O custo sobe mais fácil do que desce. A explicação testada é que alguém **decide** o que manter: dispensar uma equipe ou encerrar um contrato custa, e quem dirige espera para ver se a queda dura. As empresas não eram bancos, e lemos o resumo. A direção do efeito já é motivo para desconfiar de qualquer plano em que o custo acompanha o volume na descida.

**"Mais tecnologia, mais lucro."** Elena Beccalli reuniu 737 bancos de cinco países europeus, entre 1993 e 2000. Encontrou pouca relação entre o investimento total em tecnologia e a rentabilidade ou a eficiência [@beccalli2006, p. 20]. A parte sobre o que dá errado discute por quê.

**"Juros mais altos ajudam os bancos."** Ajudam alguns. Claudio Borio, Leonardo Gambacorta e Boris Hofmann, com 109 bancos internacionais entre 1995 e 2012, acharam relação positiva entre juros e rentabilidade, mais forte quando os juros são muito baixos [@borio2015, p. 1]. O saldo junta forças contrárias: juros mais altos aumentaram a margem, e também aumentaram as provisões e reduziram as outras receitas. Naquela amostra, a primeira força venceu [@borio2015, p. 4]. O Banco Alameda do desafio perde com a alta. As duas coisas são compatíveis: a média dos bancos não diz como as dívidas do seu banco mudam de preço.

**"Menos agência, menos gasto com gente."** Rômulo Rondini, em dissertação na FECAP, examinou bancos brasileiros enquanto a rede de agências encolhia cerca de 14% em doze anos. Menos agências vieram com menos despesa administrativa. A despesa com pessoal não mudou de forma detectável. O autor sugere que o dinheiro pode ter ido para contratar pessoas mais especializadas, em tecnologia e retaguarda [@rondini2024]. A sugestão é uma hipótese dele, e não uma medida. Uma linha do orçamento caiu, e a vizinha, que todos esperavam ver cair junto, ficou onde estava.

As quatro têm a mesma forma. Alguém observa uma relação em um ponto da cadeia e supõe que ela atravessa a cadeia inteira. O trabalho desta aula é percorrer os elos.

# rodar
## Quatro portões entre o centavo e o resultado
Teo chegou à reunião com dois centavos e saiu com 30 milhões. O caminho entre um número e outro tem quatro portões. Cada um pode deixar passar tudo, uma parte ou nada.

1. **O custo existe e é desta transação?** Doze centavos é uma média. Ela inclui a parte que cresce com o uso e uma fatia do que o banco pagaria de qualquer jeito.
2. **O dinheiro sai mesmo da conta?** Menos horas de servidor só viram economia se o contrato for reduzido. Menos horas de trabalho só viram economia se alguém deixar de ser contratado, ou se as pessoas passarem a fazer algo que o banco pagaria para ter.
3. **O volume e o serviço ficam iguais?** Uma plataforma mais barata e mais lenta afasta gente. Uma plataforma melhor atrai mais uso, e a conta total pode subir com o custo unitário descendo.
4. **Quem fica com a economia?** O banco, se os concorrentes não acompanharem. O cliente, se a concorrência obrigar.

```svg alt="Quatro barras centradas que encolhem: 30, 20, 12 e 8 milhões" legenda="De cima para baixo, a mesma economia depois de cada pergunta. A última barra é o que entra no resultado do primeiro ano."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3">prometido</text><rect x="50" y="34" width="300" height="26" rx="5" fill="#6aaeff"/><text x="200" y="53" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">30</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">contratos que podem acabar</text><rect x="100" y="92" width="200" height="26" rx="5" fill="#c084fc"/><text x="200" y="111" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">20</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">acabam neste ano</text><rect x="140" y="150" width="120" height="26" rx="5" fill="#facc15"/><text x="200" y="169" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">12</text><text x="200" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">menos o custo novo</text><rect x="160" y="208" width="80" height="26" rx="5" fill="#34d399"/><text x="200" y="227" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">8</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="4s" repeatCount="indefinite" path="M60 47L104 105L144 163L164 221"/></circle><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">milhões por ano; números fictícios</text></svg>
```

::: exemplo Os 30 milhões depois dos portões
Números fictícios. Dos 30 milhões, 12 são contratos que vencem este ano e serão encerrados. Outros 8 são contratos com mais dois anos de prazo. Os 10 restantes são horas de uma equipe que continua na folha.

No primeiro ano, saem da conta 12 milhões. No terceiro, 20. Os outros 10 só viram dinheiro se a equipe liberada fizer um trabalho que o banco ia contratar. A plataforma nova ainda custa 4 milhões por ano que não entraram nos 10 centavos.

O primeiro ano rende $12 - 4 = 8$ milhões, e não 30. O resultado vai de 100 a 108. O projeto pode continuar bom. O que muda é a promessa.
:::

A diferença entre 30 e 8 não é má-fé de ninguém. Teo dividiu a conta pelo volume, como manda a definição de custo unitário, tratada em [aula:custotransacao]. O erro é usar o custo **médio** para prever o que acontece quando algo muda. Para isso serve o custo que **deixaria de existir**, e essa lista só se faz contrato por contrato.

## Economia e margem na mesma folha
Aiko pediu as duas coisas na mesma página. O programa faz a página. As linhas dizem quanto da economia prometida sai mesmo da conta. As colunas dizem quanto a NIM muda, em pontos percentuais. Cada número é o resultado do ano, em milhões, a partir dos mesmos dados da primeira passada.

```python rodar
MARGEM, TARIFAS, OUTROS, OPERACAO = 420, 130, 270, 180
ATIVOS = 6000


def resultado(sai_da_conta, muda_nim):
    economia = 30 * sai_da_conta
    margem = MARGEM + ATIVOS * muda_nim / 100
    return margem + TARIFAS - OUTROS - (OPERACAO - economia)


mudancas = (-0.6, -0.3, 0, 0.3)
print("a NIM muda".ljust(18), *(f"{x:6.1f}" for x in mudancas))
for parte in (1.0, 0.6, 0.3):
    linha = [resultado(parte, x) for x in mudancas]
    numeros = " ".join(f"{v:6.0f}" for v in linha)
    print(f"{parte:.0%} da economia".ljust(18), numeros)
```

Leia primeiro a coluna do zero: com a economia inteira, 130; com 30% dela, 109. Depois leia a primeira linha: se a NIM cair 0,6 ponto, o resultado é 94, **menor** que os 100 de antes do projeto. O projeto funcionou por inteiro, e o ano piorou.

O ponto em que uma coisa anula a outra sai de uma divisão. A economia de 30 equivale a $30/6.000 = 0{,}5$ ponto de NIM. Essa é a medida de comparação que faltava à reunião. "O projeto vale meio ponto de margem" diz à diretoria, na língua dela, o tamanho do que está em jogo.

::: limite O que a tabela supõe
As linhas e as colunas são tratadas como independentes. Vimos que não são: um serviço pior pode encarecer a captação. A tabela também ignora perdas de crédito, impostos e capital. O efeito do capital está em [aula:capitalarq].
:::

## Para que lado o volume puxou
No ano seguinte, a conta da operação foi de 180 para 210 milhões. Bento quer saber por quê. Existem duas causas possíveis, o preço de cada transação e a quantidade delas, e dá para separá-las com uma igualdade.

$$ c_1Q_1 - c_0Q_0 = \underbrace{(c_1-c_0)\,Q_0}_{\text{efeito custo}} + \underbrace{c_0\,(Q_1-Q_0)}_{\text{efeito volume}} + \underbrace{(c_1-c_0)(Q_1-Q_0)}_{\text{os dois juntos}} $$

Para conferir, abra os parênteses do lado direito: sobram só os termos do lado esquerdo.

::: exemplo Dois anos com o mesmo total e histórias opostas
**Ano A.** O volume continua em 1,5 bilhão e o custo unitário vai de 12 para 14 centavos. Efeito custo: $0{,}02 \times 1.500 = 30$ milhões. Efeito volume: zero. A operação ficou pior.

**Ano B.** O custo unitário cai de 12 para 10,5 centavos e o volume sobe para 2 bilhões. Efeito custo: $-0{,}015 \times 1.500 = -22{,}5$. Efeito volume: $0{,}12 \times 500 = 60$. Os dois juntos: $-0{,}015 \times 500 = -7{,}5$. Total: 30 milhões. A operação ficou melhor e mais usada.

Os dois anos mostram "210 milhões, alta de 30" no orçamento. O primeiro pede conserto. O segundo pede uma pergunta sobre receita: o uso novo trouxe cliente, saldo ou tarifa?
:::

A tesouraria usa a mesma igualdade para a margem, com taxa no lugar de custo e saldo no lugar de volume. Pôr as duas decomposições lado a lado evita uma confusão comum, a de festejar uma margem maior que veio de emprestar mais, e não de emprestar melhor.

A terceira parcela costuma ser empurrada para uma das outras duas sem aviso. Escolher para qual é uma decisão, e muda o nome de quem recebe o elogio. Mostre-a à parte ou diga onde a pôs.

## O que Bento faz com a página
Bento continua sem saber se os juros vão subir. A página muda a pergunta que ele faz. Antes: "dois centavos é muito?". Depois: "se a margem cair meio ponto, o que já terá saído da conta?".

A resposta depende da ordem. Se os contratos de 12 milhões forem encerrados no primeiro semestre, o banco chega ao segundo com alguma folga. Se a equipe de Teo começar pela parte que rende só no terceiro ano, a folga não existirá quando a margem mexer. O projeto técnico é o mesmo. A sequência é uma decisão financeira, e quem desenha a arquitetura é quem conhece as dependências que a permitem ou impedem.

O caso fecha com um acordo de três linhas, que a equipe repete todo mês:

- quanto saiu da conta até hoje, com o número do contrato encerrado;
- quanto falta sair, com data e responsável;
- quanto a margem mudou no mesmo período, e por quê.

A terceira linha não é de Teo, e está ali para que ninguém atribua ao projeto um ganho, ou uma perda, que veio dos juros.

# linhas
## A linha dos juros esconde duas velocidades
A primeira passada tratou juros recebidos e juros pagos como dois números. Por dentro, cada um é uma pilha de contratos que mudam de preço em datas diferentes. Um empréstimo de casa pode manter a taxa por anos. Um depósito que acompanha a taxa básica muda no dia seguinte.

Chame de **beta** a fração de uma mudança nos juros que chega a cada lado em um período. Se a taxa básica sobe 1 ponto e os ativos passam a render 0,4 ponto a mais, o beta dos ativos é 0,4. A mudança na margem é

$$ \Delta M = (\beta_A A - \beta_L L)\,\Delta r $$

No desafio da primeira passada, $\beta_A = 0{,}4$ e $\beta_L = 1$. Com $A = 6.000$, $L = 4.800$ e $\Delta r = 1\%$, a conta dá $24 - 48 = -24$ milhões, como você encontrou.

::: teorema Quando a margem não sente os juros
$\Delta M = 0$ para qualquer $\Delta r$ se, e somente se, $\beta_A / \beta_L = L / A$ (com $\beta_L$ e $A$ positivos).
:::

::: demonstracao
$\Delta M$ é o produto de $(\beta_A A - \beta_L L)$ por $\Delta r$. Ele é zero para todo $\Delta r$ exatamente quando o primeiro fator é zero, isto é, $\beta_A A = \beta_L L$. Divida os dois lados por $\beta_L A$.
:::

No Banco Alameda, $L/A = 0{,}8$. Para não sentir os juros, os ativos teriam de repassar 80% do que as dívidas repassam. Eles repassam 40%, e por isso o banco perde quando os juros sobem e **ganha quando caem**. O mesmo banco, a mesma equipe, dois anos diferentes.

Nos dados americanos, os dois betas médios são quase iguais: 0,345 para o que os bancos pagam e 0,351 para o que recebem [@drechsler2021, p. 1095]. Ninguém planejou essa igualdade em uma reunião de tecnologia. Mas ela depende de o depositante ficar, e o depositante fica por causa do serviço.

Dá para ver o tamanho do que essa igualdade evita. Os ativos dos bancos americanos levavam em média 3,7 anos para mudar de preço, e as dívidas, 0,3 ano. Se os depósitos pagassem a taxa do mercado, uma alta de 1 ponto tiraria 3,4 pontos de margem, somados ao longo dos anos seguintes, e o valor dos bancos na bolsa cairia 34%. A queda observada foi de 4,2% [@drechsler2021, p. 1093]. O que separa os dois números é o depositante que não vai embora.

O que a arquitetura entrega à tesouraria é a possibilidade de **conhecer** esses betas. Isso pede, por contrato, a data em que a taxa muda, o índice que a move, o saldo e a chance de o cliente sair antes. Bancos em que esses quatro dados moram em sistemas diferentes calculam o risco da margem com médias, e descobrem o beta verdadeiro no ano em que ele dói.

## O aplicativo segura o cliente ou abre a porta?
O argumento anterior tem uma consequência agradável para quem constrói sistemas: serviço bom mantém depósito barato. Há evidência do contrário, e ela merece o mesmo espaço.

Mudar o dinheiro de banco já custou uma ida à agência. Hoje custa um toque. Modi e colegas citam um trabalho de Koont, Santos e Zingales, de 2024, por este achado: quando a taxa básica americana sobe, os bancos com operação digital **mais forte** perdem mais depósitos e passam a pagar mais pela captação [@modi2026, p. 6-7]. Lemos a descrição que Modi e colegas fazem, e não o estudo original.

As duas ideias cabem na mesma equação. O serviço digital pode baixar o custo de operar e, ao mesmo tempo, **aumentar** $\beta_L$, a fração dos juros que chega ao depositante. O primeiro efeito aparece no painel de Teo. O segundo, no de Aiko, e só quando os juros sobem.

::: exemplo Quando o beta apaga a economia
Números fictícios. A plataforma economiza 30 milhões por ano. A facilidade de mover dinheiro faz $\beta_L$ passar de 0,5 para 0,7. Com dívidas de 4.800, uma alta de 1 ponto nos juros custa $4.800 \times 0{,}2 \times 1\% = 9{,}6$ milhões a mais do que custaria antes. Uma alta de 3 pontos custa 28,8 e consome quase toda a economia. Se os juros caírem 3 pontos, o mesmo beta devolve 28,8.
:::

O exemplo não é argumento contra o aplicativo. O banco que não o oferece perde o cliente de outro jeito. Ele mostra que a plataforma muda a **sensibilidade** do banco aos juros, e que essa mudança deveria estar na folha de aprovação, assinada pela tesouraria.

## O custo de 12 centavos é uma média, e a média responde a uma pergunta só
Doze centavos responde a "quanto custou, em média, cada transação do ano passado?". Não responde a "quanto custa a próxima?" nem a "quanto economizo se fizer menos?". Separe a conta em duas partes: $F$, que não muda com o volume dentro de um período, e $v$, que muda.

$$ c(Q) = \frac{F}{Q} + v $$

::: exemplo A mesma operação, três respostas
Suponha que, dos 180 milhões, 135 sejam fixos e 45 variem com o volume, 3 centavos por transação. Números inventados.

- **Custo médio hoje:** $135/1.500 + 0{,}03 = 0{,}12$.
- **Custo de mais uma transação:** 3 centavos, enquanto couber na capacidade.
- **Economia se 10% das transações migrarem para outro lugar:** $150 \times 0{,}03 = 4{,}5$ milhões, e não $150 \times 0{,}12 = 18$.

E o custo médio das que ficaram **sobe**, para $135/1.350 + 0{,}03 = 0{,}13$.
:::

A última linha explica uma espiral conhecida. Uma área cobra das outras o custo médio. Uma delas sai, porque acha caro. O custo médio de quem ficou sobe. A próxima a sair já tem um argumento melhor. No fim, a plataforma é encerrada por ser cara, e ela só ficou cara porque foi sendo abandonada. A conta do banco inteiro mal mudou durante o processo.

O efeito dos custos que resistem à queda, visto na parte das previsões, reforça a espiral. Use os coeficientes daquele estudo como ordem de grandeza, já que ele não trata de bancos. Um plano supõe que 10% menos uso traga 10% menos custo: 18 milhões. Com a resistência medida, viriam 3,5%, ou 6,3 milhões. O custo médio, em vez de ficar em 12 centavos, iria a $173{,}7/1.350 = 12{,}9$. Quem lê o painel vê uma equipe que piorou, e a equipe não fez nada diferente.

A regra prática: use a média para acompanhar e comparar ao longo do tempo. Use o custo que deixa de existir para decidir migrar, desligar ou terceirizar. Em [aula:unitario] e [aula:margemunit] a mesma separação aparece em outros negócios.

## Uma transação deficitária pode pagar o banco
Há um motivo mais fundo para não julgar a transação sozinha. O cliente que paga contas pelo aplicativo deixa saldo na conta. Esse saldo financia empréstimos, e quase não custa juros.

::: exemplo Vista de perto e vista de longe
Uma pequena empresa fictícia faz 120 transações por ano. A 12 centavos, custa 14,40. Não paga tarifa. Para a equipe de pagamentos, dá prejuízo.

Ela mantém em média 2.000 parados. Se o banco pode aplicar dinheiro a 15%, esse saldo vale até 300 por ano. Uma parte se perde em depósitos obrigatórios no Banco Central, liquidez e custos da conta. Suponha que sobre metade: 150. A empresa rende 150 e custa 14,40.

Agora a equipe de pagamentos propõe cobrar 5 centavos por transação para "cobrir parte do custo". Ganharia 6 por cliente. Se 1 em cada 20 clientes for embora, o banco perde $150/20 = 7{,}50$ por cliente da base. A tarifa que melhora a área piora o banco.
:::

```svg alt="Duas caixas: a de cima mostra a transação com prejuízo de 14,40; a de baixo mostra a cliente com ganho de 135,60" legenda="A caixa de cima é a conta da equipe de pagamentos. A de baixo soma o saldo que a conta traz. Números fictícios do exemplo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="96" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="30" y="40" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">vista de perto: a transação</text><text x="30" y="68" font-size="15" text-anchor="start" fill="#e6edf3">tarifa: 0</text><text x="30" y="92" font-size="15" text-anchor="start" fill="#e6edf3">custo: 14,40 por ano</text><text x="370" y="82" font-size="20" text-anchor="end" fill="#fb8b8b" font-weight="700">−14,40</text><rect x="14" y="128" width="372" height="122" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="154" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">vista de longe: a cliente</text><text x="30" y="182" font-size="15" text-anchor="start" fill="#e6edf3">saldo parado: rende 150</text><text x="30" y="206" font-size="15" text-anchor="start" fill="#e6edf3">transações: custam 14,40</text><text x="30" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">por ano</text><text x="370" y="208" font-size="20" text-anchor="end" fill="#34d399" font-weight="700">+135,60</text><path d="M200 110V120" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 128l-6 -9h12z" fill="#94a3b8"/><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">a mesma empresa, no mesmo ano</text></svg>
```

Quem junta as duas vistas é o **preço de transferência**: a taxa que a tesouraria paga, por dentro, à área que traz depósitos, e cobra da área que empresta. Sem ela, a margem aparece inteira em quem empresta, e quem mantém a conta funcionando parece só custo.

O instrumento é antigo e muitas vezes malfeito. Joel Grant, do regulador australiano, analisou respostas de 38 grandes bancos de nove países depois da crise. Muitas práticas eram deficientes: bancos sem política escrita, com uma única taxa média para todos os prazos, e alguns que **não atribuíam custo de liquidez aos ativos** [@grant2011]. O assunto da liquidez em si pertence a [aula:liquidez].

Para a arquitetura, há uma consequência concreta. O sistema que calcula o custo por transação e o que calcula a margem por cliente precisam da mesma chave de cliente e do mesmo mês. Se não têm, cada área defende o seu número, e os dois estão certos.

## O dia de pico decide o custo do ano
Por que o custo fixo de uma operação de pagamentos é tão alto? Porque ela é construída para o pior minuto, e paga o ano inteiro por ele.

Um bilhão e meio de transações por ano são cerca de 48 por segundo, em média. Ninguém paga conta em média. No quinto dia útil, perto do meio-dia, o volume pode ser muitas vezes maior. Chame de $\kappa$ a razão entre o pico e a média, e de $h$ o custo de manter, durante um ano, capacidade para uma transação por segundo. O custo de capacidade por transação é

$$ \frac{h \cdot \kappa \cdot \bar{q}}{\bar{q} \cdot T} = \frac{h\,\kappa}{T} $$

em que $\bar{q}$ é a média por segundo e $T$, o número de segundos do ano. O volume **desaparece** da conta. Se o pico cresce na mesma proporção que a média, mais volume não dilui esse custo. O que o reduz é diminuir $\kappa$, a pontudez da demanda, ou pagar capacidade por uso.

São decisões de arquitetura com nome: agendar o que não precisa ser na hora, espalhar o fechamento de lotes, separar consultas de pagamentos, contratar capacidade que cresce e encolhe. Cada uma tem um custo do outro lado. Capacidade por uso sai mais cara por hora, e só compensa se o pico for curto. Adiar pagamento que o cliente espera na hora mexe no serviço, o terceiro portão.

## Economia tem data, e a data vale dinheiro
Um projeto de 30 milhões por ano parece igual se começar em janeiro ou dois anos depois. Traga os valores a hoje, com 15% ao ano, número inventado, em um horizonte de cinco anos.

| Primeiro ano com economia | Valor de hoje dos cinco anos |
|---|---|
| Ano 1 | 101 milhões |
| Ano 2 | 74 milhões |
| Ano 3 | 52 milhões |

Cada ano de atraso custou cerca de um quarto do valor inicial. Em plataformas grandes, atraso é o caso comum. Isso favorece entregar por partes: um pedaço que rende 8 milhões no primeiro ano pode valer mais que o projeto completo dois anos depois. Favorece também uma pergunta incômoda sobre o caminho escolhido: que parte da economia só aparece quando **tudo** estiver pronto? Quanto maior essa parte, mais o projeto se parece com uma aposta única.

## Quanta incerteza cabe em dois centavos
O custo unitário parece exato porque sai de uma divisão. As duas entradas têm erro. O volume depende do que foi contado. O custo depende de como a conta comum foi repartida: que parte da segurança, da rede e da equipe de plantão pertence aos pagamentos?

Suponha que cada custo unitário tenha uma incerteza de 1 centavo para cima ou para baixo, e que os erros do antes e do depois sejam independentes. A incerteza da **diferença** junta as duas:

$$ \sigma_{\Delta} = \sqrt{\sigma_0^2 + \sigma_1^2} = \sqrt{1^2 + 1^2} \approx 1{,}4 \text{ centavo} $$

A economia é de 2 centavos, mais ou menos 1,4. Em dinheiro, 30 milhões, mais ou menos 21. A frase "economizamos 30" vira "economizamos algo entre 9 e 51, e provavelmente perto de 30".

Existe um remédio, e ele é metodológico. Se a regra de rateio é **a mesma** no antes e no depois, os erros deixam de ser independentes: quem repartiu demais repartiu demais nos dois anos, e a diferença cancela boa parte do erro. Manter a regra velha por mais um ano, mesmo sabendo que ela é imperfeita, dá uma comparação melhor que trocar por uma regra nova e correta no meio do projeto. Melhore a regra depois, e recalcule os dois anos com ela.

O segundo remédio é não depender do rateio. A lista de contratos encerrados tem erro quase zero. Ela é a mesma resposta de sempre, agora por outro motivo.

## Mais barato pode virar mais uso
O segundo portão trata do custo que não sai. Este trata do custo que **volta**. Quando uma operação fica mais barata ou mais cômoda, ela é usada mais. Se o custo unitário cai 17% e o volume sobe 20%, o total quase não muda: $0{,}833 \times 1{,}20 = 1{,}00$.

Na Europa dos anos 1990, as transações por meios que não o dinheiro vivo cresceram 89% enquanto o custo de operação por real de ativo caía 24% [@humphrey2003, p. 4]. O barateamento e o uso andaram juntos. O estudo não diz qual puxou qual.

Mais uso não é ruim. Ele pode ser exatamente o que o banco quer. O problema aparece quando a economia foi prometida ao orçamento e o uso a consumiu. A promessa precisa dizer com que volume foi feita, e o que acontece com a conta se o volume crescer 10%, 20% ou 50%.

## A lei já decidiu parte do preço
No Brasil, o quarto portão tem uma grade. O banco não escolhe livremente o que cobra de pessoas físicas. As regras abaixo foram lidas em 28 de dezembro de 2026.

- Certos serviços são **essenciais** e não podem ter tarifa: cartão de débito, até quatro saques por mês, até duas transferências mensais entre contas do próprio banco, consultas pela internet, entre outros. Contas só eletrônicas têm os serviços eletrônicos sem tarifa [@cmn3919, art. 2º].
- Enviar Pix para transferir ou comprar não pode ser cobrado de pessoa física nem de empresário individual. Receber transferência, também não [@bcb19, art. 3º].
- De empresas, pode haver cobrança por enviar e receber [@bcb19, art. 4º].
- A pessoa que escolhe o atendimento presencial, havendo meio eletrônico disponível, pode ser cobrada em certos casos [@bcb19, art. 3º, § 1º].

A consequência para a folha de Teo é direta. Para a pessoa física que usa Pix, "baixar o preço" não existe: o preço já é zero. A economia fica com o banco, ou chega ao cliente por outro caminho, como juros, limite e qualidade do serviço. Para a empresa cliente, o preço existe e a concorrência age.

A última regra da lista merece um segundo olhar. Ela permite que o custo do canal caro vá para quem o escolhe. "Escolher" supõe que a outra opção funciona para a pessoa. Quem não enxerga bem a tela, não tem sinal ou não confia no aplicativo pode constar como alguém que escolheu.

## Quem fica com os dois centavos
O quarto portão tem teoria. Quando o custo cai, quanto do ganho vai para o preço? Depende de quantos concorrem. Considere um modelo simples, em que $n$ bancos iguais vendem o mesmo serviço, com custo $c$ por unidade, e o preço cai em linha reta conforme a quantidade total cresce: $P = a - bQ$.

::: teorema O repasse cresce com o número de concorrentes
Nesse modelo, $\dfrac{dP}{dc} = \dfrac{n}{n+1}$.
:::

::: demonstracao
O banco $i$ escolhe $q_i$ para maximizar $(a - bQ - c)\,q_i$. Derivando e igualando a zero: $a - bQ - b q_i - c = 0$. Como os bancos são iguais, $q_i = q$ e $Q = nq$. Então $a - c = b(n+1)q$, e $q = \dfrac{a-c}{b(n+1)}$.

O preço é $P = a - bnq = a - \dfrac{n(a-c)}{n+1} = \dfrac{a + nc}{n+1}$. A derivada em relação a $c$ é $\dfrac{n}{n+1}$.
:::

| Bancos concorrendo | Fração da economia que vai para o preço |
|---|---|
| 1 | 50% |
| 2 | 67% |
| 4 | 80% |
| 9 | 90% |

O modelo supõe que **todos** economizam os mesmos centavos. Se só o Banco Alameda economiza, ele repassa bem menos, e fica com a vantagem até os outros o alcançarem. Daí uma leitura estratégica: tecnologia que qualquer banco pode comprar melhora a vida do cliente e pouco a do banco. Tecnologia difícil de copiar faz o contrário, por algum tempo.

O modelo também ignora o que torna os bancos especiais: trocar de banco dá trabalho, o preço é um pacote, e informação sobre o cliente vale dinheiro. Um estudo brasileiro mostra o poder da concorrência no lado do crédito. Gustavo Joaquim, Bernardus van Doornik e José Renato Ornelas compararam cidades expostas e não expostas a fusões de grandes bancos. Onde a concorrência diminuiu, o spread subiu 5,88 pontos percentuais, 16% da média, e o crédito novo caiu cerca de 17% [@joaquim2019, p. 7]. E a economia de custos que se espera de uma fusão? Os autores acharam pouca evidência dela no caso estudado [@joaquim2019, p. 9].

## A margem também precisa descontar quem não paga
Duas carteiras têm NIM de 7%. Na primeira, perde-se 1% por ano com quem não paga. Na segunda, 5%. A margem **ajustada ao risco** é 6% em uma e 2% na outra. Um crescimento de margem feito com clientes mais arriscados aparece como sucesso até a perda chegar.

O Banco Central descreve esse movimento no país. No primeiro semestre de 2026, a margem de crédito do sistema ficou estável e pressionada, com captação ainda cara, e a margem ajustada sofreu com o aumento das provisões em quase todos os grupos de bancos [@refoutubro2026, p. 41]. No mesmo trecho, o relatório registra que a concorrência em pagamentos pressiona as receitas de tarifas. São três forças sobre o resultado, e nenhuma delas é o custo por transação.

A conta da provisão está em [aula:perdaesperada]. Para a página de Teo, a consequência é uma linha a mais: ao lado da NIM, a NIM depois das perdas. Sem ela, um ano de crédito solto faria a plataforma parecer desnecessária, e um ano de perdas faria o projeto parecer um fracasso.

## Do centavo ao índice, sem se perder
Uma ficha evita que cada apresentação reinvente a conta. Este é o modelo preenchido com o caso da aula.

| Campo | Exemplo |
|---|---|
| Mudança | Plataforma de pagamentos nova, a partir de março |
| Transação | Pagamento concluído; consulta de saldo fica fora |
| Custo médio | De 12 para 10 centavos, com o mesmo volume |
| Custo que deixa de existir | 12 milhões no ano 1; 20 no ano 3; lista de contratos anexa |
| Custo novo | 4 milhões por ano |
| O que não vira dinheiro | 10 milhões em horas; destino: equipe de fraude, vaga aprovada |
| Equivalente em NIM | 0,13 ponto no ano 1, 0,27 no ano 3 |
| Efeito possível no serviço | Risco de lentidão na primeira semana; limite combinado para voltar atrás |
| Para quem vai | Resultado no ano 1; tarifa revista se dois concorrentes baixarem |
| Quem confirma | Lúcia, finanças; Aiko, tesouraria |

A linha **equivalente em NIM** divide o ganho líquido pelos ativos: $8/6.000$ e $16/6.000$. Ela põe a conversa na escala da diretoria. A linha **o que não vira dinheiro** é a mais honesta da ficha. Horas liberadas têm valor, e o valor aparece quando se diz para onde elas vão.

# quebre
## A economia prometida era de 160 milhões por ano
O erro proposital da primeira passada estava no denominador. Este caso, real, tem um erro mais caro: contar a economia antes de contar o caminho até ela.

O TSB nasceu em 2014, separado de outro banco britânico, o Lloyds, que continuou a prestar os serviços de tecnologia. Em 2015, o espanhol Sabadell fez uma oferta para comprá-lo. O documento da oferta estimava uma economia em tecnologia de cerca de **160 milhões de libras por ano**, no terceiro ano completo, ao levar o TSB para a plataforma do próprio Sabadell [@tsbfca2022, p. 22]. É a frase de Teo, em escala real: a operação custa X, e na nossa plataforma custará menos.

A migração aconteceu em um fim de semana de abril de 2018. Parte dos clientes ficou sem acesso à conta pelo aplicativo, pelo telefone e na agência. O banco só voltou ao normal em 10 de dezembro. Até abril de 2019 foram 225.492 reclamações, perto de 4,3% da base de clientes, e 32,7 milhões de libras em ressarcimentos diretos [@tsbfca2022, p. 2-3].

```svg alt="Três linhas de barras: economia prometida de 160 por ano; gasto de 417 para preparar e 330 para consertar; o mesmo total dividido entre Lloyds 318, fornecedor 153 e TSB 276" legenda="Todas as barras usam a mesma escala, em milhões de libras. As duas de baixo têm o mesmo comprimento: a primeira diz para onde o dinheiro foi, e a segunda, de que bolso saiu."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">economia prometida, por ano</text><rect x="20" y="40" width="72" height="30" rx="4" fill="#34d399"/><text x="100.0" y="61" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">160</text><text x="20" y="104" font-size="15" text-anchor="start" fill="#e6edf3">no que o dinheiro foi gasto, em 2018</text><rect x="20" y="114" width="188" height="30" fill="#6aaeff"/><rect x="208" y="114" width="149" height="30" fill="#fb8b8b"/><text x="113.60000000000001" y="135" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">preparar 417</text><text x="281.90000000000003" y="135" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">consertar 330</text><text x="20" y="178" font-size="15" text-anchor="start" fill="#e6edf3">quem pagou</text><rect x="20" y="188" width="143" height="30" fill="#c084fc"/><rect x="163" y="188" width="69" height="30" fill="#94a3b8"/><rect x="232" y="188" width="124" height="30" fill="#facc15"/><text x="91.55" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">Lloyds 318</text><text x="197.66" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">153</text><text x="294.23" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">TSB 276</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">153: a recuperar do fornecedor</text></svg>
```

O próprio banco publicou a conta de 2018 [@tsb2019]:

| Item de 2018 | Milhões de libras |
|---|---|
| Preparar a migração | 417,3 |
| Ressarcir e corrigir a situação dos clientes | 125,2 |
| Recursos e consultorias para consertar sistemas | 122,4 |
| Fraude e perdas operacionais | 49,1 |
| Receita perdida, sobretudo tarifas dispensadas | 33,5 |
| Recuperação esperada do fornecedor, empresa do grupo Sabadell | −153,0 |
| Recebido do Lloyds, ligado à migração | −318,3 |

Os quatro itens depois da migração somam 330,2 milhões. Com a preparação, a mudança consumiu 747,5 milhões em um ano. Quem pagou é outra pergunta, e as duas últimas linhas a respondem. O resultado muda conforme o bolso que se olha.

| De quem é a conta | Milhões | Anos da economia prometida |
|---|---|---|
| Tudo o que a mudança consumiu | 747,5 | 4,7 |
| O grupo Sabadell, contando o fornecedor | 429,2 | 2,7 |
| Só o TSB | 276,2 | 1,7 |

As divisões são desta aula. Elas não contam juros nem o tempo perdido, e supõem que os 160 milhões viriam por inteiro, o que ninguém pode verificar. A recuperação de 153 milhões era provisória. Repare no que a tabela ensina: a frase "a migração custou 276 milhões" é correta e esconde quase dois terços do gasto. Ao ouvir o custo de um projeto, pergunte quem mais pagou. O pagamento do Lloyds, que não se repete, também distorce o índice de eficiência daquele ano, como mostra [aula:eficiencia].

O resultado de 2018 foi um prejuízo de 105,4 milhões antes de impostos, contra lucro de 162,7 no ano anterior. A margem líquida de juros caiu de 3,02% para 2,87% no mesmo ano, e cerca de 80 mil clientes trocaram de banco, contra 50 mil no ano anterior. No mesmo período, 140 mil abriram conta ou vieram de outros bancos [@tsb2019]. Seria tentador ligar a queda da margem à migração. O comunicado que lemos não permite. Ele diz que parte da queda dos depósitos, de 30,5 para 29,1 bilhões, foi **planejada**, com preços menos atraentes para a poupança no começo do ano, e que o saldo em conta corrente aumentou. Também estima que um quarto das reclamações teria acontecido de qualquer modo. São afirmações do banco sobre si mesmo, e ainda assim obrigam a separar o que veio da falha do que já vinha.

::: limite O que este caso permite dizer
O regulador escreve para justificar uma multa. O banco escreve para acionistas, e tinha interesse em mostrar que o pior passara. Ambos concordam nos fatos principais. O caso não prova que trocar de plataforma é ruim: o TSB podia usar os sistemas do antigo dono só até julho de 2024 [@tsbfca2022, p. 2], e pagava por isso. Ele mostra que os quatro portões existem, e que o terceiro, o do serviço, pode custar mais que toda a economia.
:::

A lição para a folha de Teo cabe em uma coluna nova: **o que perdemos se der errado, e como voltamos atrás**. Sem ela, a comparação é entre um custo conhecido e um sonho. Medidas de recuperação são o assunto de [aula:riscooper].

## O paradoxo: os bancos gastam muito em tecnologia, e o lucro não acompanha
Se tecnologia baixa custo, bancos que investem mais deveriam lucrar mais. Beccalli procurou essa relação em 4.414 observações de bancos europeus dos anos 1990 e quase não a encontrou. Ao separar os tipos de gasto, viu sinais opostos: serviços de tecnologia contratados fora se associavam a lucro maior, e compra de equipamento e programas, a lucro menor [@beccalli2006, p. 9, 20].

Há pelo menos quatro explicações, e elas pedem reações diferentes.

- **A economia foi para o cliente.** Todos investiram, todos baixaram preços. O investimento era necessário para continuar no jogo. A autora considera essa possibilidade.
- **O ganho demora.** Um sistema leva anos para mudar a forma de trabalhar. Beccalli testou uma defasagem curta, e o resultado foi parecido [@beccalli2006, p. 19]. Prazos longos ficaram fora do teste.
- **A medida não alcança.** Atendimento melhor, menos fila e menos erro não aparecem no lucro do ano.
- **O dinheiro foi mal gasto.** A menos citada nas apresentações.

Bancos em dificuldade poderiam ter comprado sistemas para sair dela, o que inverteria a seta. A autora procurou esse sinal com um teste de precedência no tempo e, exceto na Espanha, não o encontrou [@beccalli2006, p. 18]. O teste ajuda e não equivale a um experimento. E os anos 1990 estão longe. O dado recente confirma o tamanho do gasto: nos Estados Unidos, a despesa dos bancos com tecnologia era seis vezes maior em 2021 do que em 2001, em valores da época. Os grandes aceleraram muito mais que os pequenos depois da crise de 2008 [@modi2026, p. 3]. O estudo aponta como motores a concorrência das empresas digitais e uma nova forma de escala. Ele não conclui que o gasto se pagou.

O mesmo trabalho mostra um efeito que nenhum painel de custo registra. Bancos que gastam mais com tecnologia recebiam mais pedidos de financiamento de casa de pessoas com renda menor, e aprovavam mais esses pedidos. Para pessoas de grupos raciais minoritários, a melhora **não** apareceu [@modi2026, p. 5]. A tecnologia abriu uma porta e deixou outra como estava. Quem mede o projeto só por centavos não vê nenhuma das duas.

## Banco grande gasta menos por real, e isso não resolve o seu caso
A frase "com mais volume, o custo dilui" tem apoio. Anna Kovner, James Vickery e Lily Zhou examinaram as despesas de bancos americanos. Um tamanho 10% maior vinha com despesas de 0,3% a 0,6% menores em relação à receita ou aos ativos, sem sinal de que o efeito acabasse nos gigantes. Tecnologia e administração central eram onde a diferença mais aparecia [@kovner2014, p. 2]. Joseph Hughes e Loretta Mester chegam a economias de escala grandes por outro método, que leva em conta quanto risco cada banco escolhe correr [@hughes2011, p. 2].

Compare a força do efeito com a promessa usual. Crescer 10% para gastar 0,5% menos por real é real e modesto. As autoras e o autor do primeiro estudo avisam que a relação é estatística: a qualidade da gestão pode causar as duas coisas, crescer e gastar pouco [@kovner2014, p. 2].

Trabalhos mais antigos, com dados dos anos 1980, não achavam ganho de escala além de bancos pequenos [@hughes2011, p. 1]. A resposta mudou com a tecnologia e com o método. É um bom motivo para desconfiar de qualquer frase definitiva sobre escala, inclusive da que estiver no seu plano.

## Os bancos digitais testam a tese em público
Se operar barato fosse o segredo do resultado, o banco sem agência deveria vencer por folga. O relatório de outubro de 2026 permite uma olhada, com dados do conjunto dos bancos digitais brasileiros.

O indicador de eficiência deles se estabilizou, depois de vários períodos de ganho com o crescimento: custos fixos repartidos por mais receita [@refoutubro2026, p. 42]. É a conta do custo médio em ação, e ela tem fim. Quando a base para de crescer depressa, o ganho automático acaba.

No mesmo semestre, esse grupo se destacou pelo **aumento das provisões**, porque emprestou mais em modalidades arriscadas e sensíveis à economia [@refoutubro2026, p. 41]. O custo de atender é baixo, e o custo de emprestar a quem não paga aparece em outra linha.

O relatório descreve o grupo, e não cada banco. Há modelos muito diferentes ali dentro, e seis meses são pouco. A leitura que se sustenta é modesta: custo por transação baixo compra tempo e alcance. O que o banco faz com esse alcance, a quem empresta e a que preço, decide o resultado.

## Pagamentos eletrônicos são mais baratos, e a conta de quem?
David Humphrey, Magnus Willesson, Göran Bergendahl e Ted Lindblom estimaram o que doze países europeus ganharam ao trocar papel por pagamento eletrônico, entre 1987 e 1999. A fração eletrônica foi de 43% para 79% das transações. O custo de operação dos bancos teria sido 32 bilhões de dólares maior sem isso, o equivalente a 0,38% do produto desses países [@humphrey2003, p. 1]. No mesmo período, o número de transações quase dobrou, de 24,6 para 46,5 bilhões por ano [@humphrey2003, p. 4].

Os dois números juntos trazem de volta o quarto portão. A sociedade economizou. O estudo mede custo, e não diz quem ficou com a diferença.

O Brasil viveu uma versão mais radical com o Pix, que é gratuito para pessoas físicas na maior parte dos usos. Natália Barbosa, em dissertação no IDP, mediu a eficiência dos bancos antes e depois. Houve melhora, sobretudo nos menores, e **não** foi possível ligá-la ao Pix. Já os ganhos que os bancos tinham com serviços parecem ter sido divididos com os consumidores depois dele [@barbosa2023, p. 7, 38]. A autora aponta os limites: pouco tempo de uso e empresas digitais fora da amostra [@barbosa2023, p. 36].

Matheus Sampaio e José Renato Ornelas, em trabalho publicado pelo Banco Central, trazem outra peça. Usando enchentes como fonte de variação quase sorteada, concluíram que o Pix **aumentou** o uso de outros meios de pagamento, em vez de substituí-los. Em um município, 1% a mais de usuários ativos veio com 0,8% a mais de pessoas abrindo a primeira conta e 0,45% a mais de pessoas começando uma relação de crédito [@sampaio2024, p. 8]. Os números valem para quem adotou o Pix por causa de uma enchente, quando a família e os amigos mandam ajuda, e outras adoções podem render menos. O Banco Central opera o Pix e um dos autores trabalha nele; convém lembrar disso ao ler. O mecanismo é plausível e conversa com a vista de longe da parte anterior: a transação deixou de render tarifa e trouxe gente para dentro.

::: debate O banco perdeu ou ganhou com o pagamento gratuito?
**Perdeu:** a tarifa de transferência era receita quase pura. O relatório de outubro de 2026 ainda cita a pressão da concorrência em pagamentos sobre as tarifas [@refoutubro2026, p. 41].

**Ganhou:** cada pagamento em papel ou dinheiro que virou eletrônico custa menos, e conta mais usada pode guardar mais saldo. O dinheiro também ficou mais livre para sair, e [aula:roebanco] discute quem perdeu depósitos com isso.

**Onde cada um tem razão:** depende do que o banco vendia. Quem vivia de tarifa perdeu mais; quem vive de crédito e depósito pode ter ganho. Nenhum dos estudos que lemos soma as duas colunas. É uma lacuna desta busca, e talvez da literatura. Os indicadores do sistema estão em [aula:metricapix].
:::

## Duas áreas, uma economia, contada duas vezes
A plataforma promete 30 milhões por atender mais barato. No mesmo ano, a área de canais promete 25 milhões por levar gente da agência ao aplicativo. O comitê soma: 55.

Parte dos 25 supõe que a transação no aplicativo custa pouco, e esse custo baixo **é** o projeto da plataforma. Parte dos 30 supõe o volume que o projeto de canais vai trazer. As duas contas usam o mesmo antes, a operação de hoje, e cada uma se credita a diferença inteira.

A saída é calcular em ordem. Primeiro, o resultado com nenhum projeto. Depois, com um. Depois, com os dois. O ganho do segundo é a diferença entre as duas últimas contas. Se a ordem for trocada, os ganhos individuais mudam e o total não. É a mesma parcela "os dois juntos" da decomposição, agora entre projetos.

::: exemplo A soma que não soma
Números fictícios. A plataforma sozinha economiza 30. Os canais sozinhos, 25. Os dois juntos levam o custo de 180 para 138: economizam 42. Os 13 que faltam não sumiram; nunca existiram. Se o orçamento do ano que vem for cortado em 55, alguém vai descobrir os 13 em outubro.
:::

Uma lista única de contratos e gastos a encerrar resolve quase tudo: cada linha só pode ser riscada uma vez. É outro motivo para a segunda pergunta da folha pedir o contrato, e não a porcentagem.

## O país discorda de si mesmo sobre concorrência
O modelo do repasse deu um papel central ao número de concorrentes. Quantos são os bancos no Brasil, para esse fim?

O relatório do Banco Central classifica o sistema, em 2025, na faixa de mercado **desconcentrado**, com queda da concentração nos últimos anos. No mesmo quadro, as quatro maiores instituições tinham 57% do crédito [@refmaio2026, p. 66]. O trabalho de Joaquim e colegas olha para outro lugar: a **cidade**. A média era de menos de quatro grupos bancários por município, e só pouco mais de dois privados [@joaquim2019, p. 16].

Não há contradição. Um mercado pode ter muitos bancos no país e dois na rua onde a pessoa mora. O banco digital encurta essa distância para quem tem conta, sinal e histórico. A pergunta certa para o quarto portão, então, não é "há concorrência?". É "este cliente, neste serviço, tem para onde ir?". A resposta varia dentro da mesma base, e com ela varia quem fica com a economia.

## O corte que desfaz a margem
Volte ao achado de Drechsler e colegas: o gasto com serviço sustenta o depósito barato. O corte de custos tem um caminho para atingir a margem sem aparecer em nenhum painel de tecnologia.

::: exemplo Um corte de 30 milhões que custou 36
Números fictícios. O banco fecha canais e economiza 30 milhões por ano. Depósitos de 1.200 milhões, que custavam 4%, vão embora aos poucos. O banco os repõe no mercado, a 7%. A diferença é $1.200 \times 3\% = 36$ milhões por ano.

O relatório de custos mostra 30 a favor. O relatório da tesouraria mostra 36 contra, dois trimestres depois, com a explicação "condições de mercado". Ninguém junta os dois, porque o cliente que saiu não é linha de nenhum deles.
:::

O teste é acompanhar, por doze meses, o saldo e a saída dos clientes **atingidos** pela mudança, ao lado de um grupo parecido que não foi. Se a tesouraria e a tecnologia não conseguem montar esses dois grupos com os mesmos códigos de cliente, a primeira entrega do projeto deveria ser essa.

## Quem paga quando a conta fecha
**Quem não migra.** O pagamento no balcão é o mais caro, então é o primeiro a ser desligado. Quem depende dele costuma ter mais idade, menos conexão, alguma deficiência ou pouca confiança em tela. O custo não sumiu: passou para o tempo e o transporte dessas pessoas, e para os parentes que as ajudam. A planilha do banco registra economia.

**Quem mora longe.** Hoai-Luu Nguyen estudou o fechamento de agências nos Estados Unidos. O crédito novo a pequenas empresas do entorno caiu cerca de 453 mil dólares por ano, sobre uma base de 4,7 milhões, e seguiu baixo por até seis anos. O efeito desaparecia a menos de dez quilômetros [@nguyen2019]. A agência guardava um conhecimento local que não migrou para o sistema. Lemos o resumo. No Brasil, Lucas Mariani, José Renato Ornelas e Bernardo Ricca estudaram agências fechadas à força, por assaltos com explosivos. O saldo de crédito e de depósitos dessas agências **não** mudou, ao menos no curto prazo [@mariani2023, p. 7]. Os dois resultados podem ser verdadeiros: a agência brasileira ia reabrir em poucos meses, e a americana fechou de vez. O que falta medir aqui é o fechamento definitivo.

**Quem opera.** Se a despesa de pessoal não cai quando a agência fecha, como Rondini encontrou [@rondini2024], isso não quer dizer que as mesmas pessoas ficaram. O total pode esconder uma troca: saem atendentes, entram especialistas. A conta do banco parece parada, e a vida de quem saiu, não. O estudo não acompanha pessoas, e por isso esta leitura é uma hipótese da aula. "Horas liberadas" é uma expressão que esconde gente. Dizer cedo o que vai acontecer com cada equipe, e oferecer formação a tempo, é o mínimo.

**Quem fica sem escolha.** Nas cidades que perderam um banco em fusões, o spread subiu [@joaquim2019, p. 7]. Se a eficiência do vencedor não chega ao preço, ela é uma transferência, e não um progresso.

Três perguntas para a folha de aprovação, que são proposta desta aula: que clientes perdem um caminho que usavam, quantos são e o que terão no lugar; o que acontece com cada equipe; e em que situação a economia vira preço menor.

## O painel que ninguém quer desligar
Resta o erro mais comum, o da primeira passada: mudar o que se conta. Há uma razão para ele voltar sempre. O custo unitário tem duas entradas, e aumentar o denominador é muito mais rápido que reduzir o numerador. Quem é avaliado pelo unitário descobre isso cedo, sem má intenção. É o mecanismo de [aula:goodhart].

A defesa são três números publicados juntos, sempre: o custo **total**, o volume pela definição **antiga** e o custo unitário. Se a definição mudar, publique as duas séries por um ano. Se o total sobe e o unitário cai, o título do relatório deve dizer as duas coisas, nessa ordem.

# agora
## Exercícios, da conta de margem à defesa diante da diretoria

::: exercicio 1. Spread ou NIM?
Um banco tem ativos de 8.000 que rendem 12% e dívidas de 6.000 que custam 9%. Calcule spread, margem financeira e NIM. Depois confira a NIM pela decomposição da aula. Quanto da NIM vem de dinheiro que não paga juros?
:::

::: solucao
Spread: $12\% - 9\% = 3$ pontos. Margem financeira: $960 - 540 = 420$. NIM: $420/8.000 = 5{,}25\%$.

Pela decomposição: $3\% + 9\% \times (1 - 0{,}75) = 3\% + 2{,}25\% = 5{,}25\%$. A segunda parcela é 43% da NIM. Se os juros caírem muito, ela encolhe, mesmo que o spread fique igual. É por isso que bancos com muito depósito gratuito sofrem quando os juros vão a quase zero.
:::

::: exercicio 2. O amplificador
O resultado de um banco é 40, e a operação custa 200. Um projeto reduz o custo da operação em 10%. Quanto sobe o resultado, em porcentagem? E se a operação subir 10% por um reajuste de contrato? O que você diz à diretoria?
:::

::: solucao
$C/\pi = 200/40 = 5$. O resultado sobe $5 \times 10\% = 50\%$, de 40 para 60. Com o reajuste, cai 50%, para 20.

À diretoria: "Cada ponto de custo da operação vale 5 pontos de resultado, para os dois lados. O projeto vale 20 milhões. O reajuste do contrato que vence em junho vale os mesmos 20, contra nós. Os dois precisam ser tratados juntos". Apresentar só os 50% de alta seria verdade pela metade.
:::

::: exercicio 3. Migrar ou não migrar
Uma plataforma tem custo fixo de 90 milhões e variável de 2 centavos, com 1 bilhão de transações. Um fornecedor cobra 8 centavos por transação. O custo médio atual é 11 centavos. Uma área quer levar 200 milhões de transações para o fornecedor. O que acontece com o banco? Em que condição a migração faz sentido?
:::

::: solucao
Para a área, a conta é boa: 8 contra 11. Para o banco, a área deixa de gerar $200 \times 0{,}02 = 4$ milhões de custo variável e passa a gerar $200 \times 0{,}08 = 16$. O banco gasta **12 milhões a mais**. O custo médio de quem ficou vai a $90/800 + 0{,}02 = 13{,}25$ centavos.

Faz sentido se a saída permitir reduzir o custo fixo em mais de 12 milhões, por exemplo desligando um centro de dados. Faz sentido também se **todas** as transações migrarem e os 90 milhões puderem ser encerrados: $1.000 \times 0{,}08 = 80$ contra $110$. Migração parcial e migração total têm respostas opostas, e a decisão deve ser tomada para o conjunto.
:::

::: exercicio 4. Quem fica com a economia
Cinco bancos iguais reduzem o custo de um serviço em 3 centavos. Pelo modelo da aula, quanto cai o preço? O que muda se só um deles conseguir a redução? Prove o segundo caso para dois bancos.
:::

::: solucao
Com $n = 5$, o repasse é $5/6$: o preço cai 2,5 centavos.

Para dois bancos com custos $c_1$ e $c_2$, as condições são $a - 2bq_1 - bq_2 = c_1$ e $a - bq_1 - 2bq_2 = c_2$. Somando: $2a - 3bQ = c_1 + c_2$, logo $Q = \dfrac{2a - c_1 - c_2}{3b}$ e $P = a - bQ = \dfrac{a + c_1 + c_2}{3}$.

Se só $c_1$ cai, $dP/dc_1 = 1/3$. O preço cai 1 centavo para cada 3 de economia, contra 2 em cada 3 quando os dois economizam. O primeiro banco fica com margem maior por unidade e vende mais, até o outro alcançá-lo.
:::

::: exercicio 5. O pico
Uma operação custa 60 milhões por ano em capacidade, dimensionada para um pico 12 vezes maior que a média. Uma mudança espalha os lotes da noite e reduz o pico para 9 vezes a média. Pelo modelo, quanto se economiza? Cite duas razões para a economia real ser menor.
:::

::: solucao
O custo de capacidade é proporcional a $\kappa$. Com $9/12 = 0{,}75$, cai para 45 milhões: economia de até 15.

Razões: o contrato de capacidade pode ter prazo, e nada é devolvido antes dele (segundo portão). O pico medido pode não ser o que dimensiona o sistema, porque a reserva para falhas ou outro serviço que divide a máquina pode mandar mais. Uma terceira: capacidade se compra em degraus, e 25% a menos de pico pode não atravessar um degrau inteiro.
:::

::: exercicio 6. Custo, volume e a parcela do meio
A operação custou 200 milhões com 2 bilhões de transações. No ano seguinte, custou 231 com 2,2 bilhões. Separe o efeito custo, o efeito volume e a parcela conjunta. Um gerente diz que "tudo se explica pelo crescimento". Ele tem razão?
:::

::: solucao
Os custos unitários são 10 e 10,5 centavos. Efeito custo: $0{,}005 \times 2.000 = 10$. Efeito volume: $0{,}10 \times 200 = 20$. Conjunta: $0{,}005 \times 200 = 1$. Soma: 31, a diferença observada.

O gerente explica 20 dos 31. Os outros 11 vêm de uma operação que ficou mais cara por unidade, quando o esperado era o contrário: com custo fixo no meio, mais volume deveria **baixar** a média. A pergunta seguinte é que gasto fixo entrou neste ano. Se foi a plataforma nova rodando em paralelo com a velha, a alta tem data para acabar. Se foi contrato reajustado, não tem.
:::

## Um caso de qualificação: aprovar, dividir ou recusar
::: exercicio 7. A plataforma do Banco Ipanema do Sul
Banco fictício. Ativos que rendem juros: 20.000 milhões. NIM: 5%. Resultado antes de impostos: 180. A operação de pagamentos custa 400, e o contrato atual vence em 30 meses. Você recebe:

1. **Tecnologia:** plataforma nova por 210 milhões, pronta em 18 meses. Reduz o custo da operação em 90 milhões por ano.
2. **Finanças:** dos 90, 50 dependem do fim do contrato atual, 25 são de uma equipe de 140 pessoas e 15 são variáveis.
3. **Tesouraria:** 45% dos depósitos vêm de clientes que usam pagamentos toda semana. Se 3% desses clientes saírem, repor o dinheiro custa 27 milhões por ano.
4. **Mercado:** dois concorrentes anunciaram plataformas parecidas para o ano que vem.
5. **Risco:** a mudança está planejada para um único fim de semana.

Escreva a recomendação em uma página. Há mais de uma resposta defensável.
:::

::: solucao Uma resposta defensável, comentada
**As contas que a página precisa mostrar.** Tudo em milhões, sem descontar para o presente.

| Período | O que sai da conta por ano |
|---|---|
| Meses 0 a 18 | nada; gasta 210 |
| Meses 18 a 30 | 15 variáveis, e as duas plataformas em paralelo |
| Depois do mês 30 | 65, ou 90 se os 25 da equipe virarem trabalho que o banco compraria |

Depois do mês 30, com 65 por ano, o investimento se paga em $210/65 = 3{,}2$ anos, ou perto de cinco anos e meio desde o início, já descontados os 15 do ano intermediário. Com 90, a promessa original, seriam 2,3 anos após a entrega.

**Em pontos de margem.** 65 sobre 20.000 são 0,33 ponto de NIM. Uma saída de 3% dos clientes que mais pagam custa 0,14. O risco do fim de semana único vale quase metade do ganho, todo ano, enquanto o dinheiro não voltar.

**A recomendação.** Aprovar, com três condições. A migração será feita em ondas, começando por um grupo pequeno, com caminho de volta testado. O calendário acompanhará o vencimento do contrato: não há por que ficar pronto muito antes do mês 30, a não ser para rodar em paralelo. O destino das 140 pessoas será decidido e comunicado antes da aprovação final.

**O que a resposta admite não saber.** Se 3% é um cenário ruim ou normal. Se os 50 do contrato podem ser renegociados antes. Quanto da economia irá para o preço quando os concorrentes chegarem: com três bancos parecidos, o modelo diria 75%. Nesse caso o projeto serve mais para **não perder** do que para ganhar, e a comparação correta é com ficar parado enquanto o preço cai.

**Outra resposta defensável.** Recusar agora e usar os próximos meses para renegociar o contrato, com o projeto como argumento. Se o fornecedor atual baixar 40 milhões, o banco obtém boa parte do ganho sem o risco. Quem escolhe isso precisa dizer até quando espera.

**Respostas que não passam.** Usar 90 por ano desde o mês 18. Chamar os 25 da equipe de economia sem dizer o que acontece com as pessoas. Ignorar o papel da tesouraria porque "não é custo de TI". Tratar a mudança em um fim de semana como detalhe de execução.

**Critérios de correção (10 pontos).** Separar o que sai da conta e quando (2). Traduzir ganho e risco para a mesma unidade (2). Tratar a concorrência na linha de base (2). Condição concreta sobre a migração (2). Decisão sobre as pessoas (1). Dizer o que mudaria a recomendação (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Das economias prometidas em projetos de tecnologia aprovados há três anos, quanto saiu mesmo da conta?

**Método.** Liste todos os projetos aprovados em um ano, e não só os lembrados. Para cada um, compare a promessa com as linhas do orçamento e com os contratos encerrados. Classifique a diferença pelos quatro portões. Duas pessoas classificam em separado, sem ver a resposta uma da outra.

**Dado.** Documentos de aprovação, orçamento por linha, datas de fim de contrato. Nada disso exige dado de cliente.

**Previsão que pode dar errado.** A maior perda está no segundo portão, o do dinheiro que não sai. Se a maior perda estiver no terceiro, o do serviço, o banco deveria gastar mais com a transição e menos com a negociação.

**Ameaças à validade.** O orçamento muda por outros motivos, e o volume também: registre os dois. Projetos cancelados somem dos arquivos, então busque a lista na ata do comitê. Quem prometeu pode ajudar a classificar com boa vontade demais. E a amostra é de uma empresa: ela serve para corrigir a próxima promessa daquela empresa.

# lembrar
## O que está em disputa hoje
**O banco está protegido dos juros?** Drechsler, Savov e Schnabl dizem que o depósito barato e o gasto fixo do serviço protegem a margem americana [@drechsler2021, p. 1092]. Borio e colegas acham que os juros mexem na rentabilidade, sobretudo quando são muito baixos [@borio2015, p. 1]. As amostras diferem: bancos dos Estados Unidos desde 1955 de um lado, 109 bancos internacionais em 17 anos do outro. As medidas também: margem de um lado, retorno sobre ativos do outro, que inclui perdas e outras receitas. Boa parte da discordância pode estar aí, e esta leitura é da aula.

**Tecnologia dá vantagem ou só mantém no jogo?** Com os dados dos anos 1990, o lucro não acompanhou o gasto [@beccalli2006, p. 20]. Com dados recentes, os bancos grandes investem cada vez mais que os pequenos [@modi2026, p. 3]. As duas coisas cabem em uma hipótese desconfortável: o gasto virou entrada do jogo, e a entrada ficou cara demais para muitos.

**De quem é a economia?** O regulador que cria um pagamento gratuito responde "do público". O acionista responde "de quem investiu". A concorrência decide na prática, e ela varia de uma cidade para a outra.

## Quatro perguntas abertas e como investigar cada uma
::: aberto O depósito brasileiro é fiel como o americano?
O resultado dos Estados Unidos depende de depositantes que aceitam receber pouco. Aqui, aplicações que acompanham a taxa básica estão a um toque de distância, e a margem de crédito encolheu no último ciclo de alta [@refmaio2026, p. 34]. O número é do sistema inteiro, e não diz que bancos conseguem escapar.

**Como investigar:** estimar, banco a banco, quanto da mudança na taxa básica chega ao custo de captação, como fizeram os autores. **Dado:** balancetes públicos do Banco Central. **Ameaça:** o tipo de depósito muda com o tempo, e a mudança de regra contábil de 2025 quebra a série.
:::

::: aberto Uma falha grave de serviço encarece a captação?
O caso do TSB tem margem menor e mais clientes saindo no mesmo ano, junto com uma redução planejada de depósitos. Isso não prova a ligação.

**Como investigar:** reunir falhas públicas de vários bancos e comparar saldo e custo dos depósitos antes e depois, com bancos parecidos que não falharam. **Ameaça:** bancos que falham podem já estar piores. As falhas divulgadas são as grandes.
:::

::: aberto Quanto o fim da tarifa rendeu em saldo e crédito?
Uma parte da literatura mede tarifa e eficiência [@barbosa2023]; outra mede contas novas e uso [@sampaio2024, p. 8]. Não encontramos quem some as duas no mesmo banco.

**Como investigar:** dentro de um banco, comparar clientes parecidos que adotaram o pagamento instantâneo cedo e tarde. **Ameaça:** quem adota cedo é diferente. A saída é procurar um motivo de adoção que não dependa do cliente, como a data em que o aplicativo da região foi atualizado.
:::

::: aberto O fechamento definitivo de agências no Brasil reduziu o crédito local?
Nos Estados Unidos, sim, e a poucos quilômetros [@nguyen2019]. Aqui, o fechamento temporário não mexeu no saldo de crédito [@mariani2023, p. 7]. O Brasil tem correspondentes, cooperativas e bancos digitais, que podem ter ocupado o espaço, ou não.

**Como investigar:** usar fechamentos causados por fusão nacional, que não dependem da economia da cidade. **Dado:** estatística bancária por município, pública. **Ameaça:** empréstimo digital é registrado na sede do banco e parece sumir da cidade.
:::

## Leve isto para a segunda-feira
Oito perguntas para a próxima apresentação de economia, sua ou de outra pessoa:

1. O que conta como transação, e a definição é a mesma do ano passado?
2. Que contrato ou gasto deixa de existir, em que data, e quem o encerra?
3. Que custo novo aparece, e está na mesma folha?
4. As horas liberadas vão para onde? As pessoas já sabem?
5. O ganho equivale a quantos centésimos de ponto de NIM?
6. Se o serviço piorar, quem sai, e quanto dinheiro sai junto?
7. Os concorrentes terão a mesma economia? Então quanto fica conosco?
8. Quem confirmou os números fora da área que os apresentou?

**Quando não usar esta aula.** Se a mudança é obrigatória, por norma ou por segurança, a pergunta é qual a forma mais barata de cumprir, e não quanto ela rende. Se o banco é muito pequeno, a conta de margem pode vir pronta de um relatório, e o esforço vale mais no contrato. Se o ganho for menor que o erro da conta, diga isso e decida por outro critério.

**O que mudaria a conclusão.** Se os seus dados mostrarem que quase todo o custo varia com o uso, a média vira uma boa guia e o segundo portão se abre sozinho. Se mostrarem que os clientes não saem quando o serviço falha, o terceiro portão pesa menos. São duas medidas que um banco consegue fazer em um trimestre, e poucas apresentações as trazem.

Os números do Banco Alameda e dos exercícios são fictícios. Esta aula não é recomendação de investimento nem orientação contábil. A classificação de cada receita e despesa segue a norma do setor, e quem responde por ela é a contabilidade do banco.
