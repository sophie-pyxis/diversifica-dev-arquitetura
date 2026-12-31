# ideia
## Uma coleção de documentos é um sistema de busca disfarçado de livro
Você já sabe que o padrão tem duas partes e que se entra pela pergunta. Falta ver por que isso é um problema de arquitetura, e não de organização de estante. Quem escreve uma coleção decide como o conhecimento se divide, que palavras servem de porta e o que pode mudar sem mexer no resto. Quem lê herda essas decisões.

::: definicao Quatro palavras que não são sinônimas
**Padrão**: texto que uma entidade publica como referência comum e versiona. **Guia**: texto que orienta o uso do padrão em uma situação. **Moldura**: estrutura de ideias que o padrão propõe. **Biblioteca**: o conjunto maior em que padrão e guias convivem com estudos de caso, artigos e cartões de consulta. As definições são desta aula, para uso prático.
:::

No catálogo do The Open Group, a sigla do documento já dá uma pista. O padrão é o C220, classificado como padrão técnico [@c220]. O guia de capacidades é o G211, do tipo guia [@g211]. O texto introdutório da 10ª edição é o W212, do tipo artigo [@w212]. A letra parece indicar o tipo: C para padrão, G para guia, W para artigo. É uma inferência nossa a partir das fichas que abrimos, e não uma regra que tenhamos lido.

Há uma surpresa nessas fichas. Os guias da série têm o tipo "guia", e a página do padrão diz que o TOGAF **se divide** em conteúdo fundamental e guias da série [@c220]. O mesmo documento é, portanto, um guia pela ficha e parte de um padrão pela página-mãe. Para quem precisa dizer "seguimos o padrão", isso importa, e a parte "Linha a linha" volta ao ponto.

## A mesma obra já foi um livro, um livro com categorias e uma coleção
A forma atual é a quarta resposta a uma pergunta antiga: como separar o essencial do acessório?

| Edição | Como dizia o que é essencial | Tamanho |
|---|---|---|
| 9 (2009) | Um modelo de categorias: núcleo, obrigatório, recomendado e apoio | Um volume |
| 9.1 (2011) | As categorias foram retiradas | 692 páginas |
| 9.2 (2018) | Texto principal e, ao lado, uma biblioteca com o que saiu dele | 532 páginas |
| 10ª (2022) | Seis documentos fundamentais e guias da série | 1.779 páginas, 550 no conteúdo fundamental |

As categorias da versão 9 e sua retirada estão relatadas em Kotusev, que cita as páginas dos dois manuais [@kotusev2016, p. 4]. Os tamanhos vêm do mesmo autor [@kotusev2018novo, p. 1; @kotusev2023, p. 3]. São contagens dele, feitas no lançamento, quando havia 23 guias. A página pública listava 26 em 26 de dezembro de 2026 [@c220], de modo que o total de hoje deve ser maior.

Vale fazer as contas. Do livro da versão 9.2 para a coleção da 10ª edição, o volume cresceu 3,3 vezes. Quase tudo veio dos guias: $1779 - 550 = 1229$ páginas, perto de 53 por guia, em média. O conteúdo fundamental ficou do tamanho do livro anterior. Segundo a comparação de Kotusev, ele é o livro anterior cortado em seis, com ajustes pequenos, e ao menos 15 dos 23 guias já existiam em outro lugar do site [@kotusev2023, p. 2].

```svg alt="Barras com o número de páginas: 692 na versão 9.1, 532 na 9.2, e na 10ª edição 550 do conteúdo fundamental mais 1.229 dos guias" legenda="Azul: texto principal, que quase não mudou de tamanho. Tracejado: os guias da série, responsáveis por quase todo o crescimento."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="70" y="58" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">9.1</text><rect x="80" y="34" width="114" height="36" rx="4" fill="#6aaeff"/><text x="137.09" y="58" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">692</text><text x="70" y="120" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">9.2</text><rect x="80" y="96" width="88" height="36" rx="4" fill="#6aaeff"/><text x="123.89" y="120" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">532</text><text x="70" y="182" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">10ª</text><rect x="80" y="158" width="91" height="36" rx="4" fill="#6aaeff"/><text x="125.375" y="182" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">550</text><rect x="171" y="158" width="203" height="36" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="272.1425" y="182" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1229</text><text x="80" y="22" font-size="15" text-anchor="start" fill="#6aaeff">páginas do texto principal</text><text x="290" y="142" font-size="15" text-anchor="middle" fill="#facc15">guias da série</text><text x="200" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">contagem de Kotusev, no lançamento</text></svg>
```

Duas leituras cabem nos mesmos fatos. Para o crítico, houve rearrumação com nome novo. Para quem mantém a coleção, reunir o que estava espalhado e dar a tudo a mesma edição já é um serviço. As duas concordam em um ponto prático: **ler tudo deixou de ser um plano razoável**. A 20 páginas por hora, 1.779 páginas pedem 89 horas.

## Volumes independentes são uma ideia que o antecessor já testara
O TAFIM, conjunto militar em que a versão 1 do TOGAF se baseou, tinha oito volumes: visão geral, modelo técnico, conceitos, guia de planejamento, guia para gestão de programas, segurança, padrões adotados e estilo de telas [@tafim1996, p. v]. E trazia uma regra explícita de versões. O segundo dígito muda quando um volume é revisto sozinho. O primeiro só muda quando todos saem juntos [@tafim1996, p. iv].

A regra resolve uma dúvida que a coleção de hoje ainda provoca: estes dois documentos foram escritos para funcionar juntos? Com "volume 4, versão 3.1" e "volume 7, versão 3.0", você sabe que os dois partiram da mesma base e que um andou. Na 10ª edição, a pista equivalente é a data na ficha. O guia de capacidades é de 25 de abril de 2022 e substitui um anterior [@g211]. O guia prático do ADM, que também integra a edição de 2022, tem na ficha a data de 29 de março de 2018 [@g186]. Quem lê os dois lado a lado deve esperar costuras.

## A divisão tem motivo declarado e tem preço
O motivo oficial é claro: separar a base estável do material por tema permite publicar novidades com mais frequência e manter a continuidade do fundamental [@lancamento2022]. É a mesma razão que leva uma equipe a separar a interface de um sistema das peças que mudam: isolar o que varia.

O preço também é o mesmo. Peças que evoluem em separado podem se contradizer, e alguém precisa cuidar da coerência entre elas. Kotusev aponta um caso sério, sobre a ordem das fases, que você verá em "Quebre de propósito". Há ainda um custo para quem lê: a resposta a uma pergunta simples pode estar em três documentos, com três vocabulários.

| O que a divisão melhora | O que ela piora |
|---|---|
| Atualizar um tema sem reeditar tudo | Saber se dois textos concordam |
| Levar à reunião 29 páginas, e não 1.779 | Descobrir **quais** 29 |
| Convidar especialistas para cada guia | Manter um só vocabulário |
| Entrar pelo tema | Ver o conjunto |

## Quatro comunidades, quatro estantes
A forma do TOGAF não é a única possível. Vale compará-la com três vizinhas que resolveram o mesmo problema com escolhas opostas.

**A série numerada.** Os documentos técnicos da internet, as RFCs, têm uma regra para o encontro entre textos: quando um documento novo atualiza ou substitui outro, isso é escrito no cabeçalho, com o número do antigo [@rfc7322]. As fichas do TOGAF trazem parte disso, um campo que diz o que cada documento substitui. A regra das RFCs vai além, porque separa a substituição inteira da atualização parcial. A RFC 2119, que você encontrará em "Linha a linha", é de 1997. Em 2017 surgiu a RFC 8174 para esclarecer um ponto dela, e o cabeçalho da nova declara qual documento atualiza [@rfc8174]. Quem lê a velha descobre a nova pela ficha. O preço é que a resposta vigente fica espalhada por vários números.

**A plataforma.** O COBIT 7, quadro de governança de TI da ISACA, abandonou a ideia de documento. A própria entidade conta que ele era um texto de centenas de páginas, com mapeamentos e materiais em separado, e que agora é uma plataforma digital com cinco seções ligadas entre si, parte delas só para assinantes [@cobit7]. A navegação melhora, e aparece uma dificuldade nova: como citar um lugar em uma tela que muda? O assunto do quadro em si está em [aula:cobit].

**O diploma consolidado.** No direito, juntar tudo sobre uma matéria em um só texto e revogar os anteriores é o ideal escrito em lei. Você verá as regras logo abaixo.

| Forma | Exemplo | Quem lê ganha | Quem lê perde |
|---|---|---|---|
| Coleção de documentos | TOGAF, 10ª edição | Texto curto por tema | A certeza de que os textos concordam |
| Série numerada com vínculos | RFCs | Saber o que atualiza o quê | Uma resposta em um só lugar |
| Plataforma | COBIT 7 | Caminhos entre os temas | Um texto fixo para citar e guardar |
| Diploma consolidado | Leis brasileiras, como ideal | Um texto que vale | Rapidez para mudar uma parte |

A coluna das perdas é análise desta aula. Nenhuma das formas ganha em tudo, porque duas vontades se opõem: mudar uma parte sem mexer no resto e ter o resto sempre de acordo com ela. A pergunta para a sua organização é a mesma. O seu manual de arquitetura é uma coleção, uma série, uma plataforma ou um diploma? Muitas vezes é uma pasta, que não é nenhuma das quatro.

## O direito já legislou sobre o mesmo problema
Muito antes das molduras de TI, outra profissão precisou organizar milhares de textos que mandam, mudam e se cruzam. A solução brasileira está em lei. A **Lei Complementar 95**, de 1998, diz como as leis devem ser escritas, alteradas e reunidas. Quatro regras dela parecem escritas para quem mantém um padrão corporativo [@lc95]:

