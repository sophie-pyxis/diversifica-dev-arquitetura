# ideia
## A definição aberta fala em donos, e não em barramento
Na primeira passada, serviço, barramento e governança apareceram como três papéis. Vale conferir de onde cada um vem, porque os textos oficiais e o que se vendeu com o nome de SOA não dizem a mesma coisa.

A definição pública mais citada é a do consórcio OASIS, de 2006. SOA é um modo de organizar e usar capacidades distribuídas **que podem estar sob o controle de donos diferentes** [@oasis2006, p. 8]. O grupo que escreveu a frase avisa por que ela é tão abstrata: havia muitas definições em conflito, e o modelo quis ficar só com o que vale para todas [@oasis2006, p. 4].

Três ausências desse texto surpreendem quem conheceu SOA pelos produtos. A palavra barramento não aparece na definição. Web services são citados como um jeito comum de fazer SOA, específico demais para entrar no modelo. E os termos "baixo acoplamento" e "granularidade grossa" foram deixados de fora de propósito, porque são escolhas subjetivas e sem medida útil [@oasis2006, p. 9].

::: definicao Serviço, no modelo da OASIS
Um mecanismo que dá acesso a uma ou mais capacidades, por uma interface combinada, dentro das restrições e políticas escritas na descrição do serviço [@oasis2006, p. 12].
:::

A frase separa duas coisas que a conversa do dia a dia junta. A **capacidade** é o que alguém sabe fazer: calcular a taxa. O **serviço** é a porta por onde os outros chegam a ela. A capacidade existe sem a porta. E quem cuida da porta pode ser outra pessoa, porque a dona do conhecimento talvez não queira, ou não saiba, manter o acesso [@oasis2006, p. 9].

O texto traz um exemplo de fora da informática. A companhia elétrica sabe gerar energia. A rede de distribuição é o serviço. A tomada é a interface. A voltagem é uma suposição técnica, a conta em nome de alguém é uma restrição, e o preço é uma política [@oasis2006, p. 9-10]. Repare no detalhe que mais ajuda uma arquiteta: a visita que liga o carregador na sua casa usa o serviço sem ter contrato nenhum. O consumidor real nem sempre é o consumidor previsto. O próprio modelo diz que o provedor pode não conhecer quem usa, nem imaginar os usos [@oasis2006, p. 12].

## O consórcio da web desenhou quatro camadas de pergunta, e o dono está em uma delas
O W3C, que cuida dos padrões da web, publicou em 2004 uma nota sobre a arquitetura de web services. Ela descreve o mesmo sistema por quatro modelos: o das mensagens, o dos serviços, o dos recursos e o das políticas. No modelo dos serviços há um elemento que nenhum diagrama de fornecedor costuma mostrar: o **dono**, pessoa ou organização que responde pelo serviço no mundo real [@w3cwsarch2004].

A nota também registra uma assimetria útil. Serviços precisam de mensagens para existir. Mensagens não precisam de serviços [@w3cwsarch2004]. Quem instala um transportador de mensagens tem mensagens. Ainda não tem serviço, porque falta alguém que prometa um resultado.

| Papel | Pergunta que responde | Se faltar | Quem costuma cuidar |
|---|---|---|---|
| Serviço | Que resultado você promete, e a quem? | Há chamadas, e ninguém responde por elas | A área que conhece a regra |
| Barramento | Como o pedido chega e em que formato? | Cada par combina o seu jeito | Uma equipe de plataforma |
| Governança | Quem decide sobre a promessa, e como ela muda? | A promessa muda sem aviso | Os donos, juntos, com um árbitro |

A tabela é da aula. A coluna do meio é a que mais serve em uma reunião: descreva o que falta e você descobre qual papel está vazio.

## O barramento nasceu com muitas tarefas na descrição do cargo
Se a definição aberta não fala de barramento, de onde ele veio? Do lado dos produtos e de quem os explicava. Quatro autores da IBM o apresentaram em 2005 como a infraestrutura que sustenta uma SOA completa. Nessa visão, ele guarda as informações sobre cada serviço em um registro e usa esse registro para configurar, conectar, aproximar e descobrir os participantes, com mediações no caminho [@schmidt2005].

Michael Papazoglou e Willem-Jan van den Heuvel, na revisão de 2007 citada na aula, somam a orquestração de serviços, o roteamento "inteligente", o provisionamento, a integridade e a segurança das mensagens e a gestão dos serviços [@papazoglou2007].

Leia as duas listas como quem contrata alguém. A pessoa vai transportar, traduzir, vigiar, cadastrar, apresentar e coordenar. Nenhum dos dois textos manda pôr a regra da isenção ali. Mas uma peça que já coordena passos está a um pedido de distância de decidir. A frase de Raul, "o site estava lento e me pediram para ajudar", tem um terreno preparado há vinte anos.

A **arquitetura de referência** da própria OASIS, de 2012, mantém distância. Ela diz que outras arquiteturas de referência usam o barramento corporativo como fundação, e que a dela não depende de tecnologia específica [@oasis2012, p. 10]. Quem quiser uma SOA sem barramento central está dentro do padrão. A Estônia fez isso em escala de país, e o caso aparece adiante.

## Governança é combinar quem decide, e não aprovar tudo
A mesma arquitetura de referência dedica um capítulo à governança. Ela separa três funções que muitas empresas juntam em um comitê. A **liderança** define a política. O **corpo de governança** transforma a política em regras. A **gestão** escreve os detalhes e mede o cumprimento [@oasis2012, p. 79-80].

Duas passagens merecem um quadro na parede da prefeitura. A primeira: em SOA, os participantes podem não responder a uma autoridade única, e por isso a governança depende de cooperação, com todos aceitando a autoridade do corpo que criaram [@oasis2012, p. 82]. A segunda: a combinação recomendada é controle rígido sobre um conjunto **pequeno** de fundamentos e o mínimo de restrição fora dele [@oasis2012, p. 82].

O texto ainda desmonta uma obsessão comum, a de evitar qualquer serviço repetido. Ele descreve dois regimes: um ambiente controlado, em que duplicar é proibido, e um mercado, em que quem consome escolhe entre alternativas. E conclui que a questão central é menos quais serviços aprovar e mais garantir descrição suficiente para uma escolha informada [@oasis2012, p. 83-84].

## A prática veio antes do nome
A dissertação de Everton Agilar, na Universidade de Brasília, atribui o primeiro uso do termo a Roy Schulte e Yefim Natis, da consultoria Gartner, em 1996 [@agilar2016, p. 7]. O banco Credit Suisse criou o seu barramento de informação dois anos depois, sobre CORBA, uma tecnologia de objetos distribuídos anterior aos web services. Dois arquitetos do banco contam que os princípios foram adotados ali antes de o termo aparecer [@murer2014].

A ordem importa para o argumento. As empresas que chegaram primeiro tinham um problema de donos e de sistemas antigos, e procuraram um jeito de resolver. As que chegaram depois encontraram um nome, uma prateleira de produtos e uma promessa. Boa parte do que esta aula conta sobre fracasso é a história do segundo grupo.

::: limite O que esta aula leu e o que não leu
Os padrões da OASIS e do W3C são abertos, e as páginas citadas foram lidas. Os livros comerciais de SOA mais conhecidos são pagos e não foram abertos: nada aqui resume ou reproduz o conteúdo deles. Do artigo da IBM, do de Papazoglou e do de Murer e Hagen, lemos o resumo público.
:::

## Seis vizinhos que se confundem com SOA
| Vizinho | O que tem em comum | O que é diferente |
|---|---|---|
| Web services (SOAP, WSDL) | Interface descrita para máquinas | São uma tecnologia; dá para usá-los sem donos nem governança |
| Integração de aplicações | Liga sistemas antigos | Liga o que existe; não pergunta que promessa vale a pena fazer |
| Microsserviços | Capacidade atrás de contrato | Pedem entrega independente e evitam lógica no transporte; veja [aula:micro] |
| Eventos | Desacoplam no tempo | Avisam que algo aconteceu, sem prometer resposta; veja [aula:eventos] |
| Gateway de API | Ponto comum de entrada | Cuida da porta de fora; veja [aula:gateway] |
| Catálogo de serviços de TI | Lista promessas e responsáveis | A promessa é feita a pessoas, e não a programas |

O parentesco com microsserviços é o mais discutido, e o que mudou de um para o outro fica para a parte final. A lista de estilos e o que cada um favorece estão em [aula:estilos].

# imagine
## A portaria acerta no abuso de função e esconde o combinado
**Onde acerta.** A portaria tem acesso a tudo que entra. Quem está no caminho de todos ganha poder sem que ninguém vote nisso. O porteiro que decide o que é urgente começou querendo ajudar, e é assim que a regra chega ao transporte.

**Onde engana.** No condomínio, todos moram no mesmo prédio e votam na mesma assembleia. A prefeitura do caso é diferente: nenhuma secretaria manda na outra. A assembleia da SOA parece mais uma associação de prédios vizinhos, em que cada um pode sair. Por isso o padrão insiste em cooperação e em aceitar a autoridade combinada.

**O que esconde.** O encanador não muda o modo de abrir a porta toda semana. Serviços mudam. A analogia não mostra a pergunta mais cara de todas: o que acontece com quem ainda usa a fechadura antiga. Ela volta nas próximas partes, com medida.

# preveja
## O ponto comum economiza menos do que a conta sugere
A previsão da primeira passada compara 20 com 9. Vale ver a conta por inteiro, porque ela vende muito barramento.

Com $c$ canais e $s$ sistemas, as pontes diretas são $c \cdot s$ e as ligações com um ponto comum são $c + s$. A economia é

$$ E = cs - (c+s) = (c-1)(s-1) - 1 $$

::: demonstracao
Abra o produto: $(c-1)(s-1) - 1 = cs - c - s + 1 - 1 = cs - c - s$. É o que se queria.
:::

Com 5 canais e 4 sistemas, $E = 4 \times 3 - 1 = 11$, o número que aparece na decisão da terça-feira. Agora teste os extremos. Com um canal só, $E = -1$: o ponto comum acrescenta uma ligação e não tira nenhuma. Com dois canais e dois sistemas, $E = 0$. A vantagem começa em três de um lado e dois do outro, e cresce com o produto.

Falta a parte que a conta esconde. Ela supõe que **todo** canal fala com **todo** sistema. Se o quiosque só consulta o Cadastro, a ponte dele com a Saúde nunca existiria. Chame de $u$ o número de pares que se usam de verdade. A economia honesta é $u - (c+s)$. Na prefeitura, se só 10 dos 20 pares tiverem uso, o ponto comum poupa uma ligação.

E ela supõe também um **formato comum**. O barramento não faz sumir a tradução: muda o lugar dela.

| Situação | Ligações | Tradutores para escrever |
|---|---|---|
| Pontes diretas, formatos diferentes | 20 | até 20 |
| Barramento sem formato comum | 9 | até 20, dentro dele |
| Barramento com formato comum | 9 | até 9 |

A segunda linha é a armadilha. O desenho ficou limpo, com nove setas, e os vinte tradutores continuam lá, agora dentro de uma peça só, nas mãos de uma equipe só. O ganho verdadeiro vem do acordo sobre o significado, que é trabalho de governança, e não da máquina no meio. Os limites desse formato comum são o assunto de [aula:canonico].

