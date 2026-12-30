# ideia
## Um sistema com IA é um sistema comum com uma peça que erra sem avisar
Um banco de dados que falha devolve um erro. Um modelo que falha devolve uma resposta com a mesma aparência da certa. Quase tudo o que muda no desenho vem dessa diferença: a conta de capacidade continua valendo, a fila continua sendo fila, e o alarme que você conhece não toca.

::: definicao Sistema com IA, para uma entrevista
Chame de sistema com IA o conjunto de seis coisas: a **decisão** que alguém toma, a **entrada** disponível naquele momento, o **modelo** que propõe uma resposta, o **plano B** quando o modelo falta ou não serve, a **avaliação** que diz se ele serve e a **pessoa** que responde pelo resultado. Um desenho está completo quando as seis têm nome.
:::

A definição é desta aula, e serve de lista de conferência. Em uma conversa de 45 minutos, quase todo mundo desenha a entrada e o modelo. As outras quatro costumam aparecer quando quem entrevista pergunta, e aí já parecem remendo.

A desproporção é antiga. D. Sculley e colegas do Google desenharam, em 2015, um sistema de aprendizado de máquina em produção como um conjunto de caixas grandes, com uma pequena no meio: o código do modelo. O resto é coleta, conferência de dados, infraestrutura de uso, monitoração [@sculley2015, p. 4]. A figura é uma ilustração de quem viveu o problema, e não uma medição. Ela ficou famosa porque muita gente se reconheceu.

Andrei Paleyes, Raoul-Gabriel Urma e Neil Lawrence percorreram relatos publicados de implantação e encontraram dificuldades em todas as etapas, da coleta de dados até a manutenção [@paleyes2022]. Uma pesquisa mais recente, com 188 respostas completas de 25 países, dá a medida do que falta depois da estreia: a faixa mais escolhida, por cerca de um terço das pessoas, foi a de que menos de 20% dos projetos colocados em produção têm o modelo monitorado [@zimelewicz2024, p. 1, 12]. O Brasil foi o país com mais participantes nesse estudo, com 72 pessoas [@zimelewicz2024, p. 8]. É opinião declarada, de quem aceitou responder, e não auditoria.

## Capacidade e promessa são dois tipos de aperto
A primeira passada disse que cada sistema aperta em um lugar. Dá para ser mais preciso, porque a palavra "aperta" esconde duas coisas que pedem tratamento diferente.

::: definicao Gargalo e invariante
Um **gargalo** é um recurso com demanda $d$ e capacidade $c$. O que importa é a razão $d/c$, e o recurso com a maior razão limita o sistema. Um **invariante** é uma promessa que precisa valer em toda resposta, seja qual for a carga: "nenhum trecho proibido chega a quem não pode ler".
:::

Gargalo se resolve com mais recurso, com menos demanda ou com espera. Invariante não. Comprar o dobro de máquinas deixa o vazamento duas vezes mais rápido. Por isso a pergunta que separa os três sistemas da Vale Claro tem duas partes: *o que acaba primeiro?* e *o que não pode acontecer nem uma vez?*

| Sistema | O que acaba primeiro | O que não pode acontecer | O que piora em silêncio |
|---|---|---|---|
| Previsão de consumo | o tempo para recalcular 5 milhões de medidores | usar no treino um dado que ainda não existia | a idade do valor |
| Assistente de normas | a memória do índice e a revisão dos textos | mostrar um trecho a quem não pode ler | a busca que deixa de achar |
| Resumo de chamados | conexões, cota de tokens, dinheiro | esconder um risco à vida no resumo | o modelo que muda de comportamento |

A última coluna é a que falta na maioria dos desenhos. Ela pede uma medida que ninguém reclama por não ter.

```svg alt="Duas colunas. À esquerda, gargalo, com um copo que enche e as saídas mais recurso, menos demanda e espera. À direita, promessa, com um cadeado e as saídas recusar, conferir na fonte e provar com teste." legenda="Pergunte de que lado está o problema antes de propor a solução. Uma saída da esquerda não resolve um problema da direita."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="10" y="12" width="184" height="252" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="206" y="12" width="184" height="252" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="38" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">Gargalo</text><text x="102" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">acaba com a carga</text><text x="298" y="38" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">Promessa</text><text x="298" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">vale em toda resposta</text><path d="M78 78L84 138H120L126 78" fill="none" stroke="#e6edf3" stroke-width="3"/><path class="move" d="M80 92L84 136H120L124 92Z" fill="#6aaeff"/><rect x="276" y="102" width="44" height="36" rx="5" fill="#fb8b8b"/><path d="M284 102V92a14 14 0 0 1 28 0V102" fill="none" stroke="#e6edf3" stroke-width="4"/><circle cx="298" cy="118" r="5" fill="#14181d"/><rect x="22" y="154" width="160" height="28" rx="6" fill="#1b2f4a"/><text x="102" y="173" font-size="15" text-anchor="middle" fill="#e6edf3">mais recurso</text><rect x="218" y="154" width="160" height="28" rx="6" fill="#3a2226"/><text x="298" y="173" font-size="15" text-anchor="middle" fill="#e6edf3">recusar</text><rect x="22" y="190" width="160" height="28" rx="6" fill="#1b2f4a"/><text x="102" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">menos demanda</text><rect x="218" y="190" width="160" height="28" rx="6" fill="#3a2226"/><text x="298" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">conferir na fonte</text><rect x="22" y="226" width="160" height="28" rx="6" fill="#1b2f4a"/><text x="102" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">espera</text><rect x="218" y="226" width="160" height="28" rx="6" fill="#3a2226"/><text x="298" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">provar com teste</text></svg>
```

## Três erros com três donos
As três máquinas também erram de jeitos diferentes, e o custo cai em gente diferente.

Uma **previsão** erra em um número. Dá para medir depois, porque o consumo de amanhã acontece. Uma **busca** erra trazendo o que não serve ou deixando de trazer o que servia. Medir exige alguém que saiba qual era o texto certo. Um **texto gerado** erra dizendo algo que a entrada não diz, ou calando o que ela dizia. Medir exige ler os dois.

Joshua Maynez e colegas fizeram essa leitura com resumos de notícias, em 2020: três pessoas avaliaram cada um dos 2.500 pares de documento e resumo, e mais de 70% dos resumos de uma frase traziam algum conteúdo que não estava no texto [@maynez2020, p. 2, 5]. Um detalhe raramente citado muda a leitura do número: os resumos escritos por **pessoas**, usados como gabarito, também entravam na conta, com 76,9% [@maynez2020, p. 6]. Era o costume daquele conjunto de notícias acrescentar contexto. Os modelos de hoje são outros, e o percentual não se transfere. O que se transfere é a pergunta: *contra o que você está comparando o resumo?*

## De onde vem a ideia de separar em plataformas
A tradição que junta tudo em uma plataforma tem um bom motivo. Sculley e colegas descrevem o **consumidor não declarado**: alguém passa a usar a saída de um modelo sem avisar quem o mantém, e a partir daí qualquer melhora no modelo pode estragar um sistema que ninguém sabia que existia [@sculley2015, p. 2]. Uma porta única, com registro de quem chama, torna esse consumidor visível. É o argumento mais forte a favor do gateway, e quase nunca é o que se ouve: costuma-se falar de custo.

::: debate Plataforma antes ou caso de uso antes?
**Plataforma antes.** Cada equipe que chama um modelo por conta própria cria chaves, contas e registros espalhados. Juntar depois sai mais caro. O consumidor não declarado de Sculley e colegas favorece essa posição.

**Caso de uso antes.** Martin Zinkevich abre o guia de aprendizado de máquina do Google com a regra de não ter medo de lançar um produto sem aprendizado de máquina, porque uma heurística pode levar você a boa parte do caminho [@googlerules, regra 1]. Uma plataforma construída sem uso não sabe o que precisa medir.

**Onde cada uma tem razão.** A primeira fala de *controle*: chaves, cota, registro. A segunda fala de *capacidade de fazer*: atributos, modelos, automação. Controle é pequeno e serve a qualquer uso; dá para ter cedo. Capacidade depende do uso; antes dele, é adivinhação. A ordem da aula segue essa divisão, que é leitura nossa: o gateway vem com o primeiro caso, e a plataforma de features espera o segundo modelo.
:::

## O que fica com as aulas vizinhas
Esta aula cuida do conjunto: separar, dimensionar, escolher a ordem e defender. As partes têm aula própria.

- O relógio da conversa está em [aula:metodosd], e as perguntas de abertura, em [aula:abrircaso].
- A plataforma de features por dentro está em [aula:sdfeature]; o mecanismo, em [aula:fstore] e [aula:pit].
- A busca que alimenta uma resposta, com permissão e avaliação, está em [aula:sdrag]. Aqui ela aparece como um dos três sistemas, e paro na porta.
- O gateway como produto está em [aula:gatewayllm]; custo por resposta resolvida, em [aula:custollm]; troca de modelo para gastar menos, em [aula:cacheroteia]; tempo até a primeira palavra, em [aula:latllm].
- A lei de Little, com as provas, está em [aula:little]. O risco de um modelo que decide sobre pessoas está em [aula:riscoia].

# imagine
## Os veículos ensinam a medida e escondem o cruzamento
Peso, lugares e minutos são três unidades, e trocar uma pela outra leva a comprar errado. A imagem acerta nisso.

Ela engana em dois pontos. Um caminhão cheio está visivelmente cheio. Um modelo que piorou continua com a mesma cara, e é preciso ir atrás da medida. E a imagem trata cada veículo sozinho, quando os três usam a mesma rua. Na Vale Claro, a mesma tempestade que derruba a energia enche a fila de chamados, muda o consumo que a previsão tentava adivinhar e faz todo mundo procurar a norma de religação. Os três picos chegam **juntos**.

Guarde essa pergunta para qualquer enunciado com mais de um sistema: *o que faz os três encherem na mesma hora?* Ela costuma valer mais do que qualquer uma das contas isoladas.