- **Um assunto, uma lei.** O mesmo assunto não pode ser disciplinado por mais de uma lei, exceto quando a seguinte complementa uma lei básica e se liga a ela por remissão expressa (art. 7º, IV).
- **A mesma ideia, as mesmas palavras.** Ao repetir uma ideia, repetem-se as palavras, sem trocar por sinônimos por questão de estilo (art. 11, II, b).
- **Revogação com nome.** A cláusula que revoga deve enumerar o que está sendo revogado (art. 9º).
- **Consolidação.** Textos sobre a mesma matéria devem ser integrados em um só diploma, com revogação formal dos incorporados (art. 13, § 1º).

E quando dois textos se chocam? A **Lei de Introdução às Normas do Direito Brasileiro** responde: a lei posterior revoga a anterior quando o declara, quando é incompatível com ela ou quando regula toda a matéria. A que só acrescenta disposições gerais ou especiais ao lado das existentes não revoga nem modifica a anterior (art. 2º, §§ 1º e 2º) [@lindb].

Compare com uma coleção como o TOGAF. Ele tem o equivalente da lei básica e das leis complementares. Na página pública, não encontramos o equivalente da regra de desempate. Essa falta deixa de ser detalhe quando dois documentos se contradizem, como você verá em "Quebre de propósito".

::: limite Até onde vai a comparação
Lei obriga, e um padrão de adoção voluntária orienta. O direito tem tribunais para decidir o choque; uma coleção de guias não tem. E a existência da regra não garante a prática: a lei de 1998 manda consolidar, o que não prova que tudo tenha sido consolidado. O que se aproveita é a lista de perguntas: qual texto é o básico, quem complementa quem, o que foi revogado e com que palavra se diz cada ideia. Para interpretar uma lei de verdade, procure o jurídico.
:::

## A biblioteca em volta é maior que o padrão
Em volta das duas partes existe a TOGAF Library. Em 26 de dezembro de 2026, a página dela mostrava 215 itens, com filtros por categoria: conteúdo fundamental, estilos de arquitetura, áreas, uso com outros padrões, setores, aplicação prática e histórico [@biblioteca]. A mesma página descreve outra divisão, em quatro seções, que vai do geral ao específico: documentos de fundação, técnicas genéricas, orientação por setor e casos de organizações. E classifica cada recurso pela relação com o padrão: dependente, quando cita pontos exatos dele; de apoio, quando orienta o uso; geral, quando não o menciona [@biblioteca].

Repare no que aconteceu: três sistemas de classificação para o mesmo acervo, na mesma página. Cada um responde a uma pergunta diferente ("sobre o quê?", "quão específico?", "quão preso ao padrão?"), e nenhum responde à sua, que costuma ser "o que eu faço na segunda-feira?". Esse vão é o assunto do resto da aula.

O que cada documento fundamental ensina está nas aulas vizinhas: o método em [aula:togaf], os ciclos em [aula:iteracao], os artefatos em [aula:catalogos], o repositório em [aula:repositorio] e a governança em [aula:board]. Aqui o assunto é a estante.

# imagine
## Onde a oficina ajuda e onde ela engana
A oficina de bicicletas acerta no essencial: quem trabalha entra pelo defeito, e não pela gaveta. Ela também mostra por que os manuais finos ficam separados. O freio a disco muda de modelo todo ano, e a chave de fenda não.

Ela engana em três pontos. **As gavetas têm fronteira.** Uma chave está em um lugar só. Uma ideia como "risco" aparece nas técnicas, em um guia de segurança e na governança, com sentidos parecidos e não iguais. **A ferramenta não discorda da vizinha.** Dois documentos podem discordar. **O barulho do freio fala a língua da gaveta.** Na oficina, "freio" é a palavra do cliente e da etiqueta. Na sua empresa, a pessoa diz "ninguém sabe quem aprova isso", e a etiqueta diz "governança de arquitetura".

O terceiro engano é o mais caro. A maior parte do trabalho de achar o guia certo acontece antes de abrir a gaveta: é traduzir a queixa.

# preveja
## O que se sabe sobre procurar em textos dos outros
A pergunta da primeira passada, "quantos documentos abrir?", supõe que a equipe acerta a palavra. Décadas de estudo sobre busca mostram que esse é o passo que falha.

**Duas pessoas raramente escolhem a mesma palavra.** Furnas, Landauer, Gomez e Dumais pediram a pessoas que nomeassem objetos e ações em cinco áreas. Em todos os casos, a chance de duas pessoas preferirem o mesmo termo ficou abaixo de 20%. Quando o acesso depende da palavra que uma única pessoa projetista escolheu, as simulações indicaram de 80% a 90% de falha em muitas situações comuns. A saída que eles calcularam foi aceitar apelidos sem limite, com ganhos de várias vezes [@furnas1987].

**Quem procura não percebe o que perdeu.** Blair e Maron avaliaram um sistema de busca em texto completo com cerca de 350 mil páginas. Ele trazia menos de 20% dos documentos relevantes para cada busca [@blair1985]. O sistema devolvia resultados, e nada na tela dizia que quatro em cada cinco ficaram de fora.

**A pergunta muda no caminho.** Marcia Bates mostrou que as pessoas não fazem uma busca e recebem uma resposta. Elas colhem um pedaço aqui e outro ali, como quem apanha frutinhas em um bosque, e cada achado muda a pergunta seguinte. Entre os caminhos usados estão seguir as referências de um texto bom, percorrer uma coleção inteira e olhar o que está ao lado na estante [@bates1989].

Os três estudos são de 1985 a 1989, e as ferramentas mudaram muito. Dos dois primeiros, lemos só os resumos. O que permanece é o mecanismo: a distância entre a palavra de quem pergunta e a palavra de quem escreveu.

## Em arquitetura, até o mesmo desenho muda de nome
O problema é pior nesta profissão. Ao comparar documentos de arquitetura de 27 organizações, Kotusev avisa que os títulos eram inconsistentes e próprios de cada casa, a ponto de não servirem de base para a comparação. Ele teve de agrupar pelo conteúdo e pelo uso [@kotusev2019, p. 106].

Traduza para a sua equipe. Se você procurar no padrão o nome que a sua empresa dá ao documento, a chance de não achar é alta, mesmo quando o assunto está lá. Antes de concluir "não existe", procure por **o que o documento faz**: quem usa, para decidir o quê.

::: exemplo Teste das três palavras
Escolha uma dúvida real. Peça a três pessoas que escrevam, sem conversar, a palavra que usariam para procurar a resposta. Se as três coincidirem, sua equipe tem um vocabulário comum nesse assunto. Se vierem três palavras, as três devem entrar no índice, apontando para o mesmo lugar. O teste é da aula, inspirado no resultado de Furnas e colegas.
:::

# rodar
## Apelidos valem mais que uma busca melhor
A primeira comparação é entre dois índices do mesmo acervo. Um só tem títulos. O outro acrescenta **apelidos**: palavras que a sua equipe usa. Os títulos são de guias reais da série [@c220], alguns encurtados. Os apelidos e os pedidos são inventados.

O índice tem oito guias. Seis pedidos têm resposta em um deles, e o sétimo não tem resposta em nenhum. Um pedido é achado quando a palavra aparece no texto do índice.

| Palavra pedida | Guia que responde | Apelidos do guia | Só com títulos | Com apelidos |
|---|---|---|---|---|
| agile | Applying the TOGAF ADM using Agile Sprints | ágil, sprint | achou | achou |
| jornada | Value Streams | jornada, etapas, valor, cliente | não achou | achou |
| ameaça | Integrating Risk and Security | segurança, ameaça, risco | não achou | achou |
| vaga | Architecture Skills Framework | competência, vaga, cargo | não achou | achou |
| maturity | Architecture Maturity Models | maturidade, nota, diagnóstico | achou | achou |
| requisito | Business Scenarios | requisito, problema, história | não achou | achou |
| salário | nenhum | nenhum | não achou | não achou |

Refaça o teste com o seu índice: uma pessoa lê a palavra em voz alta, e outra procura na folha com o dedo.

Com títulos, a busca acha 2 de 6: as duas palavras que por acaso coincidem com o inglês do título. Com uma linha de apelidos por guia, acha 6. O jeito de procurar não mudou. Mudou quem escreveu a etiqueta.

O número 6 de 6 é bonito demais, e o motivo é honesto dizer: nós escrevemos os apelidos conhecendo os pedidos. Na vida real, cada busca que falha deve **virar** um apelido novo. O índice melhora com os erros, desde que alguém os anote. A última linha da tabela importa tanto quanto as outras: para um assunto que não está ali, a resposta é "não achado".

## Seis caminhos que não passam pela caixa de busca
O índice cobre o caso em que você tem uma palavra. Bates descreve seis estratégias que as pessoas usam de verdade para achar textos, e só uma delas é a busca por assunto [@bates1989]. Aplicadas a uma coleção como o TOGAF, elas viram atalhos. A coluna da direita é nossa.

| Estratégia | Na coleção |
|---|---|
| Seguir as referências de um texto bom, para trás | Abra o guia que ajudou e veja que partes do fundamental ele cita |
| Ver quem cita o texto, para a frente | Procure que guias citam aquele capítulo do Método |
| Percorrer uma publicação inteira | Leia só os 26 títulos, uma vez, de ponta a ponta |
| Olhar o que está ao lado na estante | Na biblioteca, abra a categoria do item, e não só o item |
| Procurar por assunto em índices | O índice por pergunta desta aula |
| Procurar por autoria | Quem escreveu um guia útil costuma ter outros textos |

A terceira linha é a de melhor retorno para quem começa. Ler 26 títulos leva dois minutos e muda as perguntas que a pessoa sabe fazer. É a diferença entre não achar por falta de palavra e não achar por não saber que a gaveta existe.

## Quanto ainda falta achar
"Procuramos e não achamos mais nada" costuma encerrar a pesquisa. Dá para fazer melhor. Peça a duas pessoas que procurem **separadamente** todos os documentos que tocam em um tema e compare as listas.

Suponha que existam $N$ documentos relevantes, desconhecidos. A primeira pessoa acha $a$. A segunda acha $b$. As duas acharam $m$ em comum. Se as buscas são independentes, a fração que a segunda pessoa pega da lista da primeira deve ser parecida com a fração que ela pega do total:

