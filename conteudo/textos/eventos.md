# ideia
## Duas perguntas separam as três mensagens
"Orientado a eventos" descreve como a mensagem viaja. Não diz o que ela afirma, nem o que espera de quem recebe. Para separar as três mensagens da escola, duas perguntas são suficientes.

1. **O que a frase faz?** Ela conta um fato ou pede uma ação?
2. **Quem recebe consegue trabalhar só com ela?** Ou precisa voltar à origem?

::: definicao Notificação, transferência de estado e comando
Seja $m$ uma mensagem e $c$ um consumidor com uma tarefa $T$.

- $m$ é um **comando** quando pede que $c$ faça algo e quem enviou precisa saber se foi aceito.
- $m$ é uma **transferência de estado para $c$** quando conta um fato e traz tudo o que $T$ exige, somado ao que $c$ já guarda.
- $m$ é uma **notificação para $c$** quando conta um fato e $T$ ainda exige perguntar algo a alguém.
:::

Repare em "para $c$". Os nomes *notificação* e *transferência de estado* não descrevem a mensagem sozinha. Descrevem o par formado por ela e por quem a lê. "A aluna 7 mudou de endereço" é notificação para Ravi, que precisa da rua. Para um painel que conta mudanças por mês, a mesma frase é completa. O painel soma um e termina. Esta definição relativa é da aula. Ela explica por que duas equipes olham para a mesma mensagem e lhe dão nomes diferentes, e as duas têm razão.

A consequência prática é imediata. Não se decide o conteúdo de uma mensagem olhando só para quem publica. É preciso a lista de quem ouve e da tarefa de cada um, a quarta linha da folha da primeira passada.

```svg alt="Quadro com dois eixos. No eixo vertical, conta um fato ou pede uma ação. No horizontal, precisa perguntar ou já é suficiente. Notificação fica em conta e precisa perguntar; transferência de estado fica em conta e é suficiente; comando ocupa a faixa de baixo inteira" legenda="A linha de cima se divide em duas pelo que falta a quem lê. A de baixo não se divide: em um pedido, o que importa é a resposta de quem recebe, em verde."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="146" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">falta perguntar</text><text x="312" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">já é suficiente</text><text x="8" y="78" font-size="15" fill="#a9b7c6" text-anchor="start">conta</text><text x="8" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">pede</text><rect x="66" y="38" width="158" height="84" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="145" y="70" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">notificação</text><text x="145" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">“ela mudou”</text><rect x="234" y="38" width="158" height="84" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="313" y="70" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">estado</text><text x="313" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">“rua Ipê, v. 2”</text><rect x="66" y="138" width="326" height="84" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="229" y="170" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">comando</text><text x="229" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">“troque o crachá” e espera resposta</text><text x="229" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">a cor de cima depende de quem lê</text></svg>
```

## Quatro vocabulários para as mesmas três coisas
Os nomes mudam de autor para autor, e as diferenças revelam o que preocupava cada um.

**David Garlan e Mary Shaw**, em 1994, chamaram o estilo de *invocação implícita*. A desvantagem principal, para eles, é perder o controle: quem anuncia não sabe quem vai reagir, não pode contar com a ordem e não sabe quando as reações terminaram. Notaram também o problema do conteúdo. Às vezes os dados vão com o evento; em outras, é preciso um repositório comum, e aí o desempenho vira assunto sério [@garlan1994, p. 10]. A escolha entre avisar e levar os dados já estava ali.

**Gregor Hohpe e Bobby Woolf** separaram três formas de mensagem. A de comando invoca algo em outro programa [@hohpewoolf2003, p. 145]. A de documento passa dados e deixa quem recebe decidir o que fazer com eles [@hohpewoolf2003, p. 148]. A de evento anuncia uma mudança, e nela o momento vale mais que o conteúdo: muitos eventos são vazios [@hohpewoolf2003, p. 152].

**Martin Fowler**, em 2017, relatou um encontro em que pessoas experientes perceberam que diziam "evento" para coisas diferentes. Separou quatro padrões. Dois são os desta aula, notificação e transferência de estado. Os outros dois são guardar os eventos como fonte da verdade e separar leitura de escrita [@fowler2017]. Eles têm aula própria, [aula:sourcing]. O comando aparece no texto dele como o contraste e a armadilha.

**A especificação CloudEvents**, da fundação que cuida do Kubernetes, põe a fronteira em outro lugar. Eventos representam fatos e por isso não trazem destino. Mensagens transmitem intenção e vão de uma origem a um destino dado [@cloudevents].

| Nesta aula | Hohpe e Woolf | Fowler | CloudEvents |
|---|---|---|---|
| notificação | mensagem de evento | notificação de evento | evento com pouco dado |
| transferência de estado | documento e evento na mesma mensagem | transferência de estado | evento com dados |
| comando | mensagem de comando | comando, às vezes disfarçado | mensagem com intenção e destino |

A tabela é uma aproximação feita pela aula. A segunda linha esconde uma pergunta em aberto. Para Hohpe e Woolf, a mensagem que anuncia a mudança e já traz o estado novo é documento e evento ao mesmo tempo. Eles pesam os dois modos: levar os dados compensa quando todos os ouvintes os querem, e desperdiça quando muitos os ignoram; avisar e esperar a pergunta exige mais canais e mais tráfego [@hohpewoolf2003, p. 152-153].

Só que o livro dá conselhos opostos para as duas metades dessa mistura. Para o evento, garantir a entrega costuma ajudar pouco, e um prazo de validade pode ajudar muito [@hohpewoolf2003, p. 152]. Para o documento, a entrega é o que importa, e a validade provavelmente não serve [@hohpewoolf2003, p. 148]. Nessas páginas, não encontramos qual vale para a mistura. No caso de Ravi, a aula responde: vale o do documento. Um aviso vencido e descartado deixaria a rua errada para sempre.

Os dois conselhos têm razão, sobre mensagens diferentes. "A temperatura agora é 21 graus" perde valor quando chega a próxima leitura. "A aluna 7 mudou" continua valendo até ser aplicada. A pergunta que resolve: **se esta mensagem se perder, a próxima conserta?** Se sim, prefira rapidez e prazo. Se não, a entrega precisa de garantia, e o assunto passa para [aula:entrega] e [aula:sqs].

Kleppmann traça a mesma linha com outro exemplo: perder uma leitura periódica de sensor pesa pouco, porque logo vem outra; perder um evento que está sendo **contado** deixa a conta errada [@kleppmann2017, p. 442]. O painel do começo desta aula, que soma mudanças por mês, está no segundo grupo. A mensagem mais magra de todas, que para ele era completa, é também uma que não pode sumir. Tamanho e importância da entrega são perguntas separadas.

## Contar e pedir são atos diferentes, e a linguística já sabia
A fronteira entre fato e pedido foi estudada longe da computação. John Searle propôs, em 1976, uma classificação do que fazemos ao falar. Duas das cinco classes servem aqui: as *assertivas*, que se comprometem com a verdade do que dizem, e as *diretivas*, que tentam levar alguém a agir. Um dos critérios dele é a direção de ajuste entre palavras e mundo [@searle1976].

Aplicado às mensagens, o critério vira um teste, e a aplicação é da aula. Quando a frase e a realidade discordam, **quem está errado?**

- "A aluna 7 mudou para a rua Ipê", e ela não mudou. A *mensagem* está errada. Conserta-se a mensagem, com outro fato que a corrija.
- "Troque o crachá da aluna 7", e o crachá continua velho. A mensagem não está errada. É o *mundo* que ainda não a atendeu.

O teste pega o caso difícil da parte "Quebre de propósito". "O violino 12 precisa voltar" tem forma de afirmação. Se o violino continua fora daqui a um mês, ninguém dirá que a frase era falsa. Dirá que ninguém fez o que ela pedia. Logo, é um pedido.

A mesma análise mostra o que cada mensagem deve a quem a enviou. Uma afirmação não pede resposta. Um pedido abre uma conversa, e a conversa tem estados: aceito, recusado, feito, vencido. A parte "Linha a linha" desenha essa conversa.

A ideia já serviu para construir programas. Terry Winograd propôs em 1986 projetar sistemas de trabalho a partir da linguagem como ação, com um exemplo tirado do trabalho de enfermagem em um hospital [@winograd1986]. A objeção veio logo depois, da antropóloga Lucy Suchman, e está contada em [aula:resumoreuniao]: quem define as categorias ganha poder sobre quem é encaixado nelas. Entre programas, a objeção pesa pouco, porque um programa não se ofende ao ser classificado. Ela volta quando o comando chega a uma **pessoa**. "Troque o crachá", com prazo, estado e cobrança automática, organiza o dia de alguém da biblioteca. Quem desenha a mensagem decide se essa pessoa pode responder "recusado" sem pagar por isso. A aplicação às mensagens é da aula.

## Quem empurra e quem puxa é outra decisão
Falta separar uma dúvida que se mistura às três mensagens: quem dá o primeiro passo na entrega. Na escola, a secretaria **empurra**. O mesmo aviso poderia ficar em uma lista, e cada sistema a **puxaria** quando quisesse.

O DICT, o diretório de chaves do Pix, usa a segunda forma. As instituições consultam uma lista de notificações, em páginas de até 200, com um marcador de onde pararam. A janela é de 7 dias [@dictapi]. Uma instituição que ficou uma hora fora do ar volta, pede a partir do marcador e não perdeu nada. Uma que ficou dez dias perdeu, e a documentação permite saber isso antes.

A norma de saúde FHIR lembra o preço de puxar: consultas quando nada mudou, conexões repetidas e aparelhos que precisam acordar para perguntar [@fhir2023]. Quem empurra paga outro: precisa conhecer o endereço de cada ouvinte e insistir com quem não responde.

| | Empurrar | Puxar |
|---|---|---|
| Quem controla o ritmo | a origem | quem recebe |
| Custo quando nada muda | nenhum | uma pergunta por intervalo |
| Quem lembra onde parou | a origem ou a fila | quem recebe |
| Ouvinte que ficou fora | a origem insiste até desistir | relê dentro da janela |

As duas decisões são independentes. Dá para empurrar um aviso, empurrar um estado, puxar um aviso ou puxar um estado. Uma equipe que diz "nosso problema é o evento fino" às vezes tem um problema de ritmo, e trocar o conteúdo não o resolve. O caso oposto também acontece. Os sistemas de log, em que o consumidor puxa e guarda a posição, estão em [aula:logkafka].

## O que fica nas aulas vizinhas
Esta aula trata do *significado* e do *conteúdo* das mensagens. O resto do assunto já tem casa.

