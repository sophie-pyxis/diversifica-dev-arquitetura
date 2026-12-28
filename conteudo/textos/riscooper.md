# ideia
## Um RTO é uma promessa, e cinco relógios disputam o nome dele
A primeira passada separou a meta da medida. Falta uma pergunta que decide auditorias: medida **de quê, até quando**? O mesmo ensaio pode produzir três números honestos, e cada área tende a levar o que a favorece.

O guia do NIST, o instituto de padrões dos Estados Unidos, separa duas durações que a conversa do dia a dia mistura [@nist34, p. 17]. O **tempo máximo tolerável de parada**, MTD na sigla em inglês, pertence ao processo de negócio: quanto tempo o pagamento de salários pode ficar parado antes que o dano seja inaceitável. O **RTO** pertence ao recurso técnico: quanto tempo o banco de dados pode ficar fora sem estourar o MTD. O RTO precisa ser menor, porque depois que a máquina volta ainda há trabalho. Transações represadas têm de ser processadas, saldos precisam ser conferidos.

O regulador britânico criou um terceiro termo, a **tolerância a impacto**: o nível máximo de interrupção tolerável de um serviço importante, medido em tempo e, quando couber, também em volume ou valor. RTO e RPO viram requisitos internos, escolhidos para que o serviço caiba na tolerância [@ss121, § 3.1, 3.6 e 3.14].

::: definicao Os cinco relógios, nesta aula
**Tolerância**: o ponto em que o dano às pessoas ou ao sistema deixa de ser aceitável. **MTD**: a tradução disso para um processo da casa. **RTO**: a meta de cada peça técnica. **Tempo medido**: o que o cronômetro marcou, em um cenário e uma data. **RPO**: quanto dado recente se aceita perder, contado em tempo; corre para trás, a partir da falha. Os quatro primeiros correm para a frente.
:::

A ordem entre eles é uma desigualdade que dá para conferir em uma reunião:

$$ \text{tempo medido} \le \text{RTO} < \text{RTO} + \text{trabalho depois da volta} \le \text{MTD} \le \text{tolerância} $$

A primeira desigualdade é um fato a provar. As outras são escolhas a justificar. O relatório do Banco Alameda, na primeira passada, provava uma escolha e calava sobre o fato. De onde sai cada escolha é assunto de [aula:bia]. Esta aula cuida do sinal de menor ou igual mais à esquerda.

## O ensaio de 340 minutos também pode ser de 300, 210 ou 150
O teste do saldo teve quatro etapas: perceber, 40 minutos; decidir, 90; restaurar, 150; conferir, 60. Quando o relógio começa?

| Regra de início e fim | Resultado do mesmo ensaio | Quem costuma preferir |
|---|---|---|
| Da falha até o serviço conferido | 340 minutos | quem ficou sem o serviço |
| Do alerta até o serviço conferido | 300 minutos | quem opera |
| Da decisão de acionar até o serviço conferido | 210 minutos | quem escreve o contrato de recuperação |
| Só a restauração | 150 minutos | quem vende a ferramenta |

A terceira linha não é invenção de fornecedor. Em uma dissertação da Universidade da Cidade do Cabo sobre um grupo financeiro sul-africano, o glossário define tempo de recuperação como o período **da declaração do desastre** até a volta das funções críticas [@beulen2010, p. 10]. Quem demora três horas para declarar pode cumprir uma meta de duas.

```svg alt="Barra de 340 minutos dividida em perceber 40, decidir 90, restaurar 150 e conferir 60. Abaixo, quatro chaves: da falha 340, do alerta 300, da decisão 210, só restaurar 150" legenda="A barra é um ensaio só. Cada linha embaixo é uma regra diferente de começo e fim. A meta de 120 não é cumprida por nenhuma delas, e a distância até ela muda com a regra."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14.0" y="40" width="41.8" height="36" fill="#2f5f9e"/><text x="34.88235294117647" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><rect x="57.8" y="40" width="96.5" height="36" fill="#54407a"/><text x="106.0" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">90</text><rect x="156.2" y="40" width="162.1" height="36" fill="#1f7a57"/><text x="237.29411764705884" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">150</text><rect x="320.4" y="40" width="63.6" height="36" fill="#7a5a12"/><text x="352.1764705882353" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">60</text><text x="42" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">perceber</text><text x="107.00000000000001" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">decidir</text><text x="238.29411764705884" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">restaurar</text><text x="353.1764705882353" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">conferir</text><path d="M14.0 112H386.0M14.0 106V118M386.0 106V118" stroke="#fb8b8b" stroke-width="3" fill="none"/><text x="200.00000000000003" y="134" font-size="16" text-anchor="middle" fill="#fb8b8b">da falha: 340</text><path d="M57.8 154H386.0M57.8 148V160M386.0 148V160" stroke="#facc15" stroke-width="3" fill="none"/><text x="221.8823529411765" y="176" font-size="16" text-anchor="middle" fill="#facc15">do alerta: 300</text><path d="M156.2 196H386.0M156.2 190V202M386.0 190V202" stroke="#6aaeff" stroke-width="3" fill="none"/><text x="271.11764705882354" y="218" font-size="16" text-anchor="middle" fill="#6aaeff">da decisão: 210</text><path d="M156.2 238H320.4M156.2 232V244M320.4 232V244" stroke="#34d399" stroke-width="3" fill="none"/><text x="238.29411764705884" y="260" font-size="16" text-anchor="middle" fill="#34d399">só restaurar: 150</text></svg>
```

Por isso a folha do teste precisa de uma linha que quase nunca aparece: o relógio começa quando **a pessoa perde o serviço** e para quando **ela o recebe de volta conferido**. Se o contrato do fornecedor usa outro começo, escreva os dois números e a diferença. Aqui, 130 minutos de perceber e decidir pertencem ao banco, e nenhum fornecedor vai devolvê-los.

## Risco pergunta "quanto pode custar"; resiliência pergunta "e quando acontecer?"
A palavra "resiliência" costuma entrar no lugar de "risco operacional" como se fosse um nome novo. São duas tradições, com perguntas diferentes, e o banco precisa das duas.

A tradição do **risco operacional** define uma família de perdas. No Brasil, é a possibilidade de perda por eventos externos ou por falha, deficiência ou inadequação de processos internos, pessoas ou sistemas. A norma lista oito tipos de evento, e dois deles são desta aula: a interrupção das atividades e a falha de tecnologia [@cmn4557, art. 32]. A pergunta é de seguro e de capital: com que frequência, com que tamanho, quanto reservar.

A tradição da **resiliência operacional** começa depois. O regulador britânico manda definir a tolerância supondo que a interrupção **vai** acontecer, sem considerar a causa nem a probabilidade [@ss121, § 3.5]. O Comitê de Basileia publicou princípios próprios em março de 2021, para fortalecer a capacidade dos bancos de suportar pandemias, ataques, falhas de tecnologia e desastres, e os apresentou junto da revisão dos princípios de risco operacional [@bcbs2021].

| | Risco operacional | Resiliência operacional |
|---|---|---|
| Pergunta | quanto podemos perder em um ano? | o serviço volta antes do dano? |
| Unidade | reais | tempo, pessoas, volume |
| Papel da probabilidade | central | posta de lado de propósito |
| Resposta típica | capital, seguro, controle | redundância, ensaio, plano |
| Ponto cego | o dano que não vira despesa | o gasto sem limite com o improvável |

A palavra tem ainda uma disputa interna. David Woods organizou os usos de "resiliência" na engenharia em quatro ideias: voltar ao que era depois do trauma; ser robusto; esticar sem quebrar quando a surpresa passa do limite previsto; e manter, ao longo do tempo, a capacidade de se adaptar [@woods2015]. O RTO mede a primeira. Um banco pode voltar depressa de tudo o que ensaiou e ser frágil diante do que não imaginou. Quando alguém disser "somos resilientes", pergunte em qual das quatro.

As duas tradições se corrigem. Quem só pensa em risco descarta o cenário raro porque "a probabilidade é baixa", e fica sem plano no dia em que ele chega. Quem só pensa em resiliência não tem critério para parar de gastar. A posição desta aula: use a tolerância para decidir **o que precisa voltar e quando**, e use a perda esperada para escolher **entre dois modos de chegar lá**.

## O Brasil tem prazo escrito para o sistema, e não para o banco
A Resolução 4.557 exige que os planos dos bancos tragam prazos **estimados** de reinício e recuperação, e não diz quais [@cmn4557, art. 20]. Para as infraestruturas do mercado financeiro, os sistemas em que os bancos liquidam uns com os outros, a regra tem números. A Resolução BCB 304 fixa disponibilidade mínima de 99,8%, ponto de recuperação igual a zero e tempo de recuperação de no máximo 30 minutos para sistemas de liquidação bruta em tempo real, ou duas horas para os outros [@bcb304, art. 94 a 96].

O padrão internacional que inspira a regra pede retomada em até duas horas, e acrescenta uma exigência que muita gente esquece: completar a liquidação **até o fim do dia**, mesmo em circunstâncias extremas [@pfmi2012, princípio 17]. São dois relógios. Um conta duração. O outro é um horário na parede. Uma parada de duas horas às dez da manhã e outra às cinco da tarde têm a mesma duração e consequências diferentes.

Faça a conta dos dois números brasileiros. Uma disponibilidade de 99,8% permite 17,5 horas de parada por ano. Com paradas de no máximo 30 minutos, caberiam 35 delas. As duas metas protegem de coisas diferentes: o RTO, do desastre; a disponibilidade, da repetição. Como a disponibilidade se mede é assunto de [aula:metricapix].

A norma de segurança cibernética chega mais perto do banco comum. Ela exige um **prazo estipulado** para reiniciar ou normalizar as atividades e os serviços relevantes de nuvem interrompidos, e permite que o Banco Central fixe prazos máximos [@cmn4893, art. 20 e 24]. Nas normas que lemos, não encontramos um máximo fixado para os bancos em geral.

