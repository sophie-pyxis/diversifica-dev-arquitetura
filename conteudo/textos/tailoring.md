# ideia
## Cinco verbos diferentes se escondem na palavra adaptar
Quando Tainá diz "vamos adaptar o TOGAF", cada pessoa da sala ouve um verbo. Bento ouve cortar. Rui ouve perder o catálogo. Celina ouve deixar de cumprir. Separar os verbos evita metade da briga.

| Verbo | O que se faz | Pergunta que ele exige |
|---|---|---|
| **Escopar** | Dizer que uma parte não se aplica a este caso | Por que o caso está fora? |
| **Reduzir** | Manter a parte com menos detalhe ou menos frequência | Que decisão ainda funciona com menos? |
| **Trocar** | Cumprir a mesma função por outro meio | O substituto protege igual? |
| **Acrescentar** | Pôr algo que o padrão não tem | Que risco local ninguém previu? |
| **Conceder** | Dispensar uma exigência que se aplica | Quem tem autoridade para isso? |

A tabela é da aula. O último verbo é o que mais se disfarça de primeiro. "Não se aplica a nós" encerra a conversa; "aplica-se, e pedimos dispensa" abre uma. A agência espacial dos Estados Unidos separa os dois em norma: exigência irrelevante é classificada como não aplicável, e exigência que se aplica só cai com pedido de alívio aprovado [@nasa2024, p. 50].

::: definicao Adaptação, nesta aula
Uma escolha escrita sobre cada parte de um método: usar, reduzir, trocar, dispensar ou acrescentar, com o motivo, quem autorizou e o sinal que faria rever. O que foi deixado de lado **sem** escolha não é adaptação. É esquecimento, mesmo quando o resultado é igual.
:::

## O próprio padrão pede adaptação e é econômico ao dizer como
A página pública da décima edição apresenta o padrão como conceitos universais, orientação de boas práticas e ideias que estão surgindo, e diz que essa combinação serve para adaptá-lo à prática configurada de cada organização. O conteúdo fundamental traz o núcleo, e os guias da série aconselham sobre a configuração [@c220]. Lemos essa página, e não os capítulos, que pedem cadastro.

O que pesquisadores relataram sobre a versão 9 ajuda a preencher o quadro, com a ressalva de que a edição mudou. Sabine Buckl e colegas, da Universidade Técnica de Munique, registram que as fases são uma referência genérica, a ser adaptada a estilos de trabalho e a níveis da organização. E apontam que os mecanismos oferecidos para isso são limitados: o padrão diz que o modelo de conteúdo precisa ser ajustado às preocupações de quem usa e não detalha como [@buckl2011b, p. 2, 4 do PDF].

Aleksas Mamkaitis e Markus Helfert, de Dublin, escreveram em 2018 que o TOGAF prescreve a adaptação, e que faltavam exemplos reais e um processo claro para fazê-la. Eles mesmos construíram um, para um serviço de água simulado, conferido com quatro especialistas [@mamkaitis2018, p. 215-216]. É um exercício de laboratório, e o fato de precisar existir já diz algo.

Então "seguimos o TOGAF à risca" descreve uma situação curiosa. Quem não adapta deixou de seguir a instrução de adaptar.

## Três maneiras de chegar a um método menor
As equipes chegam ao seu método por três caminhos, e cada um erra de um jeito.

**Descer do conjunto completo.** Pegue tudo e corte. É o que Tainá fez na parede. O erro típico é cortar demais, porque quem corta não vê a função escondida de cada parte.

**Subir do vazio.** Comece sem nada e acrescente uma peça para cada problema sentido. O grupo de Munique organizou um catálogo com 120 padrões de gestão de arquitetura, cada um ligado a uma preocupação concreta, e propôs combiná-los com as fases do TOGAF [@buckl2011b, p. 2-4 do PDF]. O erro típico é deixar de fora o que ninguém sentiu ainda, como a prova que a auditoria pedirá daqui a um ano.

**Escolher um pacote pronto por porte.** Alguém já cortou, e você entra em uma faixa. A regulação bancária brasileira faz isso, e o caso aparece adiante. O erro típico é ter o porte de uma faixa e o risco de outra.

Quem desce precisa provar o corte. Quem sobe precisa provar o acréscimo. Mudar o lado que precisa se explicar muda o resultado, mesmo com as mesmas pessoas. Em dúvida, desça nos controles e suba nos documentos. A sugestão é da aula: um controle que falta machuca em silêncio, e um documento que falta costuma ser pedido em voz alta.

## A teoria rival: copie primeiro, entenda depois
Existe uma tradição que desconfia de tudo isso. Sidney Winter e Gabriel Szulanski estudaram empresas que crescem repetindo o mesmo modelo de loja. Para eles, repetir não é explorar uma fórmula trivial. Primeiro vem uma fase de descoberta, em que o modelo é criado e refinado. Só depois ele é congelado e repetido em larga escala [@winter2001].

O argumento contra adaptar cedo é sobre conhecimento. Quem recebe um método pronto não sabe quais partes causam o resultado. Se mudar três coisas ao mesmo tempo e der errado, não saberá qual foi. Copiar inteiro mantém um original para comparar.

O argumento tem uma premissa: o original funciona, em algum lugar, e isso foi visto. Uma lanchonete da rede dá lucro, e dá para visitá-la. Para o TOGAF completo, seguido passo a passo, não encontramos nesta busca uma organização assim documentada por pesquisa independente. Sem original que funcione, copiar à risca não preserva conhecimento. Preserva a forma. Para as partes do método que têm original comprovado na **sua** casa, como um registro de decisões que já responde perguntas, a regra de Winter e Szulanski vale: copie antes de melhorar.

## A lei de licitações já traz uma regra de adaptação pronta
O direito administrativo brasileiro resolveu um problema igual ao de Tainá. O estudo técnico preliminar, que abre uma contratação pública, tem treze elementos listados. Exigir todos em toda compra emperraria a compra de cadeiras. Liberar todos esvaziaria o estudo.

A solução cabe em um parágrafo da Lei nº 14.133. Cinco elementos são obrigatórios: a descrição da necessidade, a estimativa das quantidades, a estimativa do valor, a justificativa para dividir ou não a contratação e a conclusão sobre a adequação. Os outros oito podem faltar, desde que venham as devidas justificativas [@lei14133, art. 18, § 1º e § 2º].

Repare no desenho. Há um **núcleo** que ninguém corta. Há uma **periferia** que se corta com motivo. E o silêncio não é uma opção: ou o elemento está, ou a justificativa está. Compare com a planilha do corte cego da primeira passada, em que a evidência de controle saiu sem deixar rastro. A mesma estrutura serve para o método da sua equipe, e o registro preenchido, mais adiante, a usa.

## O que cabe às aulas vizinhas
Por que documentos sem uso sobrevivem, e como arquivá-los, está em [aula:antiea]. Como repetir e voltar nas fases está em [aula:iteracao]. Quem tem direito de decidir o quê, em [aula:cobit]. Graduar o rigor em uma casa muito pequena é o assunto de [aula:ajuste15], que tem irmãs em [aula:ajuste14], [aula:ajuste17] e [aula:ajuste18]. Escolher por pesos e testar se a escolha é firme está em [aula:matrizestilo]. E avaliar pessoas com perguntas iguais, sem adaptar a régua a cada uma, é [aula:rubrica]: lá, adaptar é o erro. Aqui ficam o critério de corte, o que a pesquisa mostra sobre quem adapta e o risco de tirar o controle errado.

# imagine
## O que as duas cozinhas ensinam e o que elas escondem
**Onde acerta.** O panelão e a panela são meios. Cozinhar o frango até o fim é a função. Quem adapta bem troca o meio e guarda a função, e o termômetro aparece nas duas cozinhas porque mede a função.

**Onde engana.** Na cozinha, todo mundo sabe qual passo protege. Em um método de arquitetura, isso quase nunca vem marcado. O registro de exceções parece burocracia até o dia em que alguém pergunta por que um sistema sem suporte está no ar.

**O que esconde.** Em casa, quem cozinha é quem come. Se o frango sair cru, a mesma pessoa paga. Na empresa, quem corta o passo raramente é quem adoece. A equipe de arquitetura ganha 30 horas, e a área de riscos responde à auditoria. Pergunte sempre se quem propõe o corte e quem sofre com ele são a mesma pessoa. Se não são, a outra precisa estar na sala.

## A ficha de temperatura também tinha uma segunda função
O refeitório anota a temperatura em uma ficha. Em casa, ninguém anota. Parece um corte sem perda, e para quatro pessoas é. Para cinquenta, a ficha faz outra coisa: quando alguém passa mal, ela mostra que o problema não foi o frango, ou foi. Muitas partes de um método têm duas funções, uma no dia comum e outra no dia ruim. Só a primeira aparece quando se pergunta "para que serve?".

# preveja
## A última conferência da fila sempre parece inútil
Imagine duas conferências em sequência. A primeira, sozinha, pega 90% dos erros. A segunda, sozinha, pegaria 80%. Entram 100 erros. Na hora de cortar, alguém olha o relatório: "a primeira achou 90, a segunda achou 8. Vamos tirar a segunda".

Agora inverta a ordem. A que pega 80% vem antes e acha 80. A que pega 90% vem depois e acha 18. O relatório acusaria a outra. Nada mudou na qualidade de nenhuma das duas. Mudou o lugar na fila.