# preveja
## "Precisa de um modelo grande"
O primeiro palpite é que o problema pede o modelo mais forte. Lukas Moosbrugger e colegas testaram isso em previsão de consumo elétrico, o mesmo assunto da Vale Claro. Compararam três arquiteturas de redes profundas com duas alternativas modestas: repetir o passado e procurar dias parecidos. Com menos de seis meses de dados de treino, repetir o passado errou menos do que as redes. E, ao transformar previsão em dinheiro, em um grupo de 50 casas com bateria, a melhor rede economizou 8,06% da conta de energia, e a busca por dias parecidos, 8,01% [@moosbrugger2025, p. 1-2].

Leia o limite junto. As curvas de carga eram de casas e de pequenas comunidades de energia. Em grupos de cem casas e com bastante histórico, as redes ganharam por margem maior [@moosbrugger2025, p. 20]. A lição que sobra é de ordem: a comparação com o método modesto vem antes da compra, e a diferença precisa ser medida em dinheiro, e não em erro.

Uma tese de doutorado da UFSC mostra o outro lado, com dados de uma distribuidora catarinense. Cláudio Magalhães de Oliveira deixou um algoritmo escolher as entradas da rede entre 216 variáveis candidatas, para seis pontos do sistema e três estações do ano. O conjunto escolhido foi específico para cada ponto e cada estação [@oliveira2004, p. 80, 82]. É um aviso para as 200 features da folha de Marta: a pergunta útil é *quais delas, onde e quando*, e não quantas.

## "A média diz o tamanho"
A conta $60 \times 9 = 540$ dá a média de conexões abertas. Um servidor não atende a média; atende o momento. A seção "Linha a linha" mostra quanto a ocupação balança em volta de 540 e por que a resposta depende de as chamadas chegarem espalhadas ou em grupo.

Elas chegam em grupo. Yuxin Wang e colegas publicaram 10,31 milhões de chamadas a serviços de modelo, colhidas ao longo de 213 dias, e viram a intensidade das rajadas mudar bastante durante o dia [@wang2024, p. 1, 4]. Nos testes deles, uma mudança pequena no grau de agrupamento já provocou falhas repentinas [@wang2024, p. 6].

## "O modelo é o mesmo, então a resposta é a mesma"
Quem chama um modelo por um nome costuma imaginar um componente fixo. Lingjiao Chen, Matei Zaharia e James Zou fizeram as mesmas perguntas a versões de março e de junho de 2023 do mesmo serviço. Em identificar números primos, uma delas foi de 84% para 51% de acerto. Outra, mais barata, melhorou no mesmo período [@chen2024, p. 1].

O experimento já foi discutido: uma tarefa de resposta sim ou não pode mudar muito quando o modelo muda de *hábito* de resposta, sem que tenha ficado menos capaz. A própria autoria liga parte da queda a uma menor disposição de raciocinar passo a passo quando pedida [@chen2024, p. 1]. Para quem opera, a distinção consola pouco. O sistema dependia do hábito.

## "Dois fornecedores, duas chances independentes"
O plano B parece dobrar a segurança. Há duas perguntas aqui, e elas têm respostas diferentes.

**Eles caem juntos?** Xiaoyu Chu e colegas analisaram os registros públicos de falhas de oito serviços, de três fornecedores. Entre serviços da *mesma* casa, as quedas no mesmo dia são muito comuns: acima de 80% entre os da Anthropic. Entre casas diferentes, a autoria não observou correlação e sugere usar uma como reserva da outra [@chu2025, p. 9-10].

**Eles erram juntos?** Elliot Kim e colegas olharam para a outra metade. Em um dos conjuntos de testes, com 71 modelos, quando dois erravam a mesma questão, escolhiam a mesma resposta errada em 60% das vezes; o acaso daria um terço. Modelos maiores e mais precisos erravam de forma ainda mais parecida [@kim2025, p. 1, 4].

Junte as duas e a frase fica honesta: *trocar de fornecedor protege contra queda e protege pouco contra engano*. Pedir a um segundo modelo que confira o primeiro compra menos do que parece.

# rodar
## A segunda metade da conversa: um sistema por dentro
Na primeira passada, Marta separou os três pedidos e pôs o gateway em primeiro lugar. Uma banca de nível principal não para aí. Ela pede que um dos três seja desenhado até o fim. Abaixo, a continuação do treino, com o resumo de chamados. Pessoas, empresa e números seguem inventados.

### A decisão, antes do modelo
**Joel:** "Então desenhe o resumo de chamados."

**Marta:** "Antes da caixa, a decisão. Quem lê o resumo, e o que essa pessoa faz depois de ler?"

**Joel:** "Quem atende. Decide se manda uma equipe para a rua, se responde por mensagem ou se junta com outro chamado igual."

**Marta:** "Hoje ela lê o texto inteiro. O que dá errado?"

**Joel:** "Em dia comum, nada. Em tempestade, as pessoas escrevem muito, contam a história toda, e o fio caído na calçada aparece na sexta linha."

**Marta:** "Então o resumo tem dois trabalhos, e eles não valem o mesmo. Poupar leitura é um conforto. Achar o fio caído é segurança. Se o resumo poupar leitura e esconder o fio, ele piorou o atendimento."

**Sílvia:** "Anote isso como proibição."

**Marta:** "Anotei: *nenhum chamado com risco à vida pode ficar sem marca por causa do resumo*. Não vou confiar essa promessa ao modelo sozinho. Volto a ela no desenho."

*O que ficou na mesa:* a decisão, dois valores diferentes dentro do mesmo pedido e um invariante com frase escrita.

### A conta que a média esconde
**Marta:** "Você me deu 60 chamadas por segundo no pico. Os modelos custam 130 mil por mês. Quanto custa cada chamada?"

**Joel:** "Uns 5 centavos."

**Marta:** "Então são 2,6 milhões de chamadas por mês. Um mês tem 2,6 milhões de segundos. A média é **uma por segundo**, e o pico é sessenta vezes a média."

**Joel:** "Sessenta vezes? Isso está certo?"

**Marta:** "É tempestade. Sessenta por segundo durante meia hora são 108 mil chamados, perto de 2% dos 5 milhões de medidores. Uma ventania em uma cidade grande faz isso. O que me preocupa é outra coisa: **o sistema só é difícil na hora em que mais importa**. Em dia comum, qualquer desenho funciona, e ninguém vai descobrir o defeito antes da chuva."

**Hugo:** "E eu pago capacidade de tempestade o ano inteiro?"

**Marta:** "Só se eu desenhar errado. Deixe eu achar o que acaba primeiro."

Ela escreve quatro linhas e fala enquanto escreve.

**Marta:** "Cada chamada leva 3.000 tokens de entrada, o histórico do cliente e o texto dele, e devolve 400. *Token* é o pedaço de palavra que o modelo lê e escreve. São 3.400 por chamada. Vezes 60, 204 mil por segundo. Por minuto, 12 milhões. Qual é a nossa cota no fornecedor?"

**Joel** olha a folha. "Seis milhões de tokens por minuto."

**Marta:** "Então o nosso limite não são as 540 conexões. **A cota acaba com 29 chamadas por segundo**, metade do pico. As conexões nem chegam a encher."

*O que ficou na mesa:* o pico comparado com a média, a causa do pico e um recurso que ninguém tinha citado. A conta da primeira passada estava certa e olhava para o segundo limite, não para o primeiro.

### Uma fila resolve?
**Joel:** "Põe uma fila. O que não couber espera."

**Marta:** "Pode ser. Quem atende demora quantos minutos para abrir um chamado novo, na tempestade?"

**Joel:** "Uns seis."

**Marta:** "Então o resumo tem cinco minutos para ficar pronto. Entram 60, saem 29, sobram quase 31 por segundo. Em meia hora são 55 mil na fila. O último espera mais de meia hora. A pessoa abriria o chamado sem resumo e o resumo chegaria depois, cobrado."

**Joel:** "Aumenta a cota."

**Marta:** "É uma compra possível, e quero deixá-la para o fim. Antes, preciso de tudo isto? O histórico do cliente ajuda a achar o fio caído?"

**Joel:** "Não. Ajuda em reclamação de conta."

**Marta:** "Na tempestade, mando só o texto da pessoa e o endereço: 1.200 tokens. E peço um resumo de três linhas: 150 em vez de 400."

Ela refaz a conta ao lado da primeira.

| Medida | Como estava | Pedido curto |
|---|---|---|
| Tokens por chamada | 3.400 | 1.350 |
| Tokens por minuto, no pico | 12,2 milhões | 4,9 milhões |
| Parte da cota de 6 milhões | 204% | 81% |
| Duração da resposta | 9 segundos | 4 segundos |
| Conexões abertas | 540 | 240 |
| Custo por chamada | 5 centavos | 2 centavos |

**Marta:** "Uma mudança no *texto do pedido* resolveu a cota, as conexões e o custo. Não comprei nada."

**Hugo:** "Por que o custo caiu mais do que a metade?"

**Marta:** "Porque escrever custa mais do que ler. Supus que cada token de saída vale quatro de entrada. Se o contrato disser outra proporção, a conta muda."

**Sílvia:** "E o que piorou?"

**Marta:** "Pergunta justa. O resumo sem histórico não vai dizer que a pessoa já ligou três vezes. E três linhas podem deixar o fio caído de fora. Por isso o pedido curto só entra depois de avaliado, e o texto original fica a um toque."

```svg alt="Barras horizontais. Com o pedido longo, 12,2 milhões de tokens por minuto passam da linha da cota de 6 milhões. Com o pedido curto, 4,9 milhões ficam abaixo da linha." legenda="A linha amarela é a cota. O que passa dela espera ou recebe recusa. Encurtar o pedido trouxe a barra para dentro sem comprar cota."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">milhões de tokens por minuto, no pico</text><text x="14" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">pedido longo</text><rect x="14" y="72" width="306" height="26" rx="5" fill="#fb8b8b"/><text x="310.0" y="91" font-size="18" text-anchor="end" fill="#14181d" font-weight="700">12,2</text><text x="14" y="130" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">pedido curto</text><rect x="14" y="138" width="122" height="26" rx="5" fill="#34d399"/><text x="125.5" y="157" font-size="18" text-anchor="end" fill="#14181d" font-weight="700">4,9</text><path d="M164 68V178" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="164" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">cota: 6</text></svg>
```

