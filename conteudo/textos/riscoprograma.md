# ideia
## A pergunta da folha é um experimento mental, e ele tem uma regra escondida
"Se entregarmos tudo no prazo e como pedido, esse risco ainda existe?" A pergunta manda imaginar um mundo que ainda não aconteceu e comparar com o de hoje. A estatística chama isso de **contrafactual**. Um contrafactual só tem resposta depois que se diz o que muda e **o que fica igual**.

É aí que a pergunta pode enganar. Há dois jeitos de imaginar o festival abrindo no dia certo. No primeiro, o trabalho coube no tempo. No segundo, ele não coube, e a equipe pulou os testes. Os dois mundos cumprem a data. No primeiro, a chance de vender a mesma cadeira duas vezes é a de sempre. No segundo, ela é muito maior. Quem responde "o atraso some" sem dizer de qual mundo fala pode estar trocando um risco por outro.

::: definicao Risco do produto e risco do programa, nesta aula
Chame de **entrega limpa** o mundo em que tudo chega na data, com o escopo combinado e **com o trabalho que estava previsto, teste incluído**. O **risco do produto** é a perda que ainda se espera na entrega limpa. O **risco do programa** é a diferença entre a perda que se espera hoje e essa. As duas partes somam o total, porque a segunda é definida como o que falta para chegar a ele.
:::

A expressão "teste incluído" é acréscimo desta aula à pergunta da primeira passada. Sem ela, a separação premia quem corta. Com ela, o corte aparece no lugar certo: uma ação do programa que **aumenta** o risco do produto. A conta está em "Veja acontecer".

## Um manual de defesa separa por natureza e por controle, e nós separamos por desaparecimento
O Departamento de Defesa dos Estados Unidos publica um guia de riscos para os seus programas de compra. A edição de 2023 divide os riscos em três grupos [@rio2023, p. 12-13].

- **Técnico**: pode impedir o item final de funcionar como se queria. Vem de requisitos, engenharia, integração, teste, fabricação, treinamento.
- **Programático**: não é técnico e está, em geral, sob controle ou influência de quem conduz. Vem de estimativas, planejamento, execução, comunicação e desenho do contrato.
- **De negócio, ou externo**: não é técnico e nasce fora do escritório do programa, ou fora do controle dele. Vem de dependências, verba, prioridades, regulação e mercado.

Compare com a folha de Marta. "Vender a mesma cadeira duas vezes" é técnico nos dois sistemas. "Pedidos novos toda semana" é programático se quem conduz pode recusar, e externo se não pode. "A equipe de pagamento atrasar" é externo no guia, porque depende de outra equipe. Na nossa pergunta, os dois últimos caem na mesma caixa.

O guia usa dois critérios de uma vez: a **natureza** do problema e o **controle** sobre ele. A nossa pergunta usa um só: o que acontece com o risco quando a entrega sai limpa. O critério do controle diz **para quem escalar**. O do desaparecimento diz **que tipo de ação resolve**. Um não substitui o outro, e a boa folha tem as duas colunas.

O próprio guia avisa que a fronteira vaza. Um risco costuma atravessar categorias: a causa pode ser técnica, e a deficiência técnica cria riscos de custo e de prazo [@rio2023, p. 13]. A aula vai além e mostra a volta: o prazo também cria risco técnico. As famílias de risco de arquitetura, com a taxonomia clássica do Software Engineering Institute, estão em [aula:riscoarq].

## A separação nasceu de uma briga sobre o que é sucesso
Antes de separar riscos, os estudiosos de projetos precisaram separar **sucessos**. Se o sucesso é um só, o risco também é um só.

Em 1988, Anton de Wit defendeu que o sucesso do projeto e o sucesso da gestão do projeto são coisas diferentes. Lemos o argumento na tese de Gabriel Fernandes, que o resume: a melhor medida seriam os objetivos, que são muitos e mudam conforme a pessoa interessada, a fase e o nível de quem dirige [@fernandes2022, p. 46]. Em 1999, David Baccarini deu à ideia a forma que ficou. Ele parte do quadro lógico, um método que arruma objetivos em quatro andares: meta, propósito, saída e insumo. O **sucesso do produto** trata dos dois de cima. O **sucesso da gestão do projeto** trata dos dois de baixo [@baccarini1999]. Lemos o resumo dele.

Os quatro andares ajudam a ler a folha do festival.

| Andar | Pergunta | No festival | Risco típico |
|---|---|---|---|
| Meta | Para que tudo isso? | Mais gente no teatro | O público some mesmo com o sistema perfeito |
| Propósito | O que a entrega permite? | Comprar sem fila | A tela confunde |
| Saída | O que fica pronto? | O sistema de ingressos | O pagamento atrasa |
| Insumo | O que se gasta? | Gente, tempo, verba | A equipe perde uma pessoa |

A distribuição dos exemplos é nossa. Repare na primeira linha. O sistema pode chegar no dia, funcionar como pedido e não levar ninguém ao teatro. Esse risco também sobrevive à entrega limpa. Por isso a aula o deixa do lado do produto, com um aviso: quem trata a tela confusa é quem desenha, e quem trata a meta errada é quem decidiu fazer o sistema. Uma terceira pergunta separa os dois: **"se funcionar como pedido, a vida de quem melhora?"**. A resposta em dinheiro é assunto de [aula:valor].

A tese de Fernandes mostra que a separação continua mal resolvida. Ele examinou os periódicos da área e concluiu que as escalas mais usadas dirigem a pergunta sobre sucesso aos gestores de projeto. As outras dimensões são reconhecidas no texto e não são medidas diretamente [@fernandes2022, p. 6]. Quem responde pela data é também quem diz se deu certo.

## A pesquisa de software chegou à mesma divisão por outro caminho
Nos anos 1990, Sarma Nidumolu estudou 64 projetos de software, no setor bancário e em outros. Ele propôs uma peça intermediária, o **risco residual de desempenho**: a dificuldade de estimar, já nas fases finais, como o projeto vai terminar. A incerteza do projeto aumentava esse risco, e os dois pioravam o desempenho. A coordenação vertical, feita por quem tem autoridade, como gerentes e comitês, reduzia ambos [@nidumolu1995]. Lemos o resumo. A ideia que interessa aqui: a dúvida que sobra **perto do fim** é uma grandeza própria, e não um resto da dúvida do começo.

Em 2004, Linda Wallace, Mark Keil e Arun Rai mediram seis dimensões de risco em projetos de software. Agruparam as dimensões em subsistema social, subsistema técnico e gestão do projeto. O modelo deles encontrou uma ordem: o risco social influencia o técnico, que influencia o da gestão, que influencia o desempenho [@wallace2004]. É um modelo exploratório, e lemos só o resumo. Ainda assim, ele contraria um hábito. A folha de riscos costuma tratar o prazo como **origem**. Nesse estudo, o risco de gestão aparece como o último elo antes do resultado.

Janne Ropponen e Kalle Lyytinen perguntaram a gerentes e extraíram seis componentes de risco. O primeiro é cronograma. Depois vêm funcionalidade, subcontratação, requisitos, uso de recursos com desempenho, e pessoas. O cuidado sistemático com riscos apareceu ligado aos componentes de cronograma, de requisitos e de pessoas [@ropponen2000]. O resumo não diz o mesmo dos outros três. Uma leitura possível, que é da aula: a gestão de riscos, como praticada, protege melhor a entrega do que aquilo que se entrega.

E Henri Barki, Suzanne Rivard e Jean Talbot acompanharam 75 projetos ao longo do tempo. O melhor jeito de gerir um projeto arriscado dependia **do que se chamava de sucesso**. Quando o critério era cumprir o orçamento, os projetos arriscados que davam certo tinham muita integração interna e muito planejamento formal. Quando o critério era a qualidade do sistema, tinham muita participação de quem usa [@barki2001]. Aqui está, com dado, a razão de separar os dois riscos: **eles pedem remédios diferentes**. Planejar melhor não conserta a tela. Mostrar a tela não conserta o plano.

## O direito brasileiro já tem um nome para cada um
Quem contrata uma obra e a recebe tarde tem um problema. Quem a recebe na data e com defeito tem outro. A lei não os confunde.

O atraso se chama **mora**. Está em mora quem não cumpre no tempo, no lugar e na forma combinados (art. 394 do Código Civil). O defeito escondido se chama **vício redibitório**: a coisa recebida pode ser recusada quando tem defeito oculto que a torna imprópria ao uso ou diminui o valor (art. 441) [@cc2002]. São capítulos diferentes, com regras diferentes.

Há uma ponte entre eles, e ela explica o festival. Se a prestação, por causa da mora, **se torna inútil** a quem a esperava, essa pessoa pode recusá-la e pedir perdas e danos (art. 395, parágrafo único) [@cc2002]. O sistema de ingressos que fica pronto depois do festival é o exemplo escolar. O atraso deixou de ser atraso e virou inutilidade. Em um programa com dia marcado, existe uma data a partir da qual o risco do programa **consome** o produto inteiro. Encontre essa data antes de discutir qualquer outra.

A lei de licitações põe a separação dentro do processo de entrega. A obra ou o serviço é recebido duas vezes. Primeiro, provisoriamente, por quem fiscaliza, quando se verificam as exigências técnicas. Depois, definitivamente, com termo que comprove o que o contrato exigia. E receber não perdoa: a responsabilidade pela solidez e pela segurança continua (Lei 14.133, art. 140, incisos e § 2º) [@lei14133]. O desenho é bom fora do governo também. "Chegou" é um ato. "Serve" é outro, com outra pessoa e outra data.

Nada disto é aconselhamento jurídico. Se há contrato e prejuízo na mesa, chame quem advoga.

## Projeto, programa e as palavras que atrapalham
Em português, "programa" quer dizer software e quer dizer conjunto coordenado de projetos. Aqui vale o segundo sentido: **a organização temporária que produz a entrega**, seja um projeto grande, seja um conjunto deles. Um "erro no programa" pode ser um defeito no código ou uma falha de coordenação. Escreva "sistema" para um e "entrega" para o outro, e metade da confusão da sexta-feira acaba.

Seis vizinhos merecem distância.