| Pergunta | Aula |
|---|---|
| Como uma fila tira trabalho lento da resposta? | [aula:fila] |
| Como montar fila, tópico e regra de falha? | [aula:sqs] |
| Como o log guarda e ordena mensagens? | [aula:logkafka] e [aula:chave] |
| O que fazer com mensagem repetida? | [aula:idem] |
| Como publicar sem perder o fato? | [aula:outbox] |
| O que fazer com a mensagem que sempre falha? | [aula:dlq] |
| Que fato do negócio merece virar evento? | [aula:eventodominio] |
| Quem enxerga o processo inteiro? | [aula:sagatempo] |
| Chamar uma API ou avisar por evento? | [aula:sincassinc] |
| Como desenhar cada tipo de seta? | [aula:assincc4] |

# imagine
## O bilhete acerta na intenção e esconde três custos
Os três bilhetes da geladeira acertam no essencial: a folha é a mesma, e a expectativa muda. Quem lê "Rui, compre leite hoje" sabe que falta uma resposta. Quem lê "o leite acabou" pode seguir a vida.

A cozinha esconde três coisas. A primeira é a **distância**. Quem lê "o leite acabou" abre a geladeira e confere, de graça. Em um sistema, conferir custa uma pergunta a outro programa, que pode estar lento ou parado. É essa pergunta que a parte "Veja acontecer" transforma em conta.

A segunda é a **validade**. O bilhete com a marca e o preço continua na porta em março, com o preço de janeiro. Ninguém o atualiza, e ele não avisa que envelheceu. Toda transferência de estado cria um bilhete desses em cada sistema que a guarda.

A terceira é a **plateia**. Na cozinha, quem escreve conhece todo mundo que lê. Em uma arquitetura, a graça é não conhecer. Por isso o bilhete para o Rui não pode ser pregado em um mural onde talvez não haja Rui nenhum.

# preveja
## Contar perguntas é o começo certo, e costuma parar cedo
Na folha, só a primeira mensagem obriga alguém a perguntar. A resposta está certa para aquele instante. Três previsões apressadas costumam sair dela.

**"Então levar os dados é sempre melhor."** Depende de quantas vezes o dado será usado antes de mudar de novo. Um endereço que muda uma vez por ano e é usado toda semana merece ser copiado. Uma posição de ônibus que muda a cada segundo e é consultada duas vezes por dia, não. A próxima parte dá o número exato em que a balança vira.

**"Então a notificação desacopla mais, porque leva menos."** Leva menos dado e cria mais dependência. Patrick Eugster e colegas resumem o que publicar e assinar separa: as partes no espaço, no tempo e na sincronização [@eugster2003]. Veja o que acontece com cada separação quando quem recebe precisa ligar de volta.

| Separação | Transferência de estado | Notificação com pergunta |
|---|---|---|
| Espaço: não conhecer o outro | mantida | perdida: é preciso o endereço da origem |
| Tempo: não precisar estar no ar junto | mantida | perdida no momento da pergunta |
| Sincronização: não ficar esperando | mantida | perdida: quem pergunta espera |

O aviso chega desacoplado, e a tarefa continua acoplada. A leitura da tabela é da aula. Ela também mostra o inverso: a transferência de estado prende os dois lados em outro ponto, o **formato** dos dados. Se a secretaria trocar "rua" por "logradouro", partituras e financeiro quebram.

**"Então o comando é o acoplado, e os eventos são livres."** O comando nomeia o destinatário, e essa dependência aparece no desenho. A do evento está escondida em quem ouve. Se Ravi deixar de ouvir, nada avisa a secretaria.

## Quem trabalha com isso também hesita
Rodrigo Laigner e colegas, entre eles pesquisadoras e pesquisadores da UERJ, estudaram perguntas feitas por profissionais no Stack Overflow. Partiram de mais de 8 mil perguntas sobre microsserviços e analisaram 628 à mão [@laigner2024, p. 1 e 8]. A dúvida sobre **como modelar o evento** respondeu por 19,71% do total de desafios encontrados. Um dos exemplos citados é exatamente o desta aula: mandar só o identificador ou mandar também os dados [@laigner2024, p. 26].

O grupo compara com os bancos de dados. O modelo relacional tem uma teoria que ajuda a prever o efeito de um desenho. Para eventos, dizem, o desenho continua um problema em aberto [@laigner2024, p. 26].

Leia o número com cuidado. Quem pergunta em um fórum é quem travou, e não uma amostra de todas as equipes. O próprio grupo reconhece que a fonte única é uma ameaça à validade [@laigner2024, seção 6]. O estudo mostra onde as pessoas tropeçam. Não mostra com que frequência os sistemas falham por isso.

# rodar
## O ponto de virada entre avisar e levar os dados
A história da rua Ipê cabe em um modelo com quatro letras. Uma ficha muda, em média, $\lambda$ vezes por mês. Um consumidor usa essa ficha, em média, $\mu$ vezes por mês. O aviso ocupa $h$ bytes. Uma pergunta custa $q$ bytes além da resposta, e o estado ocupa $S$ bytes.

Na transferência de estado, cada mudança leva $h + S$ a cada consumidor, use ele ou não. Na notificação, o consumidor marca a cópia como velha e só pergunta **quando for usar**. Ele pergunta no máximo uma vez por mudança.

::: teorema Ponto de virada
Suponha usos e mudanças independentes, cada um em um processo de Poisson. Em bytes por consumidor, a notificação custa menos que a transferência de estado exatamente quando
$$ \frac{\mu}{\lambda} < \frac{S}{q} $$
:::

::: demonstracao
Depois de uma mudança, o próximo uso chega em um tempo exponencial de taxa $\mu$, e a próxima mudança, em um tempo exponencial de taxa $\lambda$. A chance de o uso chegar primeiro é $p = \mu / (\lambda + \mu)$. Só nesse caso há pergunta.

O custo médio por mudança é $h + p(q + S)$ na notificação e $h + S$ na transferência. A primeira é menor quando $p(q + S) < S$. Substituindo $p$ e multiplicando os dois lados por $\lambda + \mu$, que é positivo:
$$ \mu(q + S) < S(\lambda + \mu) \iff \mu q < \lambda S \iff \frac{\mu}{\lambda} < \frac{S}{q} $$
:::

Leia o resultado em palavras. À esquerda, **quantas vezes o dado é usado entre duas mudanças**. À direita, **quantas perguntas caberiam no espaço de um estado**. Dado muito usado e pequeno: leve junto. Dado pouco usado e grande: avise.

O programa compara a fórmula com um sorteio, para um estado de 2.000 bytes e uma pergunta de 1.000. Os tamanhos são inventados. O ponto de virada previsto é $2.000 / 1.000 = 2$ usos por mudança.

```python rodar
import random


def simular(usos, mudancas, sorteio, rodadas=20_000):
    antes = 0
    for _ in range(rodadas):
        proximo_uso = sorteio.expovariate(usos)
        proxima_mudanca = sorteio.expovariate(mudancas)
        antes += proximo_uso < proxima_mudanca
    return antes / rodadas


aviso, pergunta, estado = 300, 1_000, 2_000
sorteio = random.Random(7)
print("usos por   chance   chance    bytes    bytes")
print("mudança    exata    sorteada  aviso    estado")
for usos in [0.1, 0.5, 2, 10]:
    p = usos / (usos + 1)
    medida = simular(usos, 1, sorteio)
    curto = aviso + p * (pergunta + estado)
    print(f"{usos:7}{p:9.2f}{medida:10.2f}{curto:9.0f}{aviso + estado:10}")
```

Com 2 usos por mudança, os dois desenhos empatam em 2.300 bytes. Abaixo disso, o aviso economiza. Acima, ele gasta mais, e o gasto cresce justamente na origem, a peça que não podia ficar lenta.

```svg alt="Gráfico de bytes por mudança contra usos por mudança. A linha do estado é reta em 2.300. A curva do aviso sai de 300, sobe e cruza a reta em 2 usos por mudança, chegando perto de 3.027 em 10" legenda="A reta azul é o estado: custa igual, usado ou não. A curva amarela é o aviso com pergunta. À esquerda do cruzamento, avisar é mais barato; à direita, levar os dados."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M52 24V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 84.6H372" stroke="#6aaeff" stroke-width="3" stroke-dasharray="9 5"/><polyline points="52.0,197.1 58.4,169.0 64.8,148.9 71.2,133.8 77.6,122.1 84.0,112.8 90.4,105.1 96.8,98.7 103.2,93.3 109.6,88.6 116.0,84.6 122.4,81.1 128.8,78.0 135.2,75.2 141.6,72.8 148.0,70.6 154.4,68.6 160.8,66.7 167.2,65.1 173.6,63.5 180.0,62.1 186.4,60.8 192.8,59.6 199.2,58.5 205.6,57.5 212.0,56.5 218.4,55.6 224.8,54.7 231.2,53.9 237.6,53.2 244.0,52.5 250.4,51.8 256.8,51.2 263.2,50.6 269.6,50.0 276.0,49.5 282.4,49.0 288.8,48.5 295.2,48.0 301.6,47.6 308.0,47.1 314.4,46.7 320.8,46.3 327.2,46.0 333.6,45.6 340.0,45.2 346.4,44.9 352.8,44.6 359.2,44.3 365.6,44.0 372.0,43.7" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="116" cy="84.6" r="7" fill="#34d399"/><path d="M116 92.6V214" stroke="#34d399" stroke-width="2" stroke-dasharray="3 5"/><text x="52" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="116" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="212" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="372" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="46" y="89.625" font-size="15" fill="#a9b7c6" text-anchor="end">2,3</text><text x="46" y="202.125" font-size="15" fill="#a9b7c6" text-anchor="end">0,3</text><text x="368" y="108.625" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">estado</text><text x="368" y="32.625" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">aviso e pergunta</text><text x="126" y="196" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">empate em 2</text><text x="212" y="260" font-size="15" fill="#e6edf3" text-anchor="middle">usos por mudança (altura em mil bytes)</text></svg>
```

::: limite O que a conta deixa de fora
Ela mede bytes. Não mede a espera de quem pergunta, o trabalho da origem para responder, o cuidado com a cópia de dado pessoal nem o prejuízo de uma cópia velha. E supõe a pergunta tardia. Se o consumidor pergunta **assim que o aviso chega**, como Ravi fez, então $p = 1$ e o aviso sempre transporta mais bytes que o estado: $h + q + S$ contra $h + S$.
:::

A mesma conta responde à restrição da escola, que era não deixar a secretaria lenta. Com a pergunta tardia, cada ficha recebe de cada consumidor, por mês, um número médio de perguntas igual a
$$ \lambda p = \frac{\lambda \mu}{\lambda + \mu} \le \min(\lambda, \mu) $$
Nunca há mais perguntas que mudanças, nem mais perguntas que usos. Tome números inventados: 400 fichas, 10 consumidores, uma mudança a cada 10 meses e 4 usos por mês. Sem aviso nenhum, perguntando a cada uso, a secretaria atende $400 \times 10 \times 4 = 16.000$ perguntas por mês. Com aviso e pergunta tardia, cerca de 390. Com o estado na mensagem, zero. O aviso já resolve quase 98% do problema. Se a carga na origem for a única queixa, os 2% restantes talvez não paguem dez cópias de dado pessoal. A média, porém, esconde o instante em que todos perguntam juntos, e ele aparece daqui a pouco.