Essa ausência de número é uma liberdade com um preço. O prazo é escolha da casa, e a casa terá de explicá-lo. "Escolhemos duas horas porque é o que se usa" explica pouco. "Escolhemos duas horas porque, na terceira, quem compra remédio no cartão fica sem o saldo e a fila do atendimento não acaba mais no mesmo dia" explica muito.

::: limite O que foi lido e quando
As normas brasileiras foram lidas no site do Banco Central em 28 de dezembro de 2026. A Resolução BCB 304 já trazia as mudanças da Resolução BCB 613, de 3 de dezembro de 2026. A Resolução 4.557 foi alterada em novembro de 2026 em outros artigos, que tratam de endividamento, e não no artigo 20. Nada aqui é aconselhamento jurídico. Quem decide pelo banco deve abrir o texto do dia e ouvir a área responsável.
:::

# imagine
## O que o simulado da escola acerta e o que ele esconde
**Onde acerta.** O papel não conhecia a porta trancada. A primeira função de um ensaio é encontrar portas, e só a segunda é medir minutos. Um simulado que dá nove minutos e revela a chave perdida vale mais que um de três minutos em que ninguém olhou a porta do fundo.

**Onde engana.** Na escola, sair é o fim. No banco, a saída é metade do caminho. É preciso **voltar** ao prédio original com os dados novos, e a volta costuma ter menos ensaio que a ida.

**O que esconde.** O simulado tem data marcada, professores avisados e nenhuma fumaça. Se a turma do segundo andar sabe que é às dez, os nove minutos são um piso. E quem usa cadeira de rodas aparece no tempo da turma ou é retirado antes, "para não atrapalhar"? Um tempo médio que não conta quem foi deixado de fora descreve outra escola.

# preveja
## Cinco intuições que falham quando o assunto é voltar
A previsão da primeira passada pedia uma divisão. As que seguem pedem desconfiança do próprio palpite. Tente responder antes de ler.

**"A equipe conhece o sistema, e a estimativa dela é boa."** Roger Buehler, Dale Griffin e Michael Ross estudaram a previsão de prazos em tarefas variadas. As pessoas subestimaram o próprio tempo e não o dos outros. Concentravam-se no roteiro de como a tarefa correria, e tratavam os atrasos passados como casos especiais. O otimismo desapareceu quando foram levadas a ligar a experiência passada à previsão [@buehler1994]. Eram estudos com tarefas do cotidiano, e não com bancos de dados. O remédio, porém, cabe em uma pergunta: "da última vez, quanto levou?".

**"Já passamos por três sustos e saímos bem. Estamos preparados."** Robin Dillon e Catherine Tinsley mostraram a participantes, entre eles pessoas da NASA, a história de um gerente cujas decisões terminavam em sucesso, em quase acidente ou em fracasso. O quase acidente recebeu nota parecida com a do sucesso. Em outros experimentos, saber de um quase acidente levou as pessoas a escolher a opção mais arriscada [@dillon2008]. Um susto sem dano pode ser lido como prova de força ou como aviso. A leitura confortável vem primeiro.

**"A decisão foi certa, afinal deu certo."** Julgar a decisão pelo resultado é um viés antigo na literatura, e ele resistiu a uma repetição séria. Sriraj Aiyer e colegas refizeram o experimento clássico com 692 pessoas, com método registrado antes da coleta. A mesma decisão médica recebeu nota bem menor quando terminava mal. O efeito apareceu até em quem declarava que o resultado não deveria contar [@aiyer2023, p. 1]. Depois de um incidente que acabou bem, a pergunta honesta é o que teria acontecido com meia hora a mais.

**"Cinco anos sem parar. O sistema é confiável."** O sistema de liquidação do Banco da Inglaterra teve 100% de disponibilidade nos cinco anos anteriores a outubro de 2014 [@deloitte2015, p. 9]. Em outubro de 2014, parou por cerca de nove horas. A próxima seção acompanha esse dia.

**"Temos um segundo ambiente. Se o primeiro cair, usamos o outro."** O Banco da Inglaterra também tinha. Passou o dia inteiro sem usá-lo.

## A pergunta comum por trás das cinco
Em todas, a pessoa responde sobre o **passado** quando a pergunta é sobre a **próxima vez**, ou responde sobre a **existência** de um recurso quando a pergunta é se ele funciona. O antídoto é trocar o verbo. No lugar de "temos", escreva "usamos em tal dia, em tal cenário, e levou tanto".

# rodar
## Seis da manhã, 20 de outubro de 2014: nove horas para voltar
O caso do Banco Alameda é inventado. Este aconteceu, e está documentado em um relatório independente encomendado pelo próprio Banco da Inglaterra à Deloitte [@deloitte2015]. O sistema se chama RTGS e liquida os pagamentos de alto valor em libras, da transação entre bancos à compra da casa. Naquele dia passariam por ele 289,3 bilhões de libras.

**06h00.** O sistema abre. Dois minutos depois, um alarme avisa que a liquidação parou. No fim de semana, a equipe tinha retirado um participante e incluído outro. A mudança parecia de rotina, e não era: a última retirada tinha sido em 2008 [@deloitte2015, p. 8, 12 e 23].

**07h23.** Um aviso segue por e-mail para três dirigentes. Os três estão fora do país, em outros fusos. Ninguém lê na hora [@deloitte2015, p. 13].

**07h32.** A causa está identificada. Em noventa minutos, a parte técnica mais difícil parece resolvida.

**08h31.** O primeiro dirigente fica sabendo e pergunta pelo sistema reserva. Respondem que ele leva de duas a duas horas e meia para assumir, e que o principal deve voltar antes, por volta das 11h30 [@deloitte2015, p. 42].

**10h30.** O plano de conserto fica pronto. A previsão é voltar às 12h30.

**12h43.** Termina a conferência das contas. A estimativa era de 60 a 90 minutos, e levou 165. Faltavam consultas prontas, e foi preciso escrevê-las, revisá-las e testá-las naquele dia [@deloitte2015, p. 38].

**14h20.** Uma reunião de dirigentes discute acionar o sistema reserva. O conserto está quase pronto. Decide-se esperar até 15h15.

**15h15.** O sistema volta. Às 18h, 99% dos pagamentos estão liquidados. Às 20h, todos [@deloitte2015, p. 6 e 12].

```svg alt="Linha do dia 20 de outubro de 2014, das 6 às 20 horas: vermelho até 15h15, verde de fila até 20h, com cinco pontos marcados" legenda="Leia a faixa de cima como o serviço: vermelho é parado, verde é esvaziando a fila. Os pontos coloridos na linha das horas são os momentos listados embaixo. O prazo das casas venceu antes da volta."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="24.0" y="24" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">parado, das 6h às 15h15</text><rect x="24.0" y="34" width="233.1" height="30" fill="#7f2f38"/><rect x="257.1" y="34" width="119.7" height="30" fill="#1f7a57"/><text x="316.95000000000005" y="55" font-size="16" text-anchor="middle" fill="#e6edf3">fila</text><path d="M24.0 78H376.8" stroke="#64748b" stroke-width="2"/><path d="M24.0 74V82" stroke="#64748b" stroke-width="2"/><text x="24.0" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><path d="M74.4 74V82" stroke="#64748b" stroke-width="2"/><text x="74.4" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><path d="M124.8 74V82" stroke="#64748b" stroke-width="2"/><text x="124.8" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M175.2 74V82" stroke="#64748b" stroke-width="2"/><text x="175.2" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><path d="M225.6 74V82" stroke="#64748b" stroke-width="2"/><text x="225.6" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><path d="M276.0 74V82" stroke="#64748b" stroke-width="2"/><text x="276.0" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">16</text><path d="M326.4 74V82" stroke="#64748b" stroke-width="2"/><text x="326.4" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><path d="M376.8 74V82" stroke="#64748b" stroke-width="2"/><text x="376.8" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><circle cx="62.6" cy="78" r="6" fill="#6aaeff"/><circle cx="32" cy="125" r="6" fill="#6aaeff"/><text x="48" y="130" font-size="16" text-anchor="start" fill="#e6edf3">7h32 causa achada</text><circle cx="137.4" cy="78" r="6" fill="#facc15"/><circle cx="32" cy="153" r="6" fill="#facc15"/><text x="48" y="158" font-size="16" text-anchor="start" fill="#e6edf3">10h30 plano: volta às 12h30</text><circle cx="200.4" cy="78" r="6" fill="#fb8b8b"/><circle cx="32" cy="181" r="6" fill="#fb8b8b"/><text x="48" y="186" font-size="16" text-anchor="start" fill="#e6edf3">13h hora das casas</text><circle cx="233.9" cy="78" r="6" fill="#c084fc"/><circle cx="32" cy="209" r="6" fill="#c084fc"/><text x="48" y="214" font-size="16" text-anchor="start" fill="#e6edf3">14h20 reserva? espera-se</text><circle cx="257.1" cy="78" r="6" fill="#34d399"/><circle cx="32" cy="237" r="6" fill="#34d399"/><text x="48" y="242" font-size="16" text-anchor="start" fill="#e6edf3">15h15 volta</text></svg>
```

O relatório concluiu que todos os pagamentos enviados foram liquidados no dia e que riscos maiores à estabilidade foram evitados [@deloitte2015, p. 8]. Também concluiu que o dano às pessoas foi considerável. Na Inglaterra, a compra de uma casa se completa com um pagamento desse sistema, em geral até as 13h [@deloitte2015, p. 42]. Com base em uma pesquisa com 157 respostas de escritórios de advocacia, sem pretensão de representar o país, o relatório estima que umas 700 vendas podem ter ficado para o dia seguinte ou depois [@deloitte2015, p. 6-7]. São famílias com a mudança no caminhão.