- **Incerteza da estimativa** é não saber quanto tempo leva. É matéria-prima do risco do programa, e tem aula em [aula:cone] e em [aula:faixa].
- **Otimismo** é uma das causas do atraso. As explicações rivais estão em [aula:atraso].
- **Dependência** é a espera por outra equipe. Como achá-la está em [aula:dependencia].
- **Escopo que cresce** é tratado como fronteira em [aula:naoescopo]. Aqui ele entra pelo efeito: o que se deixa de fazer para caber.
- **Problema** já aconteceu. A diferença está em [aula:raid].
- **Prioridade entre riscos** é outra pergunta. A ferramenta mais usada para respondê-la, e o que ela erra, estão em [aula:matrizrisco].

O que fica com esta aula: **por onde passa a fronteira entre os dois riscos, como um vira o outro, quando vale abrir com defeito e quem precisa ter o direito de adiar.**

# imagine
## A cozinha e a estrada não são tão separadas
**Onde acerta.** O sabor do bolo e a hora da chegada pedem pessoas e remédios diferentes. Trocar a receita não abre o trânsito. Combinar a hora não melhora a massa.

**Onde engana.** A imagem sugere dois mundos que não se tocam. Eles se tocam no forno. Se a farinha chegou tarde e a festa é às quatro, alguém tira o bolo antes da hora. Ele chega pontual e cru. Quem olha o relógio marca sucesso. Quem corta a fatia descobre para onde foi o atraso.

**O que esconde.** Falta uma pessoa na história: a que pode dizer "a festa começa às cinco". Se ninguém na família pode mexer no horário, a cozinheira só tem duas saídas, esconder o atraso ou assar menos. Nenhuma das duas aparece no convite. A última parte desta aula volta a essa pessoa.

# preveja
## "Se há pressa, a qualidade cai": a previsão é boa e incompleta
Quase todo mundo prevê que apertar o prazo piora o produto. A melhor revisão que encontramos confirma o sentido e complica o resto. Miikka Kuutila e colegas examinaram 5.414 fontes e ficaram com 102 trabalhos sobre pressão de tempo em software. A maioria dos estudos de melhor qualidade relata mais produtividade e menos qualidade sob pressão [@kuutila2020, p. 1].

"A maioria" esconde discordâncias. Na tabela que resume os efeitos, um estudo com 991 projetos de empresa não achou aumento de defeitos em cronogramas acelerados. Outro, com 530 projetos, viu piora na satisfação de quem contratou. Em um estudo de 66 projetos, a pressão de prazo aparece ligada a mais defeitos, e a de orçamento, a menos, em correlações sem controle de outros fatores [@kuutila2020, p. 45, 47]. Os autores tratam a frase "a pressão melhora a eficiência e reduz a qualidade" como generalização: depende da quantidade de pressão, do tipo de tarefa e de como a equipe a sente [@kuutila2020, p. 50]. Tarefas com muito raciocínio de algoritmo sofrem mais.

Um achado dessa revisão vale mais do que a média. A pressão aparece sobretudo **no teste**. O motivo é de posição: o teste é a última fase antes da entrega e recebe os atrasos de todas as anteriores [@kuutila2020, p. 51]. Guarde isso. É o cano por onde o risco do programa entra no produto.

## "Dando folga, a qualidade volta"
A segunda previsão parece consequência da primeira. Robert Austin a contrariou com um modelo. Nele, quem programa se importa com a qualidade e teme o efeito de perder um prazo na carreira. Diante do aperto, pode tomar um **atalho**, que não aparece na hora. O modelo mostra que somar folga aos prazos **nem sempre** preserva a qualidade. E que os atalhos podem até sumir com prazos agressivos [@austin2001].

O resultado parece absurdo, e o resumo não detalha o mecanismo. A leitura da aula é esta: quando quase ninguém consegue cumprir o prazo, perdê-lo deixa de dizer algo sobre a pessoa. Sem vergonha a esconder, não há por que esconder. Se for isso, a variável importante não é o tamanho da folga. É **quanto custa a alguém dizer que não deu**. O modelo é teoria, e não medida. Ninguém deveria sair dele marcando datas impossíveis. O próprio resumo oferece uma saída mais humana: permitir que a **estimativa** e o **prazo** sejam números diferentes. A diferença entre os dois é o assunto de [aula:estimativa].

## "Perto da data, a dívida sempre cresce"
Joshua Edbert, Zadia Codabux e Roberto Verdecchia foram conferir em código aberto. Eles analisaram 12,3 mil alterações e 371 versões de oito projetos com calendário fixo de lançamento. Em alguns, a dívida técnica, medida por uma ferramenta de análise de código, crescia à medida que a data chegava: foi assim em 56,3% das janelas do Home Assistant e em 50% das do GitLab [@edbert2025, p. 1, 6]. No Django, que também lança em ritmo fixo, o padrão mais comum era outro, com pico no meio do intervalo e sem corrida final. Os projetos mais maduros não mostraram acúmulo claro [@edbert2025, p. 6, 9].

Os autores são diretos: não acharam padrão definitivo nem evidência de causa [@edbert2025, p. 8]. Para esta aula, a variação é a notícia. A mesma data produz efeitos diferentes em equipes diferentes. O prazo não determina o corte. **Alguma prática entre o prazo e o código** decide.

## "Se a equipe ficar mais rápida, a entrega sai antes"
Parece uma conta de velocidade. Morris Cohen, Jehoshua Eliashberg e Teck-Hua Ho montaram um modelo do desenvolvimento em etapas, em que cada semana melhora o produto e adia a venda. Um dos resultados: aumentar a velocidade de melhoria **não leva necessariamente a lançar antes**. Leva sempre a um produto melhor [@cohen1996]. Quem fica mais produtivo passa a ganhar mais com cada semana, e pode valer a pena ficar.

É um modelo de empresa que busca lucro, e lemos o resumo. A tradução para a folha é útil. Uma ferramenta que acelera o time não reduz sozinha o risco do programa. A organização decide o que fazer com o tempo que sobrou, e o costume é gastá-lo em mais escopo. Se a intenção era proteger a data, isso precisa ser dito antes de a ferramenta chegar.

## "O painel está em 98,7%"
A quarta previsão é sobre quem lê o relatório. Antes da abertura de um aeroporto em 1998, a direção informou ao governo que um sistema, visto como um todo, era 98,7% confiável. A comissão que investigou o caso classificou a informação como declaração incorreta e registrou que o comitê de governo foi, de fato, induzido a erro. Ela não encontrou prova suficiente de intenção [@hk1999, p. IX]. O caso inteiro está em "Quebre de propósito".

O número parecia responder "o sistema está pronto?". Uma confiabilidade medida em certas condições não diz nada sobre carga cheia, operadores sem treino e outros sistemas falhando junto. Antes de aceitar uma porcentagem de prontidão, pergunte três coisas: **porcentagem de quê, medida sob que carga e por quem**. Se a resposta for "de tarefas concluídas", o número fala do programa. A abertura vai testar o produto.

## Quem conduz enxerga o que conduz
Peça a quem gerencia projetos que diga o que dá errado e a resposta terá um lado. Alexsandro Silva ouviu 129 gerentes de projetos de tecnologia ligados à associação profissional no Ceará. O problema mais citado foi mudança constante de escopo, com 69,8%. Logo depois veio o não cumprimento dos prazos, com 69%. Retrabalho por falta de qualidade do produto teve 22,5% [@silva2024, p. 70-71].

É tentador ler que a qualidade incomoda três vezes menos. A amostra é de uma associação, em um estado, e a pergunta foi feita a quem responde pelo prazo. Em outra cadeira, a de quem atende o público depois da entrega, a ordem poderia ser outra. A pesquisa não perguntou, e nós não sabemos. Use o dado como lembrete: **uma folha escrita só por quem conduz a entrega terá quase só risco de entrega**.

# rodar
## Setenta e oito mil de risco, em duas partes
A folha de Marta separa riscos por nome. Agora vamos separar **dinheiro**. Os números são inventados, em milhares.

Se o festival abrir a venda tarde, perde 120. Se abrir com o defeito da cadeira vendida duas vezes, perde 300, em devoluções, brigas na porta e imprensa. A chance de atrasar é de 40%. A chance de o defeito chegar ao público, com os testes previstos, é de 10%, atrasando ou não.

- **Hoje**, a perda esperada é $0{,}4 \times 120 + 0{,}1 \times 300 = 48 + 30 = 78$.
- **Na entrega limpa**, o atraso some e o teste continua: $0{,}1 \times 300 = 30$. Esse é o risco do produto.
- **O que sumiu** foi $78 - 30 = 48$. Esse é o risco do programa.

A maior parte está no programa. Uma diretora que visse 48 contra 30 mandaria cuidar da data. Ela teria razão, e o perigo está no como.

## O atalho zera um risco e piora o total
Faltam duas semanas de trabalho e o prazo é fixo. Alguém propõe cortar o ensaio de carga e a revisão da regra das cadeiras. A data fica garantida. A chance do defeito sobe de 10% para 45%.

A perda esperada vira $0{,}45 \times 300 = 135$. O risco do programa caiu de 48 para zero. O total subiu de 78 para 135.

```svg alt="Três barras: hoje, 30 do produto e 48 do programa; na entrega limpa, 30; com o atalho, 135, todos do produto" legenda="Comprimento é perda esperada, em milhares. A linha tracejada marca o total de hoje. O atalho apaga a parte verde e deixa uma barra que passa da linha."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="14" y="36" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">hoje</text><rect x="14" y="46" width="78.0" height="40" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><rect x="95.0" y="46" width="124.80000000000001" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="53.0" y="71" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="157.4" y="71" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">programa 48</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">entrega limpa</text><rect x="14" y="132" width="78.0" height="40" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="53.0" y="157" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="102" y="157" font-size="15" fill="#a9b7c6" text-anchor="start">só o produto</text><text x="14" y="208" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">com o atalho</text><rect x="14" y="218" width="351.0" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="26" y="243" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">produto 135</text><path d="M217 100V268" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="216.8" y="286" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">78</text><text x="200" y="310" font-size="15" fill="#e6edf3" text-anchor="middle">o total subiu de 78 para 135</text></svg>
```

Quando o atalho compensaria? Quando a nova chance de defeito, vezes 300, ficasse abaixo de 78. O limite é $78 / 300 = 26\%$. Um corte que leva o defeito de 10% para 20% ainda valeria a pena, nessa conta. **O corte não é um pecado. É uma troca com preço, e o painel do prazo mostra só o lado bom dela.** Peça a quem propõe o corte um número para o outro lado, mesmo que seja uma faixa.

