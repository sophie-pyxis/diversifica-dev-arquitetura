# ideia
## Um número do manual vira requisito quando ganha dono, reserva e lugar no desenho
A primeira passada ensinou a copiar a regra inteira: limite, percentil, janela, o que conta e a versão. Isso é a metade de fora. Falta a de dentro. A regra diz o que será medido na porta do banco. Ela não diz quem, lá dentro, precisa entregar o quê.

::: definicao Requisito traduzido, nesta aula
Uma regra está traduzida em requisito quando tem oito partes escritas. Quatro vêm de fora: **o texto e a versão**, **a medida completa**, **quem mede** e **o que acontece se falhar**. Quatro são de dentro: **a meta da casa**, com a reserva e o motivo dela; **a peça do desenho** que a sustenta; **o dono**; e **o sinal** que avisa antes.
:::

A definição é da aula. A parte de fora, com as escolhas escondidas em cada indicador, é o assunto de [aula:metricapix]. Aqui o trabalho começa onde aquela aula termina.

Há um motivo para insistir nas quatro partes de dentro. Oleksandr Kosenkov e colegas reuniram 280 estudos, de 2017 a 2023, sobre como equipes de software lidam com exigências de regulação. Em cerca de 13,6% deles, os métodos foram desenvolvidos com a participação das duas profissões, a de quem escreve software e a de quem conhece a lei [@kosenkov2024, p. 1]. O resto foi feito por um lado só. É um mapa de pesquisas, e não de empresas. Mesmo assim, descreve bem a reunião da primeira passada: o número chega à tecnologia sem a regra, e a dúvida volta ao jurídico sem o desenho.

## O manual tem seis famílias de exigência, e quase todo mundo só conhece uma
Pergunte a uma equipe o que o Open Finance exige de uma API. A resposta costuma ser "um segundo e meio". O Manual de APIs, versão 7.0, e as normas em volta dele pedem bem mais. Os valores são os de alta frequência, a categoria do saldo.

| Família | O que se exige | Onde está |
|---|---|---|
| Rapidez | percentil 95 do dia até 1.500 ms | [@in615, seção 5.3.2] |
| Presença | 95% no dia e 99,5% na média de 90 dias | [@in615, seção 5.4.2] |
| Capacidade | um mínimo por minuto para cada instituição; 300 por segundo no total, com degraus de 150 | [@in615, seção 5.1] |
| Quantidade | um mínimo de chamadas por mês e por cliente; 420 para saldo | [@in615, seção 5.2] |
| Frescor | saldo com até 5 minutos de atraso em relação aos canais do banco | [@res32, art. 6º-A] |
| Relato | 95% dos registros enviados até as 8h do dia seguinte | [@in706, seção 2.4] |

As famílias brigam entre si. Mais frescor custa rapidez. Mais quantidade consome capacidade. Uma cópia do saldo compra rapidez e gasta frescor. A primeira passada propôs essa cópia, com a hora do dado à vista. Falta um pedaço: **mostrar a hora é obrigatório e não é suficiente**. A norma também limita o atraso. A seção "Linha a linha" faz essa conta.

O manual padroniza ainda o ponto de desistência: quinze segundos, para quem oferece e para quem consome [@in615, seção 5.5].

## Duas normas se encontram no mesmo pagamento
Uma cliente compra um ventilador em uma loja na internet e paga "com o banco", sem copiar código. Por trás há duas empresas. A **iniciadora** leva a ordem e nunca toca no dinheiro. A **detentora** é o banco em que a conta está [@rc1, art. 2º]. Essa ordem viaja pelo Open Finance e termina como um Pix.

Qual regra vale? As duas, em trechos diferentes.

- **Presença.** As APIs de iniciação seguem a regulamentação do Pix, e não a tabela do Open Finance [@in615, seção 5.4.2].
- **Rapidez, na API.** Vale o limite de alta frequência do Open Finance, porque as APIs de serviços estão nessa classe [@in615, seção 5].
- **Rapidez, no pagamento.** O Manual de Tempos do Pix manda incluir no indicador de experiência os pagamentos iniciados por outra empresa. A iniciadora faz o papel de quem paga: o cronômetro começa e termina nela [@bcbtempos, p. 11].
- **Autorização.** Valem os prazos do contrato técnico do Open Finance, que esta aula lê mais adiante.

O resultado é um banco com dois painéis que discordam sobre o mesmo pagamento, os dois certos. A equipe do Pix vê o trecho entre bancos. A do Open Finance vê a chamada. A cliente vê a soma, na tela da loja, e chama tudo de "o Pix".

## Por que obrigar um banco a abrir a porta para o rival?
Vale entender o que a norma tenta comprar com esses números, porque isso ajuda a ler os casos que ela não previu. Os objetivos escritos são quatro: inovar, concorrer, ganhar eficiência e promover cidadania financeira [@rc1, art. 3º].

A pesquisa apoia a aposta, com ressalvas. Tania Babina e colegas reuniram as políticas desse tipo no mundo e contaram 49 países com regras principais já adotadas em 2021. Depois da adoção, o número de investimentos em empresas novas de finanças subiu um terço, e o dinheiro investido dobrou. No Reino Unido, pequenas empresas autorizadas a compartilhar dados passaram a criar mais relações de crédito com quem não é banco [@babina2024, p. 2-4].

A ressalva está nos mesmos dados. Quem ganhou crédito novo foi, sobretudo, quem **já tinha** crédito, o que os autores reconhecem não combinar com a promessa de inclusão [@babina2024, p. 4]. E, no modelo deles, o uso para emprestar encarece o crédito de duas pessoas: a que custa mais ao credor e a que prefere não compartilhar [@babina2024, resumo]. O silêncio de quem não abre os dados passa a dizer alguma coisa.

Isso devolve um peso ao trabalho técnico. Uma API lenta não atrasa um painel. Ela decide se a dona de uma oficina consegue mostrar a um segundo banco que paga as contas em dia.

## Tratar igual também é requisito
Três artigos da norma principal não têm número nenhum e mudam mais o desenho do que os 1.500 ms.

**Não pode haver prioridade.** O acesso aos dados deve ser não discriminatório, com dados atualizados, "sem prioridade entre participantes" e sem janela de horário [@rc1, art. 42, parágrafo único].

**Não pode haver obstáculo.** São vedados autorizações adicionais, validações extras do consentimento e instruções de acesso complexas [@rc1, art. 28].

**O pagamento iniciado fora não pode valer menos.** A detentora não pode restringi-lo nem discriminá-lo em relação aos que o cliente faz no aplicativo dela [@rc1, art. 29].

Traduzir "não discrimine" dá trabalho, porque a violação raramente é um comando. É uma fila com pesos, uma tela a mais, um conserto que ficou para o trimestre seguinte. Quem desenha o sistema decide isso antes de qualquer diretora saber que havia o que decidir. A seção "Quebre de propósito" é sobre esse ponto.

## O que fica com as aulas vizinhas
- As cláusulas de cada indicador, o cálculo do percentil, a divisão por minutos e o índice geral do Pix, em [aula:metricapix].
- O Pix visto por quem recebe, passo a passo, em [aula:pixreal]; o isolamento dos ambientes de Pix e STR, em [aula:pixstr].
- As operações da API lidas com os verbos do BIAN, em [aula:bianapi]; a mensagem entre bancos, em [aula:iso20022].
- Converter porcentagem em tempo parado, em [aula:noventanove].
- A finalidade e o consentimento na lei de dados, em [aula:lgpd]; o pedido da pessoa, em [aula:titular].

::: limite O que foi lido e quando
As normas foram lidas em **30 de dezembro de 2026**, nos textos do Banco Central, e constavam como vigentes. A Resolução Conjunta nº 1 foi alterada em **22 de outubro de 2026**, e a aula usa a redação nova. O Banco Cais, as pessoas e os números dele são inventados. Nada aqui é aconselhamento jurídico: a leitura que obriga é a da área responsável do seu banco.
:::

# imagine
## A escola acerta nas duas condições e esconde quem mais está na sala
**Onde acerta.** A regra tem duas partes, e uma boa média não substitui nenhuma. O aluno que só cita a média responde a uma pergunta que ninguém fez.

**Onde engana, primeiro ponto.** Na escola, o aluno decide se vai à aula. O sistema do Banco Cais depende de peças que não controla: a rede até a outra instituição, o relógio de quem consumiu, o fechamento da contabilidade. É como cobrar presença de um aluno que mora na casa de três pessoas, em que qualquer uma pode trancar a porta.

**Onde engana, segundo ponto.** A falta do aluno prejudica o aluno. O dia lento do Banco Cais prejudica quem está do outro lado: a pessoa que tentava ver as contas juntas, ou pedir crédito mais barato em outro lugar. Quem descumpre e quem sofre são pessoas diferentes. Isso muda o incentivo de consertar.

**O que esconde.** O outro lado também é concorrente. Imagine que a escola pedisse a um aluno para abrir a porta todos os dias, na hora, a um rival que vem disputar a bolsa dele. Ele abriria. A dúvida é se abriria com a mesma pressa com que abre para os amigos, e quem notaria a diferença de dois segundos.

# preveja
## Seis previsões de quem leu só o número
**"A norma pede 1.500 ms. A meta do time é 1.500 ms."** Suponha um serviço que fica dentro do limite em 90% dos dias, exatamente o que a regra parece pedir. Em um mês de 30 dias, a chance de ter ao menos 27 bons é de **65%**. Em um ano inteiro, a chance de passar em todos os meses é de meio por cento. A conta está na próxima seção. A regra diz quantos dias bons precisam **acontecer**. A meta precisa dizer quão prováveis eles devem ser.

