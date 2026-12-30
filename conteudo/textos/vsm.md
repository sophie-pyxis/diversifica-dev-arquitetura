# ideia
## O mapa tem cem anos e trocou de nome no caminho
Na primeira passada, o mapa apareceu pronto: siga um pedido, anote os horários, procure a espera. A ideia é bem mais velha que o nome, e a história explica para que ela serve.

Em dezembro de 1921, Frank e Lillian Gilbreth apresentaram à sociedade americana de engenharia mecânica o **gráfico de processo**. O argumento deles cabe em uma frase: cada detalhe de um processo mexe nos outros, então o conjunto precisa estar visível de uma vez antes que se altere qualquer parte [@gilbreth1921, p. 3]. A lista de símbolos inclui operações, transportes, inspeções e também o papel guardado em um arquivo, à espera. O casal já dizia que o método servia para vendas, contabilidade e finanças, e para resolver desencontros entre departamentos [@gilbreth1921, p. 3-4].

A Toyota desenvolveu a sua versão décadas depois, e a chamava de diagrama de **fluxo de materiais e informações**. Um artigo do Project Production Institute reconstitui o caminho. A técnica era usada por um grupo pequeno de especialistas, principalmente com fornecedores, e chegou aos Estados Unidos por um centro de apoio da empresa. James Womack e Daniel Jones criaram a expressão "fluxo de valor", e Mike Rother e John Shook ensinaram a desenhá-lo em um caderno de exercícios que se espalhou pelo mundo [@ppi2018].

O mesmo artigo recupera um aviso de Art Smalley, que trabalhou na Toyota: ali quase não se veem esses mapas nas paredes, porque a ferramenta foi feita para um tipo de problema, o do fluxo de materiais e informações. Ela não foi pensada para revelar defeitos, falta de treinamento, máquina que quebra ou questão de segurança. O sucesso do livro convenceu muita gente de que era uma lente para tudo [@ppi2018].

Guarde as duas metades. O mapa enxerga muito bem o que acontece **entre** as etapas. Ele enxerga mal o que acontece **dentro** delas.

## Um pedido, quatro marcas de relógio
A tabela da primeira passada tem começo e fim de cada etapa. Falta uma terceira marca, a mais esquecida: o instante em que a etapa **poderia** ter começado, porque tudo de que ela precisava já existia. Katsiaryna Lashkevich e colegas, da Universidade de Tartu, na Estônia, escrevem a definição com precisão: a espera de uma etapa vai do momento em que ela fica disponível até o momento em que alguém a começa [@lashkevich2022, p. 3].

::: definicao Fluxo de valor de um caso, nesta aula
Um **caso** é um pedido acompanhado do início ao fim combinados. Em cada etapa $i$ há três instantes: **disponível** $d_i$, **começo** $c_i$ e **fim** $f_i$. O **trabalho** é $p_i = f_i - c_i$. A **espera** é $w_i = c_i - d_i$. Quando as etapas seguem em fila, sem sobreposição, a etapa seguinte fica disponível no fim da anterior, e o **prazo** do caso é

$$ L = \sum_i w_i + \sum_i p_i $$
:::

```svg alt="Linha do tempo de uma etapa: a anterior termina e a etapa fica disponível; depois de uma espera longa, alguém começa; por fim termina" legenda="Leia da esquerda para a direita. A espera vai de quando a etapa já podia começar até quando alguém a começou. O sistema costuma guardar só as duas últimas marcas, e a espera some."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Três marcas em cada etapa</text><rect x="24" y="96" width="80" height="46" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="64" y="124" font-size="15" fill="#34d399" text-anchor="middle">anterior</text><rect x="104" y="96" width="176" height="46" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="192" y="124" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">espera</text><rect x="280" y="96" width="96" height="46" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="328" y="124" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">trabalho</text><path d="M104 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="104" cy="142" r="5" fill="#e6edf3"/><text x="104" y="190" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">disponível</text><text x="104" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">já dava</text><path d="M280 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="280" cy="142" r="5" fill="#e6edf3"/><text x="280" y="190" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">começo</text><text x="280" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">peguei</text><path d="M376 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="376" cy="142" r="5" fill="#e6edf3"/><text x="376" y="190" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">fim</text><text x="376" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">larguei</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 84H376"/></circle><text x="200" y="66" font-size="15" fill="#a9b7c6" text-anchor="middle">o relógio de quem pediu não para</text><text x="200" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">Quase todo registro perde a primeira marca.</text></svg>
```

A soma só vale nessas condições. Se duas etapas correm ao mesmo tempo, somar conta a mesma hora duas vezes. Se o pedido volta para correção, a etapa aparece de novo, com outra espera. E "disponível" é uma decisão. No caso do cartão, a impressão ficou disponível às 20,5 horas, quando a conferência terminou, ou só quando o arquivo chegou? Ciro escolheu a segunda resposta, e por isso dizia que começava na hora. A cliente escolheria a primeira. Escreva qual você usou.

A fração do prazo em que alguém trabalha, $\sum p_i / L$, é chamada na literatura de **eficiência do tempo de ciclo** [@lashkevich2022, p. 2-3]. No cartão, 2 em 60, ou 3%. Ela serve para mostrar que existe um problema. Mais adiante você verá por que ela é uma péssima meta.

## Cinco palavras que mudam de sentido de um setor para outro
| Palavra | Nesta aula | Cuidado |
|---|---|---|
| Prazo do caso, *lead time* | Do pedido à entrega, pelo relógio de quem pediu | Diga onde começa e onde termina |
| Tempo de trabalho, *touch time* | Alguém com o pedido na mão | Não inclui o programa que roda sozinho, a menos que você decida |
| Tempo de ciclo, *cycle time* | Evitamos | Na fábrica, é o intervalo entre duas peças prontas; em muitos times, é o prazo |
| Espera | Disponível e ninguém começou | Parte dela pode ser obrigatória |
| Ritmo da demanda, *takt* | Tempo disponível dividido pela quantidade pedida | Só ajuda quando a demanda é regular |

A confusão entre as linhas um e três já fez reuniões inteiras andarem em círculos. Duas pessoas dizem "o ciclo é de três dias" e falam de coisas diferentes. Prefira escrever "do pedido à entrega" por extenso. Combinar a definição antes de medir é o assunto de [aula:operacional].

## Espera tem causa, e cada causa tem um remédio
A primeira passada tratou a espera como uma coisa só. Lashkevich e colegas a separam em cinco causas que podem ser procuradas nos registros [@lashkevich2022, p. 9-10]. A sexta linha é acréscimo desta aula.

| Causa | O que está acontecendo | No banco fictício | Remédio que combina |
|---|---|---|---|
| Lote | O pedido espera juntar outros para seguir | Arquivo enviado uma vez por dia | Enviar mais vezes |
| Fila | A pessoa certa está ocupada com pedidos que chegaram antes | Muitos cartões, uma impressora | Capacidade, ou menos variação |
| Prioridade | Alguém que chegou depois passou na frente | Pedido de uma gerente | Regra visível para todos |
| Ausência | Ninguém trabalha naquela hora | Noite, fim de semana, feriado | Mudar turno ou aceitar, e avisar |
| Externa | A causa não está no registro | Falta um documento; sistema fora do ar | Investigar; quase sempre é informação |
| Obrigatória | A espera protege alguém | Prazo para contestar uma cobrança | Manter, e fazer o resto andar ao lado |

As 24 horas entre conferir e imprimir eram de lote. Comprar uma impressora é o remédio da fila, e não havia fila. Contratar alguém para a noite é o remédio da ausência. O mapa mostra **onde** está a espera. Para escolher o que fazer, falta perguntar **por quê**, e a resposta costuma vir em dez minutos de conversa com quem está nas duas pontas do vão.

A última linha impede um erro grave. Em um processo judicial, o prazo para a outra parte se defender é espera no relógio e direito na vida. Em uma receita de pão, o descanso da massa é espera para quem olha e trabalho do fermento. Nem todo tempo sem mãos é desperdício. A diferença entre valor, obrigação, folga e desperdício foi construída em [aula:valor].

## O vão não tem dono, e isso não é descuido
"Não é comigo", disse Vera, e tinha razão. A frase não revela falta de empenho. Ela descreve como as organizações são montadas: cada área recebe um trabalho, um chefe, um orçamento e uma medida. O intervalo entre duas áreas não recebe nada disso.

Zoe Radnor, Matthias Holweg e Justin Waring ouviram isso com todas as letras em quatro organizações do sistema público de saúde inglês. Os funcionários de uma delas contaram que melhorar um processo dentro do departamento era mais fácil que entre departamentos, e que para este segundo caso não existia nem um procedimento formal [@radnor2012, p. 9]. As melhorias se concentravam onde alguém podia decidir sozinho. O resultado foram ganhos locais, sem efeito no percurso inteiro do paciente.

Do lado de quem é atendido, a lei brasileira enxerga o percurso. A Lei nº 13.460, de 2017, obriga os serviços públicos a divulgar as principais etapas do atendimento, o prazo máximo da prestação e a previsão do tempo de espera [@lei13460, art. 7]. Quem escreve essa página precisa de alguém que responda pelo prazo inteiro. Em muitos lugares, o ato de escrevê-la é a primeira vez que os vãos são somados.

O mapa ajuda porque dá um objeto a uma conversa que não tinha lugar. Ele não resolve a falta de dono. Se a folha for para a parede sem o nome de uma pessoa que responda pelo caso do começo ao fim, daqui a seis meses as 24 horas voltam, com outra explicação.

## O que viaja entre as etapas pode ser informação
Em uma fábrica, dá para ver a caixa parada. Em um escritório, o que falta para a próxima etapa costuma ser uma resposta, um número, uma assinatura. Por isso a Toyota punha "informações" no nome.

Nauman bin Ali, Kai Petersen e Kurt Schneider notaram que as adaptações do mapa para software seguiam os artefatos, como documentos e código, e deixavam de fora as informações que as pessoas trocam. Em um produto grande da Ericsson, na Suécia, juntaram ao mapa um método que desenha esse segundo fluxo [@ali2016]. No cartão, a conferência gera duas coisas: um registro no arquivo, que segue uma vez por dia, e a certeza de que o pedido é bom, que Vera tem no minuto em que termina. O registro esperou 24 horas. A certeza poderia ter ido por outro caminho em um segundo.

Quando desenhar, use dois traços: um para o que o pedido carrega e outro para o que libera a próxima etapa. Peter Hines e Nick Rich foram além, em 1997, e propuseram sete ferramentas de mapeamento, a escolher conforme o tipo de desperdício que se procura [@hines1997]. O desenho desta aula é uma delas em versão enxuta, suficiente para achar a espera.