Falta uma coluna na folha de sexta, então. Ao lado de "o que vamos fazer com este risco", escreva: **"que risco do outro lado esta ação aumenta?"**. Se a resposta for "nenhum", a ação é boa ou não foi pensada.

## Abrir com defeito às vezes é a escolha certa
Existe um exagero oposto ao do atalho, que é esperar o produto perfeito. Desde o fim dos anos 1970, a pesquisa em confiabilidade de software trata a data de lançamento como uma conta. O modelo mais conhecido, de Amrit Goel e Kazu Okumoto, supõe que as falhas são achadas depressa no começo e cada vez mais devagar. Se há $a$ falhas para achar e a taxa é $b$, o número esperado de achadas até o tempo $t$ é $a(1 - e^{-bt})$ [@nagaraju2020, p. 2].

Consertar antes custa $c_1$ por falha. Consertar depois custa $c_2$, que é maior. Cada semana de teste custa $c_3$. O custo total é [@nagaraju2020, p. 3]:

$$ c(t) = c_1\, a(1 - e^{-bt}) + c_2\, a e^{-bt} + c_3 t $$

Adiar demais gasta semanas para achar quase nada. Adiar de menos solta falhas caras. No meio há um ponto melhor, e a prova dele está em "Linha a linha":

$$ t^{*} = \frac{1}{b} \ln\!\left( \frac{ab\,(c_2 - c_1)}{c_3} \right) $$

O programa abaixo compara duas entregas com as mesmas 60 falhas. Só muda o preço de uma falha que escapa.

```python rodar
from math import exp, log

FALHAS, ACHA, ANTES, SEMANA = 60, 0.25, 1, 15


def custo(t, depois):
    restam = FALHAS * exp(-ACHA * t)
    achadas = FALHAS - restam
    return ANTES * achadas + depois * restam + SEMANA * t


def melhor(depois):
    x = FALHAS * ACHA * (depois - ANTES) / SEMANA
    return log(x) / ACHA if x > 1 else 0


for depois in (6, 20):
    t = melhor(depois)
    perda = custo(4, depois) - custo(t, depois)
    print(f"cada falha solta custa {depois} mil")
    print(f"  melhor data: {t:.1f} semanas de teste")
    print(f"  falhas que escapam: {FALHAS * exp(-ACHA * t):.0f}")
    print(f"  abrir na semana 4 custa {perda:.0f} mil a mais")
```

Com falhas baratas, abrir na semana 4 custa 14 mil a mais do que esperar o ponto ideal. Se o atraso custar mais do que isso, **abra na semana 4**, com 22 falhas soltas e uma equipe pronta para consertar. Com falhas a 20 mil, abrir cedo custa 243 mil a mais, e quase nenhuma data de cartaz vale isso.

A pergunta que decide deixou de ser "está pronto?". Ela virou: **quanto custa uma falha que escapa, comparado com uma semana?** Um site de receitas e a pista de um aeroporto dão respostas opostas.

```svg alt="Duas curvas de custo em forma de vale; a de falha barata tem o fundo em 6,4 semanas e quase plano; a de falha cara tem o fundo em 11,8 e é muito alta na semana 4" legenda="A bolinha marca a melhor data de cada curva. Na linha amarela, a curva verde está perto do seu fundo e a vermelha está longe. A mesma data é razoável para uma entrega e cara para a outra."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M48 40V250H390" fill="none" stroke="#475569" stroke-width="2"/><path d="M48.0 188.8L53.2 191.3L58.5 193.5L63.8 195.6L69.0 197.5L74.2 199.3L79.5 200.9L84.8 202.4L90.0 203.8L95.2 205.0L100.5 206.1L105.8 207.1L111.0 208.1L116.2 208.9L121.5 209.6L126.8 210.3L132.0 210.8L137.2 211.3L142.5 211.8L147.8 212.1L153.0 212.4L158.2 212.7L163.5 212.9L168.8 213.0L174.0 213.1L179.2 213.2L184.5 213.2L189.8 213.2L195.0 213.1L200.2 213.0L205.5 212.9L210.8 212.7L216.0 212.5L221.2 212.3L226.5 212.0L231.8 211.8L237.0 211.5L242.2 211.2L247.5 210.8L252.8 210.5L258.0 210.1L263.2 209.7L268.5 209.3L273.8 208.9L279.0 208.5L284.2 208.0L289.5 207.6L294.8 207.1L300.0 206.7L305.2 206.2L310.5 205.7L315.8 205.2L321.0 204.7L326.2 204.2L331.5 203.6L336.8 203.1L342.0 202.6L347.2 202.0L352.5 201.5L357.8 200.9L363.0 200.4L368.2 199.8L373.5 199.2L378.8 198.6L384.0 198.1" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="183.2" cy="213.2" r="6" fill="#34d399" stroke="#0f1419" stroke-width="2"/><path d="M48.0 46.0L53.2 57.1L58.5 67.5L63.8 77.2L69.0 86.3L74.2 94.8L79.5 102.8L84.8 110.2L90.0 117.2L95.2 123.6L100.5 129.7L105.8 135.3L111.0 140.6L116.2 145.5L121.5 150.1L126.8 154.3L132.0 158.3L137.2 162.0L142.5 165.4L147.8 168.6L153.0 171.5L158.2 174.3L163.5 176.8L168.8 179.1L174.0 181.3L179.2 183.2L184.5 185.1L189.8 186.7L195.0 188.3L200.2 189.7L205.5 191.0L210.8 192.1L216.0 193.2L221.2 194.1L226.5 195.0L231.8 195.7L237.0 196.4L242.2 197.0L247.5 197.5L252.8 198.0L258.0 198.4L263.2 198.7L268.5 199.0L273.8 199.2L279.0 199.4L284.2 199.5L289.5 199.5L294.8 199.6L300.0 199.6L305.2 199.5L310.5 199.4L315.8 199.3L321.0 199.1L326.2 199.0L331.5 198.7L336.8 198.5L342.0 198.2L347.2 198.0L352.5 197.7L357.8 197.3L363.0 197.0L368.2 196.6L373.5 196.3L378.8 195.9L384.0 195.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="295.3" cy="199.6" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><path d="M132 60V250" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="138" y="58" font-size="15" fill="#facc15" text-anchor="start">cartaz: semana 4</text><text x="262" y="150" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">falha a 20 mil</text><text x="140" y="238" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">falha a 6 mil: 6,4</text><text x="295.38" y="186" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">11,8</text><text x="48" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="132" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="300" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="384" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="220" y="292" font-size="15" fill="#a9b7c6" text-anchor="middle">semanas de teste</text><text x="14" y="30" font-size="15" fill="#a9b7c6" text-anchor="start">custo total</text></svg>
```

::: limite O que o modelo esconde
Ele supõe que toda falha custa igual, que consertar não cria falha nova e que se conhece $a$ e $b$. Vidhyashree Nagaraju e Lance Fiondella testaram o uso real da fórmula com um conjunto de dados clássico. Quem obedecesse à primeira recomendação de lançar pagaria 1,208 vez o custo ótimo. Esperar que a recomendação se repetisse várias vezes derrubava o excesso para menos de 1% [@nagaraju2020, p. 4]. É um único conjunto de dados. A lição prática é barata: **não lance no primeiro dia em que a conta disser sim**.
:::

## O último da fila paga pelos atrasos de todos
De onde vem o corte do teste, se ninguém o propôs? Do calendário. A construção vem antes, o teste vem depois, e a data final está impressa. Cada semana de atraso na construção sai do teste, sem votação.

Suponha seis semanas de teste no plano. A construção atrasa zero, duas, quatro ou seis semanas, com chances de 40%, 30%, 20% e 10%. Em média, sobram quatro semanas de teste. Quantas falhas escapam?

```python rodar
from math import exp

TESTE = 6
ATRASOS = {0: 0.4, 2: 0.3, 4: 0.2, 6: 0.1}


def restam(semanas):
    return 60 * exp(-0.25 * semanas)


medio = sum(p * (TESTE - a) for a, p in ATRASOS.items())
certa = sum(p * restam(TESTE - a) for a, p in ATRASOS.items())

print(f"teste previsto: {TESTE} semanas")
print(f"teste que sobra, em média: {medio:.0f} semanas")
print(f"falhas soltas no plano: {restam(TESTE):.1f}")
print(f"falhas soltas com o teste médio: {restam(medio):.1f}")
print(f"falhas soltas, em média: {certa:.1f}")
```

O plano prometia 13 falhas soltas. Quem faz a conta com o teste médio espera 22. O valor esperado certo é 25, quase o dobro do plano. A média do tempo engana porque o prejuízo **não é uma linha reta**: perder as duas últimas semanas de teste dói menos do que perder as duas primeiras. O mês ruim, em que não sobra teste nenhum, solta 60 falhas e puxa a média.

Essa é a forma exata de uma frase vaga. O risco do programa vira risco do produto, e **a variação** do prazo, sozinha, já piora o produto, mesmo quando o atraso médio é aceitável.

## A tabela que põe os dois riscos na mesma folha
James Cusick, que dirigia testes em uma empresa de software, contou como negociava cortes. Em vez de defender "mais teste", ele levava uma tabela. Em cima, cinco níveis de teste, com pessoas e semanas. Embaixo, uma linha que a reunião não costumava ver: **os defeitos que chegariam ao público** [@cusick2007, p. 2-4].

O exemplo dele parte de 800 defeitos previstos em um produto de 100 mil linhas [@cusick2007, p. 6].

| Nível de teste | Semanas de calendário | Defeitos removidos | Defeitos entregues |
|---|---|---|---|
| Mínimo | 3 | 10% | 720 |
| Baixo | 6 | 30% | 560 |
| Médio | 8 | 60% | 320 |
| Alto | 12 | 85% | 120 |
| Extenso | 16 | 95% | 40 |

São estimativas para ilustrar, com médias do setor, e o relato é de quem criou a ferramenta. O valor está na forma. Quem pede "corte de doze semanas para oito" vê, na mesma linha, 200 defeitos a mais. Ninguém precisa acusar ninguém. A pessoa que pede o corte passa a **assinar** os dois números.

## Um indicador que avisa antes do painel
O painel do prazo diz se a data continua de pé. Ele não diz o que foi usado para segurá-la. Dá para construir um aviso com três números que toda equipe já tem.

$$ \text{margem de teste} = \frac{\text{semanas de teste que restam}}{\text{semanas de teste que faltam fazer}} $$