**"Uma cópia do saldo resolve a lentidão."** Resolve a lentidão. Se a cópia atrasar vinte minutos, o banco responde em 80 milissegundos com um dado que a norma não aceita. O limite para saldo e transações é de cinco minutos em relação ao que aparece nos canais do próprio banco [@res32, art. 6º-A]. A medida de rapidez ficará linda, porque o indicador de tempo não olha para a idade do dado.

**"Quando apertar, devolvemos 429 para todo mundo."** O 429 é o código de "pedidos demais". O manual só permite usá-lo a quem aplica limites por origem, respeitados os mínimos. E não permite limite por origem nas APIs de consentimento, de segurança e de serviços, como a iniciação de pagamento [@in615, seção 5.1.1]. Para o banco que chegou ao limite da própria capacidade existe outro código, o 529, e o volume dele precisa ficar abaixo de 0,5% das requisições válidas do dia [@in615, seção 5.1.2]. Um código trocado transforma "estou protegendo o sistema" em "estou descumprindo a norma".

**"O tempo que medimos no nosso servidor é o que vale."** O valor considerado é o que **o consumidor** reporta. O do provedor só entra quando falta o outro [@in615, seção 5.3.2]. Entre os dois números há uma rede. Se o banco mede 1.450 e está tranquilo, o outro lado pode estar medindo 1.560.

**"O cliente autorizou, então está resolvido."** A autorização tem estados, e eles vencem em prazos diferentes. Para dados, a pessoa tem 60 minutos para confirmar no banco dela [@consentimentos]. Para um pagamento, tem **cinco** [@pagamentos]. Uma tela de confirmação que demora três minutos para abrir passa em um caso e estraga o outro.

**"O nosso limite interno é 1.200 ms, então estamos seguros."** Seguros contra a primeira condição. Pergunte pelo pior dia. Um serviço que responde em 900 ms durante 30 dias e em 1.850 ms em um só reprova o mês. A reserva na média dos dias não compra nada contra um dia muito ruim. Para isso, o que protege é outra coisa: um caminho reserva, uma cópia, um jeito de aliviar o sistema na hora. **Folga e recuperação são dois gastos diferentes**, e muitos planos pagam só o primeiro.

## O que elas têm em comum
Todas tratam a norma como uma linha de chegada: cruzou, acabou. O texto descreve algo mais parecido com um contrato entre desconhecidos que nunca se falam. Cada cláusula existe porque alguém, do outro lado, precisa contar com ela sem telefonar.

Por isso a pergunta útil diante de um número do manual é esta: **o que a outra instituição vai construir em cima disto?** Com 1.500 ms, ela decide quanto tempo a tela espera. Com cinco minutos, decide se pode mostrar o saldo ao lado de um botão de pagar. Com 420 chamadas, decide de quanto em quanto tempo atualiza. Quem descumpre um número quebra uma decisão que outra pessoa já tomou.

# rodar
## Quão bom o Banco Cais precisa ser para dormir tranquilo?
O mês da primeira passada passou com 27 dias bons de 27. Nanda quer transformar isso em meta. A pergunta dela é de probabilidade: se cada dia tem uma chance $p$ de ser bom, qual é a chance de o mês passar?

O programa supõe que um dia não influencia o outro. Ele soma as chances de haver 27, 28, 29 ou 30 dias bons. A última coluna eleva o resultado a doze, para um ano.

```python rodar
from math import comb


def passa(p, dias=30, precisa=27):
    total = 0
    for bons in range(precisa, dias + 1):
        jeitos = comb(dias, bons)
        total += jeitos * p**bons * (1 - p) ** (dias - bons)
    return total


print("dia bom   mes conforme   doze meses")
for p in (0.90, 0.95, 0.97, 0.98, 0.99):
    mes = passa(p)
    print(f"{p:6.0%} {mes:12.1%} {mes**12:13.1%}")
```

Leia a primeira linha com calma. Um serviço com 90% de dias bons **parece** feito sob medida para a regra dos 90%. Ele falha em um mês a cada três. Com 95%, ainda passa o ano inteiro menos da metade das vezes. É preciso chegar perto de 98% de dias bons para que um ano sem descumprimento seja o esperado.

::: teorema A meta igual ao mínimo falha com frequência
Seja $p$ a chance de um dia ser bom, com dias independentes, e $F(p)$ a chance de haver ao menos 27 dias bons em 30. Então $F$ cresce com $p$, $F(0{,}90) < 0{,}65$, e $F(p) \ge 0{,}99$ exige $p \ge 0{,}9715$.
:::

::: demonstracao
Sorteie, para cada dia, um número entre 0 e 1, e chame o dia de bom se o número for menor que $p$. Aumentar $p$ sem mudar os sorteios só pode transformar dias ruins em bons, nunca o contrário. Logo a quantidade de dias bons não diminui, e a chance de haver ao menos 27 também não. Isso prova que $F$ cresce. Os valores saem da soma do programa: $F(0{,}90) = 0{,}647$, e $F$ atinge 0,99 em $p = 0{,}9715$. Como $F$ cresce, qualquer $p$ menor fica abaixo de 0,99.
:::

Essa é a origem da **reserva**. Ela deixa de ser prudência de quem é medroso e passa a ser um número: para 99% de confiança em um mês, 97,2% de dias bons; para 95% de confiança em um ano, 97,8%.

A conta cobre só a primeira condição. A segunda, a do pior dia, é mais dura: um único dia acima de 1.800 ms reprova o mês, com qualquer quantidade de dias bons.

## Os dias ruins do Banco Cais têm data marcada
Célia corrige o modelo na hora. "Os meus dias não são sorteio. Os ruins são os três do fechamento."

Ela tem razão, e a diferença trabalha nos dois sentidos. Suponha que os três dias de fechamento sejam sempre ruins, sem passar de 1.800 ms, e que os outros 27 sejam quase sempre bons.

| Chance de cada dia comum ser bom | Chance de o mês passar |
|---|---|
| 99% | 76% |
| 99,5% | 87% |
| 99,9% | 97% |

O fechamento gasta toda a tolerância antes de o mês começar. Sobram 27 dias sem direito a erro. Agora olhe o calendário. O manual manda arredondar 90% dos dias para o inteiro mais próximo. Dá 25 em 28 dias, 26 em 29, 27 em 30 e 28 em 31. **Em qualquer mês, a regra tolera três dias.** Um fechamento de três dias cabe exatamente. Um de quatro reprova todos os meses, para sempre, por mais rápido que o resto seja.

```svg alt="Dois calendários de 31 dias: com três dias de fechamento lentos, o mês passa; com quatro, reprova" legenda="Cada quadro é um dia. O visto é um dia bom, o traço é um dia acima do limite, e o X é o dia que já não cabe."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Três dias cabem em qualquer mês</text><text x="14" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">fechamento de 3 dias</text><rect x="18.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M224.39999999999998 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="251.79999999999998" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M257.79999999999995 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="285.2" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M291.2 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="386" y="52" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">28 bons: passa</text><text x="14" y="190" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">fechamento de 4 dias</text><rect x="18.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M191.0 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="218.39999999999998" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M224.39999999999998 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="251.79999999999998" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M257.79999999999995 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="285.2" y="260" width="24" height="24" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><path d="M292.2 267l10 10M302.2 267l-10 10" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" /><text x="386" y="190" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">27 bons: reprova</text><text x="200" y="308" font-size="15" fill="#a9b7c6" text-anchor="middle">em 31 dias, a regra pede 28 bons</text></svg>
```

Essa conclusão muda a conversa com a contabilidade. O pedido deixa de ser "seja mais rápido" e passa a ser "o fechamento não pode crescer para o quarto dia, e em dezembro ele cresce". Um requisito traduzido chega à outra área como uma data, e não como um percentil.

## Do limite de fora para as peças de dentro
O consumidor mede até 1.500 ms. O caminho tem peças com donos diferentes. Um primeiro orçamento do Banco Cais, com números inventados:

| Trecho | Dono | Parte do tempo |
|---|---|---|
| Rede entre as duas instituições | ninguém em casa | 200 ms |
| Entrada, certificado e autorização | plataforma | 150 ms |
| Conferência do consentimento | Open Finance | 100 ms |
| Leitura do saldo | sistema de saldo | 600 ms |
| Montagem e assinatura da resposta | Open Finance | 150 ms |
| **Reserva** | arquitetura | 300 ms |

Três cuidados evitam que a tabela minta.

**Percentis não se somam.** Se cada trecho cumpre o seu percentil 95, o total pode não cumprir. A prova está em [aula:metricapix]. O orçamento que funciona divide também o risco: com cinco trechos, cada um responde por 1% de atrasos, e não por 5%. O raciocínio completo, com a demonstração, está em [aula:pixreal].

**A rede não tem dono, e tem parte.** Ela entra no tempo do consumidor e não aparece no painel de casa. Meça a diferença entre os dois números durante um mês e reserve por instituição: a mais distante manda.

**A reserva precisa de guarda.** Se não for de ninguém, o primeiro time apertado gasta. No Banco Cais, ela pertence à arquitetura, e quem quiser um pedaço pede.

O alvo interno de 1.200 ms, da primeira passada, é a soma sem a reserva: 200 mais 150, 100, 600 e 150. Agora ele tem explicação.