## Vizinhos parecidos, perguntas diferentes
| Desenho | Pergunta que responde | O que ele não mostra |
|---|---|---|
| Mapa do fluxo de valor | Onde o pedido passa o tempo? | Regras e exceções em detalhe |
| Diagrama de processo | Que caminhos o pedido pode seguir? | Quanto tempo fica em cada ponto |
| Jornada da pessoa | O que ela faz e sente em cada contato? | O que acontece longe dos olhos dela |
| Quadro Kanban | Onde estão os pedidos **agora**? | A história de um pedido só |
| Rastreamento de mudança | Que tarefa gerou esta alteração? | O tempo entre uma coisa e outra |

O quadro é assunto de [aula:kanban], e o limite de trabalho em andamento, de [aula:wip]. A conta que liga quantidade, ritmo e prazo médio está em [aula:littleproc]. Quando há uma etapa que segura todas, vá para [aula:restricao]. Aqui a pergunta é anterior a todas elas: de que é feito o prazo de **um** pedido?

# imagine
## O que a carta mostra e o que ela esconde
**Onde acerta.** A carta separa duas coisas que o carteiro, o selo e o caminhão misturam: quanto trabalho ela recebeu e quanto tempo levou. E mostra que a hora de saída do caminhão, que ninguém considera parte do serviço, decide o prazo.

**Onde engana.** Há um caminho só, sem volta. Pedidos de verdade retornam por endereço errado, se dividem em dois e se encontram de novo. A carta também não disputa lugar com outras nesta história. No correio real, se todas chegarem juntas à mesa de separação, tirar a espera do caminhão cria uma fila na mesa.

**O que esconde.** As caixas e prateleiras não são preguiça de alguém. O caminhão sai uma vez por dia porque enchê-lo custa menos por carta. Quem mandou esperar foi uma decisão de custo, tomada longe dali, por uma pessoa que nunca viu a sua carta. O mapa acha o lugar. Para mudar, é preciso encontrar quem fez aquela conta e refazê-la junto.

# preveja
## Quase ninguém chuta 3%, e os números reais surpreendem
Quem trabalha em uma etapa conhece bem a etapa. Quando estima o prazo do todo, soma o que conhece e acrescenta uma margem. O vão fica fora porque não pertence à memória de ninguém. Veja três levantamentos feitos por outras pessoas, em escritórios de verdade.

| Onde | Trabalho | Prazo do caso | Fração |
|---|---|---|---|
| Resposta a memorandos em um instituto de universidade federal, Itabira | 395 minutos | 56.555 minutos | 0,7% |
| Entrega de um banco de dados em uma empresa de tecnologia, quatro países | perto de 1 dia | quase 32 dias | 3% |
| Compra pública por licitação em uma universidade, Minas Gerais | 558 horas úteis | 714 horas úteis | 78% |

As fontes são, na ordem, Carina Ramos [@ramos2024, p. 67, 82-83], Bong Keun Jeong e Tom Yoon [@jeong2016] e Scheirla Santos [@santos2020, p. 65, 69-70]. No segundo caso, os autores informam que 97% do prazo é tempo sem valor, e o trabalho vem por diferença.

A terceira linha parece desmentir as outras. Será que licitação é um processo quase sem espera? A explicação está na contagem. A dissertação registrou como tempo de trabalho os prazos legais de divulgação e de recurso, que somam 256 horas, e blocos inteiros por setor, como 40 horas para um parecer contábil. As outras duas estimaram os minutos em que alguém trabalhava. Os três números estão certos dentro da própria regra, e compará-los entre si não quer dizer nada.

A lição de previsão é dupla. Espere uma fração pequena quando a regra for "mãos no pedido". E, diante de uma fração alta, pergunte primeiro o que foi contado como trabalho.

## "A espera média é metade do intervalo" também engana
O desafio da primeira passada terminou em uma regra: com um arquivo a cada 8 horas, espera-se 4 em média. A regra está certa para intervalos **iguais**. Agora preveja: o banco promete um envio a cada 4 horas, das 8h às 20h, em dias úteis. Qual é a espera média de um pedido conferido em uma hora qualquer da semana?

A tentação é responder 2 horas. A resposta é 13,1. É pior que a de um arquivo por dia, todos os dias, que dá 12.

O motivo tem nome: **paradoxo da espera**. Naoki Masuda e Mason Porter o explicam com ônibus. Se eles passam ora com 4 minutos de distância, ora com 12, quem chega ao acaso cai com mais frequência no intervalo comprido, porque ele ocupa mais tempo do relógio. No exemplo dos autores, a conta ingênua dá 3 minutos e 20 segundos; a verdadeira, 4 minutos e 24 [@masuda2021]. No banco, o intervalo comprido é o fim de semana: 60 horas, de sexta às 20h até segunda às 8h. Mais de um terço da semana mora ali dentro.

A próxima parte prova a fórmula. A previsão que fica é esta: ao ouvir "de tantas em tantas horas", pergunte pelo **maior** intervalo, e não pelo habitual.

## Acelerar a etapa mais demorada raramente aparece no prazo
A última previsão errada é a de Ciro. A etapa mais longa do cartão é imprimir, com uma hora. Dobrar a velocidade tira meia hora de 60. Tornar a impressão **instantânea** tira uma. Nenhuma máquina, por mais cara que seja, tira mais que isso.

O caso de Itabira mostra o mesmo com dados. Com um programa para registrar as demandas, a projeção era economizar 7 minutos de trabalho em 395. O prazo do caso cairia 10.087 minutos, cerca de sete dias corridos [@ramos2024, p. 81-83]. Quem avaliasse o programa pela economia de trabalho recusaria a compra. O ganho estava em ninguém mais esquecer o papel.

# rodar
## A espera por um envio, com prova
A equipe do banco descobriu a regra da metade por simulação. Ela é um caso particular de uma fórmula que cabe em três linhas e serve para qualquer grade de horários.

::: teorema Espera média até o próximo envio
Os envios de um período têm intervalos $T_1, T_2, \dots, T_k$. Um pedido fica pronto em um instante qualquer do período, todos igualmente prováveis. A espera média até o envio seguinte é

$$ E[W] = \frac{T_1^2 + T_2^2 + \dots + T_k^2}{2\,(T_1 + T_2 + \dots + T_k)} $$

Com intervalos iguais a $T$, isso dá $T/2$. Em qualquer outro caso, dá **mais** que metade do intervalo médio.
:::

::: demonstracao
Chame de $S$ a soma dos intervalos. O pedido cai dentro do intervalo $i$ com probabilidade $T_i / S$, porque esse intervalo ocupa essa fração do relógio. Lá dentro, qualquer instante é igualmente provável, então a espera média é $T_i / 2$. Juntando os casos,

$$ E[W] = \sum_i \frac{T_i}{S} \cdot \frac{T_i}{2} = \frac{\sum_i T_i^2}{2S}. $$

Seja $\bar T = S/k$ o intervalo médio e $v$ a variância dos intervalos. Como $\sum T_i^2 / k = \bar T^2 + v$, a fórmula vira $E[W] = \dfrac{\bar T}{2}\left(1 + \dfrac{v}{\bar T^2}\right)$. O parêntese vale 1 quando todos são iguais e mais que 1 quando não são.
:::

A parte entre parênteses é o preço da irregularidade. Dois serviços com o mesmo número de envios por semana podem ter esperas muito diferentes. Rode com as grades do banco e troque pelas suas.

```python rodar
def espera(intervalos):
    semana = sum(intervalos)
    media = sum(t * t for t in intervalos) / (2 * semana)
    return round(media, 1), max(intervalos)


grades = {
    "1 vez por dia, todo dia": [24] * 7,
    "1 vez por dia útil": [24] * 4 + [72],
    "de 4 em 4 h, sem parar": [4] * 42,
    "8h, 12h, 16h e 20h, todo dia": [4, 4, 4, 12] * 7,
    "8h, 12h, 16h e 20h, dia útil": [4] * 15 + [12] * 4 + [60],
}

for nome, intervalos in grades.items():
    media, pior = espera(intervalos)
    print(f"{nome:29} média {media:5} h | pior {pior} h")
```

Compare a primeira linha com a última. A última tem vinte envios por semana, quase o triplo da primeira, e perde. "De 4 em 4 horas" era uma frase sobre o turno da equipe, e não sobre a semana da cliente. A decisão da primeira passada, um envio a cada 4 horas, supõe que o envio roda também à noite e no fim de semana. Escreva isso no pedido de mudança, ou o ganho de dez horas não aparece.

```svg alt="Uma semana com vinte envios agrupados nos dias úteis e um vão de 60 horas no fim de semana. Abaixo, barras de espera média: 2,0 horas sem parar, 12,0 com um envio diário, 13,1 com envios só em dias úteis" legenda="Em cima, a semana do serviço; o bloco vermelho é o fim de semana. Embaixo, a espera média de um pedido pronto em qualquer hora. Vinte envios mal distribuídos perdem para sete bem distribuídos."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">“De 4 em 4 horas”, em dias úteis</text><rect x="248" y="66" width="120" height="52" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><path d="M32 118H368" stroke="#64748b" stroke-width="2"/><path d="M32.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M40.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M48.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M56.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M80.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M88.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M96.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M104.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M128.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M136.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M144.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M152.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M176.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M184.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M192.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M200.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M224.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M232.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M240.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M248.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M368 72V118" stroke="#6aaeff" stroke-width="3"/><text x="308.0" y="99" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">60 h</text><text x="32" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">seg 8h</text><text x="248.0" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">sex 20h</text><text x="368" y="140" font-size="15" fill="#a9b7c6" text-anchor="end">seg 8h</text><text x="140" y="60" font-size="15" fill="#6aaeff" text-anchor="middle">cada risco é um envio</text><text x="200" y="172" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">espera média por um envio</text><text x="178" y="211" font-size="15" fill="#e6edf3" text-anchor="end">sem parar</text><rect x="188" y="196" width="22" height="20" rx="4" fill="#34d399"/><text x="216.0" y="211" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2,0 h</text><text x="178" y="241" font-size="15" fill="#e6edf3" text-anchor="end">1 por dia, todo dia</text><rect x="188" y="226" width="132" height="20" rx="4" fill="#6aaeff"/><text x="326.0" y="241" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">12,0 h</text><text x="178" y="271" font-size="15" fill="#e6edf3" text-anchor="end">em dias úteis</text><rect x="188" y="256" width="144" height="20" rx="4" fill="#fb8b8b"/><text x="338.1" y="271" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">13,1 h</text></svg>
```

::: limite Quando a fórmula não vale
Ela supõe pedidos prontos em qualquer hora com a mesma chance. Se as conferências terminam só em horário comercial, os pedidos deixam de cair no fim de semana, e a média melhora. Se terminam todas às 17h, logo antes do envio das 20h, melhora ainda mais. Nesse caso, não use a fórmula: some as esperas dos pedidos reais.
:::