Com 1 ou mais, o teste ainda cabe. Suponha que o plano pedia seis semanas, uma já foi feita, e faltam quatro para a data. A margem é $4/5 = 0{,}8$. Se na semana seguinte a construção continuar ocupando todo mundo, vira $3/5 = 0{,}6$. **A data não se mexeu, e o risco do produto cresceu na frente de todos.**

O indicador é desta aula e não foi validado por estudo. O que o sustenta é a posição do teste no fim da fila. Ele tem dois defeitos conhecidos. Alguém pode reduzir o denominador, dizendo que "agora só faltam duas semanas de teste". Por isso a mudança do denominador precisa de nome e data ao lado. E ele não vale para equipes que testam junto com a construção: nelas, conte o que ainda não foi testado, em vez de semanas.

## A folha de sexta com duas colunas a mais
Uma reunião de quarenta minutos dá conta. Os tempos são sugestão da aula.

1. **Defina a entrega limpa (5 min).** Escreva a data, o escopo e o teste previsto. Sem o terceiro item, a pergunta não funciona.
2. **Colha dos dois lados (10 min).** Metade da lista vem de quem conduz. A outra metade vem de quem usa, opera ou atende depois. O estudo de Silva, em "Preveja", mostra por quê.
3. **Faça a pergunta (10 min).** Some ou continua? Se a resposta for "depende", o risco são dois. Escreva os dois.
4. **Dê um remédio do tipo certo (10 min).** Produto pede teste, protótipo, projeto. Programa pede troca, sequência, acordo, dinheiro.
5. **Preencha a coluna do outro lado (5 min).** Que risco esta ação aumenta?

| Risco | Some na entrega limpa? | Remédio | O que o remédio aumenta | Dona |
|---|---|---|---|---|
| Cadeira vendida duas vezes | Não | Ensaio com 500 pessoas ao mesmo tempo | Uma semana de prazo | Igor |
| Pagamento atrasa | Sim | Venda no balcão por duas semanas | Fila, e gente que mora longe fica de fora | Marta |
| Tela confusa | Não | Cinco pessoas da fila testam | Pode gerar pedido novo | Igor |
| Pedidos toda semana | Sim | Entra um, sai um | Zuleica pode tirar o que o público queria | Zuleica |

A última linha surpreende. O remédio do escopo tem um efeito no produto, e quem escolhe o que sai é quem mais pede. Por isso a troca precisa de alguém que fale pelo público na mesma conversa.

::: experimento Meça para onde foram os seus atrasos
Pegue as cinco últimas entregas da sua equipe. Para cada uma, anote quatro números: semanas de teste previstas, semanas de teste feitas, itens que saíram do escopo e defeitos relatados no primeiro mês. Faça duas somas. Quantas semanas de atraso viraram **data nova**, e quantas viraram **teste a menos**? Cinco entregas não provam nada. Elas costumam mostrar, porém, qual válvula a equipe abre sem perceber.
:::

# linhas
## O primeiro risco tem duas idades
"Vender a mesma cadeira duas vezes" pode ser duas coisas. Pode ser um defeito que a equipe **já conhece** e não consertou. Ou um que ninguém viu e que talvez exista. Os dois continuam de pé na entrega limpa, e o tratamento é diferente.

O conhecido pede uma **decisão**: consertar, abrir assim ou não abrir. O desconhecido pede uma **busca**: que teste o acharia? Uma lista de defeitos abertos fala só do primeiro. Quando a lista está curta, a equipe tende a concluir que o produto vai bem. A lista curta também aparece quando ninguém testou. Leia sempre os dois números juntos: defeitos abertos **e** horas de teste das últimas duas semanas.

## O segundo risco é do programa só enquanto a outra equipe entrega o que prometeu
O atraso do pagamento some na entrega limpa. Só que a mesma equipe de pagamento carrega um segundo risco: entregar no dia um serviço que cobra errado. Esse não some.

A frase "a equipe de pagamento" esconde os dois. É o caso mais comum de risco com um lado em cada resposta, e a regra é a da primeira passada: escreva dois. Um molde ajuda:

- **Lado da entrega:** "[quem] pode chegar depois de [data]; então [o que não acontece]".
- **Lado do produto:** "mesmo na data, [o que] pode [falhar de que modo]; então [quem] sofre [o quê]".

Preenchido: "a equipe de pagamento pode chegar depois de 3 de maio; então a venda on-line não abre". E "mesmo na data, o pagamento pode ser confirmado sem reservar a cadeira; então duas pessoas chegam ao mesmo lugar". A primeira frase vai para Marta. A segunda, para Igor. A forma completa da frase de risco, com causa, evento e consequência, é assunto de [aula:risco].

## O terceiro risco só pode ser visto por quem está fora da sala
A tela confusa é um risco do produto que nenhum teste interno acha. O sistema faz exatamente o que o texto pedia. O texto é que estava errado sobre as pessoas.

Barki, Rivard e Talbot dão a pista do remédio: entre os projetos arriscados que terminaram com boa qualidade, a marca era a participação de quem usa [@barki2001]. Mostrar para cinco pessoas na fila tem o tamanho certo para o festival. A pergunta para o seu caso é outra: **quem, fora desta sala, seria a primeira pessoa a notar?** Convide essa pessoa antes, e não depois.

## O quarto risco parece de quantidade e é de direito
Sete pedidos entraram e nenhum saiu. A tentação é medir o tamanho deles. O que falta é outra coisa: **ninguém tinha o direito de dizer qual sai**. Zuleica pedia, Marta anotava, e a soma não era de ninguém.

Escopo que cresce tem a sua própria aula em [aula:naoescopo], inclusive com a conta do prazo. Para a fronteira desta aula, uma observação resolve. Um pedido aceito sem troca é pago por alguém. Se a data está fixa e a equipe é a mesma, só restam duas moedas: outro item do escopo ou o teste. Quando ninguém escolhe, a moeda é o teste, porque ele está no fim.

## O contrato escolhe qual dos dois riscos aparece
Entre a dependência e o pedido novo há um documento que quase nunca chega à reunião de sexta. Se o contrato da equipe de pagamento fixa preço, data e escopo, sobra uma coisa que ela pode variar: **o que ninguém mede no dia da entrega**. O risco do programa parece resolvido no papel e volta como defeito.

Se o contrato paga por hora, acontece o contrário. O fornecedor não tem por que cortar o teste, e a data deixa de ser problema dele. Nenhum dos dois formatos elimina risco. Cada um decide de que lado ele fica. A escolha entre eles, com a teoria, está em [aula:orcaproduto].

O artigo 140 da lei de licitações sugere um remédio que serve aos dois casos: separar "chegou" de "foi aceito", com pessoas e provas diferentes [@lei14133]. Para a festa funcionar, o segundo ato precisa de tempo no calendário. Um aceite marcado para a véspera da abertura não pode recusar nada.

## Por que a separação fecha a conta
A quinta linha é a pergunta. Vale escrevê-la com símbolos uma vez, para ver o que ela garante e o que não garante.

Seja $D$ igual a 1 quando a entrega atrasa e 0 quando não. Seja $X_d$ o estado do produto no mundo em que $D$ vale $d$, com o teste previsto. $L(d, x)$ é a perda. Hoje a perda esperada é $R = \mathbb{E}[L(D, X_D)]$.

::: teorema Duas partes, sem sobra
Defina $R_{\text{prod}} = \mathbb{E}[L(0, X_0)]$ e $R_{\text{prog}} = R - R_{\text{prod}}$. Então as partes somam $R$. E, se $L(1, x) \ge L(0, x)$ para todo $x$ e o atraso não altera o produto ($X_1 = X_0$), então $R_{\text{prog}} \ge 0$.
:::

::: demonstracao
A soma vale pela definição. Para o sinal, chame de $X$ o estado comum. Quando $D = 0$, a perda é $L(0, X)$. Quando $D = 1$, é $L(1, X) \ge L(0, X)$. Em todos os casos, $L(D, X) \ge L(0, X)$. Tomando a média, $R \ge R_{\text{prod}}$.
:::

A condição $X_1 = X_0$ merece atenção, porque pode falhar. Se o atraso der **mais** tempo de teste, o produto melhora com ele, e o risco do programa pode ficar negativo: atrasar faria bem. A conta não quebrou. Ela está dizendo que a data era cedo demais.

::: teorema O atalho
Seja $X_c$ o estado do produto quando se cumpre a data cortando trabalho. O atalho melhora o total se, e só se, $\mathbb{E}[L(0, X_c)] - \mathbb{E}[L(0, X_0)] < R_{\text{prog}}$.
:::

::: demonstracao
Com o atalho, a perda esperada é $\mathbb{E}[L(0, X_c)]$. Ele melhora o total quando esse valor é menor que $R = R_{\text{prod}} + R_{\text{prog}}$. Subtraia $R_{\text{prod}} = \mathbb{E}[L(0, X_0)]$ dos dois lados.
:::

Em português: **o corte vale a pena quando o risco de produto que ele cria é menor que o risco de programa que ele remove**. No festival, $135 - 30 = 105$, contra 48. Não vale. O painel de prazo mostra só o 48.

## De onde sai a melhor data
::: demonstracao Ponto de menor custo
Junte os termos: $c(t) = c_1 a + (c_2 - c_1)\, a e^{-bt} + c_3 t$. A derivada é $c'(t) = -(c_2 - c_1)\, a b e^{-bt} + c_3$. Ela é zero quando $e^{-bt} = \dfrac{c_3}{ab(c_2 - c_1)}$, o que dá o $t^{*}$ da parte anterior. A segunda derivada, $(c_2 - c_1)\, a b^2 e^{-bt}$, é positiva porque $c_2 > c_1$. Logo o ponto é um mínimo, e é único. Se $ab(c_2 - c_1) \le c_3$, a derivada já é positiva em qualquer $t > 0$, e o melhor é não testar mais.
:::

A condição do ponto ótimo tem uma leitura que dispensa a fórmula. $ab e^{-bt}$ é o número de falhas achadas por semana naquele momento. Multiplicado por $c_2 - c_1$, é quanto se economiza por semana de teste. **Pare de testar quando a economia da próxima semana ficar menor que o custo dela.** Para usar isso na segunda-feira, anote quantas falhas sérias o teste achou em cada uma das últimas três semanas. Se foram 9, 8 e 9, ainda há muito por achar. Se foram 9, 4 e 1, a pergunta da data ficou honesta.

