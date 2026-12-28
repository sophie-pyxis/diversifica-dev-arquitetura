# ideia
## Um indicador regulado é um contrato de medida com sete cláusulas
A primeira passada terminou com um conselho: confira o que entra na conta. Falta dizer quantas coisas há para conferir. São sete, e cada uma muda o resultado sem que nenhum sistema mude.

::: definicao Indicador regulado, nesta aula
Um número acompanhado de sete escolhas escritas: **o que** se conta, **quem** mede e com qual relógio, **em que janela** de tempo, **o que fica de fora**, **que estatística** resume os valores, **qual é a meta** e **o que acontece** quando ela não é cumprida. Sem uma das sete, o número existe, mas não dá para compará-lo com nada.
:::

A definição é da aula. Ela junta peças que os documentos trazem separadas. Jeffrey Mogul e John Wilkes, do Google, mostram o tamanho do problema com uma expressão que parece inocente, "porcentagem mensal de tempo no ar". Para medi-la é preciso decidir se a unidade é o segundo ou o minuto, se o mês é o do calendário ou uma janela de 30 dias que anda, e o que quer dizer "no ar" [@mogul2019, p. 2]. Eles escrevem sobre nuvem. O Pix e o Open Finance caem nas mesmas perguntas, com a diferença de que ali as respostas são norma.

Veja as sete cláusulas em três disponibilidades que um banco brasileiro acompanha ao mesmo tempo. As duas primeiras vêm do Manual de Tempos do Pix [@bcbtempos, p. 18-20 e 27], e a terceira, do manual de APIs do Open Finance [@in615, p. 13-14].

| Cláusula | Pix, no participante | SPI, no Banco Central | Open Finance, por endpoint |
|---|---|---|---|
| O que conta | horas de funcionamento | tempo em condição de uso | minutos disponíveis |
| Quem mede | o próprio participante | o Banco Central | vale o que o consumidor da API reporta |
| Janela | mês do calendário | três meses, que andam | dia, e média de 90 dias |
| Fica de fora | falha do BC e do aparelho da pessoa | erros abaixo de 80% ou com até 36 segundos | minuto sem requisição válida |
| Meta | 95,0% a 99,5%, por categoria | 99,9% | 95% no dia, 99,5% na média |
| Consequência | entra em um índice geral trimestral | publicação mensal | relatório, plano e comunicação ao BC |

A quinta cláusula, a estatística, não coube na tabela porque nas três ela é uma razão entre tempo bom e tempo total. Nos indicadores de velocidade ela muda para percentil, e a seção "Linha a linha" volta a isso.

A tabela explica uma situação que costuma gerar discussão. Os três números podem ser 99,6% no mesmo mês e descrever experiências diferentes. Pôr os três lado a lado em um painel, sem as cláusulas, convida a sala a compará-los.

## Tempo bom sobre tempo total, ou pedido bom sobre pedido total
Toda disponibilidade é uma fração: serviço bom dividido por serviço pedido. Tamás Hauer e colegas, também do Google, separam as famílias de medida pelo que põem nessa fração [@hauer2020, p. 546]. Uma família conta **tempo**. Outra conta **pedidos**.

A família do tempo tem uma vantagem: qualquer pessoa entende uma hora parada. Ela tem dois defeitos. Uma hora às quatro da manhã pesa o mesmo que uma hora ao meio-dia. E alguém precisa declarar quando o sistema está "fora", o que exige um limite arbitrário. Os autores dão o exemplo de um limite de 5% de erro: com ele, uma falha de 5,1% vale tanto quanto uma de 99% [@hauer2020, p. 547].

A família dos pedidos dispensa o limite e cria outro viés. Quem usa muito pesa muito. Em um serviço do Google, 1% das contas gerava 62% dos eventos, e a taxa de sucesso descrevia a vida desse 1% [@hauer2020, p. 552]. Além disso, as pessoas mudam de comportamento durante a falha. Umas desistem, e os pedidos somem da conta. Outras tentam dez vezes, e a falha parece dez vezes maior.

A proposta deles, o tempo no ar **por pessoa**, soma o tempo que cada uma viveu com o serviço funcionando e divide pelo tempo em que ela tentou usá-lo [@hauer2020, p. 548]. É a medida que mais se aproxima da pergunta de Rute na primeira passada: quantas horas as pessoas ficaram sem Pix?

O Pix usa a primeira família. O Open Finance usa uma mistura: conta pedidos dentro de cada minuto e depois conta minutos. Nenhum dos dois usa a terceira. Isso não é um erro do regulador. Uma medida por pessoa exige registros detalhados de cada uso, e pedir esse registro a centenas de instituições, com tamanhos muito diferentes, teria custo e risco de privacidade. A consequência, porém, precisa ser dita: **o índice oficial não foi feito para medir o que a pessoa viveu**. A segunda linha que Mauro passou a pedir preenche exatamente essa falta.

## O mesmo número não serve a dois propósitos
Mogul e Wilkes defendem uma ideia que organiza muita reunião. Um acordo de nível de serviço é uma meta somada a uma consequência, e as consequências são de tipos diferentes. Por isso as metas também deveriam ser [@mogul2019, p. 2]. Adaptadas ao banco da aula, elas ficam assim:

1. **Contratual.** Serve ao regulador e ao contrato. A consequência é multa, plano ou processo. Mira o resultado ruim, e por isso fica longe do que o cliente espera.
2. **De satisfação.** Serve a quem usa. É mais apertada, e costuma ficar dentro de casa.
3. **De composição.** Serve a quem constrói em cima. "Se o SPI promete 99,9%, quanto eu ainda posso prometer?"
4. **De controle.** Serve ao plantão. Dispara antes que as outras três sejam ameaçadas.

Os autores são diretos: tentar atender a dois desses usos com uma meta só costuma ser um erro, porque a janela e o limite adequados mudam [@mogul2019, p. 2]. A resposta de entrevista da primeira passada, "prefiro uma meta interna mais apertada", é um caso desse princípio. O alerta com metade da folga gasta é uma meta de controle. A meta de 99,5% é contratual. A linha das horas sem Pix é de satisfação. O vocabulário geral de metas e acordos está em [aula:slxkpi].

## O manual muda, e a série histórica quebra junto
O Manual de Tempos nasceu em agosto de 2020 e está na versão 7.0, com data de 23 de novembro de 2025 e trechos que passaram a valer em 2 de fevereiro de 2026 [@bcbtempos, p. 29-35]. O histórico dele tem mudanças que alteram a comparação entre anos:

- Em julho de 2021, a versão 3.0 mudou o critério das categorias e **reduziu as metas de disponibilidade de todas elas**. Também trocou vários percentis por 95%.
- Em maio de 2023, a versão 5.0 mudou de novo o método de enquadramento nas categorias.
- Em novembro de 2025, o indicador que media a abertura da notificação de infração passou a medir a abertura do mecanismo de devolução.
- Em fevereiro de 2026 entraram o prazo de devolução por falha operacional e o de envio, ao Banco Central, das transações liquidadas dentro de casa.

Um gráfico de cinco anos com o título "indicadores do Pix" mistura, portanto, réguas diferentes. A prática que resolve é modesta: cada ponto da série leva o número da versão que o calculou, e cada troca de versão ganha uma linha vertical no gráfico.

::: limite O que foi lido e quando
As normas desta aula foram lidas em 28 de dezembro de 2026, no site do Banco Central. O arquivo do Manual de Tempos publicado naquele dia tinha data de 5 de fevereiro de 2026. O Banco Central publicou várias versões de manuais do Pix ao longo de 2026 [@forumpix2026, p. 14]. Antes de usar um prazo daqui em uma decisão, abra o documento de novo. Nada nesta aula é aconselhamento jurídico.
:::

## Quem escreve a regra também corre na pista
O Banco Central criou o Pix, escreve o regulamento, opera o sistema que liquida os pagamentos e supervisiona os bancos. Rúbia Carneiro Neves e Lucas Alves Freire examinaram essa dupla função. Concluem que o direito brasileiro permite que a mesma autoridade regule e gerencie o Pix, e tiram dos princípios da Lei 12.865 algumas consequências práticas. Uma delas é uma separação firme entre quem regula os arranjos de pagamento e quem administra o Pix. Outra é a preocupação constante com quem usa, embora o Banco Central só tenha relação direta com as instituições [@neves2023, p. 464]. O leitor deve saber que Freire era procurador-geral adjunto do Banco Central, e o artigo avisa que a opinião é dele [@neves2023, p. 447]. A dissertação de Freire na UFMG trata da mesma questão e também defende que há limites jurídicos para o papel duplo [@freire2023].

Isso importa para o indicador por um motivo concreto. A falha do SPI sai da conta do banco e entra na conta do Banco Central, que a publica com outra fórmula. A hora e meia do dia 21, no caso do Banco Alameda, não desapareceu. Mudou de dono e de régua. A seção "Veja acontecer" refaz a conta do outro lado.

# imagine
## O que o cronômetro da corrida mostra e o que ele esconde
**Onde acerta.** Duas medições honestas do mesmo percurso dão tempos diferentes quando as regras de parada são diferentes. A divergência está no regulamento, e não no relógio.

**Onde engana.** Na corrida, um árbitro neutro segura o cronômetro. No índice de disponibilidade do Pix, quem corre anota o próprio tempo. O Banco Central pode pedir informações e comparar com o que vê na infraestrutura dele [@bcbtempos, p. 19-20], mas a primeira anotação é do banco.

**O que esconde.** A plateia não aparece no regulamento. Se a chuva para o cronômetro por duas horas, o tempo oficial do atleta continua ótimo, e quem foi assistir ficou duas horas na chuva. A regra é justa com quem corre. Ela não foi escrita para contar o dia de quem estava na arquibancada.

# preveja
## Cinco previsões que parecem seguras e falham
A pergunta da primeira passada separa quem soma tudo de quem lê a regra. Há outras armadilhas do mesmo tipo. Tente responder antes de ler a explicação.

**"Perder a meta de disponibilidade em um mês deixa o banco irregular."** Pelo manual, a observância é julgada por um índice geral, calculado por trimestre, que junta todos os indicadores. Para um banco da categoria A, o valor de referência é 90% [@bcbtempos, p. 24-26]. Na conta que a próxima seção executa, um banco que falha **só** na disponibilidade, todos os meses, fica perto de 94%. Passa. Isso não torna a falha aceitável, e o Manual de Penalidades prevê multa por descumprir os acordos de nível de serviço [@res507, art. 18]. Mostra que "não bateu a meta do indicador" e "está irregular" são frases diferentes.