```svg alt="Duas barras. Com A primeiro, A acha 90 e B acha 8. Com B primeiro, B acha 80 e A acha 18. Nas duas escapam 2" legenda="A mesma cor é a mesma conferência. Compare o tamanho do amarelo em cima e embaixo: só a posição mudou."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="36" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">A primeiro, B depois</text><rect x="20" y="48" width="315" height="36" rx="3" fill="#6aaeff"/><text x="177.5" y="72" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A acha 90</text><rect x="337" y="48" width="26" height="36" rx="3" fill="#facc15"/><text x="349.0" y="102" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">B: 8</text><rect x="365" y="48" width="7" height="36" rx="3" fill="#fb8b8b"/><text x="20" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">B primeiro, A depois</text><rect x="20" y="158" width="280" height="36" rx="3" fill="#facc15"/><text x="160.0" y="182" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B acha 80</text><rect x="302" y="158" width="61" height="36" rx="3" fill="#6aaeff"/><text x="331.5" y="212" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">A: 18</text><rect x="365" y="158" width="7" height="36" rx="3" fill="#fb8b8b"/><text x="200" y="248" font-size="15" text-anchor="middle" fill="#fb8b8b">Nas duas ordens, escapam 2 em 100.</text></svg>
```

::: teorema A contagem de achados desfavorece quem vem depois
Se duas conferências independentes pegam frações $a$ e $b$ dos erros, a que vem em segundo encontra apenas a fração $1-a$ do que encontraria sozinha. O total que escapa é $(1-a)(1-b)$, em qualquer ordem.
:::

::: demonstracao
De $N$ erros, a primeira pega $aN$ e deixa $(1-a)N$. A segunda pega $b(1-a)N$. Sozinha, pegaria $bN$. A razão é $1-a$. Escapam $(1-a)N - b(1-a)N = (1-a)(1-b)N$, expressão que não muda ao trocar $a$ por $b$.
:::

O que decide o corte não é quanto a segunda **acha**, e sim quanto passa a **escapar** sem ela. Com as duas, escapam 2 erros em 100. Sem a segunda, 10. O corte multiplica por cinco o que chega à pessoa atendida, e o relatório de achados tinha sugerido uma perda pequena.

A conta supõe independência. Se as duas conferências falham nos mesmos casos, a segunda vale menos do que parece. Vale testar: pegue os erros que escaparam da primeira e veja se a segunda os encontra.

## "Aqui a gente segue o padrão" costuma descrever a intenção
Faheem Hussain comparou cinco modelos de arquitetura corporativa e um de gestão de programas, em dissertação na Copenhagen Business School. Depois olhou uma agência pública dinamarquesa. Achou uma organização que tinha escolhido um modelo de referência, não seguia os passos como ele prescreve e pegava passos de outros modelos quando o escolhido não bastava [@hussain2010, p. 2]. A evidência vem de uma organização, com uma pessoa entrevistada e documentos internos. É pouco. O padrão, porém, reaparece em outros lugares.

No desenvolvimento de software, uma pesquisa internacional com 69 participantes perguntou como o método em uso tinha se formado. Quase 84% de quem respondeu a essa parte disse que evoluiu a partir de projetos passados. Só 20% disseram que nasceu de um programa planejado. E pouco mais de um terço, 36%, disse que a adaptação ao projeto segue regras definidas [@kuhrmann2017, tabelas 10 e 11]. A amostra se formou por convite aberto, então serve para mostrar que o fenômeno existe, e não para medir o tamanho dele.

Mohammad Kazem Haki, Christine Legner e Frederik Ahlemann estudaram casos de empresas europeias e encontraram quatro tipos bem diferentes de gestão de arquitetura, conforme a situação. O resumo conclui relativizando a importância dos arcabouços e da modelagem [@haki2012].

Se a adaptação acontece em quase toda parte, a previsão útil muda. Não é "vamos adaptar ou não?". É "a nossa adaptação está escrita ou só aconteceu?".

## Há obrigação que não existe, e há obrigação que ninguém escreveu
Celina segurou a caneta de Bento porque sabia da política. A previsão comum é que toda obrigação apareça assim, com alguém para lembrar. Na prática, a palavra "obrigatório" cobre quatro coisas de peso muito diferente. A escala é da aula.

| O que a pessoa diz | O que costuma ser | Como conferir |
|---|---|---|
| "A lei exige" | Lei ou norma, com artigo | Ler o artigo, com quem é habilitado a interpretá-lo |
| "O contrato pede" | Cláusula com um cliente ou fornecedor | Achar a cláusula e a data de fim |
| "É política da casa" | Documento interno, que alguém pode mudar | Achar a dona e a última revisão |
| "Sempre foi assim" | Hábito, ou um susto antigo | Perguntar o que aconteceu da primeira vez |

Os dois erros são possíveis. Um hábito vestido de lei sobrevive anos, porque ninguém quer ser quem perguntou. E uma obrigação de verdade fica invisível, porque quem a cumpre acha que todo mundo sabe. A folha de Tainá trata os dois com o mesmo gesto: a origem vai escrita ao lado. Se em duas semanas ninguém achar a origem, a linha não sai. Ela muda de coluna, para "obrigação não confirmada", com uma pessoa e uma data.

## Prever o corte pelo tamanho do documento
O palpite comum é cortar o maior. No Alameda, o maior era mesmo o que saía. É coincidência. O mapa tem 6 horas e fica; a ata tem 10 e sai; a evidência tem 5, ninguém decide com ela, e fica. O tamanho diz quanto se ganha com o corte. Não diz nada sobre o que se perde.

# rodar
## O preço de faltar entra na conta junto com o preço de manter
A folha da parede tinha uma coluna de horas. Tainá acrescenta duas: com que frequência alguém pede aquilo, e quantas horas se perdem quando o pedido chega e o artefato não existe. Os números são inventados.

| Artefato | Horas por mês | Pedidos por mês | Horas perdidas por pedido se faltar | Perda esperada por mês |
|---|---|---|---|---|
| Mapa de capacidades | 6 | 1 | 15 | 15 |
| Matriz de sistema e dado | 8 | 0,25 | 60 | 15 |
| Registro de decisões | 4 | 8 | 2 | 16 |
| Evidência de controle | 5 | 1/12 | 240 | 20 |
| Catálogo de servidores | 20 | 1/12 | 24 | 2 |
| Ata completa | 10 | 1/6 | 6 | 1 |

A regra é comparar a segunda coluna com a última. Fica o que custa menos do que a falta dele. O resultado é o mesmo da primeira passada, por outro caminho, e com um ganho: a evidência passa **mesmo sem** o argumento da obrigação. Ela é pedida uma vez por ano, e refazer de memória doze meses de provas custaria 240 horas.

A conta também diz o que mudaria a decisão. Para o catálogo se pagar, cada pedido teria de custar 240 horas em vez de 24, ou haver dez pedidos por ano em vez de um. Quem defende o catálogo sabe agora o que precisa mostrar.

::: limite Duas linhas que essa conta não alcança
**Obrigação.** O que a lei ou a política exige fica, ainda que a coluna mande sair. Quem quiser tirar pede dispensa a quem criou a exigência.

**Perda sem preço.** Há faltas que não se medem em horas de equipe: um dado exposto, uma pessoa recusada por engano. Não ponha um número inventado para caber na coluna. Escreva o dano em palavras e decida fora da tabela.
:::

## Dois cortes seguros podem ser perigosos juntos
Bento gosta da tabela e propõe acelerar: "testamos cada um separado; se nenhum fizer falta, cortamos todos". Parece prudente. Veja o caso da ata e do registro de decisões, que respondem à mesma pergunta, "isso ainda vale?".

| O que existe | Perguntas respondidas, de 5 | Tempo por resposta |
|---|---|---|
| Os dois | 5 | 5 minutos |
| Só o registro | 5 | 5 minutos |
| Só a ata | 4 | 40 minutos |
| Nenhum | 0 | sem resposta |

Tirar a ata não faz falta. Tirar o registro atrapalha, e a ata segura quase tudo. Tirar os dois acaba com a memória. Quem testa um corte de cada vez, sempre com o resto no lugar, nunca vê a última linha.

::: teorema Testes individuais não garantem o conjunto
Existe método em que cada parte, retirada sozinha, não causa perda, e a retirada de duas causa perda total.
:::

::: demonstracao
Tome duas partes que cumprem a mesma função, cada uma suficiente. Sem a primeira, a segunda cumpre a função, e a perda é zero. Sem a segunda, vale o mesmo. Sem as duas, ninguém cumpre a função, e a perda é total.
:::

Com seis artefatos há 64 combinações do que manter, e ninguém vai testar todas. Mas são 15 pares, e quinze perguntas cabem em meia hora: "se este sair, é aquele que segura?". Quando a resposta for sim, escreva a dependência ao lado dos dois. O corte do segundo passa a exigir uma conversa nova.

A regra prática que sai daí é de ritmo. Corte em rodadas, e refaça a pergunta depois de cada uma, porque o método que sobrou é outro.

## Quanto custa cada equipe ter o seu próprio método
Se adaptar é bom, por que não deixar cada equipe adaptar? Porque quem trabalha junto precisa traduzir. Um modelo pequeno mostra onde fica o limite.

São $n$ equipes. Cada uma que usa um método próprio economiza $s$ horas por mês, porque ele serve melhor. Cada par de equipes que depende uma da outra e usa métodos diferentes gasta $t$ horas traduzindo. Se há $m$ desses pares, liberar todas as equipes compensa quando

$$ n\,s > m\,t $$

O número de pares decide. No Alameda, são 8 equipes, e cada uma economizaria 6 horas: 48 no total. Traduzir custa 4 horas por par. Se só 5 pares dependem um do outro, o gasto é de 20, e a liberdade compensa. Se todos dependem de todos, são 28 pares e 112 horas, e ela não compensa.

