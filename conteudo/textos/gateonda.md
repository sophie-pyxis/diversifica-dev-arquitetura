# ideia
## O orçamento diz quanto; o critério diz se já se sabe o bastante
Na primeira passada, a pergunta foi se a conta cabia. Restavam 400 falhas, a onda pedia 500, e ela esperou. Falta a pergunta que vem junto: **de onde saiu o 500, e quanto se pode confiar nele?** O orçamento de erro, explicado em [aula:slo], responde quanto de falha foi combinado com quem usa o serviço. Ele não diz se a medição feita até ontem é suficiente para prever a semana que vem. Esse segundo trabalho é do critério de avanço.

Três objetos costumam aparecer com o mesmo nome na reunião. Separá-los evita metade das discussões.

| Objeto | Pergunta que responde | Quando é consultado | Exemplo da migração |
|---|---|---|---|
| Orçamento | Quanto dano aceitamos no período? | Antes de tudo, com calma | 700 falhas por mês |
| Critério de avanço | O que já sabemos permite aumentar a exposição? | Na hora combinada, no fim da onda | A previsão da próxima onda, no pior caso razoável, cabe no que resta |
| Regra de parada | Há sinal de dano que não pode esperar a hora combinada? | O tempo todo, durante a onda | O novo falha muito mais que o antigo, ou apareceu um pagamento em dobro |

::: definicao Critério de avanço, nesta aula
Um critério de avanço é uma regra escrita antes da onda, com cinco partes: a **medida** e a população em que ela é tomada; o **limite**; a **hora** ou a quantidade de pedidos em que se olha; o que fazer quando a medida **não existe ou não é conclusiva**; e **quem** decide, inclusive quem pode abrir exceção. Faltando uma das cinco, a regra ainda pode ser torcida na hora sem que ninguém perceba.
:::

A definição é da aula. A terceira parte, a hora, é a que mais falta nos documentos que as equipes escrevem, e boa parte desta aula mostra o que acontece sem ela. A quarta é a que a primeira passada chamou de "não sei tem o mesmo efeito de não".

## Cinco vizinhos que a sala confunde
O critério de avanço vive cercado de termos parecidos. A confusão custa caro quando alguém traz um deles para a reunião no lugar do outro.

- **A meta do serviço** vale para todos os pedidos, o ano inteiro, com ou sem migração. O critério olha para o grupo que mudou. Um serviço dentro da meta pode ter um grupo sofrendo.
- **O contrato com o cliente** diz o que acontece com o dinheiro quando a promessa falha. Quem espera o contrato ser violado para parar a onda usa como freio o aviso de multa. A diferença entre as siglas está em [aula:slxkpi].
- **O critério de aceite do projeto** pergunta se a entrega faz o que foi pedido. É respondido uma vez, com testes. O de avanço é respondido a cada onda, com pessoas reais.
- **O indicador de progresso** conta quantas contas já passaram. Ele sobe em toda onda, inclusive nas que deveriam ter parado. Ver [aula:medirmig].
- **O marco do cronograma** é uma data. Uma data diz quando a reunião acontece, e nunca o que ela deve decidir. [aula:marcos] trata do assunto.

O teste para separar é curto. Pergunte ao documento: "que resultado faria você dizer não?". O critério de avanço tem resposta com número. Os outros cinco respondem outra coisa.

## Duas histórias que se encontraram
**A primeira é a da operação de serviços.** O capítulo do livro de confiabilidade do Google que apresenta o orçamento de erro começa por um conflito: quem desenvolve é avaliado pela velocidade, quem opera é avaliado pela estabilidade, e o equilíbrio entre os dois acaba dependendo da habilidade de negociação de cada um. A saída proposta foi uma medida acertada pelos dois lados e apurada por um terceiro neutro, o sistema de monitoramento. Enquanto há orçamento, as versões saem [@roth2016]. Repare no que se queria tirar da sala: a política. O número foi inventado para que a decisão fosse a mesma com qualquer pessoa na cadeira.

**A segunda é a da estatística de quem não pode esperar o fim.** Abraham Wald publicou em 1945 o teste que decide a cada nova observação se já dá para parar [@wald1945]. A medicina tinha o mesmo problema com outro peso: um ensaio clínico recebe pacientes aos poucos, e continuar um tratamento pior por respeito ao plano é inaceitável. Em 1969, Armitage, McPherson e Rowe mostraram com números que repetir um teste comum enquanto os dados chegam faz subir a chance de alarme falso [@armitage1969]. Stuart Pocock propôs em 1977 olhar em um número combinado de momentos, com a régua ajustada para isso, porque o tamanho fixo não se justificava eticamente e o teste a cada paciente era quase sempre impraticável [@pocock1977]. Peter O'Brien e Thomas Fleming ofereceram outra repartição dois anos depois [@obrien1979].

As duas histórias se cruzaram quando as empresas de internet passaram a liberar versões em etapas. A Netflix conta que as equipes repetiam um teste feito para uso único, várias vezes por experimento, na tentativa de achar defeitos cedo. Foi esse hábito que levou a empresa a investir em testes sequenciais [@lindon2022, p. 2]. A migração de um banco em ondas é parente próxima: grupos crescentes, dado que chega aos poucos e alguém com pressa.

## Escrever antes serve contra um adversário conhecido: nós mesmos, na sexta-feira
Por que não decidir o melhor em cada reunião, com toda a informação do dia? Parece mais inteligente que obedecer a uma folha velha. A economia tem uma resposta surpreendente. Finn Kydland e Edward Prescott demonstraram, em 1977, que escolher a melhor ação a cada momento pode levar a um resultado pior do que seguir uma regra, mesmo com objetivos corretos e previsão correta, porque as outras pessoas agem de acordo com o que esperam que você faça [@kydland1977].

Traduza para a migração. Se a equipe técnica sabe que a reserva sempre sobe quando aperta, procurar o defeito deixa de ser urgente. Se a diretoria sabe que o prazo sempre cede, promete datas sem perguntar. Cada concessão isolada é razoável. O conjunto delas ensina a todos que o critério é um enfeite. Essa leitura é da aula: o artigo trata de política econômica.

A psicologia organizacional descreve o outro lado do problema, a dificuldade de parar algo em que já se investiu. Mark Keil, Joan Mann e Arun Rai perguntaram a profissionais de auditoria e controle de sistemas sobre projetos que tinham insistido em um caminho ruim e projetos que não tinham. Estimaram que de 30% a 40% dos projetos de sistemas mostram algum grau dessa insistência, com resultado pior em desempenho, prazo e custo [@keil2000]. É percepção de quem auditou, colhida depois dos fatos, e a proporção vale como ordem de grandeza. No Brasil, Nelson Monteiro repetiu na UFMG um experimento sobre o tema, para comparar com Singapura, Holanda e Finlândia. O efeito do dinheiro já gasto sobre a percepção de risco não pareceu depender da cultura desses países [@monteiro2014]. O assunto da insistência é de [aula:matar]; aqui interessa uma consequência. **A reunião da terceira onda acontece quando o custo já gasto está no máximo.** É a pior hora para inventar o limite.

## O que fica nas aulas vizinhas
Quem entra em cada onda, e por que, é escolha de [aula:coorte]. O mecanismo que desvia uma parte dos pedidos está em [aula:canario]. A volta, com os dados que o sistema novo gravou, está em [aula:corte]. A comparação sem afetar ninguém, inclusive a conta de quantas comparações vazias bastam, está em [aula:sombra]. A conferência dos saldos é de [aula:reconciliar]. Os dias em que nenhuma onda sobe, mesmo com tudo verde, estão em [aula:diascriticos]. Esta aula cuida do intervalo entre medir e decidir.

# imagine
## A garrafa se enxerga; a taxa de erro se estima
**Onde a trilha acerta.** A conta é feita na saída, a reserva da volta não entra na subida, e cada trecho tem um custo previsto. Quem discorda precisa discordar do número, e não da vontade do grupo.

**Onde engana.** A garrafa é transparente: a guia vê quanto resta, e o trecho no mapa tem comprimento conhecido. Na migração, o "comprimento" do próximo trecho foi estimado a partir de um pedaço curto já andado. Se os primeiros cem metros foram na sombra, a previsão para o resto sai otimista. A guia experiente não diz "faltam dois copos". Ela diz "entre um e meio e três, e eu planejo para três".

**O que esconde.** Na trilha, quem bebe a água é quem decide subir. Na migração, quem decide está em uma sala, e quem fica sem pagar o aluguel está em outro lugar. A comparação faz o risco parecer compartilhado, e ele não é. Por isso o critério precisa de uma linha dizendo **quem sofre** cada falha gasta, e de alguém na reunião que conheça essas pessoas. Na primeira passada, essa pessoa era Rosa.

# preveja
## A previsão de 500 é um número entre 314 e 686
A folha da reunião diz "5 falhas a mais em cada 10 mil". Quem lê prevê 500 para a onda de 50% e discute se 500 cabe em 400. Antes disso, veja quanto se sabia quando esse 5 foi medido.

Suponha que o sistema antigo falhe em 2 de cada 10 mil pedidos e o novo em 7, e que a onda de 5% tenha dado 100 mil pedidos a cada lado da comparação. São números inventados, como os da folha. O esperado são 70 falhas no novo e 20 no antigo. Contagens assim oscilam mesmo que nada mude: uma contagem esperada de 70 varia, na maior parte das vezes, uns 8 para mais ou para menos, que é a raiz de 70. A incerteza da **diferença** junta as duas:

$$ 50 \pm 1{,}96\sqrt{70+20} = 50 \pm 18{,}6 $$

A diferença real pode ser de 31 a 69 falhas em 100 mil pedidos. Levada para 1 milhão de pedidos, a previsão da onda de 50% vai de **314 a 686**. O limite de 400 está dentro da faixa. Com o que a primeira onda ensinou, a resposta honesta seria "não sabemos se cabe".

A onda de 25% mudou isso. Com 500 mil pedidos de cada lado, são 350 e 100 falhas esperadas, e a faixa encolhe para 208 a 292. Na onda de 50%, isso vira **417 a 583**. Agora até a ponta otimista passa de 400. A decisão de esperar, que na primeira passada parecia sair de uma multiplicação, só ficou firme depois da segunda onda.