**"Se 91 de cada 100 contestações são recusadas, 91 pessoas tentaram enganar o banco."** A recusa tem muitas causas: compra que atrasou, dinheiro enviado para a pessoa errada, falta de elementos, conta de um terceiro de boa-fé. O guia do mecanismo de devolução diz que várias dessas situações não são fraude do recebedor e ficam fora do mecanismo [@guiamed, p. 13]. E ele manda o banco de quem reclama abrir o pedido **sem** julgar o mérito antes [@guiamed, p. 14]. Uma parte da recusa é, portanto, resultado do desenho.

**"Média boa, mês bom."** O exercício do Open Finance já mostrou um contraexemplo com dois dias ruins. O problema é geral. Mogul e Wilkes lembram que o total de minutos ruins no mês não distingue muitas paradas curtas de poucas paradas longas, e que as pessoas sentem essa diferença [@mogul2019, p. 3].

**"Mais contestações, mais fraude."** Pode ser mais fraude, mais gente usando o Pix ou uma porta mais larga para reclamar. A seção "Quebre de propósito" traz um mês em que o número quase triplicou e a causa mais provável foi a porta.

**"99,5% é quase 100%."** Em um mês de 30 dias, são 3,6 horas. Em um ano, passam de 43. A conversão de porcentagem em tempo tem aula própria, [aula:noventanove].

## O que essas previsões têm em comum
Em todas, a pessoa responde a uma pergunta mais fácil do que a que foi feita. Pergunta-se "o banco está regular?" e responde-se "o indicador ficou abaixo?". Pergunta-se "houve mais fraude?" e responde-se "houve mais pedidos?". O número disponível ocupa o lugar do que se queria saber. O antídoto tem o tamanho de uma linha: antes de ler o valor, escreva a pergunta que ele deveria responder. Depois leia a definição e veja se ela responde.

# rodar
## A conta do outro lado: o índice do Banco Central, refeito com os eventos públicos
No caso do Banco Alameda, a hora e meia do SPI saiu da conta do banco. O Banco Central publica a parte dele. No portal de dados abertos há a lista dos eventos de indisponibilidade do SPI, com início e fim em segundos, e o índice de cada mês, ao lado do mínimo de 99,9% [@dadosspi]. Dá para conferir a conta.

A regra é diferente da dos bancos em três pontos. O índice é calculado todo mês, sobre os **últimos três meses**. Só há indisponibilidade quando pelo menos 80% dos pedidos de liquidação recebem erro causado pelo SPI. E essa situação precisa durar mais de 36 segundos [@bcbtempos, p. 27].

O programa abaixo refaz fevereiro, março e abril de 2023. Em 3 de fevereiro daquele ano houve uma interrupção de 73 minutos, das 20h32 às 21h45. Os segundos parados de cada mês são a soma dos eventos publicados. A primeira coluna é a janela de três meses. A segunda é o mês sozinho, conta que a norma **não** pede e que a aula acrescenta para comparar.

```python rodar
dias = {"dez": 31, "jan": 31, "fev": 28, "mar": 31, "abr": 30}
parado = {"dez": 0, "jan": 250, "fev": 5600, "mar": 461, "abr": 0}
meses = list(dias)


def indice(janela):
    total = sum(dias[m] for m in janela) * 86400
    fora = sum(parado[m] for m in janela)
    return 100 * (1 - fora / total)


for i in range(2, 5):
    tres_meses = indice(meses[i - 2 : i + 1])
    print(meses[i], f"{tres_meses:.5f}", f"{indice([meses[i]]):.5f}")
```

Os valores publicados para os três meses são 99,92477, 99,91884 e 99,92118 [@dadosspi]. A conta bate até a última casa. Repetimos o cálculo para todos os meses de fevereiro de 2021 a novembro de 2026, com os 40 eventos da lista, e todos bateram.

Repare na segunda coluna. Fevereiro sozinho daria 99,77%, abaixo de 99,9%. Com a janela de três meses, o índice ficou acima. Nos 70 meses publicados, o SPI nunca ficou abaixo do mínimo pela regra que vale. Pela conta do mês isolado, ficaria em três: março de 2021, fevereiro de 2023 e outubro de 2024.

```svg alt="Barras de fevereiro, março e abril de 2023: na janela de três meses os valores são 99,92, 99,92 e 99,92; no mês sozinho, 99,77, 99,98 e 100. Uma linha marca 99,9" legenda="Cada par de barras é um mês. A linha tracejada é o mínimo de 99,9%. O desenho começa em 99,7%, e não em zero, para a diferença aparecer. A janela longa suaviza a queda de fevereiro e a carrega até abril; o mês sozinho mostra a queda inteira e a esquece em seguida."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="12" width="16" height="16" fill="#6aaeff"/><text x="36" y="26" font-size="15" text-anchor="start" fill="#e6edf3">três meses</text><rect x="160" y="12" width="16" height="16" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="182" y="26" font-size="15" text-anchor="start" fill="#e6edf3">mês sozinho</text><rect x="22" y="94.1" width="50" height="125.9" fill="#2f5f9e"/><rect x="78" y="181.6" width="50" height="38.4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="47" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99,92</text><text x="103" y="212" font-size="15" text-anchor="middle" fill="#facc15">99,77</text><text x="75" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">fev</text><rect x="146" y="97.4" width="50" height="122.6" fill="#2f5f9e"/><rect x="202" y="61.6" width="50" height="158.4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="171" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99,92</text><text x="227" y="212" font-size="15" text-anchor="middle" fill="#facc15">99,98</text><text x="199" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">mar</text><rect x="270" y="96.1" width="50" height="123.9" fill="#2f5f9e"/><rect x="326" y="52.0" width="50" height="168.0" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="295" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99,92</text><text x="351" y="212" font-size="15" text-anchor="middle" fill="#facc15">100,00</text><text x="323" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">abr</text><path d="M14 108.0H386" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#fb8b8b">mínimo 99,9</text></svg>
```

Isso não é uma falta do Banco Central. A janela está escrita na norma, e tem um preço nos dois sentidos. Ela suaviza o mês ruim, e o faz pesar por mais tempo: em abril, sem nenhuma parada, o índice continuava em 99,92%. O que não se pode fazer é comparar o 99,92% do SPI com o 99,65% do Banco Alameda como se fossem a mesma medida.

::: teorema A janela longa nunca é pior que o pior mês dentro dela
Seja $A_i$ a disponibilidade do mês $i$ e $d_i$ a duração dele. A disponibilidade da janela é a média ponderada $A = \sum d_i A_i / \sum d_i$. Então $\min_i A_i \le A \le \max_i A_i$.
:::

::: demonstracao
Troque cada $A_i$ pelo menor deles. A soma do numerador não aumenta, e a fração vira $\min_i A_i$. Logo $A \ge \min_i A_i$. A outra desigualdade sai do mesmo modo, trocando cada $A_i$ pelo maior.
:::

A consequência serve a quem redige um contrato. Com a mesma meta, uma janela maior é mais tolerante com o mês isolado. Quem compara metas sem olhar a janela pode achar que assinou algo mais rigoroso e ter assinado o contrário. Hauer e colegas levam a ideia ao limite: em vez de escolher uma janela, calculam a **pior** janela de cada tamanho, de um minuto a um trimestre, e desenham a curva. Em um exemplo deles, dois serviços tinham a mesma disponibilidade no mês, e a curva revelou que um sofria de pequenas falhas constantes e o outro tinha tido um único episódio de quatro horas [@hauer2020, p. 550-551 e 555].

## As mesmas 2,5 horas pesam quase nove vezes mais às onze da manhã
O índice do participante conta horas iguais. As pessoas não usam o Pix em horas iguais. O Banco Central publica o perfil médio do dia, em faixas de meia hora, com a quantidade liquidada no SPI [@dadosspi]. Lido em 28 de dezembro de 2026, ele soma 262 milhões de transações por dia. A faixa mais cheia começa às 12h, com 8,6 milhões. A mais vazia começa às 4h30, com 0,8 milhão.

Coloque a parada de 2,5 horas do dia 8 em dois lugares desse perfil. É uma simulação: o perfil é do sistema inteiro, e o de um banco pode ser outro.

| Início da parada | Parte do dia atingida | Índice oficial do mês | Índice pesado pelo uso |
|---|---|---|---|
| 3h da manhã | 1,8% das transações | 99,65% | 99,94% |
| 11h da manhã | 15,9% das transações | 99,65% | 99,47% |

A coluna oficial não se mexe. A do uso atravessa a meta de 99,5%. A última coluna supõe 30 dias iguais e divide as transações que caíram na faixa parada pelo total do mês.