## Por que tanta gente comprou: colegas pesam mais que revistas
Se o retorno era incerto, o que levou as empresas a adotar? A intuição diz moda. A tese de Joachim mediu isso, e a resposta é mais interessante. O fator que melhor explicou a adoção foi o conhecimento técnico das próprias pessoas. O apoio da direção veio junto. O custo atrapalhou pouco. A complexidade não apareceu como obstáculo: os arquitetos a viam como algo que se resolve pagando [@joachim2012, p. 90].

A moda teve um papel menor e particular. O que influenciou foi ver **outras empresas do mesmo grupo** adotando, mais do que ler consultorias e imprensa. O que se lia pesou em um momento só, a passagem dos primeiros ensaios para uma adoção maior. A pressão da concorrência não teve efeito [@joachim2012, p. 90-91]. Um arquiteto de banco, entrevistado na tese, descreveu a combinação de barramento com gestão de processos como caríssima, complexa e trabalhosa [@joachim2012, p. 90].

Fica um aviso para quem visita uma empresa vizinha para decidir. A visita mostra o que funciona hoje, na parte que a vizinha quis mostrar. Peça para ver o que foi desligado.

## Três previsões que costumam falhar
**"Comprou a plataforma, tem SOA."** Em um caso industrial descrito por três pesquisadores da Universidade Técnica de Delft, uma organização com quase 700 sistemas gastou cerca de um milhão de euros na prova de conceito, e nove décimos foram para a infraestrutura do meio. Quase 900 mil euros saíram antes de haver garantia de que as unidades da casa iriam cooperar [@nasr2011, p. 8]. Os próprios autores contam que a infraestrutura se mostrou mais avançada do que o necessário [@nasr2011, p. 17].

**"Serviço pronto será reaproveitado."** Joachim Schelp e Stephan Aier escreveram, já em 2009, que os argumentos de reúso e de corte de custo levariam à decepção, por causa da complexidade que a própria SOA acrescenta. O potencial que eles defendem é outro, a agilidade [@schelp2009].

**"Se o tipo do dado bate, o contrato está certo."** O W3C dá um contraexemplo que deveria estar em todo treinamento: sacar e depositar podem ter mensagens com os mesmos tipos e efeitos opostos [@w3cwsarch2004]. Um contrato que só descreve campos deixa passar o erro mais caro.

::: exemplo Uma previsão para fazer antes de comprar
Escreva, para cada par canal e sistema, se há uso hoje. Conte $u$. Depois liste os significados que precisam ser iguais dos dois lados, como "morador" e "isento". Se a lista de significados estiver vazia, o problema é de ligação, e pontes boas resolvem. Se ela for longa, comece por ela, porque nenhuma máquina no meio vai resolver isso por você.
:::

# rodar
## A queda da terça tem duas contas, e a que assusta é a segunda
O barramento parou por uma hora, os quatro sistemas estavam no ar e ninguém chegava a eles. O diretor quis voltar às pontes. Vale medir o que o ponto comum piora e o que ele muda de natureza.

Suponha que cada serviço falhe 0,5% do tempo e que o barramento falhe 0,1%. São números da aula. Uma consulta que passa pelo barramento precisa dele **e** do serviço. Com falhas independentes, ela funciona com probabilidade $(1-b)(1-s)$. A pergunta que o diretor sentiu na pele é outra: por quantas horas no ano **nenhum** serviço pode ser alcançado?

```python rodar
HORAS = 8760
servico = 0.005
barramento = 0.001
comum = 0.2


def ligado(b):
    um = 1 - (1 - b) * (1 - servico)
    todos = b + (1 - b) * servico**4
    return um * HORAS, todos * HORAS


def reserva(b):
    junto = comum * b
    separado = ((1 - comum) * b) ** 2
    return junto + separado


casos = [
    ("ponte direta", 0),
    ("um barramento", barramento),
    ("com reserva", reserva(barramento)),
]
for nome, b in casos:
    um, todos = ligado(b)
    print(f"{nome:14} um: {um:5.1f} h  todos: {todos:6.3f} h")
```

A coluna "um" mostra as horas de espera de quem precisa de um serviço específico. Ela sobe de 43,8 para 52,5, um aumento de um quinto. A coluna "todos" mostra as horas em que nada responde. Com pontes diretas, isso exige que os quatro serviços caiam juntos, e a conta dá quase zero. Com o barramento, são quase nove horas por ano.

**O ponto comum aumenta um pouco a falha de cada serviço. O que ele muda de verdade é juntar todas no mesmo minuto.** Para um serviço de estoque, isso pode ser indiferente. Para um balcão com gente em pé, é a diferença entre "o sistema da taxa caiu" e "hoje não atendemos".

```svg alt="Dois grupos de linhas do tempo. Com pontes diretas, quatro serviços falham em momentos diferentes. Com o barramento, uma faixa vertical atravessa os quatro no mesmo momento" legenda="Cada linha é um serviço, e o tempo corre para a direita. O vermelho é falha. As quedas espalhadas existem nos dois casos. A faixa vertical é a queda do barramento, que para os quatro juntos."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">pontes diretas</text><text x="14" y="51" font-size="15" text-anchor="start" fill="#a9b7c6">Cadastro</text><path d="M96 46H386" stroke="#34d399" stroke-width="6"/><path d="M120 46h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="81" font-size="15" text-anchor="start" fill="#a9b7c6">Fazenda</text><path d="M96 76H386" stroke="#34d399" stroke-width="6"/><path d="M205 76h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">Saúde</text><path d="M96 106H386" stroke="#34d399" stroke-width="6"/><path d="M265 106h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="141" font-size="15" text-anchor="start" fill="#a9b7c6">Educação</text><path d="M96 136H386" stroke="#34d399" stroke-width="6"/><path d="M340 136h20" stroke="#fb8b8b" stroke-width="10"/><path d="M14 162H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="188" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">tudo pelo barramento</text><text x="14" y="215" font-size="15" text-anchor="start" fill="#a9b7c6">Cadastro</text><path d="M96 210H386" stroke="#34d399" stroke-width="6"/><path d="M120 210h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="245" font-size="15" text-anchor="start" fill="#a9b7c6">Fazenda</text><path d="M96 240H386" stroke="#34d399" stroke-width="6"/><path d="M205 240h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="275" font-size="15" text-anchor="start" fill="#a9b7c6">Saúde</text><path d="M96 270H386" stroke="#34d399" stroke-width="6"/><path d="M265 270h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">Educação</text><path d="M96 300H386" stroke="#34d399" stroke-width="6"/><path d="M340 300h20" stroke="#fb8b8b" stroke-width="10"/><rect x="168" y="198" width="18" height="114" fill="#fb8b8b" opacity=".85"/><text x="177" y="330" font-size="15" text-anchor="middle" fill="#fb8b8b">cai o barramento: ninguém atende</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M96 198H386"/></circle></svg>
```

A última linha do programa traz a peça reserva, com uma hipótese desagradável: 20% das quedas do barramento têm causa comum às duas máquinas, como uma configuração errada. A reserva reduz as nove horas para menos de duas. Ela não chega perto de zero, e o que sobra vem quase todo da causa comum. É o segundo efeito escrito na opção da reserva, agora com número: comprar a terceira máquina não ajuda, e separar a mudança de configuração em duas etapas ajuda. A propagação de falhas em cadeia é o assunto de [aula:cascata].

## Onde a regra mora decide quantas filas a mudança enfrenta
O outro custo do caso não apareceu em nenhum painel. Quando a lei muda, a Fazenda ajusta a regra. Se a cópia mora no barramento, a mudança precisa entrar em **duas** filas de trabalho: a da Fazenda e a da equipe do barramento.

Trate cada equipe como uma fila simples, com chegadas e atendimentos irregulares. O tempo médio até ficar pronto é $1/(\mu - \lambda)$, em que $\lambda$ é o que chega por semana e $\mu$ é o que a equipe consegue entregar. A ideia por trás de contas assim está em [aula:little].

A Fazenda recebe 1 mudança por semana e daria conta de 2. A equipe do barramento daria conta de 5 e recebe 1,5 de transporte puro, como rota e formato, mais as regras que alguém pôs lá.

```python rodar
def espera(chegam, cabem):
    return 1 / (cabem - chegam)


fazenda = espera(1, 2)
print(f"regra só na Fazenda: {fazenda:.2f} semana")

for regras in (3, 2, 1):
    meio = espera(1.5 + regras, 5)
    total = fazenda + meio
    print(f"regras no meio: {regras}", end="  ")
    print(f"barramento {meio:.2f}  total {total:.2f}")
```

Com três regras por semana no meio, cada mudança leva três semanas em vez de uma. E há um efeito que as pessoas sentem antes de saber explicar: as regras também atrasam o trabalho **de transporte**, que esperava 0,29 semana sem elas e passa a esperar 2.

::: limite O que esse modelo defende e o que ele não defende
Ele não prova que equipe central é lenta. Pelo contrário: se todo o trabalho fosse de transporte, uma equipe de capacidade 5 responderia antes de cinco equipes de capacidade 1. O que ele mostra é o preço de exigir **duas** equipes para uma mudança que tem um dono só. Os números são inventados, as filas são tratadas como independentes, e equipes de verdade negociam prioridade.
:::

## Quantas versões vivem ao mesmo tempo
Há um terceiro custo, que cresce em silêncio. Cada versão antiga que continua no ar é um contrato a mais para testar, vigiar e explicar. A quantidade não é sorte. Se a prefeitura publica $\lambda$ versões novas por ano em cada serviço e cada uma vive $T$ anos, da publicação até o desligamento, o número médio de versões vivas é

$$ V = \lambda \, T $$

É a lei de Little aplicada a contratos: o que está no sistema é o que chega vezes o tempo que fica. Tome 16 serviços e 2 versões por ano. Cada versão passa 6 meses como a atual e mais 12 meses convivendo com as seguintes, 18 ao todo. São $16 \times 2 \times 1{,}5 = 48$ contratos vivos. Cortar a convivência para 6 meses leva a $16 \times 2 \times 1 = 32$, e exige que todos os canais se atualizem em um semestre. O mínimo é 16, um por serviço, e só se alcança trocando todo mundo no mesmo dia.

A fórmula mostra que só existem duas alavancas: **publicar menos quebras** ou **conviver menos tempo**. A segunda é decisão de governança, porque o prazo pesa sobre quem consome. A primeira é decisão de projeto, e a condição da troca segura, em "Linha a linha", diz como publicar mudanças que não contam como versão nova.

## O prazo anunciado e o prazo que vale
Quanto dura a convivência na vida real? Tiago Espinha, Andy Zaidman e Hans-Gerhard Gross, de Delft, olharam como grandes provedores de interfaces web aposentavam versões, por volta de 2013, e ouviram seis pessoas que mantinham programas dependentes delas.