A frase vale com teste de verdade. Se a equipe parou de testar porque está apagando incêndio, a contagem também cai, e a leitura é a oposta.

## Por que a variação do atraso piora o produto
::: teorema O teste espremido
Seja $r(s)$ o número esperado de falhas que escapam com $s$ semanas de teste, com $r$ convexa e decrescente. Se o teste que sobra é uma variável $S$ com média $m$, então $\mathbb{E}[r(S)] \ge r(m)$.
:::

::: demonstracao
Uma função convexa fica acima de qualquer reta que a toque. Tome a reta que toca $r$ em $m$: $r(s) \ge r(m) + k(s - m)$, para algum $k$. Troque $s$ por $S$ e tome a média. O termo $k(\mathbb{E}[S] - m)$ é zero. Sobra $\mathbb{E}[r(S)] \ge r(m)$. É a desigualdade de Jensen.
:::

$r(s) = a e^{-bs}$ é convexa e decrescente, e o programa da parte anterior mostra a distância: 25 contra 22. A consequência para quem conduz é direta. **Reduzir a variação do atraso melhora o produto mesmo sem reduzir o atraso médio.** Tirar uma dependência incerta protege a qualidade, e quase nunca é defendida com esse argumento.

## O projeto cancelado esconde o defeito que teria
Queremos saber que risco é maior na nossa organização, e olhamos o passado. De 100 projetos fictícios, 30 foram cancelados e 70 entregues. Dos 70, 14 deram problema ao público. A conclusão pronta é: "o risco do produto é de 14 em 70, ou 20%".

Ninguém sabe que defeitos os 30 cancelados teriam. A medicina conhece esse nó como **riscos concorrentes**. Quem morre de uma causa não pode mais morrer da outra. Anastasios Tsiatis provou em 1975 que os dados observados não bastam para achar a chance de cada causa sozinha. É preciso supor algo que não dá para verificar diretamente, a independência entre elas. Ele dá um exemplo em que a suposição leva a um resultado sem semelhança com a realidade [@tsiatis1975].

O que dá para dizer sem supor nada é uma faixa. Se nenhum cancelado teria defeito, o risco do produto seria de $14/100 = 14\%$. Se todos teriam, de $44/100 = 44\%$. A verdade está entre as duas, e os 20% são um chute com cara de medida. O empréstimo da ideia para projetos é desta aula.

O efeito prático: **uma organização que cancela muito parece ter produtos bons**. Os piores nunca chegaram ao público. Antes de comparar duas áreas pelo número de defeitos, pergunte quantos projetos cada uma encerrou, e em que ponto. Encerrar cedo pode ser virtude, e é assunto de [aula:matar].

## A folha que faltava: quem pode adiar, e com que sinal
As partes anteriores levam a um documento de uma página. Ele é escrito **antes**, quando ninguém está cansado nem com vergonha. O exemplo é do festival.

| Campo | Preenchido |
|---|---|
| Data e motivo | 3 de maio. Está nos cartazes. Depois de 20 de maio, o sistema não serve para esta edição |
| Entrega limpa | Venda on-line, escolha de setor, pagamento. Duas semanas de ensaio com o sistema inteiro |
| Sinal 1 | O sistema inteiro ficou de pé, sem mudança, por cinco dias seguidos até 26 de abril |
| Sinal 2 | 500 compras ao mesmo tempo, sem cadeira repetida |
| Sinal 3 | Três pessoas da bilheteria resolveram uma falha sem ajuda da equipe |
| Se um sinal falhar | Abre no balcão em 3 de maio. On-line entra quando os três passarem |
| Quem decide | Zuleica, até 27 de abril ao meio-dia, com Marta e Igor na sala |
| Quem pode pedir o adiamento | Qualquer pessoa da equipe, por escrito, sem precisar propor solução |

Três escolhas dessa folha têm motivo. Os sinais falam do **produto**, embora a decisão seja sobre a data. A saída tem um **meio-termo** pronto, para que "adiar" não seja a única alternativa a "abrir". E a última linha dá a alguém sem cargo o direito de levantar a mão. O caso a seguir mostra o que acontece quando as três faltam. Condições de parada em geral, e a tentação de dispensá-las, estão em [aula:marcos].

# quebre
## Três equipes com o mesmo fornecedor não são três moedas
O relatório da primeira passada multiplicou 0,8 três vezes e chegou a 51%. A conta supõe atrasos independentes. O que acontece quando eles têm uma causa comum?

Imagine que as três equipes usam o mesmo serviço de nuvem. Com 10% de chance ele falha, e todas atrasam. Nos outros 90%, cada uma cumpre com chance de 88,9%, sem ligação entre elas. Cada equipe continua com $0{,}9 \times 0{,}889 = 80\%$. O relatório não muda uma vírgula. A chance de as três cumprirem sobe para $0{,}9 \times 0{,}889^3 \approx 63\%$.

Boa notícia? Olhe a outra ponta. A chance de **as três atrasarem juntas** era de $0{,}2^3 = 0{,}8\%$. Agora é de cerca de 10%. Se o plano B do pagamento é "a portaria cobra em dinheiro", ele supõe que a portaria esteja pronta. Com causa comum, o plano B cai junto com o plano A.

::: teorema O que se sabe sem supor nada
Se três equipes cumprem o prazo com chance de 80% cada, a chance de as três cumprirem está entre 40% e 80%.
:::

::: demonstracao
As três juntas não podem ser mais prováveis que uma delas: no máximo 80%. A chance de ao menos uma falhar é no máximo a soma das falhas: $0{,}2 \times 3 = 60\%$. Sobram ao menos 40%.
:::

Uma faixa de 40% a 80% parece inútil. Ela avisa que o 51% veio de uma suposição, e não das equipes. A pergunta que estreita a faixa é: **o que faria as três atrasarem na mesma semana?** Um risco assim pertence ao programa e a nenhum dos projetos. Se cada equipe tiver a própria folha, ele não estará em folha nenhuma.

## Hong Kong, 1998: tudo chegou na data, e a data chegou cedo demais
Em 6 de julho de 1998, Hong Kong trocou de aeroporto em uma noite. O novo, em Chek Lap Kok, abriu na segunda-feira marcada seis meses antes. Pela pergunta do prazo, foi um sucesso.

Às primeiras horas, os painéis mostravam voos errados ou incompletos. Passageiros não sabiam o portão, equipes não sabiam onde o avião ia parar, e o pátio lotou por volta do meio-dia. Um terço dos telefones públicos funcionava [@hk1999, p. A-B]. No terminal de cargas, um sistema automático travou, e pilhas de mercadoria ficaram do lado de fora. O painel de voos se recuperou em cerca de uma semana. A carga levou seis [@hk1999, p. C].

O governo encomendou uma investigação a uma comissão, que entregou o relatório em janeiro de 1999. O Legislativo fez a sua. A renda perdida com a carga foi estimada primeiro em 4,63 bilhões de dólares de Hong Kong. Meses depois, a estimativa caiu para 2,90 bilhões, ou 0,22% do produto interno, porque a carga se recuperou mais depressa do que se previa [@hklegco1999, p. 177]. A segunda conta é a que vale citar.

### A decisão sobre a data foi boa
Aqui o caso surpreende. A autoridade do aeroporto queria abrir em abril. O comitê de governo recusou e escolheu julho, para esperar o trem que ligaria o aeroporto à cidade. De quebra, daria dois meses de folga às obras. A comissão considerou a escolha correta e sábia e não achou motivo político [@hk1999, p. III, 116].

Então o problema não foi "a política impôs a data". Foi o que aconteceu com a folga.

### O ensaio encolheu sem que ninguém o cortasse
No plano, haveria três meses de ensaio com o sistema pronto. Em abril de 1997, a área que ia operar o aeroporto protestou por escrito contra a redução para dois meses. Em setembro, ela e o escritório que acompanhava as obras concordaram com um mínimo de seis semanas. Quem dirigia as obras descreveu os três meses como algo que evaporou ao longo do ano [@hk1999, p. 340]. No fim, uma peça central do sistema só ficou usável nos últimos três ou quatro dias [@hk1999, p. 339].

```svg alt="Quatro barras cada vez menores com o tempo limpo de ensaio: 3 meses no plano, 2 meses em abril de 1997, 6 semanas em setembro de 1997, 3 a 4 dias em julho de 1998" legenda="Cada barra é o tempo de ensaio com o sistema pronto, como aparece no relatório da comissão. As três primeiras são planos e pedidos. A última é quando uma peça central ficou usável."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="14" y="34" font-size="15" fill="#e6edf3" text-anchor="start">plano</text><rect x="14" y="42" width="234" height="22" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="258" y="59" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3 meses</text><text x="14" y="92" font-size="15" fill="#e6edf3" text-anchor="start">abril de 1997</text><rect x="14" y="100" width="156.6" height="22" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="180.6" y="117" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2 meses</text><text x="14" y="150" font-size="15" fill="#e6edf3" text-anchor="start">setembro de 1997</text><rect x="14" y="158" width="108" height="22" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="132" y="175" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">6 semanas</text><text x="14" y="208" font-size="15" fill="#e6edf3" text-anchor="start">julho de 1998</text><rect x="14" y="216" width="9.9" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="33.9" y="233" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3 a 4 dias</text><text x="200" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">a data de abertura ficou no lugar</text></svg>
```

A causa mais antiga estava no começo. Os requisitos de quem ia operar foram levantados tarde, o texto do contrato era ambíguo, e o sistema de voos teve de ser escrito do zero. Isso custou 14 meses [@hk1999, p. 338, 340]. O atraso da primeira fase foi pago pela última. É o cano que Kuutila descreve, com nomes e datas.

O teste de carga também saiu, no último momento. A comissão ouviu que faltou tempo e que a prioridade era deixar o sistema estável. Os especialistas dela disseram que o teste provavelmente mostraria a lentidão que atrapalhou a abertura. Mas a comissão foi honesta sobre o limite: não é certo que um teste feito às pressas em um sistema cheio de defeitos teria salvado o dia [@hk1999, p. 325].

### Todos sabiam um pedaço, e ninguém pediu para adiar
Este é o achado que mais serve a outras organizações. A comissão concluiu que um adiamento de cerca de dois meses teria evitado o caos. E que **ninguém o propôs** [@hk1999, p. XI]. As pessoas trabalhavam com dedicação na direção de uma data.