```svg alt="Perfil do Pix ao longo do dia: baixo de madrugada, alto das 10 às 20 horas. Duas faixas de duas horas e meia estão marcadas, uma às 3 horas, baixa, e outra às 11 horas, alta" legenda="Altura é quantidade de Pix por meia hora, no perfil médio publicado pelo Banco Central. As duas faixas pintadas têm a mesma largura, 2,5 horas. Para o índice oficial, valem o mesmo."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><rect x="20.0" y="147.6" width="6.3" height="52.4" fill="#3b4a5c"/><rect x="27.5" y="153.5" width="6.3" height="46.5" fill="#3b4a5c"/><rect x="35.0" y="161.1" width="6.3" height="38.9" fill="#3b4a5c"/><rect x="42.5" y="168.7" width="6.3" height="31.3" fill="#3b4a5c"/><rect x="50.0" y="174.7" width="6.3" height="25.3" fill="#3b4a5c"/><rect x="57.5" y="179.2" width="6.3" height="20.8" fill="#3b4a5c"/><rect x="65.0" y="182.0" width="6.3" height="18.0" fill="#6aaeff"/><rect x="72.5" y="184.6" width="6.3" height="15.4" fill="#6aaeff"/><rect x="80.0" y="184.5" width="6.3" height="15.5" fill="#6aaeff"/><rect x="87.5" y="185.6" width="6.3" height="14.4" fill="#6aaeff"/><rect x="95.0" y="180.8" width="6.3" height="19.2" fill="#6aaeff"/><rect x="102.5" y="175.0" width="6.3" height="25.0" fill="#3b4a5c"/><rect x="110.0" y="161.3" width="6.3" height="38.7" fill="#3b4a5c"/><rect x="117.5" y="150.0" width="6.3" height="50.0" fill="#3b4a5c"/><rect x="125.0" y="134.6" width="6.3" height="65.4" fill="#3b4a5c"/><rect x="132.5" y="124.0" width="6.3" height="76.0" fill="#3b4a5c"/><rect x="140.0" y="110.9" width="6.3" height="89.1" fill="#3b4a5c"/><rect x="147.5" y="98.5" width="6.3" height="101.5" fill="#3b4a5c"/><rect x="155.0" y="87.0" width="6.3" height="113.0" fill="#3b4a5c"/><rect x="162.5" y="77.9" width="6.3" height="122.1" fill="#3b4a5c"/><rect x="170.0" y="70.9" width="6.3" height="129.1" fill="#3b4a5c"/><rect x="177.5" y="64.6" width="6.3" height="135.4" fill="#3b4a5c"/><rect x="185.0" y="58.1" width="6.3" height="141.9" fill="#facc15"/><rect x="192.5" y="52.7" width="6.3" height="147.3" fill="#facc15"/><rect x="200.0" y="50.0" width="6.3" height="150.0" fill="#facc15"/><rect x="207.5" y="53.1" width="6.3" height="146.9" fill="#facc15"/><rect x="215.0" y="60.2" width="6.3" height="139.8" fill="#facc15"/><rect x="222.5" y="65.7" width="6.3" height="134.3" fill="#3b4a5c"/><rect x="230.0" y="69.0" width="6.3" height="131.0" fill="#3b4a5c"/><rect x="237.5" y="69.8" width="6.3" height="130.2" fill="#3b4a5c"/><rect x="245.0" y="69.0" width="6.3" height="131.0" fill="#3b4a5c"/><rect x="252.5" y="67.4" width="6.3" height="132.6" fill="#3b4a5c"/><rect x="260.0" y="64.0" width="6.3" height="136.0" fill="#3b4a5c"/><rect x="267.5" y="61.1" width="6.3" height="138.9" fill="#3b4a5c"/><rect x="275.0" y="56.9" width="6.3" height="143.1" fill="#3b4a5c"/><rect x="282.5" y="54.7" width="6.3" height="145.3" fill="#3b4a5c"/><rect x="290.0" y="53.9" width="6.3" height="146.1" fill="#3b4a5c"/><rect x="297.5" y="53.9" width="6.3" height="146.1" fill="#3b4a5c"/><rect x="305.0" y="56.5" width="6.3" height="143.5" fill="#3b4a5c"/><rect x="312.5" y="59.8" width="6.3" height="140.2" fill="#3b4a5c"/><rect x="320.0" y="67.0" width="6.3" height="133.0" fill="#3b4a5c"/><rect x="327.5" y="73.5" width="6.3" height="126.5" fill="#3b4a5c"/><rect x="335.0" y="82.1" width="6.3" height="117.9" fill="#3b4a5c"/><rect x="342.5" y="92.1" width="6.3" height="107.9" fill="#3b4a5c"/><rect x="350.0" y="103.9" width="6.3" height="96.1" fill="#3b4a5c"/><rect x="357.5" y="115.9" width="6.3" height="84.1" fill="#3b4a5c"/><rect x="365.0" y="128.6" width="6.3" height="71.4" fill="#3b4a5c"/><rect x="372.5" y="141.6" width="6.3" height="58.4" fill="#3b4a5c"/><text x="20.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">0h</text><text x="110.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">6h</text><text x="200.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">12h</text><text x="290.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">18h</text><text x="20" y="96" font-size="15" text-anchor="start" fill="#6aaeff">1,8% do dia</text><path d="M70 104V176" stroke="#6aaeff" stroke-width="2"/><text x="222" y="34" font-size="15" text-anchor="middle" fill="#facc15">15,9% do dia</text></svg>
```

::: teorema O índice por horas não informa quanta demanda se perdeu
Fixe o total de horas paradas $h$ em um período de demanda total $D$. A demanda atingida pode ser qualquer valor entre $D_{\min}(h)$, a soma das $h$ horas mais vazias, e $D_{\max}(h)$, a soma das $h$ horas mais cheias. O índice por horas é o mesmo em todos os casos.
:::

::: demonstracao
O índice depende só de $h$ e do tamanho do período, então é constante. Escolher as horas mais vazias dá o menor total possível, e escolher as mais cheias dá o maior. Mover aos poucos a parada de umas para as outras percorre os valores intermediários.
:::

O resultado é quase óbvio depois de escrito, e tem uma consequência de gestão. Um banco que troca uma parada diurna por uma noturna melhora a vida das pessoas sem melhorar o índice. Se o bônus da equipe depende só do índice, ninguém é reconhecido por essa troca. A linha das horas sem Pix também não resolve, porque continua contando horas. O que resolve é uma terceira linha: **quantas tentativas falharam ou deixaram de existir**, estimadas pelo perfil do próprio banco no mesmo dia da semana.

Há um cuidado. Pesar pelo uso tem um viés moral. A madrugada tem pouca gente, e nela estão quem trabalha à noite, quem precisa de um remédio e quem foge de casa. Uma medida que só enxerga volume aprende a desprezar essas pessoas. O índice por horas, com todos os defeitos, trata cada hora como digna.

## Um Pix atravessa dois bancos, e a meta de um não descreve a viagem
A meta de cada participante olha só para ele. Um Pix entre bancos precisa de quem paga, do SPI e de quem recebe, todos funcionando no mesmo instante. Quanto sobra?

::: teorema Limites da disponibilidade de uma corrente
Sejam $A_1, \dots, A_k$ as disponibilidades das partes, e suponha que a corrente só funciona quando todas funcionam. Então a disponibilidade da corrente está entre $1 - \sum (1 - A_i)$ e $\min_i A_i$.
:::

::: demonstracao
A corrente não funciona melhor do que a pior parte, porque precisa dela: daí o limite de cima. O tempo em que ela falha é a união dos tempos em que cada parte falha, e a união nunca é maior que a soma: daí o limite de baixo.
:::

Dois bancos da categoria A, exatamente na meta de 99,5%, com o SPI em 99,9%, dão uma viagem entre 98,9% e 99,5%. Se as falhas forem independentes, o produto dá 98,9%. Entre um banco da categoria A e um da D, na meta de 95%, o produto cai para 94,4%. São mais de 40 horas por mês em que aquele par não consegue se pagar, com todos cumprindo a norma.

Duas conclusões práticas. A primeira: quando um cliente reclama que "o Pix do banco falha", vale separar as falhas por instituição do outro lado, porque uma parte do que ele vive está fora da casa. A segunda: a independência é uma hipótese otimista em certos dias. Bancos pequenos dividem provedores de tecnologia. Se dez deles usam o mesmo e ele cai, as dez falhas são uma só, e atingem ao mesmo tempo quem tentaria trocar de banco para escapar.

## Consertar agora ou no mês que vem: o que o índice não deixa ver
A decisão da primeira passada opõe o índice deste mês ao defeito que continua no aplicativo. Um modelo pequeno mostra o que cada lado compra. Suponha que o defeito possa derrubar o Pix com probabilidade $p$ em cada dia e que cada queda dure 2,5 horas, como a do dia 8. O conserto custa 1 hora de parada, agora ou depois. Esperar 10 dias acrescenta, em média, $10 \times p \times 2{,}5$ horas sem Pix.

| Chance de queda por dia | Horas a mais, em média, por esperar 10 dias | Chance de nova queda nos 6 dias que faltam |
|---|---|---|
| 2% | 0,5 | 11% |
| 5% | 1,25 | 26% |
| 10% | 2,5 | 47% |

A hora do conserto será gasta de qualquer jeito. Para quem usa, portanto, esperar nunca economiza nada: só acrescenta risco. O que se economiza é a posição do banco no mês. E nem isso é garantido, porque uma nova queda antes do dia 30 estoura a folga de 1,1 hora com ou sem conserto marcado.

O modelo tem três pontos fracos, e eles são o que se deve discutir. A chance $p$ é um palpite, e a equipe técnica precisa dizer de onde tirou o dela. Um conserto feito às pressas pode criar outro defeito. E a parada marcada pode ser feita às 3h, enquanto a queda escolhe a hora sozinha. O terceiro ponto reforça a pressa: pela tabela da seção anterior, uma hora marcada de madrugada atinge muito menos gente.

## O índice geral: como 29 indicadores viram um número
O manual junta tudo no **índice geral de ANS**, o IGA. ANS é acordo de nível de serviço. Indicadores de nível 1 valem dois pontos, e os de nível 2 valem um. O índice do mês é a fração dos pontos cumpridos, menos um desconto pelos repetentes: 1 ponto percentual por indicador de nível 1 e meio ponto por indicador de nível 2 que falhou também no mês anterior. O do trimestre é a média simples dos três meses. O valor de referência é 90% na categoria A, 86% na B, 83% na C, 80% na D e 65% para participantes indiretos [@bcbtempos, p. 24-26].

Contamos nas listas do manual 11 indicadores de nível 1 e 18 de nível 2 para um participante direto. A simulação supõe que todos se aplicam ao banco no mês.

```python rodar
def iga(falhas1, falhas2, repete1=0, repete2=0):
    pontos = 2 * (11 - falhas1) + (18 - falhas2)
    return 100 * pontos / 40 - repete1 - 0.5 * repete2


casos = [
    ("disponibilidade, 1o mes", iga(1, 0)),
    ("disponibilidade, todo mes", iga(1, 0, 1)),
    ("dois de nivel 1, 1o mes", iga(2, 0)),
    ("dois de nivel 1, todo mes", iga(2, 0, 2)),
    ("tres de nivel 2, todo mes", iga(0, 3, 0, 3)),
    ("quatro de nivel 2, todo mes", iga(0, 4, 0, 4)),
]
for nome, valor in casos:
    print(f"{nome:<28} {valor:5.1f}", "ok" if valor >= 90 else "abaixo")
```

Leia as duas primeiras linhas com calma. Falhar na disponibilidade, sozinha e para sempre, deixa o índice em 94. O banco continua acima da referência. Dois indicadores de nível 1 em falta permanente derrubam para 88, e aí ele fica abaixo. A diferença entre 90 e 88 vem inteira do desconto por repetição: ele existe para que uma falha crônica custe mais do que um tropeço.

Esse desenho tem nome na literatura de contratos: uma **cesta** de metas. Mogul e Wilkes observam que a cesta reflete melhor necessidades diferentes, e que pode ser manipulada por um fornecedor sem escrúpulos [@mogul2019, p. 1]. A manipulação possível aqui é a compensação. Um banco cumpre com folga os indicadores baratos e convive com a falta no caro. Se o painel da diretoria mostra só o IGA, a escolha fica invisível.

::: exemplo A frase que Sueli escreve quando o IGA está bom e a disponibilidade não
"No trimestre, o índice geral foi 94,3%, acima da referência de 90%. A disponibilidade ficou abaixo da meta nos três meses. O índice geral absorve essa falta. Quem usou o Pix não absorve." Números do caso fictício: 95 no primeiro mês e 94 nos dois seguintes dão média de 94,3.
:::

::: limite O que a simulação não diz
Ela segue o texto do manual e supõe os 29 indicadores aplicáveis. Um banco sem portabilidades no mês, por exemplo, pode ter menos. O próprio documento traz uma divergência: a lista da página 25 põe o envio das transações liquidadas dentro de casa no nível 1, e o histórico, na página 35, fala em incluí-lo na seção do nível 2. Seguimos a lista. O Banco Central pode apurar um descumprimento por outros caminhos. A leitura jurídica é da área responsável, e não desta aula.
:::