## Os limites conversam entre si, e o mais apertado manda
O manual tem dois limites de volume. Um conta chamadas **por minuto e por instituição**. Outro conta chamadas **por mês e por cliente**. Lidos separados, parecem independentes. O programa cruza os dois, para uma instituição que busca o saldo dos clientes de outra. As faixas são as do manual [@in615, seção 5.1.1].

```python rodar
def minimo_por_minuto(consentimentos):
    faixas = [(1, 2500), (2, 5000), (3, 8000), (6, 10000)]
    milhoes = consentimentos / 1_000_000
    for teto, tpm in faixas:
        if milhoes <= teto:
            return tpm
    extra = -(-(milhoes - 6) // 2)
    return int(10000 + 2000 * extra)


minutos = 30 * 24 * 60
print("consent.   por minuto   por cliente/mes")
for milhoes in (0.2, 1, 3, 6, 8):
    n = int(milhoes * 1_000_000)
    tpm = minimo_por_minuto(n)
    print(f"{milhoes:5} mi {tpm:10} {tpm * minutos / n:14.0f}")
```

A última coluna é quantas vezes, em média, cada cliente pode ter o saldo consultado em um mês, se quem oferece aplicar o mínimo por minuto e as consultas forem espalhadas por igual, de dia e de noite. A regra por cliente garante ao menos 420. Com um milhão de clientes, o limite por minuto deixa 108. Com oito milhões, 65, que dá duas consultas por dia.

```svg alt="Consultas por cliente e mês permitidas pelo mínimo por minuto: 540 com 0,2 milhão de clientes, 108 com 1, 115 com 3, 72 com 6 e 65 com 8; a linha marca 420" legenda="Cada barra é uma quantidade de clientes. À direita da linha amarela, manda a regra por cliente; à esquerda, o limite por minuto."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O limite por minuto chega antes</text><text x="66" y="68" font-size="15" fill="#e6edf3" text-anchor="end">0,2 mi</text><rect x="76" y="48" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="48" width="264" height="26" rx="4" fill="#34d399" /><text x="386" y="68" font-size="17" fill="#34d399" text-anchor="end" font-weight="700">540</text><text x="66" y="108" font-size="15" fill="#e6edf3" text-anchor="end">1 mi</text><rect x="76" y="88" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="88" width="52.8" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="108" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">108</text><text x="66" y="148" font-size="15" fill="#e6edf3" text-anchor="end">3 mi</text><rect x="76" y="128" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="128" width="56.2222" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="148" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">115</text><text x="66" y="188" font-size="15" fill="#e6edf3" text-anchor="end">6 mi</text><rect x="76" y="168" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="168" width="35.2" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="188" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">72</text><text x="66" y="228" font-size="15" fill="#e6edf3" text-anchor="end">8 mi</text><rect x="76" y="208" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="208" width="31.7778" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="228" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">65</text><path d="M281.333 42V246" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="281.333" y="266" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">420, a regra por cliente</text><text x="200" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">consultas por cliente em um mês,</text><text x="200" y="306" font-size="15" fill="#a9b7c6" text-anchor="middle">se todas forem espalhadas por igual</text></svg>
```

Isso não é uma contradição da norma. Os dois são **mínimos** que o banco precisa aceitar, e ele pode oferecer mais. É um aviso para quem consome: quem projetou "saldo atualizado a cada duas horas" para um milhão de clientes, contando com 420 chamadas por mês, vai bater no outro muro. Precisa escolher **quem** atualizar com mais frequência.

Para quem oferece, a surpresa está no limite total. Dez mil por minuto são 167 por segundo, vindos de uma instituição, em um endpoint. Duas instituições desse tamanho, em dois endpoints cada, passam de 600. A capacidade mínima exigida é de 300 por segundo, somando tudo [@in615, seção 5.1.2]. Quem é grande chega ao degrau seguinte pela aritmética dos vizinhos, e a norma manda ampliar 150 por vez, sempre que o limite for atingido.

O regulador conhece essa tensão. A nota que justificou a versão 7.0, em 2025, diz que o número de consentimentos tinha triplicado desde a revisão anterior dos limites, de meados de 2022, e que havia demanda represada e decisões tomadas com dado desatualizado [@in615, nota 281/2025, par. 4]. Os limites foram ajustados por causa disso. **Um número de norma é uma decisão com data**, e a próxima versão já tem motivo para existir.

# linhas
## Linha a linha, agora nas cláusulas que o painel não mostra
A seção anterior cuidou de rapidez e volume, que cabem em um gráfico. Esta lê as cláusulas que costumam ser descobertas por carta: a idade do dado, os relógios da autorização, a versão, o relato e o que acontece depois da falha.

## A idade do dado: mostrar a hora é uma obrigação, e o limite é outra
O art. 6º-A tem duas partes, e a equipe do Banco Cais só conhecia a primeira. O banco deve informar a data e a hora da última atualização e a do compartilhamento. **E** o dado compartilhado pode estar, no máximo, cinco minutos atrás do que o banco mostra nos seus canais, para saldo e transações de conta, e uma hora nos demais casos [@res32, art. 6º-A].

Repare na régua. Não são cinco minutos em relação à verdade. São cinco minutos em relação **ao aplicativo do próprio banco**. É uma regra de igualdade disfarçada de regra de tempo. Se o aplicativo mostra o saldo da véspera, a API pode mostrar o saldo da véspera. Se o aplicativo mostra o de agora, a API não pode mostrar o de vinte minutos atrás.

Isso transforma a decisão do dia 27. A cópia de leitura só serve se três coisas existirem.

1. **A medida do atraso, em produção.** Não o atraso médio. O pior do dia, com hora.
2. **Um comportamento para quando ele passar do limite.** Há duas escolhas, e as duas doem. Voltar ao sistema antigo devolve a lentidão no pior momento. Responder com erro cumpre o frescor e gasta a disponibilidade.
3. **A mesma régua no aplicativo.** Se amanhã o aplicativo ficar mais rápido, a API deixa de cumprir sem que ninguém tenha mexido nela.

```svg alt="Régua do atraso da cópia em minutos: até 3, a cópia responde; de 3 a 5, responde e avisa; acima de 5, volta à fonte" legenda="A linha tracejada é o limite da norma. O número 3 é escolha do Banco Cais."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O que fazer com a idade do saldo</text><rect x="20" y="70" width="135" height="44" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><rect x="155" y="70" width="90" height="44" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><rect x="245" y="70" width="135" height="44" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="87.5" y="97" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">responde</text><text x="200" y="97" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">avisa</text><text x="312.5" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">volta à fonte</text><path d="M20 128H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><path d="M20 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="20" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M155 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="155" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><path d="M245 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="245" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M380 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="380" y="152" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="200" y="174" font-size="15" fill="#a9b7c6" text-anchor="middle">atraso da cópia, em minutos</text><path d="M245 52V134" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 4"/><text x="245" y="48" font-size="15" fill="#fb8b8b" text-anchor="middle">limite da norma</text><text x="14" y="206" font-size="15" fill="#34d399" text-anchor="start">verde: a cópia responde</text><text x="14" y="230" font-size="15" fill="#facc15" text-anchor="start">amarelo: responde, e o plantão sabe</text><text x="14" y="254" font-size="15" fill="#fb8b8b" text-anchor="start">vermelho: fonte, com limite; resto, erro</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 128H380"/></circle></svg>
```

Uma escolha defensável do Banco Cais: até três minutos de atraso, a cópia responde. Entre três e cinco, responde e avisa o plantão. Acima de cinco, a consulta volta à fonte, com uma quantidade máxima por segundo, e o que exceder recebe erro. O número três é da casa. Ele é a reserva desta família, como os 300 ms eram a da rapidez. O que acontece com uma réplica atrasada em geral está em [aula:replica].

## A autorização tem relógios diferentes, e a tela não avisa
Os prazos abaixo não estão no Manual de APIs. Estão no contrato técnico, publicado pela governança do Open Finance.

| O que a pessoa autoriza | Para confirmar no banco dela | Depois de confirmado |
|---|---|---|
| Compartilhar dados | 60 minutos, ou o pedido é recusado | vale pelo prazo combinado, e pode ser renovado |
| Um pagamento | **5 minutos**, ou o pedido é recusado | 60 minutos para ser usado, ou vence |

As fontes são [@consentimentos; @pagamentos], nas versões 3.3.1 e 4.0.0. O prazo de um compartilhamento já foi limitado a doze meses. Desde outubro de 2023, precisa ser compatível com a finalidade, sem teto numérico [@rc1, art. 10, § 1º, III].

Cinco minutos parecem muito até você somar a vida real: a pessoa recebe a tela, abre o aplicativo do banco, espera a atualização, erra a senha, procura os óculos. Cada tela que o banco põe nesse caminho gasta um tempo que tem dono e fim. Um requisito traduzido aqui seria: "do redirecionamento à tela de confirmar, até 8 segundos em 95% dos casos, medidos no aparelho". Ninguém escreveu esse número na norma. Ele é o que os cinco minutos pedem de quem conhece os próprios clientes.

**E na saída?** A pessoa pode revogar quando quiser. Para dados, a revogação tem de ser imediata. Para iniciação de pagamento, em até um dia. Nos dois casos, o outro lado precisa ser avisado imediatamente [@rc1, art. 15, §§ 3º e 4º].