| Quem | Prazo anunciado | O que aconteceu |
|---|---|---|
| Google Maps, da versão 2 para a 3 | 1 ano | 3 anos, e mais 6 meses de prorrogação |
| Twitter | 6 meses | Na data, começou a desligar por uma hora, como ensaio |
| Facebook | 90 dias | Cumprido com rigor |
| Instituições financeiras de dois entrevistados | Nenhum | Versões antigas mantidas sem data para acabar |

Fonte: [@espinha2015, p. 15 e 19-21]. São as regras daquela época, e já podem ter mudado. No caso do Google, os autores leram fóruns e viram gente deixando a troca para a última hora. Eles supõem que o prazo longo tenha relaxado as pessoas [@espinha2015, p. 19].

Ponha isso na fórmula. Se os 12 meses de convivência da prefeitura esticarem na mesma proporção, 3,5 vezes, viram 42. Cada versão passa a viver 4 anos, e os contratos vivos sobem de 48 para $16 \times 2 \times 4 = 128$. **O custo segue o prazo que se cumpre, e não o que se anuncia.**

O ensaio de uma hora resolve um problema que o e-mail de aviso não resolve: revela quem ainda depende da versão antiga e não sabe. A prefeitura pode copiar a ideia, com um cuidado que é da aula. Escolha um horário sem gente no balcão, e tenha à mão quem religa.

## Celeste, vista pelo contrato
Volte ao percurso de dona Celeste e marque, em cada passo, quem responde pelo que foi dito.

| Passo | O que se afirma | Quem pode afirmar isso |
|---|---|---|
| O site pergunta | "Esta pessoa pediu uma resposta" | O canal |
| O barramento encaminha | "Entreguei a pergunta à Fazenda às 10h02" | O transporte |
| O serviço responde | "Pela regra vigente hoje, paga" | A Fazenda |
| O site mostra | "A Fazenda informou que paga" | O canal, citando a dona |

O defeito da primeira versão cabe em uma linha: o barramento afirmou algo da terceira linha com a autoridade da segunda. Uma regra prática sai daí. Peça a cada peça que diga a frase dela em voz alta, com sujeito. Se o transporte precisar dizer "a pessoa é isenta", a frase está na boca errada.

# linhas
## Por que a isenção não cabe no transporte: um argumento de 1984
A folha da ata tem oito linhas, e a sétima está no lugar errado. O bom senso já dizia isso. Existe também um argumento de projeto, conhecido desde os anos 80, que explica **por quê** e permite decidir casos menos óbvios.

Jerome Saltzer, David Reed e David Clark, do MIT, perguntaram onde colocar cada função em um sistema que se comunica. A resposta ficou conhecida como **argumento ponta a ponta**: se uma função só pode ser feita de modo completo e correto com o conhecimento de quem está nas pontas, então oferecê-la dentro do sistema de comunicação não é possível. Uma versão incompleta no meio pode valer como melhora de desempenho [@saltzer1984, p. 2].

O exemplo deles é a cópia cuidadosa de um arquivo. A rede pode conferir cada pacote, e ainda assim o disco pode gravar errado. Quem copia precisa conferir o arquivo inteiro no final, de qualquer jeito. Feita essa conferência, a garantia da rede só reduz o número de repetições. Ela não muda a correção [@saltzer1984, p. 3].

Agora traduza para a prefeitura. O barramento pode calcular a isenção **corretamente**? Só se souber, a cada instante, a regra vigente, as exceções e a data em que mudam. Esse conhecimento está na Fazenda. Logo, qualquer cálculo no meio é uma versão incompleta, aceitável como atalho de velocidade e inaceitável como resposta. A própria nota do W3C já citava o artigo ao falar de entrega de mensagens: garantir a entrega, sozinha, pode não melhorar a confiabilidade do serviço [@w3cwsarch2004]. O passo seguinte, da entrega para a regra de negócio, é desta aula.

::: teorema A cópia diverge na primeira mudança
Seja $r_t$ a regra da dona no instante $t$ e $k_t = r_{t-d}$ a cópia, atualizada com atraso $d > 0$. Se a regra muda em $t_0$ e em nenhum outro momento entre $t_0 - d$ e $t_0 + d$, então existe um intervalo de duração $d$ em que a cópia e a dona usam regras diferentes. Quem estiver na faixa em que as duas regras discordam recebe respostas diferentes durante todo esse intervalo.
:::

::: demonstracao
Para $t$ em $[t_0, t_0 + d)$, a dona usa a regra nova, porque a mudança já aconteceu e não houve outra. A cópia usa a regra de $t - d$, que fica entre $t_0 - d$ e $t_0$. Nesse trecho também não houve mudança, e a regra é a antiga. As duas são diferentes, porque em $t_0$ a regra mudou. Uma pessoa cuja resposta depende da diferença recebe, então, duas respostas.
:::

O teorema é curto e desmonta a defesa mais comum, a de que "é só manter a cópia atualizada". Só $d = 0$ evita o intervalo, e $d = 0$ quer dizer perguntar à dona.

::: exemplo O que o atalho poupou e o que ele custou
Números inventados. São 40 mil consultas de taxa por ano. A cópia poupava um décimo de segundo em cada uma: $40\,000 \times 0{,}1 = 4\,000$ segundos, cerca de 1,1 hora de espera no ano inteiro, somando todo mundo.

A regra muda uma vez no ano, e a cópia leva 60 dias para acompanhar. Isso é $60/365 \approx 16{,}4\%$ do tempo. Se 3% das consultas são de pessoas na faixa entre 60 e 64 anos, as respostas erradas são $40\,000 \times 0{,}164 \times 0{,}03 \approx 197$.

Pouco mais de uma hora de espera, contra quase duzentas pessoas mal informadas. Ninguém faria essa troca de propósito. Ela aconteceu porque o ganho foi medido e o custo não.
:::

Existe uma exceção honesta. Guardar a **resposta** da dona por um prazo combinado é diferente de copiar a **regra** dela. A resposta guardada tem data e validade, e a dona pode dizer por quanto tempo aceita que ela circule. A decisão continua sendo dela.

## O padrão das mensagens já separava o envelope da carta
O SOAP, protocolo de mensagens do W3C, desenhou essa divisão no formato. Uma mensagem passa por um caminho de nós: quem envia, zero ou mais **intermediários** e um **destinatário final**. O intermediário processa os blocos do cabeçalho endereçados a ele e passa a mensagem adiante. O destinatário final é o responsável por processar o conteúdo do corpo [@soap2007].

```svg alt="Mensagem dividida em duas partes. O envelope, com destino, origem e formato, é lido pelo barramento. A carta, com cadastro e idade, é lida pela Fazenda, que decide" legenda="A parte de cima é suficiente para transportar. Se uma tarefa do barramento precisa da parte de baixo, pare e pergunte se ela é uma decisão."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">o que cada um pode ler</text><rect x="14" y="40" width="372" height="112" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="28" y="64" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Envelope (cabeçalho)</text><text x="28" y="90" font-size="15" text-anchor="start" fill="#e6edf3">para: Calcular taxa</text><text x="28" y="112" font-size="15" text-anchor="start" fill="#e6edf3">de: site, às 10h02</text><text x="28" y="134" font-size="15" text-anchor="start" fill="#e6edf3">formato: versão 2</text><text x="374" y="112" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">barramento</text><text x="374" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">lê e carimba</text><rect x="14" y="164" width="372" height="112" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="188" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Carta (corpo)</text><text x="28" y="214" font-size="15" text-anchor="start" fill="#e6edf3">cadastro: 4471</text><text x="28" y="236" font-size="15" text-anchor="start" fill="#e6edf3">idade: 62</text><text x="28" y="258" font-size="15" text-anchor="start" fill="#e6edf3">isenta ou paga?</text><text x="374" y="236" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">Fazenda</text><text x="374" y="258" font-size="15" text-anchor="end" fill="#a9b7c6">lê e decide</text></svg>
```

Leia as linhas 5 a 8 da ata com essa régua:

- **Escolher o destino** usa o endereço, que está no envelope.
- **Registrar a chamada** usa hora, origem e destino, também do envelope. Se o registro copiar o corpo, ele passa a guardar dado pessoal sem motivo.
- **Converter o formato** é o caso de fronteira. Trocar a embalagem é tarefa de envelope. Trocar "M/F" por uma categoria nova é interpretar a carta, e pede a concordância de quem a escreveu.
- **Calcular a isenção** exige ler a idade e aplicar uma lei. É a carta inteira.

A norma admite também intermediários ativos, que fazem mais do que o cabeçalho pede. Ou seja, a tecnologia permite pôr a regra no meio. Quem impede é a combinação entre as pessoas.

## Um contrato tem três andares, e as ferramentas só conferem o primeiro
A OASIS insiste em que conhecer a estrutura de um dado não garante entender o que ele quer dizer. Nome de rua e nome de cidade são ambos texto, e não são a mesma coisa. Entre donos diferentes, a interpretação precisa ser a mesma dos dois lados, e isso é uma exigência mais forte do que combinar tipos [@oasis2006, p. 17].

| Andar | O que combina | Na prefeitura | Quem confere |
|---|---|---|---|
| Forma | Campos, tipos, obrigatoriedade | "idade" é um número inteiro | Uma ferramenta, em segundos |
| Sentido | O que cada campo significa | Idade em qual data: hoje ou no vencimento? | Pessoas, com exemplos |
| Efeito | O que muda no mundo depois | Consultar não gera cobrança; emitir gera | Pessoas, com testes de aceitação |

O segundo andar esconde os defeitos mais caros. Se o canal manda a idade de hoje e a Fazenda espera a idade em 31 de dezembro, nenhum sistema reclama, e quem faz aniversário em novembro recebe a resposta errada.

::: exemplo Uma ficha de contrato que cabe em meia página
**Serviço:** Calcular taxa. **Dona:** Fazenda, coordenação de arrecadação. **Promessa:** dizer se uma pessoa paga a taxa de coleta em uma data.
**Entrada:** número do cadastro; data de referência, que é a do vencimento. **Saída:** paga ou isenta, com o artigo da lei usado e a data da regra.
**Não faz:** não emite guia, não altera cadastro, não guarda a consulta.
**Limites:** responde em até 1 segundo; até 50 pedidos por segundo; fora do ar aos domingos, das 2h às 4h.
**Versão:** 2, desde 1/10/2026. A versão 1 acaba em 31/3/2027. **Mudança:** aviso de 90 dias. **Discordância:** decide o grupo de donos, em até 10 dias.
:::

A frase "não faz" é a que mais evita brigas, e quase nunca é escrita. A devolução do artigo da lei junto com a resposta também tem um motivo: no balcão, a atendente consegue explicar, e dona Celeste consegue contestar.

## A regra que se disfarça de fluxo
Há um tipo de decisão que entra no meio sem parecer decisão. Alguém desenha uma sequência: consulte o Cadastro, depois a Fazenda, e se a pessoa tiver mais de 65 anos pule a segunda chamada. Isso se chama **orquestração**, um programa central que conduz os passos. O desenho parece transporte. A palavra "se" denuncia a regra.

Orquestrar não é erro. Um processo que atravessa quatro secretarias precisa de alguém que saiba em que passo cada pedido está. O erro é a falta de dona. A orquestração é um **serviço**, com promessa própria ("a segunda via chega em cinco dias"), e merece ficha, dona e versão como os outros. Deixada dentro do barramento, ela vira configuração que ninguém assina.