# linhas
## As seis instruções da disponibilidade, lidas uma por uma
A regra que decidiu o caso do Banco Alameda ocupa meia página do manual, em seis instruções [@bcbtempos, p. 18-19]. Cada uma resolve uma discussão que acontece no fechamento.

1. **Só o serviço transacional conta.** Transferir, pagar, receber. Do diretório de chaves, o DICT, só a consulta entra. Se o cadastro de chaves caiu e as pessoas continuaram pagando, o índice não se mexe.
2. **Conta dentro e fora do SPI.** Um Pix entre dois clientes do mesmo banco não passa pelo SPI. Mesmo assim ele entra. Quem mede só o canal com o Banco Central deixa parte da regra de fora.
3. **Conta o efeito conjunto, com parceiros.** Entram o provedor de tecnologia e o liquidante, qualquer que seja a origem da falha.
4. **Fica fora o que é do Banco Central.** SPI, DICT, a rede do sistema financeiro e o resto da infraestrutura dele. A palavra usada é indisponibilidade **ou instabilidade**, e ela abre uma dúvida que o exercício final explora.
5. **Fica fora o que é da pessoa.** A conexão dela, o aparelho e os aplicativos instalados nele.
6. **Fica fora a falta de dinheiro.** Um Pix recusado porque o banco não tinha saldo na conta de liquidação não é problema técnico. É um problema, e grave, de outra natureza, tratado em [aula:liquidez].

A quinta instrução merece uma leitura lenta. O aplicativo do próprio banco está instalado no aparelho da pessoa. Uma versão nova que trava em celulares antigos é falha do aparelho ou do banco? A terceira instrução responde: é uma parte sob responsabilidade do participante. No caso do dia 8, a queda veio da versão nova, e contou.

E há um silêncio. O manual não diz que porcentagem de falha transforma uma hora em hora parada. Para o SPI, ele diz: 80% dos pedidos, por mais de 36 segundos. Para o participante, fala em "efetivo funcionamento". Se 30% dos pagamentos falharam durante uma hora, o banco esteve disponível? Não encontramos a resposta no texto. A nossa sugestão é escrever o critério interno, usar o mesmo todos os meses, guardá-lo junto do índice e confirmá-lo com o regulador. Um critério que aparece depois do incidente parece desculpa, mesmo quando é bom.

## Uma categoria escolhida pelo ano passado
A meta de 99,5% não vale para todos. O manual põe cada participante em uma categoria pela sua parte nas transações do ano anterior: acima de 2,0%, A; entre 0,5% e 2,0%, B; entre 0,1% e 0,5%, C; o resto, D. O enquadramento vale de julho a junho [@bcbtempos, p. 19].

A regra tem uma lógica clara: a falha de quem carrega mais gente custa mais. Ela também cria degraus. Um banco com 1,9% das transações pode parar 7,2 horas em um mês de 30 dias. Com 2,1%, só 3,6. A meta fica duas vezes mais apertada por uma diferença de dois décimos. E existe um atraso. Um banco que cresceu muito em 2026 só muda de categoria em julho de 2027. Nesse intervalo, atende o público de um banco grande com a obrigação de um médio.

Para o planejamento, a consequência é direta: a previsão de crescimento do negócio é também uma previsão da meta. Quem está em 1,8% e crescendo deveria tratar 99,5% como a meta de hoje. O caminho para chegar lá pode levar mais tempo do que os meses até a mudança.