Aqui mora um defeito clássico. Para ganhar tempo, a equipe guarda por dez minutos a resposta "este consentimento é válido". A rapidez melhora, e durante dez minutos o banco entrega dados de quem já disse não. "Imediata" e "guardar por dez minutos" não combinam. A saída é que a revogação **derrube** a resposta guardada, em vez de esperar que ela vença.

## Repetir a ordem não pode pagar duas vezes
A iniciadora manda a ordem e não recebe resposta. A linha caiu antes ou depois de o banco processar? Ela não sabe. Vai tentar de novo, e faz bem.

O contrato resolve com uma chave: cada ordem leva um identificador obrigatório, e o banco promete que a mesma chave não gera dois pagamentos. Se a chave volta com um conteúdo diferente, a resposta é um erro próprio [@pagamentos]. O mecanismo é o de [aula:idem]. O que muda aqui é que a promessa atravessa duas empresas, e por isso precisa sobreviver a uma troca de versão, a uma recuperação de desastre e a uma equipe nova.

Três perguntas para o desenho. Por quanto tempo a chave é lembrada? O que se responde a uma repetição que chega **enquanto** a primeira ainda está sendo processada? E, se o banco restaurou uma cópia de ontem, onde estão as chaves de hoje?

## Duas versões no ar são dois serviços na medida
Uma API ganha uma versão nova que não conversa com a anterior. Por um período, as duas vivem juntas. O manual manda medir rapidez e disponibilidade **separadamente** para cada versão principal [@in615, seções 5.3.2 e 5.4.2].

A consequência aparece em planilhas de custo. Durante a convivência, o banco tem duas metas, dois alertas e duas chances de falhar. A versão velha recebe cada vez menos chamadas, e o percentil dela passa a depender de poucas. Com vinte requisições no dia, o percentil 95 é a décima nona resposta em ordem crescente: **duas** respostas lentas reprovam o dia. É justamente a versão de que ninguém mais cuida.

Por isso o fim precisa de data e de dono, como o começo. A governança verifica se versões antigas continuam no ar depois do prazo e exige que saiam [@in706, seção 2.2].

## Cumprir e não conseguir provar
A rapidez que vale é a relatada pelo consumidor. O banco também relata a dele. Uma plataforma central casa os dois registros da mesma chamada. As metas do relato são: 95% dos registros até as 8h do dia seguinte e 99% em até sete dias. Os registros sem par não podem passar de 5% no primeiro prazo; no segundo, sem par ou com divergência, não podem passar de 1% [@in706, seção 2.4].

Pense no que isso cria. Um banco com API excelente e um processo noturno de relato que falha às terças está em desconformidade. E um registro sem par pode ser culpa do outro. **O requisito inclui a prova**, e a prova é um sistema, com disponibilidade própria, plantão e dono. Raramente alguém o põe no desenho.

## Do outro lado do balcão: o Banco Cais também consome
Quase todo participante grande faz os dois papéis. De manhã, oferece dados. À tarde, busca os dos outros, para mostrar ao cliente todas as contas em um lugar. A equipe que consome tem requisitos próprios, e eles raramente são escritos.

**Quanto esperar.** O contrato desiste em quinze segundos [@in615, seção 5.5]. Uma tela com cinco bancos não pode esperar quinze segundos por um. Mostre os quatro que chegaram, diga qual falta e traga o quinto depois. O tempo máximo da tela é uma decisão de produto, com o limite da norma como teto.

**A quem perguntar mais.** Com o limite por minuto da seção anterior, atualizar todo mundo por igual desperdiça. Quem abriu o aplicativo hoje interessa mais do que quem não entra há três meses. E uma pessoa que não abre há três meses levanta outra pergunta: a finalidade daquele consentimento ainda existe? A norma pede dados pertinentes à finalidade combinada [@rc1, art. 12].

**O que fazer com "não sei".** Uma conta que não respondeu não tem saldo zero. Parece óbvio escrito assim, e o erro é comum: a soma na tela sai menor, sem aviso, e a pessoa decide com ela. Mostre a idade de cada número. O campo existe, porque quem oferece é obrigado a mandá-lo.

**Relatar também.** O número que julga o outro banco é o seu. Se o seu relato falha, você prejudica a medida de um concorrente, e ele a sua.

Quem faz os dois papéis tem uma vantagem rara em negociação: pode tratar os outros como gostaria de ser tratado e medir se está sendo. Uma página mensal com as duas colunas, como oferecemos e como recebemos, convence uma diretoria mais depressa do que um artigo de norma.

## A escada depois da falha
O que acontece quando o mês fecha fora? A palavra "multa" aparece cedo nas reuniões. O manual de monitoramento descreve outra coisa, uma escada de explicações [@in706, seções 3.2 a 3.4].

| Degrau | Quando | O que se entrega | Quem se expõe |
|---|---|---|---|
| 1 | primeira falha | relatório do que houve, em 5 dias úteis | quem dirige o Open Finance toma ciência |
| 2 | nova falha no mesmo item, em até três períodos | plano com datas, em 10 dias úteis | a mesma pessoa assina |
| 3 | nova falha depois do plano | o caso vai ao Banco Central, com histórico | a instituição |

Dois detalhes mudam o cálculo de quem decide. A repetição conta **mesmo que a falha seja em outra API** do mesmo item. E o desempenho de cada instituição é publicado, com nome, em um painel aberto ao público [@in706, seções 3.3 e 4.1].

Desde outubro de 2026, a palavra "desempenho" também está no artigo que lista as responsabilidades de cada participante, ao lado de segurança e sigilo [@rc1, art. 31]. E entrou um artigo que muda quem precisa saber: o conselho de administração deve tomar ciência do relatório, garantir correção a tempo quando houver falha e **prover os meios** para que o trabalho seja feito [@rc1, art. 48-A]. Um pedido de verba que cite esse artigo começa em outro lugar. Ele deixa de ser "a tecnologia quer" e passa a ser "o conselho responde por isto".

O que cada degrau significa em punição é pergunta para o jurídico. Para o desenho, a leitura é direta: a escada mede **memória**. Uma falha pode ser azar. Três, no mesmo item, viram história.

## Quando o dado segue viagem com um parceiro
O Banco Cais busca os dados dos clientes em outros bancos e quer entregá-los a uma empresa que faz planejamento financeiro, que não é autorizada pelo Banco Central. Até onde vai o requisito?

A mudança de outubro de 2026 respondeu com um papel e um nome. Quem recebeu o dado pelo Open Finance e o repassa é a **instituição integradora**. Quem recebe é a **entidade parceira**. O cliente precisa consentir de forma expressa **para cada parceira**, no ambiente da integradora, com a parceira identificada com clareza [@rc1, arts. 2º, 36 e 38-A]. Vale também para o que foi calculado com os dados, como uma nota de crédito, se ainda permitir identificar a pessoa. E vale entre empresas do mesmo grupo.

Traduzindo para o desenho: a responsabilidade por disponibilidade, integridade, segurança e desempenho fica com a integradora [@rc1, art. 39]. Então ela precisa de uma porta com nome para cada parceira, de um registro do que saiu por ela e de um jeito de fechá-la quando a pessoa disser não. Uma exportação semanal por arquivo, que parecia prática, não sabe o que fazer com uma revogação na terça-feira.

O fim também está escrito: terminada a finalidade, os dados devem ser eliminados [@rc1, art. 36, § 7º]. O caminho para isso, com a ordem das cópias, está em [aula:titular]. Contratos que já existiam entram em um cronograma de adequação do Banco Central [@rc1, art. 52-A]. Confira em que ponto ele está antes de desenhar.

## Da frase da norma ao teste que roda toda noite
Uma ficha descreve. Um teste confere. Três das seis famílias se traduzem bem em programa: rapidez, presença e quantidade têm fórmula, janela e arredondamento escritos. O programa que julga o mês pode ser o mesmo que julga o dia de ontem, com o texto da regra e a versão ao lado do código.

Outras não se deixam traduzir inteiras. "Não criar obstáculos" depende de comparar duas jornadas. Dá para medir o número de telas e o tempo de cada uma, no aplicativo e na jornada do Open Finance, e levantar a mão quando a diferença cresce. O julgamento continua com pessoas. Onde traçar essa linha é o assunto de [aula:normacodigo].

E pedir a um modelo de linguagem que leia o manual e escreva os testes? Anmol Singhal e Travis Breaux tentaram algo parecido com 13 leis estaduais dos Estados Unidos sobre vazamento de dados. As representações geradas, em código, passaram em cerca de 89% dos testes [@singhal2025, p. 1]. É um bom resultado para um rascunho. Para uma norma com escada de sanções, um erro a cada nove itens é muito. O uso razoável é o de um leitor a mais: peça a tradução, compare com a sua e investigue as diferenças. O que não pode acontecer é ninguém ter lido o texto.

Há um teste que nenhum modelo faz por você. Troque a versão do manual no topo da ficha e pergunte **quais programas precisam mudar**. Se ninguém souber responder em um dia, a regra está espalhada, e a próxima versão vai encontrar vocês assim.

## A ficha do requisito, preenchida
O modelo cabe em uma página e fica ao lado do painel.

::: exemplo Ficha OF-07, rapidez do saldo
**Texto e versão.** Manual de APIs 7.0 (IN BCB 615), seções 5.3.2 e 5.3.3, lido em 30 de dezembro de 2026.

**Medida completa.** Percentil 95 do dia, por versão principal, até 1.500 ms. Mês conforme com 90% dos dias bons, arredondados, e nenhum dia acima de 1.800 ms. Fora da conta: respostas de limite de tráfego ou de quantidade.