::: exemplo O relógio de 13h, que ninguém tinha pendurado
Se o reserva tivesse sido acionado às 8h31, assumiria por volta das 11h. O último minuto para acioná-lo e voltar antes das 13h era 10h30, a hora em que o plano de conserto ficou pronto e prometeu 12h30. Pelo relógio do fim do dia, havia tempo de sobra. Pelo relógio das casas, a escolha terminou ali. O dirigente máximo tinha pedido que alguém listasse os pontos de aperto do dia, e o das casas não chegou a ele [@deloitte2015, p. 14]. A conta do horário é da aula. Ela supõe que o reserva funcionaria com os dados daquele momento, o que ninguém sabia.
:::

## Quanto mais dura a parada, mais falta para ela acabar
Às 8h31, a volta era esperada para 11h30. Às 10h30, para 12h30. Depois, para 14h15 [@deloitte2015, p. 38 e 42]. Foi às 15h15. É tentador culpar o otimismo, e ele teve parte. Existe também uma razão estatística, que vale para equipes sem otimismo nenhum.

Pense em dois tipos de espera. No ponto de ônibus com horário fixo, cada minuto esperado aproxima o ônibus. Em um incidente, cada minuto sem solução é também uma **notícia**: os consertos rápidos já teriam funcionado. O caso que resta é dos difíceis.

::: teorema Em uma distribuição de cauda pesada, a espera restante cresce
Seja $T$ a duração de uma parada, com $\Pr[T > t] = (t_0/t)^{a}$ para $t \ge t_0$ e $a > 1$ (distribuição de Pareto). Para quem já esperou até $t \ge t_0$, o tempo médio que ainda falta é $t/(a-1)$. Ele cresce em proporção ao tempo já passado.
:::

::: demonstracao
Dado $T > t$, a chance de passar de $s > t$ é $(t_0/s)^a / (t_0/t)^a = (t/s)^a$. O tempo médio restante é a soma dessas chances além de $t$:

$$ \int_t^{\infty} \left(\frac{t}{s}\right)^{a} ds = t^{a} \cdot \frac{t^{1-a}}{a-1} = \frac{t}{a-1} $$

A integral existe porque $a > 1$. Com $a = 2$, quem já esperou uma hora espera, em média, mais uma. Quem esperou quatro espera mais quatro.
:::

Paradas reais têm essa forma? Štěpán Davidovič, do Google, reuniu incidentes públicos de três empresas de internet. Em todas, a maioria se resolve depressa, alguns se arrastam e um punhado é desastroso. As durações se aproximam de uma lognormal, com a ressalva dele de que não testou o ajuste [@davidovic2021, p. 6]. A lognormal tem cauda mais leve que a de Pareto, e ainda assim a espera restante cresce depois de certo ponto. O programa abaixo usa uma lognormal com a média de 146 minutos e o desvio-padrão de 316 minutos que ele publica para a Empresa A [@davidovic2021, p. 9]. A escolha da curva é nossa.

```python rodar
import random


def sortear(n):
    random.seed(7)
    return [random.lognormvariate(4.115, 1.318) for _ in range(n)]


def quanto_falta(duracoes, ja_passou):
    resto = [d - ja_passou for d in duracoes if d > ja_passou]
    return sum(resto) / len(resto)


paradas = sortear(60000)
for minuto in (0, 60, 120, 240):
    print(minuto, round(quanto_falta(paradas, minuto), -1))
```

No minuto zero, faltam em média 150 minutos. Passadas duas horas sem solução, faltam 260. Passadas quatro, 350.

```svg alt="Quatro barras que crescem: no início faltam 150 minutos, após 1 hora 200, após 2 horas 260, após 4 horas 350" legenda="Cada barra é o tempo médio que ainda falta para quem já esperou aquele tanto, no modelo da aula. Se o conserto estivesse sempre se aproximando do fim, as barras desceriam."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">minutos que ainda faltam, em média</text><rect x="24" y="146.0" width="66" height="66.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="57" y="138.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">150</text><text x="57" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">início</text><rect x="116" y="124.0" width="66" height="88.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="149" y="116.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">200</text><text x="149" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">1 h</text><rect x="208" y="97.6" width="66" height="114.4" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="241" y="89.6" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">260</text><text x="241" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">2 h</text><rect x="300" y="58.0" width="66" height="154.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="333" y="50.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">350</text><text x="333" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">4 h</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo de parada já passado</text></svg>
```

O Brasil tem um dado próprio, pequeno e real. O Banco Central publica cada indisponibilidade do SPI, o sistema que liquida o Pix, com início e fim em segundos. São 40 eventos entre fevereiro de 2021 e agosto de 2026, lidos em 28 de dezembro de 2026 [@dadosspi]. A conta abaixo é da aula.

| Parada que já passou de | Quantos dos 40 eventos | Média do que ainda faltava |
|---|---|---|
| 0 minuto | 40 | 11 minutos |
| 5 minutos | 14 | 21 minutos |
| 10 minutos | 9 | 27 minutos |
| 20 minutos | 6 | 28 minutos |

Metade dos eventos acabou em menos de quatro minutos. Quatro passaram de meia hora e somam mais da metade de todo o tempo parado: 31, 48, 73 e 85 minutos. Com nove ou seis casos nas últimas linhas, a média é frágil. A direção, porém, é a do teorema: passar dos dez minutos foi má notícia, e não sinal de que faltava pouco.

Isso muda uma regra de conduta. "Já estamos nisso há duas horas, deve faltar pouco" é a frase natural, e nesse modelo ela é falsa. A tradução prática cabe no plano: **o gatilho para trocar de ambiente é um horário marcado antes**, e não a sensação de que o conserto está no fim. No caso inglês, o relatório registra que não havia critério claro para acionar o reserva, e que os dirigentes se sentiram limitados para contestar o plano da equipe técnica [@deloitte2015, p. 57].

::: limite Onde o argumento não vale
Quando a etapa que falta é conhecida e cronometrada, como copiar um volume de dados a velocidade constante, a espera cai minuto a minuto. O argumento vale para a parte de **diagnóstico**. Por isso convém dar duas previsões separadas: uma para o que já se sabe fazer, outra para o que ainda não se entendeu.
:::

## A soma dos tempos típicos é otimista
O desafio da primeira passada soma quatro etapas e chega a 200 minutos. Suponha que cada número seja o tempo típico, aquele que metade dos ensaios não passa. O total de 200 também é típico? O programa sorteia ensaios em que cada etapa varia em torno do seu valor central. A variação é uma hipótese da aula: em cerca de dois terços das vezes, a etapa fica entre 0,6 e 1,6 vez o valor típico.

```python rodar
import random


def ensaio(etapas):
    return sum(m * random.lognormvariate(0, 0.5) for m in etapas)


def repetir(etapas, n):
    random.seed(3)
    return sorted(ensaio(etapas) for _ in range(n))


totais = repetir([40, 10, 90, 60], 40000)
dentro = sum(t <= 200 for t in totais) / len(totais)
print("em 200 minutos ou menos:", round(100 * dentro), "%")
print("metade dos dias ate:", round(totais[20000], -1))
print("19 em 20 dias ate:", round(totais[38000], -1))
```

A chance de caber em 200 é de 40%. O dia típico leva 220. Para prometer algo que se cumpra 19 vezes em 20, seria preciso escrever 360. A causa é a assimetria: uma etapa pode atrasar duas horas e não pode adiantar duas horas. Os atrasos não se compensam.

A frase que Olívia leva a Hugo ganha uma segunda linha: "A soma das etapas dá 200. Isso é um dia bom, e não um compromisso."

## Depois da volta, ainda há a fila
O sistema inglês voltou às 15h15, e a fila só acabou por volta das 18h. O serviço estava no ar e quem tinha enviado o pagamento de manhã continuava esperando. Esse trecho é o que separa o RTO do MTD, e dá para calculá-lo.

::: teorema A fila que a parada deixa
Pedidos chegam a uma taxa $\lambda$ e o sistema processa no máximo $\mu > \lambda$. Depois de uma parada de duração $d$, se nenhum pedido desiste, a fila leva $d\lambda/(\mu - \lambda)$ para acabar.
:::

::: demonstracao
Durante a parada acumulam-se $\lambda d$ pedidos. Na volta, a fila diminui a $\mu - \lambda$ por unidade de tempo, porque pedidos novos continuam chegando. O tempo é a divisão de um pelo outro.
:::

Se o sistema trabalha a 50% da capacidade, uma parada de duas horas deixa duas horas de fila. A 80%, deixa oito. A 90%, dezoito. O dano para a pessoa é a soma dos dois trechos. Um serviço apertado pode cumprir o RTO e estourar a tolerância no mesmo dia.

Duas consequências. A capacidade do ambiente reserva decide o tempo de fila, e um reserva com metade da força pode nunca zerá-la: se $\mu \le \lambda$, a fila cresce. E a ordem de atendimento importa. Naquela tarde, o banco pediu às instituições que passassem primeiro os pagamentos de casas [@deloitte2015, p. 41]. Foi uma boa decisão tomada às 15h. Ela podia estar escrita desde o ano anterior.

## Quatro testes bons provam menos do que parecem
O saldo teve três ensaios bem-sucedidos com um servidor caído. Quanto isso garante? Se cada ensaio tem uma chance $p$ de falhar, e os ensaios são independentes, a chance de $n$ passarem é $(1-p)^n$.

::: teorema O que se pode afirmar depois de $n$ sucessos e nenhuma falha
Com confiança de 95%, a chance de falha é no máximo $1 - 0{,}05^{1/n}$.
:::

::: demonstracao
Suponha que a chance real $p$ fosse maior que esse valor. Então $(1-p)^n < 0{,}05$. Ver $n$ sucessos seguidos seria um evento de menos de 5%. Rejeitamos esses valores de $p$ e ficamos com os demais.
:::

| Testes seguidos sem falha | A chance de falha ainda pode ser de até |
|---|---|
| 1 | 95% |
| 3 | 63% |
| 4 | 53% |
| 10 | 26% |
| 29 | 10% |
| 59 | 5% |

Leia a segunda linha. Três sucessos são compatíveis com um procedimento que falha em mais da metade das vezes. Isso não quer dizer que ele falhe. Quer dizer que o teste, sozinho, não exclui a hipótese.

