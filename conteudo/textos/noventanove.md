# ideia
## Um nove a mais não soma: divide por dez
Fausto ofereceu "mais um nove" como quem oferece uma cobertura no sorvete. A escada dos noves engana porque a parte que importa é a que **falta**. De 99% para 99,9%, o que pode faltar cai de 1% para 0,1%. De 99,9% para 99,99%, cai para 0,01%. Cada degrau divide por dez o tempo parado, e quase sempre multiplica o trabalho.

::: definicao Disponibilidade, falta e número de noves
Em uma janela de duração $J$, com $P$ de tempo parado, a **disponibilidade** é $A = 1 - P/J$ e a **falta** é $u = P/J$.

O **número de noves** é $n = -\log_{10} u$. Com $u = 0{,}0001$, são 4 noves.
:::

A fórmula tem uma utilidade inesperada: permite noves quebrados. A parada de 20 minutos de Barra Alegre dá 3,3 noves na conta do mês e 4,4 na conta do ano. A mesma manhã, no mesmo ponto de ônibus, mudou mais de um nove porque alguém trocou o denominador. **A janela vale um nove.** Do mês para o ano, o tempo que cabe na mesma porcentagem é multiplicado por doze, e doze é um pouco mais que dez.

Essa é a frase para guardar desta aula. Quem aceita "99,99% por ano" no lugar de "99,99% por mês" aceitou, em tempo parado de uma vez só, algo próximo de "99,9% por mês".

## Dentro da porcentagem há duas perguntas
Uma fração de tempo parado pode nascer de dois jeitos: parar muitas vezes e voltar depressa, ou parar quase nunca e demorar a voltar. Jim Gray, em um relatório técnico de 1985 que formou uma geração, escreve a disponibilidade com as duas peças separadas [@gray1985, p. 1]:

$$ A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} $$

MTBF é o tempo médio entre falhas. MTTR é o tempo médio de reparo. Confiabilidade é falhar pouco. Disponibilidade é estar lá quando se precisa, e aceita falhas, desde que curtas.

| Quem promete 99,99% pode estar oferecendo | Quem sente |
|---|---|
| Uma pausa de 8,6 segundos por dia | Quem está no meio de uma compra |
| Uma pausa de 1 minuto por semana | Quase ninguém, com sorte |
| Uma parada de 52,6 minutos por ano | A cidade inteira, em uma manhã |
| Uma parada de 8,8 horas a cada dez anos | Os jornais |

As quatro linhas têm o mesmo número. São quatro serviços diferentes, com equipes, custos e pedidos de desculpa diferentes. A porcentagem somou as duas perguntas e jogou fora a resposta de cada uma. Por isso a pergunta seguinte à janela é: **quantas vezes, e quanto dura a pior?**

```svg alt="Quatro barras de um ano com o mesmo tempo parado: muitos traços finos por dia, traços por semana, doze por mês e um bloco único" legenda="A área colorida é igual nas quatro linhas, e a largura está exagerada para dar para ver. Muda o jeito de juntar."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">um ano com 99,99%, quatro vezes</text><text x="20" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8,6 s por dia</text><rect x="20" y="60" width="360" height="20" rx="4" fill="#17202c"/><rect x="22.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="28.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="34.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="40.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="46.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="52.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="58.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="64.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="70.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="76.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="82.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="88.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="94.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="100.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="106.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="112.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="118.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="124.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="130.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="136.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="142.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="148.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="154.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="160.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="166.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="172.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="178.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="184.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="190.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="196.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="202.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="208.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="214.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="220.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="226.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="232.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="238.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="244.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="250.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="256.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="262.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="268.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="274.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="280.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="286.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="292.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="298.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="304.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="310.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="316.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="322.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="328.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="334.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="340.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="346.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="352.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="358.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="364.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="370.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="376.2" y="60" width="1.6" height="20" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 70H380"/></circle><text x="20" y="100" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1 min por semana</text><rect x="20" y="108" width="360" height="20" rx="4" fill="#17202c"/><rect x="25.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="38.9" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="52.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="66.6" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="80.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="94.3" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="108.2" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="122.0" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="135.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="149.7" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="163.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="177.4" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="191.2" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="205.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="218.9" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="232.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="246.6" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="260.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="274.3" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="288.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="302.0" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="315.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="329.7" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="343.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="357.4" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="371.2" y="108" width="3.7" height="20" fill="#6aaeff"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 118H380"/></circle><text x="20" y="148" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">4,4 min por mês</text><rect x="20" y="156" width="360" height="20" rx="4" fill="#17202c"/><rect x="31.0" y="156" width="8" height="20" fill="#facc15"/><rect x="61.0" y="156" width="8" height="20" fill="#facc15"/><rect x="91.0" y="156" width="8" height="20" fill="#facc15"/><rect x="121.0" y="156" width="8" height="20" fill="#facc15"/><rect x="151.0" y="156" width="8" height="20" fill="#facc15"/><rect x="181.0" y="156" width="8" height="20" fill="#facc15"/><rect x="211.0" y="156" width="8" height="20" fill="#facc15"/><rect x="241.0" y="156" width="8" height="20" fill="#facc15"/><rect x="271.0" y="156" width="8" height="20" fill="#facc15"/><rect x="301.0" y="156" width="8" height="20" fill="#facc15"/><rect x="331.0" y="156" width="8" height="20" fill="#facc15"/><rect x="361.0" y="156" width="8" height="20" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 166H380"/></circle><text x="20" y="196" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">52,6 min de uma vez</text><rect x="20" y="204" width="360" height="20" rx="4" fill="#17202c"/><rect x="150.0" y="204" width="96" height="20" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 214H380"/></circle></svg>
```

## O mesmo 99,99% pode ser projeto, contrato, meta ou medida
A aula [aula:fatohipotese] separa os tipos de frase. Aqui cabe um exemplo real, com documentos abertos em 30/12/2026. O serviço de armazenamento S3, da Amazon, aparece em um guia técnico como **projetado para** 99,99% de disponibilidade dos objetos "em um dado ano" [@awss3]. O contrato do mesmo serviço promete devolver parte do preço quando a porcentagem **mensal** ficar abaixo de 99,9% [@awss3sla].

Não há contradição nem truque. São duas frases para dois usos. A primeira conta a intenção de quem desenhou. A segunda diz a partir de onde o fornecedor paga. Quem copia o 99,99% para um caso de investimento e o chama de garantia trocou o tipo da frase, **e** a janela, na mesma linha. O 99,9% mensal permite 43,2 minutos no mês. O 99,99% anual permite 52,6 no ano inteiro.

Falta um terceiro número, que nenhum dos dois documentos traz: quanto foi, de fato, no ano passado, para uma conta como a sua. Esse é a medida, e só ela responde a "e aí, funciona?".

O mesmo guia fala de 99,999999999% de durabilidade. São onze noves, e outra grandeza: a chance de **não perder** um objeto em um ano, e não a de alcançá-lo agora. Um arquivo pode estar perfeitamente guardado e inacessível por uma hora. Trocar uma pela outra em uma apresentação acrescenta sete noves por engano.

## Um nove de quê: a mesma palavra em três contagens
Falta a pergunta sobre o que se divide. "99,9%" pode ser uma fração de três coisas:

| O que se conta | O que a frase promete | Onde engana |
|---|---|---|
| Minutos | Em 999 de cada 1.000 minutos havia serviço | A madrugada vazia pesa igual às 7h |
| Pedidos | 999 de cada 1.000 perguntas tiveram resposta | Quem usa muito vota mil vezes |
| Pessoas | 999 de cada 1.000 pessoas foram atendidas | Um só pedido perdido pode contar como atendida |

Nenhuma é a certa. Para uma câmera de vigilância, o minuto é honesto, porque não se sabe em qual deles algo vai acontecer. Para o horário do ônibus, o pedido chega mais perto da vida. Para um benefício que se pede uma vez por ano, só a pessoa faz sentido.

A escolha tem efeito sobre o trabalho. Uma equipe medida por minutos conserta de madrugada com a mesma pressa das 7h. Medida por pedidos, protege o pico, e pode deixar a madrugada para depois. Medida por pessoas, vai atrás de quem ficou de fora. **Escolher a contagem é escolher quem a equipe vai atender primeiro.**

## "Soa maravilhoso", escreveu Gray, há mais de quarenta anos
O hábito de impressionar com porcentagens é antigo, e a crítica também. Gray conta que os sistemas de transação bem administrados da época falhavam a cada duas semanas, por cerca de noventa minutos. Isso dá 99,6%. O número "soa" maravilhoso, ele escreve, e hospitais, siderúrgicas e pessoas que usam correio eletrônico não concordam [@gray1985, p. 1]. Ele acrescenta um detalhe que a porcentagem esconde: a parada costuma vir na hora de maior uso.

Do outro lado ficava o telefone. Bev Littlewood e Lorenzo Strigini relatam que as centrais do sistema Bell, nos Estados Unidos, cumpriam a exigência de no máximo 3 minutos parados por ano, até a grande pane de janeiro de 1990 [@littlewood1993, p. 7]. É por aí que "cinco noves", ou 5,3 minutos por ano, virou símbolo de seriedade. Repare que a exigência era dita em **minutos por ano**, e não em porcentagem. Quem precisava cumprir falava em tempo.

## O que fica com as aulas vizinhas
Escolher a meta e o que fazer quando ela acaba é de [aula:slo]. As siglas e a decisão de cada uma estão em [aula:slxkpi]. Crédito, multa e as três regras de contagem, por minuto quebrado, por minuto inteiro e por pedidos, estão em [aula:sla], com a prova de que a janela muda quem é punido. As cláusulas do Pix e a janela móvel de três meses estão em [aula:metricapix]. O efeito de muitas chamadas em sequência está em [aula:cauda].