**Quem mede.** O consumidor. O nosso número só vale na falta do dele.

**Se falhar.** Relatório em 5 dias úteis; plano se repetir.

**Meta da casa.** 1.200 ms na nossa saída, em 98% dos dias. *Motivo:* 97,8% dão 95% de chance de um ano limpo; os 300 ms cobrem rede e surpresa.

**Peça do desenho.** Cópia de leitura do saldo, com atraso de até 3 minutos. Acima de 5, volta à fonte com limite.

**Dono.** Nanda responde pela ficha. Célia, pelo saldo. Igor, pela entrada.

**Sinal.** Segundo dia ruim no mês, ou qualquer dia acima de 1.650 ms. Quem recebe: o plantão e Nanda.

**O que não sabemos.** A diferença entre o nosso tempo e o do consumidor em duas instituições que não relatam todos os dias.

**Rever.** Quando sair versão nova do manual, ou em junho.
:::

Compare com a frase que ela substitui: "a API de saldo deve responder em 1,5 segundo". A frase cabe em um slide. A ficha cabe em uma discussão às nove da noite.

# quebre
## "Estamos dentro do manual": o concorrente na fila de trás
A história é inventada, com números inventados. As pessoas são as do Banco Cais, e entra uma nova: Tânia, que cuida de manter clientes.

Quinta-feira, reunião de planejamento. O sistema de saldo aguenta 900 consultas por segundo. O aplicativo do banco usa 500. O Open Finance usava 150 em janeiro e usa 340 agora. No próximo fechamento, a soma passa do que existe.

Igor traz a proposta pronta, e ela é boa engenharia. Duas filas. Quando apertar, a do aplicativo passa na frente. A do Open Finance espera.

"Quanto espera?", pergunta Paulo.

"Até 1.450. O manual permite 1.500. **Estamos dentro do manual**."

Tânia gosta. No trimestre passado, 11 mil clientes levaram o crédito para outro banco, e quase todos tinham compartilhado os dados semanas antes. Ela tem uma lista de quem deve ser o próximo, feita por um modelo. Quer aproveitar a versão nova do aplicativo e mandar uma mensagem: "Reveja com quem você compartilha os seus dados".

Paulo olha para a arquiteta principal, Ruth, que até ali só tomava nota. "Algum problema?"

### O que cada pessoa está protegendo
**Igor** protege quem está no aplicativo às seis da tarde, no caixa do supermercado. Se o saldo não abre, a pessoa devolve o arroz. Ele já atendeu uma noite dessas e não quer outra.

**Tânia** responde por uma meta de permanência que caiu quatro pontos. O modelo dela não é um capricho. João Gonçalves de Brito e colegas treinaram modelos com dados de cerca de 3,2 milhões de clientes de uma grande instituição brasileira. Relatam 91,5% de acerto ao prever a saída de dados, e escrevem que reter quem tende a compartilhar com concorrentes é crucial para não perder mercado [@brito2025, p. 1-2]. Prever saída é prática corrente. O que se faz com a previsão é a questão.

**Paulo** precisa aprovar 2,4 milhões para ampliar o sistema de saldo, ou não precisar. A proposta de Igor adia a compra para o ano que vem.

**Nanda**, do Open Finance, está de férias. A pauta não dizia que o assunto era dela.

**Ruth** desenhou o sistema de filas do banco, há três anos. A ideia de Igor usa a obra dela, do jeito que ela ensinou.

### As duas frases que não cabem
Ruth pede dez minutos e abre a resolução no telão.

A mensagem de Tânia cai primeiro. É vedado à instituição que transmite os dados **propor ao cliente a revogação** do consentimento. Até outubro havia uma exceção, para suspeita justificada de fraude. A redação nova a retirou, e a fraude passou a ter um caminho próprio [@rc1, art. 15, §§ 2º e 5º]. "Reveja com quem você compartilha", mandado a uma lista de quem deve sair, é uma proposta de revogação com boas maneiras. O ambiente de gestão, em que a pessoa vê e encerra o que quiser, é obrigatório e continua lá. A diferença é quem começa a conversa, e com que lista na mão.

A fila é mais difícil. O manual fala em 1.500, e 1.450 é menos. Ruth lê outro artigo: acesso não discriminatório, com dados atualizados, sem janela e "sem prioridade entre participantes". "Isso proíbe preferir um banco a outro", diz Igor. "Eu trato todos os outros bancos igual. **Todos** esperam."

É um bom argumento, e Ruth o leva a sério. O texto fala em participantes, e o aplicativo do próprio banco não é um participante de fora. Para pagamentos, a regra é explícita: não se pode discriminar em relação aos canais próprios [@rc1, art. 29]. Para dados, a comparação com a casa aparece no frescor, e não na fila. Há duas leituras possíveis, e nenhuma das duas é dela. Ela diz isso em voz alta: "eu não sei se é proibido. Sei que é o tipo de coisa que vamos explicar por escrito, e quero saber a frase".

Silêncio. Ruth tenta: "'Em horário de pico, demos preferência aos nossos clientes e fizemos esperar os clientes que estavam nos comparando'. Alguém assina?"

### O que a economia já sabia
A situação do Banco Cais tem nome há décadas. Uma empresa controla uma peça de que os rivais precisam e também disputa os clientes deles. Nicholas Economides mostrou, em um modelo de 1998, que ela tem sempre interesse em piorar a qualidade do que entrega aos rivais, e não em piorar para todos, ela inclusive [@economides1998].

Randolph Beard, David Kaserman e John Mayo acrescentaram, em 2001, o ponto que fecha com o Open Finance. No modelo deles, o incentivo a essa sabotagem aparece **quando o preço da peça é regulado** [@beard2001]. Faz sentido. Quem não pode cobrar mais pelo acesso ainda pode entregá-lo pior. Na iniciação de pagamentos, o ressarcimento entre instituições é vedado para qualquer chamada. Para dados de transações, até 120 chamadas por mês e por cliente não podem ser cobradas [@rc1, art. 43].

Lemos os dois resumos. São modelos matemáticos de telecomunicações e de insumos, e a passagem para bancos é desta aula. Eles não dizem que Igor é mal-intencionado. Dizem algo mais útil: **com essas regras, a degradação vai parecer uma boa ideia a pessoas honestas**, várias vezes por ano, com justificativa técnica. Por isso a resposta não pode depender do caráter de quem está na sala.

Há um sinal brasileiro na mesma direção. Eduardo Melo entrevistou funcionários de um grande banco, em 2022. Alguns relataram indícios de que certas instituições não se esforçavam o bastante para o sistema funcionar, contra o espírito de jogo limpo [@melo2023, p. 86]. São relatos de um banco só, no começo da implantação, sobre terceiros. Servem para mostrar que a suspeita existe, e que ela também será feita ao Banco Cais.

### Quatro saídas, e nenhuma de graça
| Saída | Ganha | Paga |
|---|---|---|
| Fila por origem, como Igor propôs | adia 2,4 milhões; o aplicativo não sofre | uma frase que ninguém quer assinar; nenhuma reserva nos 1.500 |
| Tudo igual, em uma fila só | a frase se escreve sem esforço | no pico, os dois lados sofrem, inclusive o caixa do supermercado |
| Fila por **tipo de pedido**, para qualquer origem | protege o que é urgente, dentro e fora | exige classificar pedidos e resistir a exceções |
| Comprar capacidade já | resolve o próximo ano | 2,4 milhões, e quatro meses que o banco não tem |

A terceira saída muda a pergunta. Em vez de "de quem é o pedido?", ela pergunta "o que acontece se este pedido esperar?". Alguém olhando o saldo agora, em qualquer aplicativo, passa na frente. Uma atualização de fundo, de madrugada ou de rotina, espera, seja do Banco Cais ou de outro. Hao Xu e Juan Colmenares descrevem um mecanismo dessa família: o sistema aceita ou recusa cada pedido conforme o tempo previsto e o objetivo da sua classe, com proteção para que nenhuma classe fique sem atendimento [@xu2023, p. 1]. Os autores eram da empresa que usa o sistema.

A proteção é a parte que Ruth sublinha. Sem ela, a classe "de fundo" vira o novo nome da fila de trás. Se nove de cada dez pedidos dos outros bancos caírem nessa classe, e um de cada dez dos nossos, a regra é igual no papel e desigual no efeito. Mede-se todo mês: **a espera de cada origem, lado a lado, dentro da mesma classe**. E o banco pergunta às outras instituições quais chamadas têm uma pessoa esperando, porque sozinho ele não sabe.