Nenhum banco fará 59 ensaios de perda do prédio. A saída tem duas partes. A primeira é **aumentar a informação de cada ensaio**: medir por etapa, variar o cenário, trocar as pessoas. Um ensaio que passa e mostra a etapa de conferência crescendo de 40 para 60 minutos ensina mais que um "aprovado". A segunda é usar no dia a dia o caminho de emergência, e deixar que a rotina faça o papel de teste. A seção "Linha a linha" mostra quem conseguiu.

# linhas
## O artigo 20 tem quatro verbos, e cada um pede uma prova diferente
A parte da Resolução 4.557 que trata de continuidade cabe em uma página [@cmn4557, art. 20]. Leia-a como quem vai ser perguntado.

| O que a norma manda | O que costuma ser mostrado | O que provaria |
|---|---|---|
| **identificar** os processos críticos e avaliar os efeitos da interrupção | planilha com notas de 1 a 5 | a frase de dano por hora, assinada por quem atende o público |
| ter **estratégias** para assegurar a continuidade e limitar perdas | diagrama com dois ambientes | a lista do que os dois ambientes compartilham |
| ter planos com prazos **estimados** de reinício e recuperação, e ações de comunicação | coluna de RTO | de onde saiu cada estimativa, e quando foi medida |
| fazer **testes e revisões** com periodicidade adequada | ata de reunião | cronômetro por etapa, cenário, participantes, defeitos achados e fechados |

Dois parágrafos curtos completam o artigo. A política deve considerar os serviços de terceiros, quando relevantes. E os relatórios gerenciais devem **incluir os resultados** dos testes e das revisões. O segundo é o que torna insuficiente a frase "os três serviços têm meta definida". A norma não manda informar que houve teste. Manda informar o que ele deu.

O artigo 33 acrescenta duas exigências ligadas a esta aula: a tecnologia precisa ser robusta em circunstâncias normais **e em períodos de estresse**, e cada perda operacional relevante pede análise da causa raiz, feita em tempo [@cmn4557, art. 33]. A palavra "adequada", ao lado de "periodicidade", fica sem número. A leitura desta aula é que o prazo certo depende da velocidade com que o sistema muda. Um serviço alterado toda semana e testado uma vez por ano passa a maior parte do ano sem prova.

## Uma escada de evidência, do papel ao dia comum
"Testamos" pode significar cinco coisas. O guia do NIST distingue o exercício de mesa, que é conversa e não aciona equipamento nenhum, do exercício funcional, em que as pessoas executam as tarefas em ambiente simulado. Para sistemas de baixo impacto, ele aceita a mesa. Para os de impacto moderado, pede o funcional [@nist34, p. 29-30]. A escada abaixo estende essa ideia e é da aula.

```svg alt="Escada de cinco degraus, de baixo para cima: plano escrito, mesa, restaurar a cópia, trocar e voltar, uso de rotina" legenda="Suba de baixo para cima. Cada degrau prova o que os de baixo não provam, e custa mais. Os dois primeiros são úteis e não medem nenhum minuto."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="14" y="206" width="372" height="40" rx="4" fill="#3b4a5c"/><text x="26" y="232" font-size="16" text-anchor="start" fill="#e6edf3">1. plano escrito</text><rect x="58" y="162" width="328" height="40" rx="4" fill="#2f5f9e"/><text x="70" y="188" font-size="16" text-anchor="start" fill="#e6edf3">2. mesa, conversa</text><rect x="102" y="118" width="284" height="40" rx="4" fill="#54407a"/><text x="114" y="144" font-size="16" text-anchor="start" fill="#e6edf3">3. restaurar a cópia</text><rect x="146" y="74" width="240" height="40" rx="4" fill="#7a5a12"/><text x="158" y="100" font-size="16" text-anchor="start" fill="#e6edf3">4. trocar e voltar</text><rect x="190" y="30" width="196" height="40" rx="4" fill="#1f7a57"/><text x="202" y="56" font-size="16" text-anchor="start" fill="#e6edf3">5. uso de rotina</text><text x="14" y="26" font-size="15" text-anchor="start" fill="#facc15">só do 3 em diante</text><text x="14" y="46" font-size="15" text-anchor="start" fill="#facc15">há minutos medidos</text></svg>
```

| Degrau | O que prova | O que não prova |
|---|---|---|
| 1. Plano escrito | alguém pensou no assunto | tudo o mais |
| 2. Exercício de mesa | quem decide, quem liga, o que falta no plano | nenhum minuto |
| 3. Restauração isolada | a cópia abre, e em quanto tempo | que o serviço funciona com ela |
| 4. Troca completa, com volta | as etapas, a carga, o caminho de ida e de volta | que funciona sem aviso |
| 5. Uso de rotina | que funciona nesta semana | o cenário que ninguém imaginou |

O regulador britânico empurra os bancos para cima dessa escada. Ele diz que os testes deveriam evoluir do julgamento em volta de uma mesa para formas que produzam dado empírico, como troca de ambiente, simulação e lições de casos reais [@fca2024].

O quinto degrau existe. Kaushik Veeraraghavan e colegas descrevem o sistema com que o Facebook esvazia um centro de dados inteiro e manda o tráfego para os outros. Os testes usam tráfego real, e a empresa os repete como rotina. Todo o tráfego das pessoas sai de qualquer centro de dados em menos de 40 minutos, e o mecanismo já tinha sido usado em mais de cem incidentes [@maelstrom2018, p. 373 e 375]. O motivo que eles dão interessa a qualquer banco: antes dos testes regulares, a mitigação atrasava porque as ferramentas tinham **atrofiado**. O programa, a configuração e as peças compartilhadas mudavam, e o plano não [@maelstrom2018, p. 385].

::: limite O que não se transporta
Quem escreve são funcionários da empresa, sobre a própria ferramenta. E o serviço deles tolera uma foto que demora a aparecer. Um banco lida com saldos, em que uma resposta errada é pior que nenhuma. O que se leva é o princípio: um procedimento que só roda no desastre envelhece sem avisar.
:::

## Dois ambientes contam como um quando dividem a peça que quebra
A folha de arquitetura mostra dois retângulos. A pergunta útil é o que há **entre** eles. Haryadi Gunawi e colegas reuniram 597 paradas de 32 serviços de internet, de 2009 a 2015, a partir de notícias e relatórios públicos. Eles queriam saber por que serviços cheios de redundância ainda param. A resposta é que a redundância só funciona se a corrente inteira funcionar: detectar a falha, trocar sem erro e ter do outro lado algo que preste. Houve casos em que cada um dos três elos quebrou [@gunawi2016, p. 5]. Às vezes o mesmo defeito derrubou as cópias, porque todas rodavam o mesmo programa [@gunawi2016, p. 6]. A fonte tem um limite declarado: 355 das 597 causas são desconhecidas, e só aparece o que virou notícia.

Uma conta mostra o peso do que é comum. Suponha que cada ambiente esteja indisponível em 5% dos momentos em que se precisa dele, e que uma fração $\beta$ dessas falhas venha de causa comum. A chance de os dois faltarem juntos é aproximadamente $\beta q + ((1-\beta)q)^2$, com $q = 0{,}05$.

| Parte das falhas com causa comum | Chance de os dois faltarem |
|---|---|
| nenhuma | 0,25% |
| 5% | 0,48% |
| 10% | 0,70% |
| 30% | 1,6% |

Com 10% de causa comum, a chance de ficar sem nenhum quase triplica em relação ao prometido. A fórmula supõe que as falhas próprias são independentes entre si, e é a hipótese mais otimista da tabela.

O caso inglês dá um exemplo desconfortável. O relatório aponta três defeitos no programa. Eles entraram com duas mudanças de função, e **uma delas era a que ligava o sistema principal ao reserva** [@deloitte2015, p. 8 e 10]. A proteção aumentou a complexidade do que deveria proteger. Isso não é um argumento contra o segundo ambiente. É um argumento para testar o primeiro de novo depois de instalá-lo.

Para conferir a independência, percorra esta lista com quem opera. Uma resposta "o mesmo" não condena o desenho. Ela diz qual cenário o segundo ambiente **não** cobre.

1. **Energia e rede.** O mesmo fornecedor, a mesma rua, o mesmo cabo?
2. **Endereço e acesso.** Quem está dentro do segundo ambiente entra com qual senha, guardada onde? O serviço de senhas cai junto?
3. **Programa.** A mesma versão, atualizada na mesma noite? Então o defeito novo chega aos dois.
4. **Dado.** A cópia instantânea recebe também o erro instantâneo?
5. **Fornecedor.** Dois contratos com a mesma empresa por trás?
6. **Pessoas.** A equipe da troca é a mesma que está consertando? Só uma pessoa sabe fazer? O risco está em [aula:pessoachave].
7. **Decisão.** Quem autoriza está acordado, no mesmo fuso, com o telefone ligado?

O item 7 parece menor. Em 2014, os três destinatários do primeiro aviso estavam viajando.

## A ida foi ensaiada; a volta decide se alguém vai
Por que o Banco da Inglaterra não acionou o reserva? O relatório lista as barreiras. Havia receio de só poder voltar ao sistema principal no fim de semana. O reserva tinha menos funções e menos proteção própria, e ficaria assim por dias. A equipe o via como último recurso, pensado para a perda total do sistema, e não para dúvida sobre os dados. Não havia critério escrito para acioná-lo [@deloitte2015, p. 16 e 56-57].

A volta é onde o próprio documento vacila. Em uma página, a troca de volta no meio da semana aparece como documentada e testada com regularidade [@deloitte2015, p. 24]. Em outra, como nunca testada, embora no teste leve cerca de duas horas [@deloitte2015, p. 56]. O que as duas concordam em dizer é que se temia um erro manual durante a noite. Um relatório público e cuidadoso não consegue afirmar com uma voz só se a volta tinha sido provada. Quem escreve o próximo plano deveria começar por aí.