A última frase do quadro merece uma pausa. Avisar e perguntar na mesma hora é o desenho mais comum de notificação, e é o único que perde sempre nessa conta. Ele só se justifica por outro motivo: permissão, sigilo ou a necessidade de ter o valor atual.

## Um caso em que quase ninguém usava o dado
O lado esquerdo do gráfico existe em produção. A equipe do Facebook descreveu, em 2013, como mantinha as cópias em memória na frente dos bancos. Quando um dado mudava, o sistema mandava *apagar* a cópia, e não atualizá-la. O motivo declarado é que apagar pode ser repetido sem dano [@nishtala2013, p. 386]. Em outra seção, o grupo mede que só 4% das ordens de apagar encontravam alguma cópia para apagar [@nishtala2013, p. 390].

Se cada ordem levasse o valor novo, cerca de 96% desse transporte não substituiria cópia alguma. A inferência é da aula. Ordem de apagar uma cópia é uma notificação na forma mais enxuta possível: "o que você tem está velho".

A web chegou a uma conclusão parecida. Pei Cao e Chengjie Liu compararam três maneiras de manter cópias de páginas: dar prazo de validade, perguntar a cada uso e avisar quando muda. O aviso gerou tráfego e carga parecidos com os do prazo de validade, sem devolver página velha. Perguntar sempre foi o pior em mensagens e em espera [@cao1998].

## A manada que volta para perguntar
A notificação tem um segundo custo, que a média esconde. O aviso chega a todos **ao mesmo tempo**, e todos perguntam juntos. No artigo de 2013, o grupo dá a esse efeito o nome de *manada*. Para um conjunto de dados mais sujeito a ele, a taxa de pico de consultas ao banco era de 17 mil por segundo. Com uma regra que deixa um só cliente buscar o valor enquanto os outros esperam um instante, caiu para 1,3 mil [@nishtala2013, p. 388].

Três anos antes, a mesma empresa tinha publicado o relato de uma queda de cerca de duas horas e meia. Um valor de configuração foi gravado de um jeito que os programas liam como inválido. Cada cliente que o via tentava consertar, e consertar exigia consultar o banco. Foram centenas de milhares de consultas por segundo. Cada erro na consulta era lido como outro valor inválido, e gerava mais consultas. A saída foi desligar o site para o banco respirar [@facebook2010]. Quem conta é a própria empresa, horas depois, e o texto não é uma investigação completa.

O caso não era de mensagens entre sistemas. O mecanismo é o mesmo: um sinal curto, muitos ouvintes e um só lugar onde perguntar. Quem escolhe notificação precisa responder o que acontece **no segundo seguinte ao aviso**. Três remédios comuns: espalhar as perguntas no tempo, deixar uma peça perguntar por todos e limitar quantas a origem aceita. O segundo e o terceiro estão em [aula:cascata] e [aula:pressao].

## A tarefa inteira precisa de quem estiver no caminho
Na quinta-feira em que a secretaria caiu, Ravi trabalhou e quem só tinha o aviso parou. A diferença tem tamanho.

Suponha que a origem esteja no ar uma fração $a$ do tempo, de modo independente do consumidor. Com estado na mensagem, a chance de concluir a tarefa não depende de $a$. Com notificação, ela é multiplicada por $a$. Se a tarefa junta dados de $k$ origens, ela é multiplicada por $a^k$. Com $a = 99{,}5\%$ e cinco origens, $0{,}995^5 \approx 97{,}5\%$. São cerca de 18 horas ruins por mês, em vez de menos de 4 para uma origem só.

A independência é uma hipótese otimista. Sistemas que dividem a mesma rede ou o mesmo banco caem juntos. O preço do outro lado também aparece nessa quinta-feira: Ravi trabalhou com a rua que conhecia. Se Beatriz tivesse mudado de novo durante a queda, ele entregaria na rua errada **sem nenhum aviso**. Disponibilidade foi trocada por atualidade, o tema de [aula:cap].

## Perguntar depois mostra o presente, não a história
Há uma diferença que não é de custo. Suponha três mudanças de endereço seguidas, antes de o consumidor abrir a fila.

```python rodar
mudancas = [(1, "rua A"), (2, "rua Ipê"), (3, "rua Jatobá")]
origem = {}
fila_avisos, fila_estados = [], []

for versao, rua in mudancas:
    origem["aluna 7"] = (versao, rua)
    fila_avisos.append("aluna 7")
    fila_estados.append(("aluna 7", versao, rua))

vistos_pelo_aviso = [origem[quem] for quem in fila_avisos]
vistos_no_estado = [(v, rua) for _, v, rua in fila_estados]

print("aviso e pergunta:", vistos_pelo_aviso)
print("estado na mensagem:", vistos_no_estado)
print("cópias finais iguais:", vistos_pelo_aviso[-1] == vistos_no_estado[-1])
```

Pelos avisos, o consumidor pergunta três vezes e recebe três vezes o último endereço. As cópias finais são iguais. O caminho até elas sumiu. Para entregar uma partitura, tanto faz. Para cobrar o frete de uma entrega feita na rua Ipê, a informação necessária não chegou, e perguntar de novo não a traz de volta.

A regra: **se a tarefa precisa do valor de agora, a pergunta é até melhor; se precisa do valor daquele momento, ele tem de viajar na mensagem.** Pat Helland trata do tema com cuidado. Todo dado que sai de um serviço é uma fotografia do passado, e por isso precisa de um identificador de versão [@helland2005, p. 5]. A escolha do que pertence ao fato está em [aula:eventodominio].

O efeito contrário também existe. O aviso pode chegar **antes** de o dado estar visível, se a pergunta for respondida por uma réplica atrasada. O consumidor pergunta, recebe a rua velha e se dá por satisfeito. A proteção é levar a versão no aviso e recusar resposta mais antiga que ela, como em [aula:lerescrita].

## Publicar mais vezes pode deixar a cópia mais velha
"Quero a cópia mais fresca, então publico cada mudança." A intuição falha quando o consumidor tem fila. Uma linha de pesquisa em redes mede a **idade da informação**: há quanto tempo foi gerado o dado mais novo que o consumidor possui.

Roy Yates e colegas reúnem o resultado para a fila mais estudada, com chegadas e atendimentos aleatórios. Se $\rho$ é a carga, a fração do tempo em que o consumidor está ocupado, e o atendimento médio dura uma unidade de tempo, a idade média é [@yates2021, p. 7]
$$ \Delta(\rho) = 1 + \frac{1}{\rho} + \frac{\rho^2}{1 - \rho} $$

O segundo termo cai quando se publica mais. O terceiro explode quando a fila enche.

```python rodar
def idade_media(carga):
    return 1 + 1 / carga + carga**2 / (1 - carga)


def melhor():
    cargas = [n / 1000 for n in range(1, 1000)]
    return min(cargas, key=idade_media)


print("carga   idade média da cópia")
for carga in [0.1, 0.3, 0.5, 0.7, 0.9, 0.95]:
    print(f"{carga:5.0%}   {idade_media(carga):6.1f}")
print("melhor carga:", f"{melhor():.0%}")
```

```svg alt="Curva em forma de U da idade média da cópia contra a carga do consumidor. Vale 11 com carga de 10%, desce a 3,5 com 53% e sobe a 20,1 com 95%" legenda="À esquerda, a cópia envelhece por falta de notícia. À direita, envelhece porque a notícia espera na fila. O ponto verde é a carga com a cópia mais nova."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M48 22V206H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="68.2,63.0 71.5,82.2 74.9,96.7 78.2,107.9 81.6,116.9 85.0,124.2 88.3,130.3 91.7,135.5 95.0,139.9 98.4,143.7 101.8,147.1 105.1,150.0 108.5,152.6 111.8,154.9 115.2,157.0 118.6,158.9 121.9,160.6 125.3,162.2 128.6,163.6 132.0,164.8 135.4,166.0 138.7,167.1 142.1,168.1 145.4,169.0 148.8,169.9 152.2,170.7 155.5,171.4 158.9,172.1 162.2,172.7 165.6,173.2 169.0,173.8 172.3,174.3 175.7,174.7 179.0,175.1 182.4,175.5 185.8,175.9 189.1,176.2 192.5,176.5 195.8,176.7 199.2,176.9 202.6,177.1 205.9,177.3 209.3,177.5 212.6,177.6 216.0,177.7 219.4,177.7 222.7,177.8 226.1,177.8 229.4,177.8 232.8,177.7 236.2,177.7 239.5,177.6 242.9,177.5 246.2,177.3 249.6,177.1 253.0,176.9 256.3,176.7 259.7,176.4 263.0,176.0 266.4,175.7 269.8,175.3 273.1,174.8 276.5,174.3 279.8,173.7 283.2,173.1 286.6,172.4 289.9,171.7 293.3,170.8 296.6,169.9 300.0,168.9 303.4,167.8 306.7,166.5 310.1,165.1 313.4,163.6 316.8,161.9 320.2,160.0 323.5,157.8 326.9,155.3 330.2,152.6 333.6,149.4 337.0,145.7 340.3,141.5 343.7,136.5 347.0,130.5 350.4,123.3 353.8,114.5 357.1,103.5 360.5,89.2 363.8,70.1 367.2,43.3" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="226.1" cy="177.8" r="7" fill="#34d399"/><text x="82" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="226" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">53%</text><text x="367" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">95%</text><text x="42" y="171" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="42" y="130" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="42" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="226" y="160" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3,5: a mais nova</text><text x="100" y="40" font-size="15" fill="#facc15" text-anchor="start">falta notícia</text><text x="338" y="100" font-size="15" fill="#fb8b8b" text-anchor="end">fila cheia</text><text x="212" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">ocupação do consumidor</text></svg>
```

A cópia mais nova aparece com o consumidor ocupado só 53% do tempo. Publicar até lotá-lo entrega mais mensagens e notícias mais velhas. O modelo supõe atendimento em ordem de chegada e aleatoriedade que o seu sistema pode não ter, e por isso o número 53% não se transporta. A forma em U, sim, serve de alerta. Quando a mensagem traz o estado completo, há um conserto que a notificação não oferece: juntar as mudanças da mesma ficha e atender só a última. É a ideia de [aula:compactar].

# linhas
## Conte quem precisa mudar junto
"Acoplado" e "desacoplado" viram opinião se ninguém disser em relação a quê. Uma conta pequena ajuda: para cada mudança provável, quantos sistemas precisam ser alterados? Use a secretaria e $n$ ouvintes.