::: teorema A liberdade local tem um tamanho máximo quando todos dependem de todos
Se cada equipe depende de todas as outras, liberar compensa somente quando $n < 1 + 2s/t$.
:::

::: demonstracao
Com dependência total, $m = n(n-1)/2$. A condição $n\,s > \frac{n(n-1)}{2}\,t$, dividida por $n$, fica $s > \frac{(n-1)}{2}\,t$. Isolando, $n < 1 + 2s/t$.
:::

Com 6 e 4 horas, o limite é 4: até três equipes totalmente dependentes podem ter métodos próprios. O modelo é grosseiro, porque trata todo par como igual. Mas dá a pergunta certa. Não é "quantas equipes temos?". É "quais pares precisam ler o papel um do outro?". Padronize **a fronteira** entre esses pares, como o registro de decisões que cruza equipes, e deixe o interior livre.

## Encolher devagar, crescer depressa
O desafio da primeira passada usa sinais para fazer o método crescer. Falta combinar **por quanto tempo** o sinal precisa durar. A regulação bancária brasileira tem uma resposta elegante, em outro assunto.

O Conselho Monetário Nacional divide as instituições em cinco segmentos, e o tamanho em relação ao PIB é o critério principal. A linha entre o quarto e o terceiro é de 0,1% do PIB; entre o terceiro e o segundo, de 1%. Uma instituição que cresce só muda para o segmento mais exigente depois de três semestres seguidos acima da linha. Uma que encolhe espera cinco semestres para descer, do segundo para o terceiro [@cmn4553, art. 2º e 6º].

Veja o efeito em uma instituição inventada, do terceiro segmento, que oscila em torno de 1%.

| Semestre | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Tamanho, % do PIB | 1,05 | 0,97 | 1,02 | 0,98 | 1,04 | 0,99 | 1,03 | 1,06 | 1,08 |
| Regra sem espera | S2 | S3 | S2 | S3 | S2 | S3 | S2 | S2 | S2 |
| Regra com espera | S3 | S3 | S3 | S3 | S3 | S3 | S3 | S3 | S2 |

Sem a espera, sete mudanças de regra em nove semestres. Com ela, uma, no momento em que o crescimento se firma. E a assimetria protege: é mais rápido ganhar exigência do que perdê-la.

Traduza para a equipe. Um artefato **volta** depois de um sinal claro, no mesmo mês. Um artefato **sai** depois de vários meses sem uso, contando o fim do ano. Sem isso, a equipe passa o tempo mudando de método, e a mudança custa mais que o método.

# linhas
## Seis perguntas antes de tirar uma linha
A folha da primeira passada usa duas perguntas, decisão e obrigação. Elas resolvem a maior parte dos casos. As outras quatro existem para os casos que as duas deixam passar.

1. **Que decisão isto apoia?** Peça a última vez, com data. "Apoia a estratégia" não é uma data.
2. **Alguém nos obriga?** Lei, contrato, política, auditoria. Com o nome do documento e o artigo.
3. **Quem se coordena por aqui?** Duas equipes podem usar o mesmo desenho para não se atropelar, sem nunca "decidir" com ele.
4. **O que isto lembra?** Há artefatos que só servem a quem chegar depois.
5. **O que isto impede?** Uma conferência sem achados pode estar funcionando. As pessoas capricham porque sabem que ela existe.
6. **Se este sair, qual outro segura?** É a pergunta dos pares.

A quinta é a mais difícil, porque pede evidência de algo que não aconteceu. Dois caminhos ajudam: olhar o que havia antes de a conferência existir, ou comparar com uma equipe parecida que não a tem. Se nenhum for possível, trate como controle e não como documento.

## Um vocabulário emprestado da segurança
Ninguém pensou mais sobre tirar controles do que quem cuida deles. O NIST publica conjuntos iniciais de controles de segurança e privacidade e, junto, as instruções para adaptá-los. São seis movimentos [@nist80053b, p. 9-13]. A tradução para o método de arquitetura é da aula.

| Movimento no NIST | O que é | Em um método de arquitetura |
|---|---|---|
| Designar controles comuns | Uma área cumpre, e as outras herdam | Os princípios são da organização; o projeto não escreve os seus |
| Aplicar considerações de escopo | Mostrar que não se aplica aqui | Sem troca de infraestrutura, a análise de tecnologia vira uma linha |
| Escolher controles compensatórios | Outro meio, proteção comparável | Sem fórum, duas pessoas de equipes diferentes assinam a decisão |
| Atribuir valores aos parâmetros | O texto deixa um espaço, e você preenche | "Revisar a cada seis meses", e não "periodicamente" |
| Suplementar | Acrescentar o que o conjunto não previa | Um anexo sobre a norma brasileira que o padrão não conhece |
| Especificar a implementação | Dizer como se faz na casa | Onde fica o registro, e quem escreve nele |

O texto traz três frases que toda equipe deveria ter na parede. Controles não são retirados de modo arbitrário. Cada controle do conjunto inicial é **contabilizado**, inclusive o que saiu, com a razão registrada. E não cabe retirar por adaptação o que atende a uma exigência legal ou regulatória aplicável [@nist80053b, p. 9-11].

A palavra contabilizado é a diferença entre adaptar e abandonar. A lista do que saiu tem o mesmo tamanho da lista do que existia. O controle compensatório tem regras próprias, e [aula:ajuste15] as explica com o caso de cinco pessoas.

## Quem pode dispensar é quem criou a exigência
Bento coordena a equipe. Ele pode cortar a evidência de controle? Não, e a razão não é hierarquia. A exigência veio da política de risco. Quem conhece o motivo dela é a área de riscos.

A norma de projetos espaciais citada antes trata disso com três passos. O pedido traz a razão e a avaliação do risco. O nível acima de quem pede é avisado a tempo. E quem decide é a organização que **estabeleceu** a exigência, a menos que tenha delegado, depois de ouvir as outras que participaram dela [@nasa2024, p. 50].

```svg alt="Quem pede escreve motivo e risco; a dona da exigência decide; o registro fica guardado; o nível acima é avisado" legenda="Siga as setas para baixo. A seta tracejada é aviso, e não aprovação: o nível acima sabe do pedido a tempo de reagir."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="20" y="20" width="230" height="60" rx="3" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="135" y="46" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Quem pede</text><text x="135" y="67" font-size="15" text-anchor="middle" fill="#b9c5d2">motivo e risco escritos</text><rect x="20" y="112" width="230" height="60" rx="3" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="135" y="138" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Dona da exigência</text><text x="135" y="159" font-size="15" text-anchor="middle" fill="#b9c5d2">decide e ouve as outras</text><rect x="20" y="204" width="230" height="60" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="135" y="230" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Registro</text><text x="135" y="251" font-size="15" text-anchor="middle" fill="#b9c5d2">fica onde se acha</text><path d="M135 80V104" stroke="#a9bdd3" stroke-width="2.5"/><path d="M135 112l-6-11h12z" fill="#a9bdd3"/><path d="M135 172V196" stroke="#a9bdd3" stroke-width="2.5"/><path d="M135 204l-6-11h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M135 80V108"/></circle><rect x="290" y="20" width="96" height="60" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="338" y="46" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Acima</text><text x="338" y="67" font-size="15" text-anchor="middle" fill="#b9c5d2">é avisado</text><path d="M250 50H278" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M288 50l-11-6v12z" fill="#c084fc"/></svg>
```

O desenho tem uma consequência incômoda: exigência sem dono não pode ser dispensada, nem cumprida com sentido. Se ninguém sabe quem criou, o caminho não é cortar. É procurar o dono, com prazo, e levar o caso a quem decide sobre a área. [aula:antiea] cuida da regra órfã.

Fica uma pergunta: e se a dona da exigência sempre disser não? Pergunte o que ela aceitaria no lugar. "Podemos parar?" costuma receber não. "O que você precisa conseguir provar em março?" costuma receber uma lista mais curta do que a que se faz hoje.

## O registro de adaptação do Alameda, preenchido
O modelo abaixo cobre as partes do método, e não os artefatos. Usa a ideia da lei: núcleo sem corte, periferia com justificativa. Os nomes das fases são os do TOGAF; o conteúdo é do caso fictício.

| Parte do método | Escolha | Motivo | Quem autorizou | Volta a crescer quando |
|---|---|---|---|---|
| Fundação: quem decide | **Núcleo** | Sem isto, nenhuma dispensa tem dono | Diretoria | Não se aplica |
| Visão e escopo | **Núcleo**, uma página | É onde a promessa fica escrita | Diretoria | A promessa mudar |
| Negócio, dados, aplicações | Reduzir | Só o trecho da jornada em mudança | Tainá | Duas equipes mexerem no mesmo dado |
| Tecnologia | Escopar | Nenhuma troca de plataforma neste ano | Tainá e Rui | Houver compra de plataforma |
| Oportunidades e migração | Juntar em uma reunião | Três iniciativas cabem em uma folha | Bento | Passar de seis iniciativas |
| Conferência na implantação | **Núcleo** | A política de risco pede evidência | Celina | Não se aplica |
| Gestão da mudança | Trocar por sinais | A equipe olha três sinais por mês | Bento | Um sinal disparar duas vezes |
| Requisitos | **Núcleo**, no registro de decisões | Quem pergunta "isso ainda vale?" precisa de um lugar | Tainá | Passar de cem decisões vivas |
| Catálogo de servidores | Pausar 60 dias | Nenhuma decisão, nenhuma obrigação | Rui | Alguém pedir, com a decisão |
| Ata completa | Pausar 60 dias | O registro responde às perguntas recebidas | Bento | O registro falhar em responder |
| Anexo de norma brasileira | **Acrescentar** | O padrão é internacional e não traz a regra local | Celina | A norma mudar |