```svg alt="Em cima, a fila por origem: clientes do banco passam e clientes de outros esperam. Embaixo, a fila por tipo: quem tem pessoa esperando passa, de qualquer origem, e o resto vem depois" legenda="As cores são a origem do pedido. As figuras são pessoas esperando, e os quadrados, atualizações de fundo."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A mesma escassez, duas perguntas</text><text x="14" y="56" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">de quem é o pedido?</text><circle cx="40" cy="74" r="6" fill="#6aaeff"/><path d="M31 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="70" cy="74" r="6" fill="#6aaeff"/><path d="M61 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="100" cy="74" r="6" fill="#6aaeff"/><path d="M91 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="130" cy="74" r="6" fill="#6aaeff"/><path d="M121 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="160" cy="74" r="6" fill="#6aaeff"/><path d="M151 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="190" cy="74" r="6" fill="#6aaeff"/><path d="M181 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="40" cy="114" r="6" fill="#f472b6"/><path d="M31 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="70" cy="114" r="6" fill="#f472b6"/><path d="M61 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="100" cy="114" r="6" fill="#f472b6"/><path d="M91 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="130" cy="114" r="6" fill="#f472b6"/><path d="M121 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="160" cy="114" r="6" fill="#f472b6"/><path d="M151 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="190" cy="114" r="6" fill="#f472b6"/><path d="M181 134q0 -12 9 -12t9 12z" fill="#f472b6"/><path d="M214 84H290" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M214 124H290" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 5"/><text x="300" y="89" font-size="15" fill="#34d399" text-anchor="start">passa</text><text x="300" y="129" font-size="15" fill="#fb8b8b" text-anchor="start">espera</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M214 84H290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4.5s" repeatCount="indefinite" path="M214 124H290"/></circle><path d="M14 150H386" fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" /><text x="14" y="178" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">quem está esperando?</text><circle cx="40" cy="196" r="6" fill="#6aaeff"/><path d="M31 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="70" cy="196" r="6" fill="#f472b6"/><path d="M61 216q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="100" cy="196" r="6" fill="#6aaeff"/><path d="M91 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="130" cy="196" r="6" fill="#f472b6"/><path d="M121 216q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="160" cy="196" r="6" fill="#6aaeff"/><path d="M151 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="190" cy="196" r="6" fill="#f472b6"/><path d="M181 216q0 -12 9 -12t9 12z" fill="#f472b6"/><rect x="31" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="61" y="236" width="18" height="18" rx="4" fill="#f472b6"/><rect x="91" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="121" y="236" width="18" height="18" rx="4" fill="#f472b6"/><rect x="151" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="181" y="236" width="18" height="18" rx="4" fill="#f472b6"/><path d="M214 206H290" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M214 246H290" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="300" y="211" font-size="15" fill="#34d399" text-anchor="start">passa</text><text x="300" y="251" font-size="15" fill="#facc15" text-anchor="start">depois</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M214 206H290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M214 246H290"/></circle><circle cx="24" cy="284" r="6" fill="#6aaeff"/><text x="36" y="289" font-size="15" fill="#e6edf3" text-anchor="start">nosso aplicativo</text><circle cx="214" cy="284" r="6" fill="#f472b6"/><text x="226" y="289" font-size="15" fill="#e6edf3" text-anchor="start">outro banco</text><text x="200" y="314" font-size="15" fill="#a9b7c6" text-anchor="middle">quadrado: atualização de fundo</text></svg>
```

### O que fizeram, e o que cada pessoa pagou
Paulo escolheu a terceira saída, com metade da compra antecipada: 1,2 milhão. O fechamento seguinte teve dois dias ruins em vez de quatro. Igor refez três semanas de trabalho. Ele tinha razão sobre o supermercado, e a ficha diz isso, com o nome dele.

Tânia perdeu a mensagem e não gostou. Ganhou outra coisa: a lista passou a disparar uma **oferta**, no canal de sempre, fora de qualquer jornada do Open Finance, com a taxa que o cliente encontraria do outro lado. Cobrir a proposta do concorrente é concorrência. Assustar o cliente para ele fechar a porta, não. O custo saiu da margem dela, e a meta de permanência subiu um ponto dos quatro.

Ruth pagou com tempo e com um pouco de amizade. E teve de reconhecer uma falha sua: o sistema de filas que desenhou aceitava "origem" como critério, sem perguntar nada a quem o usasse. Hoje pede um motivo e uma data para acabar.

Havia outra decisão com defesa: a saída de Igor, por dois meses, **declarada** à governança do Open Finance, com o plano de compra. Protege o supermercado e assume a desigualdade em público. Quem a escolhe precisa da leitura do jurídico antes, e de aguentar a resposta.

::: exercicio Escreva a ata em seis linhas
Você é Ruth. Escreva o registro da decisão sobre as filas. Ele será lido por Nanda, na volta das férias, e talvez pela supervisão, em um ano.
:::
::: solucao
Uma versão: "Decidimos ordenar as consultas de saldo por tipo de pedido, e não por quem pede. Recusamos a preferência ao nosso aplicativo: a leitura do artigo 42 sobre esse ponto está com o jurídico, até o dia 20, e não queremos depender dela. Consultas com uma pessoa esperando passam na frente, de qualquer origem. As de fundo têm garantia de ao menos 20% da capacidade. Todo mês publicamos, dentro do banco, a espera de cada origem por classe; diferença acima de 10% volta a esta mesa. Compramos 1,2 milhão de capacidade, para junho. Nanda assume a regra na segunda-feira e pode reabri-la."

**Correção, de 0 a 5.** Diz o critério e o que foi recusado (1). Registra a dúvida de leitura com dono e data, sem afirmar proibição nem permissão (1). Traz uma medida que mostraria desigualdade, com limite (2). Devolve a decisão a quem é dona do assunto e não estava na sala (1). Perde dois pontos quem escreve "estamos em conformidade" sem dizer quem leu. Perde um quem conta a ideia da mensagem de Tânia como acusação.
:::

O limite: se, sabendo da vedação, alguém mandasse a mensagem de revogação, ou pedisse para tirar da ata a dúvida sobre o artigo 42, a conversa deixaria de ser entre áreas. O caminho seria a conformidade, ou o canal de denúncia.

**Um degrau acima.** Quem é principal não ganha essa discussão com o artigo na mão. Ganha porque trouxe uma saída que protege o supermercado, e porque disse "não sei" na parte em que não sabia. A neutralidade do cargo está aí: na mesma mesa, Ruth defendeu o cliente de Igor e o cliente que estava indo embora. Quem dirige lê mais fundo. Paulo deu a Tânia uma meta de permanência e a Igor uma meta de estabilidade, e não deu a ninguém a meta de tratar bem o concorrente. A proposta que chegou foi a soma exata das metas dele. A diretora ou o diretor que não gostou da ideia deveria começar por reler o que pediu. E o conselho, que desde outubro responde por prover os meios, pode fazer a pergunta que ninguém fez na quinta-feira: quem, nesta casa, ganha alguma coisa quando o cliente do outro banco é bem atendido?

## A Europa já puniu uma tela a mais
O debate do Banco Cais aconteceu de verdade em outro lugar, com outro tipo de obstáculo. Na Europa, a regra de 2019 também proíbe que a interface do banco crie obstáculos. O que seria um obstáculo? Em 2020, a autoridade bancária europeia respondeu com exemplos. Redirecionar o cliente ao banco dele não é, em si, um problema. Passa a ser quando cria atrito desnecessário, ou quando se autenticar por ali dá mais trabalho do que entrar direto no aplicativo do banco [@eba2020, par. 6].

Em fevereiro de 2022, o banco central tcheco multou uma instituição. A interface dela exigia duas autenticações completas e pedia que a pessoa digitasse à mão o número da conta. A decisão se apoiou na interpretação europeia de 2020 [@schweigl2026, p. 139]. A fonte é um artigo de quem dirige o jurídico de uma empresa do setor, e ele avisa disso.

Repare no que foi punido. Nenhum percentil. Duas telas. Um painel de rapidez não teria mostrado nada, e talvez mostrasse tempos ótimos, porque quem desiste no meio não espera a resposta. **O requisito mais caro daquele caso não tinha número**, e por isso é provável que ninguém o tenha visto como requisito. A equipe que o implementou devia chamá-lo de segurança.

No Brasil, o manual de experiência é direto: não criar mecanismos que levem o cliente a desistir, por vontade ou sem querer, e cita como exemplos telas e informações redundantes, ofertas no meio da jornada e linguagem que gere incerteza [@in760, seção 2]. "Sem querer" é a parte difícil. Ela dispensa a prova de intenção.

## A meta que ensina a mirar mal
Um time recebe a ordem "P95 abaixo de 1.500". Em três meses, consegue 1.490 todos os dias. A distribuição mudou de forma: metade das respostas, que levava 300 ms, agora leva 900. Ninguém piorou nada de propósito. A equipe tirou uma cópia que ajudava os casos rápidos, porque ela custava dinheiro e não mexia no indicador.

O manual dá uma pista contra isso: pede que se acompanhem também indicadores sem meta, como a média do tempo até o percentil 95 [@in615, seção 5.3.2]. Um número sem meta é o melhor lugar para ver o que a meta está causando. No Banco Cais, a ficha ganhou uma linha: "se a mediana subir 30% sem o percentil mudar, alguém explica". O estudo do que as metas fazem com as pessoas está em [aula:metricapix].

## O requisito que envelheceu na parede
Em julho de 2025, uma instrução trocou a versão 6.0 do manual pela 7.0 e mudou os limites de tráfego. Em janeiro de 2026, o manual de monitoramento passou à versão 3.0. Em abril, o de segurança chegou à 5.0. Em julho, o de escopo foi à 8.0 e o de experiência, à 9.0. Em outubro, a própria resolução principal mudou [@in615; @in706; @in720; @in759; @in760; @rc1].

São ao menos seis mudanças em dezesseis meses, em documentos diferentes. Um cartaz com "os números do Open Finance" envelhece antes de desbotar. O caso mais traiçoeiro é o da revogação: o texto antigo permitia propor o fim do consentimento em suspeita justificada de fraude, e o novo não. Uma tela feita de acordo com a regra em setembro descumpre a regra em novembro, sem que uma linha de código tenha mudado.