Aqui a pergunta é anterior: **alguém disse um número com noves. O que exatamente foi dito, e o que seria preciso para acreditar?**

# imagine
## As duas farmácias acertam na forma e escondem a cidade
**Onde acertam.** Quinze minutos por dia e três dias e meio por ano somam quase o mesmo: 91 e 84 horas. A diferença está em como o tempo se junta. Para quem precisa de remédio, noventa horas em pedaços de quinze minutos são um incômodo. As mesmas horas em um bloco são um perigo.

**Onde enganam.** Uma farmácia fechada mostra a porta. Quem chega sabe na hora que ela está fechada. Um aplicativo parado muitas vezes mostra a última tela boa, com o horário de ontem. A pessoa no ponto não vê "fechado": vê um ônibus que não vem. Dez minutos de tela errada podem custar mais que dez minutos de tela em branco, e nenhum dos dois relatórios distingue.

**O que escondem.** Ao lado de cada farmácia existe outra. Se a da esquina fecha, anda-se dois quarteirões. A pergunta que a história não faz é: **quem tem para onde ir?** Quando o aplicativo dos ônibus para, quem tem carro perde um conforto, e quem depende do ônibus das 5h40 perde o emprego do dia. A porcentagem é igual para os dois.

# preveja
## Prevemos que cada nove vale o mesmo
A maioria sente a subida de 99% para 99,9% e a de 99,99% para 99,999% como passos parecidos. Conte em horas por ano devolvidas a quem usa:

```svg alt="Três barras: 78,8 horas, 7,9 horas e 47 minutos" legenda="Compare os comprimentos. Cada degrau da escada devolve um décimo do anterior."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">tempo devolvido por ano a cada nove</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">99% para 99,9%</text><rect x="20" y="64" width="260" height="24" rx="3" fill="#34d399"/><text x="290" y="82" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">78,8 horas</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 76H280"/></circle><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">99,9% para 99,99%</text><rect x="20" y="116" width="26" height="24" rx="3" fill="#facc15"/><text x="56" y="134" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">7,9 horas</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 128H46"/></circle><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">99,99% para 99,999%</text><rect x="20" y="168" width="2.6" height="24" rx="3" fill="#fb8b8b"/><text x="32.6" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">47 minutos</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 180H28"/></circle></svg>
```

O primeiro degrau devolve 78,8 horas. O segundo, 7,9. O terceiro, 47 minutos. Quem vem depois custa mais e entrega dez vezes menos.

Há um parente estudado dessa ilusão. Ola Svenson pediu a pessoas que julgassem quanto tempo se ganha aumentando a velocidade. Elas erram de forma regular: olham a proporção do aumento e não a parte do tempo que ainda resta. O erro apareceu também em decisões sobre qual de duas clínicas reorganizar para sobrar mais tempo de médico [@svenson2008]. Gabriella Eriksson, Ola Svenson e Lars Eriksson repetiram a ideia em simulador de direção. Mesmo dirigindo e sentindo o tempo passar, os participantes continuaram errando [@eriksson2013, p. 492].

Nenhum desses estudos perguntou sobre noves. A ligação é da aula, e o conserto vale para os dois casos: **converta para tempo antes de comparar.** "Mais um nove" é uma proporção. "Quarenta e sete minutos por ano" é uma coisa que se pode pôr ao lado de um preço.

## Prevemos que duas cópias somam os noves
O raciocínio é comum e parece matemática. Uma máquina fica fora 1% do tempo. Duas máquinas, qualquer uma servindo, só param juntas: 1% de 1% é 0,01%. Dois noves viraram quatro.

A conta está certa **se** uma parar não disser nada sobre a outra. Suponha que uma em cada dez paradas venha de causa comum: a mesma atualização, o mesmo cabo, o mesmo certificado vencido. Então

$$ u = 0{,}1 \times 0{,}01 + (0{,}9 \times 0{,}01)^2 = 0{,}001 + 0{,}000081 \approx 0{,}0011. $$

| Fração de paradas em comum | Disponibilidade do par | Tempo parado por ano |
|---|---|---|
| Nenhuma | 99,99% | 53 minutos |
| 1 em 100 | 99,98% | 1 h 44 min |
| 5 em 100 | 99,94% | 5 h 10 min |
| 10 em 100 | 99,89% | 9 h 28 min |

Uma pitada de causa comum comeu um nove inteiro, e o que sobra quase não depende da segunda máquina: vem da parte que as duas dividem. O modelo é o mais curto possível, feito pela aula.

A pitada existe. Daniel Ford e colegas acompanharam por um ano dezenas de grupos de máquinas de armazenamento do Google, com 1.000 a 7.000 máquinas cada. Cerca de 37% das falhas vinham em **rajadas**, com pelo menos duas máquinas caindo quase juntas [@ford2010, p. 2, 5]. Quem calculava a disponibilidade dos dados fingindo independência errava para cima em pelo menos duas ordens de grandeza: cem vezes otimista, e em um dos esquemas, cem milhões [@ford2010, p. 11].

Quando um fornecedor explicar os noves dele pela quantidade de cópias, a pergunta é: **o que as cópias têm em comum?** O desenho que separa essas causas está em [aula:regiao].

## Prevemos que a máquina é a culpada
Uma parada, na imaginação, é uma peça que queimou. Gray classificou as falhas relatadas em mais de 2.000 sistemas durante sete meses. Administração, que inclui operar, configurar e fazer manutenção, respondeu por 42%. Software, por 25%. Equipamento, por 18% [@gray1985, p. 2-3]. Eram sistemas de um só fabricante, feitos para tolerar peça quebrada, e ele avisa que há falhas não relatadas.

Trinta e três anos depois, Justin Meza e colegas olharam sete anos de incidentes na rede dos centros de dados do Facebook. Entre as causas documentadas, a mais comum foi a **manutenção**, com 17%. Erros humanos apareceram duas vezes mais que defeitos de equipamento [@meza2018, p. 6].

Os dois estudos separam empresas, épocas e máquinas, e chegam perto do mesmo lugar. A consequência para o contrato é direta. A cláusula que diz "exceto manutenção programada" não exclui uma parte pequena e técnica. Ela pode excluir a causa mais comum de parada. Na parte curta, quatro horas fora da conta transformaram 99,9% em 99,34%.

# rodar
## Quem é 99,99% de verdade descumpre 99,99% em quase metade dos anos
Imagine um fornecedor honesto. No longo prazo, contando décadas, ele fica parado exatamente 0,01% do tempo. Ele assina 99,99% por ano. Em quantos anos vai descumprir?

A intuição responde "quase nunca, é a média dele". A média é o problema: metade da vida acontece de um lado e metade do outro. O programa supõe que as paradas chegam ao acaso e duram um tempo variável, com a média indicada. Cada linha é um tamanho médio de parada. As três colunas são três fornecedores: um que tem exatamente o que promete, um duas vezes melhor e um quatro vezes melhor.

```python rodar
from math import exp


def passa_de(limite, paradas, media):
    """Chance de a soma das paradas passar do limite."""
    x = limite / media
    soma, chance_n, dentro, termo = 0.0, exp(-paradas), 0.0, exp(-x)
    for n in range(1, 200):
        chance_n *= paradas / n
        dentro += termo
        termo *= x / n
        soma += chance_n * dentro
    return soma


cabe = 525_600 * 0.0001
for media in (5, 15, 60):
    linha = []
    for folga in (1, 2, 4):
        verdade = cabe / folga
        linha.append(f"{passa_de(cabe, verdade / media, media):4.0%}")
    print(f"paradas de {media:2} min:", *linha)
```

O fornecedor exato descumpre de um terço a quase metade dos anos, conforme o tamanho das paradas. Para descumprir em um ano a cada vinte, com paradas de 15 minutos, ele precisa ser **quatro vezes melhor** do que assina.

Repare na coluna do meio. Com paradas curtas, ser duas vezes melhor já derruba o risco para 7%. Com paradas de uma hora, fica em 18%. Paradas longas e raras são mais difíceis de prometer, porque um único azar gasta o ano inteiro.

Andrés Gonzalez e Bjarne Helvik estudaram esse descuido em redes de telecomunicação. O costume é assinar a média de longo prazo, e isso põe o contrato em risco, porque a disponibilidade medida em um período varia muito. Eles propõem calcular a média e então aplicar um **fator de segurança**: prometer um pouco menos melhora bastante a chance de cumprir [@gonzalez2009]. Lemos o resumo.

Isso devolve uma pergunta boa para a mesa de Barra Alegre. Quando Fausto diz "eu ponho 99,999%", Mirela pode perguntar: "nos últimos cinco anos, em quantos vocês ficaram abaixo do que assinaram?". Quem responde "nenhum" ou tem folga grande, ou exclui muita coisa da conta, ou não mede.

## Comparar duas ofertas com janelas diferentes
A parte curta comparou 99,99% por ano com 99,9% por mês pelo tempo que cabe. Dá para comparar também pela chance de o fornecedor ter de prestar contas. Tome uma mesma empresa, que para em média 2 vezes por ano, 15 minutos por vez. No longo prazo, ela fica 99,994% no ar: é melhor do que qualquer uma das promessas. Em quantos anos ela descumpre cada contrato ao menos uma vez?

```python rodar
from math import exp


def passa_de(limite, paradas, media):
    """Chance de a soma das paradas passar do limite."""
    x = limite / media
    soma, chance_n, dentro, termo = 0.0, exp(-paradas), 0.0, exp(-x)
    for n in range(1, 60):
        chance_n *= paradas / n
        dentro += termo
        termo *= x / n
        soma += chance_n * dentro
    return soma


por_ano, media = 2, 15
ofertas = (("99,99% por ano", 52.56, 1), ("99,99% por mês", 4.32, 12), ("99,9% por mês", 43.2, 12))
for nome, cabe, vezes in ofertas:
    uma = passa_de(cabe, por_ano / vezes, media)
    print(f"{nome}: {1 - (1 - uma) ** vezes:4.0%}")
```