Três coisas a notar. As partes do núcleo também encolheram: a visão tem uma página. **Núcleo quer dizer que não some, e não que é grande.** Há uma linha de acréscimo, que falta em quase todo registro de adaptação. E a última coluna é escrita no dia do corte, quando ninguém ainda precisa ter razão.

## Prática da autora: usar, adaptar, simplificar
A autora do curso começa essa conversa com três gavetas, antes de qualquer tabela. É experiência profissional, e não resultado de pesquisa. Aplicada ao Alameda, ficaria assim.

| Gaveta | O que entra | O que muda na prática |
|---|---|---|
| **Usar** | Princípios e contexto, visão, capacidades, dados e aplicações, tecnologia | Pouco: menos páginas, a mesma pergunta |
| **Adaptar** | Oportunidades e plano; governança da implantação | Um roteiro com riscos no lugar do processo inteiro; registro de decisão e fórum no lugar do contrato formal |
| **Simplificar** | Gestão da mudança | Uma revisão do roteiro por trimestre, com os registros substituídos à vista |

As gavetas servem para a primeira reunião, quando ninguém quer discutir onze linhas. O registro serve para a segunda, quando alguém pergunta quem autorizou.

A escolha supõe uma organização pequena, com gente que se encontra. Onde a implantação é feita por fornecedor, ou a auditoria pede prova assinada, o contrato formal pode ter de ficar. No Alameda, Celina moveria a governança da implantação para o núcleo, e foi o que fez. A tabela de três gavetas começa a conversa. A dona da exigência a termina.

### O que entra no lugar do contrato, e onde fica guardado
Trocar o contrato formal por um registro só protege igual se o registro disser quem se comprometeu. No Alameda, a troca vale com duas linhas a mais: o nível da decisão e quem assina, como em [aula:adr]. A implantação que muda o trabalho de várias equipes é de nível 3, plataforma, e a arquitetura assina. A que muda uma unidade do negócio é de nível 4, estratégico, e a gerência assina junto. Sem essas linhas, o contrato saiu e nada entrou.

Um método menor também produz papel, e o papel precisa de lugar. A prática da autora usa quatro prateleiras:

| Prateleira | No Alameda | Quem cuida | Quando é revista |
|---|---|---|---|
| **Princípios** | Uma página, com o motivo e o que cada um encarece | Diretoria e Tainá | Uma vez por ano |
| **Decisões** | Os registros, com a evidência de controle ligada a eles | Quem propôs cada um | Nunca se apaga; marca-se a substituída |
| **Modelos e mapas** | Mapa de capacidades e trecho da jornada | Uma pessoa por desenho, com data | Seis meses sem revisão, e o desenho ganha o aviso "não confie" |
| **Padrões prontos** | O que uma equipe copia e usa | A equipe que o mantém | Um trimestre sem uso, e alguém pergunta por quê |

A terceira prateleira é a que mais engana. Quem não acha um desenho pergunta. Quem acha um desenho velho acredita nele. Rui, que atualizou um catálogo por três anos, propôs o teste: uma vez por mês, abrir um desenho ao acaso e procurar uma diferença com o que está no ar.

## Quando o padrão muda, a sua versão fica para trás
Quem adapta cria um ramo. O padrão segue o caminho dele, com edições e correções, e o ramo segue o seu. Depois de alguns anos, a equipe já não sabe se uma diferença é escolha dela ou mudança do original. É a mesma confusão entre retirada e omissão que [aula:lacuna] descreve.

Três hábitos mantêm a relação:

- **Anote a edição de origem.** "Adaptado da décima edição, com a correção técnica de maio de 2025" permite comparar depois. "Baseado no TOGAF" não permite.
- **Separe o que é seu.** Guarde as mudanças em uma folha, e não misturadas ao texto. Reescrever o padrão inteiro com as suas palavras parece mais cuidadoso e torna a comparação impossível.
- **Compare quando houver motivo.** Edição nova não obriga ninguém a mudar. Leia o que mudou e pergunte se alguma linha do seu registro perdeu a razão. Se nenhuma perdeu, anote "lido, sem efeito", com a data.

Há um limite de direitos também. O texto do padrão tem dono e termos de uso. Uma folha com as suas escolhas é sua. Uma cópia do documento com trechos riscados, circulando pela empresa, precisa ser conferida com quem cuida de licenças.

## O método reduzido em um dia de trabalho
Um registro de adaptação parece bom até chegar o primeiro pedido. Este chegou numa quinta-feira: a equipe de marketing quer trocar a empresa que envia mensagens de texto aos clientes.

**9h. Visão, uma página.** Tainá escreve com quem pediu: "reduzir de 4% para 1% as mensagens que não chegam, até junho". Escopo: só mensagens de aviso, e não as de senha.

**10h. Decisão, com quem decide.** A troca não cruza outras equipes. A carta de decisões diz que marketing decide. O fórum não é chamado.

**11h. O trecho da jornada.** Um desenho de cinco caixas mostra por onde passa o número de telefone. Ele aparece em um lugar que ninguém esperava: o relatório de cobrança.

**14h. Tecnologia, uma linha.** Nenhuma plataforma nova. Escopado.

**15h. A pergunta da obrigação.** A empresa nova guarda telefones fora do país. Tainá não decide isso. Chama Celina, que chama quem responde por proteção de dados. O pedido para aqui até a resposta.

**16h. Registro.** Meia página: a decisão em aberto, de quem depende e o que acontece se demorar.

A equipe usou cinco das onze linhas do registro. Nenhuma das que ficaram de fora fez falta. A que salvou o dia foi a do núcleo que parecia a mais burocrática. Se a troca tivesse seguido por um método que só pergunta "que decisão isto apoia?", os telefones teriam atravessado a fronteira na sexta-feira.

Use um dia assim como teste. Passe três pedidos antigos pelo método reduzido e veja se ele teria parado nos lugares em que deveria.

## Critérios: a pesquisa já fez a lista, e a lista não decide
Georg Kalus e Marco Kuhrmann revisaram a literatura sobre adaptar processos de software e reuniram 49 critérios, relacionados a 20 ações de adaptação. O resumo diz duas coisas. Os fatores que influenciam são bem compreendidos. As consequências deles continuam abstratas e precisam ser interpretadas projeto a projeto [@kalus2013].

Há quem tente fechar essa distância com método formal. Em dissertação na Universidade Federal de Santa Maria, Guilherme Pereira propôs guardar fragmentos de métodos em um repositório e priorizá-los por comparação entre pares, conforme o contexto e os riscos do projeto [@pereira2012]. A proposta torna a escolha explícita e repetível. Ela herda a pergunta que [aula:matrizestilo] faz a toda conta de pesos: a ordem muda se um peso mudar um pouco?

Para arquitetura, seis fatores cobrem a maior parte das conversas. A lista é da aula.

| Fator | Puxa para mais método | Puxa para menos |
|---|---|---|
| Custo de desfazer a decisão | Contrato de cinco anos | Uma tela |
| Equipes que dependem dela | Muitas, em prédios diferentes | Uma, na mesma sala |
| Obrigação externa | Regulada, auditada | Interna |
| Rotatividade | Quem decidiu vai sair | Equipe estável há anos |
| Novidade | Ninguém fez isso aqui | Terceira vez igual |
| Dano a quem está fora | Pessoas podem ser recusadas ou expostas | Incômodo interno |

Veja os fatores trabalhando em dois pedidos do mesmo banco, na mesma semana.

| Fator | Trocar o texto do aviso de atraso | Trocar o sistema que decide limite de crédito |
|---|---|---|
| Custo de desfazer | Minutos | Meses, com contrato |
| Equipes que dependem | Uma | Cinco |
| Obrigação externa | Linguagem de cobrança, a conferir | Risco, dados pessoais, auditoria |
| Rotatividade | Estável | Quem conhece o antigo sai em maio |
| Novidade | Já foi feito muitas vezes | Primeira vez |
| Dano a quem está fora | Pessoa confusa ou constrangida | Pessoa recusada por engano |
| **Método que sai daí** | Registro de três linhas e uma leitura por quem atende | Todas as partes do núcleo, mais a passagem de conhecimento e um teste em paralelo |

A organização é a mesma, e o método não. Uma adaptação feita uma vez só, para "o Alameda", erraria os dois: pesada para o texto, leve para o crédito. O registro de adaptação define o padrão da casa. Os fatores dizem quando um pedido merece mais que ele.

Tamanho da empresa não está na lista. Na pesquisa com 69 participantes, o uso de métodos combinados não dependia do porte [@kuhrmann2017, p. 1]. O porte importa porque anda junto com alguns desses fatores, e a pergunta fica melhor quando vai direto a eles.

# quebre
## Uma sonda perdida e a lista do que tinha sido afrouxado
Em setembro de 1999, a agência espacial dos Estados Unidos perdeu uma sonda ao entrar na órbita de Marte. A causa raiz foi um arquivo de um programa em terra que usava unidades inglesas onde o combinado eram métricas. [aula:ajuste15] conta como a agência buscava missões mais rápidas e baratas. Aqui interessa outra coisa: a comissão listou quais proteções estavam enfraquecidas, e dá para ler a lista como um registro de adaptação que ninguém escreveu [@nasa2000, p. 16-20 do PDF].