| Mudança | Aviso com pergunta | Estado na mensagem | Comando a cada um |
|---|---|---|---|
| Surge um ouvinte novo | 1, o novo | 1, o novo | 2, o novo e a secretaria |
| A secretaria muda o jeito de guardar a rua | 1, se a API de consulta não mudar | 1, se a mensagem não mudar | 1 |
| Muda o significado de "rua" | até $n + 1$ | até $n + 1$ | até $n + 1$ |
| Um ouvinte passa a precisar do CEP | 1 ou 2 | 2, ele e a secretaria | 2 |
| A secretaria troca de endereço na rede | até $n + 1$ | 1, a secretaria | 1 |

Nenhuma coluna ganha em todas as linhas. A terceira é igual para as três: **quando o significado muda, não há mensagem que proteja**. A conta é da aula e serve para uma conversa de equipe. Troque as linhas pelas mudanças que o seu sistema sofreu no último ano, com as datas. Se a mudança mais frequente é "um ouvinte precisa de mais um campo", o estado enxuto vai incomodar. Se é "chegou mais um ouvinte", o comando vai.

## Mensagem 1: quanto cabe em um aviso
"A aluna 7 mudou de endereço" já traz mais do que o mínimo. A norma de troca de dados de saúde FHIR separou três degraus de conteúdo para o que chama de assinatura: **vazio**, **só o identificador** e **recurso completo** [@fhirassinatura]. Quem assina declara qual quer. O capítulo ainda tem estado de rascunho na versão 5, publicada em 2023, e serve aqui como vocabulário.

Os degraus existem por segurança, e não por economia. A norma recomenda que o servidor possa limitar certos clientes ao identificador. Quem recebe só o identificador volta ao servidor, e a permissão é conferida **no momento da leitura** [@fhir2023]. O aviso pode vazar sem que o exame vaze junto.

A volta também protege quem recebe. Um aviso falso com o resultado dentro pode enganar um hospital. Um aviso falso sem conteúdo leva o hospital a perguntar ao lugar certo. A mesma norma aponta o avesso: alguém pode mandar muitos avisos falsos para fazer os clientes derrubarem o servidor com perguntas [@fhir2023]. É a manada da parte anterior, provocada de propósito.

O Brasil tem um exemplo público do degrau do meio. No Open Finance, o banco avisa a empresa iniciadora de que um pagamento mudou de situação. Na especificação da API de aviso, versão 1.0.0, o identificador do pagamento vai no endereço da chamada. O corpo traz um único campo: a data e a hora do evento [@ofwebhook]. A nova situação não vem. Para sabê-la, a iniciadora precisa consultar a API do banco, com as próprias credenciais. A última frase é dedução da aula a partir do que o corpo não contém.

## Mensagem 2: completa é melhor que parcial, e dá para provar
"Mudou para a rua Ipê, versão 2" pode ser escrita de dois modos. A mensagem **completa** repete a ficha inteira como ela ficou. A **parcial** traz só o campo alterado. A parcial é menor e mais tentadora. A regra do desafio, "só troque quando a versão for maior", funciona com uma e falha com a outra.

::: teorema A mensagem completa perdoa quase tudo
Se cada mensagem traz a versão e a ficha completa, e o consumidor só troca a cópia por versão maior, então, depois de qualquer sequência de entregas, a cópia é igual à ficha da **maior versão entregue**. A ordem, as repetições e as perdas de versões anteriores não alteram o resultado.
:::

::: demonstracao
Seja $v$ a versão guardada. A regra faz $v \leftarrow \max(v, w)$ a cada entrega de versão $w$, e a cópia acompanha $v$, porque a mensagem vencedora traz a ficha toda. Partindo de $v = 0$, depois de entregas $w_1, \dots, w_n$, vale $v = \max(w_1, \dots, w_n)$. O máximo de um conjunto não depende da ordem em que os elementos aparecem nem de quantas vezes cada um aparece. A ficha guardada é a que veio com essa versão.
:::

Com a parcial, a prova quebra na frase "a mensagem vencedora traz a ficha toda". O programa testa todas as entregas possíveis de três versões, com até quatro mensagens, incluindo repetidas e fora de ordem.

```python rodar
from itertools import product

completas = {
    1: {"rua": "A", "fone": "11"},
    2: {"rua": "Ipê", "fone": "11"},
    3: {"rua": "Ipê", "fone": "22"},
}
parciais = {
    1: {"rua": "A", "fone": "11"},
    2: {"rua": "Ipê"},
    3: {"fone": "22"},
}


def aplicar(entregas, mensagens):
    copia, guardada = {}, 0
    for versao in entregas:
        if versao > guardada:
            copia = {**copia, **mensagens[versao]}
            guardada = versao
    return copia


def contar(mensagens, exige):
    certos = total = 0
    for tamanho in range(1, 5):
        for entregas in product([1, 2, 3], repeat=tamanho):
            if exige <= set(entregas):
                total += 1
                fim = aplicar(entregas, mensagens)
                certos += fim == completas[3]
    return f"{certos} de {total}"


print("completa, a última chegou:", contar(completas, {3}))
print("parcial, a última chegou:", contar(parciais, {3}))
print("parcial, todas chegaram:", contar(parciais, {1, 2, 3}))
```

Com a ficha completa, receber a última versão resolve 90 casos em 90. Com a parcial, a mesma regra acerta 32. Mesmo quando **todas** as mensagens chegam, ela acerta metade, porque uma versão antiga que atrasou é descartada levando o campo que só ela tinha.

Isso não proíbe a mensagem parcial. Diz o que ela exige a mais: ordem, nenhuma perda e nenhuma repetição, por ficha. Quem garante isso é a infraestrutura de [aula:chave] e [aula:idem], e a garantia tem preço. As propriedades usadas na prova, e quando a versão maior não é critério suficiente, estão em [aula:crdt].

Duas organizações escreveram essa escolha como regra. O guia público da Zalando, loja europeia, manda que o evento de mudança de dado traga a entidade completa e uma informação explícita de ordem [@zalando]. A recomendação WebSub do W3C obriga o distribuidor a entregar o conteúdo inteiro e só permite reduzir a uma diferença quando o formato do conteúdo suporta isso [@websub2026].

A mensagem completa tem um limite físico. O GitHub informa que os avisos dele têm teto de 25 MB, e que um evento maior que isso **não é entregue** [@github2026]. Sem o conteúdo e sem o aviso, quem recebe não descobre a falta. A especificação CloudEvents sugere, por segurança entre produtos, não passar de 64 KiB [@cloudevents]. Para conteúdo grande, a saída é guardar o arquivo em outro lugar e mandar o endereço dele. A mensagem volta a ser uma notificação, por decisão e não por acaso.

## A prova tem uma condição escondida: uma só mão escreve
O teorema fala em "maior versão" como se os números viessem de um lugar só. Se vierem de dois, ele não se aplica.

Imagine que o financeiro também possa corrigir o endereço, quando um boleto volta. A secretaria publica "rua Ipê, versão 2". No mesmo minuto, o financeiro publica "rua Jatobá, versão 2". Partituras recebe as duas, em alguma ordem, e fica com a primeira. O transporte recebe na ordem inversa e fica com a outra. As duas cópias obedeceram à regra e discordam **para sempre**. Nenhuma mensagem se perdeu.

Usar a hora no lugar do número não resolve. Relógios de máquinas diferentes discordam, como mostra [aula:relogio], e vence quem tem o relógio adiantado.

A saída mais barata é organizar, e não calcular. **Cada campo tem um único sistema que o escreve.** O financeiro que descobriu um endereço errado envia um comando: "corrija o endereço da aluna 7, o boleto voltou". A secretaria decide, dá o número da versão e publica. É o arranjo do dono que recebe pedidos, da mensagem 3. O artigo da Unisinos cita a mesma cautela, com o nome de escritor único, como forma de lidar com a perda de controle da consistência [@lazzari2022, p. 9]. Quando dois precisam mesmo escrever ao mesmo tempo, o problema muda de nome e vai para [aula:crdt].

Faça o teste na sua cópia: para cada campo, escreva quem pode alterá-lo. Duas respostas na mesma linha são um defeito que ainda não apareceu.

## Escolher campo por campo dá errado
"Ponha na mensagem os campos que valem a pena" parece um conselho completo. Uma equipe o segue avaliando um campo de cada vez, e o resultado pode ser o pior possível. O motivo: quem precisa de dois campos e recebe um **continua tendo de perguntar**.

Suponha três ouvintes. Partituras precisa de rua e telefone. Financeiro precisa de rua e turma. O sistema de carteirinhas precisa da foto, e quase nunca. O programa calcula os bytes médios por mudança para cada conjunto de campos, com o modelo da parte anterior. Os números são inventados.

```python rodar
from itertools import combinations

tamanho = {"rua": 60, "fone": 20, "foto": 5_000, "turma": 30}
pergunta = 400
ouvintes = {
    "partituras": ({"rua", "fone"}, 3.0),
    "financeiro": ({"rua", "turma"}, 1.0),
    "carteirinha": ({"foto"}, 0.05),
}


def custo(campos):
    total = len(ouvintes) * sum(tamanho[c] for c in campos)
    for precisa, usos in ouvintes.values():
        if not precisa <= campos:
            chance = usos / (usos + 1)
            volta = sum(tamanho[c] for c in precisa)
            total += chance * (pergunta + volta)
    return total


def melhor():
    todos = [set(g) for n in range(5) for g in combinations(sorted(tamanho), n)]
    return min(todos, key=custo)


for campos in [set(), {"rua"}, {"fone"}, {"rua", "fone"}, melhor(), set(tamanho)]:
    print(f"{custo(campos):7.0f}", sorted(campos))
```

Sem campo nenhum, 862 bytes. Pôr só a rua piora: 1.042. Pôr só o telefone também piora: 922. Quem testasse um por vez concluiria que o aviso vazio é ótimo e pararia. Os dois juntos custam 742, e os três, 587. A foto, que uma pessoa acrescenta "já que estamos mexendo", leva a conta a 15.330.

Em termos gerais, cada ouvinte traz uma economia que só aparece quando *todos* os campos dele estão presentes, e cada campo traz um custo fixo. Escolher o melhor conjunto é achar o de maior valor em que, para contar um ouvinte, é obrigatório contar os campos de que ele precisa. Jean-Claude Picard estudou a forma geral desse problema em 1976, com o nome de fechamento máximo de um grafo [@picard1976]. A ligação com mensagens é da aula.

A regra que sai daí é curta: **decida por ouvinte inteiro, e não por campo**. Ou a mensagem atende a tarefa dele por completo, ou não vale carregar parte dela.

## Mensagem 3: um comando é uma conversa
"Troque o crachá da aluna 7" não termina quando é entregue. Entre o envio e o crachá pronto, há pelo menos quatro respostas possíveis.