A mesma empresa, com o mesmo desempenho. No contrato anual de quatro noves, explica-se em um ano a cada cinco. No mensal de quatro noves, em quase quatro anos a cada cinco. No mensal de **três** noves, em um a cada oito.

Leia como compradora. O 99,99% mensal parece o melhor escudo, e ele acusa quase sempre uma empresa muito boa: vira ruído, ou preço alto. O 99,9% mensal deixa a boa empresa em paz e ainda pega, no mesmo mês, uma parada de 45 minutos. Leia como fornecedora. Se alguém pedir quatro noves por mês, a resposta honesta é um preço, um desenho diferente, ou um não.

O contrato bom não é o mais exigente. É o que **separa** quem trabalha bem de quem trabalha mal. O número de noves sozinho não faz isso.

## Quanto tempo sem parar prova quatro noves?
Um fornecedor novo diz: "estamos há seis meses sem nenhuma parada; somos 99,99%". Seis meses limpos são um bom sinal. São prova?

Vire a pergunta. Se ele fosse **pior** do que 99,99%, qual a chance de ter visto seis meses limpos mesmo assim? Só quando essa chance for pequena, digamos 5%, os meses limpos convencem.

::: teorema Tempo sem falha necessário
Suponha paradas que chegam ao acaso, com duração média $d$, em um sistema com falta $u$. O número médio de paradas em um tempo $T$ é $uT/d$. A chance de não ver nenhuma é $e^{-uT/d}$. Para essa chance ser no máximo 5%, é preciso
$$ T \ge \frac{d \,\ln 20}{u} \approx \frac{3d}{u}. $$
:::

::: demonstracao
O tempo parado em $T$ é, em média, $uT$. Dividido pela duração média de cada parada, dá o número médio de paradas, $uT/d$ (com $u$ pequeno, a diferença entre o tempo total e o tempo em pé não importa). Em um processo de Poisson, a chance de zero ocorrências com média $m$ é $e^{-m}$. Exigir $e^{-uT/d} \le 0{,}05$ é exigir $uT/d \ge \ln 20 \approx 3$.
:::

```python rodar
from math import log

for nome, falta in (("99,9%", 1e-3), ("99,99%", 1e-4)):
    for minutos in (5, 15, 60):
        por_ano = 525_600 * falta / minutos
        anos = -log(0.05) / por_ano
        print(f"{nome}, paradas de {minutos:2} min: {anos:4.1f} anos")
```

Com paradas típicas de uma hora, é preciso ficar **3,4 anos sem nenhuma** para sustentar 99,99% só com o histórico. Para cinco noves, seriam 34. O mercado muda antes. O próprio sistema muda antes: ninguém fica três anos sem atualizar, e cada atualização põe em dúvida o que o passado mostrou.

```svg alt="Três barras: 0,3 ano, 0,9 ano e 3,4 anos. Uma marca branca indica seis meses" legenda="A marca branca só passa da primeira barra. Para paradas longas, seis meses limpos ainda provam pouco."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">anos sem parar para sustentar 99,99%</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">paradas de 5 min</text><rect x="20" y="64" width="23.4" height="24" rx="4" fill="#34d399"/><text x="74" y="82" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">0,3</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 76H43.4"/></circle><path d="M59 60V92" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">paradas de 15 min</text><rect x="20" y="116" width="70.2" height="24" rx="4" fill="#facc15"/><text x="100.2" y="134" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">0,9</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 128H90.2"/></circle><path d="M59 112V144" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">paradas de 1 hora</text><rect x="20" y="168" width="265.2" height="24" rx="4" fill="#fb8b8b"/><text x="295.2" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">3,4</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 180H285.2"/></circle><path d="M59 164V196" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M59.0 192V206" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="67.0" y="212" font-size="15" fill="#e6edf3" text-anchor="start">seis meses limpos chegam aqui</text></svg>
```

Esse limite foi discutido com seriedade onde a falha mata. Littlewood e Strigini mostraram que, sem conhecimento prévio, depois de ver um tempo $t$ sem falha, a chance de passar outro tempo $t$ sem falha é de apenas meio a meio [@littlewood1993, p. 7]. Ricky Butler e George Finelli, da Nasa, fizeram a conta para software de avião e concluíram que não dá para demonstrar, por teste, os níveis exigidos. O teste levaria mais tempo do que há. E o atalho das cópias independentes não ajuda, porque provar a independência também levaria: em um dos exemplos deles, mais de mil anos [@butler1993, p. 10].

O aplicativo do ônibus não é um avião. A lição desce de escala sem perder a forma: **quanto mais noves, menos a experiência alcança a promessa.** A partir de certo ponto, quem promete está falando do projeto, e não do passado. Peça então o projeto.

## A sonda de cinco em cinco minutos não enxerga quatro noves
Barra Alegre decidiu medir de fora. Uma sonda, um programa que pergunta "você está aí?", bate no aplicativo a cada cinco minutos. São 12 por hora, 8.640 em um mês de 30 dias.

Uma única batida sem resposta vale 1 em 8.640, ou 0,0116% do mês. O mês passa a 99,988%. **Um tropeço da sonda derruba os quatro noves.** Pode ter sido a rede da própria prefeitura. No outro sentido, uma parada de quatro minutos cabe inteira entre duas batidas e não aparece.

| A sonda bate a cada | Batidas em 30 dias | Quantas podem falhar em 99,99% | Quantas em 99,9% |
|---|---|---|---|
| 5 minutos | 8.640 | nenhuma | 8 |
| 1 minuto | 43.200 | 4 | 43 |
| 10 segundos | 259.200 | 25 | 259 |

A regra de bolso: a sonda precisa bater, no período, **muito mais vezes do que o número que você quer conferir**. Para conferir 1 em 10 mil, dez mil batidas são o mínimo do mínimo.

Maurizio Naldi estudou a medição de nuvens por sondas de rede. Pacotes se perdem no caminho com o serviço perfeito, e viram paradas falsas. A saída que funcionou melhor foi mandar um grupo de batidas e decidir pela maioria [@naldi2017, p. 14]. E um detalhe do próprio estudo serve de aviso: a faixa que ele testou ia de 95% a 99,9% [@naldi2017, p. 15]. Quatro noves nem entraram.

A escolha de Barra Alegre, contar consultas em vez de minutos, ajuda aqui. Com 300 mil consultas por mês, a régua tem 300 mil marcas. O preço é outro: quem não conseguiu nem abrir o aplicativo não deixa marca nenhuma.

## 99,9% para quem?
Suponha que o aplicativo cumpra 99,9% das consultas de um mês. Dez mil pessoas o usam, trinta consultas cada uma. Faltaram 300 respostas. Veja duas cidades com esse mesmo número:

- **Cidade 1.** Trezentas pessoas tiveram uma falha cada. Tentaram de novo e seguiram a vida.
- **Cidade 2.** Dez pessoas tiveram as trinta falhas. Para elas, o aplicativo não funcionou nenhuma vez no mês.

As dez da segunda cidade não são um sorteio. Costumam ter algo em comum: o mesmo modelo antigo de celular, o mesmo bairro sem sinal, o leitor de tela que a última versão quebrou. São as que mais precisam do serviço e as que menos aparecem na conta.

Tamás Hauer e colegas encontraram a versão industrial disso em serviços do Google. A conta de pedidos bem-sucedidos pende para quem usa muito, e os mais ativos usam mil vezes mais que os menos ativos. Além disso, quem desiste no meio da parada para de gerar falhas, e o estrago parece menor. A proposta deles é medir o tempo bom **de cada pessoa** e depois juntar [@hauer2020, p. 545].

Barra Alegre não precisa de um sistema desses para fazer a pergunta certa. Uma linha a mais no relatório resolve o começo: "quantas pessoas ficaram sem nenhuma resposta em um dia inteiro?". Se a resposta for "as mesmas do mês passado", o problema não é de disponibilidade. É de acesso, e tem endereço.

## "Está no ar" tem três sentidos matemáticos
Quem lê artigos da área encontra três disponibilidades com o mesmo nome. Vale saber qual está na frase.

::: definicao Três disponibilidades
**No instante** $t$: a chance de o serviço estar em pé naquele momento, $A(t)$.

**No intervalo**: a fração de um período em que ele esteve em pé. É o que um relatório mensal mede, e é um número sorteado: muda de mês para mês.

**De longo prazo**: o valor para o qual as duas caminham quando o tempo cresce.
:::

::: exemplo A conta para uma peça que falha e é consertada
Suponha falhas com taxa $\lambda$ e consertos com taxa $\mu$, ambas constantes. A chance de estar em pé obedece a $A'(t) = \mu(1 - A) - \lambda A$. Partindo de $A(0) = 1$,
$$ A(t) = \frac{\mu}{\lambda + \mu} + \frac{\lambda}{\lambda + \mu}\, e^{-(\lambda + \mu)t}. $$
Confira: em $t = 0$ a soma é 1, e a derivada bate. Quando $t$ cresce, sobra $\mu/(\lambda+\mu)$. Como $\lambda = 1/\text{MTBF}$ e $\mu = 1/\text{MTTR}$, essa é a fórmula de Gray.
:::

Com conserto médio de 15 minutos, o segundo termo some em cerca de uma hora. A disponibilidade **no instante** estabiliza depressa. A **do intervalo**, não: os programas acima mostraram que, depois de um ano inteiro, ela ainda balança em volta da média. Quem usa a fórmula de Gray para prever o mês que vem está usando a terceira definição para responder a uma pergunta sobre a segunda.