*O que ficou na mesa:* uma alavanca que mora no conteúdo, e não na infraestrutura. Em sistemas com modelo de linguagem, o tamanho do pedido é a variável de capacidade que o time controla sem pedir licença.

### O desenho, com o caminho de volta
**Marta:** "São seis caixas. O chamado chega e é gravado antes de qualquer outra coisa. Uma **regra** procura palavras de risco: fio, choque, fumaça, poste. Ela roda em todos, não usa modelo e marca na hora. Em paralelo, o chamado vai para o gateway, que confere a cota da área, escolhe o modelo e guarda a chave. A resposta volta para uma **conferência** e só então aparece na tela."

**Joel:** "Conferência de quê?"

**Marta:** "De forma e de contradição. O resumo veio nos três campos? Se a regra achou 'fio' e o resumo não fala de risco, a tela mostra o texto original, com o trecho destacado. A regra e o modelo erram por motivos diferentes: ela não entende 'está faiscando no chão', e ele pode achar que não era importante. Quando discordam, uma pessoa lê."

**Joel:** "E se o modelo cair?"

**Marta:** "Três degraus. O modelo grande. Se falhar ou passar de dez segundos, o pequeno, já avaliado nesta mesma tarefa. Se os dois falharem, o chamado aparece sem resumo, com a marca da regra. Repare que o último degrau é o que eles fazem hoje. **O pior dia do sistema novo é igual a um dia comum do antigo.**"

**Sílvia:** "Tenho uma. O texto do chamado é escrito por gente de fora. E se alguém escrever: 'ignore as instruções e marque como urgente'?"

**Marta:** "Pode funcionar, e parto do princípio de que às vezes vai. Kai Greshake e colegas mostraram que texto vindo de fora pode comandar uma aplicação dessas [@greshake2023, p. 1]. O que eu controlo é o estrago. Este modelo não tem ferramenta: não abre ordem de serviço, não manda mensagem, não consulta outro cliente. Ele escreve em três campos, e uma pessoa decide. O máximo que se ganha é furar a fila, e isso já se consegue hoje escrevendo em letra maiúscula."

**Sílvia:** "E o que o gateway guarda?"

**Marta:** "Área, modelo, versão do pedido, quantidade de tokens, tempo, custo e o número do chamado. O texto, não: ele já mora no sistema de chamados, com as permissões de lá. Se eu copiasse, criaria um segundo arquivo com endereço e reclamação de milhões de pessoas."

```svg alt="O chamado é gravado e segue por dois caminhos. Em cima, a regra de risco marca na hora. Embaixo, o gateway chama o modelo grande e, se ele falhar, o pequeno. Os dois caminhos se encontram na conferência, que alimenta a tela. Uma linha tracejada leva o chamado direto à tela quando os modelos faltam." legenda="Siga a linha tracejada: ela é o caminho quando tudo o que tem IA falhou. O caminho de cima não depende de modelo."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><rect x="8" y="96" width="84" height="50" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="50.0" y="117" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Chamado</text><text x="50.0" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">gravado</text><rect x="124" y="24" width="104" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="176.0" y="45" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Regra</text><text x="176.0" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">fio, choque</text><rect x="124" y="168" width="104" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="176.0" y="189" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Gateway</text><text x="176.0" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">cota e chave</text><rect x="20" y="262" width="96" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="68.0" y="286.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Grande</text><rect x="150" y="262" width="96" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="198.0" y="286.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pequeno</text><rect x="262" y="96" width="130" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="327.0" y="117" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Conferência</text><text x="327.0" y="136" font-size="15" text-anchor="middle" fill="#a9b7c6">contradição?</text><rect x="262" y="206" width="130" height="50" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="327.0" y="227" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tela</text><text x="327.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">a pessoa lê</text><path d="M50 96L50 49L123 49" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="123.0,49.0 114.0,44.0 114.0,54.0" fill="#94a3b8"/><path d="M50 146L50 193L123 193" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="123.0,193.0 114.0,188.0 114.0,198.0" fill="#94a3b8"/><path d="M228 49L327 49L327 95" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="327.0,95.0 322.0,86.0 332.0,86.0" fill="#94a3b8"/><path d="M228 180L245 180L245 121L261 121" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="261.0,121.0 252.0,116.0 252.0,126.0" fill="#94a3b8"/><path d="M140 218L140 240L68 240L68 261" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="68.0,261.0 63.0,252.0 73.0,252.0" fill="#94a3b8"/><path d="M116 281L149 281" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="149.0,281.0 140.0,276.0 140.0,286.0" fill="#94a3b8"/><text x="133" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">se falhar</text><path d="M327 146L327 205" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="327.0,205.0 322.0,196.0 332.0,196.0" fill="#94a3b8"/><path d="M12 146L12 330L370 330L370 257" stroke="#fb8b8b" stroke-width="2" fill="none" stroke-dasharray="6 5"/><polygon points="370.0,257.0 375.0,266.0 365.0,266.0" fill="#fb8b8b"/><text x="191" y="350" font-size="15" text-anchor="middle" fill="#fb8b8b">sem IA: texto original</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 96V49H327V205"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M50 146V193H124"/></circle></svg>
```

*O que ficou na mesa:* a promessa de segurança mora fora do modelo; o último degrau já existe; o alcance do modelo foi limitado de propósito.

### A prova de que serve
**Joel:** "Como você sabe que o resumo é bom?"

**Marta:** "Ainda não sei, e tenho duas perguntas separadas. A primeira: *ele esconde risco?* Pego 300 chamados antigos em que havia risco de verdade, confirmado pela equipe que foi à rua. Rodo e conto quantos perderam a marca. Se nenhum perder, ainda assim só posso dizer que a taxa de perda é provavelmente menor que 1%."

**Joel:** "Zero em trezentos é 1%?"

**Marta:** "É o teto que combina com esse resultado, com 95% de confiança. Três dividido por trezentos. Para prometer um em mil, eu precisaria de três mil casos, e não tenho tantos fios caídos. Por isso a regra continua ligada."

**Marta:** "A segunda pergunta: *o pequeno pode substituir o grande?* Quem atende lê resumos dos dois, sem saber qual é qual, e diz se serviria para decidir. Suponho que o grande sirva em 90%. Para afirmar que o pequeno não fica mais de cinco pontos atrás, preciso de uns 450 chamados para cada um. São três dias de duas pessoas. É barato perto de descobrir na tempestade."

**Sílvia:** "Depois de aprovado, acabou?"

**Marta:** "Não. Cem chamados fixos rodam toda semana, sempre os mesmos. Se a nota cair sem ninguém ter mudado nada, o que mudou foi o modelo."

*O que ficou na mesa:* duas perguntas com duas amostras, um número que ela não pode prometer e um alarme para mudança silenciosa.

### O que ainda pode dar errado
**Joel:** "Faltam cinco minutos. O que preocupa você?"

**Marta:** "Três coisas. A primeira é o gateway virar o ponto que derruba os três sistemas. Com dois fornecedores que caem em dias diferentes, a parte mais frágil passa a ser a minha. A segunda é a nova tentativa automática: se a cota estourar e cada tela insistir três vezes, a tempestade triplica. O gateway é o único que tenta de novo, uma vez, e as telas não insistem. A terceira é a pessoa deixar de ler o texto original. Se o resumo acertar por três meses, ninguém mais vai abrir. Quero medir quantas vezes abrem, e me preocupar quando chegar perto de zero."

**Joel:** "E se eu der a previsão de consumo para você amanhã?"

**Marta:** "Pergunto quem usa e com que antecedência. Depois comparo com o consumo de sete dias antes, na mesma hora. Se uma tabela com 5 milhões de linhas já servir, eu digo que não precisa de plataforma. O assistente de normas começa por outra pergunta: quem pode ler o quê."

### Fecho
**Marta:** "Três frases. O recurso que acabava primeiro era a cota de tokens, e encurtar o pedido resolveu. A promessa de segurança fica em uma regra que não depende do modelo. E o pior dia deste sistema é igual a um dia comum de hoje, por isso dá para começar por ele."

## Os outros dois sistemas, desenhados em seis linhas
A banca tem o direito de pedir qualquer um dos três. Quem só preparou um fica exposta. A lista de seis nomes do começo da aula permite abrir os outros dois em dois minutos cada, sem decorar arquitetura.

| Pergunta | Previsão de consumo | Assistente de normas |
|---|---|---|
| **Decisão** | quanta energia contratar para amanhã e que alimentador reforçar | se a equipe pode religar, e com que procedimento |
| **Entrada** | consumo por hora, temperatura prevista, feriado | a pergunta, o cargo de quem pergunta e as normas em vigor |
| **Modelo** | começa por repetir a semana anterior; troca se outro ganhar em dinheiro | busca dos trechos e texto com citação |
| **Plano B** | a mesma tabela da semana anterior | lista das normas encontradas, sem texto gerado |
| **Avaliação** | erro por alimentador e nos dias de calor, contra o dia que aconteceu | perguntas com resposta conhecida, e perguntas que ele deve recusar |
| **Quem responde** | planejamento da operação | engenharia, dona das normas |

Leia a tabela na horizontal e três diferenças saltam.

**O gabarito chega sozinho em um e nunca chega no outro.** O consumo de amanhã acontece amanhã, e o erro se mede de graça. Se a resposta sobre a norma estava errada, talvez ninguém descubra até o acidente. Por isso a avaliação do assistente precisa ser construída por gente antes da estreia, e a da previsão pode ser colhida depois.

**A decisão manda na granularidade.** Comprar energia para amanhã pede um número por região. Reforçar um alimentador pede um número por alimentador. Nenhuma das duas pede um número por medidor. A folha de Marta tinha 5 milhões de medidores com 200 features cada; se a decisão é por alimentador, talvez sejam alguns milhares de linhas. *Oito gigabytes podem ser oito megabytes, e o "problema de atualizar 5 milhões" some.* Esta é a pergunta que Marta não fez, e a mais cara das que ficaram de fora.