| Proteção | O que a comissão encontrou | O que ela teria apanhado |
|---|---|---|
| Conferência de ponta a ponta do programa em terra | Não parece ter sido feita | A unidade errada no arquivo |
| Controle formal das interfaces | Incompleto ou com pouco rigor | O desacordo com a especificação |
| Relato de anomalias | Não foi abraçado por toda a equipe | As discrepâncias que a navegação via |
| Divisões técnicas da casa | Deixadas de fora, para reduzir custo | Perguntas de quem já tinha errado antes |
| Passagem do desenvolvimento à operação | Sem cuidado no plano | A equipe de operação pouco familiarizada com a sonda |

Só uma linha dessas aparece como corte decidido: não envolver plenamente as divisões técnicas, em um esforço para reduzir custos [@nasa2000, p. 19 do PDF]. As outras afrouxaram. É a diferença entre adaptar e esquecer, com um preço alto.

Repare também na camada. O erro de unidade era pequeno. Cinco proteções poderiam tê-lo apanhado, e cada uma, sozinha, parecia dispensável porque havia as outras. É o teorema dos pares da seção anterior, agora com cinco. A comissão diz algo parecido: erros acontecem em todo projeto, e os processos existem para apanhá-los antes que façam mal [@nasa2000, p. 6 do PDF].

A mesma comissão recusou a conclusão fácil. Disse que voltar aos projetos longos e caros não se justificava [@nasa2000, p. 24 do PDF]. O remédio era saber o que não pode ser cortado.

::: limite O que uma investigação de acidente permite concluir
A comissão trabalhou depois da perda e procurou falhas. Projetos que afrouxaram as mesmas proteções e deram certo não foram investigados. O caso mostra **como** um corte sem registro machuca. Não mostra com que frequência.
:::

## Quem adapta se sai melhor? Depende do que se copia
Existe pesquisa sobre a pergunta, e ela vem de fora da arquitetura. As respostas parecem se contradizer até que se olhe o que estava sendo adaptado.

| Campo | Estudo | Achado |
|---|---|---|
| Franquias | Uma rede americana, todas as unidades, 1991 a 2001 | Unidades que se afastavam do conjunto de produtos recomendado iam pior; a hipótese de que copiar com exatidão favorece a sobrevivência foi apoiada [@winter2007] |
| Programas sociais e preventivos | 158 avaliações alemãs e 139 suecas | Programas importados sem adaptação tiveram o menor efeito, embora maior que zero [@hasson2014] |
| O mesmo, repetido com 523 estudos suecos | Metanálise de toda a produção do país | Os adaptados tiveram o maior efeito médio, depois os novos, depois os importados sem mudança [@olsson2023] |
| Psicoterapias com evidência | Revisão de estudos que modificaram protocolos | Pouco sinal de que adaptar faça mal, e pouco de que supere o original, exceto ao acrescentar partes [@stirman2017] |
| Programas de prevenção | Mais de 500 estudos quantitativos | O nível de implantação afeta o resultado [@durlak2008] |
| Software, uma empresa | Três anos em uma equipe da Intel | Seis das doze práticas de um método, escolhidas com cuidado, funcionaram bem [@fitzgerald2006] |

**Como ler.** Na franquia, o modelo já tinha sido testado em centenas de lojas parecidas, e a unidade que mudava o cardápio desfazia algo que funcionava. Nos programas sociais, o original vinha de outro país, outra língua e outro serviço público. O que separa os dois casos é a **distância entre onde o método foi provado e onde será usado**, e se ele foi provado.

O TOGAF está mais perto do segundo caso. É geral por construção, e chega a uma organização que ninguém do outro lado conhece. Isso favorece adaptar. A mesma tabela avisa que adaptar não é diluir: o nível de implantação importa. Escolher seis práticas e fazê-las bem é diferente de declarar doze e fazer pela metade.

Dois cuidados. Os estudos de franquia e de programas sociais comparam quem escolheu adaptar com quem não escolheu, e os dois grupos podem diferir em muito mais que isso. E nenhum deles é sobre arquitetura corporativa: a ponte é desta aula. Sobre TOGAF, o estudo mais fundo que conhecemos é de **uma** universidade australiana, em que quase nada do método era usado; [aula:togaf] o discute com vagar.

Shannon Wiltsey Stirman e colegas propõem uma distinção que vale importar. **Modificação** é qualquer mudança, planejada ou não. **Adaptação** é a mudança planejada, feita de propósito para melhorar o encaixe e, em geral, com a intenção de preservar os elementos centrais. Mudanças planejadas e não planejadas podem ter efeitos bem diferentes, e muitos estudos não as separam [@stirman2017]. A maior parte do que se chama de adaptação em escritório é modificação: ninguém decidiu, e a parte foi sumindo.

Tirar partes merece uma nota própria. Na revisão das psicoterapias, 39 estudos examinaram a retirada de elementos, e a metanálise que reunia a maioria deles não achou efeito médio, bom ou ruim [@stirman2017]. Parece licença para cortar. Os autores não leem assim. Muitos desses estudos retiravam, de propósito e com medida, uma parte por vez. O corte de escritório raramente é assim.

## Explicar o desvio não garante que haja explicação
O registro de adaptação aposta em uma ideia: quem se desvia escreve o motivo. Ela já foi testada em grande escala, com o nome de **pratique ou explique**, nos códigos de governança de empresas com ações em bolsa. A empresa segue a recomendação ou conta por que não.

David Seidl, Paul Sanderson e John Roberts leram as declarações de 257 empresas, metade do Reino Unido e metade da Alemanha, e classificaram 708 registros de desvio [@seidl2009, p. 2 do PDF].

| O que a empresa escreveu | Reino Unido | Alemanha |
|---|---|---|
| Só informou que não segue | 14,7% | 38,5% |
| Deu uma justificativa vazia | 9,4% | 8,8% |
| Deu alguma razão ou descreveu a prática alternativa | 75,9% | 52,7% |

```svg alt="Barras em porcentagem. Reino Unido: 15 só informou, 9 vazia, 76 deu razão. Alemanha: 38,5 só informou, 9 vazia, 53 deu razão" legenda="Vermelho e amarelo juntos são desvios sem conteúdo: cerca de um quarto de um lado e quase metade do outro."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Reino Unido, em %</text><rect x="20" y="46" width="51" height="36" rx="3" fill="#fb8b8b"/><text x="46.46" y="70" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">14,7</text><rect x="73" y="46" width="32" height="36" rx="3" fill="#facc15"/><text x="89.84" y="70" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">9,4</text><rect x="107" y="46" width="271" height="36" rx="3" fill="#34d399"/><text x="243.38" y="70" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">75,9</text><text x="20" y="124" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Alemanha, em %</text><rect x="20" y="136" width="137" height="36" rx="3" fill="#fb8b8b"/><text x="89.3" y="160" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">38,5</text><rect x="159" y="136" width="30" height="36" rx="3" fill="#facc15"/><text x="174.44" y="160" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">8,8</text><rect x="190" y="136" width="188" height="36" rx="3" fill="#34d399"/><text x="285.14" y="160" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">52,7</text><rect x="20" y="192" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="42" y="205" font-size="15" text-anchor="start" fill="#a9b7c6">só informou que não segue</text><rect x="20" y="216" width="14" height="14" rx="3" fill="#facc15"/><text x="42" y="229" font-size="15" text-anchor="start" fill="#a9b7c6">justificativa vazia</text><rect x="20" y="240" width="14" height="14" rx="3" fill="#34d399"/><text x="42" y="253" font-size="15" text-anchor="start" fill="#a9b7c6">deu razão ou descreveu a alternativa</text></svg>
```

As somas são da aula, a partir das tabelas do estudo [@seidl2009, p. 16 e 21 do PDF]. Uma justificativa vazia é a que diz, por exemplo, que a prática atual será mantida porque é a prática atual. Na Alemanha, quase metade dos desvios vinha sem conteúdo. Há uma atenuante: lá, a exigência de explicar era mais fraca e o código, mais novo.

O Brasil adotou a mesma ideia para companhias abertas. Em dissertação na Universidade Federal do Ceará, Silio Paula examinou os informes de 2018 a 2022 e encontrou adesão menor onde a propriedade é mais concentrada [@paula2024]. Uma leitura possível, desta aula: quem não precisa convencer ninguém explica menos.

Três consequências para o seu registro. Recuse justificativas que repetem a escolha, como "não usamos porque não é usado aqui". Dê a leitura a alguém que possa devolver. E guarde o que a pesquisa também mostra: desvio explicado não é falha do sistema. Um código seguido por todos em tudo provavelmente não está pedindo nada difícil.

## As fichas de sexta-feira
Uma fabricante fictícia de elevadores tem três escritórios regionais de engenharia. O método pede uma ficha antes de cada mudança de projeto: que outra parte ela afeta, e quem dessa parte foi ouvido. A regional Sul entregou 48 fichas em 48 mudanças. A matriz projetou o número em um telão e decidiu levar a ficha, sem cortes, às outras duas.

Teodora, a arquiteta principal, abre os arquivos para preparar a expansão. Das 48, **41 foram preenchidas em uma sexta-feira, entre as quatro e as cinco da tarde**. São 85%. As mudanças aconteceram em todos os dias da semana.

Ela telefona a Norberto, que chefia a regional. Ele não tenta negar. "A conversa existe. É na terça, por telefone, com a oficina. A ficha a gente preenche depois, porque vocês contam ficha."

Repare no que ele fez. **Adaptou o método, e muito bem**: trocou um papel por uma conversa que funciona. E escondeu a adaptação atrás do papel. Por fora, a regional Sul é a prova de que o método não precisa de cortes.