Havia sinais. O sistema de voos caiu no primeiro ensaio geral, em 18 de janeiro [@hk1999, p. 321]. O segundo ensaio também foi ruim. O escritório de acompanhamento tinha avisado que sobrepor obra e preparação daquele jeito talvez não tivesse precedente entre grandes aeroportos [@hk1999, p. 82].

Por que o silêncio? O relatório permite três respostas, e elas não se excluem.

- **Excesso de confiança.** É a resposta da comissão. A operadora da carga, por exemplo, prometeu 75% da capacidade, mais do que o pedido, e parecia orgulhosa do sistema que tinha criado [@hk1999, p. 115-116].
- **A palavra.** Nas discussões de 1997, a chefe do comitê escreveu que a data, uma vez escolhida, seria "irreversível". Ela explicou depois que queria empenho, e que adiaria com motivo forte. Deu exemplos: um tufão a caminho, a torre de controle em chamas [@hk1999, p. 114-115]. Outra testemunha citou a falta da licença do aeródromo. Leia a lista de novo. Nenhum exemplo é "o sistema falhou no ensaio". A observação é da aula. As pessoas aprendem o que conta como motivo pelos exemplos que ouvem.
- **O contrato.** A operadora da carga tinha contrato para terminar em 18 de agosto, e não em 6 de julho [@hk1999, p. 406]. Ela alegou que a data foi decidida sem consultá-la. A comissão respondeu que, depois de escolhida a data, ela mesma passou a prometer que estaria pronta.

Existia plano de reserva para os painéis: um segundo sistema de voos, ensaiado com sucesso em 30 de junho, segundo a autoridade do aeroporto [@hk1999, p. 104]. A comissão notou o que faltava. Ninguém tinha pensado na situação inteira: se o sistema principal caísse e as equipes passassem ao reserva e aos quadros brancos, os rádios e telefones dariam conta de espalhar a informação? [@hk1999, p. 75] Não deram. Um plano B por componente não é um plano B para a abertura.

Existia também uma saída pelo meio. A operadora tinha sugerido, em 1995, manter parte da carga no aeroporto antigo por um tempo. O governo respondeu que consideraria o pedido com boa vontade. Ele não voltou à mesa [@hk1999, p. 115]. A saída estava ali, sem dono.

::: limite O que o caso não prova
A comissão julgou depois do desastre, com tempo e poder de convocar testemunhas. Quem viveu os meses anteriores tinha sinais misturados, e um aeroporto sempre abre com algum defeito. "Dois meses resolveriam" é estimativa de especialistas, e não experimento. Um terceiro ponto a favor da cautela: adiar também custaria caro, a companhias, lojas e contratos. Não achamos no relatório uma conta que compare os dois custos.
:::

## Copa de 2014: a data ficou, e metade da lista saiu
O Brasil oferece o caso oposto, em que a válvula aberta foi o **escopo**. A Copa tinha dia para começar. Nem o jogo nem o avião da seleção esperariam por um corredor de ônibus.

O instrumento de controle se chamava Matriz de Responsabilidades: uma lista pública de obras, com valores e responsáveis. O Tribunal de Contas da União determinou que ela existisse, por causa das dificuldades dos Jogos Pan-Americanos do Rio. A primeira versão tinha 94 projetos e somava 23,8 bilhões de reais [@tcu2014, p. 109].

Em junho de 2014, com a Copa já em andamento, o Tribunal julgou o balanço, feito com dados do começo do ano. Aproximadamente metade dos projetos de mobilidade urbana das primeiras versões tinha sido **excluída da lista**, porque os governos tinham certeza de que não ficariam prontos. Foram para outro programa federal. Entre eles, trens leves em Brasília e em Salvador e oito projetos em Porto Alegre [@tcu2014, p. 33, 71].

```svg alt="Quarenta e nove quadradinhos: 35 cheios ficaram na lista da Copa e 14 tracejados foram para outro programa" legenda="Cada quadrado é uma obra de mobilidade, na contagem de 49 do Tribunal. Sair da lista tirou o risco da Copa. A necessidade de quem mora na cidade continuou do mesmo tamanho."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="110" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">lista da Copa</text><text x="312" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">outro programa</text><rect x="24" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="262" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="117" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="117" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><path d="M206 100L242.0 100.0" stroke="#facc15" stroke-width="2.5"/><path d="M250 100L239.0 106.0L239.0 94.0z" fill="#facc15"/><text x="110" y="192" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">35 ficaram</text><text x="312" y="162" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">14 saíram</text><text x="110" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">têm data de jogo</text><text x="312" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">sem a data</text><rect x="14" y="236" width="372" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">quem mora na cidade contava</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">com as 49</text></svg>
```

O mesmo documento traz outra contagem: de 49 obras de mobilidade, 14 saíram e 35 ficaram [@tcu2014, p. 74]. São 29%, e não metade. As duas frases podem conviver se "primeiras versões" se refere a uma lista mais antiga e maior. O texto não explica. Registre a divergência ao citar, como fazemos aqui.

Do ponto de vista do programa "Copa", excluir foi uma decisão sensata. O risco sumiu, porque a obra deixou de ser condição para abrir. É a escolha que o festival fez na primeira passada. A pergunta que falta é **para quem o risco sumiu**.

O turista chegou ao estádio de outro modo. A moradora de Porto Alegre, que usaria o corredor de ônibus durante trinta anos, continuou sem ele. Para ela, a obra perdeu a data, a vitrine e o fiscal. O Tribunal tratava os investimentos em mobilidade e aeroportos como legado importante para o país [@tcu2014, p. 71]. **Tirar um item do escopo move o risco do programa para fora do programa.** Ele não some do mundo. Escreva, ao lado de cada item cortado, quem contava com ele e quando essa pessoa vai saber.

O voto que acompanha o balanço contém ainda um aviso que parece escrito para o festival. Obra concluída na véspera carrega outros riscos: defeitos de montagem, retrabalho e **falta de tempo para treinar quem vai operar** [@tcu2014, p. 113]. Hong Kong, dezesseis anos antes, com outras palavras.

## TSB, 2018: a data anunciada nove dias depois de admitir que o plano não servia
Vinte anos depois, um banco repetiu a sequência com outra tecnologia. A migração do britânico TSB já apareceu em [aula:tradeoff], pelo lado das opções, e em [aula:bancocanais], pelo lado do atendimento. Aqui interessa só o caminho do atraso. Quem conta é o regulador, em um documento que justifica uma multa e que o banco aceitou em acordo.

O plano-mestre de março de 2016 já nasceu com meses de atraso e previa migrar até o fim de 2017. Uma apresentação interna dizia com franqueza que ele tinha sido montado **da direita para a esquerda**: da data final para trás [@fcatsb2022, p. 4, 24]. Montar assim não é errado. É o jeito de descobrir o que a data exigiria. O erro é parar aí. O caminho contrário, somar o trabalho da esquerda para a direita, diz se a data é possível.

Em 20 de setembro de 2017, o banco admitiu que precisava replanejar. **Nove dias depois**, antes de terminar o novo plano, anunciou ao público que migraria no primeiro trimestre de 2018. O novo plano também atrasou depressa. A data foi cumprida com três moedas: funções adiadas para depois da migração, contornos manuais e teste [@fcatsb2022, p. 4]. Os tipos de teste, desenhados para rodar em sequência, passaram a rodar juntos ou mudaram de alcance. O último terminou na véspera da decisão de migrar.

O regulador registra um detalhe que vale por um curso. No fim de fevereiro, alguém reduziu um teste importante fora do fórum que deveria decidir. O risco considerado foi o de o teste atrapalhar serviços já no ar. O risco de **não testar** não foi identificado nem relatado [@fcatsb2022, p. 5]. É a coluna que faltava na folha: "que risco do outro lado esta ação aumenta?".

| | Hong Kong, 1998 | Copa, 2014 | TSB, 2018 |
|---|---|---|---|
| A data | Bem escolhida, com folga | Fixa, de fora | Anunciada antes do plano |
| O que cedeu | O ensaio e o treinamento | O escopo | O teste e parte do escopo |
| Quem pagou | Passageiros e exportadores | Moradores das cidades | Clientes do banco |
| O que faltou | Alguém propor o adiamento | Avisar quem perdeu a obra | Contar o risco de não testar |

A tabela é leitura da aula. Os três casos foram escolhidos por estarem bem documentados, e documentos assim só existem quando algo dá errado. Datas cumpridas sem estrago não geram inquérito. Um projeto que cumpriu a data e foi bem está em [aula:atraso].

## Um banco brasileiro: o registro quase só fala da entrega
O que as equipes escrevem quando alguém pede que registrem riscos? Marco Terlizzi estudou um grande banco privado brasileiro, que chamou de Banco Alfa. Leu um a um os 1.540 riscos registrados e os classificou pela taxonomia do Software Engineering Institute [@terlizzi2014, p. 201].

| Grupo | Riscos | Parte |
|---|---|---|
| O que se constrói (requisito, desenho, código, integração) | 568 | 36,9% |
| Como se constrói (processo, método, gestão, cultura) | 699 | 45,4% |
| O que limita de fora (recursos, contrato, interfaces) | 273 | 17,7% |

As somas por grupo são nossas. Dentro do primeiro grupo, 361 riscos falam de requisito. Código e teste unitário somam **5**. Terlizzi observa que as equipes demonstraram pouca preocupação com essa parte [@terlizzi2014, p. 202].

O próprio autor lê o número como sinal de que a equipe conhecia bem o ambiente técnico [@terlizzi2014, p. 231]. É uma leitura possível, e a contagem não a prova. Cinco em 1.540 também pode querer dizer que defeito de código tem outra lista, a de defeitos, e que ninguém o chama de risco. Ou que quem preenche o registro não programa. Em qualquer das leituras, quem olhasse só o registro veria um banco sem risco de código. E o registro cobria pouco: 328 dos 5.036 projetos ativos, 6,5%, tinham algum risco anotado na ferramenta oficial [@terlizzi2014, p. 179-180]. O resto podia estar em planilhas. O que faz um registro viver ou morrer é assunto de [aula:registrorisco].