## Quantos casos seguir, com uma conta honesta
A equipe combinou seguir 30 pedidos depois da mudança. Por que 30? A resposta depende do que se quer descobrir.

**Para encontrar os caminhos.** Se um desvio atinge uma fração $q$ dos pedidos, a chance de ele aparecer pelo menos uma vez em $n$ casos sorteados é $1 - (1-q)^n$. Para ver, com 95% de chance, um desvio que atinge um pedido em cada dez, são precisos 29 casos. Para um que atinge um em vinte, 30 casos dão 79% de chance. Um caso só tem 10% de chance de mostrar o desvio de um em dez.

**Para dizer o prazo típico.** Ordene os 30 prazos. A mediana verdadeira está entre o 10º e o 21º valor com cerca de 96% de confiança, sem supor nenhum formato para a distribuição. A conta usa só a ideia de que cada caso tem metade da chance de cair abaixo da mediana. Se o 10º valor é 31 horas e o 21º é 44, você pode dizer "entre 31 e 44", e não "37,2".

**Para o pior caso.** Trinta é pouco. O pedido mais lento de 30 é um acontecimento, e não um limite. Para prometer um prazo que quase todos cumprem, use mais histórico, assunto de [aula:previsao].

O sorteio importa mais que a quantidade. Trinta pedidos escolhidos por Vera são trinta pedidos que Vera se lembra. Numere os pedidos do mês e sorteie, e depois acrescente de propósito um que voltou e um que ninguém achou.

## Um roteiro de três horas, em pé
O passo a passo é proposta da aula. O que o apoia está citado em outras partes.

1. **Escolha um pedido encerrado (10 min).** Um só, recente, sem nada de especial. Combine onde o relógio começa e onde termina, pela experiência de quem pediu.
2. **Ande do fim para o começo (60 min).** Comece na entrega e pergunte em cada ponto: "de onde veio isto, e quando chegou?". Andar para trás evita ouvir o procedimento ideal, porque as pessoas mostram o que receberam.
3. **Anote três horários por etapa.** Disponível, começo, fim. Se um deles não existe, escreva "não sei". Um "não sei" vale mais que um palpite arredondado.
4. **Desenhe em escala (20 min).** Uma fita de papel, um centímetro por hora. O vão precisa ter o tamanho do vão.
5. **Dê uma causa a cada espera (30 min).** Use a tabela das seis causas, com quem está nos dois lados.
6. **Pergunte pela informação (15 min).** O que a próxima etapa precisava saber, e quem já sabia?
7. **Marque o que é obrigatório (10 min).** Prazo legal, resfriamento, secagem, direito de resposta. Traga o artigo ou o motivo.
8. **Escolha uma espera e uma mudança (20 min).** Com o tamanho esperado do ganho e a data de medir.
9. **Leia o mapa para quem foi seguido (15 min).** Corrija na frente das pessoas.

Os Gilbreth já defendiam mostrar o gráfico a muita gente antes de alterar qualquer coisa, para aproveitar o que sabem as pessoas em cargos considerados menores. Na mesma página de conselhos, porém, recomendavam que o desenho fosse feito por um observador inteligente vindo de fora, por ter o olhar sem vícios [@gilbreth1921, p. 5-6]. As duas recomendações convivem mal até hoje. O roteiro acima fica com a primeira e pede que o passo 9 não seja pulado.

## Como conversar sobre um vão sem procurar culpado
A caminhada costuma travar em um ponto: as duas pessoas das pontas se defendem. Estas frases são sugestão da aula, e a ordem importa.

- **Comece pelo papel, e não pela pessoa.** "Este pedido chegou aqui na terça às dez. O que ele precisava para seguir?" O pedido é o sujeito da frase.
- **Pergunte pela regra antes do motivo.** "Existe um horário combinado para enviar?" Quase toda espera longa obedece a uma regra que ninguém escreveu.
- **Peça a história da regra.** "Quando isso começou, o que ela resolvia?" O arquivo diário pode ter nascido quando havia dez pedidos por semana. Muitas vezes a pessoa conclui sozinha.
- **Repita o que ouviu, com o número.** "Então, se o pedido fica pronto logo depois do envio, ele espera um dia. É isso?"
- **Pergunte o que ela perderia.** "Se o envio fosse de quatro em quatro horas, o que ficaria pior para você?" A resposta é o preço da mudança, e quem o conhece é ela.

Duas perguntas costumam fechar a porta: "por que demora tanto?" e "quem ficou com isto?". A primeira pede uma defesa. A segunda pede um nome. Se a conversa esquentar, volte ao papel e ao horário.

## A maior espera estava na mesa de quem pediu o mapa
Ivanildo mediu a folha com a régua duas vezes. Um centímetro por hora: 120 centímetros de papel. Setenta e um deles, sem nenhum trabalho, ficavam entre a análise e uma assinatura. A assinatura era de Belmira, a diretora financeira. Foi ela quem encomendou o mapa.

A empresa é uma distribuidora de material elétrico, fictícia. O pedido seguido é o cadastro de um cliente novo com crédito.

| Trecho | Espera antes | Trabalho |
|---|---|---|
| Conferir documentos | 9 h | 20 min |
| Analisar o crédito | 22 h | 2 h |
| Assinar | 71 h | 10 min |
| Liberar no sistema | 14 h 20 min | 1 h 10 min |

Somados, 3 horas e 40 minutos de trabalho em 120 horas. A mesa de Belmira responde por 59% do prazo. Ela assina às terças e às sextas.

### Por que ela assina
Há dois anos, um cliente falso levou 180 mil reais em cabos. O analista da época foi demitido, e Belmira explicou a perda ao conselho sozinha. Desde então, tudo passa por ela. Assinar às terças e sextas foi o jeito de caber na agenda. Nenhuma dessas decisões é tola. Juntas, elas fazem um eletricista que abre a primeira loja esperar cinco dias, e Jussara, das vendas, perder parte deles para o concorrente.

Ivanildo teme uma coisa concreta: a mesma folha que ela pediu para "achar o gargalo do time" aponta para ela. Jussara quer o mapa na parede já, com o nome.

### Antes de colar na parede
Ele pensou em escrever "etapa de aprovação" e deixar que cada um concluísse. Seria uma gentileza que esconde: a caixa mais larga da folha, justamente ela, ficaria sem dono. Pensou em mostrar só na reunião. Diretora surpreendida diante da equipe se defende, e a conversa muda de assunto.

A regra que ele adotou vale para todos, e por isso não é favor: **quem está dos dois lados de um vão vê a folha antes, corrige os fatos e não pode mandar apagar o vão**. Foi à conferência, à análise e a ela, com as mesmas palavras. Na sala de Belmira, a conversa foi assim.

- "O pedido chegou aqui na terça, às 15h, depois da sua leva. Saiu na sexta, às 14h. É isso?"
- "É. Você vai dizer que eu sou o problema?"
- "Vou dizer que ele esperou 71 horas por uma regra que existe desde a fraude. O que ela segura hoje?"

Ela não sabia. Ele tinha contado: dos 40 cadastros do mês, a assinatura mudou 2, ambos acima de 50 mil. Abaixo desse valor havia 31, e nenhum foi alterado.

Belmira levou a folha à reunião ela mesma. A regra nova: até 50 mil, assina a análise, com segunda leitura em um de cada dez, por sorteio. Acima disso, ela, no mesmo dia.

**O preço.** A segurança dela diminuiu, e um mês com 31 casos limpos não garante o próximo. A chance de um golpe pequeno passar aumentou, e quem assina agora é gente que viu um colega ser demitido por isso. O analista pediu, com razão, uma frase por escrito: seguido o roteiro, a perda é da empresa. Sem ela, a delegação só teria mudado de lugar o medo.

### Por que é difícil soltar a caneta
Jeffrey Pfeffer, Robert Cialdini e colegas puseram 282 estudantes de MBA no papel de quem supervisiona a criação de um anúncio de relógio. Quanto mais controle a pessoa acreditava ter exercido, melhor julgava o anúncio [@buell1997]. O artigo diz que o trabalho avaliado era idêntico, e separa dois efeitos: confiar mais no que foi supervisionado e gostar mais daquilo em que se pôs a mão. Um arranjo de equipe reduziu os dois [@pfeffer1998]. Lemos o resumo do artigo e a notícia da universidade.

O experimento usa estudantes e um anúncio. Ele não diz que a assinatura de Belmira era inútil. Dois casos em 40 foram mudados, e a existência da assinatura pode ter afastado outros que nunca chegaram. O que ele justifica é não confiar na sensação de quem assina, e contar.

**Um degrau acima.** Uma principal pede que o mapa de qualquer fluxo inclua as mesas de quem decide, porque costuma faltar justamente essa medida. Uma diretora nota o que a demissão de dois anos atrás ensinou: ninguém abaixo dela quis mais assinar sozinho. As 71 horas começaram ali, e foi ela quem as desenhou.

::: exercicio A espera é da sua chefe
Você seguiu uma compra de 90 horas. Dessas, 48 foram espera pela aprovação da sua diretora, que aprova tudo aos domingos. Escreva como abriria a conversa com ela, em até cinco frases, e uma regra que valeria para todas as etapas do mapa.
:::
::: solucao
Uma versão: "Antes de mostrar o mapa ao grupo, estou levando a folha a cada pessoa que aparece nele. O pedido ficou pronto para você na sexta, às 9h, e saiu no domingo, às 9h: 48 das 90 horas. Isso está certo? Do que essa aprovação protege a gente, e em que valor ela deixa de proteger? Quero levar os dados e, se você quiser, a proposta sai em seu nome."

Regra: "todo vão tem causa e responsável escritos; quem aparece confere os fatos antes; ninguém retira um vão".

**Correção, de 0 a 5.** Fala do pedido e das horas, com a conta de 48 em 90 (1). Pergunta o que a aprovação protege (1). Mostra antes, sem pedir licença para mostrar (1). A regra vale para todas as pessoas, inclusive a diretora (1). Não a acusa nem disfarça de quem é a mesa (1).
:::

## Uma folha de campo preenchida
| Etapa | Disponível | Começo | Fim | Espera | Causa | O que liberaria antes |
|---|---|---|---|---|---|---|
| Conferir | 0 | 20 | 20,5 | 20 h | Ausência: pedido às 22h, equipe começa às 18h | Conferência simples automática para quem não tem alerta |
| Imprimir | 20,5 | 44,5 | 45,5 | 24 h | Lote: arquivo diário, às 18h30 | Envio a cada resultado |
| Despachar | 45,5 | 59,5 | 60 | 14 h | Ausência: despacho fechado à noite | Turno que comece mais cedo, ou retirada na agência |

Os horários são os do caso fictício, com causas inventadas para o exemplo. A hora zero é 22h. Repare que as três esperas têm donos diferentes, e que duas causas iguais pedem remédios diferentes. Uma meta única, "reduzir o prazo em 30%", entregue às três áreas, faria cada uma apressar as próprias duas horas.