### Primeiro, separar o que não espera
Antes de pensar em Norberto, Teodora separa as fichas por assunto. Seis das 48 tratam da ligação com o comando do freio. Ali a ficha é evidência de segurança, com data, e uma data errada pode importar a quem anda de elevador. Essas seis vão no mesmo dia à responsável técnica, que decide o que refazer. **Isso não depende de simpatia, de acordo nem de anistia.** Se a sua empresa tem uma obrigação dessas, o caminho é a área que responde por ela.

As outras 42 são documento de coordenação. É sobre elas que existe escolha.

### Por que gente cuidadosa fura a regra
Elizabeth Morrison entrevistou pessoas sobre regras que tinham quebrado para ajudar. Achou três motivos: trabalhar com mais eficiência, socorrer um colega e atender bem um cliente. Em um experimento com cenários, isso foi mais provável com autonomia e quando os colegas faziam o mesmo [@morrison2006]. Lemos o resumo. A regional Sul tem os dois.

Andrew Hale, David Borys e Mark Adams, que estudam regras de segurança, põem no começo da gestão de regras uma tarefa que quase ninguém faz: observar como elas são usadas, e avaliar, redesenhar ou jogar fora as ruins. Lembram que pouquíssimas regras não têm exceção, e que lidar com as exceções é parte do trabalho [@hale2015, p. 4, 7 da versão aberta]. O texto foi encomendado por um centro de pesquisa favorável a reduzir regulação, e convém ler com isso em mente. A ideia de olhar o uso antes de cobrar o uso sobrevive à ressalva.

### Contar, calar ou abrir a porta
Se Teodora contar à matriz o que viu, sem mais nada, Norberto vira o homem que falsificou fichas, e as outras duas regionais aprendem a espalhar os horários. Se calar, as duas recebem uma obrigação que nem a regional modelo cumpre.

Ela vai a Hermínia, a diretora de engenharia, e propõe uma terceira coisa, com Norberto avisado antes: durante 30 dias, cada regional diz como coordena de verdade. O que for contado nesse prazo não gera punição, exceto o que tocar segurança. Depois, a ficha muda. A proposta de Norberto entra no registro de adaptação com o verbo certo, **trocar**: conversa às terças, com uma linha escrita na hora, por quem ouviu, e não por quem mudou.

Hermínia pergunta: "e se eu prometer isso e aparecer algo que eu não consiga perdoar?". É uma boa pergunta. A resposta foi escrever antes o que ficava de fora do perdão, em três linhas, e entregar às regionais junto com o convite.

**O preço.** A diretora perdeu a vitrine e teve de explicar à presidência que os 100% não eram o que pareciam. Norberto recebeu uma advertência por escrito pelas seis fichas do freio, e achou injusto. A regional Norte contou três atalhos. A do Centro disse que estava tudo em ordem, e Teodora não sabe se acredita.

::: exercicio O convite de trinta dias
Você descobriu que metade das atas de um fórum é copiada da anterior. Escreva o convite às equipes, em até seis linhas, com o que está coberto, o que não está e o que acontece no fim do prazo.
:::
::: solucao
Uma versão: "Até 30 de abril, contem como vocês decidem de verdade, com ata ou sem ela. O que disserem não será usado contra ninguém. Ficam de fora decisões que envolvam dado de cliente ou contrato: se houver alguma, falem comigo hoje, e a área responsável cuida. Em maio, a ata muda para o que vocês mostrarem que funciona, ou acaba. A primeira a contar sou eu: li atas repetidas por um ano e não disse nada".

**Correção, de 0 a 5.** Diz o limite do perdão antes, e não depois (2). Tem data de começo e de fim (1). Promete uma mudança no método, e não só tolerância (1). Quem convida assume a própria parte (1).
:::

**Um degrau acima.** Uma principal desconfia de adesão perfeita e lê os horários antes de ler os textos. Hermínia tem algo mais difícil para admitir. Ela perguntou "quantas fichas?" todos os meses, durante um ano, e nunca "o que uma ficha mudou?". A sexta-feira às quatro foi uma resposta exata à pergunta dela. Se a próxima versão for cobrada do mesmo jeito, a conversa das terças também vai ganhar uma ficha preenchida na sexta.

## Casos brasileiros: a arquitetura chega em casas que já têm mobília
**A Câmara dos Deputados, vista em 2013.** Uma monografia de especialização na Universidade Federal de Minas Gerais fez uma pergunta que quase ninguém faz antes de adotar um método: o que dele já existe aqui com outro nome? O autor comparou 40 entidades do modelo de conteúdo do TOGAF 9.1 com a gestão estratégica da casa. Cinco estavam presentes e formalizadas, 13 existiam em parte, e 22 não existiam ou eram informais [@falcao2013, p. 39-40]. Ou seja, 45% já estava lá em algum grau, sem que ninguém tivesse adotado o TOGAF. A comparação foi feita por uma pessoa, que conhecia a casa, e a conclusão do autor é favorável à adoção.

O uso para você é direto. Antes de cortar o que o método tem a mais, risque o que a organização já faz. A adaptação começa por não pedir de novo.

**O plano de tecnologia dos órgãos federais.** Em dissertação na PUC-Rio, Gabriel Chequer cruzou as atividades do ADM com o guia oficial de elaboração do plano diretor de tecnologia do governo. Muitas atividades não encontraram par na primeira passagem. Em vez de descartá-las, ele examinou uma por uma e registrou uma justificativa para manter ou deixar fora. Uma delas ficou de fora por ser opcional enquanto a nova arquitetura não estivesse definida [@chequer2013, p. 58-60]. É, na forma, o parágrafo da Lei nº 14.133 aplicado a um método, oito anos antes da lei. As sugestões foram avaliadas em entrevistas, e o autor diz que faltou acompanhar um caso real [@chequer2013, p. 95].

**Um modelo próprio, na UFRJ.** Vladimir Fagundes construiu um modelo de plano diretor de tecnologia a partir de arquitetura corporativa e governança, e o comparou com um modelo híbrido. Entre os respondentes, 67% acharam o modelo dele mais adaptável aos órgãos, e 33% viram equivalência [@fagundes2011, p. 88]. As porcentagens só combinam com um grupo muito pequeno, perto de seis pessoas, da própria equipe que usou os modelos. Leia como relato de uso.

**O FACIN, um arcabouço para o governo inteiro.** Servidores e pesquisadoras analisaram o TOGAF e o Zachman, entre outros, e desenharam um arcabouço brasileiro com nove visões. Quando o artigo saiu, em 2017, os modelos de referência ainda seriam detalhados, e pilotos para avaliar o conteúdo eram um passo futuro [@nunes2017, p. 437-438]. [aula:ea] conta o que aconteceu com ele. Aqui fica a lição de método: adaptar para **todos** produz outro padrão geral, que cada órgão terá de adaptar outra vez.

## Uma adaptação que funciona por escrito: cinco segmentos de bancos
A regulação prudencial brasileira partiu de um padrão internacional feito para bancos com atuação em vários países. Em 2017, o Conselho Monetário Nacional criou os cinco segmentos citados antes. No retrato publicado com a norma, o conjunto tinha 1.454 instituições [@bcb2017, p. 53].

| Segmento | Instituições | Parte das instituições | Parte do tamanho do sistema |
|---|---|---|---|
| S1 | 6 | 0,4% | 69,4% |
| S2 | 7 | 0,5% | 18,8% |
| S3 | 39 | 2,7% | 7,3% |
| S4 | 419 | 28,8% | 3,4% |
| S5 | 983 | 67,6% | 1,0% |

```svg alt="Duas barras. Das instituições, S1 a S3 são 3,6 por cento, S4 28,8 e S5 67,6. Do tamanho, S1 a S3 são 95,5 por cento, S4 3,4 e S5 1,0" legenda="Compare a mesma cor nas duas barras. O pacote completo recai sobre a cor que domina a barra de baixo."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">instituições: 1.454</text><rect x="20" y="46" width="11" height="36" rx="3" fill="#6aaeff"/><rect x="33" y="46" width="102" height="36" rx="3" fill="#facc15"/><text x="84.80000000000001" y="70" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">28,8%</text><rect x="137" y="46" width="241" height="36" rx="3" fill="#34d399"/><text x="258.32" y="70" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">67,6%</text><text x="20" y="124" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">tamanho do sistema</text><rect x="20" y="136" width="342" height="36" rx="3" fill="#6aaeff"/><text x="191.9" y="160" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">95,5%</text><rect x="364" y="136" width="10" height="36" rx="3" fill="#facc15"/><rect x="376" y="136" width="2" height="36" rx="3" fill="#34d399"/><rect x="20" y="196" width="14" height="14" rx="3" fill="#6aaeff"/><text x="40" y="209" font-size="15" text-anchor="start" fill="#a9b7c6">S1 a S3</text><rect x="144" y="196" width="14" height="14" rx="3" fill="#facc15"/><text x="164" y="209" font-size="15" text-anchor="start" fill="#a9b7c6">S4</text><rect x="268" y="196" width="14" height="14" rx="3" fill="#34d399"/><text x="288" y="209" font-size="15" text-anchor="start" fill="#a9b7c6">S5</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">Dois terços das instituições têm</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">1% do tamanho e regras mais leves.</text></svg>
```

O primeiro segmento recebe o padrão internacional inteiro. O Banco Central explica que levar tudo às menores teria custo excessivo sem ganho claro de solidez, e sustenta que a prudência se mantém [@bcb2017, p. 53-54]. Essa última parte é a posição de quem fez a regra, e não uma medida independente. Os dados são de junho de 2016 e as normas já mudaram.