$$ \frac{m}{a} \approx \frac{b}{N} \qquad \Rightarrow \qquad \hat N = \frac{a\,b}{m} $$

É a conta usada para estimar quantos peixes há em um lago marcando alguns e pescando de novo. A técnica já foi levada à avaliação de buscas em revisões de literatura [@spoor1996].

| Situação | Primeira pessoa | Segunda pessoa | Em comum | Vistos ao todo | Total estimado | Faltariam |
|---|---|---|---|---|---|---|
| Listas parecidas | 9 | 8 | 7 | 9 + 8 − 7 = 10 | 72 ÷ 7 = 10,3 | 0,3 |
| Listas diferentes | 9 | 8 | 3 | 9 + 8 − 3 = 14 | 72 ÷ 3 = 24 | 10 |
| Quase sem repetição | 9 | 8 | 1 | 9 + 8 − 1 = 16 | 72 ÷ 1 = 72 | 56 |

Nas três situações, cada pessoa achou quase o mesmo número de documentos. O que muda é a repetição. Listas muito parecidas sugerem que quase tudo foi visto. Listas quase sem repetição são um alarme: o que falta é maior que o que se viu.

```svg alt="Dois círculos que se cruzam dentro de uma caixa. Seis documentos só no primeiro, três em comum, cinco só no segundo e dez estimados fora dos dois" legenda="Ana achou 9, Bia achou 8, e 3 se repetem. Quanto menor o miolo amarelo, maior a parte vermelha que ninguém viu."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="30" width="380" height="196" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><circle cx="150" cy="130" r="74" fill="#6aaeff" fill-opacity=".25" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="130" r="74" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3"/><text x="118" y="126" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="194" y="126" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">3</text><text x="272" y="126" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><text x="118" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">só Ana</text><text x="194" y="150" font-size="15" text-anchor="middle" fill="#facc15">ambas</text><text x="272" y="150" font-size="15" text-anchor="middle" fill="#34d399">só Bia</text><text x="350" y="192" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">10?</text><text x="346" y="214" font-size="15" text-anchor="middle" fill="#fb8b8b">faltam</text><text x="200" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">a caixa é tudo o que existe</text><text x="200" y="254" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">9 × 8 ÷ 3 = 24</text></svg>
```

::: limite Quando a conta mente
Ela supõe buscas independentes e documentos igualmente fáceis de achar. Duas pessoas da mesma equipe, com o mesmo vocabulário, acham as mesmas coisas fáceis e perdem as mesmas difíceis. Nesse caso a repetição é alta e o total é **subestimado**. Por isso a segunda pessoa deve vir de outra área. Com $m$ pequeno, um documento a mais ou a menos muda tudo, então use o resultado como alerta, e não como medida.
:::

## Em que ordem abrir os guias
Você tem cinco guias candidatos e quer gastar poucas páginas até achar a resposta. Por qual começar? A tabela usa o número de páginas das fichas públicas de cinco guias: 130, 143, 46, 37 e 88 [@g184; @g186; @g20f; @g210; @g217]. As chances de cada um ter a resposta são inventadas, para a pergunta "como fazer arquitetura junto com times ágeis?". Elas somam 90%: há 10% de chance de não estar em nenhum.

| Guia | Páginas | Chance de ter a resposta | Chance por página |
|---|---|---|---|
| G210 | 37 | 35% | 0,95% |
| G20F | 46 | 25% | 0,54% |
| G217 | 88 | 10% | 0,11% |
| G186 | 143 | 15% | 0,10% |
| G184 | 130 | 5% | 0,04% |

A média de páginas lidas se calcula assim: multiplique a chance de cada guia pelo total de páginas lidas até o fim dele e some. Os 10% em que nenhum responde pagam a leitura inteira, de 444 páginas. Na ordem da tabela, as páginas acumuladas são 37, 83, 171, 314 e 444. A soma fica 12,95 + 20,75 + 17,1 + 47,1 + 22,2 + 44,4 = 164,5, ou cerca de 165.

| Como ordenar | Ordem de leitura | Páginas, em média |
|---|---|---|
| Pela sigla do guia | G184, G186, G20F, G210, G217 | 341 |
| Do mais provável ao menos | G210, G20F, G186, G217, G184 | 166 |
| Pela chance por página | G210, G20F, G217, G186, G184 | 165 |

Cinco guias podem ser lidos em 5 × 4 × 3 × 2 × 1 = 120 ordens. Conferimos todas para esta aula, e nenhuma fica abaixo de 165.

Ler na ordem das siglas custa, em média, 341 páginas. Começar pelo mais provável custa 166. A melhor regra possível divide a chance pelo número de páginas e economiza mais uma. A parte "Linha a linha" prova que essa razão é sempre ótima.

A lição prática está no tamanho das diferenças. Pensar um minuto sobre onde a resposta deve estar corta a leitura pela metade. Refinar a conta depois disso rende quase nada. Gaste o minuto; dispense a casa decimal.

## Quando nem vale a pena abrir o padrão
Falta a pergunta que vem antes de todas: consultar compensa? Consultar também é uma decisão com custo. Suponha que, sem ler, a equipe erre a escolha com probabilidade $e$, e que o erro custe $K$ horas de retrabalho. Ler custa $c$ horas e evita o erro com probabilidade $p$, a chance de o texto ter mesmo a resposta e de ela ser entendida. Ler compensa quando

$$ p\,e\,K > c $$

Os três fatores se multiplicam, e por isso qualquer um deles perto de zero derruba a consulta. Com $e = 0{,}3$, $K = 80$ horas e $p = 0{,}5$, o valor esperado é de 12 horas: ler por 3 horas é um bom negócio. Se a decisão se desfaz em uma tarde, com $K = 4$, o valor cai para 0,6 hora, e a melhor escolha é tentar e corrigir.

A conta muda a ordem dos hábitos. Muita equipe consulta o padrão nas dúvidas pequenas, em que a resposta aparece logo, e decide de memória nas grandes, em que daria trabalho procurar. É o avesso do que a fórmula recomenda. Existe ainda uma terceira opção, perguntar a uma pessoa: ela costuma ter $c$ menor e $p$ desconhecido. O índice serve aos dois caminhos, porque guarda o nome de quem confirma.

Os valores são inventados, e $e$ é o mais difícil de estimar: equipes experientes tendem a declarar um $e$ baixo demais. Uma forma de medi-lo é olhar as últimas dez decisões do mesmo tipo e contar quantas foram refeitas.

## De quanto em quanto tempo revisar o índice
O preço do índice por pergunta é mantê-lo. A coleção muda: guias novos, correções, títulos trocados. Revisar toda semana é desperdício; nunca revisar transforma o índice em armadilha. Há um ponto do meio que se calcula.

Chame de $R$ as horas de uma revisão, de $\delta$ o número de mudanças relevantes por ano, de $u$ as consultas por ano e de $h$ as horas perdidas em cada consulta por mudança ainda não registrada. Se a revisão acontece a cada $T$ anos, o atraso médio é de $\delta T/2$ mudanças: zero logo depois da revisão, $\delta T$ logo antes da próxima. O custo anual é

$$ C(T) = \frac{R}{T} + \frac{u\,h\,\delta\,T}{2}, \qquad T^* = \sqrt{\frac{2R}{u\,h\,\delta}} $$

O valor ótimo vem de igualar a zero a derivada, $-R/T^2 + uh\delta/2 = 0$. É a mesma forma do problema clássico de quanto estocar por vez.

Suponha uma revisão de 3 horas, 4 mudanças por ano, 30 consultas por ano e um quarto de hora perdido em cada consulta por mudança não registrada. A conta de seis meses, por exemplo, tem duas revisões por ano, que somam 6 horas, e um atraso médio de 1 mudança, que custa 30 × 0,25 × 1 = 7,5 horas.

| Revisar a cada | Horas de revisão por ano | Horas perdidas nas consultas | Total por ano |
|---|---|---|---|
| 1 mês | 36 | 1,25 | 37,25 |
| 3 meses | 12 | 3,75 | 15,75 |
| 6 meses | 6 | 7,5 | 13,5 |
| 12 meses | 3 | 15 | 18 |
| 24 meses | 1,5 | 30 | 31,5 |

A fórmula do intervalo ótimo dá $\sqrt{6/30} \approx 0{,}447$ ano, ou 5,4 meses.

Com estes números inventados, uma revisão a cada cinco ou seis meses custa menos. Mais importante é a forma da curva: entre 3 e 12 meses o custo muda pouco, e o erro grave está nas pontas. Repare também no papel de $u$. Um índice consultado trinta vezes por ano merece cuidado. Quando as consultas se aproximam de zero, o melhor intervalo cresce sem limite. É o jeito da conta dizer: apague.

# linhas
## O que a página pública permite afirmar, frase por frase
A maioria das pessoas que cita o TOGAF em uma reunião não abriu o texto. A página pública do C220 é o que quase todo mundo pode conferir de graça. Vamos lê-la como quem lê um contrato: o que cada afirmação sustenta e o que não sustenta [@c220].

| A página diz que | Você pode concluir | Você não pode concluir |
|---|---|---|
| A correção técnica 1 foi aplicada em maio de 2025 | O texto vigente difere do de 2022 | O que mudou: a página não lista |
| O padrão se divide em conteúdo fundamental e guias da série | Um guia da série faz parte do padrão | Que todo guia obriga alguém |
| O fundamental traz conceitos e práticas centrais, e os guias orientam a configuração | Configurar é esperado | Como configurar o seu caso |
| A versão 1, de 1995, baseou-se no TAFIM | A linhagem é declarada | Que o conteúdo atual venha de lá |
| É o padrão de arquitetura corporativa mais proeminente e confiável | Que a editora afirma isso | Que alguém independente tenha medido |
| Quem não é membro pode baixar sob licença, para avaliação ou uso comercial | Ler exige cadastro e aceitar termos | Que copiar trechos para a sua intranet seja permitido |