```svg alt="Estados de um comando. De enviado, uma seta leva a aceito e outra a recusado. De aceito, uma seta leva a feito e outra a não deu. De enviado e de aceito, o prazo pode vencer" legenda="Siga a partir do topo. Verde é o fim desejado. As caixas vermelhas também são respostas: sem elas, quem pediu fica esperando. O relógio lembra que o silêncio precisa de prazo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="130" y="14" width="140" height="42" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="41" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">enviado</text><path d="M166 56L104 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M114.9 96.4L104 98L109.5 88.5" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><path d="M234 56L296 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290.5 88.5L296 98L285.1 96.4" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><rect x="24" y="102" width="140" height="42" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="94" y="129" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">aceito</text><rect x="236" y="102" width="140" height="42" rx="10" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="306" y="129" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">recusado</text><text x="306" y="166" font-size="15" fill="#a9b7c6" text-anchor="middle">“sem responsável”</text><path d="M74 144L74 190" stroke="#a9b7c6" stroke-width="2.5"/><path d="M78.8 180.1L74 190L69.2 180.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><path d="M130 144L228 190" stroke="#a9b7c6" stroke-width="2.5"/><path d="M221.1 181.5L228 190L217.0 190.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><rect x="14" y="194" width="130" height="42" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="79" y="221" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">feito</text><rect x="182" y="194" width="130" height="42" rx="10" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="247" y="221" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">não deu</text><circle cx="352" cy="214" r="19" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><path d="M352 202V214L361 220" fill="none" stroke="#c084fc" stroke-width="2.5" stroke-linecap="round"/><text x="352" y="254" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">prazo</text><text x="160" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">silêncio também precisa de um fim</text></svg>
```

Três confusões custam caro aqui.

**Entregue não é aceito.** A confirmação da fila diz que a mensagem está guardada. Nada diz sobre a biblioteca ter alguém que troque crachás. No caso do violino, a resposta útil foi "recusado, sem responsável", e ela só existe se o comando tiver um destino que saiba recusar.

**Aceito não é feito.** Quem aceita na hora e trabalha depois precisa dar um número ao pedido, para que os dois lados falem da mesma coisa amanhã. O fato "crachá trocado" pode então circular como evento, com o número do pedido dentro. Comando na ida e evento na volta é um par que funciona bem.

**Silêncio não é recusa.** Sem resposta, quem pediu não sabe se a mensagem se perdeu, se o trabalho está em curso ou se já terminou. É o tema de [aula:falhaparcial]. O prazo não elimina a dúvida. Ele decide o que fazer com ela.

O comando também muda **quem escreve o contrato**. O formato de um evento pertence a quem publica, que conhece o fato. O formato de um comando pertence a quem recebe, que sabe do que precisa para agir. Na escola: a secretaria decide como descreve uma mudança de endereço; a biblioteca decide o que é preciso informar para buscar um violino.

Helland mostrou o arranjo completo com o mesmo exemplo desta aula. No que ele chama de *coleção compartilhada*, como o cadastro de clientes, um único serviço é dono dos dados. Ele publica versões de tempos em tempos e recebe **pedidos** de mudança, que pode negar. Trocar o endereço de um cliente, lembra ele, não é regravar um campo: pode mexer em imposto, em região de venda e em entregas a caminho [@helland2005, p. 6]. Comando entra, estado versionado sai. Os outros sistemas têm cópia e não têm caneta.

## Prazo e identidade mudam conforme a mensagem
As três mensagens envelhecem de modos diferentes, e a infraestrutura não sabe disso sozinha.

| Mensagem | Chegou um dia atrasada: o que fazer? | O que conferir de quem enviou |
|---|---|---|
| Notificação | perguntar o valor atual, que cobre o atraso | se veio mesmo da origem |
| Estado | aplicar se a versão for maior | se veio da **única** origem que pode escrever |
| Comando | **não executar** sem olhar o prazo | se quem pede tem **permissão** para pedir |

A última linha evita acidentes. "Busque o violino até sexta", lido na segunda seguinte porque a fila ficou parada, talvez já tenha sido resolvido por telefone. Um fato atrasado ainda é verdade. Um pedido atrasado pode ter deixado de ser desejado. Todo comando deveria levar a validade, e quem recebe deveria responder "vencido" em vez de obedecer.

A terceira coluna separa duas perguntas de segurança. Para um evento, importa a **autenticidade**: isto aconteceu mesmo? Para um comando, importa também a **autorização**: esta pessoa pode mandar isso? Um sistema que trata tudo como evento tende a conferir só a primeira. Se "elimine a aluna 7" entra pelo mesmo cano das notícias, qualquer programa com permissão de publicar ganhou permissão de apagar.

## Quem ouve: a lista que o desenho não mostra
A quarta linha diz quem ouve e do que precisa. Em um sistema de verdade, essa lista costuma não existir. Quem publica não a conhece, por projeto. Garlan e Shaw já apontavam a consequência: o efeito de anunciar depende de quais ligações existem naquele momento [@garlan1994, p. 10-11].

Para um fato, não conhecer é uma qualidade. Para uma mudança de formato, é um risco. As duas coisas convivem se a lista morar **fora do código**: um registro com o nome da mensagem, quem publica, quem ouve, para qual tarefa e qual campo usa. O guia da Zalando segue esse caminho e trata a definição de um evento como parte da interface pública do serviço, com regras de compatibilidade [@zalando]. A evolução do formato é assunto de [aula:schemareg].

## Um ouvinte novo chega sem passado
Em março, a escola compra um sistema de transporte, que também precisa do endereço das alunas. Ele começa a ouvir hoje. Que rua ele tem de Beatriz? Nenhuma, até ela se mudar de novo.

Com notificação, o problema fica na origem: o sistema novo faz 400 perguntas no primeiro dia, e a secretaria precisa aguentar. Com transferência de estado, falta uma carga inicial. A dúvida é frequente: repetir eventos passados, por causa de um serviço novo ou de uma falha, respondeu por 8,96% dos desafios contados por Laigner e colegas [@laigner2024, p. 22].

A carga inicial tem uma armadilha de ordem. Se o sistema novo copia as 400 fichas e *depois* começa a ouvir, perde o que mudou durante a cópia. Se começa a ouvir e *depois* copia, a ficha copiada pode apagar uma mudança mais nova. A regra da versão resolve o segundo caso sem esforço extra: comece a ouvir, copie, e troque só por versão maior. A mesma prova da mensagem completa garante o resultado, porque a carga é mais uma entrega fora de ordem.

O New York Times escolheu guardar tudo no registro, e um consumidor novo lê desde o começo [@svingen2017]. Guardar só a última versão de cada ficha é outra opção, mais barata e melhor para dado pessoal: [aula:compactar].

## Quem perde uma mensagem não descobre sozinho
A quinta linha fala do custo de perguntar. Existe um custo maior: não saber que é preciso perguntar. O desafio terminou com uma pista, notar o salto da versão 1 para a 3. A pista funciona até a última mensagem.

::: teorema A última perda é invisível
Um consumidor que só observa as mensagens que recebe não consegue detectar a perda da **última** mudança de uma ficha.
:::

::: demonstracao
Compare duas histórias. Na primeira, a origem publicou as versões de 1 a $k$, e todas chegaram. Na segunda, publicou de 1 a $k+1$, e a última se perdeu. O consumidor recebeu exatamente as mesmas mensagens nas duas. Qualquer regra que dependa só do que ele recebeu dá a mesma resposta nas duas. Na primeira, a resposta certa é "estou em dia"; na segunda, é "falta uma". A regra erra em pelo menos uma.
:::

A prova ignora o relógio de propósito. Se a origem prometer falar de tempos em tempos, o silêncio vira informação. A saída, então, tem de vir da origem, e há três formas: um sinal periódico com a última versão, uma carga completa de vez em quando ou um **resumo** de tudo o que existe, para comparar.

O Banco Central publicou uma solução do terceiro tipo. O DICT é o diretório das chaves Pix. Cada instituição mantém a própria base com as chaves dos seus clientes, e as duas precisam coincidir. Cada chave, com os dados ligados a ela, gera um número de 256 bits. O **verificador de sincronismo** junta os números de todas as chaves de um tipo com a operação *ou exclusivo*, bit a bit [@dictapi]. A instituição envia o seu resultado, e o diretório responde se confere. Se não confere, há um registro das mudanças e um arquivo com todos os números, para achar a diferença. A correção é feita na base da instituição, porque a do diretório é a que vale [@dictmanual, p. 61-62].

O histórico de versões do manual registra que a verificação não precisa ser diária: o intervalo máximo é de 36 horas [@dictmanual, p. 129]. Quem desenhou o arranjo aceitou por escrito que cópias divergem, e marcou de quanto em quanto tempo isso precisa ser descoberto.

O programa imita a ideia com as 400 fichas da escola, números de 32 bits e as 12 mudanças perdidas da parte "Decida você". É uma simulação, sem ligação com o DICT.

```python rodar
from hashlib import sha256


def marca(aluna, rua):
    texto = f"{aluna}&{rua}".encode()
    return int(sha256(texto).hexdigest()[:8], 16)


def resumo(copia):
    total = 0
    for aluna, rua in copia.items():
        total ^= marca(aluna, rua)
    return total


def cadastro():
    return {n: f"rua {n % 40}" for n in range(1, 401)}


def diferentes(a, b):
    return [n for n in a if marca(n, a[n]) != marca(n, b[n])]


origem, copia = cadastro(), cadastro()
print("no começo:", resumo(origem) == resumo(copia))

for aluna in range(1, 13):
    origem[aluna] = "rua Nova"
print("12 perdidas:", resumo(origem) == resumo(copia))
print("fichas a corrigir:", len(diferentes(origem, copia)))

corrido, nova = resumo(copia), marca(401, "rua Sol")
print("somou uma vez, mudou:", corrido ^ nova != corrido)
print("somou duas, mudou:", corrido ^ nova ^ nova != corrido)
```

Um número pequeno acusou a diferença, e a comparação ficha a ficha achou as 12. Sem trafegar 400 endereços para perguntar "estamos iguais?".

As duas últimas linhas mostram uma armadilha. O *ou exclusivo* não liga para a ordem, o que é ótimo. E somar o mesmo número duas vezes desfaz a soma. Quem atualiza o resumo a cada mensagem e recebe uma repetida fica com o resumo errado e a cópia certa. A proteção é decidir primeiro se a mensagem é nova, com a regra da versão, e só então mexer no resumo.

Quão confiável é o "confere"? Se as bases diferem, os números que sobram, por estarem em uma e não na outra, precisariam se anular. Tratando esses números como sorteios independentes e uniformes de 256 bits, o resultado da operação também é uniforme, e a chance de dar zero é $2^{-256}$. Com os 32 bits do nosso programa, seria uma em 4,3 bilhões.

# quebre
## O pedido com roupa de notícia tem nome e tem sinais
O violino que ninguém buscou é uma armadilha descrita por Fowler: a origem espera que alguém aja, deveria mandar um comando, e escreve a mensagem como evento [@fowler2017]. O caso é comum na prática. Nas perguntas analisadas por Laigner e colegas, o segundo uso mais frequente dos eventos foi conduzir um processo por vários serviços, com 66 perguntas. O grupo observa que, nesse uso, o evento funciona como um comando, e quem o envia espera que o trabalho termine [@laigner2024, p. 15-16].