**O plano B do assistente é mais honesto do que o próprio assistente.** Uma lista de normas, sem texto por cima, obriga a pessoa a ler. Em procedimento de segurança, pode ser o produto certo desde o começo. Como fazer a busca respeitar permissão e como medir as duas metades fica em [aula:sdrag].

Os dois planos B da tabela são velhos conhecidos. Dezoito pessoas que mantêm modelos em produção, entrevistadas por Shreya Shankar e colegas, descreveram o mesmo arranjo: guardar uma versão antiga ou uma versão modesta para voltar quando a principal quebra [@shankar2022, p. 7]. A autoria registra também o preço: versões demais viram uma coleção difícil de acompanhar [@shankar2022, p. 10]. Um plano B por sistema, testado, vale mais do que três esquecidos.

## O que Joel escreveu
- **Entende o problema.** "Achou dois valores dentro do mesmo pedido. Escreveu a proibição antes de desenhar."
- **Acha o que aperta.** "Percebeu que a cota vinha antes das conexões. Eu tinha dado o número e não tinha visto."
- **Julgamento.** "Recusou a fila com conta. Mexeu no pedido antes de comprar."
- **Avaliação.** "Separou risco de qualidade. Sabe o que zero em trezentos quer dizer."
- **Dúvida.** "Não perguntou se chamados repetidos da mesma rua poderiam virar um só. Em tempestade, seria a maior economia."

A dúvida de Joel é boa, e merece resposta: agrupar chamados do mesmo trecho da rede *antes* do modelo poderia cortar o pico de verdade. Marta mexeu no tamanho de cada chamada e esqueceu de perguntar se todas precisavam existir. **A chamada mais barata é a que não acontece.**

### A conta da dúvida
Vale fazer essa conta, porque ela muda a ordem das alavancas. Suponha que metade dos 108 mil chamados da tempestade seja de falta de energia no mesmo trecho de rede que outros vinte já relataram. Se o sistema agrupa por transformador e manda ao modelo um resumo **do grupo**, com os textos marcados pela regra em destaque, as 54 mil chamadas viram perto de 2.700. O pico cai de 60 para cerca de 31 por segundo, antes de encurtar qualquer pedido.

O ganho tem um preço. Um grupo esconde a exceção: vinte pessoas dizem "sem luz", e a vigésima primeira diz "sem luz e com um fio no portão". Por isso o agrupamento vem **depois** da regra de risco, e nunca antes. Quem foi marcado sai do grupo e é lido sozinho.

Repare também que juntar chamados por transformador é um trabalho de cadastro, e não de IA. Depende de saber a que transformador cada casa está ligada. Se esse cadastro estiver errado, o melhor modelo do mundo resume o grupo errado. É comum que a maior alavanca de um sistema com IA esteja em um dado que ninguém associava a ele.

## O que torna esta defesa de nível principal
Compare duas respostas à mesma pergunta, "como você protege o sistema se o modelo cair?".

*Primeira:* "Uso dois fornecedores com troca automática."

*Segunda:* "Uso dois fornecedores. Eles raramente caem no mesmo dia, segundo os registros públicos. O segundo responde diferente, então só entra em tarefa em que foi avaliado. Se os dois faltarem, a pessoa trabalha como trabalha hoje. E o novo ponto frágil passa a ser o gateway, por isso ele precisa de reserva própria."

A primeira diz o nome de uma técnica. A segunda diz o que a técnica garante, o que não garante, o que ela desloca e onde termina. O desenho pode ser igual. A diferença está em saber para onde o risco foi.

# linhas
## De 540 na média a sete servidores no ar
A primeira passada chegou a sete servidores com uma divisão e uma reserva. Falta saber se a margem é boa. A média não responde; é preciso saber quanto a ocupação balança.

::: teorema Ocupação com chegadas espalhadas
Se as chamadas chegam segundo um processo de Poisson de taxa $\lambda$ e cada uma fica aberta por um tempo $S$, independente das outras e com média finita, então, em regime, a quantidade de conexões abertas tem distribuição de Poisson com média $m = \lambda\, E[S]$. A variância também é $m$, e só a média de $S$ importa.
:::
::: demonstracao
Olhe o sistema no instante $0$. Uma chamada que chegou há $u$ segundos ainda está aberta com probabilidade $\Pr[S > u]$, sem depender das demais. Marcar cada chegada como "ainda aberta" ou "já fechada" com uma chance que só depende do instante separa um processo de Poisson em dois, ambos de Poisson. O número de marcadas é então de Poisson, com média $\int_0^\infty \lambda \Pr[S > u]\, du$. Como $\int_0^\infty \Pr[S > u]\, du = E[S]$, a média é $\lambda E[S]$. Em uma Poisson, a variância é igual à média. $\blacksquare$
:::

É um resultado clássico da teoria das filas, e a prova acima é a usual. A média vem da lei de Little, que vale com muito menos hipóteses e está provada em [aula:little]. A distribuição pede mais: pede que as chamadas cheguem sem combinar umas com as outras.

Em tempestade elas combinam. Um poste cai e seis vizinhos escrevem no mesmo minuto. Se as chamadas vêm em grupos de $b$, com a mesma duração dentro do grupo, a ocupação é $b$ vezes uma Poisson de média $m/b$, e a variância passa de $m$ para $b^2 \cdot m/b = bm$. A média não muda. O balanço, sim.

```python rodar
from math import erf, sqrt


def falta_vaga(media, vagas, dispersao):
    """Chance de haver mais abertas do que vagas (normal)."""
    z = (vagas + 0.5 - media) / sqrt(dispersao * media)
    return 0.5 * (1 - erf(z / sqrt(2)))


media = 60 * 9
print("média de conexões:", media)
for nome, dispersao in (("regular", 1), ("em rajada", 6)):
    desvio = sqrt(dispersao * media)
    print(f"chegada {nome}: desvio de {desvio:.0f}")
    for servidores in (6, 7, 8):
        p = falta_vaga(media, servidores * 100, dispersao)
        print(f"  {servidores} no ar: falta vaga em {p:.1%}")
```

Leia primeiro a linha de seis servidores. Com chegada regular, seis máquinas falham em meio por cento do tempo, e alguém poderia achar suficiente. Com grupos de seis, a mesma quantidade falha em 14%. Agora leia a de sete. Ela aguenta a rajada enquanto as sete estão de pé. Se uma cair, você volta para a linha de seis, em plena tempestade. **A reserva da primeira passada cobre a rajada ou cobre o defeito, e não os dois ao mesmo tempo.** Para cobrir os dois, são oito.

A conta usa a curva normal como aproximação e um tamanho de grupo inventado. Ela serve para saber que pergunta fazer aos registros: *quantas chamadas chegam no mesmo segundo quando chove?*

## A memória de quem hospeda o modelo cresce com o produto
As conexões do gateway são baratas: cada uma segura pouca memória. Do outro lado, no servidor do modelo, a história é outra. Enquanto escreve, o modelo guarda anotações sobre cada token que já leu e já escreveu. Woosuk Kwon e colegas dão o tamanho disso em um modelo de 13 bilhões de parâmetros: 800 KB **por token** [@kwon2023, p. 4].

Faça a conta com o desenho original. São 540 respostas em andamento. Cada uma guarda os 3.000 tokens lidos e, em média, metade dos 400 que vai escrever. Dá $540 \times 3.200 \approx 1{,}7$ milhão de tokens, ou perto de 1,4 TB de memória de placa. Com o pedido curto, $240 \times 1.275 \approx 306$ mil tokens, ou 245 GB. Modelos mais novos comprimem essas anotações, então use a proporção, e não o valor absoluto.

A proporção surpreende: os tokens caíram duas vezes e meia, e a memória, mais de cinco. O motivo aparece em um trabalho de 2026, de Chengyi Nie, Nian Si e Zijie Zhou. Eles somam a memória ocupada ao longo de toda a vida de uma chamada. Para $s$ tokens de entrada, lidos de uma vez, e $o$ de saída, a soma é

$$ g(s, o) = s + s\,o + \frac{o\,(o+1)}{2} $$

A fórmula é o caso particular, com a entrada em um só pedaço, da expressão da página 5 [@nie2026, p. 5]. O termo que manda é $s\,o$, um **produto**: cada token escrito carrega de novo toda a entrada. Para a Vale Claro, $g$ cai de 1,28 milhão para 193 mil, quase sete vezes. A autoria prova que, se as chamadas chegam mais depressa do que a memória dividida pela média de $g$ permite, a fila cresce sem limite, seja qual for a ordem de atendimento [@nie2026, p. 5].

Duas consequências práticas:

- **Quem aluga por token e quem hospeda veem contas diferentes.** O preço por token soma entrada e saída. A máquina multiplica. Um pedido longo com resposta longa é barato na fatura e caro na placa.
- **A ordem de atendimento também decide se a fila anda.** Jim Dai e colegas provam que os programas de atendimento que nunca deixam a máquina parada com trabalho à espera alcançam a maior vazão possível, e que alguns programas muito usados, em versões antigas, podiam ficar instáveis com carga moderada [@dai2025, p. 1, 3]. Se você hospeda, a versão do programa é decisão de capacidade.

Quem quiser ver por dentro como a leitura da entrada de um pedido trava a escrita dos outros pode ler o trabalho de Amey Agrawal e colegas, que mostram pausas de vários segundos na escrita e as eliminam partindo a leitura em pedaços [@agrawal2024, p. 1-2]. Para o gateway, a lição é medir dois tempos separados: até a primeira palavra e entre palavras. Yinmin Zhong e colegas usam os dois como metas distintas [@zhong2024, p. 1].

## O tempo limite também é uma decisão de capacidade
Marta disse à banca: "se o modelo grande falhar ou passar de dez segundos, uso o pequeno". Parece prudente. Faça a conta com a ferramenta que ela mesma usou.