## Uma parada longa ou muitas curtas? A resposta muda de lado
Fausto propõe: "prefere uma manhã inteira parada, ou uma hora por mês?". A aula [aula:sla] traz a tese de Axel Kieninger, em que o prejuízo cresce mais depressa que o tempo: caminhões se acumulam na porta, e uma parada longa custa muito mais que várias curtas com o mesmo total [@kieninger2015, p. 43-44]. Parece a regra geral. Não é.

Michael Sullivan, Josh Schellenberg e Marshall Blundell reuniram pesquisas com consumidores de energia dos Estados Unidos e estimaram o custo de uma interrupção, por duração. Em dólares de 2013 [@sullivan2015, p. xii]:

| Quem ficou sem luz | 1 hora | 16 horas | 16 vezes 1 hora (conta nossa) |
|---|---|---|---|
| Empresa média ou grande | 17.804 | 165.482 | 284.864 |
| Empresa pequena | 647 | 9.055 | 10.352 |
| Casa | 5,10 | 32,40 | 81,60 |

Aqui, dezesseis paradas curtas custam **mais** que uma longa. Na empresa grande, 72% mais. Só o susto de uma interrupção momentânea já custa 12.952 dólares, quase três quartos de uma hora inteira. A máquina desarma, o lote se perde, a equipe espera religar.

Os dois estudos têm razão, em negócios de formas diferentes:

- **O prejuízo mora no recomeço.** Fábrica, chamada de vídeo, cirurgia guiada. Prefira poucas paradas, mesmo que mais longas. Pergunte **quantas vezes**.
- **O prejuízo mora na fila.** Doca de carga, pronto-socorro, ponto de ônibus. Prefira paradas curtas. Pergunte **quanto dura a pior**.

O aplicativo de Barra Alegre é da segunda família. Quem consulta às 7h e não vê nada tenta de novo às 7h02. Dois minutos passam. Uma hora faz perder a consulta no hospital. É por isso que o contrato dela precisa de um número que a oferta de Fausto não trazia: a duração máxima de uma parada só.

# linhas
## Linha 1: quem não diz a janela escolheu a mais comprida
"99,99% no ar", sem mais nada. Na dúvida, em que janela pensar? Uma regra prudente, da aula: **leia a pior interpretação que a frase admite.** Se o fornecedor quisesse dizer "por mês", ele diria, porque é uma promessa mais forte. O silêncio informa.

O mesmo vale para o que a frase chama de "no ar". A máquina ligada? A tela inicial? O horário certo do ônibus? Uma empresa pode medir com capricho a porta da frente e deixar a informação errada atrás dela.

E vale para **onde** se mediu. "Disponibilidade da plataforma" costuma ser medida na saída do centro de dados do fornecedor. Entre essa saída e o telefone de quem está no ponto há operadora, antena, mapa de outra empresa e um aparelho com pouca bateria. Nenhum deles está no número, e a pessoa não sabe disso.

## Linha 2: nove segundos por dia é menos que o tempo de perceber
Em uma janela de um dia, 99,99% permite 8,64 segundos. Gray descreveu, minuto a minuto, uma parada comum de 1985: três minutos até alguém decidir que era preciso reiniciar, e noventa até todo mundo voltar ao trabalho [@gray1985, p. 1]. As ferramentas melhoraram muito. A pergunta continua: quanto tempo leva, na sua equipe, entre o erro e alguém **notar**?

Se a resposta for "uns cinco minutos", então nenhuma promessa de quatro noves por dia ou por mês pode depender de gente. Só cabe se o sistema se consertar sozinho. É um teste rápido de honestidade para qualquer oferta:

- 99,9% por mês, 43 minutos: uma pessoa acordada e bem treinada consegue.
- 99,99% por mês, 4,3 minutos: a pessoa mal chegou ao computador.
- 99,999% por mês, 26 segundos: o telefone ainda está tocando.

Esta leitura é da aula. Ela muda a conversa de "vocês garantem?" para "o que acontece, sozinho, nos primeiros quatro minutos?".

## Linha 3: o mês não tem tamanho fixo
A parte curta usou 30 dias. Em fevereiro, 99,99% permitem 4,03 minutos. Em um mês de 31 dias, 4,46. A diferença é pequena e já deu briga, porque uma parada de 4 minutos e 15 segundos cumpre em março e descumpre em fevereiro.

Três escolhas resolvem, e todas servem, desde que estejam escritas:

1. **Mês do calendário.** Combina com a fatura. O tamanho varia.
2. **Trinta dias que andam.** Todo dia é o fim de uma janela. Não há "começo de mês" para zerar.
3. **Quatro semanas.** Têm sempre os mesmos fins de semana, e é o costume de quem segue [aula:slo].

Escreva também o fuso. Uma parada das 23h50 às 0h10 do dia 31 pertence a dois meses, e o relógio do servidor pode estar três horas adiante do ponto de ônibus.

## Linha 4: depois que o ano estourou, ninguém corre
A janela longa tem um segundo efeito, e este é humano. Suponha 52 minutos por ano, e uma parada de uma hora em fevereiro. O contrato do ano está perdido. O que ele cobra de março a dezembro? Nada. Mais uma parada, ou dez, não pioram a situação do fornecedor.

O espelho também acontece. Em novembro, com 50 minutos intactos, sobra vontade de fazer aquela mudança arriscada "porque ainda cabe".

Duas pesquisas viram esse comportamento de perto, em outros ofícios. Paul Oyer mostrou que as vendas da indústria americana sobem no fim do **ano fiscal** de cada empresa e caem no começo do seguinte. É o que se espera de quem recebe por meta anual e escolhe quando fechar o pedido [@oyer1998]. Pascal Courty e Gerald Marschke estudaram um grande programa público de treinamento, em que os centros podiam escolher quando registrar o resultado de cada pessoa. Escolhiam a data de olho no prêmio. E a manobra não era só de papel: ela prejudicava o objetivo verdadeiro do programa [@courty2004]. Lemos os resumos.

A janela curta não é santa. Quem estoura o mês no dia 2 tem 28 dias sem cobrança. O que muda é quanto tempo dura a anistia. Três remédios, do mais leve ao mais pesado: janela que anda; degraus de consequência, em que piorar custa mais; e um segundo limite que não depende do acumulado, como a duração máxima. O estudo geral de metas que deformam o trabalho está em [aula:goodhart].

## Linha 5: a parada tem um começo, e alguém o declara
"Uma parada só, de 20 minutos." Quem disse que foram 20? Uma parada tem quatro começos possíveis: o primeiro erro, a primeira queixa, o primeiro alarme e a hora em que alguém abriu o registro. Entre o primeiro e o último podem caber outros 20 minutos.

O fim tem o mesmo problema. O servidor voltou às 7h20. O mapa atualizou às 7h31. A última pessoa conseguiu entrar às 7h45.

Escreva a regra antes da parada: **começa no primeiro erro que uma pessoa de fora veria e termina quando a sonda de fora acerta por cinco minutos seguidos.** Os cinco minutos são uma escolha da aula, contra o vaivém. Outra equipe pode escolher outro número. O que não funciona é decidir na manhã seguinte, com os dois lados olhando para o contrato.

## Um glossário de frases que você vai encontrar
Quem lê relatórios e páginas de empresas encontra os noves em meia dúzia de moldes. Os exemplos são inventados. A coluna do meio é o que a frase sustenta sem ajuda.

| A frase | O que ela diz de fato | O que perguntar |
|---|---|---|
| "Projetado para 99,99%" | Uma intenção de desenho | Quanto foi no último ano? |
| "SLA de 99,95%" | O ponto em que devolvem parte do preço | Quanto devolvem, e quem precisa pedir? |
| "99,98% em 2025" | Uma medida, com janela de um ano | Medida onde, sem contar o quê? |
| "Infraestrutura com cinco noves" | Uma peça, e não o serviço | E de ponta a ponta? |
| "Quase 100% no ar" | Nada que se possa conferir | Quantos minutos faltaram? |
| "Zero incidentes críticos" | Uma classificação interna | Quem decide o que é crítico? |

A quarta linha é a armadilha preferida das apresentações. Uma peça de cinco noves dentro de um serviço que depende de outra, de dois noves, entrega dois noves. O melhor elo não puxa a corrente para cima.

Há também o arredondamento. Um serviço com 99,96% aparece como "100,0%" em um painel de uma casa decimal. São 17 minutos no mês que viraram perfeição por causa de uma configuração. **Quando o assunto são noves, mostre a falta, e não a presença:** "faltaram 17 minutos" não se arredonda para nada. Como usar esses números ao falar de uma empresa está em [aula:falarempresa] e [aula:empresapublica].

## Três números dizem o que um esconde
Se a porcentagem soma as duas perguntas, separe-as de novo. O setor elétrico brasileiro faz isso há décadas, e por **consumidor**. A dissertação de Maitê Nobre, na Universidade Federal de Itajubá, descreve os indicadores individuais [@nobre2017, p. 26]:

| Indicador | O que conta | Na língua de Barra Alegre |
|---|---|---|
| DIC | Total de horas sem luz no período | Tempo parado no mês |
| FIC | Quantas interrupções | Quantas vezes parou |
| DMIC | Duração da maior interrupção contínua | A pior parada |

Há limites para períodos diferentes, por mês, por trimestre e por ano. Quando a distribuidora os ultrapassa, deve compensação na conta [@nobre2017, p. 31]. A dissertação é de 2017, e a norma mudou desde então. Citamos a ideia, e não os valores.