A quinta linha merece cuidado. Uma frase pode ser verdadeira como fato sobre quem fala ("a editora afirma") e não valer como fato sobre o mundo. Misturar as duas é o jeito mais comum de um material de venda virar premissa de projeto.

## Citar sem edição é citar quase nada
"Segundo o TOGAF" não é uma referência. A frase pode apontar para um livro de 692 páginas, outro de 532 ou uma coleção de quase 1.800, com respostas diferentes para a mesma pergunta. Uma citação útil tem cinco peças:

1. **Documento**: qual dos seis, ou qual guia, com a sigla quando houver, como C220 ou G184.
2. **Edição e correção**: 10ª edição, com ou sem a correção de maio de 2025.
3. **Lugar**: capítulo ou seção. Página muda com o formato.
4. **Data de consulta**: coleções vivas mudam sem mudar de nome.
5. **Como você leu**: o texto, a página pública ou alguém que o cita.

A quinta peça quase nunca aparece e é a que mais protege. Esta aula, por exemplo, deve ser citada como leitura da página pública e de autores que leram o texto.

O problema não é só do mundo das empresas. Simkin e Roychowdhury mediram quanto a ciência cita sem ler, com um truque elegante. Eles procuraram erros de digitação em citações de um artigo famoso de física. Se cada autor consultasse o original, os erros seriam quase todos diferentes. Encontraram 196 citações com erro, e só 45 erros distintos: o mais popular foi repetido 78 vezes. Quem repete o erro de outro copiou a referência. O modelo deles estima que só perto de 20% de quem cita consultou o original [@simkin2002, p. 1-3].

O número depende das hipóteses do modelo, e "ler" ali quer dizer, no mínimo, ter ido a uma fonte confiável. Ainda assim, o truque serve em casa. Procure nos documentos da sua organização uma frase sobre o TOGAF que esteja errada. Se o mesmo erro aparece em cinco apresentações, elas têm uma origem comum, que não é o padrão.

## Obrigação precisa de uma palavra marcada
Quando alguém diz "o TOGAF exige", pergunte com que palavra. Outras comunidades resolveram isso com rigor. A RFC 2119, usada nos padrões da internet, reserva palavras em maiúsculas com sentido definido: uma para o que é exigência absoluta, outra para recomendação com exceções justificadas, outra para opção livre. E recomenda usá-las com parcimônia, só onde a exigência evita dano ou garante que sistemas diferentes funcionem juntos. O mesmo texto traz um aviso que serve sob medida a quem adota métodos: essas palavras não devem impor um jeito de fazer que a interoperação não exige [@rfc2119].

O TOGAF 9 tinha algo parecido em outro nível: marcava **seções** como núcleo, obrigatórias, recomendadas ou de apoio. As fases do ADM estavam entre as essenciais, e sem as partes obrigatórias a moldura não seria reconhecível como TOGAF. A versão 9.1 retirou o modelo [@kotusev2016, p. 4].

A consequência é prática. Sem essa marca, "estamos aderentes ao TOGAF" deixa de ter um teste. Kotusev vê nisso uma manobra que torna qualquer prática defensável. Outra leitura é possível: um método pensado para ser adaptado não combina com cláusulas obrigatórias. Nos dois casos, a obrigação não virá do padrão. Se a sua organização precisa de regra, ela tem de escrevê-la, com uma palavra marcada, um dono e uma data.

::: exemplo Da frase vaga à regra verificável
**Vaga:** "Os projetos devem seguir o TOGAF."

**Verificável:** "Todo projeto acima de 6 meses registra, antes da fase F, a lista de lacunas entre hoje e o alvo, no formato do repositório. Quem confere: a coordenação de arquitetura, em até 5 dias úteis. Base: técnica de análise de lacunas, ADM Techniques, 10ª edição. Vale até 30/06/2027."

A segunda pode ser cumprida, descumprida e revogada. O exemplo é fictício.
:::

## Apontar para um padrão: qual edição vale amanhã?
Uma política interna que diz "conforme o TOGAF" faz o que os juristas chamam de remissão: traz para dentro um texto de fora. Surge então uma dúvida de que quase ninguém se lembra ao assinar. Se o texto de fora mudar, a política muda junto?

O governo dos Estados Unidos respondeu por escrito. Quando um regulamento federal incorpora uma publicação por referência, vale só a edição aprovada, e as revisões futuras **não** estão incluídas [@cfr51]. A regra protege quem deve cumprir: ninguém acorda obrigado a algo que não foi examinado. O custo aparece com o tempo, quando o regulamento aponta para um texto que ninguém mais usa.

| Tipo de remissão | Como se escreve | Protege contra | Falha quando |
|---|---|---|---|
| Datada | "TOGAF 10ª edição, com a correção de maio de 2025" | Mudança sem exame | Ninguém revisa, e a edição envelhece |
| Aberta | "TOGAF, na edição vigente" | Texto vencido | Uma entidade de fora altera a sua regra |
| Datada com gatilho | "10ª edição; rever em até 90 dias após nova edição" | As duas | Falta quem vigie o gatilho |

A terceira linha é a sugestão desta aula. Ela aceita que o mundo muda e mantém a decisão dentro de casa. A escolha pesa mais quando a política serve de prova a uma auditoria ou a um regulador: ali, a remissão aberta deixa sem resposta a pergunta "o que valia no dia do fato?". Em contrato ou norma de verdade, quem redige essa frase é o jurídico.

## A regra da melhor ordem de leitura
A comparação da parte "Veja acontecer" sugeriu dividir a chance pelo número de páginas. A prova usa um argumento de troca, comum em problemas de ordenação.

::: teorema Ordem ótima de inspeção
Há $n$ documentos. O documento $i$ tem $c_i > 0$ páginas e contém a resposta com probabilidade $p_i$. No máximo um deles a contém. Lê-se um por vez, inteiro, até achar. O número esperado de páginas é mínimo quando os documentos são lidos em ordem decrescente de $p_i / c_i$.
:::
::: demonstracao
Tome uma ordem qualquer e dois documentos vizinhos nela, $i$ seguido de $j$. Seja $S$ o total de páginas lidas antes deles. Trocar os dois não altera o custo quando a resposta está em qualquer outro documento, nem quando não está em nenhum.

Na ordem $i, j$, as parcelas dos dois somam $p_i(S + c_i) + p_j(S + c_i + c_j)$. Na ordem $j, i$, somam $p_j(S + c_j) + p_i(S + c_j + c_i)$. A primeira menos a segunda dá

$$ p_j\,c_i - p_i\,c_j $$

Esse valor é menor ou igual a zero exatamente quando $p_i/c_i \ge p_j/c_j$. Logo, sempre que um vizinho de razão menor vem antes de outro de razão maior, trocar os dois não piora e, se as razões diferem, melhora. Um número finito de trocas leva qualquer ordem à decrescente, sem nunca aumentar o custo.
:::

O teorema diz também o que fazer com o manual grande: ele só deve vir primeiro se for muito mais provável. Um guia de 143 páginas precisa ter quase quatro vezes a chance de um de 37 para merecer a frente. A hipótese frágil é a leitura inteira. Quem usa o sumário e abre só um capítulo muda os $c_i$, e o documento grande com bom índice volta a competir.

## Quantos acordos uma coleção precisa manter
Por que coleções grandes se contradizem, mesmo escritas por gente cuidadosa? Uma parte da resposta é contagem. Com $n$ documentos que podem tratar do mesmo assunto, o número de pares a conferir é

$$ \binom{n}{2} = \frac{n(n-1)}{2} $$

Com 6 documentos fundamentais e 26 guias, são 32 documentos e **496 pares**. Cada guia novo acrescenta 32 conferências, e não uma.

A regra brasileira do art. 7º muda a conta. Se existe um texto básico, e cada complementar trata do que é seu e remete ao básico, conferem-se os complementares com o básico: 31 pares, um por documento. O esforço cresce em linha reta, e não ao quadrado. A condição é dura: dois complementares não podem tratar do mesmo ponto sem passar pelo básico. No caso da ordem das fases, três guias falaram do assunto por conta própria.

::: exemplo A conta na sua casa
Uma empresa tem 14 documentos de arquitetura: um manual, cinco políticas e oito padrões. São $14 \times 13/2 = 91$ pares. Se cada par pedisse 20 minutos de conferência, seriam 30 horas por revisão. Com o manual como texto básico e a regra "um assunto, um dono", caem para 13 pares e pouco mais de 4 horas. Os 20 minutos são inventados. A proporção não depende deles.
:::

A conta também explica por que os acervos envelhecem sem ninguém errar. Quem escreve o documento 33 lê dois ou três dos anteriores, o que é razoável, e deixa 29 ou 30 pares sem conferência.

## Quando um vocabulário comum pega
O índice com apelidos aceita que cada pessoa fale do seu jeito. Um padrão aposta no contrário: que todas passem a usar a mesma palavra. Quando vale insistir?

Pense em um grupo em que cada pessoa conversa com outras ao acaso. Usar o termo do padrão com quem também o usa rende um benefício $b$: ninguém precisa explicar. Aprender e lembrar o termo custa $c$, menor que $b$. Se uma fração $x$ do grupo já o usa, a pessoa ganha $b\,x - c$ ao adotar. Adotar compensa quando

$$ x > \frac{c}{b} $$

A fração $c/b$ é um divisor de águas. Abaixo dela, quem adotou desiste, e o termo morre. Acima, quem não adotou passa a querer, e o termo se espalha sozinho. Os dois finais, todos ou ninguém, são estáveis.

Três consequências para quem quer implantar um vocabulário:

- **Espalhar pouco e fino fracassa.** Treinar 10% de cada área, com $c/b$ de 30%, deixa todas abaixo do divisor. Treinar uma área inteira cria um lugar onde o termo já rende.
- **Baixar o custo vale tanto quanto aumentar o benefício.** O apelido ao lado do termo, no índice, reduz $c$ para quem está chegando.
- **Um termo que ninguém usa depois de um ano deu um recado.** Ou ele custa mais do que rende, ou o grupo nunca passou do divisor. Repetir o treinamento sem saber qual dos dois é repetir a aposta.