Quatro perguntas denunciam o disfarce antes que o violino suma.

1. Se **ninguém** ouvir, alguém vai reclamar? Quem reclama é quem deveria ter pedido.
2. O nome está no imperativo, no futuro ou com "precisa"? Fato se escreve no passado.
3. Existe **um** ouvinte certo, e dois causariam estrago? Dois buscariam o mesmo violino. Pedido tem um destino.
4. A origem guarda um estado do tipo "aguardando" depois de publicar? Quem aguarda pediu.

Uma resposta afirmativa é um alerta. Duas são quase um diagnóstico. A lista é da aula e não foi validada em estudo.

O defeito contrário também existe, e se fala pouco dele: o **fato com roupa de pedido**. A secretaria envia "atualize o endereço da aluna 7" a cada um dos três sistemas. São três comandos, e a secretaria volta a conhecer todos. Se um quarto sistema aparecer, ela muda. Se a resposta de quem recebe não interessa a quem envia, era um fato.

## Três organizações sérias recomendam o contrário uma da outra
Quem procura "a melhor prática" encontra conselhos opostos, escritos por gente competente. As páginas foram lidas em 29/12/2026.

| Quem | O que recomenda | Para quem publica |
|---|---|---|
| Stripe, pagamentos | aviso fino: tipo, identificador e endereço para consultar | empresas clientes, fora de casa |
| Zalando, loja | entidade completa e ordem explícita | equipes e plataforma de dados da própria empresa |
| Open Finance Brasil | identificador e hora | instituições diferentes, com consentimento |
| API Pix, Banco Central | os dados do Pix recebido | a empresa que recebeu o dinheiro |

A Stripe oferece os dois formatos e indica o fino para integrações novas. Dá três razões: o conteúdo pode estar velho quando for lido, o formato completo prende o cliente a uma versão da interface, e a consulta traz o valor atual [@stripe2026]. A Zalando pede o contrário, e a razão declarada é reconstruir os dados de cada serviço em outro lugar [@zalando]. Na API Pix, o aviso leva a lista dos Pix recebidos, e o esquema de cada um exige identificador, valor e horário [@pixapi].

::: debate Aviso fino ou estado completo?
**A favor do fino.** Uma fonte só. Permissão conferida a cada leitura. Formato que quase nunca muda.

**A favor do completo.** Ninguém depende da origem no ar. A história chega inteira. A origem não atende a manada.

**O que separa os dois lados, na leitura da aula.** Quem recomenda o fino publica para *estranhos*: não controla quantos são, que versão usam nem o que farão com o dado. Quem recomenda o completo publica para *gente de casa*, que precisa trabalhar sem ela. O Pix recebido é um caso à parte: o fato é pequeno, não muda mais, e a tarefa de quem recebe, entregar o produto, cabe nele. Nenhum dos quatro errou. Cada um respondeu a outra pergunta.
:::

A orientação da Microsoft para o estilo expõe os dois preços lado a lado e lembra que dá para misturar no mesmo sistema quando se controla quem consome [@microsoft2026]. É o que o desenho da escola faz: estado para o endereço, aviso para o que é raro ou delicado.

Uma saída intermediária combina os dois: mandar o aviso com a versão e os campos que **todos** usam, e deixar o resto para consulta. Ela herda o melhor e o pior de ambos. Funciona quando a lista de tarefas é conhecida. Sem a lista, os "campos que todos usam" crescem até virarem o estado completo, sem que ninguém tenha decidido isso.

## Um jornal que trocou avisos por estado, contado por quem trocou
O New York Times publicou em 2017 como mudou a distribuição do que publica. Antes, cada sistema produtor tinha uma API para consulta e um canal de avisos de novidade. Quem consumia recebia o aviso e voltava para buscar. É a mensagem 1 da nossa folha, em escala de jornal.

O relato lista os problemas. As APIs vinham de equipes e épocas diferentes, com nomes diferentes para a mesma coisa. Cada consumidor precisava conhecer todas. E quem precisava do acervo inteiro, como a busca, não tinha de onde reconstruí-lo com o passado e o presente juntos [@svingen2017].

A troca foi publicar cada item em um registro único e ordenado, com tudo desde 1851, em um formato comum. Os consumidores passaram a montar as próprias cópias lendo dali. Há ainda um segundo registro, em que cada artigo viaja com tudo de que depende, para quem não quer juntar as partes [@svingen2017].

Três ressalvas. Quem conta é um diretor de engenharia do próprio jornal, no site da empresa que vende o suporte ao Kafka, a ferramenta usada. O texto não traz medida de custo nem de defeitos. E o acervo tinha uma qualidade rara: menos de 100 GB, quase todo público, sem ninguém pedindo para ser esquecido. O endereço de Beatriz não tem essa qualidade.

## O que foi medido sobre eventos e manutenção
Luan Lazzari e Kleinner Farias, da Unisinos, no Rio Grande do Sul, construíram a mesma aplicação duas vezes, com eventos e com chamadas REST, e acrescentaram uma funcionalidade por vez em cinco cenários. Compararam dez métricas.

A versão com eventos separou melhor os interesses: menos classes e linhas tocadas em cada mudança, com diferenças médias de 40,74% e 48,72%. Na terceira métrica de separação, que conta operações, ela foi pior: 15,2 contra 11,8 em média. A de REST teve menos acoplamento, com diferenças de 70,37% e 85,19% nas duas métricas de dependência, e saiu menor e menos complexa [@lazzari2022, p. 7-9]. O próprio artigo avisa que é um primeiro estudo, com uma aplicação só, e que falta análise estatística rigorosa [@lazzari2022, p. 10].

O achado incomoda o discurso comum. "Eventos desacoplam" foi verdade para o espalhamento de cada mudança e falso para a contagem de dependências. O artigo nota que os valores de dependência com eventos são bem altos já na primeira versão, e aponta as classes auxiliares que os serviços compartilham. A dependência não sumiu; foi para a mensagem e para o código que a trata.

Um relato de dentro de um projeto real aponta na mesma direção. Um grupo da PUC-Rio substituiu um sistema antigo que acompanhava frotas de caminhões por serviços movidos a eventos. A manutenção e o isolamento de falhas melhoraram. A quantidade de tecnologias e o fluxo de dados complexo foram sentidos como desvantagens [@laigner2020]. Aqui o método é a pesquisa-ação, em que quem estuda também constrói.

## A cópia que muita gente faz sem a proteção
Transferir estado exige versão e regra de troca, como a prova mostrou. Isso é feito? Laigner e colegas examinaram o código de projetos abertos de microsserviços. Dos nove que analisaram para replicação por eventos, em sete acharam trechos que supõem uma entrega com garantias fracas. As atualizações de um mesmo objeto costumavam sair em ordem, e nada garantia a ordem entre objetos diferentes [@laigner2021, p. 5-6].

São poucos projetos, e projetos abertos podem ser mais didáticos que os de produção. O achado serve como lista de conferência. Em cada cópia do seu sistema, procure o número da versão. Se ele não existe, a cópia depende de sorte.

O outro desvio é de linguagem. Em sua tese, Laigner nota que as mensagens entre componentes ora correspondem a dados, ora a operações que alguém deve executar, e tudo leva o nome de evento [@laigner2025, p. 2]. A palavra única esconde duas obrigações diferentes.

## "Alguns segundos de atraso" precisa virar uma promessa que se mede
A decisão da primeira passada aceitou "alguns segundos de atraso" entre as cópias. Dito assim, ninguém sabe quando a promessa foi quebrada. Três perguntas a transformam em algo que se verifica.

**Atraso de quê?** Há dois relógios. O *atraso de entrega* vai do fato até a cópia aplicada. A *idade da cópia* é quanto tempo passou desde o último sinal de que ela está em dia. Uma ficha que não muda há dois anos tem atraso de entrega de dois segundos e pode estar errada há um mês, se a última mudança se perdeu. Medir só o primeiro esconde justamente a perda invisível.

**Atraso para quem?** Partituras suporta uma hora: as entregas saem duas vezes por dia. O financeiro suporta um dia. Uma promessa única, "cinco segundos para todos", custa caro e não ajuda ninguém. Escreva uma por tarefa.

**O que acontece quando estoura?** Se a cópia de Ravi está sem confirmação há três horas, ele pode entregar mesmo assim, ligar para a secretaria ou esperar. A escolha é de negócio, e precisa estar decidida antes da quinta-feira.

Um exemplo preenchido, com números inventados: "Em 99% das mudanças de endereço, partituras aplica em até 10 minutos. A cópia é conferida a cada 24 horas. Sem conferência há 36 horas, a etiqueta de entrega sai com o aviso *confirmar endereço*." A frase tem medida, prazo e consequência. As duas primeiras partes aparecem também no arranjo do DICT. A forma de escrever esse tipo de meta está em [aula:frescor].

## O teste que passa com a mensagem errada
Cada mensagem falha de um jeito, e o teste comum não vê. O teste comum publica uma mensagem, espera e confere o resultado. Ele passa nos três desenhos e não prova nada sobre nenhum.

| Mensagem | O teste que falta | O que ele revela |
|---|---|---|
| Notificação | publicar com a origem desligada | a tarefa para, repete ou some? |
| Notificação | publicar três mudanças antes de o consumidor ligar | a história importava? |
| Estado | entregar em ordem trocada, duas vezes, e pular uma | a cópia termina igual à origem? |
| Estado | apagar uma mensagem e esperar | quem percebe, e em quanto tempo? |
| Comando | enviar sem ninguém do outro lado | quem pediu fica sabendo? |
| Comando | entregar depois do prazo | é executado mesmo assim? |

A terceira linha cabe em um programa, como o da mensagem completa: gere todas as ordens de três ou quatro mensagens e compare o final. A quarta e a quinta pedem um ambiente montado e uma pessoa olhando o relógio. Faça essas duas uma vez por semestre, com data marcada. A pergunta "quem ficou sabendo?" costuma ter uma resposta desconfortável na primeira vez.

## Cada desenho manda a conta para uma equipe diferente
O conteúdo da mensagem distribui trabalho, e raramente alguém diz isso em voz alta.

- Na **notificação**, a origem paga. Ela atende as perguntas, dimensiona o serviço para o pico depois do aviso e é acordada quando a consulta falha.
- Na **transferência de estado**, quem consome paga. Ele guarda, protege, compara e corrige a cópia.
- No **comando**, quem recebe paga pela resposta, e quem envia paga por acompanhar.

Daí sai uma previsão, que é da aula: se cada equipe escolher sozinha, a origem vai preferir publicar o estado completo e se livrar das perguntas. Quem consome vai pedir "mais um campo", que para ele é gratuito. As duas pressões empurram a mensagem para o mesmo lado, o do crescimento, e ninguém está sendo descuidado. O custo que sobra, o da exposição de dados pessoais e o do formato que não se pode mais mudar, não pertence a equipe nenhuma.