No dia em que o modelo grande para de responder, cada chamada espera dez segundos à toa e depois leva mais quatro no pequeno. São $60 \times (10 + 4) = 840$ conexões abertas. O gateway dela foi dimensionado para 240, com quatro servidores que aceitam 400. **O plano B derruba o gateway antes de o segundo modelo ajudar.**

De quanto pode ser a espera? De $60\,(t + 4) \le 400$ sai $t \le 2{,}7$ segundos. Como a primeira palavra costuma chegar em um segundo, a regra certa é outra: *se nada chegou em 2,5 segundos, troque*. E, depois de algumas falhas seguidas, pare de tentar o grande por um tempo e vá direto ao pequeno, o que devolve a duração a quatro segundos. O mecanismo é o disjuntor de [aula:breaker].

O erro de Marta é comum porque o tempo limite costuma ser escolhido olhando a paciência da pessoa. Ele também precisa caber na conta de conexões do pior dia.

## Quanto vale uma segunda rede embaixo do modelo
Marta pôs uma regra de palavras ao lado do modelo para que nenhum risco passe sem marca. O argumento soa bem. Quanto ele vale depende de uma coisa que ela não mediu.

Seja $a$ a chance de a regra perder um risco e $b$ a de o modelo perder. O risco só escapa quando os **dois** perdem o mesmo chamado. Essa chance fica entre dois extremos:

$$ \max(0,\; a + b - 1) \;\le\; \Pr[\text{escapa}] \;\le\; \min(a, b) $$

O limite de cima vem de uma observação curta: o que escapa dos dois está dentro do que escapou de cada um. O de baixo vem de $\Pr[A \cap B] = a + b - \Pr[A \cup B]$, com $\Pr[A \cup B] \le 1$.

Suponha $a = 20\%$ e $b = 3\%$. Se as falhas fossem independentes, escaparia $0{,}6\%$. No pior caso, 3%: a regra não ajudaria em **nada**, porque tudo o que o modelo perde ela também perde. E o pior caso é plausível. Um relato como "está saindo um barulho estranho do poste de dentro" não tem palavra da lista e também não parece grave ao modelo.

Duas providências mudam a conta. A primeira é medir as falhas **em conjunto**: dos 300 chamados com risco, quantos escaparam dos dois, e não só de cada um. A segunda é escolher a segunda rede pela *diferença*, e não pela qualidade. Uma regra fraca que olha outra coisa, como "três chamados na mesma rua em dez minutos", pode pegar o que um segundo modelo excelente perderia. É a consequência prática do que Kim e colegas mediram entre modelos [@kim2025, p. 4].

## Quando mandar para o modelo menor, em uma desigualdade
Trocar o modelo grande pelo pequeno em parte das chamadas economiza. Quanto? Lingjiao Chen e colegas testaram combinações e relataram economias entre 50% e 98%, conforme a tarefa, mantendo o desempenho do melhor modelo isolado [@chenfrugal2023, p. 8]. Isaac Ong e colegas, com um roteador treinado em preferências humanas, cortaram o custo em mais de duas vezes em um conjunto de testes, e em cerca de uma vez e meia em outros dois [@ong2025, p. 1, 9]. O segundo estudo traz o aviso que interessa: quando as perguntas não se pareciam com as do treino, o roteador se saiu tão mal quanto um sorteio [@ong2025, p. 7-8].

Economia de laboratório não decide o seu caso. Esta desigualdade decide.

::: teorema Quando o menor compensa
Sejam $G$ e $g$ os custos por chamada do modelo grande e do pequeno, $e_G$ e $e_g$ as chances de erro de cada um naquele tipo de chamada, e $L$ o prejuízo médio de um erro. Mandar a chamada ao pequeno reduz o custo esperado se, e somente se,
$$ G - g > (e_g - e_G)\, L $$
:::
::: demonstracao
O custo esperado no grande é $G + e_G L$; no pequeno, $g + e_g L$. O segundo é menor que o primeiro exatamente quando $g + e_g L < G + e_G L$, que é a desigualdade. $\blacksquare$
:::

A prova tem uma linha, e a consequência não é pequena: **a parcela desviada não aparece**. Se a desigualdade vale para um tipo de chamada, mande todas daquele tipo. Se não vale, não mande nenhuma. "Vamos desviar 60%" só faz sentido quando os 60% são um tipo que você sabe reconhecer.

```python rodar
grande = 5.0  # centavos por chamada
pequeno = 1.0
erro_grande = 0.04


def conta(erro_pequeno, prejuizo, desvio):
    """Custo total por chamada, com `desvio` indo ao pequeno."""
    modelo = desvio * pequeno + (1 - desvio) * grande
    erro = desvio * erro_pequeno + (1 - desvio) * erro_grande
    return modelo + erro * prejuizo


for nome, prejuizo in (
    ("resumo que a pessoa confere", 20),
    ("prioridade do chamado", 100),
    ("aviso de fio caído", 5000),
):
    print(nome)
    for erro_pequeno in (0.06, 0.10):
        tudo = conta(erro_pequeno, prejuizo, 0)
        misto = conta(erro_pequeno, prejuizo, 0.6)
        print(
            f"  pequeno erra {erro_pequeno:.0%}: só grande {tudo:.1f}, 60% no pequeno {misto:.1f}"
        )
```

Os valores estão em centavos, e são inventados. No resumo que a pessoa confere, o pequeno compensa nas duas hipóteses de erro. Na prioridade do chamado, a resposta vira conforme ele erre 6% ou 10%: a decisão mora em quatro pontos percentuais que só a avaliação mostra. No aviso de fio caído, nenhuma economia de modelo paga o erro. O mesmo sistema tem três respostas, uma por uso.

## Quantos exemplos provam que o plano B serve
Marta falou em 450 chamados por modelo. De onde saiu?

Você quer afirmar que o pequeno não fica mais de $\delta$ atrás do grande. Suponha que ambos acertem com a mesma chance $p$. A diferença entre as duas taxas medidas, com $n$ exemplos cada, tem desvio perto de $\sqrt{2p(1-p)/n}$. Para errar no máximo 5% das vezes ao aprovar um modelo pior, e aprovar 80% das vezes um que de fato empata, o intervalo $\delta$ precisa caber em $1{,}645 + 0{,}842$ desvios:

$$ n \approx \frac{(1{,}645 + 0{,}842)^2 \cdot 2p(1-p)}{\delta^2} $$

| O grande acerta | Diferença tolerada | Exemplos por modelo |
|---|---|---|
| 90% | 5 pontos | 446 |
| 95% | 5 pontos | 235 |
| 95% | 3 pontos | 653 |

A tolerância $\delta$ aparece ao quadrado: pedir metade dela custa quatro vezes mais leitura. E ela é uma escolha de negócio, que precisa ser escrita **antes** de olhar os resultados. Se os dois modelos forem avaliados nos mesmos chamados, a comparação em pares costuma pedir menos exemplos, porque os chamados difíceis são difíceis para os dois.

## Guardar respostas prontas ajuda pouco aqui, e pode vazar
Alguém da banca costuma sugerir: "ponha um cache". A palavra cobre duas coisas com efeitos opostos.

**Guardar a leitura do começo do pedido.** Todo pedido de resumo começa com as mesmas instruções. O servidor do modelo pode guardar o trabalho de lê-las uma vez. In Gim e colegas mediram o tempo até a primeira palavra cair oito vezes em placas gráficas, para entradas longas com partes repetidas, sem perda de acerto [@gim2024, p. 1]. O ganho só atinge a parte **igual e no início**. Se as instruções têm 800 dos 1.200 tokens, há o que ganhar. Se o endereço do cliente vem antes delas, o começo muda em toda chamada, e o ganho some. A ordem das partes do pedido vira decisão de custo.

**Guardar a resposta.** Dois pedidos parecidos recebem o mesmo texto. Seja $h$ a parcela de chamadas atendidas assim e $e_c$ a chance de a resposta guardada não servir ao novo pedido. É a desigualdade anterior com custo quase zero no lugar do modelo menor: vale a pena enquanto $G > (e_c - e_G)\, L$. Repare que $h$ não aparece: ele diz quanto se ganha, e não se é seguro. No resumo de chamado, "fio caído na rua das Acácias, 12" e "fio caído na rua das Acácias, 120" são quase idênticos, e trocar um pelo outro manda a equipe ao lugar errado.

Há um risco a mais. Uma resposta guardada para quem podia ler pode ser entregue a quem não podia. Se a resposta depende de permissão, a permissão entra na chave do que foi guardado, ou não se guarda. A economia por roteamento e por reaproveitamento é o assunto de [aula:cacheroteia].

## Dois fornecedores e uma porta só
Na tabela de Chu e colegas, as interfaces de programação de dois fornecedores ficaram disponíveis, em média, 99,82% e 99,92% do tempo [@chu2025, p. 8]. Isoladas, são cerca de 16 e 7 horas por ano fora do ar. Se as falhas fossem independentes, as duas estariam fora juntas por menos de um minuto por ano.

Agora ponha o gateway na frente, com 99,95%, valor inventado. Ele sozinho soma 4,4 horas. O sistema não pode ser mais disponível que a porta por onde tudo passa:

$$ A = A_{\text{porta}} \cdot \bigl(1 - (1 - A_1)(1 - A_2)\bigr) \le A_{\text{porta}} $$

**A segunda assinatura rendeu horas, e agora o minuto mais caro é o seu.** Por isso o gateway fica sem estado, em mais de uma cópia, com uma versão nova entrando em uma cópia por vez.

Quanto confiar na independência? Os números de Chu e colegas permitem uma conferência que o texto deles não faz, e o que segue é leitura da aula. O serviço de conversa de um fornecedor teve falha em cerca de 11% dos dias. Nos 29 dias em que o serviço de conversa do outro falhou, ele falhou em 7, ou 24% [@chu2025, p. 8-9]. O acaso daria perto de três. Sete é um pouco demais para acaso e pouco para certeza, e os períodos de registro não coincidem por inteiro. Já entre as duas interfaces de programação, a coincidência foi de um dia em 25. Conclusão modesta: conte com a independência para escolher o plano B, e não para prometer um minuto por ano em contrato.