Há um indício de que o benefício é real. Na pesquisa de Nakakawa e colegas com 70 pessoas arquitetas, metade relatou o mesmo problema de comunicação: a arquitetura é explicada de modo abstrato, e as palavras usadas pelos demais não têm o mesmo sentido para todo mundo [@nakakawa2013, p. 11].

O modelo é desta aula e supõe encontros ao acaso, o que organizações não têm: as pessoas falam muito mais dentro da área. Isso reforça a primeira consequência.

## Uma contradição escondida no desenho do conteúdo
Uma estante bem arrumada não garante ideias bem arrumadas. Em 2010, Aurona Gerber, Paula Kotzé e Alta van der Merwe, na África do Sul, traduziram para lógica formal o **metamodelo de conteúdo** do TOGAF 9, o desenho que diz que tipos de coisa existem em uma arquitetura e como se ligam. Resultado: 52 conceitos, 89 propriedades e uma contradição que não se vê a olho nu [@gerber2010, p. 61-62].

O coração do problema cabe em três linhas:

- Arquitetura de negócio e arquitetura de aplicações são áreas separadas, e seus componentes não se misturam.
- "Serviço de negócio" é componente da primeira. "Serviço de sistema de informação" é componente da segunda.
- O manual diz que o serviço de sistema de informação **é um tipo** de serviço de negócio.

::: teorema O conceito vazio
Se $X$ e $Y$ são conjuntos sem elemento comum, $B \subseteq X$, $S \subseteq Y$ e $S \subseteq B$, então $S$ é vazio.
:::
::: demonstracao
Suponha que exista $s \in S$. De $S \subseteq Y$ vem $s \in Y$. De $S \subseteq B \subseteq X$ vem $s \in X$. Então $s$ está nos dois conjuntos, o que contraria a hipótese. Logo $S$ não tem elemento algum.
:::

```svg alt="Duas caixas separadas, Negócio e Aplicações, cada uma com um serviço dentro. Uma seta tracejada diz que o serviço de sistema é um tipo de serviço de negócio" legenda="Siga a seta vermelha. Se o serviço de sistema é um serviço de negócio, ele teria de estar nas duas caixas, que não têm nada em comum."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="14" width="184" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="206" y="14" width="184" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="38" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Negócio</text><text x="298" y="38" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Aplicações</text><rect x="26" y="72" width="152" height="60" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="102" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">serviço de</text><text x="102" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">negócio</text><rect x="222" y="72" width="152" height="60" rx="8" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="298" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">serviço de</text><text x="298" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">sistema</text><path d="M298 132V196H102V142" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M102 133l-7 13h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 132V196H102V142"/></circle><text x="200" y="218" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">é um tipo de</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">mas as duas áreas não se misturam</text></svg>
```

Levado ao pé da letra, o desenho proibia que existisse qualquer serviço de sistema de informação. Ninguém trabalha assim: cada equipe ignora uma das três frases sem perceber. O perigo, dizem as autoras, é que equipes diferentes ignorem frases diferentes, e seus modelos deixem de conversar [@gerber2010, p. 62]. Elas resolveram trocando "é um tipo de" por "realiza" [@gerber2010, p. 60].

O cuidado aqui é duplo. A separação entre as áreas foi lida no desenho pelas autoras, que a tornaram explícita; o manual não a afirma nesses termos. E o achado é da versão 9. Não verificamos se a 10ª edição corrigiu o ponto. O método, esse serve sempre: antes de adotar um metamodelo, escreva as três frases que ele implica sobre um mesmo objeto e veja se podem ser verdadeiras juntas.

## Onde mora cada tipo de pergunta
A tabela junta os 26 guias por pergunta. O agrupamento é nosso; os títulos, em forma curta, são da página pública [@c220].

| Se a pergunta é | Comece por | Guias da série que podem ajudar |
|---|---|---|
| Como conduzo o trabalho? | Método, Aplicação do ADM | Practitioners' Approach; Agile Sprints; Enterprise Agility; Project Management |
| O que o negócio faz e para quem? | Técnicas | Business Models; Business Capabilities; Capability Planning; Value Streams; `Organization Mapping`; Business Scenarios |
| Que informação importa? | Conteúdo | Information Mapping; Customer Master Data; Metadata; Business Intelligence |
| Quem decide, e estamos prontos? | Capacidade e governança | Leader's Guide; Maturity Models; Skills Framework; Roles and Skills |
| E risco, segurança e ambiente? | Técnicas, Governança | Risk and Security; Sustainable Information Systems |
| Posso partir de algo pronto? | Conteúdo | Digital Business Reference Model; Government Reference Model; Selecting Building Blocks; Microservices |
| E o digital? | Introdução | Digital Enterprise; Digital Technology Adoption |

São 4, 6, 4, 4, 2, 4 e 2 guias: 26 no total. Confira a lista na página antes de usar, porque ela cresce.

# quebre
## Duas partes do mesmo padrão se contradizem
O caso mais instrutivo da 10ª edição não é um assunto que falta. É um assunto que aparece várias vezes com respostas opostas. Kotusev comparou os textos e registrou o que cada um diz sobre a ordem das fases do ADM [@kotusev2023, p. 2-3]:

| Documento | O que diz, em resumo |
|---|---|
| Introdução, no conteúdo fundamental | O ADM dá um processo testado e repetível |
| Método, no conteúdo fundamental | Define uma sequência recomendada de fases e passos |
| Guia prático do ADM | Não deve ser entendido como modelo de processo |
| Guia para liderança da capacidade | Não é um modelo linear |
| Guia de agilidade | As fases não precisam seguir a sequência |

Quem abrir só o segundo documento sairá com um cronograma. Quem abrir só o quinto sairá sem nenhum. As duas pessoas dirão, com razão, que estão seguindo o TOGAF.

Kotusev trata a contradição como prova de que a edição é maquiagem. Ele é um crítico declarado, e o texto é de opinião. As citações, porém, trazem página, e qualquer pessoa com acesso pode conferi-las. Há uma explicação menos dramática e igualmente ruim para quem lê: a coleção junta textos de anos e autorias diferentes sem uma regra de precedência que a página pública mostre.

**O que fazer.** Quando dois documentos discordam, a sua organização decide e escreve: "Para a ordem das fases, seguimos o guia tal, nesta edição, por este motivo". Uma linha. O silêncio deixa a decisão com quem falar mais alto na reunião.

## Cada diretoria trouxe o seu guia
Em um terminal portuário fictício, de grãos, Evandro dirige as obras do pátio e Selma, os serviços digitais. Faltam cinco semanas para a safra. A equipe de Selma quer pôr no ar a marcação de horário dos caminhões em três. Evandro exige a arquitetura de tecnologia fechada e assinada antes de qualquer mudança que toque o pátio.

Os dois abrem a mesma coleção. Ele cita o documento do método, que traz uma sequência recomendada. Ela cita o guia de agilidade, em que as fases não precisam seguir a sequência [@kotusev2023, p. 2-3]. As duas citações existem, como a tabela acima mostrou. E os dois se viram para Iracema, a arquiteta principal, que mantém o índice: "o que o TOGAF diz?".

É uma pergunta lisonjeira. Responder faz de Iracema a juíza do pátio.

### O que cada um está protegendo
Há dois anos, uma troca no sistema da balança parou a entrada por nove horas, com 140 caminhões na estrada. Evandro atendeu o telefone naquela noite. Quando diz "fase D", quer dizer "nunca mais".

Selma recebe outro tipo de mensagem. Motoristas dormem na fila, sem banheiro, porque ninguém sabe a que horas serão chamados. Para ela, cinco semanas de documento são cinco semanas de gente no acostamento.

Nenhum dos dois quer discutir a ordem das fases. O guia entrou na conversa como munição.

### Quem escolhe o fórum, e o fórum que se escolhe
A antropologia do direito conhece a cena. Nos anos 1970, Keebet von Benda-Beckmann estudou a disputa por um viveiro de peixes em uma aldeia de Sumatra. Havia tribunais do Estado, autoridades do costume, chefias da vizinhança. As pessoas levavam o caso à instância em que esperavam ganhar. Ela notou também o movimento contrário: as instâncias usam as disputas para os próprios fins políticos. Christian Lund, ao reler o trabalho quarenta anos depois, tira a consequência: quem reconhece um direito é, no mesmo ato, reconhecido como quem pode reconhecê-lo. A autoridade cresce com os casos que recebe [@lund2021, p. 414-416].

Lemos o ensaio de Lund, e não o artigo original. Uma aldeia com vários direitos não é uma empresa com vários guias. Mas a pergunta serve para Iracema: **quem ganha se eu responder?** A equipe de arquitetura ganha. Vira o lugar aonde as diretorias vão brigar, e o próximo conflito já chega pronto, com a citação sublinhada.

### A resposta que devolveu a cadeira
"A coleção sustenta os dois. Ela não vai escolher por vocês, e eu também não vou fingir que escolheu. A pergunta é outra: se o pátio parar às dez da noite, quem atende e em quantos minutos volta ao que era?"

Selma achava que voltava em vinte minutos, e nunca tinha testado. Evandro perguntou se dava para usar uma portaria só, das quatro. Em uma hora saiu um combinado: uma portaria, à noite, com a volta ensaiada antes. E uma linha no índice, na forma que esta aula pede:

*Ordem das fases. Mudança que se desfaz em menos de 30 minutos, com a volta ensaiada: segue o guia de agilidade. Mudança que toca balança ou carregador de navio: segue a sequência do método. Motivo: o que custa caro é parar o pátio. Assinam Evandro e Selma, em 4 de março.*

Repare em quem assina. Se fosse Iracema, a regra seria uma opinião da arquitetura, e a primeira diretoria contrariada procuraria outro intérprete.