Duas escolhas de desenho valem para a sua equipe. A régua é **pública e externa** a quem se beneficia dela: nenhuma instituição se declara pequena. E o segmento mais leve traz condições próprias, além do tamanho: bancos comerciais e múltiplos não entram nele, por menores que sejam [@cmn4553, art. 2º, § 5º]. Porte pequeno com atividade delicada não dá direito ao pacote leve.

Um aviso para quem estuda pela internet. Resumos ainda circulam dizendo que a norma de gerenciamento de riscos dá ao S5 uma estrutura simplificada nos artigos 61 a 64. Esses artigos foram revogados a partir de 2023 [@cmn4557, p. 49-50]. A adaptação também tem versão. Confira a sua.

## Uma adaptação brasileira que preferiu copiar o miolo
O caso mais instrutivo do setor público que encontramos não é de arquitetura, e está escrito em um guia. A Secretaria de Governo Digital precisava de um conjunto de controles de segurança e privacidade para os órgãos federais. Em vez de inventar, partiu de um conjunto internacional com 153 medidas, organizado em três grupos: 56 básicas, mais 74 para quem tem equipe de infraestrutura, mais 23 para quem emprega especialistas [@ppsi2026, p. 21].

O que ela fez com ele combina vários dos verbos do começo desta aula:

| Movimento | O que o guia descreve | Por quê |
|---|---|---|
| Copiar o miolo | As 153 medidas foram adotadas por inteiro | São maduras e usadas em vários setores |
| Ajustar palavras | Descrições mudaram para o vocabulário brasileiro | Para que a lei e a medida falem a mesma língua |
| Marcar a obrigação | Cada medida foi correlacionada com decretos e normas | O que a norma exige vale em qualquer grupo |
| Acrescentar | Sete controles de privacidade criados a partir da LGPD, e uma base de governança | O original não trazia a regra local |

As páginas são a 12, a 13, a 21 e a 22 do guia [@ppsi2026, p. 12-13, 21-22]. Dois detalhes merecem atenção. O primeiro é o conflito que apareceu: uma medida do grupo avançado pode ser obrigatória no Brasil, mesmo para um órgão pequeno. O guia resolve mandando conferir a conformidade legal em todos os grupos. O pacote por porte **não** vence a lei. O segundo é o que ficou com cada órgão: medidas que não são obrigatórias dependem da análise de risco local, e a decisão precisa ser avaliada com critério [@ppsi2026, p. 21-22].

Compare com o FACIN. Um redesenhou a estrutura e ficou esperando os pilotos. O outro copiou a estrutura provada e gastou o esforço na fronteira com a lei. Dois casos não provam uma regra, e os assuntos são diferentes. Eles sugerem uma pergunta para antes de desenhar: qual parte já foi testada por muita gente, e qual parte só nós podemos escrever?

## O excesso também tira proteção
Seria confortável concluir que, em dúvida, mantém-se tudo. O outro lado tem pesquisa. Na construção civil australiana, uma equipe da RMIT entrevistou 18 pessoas de empreiteiras, clientes, fiscalização e sindicatos sobre o **entulho de segurança**: papéis e atividades que consomem recursos sem melhorar a proteção. As pessoas descreveram práticas que existem para mostrar conformidade, e efeitos sobre a operação, o engajamento, o negócio e a cultura de segurança [@shine2025, p. 6-8].

São relatos, e não medidas de acidentes. O mecanismo, porém, é reconhecível: quem preenche vinte campos inúteis preenche o vigésimo primeiro, que importa, com a mesma pressa. Um método pesado demais ensina a não ler.

Por isso o risco de cortar o controle que faltava e o risco de afogá-lo são o mesmo problema visto de dois lados. O corte bem feito protege o controle, porque devolve atenção a ele. Celina entendeu isso antes de Bento: com a ata e o catálogo fora, a evidência dela passou a ser lida.

## Quem perde com a adaptação
Rui atualizou o catálogo por três anos. Na reunião, o trabalho dele virou "20 horas sem leitor". A frase é verdadeira e machuca. Quem conduz a adaptação decide se ela será lida como "seu trabalho não servia" ou como "pedimos a você algo que não usamos".

Há perdas menos visíveis. Quem chegou depois perde a ata que explicaria uma decisão. Quem trabalha longe perde o documento que substituía a conversa de corredor. Quem não domina a língua da casa perde o modelo que dizia o que se esperava. Um método enxuto funciona melhor para quem já sabe. Antes de fechar a lista, mostre-a a alguém com menos de três meses de casa e pergunte o que ficou impossível de descobrir sozinho.

# agora
## Quatro semanas para uma adaptação que se defende
**Semana 1. Inventário.** Liste o que o método pede e o que a equipe faz. Ao lado, o que a organização já faz com outro nome. Some as horas. Não corte nada.

**Semana 2. Seis perguntas.** Uma conversa de quinze minutos por linha, com quem faz e com quem recebe. Ninguém responde sozinho pelo próprio artefato.

**Semana 3. Núcleo e periferia.** Escreva as poucas partes que não saem por decisão da equipe. Convide a dona de cada obrigação. Se o núcleo passar de um terço da lista, ele virou refúgio.

**Semana 4. Primeira rodada.** Pause, reduza ou troque um grupo pequeno de itens. Marque a data do fim. Publique o registro, com o que saiu em primeiro lugar.

Depois, uma hora por semestre. Leia só três colunas: o que voltou, o que ninguém pediu e o que disparou sinal.

**Quando não fazer isso.** No meio de uma auditoria, de um incidente ou de uma migração. Quem está atravessando a rua não troca de sapato.

## A conversa com a dona da exigência
Bento quer reduzir a evidência de controle de 5 para 2 horas. A primeira tentativa dele foi: "podemos parar com isso?". Celina disse não. A segunda foi preparada com Tainá.

**Bento:** "Quero gastar menos com a evidência sem deixar você descoberta. O que a auditoria pediu da última vez?"
**Celina:** "Doze meses de prova de que alguém revisou os acessos. Leram três."
**Bento:** "Quais?"
**Celina:** "Escolheram na hora. Por isso preciso dos doze."
**Bento:** "E o relatório de seis páginas que anexamos a cada mês?"
**Celina:** "Ninguém abriu. Eu também não abro. Preciso da lista, da data e de quem assinou."
**Bento:** "Então o mês continua, e o relatório sai. Você escreve que concorda?"
**Celina:** "Escrevo, com uma condição: se a política mudar em julho, a gente conversa de novo."

O controle ficou inteiro, e a forma perdeu três horas. A pergunta sobre a **última vez** mostrou o que a exigência cobra de fato. A assinatura de Celina transformou uma opinião em dispensa. E a condição dela virou a coluna "volta a crescer quando".

## Seis meses depois: como saber se a adaptação funcionou
A equipe economizou 30 horas por mês. Isso mede o corte, e não o efeito dele. Para o efeito, combine quatro sinais **antes** de cortar e anote o valor de partida.

| Sinal | Partida | Como se engana |
|---|---|---|
| Decisões contraditórias entre equipes | 1 por mês | Ninguém mais registra, e o número cai |
| Tempo até responder "isso ainda vale?" | 5 minutos | Só se mede quando a resposta existe |
| Pedidos por algo que saiu | 0 | A pessoa desiste de pedir |
| Horas do método que voltaram sem decisão | 0 | A versão mínima ganha uma coluna por mês |

A última linha é a que mais surpreende. Métodos crescem sozinhos: um campo novo depois de cada susto, um anexo para cada chefia. Uma regra que ajuda é pedir uma saída a cada entrada, na mesma conversa.

Não atribua tudo à adaptação. Se as contradições caíram, pode ter sido porque o trimestre foi calmo. Uma comparação modesta já melhora a conclusão: outra equipe da casa, que não mudou de método, teve a mesma queda? [aula:medirea] mostra por que comparar com antes não é o mesmo que comparar com o que teria acontecido.

## Cinco perguntas para quem chega com um método já adaptado
Consultorias e colegas de outra empresa trazem versões prontas. Peça:

- Mostre a lista do que ficou de fora.
- De que lugar veio esta versão, e o que lá é diferente daqui?
- Qual parte vocês já viram fazer falta?
- Quem autorizou tirar os itens ligados a obrigação?
- O que faria esta versão crescer?

Se a primeira resposta for "não ficou nada de fora", a adaptação aconteceu e ninguém escreveu.

## Exercícios
::: exercicio 1. Que verbo é este?
Diga se é escopar, reduzir, trocar, acrescentar ou conceder: (a) "Não temos sistema próprio de pagamento; a parte sobre ele não vale." (b) "Vamos rever os princípios a cada dois anos, e não a cada um." (c) "A política pede comitê de cinco pessoas. Pedimos para funcionar com três até junho." (d) "Em vez do fórum, duas arquitetas de áreas diferentes assinam."
:::

::: solucao
(a) escopar, e vale conferir se o sistema é mesmo de outro. (b) reduzir. (c) conceder: a regra se aplica, e é preciso autorização de quem fez a política. (d) trocar, e falta mostrar que a troca protege igual: duas pessoas veem os conflitos entre equipes que cinco veriam?
:::

::: exercicio 2. A conta do artefato
Um relatório custa 12 horas por mês. É pedido quatro vezes por ano. Sem ele, cada pedido custaria 30 horas. Fica ou sai? Quantos pedidos por ano mudariam a resposta?
:::