A ideia responde às duas famílias de prejuízo. FIC protege a fábrica, que sofre no recomeço. DMIC protege quem espera na fila. O total, sozinho, não protege ninguém em particular. A mesma dissertação traz também um aviso sobre dinheiro: comparando as compensações pagas com o custo estimado para a indústria, a autora conclui que o pagamento não cobria a perda e não vinha reduzindo as interrupções [@nobre2017, p. 78].

## De onde sai a promessa, em uma organização com duzentos sistemas
Uma prefeitura tem 14 sistemas digitais. Uma empresa grande tem centenas, e ninguém negocia centenas de cláusulas. A tentação é pôr o mesmo número em todas. O caminho inverso funciona melhor: comece pelo que a organização **faz**, e não pelo que ela tem instalado.

1. **Liste as capacidades que alguém espera em pé.** São poucas. Informar o ônibus, marcar consulta, receber emergência. O mapa está em [aula:mapacap].
2. **Para cada uma, pergunte quanto tempo a pessoa aguenta** antes de fazer outra coisa, e o que é essa outra coisa. É a análise de impacto, em [aula:bia].
3. **Transforme a resposta em uma pior parada.** Se a enfermeira liga para nove hospitais em 25 minutos, uma parada de 20 é um incômodo, e uma de 3 horas é outra coisa.
4. **Só então escolha a porcentagem e a janela**, que servem para somar as paradas menores.
5. **Desça para os sistemas.** Cada um herda a exigência da capacidade mais exigente a que serve. Aqui aparece a surpresa: o cadastro de endereços, que ninguém considerava crítico, sustenta as três.

O passo 5 costuma revelar dívidas entre áreas. A equipe do cadastro descobre que prometeu, sem saber, a disponibilidade da emergência. Ela tem direito a duas coisas: verba para cumprir, ou uma cópia local dos endereços nos sistemas que não podem esperar. Impor a exigência sem nenhuma das duas é passar o risco adiante com carimbo de arquitetura.

Vale também o caminho de volta. Sistemas que nenhuma capacidade urgente usa podem **perder** noves. Tirar o plantão de fim de semana de onde ninguém precisa dele é uma das poucas decisões de disponibilidade que devolvem dinheiro e descanso ao mesmo tempo.

## Cinco falas para chegar à janela sem briga
Mirela não ganhou a conversa por saber mais matemática. Ganhou por perguntar em uma ordem que deixava Fausto responder:

- "O que vocês costumam entregar, em um mês comum?" Começa pelo que ele tem orgulho de contar.
- "E no pior mês do último ano?" Pede o fato, sem adjetivo.
- "Se acontecesse aquilo aqui, o relatório diria que cumprimos?" Põe os dois do mesmo lado da folha.
- "Que janela faria o relatório dizer a verdade para quem está no ponto?" Ele propõe, e não só aceita.
- "O que vocês precisam da gente para cumprir isso?" Uma promessa apertada tem custo, e parte dele é da prefeitura: avisar mudanças de linha, dar acesso, responder no mesmo dia.

A última fala é a que falta em quase todo contrato. Quem só exige descobre, na primeira parada, que o fornecedor passou três dias esperando um arquivo da própria prefeitura. A sequência é da aula, e não resultado de pesquisa.

## No dia em que os dois números não batem
A prefeitura mede de fora, a fornecedora mede de dentro. No terceiro mês, o relatório de Fausto traz 99,93%, e a sonda de Mirela, 99,81%. Um cumpre, o outro não. O reflexo é procurar quem mentiu. Quase sempre os dois números estão certos e contam coisas diferentes. Um roteiro da aula, nesta ordem:

1. **Compare os horários, e não as porcentagens.** Ponham lado a lado as listas de paradas, com início e fim. A diferença mora em duas ou três linhas.
2. **Separe por causa.** Parada que só a sonda viu: rede no caminho, mapa de terceiros, a própria sonda. Parada que só a fornecedora viu: uma parte do serviço que a sonda não testa.
3. **Pergunte o que a pessoa viu.** Se quem estava no ponto ficou sem resposta, a parada existe, ainda que a causa seja de outro. O dono do conserto é uma pergunta separada.
4. **Decidam a regra para a próxima, por escrito.** A deste mês pode ser um acordo. A do mês que vem, não.

Duas medidas que discordam valem mais que uma que ninguém discute. A discordância mostra um pedaço do caminho que não era de ninguém. A conversa completa sobre dois números para a mesma pergunta está em [aula:conflitonumero].

## Trocar a régua sem começar uma guerra
Barra Alegre já tinha um contrato anual em vigor. Mudar a janela no meio parece quebrar um acordo, e é assim que o outro lado vai ouvir. A aula propõe um caminho em três passos:

- **Três meses com as duas réguas.** O relatório traz a conta antiga, que vale, e a nova, que só informa. Ninguém é cobrado pela segunda.
- **Uma reunião para olhar as diferenças.** Em que meses as duas discordaram? O que a nova viu que a antiga não via? Aqui a fornecedora costuma pedir ajustes justos, e é a hora de ouvi-los.
- **A troca, na data da renovação**, com o preço revisto. Quem aceita uma promessa mais apertada assume um custo, e fingir que não existe estraga a relação que se queria consertar.

O passo do meio protege também quem pede. Às vezes a régua nova é que está errada, e é melhor descobrir isso enquanto ela não multa ninguém.

## A cláusula inteira, preenchida
::: exemplo Disponibilidade do aplicativo de horários, Barra Alegre
**O que conta como atendida:** consulta de horário que recebe, em até 3 segundos, a previsão certa daquela linha.

**Promessa:** 99,9% das consultas do mês do calendário, no horário local.

**Pior parada:** nenhuma acima de 30 minutos, em qualquer horário.

**Quantas vezes:** até 4 paradas por mês com mais de 2 minutos.

**Manutenção:** dentro da conta. Avisada com três dias, entre 1h e 5h.

**Quem mede:** sonda da prefeitura, a cada 30 segundos, de dois lugares diferentes, mais o registro de consultas do aplicativo. Se discordarem, vale o pior até a causa ser explicada.

**Começo e fim:** do primeiro erro visto de fora até cinco minutos seguidos de acertos.

**Quando não cumprir:** relatório em cinco dias úteis, com a hora de cada fato. Desconto previsto no anexo.

**Revisão:** a cada seis meses, ou quando o aplicativo passar a vender passagem.
:::

Os valores são inventados. A cláusula é um modelo de conversa, e quem assina contrato público precisa do parecer do jurídico. Repare que há três promessas em vez de uma, e que nenhuma delas tem quatro noves. Ela é **mais exigente** que a oferta original de Fausto.

# quebre
## O mesmo temporal, visto em uma hora, em doze e em onze dias
Parece briga de laboratório discutir a janela. Em 2026, ela chegou ao Tribunal de Contas da União.

As distribuidoras de energia têm um limite anual para as horas sem luz de cada consumidor, em média. Algumas interrupções podem sair da conta. Uma delas é a situação de emergência: um evento externo tão severo que impede o atendimento imediato [@tcu2026, p. 5-6]. Uma distribuidora do Rio de Janeiro, com a concessão por renovar, ficou logo abaixo do limite de 2021 a 2024. No mesmo período, o que saía da conta cresceu muito. A tabela completa está em [aula:bomkpi]. Aqui interessam dois anos, traduzidos por nós para porcentagem do ano com luz:

| Ano | Com as exclusões, número oficial | Somando o que foi excluído |
|---|---|---|
| 2023 | 9,00 h: 99,90% | 30,42 h: 99,65% |
| 2024 | 9,13 h: 99,90% | 25,81 h: 99,71% |

A diferença parece pequena em porcentagem e são 21 horas em um ano, 17 no outro [@tcu2026, p. 10]. É um bom lembrete de como a escala dos noves apaga gente.

Agora, a janela. Para tirar um temporal da conta, a regra exige que o estrago passe de um certo tamanho. **Estrago medido em quanto tempo?** A distribuidora tratou como um evento só períodos de 2 a 11 dias, e somou tudo o que caiu neles. A agência reguladora olhou hora a hora, e viu trechos longos em que a severidade era baixa ou nula. A empresa respondeu que a fórmula tinha sido pensada para 12 horas, e que o teste por hora era doze vezes mais rigoroso que a norma. A agência acolheu parte do argumento, passou a usar uma janela que anda, de 12 horas, e manteve a conclusão de que a maior parte dos eventos não justificava a exclusão inteira [@tcu2026, p. 8-9].

```svg alt="Barras do estrago ao longo de um temporal com dois picos; abaixo, uma janela curta sobre o pico, uma de doze horas que se move e uma que cobre tudo" legenda="As barras são inventadas. Quanto mais larga a janela, mais horas calmas saem da conta junto com o pico."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">um temporal, três janelas</text><rect x="20" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="35" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="50" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="65" y="82" width="11" height="30" rx="2" fill="#c084fc"/><rect x="80" y="50" width="11" height="62" rx="2" fill="#c084fc"/><rect x="95" y="42" width="11" height="70" rx="2" fill="#c084fc"/><rect x="110" y="72" width="11" height="40" rx="2" fill="#c084fc"/><rect x="125" y="100" width="11" height="12" rx="2" fill="#c084fc"/><rect x="140" y="107" width="11" height="5" rx="2" fill="#c084fc"/><rect x="155" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="170" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="185" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="200" y="108" width="11" height="4" rx="2" fill="#c084fc"/><rect x="215" y="104" width="11" height="8" rx="2" fill="#c084fc"/><rect x="230" y="86" width="11" height="26" rx="2" fill="#c084fc"/><rect x="245" y="78" width="11" height="34" rx="2" fill="#c084fc"/><rect x="260" y="94" width="11" height="18" rx="2" fill="#c084fc"/><rect x="275" y="106" width="11" height="6" rx="2" fill="#c084fc"/><rect x="290" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="305" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="320" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="335" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="350" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="365" y="110" width="11" height="2" rx="2" fill="#c084fc"/><path d="M20 113H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="62" y="126" width="60" height="9" rx="4" fill="#6aaeff"/><text x="20" y="153" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">hora a hora: só os picos contam</text><rect x="50" y="166" width="110" height="9" rx="4" fill="#facc15"/><text x="20" y="193" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">12 horas que andam</text><rect x="20" y="206" width="360" height="9" rx="4" fill="#fb8b8b"/><text x="20" y="233" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2 a 11 dias em bloco: tudo sai</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 170.5H270"/></circle></svg>
```