**O preço.** Três portarias ficaram sem a marcação durante a safra. Evandro aceitou um risco que preferia não ter. E Iracema abriu mão de uma autoridade que lhe ofereceram de graça. No mês seguinte, uma dúvida parecida foi resolvida sem ela, com um critério que ela acha pior.

::: exercicio Duas citações, uma briga
A área de compras cita um guia de blocos prontos para exigir um produto de mercado. A equipe de dados cita outro, da mesma coleção, para pedir um modelo próprio. Perguntam a você quem leu certo. Escreva a resposta em até cinco frases, e a linha do índice que proporia.
:::
::: solucao
Uma versão: "Os dois leram certo, e os guias não foram escritos para decidir entre vocês. Compras, o que aconteceu da última vez que fizemos em casa? Dados, o que o produto de mercado não consegue guardar? Proponho decidir pelo que custa mais a trocar depois. Escrevam a regra juntos, e eu registro". Linha: "Bloco pronto quando o dado sai inteiro em um mês; modelo próprio quando não sai. Assinam Compras e Dados".

**Correção, de 0 a 5.** Diz com honestidade que os textos permitem as duas leituras (1). Pergunta o que cada lado teme, em vez de comparar citações (2). Propõe um critério que não é o nome de um guia (1). Quem assina são as partes, e não quem mantém o índice (1). Escolher um vencedor pela data do documento, sem perguntar nada, vale no máximo 1.
:::

**Um degrau acima.** Uma principal conta as disputas que chegam com citação pronta e lê o aumento como alerta: talvez o índice tenha virado tribunal. Um presidente reconhece ali uma falta sua. Ele deu a Evandro a meta de não parar o pátio, a Selma a de acabar com a fila, e não disse qual cede quando as duas se encontram. O guia foi chamado para decidir o que a direção deixou em branco.

## Duas pesquisas independentes toparam com o mesmo muro
Kotusev poderia estar implicando. Vale procurar quem leu o texto com outro propósito e tropeçou nele.

Na Universidade Nacional da Colômbia, David Chaverra Múnera e Fernán Villa tentaram descrever as duas primeiras partes do ADM, da versão 9.2, em uma linguagem formal para métodos. Eles gostam do TOGAF, que chamam de bem documentado e difundido. Mesmo assim, registraram três obstáculos: um mesmo entregável definido em mais de um lugar, com requisitos diferentes; atividades que não dizem a qual entregável servem; e passos que ora são tarefas, ora são só informação, sem vocabulário controlado, o que abre espaço para interpretação pessoal [@munera2019, p. 5]. É um texto de trabalho, sem revisão por pares, e cobre poucas fases.

No Rio de Janeiro, Gabriel Chequer relacionou as atividades do ADM às do guia brasileiro de planejamento de TI. Ao pedir que outras pessoas fizessem a mesma ligação, obteve ligações diferentes. Ele conclui que o resultado depende bastante de quem faz e que uma terminologia comum reduziria a discrepância [@chequer2013, p. 94].

Junte os dois achados com o de Gerber, em "Linha a linha". Três equipes, em três países, com três objetivos, precisaram **decidir** o que o texto queria dizer antes de usá-lo. Isso não condena o padrão. Mostra que ler o TOGAF inclui escolher, e que escolhas não anotadas viram divergência silenciosa entre equipes.

## A medicina mostra aonde leva guia demais
Guias que se acumulam são um problema conhecido em hospitais. Em 2005, Allen e Harkins publicaram na revista The Lancet a conta de um plantão de 24 horas. Uma revisão recente a relata assim: 18 pessoas internadas, 44 diagnósticos, 3.679 páginas de diretrizes nacionais pertinentes ao cuidado imediato, perto de 122 horas de leitura [@ratnani2023]. Cada guia podia ser excelente. O conjunto era impossível de cumprir por quem tinha a pessoa à frente.

Lemos o relato da revisão, e não a carta original. A ordem de grandeza, porém, conversa com a nossa: as 1.779 páginas do TOGAF pediriam 89 horas ao mesmo tipo de ritmo, antes de somar COBIT, BIAN, ITIL e as normas do regulador.

A comparação ensina onde mora a responsabilidade. Quem publica cada guia responde pela qualidade dele. **Ninguém responde pela soma**, a menos que a organização que os adota nomeie alguém. O índice por pergunta é a versão modesta desse cargo. Uma regra útil: antes de adotar um documento novo, diga qual sai, ou por que a soma ainda cabe no tempo de quem vai usar.

## Quando um governo copia a estante e a adapta
Adotar o padrão como está é uma opção. Outra é criar uma versão própria a partir dele. Governos fizeram isso várias vezes, e o rastro ajuda a pensar.

A **África do Sul** montou uma moldura para todo o governo a partir do TOGAF 9. O artigo de Gerber e colegas, escrito no país, a apresenta como a primeira adoção formal, com adaptação, por um setor público [@gerber2010, p. 57]. O **Bahrein** criou a sua em 2012, também com base no TOGAF, alinhada a um plano econômico de longo prazo, e o estudo brasileiro que relata o caso o conta entre as adoções de sucesso [@vilela2023]. A **Índia** tem uma moldura nacional baseada no TOGAF, usada na área de cargas das ferrovias, segundo a descrição publicada pela própria editora [@casos]. O **Brasil** preparou o FACIN com referências de vários países, e, quando as autoras escreveram, as páginas dele já não abriam [@vilela2023].

Repare em quem conta cada história: pesquisadoras do país, um estudo de terceiros, a editora do padrão, autoras que procuraram e não acharam. Não temos, para nenhum dos quatro, uma medida independente de resultado. O que a comparação permite é ver o **custo permanente** da cópia. Uma versão própria ganha as palavras e as leis do lugar. Em troca, cada nova edição do original pergunta de novo: incorporamos? Quem responde precisa de cargo, orçamento e mandato. No caso brasileiro, faltou justamente a sustentação da alta administração, na leitura das autoras.

A escolha existe em escala menor. "O nosso TOGAF", em uma empresa, é uma cópia adaptada. Antes de criá-la, responda por escrito quem a revisa quando sair a próxima edição. Se a resposta for ninguém, prefira apontar para o original e anotar só as diferenças: a lista de diferenças é curta, e uma cópia inteira envelhece inteira.

## As listas são maiores que o uso
O conteúdo de arquitetura traz listas de artefatos: catálogos, matrizes e diagramas que uma equipe pode produzir. As fontes populares recomendam de 30 a 80 deles [@kotusev2019, p. 103]. O que as organizações usam de fato?

Kotusev identificou 288 artefatos em 27 organizações, perto de 10,7 em cada uma. Vinte e um eram únicos; os outros 267 couberam em 24 tipos, cada um presente em ao menos três lugares [@kotusev2019, p. 106]. A sobreposição com as listas publicadas foi pequena, e nenhum artefato em forma de matriz, entre os que a literatura comparada recomenda, foi encontrado em uso [@kotusev2019, p. 109].

Os limites estão no próprio artigo: 24 das 27 organizações são australianas, e quase todas as entrevistas foram com quem faz arquitetura, e não com quem a consome [@kotusev2019, p. 114]. Uma matriz pode ser útil em outro país ou em um setor regulado. O dado autoriza uma postura, e não uma proibição: **trate a lista como cardápio, e peça a cada item o nome de quem vai usá-lo para decidir**. A aula [aula:catalogos] continua daqui.

## O que era verdade em 2016 pode não ser em 2026
Em 2016, Kotusev apontou uma falha séria: o mapa de capacidades de negócio, muito usado na prática que ele observou, nem sequer era citado no manual de cerca de 700 páginas [@kotusev2016, p. 3]. Hoje existe um guia da série só sobre isso, em segunda versão, com 29 páginas, publicado em 2022 [@g211].

A crítica estava apoiada em um texto que mudou. Isso não a torna falsa quanto ao texto da época. Torna falsa a frase "o TOGAF não fala de capacidades", quando dita hoje. O mesmo vale na direção contrária: um elogio à versão 9 não se transfere à 10ª. A lição vai além do TOGAF: **uma afirmação sobre um documento vivo precisa da edição, ou envelhece sem avisar**.

## Até revisões sistemáticas trocam as gavetas
Em 2025, uma revisão sistemática com 116 estudos sobre arquitetura corporativa em pequenas e médias empresas concluiu que quadros como TOGAF e Zachman ajudam a alinhar TI e negócio, e que a complexidade do TOGAF pode dificultar a adoção. Ao classificar os quadros encontrados, porém, ela coloca o ITIL como a moldura de arquitetura corporativa mais usada, à frente do TOGAF [@pingilili2025].

O ITIL trata de gestão de serviços de TI. Contá-lo como moldura de arquitetura muda o resultado de qualquer tabela de "a mais usada". O engano mostra que rótulo não substitui leitura, nem em estudo com protocolo. Quando ler "tantos por cento usam a moldura Y", procure duas coisas: o que o estudo contou como moldura e o que contou como usar.

## Vinte e dois estudos de caso, e o que falta neles
Uma crítica antiga dizia que o The Open Group não oferecia exemplos documentados [@kotusev2018, p. 336]. A biblioteca listava 22 itens na categoria de estudos de caso em 26 de dezembro de 2026 [@casos]. A crítica, dita assim, também envelheceu.

Leia as descrições da primeira página da lista com o olhar da aula anterior. Um item é a tradução de um caso **fictício**, feito para ensinar uma notação. Outro apresenta a plataforma de uma empresa que vende ferramenta de arquitetura. Outro deriva de uma inscrição em prêmio da própria entidade. Vários descrevem o que foi desenhado e adotado. Nenhuma das descrições que lemos anuncia uma medida antes e outra depois [@casos].

Lemos as descrições, e não os documentos, que podem trazer mais. Mesmo assim, há um viés conhecido na origem: quem escreve um caso para a editora do método é, quase sempre, quem teve sucesso e quer contá-lo. Os casos que faltam são os que ensinariam mais, os abandonados.