A defesa cabe em uma tarefa mensal de meia hora: abrir a página de cada norma da ficha, conferir a versão e anotar a data. Quando mudar, a pergunta é "que fichas citam este artigo?". Comparar as duas redações, frase por frase, está em [aula:norma].

## Quando fazer menos
Uma instituição pequena, que participa por escolha, com quarenta chamadas por dia, não precisa de filas por classe nem de reserva calculada com binomial. Com tão poucas chamadas, o percentil é quase o acaso. Ela precisa das fichas de rapidez, frescor e revogação, de um fornecedor que entregue os números e de alguém que leia as normas todo mês.

Também não faz sentido traduzir tudo com a mesma profundidade. Três perguntas ordenam o trabalho: a falha atinge uma pessoa que está esperando? Ela se repete sozinha todo mês? Alguém de fora percebe antes de nós? Dois "sim" pedem ficha completa. Para o resto, uma linha com o artigo e o dono serve até a próxima revisão.

# agora
## Exercícios, do minuto ao mês
O desafio da primeira passada converteu porcentagens em minutos. Estes fazem o caminho de volta: do minuto para a decisão.

::: exercicio Um mês de 31 dias, lido duas vezes
Em um mês de 31 dias, uma API de alta frequência teve 28 dias bons, dois dias com 1.620 ms e um com 1.810 ms. (a) O mês está conforme? (b) Um colega propõe tirar da conta o dia de 1.810, "porque foi culpa da rede". O que você verifica? (c) Qual teria sido o resultado com 1.790?
:::
::: solucao
(a) Não. Noventa por cento de 31 é 27,9, que arredonda para 28. A primeira condição foi cumprida. A segunda, não: o teto dos outros dias é 1.800.

(b) O tempo considerado é o que o consumidor reporta, e ele inclui a rede. O manual não lista a rede entre as exclusões. Só ficam de fora as respostas ligadas a limites de tráfego e de quantidade. Vale verificar se havia registros sem par ou divergentes naquele dia, porque isso se discute com a plataforma de métricas, e não com a conta.

(c) Conforme, por 10 ms. E com a tolerância toda gasta: 31 menos 28 são três dias, e os três foram usados.
:::

::: exercicio A cópia mais rápida do mundo
A cópia do saldo responde em 90 ms. O atraso dela em relação ao sistema principal foi, na semana: 40 segundos em seis dias, e 11 minutos no sábado, das 2h às 5h. O aplicativo do banco lê do sistema principal. (a) O que está fora da norma? (b) Que painel mostraria isso, e qual não mostra? (c) A equipe sugere que o aplicativo também passe a ler da cópia. O que muda na norma, e o que muda para as pessoas?
:::
::: solucao
(a) O frescor, no sábado de madrugada. O limite é de cinco minutos em relação aos canais do próprio banco.

(b) O de rapidez fica perfeito. O de disponibilidade também. Só um painel de atraso, com o pior valor do período, mostra os 11 minutos. A média da semana daria pouco mais de um minuto e esconderia o caso.

(c) A comparação passa a ser com um aplicativo que também está atrasado, e a API volta a ficar dentro da regra. Para as pessoas, piorou: agora **todos** veem saldo velho no sábado, inclusive quem está na farmácia. É um bom exemplo de cumprir a norma piorando o serviço. Quem propõe isso precisa dizer em voz alta o que está trocando.
:::

::: exercicio Quantas vezes por dia?
Uma instituição tem 2 milhões de clientes com consentimento em outro banco. Quer atualizar o saldo de cada um 4 vezes por dia. O outro banco aplica os mínimos do manual. (a) Quantas chamadas por minuto isso dá, espalhadas por igual em um mês de 30 dias? (b) Cabe? (c) Proponha uma política que caiba e diga quem fica pior.
:::
::: solucao
(a) $2.000.000 \times 4 \times 30 = 240$ milhões por mês. O mês tem 43.200 minutos. São cerca de 5.556 por minuto.

(b) Não. Com até 2 milhões de consentimentos, o mínimo é 5.000 por minuto. E "por igual" é otimista: de dia, a procura sobe. O limite por cliente não atrapalha, porque 120 por mês é bem menos que 420.

(c) Exemplo: atualizar na hora em que a pessoa abre a tela, mais uma vez por dia para quem abriu na última semana, e uma vez por semana para o resto. Fica pior quem raramente entra e recebe um alerta baseado em saldo antigo. A tela deve dizer a data. Aceite outras políticas que mostrem a conta e nomeiem quem perde.
:::

::: exercicio A reserva tem preço
Nanda mostrou que 97,2% de dias bons dão 99% de chance de um mês conforme. Hoje o serviço tem 96%, o que dá 96,9%. Subir para 97,2% custa 600 mil. (a) Quantos meses fora se espera por ano hoje, e depois? (b) O que essa conta deixa de fora? (c) Paulo diz: "um relatório por ano é barato, não gastem". Responda.
:::
::: solucao
(a) Hoje, $12 \times 3{,}1\% = 0{,}37$ mês por ano, ou um a cada três anos, mais ou menos. Depois, $12 \times 1\% = 0{,}12$, um a cada oito anos.

(b) A independência entre os dias, que Célia já desmentiu. A segunda condição, do pior dia. A repetição no mesmo item, que leva ao degrau seguinte. As pessoas que esperaram. E o painel público com o nome do banco.

(c) Ele pode ter razão, e a conta o apoia mais do que parece. Uma boa resposta não o contradiz por princípio. Diz: "de acordo, desde que o fechamento não cresça para o quarto dia. Se crescer, deixa de ser um relatório por ano e vira todos os meses, e na terceira vez quem assina o plano é a diretoria. Proponho gastar 80 mil no fechamento, e não 600 no resto". Mudar o alvo do gasto vale mais do que defender a reserva.
:::

::: exercicio É obstáculo?
Diga, para cada caso, se há indício de obstáculo, e o que você mediria. (a) Na jornada do Open Finance, o banco pede a senha e a digital; no aplicativo, só a digital. (b) Antes de confirmar, aparece um aviso: "Atenção: você está enviando seus dados para fora do ambiente seguro do banco". (c) O banco mostra a lista exata de dados e o prazo, em uma tela a mais, porque testes mostraram que as pessoas não sabiam o que autorizavam. (d) A tela de confirmar demora 9 segundos para abrir.
:::
::: solucao
(a) Indício forte. A autenticação tem de ser compatível com a dos canais próprios, inclusive em fatores, etapas e duração [@rc1, art. 17, § 1º]. Meça as duas jornadas no mesmo aparelho.

(b) Indício forte. Linguagem que afeta a percepção de segurança está entre os exemplos do manual de experiência. É também falso: o ambiente do outro lado é regulado.

(c) O caso difícil. Informar com clareza é obrigação, e uma etapa desnecessária é vedada. A resposta depende de a mesma informação caber na tela que já existe. Leve o resultado dos testes à governança em vez de decidir sozinho.

(d) Não é uma tela a mais, e tem o mesmo efeito. Compare com o tempo da tela equivalente do aplicativo e com os cinco minutos de um pagamento. Se só essa jornada é lenta, a pergunta "por quê?" precisa de resposta escrita.
:::

::: exercicio Prove o que o arredondamento garante
O manual exige 90% dos dias do mês, arredondados para o inteiro mais próximo. Prove que, em qualquer mês de 28 a 31 dias, a quantidade de dias ruins tolerada é a mesma. Depois diga o que aconteceria com um mês imaginário de 36 dias.
:::
::: solucao
Os dias exigidos são o inteiro mais próximo de $0{,}9n$. Os tolerados são $n$ menos isso, ou seja, o inteiro mais próximo de $0{,}1n$, quando não há empate. Para $n$ entre 28 e 31, $0{,}1n$ vai de 2,8 a 3,1, e o inteiro mais próximo é 3 em todos os casos.

Com 36 dias, $0{,}1n = 3{,}6$ e a tolerância seria de 4. A regra muda de degrau em 35, quando $0{,}1n = 3{,}5$ e o texto do manual não diz para que lado arredondar. Nenhum mês chega lá. Quem reusa a fórmula para um trimestre, porém, vai encontrar esses casos.
:::

## Caso de qualificação: a semana antes do Natal
::: exercicio O que você recomenda na segunda-feira, dia 14 de dezembro?
O Banco Serra do Mar, fictício, tem 6 milhões de clientes e faz os dois papéis no Open Finance. Você é a arquiteta principal. Números inventados.

1. O saldo já teve dois dias acima de 1.500 ms em dezembro, com pico de 1.690. O fechamento do ano é nos dias 29, 30 e 31, e costuma ser o pior.
2. A mesma API falhou o mês em outubro. O relatório foi entregue.
3. Uma cópia de leitura está pronta. O atraso dela é de 50 segundos, com um episódio de 7 minutos na semana passada.
4. O varejo espera, entre os dias 18 e 24, três vezes o movimento normal de Pix, inclusive pagamentos iniciados em lojas.
5. Uma versão nova da API de pagamentos precisa entrar em produção até 15 de janeiro. O time é o mesmo da cópia.
6. O diretor comercial quer reduzir "temporariamente" o tráfego das duas instituições que mais consultam. Elas respondem por 55% das chamadas.
7. O processo que envia os registros à plataforma de métricas falhou em três noites deste mês.
8. Uma colega do plantão diz que está no limite: foram quatro madrugadas em dez dias.