## Do mapa de hoje a um mapa de amanhã que se sustenta
O desenho do futuro costuma sair em dez minutos, com todas as esperas apagadas. Esse desenho não serve para nada. Um futuro útil muda pouca coisa, diz quem decide e traz a conta junto. Veja três propostas para o cartão, com os números do caso.

| Proposta | O que muda no caso seguido | O que pode dar errado | Quem precisa concordar |
|---|---|---|---|
| A. Arquivo a cada 4 horas, dia e noite | 24 horas viram 4: na conta separada, de 60 para 40 | Falha às 3h sem ninguém olhando | Vera, Ciro e quem opera os sistemas |
| B. Conferência automática quando não há alerta | 20 horas viram minutos nos casos sem alerta | Fraude que passa; caso suspeito ainda espera | Área de risco |
| C. Despacho abre mais cedo | Nada, sozinha: o cartão estava pronto às 19h30 | Turno pior para Dalva, sem ganho para ninguém | Dalva, antes de todos |

A linha C merece atenção. No caso seguido, o cartão ficou pronto à noite. Abrir às 7h30 em vez de 9h30 tiraria duas horas se o correio também coletasse mais cedo, e o correio coleta às 10h. **Uma espera pode estar presa à espera seguinte.** Encurtar a primeira só muda o lugar em que o pedido fica parado.

A proposta A guarda uma surpresa. Subtraindo 20 de 60, o prazo seria 40. Refaça com o relógio na mão. A conferência termina às 18h30 e perde o envio daquele minuto. O seguinte sai às 22h30, o cartão fica impresso às 23h30, o despacho abre às 9h30, e ele parte às 10h: hora 36, e não 40. O despacho só abre de manhã, então o prazo anda em **degraus**. Um ganho de vinte horas virou um dia inteiro. Em outro caso, um ganho de três horas pode virar zero, se o cartão continuar perdendo a mesma coleta.

A próxima parte prova um teto para o ganho de cada mudança, supondo que o resto fique parado. Aqui o resto não ficou: a espera seguinte encolheu de 14 para 10 horas. Por isso o futuro se calcula refazendo a linha do tempo completa, com os horários novos, para o caso seguido e para mais três, sorteados. A tabela acima mostra o ganho em separado. A linha do tempo é a previsão.

Escolha uma mudança. Escreva o prazo esperado, a data da medição e o que faria o banco voltar atrás. O teste em si, pequeno e com data, é o assunto de [aula:pdca].

## A maior espera nem sempre é a primeira a atacar
A primeira passada mandou começar pela maior espera. É uma boa regra de partida, e quatro perguntas podem mudar a ordem.

- **Quantos pedidos passam por ali?** Uma espera de 40 horas que atinge um pedido em cada dez pesa 4 horas por pedido. Uma de 6 horas que atinge todos pesa 6.
- **Quanto custa essa hora, e para quem?** Esperar por um cartão irrita. Esperar por um remédio faz mal. O custo de atraso, com a conta de prioridade, está em [aula:wsjf].
- **Quem pode decidir a mudança?** Uma espera menor, sob o comando de quem está na sala, pode sair na semana que vem e dar crédito para a maior.
- **O que ela segura depois dela?** Quando a espera seguinte anda em degraus, como o despacho, um ganho pequeno no lugar certo vale um dia.

Multiplique as duas primeiras, em horas por pedido, e escreva as outras duas ao lado. Se a ordem pela conta e a ordem pela facilidade forem diferentes, mostre as duas a quem decide. Esconder uma delas é escolher sozinho.

::: experimento Meça um pedido seu esta semana
Escolha algo que você pediu e já recebeu: um acesso, um reembolso, um exame. Reconstrua os horários pelos e-mails e mensagens. Calcule trabalho e espera, e escreva a causa de cada vão. Depois mostre a uma pessoa que trabalha no meio do caminho e pergunte o que você entendeu errado. A correção dela é a parte mais valiosa da medida.
:::

# linhas
## O teto do ganho de cada mudança
O mapa em uma folha permite uma conta que evita compras inúteis. Ela diz o **máximo** que cada mudança pode render, antes de qualquer promessa de fornecedor.

::: teorema Ninguém ganha mais do que o tamanho do pedaço
Em um caso em que as etapas seguem em fila, tornar a etapa $i$ mais rápida, sem mexer no resto, reduz o prazo em no máximo $p_i$. Eliminar uma espera, sem mexer no resto, reduz o prazo em no máximo $w_i$.
:::

::: demonstracao
O prazo é $L = \sum w_i + \sum p_i$, com todas as parcelas maiores ou iguais a zero. Se só $p_i$ muda, para $p_i' \ge 0$, a diferença é $L - L' = p_i - p_i' \le p_i$. A mesma conta vale para $w_i$.
:::

No cartão, os tetos são 0,5, 1 e 0,5 hora para o trabalho, e 20, 24 e 14 para as esperas. Uma proposta que promete reduzir o prazo em dez horas acelerando a impressão está errada antes de ser testada.

A frase "sem mexer no resto" carrega todo o peso. No mundo, uma mudança mexe no resto, para o bem e para o mal. A próxima seção mostra um caso de cada.

## Enviar mais vezes ganha duas vezes
A primeira passada contou o ganho do envio de 4 em 4 horas pela espera do arquivo: de 12 para 2, em média. Há um segundo ganho, que ela só anunciou com um aviso sobre fila na impressora. Quando o arquivo chega uma vez por dia, os cartões chegam **juntos**, e formam fila na porta de Ciro. O último da pilha espera todos os outros.

Suponha 16 cartões por dia, espalhados pelas 24 horas, uma impressora e uma hora por cartão. O programa segue 6.400 pedidos inventados e mede as duas esperas em separado.

```python rodar
import random


def simular(intervalo, dias=400, por_dia=16, impressao=1.0):
    random.seed(17)
    fim = [random.uniform(0, 24 * dias) for _ in range(dias * por_dia)]
    livre = arquivo = fila = 0.0
    for t in sorted(fim):
        chegada = (int(t // intervalo) + 1) * intervalo
        comeco = max(chegada, livre)
        livre = comeco + impressao
        arquivo += chegada - t
        fila += comeco - chegada
    n = len(fim)
    return arquivo / n, fila / n


print("envio a cada | espera o arquivo | espera a impressora")
for h in (24, 8, 4, 1):
    a, f = simular(h)
    print(f"{h:10} h | {a:14.1f} h | {f:.1f} h")
```

Com o arquivo diário, cada cartão espera 12 horas pelo envio e mais 8,1 na impressora: 20,1. Com o envio a cada 4 horas, 2,0 e 1,8: 3,8. O ganho total é de 16,3 horas, e não de 10. As 6,3 horas adicionais vieram de graça, porque o lote menor desmancha a fila seguinte.

Agora veja a última linha. Passar de 4 para 1 hora ganha mais 1,5 hora no arquivo e 0,8 na fila. O ganho continua e encolhe, enquanto o custo de vigiar 24 envios por dia cresce. É a troca que a decisão da primeira passada avaliou.

::: limite De onde vem a boa notícia
A impressora do modelo está ocupada 16 horas em 24. Se estivesse em 23 de 24, a fila dominaria qualquer envio, e a conversa mudaria para capacidade. As notas de aula da Universidade Tecnológica de Eindhoven dão a aproximação usada em fábricas: a espera na fila é o produto de três fatores, um da variação, um da ocupação e um do tempo de cada tarefa. O da ocupação cresce sem limite quando ela se aproxima de 100% [@tue2018, p. 70-71]. Antes de prometer, pergunte quanto a etapa seguinte já trabalha.
:::

## Rotinas encadeadas somam esperas que ninguém pediu
O mesmo mecanismo aparece em sistemas de dados, onde as "áreas" são programas com hora marcada. Um painel atrasado raramente tem um programa lento. Ele tem vários programas pontuais que não combinaram o horário.

::: exemplo Um painel que atualiza de hora em hora e chega com três horas de idade
Os números são inventados. Três rotinas rodam uma vez por hora. A primeira começa no minuto 0 e leva 20. A segunda começa no minuto 10 e leva 15. A terceira começa no minuto 20 e leva 10.

A primeira entrega às 9h20. A segunda já rodou às 9h10 e só pega o resultado às 10h10: 50 minutos de espera. Termina às 10h25. A terceira já rodou às 10h20 e só o pega às 11h20: mais 55 minutos. O painel sai às 11h30.

Do começo da primeira, às 9h, ao painel, são 150 minutos: 45 de trabalho e 105 de espera. Some a isso o tempo que o dado esperou pela primeira rotina, de 0 a 60 minutos, 30 em média. Na média, a idade do dado no painel, quando ele fica pronto, é de três horas.
:::

Mude só os horários. Se a segunda começa no minuto 25 e a terceira no 45, o painel sai às 9h55. Os mesmos programas, na mesma máquina, entregam 55 minutos depois do começo, e não 150. Se cada rotina começar quando a anterior avisar que terminou, são 45, e a margem deixa de depender de alguém lembrar de ajustar a grade quando uma delas crescer.

O engano tem uma causa conhecida desta aula: cada dono vê a própria rotina verde. "Rodou no horário" é a meia hora de Vera. A pergunta do mapa é outra: que idade tem o dado quando alguém o usa? O desenho com três marcas, disponível, começo e fim, funciona sem mudança nenhuma em um encadeamento de programas.

## Às vezes, a espera só precisa de um aviso
Em times de software, um trecho pronto costuma parar na revisão. Chandra Maddila e colegas, da Microsoft e da Universidade Tecnológica de Delft, estudaram esse vão com um desenho raro nesta área: um ensaio com sorteio. Um programa previa quanto cada revisão deveria levar. Quando uma passava do previsto, descobria quem estava segurando a próxima ação e mandava **um** lembrete, a essa pessoa. Parte das revisões atrasadas, escolhida ao acaso, não recebia nada [@maddila2023, p. 3, 22].

Em 147 repositórios, a duração média caiu de 197 para 77 horas, cerca de 60% [@maddila2023, p. 26]. Nenhuma linha de código foi escrita mais depressa. A espera não era de lote nem de capacidade. Era de atenção.

Dois detalhes ensinam mais que o número. Em uma amostra de 200 revisões paradas, a próxima ação cabia a quem **escreveu** o código em 130, e a quem revisa em 70 [@maddila2023, p. 14]. A intuição de que "a revisão está lenta" apontava para a pessoa errada na maioria das vezes. E a versão do lembrete que não sabia quem estava bloqueando foi recebida com irritação: 53% das respostas foram negativas. A que sabia recebeu 78% de respostas positivas entre as pessoas que responderam [@maddila2023, p. 24].