A lição tem forma de regra: **um reserva sem volta ensaiada é uma porta que ninguém quer atravessar**. Ela ficará aberta no diagrama e fechada no dia. Quem pede dinheiro para o segundo ambiente deve pedir, na mesma folha, o ensaio da volta, e medi-lo com o mesmo relógio.

O relatório conclui que consertar foi a decisão certa naquele dia, dadas as limitações, e que acionar o reserva cedo poderia ter reduzido o dano às pessoas [@deloitte2015, p. 17]. As duas frases convivem. A decisão foi razoável **com as opções que existiam**. O problema foi construído antes, quando se aceitou uma opção que ninguém usaria.

## Cópia instantânea protege do incêndio e copia o erro
A decisão do Banco Alameda, na primeira passada, foi manter o saldo em uma cópia sempre atualizada. O RPO vai a quase zero, e a regra das infraestruturas exige exatamente zero [@bcb304, art. 95]. Convém saber de que isso protege.

| O que aconteceu | Cópia instantânea | Cópia de ontem, isolada |
|---|---|---|
| O prédio pegou fogo | perde quase nada | perde até um dia |
| Um programa gravou saldos errados às 10h | os dois lados estão errados | volta ao estado de ontem |
| Alguém invadiu e cifrou os dados | cifra também a cópia, se houver acesso | sobrevive, se estiver mesmo isolada |
| Não se sabe se os dados estão certos | não ajuda a saber | serve de comparação |

A quarta linha é a de outubro de 2014. O sistema não tinha perdido dados. As pessoas tinham perdido a **certeza** sobre eles, e a conferência consumiu a maior parte da manhã. O manual de contingência cobria a perda súbita de infraestrutura e não cobria a perda de integridade. Por isso ninguém o usou [@deloitte2015, p. 57].

O regulador britânico admite que, às vezes, manter o serviço no ar com dados duvidosos faz mais mal que suspendê-lo [@ss121, § 3.15]. Isso põe um limite no RTO. Uma volta em 20 minutos com saldo errado não cumpriu a meta: trocou uma falta por uma mentira. A etapa "conferir", que parece desperdício nos 340 minutos, é o que separa as duas coisas. O caminho para encurtá-la é deixar as consultas prontas e testadas, que foi o que faltou no caso inglês.

## Quanto vale encurtar a parada depende de quem já encurtou
Hugo perguntou quanto custa resolver o saldo. A pergunta irmã é quanto vale. Um modelo pequeno ajuda, desde que seja tratado como conversa, e não como resposta. Os números são inventados.

O banco tem duas propostas. A **A** é a do desafio da primeira passada: combinar quem decide e restaurar em paralelo, de 340 para 200 minutos, por R\$ 0,3 milhão ao ano. A **B** é a cópia sempre atualizada, de 340 para 120, por R\$ 3 milhões ao ano. Quanto dano faz cada hora? Aqui estão duas hipóteses. Na primeira, R\$ 4 milhões por hora, sempre. Na segunda, R\$ 1 milhão por hora até a segunda hora e R\$ 8 milhões por hora depois, porque a tolerância foi estourada.

A tabela mostra a chance anual de perda do prédio a partir da qual cada gasto se paga: o custo anual dividido pelo dano evitado em um evento.

| Comparação | Dano constante | Dano que explode após 2 horas |
|---|---|---|
| A contra não fazer nada | 3,2% | 1,6% |
| B contra não fazer nada | 20,5% | 10,2% |
| B contra A já feita | 50,6% | 25,3% |

A terceira linha é a que falta em quase toda apresentação. Comparada com o vazio, a B parece razoável. Comparada com a A, que é barata, ela precisa de um desastre a cada dois a quatro anos para se pagar. Isso não condena a B. Mostra que **o dinheiro, sozinho, não a justifica**. O que a justifica é a tolerância: se 200 minutos sem saldo são inaceitáveis para as pessoas, a escolha deixa de ser entre custos e passa a ser entre modos de cumprir um limite.

O modelo tem três fraquezas declaradas. A chance de perder o prédio é um palpite. O dano por hora também é, e a forma dele muda o resultado pela metade. E a conta supõe que a B funciona quando chamada, o que só um ensaio diz. Quem apresenta uma única célula dessa tabela escolheu a conclusão antes. Leve a tabela inteira.

## A parada que vira capital, e a que não aparece na conta
Bancos maiores guardam capital contra perda operacional por uma fórmula. Ela combina o tamanho do negócio com a média anual de perdas dos últimos dez anos, multiplicada por seis. Só entram eventos de R\$ 500 mil ou mais, já descontado o recuperado, pela data em que a despesa foi contabilizada [@bcb356, art. 3º, 4º, 10 e 11]. O programa calcula o efeito de uma parada que custou R\$ 100 milhões em um banco fictício, com indicador de negócios de R\$ 20 bilhões e perdas estáveis de R\$ 475 milhões por ano. Os valores estão em milhões de reais.

```python rodar
import math


def capital(bi, perdas):
    bic = 0.12 * 5000 + 0.15 * (bi - 5000)
    lc = 6 * sum(perdas) / 10
    ilm = math.log(math.e - 1 + (lc / bic) ** 0.8)
    return bic * ilm


calmo = [475] * 10
com_parada = [475] * 9 + [575]
antes = capital(20000, calmo)
depois = capital(20000, com_parada)
print(round(antes), round(depois), round(depois - antes, 1))
```

O capital exigido sobe R\$ 17,6 milhões, e a marca fica dez anos na média. Capital não é dinheiro perdido: é dinheiro do acionista que fica preso. Se ele custa 15% ao ano, são R\$ 2,6 milhões por ano. A relação entre capital e resultado está em [aula:bancocapital].

Olhe o que **não** entrou. Quem desistiu de comprar. A receita que deixou de existir, que não é despesa. As horas de quem ficou na fila. A pessoa que mudou de banco em silêncio. E toda parada que custou menos de R\$ 500 mil em despesa, mesmo que tenha deixado um milhão de pessoas sem saldo. A fórmula mede bem o que foi feita para medir, a perda contábil do banco. Usá-la para justificar o segundo ambiente do saldo daria um número pequeno e uma conclusão errada.

A regra tem uma trava que vale conhecer. O Banco Central pode elevar o multiplicador quando o capital não combina com os riscos, e cita como possível sinal um requerimento menor que a pior perda anual da década [@bcb356, art. 14]. É o supervisor lembrando que a média esconde o pior ano, a mesma lição dos quatro testes da primeira passada.

# quebre
## Os testes de um grupo sul-africano acharam os mesmos defeitos dois anos seguidos
A média que esconde o pior caso é um erro de leitura. Existe um erro mais comum e mais caro: ler direito e não mudar nada.

Ilse van Beulen analisou sete ensaios de recuperação de um grande grupo financeiro da África do Sul, feitos em 2009 e 2010, e ouviu 38 das 59 pessoas envolvidas [@beulen2010, p. 63 e 66]. A empresa tinha comitê, política, dois ensaios anuais no centro remoto e outros dois na sede. No papel, um exemplo. O que ela encontrou:

- A grande maioria dos problemas registrados **se repetiu** de um ano para o outro, e 2010 foi pior que 2009 em várias áreas [@beulen2010, p. 63].
- Uma semana antes do ensaio havia uma janela para testar com calma. Das 62 áreas de aplicação, **2** a usaram [@beulen2010, p. 66].
- Uma das falhas repetidas era o arquivo de senhas, que não era restaurado no centro remoto. Ninguém conseguia entrar [@beulen2010, p. 65].
- A prontidão parecia alta porque era medida pela disponibilidade das máquinas, e não pela criticidade das aplicações [@beulen2010, p. 46].
- Em 2011, a ideia de desligar de verdade um dos centros de dados da sede foi considerada inviável: o outro não aguentaria a troca completa [@beulen2010, p. 12-13].

A autora trabalha com a hipótese de que um problema novo é sinal de aprendizado e um problema repetido é sinal de que nada foi feito [@beulen2010, p. 64]. É um indicador barato, e serve ao Banco Alameda. Ao lado do tempo de cada ensaio, escreva **quantos defeitos já tinham aparecido no anterior**.

O estudo é de uma empresa só, feito por alguém de dentro, com uma pergunta que nasceu do incômodo com os próprios testes. Não dá para dizer que outras são assim. Dá para perguntar se a sua é.

## RBS, 2012: a volta foi testada, com outra versão
Em junho de 2012, o grupo britânico RBS atualizou o programa que organiza o processamento noturno das contas de dois bancos. Na noite de segunda, 18, apareceram anomalias. Na terça, a equipe fez o que todo manual recomenda: **desfez a mudança**. Foi desfazê-la que causou o desastre. A versão instalada tinha uma correção que a tornava incompatível com a anterior, e ninguém sabia. Muitas tarefas não apareceram nas filas e o atraso de um dia caiu sobre o seguinte [@fcarbs2014, p. 7-8].

Ao menos 6,5 milhões de clientes foram afetados. Em dois dos bancos, a maior parte dos sistemas normalizou em cerca de uma semana. No terceiro, em três. Houve salário que não saiu, juro cobrado errado e gente sem dinheiro em outro país [@fcarbs2014, p. 2]. O texto é do regulador que aplicou a multa, e o banco aceitou o acordo.

O detalhe que importa para esta aula está na página 13. A equipe **tinha testado a volta**. Testou com a versão 2, e instalou a 2A. Testou também sem um volume de dados parecido com o real. O carimbo "volta testada" era verdadeiro e não valia para o que estava no ar.

Há mais dois. A auditoria interna tinha examinado esse processo em 2010 e anotado que não era possível testar os controles por completo, por falta de registro das voltas anteriores. A observação não chegou ao relatório final [@fcarbs2014, p. 15]. E a política do grupo se concentrava em recuperar prédios e centros de dados depois de incêndio, enchente e falta de energia, eventos raros, com pouca atenção a falhas de programa, mais prováveis e igualmente destrutivas [@fcarbs2014, p. 18].