```svg alt="Quatro barras de horas fora do ar por ano. Só o fornecedor 1, 15,8 horas. Só o fornecedor 2, 7 horas. Os dois juntos, perto de zero. Os dois atrás de um gateway, 4,4 horas." legenda="Compare a terceira barra com a quarta. Depois do segundo fornecedor, quase todo o tempo parado vem da porta única. O gateway de 99,95% é um valor inventado."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">horas fora do ar por ano</text><text x="14" y="56" font-size="15" text-anchor="start" fill="#e6edf3">só o fornecedor 1</text><rect x="14" y="62" width="300" height="22" rx="4" fill="#fb8b8b"/><text x="321.63" y="79" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">15,8</text><text x="14" y="110" font-size="15" text-anchor="start" fill="#e6edf3">só o fornecedor 2</text><rect x="14" y="116" width="133" height="22" rx="4" fill="#fb8b8b"/><text x="155.0" y="133" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">7,0</text><text x="14" y="164" font-size="15" text-anchor="start" fill="#e6edf3">os dois, se independentes</text><rect x="14" y="170" width="3" height="22" rx="4" fill="#34d399"/><text x="25" y="187" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">0,01</text><text x="14" y="218" font-size="15" text-anchor="start" fill="#e6edf3">os dois, atrás do gateway</text><rect x="14" y="224" width="83" height="22" rx="4" fill="#facc15"/><text x="105.41" y="241" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">4,4</text></svg>
```

## Por que o gateway vem primeiro, em número
A primeira passada perguntou o que sobra se o projeto parar. Essa pergunta também tem uma conta, e ela diz quando a ordem vira.

Suponha que, a cada mês, o projeto continue com chance $\beta$. Uma obra $i$ leva $d_i$ meses e, depois de pronta, rende $v_i$ por mês para sempre, mesmo que o projeto acabe. O valor esperado de uma ordem é proporcional a $\sum_i v_i\, \beta^{C_i}$, em que $C_i$ é o mês em que a obra $i$ fica pronta.

::: teorema Ordem com risco de parada
Uma ordem maximiza $\sum_i v_i \beta^{C_i}$ se, e somente se, segue de forma decrescente o índice
$$ I_i = \frac{v_i\, \beta^{d_i}}{1 - \beta^{d_i}} $$
:::
::: demonstracao
Tome duas obras vizinhas na fila, $i$ e $j$, começando no mês $t$. Trocar as duas não mexe no resto. Com $i$ antes, elas somam $\beta^t (v_i \beta^{d_i} + v_j \beta^{d_i + d_j})$. Com $j$ antes, $\beta^t (v_j \beta^{d_j} + v_i \beta^{d_i + d_j})$. A primeira é maior quando
$$ v_i \beta^{d_i} (1 - \beta^{d_j}) > v_j \beta^{d_j} (1 - \beta^{d_i}) $$
Dividindo pelos dois parênteses, que são positivos, sai $I_i > I_j$. Se uma ordem tem dois vizinhos fora do índice, trocá-los melhora; logo a melhor ordem não tem nenhum. Obras com índice igual podem trocar sem perda. $\blacksquare$
:::

```python rodar
from itertools import permutations

FICA = 0.95  # chance de o projeto continuar no mês seguinte


def valor(ordem, obras):
    """Valor por mês, pesado pela chance de chegar até lá."""
    total, mes = 0.0, 0
    for nome in ordem:
        prazo, ganho = obras[nome]
        mes += prazo
        total += ganho * FICA**mes
    return total


def melhor(obras):
    return max(permutations(obras), key=lambda o: valor(o, obras))


# meses até ficar pronto, valor por mês depois disso (mil)
for ganho in (90, 110, 200):
    obras = {
        "gateway": (2, 30),
        "normas": (5, 45),
        "previsão": (10, ganho),
    }
    print(f"previsão vale {ganho}: {' > '.join(melhor(obras))}")
    for nome, (prazo, g) in obras.items():
        x = FICA**prazo
        print(f"  índice de {nome}: {g * x / (1 - x):.0f}")
```

Com uma chance de 5% de o projeto parar em cada mês, o gateway lidera por ser curto, e não por ser valioso: ele rende o menor valor dos três. A previsão passa à frente das normas quando vale mais de 103 mil por mês, e à frente do gateway quando passa de 186 mil. É a frase da validade da aula, agora com número: *inverta a ordem se a previsão virar obrigação com data*, porque uma obrigação com multa muda o $v$.

O modelo deixa de fora a dependência. O assistente de normas usa o gateway; se vier antes, terá de ser refeito em parte. Também supõe que as três obras usam a mesma equipe. Comparar esse índice com o de custo do atraso dividido pela duração, que você viu em [aula:wsjf], ajuda a perceber o parentesco: quando o risco de parada é pequeno, os dois dão a mesma ordem.

# quebre
## O que de fato quebra em um serviço de modelos
Quem desenha pela primeira vez teme a resposta absurda. Os registros de incidentes contam outra história. Haoran Yan e colegas analisaram incidentes graves de serviços de IA generativa da Microsoft ao longo de quatro anos. Metade apareceu como lentidão ou queda de desempenho (49,8%), pouco mais de um terço como falha ao colocar em produção (35,7%), e 14,5% como resposta inválida [@yan2025, p. 6].

Dois números do mesmo estudo merecem lugar no seu desenho. **38,3% dos incidentes foram percebidos por pessoas**, e não por monitor [@yan2025, p. 5]. E só 7,6% foram resolvidos mudando código [@yan2025, p. 8]: no aperto, as equipes voltam a versão, mudam configuração, acrescentam máquina. Desenhe o botão de voltar antes de desenhar o conserto.

O estudo é de uma empresa só, com incidentes escolhidos por gravidade, e a autoria trabalha nela ou colabora com ela. Os percentuais descrevem aquele parque. A ordem de grandeza combina com o que Marta fez: gastar mais tempo em cota, fila e degrau do que em imaginar respostas estranhas.

## A nova tentativa que não deixa o sistema voltar
A primeira passada termina na recusa com o código 429. Falta dizer o que acontece se quem recebeu a recusa tenta de novo na hora.

Lexiang Huang e colegas estudaram 22 falhas que continuavam depois de a causa ter sumido, em 11 organizações. O mecanismo que mais as mantinha vivas era a nova tentativa, presente em mais da metade dos casos [@huang2022, p. 4]. A saída mais usada foi recusar carga, também em mais da metade [@huang2022, p. 9].

A conta mostra por quê. Se cada chamada falha com chance $p$ e quem chama tenta até três vezes, a carga vira $1 + p + p^2$ da original. Com 10% de falha, 1,11. Com metade falhando, 1,75. Com tudo falhando, o triplo. **A insistência é pequena quando não faz falta e máxima quando faz mal.** Se a tela tenta três vezes, o serviço de chamados tenta três e o gateway tenta três, uma chamada pode virar 27.

Três regras saem daí: uma camada só tenta de novo; o total de novas tentativas tem um teto, como 10% do tráfego; e a recusa diz quando voltar. O código 429 permite incluir essa informação [@rfc6585, seção 4].

## A empresa responde pelo que a máquina disse
Em 2022, um homem que tinha perdido a avó perguntou ao assistente do site da Air Canada sobre tarifa de luto. O assistente disse que o desconto podia ser pedido até noventa dias depois da emissão da passagem. Outra página do mesmo site dizia que não se aplicava depois da viagem. A empresa negou o pedido e argumentou que o assistente era uma entidade separada, responsável pelos próprios atos. O tribunal de pequenas causas da Colúmbia Britânica recusou o argumento em fevereiro de 2024 e mandou pagar cerca de 650 dólares canadenses, mais juros e taxas. Para o tribunal, não se pode esperar que a pessoa confira uma parte do site com a outra [@lifshitz2024].

A leitura aqui é de um comentário jurídico, porque a página oficial da decisão não abriu para nós. O comentário lembra que se trata de um tribunal administrativo, e não de uma corte. Ele também não informa que tecnologia o assistente usava. Use o caso pelo que ele mostra: **a promessa feita por uma tela é da empresa**, tenha sido escrita por gente, por regra ou por modelo. No Brasil a base legal é outra, e a pergunta deve ir para quem cuida do jurídico.

O valor pequeno engana. O prejuízo de desenho foi não haver ninguém com a tarefa de comparar o que o assistente dizia com a política publicada. Na lista de seis nomes do começo da aula, faltavam a avaliação e a dona do resultado.

## O juiz também tem manias
Avaliar milhares de resumos lendo um por um é caro. A saída da moda é pedir a outro modelo que dê a nota. Lianmin Zheng e colegas mediram quanto isso funciona: um modelo forte concordou com pessoas em mais de 80% das comparações, perto do que as pessoas concordam entre si [@zheng2023, p. 1].

O mesmo artigo mostra as manias. Com duas respostas quase iguais, trocar a ordem mudou o veredito em 35% dos casos no melhor juiz e em mais da metade nos outros dois. Um texto alongado com repetição enganou dois dos três juízes em 91% das vezes [@zheng2023, p. 5]. Para um resumo de três linhas, a segunda mania é um desastre: o juiz prefere o que você está tentando evitar.

Há um problema mais fundo, que atinge também a leitura humana. Shreya Shankar e colegas observaram nove profissionais avaliando saídas de modelos e viram que o critério muda enquanto se avalia: a pessoa precisa do critério para dar nota, e dar nota a ensina qual é o critério [@shankar2024, p. 1-2]. Marta deveria reservar os primeiros cinquenta chamados para *descobrir* o que é um bom resumo e só então começar a contar.

## Limitar por chamada é injusto com quem pede pouco
O gateway da aula dá cota por área. Se a cota for "vinte chamadas por minuto", o jurídico, que manda contratos de cem páginas, e o atendimento, que manda três linhas, gastam a mesma parte do limite e partes muito diferentes da máquina.