Em 22 de abril de 2026, o Tribunal julgou o processo. Considerou procedente a representação e avisou a agência da demora em fiscalizar. Sobre a pergunta que todos queriam ver respondida, escreveu que há indícios consistentes de uso indevido, **e** que não há base técnica consolidada para afirmar que houve manipulação [@tcuacordao, p. 23, 25]. Um dos motivos é a própria controvérsia do método. Ninguém tinha escrito, antes, em quanto tempo se mede um temporal.

::: limite O que não se sabe
Lemos o parecer técnico e o voto com o acórdão, nas cópias publicadas por um portal do setor. A empresa contesta o método. O caso continuou depois de abril, em outros processos, e não abrimos documento oficial dessas etapas. Verifique a situação antes de citar. O aumento das exclusões coincide também com eventos climáticos mais severos, e o parecer reconhece isso [@tcu2026, p. 11].
:::

A lição para Barra Alegre custa uma linha de contrato. Toda exclusão precisa da **própria janela**: até quantas horas, contadas de que jeito, comprovadas por quem. Quem escreve "exceto força maior" e para ali deixou a parte mais cara para depois.

## Quando ninguém usa, o relógio diz que está perfeito
Volte ao contrato real do S3. A conta mensal é a média de intervalos de cinco minutos. E há uma frase que quase ninguém comenta: se você não fez nenhum pedido em um intervalo, ele entra com **zero erro** [@awss3sla]. O silêncio conta como acerto.

Para um sistema que trabalha dia e noite, não muda nada. Para um que só trabalha no expediente, muda muito. Suponha pedidos apenas em 22 dias úteis, 8 horas por dia. São 2.112 intervalos com uso, dentro de 8.640 no mês. O serviço falha por inteiro durante uma hora do expediente: 12 intervalos.

- Pela regra do mês: $1 - 12/8640 = 99{,}86\%$.
- Pelos intervalos em que você precisou dele: $1 - 12/2112 = 99{,}43\%$.

O mesmo contrato, a mesma hora. A noite e o domingo, em que ninguém pediu nada, diluíram a sua terça-feira por quatro. Não há má-fé: a regra está publicada, e o fornecedor não tem como saber o que você teria pedido. Você tem. **Refaça a conta com as suas horas de uso antes de comparar ofertas.**

## Um número para a cidade inteira
Otília dirige a Secretaria de Gestão de Barra Alegre. Na sexta-feira, ela apresenta ao gabinete o novo painel da cidade, com um quadrado grande: "Disponibilidade dos serviços digitais: 99,99%". São 14 sistemas, e um contrato só, com a empresa de Fausto. O padrão é o dela: 99,99% **por ano**, igual para todos, com 12% de desconto pelo volume.

Na terça, chega a cláusula de Mirela: por mês, em consultas, com pior parada. Se for aceita, o quadrado grande não fecha mais. Dalva responde pela arquitetura da prefeitura. Otília pede que ela "confirme o padrão". Mirela pede que ela "defenda quem está no ponto". As duas mandam a mensagem com cópia uma para a outra.

### O que está em jogo para cada pessoa
**Otília** não quer esconder nada. Antes dela, eram 14 contratos, 14 réguas e nenhuma resposta quando o gabinete perguntava "está funcionando?". O número único foi a sua conquista. Exceção para uma abre a porta para treze.

**Mirela** já teve de explicar uma manhã de 20 minutos com um contrato que dizia estar tudo certo. Não quer repetir. Também gostou, um pouco, de estar com a razão.

**Fausto** sabe que consegue cumprir a cláusula do ônibus. Não conseguiria para os 14. Se o assunto virar regra geral, prefere perder o contrato. Não disse isso a ninguém, porque ninguém perguntou.

**Ivete** coordena o plantão da madrugada na empresa de Fausto. Todas as versões do acordo empurram a manutenção para "entre 1h e 5h". São quatro pessoas. Ela soube da mudança pelo calendário.

::: exercicio Antes de ler
Dalva tem dez minutos com as duas. Que pergunta ela faz primeiro? Que regra propõe, e quem perde com ela? Escreva e guarde.
:::

### O que Dalva fez
Levou uma conta em vez de uma posição. Se 13 sistemas ficam perfeitos em um mês e um fica dez horas parado, a média dos 14 é 99,90%. O quadrado grande quase não pisca. "Este painel foi feito para o gabinete saber quando algo vai mal. Ele consegue?"

```svg alt="Dois painéis do mesmo mês. À esquerda, média de 99,90%, que parece bem. À direita, catorze pontos, um vermelho: saúde, dez horas parado" legenda="O mês é o mesmo. A média dilui o serviço parado nos treze que funcionaram; a contagem dá nome a ele."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="102" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">a média dos 14</text><text x="298" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">a contagem</text><rect x="12" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="112" font-size="30" fill="#34d399" text-anchor="middle" font-weight="700">99,90%</text><text x="102" y="146" font-size="15" fill="#e6edf3" text-anchor="middle">parece bem</text><rect x="208" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="234" cy="66" r="8" fill="#34d399"/><circle cx="256" cy="66" r="8" fill="#34d399"/><circle cx="278" cy="66" r="8" fill="#34d399"/><circle cx="300" cy="66" r="8" fill="#34d399"/><circle cx="322" cy="66" r="8" fill="#34d399"/><circle cx="344" cy="66" r="8" fill="#34d399"/><circle cx="366" cy="66" r="8" fill="#34d399"/><circle cx="234" cy="92" r="8" fill="#34d399"/><circle cx="256" cy="92" r="8" fill="#34d399"/><circle cx="278" cy="92" r="8" fill="#fb8b8b"/><circle cx="300" cy="92" r="8" fill="#34d399"/><circle cx="322" cy="92" r="8" fill="#34d399"/><circle cx="344" cy="92" r="8" fill="#34d399"/><circle cx="366" cy="92" r="8" fill="#34d399"/><text x="298" y="134" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">13 de 14 cumpriram</text><text x="298" y="158" font-size="15" fill="#fb8b8b" text-anchor="middle">faltou: saúde,</text><text x="298" y="177" font-size="15" fill="#fb8b8b" text-anchor="middle">10 horas parado</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M234 79H366"/></circle></svg>
```

Depois propôs duas classes, com a frase inteira escrita em cada uma:

| Classe | Para quê | Promessa | Sistemas |
|---|---|---|---|
| Rua | Alguém está em pé, esperando | Por mês, em pedidos, com pior parada de 30 minutos | Ônibus, saúde, emergência |
| Balcão | O pedido pode esperar o dia seguinte | Por trimestre, em minutos de expediente | Os outros 11 |

E o painel trocou a média por uma contagem: "13 dos 14 serviços cumpriram a própria promessa este mês. Faltou: agendamento de saúde, 10 horas parado na terça".

O preço apareceu na hora. O desconto caiu de 12% para 8%. Otília perdeu o quadrado de quatro noves e ganhou um que às vezes fica amarelo, na frente do gabinete. Mirela teve de entregar a cláusula dela como modelo para a saúde, que a mudou. E as três equipes da classe Rua passaram a ter um mês ruim visível, coisa que antes ninguém cobrava delas.

As saídas recusadas eram razoáveis. Manter o padrão anual preserva o desconto e a comparação, e serve bem a uma cidade em que nada para na rua. Deixar cada área escrever a sua regra respeita quem conhece o serviço, e devolve Otília aos 14 contratos sem resposta.

### Por que a régua vira território
A pesquisa sobre metas ajuda a ler a cena sem procurar culpados. Oyer e Courty e Marschke encontraram gente comum arrumando o tempo em volta da janela que lhe deram [@oyer1998; @courty2004]. Quem define a janela define quando os outros ficam tranquilos. Otília defendia mais do que um número. Defendia o direito de dizer, em nome de todos, quando está tudo bem.

O caso da energia mostra a outra face. O indicador era calculado e declarado por quem seria julgado por ele, e a fiscalização alcançava poucos [@tcu2026, p. 11-12]. Ali, como na prefeitura, a pergunta de quem cuida da arquitetura não é "quem tem razão?". É: **quem mede, quem ganha com o resultado, e são a mesma pessoa?**

### Quem ninguém chamou
"Entre 1h e 5h" parece a parte técnica e sem dono do acordo. Tem dono: Ivete e mais três pessoas. No Brasil, a lei trata a noite como trabalho mais pesado. Das 22h às 5h, na cidade, a hora de quem trabalha com carteira assinada vale 52 minutos e 30 segundos, com adicional de pelo menos 20% [@clt, art. 73]. Uma revisão de dezenas de metanálises liga o trabalho em turnos a sono insuficiente e a mais acidentes [@kecklund2016].

E há a ironia técnica. A manutenção é uma das causas mais comuns de parada [@meza2018, p. 6]. O acordo pede que ela seja feita na hora em que as pessoas estão mais cansadas, em nome da disponibilidade. Às vezes é o certo: às 3h, 20 pessoas usam o aplicativo, e às 7h, 3.000. Mas é uma troca, e quem paga por ela não estava na mesa. Dalva só percebeu na quarta-feira, quando Ivete escreveu perguntando se alguém tinha contado as folgas. A cláusula ganhou uma linha: no máximo duas madrugadas por mês, com a equipe avisada na mesma data que o público.