Esse último ponto é uma crítica à própria primeira passada desta aula. Ela põe a perda do prédio como o caso "para o qual o plano existe". É um dos casos. O dia comum em que uma atualização dá errado acontece muito mais, e merece uma linha própria na folha, com a sua meta e o seu tempo medido.

## Mais da metade das organizações federais não testava a restauração
O Tribunal de Contas da União perguntou a 422 organizações públicas brasileiras como cuidavam das cópias de segurança, em um questionário aberto no fim de outubro de 2020. Responderam 410 [@tcu2021]. Os números cabem em uma escada:

| Pergunta | Resposta |
|---|---|
| Entre as que tratam bases de dados, quantas fazem cópia completa periódica? | 99,2% (373 de 376) |
| Quantas **não** fazem nenhum teste de restauração? | 52,7% (216 de 410) |
| Entre as que dizem testar, quantas não documentam? | 59,8% (116 de 194) |
| Quantas não têm cópia fora do alcance remoto? | 60,2% (247 de 410) |

Quase todas tinham a cópia. Menos da metade sabia dizer se ela abria. O relatório traz ainda um detalhe que interessa a quem faz questionário: parte das que afirmaram testar respondeu, na pergunta seguinte, que na verdade não testava. Foram 11 quanto à base de dados e 11 quanto ao sistema [@tcurelatorio2021, p. 16]. A palavra "sim" é barata. A data do último teste, com o tempo ao lado, custa mais a inventar.

São respostas das próprias organizações, de alguns anos atrás, e o conjunto é do setor público, e não de bancos. O retrato serve de aviso, e não de média do setor bancário.

Na Universidade de Brasília, Cristiano Morais estudou o sistema de processos eletrônicos e ouviu da equipe técnica uma resposta que muita empresa daria: existem procedimentos de restauração, e não existe um plano de continuidade ligado ao serviço [@moraisunb2022, p. 54]. A técnica existe. Falta quem diga em que ordem, em quanto tempo e quem avisa.

## O que se sabe, e não se sabe, sobre o efeito dos ensaios
Seria estranho cobrar prova dos sistemas e não dos ensaios. Eles funcionam?

A pesquisa mais organizada vem da saúde. Elena Skryabina e colegas revisaram 86 estudos sobre exercícios de emergência. Encontraram melhora de conhecimento, confiança e clareza de papéis logo depois do exercício, e o benefício organizacional mais citado foi achar falhas nos planos. Se isso dura, e se melhora a resposta a uma emergência real, não ficou claro: a evidência de longo prazo é muito limitada [@skryabina2017]. Sara Waring e colegas olharam só os exercícios em escala real, em 31 estudos desde 2000. Encontraram ganhos parecidos e apontaram o que os favorece: realismo, tempo suficiente para corrigir e repetir, preparação e uma conversa final ligada aos objetivos [@waring2024].

A ciência política é menos generosa. Allan McConnell e Lynn Drennan argumentam que preparar-se para crises esbarra em quatro dificuldades. Uma delas é que treinos caros costumam produzir uma prontidão **simbólica**, que não reflete a realidade da operação [@mcconnell2006].

As duas literaturas não se contradizem. Uma mediu o que as pessoas aprendem. A outra observou o que as instituições fazem com isso. Juntas, sugerem uma leitura que é da aula: o ensaio vale pelo **defeito que ele encontra e que alguém conserta**. O sentimento de estar pronto é um efeito colateral, e pode ser o pior deles, como no caso dos quase acidentes.

::: debate Vale a pena desligar de verdade?
**A favor.** Só o teste real mostra a carga, as dependências esquecidas e o tempo da volta. Quem nunca desligou não sabe.

**Contra.** O teste pode causar a parada que queria evitar. Em um sistema de pagamentos, o dano recai sobre gente que não consentiu em participar do experimento.

**O que decide.** O tamanho do pedaço. Comece com um grupo pequeno de clientes, em horário calmo, com volta pronta e aviso. Se a organização não se sente capaz de desligar 1% com hora marcada, ela já aprendeu algo sobre os 100% sem hora marcada.
:::

## A média do ano não mostra que você melhorou
Suponha que a equipe corrigiu a decisão e a restauração, e que o relatório do ano seguinte traga "tempo médio de recuperação: caiu 12%". É progresso?

Davidovič fez a pergunta ao contrário. Tomou os incidentes reais das três empresas e simulou um produto que encurta **todos** os incidentes em 10%. Mesmo com o produto funcionando sempre, a média piorou por puro acaso em 38% das simulações da Empresa A, com 173 incidentes no ano. Depois simulou um produto que não faz nada. Em 19% das vezes, a média melhorou em meia hora ou mais [@davidovic2021, p. 10]. A mediana não resolve, e o percentil 95 é pior ainda [@davidovic2021, p. 14-15].

Se 173 incidentes por ano não bastam para enxergar 10%, quatro ensaios não enxergam nada. A consequência prática é boa notícia: pare de discutir a média e olhe as **etapas**. A decisão caiu de 90 para 10 minutos porque agora há uma pessoa de plantão com autoridade. Essa mudança se explica, se confere e não depende de estatística. O autor recomenda algo parecido: medir o pedaço que a melhoria pretende mudar, e não o total [@davidovic2021, p. 27].

## Quando um banco para, os outros reagem, e a reação faz parte do dano
A folha do Banco Alameda tem três serviços e nenhum vizinho. Um banco parado, porém, recebe pagamentos e não consegue mandar. Vira um ralo de liquidez.

Ouarda Merrouche e Jochen Schanz estudaram oito dias de 2007 em que algum dos cinco maiores bancos do sistema britânico ficou sem conseguir enviar pagamentos. Os bancos saudáveis reduziram em média 40% o que mandavam ao banco parado. A redução foi de duas a quatro vezes mais forte quando a parada começava de manhã. E os pagamentos entre os saudáveis quase não mudaram: a cautela conteve o contágio [@merrouche2009, p. 4]. São oito episódios, e os autores reconhecem que não conseguem separar todas as influências.

Antonis Kotidis e Stacey Schreft acompanharam um ataque real, de vários dias, a um fornecedor de tecnologia de bancos dos Estados Unidos. Os bancos atingidos tinham caminhos alternativos para enviar pagamentos. Eram mais lentos, e em geral **eles demoraram a passar para o alternativo** [@kotidis2022, p. 1]. No primeiro dia, enviaram 36% menos pagamentos que o esperado, com valor 50,7% menor, já contando o horário estendido pelo banco central. Outros bancos, sem relação com o fornecedor, receberam menos e tiveram de usar reservas ou tomar emprestado [@kotidis2022, p. 2-3]. O nome do fornecedor e as datas não são revelados, o que impede qualquer pessoa de fora de repetir o estudo.

Thomas Eisenbach, Anna Kovner e Michael Lee fizeram a conta hipotética: se um dos cinco bancos mais ativos dos Estados Unidos não conseguisse enviar pagamentos por um dia, os bancos afetados somariam em média 38% dos ativos da rede, sem contar o atacado [@eisenbach2021, p. 3].

Três consequências para quem escreve o RTO. A tolerância de um serviço de pagamento inclui o dano aos **outros**. O horário importa: de manhã há mais incerteza. E o fornecedor compartilhado é causa comum entre bancos, e não só dentro de um. O que exigir dele está em [aula:sla] e [aula:saida]; o lado da liquidez, em [aula:liquidez].

## A perda operacional tem estudos bons e um ponto cego
Anna Chernobai, Philippe Jorion e Fan Yu usaram perdas divulgadas de instituições dos Estados Unidos, de 1980 a 2005. A maioria pôde ser ligada a falha de controle interno. As instituições com mais perdas tendiam a ser mais jovens, mais complexas e com mais risco de crédito [@chernobai2011]. Azamat Abdymomunov, Filippo Curti e Atanas Mihov, com dados que os grandes bancos entregam ao supervisor, acharam perdas maiores em economia ruim, puxadas por eventos extremos, com destaque para falhas em obrigações com clientes e em desenho de produtos [@abdymomunov2019]. Lemos os resumos dos dois.

Repare no que os dados contam. A maior parte da perda contabilizada nesse campo vem de processos, multas e indenizações. Uma parada de sistema com reparação modesta quase não aparece. Quem usar essas bases para decidir sobre continuidade corre o risco de concluir que tecnologia importa pouco, porque a base registra o que o banco pagou, e não o que as pessoas sofreram. A frase é inferência da aula.

A base também depende de quem relata. Em tese na PUC-Rio, Macelly Morais montou cenários de risco operacional com 24 áreas do BNDES. Vieram 546 eventos, ocorridos ou possíveis. Interrupção das atividades e falha de tecnologia somaram 93, ou 17% [@moraispuc2016, p. 102]. Uma das premissas do método é que gestores resistem a relatar eventos que ameacem sua legitimidade, e que omitir pode ser uma estratégia [@moraispuc2016, p. 90]. A autora propõe também que a chance de um centro de dados parar seja estimada pela tecnologia, e o impacto, por quem usa o sistema [@moraispuc2016, p. 91]. É a mesma divisão que Olívia precisaria fazer.

## "Não há cenário do qual não nos recuperemos"
O regulador britânico leu as autoavaliações dos bancos um ano depois do prazo final da regra. Elogiou muita coisa. Entre os pontos fracos, registrou que algumas instituições afirmam não existir cenário do qual não consigam se recuperar, sem mostrar que testaram cenários severos o bastante. Ele também encontrou o contrário, e chamou de boa prática: incluir eventos que **estouram** a tolerância, com plano para lidar com eles [@fca2026].

Um relatório sem nenhum vermelho diz pouco sobre o banco e muito sobre os testes. Se todos os ensaios passam, das duas uma: o desenho é excelente ou os cenários são brandos. A mesma suspeita vale para a sua folha.

Quem opera a infraestrutura dos outros também passa por isso. Em 2020, os serviços de liquidação do Eurosistema tiveram cinco incidentes graves de tecnologia, sem relação com ataque. O banco central europeu encomendou uma revisão externa e publicou o resultado. As fraquezas apontadas incluem gestão da continuidade, **testes de troca de ambiente e de recuperação** e comunicação em crise [@ecb2021]. Publicar custa. É o que permite que esta aula exista.