Entre organizações diferentes, o condutor único funciona ainda pior. No teste da Accenture, o exemplo foi a receita eletrônica, que passa por médica, operadora e farmácia, cada uma com o seu processo. Os autores consideraram o modelo de um condutor central restritivo demais para esse caso [@bierhoff2007, p. 5]. As alternativas para processos longos são tratadas em [aula:saga].

## O intermediário e a identidade de quem pergunta
O envelope também precisa dizer **quem** está perguntando, e aqui o meio cria um risco novo. Se o barramento se apresenta à Fazenda com a própria senha, todos os pedidos parecem vir dele. A Fazenda perde a capacidade de recusar um canal específico, e o registro responde "foi o barramento" para qualquer pergunta sobre abuso.

O W3C faz a distinção que resolve. Uma coisa é proteger cada trecho do caminho. Outra é proteger de uma ponta à outra. Os mecanismos do primeiro tipo podem não atender ao que web services exigem no segundo [@w3cwsarch2004]. É o argumento ponta a ponta de novo, com cadeado.

Na ficha de contrato, isso vira uma linha: "o pedido traz a identidade do canal e, quando houver, a da pessoa atendida; o transporte não as substitui". A Estônia aplica a mesma ideia ao pé da letra, com mensagens assinadas por quem as enviou.

## Quem paga pelo serviço que todos usam
O contrato mais bem escrito pode morrer de falta de orçamento. Um serviço comum custa mais para a dona do que um feito só para ela: precisa atender casos que não são seus, com documentação, prazo e plantão. O ganho aparece na conta dos outros.

Faça a conta com números inventados. Um cálculo próprio custa 100 para cada canal que o escreve. Um serviço preparado para todos custa 180 à Fazenda. Usar o serviço custa 30 a cada canal. Com $n$ canais, contando o da própria Fazenda:

$$ \text{todos juntos: } 180 + 30n \qquad \text{cada um por si: } 100n $$

O serviço comum vence a partir de $n = 3$, com 270 contra 300. A prefeitura inteira ganha. A Fazenda, sozinha, gastou 210 no lugar de 100. Se ninguém dividir a conta, a escolha racional **dela** é fazer só para si, e o reúso não acontece, por melhor que seja a tecnologia.

A economista e cientista política Elinor Ostrom estudou por décadas como grupos cuidam de recursos compartilhados, como água de irrigação e áreas de pesca, sem dono único e sem mercado. Na conferência do Nobel, ela resumiu as características dos arranjos que duraram e que faltavam nos que falharam [@ostrom2009, p. 422]. Um serviço de computador não é um rio: usar não o esgota do mesmo jeito. A plataforma em volta dele, com capacidade, atenção e plantão limitados, é mais parecida. A leitura abaixo é da aula.

| Característica dos arranjos duradouros | Pergunta para os donos de serviços |
|---|---|
| Limites claros de quem usa | Sabemos quais canais consomem cada serviço? |
| Custos na proporção dos benefícios | Quem usa mais paga mais, ou a dona banca tudo? |
| Quem é afetado participa das regras | O balcão vota no prazo de aviso? |
| Vigilância feita por quem usa ou responde a quem usa | A medida é visível a todos? |
| Punições graduais | O primeiro excesso gera um aviso ou um bloqueio? |
| Desempate rápido, barato e perto | Uma discordância se resolve em dez dias? |
| Direito de se organizar | A chefia respeita o que o grupo decidiu? |
| Camadas aninhadas | O que é local fica fora da pauta do grupo? |

Uma revisão de mais de cem estudos, citada por ela, testou a lista. Dois terços deles confirmaram que os arranjos robustos têm a maior parte dessas características e os que falharam, não. Entre os demais, alguns autores acharam a lista rígida demais [@ostrom2009, p. 422-423]. Use-a como roteiro de perguntas, e não como lista de aprovação. A segunda linha costuma ser a mais desconfortável, e as formas de dividir custo entre áreas estão em [aula:showback].

## A lei brasileira pede uma fonte só e admite uma exceção conhecida
A Lei do Governo Digital, de 2021, trata deste assunto sem usar a sigla SOA. Ela vale para a União. Uma prefeitura entra quando adota a lei por norma própria [@lei14129, art. 2º]. Três trechos conversam com a aula.

**A réplica é exceção, e com motivo.** Quem presta serviço público digital deve eliminar a replicação de registros de dados, salvo por desempenho ou segurança [@lei14129, art. 24, V]. É quase a ressalva de Saltzer, Reed e Clark: a versão do meio vale como melhora de desempenho. A lei fala de **registros**, e não de regras. Estender o cuidado à regra copiada é leitura da aula.

**A pessoa pode conferir.** Qualquer um pode verificar se os seus dados nos registros de referência estão certos e completos, e acompanhar quem os acessou [@lei14129, art. 40]. Um barramento que se apresenta com a própria senha a todos os sistemas torna essa resposta impossível.

**Cada um paga a sua adaptação.** O custo de adaptar sistemas e bases para a troca é de cada órgão [@lei14129, art. 41]. A regra é clara e deixa de pé o problema da conta anterior: a dona do serviço mais procurado banca sozinha o que beneficia todos. O decreto que detalha quem responde por cada dado é tema de [aula:donos].

## Controlado ou mercado: escolha por assunto, e não para a casa toda
A arquitetura da OASIS descreve dois regimes de governança e diz que o equilíbrio pode ser diferente por categoria de uso [@oasis2012, p. 83-84]. Na prefeitura, a diferença fica concreta.

| Assunto | Regime | Por quê |
|---|---|---|
| Calcular taxa, dizer quem é isento | Controlado: um serviço só | Duas respostas ferem o direito de alguém |
| Identificar o morador | Controlado, com cuidado dobrado | O erro se espalha por todos os outros |
| Traduzir endereço em ponto no mapa | Mercado: dois serviços podem conviver | A divergência é pequena, e a concorrência melhora os dois |
| Enviar aviso por mensagem | Mercado | Canais têm necessidades diferentes |

O critério da tabela é da aula: **o que acontece com uma pessoa se dois serviços discordarem?** Se ela perde um direito, um dinheiro ou um atendimento, a duplicação é proibida. Se ela só percebe um tom diferente na mensagem, a duplicação é uma forma barata de aprender. Governar tudo com o rigor do primeiro caso gasta a paciência que faltará para ele.

## Mudar sem quebrar tem uma condição que se pode escrever
Quando a Fazenda publica a versão 2, quem usa a versão 1 precisa continuar funcionando. A condição tem dois lados.

::: teorema Troca segura para quem já consome
Seja $A_1$ o conjunto de pedidos que os consumidores atuais enviam e $R_1$ o conjunto de respostas que eles sabem tratar. Um provedor novo aceita os pedidos $A_2$ e devolve, aos pedidos de $A_1$, respostas em $R_2$. Ele não quebra ninguém se $A_1 \subseteq A_2$ e $R_2 \subseteq R_1$, desde que o significado de cada pedido e de cada resposta seja preservado.
:::

::: demonstracao
Tome um pedido qualquer de um consumidor atual. Ele está em $A_1$, logo em $A_2$, e é aceito. A resposta está em $R_2$, logo em $R_1$, e o consumidor sabe tratá-la. Como o significado foi preservado, ele a trata do modo certo. O pedido era qualquer, e o argumento vale para todos.
:::

Em palavras: o provedor pode ficar **mais tolerante** no que recebe e **mais contido** no que devolve. Acrescentar uma resposta nova, como "isenta parcialmente", viola a segunda condição, mesmo parecendo um acréscimo inocente. A regra é a mesma da substituição de tipos, tratada em [aula:substituir], e a retirada planejada de uma versão antiga é parte de [aula:versaodesign].

A primeira condição costuma ser respeitada na prática. A segunda, bem menos. Daniele Romano e Martin Pinzger compararam versões seguidas de quatro serviços públicos reais, entre eles 22 versões do Amazon EC2. Elementos apagados foram perto de 4% das mudanças no EC2, 12% em um serviço de fretes da FedEx e 6% em outro. Os autores leem isso como cuidado para não quebrar clientes. E, entre os elementos **modificados**, uns 92% eram tipos de dados [@romano2012, p. 6-7]. A porta permanece, e o que muda é o que passa por ela.

O detalhe está nas listas de valores permitidos, como "paga" e "isenta". No serviço de fretes, dentro dos tipos alterados, foram 1.141 valores acrescentados e 702 retirados, 83% de todas as mudanças [@romano2012, p. 7]. Cada valor acrescentado em uma resposta é um "isenta parcialmente". Cada valor retirado de um pedido é uma pergunta que deixou de ser aceita. O estudo não separa pedidos de respostas, e por isso não diz quantos clientes quebraram. Os autores acham que os serviços da FedEx têm mais chance de quebrar clientes do que o da Amazon, que cresce por acréscimo de operações [@romano2012, p. 6]. Quatro serviços é pouco para generalizar. Para a ficha de contrato, o recado serve: escreva o que o canal deve fazer com um valor que ele não conhece.

## Testar o que não é seu
Um contrato só vale o que se consegue verificar, e aqui há um custo que os planos esquecem. Quem consome depende de um serviço que ainda não ficou pronto, que muda ou que está fora do ar no dia do teste.

O segundo caso de Delft mostra isso acontecendo. O projeto não controlava as entregas das outras equipes. Nomes de operação, endereços e funções mudaram várias vezes, e nem sempre alguém avisou. As pessoas passaram a escrever peças de mentira, que imitavam o serviço ausente, e o atraso foi de algumas semanas [@nasr2011, p. 21]. No primeiro caso, os testes já eram feitos assim, sem os sistemas reais por trás [@nasr2011, p. 13].

A imitação resolve a espera e cria um risco: ela responde o que **quem consome** imagina. Se a imaginação estiver errada no segundo andar do contrato, o do sentido, tudo passa no teste e falha na estreia. Duas práticas reduzem o risco. A dona publica os exemplos, com pergunta e resposta, e a imitação é montada só com eles. E os mesmos exemplos rodam contra o serviço verdadeiro toda noite.

Os autores também contam que, entre os trabalhos que revisaram, um piloto de migração gastou de duas a três vezes mais esforço em testes do que em embrulhar o código antigo como serviço [@nasr2011, p. 3-4]. É um piloto só, citado por outra pesquisa. Como ordem de grandeza para um orçamento, já serve: se a proposta não tem uma linha para testes entre equipes, ela está incompleta.

## Três funções de governança, com nomes de gente
A nona linha, que ninguém escreveu na ata, seria "quem decide quando discordamos". A separação da OASIS entre liderança, corpo de governança e gestão vira uma tabela pequena na prefeitura.

| Função | Na prefeitura | Decide | Não decide |
|---|---|---|---|
| Liderança | Quatro secretárias e secretários, duas vezes por ano | Que todo serviço tem dona e prazo de aviso | O conteúdo de cada contrato |
| Corpo de governança | Quatro donas de serviço, uma hora por mês | Regras comuns, exceções e desempate | A regra de negócio de cada secretaria |
| Gestão | Raul e a equipe do barramento | Detalhes técnicos e medida do cumprimento | Se a regra é boa |