```svg alt="Escada de cinco degraus, do mais largo embaixo ao mais estreito em cima: declaração, desenho, construção, medida antes e depois, comparação com quem não usou" legenda="Suba de baixo para cima. Cada degrau prova mais que o anterior. As descrições de caso que lemos param no segundo ou no terceiro."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="240" width="370" height="46" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="26" y="260" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">Alguém declara que usa</text><text x="26" y="278" font-size="15" text-anchor="start" fill="#a9b7c6">lista de empresas usuárias</text><rect x="14" y="186" width="324" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="206" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Um caso descreve o desenho</text><text x="26" y="224" font-size="15" text-anchor="start" fill="#a9b7c6">o que foi planejado</text><rect x="14" y="132" width="278" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="152" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">O desenho foi construído</text><text x="26" y="170" font-size="15" text-anchor="start" fill="#a9b7c6">o que foi entregue</text><rect x="14" y="78" width="232" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="98" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">A medida subiu depois</text><text x="26" y="116" font-size="15" text-anchor="start" fill="#a9b7c6">antes e depois</text><rect x="14" y="24" width="186" height="46" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="44" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Venceu o grupo</text><text x="26" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">sem o método</text></svg>
```

## A porta tem tranca, e ela não pesa igual para todos
O texto completo pode ser baixado para avaliação, com cadastro e licença, e há licença comercial e edição pessoal paga [@c220]. As páginas que mostram o texto do padrão pediram login quando as visitamos em 26 de dezembro de 2026.

É um modelo de negócio legítimo, e ele cria efeitos que vale enxergar. Estudantes e equipes pequenas acabam lendo resumos de terceiros, às vezes de edições antigas. Quem pesquisa cita o que consegue abrir, e esta aula é um exemplo. O idioma também filtra: o vocabulário nasce em inglês, e cada empresa que improvisa a tradução cria mais apelidos. E o mercado de cursos e certificados vive da distância entre o texto e quem precisa dele. Kotusev, com o tom que lhe é próprio, argumenta que um texto confuso vende mais explicação [@kotusev2023, p. 5].

O que dá para fazer: registrar a licença da organização em um só lugar, garantir acesso a quem mantém o índice, escrever o índice em português com o termo original ao lado e nunca copiar trechos para a intranet sem conferir a licença. Dúvida sobre direito autoral é para o jurídico.

## Um certificado prova que alguém achou as gavetas
Uma prova sobre um padrão mede, antes de tudo, se a pessoa conhece o vocabulário e a estrutura dele. É um sinal útil para uma coisa: ela consegue navegar. O sinal não alcança outras: se ela traduz uma queixa em pergunta, se decide com dado incompleto, se convence uma diretoria. Na universidade australiana estudada por Kotusev, a maioria das pessoas arquitetas tinha certificado, e a organização quase não usava o método [@kotusev2018, p. 328 e 334].

Weisman, que ensina a disciplina, compara as portas de entrada. No Canadá, quem pratica engenharia precisa de quatro ou cinco anos de universidade e quatro de experiência supervisionada. Em arquitetura corporativa, diz ele, um curso de quatro dias em um método já permite que a pessoa use o título [@weisman2019, p. 176]. Ele vê aí um problema de competência profissional. Quem estuda profissões faria uma segunda pergunta: a quem interessa que a porta seja estreita ou larga? Barreira alta protege quem contrata e também protege quem já entrou.

Exigir o certificado para contratar tem um custo escondido: exclui quem aprendeu fazendo e não pôde pagar curso e prova. Se a vaga pede navegação no padrão, um teste melhor cabe em vinte minutos: entregue uma dúvida real, a página pública, e peça o caminho.

# agora
## O índice de uma página, preenchido
Este é o modelo que a decisão da aula propõe. Os dados do Banco Alameda são fictícios; os nomes de documentos são da página pública.

| Pergunta, nas palavras da equipe | Apelidos | Onde ler | Edição | Lido como | Quem confirma |
|---|---|---|---|---|---|
| O que falta entre hoje e o alvo? | diferença, gap, buraco | ADM Techniques, análise de lacunas | 10ª | Texto | Lia |
| Quem aceita um desvio? | exceção, dispensa | Capability and Governance, conformidade | 10ª | Texto | Caio |
| Onde guardar a decisão? | ata, registro, ADR | Architecture Content, repositório | 10ª | Texto | Lia |
| Como mapear o que o banco faz? | capacidade, função | Guia Business Capabilities, versão 2 (G211) | 2022 | Página pública | Caio |
| Como calcular salários? | folha | Não achado nos títulos em 26/12/2026 | 10ª | Página pública | RH |

No rodapé, quatro linhas, tiradas das regras que o direito usa para o mesmo fim: qual é o texto básico; quem o complementa; o que deixou de valer, com nome e data; e o desempate ("quando dois documentos discordam, vale o que está anotado aqui, com o motivo"). Some a data da última revisão e a da próxima.

A última linha da tabela vale tanto quanto as outras. Ela poupa a próxima pessoa de repetir uma busca vazia, e tem data porque pode deixar de ser verdade.

**Quando não fazer um índice.** Se a equipe tem uma pergunta só, pergunte a quem sabe. Se ninguém vai mantê-lo, uma lista vencida custa mais que nenhuma. Se a organização usa outro método como referência, indexe aquele.

## Um roteiro de quarenta minutos para uma dúvida nova
1. **Escreva a queixa** com as palavras de quem a trouxe, sem corrigir. Três minutos.
2. **Colha três palavras** de três pessoas de áreas diferentes. Cinco minutos.
3. **Traduza** para um termo do padrão, usando a introdução e o glossário da sua edição. Cinco minutos.
4. **Escolha a ordem** de leitura: chance alta e poucas páginas primeiro. Dois minutos.
5. **Leia pelo sumário** e abra um capítulo. Vinte minutos. Se a pergunta mudar no caminho, como Bates mostrou que muda [@bates1989], volte ao passo 1.
6. **Anote** no índice o que achou ou não achou, com edição, lugar e data. Cinco minutos.

Os tempos são uma sugestão da aula, sem estudo que os sustente. A utilidade deles é impor um fim: passados quarenta minutos sem resposta, a dúvida vira uma pergunta para uma pessoa, e não mais leitura.

## A ficha de um guia, preenchida com o que a página dá
Antes de abrir um guia de 143 páginas, cinco minutos na ficha pública evitam a leitura errada. O exemplo usa o guia prático do ADM, código G186 [@g186]. O que vem da página está na coluna do meio; a da direita é nossa.

| Campo | O que a página informa | O que isso muda para você |
|---|---|---|
| Para quem | Para quem pratica: quem desenvolve, mantém e usa a arquitetura | Se você lidera a criação da área, o guia certo é outro, o G184 [@g184] |
| Relação com o padrão | Companheiro da moldura, para dar vida a conceitos genéricos | Leia antes o conceito no fundamental |
| Data | 29 de março de 2018 | Anterior à edição de 2022; confira o que ele cita |
| Substitui | Um guia chamado World-Class EA | Se a sua equipe tem esse, aposente-o |
| Tamanho | 143 páginas | Leia pelo sumário; não é leitura de uma tarde |

O campo mais útil costuma ser o primeiro. A ficha do G184 diz que ele foi escrito para quem lidera a criação ou a evolução da capacidade de arquitetura. São dois livros sobre o mesmo ciclo para duas pessoas diferentes, e o título sozinho não deixa isso claro.

## Exercícios
::: exercicio 1. Traduza a queixa
Para cada frase, escreva o termo do padrão e o documento por onde começar. (a) "Cada diretoria tem um nome para a mesma coisa." (b) "O projeto terminou e ninguém conferiu se ficou como desenhado." (c) "A gente sempre começa pela ferramenta." (d) "Quantas pessoas precisamos para fazer arquitetura aqui?"
:::
::: solucao
(a) Vocabulário e conceitos comuns: Introdução; para a informação em si, o guia Information Mapping. (b) Conformidade: Capacidade e Governança, e a fase G no Método. (c) Princípios e ordem das perguntas: Técnicas, em princípios, e Método, nas fases A e B. (d) Capacidade de arquitetura: Capacidade e Governança, com o guia para liderança e o de papéis e habilidades.

Mais de um caminho é aceitável. O que se avalia é a tradução: a resposta deve mostrar o termo do meio, entre a queixa e a gaveta.
:::

::: exercicio 2. Ache o erro de citação
"De acordo com o TOGAF (The Open Group), o mapa de capacidades não faz parte do padrão, que tem 692 páginas." O que falta e o que está desatualizado?
:::
::: solucao
Falta a edição, a data de consulta e o lugar. O número 692 é da versão 9.1, de 2011. A ausência do mapa de capacidades foi observada em um manual daquela geração [@kotusev2016, p. 3]. Na 10ª edição há um guia da série sobre o tema, e a página pública declara que os guias integram o padrão [@c220]. A frase mistura uma verdade antiga com um presente falso.
:::

::: exercicio 3. Conte o que não foi visto
Duas pessoas procuram, em separado, documentos da organização que falem de risco de fornecedor. Ana, da auditoria, acha 12. Rui, da TI, acha 15. Cinco aparecem nas duas listas. Quantos existem, em estimativa? O que você faria com o resultado? E se Ana e Rui fossem da mesma equipe?
:::
::: solucao
$\hat N = 12 \times 15 / 5 = 36$. Foram vistos $12 + 15 - 5 = 22$. Faltariam perto de 14.

O número diz que parar agora seria cedo. Uma terceira busca, por alguém de compras ou do jurídico, vale mais que repetir a de Ana. Se os dois fossem da mesma equipe, a repetição seria maior por terem o mesmo vocabulário, a estimativa cairia e daria falsa segurança. Nos dois casos, 36 é um alerta: com só cinco repetidos, um a mais levaria a estimativa a 30, e um a menos, a 45.
:::