## Quem pagou a conta das nove horas
O Banco da Inglaterra ofereceu reparação. Até março de 2015, 36 pessoas o tinham procurado diretamente. Foram pagos nove pedidos, que somaram 4.056,89 libras [@deloitte2015, p. 7]. Compare com a estimativa de 700 vendas de casa adiadas.

O relatório diz que os valores reclamados foram muito baixos. É verdade, e admite duas leituras. O dano pode ter sido pequeno. Ou pode ter caído sobre gente que não sabia a quem pedir, não tinha recibo da noite no hotel, ou considerou que não valia a briga. O número de pedidos mede a soma de dano, informação e disposição. Usá-lo como medida do dano subestima quem tem menos tempo.

Há outro grupo que não aparece. Funcionários de bancos e escritórios trabalharam até tarde para conciliar e preparar o dia seguinte [@deloitte2015, p. 40]. Um tempo de recuperação curto comprado com a madrugada das mesmas quatro pessoas é uma dívida. Ponha no relatório do ensaio quantas pessoas foram necessárias, por quantas horas, e se haveria uma segunda turma.

# agora
## Quatro exercícios para o papel
Os casos são fictícios. Tente antes de abrir a solução.

::: exercicio 1. O mesmo ensaio em três relógios
Um ensaio do serviço de cartões teve as etapas: perceber, 25 minutos; decidir, 35; trocar de ambiente, 40; conferir, 20. O contrato com o fornecedor diz "recuperação em até 60 minutos a partir do acionamento". A meta do banco é 90 minutos a partir da falha. Quem cumpriu o quê?
:::

::: solucao
Do acionamento ao serviço conferido são $40 + 20 = 60$ minutos: o fornecedor cumpriu, no limite. Da falha ao serviço conferido são 120: o banco estourou a própria meta em 30.

Os 60 minutos que faltam estão em perceber e decidir. Se o banco processar o fornecedor, perde. Se pedir a ele uma troca mais rápida, paga por 10 ou 15 minutos e continua fora da meta. O dinheiro rende mais no alarme e em uma pessoa com autoridade para acionar.
:::

::: exercicio 2. O que seis sucessos permitem dizer
Uma equipe fez seis trocas de ambiente seguidas, sem falha. A diretora quer escrever: "a troca funciona". Que frase os dados sustentam, com 95% de confiança? O que muda se cinco das seis foram feitas pela mesma pessoa, em domingos calmos?
:::

::: solucao
$1 - 0{,}05^{1/6} = 39\%$. A frase sustentada é: "em seis tentativas, nenhuma falhou; isso ainda é compatível com até 39% de chance de falha em condições iguais".

As cinco repetições medem uma condição só: aquela pessoa, no domingo. Para a segunda-feira às dez com outra pessoa, a amostra é de um. A solução barata é variar de propósito: outra pessoa no próximo ensaio, depois outro horário, depois mais carga.
:::

::: exercicio 3. Dois serviços e uma fila
Saldo e cartões têm RTO de 120 minutos cada um. Os dois precisam da mesma equipe para conferir, e a conferência leva 50 minutos por serviço. Nos ensaios separados, cada um voltou em 100. O prédio caiu. Os dois cumprem?
:::

::: solucao
Em separado, cada serviço leva 50 minutos até a conferência e 50 conferindo. Juntos, os dois chegam à conferência aos 50. O primeiro termina em 100. O segundo espera e termina em 150, com 30 de estouro.

O RTO de cada serviço foi testado como se o outro não existisse. O desastre de verdade derruba todos no mesmo minuto. Todo plano precisa de **ordem** e de um ensaio conjunto, ao menos das etapas que disputam gente. Quem vai primeiro deve ser decidido antes, com critério de dano, e não por quem grita mais alto.
:::

::: exercicio 4. A cópia de quarta-feira
Uma empresa copia os dados às quartas e aos domingos, às 22h, e leva a fita para outro prédio no dia seguinte, às 10h. O RPO declarado é de quatro dias. O prédio principal se perde na quinta-feira às 9h. Quantos dias de dados somem? O que o RPO deixou de fora?
:::

::: solucao
A fita de quarta ainda estava no prédio que se perdeu. Resta a de domingo às 22h. De domingo às 22h até quinta às 9h são três dias e 11 horas. Cabe nos quatro dias, por pouco. Se a perda fosse no domingo às 23h, antes de a fita nova viajar, restaria a de quarta, e a perda seria de quatro dias e uma hora: estouro.

O pior caso é a cópia perdida pouco antes de sair: o intervalo mais longo, quatro dias, **mais** as 12 horas em que a fita dorme ao lado do original. O RPO real é de quatro dias e meio. A conta esqueceu que uma cópia só protege quando chega.
:::

## Dois exercícios de análise
::: exercicio 5. O gatilho em um horário
Um serviço de pagamento precisa estar no ar às 16h para que as pessoas recebam o salário no dia. Trocar para o reserva leva 60 minutos e funciona em 90% das vezes. Se falhar, não há mais nada a fazer naquele dia. Consertar no lugar tem duração incerta. A falha começou às 12h. A equipe diz, às 14h, que "faltam 40 minutos", como tinha dito às 13h. Proponha a regra e diga o que a faria mudar.
:::

::: solucao
O último horário para acionar é 15h, e ele não deixa margem. Com 15 minutos de folga para conferir, 14h45.

Às 14h, compare duas chances. Trocar agora entrega o serviço às 15h com 90%. Continuar consertando só é melhor se a chance de terminar **até 14h45** for grande, porque depois disso ainda dá para trocar. Se $c$ é essa chance, esperar entrega $c + (1-c) \times 0{,}9$, que é maior que 0,9 para qualquer $c$ positivo. Pela conta, vale esperar até 14h45, e nem um minuto além.

A conta supõe duas coisas que precisam ser verificadas. A troca às 14h45 tem os mesmos 90% que às 14h, com a equipe mais cansada. E o conserto não estraga o reserva enquanto isso. Se alguma delas for falsa, troque às 14h. A frase "faltam 40 minutos", repetida depois de uma hora, não é dado sobre o conserto. É dado sobre a qualidade da previsão.

A regra escrita fica assim: "às 14h45, quem está de plantão aciona o reserva, sem reunião, salvo se o serviço já estiver no ar e conferido".
:::

::: exercicio 6. Prove que ensaio separado não é suficiente
Considere $k$ serviços que dividem uma única equipe na última etapa. O serviço $i$ leva $a_i$ minutos até essa etapa e $b_i$ nela. Mostre que, se todos caem juntos, o último a voltar leva pelo menos $\max(\min_i a_i + \sum_i b_i,\ \max_i(a_i + b_i))$. Use o resultado para dizer quando ensaios separados são suficientes.
:::

::: solucao
A equipe só pode começar quando o primeiro serviço chega até ela, no instante $\min_i a_i$ ou depois. A partir daí, precisa fazer $\sum_i b_i$ minutos de trabalho, um serviço por vez. Logo o fim não vem antes de $\min_i a_i + \sum_i b_i$. Além disso, cada serviço precisa das próprias etapas, então o fim não vem antes de $a_i + b_i$ para nenhum $i$. O último a voltar respeita os dois limites, e portanto o maior deles.

Ensaios separados medem só $a_i + b_i$. Eles bastam quando a equipe nunca é disputada, ou seja, quando os serviços chegam à última etapa bem espaçados. Se os $a_i$ são parecidos, a soma dos $b_i$ domina, e ela cresce com cada serviço acrescentado ao plano. Dez serviços de 50 minutos de conferência são mais de oito horas de fila.
:::

## Caso de qualificação: a folha que vai ao conselho na sexta
O conselho do Banco Alameda se reúne na sexta-feira e quer aprovar a frase "o banco está preparado para a perda do centro de dados". Você revisa o material. Os dados são inventados e discordam entre si.

- **Ensaio de maio**, perda total simulada, com data marcada há dois meses: saldo de volta em 210 minutos. A meta é 120. Participaram as três pessoas mais experientes.
- **Relatório do fornecedor**: "recuperação concluída em 95 minutos". O relógio dele começa no acionamento e termina quando o banco de dados abre.
- **Incidente real de agosto**, falha de um equipamento, em um sábado: o reserva assumiu sozinho em 6 minutos. Ninguém reclamou.
- **Mudança de setembro**: o serviço de saldo foi para uma versão nova. O reserva recebeu a mesma versão na mesma noite.
- **Volta ao ambiente principal**: nunca ensaiada. A equipe calcula 3 horas.
- **Auditoria**: das 14 pendências do ensaio do ano anterior, 9 reapareceram em maio.
- **Diretoria comercial**: "a agência conhece o plano". Duas de oito gerentes consultadas sabiam dizer onde ele está.
- **Orçamento**: há R\$ 2 milhões. O fornecedor propõe usá-los em uma troca mais rápida, que baixaria os 95 minutos dele para 50.

**Tarefa.** Escreva a frase que o conselho pode aprovar, com os números que a sustentam. Diga o que fazer com os R\$ 2 milhões e o que o conselho deve perguntar em seis meses.

::: solucao Comentada, com mais de um caminho defensável
**Conciliar os relógios.** Os 210 e os 95 podem ser do mesmo ensaio. Se forem, 115 minutos estão fora do relógio do fornecedor: perceber, decidir e conferir. A primeira tarefa é pedir os horários por etapa. Sem eles, qualquer proposta é aposta.

**Pesar cada prova.** O ensaio de maio é o único do cenário certo, e a versão testada não existe mais desde setembro. Foi com aviso e com as melhores pessoas: 210 é provavelmente um piso. O incidente de agosto é verdadeiro e é de outro cenário, em um sábado. Não entra na mesma linha. A versão igual nos dois ambientes cria causa comum: um defeito novo derruba os dois. As 9 pendências repetidas em 14 dizem mais sobre a organização que o tempo medido.