Um limite do texto original vale para o caso: definir regras não garante nada se o cumprimento não puder ser medido, e a medida precisa estar visível para todos os participantes [@oasis2012, p. 81]. Uma medida que caiba na parede: quantos serviços têm dona, quantos têm versão antiga com data, quantos mudaram sem aviso no trimestre.

# quebre
## A cópia da regra é um defeito medido fora da prefeitura também
O caso das duas idades é inventado. O problema não é. Na Universidade de Brasília, a dissertação de Everton Agilar parte de um centro de informática em que as mesmas regras de negócio estavam escritas em vários sistemas. O efeito descrito é retrabalho e mais chance de falha quando as versões não coincidem [@agilar2016, p. 4]. Um único sistema de assistência estudantil convivia em três versões, com 16.087, 11.078 e 9.558 linhas de código [@agilar2016, p. 86].

A resposta do trabalho foi pôr as regras em uma camada de serviços e criar um barramento para eles. Quatro anos depois, outra dissertação da mesma universidade estudou esse barramento já em uso. O ponto de partida é uma cena conhecida: a pessoa entra no sistema, clica no menu e nada aparece, porque a tela funciona e o serviço atrás dela não [@santos2020, p. 6]. O autor lembra o risco descrito na literatura, o de o barramento ser um ponto único de falha [@santos2020, p. 21]. E justifica vigiar a peça, porque a queda de um recurso central, como a autenticação, poderia impedir a entrada nas aplicações [@santos2020, p. 68]. As duas pesquisas, lidas juntas, são o caso da prefeitura em tamanho real: a cópia da regra sai, e a dependência do meio entra.

## Quanto da promessa chegou
A tese de Nils Joachim, defendida em Bamberg em 2012, é o estudo mais cuidadoso que encontramos sobre o que SOA entrega. Ele enviou questionários a 955 responsáveis por arquitetura em empresas de serviços da Alemanha e recebeu 174 respostas, 18,2% [@joachim2012, p. 18]. Para medir benefícios, 162 estavam completas o bastante [@joachim2012, p. 28].

O retrato de partida é ruim. A tese cita um levantamento da Forrester com as 2.000 maiores empresas do mundo: 84% diziam usar ou estar prestes a usar SOA, 12% alcançavam os benefícios pretendidos e 55% ficavam abaixo ou lutavam para obtê-los [@joachim2012, p. 6 e 72]. O relatório é pago, e o conhecemos só pela tese.

Os dados do próprio Joachim são menos sombrios e mais precisos. Mais SOA anda junto com mais de todos os seis benefícios medidos. O tamanho do efeito é que decepciona quem comprou uma revolução.

| Benefício | Força da relação (β) | Variação explicada a mais por SOA |
|---|---|---|
| Acompanhar processos | 0,417 | 15,7% |
| Agilidade | 0,353 | 11,6% |
| Processar do início ao fim sem intervenção | 0,329 | 9,9% |
| Integrar com outras empresas | 0,240 | 5,4% |
| Qualidade de dados | 0,233 | 4,8% |
| Reduzir custo | 0,195 | 3,2% |

Fonte: [@joachim2012, p. 128]. O β é um coeficiente padronizado, que vai de perto de zero (sem relação) a perto de um. Repare na ordem. O benefício mais prometido nas vendas, cortar custo, é o último. O autor acrescenta que se consegue flexibilidade sem SOA [@joachim2012, p. 28].

::: limite O que esses números permitem afirmar
São respostas de uma pessoa por empresa, em uma escala de opinião, em um país, no mesmo momento. O estudo mostra associação e não prova causa. A própria tese admite que não conseguiu valores em dinheiro: as perguntas de custo tiveram poucas respostas [@joachim2012, p. 41].
:::

Outra pesquisa, com 108 organizações, chega a um retrato compatível: quem implantou SOA relatou melhor integração entre aplicações e ligação mais rápida com parceiros, e o apoio da alta direção foi o fator que mais ajudou a implantar [@boh2010].

## O comitê novo atrapalha, e o serviço bem cuidado ajuda
Aqui está o resultado que mais contraria o manual. Joachim, Daniel Beimborn e Tim Weitzel testaram sete mecanismos de governança em 81 organizações que usavam SOA. A pergunta: quais deles andam junto com reúso?

```svg alt="Barras da relação com o reúso: gestão dos serviços 0,48; padrões 0,27; formação 0,15; corpo decisório novo menos 0,38; os outros três sem relação significativa" legenda="À direita da linha, o mecanismo anda junto com mais reúso. À esquerda, com menos. São 81 organizações, no modelo sem modularidade. Dados de Joachim (2012), p. 241; desenho da aula."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">relação com o reúso (β)</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#e6edf3">Gestão dos serviços</text><rect x="262" y="44" width="77.12" height="20" fill="#34d399"/><text x="345.12" y="59" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0,48</text><text x="14" y="92" font-size="15" text-anchor="start" fill="#e6edf3">Padrões</text><rect x="262" y="78" width="43.36" height="20" fill="#34d399"/><text x="311.36" y="93" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0,27</text><text x="14" y="126" font-size="15" text-anchor="start" fill="#e6edf3">Formação das pessoas</text><rect x="262" y="112" width="24.32" height="20" fill="#34d399"/><text x="292.32" y="127" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0,15</text><text x="14" y="160" font-size="15" text-anchor="start" fill="#a9b7c6">Processo de criação</text><rect x="262" y="146" width="19.04" height="20" fill="#64748b"/><text x="287.04" y="161" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">0,12</text><text x="14" y="194" font-size="15" text-anchor="start" fill="#a9b7c6">Conversa TI e negócio</text><rect x="262" y="180" width="2" height="20" fill="#64748b"/><text x="269.6" y="195" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">0,01</text><text x="14" y="228" font-size="15" text-anchor="start" fill="#a9b7c6">Trabalho entre áreas</text><rect x="257.04" y="214" width="4.96" height="20" fill="#64748b"/><text x="268" y="229" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">−0,03</text><text x="14" y="262" font-size="15" text-anchor="start" fill="#e6edf3">Corpo decisório novo</text><rect x="201.2" y="248" width="60.8" height="20" fill="#fb8b8b"/><text x="268" y="263" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">−0,38</text><path d="M262 34V278" stroke="#a9b7c6" stroke-width="1.5"/><text x="14" y="300" font-size="15" text-anchor="start" fill="#a9b7c6">cinza: sem relação significativa</text></svg>
```

Criar um corpo decisório **novo** para SOA apareceu com sinal negativo, −0,38. Ter processos claros de **gestão dos serviços**, com inventário, versões e responsáveis, foi o mais forte, 0,48. Padrões vieram depois, 0,27, e formação das pessoas ajudou pouco, 0,15. Os mecanismos explicam 48,7% da variação do reúso, contra 6% das características da empresa sozinhas [@joachim2012, p. 240-241].

Os autores oferecem uma explicação que qualquer pessoa de repartição reconhece. O comitê novo costuma ser **somado** aos que já existiam. Mais gente precisa concordar, tudo demora, e os departamentos passam a esconder iniciativas para não passar por ali [@joachim2012, p. 243].

Uma nota de rodapé da tese pede freio na leitura. Nos dois grupos que o autor comparou, o de quem começou há pouco e o de quem já tinha cinco anos de SOA, perto de 90% deram nota de 1 a 3, em 5, para a criação de corpos novos [@joachim2012, p. 243]. Ou seja, poucas empresas tinham mesmo um comitê novo forte, e o sinal negativo se apoia em diferenças entre "nenhum" e "um pouco".

::: debate Então é melhor não ter equipe central?
**Joachim e colegas** respondem que o melhor é usar um corpo que já funcione e investir na gestão dos serviços.

**Nasr, Gross e van Deursen**, da pesquisa de Delft, acompanharam duas organizações por dentro e recomendam o contrário: nos dois casos, um centro de coordenação foi benéfico [@nasr2011, p. 24].

**Dá para conciliar lendo os detalhes.** No segundo caso de Delft, o centro foi criado e não funcionou. As pessoas designadas tinham outros projetos e davam prioridade a eles. Só melhorou quando a direção liberou o tempo delas [@nasr2011, p. 18]. No primeiro, o centro deu certo por ser visto como independente e por ter um método em que as unidades participavam [@nasr2011, p. 11]. O que a pesquisa alemã mede como "corpo novo" inclui os dois tipos, o que tem tempo e o que só tem nome.

**A leitura da aula:** pergunte o que o centro **faz** na semana. Se ele cuida do inventário, das versões e dos avisos, está do lado do 0,48. Se ele só aprova, está do lado do −0,38.
:::

Os dois estudos têm limites opostos. Um tem muitas empresas vistas de longe. O outro tem duas vistas de perto, em projetos conduzidos por uma consultoria, com nomes trocados por sigilo. E nenhuma das duas organizações tinha terminado a migração quando o relatório foi escrito. Os autores dizem que não dá para saber se custo e flexibilidade melhoraram [@nasr2011, p. 23].

## O número bom também pede leitura
Seria fraco desconfiar só das histórias ruins. A revisão do MITRE traz um caso favorável: a seguradora Guardian Life criou cerca de 60 serviços em 28 meses, 50 deles usados pelos três sistemas principais, com economia de 30% no orçamento de desenvolvimento [@pizette2009, p. 3].

É um resultado impressionante, e três perguntas ajudam a usá-lo. **Trinta por cento em relação a quê?** Ao ano anterior, ao que se esperava gastar ou ao que se gastaria sem os serviços? O texto não diz. **Quem mediu?** O caso chega por uma cadeia de citações, e não por uma auditoria. **Por que deu certo?** Os serviços atendiam três sistemas da mesma empresa, ligados ao mesmo negócio de seguros. É o cenário mais favorável ao reúso, com um dono só para a conta. A prefeitura, com quatro donos, não herda o número.

A mesma régua vale para a tabela de Joachim e para os 0,48 da gestão de serviços. Nenhum deles é promessa para a sua organização. São motivos para medir na sua.

## Credit Suisse: os números de quem fez cedo
O caso mais documentado de SOA bem-sucedida é o do banco suíço, contado quase sempre por gente da casa. Leia com esse desconto.

Em 2006, dois arquitetos do banco escreveram que havia cerca de mil serviços, chamados 15 milhões de vezes por dia, e 19 domínios de aplicação que conversavam por um barramento. Todas as telas buscavam dados no computador central por serviços [@hagen2006]. Em 2008, uma revista de gestão de tecnologia registrou 2.200 serviços, umas 200 aplicações e quatro bilhões de chamadas por ano [@klostermeier2008].

::: exemplo Conferindo dois números que parecem brigar
Quinze milhões por dia, todos os dias, dariam 5,5 bilhões por ano em 2006, mais do que os quatro bilhões de 2008. Os serviços dobraram e o uso caiu? Se o primeiro número for de **dias úteis**, com 250 no ano, a conta vira 3,75 bilhões, e as duas fontes combinam. Nenhum dos textos diz qual é o caso. Antes de citar um volume em uma apresentação, pergunte: por dia de quê?
:::