Escreva a recomendação em uma página: o que fazer até o dia 18, até o 28 e em janeiro; o que recusar; quem precisa decidir; e o que dizer à diretoria sobre o risco de dezembro.
:::
::: solucao Comentada, com mais de uma resposta defensável
**A conta que organiza tudo.** Dezembro tem 31 dias, e a tolerância é de três. Já foram dois. Com três dias de fechamento ruins, seriam cinco. O mês reprova, a menos que dois dos três sejam bons. E outubro já falhou: seria a segunda falha no mesmo item dentro de três períodos, o que leva ao plano assinado.

**A cópia.** Há duas respostas boas. A primeira liga a cópia no dia 26, só para o fechamento, com volta à fonte acima de cinco minutos de atraso, depois de explicar os 7 minutos da semana passada. A segunda assume o descumprimento de dezembro, escreve o plano antes que o peçam e liga a cópia em janeiro. A resposta fraca liga a cópia hoje, na semana de maior movimento, com um episódio sem explicação.

**O pedido do diretor comercial.** Recusar, com a alternativa pronta. Quem aplica limite precisa respeitar o mínimo por instituição, de acordo com os consentimentos. Escolher duas pelo nome é tratar diferente. Se a capacidade total acabar, existe o caminho previsto, com ampliação. O que cabe: separar consultas com alguém esperando das de fundo, para **todas** as origens.

**O Pix das lojas.** É a semana em que uma falha machuca mais gente. Nada muda em pagamentos entre os dias 17 e 26. A versão de janeiro é preparada em ambiente de teste.

**O relato.** Três noites falhas podem reprovar um mês bom. É barato consertar, e quase ninguém o citará na reunião. Uma boa resposta o põe na lista até o dia 18.

**A colega.** O fato 8 não é um detalhe humano no fim da lista. É um risco do plano: a pessoa cansada é a que vai ligar a cópia às duas da manhã. A escala muda antes das datas, e a primeira tarefa cortada é nomeada.

**A frase para a diretoria.** "Dezembro provavelmente ficará fora do combinado no saldo, pela segunda vez em três meses. Podemos reduzir essa chance ligando a cópia no dia 26, com o risco de mostrar saldo atrasado. Preferimos proteger os pagamentos do Natal e entregar o plano em janeiro. A decisão é de vocês, até quarta."

**Critérios, de 0 a 10.** Calcula tolerância e repetição (2). Trata a cópia com o frescor, e não só com a rapidez (2). Recusa a redução por nome e oferece critério igual para todos (2). Protege a semana dos pagamentos (1). Lembra do relato (1). Trata o cansaço como parte do plano (1). Diz à diretoria uma probabilidade, e não uma promessa (1). Perde dois pontos quem escreve "garantir a conformidade" sem mostrar a conta.
:::

## Na segunda-feira: um número só, traduzido até o fim
Escolha **um** número regulado que o seu time repete de memória. Reserve uma hora, com alguém da área responsável pela norma.

1. Abram o texto oficial. A versão é a que está no painel?
2. Leiam o parágrafo de antes e o de depois. O que fica de fora da conta? Quem mede?
3. Preencham as quatro partes de dentro: meta da casa, peça, dono e sinal. Qual ficou em branco?
4. Calculem a chance de cumprir o mês com o desempenho de hoje.
5. Perguntem: "o que o outro lado construiu em cima deste número?".

Se a terceira linha tiver um branco, esse é o achado do dia. Um dono que falta explica mais atrasos do que um servidor lento.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Entre os participantes do Open Finance brasileiro, quem fica perto do limite de rapidez mira no limite?

**Método.** Se cada instituição tentasse ser rápida, os percentis diários se espalhariam sem marca nenhuma em 1.500 ms. Se muitas mirassem no limite, haveria um acúmulo logo abaixo dele e um vazio logo acima. Compara-se a quantidade de dias em faixas estreitas dos dois lados, com um limite falso, como 1.300 ms, para controle.

**Dado.** O manual de monitoramento manda publicar o desempenho por instituição, com possibilidade de baixar os dados [@in706, seção 4.1]. O primeiro passo é conferir que campos estão mesmo disponíveis, e desde quando. Esta aula não os baixou.

**Ameaças à validade.** O percentil é relatado pelos próprios participantes. Um acúmulo pode vir de boa engenharia, com alarme em 1.500, e não de má vontade. E o dado diário pode não ser público, o que muda a pergunta para o mês.

# lembrar
## O que está firme e o que é aposta
Até onde lemos. Das 20 obras e normas desta aula, quatro foram lidas só no resumo: os dois modelos econômicos sobre concorrentes, o mecanismo de filas e a tradução automática de leis. As normas foram abertas na fonte, nas seções citadas.

| Afirmação | Força | Em que se apoia |
|---|---|---|
| O saldo compartilhado pode estar, no máximo, 5 minutos atrás dos canais do banco | alta | texto da resolução do Banco Central |
| Quem mira no mínimo falha com frequência | provada | teorema desta aula, com dias independentes |
| Qualquer mês tolera três dias ruins de rapidez | provada | regra de arredondamento do manual |
| Os limites por minuto e por cliente se cruzam | alta | conta sobre as faixas do manual, com consultas espalhadas por igual |
| Preferir o próprio aplicativo na fila de dados é proibido | em dúvida | a norma fala em participantes; a leitura cabe ao jurídico |
| O acesso com preço regulado cria interesse em piorar a entrega | média | modelos econômicos de outros setores, lidos no resumo |
| Fila por tipo de pedido trata todos igual | depende | precisa de medida por origem, todo mês |

## O que está em disputa
::: debate Publicar o desempenho com nome ajuda ou distorce?
O regulador brasileiro escolheu a transparência: indicadores por instituição, abertos, com os melhores e os piores em destaque. O argumento é que a reputação move quem uma carta não move. Também permite que quem consome escolha melhor com quem contar.

O outro lado lembra que indicador público vira alvo, e que uma instituição pequena, com poucas chamadas, aparece mal por acaso. As duas coisas podem ser verdade no mesmo painel. Uma saída intermediária é publicar, ao lado do número, a quantidade de chamadas que o produziu.
:::

::: debate O acesso obrigatório deveria ter preço?
Hoje a iniciação de pagamento não admite ressarcimento entre instituições, e os dados têm uma franquia sem cobrança. Para uma corrente, a gratuidade é o que faz a concorrência existir: qualquer preço seria usado como muro. Para outra, quem não recebe nada pelo serviço tem todo motivo para fazê-lo mal, e o regulador fica condenado a vigiar segundos.

O modelo de Beard e colegas alimenta a segunda posição sem resolvê-la, porque descreve o incentivo, e a comparação do que a sociedade perde em cada arranjo é outra pergunta [@beard2001]. O que decidiria é medida: a qualidade da entrega é pior nas chamadas gratuitas do que nas cobradas, na mesma instituição?
:::

::: debate Um número só para todos?
O limite de rapidez é igual para o maior banco e para a cooperativa que entrou por vontade própria. A igualdade protege quem consome, que não sabe do outro lado. Também cobra de quem é pequeno um esforço proporcionalmente maior. No Pix, a escolha foi outra: a meta de disponibilidade varia com o tamanho [@bcbtempos, p. 19]. O mesmo regulador decidiu das duas maneiras, em sistemas diferentes, e isso é um bom começo de conversa.
:::

## Problemas em aberto, e como investigar cada um
::: aberto Como medir um obstáculo sem número?
Telas, tempo e palavras se contam. O efeito sobre a decisão da pessoa, não tão bem. *Método:* comparar, por sorteio, duas redações da mesma tela de confirmação, e medir conclusão **e** compreensão, com uma pergunta depois. *Ameaça:* o texto que mais converte pode ser o que menos explica. Medir só a conclusão premiaria o pior.
:::

::: aberto Quanto do tempo é da rede?
O número oficial inclui um trecho sem dono. *Método:* com os registros casados de provedor e consumidor, calcular a diferença por par de instituições e por hora. *Ameaça:* relógios diferentes. A diferença de durações, medida em cada casa, contorna o problema; a de horários, não.
:::

::: aberto A reserva certa muda quando os dias ruins andam juntos?
A nossa conta supõe dias independentes, e o fechamento a desmente. *Método:* com um ano de percentis diários, comparar a quantidade de meses reprovados com a prevista pela independência. *Ameaça:* um ano tem doze meses. São necessárias muitas APIs, e elas falham juntas.
:::

## O que faria esta aula mudar
Uma versão nova do manual de APIs. A 7.0 é de maio de 2025, e a nota que a acompanha já descrevia uma demanda em crescimento. Os números de tráfego são os primeiros candidatos.

Uma manifestação do Banco Central, ou da governança do Open Finance, sobre a preferência ao aplicativo próprio na consulta de dados. Procuramos na resolução e nos manuais citados e não encontramos uma frase que resolva. Se ela existir em um guia que não lemos, a linha "em dúvida" da tabela muda.

E um estudo com dados brasileiros que mostrasse não haver diferença entre a entrega de quem perde clientes e a de quem ganha. Nesse caso, a parte econômica desta aula seria uma boa teoria no lugar errado.

## Cinco perguntas para levar
1. Dos nossos números regulados, quais têm dono, reserva e motivo escritos?
2. Qual é o pior atraso da nossa cópia no mês, e quem o vê?
3. Quantos dias ruins o nosso próximo mês já gastou antes de começar?
4. Se o outro banco pudesse ver a nossa fila por dentro, o que perguntaria?
5. Que artigo mudou desde a última vez que abrimos o texto?