## "A gente lança e conserta depois" tem um preço que alguém paga
A internet mudou a conta da data. Consertar mil cópias de um programa custa quase o mesmo que consertar uma. Ashish Arora, Jonathan Caulkins e Rahul Telang modelaram isso. Como o conserto é um custo fixo, uma empresa com mercado grande tem incentivo para lançar mais cedo, com mais defeitos, e corrigir depois. O resultado menos esperado do modelo: comparado ao que seria melhor para a sociedade, o monopolista lança **tarde demais**, e com defeitos de menos [@arora2003, p. 5].

É um argumento sério a favor de abrir cedo, e muita gente o usa sem conhecer as premissas. Os autores as declaram: quem compra conhece a qualidade e a capacidade de conserto, e a empresa cumpre a promessa de consertar [@arora2003, p. 5]. No festival, quem comprou a cadeira repetida não sabia. Em um hospital, o defeito acontece uma vez só para cada pessoa.

Antes de usar a frase, passe por três perguntas. **O conserto alcança quem já foi atingido?** Uma tela feia, sim. Uma viagem perdida, não. **Quem usa sabia que era a primeira versão?** **Existe equipe reservada para o conserto, com nome e semanas marcadas?** Se a equipe já está prometida ao projeto seguinte, o "depois" não existe.

## Quando separar os dois riscos faz mal
A separação é uma ferramenta de conversa e vira muro com rapidez.

**"Isso é risco de produto, fale com o Igor."** A pessoa que conduz a entrega sabe que o teste encolheu. Se a folha diz que defeito é com o outro lado, ela não fala. Em Hong Kong, a comissão apontou falta de coordenação entre a área das obras e a área que operaria o aeroporto como causa importante dos atrasos do sistema [@hk1999, p. VIII]. As duas tinham razão, cada uma no seu pedaço.

**Duas listas, dois comitês.** O risco que nasce em um lado e aparece no outro não entra em nenhuma. O remédio é barato: uma folha só, com a coluna "que risco do outro lado isto aumenta?".

**Classificar em vez de tratar.** Se a discussão sobre a caixa certa passa de dois minutos, escreva nas duas e siga. A classificação existe para escolher o remédio.

**O programa cujo produto é descobrir.** Em pesquisa, no começo de um negócio ou em um protótipo, ninguém sabe o que seria a entrega limpa. A pergunta fica sem chão. Nesses casos, trabalhe com hipóteses e com o preço de cada teste, como em [aula:opcoes].

## Quem perde quando a data manda
Três grupos pagam pela data sem estar na reunião. **Quem testa e quem opera** recebe o trabalho no fim, com menos tempo, e responde pelo que deu errado. **Quem usa** encontra o defeito no lugar do teste. E **quem avisou** pode sair como pessimista se der certo e como cúmplice se der errado, já que a ata diz que "todos concordaram".

Rodrigo de Almeida, da Universidade Federal da Paraíba, com Christoph Treude e Uirá Kulesza, perguntou a 71 profissionais experientes, 59% deles no Brasil, como o negócio contribui para a dívida técnica. Prazo apertado foi a causa de gestão mais citada, e 30% o descreveram como **consequência** de outros problemas: pressão de mercado, promessas feitas sem consultar quem constrói, desconhecimento do esforço [@almeida2021, p. 2]. É opinião de quem está na ponta técnica, em amostra que os autores não generalizam. Ela muda a conversa de sexta. Quando alguém disser "o prazo é o risco", pergunte **quem escolheu o prazo, com que informação, e quem poderia mudá-lo**.

# agora
## Exercícios, da pergunta à demonstração
::: exercicio 1. Some ou continua?
Uma cooperativa vai lançar um aplicativo de entregas. Classifique cada risco pela pergunta da folha e reescreva os que forem dois: (a) a loja de aplicativos demorar a aprovar; (b) o endereço de áreas rurais não ser encontrado; (c) o mapa contratado; (d) as entregadoras acharem que a divisão das corridas é injusta; (e) a única pessoa que conhece o mapa sair de férias.
:::

::: solucao
(a) **Programa**: na entrega limpa, a aprovação chegou. (b) **Produto**: o aplicativo sai no dia e a casa continua fora do mapa. (c) Não é um risco, é um assunto. Viram dois: "o contrato do mapa pode atrasar" e "o mapa pode errar em estrada de terra". (d) **Produto**, e do andar do propósito: tudo funciona como pedido, e o pedido estava errado sobre o que é justo. Quem trata é a cooperativa em assembleia, e não quem programa.

(e) Parece programa, porque a ausência atrasa. Tem um segundo lado: depois da entrega, ninguém saberá consertar o mapa. São dois riscos. A concentração de conhecimento tem aula própria, [aula:pessoachave].
:::

::: exercicio 2. O preço de um corte
Atrasar custa 200 mil e tem 30% de chance. Um defeito grave custa 900 mil e tem 5% de chance com o teste previsto. Cortar o teste garante a data e leva o defeito a 14%. Calcule as duas partes do risco, decida e ache o limite.
:::

::: solucao
Hoje: $0{,}3 \times 200 + 0{,}05 \times 900 = 60 + 45 = 105$ mil. Risco do produto: 45. Do programa: 60. Com o corte: $0{,}14 \times 900 = 126$ mil. Pior que 105, então não corte.

O limite é $105 / 900 \approx 11{,}7\%$. A decisão depende de um número que ninguém mediu, os 14%. Se a equipe disser "entre 8% e 20%", a resposta honesta é que não se sabe. A próxima ação é estreitar essa faixa, por exemplo com um dia de teste no trecho mais arriscado. Anote também o que a conta não tem: quem sofre o defeito não é quem ganha com a data.
:::

::: exercicio 3. A contagem de falhas
Nas últimas quatro semanas de teste, a equipe A achou 12, 7, 4 e 2 falhas sérias. A equipe B achou 5, 5, 6 e 5. As horas de teste foram iguais e constantes. As duas têm 20 falhas abertas. Quem está mais perto de abrir? Que informação faria você mudar de ideia?
:::

::: solucao
A, pela tendência. Cada semana acha pouco mais da metade da anterior, e a economia da próxima semana é pequena. Em B, a taxa não cai: não há sinal de que o estoque esteja acabando. O número de falhas abertas, igual nas duas, não ajuda.

Mudariam a resposta: descobrir que A testou sempre as mesmas telas; que as duas últimas semanas de A foram só repetição; ou que as falhas de B são todas de um módulo que pode ficar fora da abertura.
:::

::: exercicio 4. O atraso que faz bem
Atrasar custa 40 mil e tem 50% de chance. Se o prazo for cumprido, o defeito, que custa 400 mil, aparece com 20% de chance. Se atrasar, o teste ganha tempo e a chance cai para 5%. Calcule o risco do programa e interprete o sinal.
:::

::: solucao
$R = 0{,}5 \times 40 + (0{,}5 \times 0{,}20 + 0{,}5 \times 0{,}05) \times 400 = 20 + 50 = 70$ mil. O risco do produto é $0{,}20 \times 400 = 80$ mil. O do programa é $70 - 80 = -10$ mil.

O sinal negativo diz que, em média, atrasar ajuda. A data foi marcada cedo demais para o preço do defeito. A conversa certa não é "como evitar o atraso", e sim "por que não escolhemos a data de depois?". Adiar de propósito custaria 40 e deixaria $0{,}05 \times 400 = 20$: total de 60, melhor que 70 e que 80.
:::

::: exercicio 5. Duas áreas e os cancelados
A área Norte começou 50 projetos, cancelou 5 e teve 9 entregas com defeito grave. A área Sul começou 50, cancelou 25 e teve 3. A diretoria quer premiar a Sul. Calcule a taxa entre os entregues, a faixa sem suposição e diga o que se pode concluir.
:::

::: solucao
Entre os entregues: Norte, $9/45 = 20\%$; Sul, $3/25 = 12\%$. Sem supor nada sobre os cancelados: Norte fica entre $9/50 = 18\%$ e $14/50 = 28\%$; Sul, entre $3/50 = 6\%$ e $28/50 = 56\%$.

As faixas se cruzam. Não dá para dizer quem faz produtos melhores. A Sul pode ter um bom filtro ou pode desistir demais. O dado que decide é o motivo dos 25 cancelamentos, e em que mês cada um aconteceu. Premiar a taxa de 12% ensinaria as duas áreas a cancelar o que está com problema na véspera da entrega.
:::

::: exercicio 6. Até onde a data pode ser antecipada
Use o modelo do texto: 60 falhas, taxa 0,25 por semana, 1 mil para consertar antes, 6 mil depois e 15 mil por semana de teste. Atrasar além da data do cartaz custa 20 mil de uma vez. (a) Mostre que, antes do ponto ótimo $t^{*}$, a perda por abrir cedo diminui quando a data se aproxima dele. (b) Ache a data de cartaz mais cedo que ainda vale cumprir.
:::

::: solucao
(a) A perda é $c(T) - c(t^{*})$. Para $T < t^{*}$, a derivada $c'(T)$ é negativa, porque $c'$ é crescente e vale zero em $t^{*}$. Logo $c(T)$ cai quando $T$ sobe até $t^{*}$, e a perda também.

(b) Cumprir a data vale quando $c(T) - c(t^{*}) \le 20$. Com $t^{*} = 6{,}44$ e $c(t^{*}) = 216{,}6$, testando valores: em $T = 4$ a perda é 13,8; em $T = 3$, é 30,1. A igualdade acontece perto de $T = 3{,}6$ semanas. Uma data de cartaz antes disso deve ser quebrada; depois disso, cumprida com as falhas que houver.

O número depende de $c_2$. Com 20 mil por falha solta, já na semana 4 a perda seria de 243 mil. **Quem não sabe o preço da falha não tem como defender a data nem o adiamento.**
:::

::: exercicio 7. Reescreva os exemplos
Uma diretora diz à equipe: "a data é firme, mas claro que adiamos se houver motivo forte, por exemplo, se o prédio pegar fogo". Explique o efeito provável da frase e escreva uma melhor.
:::

::: solucao
O exemplo ensina o tamanho do motivo aceito. Quem vê o sistema cair no ensaio compara com um incêndio e se cala. O caso do aeroporto traz exemplos do mesmo tipo.

Uma versão melhor: "A data é firme. Adiamos se o sistema inteiro cair no ensaio de 26 de abril, se a bilheteria não conseguir resolver uma falha sozinha ou se houver algo desse tamanho. Quem perceber me escreve no mesmo dia, mesmo sem solução. Se ninguém escrever, vou perguntar a cada um." A última frase importa: ela transforma o silêncio em algo que alguém confere.
:::