O que o banco conta de mais útil não está no volume. Está no que doía. Em 2008, o padrão escolhido dez anos antes tinha perdido fornecedores, e quem entrava na profissão já não o conhecia. O banco montava uma infraestrutura nova ao lado da antiga. E, na instalação em outros países, as dificuldades eram mais de organização do que de técnica [@klostermeier2008]. O contrato durou mais do que a tecnologia que o transportava. É o melhor argumento a favor de separar os dois.

A mesma reportagem traz, quase de passagem, a terça-feira da prefeitura em tamanho de banco. Se a infraestrutura comum cai, escreve o jornalista, em menos de três segundos todos os alarmes acendem, porque quase todos os serviços param juntos: do caixa eletrônico ao balcão e ao sistema da bolsa [@klostermeier2008]. É a coluna "todos" do programa das quedas. Dez anos de SOA bem governada não tiraram esse efeito. Quem escolhe o ponto comum escolhe também investir para que ele não caia.

## Estônia: governança no centro, tráfego nas pontas
E se a prefeitura tirasse o tráfego do meio? A Estônia faz isso desde dezembro de 2001, com uma camada de troca de dados chamada X-Road. No fim de 2016, ela ligava 975 organizações, com 1.789 serviços de 246 provedores e cerca de 575 milhões de transações por ano, em um país de 1,3 milhão de habitantes [@freudenthal2017, p. 2].

```svg alt="Uma autoridade central manda configuração assinada às organizações, por linhas tracejadas. Os pedidos vão direto de uma organização a outra" legenda="O tracejado roxo é governança. As linhas verdes são o tráfego. Procure uma linha verde que passe pelo centro: não existe. Os nomes das organizações são exemplos da aula."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><rect x="110" y="14" width="180" height="58" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Autoridade central</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">cadastro e políticas</text><path d="M150 72L71 166" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5" fill="none"/><path d="M250 72L329 166" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5" fill="none"/><text x="200" y="118" font-size="15" text-anchor="middle" fill="#c084fc">configuração</text><text x="200" y="138" font-size="15" text-anchor="middle" fill="#c084fc">assinada</text><path d="M128 192H270" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.4s" repeatCount="indefinite" path="M128 192H270"/></circle><path d="M128 290H270" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-3.2s" repeatCount="indefinite" path="M128 290H270"/></circle><path d="M128 206L270 276" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M128 206L270 276"/></circle><rect x="14" y="170" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="71" y="198" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Receita</text><rect x="272" y="170" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="329" y="198" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Hospital</text><rect x="14" y="268" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="71" y="296" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Escola</text><rect x="272" y="268" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="329" y="296" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Município</text><text x="200" y="336" font-size="15" text-anchor="middle" fill="#34d399">os pedidos vão direto, assinados</text></svg>
```

Uma autoridade central mantém o cadastro dos membros, a lista de certificadores aceitos e as políticas. As mensagens **não passam por ela**: vão direto de uma organização a outra, por um servidor de segurança padronizado que cada uma instala. As mensagens são assinadas e carimbadas com hora [@freudenthal2017, p. 3-4].

Compare com a terça-feira da prefeitura. Os três papéis da aula continuam lá, e o arranjo é outro. O serviço decide na ponta. O transporte está distribuído em centenas de peças iguais. A governança é o que ficou no centro. Se o cadastro central parar por um tempo, quem já tem a cópia assinada da configuração tem com o que continuar. A última frase é dedução da aula a partir do desenho, e não um resultado medido no artigo. E tem limite: a validade dos certificados precisa ser renovada de tempos em tempos, com prazo fixado pela autoridade [@freudenthal2017, p. 5]. Os autores são da empresa que desenvolveu o sistema, o que pede cuidado com o tom e não com os dados do cadastro.

O preço também existe. Cada organização precisa operar o seu servidor, e exigir isso de um posto de saúde pequeno é diferente de exigir de um ministério.

Daria certo aqui? Em 2021, Kelson de Almeida montou na Universidade Federal da Paraíba um protótipo com o X-Road, imitando o pedido do Auxílio Emergencial. Os módulos faziam o papel do banco, da Receita, da Previdência e do Ministério do Trabalho, com pessoas fictícias, e as respostas chegavam na hora [@almeida2021, p. 61-63]. O ensaio mostra que as peças se encaixam. Ele rodou em ambiente local, e o próprio autor deixa para depois os testes de carga e o que fazer quando a comunicação falha [@almeida2021, p. 73]. São as duas perguntas da terça-feira às 14h.

## Estados Unidos: o meio entregava, e ninguém olhava se a resposta servia
A lei de saúde americana de 2010 criou um caso quase perfeito para esta aula. Para saber se uma pessoa tem direito a subsídio, o governo precisa consultar a Receita, a Previdência e a Segurança Interna. O órgão responsável construiu um ponto único de ligação com essas fontes, o *data services hub*.

O escritório de auditoria do Congresso, o GAO, examinou o primeiro período de inscrições, encerrado em março de 2014. O órgão não acompanhava se as consultas traziam informação útil. Para a operação do centro, os dois resultados, "aqui está o dado" e "não tenho o dado", eram válidos, e ninguém distinguia um do outro [@gao2016, p. 10]. Só na Receita, faltou informação de renda ou de família para consultas que representavam cerca de 30,7 milhões de pessoas [@gao2016, p. 12].

Do lado de fora, o efeito foi grande. Cerca de 431 mil inscrições, com 1,7 bilhão de dólares em subsídios, ainda tinham divergências sem solução em abril de 2015, meses depois do fim do ano de cobertura. Eram uns 34% das divergências [@gao2016, p. 17]. Em um teste com inscrições fictícias, 11 de 12 foram aprovadas [@gao2016]. Os auditores avisam que esse teste ilustra e não pode ser generalizado.

Leia pelos três papéis. O **transporte** estava correto, e até virtuoso: por decisão de projeto, ele não guardava dados pessoais [@gao2016, p. 10]. Os **serviços** respondiam ao que lhes perguntavam. O que faltou foi alguém com a tarefa de olhar o conjunto e dizer: "as respostas estão chegando, e um terço das divergências continua aberto". Era uma tarefa de governança.

A lição para o painel da prefeitura: **entrega de mensagem não é sucesso de serviço**. Meça as duas coisas em separado. A dona da promessa responde pela segunda.

## Três retratos do Brasil
**A tecnologia correu, e o negócio não veio.** A tese de Claynor Mazzarolo, na Universidade de Brasília, aplicou um modelo de maturidade ao programa de SOA do Ministério da Saúde em 2011, 2012 e 2014. Os domínios de arquitetura, informação e tecnologia avançaram, com investimento significativo. Os estratégicos não acompanharam. A conclusão é que o programa era técnico e operacional, sem o devido patrocínio do negócio [@mazzarolo2015, p. 124-125]. É um caso só, avaliado por um questionário de 12 horas criado pelo próprio autor [@mazzarolo2015, p. 108], com perguntas que mudaram entre as rodadas.

**A camada federal de troca de dados cresceu, e o desempate faltou.** O programa Conecta gov.br publica serviços de dados entre órgãos federais. Uma auditoria da Controladoria-Geral da União, noticiada em janeiro de 2026, contou 2.536 integrações entre 2020 e 2024. No catálogo, encontrou 86 serviços, dos quais 47 tinham pelo menos um órgão usando e 25 tinham integração registrada com serviços digitais ao público [@grossmann2026]. São 55% e 29%. E cerca de 85% das integrações se concentravam em três cadastros: CPF, CNPJ e CEP [@grossmann2026].

**A leitura do reúso muda com a pergunta.** Pelo volume, o programa é um sucesso. Pelo catálogo, quase metade não tinha adesão registrada naquela plataforma. O órgão responsável explicou que muitos preferem publicar ou consumir por fora dela [@grossmann2026]. As duas coisas podem ser verdade, e só quem mantém o inventário consegue dizer. A auditoria apontou ainda que não havia instância funcionando para resolver conflitos entre quem pede e quem guarda o dado [@grossmann2026]. É a linha que faltava na ata da prefeitura. Apareceu também a conta que ninguém quer dividir: o órgão central evitava discutir o rateio do custo, com receio de frear a adesão, e os auditores viram nisso um risco para a continuidade [@grossmann2026]. É a Fazenda dos 210 contra 100, em escala federal. Conhecemos o relatório pela reportagem, porque não achamos uma cópia oficial que abrisse. A regra federal mudou em dezembro de 2026, e quem trata dela é [aula:donos].

## O padrão aberto não garantiu que as peças conversassem
Se todos seguem o mesmo padrão, tudo se encaixa? Kevin Bierhoff, da Universidade Carnegie Mellon, e dois colegas da Accenture contaram, em um artigo de 2007, os testes de um projeto interno com plataformas de vários fornecedores. Encontraram três causas de desencaixe: cada fornecedor adotava os padrões em um ritmo, cada um adotava **partes** diferentes do mesmo padrão, e os padrões dependiam uns dos outros [@bierhoff2007, p. 4-5].

O exemplo da entrega confiável é quase uma parábola. Uma especificação virou padrão oficial quando já existia outra, melhor e incompatível. Fornecedores tiveram de escolher entre a oficial e a boa, e quem comprava pagou pela diferença [@bierhoff2007, p. 4].

Cesare Pautasso, Olaf Zimmermann e Frank Leymann ajudam a entender de onde vinha a sensação de peso. Eles compararam, decisão por decisão, os web services completos e o estilo REST. Os dois diferem no número de decisões a tomar e na quantidade de alternativas em cada uma. A complexidade percebida vinha da liberdade de escolha [@pautasso2008]. Para integrações simples e avulsas, eles recomendam REST. Para exigências avançadas de qualidade de serviço, os web services completos.

## O obituário de 2009 e o que ele dizia de verdade
Em janeiro de 2009, Anne Thomas Manes, analista da consultoria Burton Group, publicou o obituário de SOA em um blog. O título correu o mundo, e o argumento, bem menos. No mesmo dia, ela explicou a um jornalista o que tinha visto: milhões investidos, sistemas que não ficaram melhores e, em alguns casos, custos maiores e projetos mais longos. Os poucos casos com resultado espetacular tinham feito uma transformação ampla da área de tecnologia, em vez de pôr interfaces por cima das aplicações. E a conversa tinha saído de arquitetura e serviços para barramentos [@krill2009].

O fim do texto quase nunca é citado. Segundo ela, a palavra morreu, e a necessidade de uma arquitetura orientada a serviços estava mais forte do que nunca. O exemplo de sucesso que ela deu foi uma empresa de engenharia que nem usava a sigla [@krill2009]. Uma revisão do MITRE, escrita para órgãos públicos dos Estados Unidos no mesmo ano, avisava que SOA não é remédio para tudo nem algo que se compre [@pizette2009, p. i].

A crítica de James Lewis e Martin Fowler, em 2014, é da mesma família: complexidade escondida no barramento, iniciativas de anos que custaram milhões sem entregar valor e governança central que impede a mudança [@lewisfowler2014]. Uma revisão de 2019 com fontes da prática e da academia deu nome ao primeiro defeito, uso indevido do barramento: posto como centro único, ele vira gargalo da arquitetura **e** da organização [@neri2019, p. 8].