Os autores registram o preço com franqueza. O lembrete não diminui o esforço total. Ele faz a pessoa adiantar uma revisão e adiar outra coisa, que não entrou na conta [@maddila2023, p. 26]. É um caso em que tirar espera de um fluxo a põe em outro. Valeu a pena ali, segundo quem respondeu. Em um time já no limite, o mesmo aviso é uma cobrança a mais.

## Médias se somam; promessas, não
O mapa convida a outro erro na hora de prometer. A média do prazo é a soma das médias das partes, e isso vale sempre. O prazo que nove em cada dez pedidos cumprem **não** é a soma dos "nove em cada dez" das partes.

::: exemplo Três esperas de até um dia
Cada espera pode durar de 0 a 24 horas, com todos os valores igualmente prováveis, e uma não depende da outra. Em cada uma, nove em cada dez pedidos esperam até 21,6 horas. A soma dá 64,8.

O total verdadeiro é menor. A chance de a soma de três esperas passar de $24y$ horas, para $y$ entre 2 e 3, é $(3 - y)^3/6$. Igualando a 0,1, vem $3 - y = \sqrt[3]{0{,}6} \approx 0{,}843$, e $y \approx 2{,}157$. Nove em cada dez pedidos esperam até $24 \times 2{,}157 \approx 51{,}8$ horas.
:::

Somar os piores casos de cada área produz uma promessa 13 horas mais longa que o necessário, porque raramente tudo dá errado no mesmo pedido. O erro contrário aparece quando as esperas andam juntas. Se um feriado atinge as três áreas, o total ruim é quase a soma dos ruins. A saída é a de sempre: meça o prazo do caso inteiro, com um relógio só, e prometa a partir dele.

## Fazer ao lado em vez de fazer depois
Existe uma mudança que não acelera nenhuma etapa nem tira nenhuma espera, e mesmo assim encurta o prazo: trocar a **ordem**. Se duas etapas não dependem uma da outra, podem correr ao mesmo tempo. O prazo do trecho deixa de ser a soma e passa a ser a maior das duas.

O exemplo documentado mais claro que encontramos é de um hospital de Saint Louis, nos Estados Unidos. Certo tipo de AVC precisa de um remédio na veia o quanto antes, e o relógio conta da porta até a agulha. Em 2011, uma equipe com gente da emergência, da neurologia, da enfermagem, da radiologia e da farmácia passou dois dias fazendo o mapa. Achou três coisas: o paciente ia para o quarto, depois para a tomografia e de volta ao quarto; as tarefas eram feitas em série, com gente disponível parada; e um exame de sangue esperava o laboratório [@ford2012].

A mudança seguiu o mapa. A ambulância passou a levar direto à tomografia. Histórico, exame neurológico e preparo do remédio passaram a correr em paralelo, cada um com seu responsável. O exame de sangue passou a ser feito ao lado do paciente. A mediana caiu de 60 para 39 minutos, e a fração atendida em até uma hora subiu de 52% para 78% [@ford2012].

```svg alt="Em cima, três tarefas em fila, com prazo igual à soma. Embaixo, as mesmas três começam juntas, e o prazo é o da mais demorada" legenda="Desenho ilustrativo, sem os tempos do estudo. As tarefas têm quase o mesmo tamanho nos dois casos. O que muda é a ordem, e o preço é ter as pessoas certas ali ao mesmo tempo."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">Uma depois da outra</text><rect x="20" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="75.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">histórico</text><rect x="138" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="193.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">exame</text><rect x="256" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="311.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">remédio</text><path d="M20 98H366" stroke="#fb8b8b" stroke-width="3"/><path d="M20 92v12M366 92v12" stroke="#fb8b8b" stroke-width="3"/><text x="193" y="120" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">o prazo é a soma</text><text x="20" y="156" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">Ao mesmo tempo</text><rect x="20" y="168" width="110" height="38" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="75.0" y="192" font-size="15" fill="#e6edf3" text-anchor="middle">histórico</text><rect x="20" y="214" width="150" height="38" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="95.0" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">exame</text><rect x="20" y="260" width="120" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="80.0" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">remédio</text><path d="M20 312H170" stroke="#34d399" stroke-width="3"/><path d="M20 306v12M170 306v12" stroke="#34d399" stroke-width="3"/><text x="182" y="317" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">o prazo é a maior</text><path d="M170 168V306" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="184" y="222" font-size="15" fill="#a9b7c6" text-anchor="start">mais gente</text><text x="184" y="242" font-size="15" fill="#a9b7c6" text-anchor="start">no mesmo minuto</text></svg>
```

A nota de rodapé da figura do artigo vale tanto quanto o resultado. A equipe discutiu se telefonar para o residente chefe era perda de tempo. Decidiu manter, porque a ligação garantia a supervisão de alguém experiente [@ford2012]. É a pergunta de [aula:valor], respondida com o cronômetro correndo.

Fazer em paralelo tem preço. É preciso mais gente no mesmo minuto, e parte do trabalho se perde quando uma das etapas mostra que as outras não eram necessárias. Vale a pena quando o minuto é caro. Em um pedido de segunda via, preparar o envelope enquanto se confere o cadastro economizaria minutos e jogaria envelopes fora.

## O pedido que volta conta de novo
O mapa da primeira passada é uma linha reta. Na universidade mineira do exemplo da licitação, 57% dos processos chegavam com documento faltando ou errado e voltavam para correção [@santos2020, p. 65]. Um mapa desenhado sobre um caso bem-comportado mostraria o caminho da minoria.

A conta do retorno é curta. Se cada passagem pela conferência tem chance $q$ de devolver o pedido, e as tentativas são independentes, o número médio de passagens é

$$ 1 + q + q^2 + \dots = \frac{1}{1 - q} $$

Com $q = 0{,}57$ em todas as tentativas, são 2,3 passagens. A suposição é forte: quem corrige uma vez costuma acertar na segunda, e a dissertação não informa quantas voltas cada processo deu. Se a devolução só acontecesse na primeira, a média seria 1,57. Nos dois cenários, a espera da conferência é paga mais de uma vez, e o ganho de consertar o formulário na origem é maior do que o mapa de um caso só sugere.

Desenhe a volta. Um traço que retorna, com a porcentagem escrita ao lado, muda a discussão. Impedir o erro na origem é o assunto de [aula:poka].

## A porcentagem que sobe quando o serviço piora
Com o número de 3% na mão, alguém vai propor a meta: chegar a 10%. Recuse, e mostre por quê.

::: teorema Trabalhar mais devagar melhora a eficiência
Seja $r = P/(P + W)$ a fração do prazo em que alguém trabalha, com espera $W > 0$ fixa. Então $r$ aumenta sempre que o trabalho $P$ aumenta.
:::

::: demonstracao
A derivada de $r$ em relação a $P$ é $\dfrac{(P + W) - P}{(P + W)^2} = \dfrac{W}{(P + W)^2}$, que é positiva quando $W > 0$.
:::

No cartão, $P = 2$ e $W = 58$ dão 3,3%. Se as três áreas triplicarem o tempo de cada etapa, $P = 6$ e a fração sobe para 9,4%. O prazo da cliente foi de 60 para 64 horas. A meta foi quase batida, e todo mundo piorou.

O contrário também acontece. Em Itabira, a fração projetada passou de 0,70% para 0,83%. Parece um avanço tímido, e o prazo caiu 18% [@ramos2024, p. 82-83]. Use a fração uma vez, para abrir os olhos da sala. Depois acompanhe horas, na escala de quem espera.

```svg alt="Duas barras. A de cima tem 2 horas de trabalho e 58 de espera; a de baixo, 6 de trabalho e as mesmas 58. A fração sobe de 3,3% para 9,4% e o prazo piora de 60 para 64 horas" legenda="Verde é trabalho; tracejado é espera. A barra de baixo tem a melhor porcentagem e o pior prazo. Uma meta em porcentagem premiaria quem trabalhou mais devagar."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A porcentagem subiu, e a cliente perdeu</text><text x="24" y="56" font-size="15" fill="#e6edf3" text-anchor="start">hoje: 2 h de trabalho</text><rect x="24" y="62" width="10" height="32" fill="#34d399"/><rect x="34" y="62" width="302" height="32" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="185.20000000000002" y="83" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">58 h de espera</text><text x="24" y="150" font-size="15" fill="#e6edf3" text-anchor="start">mais devagar: 6 h de trabalho</text><rect x="24" y="156" width="31" height="32" fill="#34d399"/><rect x="55" y="156" width="302" height="32" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="206.0" y="177" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">as mesmas 58 h</text><text x="24" y="118" font-size="15" fill="#a9b7c6" text-anchor="start">3,3% de trabalho, prazo de 60 h</text><text x="24" y="212" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">9,4% de trabalho, prazo de 64 h</text><text x="200" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">Acompanhe as horas, e não a fração.</text></svg>
```

## Relógios mentem com sinceridade
Quando o mapa sai de registros de sistema, e não da caminhada, aparecem horas impossíveis. As causas são quase sempre as mesmas.

| Sintoma no registro | O que pode ter acontecido | Como conferir |
|---|---|---|
| A etapa seguinte começa antes de a anterior terminar | Dois sistemas com relógio ou fuso diferente; trabalho em paralelo de verdade | Compare um evento que os dois registram |
| Dezenas de tarefas terminam às 17h58 | As pessoas registram tudo no fim do dia | Pergunte; depois meça um dia ao vivo |
| Trabalho de zero minuto | O sistema grava só o fim | Trate como "sem começo", e não como zero |
| Começo sem fim | Pedido abandonado, ou encerrado por fora | Conte à parte; não apague |
| Espera enorme em um só setor | O setor é o único que registra a chegada | Confira o setor anterior |

Lashkevich e colegas testaram o próprio método de achar causas em 32 registros simulados, em que sabiam a resposta. Ele encontrou todas as causas que haviam sido postas ali e acusou outras 17 que não existiam, uma precisão de 83%. Parte dos enganos veio de concluir que uma pessoa estava ausente quando ela só tinha poucos registros [@lashkevich2022, p. 11-12]. Se isso acontece em dados criados sob medida, trate a causa apontada por um programa como hipótese, e vá perguntar.

# quebre
## O que se sabe sobre a eficácia do mapa
A primeira passada citou a revisão de Marina Nowak, Holger Pfaff e Ute Karbach e o seu limite: nenhum estudo com grupo de controle. Lida além do resumo, ela diz mais. De 903 registros, sobraram 22 estudos em serviços de cuidado, e só 11 testaram os resultados com estatística. Entre os oito que mediram tempo sem valor, como a espera, sete acharam redução. Entre os nove que mediram o tempo de permanência, sete [@nowak2017].