## Uma mensagem que pede uma decisão sobre a data
Copie, troque o conteúdo e apague o que não couber. O exemplo é do festival.

- **Assunto:** Abertura de 3 de maio: decisão até 27 de abril.
- **O que peço:** escolher entre abrir on-line ou abrir no balcão e entrar on-line depois.
- **O que sei:** a venda funciona; com 500 pessoas ao mesmo tempo, 3 cadeiras saíram repetidas ontem.
- **O que não sei:** se o conserto de hoje resolve. O próximo ensaio é dia 26.
- **Se abrirmos on-line com o defeito:** cerca de 3 brigas na porta a cada 500 compras, segundo o ensaio.
- **Se abrirmos no balcão:** fila, e quem mora longe espera duas semanas.
- **O que recomendo:** decidir depois do ensaio, com a regra já escrita: zero repetidas, abre; uma ou mais, balcão.
- **Quem discorda, e por quê:** Igor prefere o balcão desde já, porque dormiria melhor.

A linha "o que não sei" costuma ser cortada em revisão. Mantenha. Ela é a diferença entre informar e tranquilizar.

## Um caso de qualificação: a inscrição do vestibular
A Universidade do Vale Claro, fictícia, trocou o sistema de inscrição do vestibular. O edital promete abrir em 1º de agosto. Hoje é 4 de julho. A reitoria pede uma recomendação de uma página. Os dados chegam de lugares diferentes.

- A coordenação do projeto informa **92% das tarefas concluídas** e "sem risco crítico".
- Dos 60 dias de teste previstos, foram feitos 22. As falhas sérias achadas nas três últimas semanas foram 6, 7 e 7.
- O ensaio de carga foi até 300 pessoas ao mesmo tempo. No ano passado, o último dia teve pico de 2.100.
- A versão para leitor de tela **saiu do escopo** em maio. A nota diz "volta em setembro". A inscrição fecha em 31 de agosto. No ano passado, 140 pessoas pediram atendimento especial.
- O pedido de isenção de taxa funciona, segundo o fornecedor. Ninguém da universidade testou. Um terço das pessoas inscritas pede isenção.
- Nenhuma das 9 pessoas do atendimento foi treinada.
- O sistema antigo funciona. Ele exige conferir cada isenção à mão, trabalho que ocupou 6 pessoas por cinco semanas.
- O setor jurídico diz que mudar a data do edital é possível, com aviso prévio, e que o calendário da correção aguenta **duas semanas**, e não mais.

**Pedido.** Separe os riscos, diga o que o "92%" informa, compare ao menos três opções, recomende uma, escreva os sinais que mudariam a recomendação e aponte quem ficaria de fora em cada opção.

::: solucao
**O que os números dizem.** Os 92% medem tarefas, e falam do programa. A taxa de falhas não cai: 6, 7, 7. Pela regra de parada, o teste está longe do fim. O ensaio cobriu um sétimo do pico. "Sem risco crítico" e "nenhuma pessoa treinada" não combinam.

**A separação.** Do programa: a data, o treinamento, os 38 dias de teste que faltam. Do produto: queda no último dia, erro na isenção, exclusão de quem usa leitor de tela. Um item merece dois registros. O corte do leitor de tela resolveu um risco do programa e criou um do produto, com a nota "volta em setembro", **depois** do fim da inscrição. Para essas pessoas, a função não atrasou. Ela deixou de existir.

**Opções defensáveis.**
1. *Abrir em 1º de agosto com o sistema novo.* Só se defende com um ensaio a 2.100 pessoas aprovado e a isenção testada até 25 de julho. Pelo ritmo atual, é improvável.
2. *Adiar duas semanas.* Dá tempo ao ensaio e ao treinamento. Consome toda a folga da correção: se falhar de novo, não há segundo adiamento.
3. *Abrir na data com o sistema antigo.* Risco conhecido, custo conhecido de 30 semanas de trabalho de pessoas, e a troca fica para o próximo ano. Preserva o edital.
4. *Dividir.* Inscrição sem isenção no novo, isenção no antigo. Parece esperto, e cria duas filas. Quem é pobre fica com o caminho mais lento. Se for escolhida, precisa de prazo igual para os dois.

**Uma recomendação possível.** A opção 3, com o sistema novo recebendo no fim de agosto uma parte pequena das inscrições como ensaio real. Outra banca pode preferir a 2, se confiar no ritmo da equipe. As duas são aceitáveis. A 1 sem condições não é.

**Critérios de correção (10 pontos).** Percebe que 92% não responde à pergunta (1). Usa a tendência 6, 7, 7 (1). Compara carga ensaiada e pico (1). Nota que "setembro" vem depois do fechamento (2). Separa risco de programa e de produto e mostra pelo menos uma transferência de um para o outro (2). Põe custo ou limite em cada opção (1). Escreve sinal com data (1). Diz quem fica de fora (1). Perde 2 pontos quem recomenda "acompanhar de perto" sem dizer o que faria mudar a decisão.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Versões lançadas por data fixa chegam com mais defeitos que versões lançadas quando ficam prontas, no mesmo projeto?

**Método.** Edbert e colegas compararam momentos dentro de projetos que já tinham calendário fixo. Procure projetos de código aberto que **mudaram** de regra: lançavam por conteúdo e passaram a lançar por data, ou o contrário. Compare defeitos relatados nos 30 dias seguintes a cada versão, antes e depois da mudança, com projetos parecidos que não mudaram.

**Dado.** Histórico público de versões e de problemas relatados. De 6 a 10 projetos bastam para um piloto, com leitura manual de 200 relatos para separar defeito de pedido.

**Ameaças.** O projeto que muda de regra costuma mudar outras coisas junto. Versões por data são menores, então compare defeitos por alteração incluída, e não por versão. Mais gente usando gera mais relatos sem que o produto piore. E um projeto que abandonou a regra nova some da amostra.

**O que responderia "não".** Taxas parecidas depois de ajustar o tamanho da versão. Seria uma boa notícia para quem tem data marcada, e uma razão para procurar a causa em outro lugar.

# lembrar
## O que está firme, o que é razoável e o que falta
**Firme.** A soma das duas partes, a condição do atalho, a data de menor custo e o efeito da variação são deduções. Valem se as premissas valerem. A lei brasileira trata atraso e defeito com regras distintas.

**Razoável.** A pressão de tempo costuma reduzir a qualidade, com exceções, em uma revisão de 102 trabalhos. O teste recebe os atrasos das fases anteriores. O melhor modo de conduzir um projeto arriscado depende do critério de sucesso.

**Fraco ou ausente.** Não encontramos nesta busca um estudo que compare equipes que separam os dois riscos com equipes que não separam. A separação se sustenta por lógica, por casos e por estudos vizinhos. Diga isso a quem a vender como prática comprovada.

## O que ainda se discute
**Separar ou integrar?** O guia de defesa separa as categorias e avisa que um risco atravessa várias. Wallace, Keil e Rai encontram uma corrente entre elas. Quem separa ganha donos claros. Quem integra enxerga a passagem de um lado ao outro. A posição desta aula: separe para **escolher o remédio** e junte para **decidir a data**.

**A data fixa ajuda ou atrapalha?** De um lado, ela obriga a escolher, corta discussão e coordena muita gente. A comissão de Hong Kong reconhece esse valor: uma data incerta também tem custo para quem depende dela. De outro, ela transforma atraso em corte silencioso. As duas coisas acontecem juntas. O que muda o resultado é existir, por escrito, uma válvula que não seja a do teste.

**Lançar cedo ou lançar pronto?** O modelo de Arora favorece o cedo quando o conserto é barato e quem compra sabe o que leva. A conta desta aula favorece o tarde quando a falha que escapa é cara. Não há resposta geral. Há um preço por falha, e quase ninguém o escreve.

## Três perguntas abertas e como investigar cada uma
**O que, dentro da equipe, impede que o prazo vire dívida?** Edbert e colegas acharam projetos com a mesma cadência e padrões opostos, e não acharam a causa [@edbert2025, p. 8-9]. *Método:* comparar em profundidade dois projetos de padrão oposto, com entrevistas e leitura das regras de entrada de código. *Dado:* público. *Ameaça:* dois casos geram hipóteses, e não provas. *Mudaria a conclusão:* descobrir que a diferença some quando se ajusta a idade do projeto.

**Como medir sucesso sem perguntar só a quem conduziu?** Fernandes aponta que as escalas ouvem quase só gestores [@fernandes2022, p. 6]. *Método:* aplicar a mesma escala a quem conduziu, a quem opera e a quem usa, na entrega e um ano depois. *Ameaça:* quem usa não conhece o que foi prometido. *Mudaria a conclusão:* alta concordância entre os três grupos.

**Regras de adiamento escritas antes são usadas?** Temos casos em que faltaram, e isso não mostra que funcionariam. *Método:* acompanhar um conjunto de lançamentos com regra escrita e registrar quantas vezes o sinal falhou e o que se fez. *Ameaça:* quem aceita participar já é cuidadoso. *Mudaria a conclusão:* sinais que falham e são dispensados quase sempre.

## Leve isto para a segunda-feira
1. Na próxima folha de riscos, escreva no alto a **entrega limpa**: data, escopo e teste previsto.
2. Acrescente uma coluna: **que risco do outro lado esta ação aumenta?**
3. Conte as semanas de teste que restam e compare com o plano. Se encolheram, diga em voz alta quem decidiu.
4. Peça um preço por falha que escapa. Uma faixa serve.
5. Escreva três sinais que adiam a data e o meio-termo que entra no lugar. Mostre-os a quem tem menos poder na sala e pergunte: "você se sentiria à vontade para usar?".
6. Para cada item cortado, anote quem contava com ele e quando essa pessoa vai saber.

## Quando não usar
Em entregas pequenas, reversíveis e frequentes, a folha com duas colunas custa mais do que protege. Conserte e siga. Em trabalho de descoberta, não existe entrega limpa para imaginar. E em decisão que envolve segurança de pessoas, a soma em dinheiro não autoriza nada: há limites que não se trocam por data, assunto de [aula:apetite] e de [aula:alcada].

**O que faria esta aula mudar de opinião.** Um estudo com comparação honesta em que equipes que usam uma lista só, sem separar, transferem menos atraso para o teste. Ou evidência de que regras de adiamento escritas antes fazem as equipes adiar por qualquer motivo, com prejuízo maior do que o caos que evitam.