```svg alt="Duas barras horizontais. Depois da onda de 5% a previsão vai de 314 a 686 e cruza a linha dos 400 que restam. Depois da onda de 25% vai de 417 a 583, toda à direita da linha" legenda="O centro é o mesmo 500 nas duas. Só a segunda barra permite uma resposta firme: até a ponta boa passa dos 400 que restam."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Previsão da onda de 50%</text><text x="200" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">falhas a mais</text><path d="M172.0 62V202" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="180.0" y="78" font-size="15" text-anchor="start" fill="#facc15">restam 400</text><text x="388" y="102" font-size="15" text-anchor="end" fill="#6aaeff">depois da onda de 5%</text><rect x="115.2" y="112" width="245.6" height="20" rx="6" fill="#6aaeff" opacity=".85"/><circle cx="238.0" cy="122" r="6" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="115.2" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">314</text><text x="360.8" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">686</text><text x="388" y="170" font-size="15" text-anchor="end" fill="#f472b6">depois da onda de 25%</text><rect x="183.2" y="180" width="109.6" height="20" rx="6" fill="#f472b6" opacity=".85"/><circle cx="238.0" cy="190" r="6" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="183.2" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">417</text><text x="292.8" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">583</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">Ponto branco: o 500 da folha</text></svg>
```

::: limite O que a conta supõe
Ela trata os pedidos como independentes e a taxa como constante. Falhas de verdade vêm em blocos: uma peça fora do ar por dez minutos derruba centenas de pedidos de uma vez. Quando isso acontece, a faixa real é mais larga que a calculada. A parte "Quebre de propósito" volta ao assunto.
:::

## "Quarenta por cento cabe" tem cara de prudência e vale uma moeda
Uma das saídas da primeira passada era fazer uma onda de 40%, com 400 falhas previstas para um saldo de 400. Cumpre a regra ao pé da letra. A previsão de 400 é o **centro** da faixa. Se a estimativa não estiver torta, há cerca de metade de chance de o gasto passar do saldo.

Quem usa a ponta de cima da faixa chega a outro tamanho. Com 5,83 falhas a mais por 10 mil, cabem 400 em 686 mil pedidos, ou 34% do tráfego da onda. A diferença entre 40% e 34% parece pequena. Ela é a diferença entre uma aposta e uma margem.

A regra que sai daqui é curta: **compare com o saldo a ponta ruim da faixa, e não o meio.** Ela tem um efeito colateral bom. Quando a equipe mede pouco, a faixa é larga, a ponta ruim é alta e a onda permitida é pequena. Medir melhor passa a comprar velocidade.

## O palpite de que olhar mais vezes só pode ajudar
Quase todo mundo prevê que acompanhar o painel de hora em hora é mais seguro que olhar uma vez no fim. Para **parar**, há verdade nisso. Para **avançar**, a intuição inverte. Se a regra é "avança quando o painel ficar verde", cada olhada é uma nova chance de o acaso pintar de verde um sistema ruim. A próxima parte mede o tamanho disso, e o resultado costuma assustar.

A pesquisa indica que o hábito é comum. Ramesh Johari e colegas trabalharam com uma plataforma comercial de experimentos e descrevem o uso corrente: as pessoas acompanham o resultado e param quando ele agrada, porque esperar custa. Segundo eles, esse comportamento pode acabar com a confiança no resultado [@johari2022, p. 2-3].

## O outro palpite: a falha se espalha por igual
Setecentas falhas por mês soam como setecentos azares distribuídos. Raramente são. Se o defeito só aparece em contas conjuntas antigas, as falhas se repetem nas mesmas pessoas, que tentam três vezes e falham três vezes. Duas ondas com o mesmo total podem ter atingido 700 pessoas uma vez ou 100 pessoas sete vezes. O orçamento é o mesmo. A segunda onda perdeu a confiança de cem clientes.

Por isso o critério deve trazer dois números: falhas e **pessoas com duas falhas ou mais**. A lógica é a mesma do percentil, em [aula:percentil]: a média esconde quem está na cauda.

# rodar
## Parar e avançar são duas perguntas, com erros opostos
A reunião de Denise tomou uma decisão de **avanço**. Durante a onda, o plantão toma outra, a de **parada**. As duas olham os mesmos números, e o erro caro de uma é o erro barato da outra.

| | Alarme falso | Silêncio falso |
|---|---|---|
| Na parada | O sistema estava bom e a onda foi interrompida. Custa uma tarde | O sistema estava ruim e ninguém parou. Custa pessoas sem serviço |
| No avanço | O sistema estava bom e a onda esperou. Custa uma semana de convivência | O sistema estava ruim e a onda subiu. Custa o dobro ou o quádruplo de pessoas atingidas |

A consequência prática é que a mesma régua não serve para as duas. Na parada, vale aceitar mais alarmes falsos. No avanço, o ônus da prova muda de lado: **o sistema novo é que precisa mostrar que está dentro do limite.** Não ter achado diferença é diferente de ter mostrado que ela é pequena. Quem confunde as duas coisas avança com base no silêncio de uma medição curta.

A Uber descreve um esquema com essa separação. As etapas vão de 1% a 5%, 20%, 50% e 100%. Um algoritmo vigia os indicadores o tempo todo e avisa quando há piora, e outro decide quando há dado suficiente para subir. O grupo de controle tem o mesmo tamanho do grupo novo em cada etapa intermediária, para que misturar etapas de tamanhos diferentes não distorça a comparação [@zhao2018, p. 3-4]. Guarde esse detalhe. Na onda de 5%, o novo é comparado com 5% do antigo, no mesmo período, e não com os 95% inteiros nem com a semana passada. O livro de exercícios do Google explica o motivo: o tempo é uma das maiores fontes de mudança nas medidas, e comparar antes com depois põe um dia útil ao lado de um fim de semana [@canario2018].

## Esperar o verde: uma chance em mil vira uma em três
Agora a conta prometida. O sistema novo tem um defeito: falha em 7 de cada 10 mil, contra 2 do antigo. O critério aceita no máximo 2 falhas a mais por 10 mil. O defeito tem 5. A resposta certa é "não avança".

São 4 mil pedidos por hora em cada lado, durante 24 horas. Uma equipe olha uma vez, na hora combinada. A outra deixa o painel aberto e avança assim que ele fica verde. O programa repete a situação mil vezes.

```python rodar
from random import Random

HORA = 4000  # pedidos por hora em cada lado
NOVO, ANTIGO = 7e-4, 2e-4
LIMITE = 2e-4  # excesso aceito


def onda(sorte, horas):
    novo = antigo = 0
    ficou_verde = False
    for h in range(1, horas + 1):
        novo += sorte.binomialvariate(HORA, NOVO)
        antigo += sorte.binomialvariate(HORA, ANTIGO)
        excesso = (novo - antigo) / (h * HORA)
        verde = excesso <= LIMITE
        ficou_verde = ficou_verde or verde
    return ficou_verde, verde


def repetir(vezes, horas):
    sorte = Random(7)
    r = [onda(sorte, horas) for _ in range(vezes)]
    return [sum(c) / vezes for c in zip(*r)]


alguma, final = repetir(1000, 24)
print(f"verde em alguma das 24 horas: {alguma:.0%}")
print(f"verde na hora combinada, a 24: {final:.1%}")
```

A equipe da hora combinada quase nunca erra. A equipe do painel aberto aprova o sistema defeituoso em cerca de um terço das vezes. O sistema é o mesmo, e os pedidos são os mesmos. A diferença está em **quem escolheu a hora de olhar**: o calendário ou o resultado.

O estrago se concentra no começo. Na primeira hora são esperadas menos de 3 falhas no novo, e um sorteio favorável já pinta o painel de verde. Em uma simulação maior, com 200 mil repetições, a primeira hora sozinha responde por 21 dos 34 pontos percentuais. Se a equipe só puder olhar a partir da sexta hora, a aprovação indevida cai para 8%. A partir da décima segunda, para 2%. O mínimo de pedidos, que a primeira passada pediu nas condições de validade, é a defesa mais barata que existe contra esse engano.

## Vigiar para parar: a chance de alarme falso também sobe
Do outro lado está a equipe que testa a cada hora se o novo é pior que o antigo, com a régua de sempre: 5% de chance de acusar um sistema inocente. Essa promessa vale para **um** teste. Repetida, ela se desfaz.

```python rodar
from math import sqrt
from random import Random


def acusa(sorte, olhadas, corte):
    soma = 0
    for k in range(1, olhadas + 1):
        soma += sorte.gauss(0, 1)
        if abs(soma) / sqrt(k) > corte:
            return True
    return False


def taxa(olhadas, corte, vezes=4000):
    sorte = Random(11)
    n = sum(acusa(sorte, olhadas, corte) for _ in range(vezes))
    return n / vezes


for olhadas in (1, 5, 20):
    print(olhadas, "olhadas, corte 1,96:", f"{taxa(olhadas, 1.96):.0%}")
print("5 olhadas, corte 2,413:", f"{taxa(5, 2.413):.0%}")
```

Com vinte olhadas, um sistema idêntico ao antigo é acusado uma vez em cada quatro. Os valores exatos, que calculamos por integração numérica para uma medida com distribuição normal, estão na figura. É o fenômeno que Armitage e colegas descreveram em 1969 [@armitage1969].

```svg alt="Barras que sobem de 5% com uma olhada para 8%, 14%, 19%, 25%, 32% e 37% com cem olhadas, contra uma linha tracejada em 5%" legenda="Chance de acusar um sistema idêntico ao antigo, com o teste comum de 5% nos dois sentidos, repetido em intervalos iguais. Cálculo desta aula."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Alarme falso, por número de olhadas</text><path d="M30 208.0H388" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="34" y="64" font-size="15" text-anchor="start" fill="#34d399">prometido: 5%</text><path d="M140 59H162" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><rect x="38" y="208.0" width="34" height="22.0" rx="4" fill="#fb8b8b"/><text x="55" y="202.0" font-size="15" text-anchor="middle" fill="#e6edf3">5%</text><text x="55" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><rect x="89" y="193.5" width="34" height="36.5" rx="4" fill="#fb8b8b"/><text x="106" y="187.5" font-size="15" text-anchor="middle" fill="#e6edf3">8%</text><text x="106" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="140" y="167.5" width="34" height="62.5" rx="4" fill="#fb8b8b"/><text x="157" y="161.5" font-size="15" text-anchor="middle" fill="#e6edf3">14%</text><text x="157" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="191" y="145.1" width="34" height="84.9" rx="4" fill="#fb8b8b"/><text x="208" y="139.1" font-size="15" text-anchor="middle" fill="#e6edf3">19%</text><text x="208" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="242" y="120.9" width="34" height="109.1" rx="4" fill="#fb8b8b"/><text x="259" y="114.9" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="259" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><rect x="293" y="89.2" width="34" height="140.8" rx="4" fill="#fb8b8b"/><text x="310" y="83.2" font-size="15" text-anchor="middle" fill="#e6edf3">32%</text><text x="310" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><rect x="344" y="65.4" width="34" height="164.6" rx="4" fill="#fb8b8b"/><text x="361" y="59.4" font-size="15" text-anchor="middle" fill="#e6edf3">37%</text><text x="361" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">vezes em que o mesmo teste foi feito</text></svg>
```