Do outro lado da folha, as lacunas. O tempo de contato direto com quem é atendido foi medido em dois estudos, com resultados que não concordam. A satisfação da equipe, em um. A qualidade metodológica média foi de 5,59 em uma escala que vai até 16. E nenhum estudo relatou efeito negativo, o que os autores tratam com desconfiança, porque fracasso raramente é publicado [@nowak2017].

Uma revisão posterior, de Juan Marin-Garcia e colegas, da Universidade Politécnica de Valência, cobriu os anos de 2015 a 2019. Encontrou mapas muito diferentes entre si e indicadores sem padrão, quase todos de operação [@marin2021]. Sem padrão, um estudo não confirma nem desmente o outro.

A leitura honesta é: o mapa ajuda a encontrar e a reduzir espera em muitos lugares, e não sabemos em que condições falha, quanto dura o ganho e se as pessoas saem melhor. Isso é suficiente para tentar em um processo. É pouco para prometer resultado a uma diretoria.

## O antes e depois também mede o tempo que passou
Volte ao hospital do AVC. A queda de 60 para 39 minutos é grande, e o estudo compara os pacientes de 2009 a fevereiro de 2011 com os do ano seguinte. O que mais mudou nesses anos?

Muita coisa. Em 2010 começou uma campanha nacional pelo mesmo objetivo. Gregg Fonarow e colegas acompanharam 71.169 pacientes em 1.030 hospitais. A fração tratada em até 60 minutos passou de 29,6%, no fim de 2009, para 53,3%, no terceiro trimestre de 2013. A melhora, que era de 1,36 ponto por ano, foi para 6,20 [@fonarow2014].

Dá para fazer uma conta de ordem de grandeza. Entre o meio do primeiro período e o meio do segundo passaram cerca de 19 meses. No ritmo nacional, isso daria perto de 10 pontos. O hospital ganhou 26. A comparação é desta aula, supõe que a tendência nacional se aplicaria ali e ignora que o hospital já partia de um nível melhor. Ainda assim, ela muda a frase. Sai "o mapa rendeu 26 pontos" e entra "o hospital ganhou 26 pontos, dos quais uns 10 talvez viessem de qualquer jeito".

O próprio artigo lista outras limitações: um hospital só, amostra pequena para enxergar diferença na saúde dos pacientes e grupos que não eram iguais no começo. Os desfechos em 90 dias não mudaram de forma detectável [@ford2012]. O prazo melhorou. O benefício final é provável, pelo que se sabe do remédio, e não foi demonstrado ali.

::: experimento Dê uma tendência de presente ao seu "antes"
Antes de anunciar um ganho, pegue os prazos dos doze meses anteriores à mudança. Trace a linha e a prolongue. Compare o resultado com o prolongamento, e não com a média do ano passado. Se houver uma unidade que não mudou nada, ponha a linha dela ao lado. As duas comparações custam uma tarde e desarmam metade das objeções.
:::

## Mapa do futuro não é resultado
Bong Keun Jeong e Tom Yoon contam um caso parecido com o dia a dia de quem trabalha com tecnologia. Em uma empresa com equipes nos Estados Unidos, no México, em Singapura e na Malásia, entregar um banco de dados levava quase 32 dias. Depois de entrevistar 22 pessoas, os autores estimaram que 97% do prazo era tempo sem valor. A maior parte, 20 dias, ficava na aprovação do pedido por vários gestores. Um mínimo de 5 dias antes de executar vinha de uma regra da própria empresa, e outros 3, da fila interna da equipe de cópia de segurança [@jeong2016].

É um retrato excelente. As esperas têm dono, causa e tamanho. Note que duas das três são **regras**, e não lentidão.

Agora leia os verbos. O prazo "pode ser reduzido"; "esperamos" que o planejamento caia de 20 dias para 2. O artigo descreve o estado futuro desenhado, e não uma medição depois da mudança. Os próprios autores lembram que é um caso só. E o resumo traz um número que não fecha: fala em passar de 20 para 3 dias, com redução de 92%. De 20 para 3, a redução é de 85%. Os 92% aparecem quando se compara o prazo total, de 32 dias, com a soma dos três trechos projetados, cerca de 2,4.

Refizemos a conta porque ela é o que chega às apresentações. Um percentual sem o antes, o depois e a palavra "previsto" vira promessa. Ao citar um caso, seu ou alheio, escreva as três coisas.

Há um modo de testar o futuro antes de prometer. Aline Pereira estudou a liquidação de notas fiscais em uma universidade federal, em que os papéis andavam em lotes. Construiu uma simulação, verificou que ela reproduzia os prazos observados e só então trocou, no modelo, o lote pelo envio item a item, junto com outras mudanças. O prazo médio simulado caiu de 75 para 50 horas de trabalho [@pereira2021, p. 73-77]. Continua sendo previsão, com uma vantagem: o modelo já tinha acertado o presente. Ali e colegas, na Ericsson, relatam que simular foi útil sobretudo para a conversa, porque desafiava as certezas sobre o efeito das melhorias, e que os números sozinhos não convenciam ninguém [@ali2015].

## A mesma licitação com 22%, 28% ou 58% de espera
Volte à dissertação de Scheirla Santos sobre compras em uma universidade de Minas Gerais. É um trabalho cuidadoso, com 46 passos e o tempo de cada um. A tabela traz 558 horas e 10 minutos de ciclo, 155 horas e 30 de espera e 713 horas e 40 no total, cerca de 95 dias úteis. A última linha diz que a espera é perto de 28% [@santos2020, p. 69-70].

Refaça a divisão. Os 28% são a espera sobre o **ciclo**. Sobre o total, que é o que a frase sugere, são 22%. A diferença não muda a conclusão da autora, e ensina a conferir o denominador de qualquer porcentagem que chegue em uma apresentação, a sua inclusive.

Agora mude uma definição. Entre os passos contados como ciclo estão três prazos legais: a manifestação de interesse de outros órgãos, com 64 horas; a divulgação do edital, com 64; e o prazo de recurso, com 128. Somam 256 horas [@santos2020, p. 65, 69-70]. Ninguém trabalha no processo durante esses prazos, e ninguém pode encurtá-los por vontade própria. Se forem espera, a fração sobe para 58%. Se ficarem em uma linha só deles, "espera obrigatória", o desenho fica honesto: 36% protege fornecedores, 22% é espera a investigar e 42% ficou com algum setor.

As três porcentagens descrevem a mesma licitação. A que você publicar vai dizer às pessoas onde procurar. Com 22%, a conversa é sobre os setores. Com 58%, vira um ataque à lei. Com três linhas, alguém nota que o melhor ganho pode estar em outro número da mesma página: 57% dos processos voltavam por erro na documentação de entrada.

## Quando a lei escolhe a hora zero
Onde o relógio começa pode ser uma decisão do Congresso. A Lei nº 12.732, de 2012, dá a quem tem câncer o direito de começar o tratamento no SUS em até 60 dias, contados do dia em que o diagnóstico é firmado em laudo patológico [@lei12732, art. 2]. A escolha é defensável: é um documento, com data, que se pode auditar.

Ela deixa de fora tudo o que veio antes. A pessoa sentiu um caroço, esperou a consulta, esperou o encaminhamento, esperou a biópsia, esperou o laudo. Para ela, a hora zero foi o caroço. Um serviço pode cumprir os 60 dias e a paciente ter esperado oito meses. O indicador não mente. Ele mede o trecho que a lei escolheu.

Luciene Melo, em tese de doutorado profissional na Universidade Federal de Pernambuco, analisou esse intervalo em registros hospitalares de câncer de todo o país, de 2000 a 2019. Entre os 1.428 casos com a informação, a média foi de 38,1 dias e a **mediana**, de 7,5. Em 43,2% deles o intervalo foi zero [@melo2025, p. 44]. Quem lê só a média imagina um paciente que espera pouco mais de um mês. Quase ninguém é esse paciente: muitos começaram no mesmo dia, talvez porque a cirurgia deu o diagnóstico, e outros esperaram muito.

A tese não encontrou mudança significativa da média depois da lei [@melo2025, p. 62]. Um registro que começa no laudo não teria como dizer se a espera **antes** do laudo cresceu ou diminuiu. Ao ler qualquer prazo, faça duas perguntas: qual é a primeira coisa que ele não conta, e quem escolheu isso?

## Oitenta por cento do processo no cartório, e a disputa pelo nome desse tempo
O estudo brasileiro mais conhecido sobre espera entre etapas não usa a expressão "fluxo de valor". Ao longo de dois anos, uma equipe da Fundação Getulio Vargas e do Centro Brasileiro de Estudos e Pesquisas Judiciais acompanhou, para o Ministério da Justiça, quatro cartórios judiciais de São Paulo, com 92 funcionários. A lei permitia calcular 209 dias para um processo comum. A média encontrada foi de 872 [@getulio2008].

A conclusão que correu o país: os autos passam 80% do tempo no cartório. O coordenador da pesquisa falou em "tempo morto", com processos que podiam ficar mais de um mês na mesa ou no escaninho. E o cartório mal aparecia no debate sobre a reforma da Justiça [@getulio2008]. O vão estava à vista de todos e fora de todos os discursos, que falavam de recursos, de leis e de juízes.

Agora a parte menos citada. Wagner Brito, em tese de doutorado sobre os cartórios do Rio de Janeiro, transcreve o relatório original. Ele fala em 80% a 95%, e adverte que esse tempo não pode ser confundido sempre com tempo morto, porque inclui períodos necessários [@brito2013, p. 31]. O relatório separou lugar de espera. A manchete juntou os dois.

É o mesmo erro que alguém comete ao olhar o cartão na sala de Ciro e dizer que Ciro o segurou por 14 horas. **Onde** o pedido está não diz **por que** ele está parado, nem se deveria andar.

A tese acrescenta o que nenhum registro mostra. Brito observou o trabalho de dentro e seguiu um caso: a petição que liberava o julgamento levou seis meses para ser anexada aos autos. Quando perguntou o motivo, ouviu que o advogado precisou fazer escândalo no balcão e que a equipe, já pequena, fora deslocada para um mutirão em outra vara, onde a situação era pior [@brito2013, p. 31-32]. Ouviu também que certos documentos chegavam com data retroativa, para que outro órgão parecesse em dia [@brito2013, p. 33].

Três lições para o seu mapa. A mudança de prioridade tem nome e rosto: quem grita passa, e quem não tem quem grite espera. A pessoa que sai para apagar um incêndio deixa outro no lugar. E uma data em um sistema é uma afirmação feita por alguém com interesses, e não um fato da natureza.

::: limite O que esses estudos não autorizam
Quatro cartórios de um estado, há quase vinte anos, com processos em papel. A tese é uma etnografia, forte para explicar mecanismos e sem pretensão de medir frequências. A informatização mudou muito desde então. Use os mecanismos, e não os 80%, como retrato da Justiça de hoje.
:::