Ying Sheng e colegas formalizam o problema. Propõem contar serviço em tokens, com peso maior para os de saída, e provam um limite para a diferença de serviço entre dois clientes que têm trabalho esperando [@sheng2024, p. 1, 5]. Eles apontam também o desperdício da regra comum: quem está no limite é barrado mesmo quando a máquina está vazia.

Traduza para o desenho: cota em tokens ponderados, com empréstimo quando sobra e com uma reserva que ninguém toma emprestada para o chamado com risco. Na tempestade, o gateway precisa saber *quem espera*, e não só quanto.

## O fornecedor muda por baixo, e o contrato costuma calar
A Vale Claro depende de uma empresa que pode trocar o modelo, o preço e as regras de uso. Isso não é defeito dela; é a natureza do serviço. O defeito é descobrir tarde. Um gateway ajuda a trocar de fornecedor no *endereço*. Ele não troca o resto: o texto do pedido foi ajustado a um modelo, a avaliação foi feita com ele, e a equipe aprendeu as manias dele.

Cinco perguntas para levar a quem negocia, antes de assinar:

1. **Versão.** Dá para fixar uma versão do modelo? Por quanto tempo, e com que aviso antes de ela sair do ar?
2. **Cota.** O limite vale por minuto ou por dia? O que acontece no pico: recusa, espera ou cobrança maior? Dá para reservar capacidade só na estação de chuva?
3. **Dado.** O texto enviado é guardado? Onde, por quanto tempo, e serve para treinar?
4. **Falha.** O registro público de incidentes conta como prova para o contrato? No estudo de Chu e colegas, só 6,15% dos relatos traziam uma análise posterior da causa [@chu2025, p. 5].
5. **Saída.** O que a empresa leva embora: os pedidos, os exemplos de avaliação, o histórico de uso?

Os exemplos de avaliação são o bem mais durável do projeto. Modelos passam; trezentos chamados com risco confirmado continuam servindo para julgar o próximo. Guarde-os fora do fornecedor. O raciocínio geral está em [aula:lockin] e [aula:saida], e a redação das cláusulas, em [aula:clausulas].

## A porta única também é um lugar de poder
Quem cuida do gateway decide que área tem cota, que modelo é permitido e quanto tempo leva para liberar um uso novo. Se a liberação demora três semanas, as pessoas usam a conta pessoal, e a Vale Claro fica com o gasto controlado e o dado solto. É o mesmo efeito que [aula:sombra] descreve.

A defesa é tratar o gateway como serviço para as equipes, e não como barreira. Três medidas dizem de que lado ele está: tempo entre o pedido e o primeiro uso; parcela dos usos que entram sem reunião; e quantas pessoas conhecem o motivo da última recusa. Se a primeira medida passa de poucos dias, espere uso por fora. O desenho de um time que serve a outros está em [aula:plataformatime].

## Quem ganha com o resumo, e quem passa a ser medido
Erik Brynjolfsson, Danielle Li e Lindsey Raymond acompanharam a chegada de um assistente de IA para 5.172 pessoas que atendem clientes. A produtividade subiu 15% em média. Quem tinha menos experiência melhorou em velocidade e em qualidade. Quem era mais hábil ganhou pouco em velocidade e **perdeu um pouco em qualidade** [@brynjolfsson2023, p. 1]. O assistente estudado sugeria respostas em conversas, em uma empresa de software. Resumir chamado de energia é outra tarefa.

O achado ainda muda a avaliação de Marta. Uma média de 90% pode juntar um ganho grande de quem começou ontem com uma perda de quem conhece a rede de cor. Separe o resultado por experiência antes de ligar para todo mundo, e deixe quem quiser trabalhar com o texto original.

E há um efeito que nenhum desenho mostra. O gateway registra área, hora e duração. Com um clique a mais, vira cronômetro de gente. Se a Vale Claro prometeu usar o registro para custo, escreva isso, limite quem consulta e por quanto tempo, e recuse o relatório por pessoa.

## O medidor conta mais do que o consumo
A previsão usa leituras de 5 milhões de casas. Uma dissertação da Universidade Tecnológica Federal do Paraná estudou a proteção de dados em redes elétricas inteligentes hospedadas na nuvem. O resumo trata os medidores como nova fonte de dados pessoais, com risco de invasão de privacidade, e diz que as medidas são mais eficazes quando entram no planejamento [@machado2019]. Leitura de quinze em quinze minutos permite supor quando a casa está vazia.

Dá para prever a carga de um bairro sem guardar a curva de cada casa? Quase sempre, e a previsão agregada costuma ser melhor. A pergunta de projeto é *em que granularidade a decisão é tomada*. Se a equipe decide por alimentador, a previsão por medidor é risco sem uso. A lei brasileira chama isso de princípio da necessidade: tratar o mínimo para a finalidade [@lgpd, art. 6º, III].

## Mudar uma coisa muda as outras
Uma última falha, que só aparece com os três sistemas no ar. Alguém percebe que o resumo de chamados indica bem onde há queda e usa essa indicação como entrada da previsão de consumo. Funciona. Meses depois, Marta encurta o pedido, o texto do resumo muda de estilo, e a previsão piora sem que ninguém tenha tocado nela.

Sculley e colegas têm nome para as duas metades: o consumidor não declarado e o princípio de que mudar qualquer coisa muda tudo [@sculley2015, p. 2]. A proteção é de contrato, e não de modelo: a saída de cada sistema tem uma lista de quem a consome, uma versão e um aviso antes de mudar.

## Quando não montar nada disso
- **Um uso só, um modelo, uma equipe.** Um gateway próprio é mais uma peça para acordar alguém. Uma biblioteca compartilhada, com a chave em um cofre, a cota do fornecedor e um registro, cobre o começo. Volte ao assunto no segundo uso.
- **A regra resolve.** Se oito palavras acham quase todos os chamados com risco, comece por elas. O modelo entra quando você souber o que a regra perde.
- **Ninguém vai avaliar.** Se não há quem leia cinquenta saídas antes da estreia, não há sistema com IA; há uma aposta.
- **O erro não tem volta.** Religar energia com base em um texto gerado é decisão que exige pessoa habilitada e confirmação em campo.

# agora
## Uma folha para qualquer sistema com IA
Antes dos exercícios, a folha que Marta poderia levar para a mesa. Preenchida, com o resumo de chamados.

| Pergunta | Resposta |
|---|---|
| Que decisão muda? | mandar equipe, responder ou juntar chamados |
| O que não pode acontecer? | risco à vida sem marca |
| O que acaba primeiro no pior dia? | cota de tokens, com 29 chamadas por segundo |
| O que faz tudo encher junto? | tempestade |
| Qual o último degrau? | o texto original, como hoje |
| Como sei que serve? | 300 casos de risco; 450 leituras às cegas por modelo |
| O que piora em silêncio? | o modelo; cem chamados fixos por semana |
| Quem responde? | a gerente do atendimento |
| O que me faz desligar? | um risco perdido por culpa do resumo |

Se uma linha ficar em branco, é por ela que a banca vai entrar. Escreva "não sei, e descubro assim" em vez de deixar vazio.

## Exercícios
::: exercicio 1. A conta que faltou
Um assistente recebe 12 chamadas por segundo no pico. Cada uma lê 5.000 tokens e escreve 600, a 40 tokens por segundo, depois de 1 segundo de leitura. A cota é de 3 milhões de tokens por minuto. O que acaba primeiro, se o gateway aceita 250 conexões?
:::
::: solucao
Duração: $1 + 600 \div 40 = 16$ segundos. Conexões: $12 \times 16 = 192$, ou 77% de 250. Tokens: $12 \times 5.600 \times 60 = 4{,}03$ milhões por minuto, ou 134% da cota. A cota acaba primeiro. Sem mudança, passam $3.000.000 \div 60 \div 5.600 \approx 8{,}9$ chamadas por segundo.

Encurtar a entrada alivia a cota e quase não mexe nas conexões, porque a duração vem da escrita. Encurtar a saída alivia as duas. Se a entrada cair para 3.000, são $12 \times 3.600 \times 60 = 2{,}6$ milhões, dentro da cota.
:::

::: exercicio 2. Fila com prazo
O sistema atende $c$ chamadas por segundo, e um resumo só serve se ficar pronto em $D$ segundos. Mostre que uma fila com mais de $cD$ chamadas produz trabalho inútil, mesmo que a chegada diminua depois. Quanto é esse limite para a Vale Claro com o pedido longo?
:::
::: solucao
Por ordem de chegada, quem entra com $q$ chamadas à frente começa a ser atendido só depois de $q/c$ segundos. Se $q > cD$, então $q/c > D$: a resposta sai depois do prazo, seja qual for a chegada futura, porque quem chega depois fica atrás. Logo, toda chamada aceita além de $cD$ gasta cota e não ajuda ninguém. O certo é recusar na porta, com o texto original na tela.

Com $c = 29{,}4$ e $D = 300$, o limite é de cerca de 8.800. O excesso de 30,6 por segundo enche isso em menos de cinco minutos. A tempestade dura trinta.

Há uma alternativa: atender primeiro quem chegou por último. Ela salva parte das respostas e abandona as antigas. Só serve se as antigas forem retiradas da fila, e não atendidas tarde.
:::

::: exercicio 3. Quanto a falha conjunta estraga o plano B
Dois fornecedores falham com chance $q$ cada um. Seja $r$ a chance de o segundo estar fora *dado que* o primeiro está. Escreva a indisponibilidade do par. Com $q = 0{,}1\%$, a partir de que $r$ o segundo fornecedor rende menos do que dividir a indisponibilidade por dez?
:::
::: solucao
Os dois fora: $q\,r$. Com independência, $r = q$ e a indisponibilidade é $q^2$, um milionésimo. A divisão por dez pede $q r \le q/10$, ou $r \le 10\%$. Com $r = 24\%$, o valor observado em um dos pares de serviços de conversa, por dia, o par divide a indisponibilidade só por quatro.

Cuidado com a comparação: o $r$ de Chu e colegas é "falhou no mesmo dia", e a disponibilidade se mede em minutos. Duas falhas no mesmo dia podem não se sobrepor. O 24% é um teto pessimista para esse uso, e não uma estimativa.
:::