Há três contrapesos possíveis. O primeiro é um teto de tamanho combinado. O segundo é uma pessoa que responde pela mensagem e pode dizer não. O terceiro é a revisão anual em que cada campo precisa de um ouvinte que o defenda. O desenho das equipes costuma vencer o desenho do sistema, como mostra [aula:conway]. Vale combinar o contrapeso antes de escolher o conteúdo.

## A mudança foi anunciada a três ouvintes, e havia quatro
Uma cooperativa de apicultores recebe tambores de mel. A balança publica "lote pesado", com o produtor e os quilos, e quem precisa escuta. A história abaixo durou nove dias. A cooperativa, as pessoas e os números são fictícios.

- **Dia 1.** Germano, da recepção, corrige um incômodo antigo: o campo `kg` trazia o peso bruto, com o tambor. Passa a trazer o líquido. Ele avisou com três semanas de antecedência os três ouvintes do registro: estoque, laboratório e transporte.
- **Dias 2 a 6.** Tudo normal nos painéis.
- **Dia 7.** Belmiro, produtor, pesa o mel em casa antes de entregar. Ele liga: "faltam 18 quilos em cada tambor". A atendente responde que o sistema está certo.
- **Dia 8.** Mais onze ligações. Cleonice, dos pagamentos, para e relê o próprio programa. Há dois anos ela escuta "lote pesado" e desconta 18 quilos do tambor. Agora o desconto é feito duas vezes.
- **Dia 9.** A soma: 212 tambores, 3.816 quilos, R\$ 45.792 que 64 famílias deixaram de receber.

A ficha desta aula pede "quem ouve e para quê". Estava preenchida. Faltava Cleonice.

### Por que ela não se registrou
Entrar na lista exigia um formulário e a aprovação de um comitê que se reunia a cada três semanas. Dois anos antes, a safra estava chegando, e ler o evento não pedia licença a ninguém. Ela resolveu um problema real em uma tarde e contou a um colega que depois saiu.

Germano fez o que a regra mandava, e fez bem. Ao saber do quarto ouvinte, disse: "se não está na lista, não é problema meu". A frase é dura e tem lógica: quem escuta sem avisar tira de quem publica a chance de cuidar.

Christopher Bogart e colegas ouviram a mesma conversa em 28 entrevistas com quem mantém pacotes de software aberto. A maioria evitava quebrar os programas dos outros quando podia. Muitos avisavam com antecedência, mantinham as duas versões ou procuravam as pessoas uma a uma. E um deles contou que quem sofre em silêncio, sem saber como alcançá-lo, é como a árvore que cai na floresta sem fazer barulho [@bogart2016, p. 5 e 6]. Os autores comparam três comunidades e mostram que cada uma distribui de um jeito o custo da mudança: em uma, quem muda trabalha mais; em outra, quem usa que se cuide [@bogart2016, p. 6 e 7].

São pacotes públicos, em que quem publica não pode obrigar ninguém. Dentro de uma cooperativa, dá para **escolher** a distribuição. Germano e Cleonice estavam brigando sobre uma regra que a casa nunca escreveu.

### Depois de pagar, decidir quem se cuida
Primeiro veio o dinheiro. As famílias receberam a diferença em dois dias, com uma carta que dizia a causa e trazia a conta de cada tambor. Só depois se discutiu a regra.

Germano queria: ouvinte não registrado corre o próprio risco. Cleonice queria: ninguém muda um campo sem o aceite de todos. A primeira poupa quem publica e deixa o erro cair em Belmiro, que não escolheu nada. A segunda protege Belmiro e dá a qualquer ouvinte o poder de travar a balança.

Escolheram um caminho com mais trabalho. Mudança de significado ganha **campo novo**: `kg_bruto` e `kg_liquido` convivem por 60 dias. O registro passou a levar cinco minutos, sem comitê. E houve uma semana de anistia: "diga o que você escuta, e ninguém vai perguntar por que não disse antes".

Apareceram mais cinco ouvintes. Um deles alimentava o relatório que a diretoria mostra ao banco.

O custo ficou com Germano. São 60 dias com dois campos, e a balança tem nove destinos para considerar, em vez de três. Ele disse que preferia não saber. Foi uma frase honesta: a ignorância dele era confortável, e quem pagava por ela era outra pessoa.

**Um degrau acima.** Uma principal trata cada ouvinte escondido como um defeito do registro, e mede quantos minutos custa se declarar. Uma diretora lembra que o comitê de três semanas nasceu de um pedido dela por controle. O controle existia no papel, e seis áreas tinham aprendido a passar por fora em silêncio. Se a anistia tivesse virado punição, a lista voltaria a ter três nomes, e todos os relatórios diriam que estava completa.

::: exercicio A mensagem da anistia
Escreva o aviso que convida as áreas a declarar o que escutam. Até seis frases. Quem lê precisa acreditar que não haverá cobrança.
:::
::: solucao
Uma versão: "Na semana passada, 64 famílias receberam a menos porque uma leitura do evento da balança não estava na nossa lista. A falha foi do registro, que levava três semanas. Agora ele leva cinco minutos. Até sexta, diga qual evento a sua área lê e para quê; o que for declarado ganha aviso de mudança com 60 dias. Não vamos perguntar desde quando nem por que não foi dito, e a diretora assina esta mensagem comigo. Depois de sexta, mudanças seguem a lista, e quem ficar de fora pode ser surpreendido."

**Correção, de 0 a 5.** Conta o que aconteceu sem nomear quem escutava (1). Assume a parte da regra antiga (1). Diz o que a pessoa ganha ao se declarar (1). Promessa de não cobrar com alguém que pode cumpri-la (1). Diz o que muda depois do prazo (1). Se houver suspeita de uso indevido de dado pessoal, a promessa não cabe a você: o assunto vai à pessoa encarregada da proteção de dados.
:::

## Quem paga pela cópia não é quem a pediu
Miguel perguntou o que acontece quando Beatriz pedir para apagar. A lei brasileira responde uma parte. O tratamento deve se limitar ao mínimo necessário para a finalidade. Quem trata os dados deve avisar **de maneira imediata** aqueles com quem os compartilhou sobre correção, eliminação, anonimização ou bloqueio, para que repitam o procedimento, salvo quando isso for comprovadamente impossível ou exigir esforço desproporcional [@lgpd, art. 6º, III, e art. 18, § 6º].

Leia a obrigação com o vocabulário desta aula. "Beatriz pediu a eliminação" é um fato. "Elimine os dados de Beatriz" é um comando: há um dever de fazer, e alguém precisa saber se foi feito. Publicar o primeiro e torcer é repetir o caso do violino com uma obrigação legal. A classificação é da aula, não da lei. Se partituras e financeiro são setores da mesma escola, o compartilhamento de que fala o parágrafo pode nem existir, e o dever de apagar continua sendo da escola inteira. Quem decide isso é a pessoa encarregada da proteção de dados. As bases estão em [aula:lgpd], e a técnica de apagar o que já foi publicado, em [aula:kafkaseg].

A pesquisa brasileira também trabalhou o lado técnico. Leandro Silva, em tese na UFCG, propôs um modelo de publicação e assinatura com peças a mais para controle de acesso, checagem de integridade e guarda de chaves, e o aplicou a medidores de energia e a dados de celulares, que revelam hábitos [@silva2019]. A mensagem mais fácil de copiar é também a mais difícil de recolher.

O custo tem uma distribuição desigual. A equipe de partituras ganha autonomia. A secretaria ganha sossego. O risco de um vazamento em três lugares em vez de um fica com Beatriz, que não participou da reunião. Por isso, na ficha que fecha esta aula, há uma linha para ela.

::: limite Quando nada disso é o seu problema
Um programa só, com um banco só, resolve o endereço da aluna com uma consulta. Não há cópia, versão nem aviso. Antes de escolher entre as três mensagens, pergunte se a separação em sistemas é necessária: [aula:monolito] e [aula:micro]. E se a tela de Dalva espera a resposta, uma chamada direta é mais clara que um comando seguido de um evento.
:::

# agora
## Da classificação à banca
::: exercicio Classifique para cada ouvinte
Uma biblioteca de bairro publica: "O livro 88 foi devolvido." Ouvem: (a) o painel que conta devoluções do dia; (b) o sistema que avisa a próxima pessoa da fila de espera, e que guarda a própria fila; (c) o catálogo público, que mostra em qual estante o livro está. Para cada ouvinte, a mensagem é notificação ou transferência de estado?
:::

::: solucao
(a) É suficiente: ele soma um e pronto. Transferência de estado para o painel. (b) O sistema guarda a fila, e o número do livro diz quem é o próximo. Também é suficiente. (c) Falta a estante. O catálogo precisa perguntar: notificação. A mesma frase recebeu dois nomes. Se só o catálogo precisa da estante, pôr a estante na mensagem atende um ouvinte e obriga os outros a carregá-la.
:::

::: exercicio Ache o ponto de virada
Uma cooperativa de táxi publica a posição de cada carro, que muda 1.800 vezes por hora. Uma central consulta cada carro 6 vezes por hora. Um relatório de cadastro usa a ficha do motorista 40 vezes por dia, e ela muda uma vez a cada 100 dias. A posição ocupa 100 bytes, a ficha, 5.000, e a pergunta, 1.000. Qual desenho gasta menos bytes em cada caso?
:::

::: solucao
Posição: $\mu/\lambda = 6/1.800 \approx 0{,}003$ e $S/q = 100/1.000 = 0{,}1$. Como 0,003 é menor que 0,1, avisar gasta menos. Na prática, nem o aviso compensa: a central pode perguntar quando precisar, sem mensagem nenhuma.

Ficha: usos por mudança $= 40 \times 100 = 4.000$, e $S/q = 5$. Como 4.000 é maior que 5, levar os dados gasta muito menos. A conta não decide sozinha: a ficha tem dado pessoal, e a pergunta seguinte é quais campos o relatório usa.
:::

::: exercicio A mensagem parcial que chegou atrasada
A cópia está na versão 4. Chegam, nesta ordem, as parciais 6 ("telefone 33") e 5 ("rua Sol"). A regra é trocar só por versão maior. O que fica na cópia? Dê dois consertos e o preço de cada um.
:::

::: solucao
A 6 é aplicada, e a cópia vai para a versão 6. A 5 é ignorada, e a rua Sol se perde. Fica a rua da versão 4 com o telefone 33: uma ficha que **nunca existiu** na origem. Conserto 1: mensagens completas. Preço: mais bytes e mais dado pessoal em trânsito. Conserto 2: guardar a 6 até a 5 chegar. Preço: espera, memória e uma decisão sobre quanto esperar quando a 5 não vem. Um terceiro, guardar uma versão por campo, funciona se nenhum campo depender de outro.
:::