## Quem perde quando a regra sai do lugar
As pesquisas medem reúso e agilidade. Quase nenhuma pergunta por dona Celeste. Uma resposta automática e errada sobre isenção atinge quem tem menos condição de contestar: quem não guarda a tela, quem não pode voltar na quinta, quem acredita que o computador sabe.

A lei brasileira dá a ela dois pontos de apoio. A LGPD garante o direito de pedir revisão de uma decisão tomada só por tratamento automatizado de dados pessoais que afete seus interesses, e obriga a explicar os critérios usados [@lgpd2018, art. 20]. Cumprir isso exige saber **qual regra** respondeu. Com duas cópias, a prefeitura nem sabe o que explicar. Como a lei se aplica a um caso real, quem diz é uma advogada ou a pessoa encarregada de dados.

Há também uma redistribuição de poder entre equipes. Quem opera o meio ganha visão de tudo e passa a ser consultado sobre tudo. Quem conhece a regra perde a palavra final sem ter sido avisado. No segundo caso de Delft, o pessoal técnico resistia por medo de que seu conhecimento deixasse de ser necessário [@nasr2011, p. 25]. Chamar isso de resistência a mudanças é preguiça. Era uma leitura correta do risco, e melhorou quando alguém explicou o que aconteceria com cada um.

## O favor de dois dias que virou regra no meio do caminho
Ninguém decide pôr regra de negócio no barramento. Alguém ajuda alguém. Esta história é inventada e se passa em uma federação de 22 campings, com reservas em um sistema comum.

**Setembro.** Cleide coordena os campings do litoral e pede à equipe de Reservas uma exigência nova: em feriado, mínimo de duas noites. Adauto, dono do serviço de disponibilidade, responde com sinceridade: "entra na fila, seis semanas". O feriado é em quatro.

**Dois dias depois.** Wanda, que opera o barramento, escuta a queixa no almoço. Ela consegue fazer aquilo no próprio barramento: se o camping é do litoral e a data é feriado, recusar uma noite. Fica pronto na mesma semana. Cleide manda flores.

**Até janeiro.** São nove favores. Cada um pede umas quatro horas de cuidado por mês, 36 ao todo, que Wanda faz depois do expediente.

**Carnaval.** Adauto publica no serviço uma regra oficial: na semana do feriado, a vaga que sobrou pode ser vendida por uma noite só. Avisa os canais. Não avisa Wanda, porque não sabe que deveria. Durante três dias, 132 famílias recebem duas respostas: o serviço diz que há vaga, e o meio do caminho recusa, com uma condição antiga que ninguém mais lembrava.

### Quem ganhou com cada favor
Procure a pessoa que agiu mal. Cleide tinha quatro semanas e uma fila de seis. Adauto atende os pedidos na ordem, porque foi cobrado por atender amigos primeiro. Wanda viu um problema que sabia resolver.

Mas todo mundo recebeu algo por não falar. Cleide recebeu a regra sem negociar prioridade. Adauto recebeu uma fila menor, e chegou a mostrá-la como melhoria. Wanda recebeu o que o cargo dela não dá: o barramento só é notado quando cai, e os favores a tornaram querida. A avaliação do ano dizia "indispensável".

Kan Ouyang e colegas mediram esse retorno. Em 89 grupos de uma empresa de telecomunicações e de dois jardins de infância na China, com 362 pessoas, quem dava mais favores do que recebia tinha **mais** prestígio entre os colegas três meses depois, em parte porque parecia mais competente [@ouyang2018, p. 18 a 20 e 24 a 26 do manuscrito]. Os autores avisam que não dá para firmar causa, e que não mediram o tamanho dos favores [@ouyang2018, p. 31 do manuscrito]. Também não mediram o que nos interessa aqui: o que o favor faz com o sistema de quem **não** estava na conversa. Essa parte é leitura da aula.

O estudo muda o tom do conselho. Dizer a Wanda "pare de ajudar" é pedir que ela abra mão da única coisa que a tornava visível.

### Três jeitos de sair, e quem perde em cada um
Arrancar as nove regras no mesmo dia limparia o desenho e quebraria nove acordos que os campings consideram seus. Deixar como está é esperar o próximo feriado. Devolver uma por mês, a pior primeiro, levaria nove meses, e só funciona se a causa também mudar: a fila de seis semanas.

Fizeram a terceira saída, com uma condição. Adauto separou um dia por semana para pedidos de fora, com um limite: o que cabe em um dia entra na semana seguinte. O preço é aritmético. Um projeto dele, de dez semanas, passa a levar 12,5. Ele perguntou à direção da federação se isso era aceitável **antes** de prometer, e a resposta demorou. O dia dos pedidos também não cobre tudo: um favor de três semanas de trabalho continua na fila, e Cleide foi avisada disso.

Wanda pediu que a retirada não fosse contada como limpeza de erro. A nota aos campings dizia: "a regra que Wanda criou em setembro salvou o feriado. Agora ela passa a morar em Reservas, com a mesma equipe que cuida das datas". Ela virou a pessoa que lê todo pedido novo e diz de quem ele é. Ainda recebe agradecimentos, em menor número. Disse que sente falta.

::: exercicio Ajude sem guardar a regra
Você cuida das integrações de uma rede de bibliotecas. Um colega pede: "põe no meio do caminho que leitor com multa não reserva? São dez linhas. O time de Empréstimos só pode em um mês, e o festival é na semana que vem." Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Consigo fazer as dez linhas, e o problema delas é depois: quando Empréstimos mudar a multa, a minha cópia vai recusar gente errada. Vou agora com você falar com a Sílvia, de Empréstimos. A pergunta é se cabe uma versão pequena antes do festival. Se não couber, faço no meio com a autorização dela por escrito, um aviso a cada recusa e o dia de sair, 30 de junho. Se ela disser que a regra está errada, eu não ponho. Quem conta ao pessoal do festival, você ou eu?"

**Correção, de 0 a 5.** Diz o que acontece quando a dona mudar a regra (1). Leva o pedido à dona, em vez de só recusar (1). Tem uma saída para a urgência verdadeira (1). A saída tem autorização da dona, sinal e data de fim (1). Aceita que a dona pode dizer não (1).
:::

**Um degrau acima.** Uma principal conta quantas regras moram no meio e trata cada uma como um pedido que a dona não conseguiu atender: é um mapa das filas. Uma diretora revê os seus próprios elogios. Ela premiou Adauto pela fila curta e Wanda por ser indispensável, no mesmo ano, sem perceber que eram a mesma história.

# agora
## Um roteiro para a segunda-feira
Escolha **uma** informação que já deu briga entre duas áreas. Não comece pelo catálogo inteiro.

1. **Ache as cópias.** Procure a regra pelo número que ela usa ("65", "2%"), e não pelo nome. Anote cada lugar em que ela aparece.
2. **Pergunte quem é a dona.** A resposta certa é o nome de uma pessoa. "O sistema" e "a TI" não servem.
3. **Escreva a meia página.** Use a ficha de contrato de "Linha a linha". O campo "não faz" é obrigatório.
4. **Meça o medo.** Se a cópia existe por velocidade, meça o tempo da chamada à dona antes de discutir.
5. **Troque um consumidor.** O de menor risco primeiro. Compare as respostas da cópia e da dona por duas semanas e guarde as diferenças.
6. **Marque o fim da cópia.** Data, responsável e o que acontece se alguém ainda usar.
7. **Combine o desempate.** Uma frase: "se discordarmos, decide fulana em dez dias". Use um grupo que já se reúne.

O passo 7 segue a pesquisa alemã: aproveitar um corpo que funciona rendeu mais do que criar outro. Pare aqui e veja se doeu menos na semana seguinte. Só então pense em uma peça no meio.

**Quando não usar este roteiro.** Com um consumidor só, um contrato simples entre duas pessoas resolve. Com uma equipe só, dona dos dois lados, uma biblioteca compartilhada custa menos; veja [aula:monolito] e [aula:modular].

## Que arranjo combina com a sua situação
A tabela resume a aula em decisões. Leia por linha e pare na primeira que descreve você.

| Situação | Comece por | Deixe para depois |
|---|---|---|
| Uma equipe, um sistema | Módulos com fronteira clara | Serviços e barramento |
| Dois ou três donos, poucos pares em uso | Contratos e pontes diretas | Peça no meio |
| Muitos donos, formatos antigos, pares demais | Contratos, formato comum e transporte sem regra | Centro de excelência |
| Donos independentes, dado sensível, escala de país | Autoridade central e tráfego nas pontas | Barramento único |
| Barramento cheio de regras | Devolver uma regra por mês à dona | Trocar de produto |

A terceira linha é a prefeitura. A quarta é a Estônia. A quinta é a situação mais comum em empresas que compraram a plataforma primeiro, e a mais ingrata, porque ninguém elogia uma regra que voltou para casa.

## Como conversar com quem copiou a regra
Raul não fez nada escondido. Entrar na sala com "quem autorizou?" encerra a conversa, e a próxima cópia será feita em silêncio. Uma ordem que costuma funcionar melhor, sugerida pela aula:

1. **Agradeça o motivo.** "O site estava lento e você resolveu. O problema da lentidão era real?"
2. **Mostre uma pessoa.** "Dona Celeste recebeu duas respostas." O caso concreto tira o assunto do campo da opinião.
3. **Pergunte o que ele teme.** Quase sempre é voltar a ser cobrado pela lentidão. Combine quem responde por ela agora.
4. **Meça juntos.** O décimo de segundo do caso mudou mais opiniões do que qualquer argumento.
5. **Registre a saída, e não a culpa.** "A partir do dia 12, a isenção vem da Fazenda. Se passar de 1 segundo, a Fazenda é avisada."

Se a cópia existe porque a dona não atende os pedidos, o conserto é do lado dela. Uma regra bem localizada em uma área que não responde continua sendo um problema para quem está no balcão.

## Exercícios
::: exercicio 1. A conta honesta
Uma cooperativa tem 3 canais e 6 sistemas. Só 8 dos 18 pares têm uso. Quantas ligações o ponto comum poupa na conta de venda e na conta honesta? O que você recomenda?
:::

::: solucao
Na conta de venda: $18 - 9 = 9$. Na honesta: $8 - 9 = -1$. O ponto comum acrescenta uma ligação. Recomende pontes diretas com a **mesma** ficha de contrato, e refaça a conta quando surgirem usos novos. Se os 8 pares usam formatos muito diferentes para os mesmos dados, o acordo sobre o significado vale a pena mesmo sem barramento.
:::

::: exercicio 2. Envelope ou carta
Classifique cada tarefa pedida ao barramento: (a) recusar mensagens maiores que 2 MB; (b) completar o CEP a partir da rua; (c) recusar pedidos de quem tem dívida; (d) trocar a data de DD/MM/AAAA para AAAA-MM-DD; (e) mandar primeiro os pedidos de pessoas idosas.
:::