**A frase.** Uma versão defensável: "Em maio, com aviso e equipe completa, o saldo voltou em 210 minutos depois da perda simulada do centro de dados; a meta é 120. O sistema mudou desde então e não foi testado de novo. A volta ao ambiente principal nunca foi ensaiada. O banco suporta a queda de um equipamento. Ainda não provou que suporta a perda do centro." Quem preferir uma frase mais curta precisa manter as três ideias: o cenário, a data e o que não se sabe.

**O dinheiro, caminho A.** Recusar por ora a troca mais rápida. Ela tira 45 minutos dos 210 e deixa 165, ainda acima de 120. Gastar primeiro em plantão com autoridade, consultas de conferência prontas, o fechamento das 9 pendências e um ensaio com a volta. São medidas baratas, que atacam os 115 minutos fora do relógio do fornecedor. Guardar o resto até ter o tempo por etapa.

**Caminho B.** Fazer as duas coisas, porque nenhuma sozinha chega a 120: com 45 a menos na troca, faltam 45 nas outras etapas, o que é alcançável. É defensável se o contrato permitir desistir depois do próximo ensaio.

**Caminho C.** Levar ao conselho a pergunta sobre a meta. Se 120 minutos foram copiados do mercado, talvez 180 com saldo aproximado e aviso claro cause menos dano que 120 mal conferidos. É defensável se vier com a análise de dano, e indefensável se for só um jeito de ficar verde.

**O que não se defende.** Aprovar a frase original. Usar os 6 minutos de agosto. Fazer a média de 210 com 6.

**Em seis meses, perguntar:** quando foi o último ensaio com esta versão, quem participou que nunca tinha participado, quanto levou a volta e quantas das 9 pendências sobraram.
:::

**Critérios de correção**, em dez pontos:

| Critério | Pontos |
|---|---|
| Separa os relógios e pede o tempo por etapa | 2 |
| Não mistura os cenários de maio e de agosto | 2 |
| Nota que a prova de maio envelheceu com a mudança de setembro | 1 |
| Reconhece a causa comum na versão igual | 1 |
| Trata a volta como parte da recuperação | 1 |
| Liga o dinheiro à etapa que ele encurta, com a conta feita | 1 |
| Usa as pendências repetidas como evidência | 1 |
| Escreve o que não se sabe, em uma frase que o conselho entende | 1 |

## A folha do ensaio, preenchida
Este modelo cabe em uma página. Os números são do ensaio do saldo da primeira passada, e os detalhes que faltavam são inventados.

| Campo | Preenchido |
|---|---|
| Serviço e quem sofre sem ele | Saldo. Quem vai pagar algo e não sabe se pode |
| Cenário | Perda do prédio inteiro, terça-feira, 10h |
| Aviso prévio | Data conhecida pela equipe; hora, não |
| Relógio começa e termina | Quando a pessoa perde o saldo; quando o vê de novo, conferido |
| Meta e resultado | 120 minutos; 340 |
| Por etapa | Perceber 40, decidir 90, restaurar 150, conferir 60 |
| Dado perdido | 4 minutos de movimentos, refeitos depois |
| Volta ao ambiente principal | Não ensaiada. Data marcada: 15 de março |
| O que os dois ambientes dividem | Serviço de senhas, versão do programa, equipe |
| Pessoas | Cinco, por seis horas. Uma etapa só Breno sabe fazer |
| Defeitos achados; quantos já eram conhecidos | 11; 4 |
| Validade desta prova | Até a próxima mudança de versão, ou seis meses |

A última linha é a mais discutida e a mais útil. Uma prova sem validade vira decoração.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Ensaiar com data surpresa revela mais defeitos que ensaiar com data marcada?

**Método.** Uma organização com 20 ou mais serviços sorteia metade para ensaio com aviso e metade para ensaio dentro de uma janela de um mês, sem dia informado. O roteiro e os observadores são os mesmos. O resultado principal é o número de defeitos **novos** por ensaio, classificados por alguém que não sabe o grupo. Os secundários são o tempo de cada etapa e quantos defeitos foram fechados em 90 dias.

**Dado.** Folhas de ensaio no formato acima e o registro de pendências.

**Ameaças.** O segredo vaza. Serviços sorteados podem ser muito diferentes, e com 20 deles o acaso pesa: divida em pares parecidos antes do sorteio. Defeito achado não é o mesmo que resposta melhor. O estudo mede o primeiro e não prova a segunda.

**Ética.** Ninguém é avaliado pelo resultado, a chefia direta sabe da janela, e serviços que atendem emergência ficam fora.

# lembrar
## O que está em disputa
**Meta dura ou prazo da casa.** Para as infraestruturas de mercado, o regulador brasileiro escreve 30 minutos e duas horas [@bcb304, art. 96]. Para os bancos, pede prazo estimado e teste [@cmn4557, art. 20]. Número fixo permite comparar e cobrar. Também produz a coluna preenchida com o número da norma, seja qual for a realidade. Prazo escolhido pela casa obriga a pensar e permite escolher um prazo confortável. A posição desta aula é que o tipo de meta importa menos que a obrigação de mostrar, ao lado, o último tempo medido.

**Aceitar o cenário improvável ou excluí-lo.** Mandar supor que a interrupção vai acontecer [@ss121, § 3.5] evita que a probabilidade seja usada como desculpa. Levado ao extremo, justifica qualquer gasto. O freio está na palavra que os reguladores britânicos usam para o cenário, severo **mas plausível** [@fca2026], e ela é uma fronteira sem régua. Escreva onde a sua casa a traçou e quem assinou.

**Acidente inevitável ou organização confiável.** Duas escolas discutem há décadas se sistemas complexos estão condenados a acidentes ou se certas organizações aprendem a evitá-los. Nancy Leveson e colegas veem problemas nas duas: conceitos ambíguos, confusão entre confiabilidade e segurança, e conclusões pessimistas ou otimistas demais. Propõem olhar o sistema inteiro, com pessoas, regras e máquinas [@leveson2009]. O caso inglês serve às duas escolas. Cinco anos perfeitos mostram que a organização sabia operar. O defeito que nasceu da própria proteção mostra que a complexidade cobra. Para a sua folha, a consequência é a mesma: o tempo medido inclui a organização, e não só o equipamento.

**Consertar ou trocar.** Uma parte da engenharia defende tirar o tráfego do lugar ruim antes de entender a causa. É o que fazem os autores do sistema do Facebook, para quem mitigar vem antes de diagnosticar [@maelstrom2018, p. 373]. No caso inglês, a equipe preferiu consertar, e a revisão independente concordou com ela [@deloitte2015, p. 17]. As duas posições dependem do mesmo fato: quanto a troca foi praticada. Onde trocar é rotina, trocar primeiro é prudência. Onde nunca se fez a volta, é um segundo incidente.

## Problemas em aberto, com um caminho para cada um
::: aberto Exercício melhora a resposta real?
As revisões encontram aprendizado imediato e pouca evidência de efeito duradouro ou de resposta melhor em emergências verdadeiras [@skryabina2017]. **Como investigar:** acompanhar por alguns anos organizações com muitos incidentes e comparar o tempo por etapa entre serviços ensaiados e não ensaiados. **Dado:** registros de incidente com horário por etapa. **Ameaça:** o serviço ensaiado costuma ser o mais bem cuidado em tudo. **O que mudaria a conclusão:** serviços sorteados para ensaio com tempos iguais aos demais.
:::

::: aberto Existe um resumo honesto para muitos incidentes?
Davidovič mostra que média, mediana e soma enganam em amostras realistas, e diz que não encontrou uma medida que sirva para todos os casos [@davidovic2021, p. 26]. **Como investigar:** comparar medidas por etapa em simulação com dados próprios. **Ameaça:** a definição de começo e fim muda de equipe para equipe. **O que mudaria a conclusão:** uma medida que detecte 10% de melhora com poucas dezenas de incidentes.
:::

::: aberto Quanto dano uma parada bancária causa a quem usa?
Nas obras que lemos, a perda do banco é medida, e a das pessoas aparece em pesquisas pequenas, como a dos 157 escritórios do caso inglês. **Como investigar:** cruzar horários de parada com pagamentos atrasados, juros cobrados e saques em dinheiro por região. **Ameaça:** a parada coincide com outros eventos, e quem mais sofre deixa menos registro. Não encontramos nesta busca um estudo brasileiro que faça essa conta.
:::

## O que mudaria as conclusões desta aula
- Um estudo com sorteio mostrando que exercícios de mesa bastam para reduzir o tempo real. A escada de evidência perderia dois degraus.
- Uma base pública de paradas de bancos brasileiros com horário por etapa. As contas feitas aqui com empresas de internet poderiam ser refeitas e talvez mudassem.
- A publicação do mesmo tipo de relatório independente por instituições em que o reserva **foi** acionado e funcionou. O caso inglês mostra um lado só.

## Sete perguntas para a segunda-feira
1. Quando começa e quando para o relógio do nosso RTO?
2. Qual foi o último tempo medido, em que cenário, com qual versão do sistema?
3. Quem pode acionar o reserva às três da manhã, sem telefonar para ninguém?
4. A que horário, escrito antes, paramos de consertar e trocamos?
5. Já fizemos a **volta**?
6. O que os dois ambientes têm em comum?
7. Quantos defeitos do último ensaio já estavam na lista do anterior?

Se só houver tempo para uma, faça a sétima. Ela não exige tecnologia, tem resposta em uma tarde e diz se as outras seis adiantam.

## Quando não usar esta régua
Nem todo serviço merece ensaio completo. Um relatório interno que pode esperar uma semana precisa de uma cópia que abra, e pouco mais. O ensaio com desligamento real também não é o lugar para começar se ninguém sabe onde está o plano: faça antes a mesa, que é barata e encontra a chave perdida. E o tempo medido não serve para avaliar pessoas. No dia em que servir, os ensaios passarão a dar certo, e o banco deixará de saber quanto leva para voltar.