::: exercicio Prove o que o resumo não vê
O consumidor compara a cada noite o resumo por *ou exclusivo* com o da origem. Mostre que comparar uma vez por noite não detecta uma cópia que ficou errada às 10h e foi corrigida às 18h. Isso importa?
:::

::: solucao
Às 22h, os conjuntos de números são iguais, e o resumo é função do conjunto. Conjuntos iguais dão resumos iguais, e a comparação diz "confere". Ela não carrega nada sobre o meio do dia. Importa se houve entrega entre 10h e 18h. O resumo mede o **estado**, e não o caminho. Para o caminho, guarde a hora de cada troca na cópia e a versão usada em cada entrega.
:::

::: exercicio Reescreva como conversa
"MatrículaPrecisaDeSala" é publicado pela secretaria de uma escola técnica. O sistema de salas ouve e reserva. Às vezes não há sala, e a turma começa no corredor. Reescreva com as mensagens certas e diga quem escreve cada contrato.
:::

::: solucao
Comando "reserve uma sala para 30 pessoas, terça às 19h", com número do pedido e prazo, enviado ao sistema de salas. O contrato é do sistema de salas, que sabe do que precisa: capacidade, dia, recursos. Respostas: aceito com a sala, ou recusado com o motivo. Depois, o sistema de salas publica o fato "sala 12 reservada para a turma 4", com o número do pedido. Esse contrato também é dele, porque o fato é dele. Se o prazo vencer sem resposta, a secretaria sabe que **não sabe**, e age antes de terça.
:::

## Questão de qualificação: o cadastro que todos copiam
::: exercicio A rede de clínicas Vale do Ipê
Uma rede fictícia tem 12 clínicas e 9 sistemas. O cadastro de pacientes é a origem. Hoje ele publica o cadastro completo, com 46 campos, a cada mudança. Dados do último mês, inventados:

| Fato | Valor |
|---|---|
| Mudanças por paciente | 0,2 por mês |
| Sistemas que leem mais de 5 campos | 3 de 9 |
| Sistemas que usam o alerta de alergia | 2, um deles na emergência |
| Quedas do cadastro | 2, de 40 e 90 minutos |
| Cópias divergentes achadas por amostra | 1,5% |
| Pedidos de eliminação ou correção | 31; confirmados pelos 9 sistemas: 4 |

A direção de segurança quer trocar tudo por avisos só com o identificador. A chefia da emergência recusa: "não posso depender do cadastro no ar". Dê uma recomendação em uma página. Diga o que faltou medir.
:::

::: solucao
**Não há uma resposta única.** Uma resposta forte reconhece que os dois lados falam de tarefas diferentes, e não de uma preferência técnica.

*Uma recomendação defensável.* Dividir por tarefa. O alerta de alergia vai com o estado, versão e hora, para os dois sistemas que o usam, porque a tarefa precisa funcionar com o cadastro fora do ar. Os seis sistemas que leem poucos campos passam a receber aviso com identificador e versão, e consultam quando precisam. Os outros recebem uma mensagem com os campos que comprovarem usar. Correção e eliminação deixam de ser evento: viram pedido a cada sistema, com confirmação e prazo. Uma comparação por resumo, diária no alerta de alergia e semanal no resto, acha a divergência.

*Outra, também defensável.* Manter o estado para todos por seis meses, com 46 campos reduzidos aos usados, e atacar primeiro os 31 pedidos sem confirmação e os 1,5% divergentes. Mudar o formato em 9 sistemas ao mesmo tempo é um risco próprio.

*O que não se sustenta.* Avisos para tudo: a emergência para com o cadastro, e o histórico mostra duas quedas no mês. Estado completo para tudo: 6 sistemas guardam dados de saúde que não usam, e 27 de 31 pedidos ficaram sem confirmação.

*O que faltou medir.* Quais campos cada sistema usa de fato. A idade da cópia de alergia na hora do atendimento. Se os 1,5% estão espalhados ou concentrados em um sistema. Quantas consultas por minuto o cadastro aguenta depois de um aviso.

**Critérios de correção (10 pontos).** Separa por tarefa e nomeia o consumidor: 3. Trata eliminação como pedido com resposta: 2. Propõe um modo de achar divergência que não dependa do consumidor: 2. Usa os números dados, com a conta: 1. Diz quem fica com o risco, incluindo pacientes: 1. Diz o que mudaria a recomendação: 1. Escolher um só padrão para tudo limita a nota a 5.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em sistemas movidos a eventos, que parte do conteúdo das mensagens é lida por algum consumidor?

**Por que vale.** O ponto de virada depende de quantas vezes o dado é usado, e ninguém costuma medir isso. Não encontramos, nesta busca, um estudo que conte os campos lidos por consumidor.

**Método.** Escolher de 10 a 15 projetos abertos com pelo menos três serviços e mensagens com esquema. Para cada tipo de mensagem, listar os campos publicados e, por análise do código dos consumidores, os campos lidos. Classificar cada par de mensagem e consumidor em suficiente ou não. Duas pessoas classificam 20% em separado, para medir a concordância.

**Medidas.** Fração de campos lidos por ao menos um consumidor. Fração de pares em que o consumidor volta a perguntar. Presença de versão na mensagem.

**Ameaças.** Projeto aberto costuma ser exemplo, e não produção. Campo lido e gravado sem uso conta como lido. Consumidor em outro repositório não aparece. A resposta vale para esses projetos, e a comparação com uma empresa seria o passo seguinte.

# lembrar
## A discussão mudou de "eventos ou chamadas" para "o que cada mensagem promete"
Durante anos, a conversa foi escolher entre API e evento. As fontes desta aula mostram outra camada. Duas empresas que usam eventos podem ter arquiteturas opostas, porque uma manda avisos e a outra manda estados. O nome do estilo informa pouco. A promessa de cada mensagem informa muito.

Também mudou quem cobra. O Banco Central escreve em manual de quanto em quanto tempo a cópia precisa ser conferida. A lei manda repassar a correção. O conteúdo de um evento deixou de ser um detalhe de quem programa.

## A ficha de uma mensagem, para usar na segunda-feira
Escolha a mensagem mais usada do seu sistema e preencha com quem publica e com um consumidor. Se uma linha ficar vazia, ela é o assunto da reunião.

| Campo | Exemplo da escola |
|---|---|
| Frase em voz alta | "A aluna 7 mudou para a rua Ipê" |
| Conta ou pede? | Conta |
| Quem ouve e para quê | Partituras, entregar; financeiro, enviar boleto |
| Suficiente para cada tarefa? | Sim para as duas |
| Usos por mudança | Cerca de 40; o estado compensa |
| Completa ou parcial | Completa: rua, número, cidade, CEP |
| Versão | Número crescente por aluna |
| Se a última se perder, quem descobre? | Resumo comparado toda noite |
| Quem escreve o contrato | Secretaria |
| A cópia vive até quando | Fim do ano letivo |
| O que Beatriz pode pedir, e quem confirma | Correção e eliminação; cada setor confirma em 5 dias |

A ficha não foi testada em um estudo. As linhas saem dos resultados desta aula: a segunda vem da distinção entre fato e pedido; a quinta, do ponto de virada; a sexta e a sétima, da prova da mensagem completa; a oitava, da prova da última perda.

## Trocar o conteúdo com o sistema no ar
Uma equipe descobriu que avisa e deveria levar o estado. Trocar em uma noite quebra quem não foi consultado. Uma sequência que não depende de sorte:

1. **Acrescente a versão ao aviso atual.** Ninguém quebra, e a partir daqui dá para medir perdas.
2. **Liste quem ouve e para qual tarefa.** Use os registros de acesso, e não a memória. Sempre aparece alguém esquecido.
3. **Publique a mensagem nova ao lado da antiga.** Nome novo, conteúdo completo, só os campos defendidos por algum ouvinte.
4. **Mude um ouvinte e compare.** Durante duas semanas, ele monta a cópia pela mensagem nova e continua perguntando. As respostas precisam coincidir. Cada diferença é um defeito encontrado sem dano.
5. **Desligue a pergunta desse ouvinte.** Mantenha a comparação por resumo.
6. **Retire a mensagem antiga** quando a lista do passo 2 ficar vazia, com data avisada.

O caminho inverso, de estado para aviso, tem um passo a mais: apagar as cópias que ficaram. Ele costuma ser esquecido porque nada quebra quando se esquece. Os cuidados com duas versões convivendo estão em [aula:schemareg].

## Três sinais de que a escolha envelheceu
- **O aviso ganhou campos.** Cada campo entrou para poupar uma pergunta. Quando metade dos ouvintes não pergunta mais, vocês têm uma transferência de estado sem versão e sem prazo.
- **A origem fica lenta logo depois de publicar.** É a manada. Meça as consultas no minuto seguinte a cada aviso.
- **Alguém criou uma tabela de "pendentes" ao lado de um evento.** Havia um pedido ali.

## Problemas em aberto
::: aberto Uma teoria para desenhar eventos
Laigner e colegas apontam que falta, para eventos, uma base formal que permita prever o efeito de incluir ou tirar um atributo, como existe para tabelas [@laigner2024, p. 26-27]. *Como começar:* estender o ponto de virada para vários consumidores com usos diferentes e perguntar qual conjunto de campos minimiza o custo total. *Dado:* registros de leitura por campo. *Ameaça:* o custo do vazamento não cabe em bytes, e sem ele o modelo recomenda copiar demais.
:::

::: aberto Medir o acoplamento que foi para dentro da mensagem
O estudo da Unisinos achou mais dependências na versão com eventos, com uma aplicação [@lazzari2022, p. 10]. *Pergunta:* o resultado se mantém quando se separam mensagens de aviso, de estado e de comando? *Método:* repetir o experimento com três versões do mesmo sistema e contar, em cada mudança de formato, quantos serviços precisaram mudar juntos. *Ameaça:* quem constrói as versões sabe a hipótese.
:::

::: aberto Que estilo serve a dinheiro que muda de mão
Maicon Luz, em pesquisa na Unisinos, propôs um estilo próprio para cadeias de eventos na área financeira, com mensagens assíncronas e blockchain. O motivo declarado é a falta de estudos sobre estilos modernos voltados à escala, à consistência e à integridade que a área exige [@luz2021]. Lemos só o resumo, e não sabemos como a proposta se compara às desta aula. *Pergunta que fica:* a exigência de prova muda a escolha entre aviso e estado, ou só acrescenta uma assinatura a cada um?
:::

## O que faria esta aula mudar de ideia
A aula defende que o conteúdo se decide pela tarefa de quem ouve, e não por um padrão da casa. Um resultado a derrubaria: medições em várias empresas mostrando que um padrão único, qualquer um dos dois, produz menos incidentes e menos divergência que a escolha caso a caso. É plausível. Um padrão só é mais fácil de ensinar, de testar e de fiscalizar, e o ganho de decidir bem pode ser menor que a perda de decidir muitas vezes. Não encontramos quem tenha medido.