## A média esconde quem espera mais
A lei manda dar prioridade a pessoas idosas nos processos judiciais. Brito perguntou a uma funcionária como isso funcionava. Ela respondeu que não dava para priorizar, porque eram tantos idosos que seria preciso parar todo o resto; a prioridade ficava para casos de saúde ou para os que o juiz pedisse [@brito2013, p. 93-94]. A regra existia, e o fluxo real tinha outra.

Um mapa de um caso comum não veria isso, nem a média do mês. A espera costuma cair mais sobre quem tem menos meios de cobrar: quem não tem advogado insistente, quem não sabe que pode ligar, quem não fala a língua do formulário. Quando a atendente fura a fila para ajudar uma pessoa aflita, faz um gesto humano e manda a conta para alguém que não está vendo.

Três cuidados cabem em qualquer mapa. Sorteie os casos dentro de cada grupo que importa, como idade, canal e região, em vez de sortear do monte. Mostre a distribuição, com o caso do meio e um dos mais lentos lado a lado. E escreva a regra de prioridade na parede: uma regra visível pode ser discutida; uma invisível só pode ser descoberta por quem perdeu.

## Mostrar a espera pode agradar sem encurtar
Uma forma barata de melhorar a experiência é mostrar o andamento: "seu cartão está sendo impresso". Ryan Buell e Michael Norton testaram a ideia em cinco experimentos com sites simulados de viagens e de namoro. Quando o site mostrava o esforço que estava fazendo, as pessoas chegavam a preferir a versão com espera à versão instantânea, com resultados idênticos. Eles chamam o efeito de ilusão do trabalho [@buell2011].

Para quem espera, saber é parte do valor. A pessoa se organiza melhor e liga menos. O mesmo resultado tem um lado incômodo: uma tela bem desenhada pode deixar todo mundo satisfeito com 58 horas de espera inútil. Use a transparência enquanto conserta, e registre as duas medidas em separado, o prazo e a avaliação. Se a segunda sobe e a primeira não se mexe, você melhorou a sala de espera.

## A espera não tem salário, e isso muda a conversa sobre empregos
Quando alguém aparece com um cronômetro, quem trabalha pensa em demissão. O medo tem história. A própria origem do gráfico de processo está em um movimento que estudava cada gesto para achar a melhor maneira única de fazer o trabalho, expressão que os Gilbreth puseram no título [@gilbreth1921, p. 3].

O mapa desta aula permite uma resposta que não é gentileza. É conta. No cartão, as 58 horas de espera não pagam o salário de ninguém: ninguém estava com ele na mão. As duas horas de trabalho pagam. Atacar a espera encurta o prazo sem tirar tarefa de Vera, Ciro ou Dalva. Atacar as duas horas mexe no emprego deles e não aparece no prazo. O plano que mais ajuda a cliente é também o que menos ameaça a equipe.

A resposta tem limite, e é melhor dizê-lo antes que alguém o descubra. Prazos menores podem trazer mais pedidos ou mostrar que sobra gente em uma etapa. Mudar o horário do envio pode exigir plantão de madrugada, e um plantão é vida de alguém. Diga o que a direção garante, por escrito, antes da primeira anotação. Se ela não puder garantir nada, o time tem o direito de saber disso ao abrir a porta para você.

## O mapa dos pedidos pode virar mapa das pessoas
Os horários que revelam a espera revelam também quem começou às 9h12 e parou às 9h40. Um registro de eventos comum traz o pedido, a atividade, a hora e quem fez.

Gamal Elkoumy e colegas examinaram os riscos à privacidade nesse tipo de análise. Trocar o nome por um código protege pouco. Quem sabe que só uma pessoa trabalhava no registro naquela manhã descobre quem é "ResA" [@elkoumy2021, p. 6-8]. O alerta vale para clientes e para funcionários.

Existe ainda um efeito anterior ao vazamento. Se o mapa for usado uma única vez para cobrar alguém, os próximos horários virão arrumados. Volta-se às datas retroativas da tese. A regra desta aula tem três partes: o mapa junta casos e esconde pessoas; ninguém é avaliado por ele; e isso é dito antes de colher o primeiro horário. O que se pode medir de um time sem vigiá-lo está em [aula:metricaspessoas], e a base legal para tratar os dados, em [aula:lgpd].

## Quando o mapa é a ferramenta errada
| Situação | Por que o mapa engana | O que usar |
|---|---|---|
| Cada pedido segue um caminho próprio | Não existe um fluxo típico para desenhar | Quadro com idade dos pedidos |
| O problema é defeito | A espera é consequência; o mapa a trata como causa | Investigação da causa, [aula:a3] |
| O trabalho é descobrir algo novo | O retorno faz parte do aprendizado, e não do desperdício | Ciclos curtos de teste |
| Uma etapa está sempre lotada | A espera antes dela é sintoma de capacidade | [aula:restricao] |
| A diretoria já decidiu | O mapa vira enfeite | Diga isso e poupe o time |

O artigo do Project Production Institute critica também a ideia de que cortar tempo sem valor deixa, por si, o sistema mais eficiente. Uma folga de capacidade parece inútil no mapa e é o que mantém a fila curta quando a demanda varia [@ppi2018]. Thürer, Tomašević e Stevenson chamam essa folga de desperdício amortecedor: ao reduzi-la sem reduzir a variação, outro aparece [@thurer2016, p. 24]. Quem apaga todo o amarelo do desenho pode descobrir, na primeira semana cheia, para que ele servia.

::: debate Desenhar com as pessoas ou extrair dos sistemas?
**À mão, andando.** Encontra o que nenhum sistema registra: o papel na gaveta, o telefonema, o medo. Junta na mesma sala quem nunca conversou. Fica velho em semanas e depende do caso escolhido.

**Pelos registros.** Vê milhares de pedidos, inclusive os esquisitos, e mede de novo sem esforço. Uma revisão de 2026 sobre a combinação dos dois na indústria encontrou 21 estudos entre 2.682 registros, na maioria conceitos e casos isolados, ainda sem ferramenta madura [@teriete2026]. Herda todos os defeitos dos relógios.

**Quando cada um tem razão.** Comece andando, para saber o que existe. Use os registros para saber quanto e com que frequência. Volte a andar quando os dois discordarem: a discordância é o lugar em que o trabalho real e o registrado se separam.
:::

# agora
## Exercícios, do reconhecimento à decisão

::: exercicio 1. Monte a linha do tempo
Um reembolso em uma escola fictícia, em horas desde o pedido. Pedido: 0. Secretaria confere: de 5 a 5,2. Direção aprova: de 53 a 53,1. Financeiro paga: de 77 a 77,2. Calcule o prazo, o trabalho, cada espera e a fração. Qual é o teto do ganho se a direção aprovar instantaneamente? E se a aprovação for dispensada abaixo de certo valor?
:::

::: solucao
Prazo: 77,2 horas. Trabalho: 0,2 + 0,1 + 0,2 = 0,5. Esperas: 5; 53 − 5,2 = 47,8; 77 − 53,1 = 23,9. Soma: 76,7. Fração: 0,5 ÷ 77,2 = 0,6%.

Aprovar instantaneamente, começando na mesma hora de sempre, ganha no máximo 0,1 hora. Dispensar a aprovação tira a etapa e a espera antes dela: até 47,9 horas, se o financeiro puder pagar no dia em que o pedido chegar. A palavra "aprovação rápida" esconde essa diferença. A direção não é lenta; ela é consultada duas vezes por semana.
:::

::: exercicio 2. A grade da farmácia
Uma farmácia pública repõe um remédio às segundas, quartas e sextas, às 8h. A falta de um item pode acontecer em qualquer instante. Calcule a espera média e a pior. Compare com reposição às segundas e quintas, sempre às 8h. Quanto rende o terceiro dia?
:::

::: solucao
Segunda, quarta e sexta: intervalos de 48, 48 e 72 horas. Média: $(48^2 + 48^2 + 72^2)/(2 \times 168) = 9.792/336 = 29{,}1$ horas. Pior: 72.

Segunda e quinta: 72 e 96. Média: $(5.184 + 9.216)/336 = 42{,}9$. Pior: 96.

O terceiro dia tira 13,8 horas na média e 24 no pior caso. Se a reposição custa o mesmo por visita, compare com o que acontece quando alguém fica sem o remédio por três dias. A média pode não ser o número que decide.
:::

::: exercicio 3. A causa muda o remédio
Diga a causa provável de cada espera e o que você perguntaria antes de propor algo: (a) exames colhidos à tarde só entram no aparelho às 6h; (b) um pedido de acesso espera dois dias, e o responsável tem 140 na lista; (c) uma obra aguarda 28 dias depois de concretar a laje; (d) um contrato fica uma semana com o jurídico, e contratos de um certo diretor saem no mesmo dia; (e) uma encomenda para toda vez que o cliente está viajando.
:::

::: solucao
(a) Lote. Quanto custa ligar o aparelho mais de uma vez? Há exame que não pode esperar? (b) Fila. Quantos chegam e quantos saem por dia? Se entram mais do que saem, acelerar um caso não ajuda. (c) Obrigatória: o concreto ganha resistência com o tempo; pergunte à engenheira que etapas podem correr ao lado. (d) Prioridade. Existe regra escrita? Quem ficou para trás hoje? (e) Externa. O cliente sabe que precisa estar em casa? Há outra forma de entrega?

Se você respondeu "contratar gente" para mais de uma, volte à tabela das causas.
:::

::: exercicio 4. A meta da eficiência
Um gerente recebe bônus se a fração de trabalho subir de 4% para 8%. Hoje são 4 horas de trabalho e 96 de espera. Mostre duas maneiras de bater a meta, uma que ajuda a cliente e outra que a prejudica, com o prazo final de cada uma. Escreva a meta que você poria no lugar.
:::

::: solucao
**Ajuda:** reduzir a espera. Com 4 horas de trabalho, a fração de 8% pede prazo de 50 horas, isto é, 46 de espera. O prazo cai de 100 para 50.

**Prejudica:** aumentar o trabalho. Com 96 de espera, $P/(P+96) = 0{,}08$ dá $P = 8{,}35$. O prazo sobe para 104,35 horas.

**No lugar:** "metade dos pedidos entregue em até 50 horas e nove em cada dez em até 90, do pedido à entrega, contando todos os pedidos". Mesmo essa pode ser enganada: alguém pode recusar os pedidos difíceis. Por isso, publique também quantos foram recusados ou cancelados. A discussão sobre metas que viram alvo está em [aula:goodhart].
:::

::: exercicio 5. Duas etapas ao lado
Uma admissão tem quatro etapas em fila: documentos (3 dias), exame médico (2), criação de acessos (4) e treinamento (1). O exame depende dos documentos. Os acessos dependem só de um número que o setor de documentos obtém no primeiro dia. O treinamento depende de tudo. Qual é o prazo hoje e qual é o menor prazo mudando apenas a ordem? O que pode dar errado?
:::