## O cronômetro do Pix tem dois donos por instante
Para medir velocidade, o manual desenha a vida de um Pix como uma sequência de instantes [@bcbtempos, p. 8-9]. O banco de quem paga recebe a confirmação ($t_{0'}$), monta a mensagem ($t_1$), o SPI a recebe ($t_{1'}$) e a entrega ao banco de quem recebe ($t_2$). Esse banco responde ($t_{3'}$), o SPI troca os saldos ($t_4$), avisa o banco de quem paga ($t_{5a}$), e a pessoa vê o resultado ($t_{6a}$).

O apóstrofo em alguns nomes é o detalhe importante. O mesmo acontecimento pode ser visto de dois lugares, e o manual proíbe subtrair o relógio de uma instituição do relógio de outra. Diferenças pequenas entre relógios distorceriam o indicador [@bcbtempos, p. 8]. Por isso cada indicador começa e termina na mesma casa:

| Trecho | Quem mede | Metade até | Cauda até |
|---|---|---|---|
| Banco de quem paga prepara ($t_1 - t_{0'}$) | SPI, com os carimbos da mensagem | 0,9 s | 95% em 1,5 s |
| Banco de quem recebe responde ($t_{3'} - t_2$) | SPI | 1,4 s | 95% em 2,3 s |
| Tempo dentro do SPI | Banco Central | 2,8 s | 99% em 4,6 s |
| Experiência de quem paga ($t_{6a} - t_{0'}$) | banco de quem paga | 6,0 s | 99% em 10,0 s |

Os valores são das páginas 10, 11 e 27 do manual. A tentação é somar as três primeiras linhas e comparar com a quarta. Não funciona.

::: teorema Percentil de soma não é soma de percentis
Existem tempos $X$ e $Y$, independentes, com percentil 99 igual a 0 e soma com percentil 99 igual a 100.
:::

::: demonstracao
Faça $X$ valer 100 com probabilidade 0,01 e 0 no resto. Faça $Y$ igual, independente de $X$. O percentil 99 é o menor valor que 99% dos casos não ultrapassam. Para $X$, 99% dos casos valem 0, então o percentil é 0. O mesmo vale para $Y$. A soma vale 0 só quando os dois valem 0, o que acontece com probabilidade $0{,}99^2 = 0{,}9801$. É menos que 0,99. Logo o percentil 99 da soma é 100.
:::

Na prática, isso quer dizer que cada elo pode estar dentro da sua meta e a cadeia fora. Quem responde pela cadeia é o banco de quem paga. O crescimento da cauda com o número de etapas é o assunto de [aula:cauda], e a média que a esconde, o de [aula:percentil].

## Tirar os piores casos melhora qualquer percentil
Duas linhas do manual são fáceis de pular. O indicador de resposta do banco recebedor **não** conta as operações interrompidas por esgotamento de tempo no SPI. E a experiência de quem paga também deixa fora as interrupções causadas pelo banco recebedor [@bcbtempos, p. 11]. Existe uma razão: o banco de quem paga não controla a demora do outro. Existe também um efeito aritmético.

::: teorema Retirar os maiores valores nunca aumenta um percentil
Seja uma lista de $n$ tempos, da qual saem os $r$ maiores. Para qualquer $p$, o percentil $p$ da lista reduzida é menor ou igual ao da lista original.
:::

::: demonstracao
Ponha a lista em ordem crescente. O percentil $p$ original é o item de posição $\lceil pn \rceil$. Sem os $r$ maiores, os $n - r$ restantes ficam na mesma ordem, e o percentil novo é o item de posição $\lceil p(n-r) \rceil$. Essa posição é menor ou igual à primeira. Como a lista é crescente, o valor também é.
:::

::: limite A condição importa
O resultado exige que saiam os **maiores**. Se sai um valor do meio, o percentil pode subir. Nos tempos 1, 5, 6 e 9, a mediana pela regra da posição é o segundo item, 5. Sem o 5, sobram 1, 6 e 9, e o segundo item é 6.
:::

O esgotamento de tempo cai no caso do teorema, porque as operações interrompidas são as que passaram do limite. Um banco que rejeita depressa o que está lento melhora o percentil sem acelerar nada. A defesa é sempre a mesma: ao lado do percentil, mostre **quantas operações ficaram fora** da conta e por quê. O percentil de 9,8 segundos com 0,02% de exclusões e o de 9,8 segundos com 3% de exclusões não são a mesma notícia.

## O percentil do Open Finance traz a receita, inclusive o arredondamento
O manual de APIs escreve o cálculo passo a passo. Junte os tempos de um dia. Multiplique 0,95 pelo número de requisições e arredonde para o inteiro mais próximo. Ponha os tempos em ordem crescente e leia o que está nessa posição. No exemplo oficial, com 10.555 requisições, a posição é 10.027 [@in615, p. 11].

Parece excesso de detalhe. Rob Hyndman e Yanan Fan escreveram, em 1996, um artigo inteiro sobre como os programas estatísticos calculam quantis de amostras [@hyndman1996]. Dois sistemas com os mesmos dados podem devolver percentis diferentes por usarem receitas diferentes. Com milhares de requisições, a diferença é pequena. Com 40, ela pode atravessar a meta. Antes de discutir com o regulador, confirme que os dois lados usam a mesma receita.

Há uma segunda incerteza, que a receita não elimina. O percentil observado em um dia é uma estimativa. Se os tempos fossem sorteios independentes de uma mesma distribuição, a posição do percentil verdadeiro na lista ordenada seguiria uma binomial. A conta dá estes intervalos de 95%:

| Requisições no dia | Posição da receita | O percentil 95 verdadeiro está, provavelmente, entre as posições |
|---|---|---|
| 100 | 95 | 90 e 100 |
| 1.000 | 950 | 936 e 964 |
| 10.555 | 10.027 | 9.983 e 10.072 |

Com 100 requisições, o intervalo vai do percentil 90 ao máximo do dia. Um dia "ruim" em um endpoint pouco usado pode ser acaso. Na vida real os tempos de uma mesma hora se parecem, e o intervalo verdadeiro é mais largo que o da tabela. Mogul e Wilkes propõem exatamente isso: definir metas com menos cabeça de advogado e mais cabeça de estatístico [@mogul2019, p. 1].

A norma já absorve parte do acaso. Na apuração mensal do desempenho, o endpoint está conforme se cumpriu o limite em 90% dos dias e se nos outros o percentil não passou de 120% do limite [@in615, p. 13]. A regra completa, com o que fazer quando não sobra folga, está em [aula:pixopen].

## Minuto a minuto: o que o limite de 95% deixa passar
A disponibilidade do Open Finance é calculada em dois andares [@in615, p. 13-14]. No primeiro, cada minuto recebe uma nota: requisições válidas com sucesso divididas pelo total de válidas. Abaixo de 95%, o minuto é indisponível. No segundo, contam-se os minutos. O exemplo oficial tem 1.390 minutos com movimento e 30 indisponíveis. O dia fica em $1360/1390 = 97{,}84\%$.

O limite cria um ponto cego que dá para medir. Um endpoint que falha em 4,9% das requisições, em todos os minutos do dia, tem todos os minutos acima de 95%. A disponibilidade diária é **100%**. Se ele recebe um milhão de requisições, 49 mil falharam. É o defeito que Hauer e colegas apontam nas medidas com limite: elas não são proporcionais à gravidade [@hauer2020, p. 547].

Há um segundo ponto cego, no minuto sem movimento. Ele é "indefinido" e sai da conta. Faz sentido para um endpoint que ninguém chamou de madrugada. Só que a requisição válida é definida pelo código de resposta: sucesso, erro do servidor, tempo esgotado informado pelo servidor ou dado recusado pela regra de negócio. Uma queda tão completa que a conexão nem se estabelece não devolve código nenhum. Se o consumidor não a registrar como erro, os minutos mais graves podem virar indefinidos. Esta leitura é da aula, e não do manual. A pergunta para a sua equipe é: como a recusa de conexão chega à plataforma que coleta as métricas?

A favor da norma, duas escolhas são boas. A manutenção programada conta como indisponibilidade. E o código que vale é o reportado por **quem consumiu**, e não por quem ofereceu; o dado do provedor só entra quando falta o do consumidor [@in615, p. 14]. É o oposto do Pix, em que o participante mede a si mesmo.

As duas metas também se completam. Os 95% diários permitem 72 minutos de parada em um dia. Os 99,5% em 90 dias permitem 648 minutos, ou 10,8 horas, no período. Quem tiver uma parada única de 10,8 horas cumpre a média longa e afunda a diária. Quem parar 60 minutos todos os dias cumpre a diária e afunda a longa. Uma pega o desastre, e a outra pega o desgaste.

## Uma meta que se move com os concorrentes
O monitoramento do Open Finance não olha só para velocidade e disponibilidade. O manual em vigor desde janeiro de 2026 acompanha também cadastro e certificação das interfaces, prazo de atendimento de chamados, envio de informações, qualidade dos dados e experiência do cliente [@in706, seção 2]. Um desses itens usa uma lógica diferente de todas as anteriores.

A **taxa de conversão** é a parte das pessoas que, mandadas para o próprio banco para autorizar o compartilhamento, terminam a autorização. O mínimo não é um número fixo. É 80% da média ponderada das **três maiores taxas** dos últimos três meses, com três pontos percentuais de tolerância [@in706, seção 2.6.2]. Se as três melhores têm média de 75%, o mínimo é 60%. Se elas melhorarem para 90%, sobe para 72%, sem que ninguém reescreva a norma.

Uma meta relativa resolve um problema que o regulador tem: ele não sabe de antemão qual taxa é possível. As melhores mostram. Ela traz dois riscos. Um banco pode piorar no ranking sem piorar no serviço, e o relatório precisa separar as duas coisas. E o número pode ser melhorado por um caminho ruim: uma tela de autorização mais curta converte mais, e pode converter porque a pessoa não entendeu o que autorizou. Conversão alta com arrependimento alto é um alerta. A jornada em si, com etapas e satisfação, é assunto de [aula:canaldigital].

## A contestação é uma corrente de relógios, e quase nenhum deles é o da pessoa
Os prazos que a primeira passada listou têm donos diferentes. Reunidos com os indicadores que os vigiam, ficam assim [@bcbtempos, p. 14-18; @guiamed, p. 14-16]:

| Etapa | Quem corre | Limite | Como é medido |
|---|---|---|---|
| Da reclamação à abertura do pedido | banco de quem pagou | 30 minutos | 95% dos casos |
| Bloqueio do dinheiro que ainda existe | banco de quem recebeu | imediato | sem percentil próprio no manual |
| Análise da notificação | banco de quem recebeu | 7 dias | 95% dos casos |
| Início da devolução | banco de quem pagou | 72 horas | prazo do guia |
| Devolução | cada banco com dinheiro bloqueado | 6 horas | 99% dos casos |

Some os limites: meia hora, sete dias, três dias e seis horas. São dez dias e seis horas e meia entre reclamar e receber, se todos usarem o prazo inteiro. Essa soma não aparece como indicador nas listas do manual. Cada elo é vigiado. A duração que a pessoa vive, do golpe à resposta, não é.

A etapa que decide tudo é a mais curta. O dinheiro costuma sair depressa da conta que o recebeu, e o bloqueio alcança só o saldo que ficou. Por isso o guia recomenda abrir o pedido em até dez minutos depois do atendimento, embora o indicador aceite trinta [@guiamed, p. 14]. Um relatório sério traz a distribuição desse primeiro tempo, e não só a frase "95% em 30 minutos".

# quebre
## Em outubro de 2025, a taxa de aceitação caiu de 24% para 11% em um mês
O defeito da primeira passada era um critério inventado dentro de casa. Existe um defeito mais sutil: o critério é oficial, a conta está certa, e o que se conta mudou.

O Banco Central publica, mês a mês, as contestações de Pix por fraude [@dadosmed]. Baixamos os 46 meses de janeiro de 2023 a outubro de 2026, em 28 de dezembro de 2026. Quatro linhas contam a história:

| Mês | Pix contestados | Aceitos | Taxa de aceitação | Aceitos por 100 mil Pix |
|---|---|---|---|---|
| Janeiro de 2023 | 208.924 | 140.713 | 67,4% | 6,4 |
| Setembro de 2025 | 1.243.163 | 298.706 | 24,0% | 4,9 |
| Outubro de 2025 | 3.455.707 | 367.824 | 10,6% | 5,7 |
| Outubro de 2026 | 4.072.500 | 350.094 | 8,6% | 4,8 |

De setembro para outubro de 2025, os pedidos foram multiplicados por 2,8. Os aceitos subiram 23%. A taxa caiu mais da metade.

```svg alt="Linha da taxa de aceitação de janeiro de 2023 a outubro de 2026: desce de 67 para 24 por cento até setembro de 2025 e cai para 11 por cento em outubro de 2025, onde há uma linha vertical com o texto botão no aplicativo; depois fica entre 7 e 11 por cento" legenda="Cada ponto é um mês. A linha vertical marca outubro de 2025, quando contestar pelo aplicativo virou obrigatório. Antes e depois dela, a taxa mede populações diferentes de pedidos."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M46 210.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="215.0" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><path d="M46 162.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="167.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><path d="M46 114.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="119.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><path d="M46 66.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="71.0" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><path d="M46.0 48.4L53.5 49.1L61.0 50.1L68.5 51.8L76.0 41.3L83.5 68.8L91.0 72.9L98.5 76.3L106.0 82.8L113.5 87.3L121.0 96.5L128.5 100.3L136.0 105.4L143.5 109.4L151.0 107.5L158.5 108.2L166.0 111.2L173.5 111.8L181.0 101.7L188.5 101.6L196.0 110.7L203.5 116.0L211.0 126.2L218.5 142.0L226.0 143.9L233.5 133.2L241.0 142.7L248.5 145.9L256.0 155.5L263.5 154.0L271.0 151.1L278.5 154.5L286.0 152.3L293.5 184.5L301.0 190.3L308.5 189.5L316.0 189.0L323.5 186.0L331.0 184.7L338.5 187.1L346.0 187.3L353.5 186.7L361.0 187.5L368.5 190.2L376.0 192.4L383.5 189.4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M289.8 30V210" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="283.75" y="46" font-size="15" text-anchor="end" fill="#facc15">botão no aplicativo</text><text x="282.0" y="142.333032755962" font-size="15" text-anchor="end" fill="#e6edf3">24%</text><text x="301.5" y="174.4545009168891" font-size="15" text-anchor="start" fill="#e6edf3">11%</text><text x="46.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2023</text><text x="136.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2024</text><text x="226.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2025</text><text x="316.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2026</text></svg>
```

O que aconteceu naquele mês está documentado. Em 1º de outubro de 2025, os aplicativos passaram a ter um botão para contestar [@forumpix2026, p. 40; @gestaopix2025, p. 10]. Antes, a pessoa precisava falar com o atendimento, e o atendimento filtrava. Depois, o pedido passou a sair direto. Um ano mais tarde, o próprio Banco Central apresentou os achados de uma consulta a 20 instituições e ao grupo de segurança: era preciso separar melhor fraude de não fraude na jornada, explicar mais na hora de abrir o pedido e criar uma pausa proporcional ao risco, sobretudo em valores baixos e em pedidos feitos logo após o pagamento [@forumpix2026, p. 40]. A versão nova dos requisitos vale a partir de março de 2027 [@forumpix2026, p. 5].

A nossa leitura, que é da aula, junta as duas coisas. Um salto tão desigual entre pedidos e aceites é o que se espera quando a porta alarga. Não é prova. Um estudo que quisesse prová-lo compararia instituições que já tinham o botão com as que ainda não tinham.

O que a série autoriza, e o que ela não autoriza:

- **Autoriza** dizer que o sistema recebe muito mais pedidos e aceita mais ou menos a mesma quantidade.
- **Não autoriza** dizer que os bancos ficaram mais duros. O número de aceitos por 100 mil transações quase não mudou.
- **Não autoriza** dizer que as pessoas passaram a mentir. Um pedido fora do escopo pode ser um pedido honesto que não tinha outro lugar para ir.
- **Não autoriza** comparar 2024 com 2026 sem avisar da mudança.

::: limite Outra mudança no mesmo período
O mecanismo de devolução ganhou uma versão nova, que rastreia o dinheiro por várias contas. Ela pôde ser usada a partir de 23 de novembro de 2025 e virou obrigatória em 2 de fevereiro de 2026, com dispensa de punição até 10 de maio [@voto7]. Na versão nova, um único pedido pode gerar notificações para vários bancos [@guiamed, p. 15]. A documentação dos dados diz que o total conta transações [@dicmed], e não esclarece se as transferências seguintes do dinheiro, alcançadas pelo rastreio novo, entram nele. É mais um motivo para não ler a série como uma linha contínua. O salto de outubro veio antes dessa mudança.
:::

## De cada R\$ 100 em contestações aceitas, onde o dinheiro ficou
A taxa de aceitação é a pergunta do banco. A pergunta da pessoa é outra: o dinheiro voltou? O mesmo conjunto de dados responde, e aqui o denominador muda para o **valor das contestações aceitas**. Em outubro de 2026 foram R\$ 775,4 milhões. A conta fecha até os centavos com as parcelas publicadas [@dadosmed].

| Destino | R\$ milhões | De cada R\$ 100 |
|---|---|---|
| Devolvido por inteiro | 50,9 | 6,57 |
| Devolvido em parte | 37,3 | 4,81 |
| O que faltou nas devoluções parciais | 230,4 | 29,71 |
| Não devolvido, conta sem saldo | 299,8 | 38,67 |
| Não devolvido, conta encerrada | 15,1 | 1,94 |
| Não devolvido, outros motivos | 141,9 | 18,30 |

Voltaram R\$ 11,38 de cada R\$ 100. A maior parcela, somando a conta sem saldo e o que faltou nas parciais, é dinheiro que já tinha ido embora quando alguém tentou bloquear.

```svg alt="Barra de cem reais dividida: 11 devolvidos, 30 que faltaram nas devoluções parciais, 39 em conta sem saldo, 2 em conta encerrada e 18 por outros motivos" legenda="A barra inteira são R$ 100 em contestações aceitas em outubro de 2026. Só a primeira parte voltou para quem perdeu. A segunda e a terceira são dinheiro que saiu antes do bloqueio."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="14.0" y="16" width="40.3" height="46" fill="#1f7a57"/><rect x="56.3" y="16" width="108.5" height="46" fill="#7a5a12"/><rect x="166.9" y="16" width="141.9" height="46" fill="#9f3a40"/><rect x="310.7" y="16" width="5.2" height="46" fill="#64748b"/><rect x="317.9" y="16" width="66.1" height="46" fill="#54407a"/><rect x="14" y="80" width="18" height="18" rx="3" fill="#1f7a57"/><text x="42" y="94" font-size="16" text-anchor="start" fill="#e6edf3">devolvido</text><text x="386" y="94" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 11,38</text><rect x="14" y="108" width="18" height="18" rx="3" fill="#7a5a12"/><text x="42" y="122" font-size="16" text-anchor="start" fill="#e6edf3">faltou na parcial</text><text x="386" y="122" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 29,71</text><rect x="14" y="136" width="18" height="18" rx="3" fill="#9f3a40"/><text x="42" y="150" font-size="16" text-anchor="start" fill="#e6edf3">conta sem saldo</text><text x="386" y="150" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 38,67</text><rect x="14" y="164" width="18" height="18" rx="3" fill="#64748b"/><text x="42" y="178" font-size="16" text-anchor="start" fill="#e6edf3">conta encerrada</text><text x="386" y="178" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 1,94</text><rect x="14" y="192" width="18" height="18" rx="3" fill="#54407a"/><text x="42" y="206" font-size="16" text-anchor="start" fill="#e6edf3">outros motivos</text><text x="386" y="206" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 18,30</text></svg>
```

Agora repare no nome do campo que o Banco Central publica: "percentual de devolução", 11,38%. É um número correto e incompleto. Ele não conta quem não reclamou, nem o valor dos pedidos recusados, que o conjunto não informa. Uma manchete que diga "de cada R\$ 100 em golpes, R\$ 11 voltam" troca o denominador sem avisar. O certo é "de cada R\$ 100 em contestações **aceitas**".

No ano móvel, a leitura melhora um pouco. De outubro de 2024 a setembro de 2025, voltaram 8,8% do valor aceito. De outubro de 2025 a setembro de 2026, 12,0%. As duas somas são nossas, com os dados publicados. A taxa de aceitação caiu e a de recuperação subiu no mesmo período. Quem mostra só uma das duas conta metade da história, e escolhe qual.

## O Reino Unido devolve 89%, e a comparação direta engana
O regulador britânico de pagamentos publica um painel parecido. Entre outubro de 2024 e junho de 2026, 89% do valor perdido em golpes de transferência **dentro do escopo da regra** foi reembolsado. De 528,4 mil pedidos, 362,3 mil estavam no escopo. E 82% dos casos foram encerrados em cinco dias úteis [@psr2026].

A tentação é escrever "lá, 89%; aqui, 11%". Os dois números medem mecanismos diferentes:

| Pergunta | Brasil, mecanismo de devolução | Reino Unido, reembolso obrigatório |
|---|---|---|
| De onde vem o dinheiro? | da conta que recebeu, até o saldo que houver | das instituições de pagamento |
| O que o número mede? | quanto se conseguiu recuperar | quanto a regra mandou pagar e foi pago |
| Quem fica com o prejuízo que sobra? | a pessoa, salvo outro caminho | em geral, as instituições |
| O que o banco ganha ao prevenir? | menos notificações e menos punição | menos dinheiro saindo do próprio caixa |

O percentual britânico é alto porque a regra transferiu a perda. O brasileiro é baixo porque o mecanismo só alcança o que ficou na conta. Jo Braithwaite analisou a regra britânica e a considera valiosa, com a ressalva de que a cobertura é problemática diante da variedade dos golpes e de que falta uma resposta mais articulada [@braithwaite2024].

Qual é melhor? Depende do que se quer. Reembolso obrigatório protege a vítima e dá ao banco um motivo financeiro para prevenir. Também encarece o serviço para todos e pode atrair pedido falso. No Brasil, a escolha seria do regulador e do legislador, e um indicador não a decide. O que o indicador pode fazer é não esconder que existe uma escolha.

A pessoa que não recuperou o dinheiro pelo mecanismo tem outros caminhos, como a ouvidoria, os órgãos de defesa do consumidor e a Justiça. O guia se ocupa da devolução entre instituições, e não esgota os direitos de ninguém. Para um caso concreto, procure a defensoria pública ou uma advogada.

## A mesma política vale 92% ou 65%, conforme o denominador
O caso britânico permite ver as sete cláusulas em ação fora do banco. O regulador contratou a consultoria Frontier Economics para avaliar a política, e o relatório saiu em julho de 2026 [@frontier2026]. Compare três leituras sérias do mesmo assunto:

| Fonte | O que põe no denominador | O que encontra |
|---|---|---|
| Painel do regulador, segundo trimestre de 2026 | valor dos pedidos **dentro** da regra | 92% reembolsados |
| Avaliação da Frontier, primeiro ano | valor de **todos** os golpes desse tipo no sistema | de 54% para 65% |
| Avaliação da Frontier, por instituição | o mesmo, banco a banco | de 21% a 94% |

Nenhuma está errada. A primeira responde se as instituições cumprem a regra. A segunda responde quanto do prejuízo volta para as pessoas. A terceira mostra que a média esconde experiências opostas, e os autores avisam que parte da variação vem do modo como cada banco registra os casos [@frontier2026, p. 10].

A cláusula do tempo também separa as fontes. A Frontier conta pela data em que o golpe aconteceu, e a associação dos bancos, pela data em que o caso foi encerrado. As duas tendências ficaram opostas, como mostra [aula:bancocanais], que discute também o que a regra causou.

## O dicionário de dados responde a duas perguntas e deixa uma fórmula em dúvida
E a série brasileira, conta o quê e em que data? O site do conjunto não diz. A documentação técnica diz [@dicmed]. O número de contestados conta **transações Pix**, e não pessoas nem pedidos. O mês é aquele em que a **notificação de infração foi criada**, e não o do golpe. Quem caiu em julho e reclamou em setembro está em setembro.

A mesma leitura traz duas surpresas. O valor devolvido **não** inclui as devoluções parciais que a norma prevê para depois, se a conta do recebedor voltar a ter saldo. Os 11,38% são, portanto, um piso. E a fórmula escrita para "contestações aceitas a cada 100 mil" manda dividir as **contestadas**. Refizemos a conta de outubro de 2026 com as 7.367 milhões de transações liquidadas no SPI. Com as aceitas, dá 4,752, o valor publicado. Com as contestadas, daria 55,3. O valor publicado combina com o nome do indicador, e a fórmula escrita não. A leitura mais provável, que é desta aula, é um engano de redação no documento consultado em 28 de dezembro de 2026. Se a sua decisão depende desse número, pergunte ao Banco Central.

O achado é pequeno e ensina um hábito. Leia a definição e refaça uma linha. Uma definição que ninguém recalcula pode ficar errada por anos sem que ninguém perceba.

## O indicador de prazo premia a resposta rápida, certa ou errada
Os indicadores de contestação das páginas 14 e 15 do manual têm algo em comum: todos medem **tempo**. Nenhum mede se a análise acertou. Um banco que recusa tudo em dois dias cumpre o de sete dias com folga.

Isso não quer dizer que os bancos façam isso. Quer dizer que o indicador não perceberia. O Banco Central mostra saber do problema. Ele trabalha em critérios mínimos para definir "fundada suspeita de fraude", e reconhece que hoje eles ficam a cargo de cada instituição, o que gera comportamentos diferentes [@gestaopix2025, p. 25]. Em novembro de 2026, esses critérios ainda estavam na lista de ações para 2027 [@forumpix2026, p. 28].

Enquanto a regra não vem, um banco pode medir o acerto por conta própria. Sorteie todo mês 100 recusas. Dê os casos a duas pessoas que não participaram da decisão, sem mostrar o resultado. Conte em quantas elas discordam do banco. Vinte discordâncias em cem dariam um intervalo de 95% de aproximadamente 13% a 29%, largo e suficiente para decidir se o assunto merece uma sala. A troca entre barrar fraude e incomodar gente honesta está em [aula:bancocanais].

## A multa conhece o tamanho do banco, e mesmo assim pesa mais no pequeno
A sétima cláusula do indicador é a consequência. O Manual de Penalidades de 2025 fixa um valor-base de R\$ 50 mil a R\$ 100 mil para quem descumpre os acordos de nível de serviço, multiplicado por um fator que cresce com os ativos da instituição [@res507, art. 18 e anexo II]. A tabela mostra o maior valor-base possível em cinco das sete faixas, antes de aumentos e reduções, comparado com o ativo no topo da faixa. As contas são nossas.

| Ativo total | Fator | Valor-base máximo | Peso no topo da faixa |
|---|---|---|---|
| até R\$ 10 milhões | 1 | R\$ 100 mil | 1% do ativo |
| de R\$ 100 milhões a R\$ 1 bilhão | 3 | R\$ 300 mil | 0,03% |
| de R\$ 10 bilhões a R\$ 100 bilhões | 10 | R\$ 1 milhão | 0,001% |
| de R\$ 100 bilhões a R\$ 1 trilhão | 100 | R\$ 10 milhões | 0,001% |
| acima de R\$ 1 trilhão | 500 | R\$ 50 milhões | menos de 0,005% |

O fator existe para que a multa não seja troco para o grande. Mesmo com ele, o peso relativo é muito maior no pequeno. Para um banco enorme, pagar poderia sair mais barato do que manter um segundo ambiente. A multa, portanto, não explica sozinha por que os grandes cuidam da disponibilidade. Clientes que vão embora, a publicidade da decisão e a possibilidade de penalidades mais graves pesam também.

Para quem escreve o caso de investimento, fica um conselho: não justifique disponibilidade pela multa. A conta costuma dar errado, e ela ensina à diretoria que descumprir é uma opção com preço. O argumento forte está na coluna das pessoas e no custo por hora parada do próprio negócio.

## Meta com limite muda o que as pessoas fazem, e nem sempre para pior
Gwyn Bevan e Christopher Hood examinaram as metas do serviço público de saúde inglês nos anos 2000. Para eles, governar por metas supõe que a parte medida representa o todo e que nem os problemas de medida nem a manipulação importam. Eles testam essa suposição contra sucessos relatados, problemas de medida e casos de jogo com os números [@bevan2006].

A história não termina aí. Jonathan Gruber, Thomas Hoe e George Stoye estudaram a meta inglesa de atender em até quatro horas no pronto-socorro. Ela distorceu decisões: houve mais tratamento e mais internação. Também reduziu em 21 minutos o tempo dos pacientes afetados e, na estimativa deles, a mortalidade em 14%. A conclusão é que limitar os médicos pode salvar vidas a um custo aceitável, apesar da distorção [@gruber2023].

Os dois trabalhos falam de hospitais, e lemos só os resumos. O que se leva para o banco é a forma da pergunta. "A meta causou distorção?" é a pergunta errada, porque quase toda meta causa. A pergunta útil é "o que melhorou para quem usa compensa o que se distorceu?". Para respondê-la é preciso medir as duas coisas. As formas de prever a distorção estão em [aula:goodhart].

## Quem anota o próprio tempo
Mogul e Wilkes tiram uma conclusão incômoda da relação entre cliente e fornecedor: o cliente não deveria confiar no fornecedor para dizer se ele cumpre as próprias metas, e deveria preferir medidas que possa verificar sozinho [@mogul2019, p. 3]. No Pix, o índice de disponibilidade é apurado pelo participante. O Banco Central pode pedir explicações e comparar com o que vê [@bcbtempos, p. 19-20].

A Europa escolheu outro remédio para as interfaces abertas dos bancos: a publicação. As instituições têm de pôr no próprio site, a cada trimestre, as estatísticas de disponibilidade e desempenho da interface dedicada e, ao lado, as da interface que os clientes delas usam [@eba2023]. A comparação lado a lado é engenhosa. Se o aplicativo do banco funciona e a porta para os concorrentes falha, a diferença aparece.

No Brasil, há sinal de que o monitoramento do Open Finance nasceu de um problema real. Em dissertação na Universidade Federal do Ceará, Eduardo Melo entrevistou 25 profissionais de um dos cinco maiores bancos do país. Ele registra que o próprio regulador, em 2022, justificou a mudança de norma dizendo que a estrutura provisória não tinha sido efetiva em monitorar e coibir descumprimentos [@melo2023, p. 52]. Entre os assessores técnicos ouvidos, 17% disseram que algumas instituições não se esforçavam o bastante para transmitir os dados no padrão [@melo2023, p. 72]. São percepções de um banco sobre os outros, e devem ser lidas assim. A regra vigente em 2026 prevê relatório de desconformidade em cinco dias úteis, plano de adequação se o problema se repete em três períodos e comunicação ao Banco Central se volta depois do plano [@in706].

Procuramos o índice de disponibilidade do Pix por instituição nas páginas e nos dados abertos do Banco Central que consultamos. Não encontramos nesta busca. O do SPI, que é do próprio Banco Central, está lá, mês a mês e evento a evento.

## Quem não aparece em nenhum desses números
**Quem não reclamou.** Ricardo Resende do Nascimento estudou os registros policiais do chamado golpe do Pix no Distrito Federal, de 2020 a 2023. Foram 23.205 em 2023, ou 43% dos estelionatos registrados [@nascimento2025, p. 27]. Ele avisa que o número subestima o problema, porque só conta quem foi à delegacia [@nascimento2025, p. 33-34]. O estudo encontrou mais vítimas entre pessoas com escolaridade alta. Como quem tem mais escolaridade também pode registrar mais, a associação merece cautela.

**Quem recebeu dinheiro honesto e teve a conta bloqueada.** O bloqueio alcança o vendedor de boa-fé até que alguém olhe o caso. Em outubro de 2026, os bancos seguraram por precaução 2,43 milhões de Pix suspeitos. Liberaram 1,35 milhão e devolveram 1,08 milhão [@dadosmed]. Mais da metade das transações seguradas, portanto, seguiu seu caminho depois de uma espera que pode chegar a 72 horas [@gestaopix2025, p. 11]. Para quem vende de dia para comer à noite, essa espera é uma medida que falta no painel.

**Quem desistiu antes de tentar.** Uma pessoa que viu o Pix falhar na semana passada e voltou a levar dinheiro no bolso não gera erro, nem contestação, nem pedido. Para todos os índices desta aula, ela está bem atendida.

# agora
## Quatro exercícios de leitura e de conta
Todos os casos são fictícios. Resolva no papel antes de abrir a solução.

::: exercicio 1. A folga em um mês de 31 dias
Quantas horas de parada cabem na meta mensal de disponibilidade de cada categoria do Pix, em um mês de 31 dias? O que acontece com a folga em fevereiro?
:::

::: solucao
São $31 \times 24 = 744$ horas. A categoria A permite 0,5%, ou 3,72 horas. A B, 1,0%, ou 7,44. A C, 1,5%, ou 11,16. A D, 5,0%, ou 37,2.

Fevereiro de 28 dias tem 672 horas, e a folga da categoria A cai para 3,36. A mesma parada de 3,5 horas cumpre a meta em março e a descumpre em fevereiro. Uma folga escrita em horas no painel precisa mudar com o mês.
:::

::: exercicio 2. O mês que carrega o passado
O SPI de um país fictício usa a regra de três meses, com meta de 99,9% e meses de 30 dias. Houve 100 minutos de parada em janeiro e nada em fevereiro. Quantos minutos cabem em março? E em abril, se março fechar com zero?
:::

::: solucao
Três meses têm $90 \times 1440 = 129.600$ minutos, e 0,1% disso são 129,6. Janeiro já usou 100. Em março, a janela ainda contém janeiro: cabem 29,6 minutos. Em abril, janeiro saiu. Com fevereiro e março zerados, cabem 129,6.

O exercício mostra o lado disciplinador da janela longa. O mês seguinte a um desastre tem pouca folga, e é justamente quando a equipe quer fazer mudanças para corrigir a causa.
:::

::: exercicio 3. O índice geral de um banco da categoria B
No mês, o banco falhou na disponibilidade, que já tinha falhado no mês anterior. Falhou também, pela primeira vez, no percentil 99 da experiência de quem paga. E falhou em dois indicadores de nível 2, um deles repetido. Calcule o IGA do mês e compare com a referência de 86%. Suponha os 29 indicadores aplicáveis.
:::

::: solucao
No nível 1, cumpriu 9 de 11: 18 pontos. No nível 2, 16 de 18: 16 pontos. São 34 de 40, ou 85%. O desconto é de 1 ponto pelo nível 1 repetido e 0,5 pelo nível 2 repetido. O IGA do mês é 83,5%, abaixo de 86%.

A comparação formal é feita com o índice do trimestre, e não com o do mês. Um mês de 83,5% seguido de dois de 95% dá média de 91,2%, acima da referência. O número do mês serve de alerta, e o manual o chama de acompanhamento.
:::

::: exercicio 4. Quantos dias no limite cabem em 90
Um endpoint do Open Finance teve $x$ dias com disponibilidade de exatamente 95% e os outros com 100%. Qual é o maior $x$ que ainda cumpre a média de 99,5% em 90 dias? Depois, encontre um caso que cumpre a meta diária em todos os dias e descumpre a longa sem nenhum dia abaixo de 99%.
:::

::: solucao
A média é $100 - 5x/90$. Para ser pelo menos 99,5, é preciso $5x/90 \le 0{,}5$, ou $x \le 9$. Com 9 dias, a média é exatamente 99,5%. Com 10, cai para 99,44%.

Para a segunda parte, tome 90 dias iguais a 99,4%. Nenhum dia assusta, todos passam com folga nos 95%, e a média longa é 99,4%. São 8,6 minutos por dia. O desgaste é invisível no alarme diário, e por isso a meta longa existe.
:::

## Dois exercícios de análise
::: exercicio 5. A taxa que cai enquanto uma parte sobe
Antes do botão no aplicativo, um banco recebia 1.000 contestações por mês, todas pelo atendimento, e aceitava 300. Depois, recebe 800 pelo atendimento e aceita 260. Pelo botão chegam 3.200, e aceita 160. A diretora pergunta: "Ficamos piores em reconhecer vítimas?". Responda com números e diga que dado falta.
:::

::: solucao
A taxa geral caiu de 30% para $420/4000 = 10{,}5\%$. Pelo atendimento, subiu de 30% para 32,5%. O botão tem taxa de 5% e responde por 80% dos pedidos. A queda vem da composição.

Separe os efeitos. Se os 800 do atendimento tivessem mantido os 30%, seriam 240 aceites, e foram 260. O banco reconhece hoje 420 casos, contra 300. Em número de pessoas atendidas, melhorou.

A resposta ainda não está completa. Pode ser que os casos mais claros tenham ficado no atendimento e os confusos tenham ido para o botão, e aí a alta de 30% para 32,5% também é composição. E os 3.040 recusados do botão podem conter vítimas que não souberam explicar o golpe em uma tela. Falta uma amostra de recusas revista por outra equipe, nos dois canais. Sem ela, a frase honesta é: "aceitamos mais gente e não sabemos quantas vítimas recusamos". A família desse problema está em [aula:taxabase].
:::

::: exercicio 6. Prove quando a exclusão do SPI pode prejudicar o banco
O índice do participante é $hf/hp$. Suponha que a exclusão das falhas do SPI possa ser feita de dois jeitos. No jeito 1, as horas do SPI contam como funcionamento. No jeito 2, elas saem do numerador e do denominador. Seja $H$ o total de horas do mês, $b$ as horas paradas do banco e $s$ as do SPI, sem sobreposição. Qual dos dois dá índice maior? A primeira passada usou qual?
:::

::: solucao
No jeito 1, o índice é $(H - b)/H = 1 - b/H$. No jeito 2, é $(H - s - b)/(H - s) = 1 - b/(H - s)$. Como $H - s < H$ quando $s > 0$, a fração $b/(H-s)$ é maior ou igual a $b/H$. O jeito 1 dá um índice maior ou igual, com igualdade quando $b = 0$ ou $s = 0$.

A primeira passada usou o jeito 1: $717{,}5/720 = 99{,}65\%$. Pelo jeito 2, seria $716/718{,}5$, que também dá 99,65% com duas casas. A diferença cresce com $s$: com 100 horas de SPI parado, 3,3 horas do banco dão 99,54% em um jeito e 99,47% no outro. O manual diz que a indisponibilidade do SPI não deve ser considerada no cálculo, e define $hp$ como as horas em que o serviço deveria estar aberto, todos os dias, o dia inteiro. Lemos isso como o jeito 1. É leitura da aula, e a escolha precisa ficar escrita no seu critério.
:::

## Caso de qualificação: 70 minutos que decidem o trimestre
O mês tem 30 dias. O Banco Alameda, fictício e da categoria A, chega ao fechamento com 2,9 horas de parada confirmada. Falta decidir um incidente do dia 27, que envolve o prestador de tecnologia. As fontes discordam:

- O monitor do banco, que testa o aplicativo de fora a cada minuto, registra falha das 14h00 às 15h10.
- O prestador informa, em relatório assinado, falha das 14h00 às 14h40.
- O Banco Central registrou instabilidade no SPI das 14h20 às 14h50.
- O atendimento recebeu 1.900 ligações entre 14h05 e 15h30. A média da faixa é 210.
- O gerente do prestador lembra que o contrato prevê desconto se a parada passar de uma hora.
- A disponibilidade já falhou nos dois meses anteriores.

**Tarefa.** Escreva o parecer para a diretoria: que duração entra na conta, com que fundamento, qual é o índice, o que é relatado ao regulador e o que muda no processo.

::: solucao Comentada, com três respostas defensáveis
**A folga.** São 3,6 horas, e 2,9 já foram usadas. Restam 0,7 hora, ou 42 minutos.

**Leitura A, a pessoa como medida.** O serviço esteve fora para quem usa por 70 minutos. Durante a instabilidade do SPI, o serviço já estava parado por causa do prestador, então a falha não decorreu do SPI. Entram 70 minutos. Total de 4,07 horas, índice de 99,44%. Meta não cumprida.

**Leitura B, a exclusão literal.** O manual exclui a indisponibilidade que decorre de instabilidade no SPI. Das 14h20 às 14h50, um Pix não teria sido concluído mesmo com o banco perfeito. Saem 30 minutos e entram 40. Total de 3,57 horas, índice de 99,50%. Meta cumprida, por 2 minutos.

**Leitura C, causa por trecho.** Das 14h00 às 14h20, só o prestador falhou: entram 20 minutos. Das 14h20 às 14h40, falharam os dois. Das 14h40 às 14h50, o prestador diz que tinha voltado, e a falha restante seria do SPI: saem 10. Das 14h50 às 15h10, o monitor vê falha e ninguém a explica: entram 20, porque o que não tem causa provada fica na conta. O trecho dos dois é o ponto em disputa. Contado, dá 60 minutos e 99,46%. Excluído, dá 40 minutos e 99,50%.

**O que uma boa resposta faz.** Escolhe uma leitura e mostra as outras. Nota que a leitura B depende de instabilidade e parada serem a mesma coisa, o que precisa de prova: que parte dos pedidos o SPI estava recusando? Desconfia da coincidência entre o relatório do prestador e o limite de uma hora do contrato, sem acusar ninguém, e pede os registros brutos. Usa as ligações como sinal de que as pessoas sentiram a falha depois das 14h40. Relata ao regulador o critério junto com o número. E percebe que a diferença entre 99,44% e 99,50% é pequena para quem usa e grande para o banco, o que é um motivo para a decisão não ser tomada por quem ganha com ela.

**A nossa recomendação** é a leitura A, com nota explicativa sobre o SPI. A disponibilidade falha há dois meses. Salvar o terceiro com um argumento de 2 minutos adia a conversa que o banco precisa ter com o prestador. Quem escolher a B com os registros do SPI em mãos também está em terreno defensável.
:::

**Critérios de correção**, em dez pontos:

| Critério | Pontos |
|---|---|
| Calcula a folga restante e os índices sem erro | 2 |
| Separa sobreposição de causa, e trata a causa não provada | 2 |
| Cita a instrução do manual que sustenta cada exclusão | 2 |
| Aponta o conflito de interesse no relatório do prestador e pede o dado bruto | 1 |
| Diz o que as pessoas viveram, além do índice | 1 |
| Propõe mudança de processo: relógio único, prova na hora, critério escrito | 1 |
| Declara a incerteza e não esconde a leitura contrária | 1 |

## A folha de fechamento, preenchida
Este modelo reúne as sete cláusulas e cabe em uma página. Os dados são do Banco Alameda no mês da primeira passada.

| Campo | Preenchido |
|---|---|
| Indicador e pergunta | Disponibilidade do Pix. Cumprimos a obrigação do mês? |
| Regra e versão | Manual de Tempos do Pix, versão 7.0, seção 4.3. Lida em 28/12/2026 |
| Período e base | Mês de 30 dias, 720 horas, sem desconto de manutenção |
| Entrou | Dia 8, 2,5 horas, versão nova do aplicativo. Prova: registro do monitor |
| Ficou fora, e por qual instrução | Dia 21, 1,5 hora, falha do SPI, instrução "d". Prova: aviso do Banco Central e anotação das 14h10 |
| Critério de "fora do ar" | Mais de 20% dos pagamentos com erro por 1 minuto. Critério interno, aprovado em janeiro |
| Resultado | 99,65%, meta de 99,5%, sobra de 1,1 hora |
| O que as pessoas viveram | 4 horas sem Pix. Tentativas perdidas, estimadas pelo perfil do mesmo dia da semana |
| Efeito no índice geral | Nenhuma falha de nível 1 neste indicador, sem repetição |
| Quem apurou e quem revisou | Rute apurou. Sueli revisou. Nenhuma das duas recebe bônus por este número |

O critério de 20% por um minuto é inventado para o exemplo. O banco precisa escolher o seu e defendê-lo.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** A criação do botão de contestação mudou o número de vítimas que recuperam dinheiro, ou só o número de pedidos?

**Dado.** A série mensal pública do Banco Central, de janeiro de 2023 em diante [@dadosmed], com pedidos, aceites, valores e devoluções.

**Método.** Série temporal interrompida, com a quebra em outubro de 2025. O resultado principal é o valor devolvido por 100 mil transações, e não a taxa de aceitação, que muda por construção. Estime o nível e a inclinação antes e depois, com erro que admita meses parecidos com os vizinhos. Repita com a quebra em um mês falso, como abril de 2025. Se o efeito aparecer também ali, desconfie do método.

**Ameaças.** São 33 meses antes e menos de 15 depois. A versão nova do mecanismo entrou logo em seguida e pode ser responsável por parte do efeito. A série é do país inteiro, sem grupo de comparação. O fim de ano tem mais compras e mais golpe.

**O que fortaleceria.** Dados por instituição, obtidos por pedido de acesso à informação ou por convênio, comparando quem já tinha o botão antes da obrigação com quem não tinha.

# lembrar
## O que está em disputa
**Medir a hora ou medir a pessoa.** O índice por horas é auditável, barato e trata todas as horas do mesmo modo. A medida por pessoa, defendida por Hauer e colegas, representa melhor quem usa, e eles relatam que levaram cerca de um ano para implantá-la nos próprios serviços [@hauer2020, p. 555]. O argumento a favor do índice atual é forte para fiscalizar centenas de instituições. O argumento a favor da outra medida é forte para decidir o que consertar. A posição da aula é usar as duas, cada uma na sua conversa.

**Publicar por instituição ou guardar.** A Europa publica estatísticas das interfaces banco a banco [@eba2023]. Publicar ajuda a pessoa a escolher e cria pressão. Também cria incentivo para definir "fora do ar" de forma generosa. A avaliação britânica esfria as expectativas dos dois lados: os dados de golpe publicados banco a banco serviram mais para comparação interna do que para mover investimento, e não apareceu sinal claro de clientes trocando de banco por causa deles [@frontier2026, p. 31]. Uma saída intermediária é publicar junto o critério de cada banco e as exclusões que ele fez.

**Recuperar ou reembolsar.** O número baixo de devolução do Brasil é consequência de um mecanismo que só alcança o saldo restante. Melhorar o rastreio, como faz a versão nova, tenta recuperar mais. Reembolsar muda quem paga. São políticas diferentes, e as duas podem falhar: a primeira por chegar tarde, a segunda por enfraquecer o cuidado ou encarecer o serviço. No painel britânico, 3% dos pedidos foram recusados por falta de cuidado da pessoa, e o regulador não vê sinal de que elas tenham ficado menos cuidadosas [@psr2026]. A avaliação contratada também não achou evidência de menos cautela, e acrescenta que só 24% das pessoas sabiam que a política existia [@frontier2026, p. 40]. Quem não conhece a proteção não pode ter ficado mais descuidado por causa dela. O teste de verdade virá se o conhecimento crescer.

## Problemas em aberto, com um caminho para cada um
::: aberto O que é "fundada suspeita de fraude"?
O Banco Central declara que os critérios ficam hoje com cada instituição e que isso gera comportamentos diferentes [@gestaopix2025, p. 25]. **Como investigar:** entregar os mesmos 200 casos a analistas de várias instituições e medir a concordância. **Dado:** casos reais sem identificação. **Ameaça:** quem aceita participar pode ser quem já analisa melhor. **O que mudaria a conclusão:** concordância alta mostraria que o problema é de incentivo, e não de definição.
:::

::: aberto Quanto do pedido recusado é vítima sem prova?
Nenhum dado público que lemos permite separar o pedido fora do escopo da vítima que não soube explicar. **Como investigar:** revisar às cegas uma amostra de recusas e acompanhar as que voltaram pela Justiça. **Ameaça:** quem vai à Justiça é diferente de quem desiste.
:::

::: aberto A falha do Pix muda o que a pessoa carrega na carteira?
Modelos recentes tratam a confiança como parte da adoção. João Pedro Malim Franco e Márcio Laurini propõem um prêmio de confiabilidade da tecnologia e o estimam com dados do Pix; o prêmio cai à medida que o uso se espalha [@malim2026]. É um texto para discussão, e lemos o resumo. **Como investigar:** comparar saques em cidades mais e menos atingidas por uma falha regional. **Ameaça:** a falha pode coincidir com outros problemas locais, como falta de energia.
:::

## O que mudaria as conclusões desta aula
- Uma versão nova do manual que defina, para o participante, a porcentagem de erro que caracteriza indisponibilidade. A seção "Linha a linha" perderia o seu silêncio.
- A publicação do índice por instituição, que permitiria verificar se há concentração suspeita logo acima de 99,5%.
- Uma nota do Banco Central que diga se as transferências alcançadas pelo rastreio novo entram no total de contestados. A leitura da série em 2026 poderia mudar.

## Seis perguntas para a segunda-feira
1. Qual versão do manual calculou o último número que apresentamos?
2. O que ficou de fora da conta neste mês, por qual instrução, e onde está a prova?
3. Nosso critério de "fora do ar" foi escrito antes ou depois do primeiro incidente do ano?
4. Que indicador está em falta há mais de um mês, escondido por um índice geral bom?
5. Quantas pessoas tentaram e não conseguiram, e a que horas?
6. De cem recusas de contestação sorteadas, quantas outra pessoa teria aceitado?

## Quando esta ferramenta não ajuda
O índice regulado não serve para comparar bancos com critérios diferentes, avaliar a equipe de plantão nem decidir se um caso concreto merece devolução. Ele também não serve para dizer que um serviço é bom. Ele responde se uma obrigação foi cumprida, por uma definição, em um período. É uma pergunta estreita, e vale muito respondê-la direito.