Alarme falso parece um erro do lado seguro. No terceiro falso, porém, a equipe para de acreditar no quarto. O artigo da Netflix defende a garantia por esse motivo: alarmes demais pedem intervenção humana, atrasam as entregas e tornam o teste indigno de confiança [@lindon2022, p. 2].

## Três maneiras de pagar pelas olhadas
Existe um preço justo para olhar mais de uma vez. Ele pode ser pago de três maneiras.

**Combinar o número de olhadas e subir a régua.** Com cinco olhadas planejadas, exigir uma diferença de 2,41 desvios, em vez de 1,96, devolve os 5% originais. É o desenho associado a Pocock. O programa acima confirma na última linha.

**Combinar o número de olhadas e subir a régua só no começo.** O desenho associado a O'Brien e Fleming exige muito nas primeiras olhadas e quase nada a mais na última. A tabela traz os dois, calculados por nós para cinco olhadas iguais e 5% no total.

| Olhada | Régua constante (Pocock) | Régua que desce (O'Brien e Fleming) |
|---|---|---|
| 1ª | 2,41 | 4,56 |
| 2ª | 2,41 | 3,23 |
| 3ª | 2,41 | 2,63 |
| 4ª | 2,41 | 2,28 |
| 5ª | 2,41 | 2,04 |

A segunda coluna tem um sentido prático bonito: no começo, só um desastre para a onda; no fim, a decisão é praticamente a do teste único. Para o plantão de uma migração, ela combina com a realidade. Na primeira hora, ninguém deveria interromper nada por uma diferença modesta, e todos deveriam interromper por uma enorme.

**Não combinar número nenhum e usar uma medida que aguenta ser olhada sempre.** É o teste sequencial propriamente dito, e ele cabe em uma aposta.

## Cada falha é uma moeda, e o teste é uma aposta contra a inocência
Suponha a mesma quantidade de pedidos em cada lado. Se os dois sistemas falham igualmente, cada falha nova tem a mesma chance de cair de um lado ou do outro, como uma moeda honesta. Se o novo falha 7 vezes para cada 2 do antigo, a moeda é viciada: cai no novo em 7 de cada 9 vezes.

Abra uma conta com 1 real e aposte que a moeda é viciada. A cada falha no **novo**, o saldo é multiplicado por $2 \times 7/9 \approx 1{,}56$. A cada falha no **antigo**, por $2 \times 2/9 \approx 0{,}44$. Se a moeda for honesta, o jogo é justo: em média, o saldo não cresce, porque $\tfrac12 \times 1{,}56 + \tfrac12 \times 0{,}44 = 1$. Ficar rico em um jogo justo é raro. Se o saldo chegou a 20, ou aconteceu uma coisa que só ocorre uma vez em vinte, ou a moeda não é honesta. Aaditya Ramdas e colegas organizam toda uma estatística em torno dessa imagem do apostador contra a hipótese [@ramdas2023, p. 1-3].

::: teorema Em um jogo justo, quem olha sempre não ganha vantagem (caso finito da desigualdade de Ville)
Seja $M_0 = 1$ e $M_n \ge 0$ o saldo depois de $n$ apostas justas, isto é, com $E[M_{n+1} \mid \text{passado}] = M_n$. Para todo $\alpha$ entre 0 e 1 e todo $n$, a chance de o saldo atingir $1/\alpha$ em **algum** momento até $n$ é no máximo $\alpha$.
:::

::: demonstracao
Combine parar de apostar na primeira vez em que o saldo chegar a $1/\alpha$, e chame de $\tau$ esse momento, ou $n$ se ele não chegar. O jogo com essa combinação continua justo, porque a decisão de parar usa apenas o que já foi visto: enquanto não se parou, a próxima aposta tem média igual ao saldo atual, e depois de parar o saldo fica como está. Repetindo o argumento passo a passo, $E[M_\tau] = M_0 = 1$.

Separe os casos. Se o saldo atingiu $1/\alpha$, então $M_\tau \ge 1/\alpha$. Se não atingiu, $M_\tau \ge 0$. Logo $1 = E[M_\tau] \ge \frac{1}{\alpha} \Pr[\text{atingiu até } n]$, e a chance é no máximo $\alpha$. Como o limite não depende de $n$, ele continua valendo por mais longa que seja a espera.
:::

O resultado é de Jean Ville, de 1939, e está enunciado no artigo citado [@ramdas2023, p. 6]. A demonstração foi escrita para esta aula. O que ela compra é exatamente o que faltava: **a pessoa pode olhar a cada falha, parar quando quiser, e a chance de acusar um inocente continua no máximo 5%.** Nenhuma tabela, nenhum número de olhadas combinado.

Existe outro caminho, sem jogo justo por dentro? Aaditya Ramdas, Johannes Ruf, Martin Larsson e Wouter Koolen mostraram que não, em um sentido preciso: todo método que continua válido em qualquer hora de parada, e que não pode ser melhorado, usa por dentro um jogo desses [@admissivel2022, p. 1]. Se um fornecedor promete um painel que pode ser olhado à vontade, a pergunta certa é: qual é a aposta?

```python rodar
from random import Random

P1 = 7 / 9  # defeito: 7 falhas no novo para 2 no antigo
ALVO = 20  # 1 dividido por 5%


def aposta(sorte, chance_novo, falhas):
    saldo = 1.0
    for n in range(1, falhas + 1):
        caiu_no_novo = sorte.random() < chance_novo
        saldo *= 2 * P1 if caiu_no_novo else 2 * (1 - P1)
        if saldo >= ALVO:
            return n
    return None


def resumo(chance_novo, falhas, vezes=1000):
    sorte = Random(5)
    fins = [aposta(sorte, chance_novo, falhas) for _ in range(vezes)]
    quando = [n for n in fins if n is not None]
    return len(quando) / vezes, sum(quando) / len(quando)


alarmes, _ = resumo(1 / 2, 100)
achados, media = resumo(P1, 400)
print(f"sistemas iguais que deram alarme: {alarmes:.1%}")
print(f"defeitos achados: {achados:.0%}")
print(f"falhas até o alarme, em média: {media:.0f}")
```

Os sistemas iguais deram alarme em menos de 5% das vezes, mesmo com cem olhadas cada um. O defeito foi encontrado sempre, em torno de 20 falhas somando os dois lados. Um cálculo de papel dá valor parecido: o logaritmo de 20 dividido pelo ganho médio do logaritmo do saldo a cada falha, $3{,}00 / 0{,}163 \approx 18$. A média da simulação fica um pouco acima porque o saldo costuma passar do alvo, e não parar nele.

## Quanto da reserva o teste sequencial devolve
Traduza em orçamento. Vinte falhas, na proporção de 7 para 2, são umas 16 no novo e 4 no antigo. O excesso causado pela migração até o alarme foi de cerca de **11 falhas**. A onda de 5%, levada até o fim como planejado, gastaria 50. Nas 39 que sobram há 39 pessoas que conseguiram pagar.

A Netflix publicou um caso em escala maior. Uma versão que atrasava o início dos vídeos foi detectada em cerca de 65 segundos de canário, com a régua em 1% [@lindon2022, p. 7]. O tráfego deles não é o de um banco médio. A ordem do argumento, porém, vale para qualquer tamanho: a vigilância com garantia encurta a exposição quando o defeito é grande e não apressa ninguém quando ele é pequeno.

::: limite O que a moeda não vê
A aposta acima procura um defeito de tamanho escolhido, 7 para 2. Um defeito menor demora mais, e um que não gera falha registrada, como um valor arredondado errado, nunca aparece. Ela também supõe tráfego igual e simultâneo dos dois lados. Se o novo recebe mais pedidos difíceis, a moeda já nasce torta. Existem versões que não exigem escolher o tamanho do defeito, com faixas de incerteza válidas para todas as olhadas ao mesmo tempo. O preço é uma faixa mais larga que a comum [@howard2021, p. 2].
:::

## A onda de 25%, refeita com as duas regras
Volte ao caso da primeira passada e veja o que muda quando as duas regras estão na folha. A história é fictícia.

**Segunda, 9h.** A onda de 25% começa. A folha diz: parada pelo teste sequencial com saldo 100, vigiado o tempo todo; avanço decidido na terça da semana seguinte, às 10h. Caio pede para olhar o excesso no fim do dia. "Pode olhar para parar", responde Denise. "Para avançar, só na terça."

**Segunda, 10h.** O excesso medido está em zero. Caio propõe adiantar a reunião. A folha responde por Denise: mínimo de 400 mil pedidos por lado. Ainda não há nem 5 mil.

**Segunda, 21h.** O saldo da aposta chega a 100. O novo está pior que o antigo, com menos de 1% de chance de alarme falso. Aqui a folha faz uma escolha que muita equipe esquece de escrever: o defeito é **conhecido** e cabe na reserva. O alarme abre o diagnóstico, avisa Rosa e Olavo, e não derruba a onda, porque a regra de parada por gasto não foi atingida. Se o defeito fosse novo, a onda voltaria.

**Terça, 10h.** Todos os números estão na mesa. A faixa do excesso vai de 4,2 a 5,8 por 10 mil. Na onda de 50%, são de 417 a 583 falhas, para um saldo de 400. A reunião dura doze minutos. Não há o que discutir sobre a onda, e sobra tempo para o que importa: quem procura o defeito, e até quando.

Compare com a primeira versão, em que a conta foi feita na hora, de cabeça, com o diretor na sala. A decisão foi a mesma. O que mudou foi quanto ela dependeu da coragem de Denise.

## "Sequencial" tem dois sentidos
Um aviso sobre o nome, porque ele engana quem procura mais leitura. "Sequencial" nem sempre quer dizer "ao longo do tempo". Na Universidade Federal de Uberlândia, Jhonatta Assunção aplicou um teste sequencial da razão de verossimilhança para descobrir se pontos de uma rede de medição, do tipo que vigia uma estrutura, tinham se movido. Ali a sequência é de hipóteses: o método compara "nada se moveu" com várias alternativas sobre quais pontos se moveram, e controla o alarme falso entre elas [@assuncao2024]. É o problema de olhar muitas medidas, e não o de olhar muitas vezes. A próxima parte trata dele.

# linhas
## Linha 1: a reserva é uma parte, e alguém perde a outra
"Reserva da migração neste mês: 700 falhas." O orçamento inteiro pertence ao serviço e a quem o usa. Quando a migração leva uma fatia, outras mudanças ficam sem ela: a correção que o time de cartões queria publicar, o teste do novo limite, o imprevisto do fornecedor. Por isso a reserva precisa ser aprovada por quem perde, e não por quem ganha.

O material do Google sobre a política de orçamento pede três assinaturas antes de ela valer: a de quem cuida do produto, a de quem desenvolve e a de quem opera. Se um dos três não aceita cumprir, a recomendação é rever a medida e a meta até que todos aceitem [@thurgood2018]. O detalhe esperto está aí. A recusa em assinar é informação sobre a meta, e chega antes da crise.

Três formas de dividir aparecem nas empresas, e cada uma falha de um jeito.

- **Fatia fixa por mês**, como na aula. Previsível. Convida a gastar no último dia o que sobrou, porque o saldo some na virada.
- **Fatia da migração inteira**, com um total para o ano. Permite guardar para a onda de 100%. Convida a deixar o pior para o fim, quando já não há de onde tirar.
- **O que sobrar do serviço.** Parece generosa. Em um mês ruim, a migração para por culpa alheia, e em um mês bom ela se acostuma com folga que não terá sempre.

A nossa sugestão é a segunda com teto mensal, e a escolha importa menos que a data dela: antes da primeira onda.

## Linhas 2 e 4: o tamanho da onda decide o que ela consegue provar
"Cada onda dura o tempo de 2 milhões de pedidos." "Primeira onda: 5%, ou seja, 100 mil." Uma onda pequena protege as pessoas. Ela também enxerga pouco. As duas coisas são o mesmo número, visto de dois lados.

Quantos pedidos são necessários para **mostrar** que o excesso de falhas do novo está abaixo de um limite $L$? Suponha que o novo seja, na verdade, igual ao antigo, com taxa $p$. Queremos 5% de chance de aprovar um sistema que está no limite e 80% de chance de aprovar o sistema bom. A conta usual dá, para cada lado:

$$ n \approx \frac{(1{,}645 + 0{,}842)^2 \times 2p}{L^2} $$

Com $p$ igual a 2 em 10 mil:

| Limite de excesso aceito | Pedidos em cada lado | Que onda do Banco Alameda alcança |
|---|---|---|
| 4 em 10 mil | 15 mil | A de 5%, com folga |
| 2 em 10 mil | 62 mil | A de 5% |
| 1 em 10 mil | 247 mil | A de 25% |
| 0,5 em 10 mil | 989 mil | A de 50%, no limite |

O limite está ao quadrado no denominador. **Cortar pela metade o excesso aceito quadruplica a prova necessária.** Uma onda de 5% encontra um desastre em minutos e não consegue mostrar que o novo é tão bom quanto o antigo dentro de 1 em 10 mil. Quem escreve esse limite para a primeira onda escreveu um critério que nunca será cumprido honestamente. Ou a equipe vai esperar para sempre, ou, mais provável, vai declarar cumprido o que não mediu.

A saída que empresas grandes adotam é **mudar a pergunta de onda para onda**. No guia da Microsoft, os primeiros anéis, de poucas centenas ou milhares de pessoas, procuram pioras acima de cerca de 10%, e os últimos, com centenas de milhares ou milhões, procuram efeitos muito menores [@xia2019, p. 5-6]. O critério da primeira onda deve dizer "nenhum desastre, e a volta funciona". O da segunda, "o excesso é menor que tanto". Exigir a mesma frase das duas é injusto com a primeira e frouxo com a segunda.

O outro eixo é o tempo. No Office, 35% das liberações nos anéis internos mostraram mudança em algum indicador de proteção. Em 79% delas, o sinal apareceu nos três primeiros dias; nas outras, ele só surgiu na medição de sete dias. Pelos cálculos do grupo, esticar para catorze acrescentaria 3% [@xia2019, p. 8-9]. São produtos de escritório, medidos por quem os vende. A forma da curva, com muito cedo e uma cauda depois, é o que vale procurar no seu histórico. Em um banco, há uma cauda que o Office não tem: o fechamento do mês.

## Linhas 3 e 5: a taxa é média, e o dano vem em blocos
"O sistema novo falha em 5 de cada 10 mil pedidos a mais." A multiplicação da onda seguinte supõe que esse gotejamento continue. Compare com outro modo de falhar.

Na onda de 50%, o sistema novo recebe 1 milhão de pedidos em, digamos, uma semana. São uns 100 por minuto. Um tropeço que derrube tudo por **quatro minutos** gasta as 400 falhas que restavam. Dez minutos gastam mais de 900, acima da reserva de um mês inteiro. O gotejamento levaria mais de cinco dias para fazer o que a queda faz em quatro minutos.

Então o critério precisa de duas contas, e não de uma:

$$ \text{gasto previsto} = \underbrace{N\,w\,\delta}_{\text{gotejamento}} + \underbrace{q \times r_w \times (t_{\text{ver}} + t_{\text{voltar}})}_{\text{uma queda}} $$

$N$ é o total de pedidos da onda, $w$ a parte que vai ao novo, $\delta$ o excesso de falhas por pedido, $q$ quantas quedas você admite, $r_w$ quantos pedidos por minuto o novo recebe, e os dois tempos são o de perceber e o de voltar. A fórmula é da aula. Ela mostra onde o dinheiro da engenharia rende: **cortar o tempo de volta de dez para dois minutos vale mais, nesta onda, do que cortar o defeito pela metade.** E mostra por que o quarto critério do desafio, a volta ensaiada, não é burocracia. Sem ele, $t_{\text{voltar}}$ é um palpite dentro da conta.

O segundo termo pede um alerta que meça a **velocidade** do gasto, e não o total. Com uma meta de 99,9% em 30 dias, um serviço que erra dez vezes mais que o permitido esgota o orçamento em três dias; se tudo falha, em 43 minutos [@alertas2018]. O desenho desses alertas pertence a [aula:slo].

## Linha 6: uma regra para começar, outra para parar
"A onda só começa se a previsão couber no que resta." É uma regra de **começo**. Sozinha, ela deixa a onda correr até o fim mesmo que a realidade desminta a previsão no segundo dia. A regra de parada completa o par. Uma boa combinação para o Banco Alameda, com números inventados:

1. Começa se a ponta ruim da faixa, somada a uma queda de cinco minutos, couber no saldo.
2. Para na hora se o teste sequencial acusar o novo, se o gasto medido passar de metade do saldo antes da metade da onda, ou se aparecer **um** pagamento em dobro.
3. Avança somente na hora combinada, com todas as medidas feitas.

A política de exemplo do Google traz uma peça que falta em muitas regras caseiras: diz o que **continua permitido** durante a parada. Estourado o orçamento das quatro semanas anteriores, param todas as mudanças, menos as correções mais graves e as de segurança [@politica2018]. Sem essa linha, a primeira emergência desmoraliza a regra.

## Quanto vale esperar mais um pouco
Toda espera custa: dois sistemas ligados, equipe dividida, defeito antigo que continua. Um critério maduro diz também quando **parar de medir** e decidir. A teoria da decisão dá uma conta simples para isso.

Chame de $b$ a chance, depois de tudo o que se viu, de o sistema novo estar acima do limite. Avançar com ele ruim custa $C_{\text{ruim}}$. Esperar com ele bom custa $C_{\text{espera}}$. Avançar vale a pena quando

$$ b \times C_{\text{ruim}} < (1-b) \times C_{\text{espera}} \quad\Longleftrightarrow\quad b < \frac{C_{\text{espera}}}{C_{\text{espera}} + C_{\text{ruim}}} $$

Se avançar mal custa nove vezes uma semana de espera, avance com $b$ abaixo de 10%. Se custa quarenta e nove vezes, com $b$ abaixo de 2%. A onda de 5% e a de 100% têm o mesmo custo de espera e custos de erro muito diferentes. **A certeza exigida deve subir junto com a onda.** Um limite de confiança único, copiado de uma onda para a outra, é exigente demais no começo e frouxo no fim.

A mesma conta mostra quando mais dado não ajuda. Se nenhum resultado possível da próxima semana levaria $b$ para o outro lado do limite, medir mais uma semana é adiar com aparência de rigor. Antes de pedir mais tempo, responda por escrito: "que resultado me faria mudar de ideia?". Se não houver resposta, a decisão já está tomada, e o honesto é anunciá-la.

## Exigir todos não pede desconto; qualquer alarme pede
O desafio da primeira passada tinha quatro critérios, e um leitor atento pode perguntar: se olhar cinco vezes infla o erro, olhar quatro medidas também não infla? A resposta depende da pergunta, e a assimetria é uma das ideias mais úteis desta aula.

::: teorema Passar em todos mantém o risco; disparar por qualquer um aumenta
Cada critério $i$ tem um teste que aprova indevidamente, quando a medida $i$ está fora do limite, com chance no máximo $\alpha$.

1. Se a onda avança só quando **todos** os testes aprovam, a chance de avançar com ao menos uma medida fora do limite é no máximo $\alpha$, sejam quantos forem os critérios e qualquer que seja a dependência entre eles.
2. Se a onda para quando **qualquer** um de $m$ alarmes dispara, cada um com chance $\alpha$ de alarme falso, a chance de alarme falso pode chegar a $m\alpha$ e vale $1-(1-\alpha)^m$ se eles forem independentes.
:::

::: demonstracao
Para o primeiro item, seja $j$ uma medida que está fora do limite. Avançar exige que todos aprovem, inclusive o teste $j$. O evento "todos aprovam" está contido no evento "o teste $j$ aprova", que tem chance no máximo $\alpha$. A chance de um evento não passa da chance do evento que o contém.

Para o segundo, "algum dispara" é a união dos disparos, e a chance de uma união é no máximo a soma das chances, $m\alpha$. Com independência, ninguém dispara com chance $(1-\alpha)^m$, e o complemento é o valor enunciado.
:::

Roger Berger provou em 1982 uma versão geral do primeiro item para inspeção de produtos: aceitar só quando cada parâmetro passa no próprio teste mantém o risco combinado com quem compra [@berger1982]. O preço aparece do outro lado: cada critério acrescentado é mais uma chance de um sistema **bom** ser retido.

O segundo item explica painéis inúteis. Com doze indicadores e 5% em cada um, um sistema saudável dispara algum alarme em 46% das vezes. O Google recomenda não passar de uma dúzia de medidas em um canário, escolhidas pela ligação com o que a pessoa percebe [@canario2018]. A nossa leitura da conta é mais severa: para a **parada**, três ou quatro bastam para começar, e a régua de cada uma precisa ser mais alta. Para o **avanço**, a lista pode ser maior, desde que haja dado suficiente para cada item.

```svg alt="Três faixas diante de um limite tracejado: uma inteira abaixo, avança; uma que cruza, espera e mede; uma inteira acima, não avança" legenda="O ponto branco é o centro de cada medida. Na linha do meio, o centro está perto do limite e não prova nada: vale a ponta ruim."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O lugar da faixa decide</text><path d="M150 46V214" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="150" y="234" font-size="15" text-anchor="middle" fill="#facc15">limite</text><rect x="40" y="63" width="84" height="18" rx="6" fill="#34d399"/><circle cx="82" cy="72" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="77" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">avança</text><rect x="96" y="109" width="118" height="18" rx="6" fill="#6aaeff"/><circle cx="155" cy="118" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="123" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">espera e mede</text><rect x="176" y="155" width="86" height="18" rx="6" fill="#fb8b8b"/><circle cx="219" cy="164" r="5" fill="#fff" stroke="#14181d" stroke-width="2"/><text x="392" y="169" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">não avança</text><path d="M24 200H280" stroke="#a9b7c6" stroke-width="2"/><path d="M288 200l-11 -6v12z" fill="#a9b7c6"/><text x="286" y="222" font-size="15" text-anchor="end" fill="#a9b7c6">mais falhas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 200H276"/></circle></svg>
```

## A folha, preenchida antes
Este é o critério da onda de 50% do Banco Alameda, escrito duas semanas antes. Caso fictício, números inventados.

| Item | Limite | Onde e quando se mede | Se faltar a medida |
|---|---|---|---|
| Excesso de falhas | Ponta ruim da faixa até 4 em 10 mil | Novo contra grupo igual do antigo, mesma semana, terça às 10h, mínimo de 400 mil pedidos por lado | Não avança |
| Pessoas com 2 falhas ou mais | Até 30 | Mesmo período | Não avança |
| Contas conferidas | Nenhuma diferença sem causa conhecida | Conferência de segunda à noite | Não avança |
| Pagamento em dobro | Zero | Contínuo | Não avança, e para se aparecer |
| Volta ensaiada | Até 5 minutos, cronometrados | Ensaio nos últimos 15 dias, com a versão atual | Não avança |
| Atendimento | Nenhum assunto novo entre os dez mais frequentes | Relato de Rosa, terça às 9h | Decide-se com Rosa na sala |
| Saldo depois da onda | Pelo menos 100 falhas no pior caso | Conta de Denise | Não avança |

**Decide:** Denise, que responde pelo serviço. **Recomenda:** Caio. **É ouvida antes:** Rosa. **Pode abrir exceção:** só a diretoria de Olavo, por escrito, com prazo de validade e cópia para a área de riscos. **Esta folha muda:** apenas entre ondas, nunca durante uma, e a mudança vale para a onda **seguinte** à próxima.

A última frase merece uma explicação. Se a mudança do limite vale já para a próxima onda, quem a propõe sabe a quem ela beneficia. Com uma onda de distância, a proposta precisa se defender como regra. É a mesma ideia da lei que não vale para o fato já ocorrido.

## Quem decide: separar quem mede, quem recomenda e quem assina
A medicina gastou décadas pensando em quem pode olhar os dados no meio do caminho. Um grupo britânico revisou estudos, entrevistou membros experientes de comitês e examinou casos difíceis. Propôs que cada comitê de acompanhamento tenha um **regimento** escrito, com organização e papéis definidos antes, para que o trabalho seja sistemático e transparente [@grant2005]. A tradução para a onda é direta: o regimento é a folha acima, e o comitê são três ou quatro pessoas, e não vinte.

Uma parte dessa tradição não se transporta. No ensaio clínico, quem conduz o estudo costuma ficar sem ver os resultados parciais. No banco, a equipe precisa vê-los para consertar. O que dá para separar é outra coisa.

- **Quem mede** não deveria ser avaliado pela data. No texto do Google, a apuração é de um terceiro neutro, o sistema de monitoramento [@roth2016]. O sistema é neutro; quem escolhe o que ele mede, nem sempre.
- **Quem recomenda** conhece o defeito e tem o direito de dizer "não sei".
- **Quem assina** responde pelo serviço depois da onda, e não só pelo projeto. Se a pessoa que aprova sai de cena no dia seguinte, a assinatura custa pouco.
- **Quem desempata** está escrito. Na política de exemplo do Google, a divergência sobre a conta ou sobre a ação vai para a diretoria de tecnologia [@politica2018]. O cargo importa menos do que haver um, só um, e conhecido antes.

Uma última pessoa costuma ser esquecida: o programa. Boa parte da comparação pode ser automática, e poupa a equipe de fazer estatística de madrugada. A automação decide bem o que é repetido. Uma migração tem meia dúzia de ondas, cada uma diferente. Nela, a máquina calcula e a pessoa assina.

## O que dizer quando o critério incomoda
O critério é testado em uma conversa, e não em uma planilha. Estas são frases para o momento em que alguém com mais cargo pede para subir. São sugestões da aula, na ordem em que costumam ser necessárias.

- **"É uma diferença de cem falhas."** Resposta: "Na melhor hipótese são 17 e na pior são 183, e a pior é a que eu preciso garantir. Vou mostrar o que faria a faixa encolher."
- **"A tendência é de melhora."** Resposta: "Pode ser. O que mediríamos na quinta-feira para confirmar, e o que faremos se não confirmar?"
- **"O concorrente já fez."** Resposta: "Qual era o limite dele, e quem mediu?" Quase sempre ninguém sabe, e a conversa volta para a casa.
- **"Eu assumo o risco."** Resposta: "Então vamos escrever: qual risco, por quanto tempo, e quem avisa as pessoas se ele acontecer. Trago a folha de exceção em dez minutos." Essa frase transforma pressão em decisão. Às vezes a pessoa assina, e é direito dela. Muitas vezes, ao ver a frase escrita, pede uma data para o diagnóstico, como Olavo fez.
- **"Vocês são contra o projeto."** Resposta: "Fui eu que propus as ondas. Quero chegar à de 100%, e o caminho passa por achar isto."

Repare no que nenhuma delas faz: discutir a competência de quem pede. O critério existe para que a discordância seja com a folha.

## A correção estava certa, e chegou na véspera
As frases acima servem contra uma pressão visível. Há um caso mais difícil: a medida estava **mesmo** errada, quem descobriu é honesta, e o conserto faz a onda passar.

Uma cooperativa fictícia de pescadores está trocando o leilão da madrugada por um sistema novo. Na segunda onda, a folha diz: avança se até 0,8% dos lotes forem contestados. A reunião é na quinta-feira. Na quarta, às 16h, a conta fecha em 99 contestações em 9.000 lotes: **1,1%**. Não passa.

Quirina, que mede, não acredita no número e vai ler as 99, uma por uma. Trinta e seis são repetidas: o mesmo comprador, o mesmo lote, segundos depois. Sem elas, são 63, ou **0,7%**. Passa.

### O que cada pessoa tinha a perder
**Quirina** achou um defeito real na contagem. Calar seria esconder um fato. Falar parecia truque, e ela sabia disso: a correção chegou dezoito horas antes da reunião, e no sentido que o chefe queria.

**Leandro**, o chefe do projeto, prometeu a onda antes da Semana Santa, a de maior venda. Quarenta barcos ainda leiloam no papel e esperam na fila com o peixe no gelo. Para eles, a cautela também estraga mercadoria.

**Dona Isolda**, que representa os compradores, assinou o 0,8% em janeiro. Ela não discute estatística. Quer saber se a regra que assinou ainda é a regra.

### A pergunta que Quirina fez a si mesma
Se a conta tivesse dado 0,7% de primeira, ela leria as contestações uma por uma? Não leria. A resposta não faz dela desonesta. Peter Ditto e David Lopez mostraram, em três experimentos, que as pessoas examinam com menos rigor a informação que confirma o que preferem, e pedem menos dela para concluir [@ditto1992]. O resultado ruim recebe uma auditoria. O bom, um aperto de mão.

O remédio é auditar os dois. Quirina aplicou a mesma limpeza à primeira onda, que tinha passado sem ninguém olhar.

| | Repetidas | Contestações | Lotes | Taxa assinada | Taxa limpa |
|---|---|---|---|---|---|
| Onda 1 | 2 | 24 | 3.000 | 0,8% | 0,73% |
| Onda 2 | 36 | 99 | 9.000 | 1,1% | 0,7% |

A taxa limpa quase não se mexeu, e isso favorece o avanço. A coluna das repetidas conta outra história. Elas foram de 2 em 24 para 36 em 99. Em cada mil lotes, multiplicaram-se por seis. **Por que alguém aperta duas vezes?** Porque a tela não respondeu. Na segunda onda, a confirmação demorava, e os compradores tentavam de novo. A sujeira da medida era o rastro de um defeito.

### Três respostas, e o peixe esperando
Leandro queria usar a taxa limpa: ela é a verdadeira, e a folha errou. Isolda queria a taxa assinada, sem conversa. Os dois tinham um bom argumento. Se a regra muda sempre que alguém acha um motivo justo na véspera, ela não protege ninguém, porque motivos justos sempre aparecem. E se ela nunca muda, a cooperativa passa a obedecer a um erro de contagem.

A saída usou a frase que já estava na folha do banco, linhas acima: mudança vale para a onda **seguinte** à próxima. Quirina levou os dois números, com a data em que cada um foi feito. Pela regra assinada, a onda de quinta não avança. A partir da outra, repetidas saem da taxa e ganham **linha própria, com limite próprio**. A lentidão da confirmação entra na fila de consertos de hoje; sem ela, ninguém aperta duas vezes, e até a regra antiga volta a medir direito.

O custo não é retórico. Os quarenta barcos passam a Semana Santa no papel, e Leandro liga para os mestres um por um. Se fosse o sistema antigo a cair, e não uma data, o caminho seria o da próxima seção: exceção assinada.

::: exercicio Uma regra para corrigir a régua
Escreva a cláusula que a folha da cooperativa não tinha: como corrigir uma medida que se descobre errada. Até cinco linhas. Ela precisa servir para uma correção que ajuda a passar e para uma que atrapalha.
:::
::: solucao
Uma versão: "Quem achar erro na medida avisa no mesmo dia, passe ou não passe a onda. A correção é aplicada a todas as ondas já medidas, e a folha mostra o número antigo e o novo lado a lado. Ela vale a partir da onda seguinte à próxima. O que a correção retira da conta ganha linha própria. Se a medida errada escondia dano a alguém, a onda para já, e esta espera não se aplica."

**Correção, de 0 a 5.** Vale nos dois sentidos (1). Reaplica ao passado (1). Mostra os dois números (1). Define a partir de quando vale, sem beneficiar a onda em curso (1). Trata como informação o que foi retirado, ou abre a porta para o dano escondido (1). "Correções serão avaliadas caso a caso" vale zero: é o que já havia.
:::

A medicina conhece o vício oposto, o de corrigir calado. Ben Goldacre e colegas compararam 67 ensaios clínicos de cinco revistas importantes com o que cada um tinha registrado antes. Em 58 havia diferença que merecia carta de correção, e cada artigo trazia, em média, 5,4 resultados que não avisava serem novos [@goldacre2019]. O estudo não diz que toda mudança é ruim. O que ele procura é a mudança **não declarada**. Dele e do anterior, lemos o resumo; nenhum trata de ondas.

**Um degrau acima.** Uma principal lê primeiro o que foi tirado da conta. E pergunta quantas correções do último ano ajudaram a passar e quantas atrapalharam; se todas ajudaram, o problema está em quem procura, e quando. A diretora da cooperativa anunciou a data da Semana Santa em assembleia, em dezembro, um mês antes de existir critério. A partir dali, a equipe só tinha motivo para auditar o número ruim. Foi ela quem escolheu, sem saber, o que seria examinado.

## A exceção existe, tem dono e deixa rastro
Uma regra sem saída nenhuma será desobedecida em segredo. O sistema antigo pode estar prestes a parar, e esperar ser mais perigoso que subir. A exceção legítima precisa de quatro coisas: quem pede assina; o motivo é um **risco maior**, e não uma data; ela vale para uma onda e tem prazo; e alguém de fora do projeto fica sabendo.

No Brasil, os bancos têm um motivo legal para esse rastro. A Resolução 4.557 do Conselho Monetário Nacional exige, da estrutura de gerenciamento de riscos, processos efetivos para rastrear e relatar a tempo as exceções às políticas e aos limites; controles para identificar **antes** os riscos de mudanças significativas em sistemas; e papéis documentados, inclusive os de prestadores de serviço [@cmn4557, art. 7º]. Lemos o texto em 29 de dezembro de 2026. A norma não fala em ondas nem em orçamento de erro, e aplicá-la a esta folha é leitura da aula. Confirme com a área de conformidade.

O melhor teste de saúde do critério é contar exceções. Nenhuma em dois anos pode ser sinal de limite frouxo, ou de exceção que ninguém registrou. Uma por onda quer dizer que o critério virou formulário.

# quebre
## Queensland, 2009: o critério mudou no meio da prova, e o projeto passou
A primeira passada mostrou um painel que aprovava por diluição. Os casos desta parte são de outro tipo. A medida estava certa, o critério existia, e alguma coisa aconteceu com ele no caminho.

O serviço público de saúde de Queensland, na Austrália, pagava cerca de 78 mil pessoas com um sistema de 1997, sem suporte do fabricante. O substituto entrou no ar em março de 2010, na sétima data marcada. Três meses depois, ainda havia gente sem receber, gente recebendo errado e ex-funcionários recebendo. Eram 35 mil problemas de pagamento encontrados até ali [@charette2010].

Os defeitos eram classificados em quatro graus. O grau 1 impedia o uso, o 2 era grave, o 3 pequeno e o 4 cosmético. A revista do instituto de engenharia IEEE reproduz o relatório da auditoria do estado sobre uma reunião de 9 de julho de 2009, no meio da terceira rodada de testes com usuários. O comitê do projeto fez duas coisas no mesmo dia:

1. Reviu a **definição** dos graus. Vários defeitos de grau 2 viraram grau 3.
2. Mudou o **critério de saída** da rodada seguinte: nenhum defeito de grau 1, e um plano de gestão para os de grau 2, 3 e 4.

O comitê achava que vários dos defeitos de grau 2 tinham contorno aceitável e não causariam pagamento errado. A auditoria concluiu que as mudanças tiveram efeito significativo em permitir que o projeto passasse no critério [@charette2010].

Repare que ninguém escondeu nada. Houve reunião, ata e justificativa. O critério foi "cumprido". O que se perdeu foi a função dele: ele devia dizer não, e quem ouviria o não foi quem o reescreveu. Compare com a folha da parte anterior e marque o que teria segurado a mudança: ela não poderia valer para a rodada em curso nem para a seguinte, e quem a aprovasse não seria o próprio projeto.

A decisão tinha um motivo sério, e a história fica injusta sem ele. O sistema antigo ameaçava falhar, e segundo o mesmo texto havia receio de que continuar com ele fosse mais arriscado que consertar o novo no ar. É um risco maior, e não uma data: um pedido de exceção legítimo. A saída honesta seria escrever "o critério **não** foi cumprido, e estamos indo assim mesmo, por este motivo, com esta proteção". A empresa contratada, por sua vez, sustentou que o projeto tinha sido um grande sucesso [@charette2010]. Cada lado tinha uma régua.

::: limite O que não conseguimos ler
O relatório da auditoria e o da comissão de inquérito de 2013 não abriram durante a preparação desta aula. O que está aqui vem de um artigo de 2010 que cita o primeiro. Os números finais de custo e de pessoas afetadas são maiores que os daquele momento, e não os repetimos por não ter lido a fonte.
:::

## TSB, 2018: quinze princípios, e três que não valeram
O caso do banco britânico está contado em [aula:bigbang], pelo lado da troca em um fim de semana, e em [aula:bancocanais], pelo lado de quem telefonou. Aqui interessa a papelada que autorizou o fim de semana. Ela era abundante.

O TSB montou em 2016 uma matriz de garantia, com perguntas e provas, para informar a decisão de ir ou não ir. O dossiê final tinha 972 páginas [@fca2022, p. 48-50]. O plano revisto trazia quinze princípios orientadores. O regulador narra o que houve com três deles [@fca2022, p. 43 e 51-53]:

- **Princípio 3**, poucas frentes em paralelo. Os testes de carga correram junto com outras frentes até abril.
- **Princípio 4**, um ciclo limpo de migração de dados depois que os testes de usuário estivessem estáveis. Não aconteceu.
- **Princípio 10**, uma fase própria de testes de regressão. Faltou tempo, e atividades parecidas foram espalhadas por outras frentes.

Em 10 de abril, onze dias antes da troca, a diretoria recebeu um resumo de quanto o programa tinha seguido os próprios princípios. Nenhuma das declarações de prontidão estava completa. Segundo o regulador, a diretoria não questionou especificamente os desvios nem o que as declarações incompletas significavam [@fca2022, p. 51]. Na reunião da decisão, oito funções "obrigatórias" ainda precisavam passar no teste ou ganhar um contorno [@fca2022, p. 52].

Três lições cabem na folha de qualquer equipe.

**Critério sem consequência é descrição.** Os princípios foram medidos, e o descumprimento foi relatado com franqueza. Só que nenhum deles dizia "sem isto, não vamos". O documento informou, e não impediu.

**O critério que chega no dia da decisão já não decide.** Se a última declaração fica pronta horas antes, ninguém tem tempo de agir sobre uma resposta ruim. Ponha uma data de fechamento das medidas **antes** da data da reunião, e combine que medida atrasada conta como ausente.

**Carta de intenção não é medida.** O fornecedor confirmou prontidão por escrito. O regulador observa que as cartas eram, em parte, promessas sobre o futuro, quase todas com ressalvas e tarefas em aberto [@fca2022, p. 8]. Na folha do Banco Alameda, "vai estar pronto" entra na coluna "sem medição".

O documento é de um regulador que aplicava multa, com o banco em acordo. O tom é de falha. Os fatos sobre datas e documentos merecem mais confiança do que os juízos sobre o que a diretoria deveria ter perguntado.

## CrowdStrike, 2024: não houve critério porque não houve etapa
Em 19 de julho de 2024, uma empresa de segurança enviou a computadores com Windows uma atualização de conteúdo com duas regras novas de detecção, e eles travaram. A análise publicada pela própria empresa lista seis achados. O sexto é o que nos importa: esse tipo de arquivo deveria ter **implantação em etapas**, com tempo de espera e coleta de medidas entre um anel e o próximo. A correção criou os anéis [@crowdstrike2024, p. 2 e 6].

A atualização era tratada como conteúdo, e não como programa novo, e seguia um caminho próprio. O equivalente em uma migração está em toda parte: a tabela de tarifas carregada fora da onda, a permissão ampliada para todos, a chave que muda o roteamento. Pergunte na reunião: **que mudanças desta semana não passam pelo critério, e quem decidiu que não passariam?**

## Parar cedo por entusiasmo também engana
Os três casos são de quem avançou sem ter o que mostrar. Existe o engano simétrico, de quem viu um resultado ótimo e encerrou a medição.

Dirk Bassler e colegas juntaram 91 ensaios clínicos interrompidos cedo por benefício e 424 ensaios sobre as mesmas 63 perguntas que não foram interrompidos. Nos interrompidos, o risco relativo era, em média, 0,71 do encontrado nos completos: o tratamento parecia bem melhor do que era. Em 62% das perguntas, os ensaios completos somados não mostraram benefício significativo. A diferença não dependeu de haver regra estatística de parada, e foi grande sobretudo nos ensaios interrompidos com menos de 500 eventos [@bassler2010].

Leia a última frase com calma, porque ela limita tudo o que esta aula disse sobre testes sequenciais. **A regra controla a chance de alarme falso. Ela não corrige o exagero de quem para no pico.** Se você encerra a medição no momento em que a diferença está mais bonita, a diferença que você guardou é maior que a verdadeira. Para a migração, isso tem uma consequência concreta. Quando o teste dispara com 16 falhas contra 4, use o disparo para **parar**, e não use a razão de 4 para 1 para prever o gasto da próxima onda. A previsão pede a medição completa.

## A conta impecável sobre o mundo errado
Mesmo com critério, hora e dono, quatro suposições silenciosas podem furar.

**Os pedidos não são independentes.** A mesma pessoa faz vinte pedidos, e a mesma peça derruba duzentos. A Uber testou a sua regra em dados reais de uma semana, com verificação a cada hora, e viu a taxa de alarme falso inflar quando os pedidos eram tratados como independentes. Consertou estimando a variação por grupos de usuários [@zhao2018, p. 4-5]. Se a sua equipe não pode fazer isso, conte **pessoas** e **episódios** em vez de pedidos.

**As pessoas da onda não são as próximas.** O guia da Microsoft avisa que o público de um anel costuma não representar o público geral [@xia2019, p. 4]. Quem entra na primeira onda do banco é, muitas vezes, funcionário. Funcionário não esquece a senha, não tem conta conjunta de 1994 e perdoa. A escolha é de [aula:coorte]; ao critério cabe escrever a frase "esta medida vale para este público".

**O calendário não é o mesmo.** Uma onda medida de terça a quinta não viu o quinto dia útil. Ver [aula:diascriticos].

**O sistema vigiado não é o único que falha.** O sistema novo divide banco de dados, rede e filas com o antigo. Se o novo sobrecarrega uma peça comum, os **dois** pioram juntos, e a comparação diz que está tudo igual. O Google recomenda usar também uma medida absoluta, e não só a diferença, por essa razão [@canario2018].

## O orçamento de erro, visto de fora
**Quase ninguém mediu se funciona.** A maior pesquisa que encontramos foi feita por um fornecedor interessado: 572 profissionais, em 2020. Só 46% disseram usar metas de serviço. Entre os que usam, 90% afirmam tomar alguma providência quando a meta falha [@mccoy2020, p. 26]. A pesquisa não pergunta se uma liberação foi de fato barrada. Procuramos um estudo comparando migrações com e sem critério escrito e não encontramos nesta busca.

**A regra escrita amolece onde encosta no produto.** O GitLab publica o próprio manual. Um trecho diz que, gasto o orçamento, o trabalho em novidades para até a confiabilidade voltar. O procedimento, na mesma página, é outro: o grupo que estourar por três meses seguidos entra na pauta de uma reunião [@gitlab2026]. Não é hipocrisia. É o que acontece quando um princípio encontra dezenas de equipes. A Schlumberger, no relatório citado acima, descreve o modo duro: gasto o orçamento, só correções por 30 dias [@mccoy2020, p. 70]. Escolha sabendo que os dois existem, e escreva o que você vai **mesmo** fazer.

**O orçamento trata pessoas como parcelas.** Setecentas falhas permitidas são setecentas vezes em que alguém ficará sem o serviço, por decisão nossa. A linguagem do gasto ajuda a decidir e anestesia. Dois antídotos cabem na folha: a linha das pessoas com falha repetida, e a linha que lista o que **não** entra em orçamento nenhum. Pagamento em dobro, dado de uma pessoa mostrado a outra e benefício não pago são exemplos. Para esses, o limite é zero, e a resposta é parar.

**As pessoas da onda não foram perguntadas.** Em um ensaio clínico, quem participa sabe e consente. Em uma liberação por etapas, a pessoa descobre que era da primeira onda quando o pagamento falha. As duas situações são diferentes, e a comparação não é uma acusação: trocar de sistema é manutenção de um serviço contratado, e ficar no antigo também tem risco. Ainda assim, três gestos são baratos. Avisar o que vai mudar e em que semana. Dar um caminho de atendimento que conheça a onda. E não pôr nas primeiras ondas quem mais perde com uma falha, como quem recebe benefício e não tem outra conta. O critério protege a média das pessoas. Esses gestos protegem cada uma.

**A meta vira alvo.** Se o bônus depende de avançar ondas, a classificação do que é "falha" vai se mover, como em Queensland. O mecanismo está em [aula:goodhart].

## Quando não usar um critério numérico
- **Quando a onda é pequena demais para medir.** Com vinte clientes, não há taxa. Ligue para os vinte.
- **Quando a mudança não tem volta.** Orçamento supõe que dá para parar. Depois do ponto sem retorno, a decisão é outra, e está em [aula:corte].
- **Quando o dano é raro e enorme.** A ausência de um evento de um em um milhão, em 100 mil pedidos, não diz nada. Aí valem a prova, a revisão e a sombra.
- **Quando ninguém vai obedecer.** Se a data é intocável, diga isso, e gaste a energia reduzindo o tamanho da onda e o tempo de volta. Um critério de fachada é pior que nenhum, porque dá a quem está de fora uma segurança que não existe.

# agora
## Exercícios, da multiplicação à demonstração
::: exercicio 1. A onda que cabe no pior caso
Depois da onda de 25%, a equipe corrigiu parte do defeito e repetiu a medição por 500 mil pedidos em cada lado: 200 falhas no novo e 100 no antigo. Restam 400 falhas no mês. Usando a ponta ruim da faixa, a onda de 50%, com 1 milhão de pedidos, pode subir? E uma queda total de três minutos, cabe junto?
:::

::: solucao
A diferença é 100, com incerteza de $1{,}96\sqrt{200+100} \approx 34$. A faixa vai de 66 a 134 em 500 mil. Para 1 milhão, de 132 a 268. A ponta ruim, 268, cabe em 400 e deixa 132.

Uma queda de três minutos, a cerca de 100 pedidos por minuto, gasta 300. A soma, 568, não cabe. Pelo gotejamento a onda sobe; com uma queda admitida, não sobe. A resposta completa pergunta o tempo de volta. Se a volta ensaiada leva um minuto, a queda custa uns 100, e a soma, 368, cabe.
:::

::: exercicio 2. O painel que ficou verde às 11h
Um colega escreve: "Às 11h o excesso estava em 1,8 por 10 mil, abaixo do limite de 2. Avançamos." A onda começou às 9h, com 4 mil pedidos por hora em cada lado. Que três perguntas você faz antes de comemorar?
:::

::: solucao
**A hora estava combinada?** Se 11h foi escolhida porque ficou verde, o resultado vale quase nada.

**Quantos pedidos?** Foram 8 mil em cada lado. Um excesso de 1,8 por 10 mil são uma ou duas falhas de diferença. A tabela da parte "Linha a linha" pede uns 62 mil por lado para sustentar o limite de 2.

**Quantas vezes o painel foi olhado, e o que mostrava antes?** Se às 9h30, às 10h e às 10h30 estava vermelho, a história completa é "três vermelhos e um verde", e foi contada só a última.
:::

::: exercicio 3. Doze alarmes
Um painel tem doze indicadores, cada um com 5% de alarme falso por onda. (a) Qual é a chance de um sistema saudável disparar ao menos um, se forem independentes? (b) Que régua cada um precisaria ter para que o total ficasse em 5%? (c) Se os mesmos doze forem usados como critérios de avanço, todos obrigatórios, é preciso corrigir?
:::

::: solucao
(a) $1 - 0{,}95^{12} \approx 46\%$. (b) Dividindo por doze, 0,42% em cada um; o limite da soma garante no máximo 5%, com ou sem independência. (c) Não, para o erro de avançar mal: pelo teorema da parte "Linha a linha", o risco continua em 5%. Corrija, porém, a expectativa. Se cada teste aprova um sistema bom com 80% de chance e eles são independentes, os doze juntos aprovam em $0{,}8^{12} \approx 7\%$. O sistema bom quase nunca passa. Ou se mede muito mais, ou se corta a lista.
:::

::: exercicio 4. A aposta com outra régua
Na aposta da parte "Veja acontecer", a equipe quer no máximo 1% de alarme falso. (a) Que saldo dispara o alarme? (b) Quantas falhas, em média, são necessárias para acusar o defeito de 7 para 2? (c) O que acontece se o defeito real for de 3 para 2 e a equipe continuar apostando em 7 para 2?
:::

::: solucao
(a) $1/0{,}01 = 100$. (b) Pelo cálculo de papel, $\ln 100 / 0{,}163 \approx 28$ falhas. Cinco vezes mais proteção custa umas dez falhas a mais, e não cinco vezes mais: o preço cresce com o logaritmo.

(c) Com 3 para 2, a falha cai no novo com chance 0,6. O ganho médio do logaritmo por falha é $0{,}6 \ln 1{,}556 + 0{,}4 \ln 0{,}444 = 0{,}265 - 0{,}324 = -0{,}059$. É negativo: o saldo tende a cair, e o defeito real quase nunca é acusado. A aposta agressiva demais perde dinheiro mesmo com a moeda viciada. A garantia contra alarme falso continua valendo, e a capacidade de achar o defeito some. Por isso se usam misturas de várias apostas.
:::

::: exercicio 5. Mais olhadas nunca reduzem a chance do verde indevido
Seja $V_k$ o evento "o painel está verde na olhada $k$". Mostre que a chance de verde em alguma das $K$ olhadas não diminui quando $K$ cresce, e que ela é pelo menos a maior das chances individuais. Diga o que isso implica para a frase "vamos olhar mais vezes, por segurança".
:::

::: solucao
O evento "verde em alguma das $K$" é $A_K = V_1 \cup \dots \cup V_K$. Como $A_K \subseteq A_{K+1}$, a chance de $A_{K+1}$ é maior ou igual à de $A_K$. Como cada $V_k \subseteq A_K$, a chance de $A_K$ é maior ou igual à de cada $V_k$, inclusive à maior delas.

Para o **avanço**, acrescentar olhadas em que o verde autoriza a subida só pode aumentar o risco. "Por segurança" está certo quando a olhada só pode **parar** a onda, e errado quando ela pode **liberar**. A frase precisa dizer para que serve a olhada.
:::

## Um caso de qualificação: a folha da onda de 50%
::: exercicio 6. Caso para prova de qualificação
**Os fatos.** A cooperativa de crédito Serra Clara, fictícia, tem 310 mil associados e migra a conta corrente em quatro ondas. O critério da terceira, de 20% para 50%, foi assinado em março. É 14 de outubro, e a reunião é amanhã.

1. Limite: excesso de falhas até 3 em 10 mil. Medido hoje: 2,1, com faixa de 0,9 a 3,3.
2. A hora combinada era ontem, às 18h. Ontem às 18h a medida era 2,9, com faixa de 1,5 a 4,3. A equipe pediu "mais um dia para o dado estabilizar".
3. Contas conferidas: 11 diferenças sem causa conhecida, somando 84 reais, todas em contas de associados rurais.
4. A volta foi ensaiada em julho, em 6 minutos. O limite é 5. Desde então houve três versões.
5. O contrato do sistema antigo acaba em 30 de novembro. Prorrogar custa 190 mil por mês.
6. A central de atendimento registrou 40 ligações sobre "comprovante que não abre", assunto que não existia. O painel não mostra falha.
7. Em agosto, o limite de excesso foi mudado de 2 para 3. A ata diz: "alinhado com a operação".
8. A diretora de tecnologia pede uma recomendação de uma página. O presidente já avisou o conselho que a onda sobe amanhã.

**A pergunta.** Avançar, esperar, ou outra coisa? Escreva a recomendação e diga o que a faria mudar.
:::

::: solucao
Não há resposta única. Há respostas que ignoram fatos.

**O que os fatos sustentam.** Pelo critério assinado, a onda **não** avança. Na hora combinada, a ponta ruim estava em 4,3, acima de 3. Hoje, ela continua acima, em 3,3. A volta não cumpre o limite e foi ensaiada em outra versão. Há diferenças sem causa.

**O que os fatos não sustentam.** Que "2,1 está abaixo de 3, então passou". O centro nunca foi o critério, ou, se era, a folha precisava dizer. O dia a mais também tem um vício: foi pedido depois de ver o resultado. Se ontem tivesse dado 2,1, ninguém pediria mais um dia.

**O que está escondido.** O fato 3 parece pequeno: 84 reais. As onze contas têm algo em comum, os associados rurais, e portanto são um defeito, e não ruído. Em uma onda de 50%, o grupo cresce. O fato 6 mostra uma falha que o painel não conta: a pessoa pagou e não consegue provar. O fato 7 é uma mudança de limite sem motivo escrito, no meio do programa, e o avanço de amanhã só entra em discussão por causa dela.

**Uma resposta defensável.** Manter 20%. Investigar as onze contas e o comprovante, com nome e data. Ensaiar a volta com a versão atual nesta semana. Medir de novo em sete dias, em hora fixa, com o limite de 3 e a regra da ponta ruim escritos. Pedir já a prorrogação de um mês: 190 mil compram a possibilidade de dizer não em novembro. Avisar o presidente **hoje**, com uma frase que ele possa levar ao conselho.

**Outra resposta defensável.** Avançar para 30%, e não para 50%, com exceção assinada, excluindo os associados rurais, se a volta for ensaiada amanhã de manhã em até 5 minutos. Protege o calendário e ensina algo. Exige que alguém com cargo assine a exceção e que o motivo escrito não seja a data.

**Uma resposta que não passa.** "Avançar, porque a tendência é de queda." Duas medidas não fazem uma tendência, e as duas faixas se sobrepõem.

**Critérios de correção.** Usou a ponta ruim da faixa? Notou que a hora foi trocada depois do resultado? Tratou as onze contas como padrão? Viu o defeito que o painel não mede? Achou a mudança de limite de agosto e pediu o motivo? Pôs preço na espera? Pensou em quem avisa o presidente, e quando? Disse o que mudaria a recomendação? Quem respondeu "não avança, o critério não foi cumprido" e parou aí acertou a conta e deixou a diretora sem saída.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever a hora de olhar no critério muda a decisão de quem avalia uma onda?

**Desenho.** Experimento com questionário. Cada participante recebe a mesma sequência de seis painéis, de hora em hora, de um sistema com defeito conhecido. Metade recebe um critério com hora e mínimo de pedidos; a outra metade, o mesmo limite sem hora. Pergunta-se em que momento a pessoa avançaria. A distribuição entre os grupos é por sorteio, e o plano de análise é registrado antes.

**Quem.** Profissionais que já aprovaram liberações, recrutados em comunidades de operação e desenvolvimento. Para perceber uma diferença de 35% para 15% na aprovação indevida, com 80% de chance, são necessárias cerca de 73 pessoas por grupo.

**Medida.** Proporção de aprovações indevidas e hora escolhida. Uma pergunta aberta: "o que fez você decidir?".

**Ameaças.** Painel de questionário não tem diretor esperando, e a pressão é parte do fenômeno. Participantes voluntários podem gostar mais de estatística. Uma segunda rodada pode acrescentar a pressão: "a data foi prometida".

**O que publicar.** Os painéis, as respostas sem identificação e o programa que gerou os dados. Um resultado sem diferença também interessa: diria que o problema está em outro lugar.

## Para segunda-feira: a folha em quarenta minutos
1. **Dez minutos.** Pegue a próxima liberação em etapas do seu time. Escreva as cinco partes do critério: medida, limite, hora, o que fazer sem medida, quem decide. Deixe em branco o que ninguém souber.
2. **Dez minutos.** Troque o centro pela ponta ruim. Se não houver faixa, calcule uma com a raiz da soma das duas contagens, vezes dois.
3. **Cinco minutos.** Some uma queda: pedidos por minuto, vezes o tempo de perceber e voltar.
4. **Cinco minutos.** Pergunte a quem atende os clientes o que apareceu de novo.
5. **Dez minutos.** Leia a folha em voz alta para quem vai querer avançar. Pergunte: "se der isto, você aceita esperar?". Se a resposta for não, você acabou de achar o verdadeiro critério, e é melhor descobrir hoje.

# lembrar
## O que está firme e o que é aposta
**Está firme**, porque foi demonstrado: repetir um teste de uso único infla o alarme falso; em um jogo justo, olhar sempre não dá vantagem; exigir que todos os critérios passem mantém o risco de avançar mal; cortar pela metade o excesso aceito quadruplica os pedidos necessários. As contas têm suposições, e a principal é a independência entre pedidos.

**Está documentado**, em casos lidos nesta aula: um critério de saída foi reescrito durante os testes, e o projeto passou; uma diretoria foi informada de que princípios não tinham sido cumpridos e seguiu; uma atualização foi a todos sem etapas. São três histórias de fracasso, escolhidas porque alguém as investigou. Não medem com que frequência isso acontece.

**É aposta**, inclusive nossa: que separar quem mede de quem assina melhora a decisão em uma migração; que uma onda de distância para mudar a regra é a distância certa; que a linha das pessoas com falha repetida muda o que a diretoria escolhe.

## Olhar sempre é pecado?
::: debate Três respostas, e em que cada uma tem razão
**Quem controla frequência de erro** diz que sim, se a régua não for ajustada. A garantia de 5% é sobre o procedimento, e o procedimento inclui a vontade de parar. Johari e colegas construíram uma medida que devolve a liberdade de olhar sem perder a garantia [@johari2022, p. 3-4].

**Quem usa a estatística bayesiana** responde que o que importa é a evidência na mesa, e não a intenção de quem coletou. Alex Deng e colegas, da Microsoft, demonstram que a razão entre as hipóteses mantém o significado mesmo com parada a qualquer hora, desde que a regra de parada seja adequada, e apontam usos ruins em que ela não é [@deng2016, p. 1 e 6].

**Rianne de Heide e Peter Grünwald** examinaram essa defesa e puseram uma condição: ela é sólida quando a crença inicial reflete o que se sabe. Com crenças iniciais padronizadas, escolhidas por conveniência, que são as mais usadas na prática, a proteção pode falhar, de quase nada a bastante [@deheide2021, p. 1-2].

Para a sala da onda, a nossa leitura é que os três concordam no que mais importa. Nenhum autoriza "avançar na primeira hora em que o painel ficar verde". Todos pedem que a regra de parar esteja escrita antes. A disputa sobra para casos em que as contas discordam, e uma migração com seis ondas raramente chega a esse refinamento.
:::

## Problemas em aberto
**Quanto custa a espera que o critério impõe?** Medimos bem as falhas causadas por avançar e mal o prejuízo de esperar. **Como investigar:** acompanhar programas de migração e registrar, em cada espera, dias, dinheiro e defeitos do sistema antigo no período. **Dado:** atas e registros de incidente. **Ameaça:** programas que esperaram demais podem ter sido cancelados e sumir da amostra.

**Que critérios são de fato obedecidos?** Temos descrições do que as empresas escrevem. Falta comparar o texto com a decisão. **Como investigar:** pedir a organizações públicas, por lei de acesso à informação, os critérios assinados e as atas das liberações de grandes sistemas, e classificar cada decisão em cumpriu, abriu exceção ou reescreveu. **Ameaça:** quem não registra parece obediente.

**Como somar evidências de ondas diferentes?** A onda de 5% e a de 25% medem públicos diferentes, e às vezes versões diferentes. Somar as contagens é tentador e pode estar errado. A apresentação do teste sequencial como aposta aponta um caminho, porque saldos de jogos sucessivos podem ser multiplicados. Falta mostrar que isso ajuda em migrações reais, com defeitos corrigidos no meio.

## O que faria esta aula mudar de conselho
Se um estudo com boa comparação mostrasse que equipes sem critério escrito, mas com volta em segundos, causam o mesmo dano e terminam antes, o conselho mudaria de "escreva o critério" para "encurte a volta". É plausível. Quando voltar custa quase nada, errar também custa pouco, e a folha pesa mais que o risco. Quase nenhuma migração de dados está nessa situação. Muitas publicações de tela estão.

## Se você guardar cinco frases
- O orçamento diz quanto dano cabe. O critério diz se você já sabe o bastante.
- Compare com o saldo a ponta ruim da previsão.
- Para parar, olhe sempre. Para avançar, olhe na hora marcada.
- A regra que muda durante a onda não é regra.
- Se alguém passar por cima, que seja por escrito, com nome, motivo e prazo.