::: solucao
Hoje: 3 + 2 + 4 + 1 = 10 dias. Com a dependência verdadeira, o exame termina no dia 5 e os acessos, que começam no fim do dia 1, também no dia 5. O treinamento termina no dia 6. Ganho de 4 dias sem ninguém trabalhar mais depressa.

O que pode dar errado: criar acessos para alguém cuja documentação será recusada. O remédio é criar o acesso bloqueado e liberá-lo no fim. Repare no que destravou o ganho: descobrir que a etapa precisava de um número, e não do processo inteiro.
:::

## Um caso de qualificação: o benefício que demora
::: exercicio 6. O auxílio-transporte de Serra Azul
A prefeitura de Serra Azul é fictícia, e os números são inventados. Ela concede auxílio-transporte a pessoas em tratamento de saúde fora da cidade. A imprensa noticiou um atraso. Você recebe estes dados:

- Painel dos setores: protocolo, 15 minutos; análise social, 2 horas; jurídico, 1 hora; pagamento, 20 minutos.
- Sistema: prazo médio de 19 dias do protocolo ao pagamento. A mediana é 12.
- Um caso seguido por uma estagiária: 23 dias. Esperas: 6 dias até a análise (reunião semanal), 9 no jurídico, 5 até o lote quinzenal de pagamento, 3 de feriado e fim de semana.
- Quatro em cada dez pedidos voltam por falta de um comprovante. O sistema reinicia o relógio quando o pedido volta.
- O jurídico afirma que a lei municipal exige seu parecer. A lei exige parecer "nos casos de dúvida sobre o direito".
- Uma associação de pacientes diz que muita gente desiste e paga a passagem com dinheiro emprestado.
- A empresa de tecnologia oferece automatizar a análise social por um valor igual ao salário anual de duas pessoas.

A prefeita quer uma decisão em dez dias. Escreva até duas páginas: (1) o que se sabe e o que não se sabe do prazo; (2) o mapa, com causas; (3) a resposta à empresa; (4) a primeira mudança, com ganho esperado, preço, quem precisa concordar e quando medir.
:::

::: solucao Uma resposta defensável, comentada
**(1) O prazo.** Os painéis somam 3 horas e 35 minutos e não respondem à pergunta. O sistema diz 19 dias em média e 12 na mediana, então há uma cauda de casos muito longos. E o número está errado para baixo: 40% dos pedidos têm o relógio reiniciado, e o tempo anterior sumiu. O caso da estagiária, de 23 dias, mostra um caminho e não uma média; não sabemos nem se foi sorteado. Quem desistiu não aparece em lugar nenhum. O primeiro ato, que custa pouco, é voltar a contar desde o primeiro protocolo.

**(2) O mapa.** Análise: lote semanal. Uma reunião por semana dá 3,5 dias de espera média, se os pedidos chegam por igual; no caso, foram 6. Jurídico: causa desconhecida, e é a maior espera. Pode ser fila, ausência ou prioridade; é preciso perguntar. Pagamento: lote quinzenal, 7,5 dias em média, 5 no caso. Fim de semana: ausência. Devolução: 40% voltam, e o percurso inteiro se repete em parte. A soma das esperas do caso é de 23 dias; o trabalho desaparece no arredondamento.

**(3) A empresa.** Recusar agora. A análise social ocupa 2 horas. O teto do ganho no prazo é de 2 horas, e a espera antes dela é da reunião, que a automação não muda. Há ainda um motivo que não é de prazo: decidir sobre uma pessoa doente por programa exige revisão humana e base legal, o que custaria mais do que a proposta diz. Reabrir a conversa se a análise virar a fila principal.

**(4) Primeira mudança.** Três candidatas. *Pagar toda semana:* espera média de 7,5 para 3,5 dias; quatro dias a menos para todos; custo de mais dois lotes por mês; depende da fazenda municipal. *Lista de documentos com conferência na entrada:* atinge 40% dos casos e talvez a cauda; depende só do protocolo. *Parecer jurídico só em dúvida:* o maior potencial, até 9 dias no caso, e a mais delicada, porque muda a leitura de uma lei; pede parecer do próprio jurídico definindo o que é dúvida.

Recomendo as duas primeiras já e a terceira em trinta dias, com critério escrito. **Preço:** a fazenda trabalha mais, e o protocolo fica uns minutos mais lento por pessoa. **Medida:** prazo desde o primeiro protocolo, mediana e nove em cada dez, em todos os pedidos dos próximos 60 dias, mais o número de desistências, perguntado à associação. **Revisão:** se a mediana não cair ao menos três dias, a causa principal é outra.

**Outra resposta também se sustenta:** começar pelo jurídico, por ser a maior espera, e aceitar o risco político. É defensável se a pessoa mostrar que leu a lei e propuser quem responde pelos casos de dúvida. Não se sustenta comprar o sistema porque a prefeita precisa anunciar algo em dez dias.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Prazo | Usa 19 dias sem comentar | Vê a diferença entre média e mediana | Nota o relógio reiniciado e quem desistiu |
| Causas | "Burocracia" | Nomeia lote e ausência | Separa o que sabe do que precisa perguntar no jurídico |
| Empresa | Compra ou recusa por gosto | Usa o teto do ganho | Acrescenta o que a automação faria com a decisão sobre uma pessoa |
| Mudança | Lista de dez melhorias | Uma ou duas, com conta | Diz quem perde, quando mede e o que a faria desistir |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando uma equipe mapeia um processo andando, quanto do prazo ela atribui às causas certas, em comparação com o registro dos sistemas?

**Método.** Estudo em três ou quatro serviços com registro eletrônico. Em cada um, sorteie 20 casos encerrados. Uma dupla reconstrói os horários e as causas com as pessoas. Outra, sem contato com a primeira, extrai horários e causas dos registros. Compare caso a caso.

**Dado.** Diferença em horas por etapa; concordância sobre a causa, com o índice de [aula:operacional]; lista do que só um dos lados viu.

**Análise.** Mostre as diferenças em gráfico, por caso, antes de qualquer média. Uma diferença média zero pode esconder erros enormes para os dois lados.

**Ameaças à validade.** Nenhum dos lados é a verdade. A memória das pessoas favorece casos recentes, e casos encerrados excluem os abandonados. Serviços que aceitam participar tendem a ser os mais organizados.

**Ética.** Autorização da instituição e das pessoas, códigos no lugar de nomes, resultados por etapa e nunca por funcionário, com a promessa escrita antes da coleta.

# lembrar
## O que está em disputa hoje
**O mapa serve para tudo ou para uma coisa só?** Womack, Jones, Rother e Shook abriram o uso, e a técnica chegou a hospitais, escritórios e times de software. Smalley e o Project Production Institute pedem que ela volte ao fluxo de materiais e informações, para o qual foi criada [@ppi2018]. Os estudos em serviços dão razão aos dois. O que melhora com mais frequência é o tempo, que é o assunto original da ferramenta. O que ninguém conseguiu mostrar bem são os outros benefícios que lhe atribuem [@nowak2017].

**Toda espera é inimiga?** Quem administra a produção responde que a espera absorve variação, e que tirá-la sem cuidar da variação muda o problema de lugar. Quem estuda a Justiça lembra que parte dela é direito. Quem estuda a experiência das pessoas mostra que saber por que se espera muda o valor do serviço. A resposta desta aula é uma ordem de perguntas: por que se espera, quem é protegido, quem paga.

**O desenho ou a conversa?** Não encontramos, nesta busca, um estudo que separe o efeito do mapa do efeito de juntar em uma sala, por dois dias, gente que nunca tinha se reunido. A equipe do hospital fez as duas coisas ao mesmo tempo [@ford2012]. Se o mérito for da reunião, qualquer desenho serviria. Se for do desenho, a reunião sem ele falharia. A dúvida importa para quem vai gastar dinheiro com um programa de mapeamento.

## Três perguntas abertas e como investigar cada uma
::: aberto O ganho dura?
**Por que está aberta:** os estudos reunidos por Nowak e colegas comparam antes e depois, e a revisão pede métodos melhores e atenção ao contexto [@nowak2017].
**Método:** série temporal com pelo menos doze meses antes e vinte e quatro depois, em serviços que mudaram em datas diferentes.
**Dado:** prazo de todos os casos, com o relógio de quem pediu, e registro das outras mudanças do período.
**Ameaça:** a definição de começo e fim muda no caminho, às vezes por causa do próprio mapa.
**O que mudaria a conclusão:** se o prazo voltar ao nível antigo quando a pessoa que liderou sai, o efeito é dela, e não do método.
:::

::: aberto Dá para achar a causa da espera sem perguntar a ninguém?
**Por que está aberta:** o método de Lashkevich e colegas acerta as causas em dados simulados, com alguns alarmes falsos, e reúne em "externas" tudo o que o registro não explica [@lashkevich2022, p. 10-12].
**Método:** aplicar o método a registros reais e, sem mostrar o resultado, entrevistar quem trabalhou em uma amostra das esperas.
**Dado:** causa apontada pelo programa e causa contada pela pessoa, para o mesmo vão.
**Ameaça:** a pessoa pode não lembrar, ou proteger um colega.
**O que mudaria a conclusão:** se a maior parte das horas cair em "externas", o registro é um bom relógio e um mau detetive.
:::

::: aberto Mapa e registros juntos valem o que custam?
**Por que está aberta:** a revisão de Teriete e colegas encontrou sobretudo conceitos e casos, e propõe uma agenda de pesquisa [@teriete2026].
**Método:** em processos parecidos, sortear quais serão mapeados andando, quais por registro e quais dos dois modos, com o mesmo número de horas de trabalho.
**Dado:** esperas encontradas, mudanças feitas e prazo seis meses depois.
**Ameaça:** processos com bons registros são também os mais bem cuidados.
**O que mudaria a conclusão:** se o mapa andado levar a mais mudanças feitas, mesmo achando menos esperas, a vantagem está em convencer, e não em medir.
:::

## Leve isto para a segunda-feira
Cinco perguntas para a próxima vez em que alguém disser que um processo é lento:

1. Do pedido de quem até a entrega a quem, e contando desde quando?
2. Qual é a maior espera de um caso real, e quem estava dos dois lados dela?
3. Ela existe por lote, fila, prioridade, ausência, algo de fora ou obrigação?
4. A mudança proposta cuida de quantas horas, no máximo?
5. Como estaria o prazo se não fizéssemos nada?

**Quando não usar.** Se o prazo já é bom e o problema é erro, investigue o erro. Se cada caso é único, acompanhe a idade dos pedidos abertos. E se alguém pedir o mapa para descobrir quem é lento, recuse. Depois da primeira pessoa exposta, os horários deixam de ser verdadeiros, e o mapa perde a única coisa que tinha para oferecer.