::: solucao Uma resposta possível para os dez minutos
"Antes da regra, uma pergunta para as duas: quando este número estiver ruim, quem precisa fazer o quê, e em quanto tempo?" Se a resposta de Otília for "ligar para Fausto no mesmo dia", a janela de um ano não serve nem para ela.

**De 0 a 5.** Reconhece o que cada uma protege (1). Mostra com número o que a média esconde (1). Propõe regra que caiba nas 14, e não um favor a Mirela (1). Diz quem perde, inclusive o desconto (1). Lembra de quem vai trabalhar na madrugada (1).
:::

**Um degrau acima.** Quem é principal não escolhe entre a régua de Otília e a de Mirela: pergunta que decisão cada régua alimenta, e escreve as duas com a janela à mostra. Aceita também a parte incômoda da neutralidade, que é cobrar de Mirela o mesmo que cobrou de Otília. Para quem dirige, o painel fala do próprio pedido. O gabinete quis "um número só" e recompensou quem o trouxe. Ninguém perguntou o que o número deixaria de mostrar. Uma diretora que quer saber quando algo vai mal pode pedir outra coisa: a lista curta do que falhou, com a hora, e o nome de quem já está cuidando.

## Pagar por mais cópias dá lucro até parar de dar
Carlos Mágno, em dissertação na Universidade Federal de Pernambuco, modelou um serviço de câmeras de vigilância em nuvem para uma empresa pequena. Comparou 18 arranjos de equipamento [@magno2015, p. 86-89]. Três deles contam a história:

| Arranjo | Custo | Disponibilidade no modelo | Parada por ano (conta nossa) |
|---|---|---|---|
| Sem cópias | R\$ 33.115,80 | 99,27% | 63,9 h |
| Duas máquinas de cada e uma câmera | R\$ 47.624,35 | 99,884% | 10,2 h |
| Três máquinas de cada e duas câmeras | R\$ 62.132,90 | 99,885% | 10,1 h |

Os primeiros 14,5 mil reais tiram quase 54 horas de parada por ano. Os 14,5 mil seguintes tiram **cinco minutos**. O que sobrou parado vem das peças que ninguém duplicou, como a ligação de rede. É o mesmo efeito da causa comum, visto pelo lado da conta a pagar.

É um modelo, com preços da época, e não uma medição em produção. Se um fornecedor oferecer uma terceira cópia de algo, pergunte **quem é o gargalo agora**.

## Até qual nove vale a pena subir?
O modelo de Mágno sugere uma regra que qualquer pessoa consegue aplicar. O próximo nove devolve nove décimos do tempo que ainda falta. Compre se esse tempo, para quem usa, valer mais do que custa.

Em Barra Alegre, com números inventados: o aplicativo está em 99% por mês, 432 minutos parados. Cada minuto, na média do dia, deixa 7 consultas sem resposta. A cidade estima R\$ 2 por consulta perdida, entre ligações para a ouvidoria e gente que chega atrasada.

| Subir de | Devolve por mês | Vale para a cidade | Teto de preço |
|---|---|---|---|
| 99% para 99,9% | 389 minutos | 2.723 consultas | R\$ 5.400 |
| 99,9% para 99,99% | 39 minutos | 272 consultas | R\$ 540 |
| 99,99% para 99,999% | 3,9 minutos | 27 consultas | R\$ 54 |

Por R\$ 54 por mês não se compra nem o tempo de discutir o assunto. A conta fica pronta para decisão: **o terceiro nove se paga, o quarto não**.

Desconfie da tabela em dois pontos, antes de usá-la. O valor de R\$ 2 é a parte mais frágil, e ele carrega uma escolha política: quanto vale o atraso de quem depende do ônibus? Uma média também esconde o pior caso. Se a perda de uma consulta no hospital não cabe em R\$ 2, a pior parada precisa de um limite próprio, que a conta do meio nunca vai pedir.

## Gente também é fonte de noves
Até aqui, pessoas apareceram como causa de falha. É metade da história. Richard Kuhn estudou as falhas da rede telefônica pública americana e concluiu que uma das chaves da confiabilidade era justamente a **intervenção humana**: as partes da rede eram pouco amarradas entre si, e isso dava tempo para alguém agir antes que o problema se espalhasse [@kuhn1997]. Lemos o resumo.

Gray, que atribuiu 42% das paradas à administração, fez questão de virar o número. Foram 41 erros críticos em mais de 1.300 anos somados de operação. Ele se espanta com o cuidado daquelas pessoas [@gray1985, p. 3-4].

Os dois recados cabem juntos. Quem conta falhas humanas sem contar os consertos humanos conclui que a solução é tirar gente. Quem desenha o serviço pode concluir outra coisa: dê às pessoas partes que se desligam em separado, tempo para pensar e o direito de dormir. O preparo para a hora da parada está em [aula:incidente].

## Quando a pergunta da janela atrapalha
**Quando o dano não cabe em minutos.** Se o serviço devolve o saldo errado por dez segundos, a disponibilidade é ótima e o problema é gravíssimo. Noves medem presença, e não acerto. O mesmo vale para vazamento de dados.

**Quando a pergunta vira duelo.** "Mas por qual janela?" dita com um sorriso, na frente do cliente do outro, encerra a conversa. A versão que funciona traz a conta feita: "se for por mês, dá 4 minutos; é isso mesmo?".

**Quando o serviço é pequeno.** Com 40 pedidos por mês, uma única falha é 2,5%. Nenhuma porcentagem com noves faz sentido. Conte falhas: "no máximo uma por trimestre".

**Quando há vida em jogo.** Central de emergência e equipamento médico seguem normas próprias, e a conversa começa pelo que acontece **durante** a parada: o papel, o telefone, o plano. Porcentagem nenhuma substitui isso. O caminho está em [aula:bia].

# agora
## Na segunda-feira: vinte minutos com um número que você já usa
Ache um número com noves em um documento da sua equipe: contrato, painel, apresentação.

1. **Escreva a janela.** Se não achar em cinco minutos, escreva "não informada".
2. **Converta para tempo**, na janela que ele diz e na do mês.
3. **Marque o tipo:** projeto, contrato, meta ou medida.
4. **Procure as exclusões** e some o máximo que elas permitem.
5. **Mande uma pergunta** a quem cuida do número: "qual foi a pior parada do último ano, e quanto durou?".

A quinta costuma ensinar mais que as outras quatro.

## Exercícios
::: exercicio 1. Três noves e meio
Uma oferta diz "99,95%". (a) Quanto pode faltar em um mês de 30 dias, em um trimestre de 90 e em um ano? (b) Quantos noves são, pela fórmula? (c) Uma parada de 50 minutos cumpre em quais janelas?
:::

::: solucao
(a) 0,05% de 43.200 são 21,6 minutos. De 129.600, 64,8. De 525.600, 262,8, ou 4 horas e 23 minutos.

(b) $-\log_{10} 0{,}0005 \approx 3{,}3$. O "e meio" da conversa é generoso: três noves e meio pela fórmula seriam 99,968%.

(c) No trimestre e no ano. No mês, não.
:::

::: exercicio 2. Metade das falhas ou metade do conserto
Um serviço para em média uma vez a cada 30 dias e leva 60 minutos para voltar. (a) Qual a disponibilidade? (b) O que rende mais: falhar com metade da frequência ou voltar na metade do tempo? (c) Então por que a escolha importa?
:::

::: solucao
(a) Trinta dias são 43.200 minutos. $A = 43200/(43200+60) = 99{,}861\%$.

(b) Empate, para efeitos práticos. Com o dobro do intervalo: $86400/86460 = 99{,}931\%$. Com metade do conserto: $43200/43230 = 99{,}931\%$. As duas contas são a mesma fração: $86400/86460 = 43200/43230$.

(c) Porque as duas opções mudam vidas diferentes. Falhar menos agrada a quem sofre no recomeço. Voltar antes agrada a quem está na fila. E o preço costuma ser diferente: voltar antes se treina, e falhar menos muitas vezes exige parar de mudar.
:::

::: exercicio 3. A demonstração da troca de janela
Um serviço cumpre a promessa $A$ em todos os meses do ano. Mostre que ele cumpre $A$ no ano. Depois dê um exemplo de que o contrário é falso, e diga quantos meses, no máximo, podem descumprir enquanto o ano cumpre.
:::

::: solucao
Seja $u = 1 - A$, $J_i$ a duração do mês $i$ e $P_i$ o tempo parado. Cumprir todo mês é $P_i \le u J_i$ para todo $i$. Somando, $\sum P_i \le u \sum J_i$, que é cumprir no ano.

O contrário é falso: com 99,99%, vinte minutos em janeiro e nada depois cumprem o ano e descumprem janeiro.

Quantos podem descumprir? Até **onze**, em meses de tamanho igual. Cada um pode passar do limite $uJ$ por um tantinho $e$, desde que o décimo segundo compense: $11(uJ + e) \le 12uJ$ exige $e \le uJ/11$. Doze não podem, porque a soma passaria. Assim, "cumpriu o ano" é compatível com onze meses de promessa quebrada.
:::

::: exercicio 4. Convença com o histórico
Um fornecedor teve 14 meses sem parada. As paradas típicas do ramo duram 30 minutos. (a) Que nível de disponibilidade esse histórico sustenta, com o critério de 5%? (b) O que mais você pediria?
:::