::: exercicio 4. A ordem da leitura
Três documentos podem responder a uma dúvida: X, com 200 páginas e 50% de chance; Y, com 40 páginas e 20%; Z, com 30 páginas e 10%. Em que ordem lê-los? E se X tiver um sumário que reduz a leitura a 60 páginas?
:::
::: solucao
As razões são 0,0025 para X, 0,005 para Y e 0,0033 para Z. A ordem é Y, Z, X, embora X seja o mais provável. Com o sumário, X passa a 0,0083 e vai para a frente: X, Y, Z. Um bom sumário vale como corte de páginas.
:::

::: exercicio 5. A contradição na sua casa
Escolha dois documentos da sua organização que tratem do mesmo assunto. Escreva de cada um a frase mais forte que ele afirma e verifique se as duas podem ser verdadeiras juntas. Se não puderem, proponha a regra de precedência em uma linha.
:::
::: solucao
Não há resposta única. Uma boa entrega traz as duas frases com lugar e data, mostra o caso concreto em que elas se chocam (um objeto que teria de estar nos dois lados, como na demonstração do conceito vazio) e diz quem tem autoridade para decidir. "Vale o mais recente" é uma regra defensável; "vale o que cada um entender" não é regra.

Uma entrega excelente nota que "vale o mais recente" também falha quando o texto novo só acrescenta um caso especial. Foi por isso que a lei brasileira separou as duas situações [@lindb].
:::

## Uma questão de qualificação: a auditoria pede o TOGAF
O Banco Alameda, fictício, recebeu três documentos em uma semana.

- **A auditoria interna** escreve: "A política de 2017 determina aderência ao TOGAF 9.1. Solicitamos evidência de aderência em 30 dias."
- **Uma consultoria** propõe, por um valor alto, "adequação completa à 10ª edição, com os 26 guias, em 9 meses".
- **A líder de arquitetura** diz que a equipe usa quatro artefatos, não tem licença registrada e que metade das pessoas aprendeu por apostilas da versão 9.

**Pergunta.** Escreva a resposta à auditoria, a decisão sobre a proposta e o que muda na política. Defenda contra quem diria que o mais seguro é contratar tudo.

::: solucao Comentário e critérios
Uma resposta defensável, entre outras:

**À auditoria.** Dizer a verdade primeiro: a política aponta uma edição que não é a vigente, e aderência a ela não tem teste no próprio texto, porque a marcação de partes obrigatórias foi retirada na 9.1 [@kotusev2016, p. 4]. Em seguida, entregar o que pode ser verificado: os quatro artefatos, as decisões que cada um apoiou nos últimos doze meses e as lacunas. Propor que a pergunta passe a ser "que riscos esta política controla, e com que evidência?". A resposta precisa reconhecer que a auditoria tem razão em um ponto: uma política que ninguém cumpre é um problema, ainda que o alvo dela seja ruim.

**À consultoria.** Recusar o pacote. Nenhum risco foi ligado a nenhum guia, e a página pública descreve os guias como orientação para configurar o fundamental, e não como lista a cumprir [@c220]. Contraproposta possível: um trabalho curto sobre as duas perguntas que a equipe não consegue responder sozinha.

**Na política.** Trocar "aderência ao TOGAF 9.1" por regras próprias, com palavra marcada, dono, data e referência à edição como **fonte**, e não como obrigação. Regularizar a licença. Prever revisão.

**Contra o "mais seguro é contratar tudo".** Nove meses de adequação produzem documentos e adiam a pergunta sobre riscos. Se um regulador ou contrato exigir nominalmente a moldura, o cálculo muda, e o jurídico precisa ler a exigência. O enunciado não informa isso, e a boa resposta pergunta.

| Critério | Insuficiente | Bom | Excelente |
|---|---|---|---|
| Honestidade | Promete aderência | Admite a lacuna | Admite e mostra por que o teste não existe |
| Uso das fontes | "O TOGAF exige" | Cita edição | Distingue o que leu do que ouviu |
| Decisão | Aceita ou recusa sem motivo | Recusa com motivo | Diz o que faria aceitar |
| Pessoas | Culpa quem estudou por apostila | Prevê acesso | Prevê acesso, tempo e apelidos no índice |
:::

## Um projeto de pesquisa que cabe em um mestrado
**Pergunta.** Com um índice por pergunta e apelidos, as pessoas acham o documento certo mais vezes, e em menos tempo, do que com o sumário oficial?

**Método.** Experimento com sorteio: 40 a 60 participantes, dois grupos, dez perguntas reais colhidas em equipes que não participam. Um grupo usa os títulos e sumários. O outro usa o índice. Cada pessoa indica documento e capítulo.

**Dado.** Acerto conforme gabarito feito por duas pessoas independentes, tempo e a confiança que a pessoa declara. O cruzamento entre confiança e acerto testa se quem erra percebe que errou.

**Ameaças.** Quem escreve os apelidos não pode conhecer as perguntas, ou o resultado se repete por construção, como na comparação da parte "Veja acontecer". Estudantes não são arquitetas em exercício. O acesso ao texto depende de licença, que precisa ser obtida antes.

**Um primeiro passo sem experimento.** Repetir a tarefa de Chequer com mais pessoas e medir a concordância entre elas. Ele viu a divergência e deixou a hipótese para um trabalho futuro [@chequer2013, p. 94]. Um número para essa concordância já seria contribuição.

# lembrar
## O que está em debate
**Dividir ajudou?** A editora diz que a estrutura modular simplifica a navegação [@lancamento2022]. Kotusev responde que o texto ficou três vezes maior e mais difícil de entender [@kotusev2023, p. 3-4]. Ninguém, em nossa busca, mediu. As duas afirmações podem ser verdadeiras para pessoas diferentes: quem chega com uma pergunta ganha com guias curtos, e quem quer formar uma visão do conjunto perde.

**As áreas são a melhor divisão?** Weisman observa que o método mistura área de interesse e nível de detalhe, e que por isso temas novos ou transversais, como segurança, criam dificuldade [@weisman2019, p. 220]. A existência de um guia separado para risco e segurança pode ser lida como remendo ou como solução. Uma coleção organizada por **decisão**, e não por área, é uma alternativa que não encontramos testada.

**Selecionar é trair o padrão?** Há pesquisa brasileira que seleciona sem pedir licença. Araújo, em uma dissertação na UFPE, montou reuniões de planejamento de TI em uma organização pública federal com painéis e notas adesivas, e levou do TOGAF 9.1 um conjunto de perguntas agrupadas em quatro domínios, com nomes adaptados: governança, negócio, sistemas e dados, infraestrutura [@araujo2020, p. 70-74]. O relato fala em agilidade para construir os artefatos e em mais engajamento da equipe. Ele próprio limita o achado: uma organização pública, em planos operacional e tático [@araujo2020, p. 89]. O trabalho mostra o padrão usado como fonte de perguntas. É o uso que esta aula defende, e é também o que torna difícil dizer, no fim, o que era TOGAF.

**Quem deve consolidar?** O direito põe a tarefa em lei e a entrega a poderes definidos. Na medicina, cada sociedade publica o seu guia, e a soma cai sobre quem atende. Em arquitetura, a editora cuida da sua coleção, e a soma com os outros quadros fica com a sua organização. A pergunta que divide opiniões é se convém um padrão único que absorva os outros ou vários padrões pequenos com regras claras de encontro. O primeiro reduz contradições e concentra poder em quem o edita. O segundo distribui poder e cobra trabalho de costura.

::: aberto Três perguntas e como atacá-las
**1. Quanto as partes da 10ª edição se contradizem?** Método: extrair as afirmações sobre um mesmo tema, como a ordem das fases, dos seis documentos e dos guias, com duas pessoas codificando em separado. Dado: o texto licenciado. Ameaça: frases fora de contexto parecem mais opostas do que são. Gerber e colegas mostraram que a lógica formal acha conflitos que a leitura não vê [@gerber2010, p. 62].

**2. Assistentes de inteligência artificial resolvem o problema da gaveta?** Em dezembro de 2026, a própria editora vendia por assinatura um assistente para consultar seus padrões [@biblioteca]. Eles podem traduzir a queixa em termo melhor que um índice. Podem também responder com segurança a partir da edição errada. Método: as mesmas dez perguntas, com conferência da edição e do lugar citados. **O que mudaria nossa conclusão:** acerto alto com citação verificável.

**3. O certificado prevê desempenho?** Método: acompanhar pessoas com e sem ele em tarefas reais avaliadas às cegas. Ameaça: quem se certifica difere em experiência, renda e apoio da empresa. Sem medir isso, o efeito do certificado se confunde com o de quem pôde obtê-lo.
:::

## O que nenhum documento da coleção pode responder
Achar o guia certo resolve menos do que parece. Quatro perguntas ficam sempre do lado de fora, em qualquer edição:

- **O que é mais importante para nós este ano?** O padrão pode ensinar a priorizar. Ele não sabe que o banco perdeu clientes no último trimestre.
- **Que risco aceitamos?** A técnica de risco organiza a conversa. O apetite é decisão de quem responde por ela.
- **O que a nossa lei exige?** Um texto escrito para o mundo não conhece o Banco Central, a ANPD nem o contrato que a sua empresa assinou.
- **Quem vai fazer, e com que tempo?** O padrão fala de papéis. As pessoas têm agenda, férias e outras prioridades.

Quando uma equipe procura essas respostas no TOGAF, a busca falha por um motivo que nenhum índice conserta: a pergunta é de decisão, e não de consulta. Reconhecer a diferença cedo poupa a leitura e devolve a pergunta a quem deve respondê-la.

## O que levar para a próxima conversa
Uma coleção de quase duas mil páginas não se lê: consulta-se. O trabalho difícil fica antes da estante, na tradução da queixa em termo, e depois dela, em dizer com honestidade o que se leu, em qual edição e o que não se achou.

Três hábitos resumem a aula. Escreva a pergunta antes de abrir o documento. Anote edição e forma de leitura em toda citação. E, quando não achar, registre "não achado aqui, nesta data", e nunca "não existe".

A próxima parada é [aula:iteracao], que usa um desses documentos por dentro. Depois, [aula:tailoring] ensina a cortar.