::: solucao
(a) Envelope: o tamanho não depende do sentido. (d) Embalagem: a mesma data, em outra escrita. (c) Carta: é regra da Fazenda, com lei por trás. (b) Fronteira, mais perto da carta: rua com o mesmo nome em dois bairros exige interpretação, e o erro grava um endereço falso; deve ser um serviço do Cadastro. (e) Depende de onde está a decisão. Se o canal já marca a prioridade no cabeçalho, seguindo uma regra escrita pela dona do atendimento, o barramento obedece ao envelope. Se ele abre a carta para ler a idade, decidiu.
:::

::: exercicio 3. A troca é segura?
A versão 1 de "Calcular taxa" recebe número do cadastro e data, e responde "paga" ou "isenta". A versão 2 aceita também um pedido sem data, que ela entende como hoje, e responde "paga", "isenta" ou "em análise". Aplique o teorema da troca segura. Conserte a versão 2.
:::

::: solucao
Os pedidos antigos continuam aceitos: $A_1 \subseteq A_2$. As respostas não: "em análise" está em $R_2$ e fora de $R_1$. Um canal antigo pode tratar a resposta desconhecida como erro ou, pior, como "paga".

Dois consertos defensáveis. No primeiro, a versão 2 só devolve "em análise" a quem declarar que sabe tratá-la, e responde aos demais como antes. No segundo, "em análise" vira uma operação nova, e a antiga fica intacta. Mandar todo mundo atualizar no mesmo dia também funciona no papel, e contraria a razão de existir um contrato entre donos diferentes.
:::

::: exercicio 4. A causa comum
No programa das quedas, a reserva deixa 1,76 hora por ano sem nada. Quanto disso vem da causa comum? E se, em vez de uma reserva, a prefeitura gastasse para reduzir a causa comum de 20% para 5%?
:::

::: solucao
Com indisponibilidade $b = 0{,}001$ e causa comum $\beta = 0{,}2$: a parte comum é $\beta b = 0{,}0002$, ou $1{,}752$ hora por ano. A parte de duas falhas separadas é $(0{,}8 \times 0{,}001)^2 = 6{,}4 \times 10^{-7}$, menos de 0,006 hora, uns 20 segundos. Quase tudo vem da causa comum.

Com $\beta = 0{,}05$: $0{,}438 + 0{,}0079 \approx 0{,}45$ hora. Aplicar a configuração em uma máquina, esperar uma hora e só então aplicar na outra rende mais do que qualquer máquina extra. O modelo supõe que o tempo de troca entre as máquinas é zero, o que só se sabe ensaiando.
:::

::: exercicio 5. Leitura crítica de um estudo
Uma gerente leu que "comitês de SOA reduzem o reúso em 38%" e quer extinguir o grupo de donas da prefeitura. O que há de errado na frase? O que o estudo permite dizer a ela?
:::

::: solucao
**O número.** −0,38 é um coeficiente padronizado, e não uma porcentagem de queda. Quer dizer que empresas com um desvio padrão a mais em "corpo novo" tinham, em média, 0,38 desvio padrão a menos em reúso, mantidos os outros fatores.

**A causa.** As 81 respostas são do mesmo momento. Empresas com problemas de reúso podem ter criado comitês **por isso**.

**O alvo.** A pergunta era sobre criar um corpo **novo** só para SOA. O grupo de donas pode ser um corpo que já existia.

**O contexto.** Empresas de serviços da Alemanha, por volta de 2010.

**O que dizer:** "o estudo não apoia extinguir o grupo. Ele apoia verificar se ele se soma a outro e se cuida do inventário, das versões e dos avisos. Se a única tarefa for aprovar, vamos mudar a tarefa".
:::

::: exercicio 6. Questão de qualificação: três secretarias e um consultor
A prefeitura fictícia de Vila Aurora tem 12 sistemas, 6 canais e 41 pares em uso. A Saúde e a Educação publicam 9 serviços com ficha completa. A Fazenda tem 7 serviços sem ficha, usados por todos. Em seis meses houve 4 paradas gerais: 2 por configuração do barramento, 1 por queda de energia e 1 por excesso de chamadas da Educação. A regra de isenção existe em 3 lugares. Uma consultoria propõe trocar o barramento por um produto de 1,2 milhão de reais e criar um centro de excelência com 8 pessoas. A diretora de tecnologia prefere acabar com o barramento e ligar tudo direto. Você tem 300 mil reais, 9 meses e uma pessoa contrária em cada lado. Escreva a recomendação em duas páginas.
:::

::: solucao
**Uma resposta defensável: ficar com o barramento, esvaziá-lo e investir nos contratos da Fazenda.**

*Diagnóstico.* A conta honesta é $41 - 18 = 23$ ligações poupadas, e acabar com o ponto comum devolveria esse trabalho. Metade das paradas veio de configuração: um produto novo teria a mesma causa, com menos gente que o conhece. O maior risco silencioso está na Fazenda, com sete promessas que ninguém escreveu e a regra em três lugares.

*Plano.* Meses 1 a 3: fichas dos 7 serviços da Fazenda, com dona e desempate; mudança de configuração em duas etapas; limite de chamadas por canal. Meses 4 a 6: retirada das duas cópias da isenção, comparando respostas antes. Meses 7 a 9: ligação direta, com o mesmo contrato, para o canal com gente esperando. Governança no grupo de diretoras que já se reúne.

*Dinheiro.* A maior parte em tempo liberado das pessoas da Fazenda, porque foi isso que destravou o segundo caso de Delft. Uma parte para o ensaio de troca da máquina reserva.

*O que me faria mudar de ideia.* Se o fornecedor atual encerrar o suporte, a troca de produto volta, com o tamanho mínimo. Se mais da metade das mudanças continuar esperando a equipe do barramento depois do mês 6, a diretora tem razão, e o tráfego deve sair do meio, como na Estônia.

**Outra resposta defensável: tirar o tráfego do centro.** Cada secretaria opera um ponto de entrada padronizado, e o centro guarda cadastro e políticas. Precisa explicar quem opera os pontos nas secretarias pequenas e como caber em 300 mil.

**Critérios de correção (10 pontos).** Separa os três papéis e localiza o problema em um deles: 2. Usa os pares em uso, e não 72: 1. Distingue causa comum de falha de máquina: 1. Trata a regra em três lugares com um plano de retirada verificável: 2. Usa a pesquisa com os limites dela: 1. Diz o que recusa e por quê, com respeito às duas pessoas contrárias: 1. Escreve a condição de revisão com número e data: 1. Diz quem fica pior e o que fará a respeito: 1. Zera o último ponto quem propõe cortar o balcão para reduzir chamadas.
:::

## Um projeto de pesquisa pequeno e viável
**Pergunta.** Regras de negócio duplicadas no meio de uma integração geram respostas divergentes, e por quanto tempo?

**Método.** Em uma organização com barramento, liste as transformações configuradas nele. Duas pessoas classificam cada uma, em separado, como envelope ou carta, com as definições desta aula, e se mede a concordância. Para cada "carta", procure a mesma regra no sistema da dona e compare as datas de alteração nos dois lugares, no histórico de versões.

**Dado.** Configuração e histórico de mudanças, sem dado pessoal. Uma amostra de 40 transformações é viável para uma dissertação.

**Medida principal.** O atraso, em dias, entre a mudança na dona e a mudança na cópia. A mediana e os casos em que a cópia nunca mudou.

**Ameaças.** Só aparecem as regras que alguém registrou. O histórico pode mostrar a data da publicação, e não a da vigência da lei. Uma organização só não representa as outras. E quem abre a configuração para uma pesquisadora já tem, provavelmente, a casa mais arrumada.

# lembrar
## O que SOA ensinou, com o grau de certeza de cada lição
| Lição | De onde vem a confiança |
|---|---|
| Fronteira de dono pesa mais que fronteira de máquina | Definição do padrão, e casos na Alemanha, Holanda, Estônia e Brasil |
| Função que depende do conhecimento da ponta não fica correta no meio | Argumento de projeto, com demonstração para o caso da cópia |
| Cuidar do inventário e das versões anda junto com reúso | Um levantamento com 81 empresas; associação, e não causa |
| Comitê novo somado aos velhos anda junto com menos reúso | O mesmo levantamento; contestado por dois estudos de caso |
| SOA reduz custo | O apoio mais fraco dos seis benefícios medidos |
| O contrato dura mais que a tecnologia que o transporta | Um caso longo, contado por gente da casa |

## Microsserviços: o que mudou de lugar e o que continua igual
A pergunta da entrevista merece uma resposta mais fina do que "é SOA com outro nome". Tomas Cerny, Michael Donahoo e Michal Trnka compararam os dois estilos e concluíram que microsserviços não resolvem todas as falhas de SOA e trazem desafios próprios [@cerny2018].

Pelos três papéis da aula, dá para dizer com precisão. O **transporte** perdeu as decisões, e essa foi a mudança mais clara. O **serviço** encolheu e ganhou entrega independente. A **governança** saiu do comitê e foi parar em ferramentas, padrões de plataforma e acordos entre equipes. Ela mudou de endereço, e continua sendo trabalho.

O que não mudou é o acoplamento pela promessa. O artigo de Espinha, Zaidman e Gross sobre prazos, visto em "Veja acontecer", tem um título que resume a questão: frouxamente acopladas e, mesmo assim, fortemente amarradas. Quem consome fica obrigado a acompanhar o provedor na evolução dele [@espinha2015]. Trocar o formato da mensagem não desfaz esse nó. O contrato e o aviso com prazo, sim.

## O que ainda está em aberto
**Quanto do fracasso foi do estilo e quanto foi da compra?** As histórias de fracasso vêm de consultorias, de entrevistas e de levantamentos pagos, com poucos dados abertos. Para investigar: projetos públicos com contrato e aditivos publicados, comparando o gasto em infraestrutura e em contratos de serviço no primeiro ano. Ameaça: o projeto que fracassa publica menos.

**A governança em ferramentas reproduz o efeito do comitê?** O sinal de −0,38 veio de grupos de pessoas. Uma verificação automática que bloqueia mudanças também é um corpo decisório, sem reunião. Não encontramos, nesta busca, um estudo que repita a medida alemã com regras automatizadas. As regras testáveis são o assunto de [aula:fitness].

**Como medir reúso sem se enganar?** Contar serviços no catálogo superestima. Contar chamadas favorece o serviço tagarela. No caso brasileiro, as três contagens deram 86, 47 e 25, e três cadastros respondiam por 85% das integrações. Uma medida melhor pergunta quantos consumidores de donos **diferentes** deixaram de construir a mesma coisa, e isso exige saber o que não foi construído.

## O que mudaria a conclusão desta aula
Um estudo que acompanhasse as mesmas organizações por anos, antes e depois, valeria mais do que tudo que foi citado aqui sobre benefícios. Se ele mostrasse que regras no meio não divergem quando a mudança é automatizada de ponta a ponta, com $d$ perto de zero, a proibição viraria questão de preferência. Até lá, ela tem uma demonstração a favor e nenhuma medida contra que conheçamos.

## Leve com você
Diante de qualquer peça no meio do caminho, três perguntas: **ela leva ou decide? Quem é a dona da promessa? Quem desempata quando discordamos?** Se alguma ficar sem o nome de uma pessoa, você achou o próximo trabalho.