::: solucao
A perda esperada é $4 \times 30 / 12 = 10$ horas por mês, menor que 12. Pela conta, sai, por pouco. Com cinco pedidos por ano seriam 12,5, e ficaria. Uma diferença de um pedido não sustenta uma decisão firme. Procure uma terceira opção: o relatório trimestral, com 4 horas por mês, talvez responda a todos.
:::

::: exercicio 3. A segunda conferência
A conferência A pega 70% dos erros, e a B, 60%. De 200 erros, quantos B encontra vindo depois de A? Quantos escapam com as duas? E se B sair?
:::

::: solucao
Depois de A sobram 60, e B encontra 36. Escapam 24. Sem B, escapam 60, duas vezes e meia mais. O relatório de B diz "36 achados contra 140 de A". A decisão deve olhar os 24 contra 60. Falta conferir a independência: se B tende a errar nos mesmos casos de A, ela encontra menos que 36.
:::

::: exercicio 4. Espera antes de mudar
Um sinal faz a equipe criar um fórum quando há 2 ou mais decisões contraditórias no mês, e o desfaz quando há menos. Os meses trazem 2, 1, 2, 1, 2, 2, 2. Quantas mudanças há? Refaça com a regra "criar depois de dois meses seguidos no limite; desfazer depois de quatro abaixo".
:::

::: solucao
Começando sem fórum: cria no mês 1, desfaz no 2, cria no 3, desfaz no 4, cria no 5. São cinco mudanças. Com espera, cria no mês 6, depois de 5 e 6 seguidos, e não desfaz. Uma mudança. O preço é ter ficado cinco meses com contradições sem fórum: quem acha isso caro reduz a espera para criar, e mantém a de desfazer.
:::

::: exercicio 5. Prove
Três partes cumprem a mesma função, cada uma suficiente. Mostre que nenhum teste que retire uma ou duas partes revela perda, e diga quantas retiradas simultâneas são necessárias para vê-la.
:::

::: solucao
Retirada uma, restam duas suficientes. Retiradas duas, resta uma suficiente. Em todos esses testes a função é cumprida, e a perda observada é zero. Só a retirada das três deixa a função sem quem a cumpra. Com $n$ substitutos perfeitos, são precisas $n$ retiradas. Por isso a pergunta "qual outro segura?" vale mais que o teste: ela encontra o grupo sem precisar derrubá-lo.
:::

::: exercicio 6. Leia a justificativa
Um registro diz: "Conferência na implantação: retirada, pois a equipe é experiente e o processo é enxuto." Classifique, com as categorias do estudo sobre pratique ou explique, e reescreva.
:::

::: solucao
É quase vazia. "Enxuto" repete a escolha. "Experiente" é uma razão possível, sem prova. Uma versão defensável: "Conferência reduzida a uma amostra de 1 em 5 implantações. Nos últimos doze meses, 40 conferências acharam 1 desvio. A área de riscos concordou em 12 de março. Volta a ser completa com 2 desvios em um trimestre ou com metade da equipe nova."
:::

## Uma questão de qualificação: três versões do mesmo método
Uma operadora fictícia de planos de assinatura tem 9 pessoas em arquitetura e 14 equipes de produto. Comprou uma empresa menor, com 2 arquitetas e 3 equipes. A diretoria quer "um método só até dezembro". Chegam três propostas.

- **Proposta 1, do escritório central.** A menor adota o método da maior, com 22 artefatos e fórum quinzenal. Argumento: comparabilidade. A maior gasta 310 horas por mês com o método.
- **Proposta 2, da empresa comprada.** Todos usam o método dela: registro de decisões e uma página de visão, 24 horas por mês. Argumento: "nunca tivemos problema".
- **Proposta 3, de uma consultoria.** Pacote por porte, "nível essencial" para a menor e "nível completo" para a maior, já usado em outro setor.

Dados adicionais. A menor guarda os dados de saúde de assinantes, coisa que a maior não faz. Nos últimos doze meses, 9 dos 22 artefatos da maior não foram abertos por ninguém de fora da equipe. A menor teve dois incidentes de acesso indevido, tratados sem registro. O fórum da maior tem fila de 11 dias.

Escreva uma recomendação de uma página e o registro de adaptação das cinco linhas mais importantes.

::: solucao
**O que os dados dizem.** "Nunca tivemos problema" convive com dois incidentes sem registro: a frase descreve a memória, e não os fatos. A maior tem excesso provável, 9 em 22, e a menor tem falta provável, justamente no dado mais delicado. O porte aponta para um lado, e o risco, para o outro. A proposta 3 tropeça aí: "essencial" para quem guarda o dado mais sensível.

**Uma resposta forte.** Um núcleo comum, pequeno: registro de decisões, dona de cada dado, evidência de controle de acesso e regra de quem decide. A periferia é de cada casa, com justificativa. A menor **ganha** controles. A maior pausa os 9 artefatos sem leitor, depois de checar obrigações. O fórum só recebe o que cruza as duas empresas.

**Outra resposta defensável.** Manter dois métodos por seis meses, com o núcleo comum desde o primeiro dia, e unificar depois de ver a integração dos sistemas. Troca a promessa de dezembro por uma promessa menor e verificável.

**Uma resposta fraca.** Escolher uma das três inteira, ou fazer a média: 11 artefatos para todo mundo.

**Critérios de correção.** (1) Separou porte de risco. (2) Contestou "nunca tivemos problema" com os incidentes. (3) Não tratou "não aberto por gente de fora" como prova de inutilidade: pode haver obrigação. (4) Incluiu acréscimos, e não só cortes. (5) Disse quem autoriza cada dispensa e chamou quem responde por proteção de dados. (6) Escreveu sinais de volta. (7) Disse o que não será entregue em dezembro.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Registros de adaptação que mostram o que foi retirado recebem mais questionamentos úteis do que os que mostram só o que ficou?

**Método.** Experimento com 60 a 100 profissionais. Todos leem o mesmo caso, com um controle obrigatório retirado por engano. Por sorteio, metade recebe a lista do que ficou, e metade, a lista completa com as retiradas e os motivos. Mede-se quem percebe o erro em dez minutos.

**Dado.** Proporção que identifica o controle ausente, e tempo até identificar.

**Ameaças à validade.** Quem participa de pesquisa lê com mais atenção que na rotina. O caso pode denunciar a resposta. A lista completa é mais longa, e o efeito pode vir do tempo de leitura: controle o número de palavras. Publique o caso e o plano antes da coleta.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Por quê |
|---|---|---|
| A última conferência da fila parece pior do que é | Alta | Demonstrada, sob independência |
| Testar cortes um a um não garante o conjunto | Alta | Demonstrada com substitutos |
| Quem declara um método costuma praticar outro | Média | Casos isolados e uma pesquisa com 69 pessoas, todos na mesma direção |
| Copiar sem adaptar rende menos quando o contexto é outro | Média, em programas sociais | Metanálises de Suécia e Alemanha [@hasson2014; @olsson2023] |
| Copiar à risca rende mais quando o modelo já foi provado em lugares iguais | Média, em franquias | Uma rede [@winter2007] |
| Exigir explicação produz explicação | Fraca | Muitos desvios vêm sem conteúdo [@seidl2009] |
| Adaptar o TOGAF melhora resultados | Desconhecida | Não encontramos nesta busca comparação com e sem |

## Três discussões abertas
**Existe um núcleo?** Quem defende o núcleo diz que certas partes, como saber quem decide, sustentam todas as outras. Quem duvida lembra que cada estudo aponta um núcleo diferente, e que o nosso é sempre o que já fazemos. Esta aula fica em posição intermediária: núcleo é o que tem obrigação ou o que, ao faltar, impede de perceber as outras faltas. O registro de decisões entra pelo segundo motivo.

**Quem adapta: o centro ou cada equipe?** Quando o centro decide, há comparação, e o ajuste local se perde. Quando cada equipe decide, há ajuste, e ninguém enxerga o conjunto. A norma espacial fica no meio, com a decisão na mão da dona da exigência. Falta saber se isso funciona em organizações sem a cultura de engenharia de lá.

**Quanta explicação é suficiente?** Explicar cada linha custa tempo, e o registro pode virar o próximo artefato sem leitor. Um limite honesto: se a explicação não cabe em uma frase, a escolha ainda não está madura.

## Perguntas em aberto e como investigá-las
- **Quais partes do método, quando retiradas, voltam?** Acompanhar registros de adaptação por dois anos em várias organizações. Ameaça: quem escreve registro já é mais cuidadoso.
- **Sinais escritos antes do corte disparam na hora certa?** Comparar o sinal previsto com o problema que de fato apareceu. Ameaça: problemas que ninguém percebeu não entram na conta.
- **A adaptação por porte protege quem é pequeno e arriscado?** Comparar incidentes entre organizações do mesmo porte com riscos diferentes. Ameaça: quem tem menos controle também registra menos incidentes.

## O que faria esta aula mudar de conselho
Um conjunto de organizações que seguisse o ADM passo a passo, observado por alguém independente, com resultado melhor que o de casas parecidas que adaptaram. Ou a prova de que listas do que saiu não são lidas por ninguém. No primeiro caso, a teoria da cópia ganharia. No segundo, o registro de adaptação deveria encolher até caber em uma linha.

## Leve isto para a segunda-feira
1. Liste primeiro o que a casa já faz com outro nome.
2. Marque o núcleo antes de cortar, com a dona de cada obrigação na sala.
3. Pergunte quanto escapa sem a conferência, e não quanto ela acha.
4. Para cada corte, escreva qual outra parte segura.
5. Publique o que saiu, por quê, quem autorizou e o que faria voltar.