::: solucao
(a) $u = d \ln 20 / T$. Quatorze meses são cerca de 613.200 minutos. $u = 30 \times 3{,}0 / 613200 \approx 0{,}00015$. Sustenta 99,985%. Quase quatro noves, e não quatro.

(b) O registro de mudanças: um sistema que não mudou em 14 meses pode parar na primeira atualização. A definição de parada que usaram. E clientes parecidos com você, porque 14 meses de um serviço com pouco uso dizem pouco sobre o seu pico.
:::

::: exercicio 5. A segunda cópia
Um banco de dados fica fora 0,5% do tempo. A equipe propõe uma cópia de reserva, com o mesmo software, no mesmo prédio. Estima-se que 20% das paradas tenham causa comum às duas. (a) Qual a disponibilidade do par? (b) E se as causas comuns caíssem para 2%, com a cópia em outro prédio e atualizada em outro dia? (c) O que rende mais: a segunda medida ou uma terceira cópia no mesmo prédio?
:::

::: solucao
(a) $u = 0{,}2 \times 0{,}005 + (0{,}8 \times 0{,}005)^2 = 0{,}001 + 0{,}000016 = 0{,}001016$. São 99,90%, ou 8,9 horas por ano. Sozinho, eram 43,8 horas.

(b) $u = 0{,}02 \times 0{,}005 + (0{,}98 \times 0{,}005)^2 = 0{,}0001 + 0{,}000024 = 0{,}000124$. São 99,988%, ou 1,1 hora por ano.

(c) A segunda medida, de longe. A terceira cópia no mesmo prédio só mexe na parcela pequena, de 0,000016. A de 0,001 fica igual. **Separar vale mais que multiplicar.**
:::

::: exercicio 6. Vinte segundos com quem decide
Em até 20 segundos, em voz alta, explique a quem não é da área por que "99,99% por ano" pode ser pior do que "99,9% por mês".
:::

::: solucao
Um exemplo: "Os dois deixam parar mais ou menos o mesmo tempo de uma vez, uns 45 ou 50 minutos. No mensal, se passar disso, a gente sabe e cobra em trinta dias. No anual, pode ser em março, e só em dezembro alguém faz a conta."

**De 0 a 3.** Usa minutos, e não porcentagem (1). Diz quando se descobre (1). Não chama ninguém de enganador (1).
:::

## Um caso de qualificação: a central de leitos de Vila Rosa
O consórcio de saúde de Vila Rosa, fictício, escolhe o sistema que mostra leitos livres a 9 hospitais, dia e noite. Três ofertas, com o registro do último ano:

| | Oferta A | Oferta B | Oferta C |
|---|---|---|---|
| Promessa | 99,99% por ano | 99,9% por mês | 99,95% por trimestre |
| Exclusões | Manutenção programada | Nenhuma | Minutos com menos de 5% de erro |
| Paradas no ano | Uma, de 48 min | 22, somando 264 min; pior mês, 38 min; a mais longa, 26 min | Duas, de 50 min, em trimestres diferentes |
| Outros fatos | 6 manutenções de 3 h, à noite | Todas em horários variados | Três semanas com 4% dos pedidos falhando |
| Preço por ano | R\$ 310 mil | R\$ 340 mil | R\$ 290 mil |

Quem usa: a enfermeira que procura vaga de madrugada. Se o sistema para, ela liga para os 9 hospitais, um por um, por cerca de 25 minutos.

Escreva a recomendação em uma página. Diga se cada oferta cumpriu a própria promessa, quanto faltou de verdade, o que você pediria a cada uma e o que faria o parecer mudar.

::: solucao Comentário e critérios
**Todas cumpriram.** A: 48 minutos cabem em 52,6. B: o pior mês, 38, cabe em 43,2. C: 50 cabem em 64,8, e os 4% não contam. Três promessas cumpridas não ajudam a escolher.

**O que faltou de verdade.** A: $48 + 6 \times 180 = 1.128$ minutos, ou 99,79%. B: 264 minutos, 99,95%. C: 100 minutos pelo relógio, 99,98%. Contando pedidos, com uso parecido o ano todo, as três semanas somam $0{,}04 \times 21/365 = 0{,}23\%$. Com as paradas, 99,75%.

**Forma.** Para a enfermeira, o que dói é a fila de telefonemas. Paradas de 3 horas à noite, como as de A, são as piores: madrugada é hora de emergência. As de B duram em média 12 minutos, menos que os 25 dos telefonemas. Os 4% de C são traiçoeiros: ela não sabe se a vaga sumiu ou se o pedido falhou.

**Leitura 1.** B, apesar do preço: sem exclusões, com mês ruim visível e parada mais curta que o plano manual. Pedir teto de 30 minutos e redução das 22.

**Leitura 2.** C, se aceitar tirar o limite de 5% e contar pedidos. É a mais barata e a que menos para. O risco é descobrir que não aceita depois de assinar.

**Difícil de defender:** A, sem mudar a manutenção para partes. E qualquer escolha feita pelo número de noves.

**De 0 a 10.** Verifica as três promessas (1). Refaz a falta real, com exclusões (3). Trata os 4% (2). Liga a forma da parada à enfermeira (2). Pede algo concreto a cada oferta (1). Diz o que mudaria o parecer (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** As pessoas que aprovam contratos escolhem melhor quando a disponibilidade vem em tempo, em vez de porcentagem?

**Método.** Um experimento com cerca de 200 profissionais, sorteados em três grupos. Todos escolhem entre os mesmos pares de ofertas: um grupo vê porcentagens, outro vê minutos por mês, o terceiro vê minutos e a pior parada. Registre a escolha, o preço que aceitam pagar e a confiança. Publique o plano antes de coletar.

**Ameaças à validade.** Escolher em uma tela não é assinar um contrato. Quem aceita participar pode ser quem gosta de números. "Melhor" precisa de definição prévia: por exemplo, a oferta com menos perda em um cenário escrito.

**Por que vale.** O viés da economia de tempo foi medido no trânsito e na clínica [@svenson2008; @eriksson2013, p. 492]. Não encontramos nesta busca um teste com noves.

# lembrar
## O que está firme, o que é provável e o que é da aula
**Firme.** A conversão de porcentagem em tempo, a divisão por dez a cada nove, a troca de um nove ao passar do mês para o ano, a conta do tempo sem falha: é aritmética e probabilidade, com as suposições à vista. Quem tem exatamente a média que promete descumpre em boa parte dos anos.

**Bem apoiado.** Falhas chegam em rajadas e derrubam contas que supõem independência. Manutenção e operação aparecem entre as causas mais comuns. O custo de uma parada não é proporcional à duração, e a direção depende do negócio. Os estudos são de poucas empresas grandes.

**Da aula.** A regra de ler a pior interpretação, o teste dos quatro minutos, a cláusula de Barra Alegre, as duas classes de Dalva.

**Até onde lemos.** Das 24 obras desta aula, 6 foram lidas só no resumo: as de vendas, treinamento, turnos, telefonia, economia de tempo na clínica e contratos de telecomunicação. Das demais, lemos as partes indicadas na nota de cada uma.

## O debate: vale a pena ter porcentagem?
**Contra.** Mogul e Wilkes defendem que noves não bastam, e que é difícil dizer o que "no ar" significa para quem usa [@mogul2019, p. 1-2]. Hauer e colegas mostram que a média do mês pinta um retrato mais rosado que a realidade, e propõem olhar todas as janelas ao mesmo tempo [@hauer2020, p. 550-551]. Littlewood e Strigini lembram que há níveis que ninguém consegue demonstrar [@littlewood1993, p. 7].

**A favor.** Um número comum permite comparar, contratar e cobrar. Sem ele, volta o "melhor esforço" que a parte curta recusou. E as alternativas pedem dados que uma cidade pequena não tem.

A posição da aula fica no meio, e pode ser contestada. Use a porcentagem para combinar. Nunca a use sozinha para entender. Ao lado dela, sempre, a janela, a pior parada e uma pessoa que estava esperando.

## Perguntas em aberto e como investigar cada uma
**Quanto promete quem mede a si mesmo?** O caso da energia sugere que o ponto fraco está nas exclusões. *Como investigar:* comparar, em um mesmo grupo de serviços públicos digitais, o número declarado e o de uma sonda independente, por um ano. *Ameaça:* a sonda erra também, e mede de um lugar só. *O que mudaria a conclusão:* diferenças pequenas e sem direção.

**A janela que anda muda o trabalho de verdade?** A conta diz que ela encurta a anistia. Os estudos de vendas e de treinamento sugerem que as pessoas reorganizam o tempo em volta da regra [@oyer1998; @courty2004]. *Como investigar:* acompanhar equipes antes e depois da troca, olhando quando fazem mudanças arriscadas. *Ameaça:* quem troca a janela costuma trocar outras coisas.

**Quanto da causa comum dá para ver antes?** Ford e colegas mediram rajadas em máquinas de uma empresa [@ford2010, p. 5]. Quem compra de três fornecedores não sabe o que eles dividem por baixo. *Como investigar:* mapear dependências declaradas e comparar com paradas simultâneas públicas. *Ameaça:* só se vê o que vira notícia.

## O que faria esta aula mudar de conselho
- Um experimento em que mostrar minutos piorasse as escolhas.
- Evidência de que a janela mensal aumenta o plantão noturno sem melhorar a vida de quem usa.
- Um padrão público e obrigatório de disponibilidade, com janela e exclusões fixas, que tornasse a pergunta desnecessária.

## Frases para levar
- **"Em que janela?"**
- **"Quanto dá isso em minutos?"**
- **"Quantas vezes, e quanto durou a pior?"**
- **"O que ficou de fora, e quem decide que ficou?"**
- **"As cópias têm o que em comum?"**
- **"Quem vai estar acordado para isso?"**