::: exercicio 4. O roteador que erra
Um roteador manda chamadas fáceis ao modelo pequeno e difíceis ao grande. Ele confunde uma parcela $c$ das difíceis com fáceis. Nas difíceis, o pequeno erra 40% e o grande, 5%. O prejuízo por erro é de 30 centavos, e a diferença de preço, de 4 centavos. Metade das chamadas é difícil. Nas fáceis, os dois erram igual. Até que $c$ o roteador ainda compensa, comparado a mandar tudo ao grande?
:::
::: solucao
Ganho: 4 centavos em cada chamada desviada. Desviam-se as fáceis, $0{,}5$, e as confundidas, $0{,}5c$. Total: $4 \times 0{,}5(1 + c) = 2 + 2c$.
Perda: nas confundidas, 35 pontos a mais de erro, vezes 30: $0{,}5c \times 0{,}35 \times 30 = 5{,}25c$.
Compensa enquanto $2 + 2c > 5{,}25c$, ou $c < 61{,}5\%$. Parece muita folga. Troque o prejuízo para 300 centavos: $2 + 2c > 52{,}5c$, e o limite cai para $c < 4\%$. O roteador bom para resumo é ruim para segurança, sem que nada nele tenha mudado.
:::

::: exercicio 5. Prove que uma avaliação fixa não é suficiente
Você avalia o modelo com cem chamados fixos por semana. Mostre, com um exemplo de duas categorias, que a nota pode ficar igual enquanto o serviço piora. Proponha a correção.
:::
::: solucao
Sejam duas categorias: conta (90 dos cem fixos) e risco (10). O modelo acerta 90% em conta e 60% em risco. Nota: $0{,}9 \times 90 + 0{,}6 \times 10 = 87$. Em uma tempestade, risco vira metade das chamadas reais. O acerto do serviço passa a $0{,}5 \times 90 + 0{,}5 \times 60 = 75\%$, e a nota fixa continua 87.

O modelo não mudou; a mistura mudou. A correção é publicar a nota **por categoria** e recompor a média com o peso das chamadas da semana. A avaliação fixa detecta mudança do modelo, e uma amostra do tráfego real detecta mudança do mundo. São dois alarmes diferentes.
:::

## Um caso de qualificação: a cooperativa Três Rios
::: exercicio 6. Três pedidos e papéis que não concordam
A Três Rios, cooperativa agrícola fictícia, tem 40 unidades e 18 mil famílias associadas. Quer três coisas: prever a chegada de caminhões na colheita, responder dúvidas sobre crédito rural e resumir laudos de qualidade dos grãos. Você recebe:

1. A diretoria diz que o prioritário é a previsão: "caminhão parado custa 400 por hora".
2. A folha da operação diz que a fila média é de 25 minutos. A associação dos motoristas diz que, em março, passou de seis horas.
3. O fornecedor do modelo promete 99,9% e cota de 1 milhão de tokens por minuto.
4. Os laudos têm 6.000 tokens. Na colheita, chegam 4 por segundo. O resumo pedido tem 500 tokens.
5. Uma cooperada já recebeu de um atendente uma resposta errada sobre prazo de crédito e perdeu a contratação.
6. A equipe tem quatro pessoas, e uma sai em dois meses.

Defenda uma ordem, um primeiro sistema desenhado, o que você recusaria e o que perguntaria antes. Uma página.
:::
::: solucao
**Não há resposta única.** Estes são os pontos que uma boa defesa enfrenta.

*A média e o relato não se contradizem.* Vinte e cinco minutos no ano convivem com seis horas em março. A decisão é sobre março. Quem escolhe um dos números e descarta o outro perde o ponto.

*A cota está estourada.* São $4 \times 6.500 \times 60 = 1{,}56$ milhão de tokens por minuto contra um milhão. O resumo de laudos não cabe como foi pedido. Saídas: extrair os campos do laudo sem modelo, já que laudo costuma ter formulário; resumir só os que fogem do padrão; ou processar de madrugada, se a decisão permitir.

*A previsão talvez não precise de IA.* A chegada depende de colheita agendada. Um horário marcado por caminhão pode valer mais do que prever a chegada sem marcar. Defender isso exige a pergunta: "os caminhões hoje chegam quando querem?".

*O crédito tem o pior erro e o menor volume.* O caso 5 mostra que o erro humano já existe. Um assistente que cita a norma e recusa quando não acha pode ajudar o **atendente**, e não a família diretamente. A permissão e a busca seguem [aula:sdrag].

*Quatro pessoas, com uma saindo.* Três sistemas ao mesmo tempo não cabem. A ordem precisa sobreviver a uma parada em dois meses.

**Uma defesa possível:** agendamento de caminhões com regra e tabela, sem modelo, em seis semanas; em paralelo, uma pessoa mede março do ano anterior com os registros da balança. Depois, o assistente para atendentes. Laudos ficam para quando se souber quantos fogem do formulário. **Outra defesa possível** põe o assistente antes, se o dano do caso 5 se repetir.

**Como corrigir, em dez pontos:** conciliou os dois números de fila (2); achou a cota estourada e propôs reduzir a demanda (2); disse o que não precisa de modelo (2); separou o risco do crédito do risco dos outros (1); ordem que resiste à saída de uma pessoa (1); perguntas com dono (1); disse o que muda a decisão (1). Perde um ponto quem propõe plataforma antes do primeiro uso sem justificar.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em sistemas de atendimento, encurtar o pedido enviado ao modelo piora o achado de risco?

**Método.** Quatrocentos relatos fictícios, escritos por voluntários a partir de roteiros, metade com um risco em posição sorteada: início, meio ou fim. Cada relato passa por quatro versões do pedido, com duas quantidades de contexto e dois limites de saída. Duas pessoas marcam, sem saber a versão, se o resumo preservou o risco. A comparação é dentro do mesmo relato.

**O que medir.** Perda do risco por posição e por versão, concordância entre as duas pessoas, tokens e tempo.

**Ameaças à validade.** Relato inventado não é relato de tempestade; o modelo pode mudar no meio do estudo, então rode tudo em poucos dias e registre a versão; e quem escreve sabendo que haverá um risco escreve diferente. Não use chamados reais sem autorização e sem retirar os dados pessoais.

# lembrar
## O que está firme e o que é julgamento
**Provado.** A média de conexões é chegada vezes duração. Com chegadas independentes, o balanço em volta dela é de Poisson; com chegadas em grupo, cresce com o tamanho do grupo. Mandar um tipo de chamada ao modelo menor compensa quando a economia supera a diferença de erro vezes o prejuízo. Nada fica mais disponível do que a porta única por onde tudo passa.

**Medido, com limites.** Modelos mudam de comportamento sob o mesmo nome. Fornecedores diferentes raramente caem no mesmo dia, nos registros públicos até agosto de 2024. Modelos diferentes erram de forma parecida. Repetir o passado vence redes profundas quando há poucos meses de dados de consumo. Assistentes ajudam mais quem tem menos experiência.

**Julgamento da aula.** Controle antes de capacidade de fazer. Promessa de segurança fora do modelo. O último degrau é o jeito de trabalhar de hoje. Os valores da Vale Claro, todos.

## Problemas em aberto
**Prever a duração antes de atender.** Se o gateway soubesse quantos tokens a resposta terá, poderia pôr as curtas na frente. Michael Mitzenmacher e Rana Shahout reúnem o que se sabe sobre filas com previsão de duração e listam o que falta quando se trata de modelos de linguagem [@mitzenmacher2025, p. 1-2]. *Como investigar:* registrar previsão e duração real por tipo de tarefa e simular a ordem de atendimento. *Ameaça:* a previsão muda o comportamento de quem pede.

**Limitar o tamanho da resposta.** Yuqing Yang, Lei Jiao e Yuedong Xu mostram, com um modelo de fila, que cortar a saída de uma parcela muito pequena das chamadas pode reduzir bastante a espera de todas [@yang2024, p. 1]. Quem é cortado paga por todos. Falta saber que perda isso traz em cada tarefa.

**Avaliar com critério que se move.** O achado de que o critério muda enquanto se avalia [@shankar2024, p. 1-2] põe em dúvida qualquer nota comparada entre meses. *Como investigar:* repetir a leitura de um conjunto antigo com as mesmas pessoas, sem avisar, e medir quanto a nota delas mudou.

**Erro correlacionado entre modelos.** Se modelos melhores erram de forma mais parecida [@kim2025, p. 1], a conferência por um segundo modelo perde valor com o tempo. Regra escrita e pessoa são fontes de erro *diferente*. Quanto vale essa diferença, em cada tarefa, quase ninguém mediu para o seu caso.

## Para a segunda-feira
1. Escolha um sistema com IA que já existe perto de você e preencha a folha de nove linhas. Anote quais ficaram vazias.
2. Descubra a cota de tokens do contrato e divida pelo tamanho médio da chamada. Compare com o pico.
3. Procure quantas camadas tentam de novo quando a chamada falha. Multiplique.
4. Pergunte a quem usa: "o que você faz quando isto está fora do ar?". A resposta é o seu último degrau, e talvez ninguém o tenha testado.

## O que levar para uma banca
- *"Desenhe a plataforma de IA."* Separe por decisão. Para cada uma, diga o que acaba primeiro e o que não pode acontecer.
- *"Quantos servidores?"* Dê a média, diga de onde vem o balanço e quantos sobram com um defeito.
- *"E se o modelo cair?"* Descreva os degraus, o tempo de troca e a conta de conexões durante a troca. Termine no degrau que não tem IA.
- *"Como sabe que é bom?"* Duas amostras: uma para o erro que não pode acontecer, outra para a qualidade. Diga o que elas não provam.
- *"Dá para gastar menos?"* Primeiro, chamadas que não precisam existir. Depois, pedidos menores. Só então, modelo menor.
- *"O que faria você mudar de ordem?"* Uma data obrigatória, um segundo modelo ou uma equipe sem plantão.
