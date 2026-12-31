# ideia
## Rastrear é seguir a vida de um pedido, e a vida começa antes da tarefa
Em 1994, Orlena Gotel e Anthony Finkelstein, do Imperial College, quiseram saber por que a rastreabilidade continuava a ser um problema na indústria depois de tantas ferramentas. Ouviram mais de cem profissionais durante um ano, com cinco grupos de conversa, dois questionários e observação de oficinas [@gotel1994, p. 1]. A definição que propuseram é a mais usada até hoje: rastreabilidade é a capacidade de descrever e seguir a vida de um requisito, para a frente e para trás, da origem até o uso e pelas revisões que vierem depois [@gotel1994, p. 4].

A palavra que faz diferença é *origem*. Eles separaram duas metades. A primeira vai da necessidade até o texto do requisito. A segunda vai desse texto até o software e a entrega. E descobriram que a maior parte dos problemas atribuídos à falta de rastreio estava na primeira metade, enquanto as ferramentas cuidavam da segunda [@gotel1994, p. 4].

Leve isso para a loja de material de construção. O número `LOJA-12` no commit leva você até a tarefa. Ele resolve a segunda metade. Se a tarefa diz "um frete por pedido" e nada mais, a viagem acaba ali, no meio. Quem reclamou? Foi uma cliente que pagou dois fretes por duas caixas, ou foi alguém do financeiro que achou a regra feia? As duas origens levam a testes diferentes, a exceções diferentes e a uma resposta diferente para "podemos voltar atrás?".

::: definicao Mudança rastreável para uma pergunta
Pense em um conjunto de registros (reclamações, tarefas, commits, revisões, versões) e em **elos com nome** entre eles: "pede", "implementa", "conferiu", "contém". Uma mudança é rastreável para uma pergunta $q$ quando existe um caminho de elos **corretos** que sai do registro em que a pergunta nasce e chega ao registro em que a resposta está escrita.
:::

A definição é da aula e tem três consequências. Rastreabilidade não é uma qualidade absoluta: a mesma mudança pode ser rastreável para "em que versão entrou?" e opaca para "por que foi feita?". Um elo errado conta contra, e não a favor. E o caminho precisa terminar em uma resposta: chegar a uma tarefa vazia é chegar a lugar nenhum.

A preocupação com a origem não era nova. A norma do IEEE para especificações, de 1984, já pedia as duas coisas: que a origem de cada requisito fosse clara e que ele pudesse ser referido nos documentos seguintes [@gotel1994, p. 3-4]. O que o estudo acrescentou foi um diagnóstico. A segunda metade da frase tinha virado ferramenta. A primeira tinha virado intenção.

## Quatro jeitos de definir levam a quatro sistemas diferentes
Gotel e Finkelstein notaram que as pessoas entrevistadas usavam a mesma palavra para coisas distintas. As definições vinham de quatro pontos de partida [@gotel1994, p. 2].

| Ponto de partida | A definição soa como | O sistema que nasce dela |
|---|---|---|
| Propósito | "Provar que entregamos o que foi combinado" | Relatório para quem cobra |
| Solução | "Ligar um registro ao outro por relações" | Banco de elos |
| Informação | "Unir funções, dados e requisitos" | Catálogo grande, difícil de manter |
| Direção | "Ir da entrada de uma fase à saída da outra" | Corrente em um sentido só |

Quando duas pessoas da mesma reunião partem de linhas diferentes, uma compra a ferramenta e a outra continua com o problema. Antes de escolher o meio, peça a pergunta: "que dúvida nós queremos responder em cinco minutos e hoje levamos um dia?".

A engenharia de alimentos passou pela mesma confusão. Petter Olsen e Melania Borit revisaram 101 artigos sobre rastreio de alimentos e mostraram que não havia consenso sobre o termo, e que todas as definições mais citadas tinham fraquezas [@olsen2013]. Duas áreas que mal se citam tropeçaram na mesma pedra. A leitura desta aula é que o tropeço é da ideia, e não do setor: "seguir" sem dizer o quê, até onde e para quem fica sempre incompleto.

## O tamanho da coisa rastreada é uma decisão, e o Brasil já mudou de lado
A lei brasileira de rastreio de medicamentos é um caso público dessa escolha. Ela criou um sistema nacional em 2009 e foi reescrita duas vezes. Cada versão rastreia uma coisa de tamanho diferente.

| Ano | O que a lei manda seguir | Quem guarda |
|---|---|---|
| 2009 | Fabricante, fornecedor, comprador, produto, transporte, paciente, receita e profissional que prescreveu | Sistema nacional coordenado pela vigilância sanitária |
| 2016 | Cada embalagem, com número de série único, além de registro, lote e validade | Banco de dados central do governo federal; cada elo da cadeia transmite |
| 2022 | O lote, com quantidades e destinatários das remessas | O detentor do registro mantém o próprio mapa de distribuição |

A tabela resume os artigos 3º a 5º da Lei 11.903 na redação original, na de 2016 e na atual [@lei11903; @lei14338]. A versão de 2022 revogou o número de série e o banco central, e pôs no lugar o mapa por lote.

Não julgue rápido. Seguir a caixa responde a "esta caixa, na mão desta pessoa, é verdadeira?". Seguir o lote responde a "para quem foi o lote com defeito?". A segunda pergunta é a de um recolhimento, e custa muito menos. A primeira é a de uma falsificação, e deixou de ter resposta no desenho da lei. A lei não explica a troca, e esta aula não vai adivinhar o motivo. O que ela mostra é que **o grão do rastro decide quais perguntas morrem**.

No software a escolha é a mesma. Rastrear por versão ("a 2.4 traz o frete novo") é seguir o lote. Rastrear por commit é seguir a caixa. Rastrear por linha é seguir o comprimido. Cada passo para baixo responde a mais perguntas e cobra mais trabalho de todos, todos os dias.

```svg alt="Três faixas que encolhem de cima para baixo: lote ou versão, caixa ou commit, linha de código, com uma seta que diz mais respostas e mais trabalho" legenda="Cada faixa é um tamanho de coisa rastreada, com a pergunta que ela responde. Descer a seta responde a mais perguntas e custa mais por dia."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="20" y="20" width="360" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="46" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Lote, ou versão</text><text x="34" y="68" font-size="15" fill="#e6edf3" text-anchor="start">para quem foi a 2.4?</text><rect x="20" y="102" width="280" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="128" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Caixa, ou commit</text><text x="34" y="150" font-size="15" fill="#e6edf3" text-anchor="start">que pedido trouxe isto?</text><rect x="20" y="184" width="200" height="62" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="34" y="210" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">Linha de código</text><text x="34" y="232" font-size="15" fill="#e6edf3" text-anchor="start">por que ela existe?</text><text x="236" y="206" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">mais respostas,</text><text x="236" y="226" font-size="15" fill="#a9b7c6" text-anchor="start">mais trabalho</text><path d="M380 100V246" stroke="#facc15" stroke-width="2.5"/><path d="M380 254l-6 -11h12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M380 100V246"/></circle><text x="200" y="286" font-size="15" fill="#e6edf3" text-anchor="middle">Escolha pelo tamanho da sua pergunta.</text></svg>
```

## O direito penal rastreia a passagem de mão em mão
Desde 2020, nosso Código de Processo Penal define a **cadeia de custódia**: os procedimentos que mantêm e documentam a história cronológica de um vestígio, para rastrear a posse e o manuseio dele, do reconhecimento até o descarte. A lei enumera dez etapas, do reconhecimento ao descarte [@cpp158, art. 158-A e 158-B].

Duas escolhas dessa lei fazem falta no software. A primeira: ela descreve o **recebimento** como um ato próprio, com quem entregou, quem recebeu, código de rastreamento e assinatura. O perigo mora na troca de mãos, e a lei põe o registro ali. A segunda: a cadeia começa no reconhecimento, quando alguém percebe que aquilo pode importar, e não quando o objeto chega ao laboratório. É a metade de cima de Gotel e Finkelstein, dita por juristas.

Há uma diferença que a analogia não pode apagar. Na perícia, o vestígio já existe e deve ficar intocado. No software, a coisa rastreada é feita para mudar. Por isso o rastro de uma mudança precisa de um verbo, e o de uma prova precisa de um lacre.

## Cinco vizinhos que respondem a outras perguntas
| Nome | Pergunta que responde | Na loja |
|---|---|---|
| Rastreabilidade | Que necessidade levou a esta mudança, e onde ela foi parar? | Da linha do frete até a cliente que pagou duas vezes |
| Proveniência | Este arquivo veio mesmo daquele código, montado por aquele processo? | O pacote 2.4 saiu do commit `d4e`; veja [aula:sbom] e [aula:deondeveio] |
| Trilha de auditoria | Quem fez o quê, e quando, no sistema em uso? | Nara estornou um frete às 14h10 |
| Registro de decisão | Que alternativas existiam e por que esta? | Cobrar por pedido e não por peso; veja [aula:adr] |
| Linhagem de dados | De que tabela veio este número? | O total de fretes do painel; veja [aula:catalogo] |

As fronteiras importam porque uma costuma ser vendida no lugar da outra. Um histórico do Git perfeito dá autoria e data de cada linha, e nenhuma necessidade. Uma trilha de auditoria impecável prova quem apertou o botão, e não explica por que o botão existe. O caminho que sobe do objetivo da organização até a tecnologia, passando por capacidades e processos, é assunto de [aula:archirastreio].

## A rastreabilidade tem usuários fracos e fortes, e a diferença é de intenção
Balasubramaniam Ramesh e Matthias Jarke estudaram 26 organizações de desenvolvimento com grupos de conversa e entrevistas. Encontraram uma faixa larga de práticas, com dois extremos bem distintos, que chamaram de usuários de ponta baixa e de ponta alta, e montaram modelos de referência com os tipos de elo mais importantes para cada um [@ramesh2001].

O que se pode tirar dali para um time pequeno é uma escolha consciente. A ponta baixa liga tarefa e commit, o bastante para dizer que nada foi esquecido. A ponta alta registra também o motivo, a alternativa recusada e quem depende. Esta segunda descrição é uma leitura da aula, feita a partir dos tipos de elo, já que do artigo lemos o resumo. A ponta alta em tudo é cara. A ponta alta em nada deixa o time sem memória onde ela mais falta. A parte sobre o que acontece passo a passo mostra como escolher onde subir.

# imagine
## O que a etiqueta da mala ensina e o que ela esconde
**Onde acerta.** O mesmo número está em dois lugares, no bilhete e na mala. O elo é barato no balcão e caríssimo depois, no galpão das malas perdidas. É a economia do número no commit.

**Onde engana.** No aeroporto, uma pessoa põe a etiqueta e o processo inteiro para se ela faltar. A mala sem etiqueta não embarca, ou embarca como exceção que alguém nota. No repositório, o commit sem número passa em silêncio. Quem esquece não sente nada, e a conta chega meses depois, para outra pessoa.

**O que esconde.** A etiqueta diz de quem é a mala, e não diz o que há dentro nem por que a pessoa viajou. Há malas com roupas de três pessoas, e a etiqueta só tem um nome. E o número pode estar trocado: uma etiqueta errada manda a mala para outra cidade com toda a confiança. Esses três defeitos, o motivo ausente, a mudança misturada e o elo falso, ocupam o resto da aula.

# preveja
## "Sessenta por cento ligados" muda quando você pergunta de quem é a média
A previsão da primeira passada tinha quatro commits. Michael Rath e colegas contaram dezenas de milhares, em seis projetos abertos que já tinham o costume de citar a tarefa. A média de commits ligados foi de 60% [@rath2018, p. 1]. Quantos commits, então, estavam sem elo? A resposta tentadora é 40%.

Use os números da tabela do próprio artigo [@rath2018, p. 3]. A tabela abaixo traz os commits com elo e sem elo, e a última coluna é conta da aula.

| Projeto | Commits com elo | Sem elo | Parte ligada |
|---|---|---|---|
| Derby | 3.182 | 553 | 85% |
| Drools | 1.892 | 2.947 | 39% |
| Groovy | 3.465 | 4.740 | 42% |
| Infinispan | 2.989 | 1.479 | 67% |
| Maven | 1.164 | 3.614 | 24% |
| Pig | 1.681 | 64 | 96% |
| **Todos juntos** | 14.373 | 13.397 | **52%** |

Há duas médias possíveis, e as duas cabem no papel. Some as seis porcentagens e divida por seis: $(85 + 39 + 42 + 67 + 24 + 96)/6 = 353/6$, ou **59%**. Agora some os commits: $14{.}373 / (14{.}373 + 13{.}397) = 14{.}373/27{.}770$, ou **52%**.

A média dos seis projetos dá 59%, que o artigo arredonda para 60%. Juntando todos os commits, a parte ligada cai para 52%, e o próprio texto diz, páginas adiante, que cerca de 48% não tinham elo [@rath2018, p. 3]. As duas contas estão certas. A primeira dá o mesmo peso a cada projeto. A segunda dá o mesmo peso a cada commit, e os projetos com mais commits, como o Groovy, citavam menos.

O número que decide é o terceiro: a distância entre 24% e 96%. Seis projetos com o mesmo tipo de ferramenta e um costume parecido, e resultados quatro vezes diferentes. Quem promete "nossa ferramenta dá 60% de rastreio" está descrevendo um grupo, e não prevendo o seu time.

## O elo que falta não falta ao acaso
A segunda previsão comum é que os commits sem tarefa são uma amostra qualquer dos outros. Adrian Bachmann e colegas testaram isso do jeito mais trabalhoso possível. Um desenvolvedor do núcleo do servidor web Apache examinou um por um os 493 commits de seis semanas e disse o que cada um era [@bachmann2010, p. 2-3].

- Dos 82 commits que corrigiam defeitos, 39 tinham relação com o sistema de defeitos: 47,6%. Outros 13 tinham conversa na lista de e-mails, e 17 não tinham registro em lugar nenhum [@bachmann2010, p. 6].
- Os defeitos que ele considerava **mais importantes** eram justamente os discutidos na lista de e-mails, e não no sistema [@bachmann2010, p. 6].
- As pessoas ligavam de modos diferentes. Entre as que mais corrigiam, uma ligou 10 de 15 correções, outra 11 de 19, outra 2 de 9. A diferença entre pessoas teve valor p perto de 0,002 [@bachmann2010, p. 8].
- Todas as correções sem elo mexiam em um arquivo só. É um sinal, e não uma prova: a amostra é pequena, e o texto avisa que as explicações além da diferença entre pessoas são sugestivas [@bachmann2010, p. 8].

A consequência é prática. A lista de tarefas ligadas mostra um retrato torto: as mudanças grandes, de pessoas cuidadosas, em assuntos que cabiam no sistema. A emergência resolvida por mensagem às onze da noite fica de fora. Se você usa a fração ligada para dizer "conhecemos 75% do que foi ao ar", a frase correta é "conhecemos bem um tipo de mudança, e quase nada de outro".

::: limite O que esse estudo permite dizer
Um projeto, seis semanas, uma pessoa classificando. As autorias dizem que o ideal seria mais gente anotando e medindo a concordância [@bachmann2010, p. 8]. O estudo prova que o viés **existe** ali. O tamanho dele no seu time só se descobre olhando o seu time.
:::

## Prevemos mal quanto vamos precisar do motivo
"Se eu precisar, pergunto." Amy Ko, Robert DeLine e Gina Venolia acompanharam o trabalho de 17 pessoas que desenvolviam software na Microsoft e anotaram 334 buscas de informação. A pergunta "por que este código foi feito assim?" ficou sem resposta em 44% das vezes, a segunda pior taxa da lista, e uma dessas buscas chegou a 21 minutos [@ko2007, p. 8]. Colegas eram a fonte mais usada, em 83 das 334 buscas, e havia trabalho parado porque a pessoa que sabia não estava [@ko2007, p. 8].

Uma das pessoas observadas descreveu o motivo com precisão: nas longas reuniões de desenho todo mundo fala, chega-se a um consenso, e o que nunca vai para o documento é por que se decidiu aquilo [@ko2007, p. 6]. O elo do commit para a tarefa não teria salvado essa pessoa. A tarefa também não tinha o motivo.

Repare no limite: 11 das 17 equipes estavam em fase de corrigir defeitos, o que puxa certas perguntas para cima [@ko2007, p. 8]. E era 2007, em uma empresa só. A ordem de grandeza ajuda; a porcentagem exata, não.

# rodar
## A volta depende de todos os elos ao mesmo tempo
A folha da primeira passada mede um elo. A pergunta real atravessa quatro. Para ir do defeito na versão até a cliente que pediu, é preciso que a versão saiba os commits, que o commit saiba a tarefa e que a tarefa saiba a necessidade. Se um falta, a volta para ali.

Suponha que cada elo exista em uma fração $p_i$ das mudanças. Que fração das mudanças tem o caminho inteiro? Quase todo mundo responde com a média. A resposta certa é uma faixa.

::: teorema Limites do caminho inteiro
Seja $p_i$ a fração das mudanças em que o elo $i$ existe, com $i = 1, \dots, k$, e $P$ a fração em que existem todos. Então
$$ \max\Bigl(0,\ 1 - \sum_{i=1}^{k} (1 - p_i)\Bigr) \le P \le \min_i p_i $$
sem nenhuma suposição sobre como as faltas se combinam.
:::

::: demonstracao
**Teto.** As mudanças com todos os elos estão entre as que têm o elo $i$. Logo $P \le p_i$ para cada $i$, e portanto $P \le \min_i p_i$.

**Piso.** Uma mudança fica de fora quando lhe falta algum elo. A fração das que não têm o elo $i$ é $1 - p_i$. A fração das que não têm pelo menos um é, no máximo, a soma dessas frações, que é o caso em que nenhuma mudança perde dois elos. Logo $1 - P \le \sum_i (1 - p_i)$, e $P \ge 1 - \sum_i (1 - p_i)$. Uma fração também nunca é negativa.
:::

São os limites de Fréchet, conhecidos na probabilidade. Aplique a um time com números inventados, na segunda coluna da tabela.

| Elo | Parte das mudanças em que existe | Caminho inteiro se só este elo subir a 99% |
|---|---|---|
| Necessidade e tarefa | 80% | 83% |
| Tarefa e commit | 90% | 74% |
| Commit e revisão | 95% | 70% |
| Commit e versão | 98% | 68% |

Com os números como estão, faça três contas.

1. **Pior caso.** Some o que falta em cada elo: $20 + 10 + 5 + 2 = 37$. Se nenhuma falta coincidir, sobram $100 - 37 = 63$, ou 63%.
2. **Faltas independentes.** Multiplique: $0{,}80 \times 0{,}90 \times 0{,}95 \times 0{,}98 = 0{,}67$, ou 67%.
3. **Melhor caso.** O elo mais fraco manda: 80%.

A última coluna repete a segunda conta, com 0,99 no lugar de um dos quatro números.

Nenhum elo tem menos de 80%, a média passa de 90%, e o caminho inteiro existe em algo entre 63% e 80% das mudanças. A última coluna mostra onde investir: melhorar o elo mais fraco, entre necessidade e tarefa, leva a 83%. Melhorar o que já é bom quase não muda nada. É o mesmo raciocínio do ponto que limita o todo, de [aula:restricao].

As faltas costumam andar juntas, como o estudo do Apache mostrou: a correção de emergência não tem tarefa, nem revisão, nem necessidade escrita. Isso empurra o resultado para perto do teto, que é uma boa notícia para a fração e má notícia para você. As mudanças que perdem tudo são as mesmas que mais serão investigadas.

```svg alt="Quatro barras azuis de 80, 90, 95 e 98 por cento e, embaixo, uma faixa amarela de 63 a 80 por cento com uma marca em 67" legenda="As barras azuis são os elos, um a um. A faixa amarela é o caminho inteiro, do pior ao melhor caso. A marca mostra o valor se as faltas forem independentes. Números inventados."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="160" y="39" font-size="15" fill="#e6edf3" text-anchor="end">pedido e tarefa</text><rect x="170" y="20" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="20" width="160.0" height="26" rx="5" fill="#6aaeff"/><text x="322.0" y="39" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">80%</text><text x="160" y="75" font-size="15" fill="#e6edf3" text-anchor="end">tarefa e commit</text><rect x="170" y="56" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="56" width="180.0" height="26" rx="5" fill="#6aaeff"/><text x="342.0" y="75" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">90%</text><text x="160" y="111" font-size="15" fill="#e6edf3" text-anchor="end">commit e revisão</text><rect x="170" y="92" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="92" width="190.0" height="26" rx="5" fill="#6aaeff"/><text x="352.0" y="111" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">95%</text><text x="160" y="147" font-size="15" fill="#e6edf3" text-anchor="end">commit e versão</text><rect x="170" y="128" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="128" width="196.0" height="26" rx="5" fill="#6aaeff"/><text x="358.0" y="147" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">98%</text><text x="160" y="205" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">caminho todo</text><rect x="170" y="186" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="296.0" y="186" width="34.0" height="26" fill="#facc15"/><path d="M304.0 182V216" stroke="#fb8b8b" stroke-width="3"/><text x="290.0" y="205" font-size="15" fill="#facc15" text-anchor="end">63%</text><text x="336.0" y="205" font-size="15" fill="#facc15" text-anchor="start">80%</text><text x="304.0" y="234" font-size="15" fill="#fb8b8b" text-anchor="middle">67%</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">A faixa amarela nunca passa do pior elo.</text></svg>
```

## Quando escrever o elo se paga
Escrever custa um pouco, sempre. Procurar custa muito, às vezes. Chame de $c$ o tempo para escrever e conferir o elo, de $S$ o tempo economizado quando alguém precisa dele e de $q$ a chance de alguém precisar. O elo se paga quando $q \cdot S > c$, ou seja, quando $q > c / S$.

::: exemplo Trinta segundos contra quarenta e cinco minutos
Os números são inventados. Escrever o número e reler a tarefa leva 30 segundos. Reconstruir o motivo sem o elo leva 45 minutos, que são 2.700 segundos. O ponto de equilíbrio é $30 / 2700 \approx 1{,}1\%$. Se mais de uma mudança em 90 for investigada um dia, o elo compensa.

Agora mude o tipo de elo. Ligar cada linha a um requisito, à mão, leva 20 minutos, e economiza os mesmos 45. O equilíbrio sobe para 44%. Quase nenhuma mudança é investigada com essa frequência.
:::

A conta explica por que o elo da primeira passada vale para quase tudo e a matriz completa não vale para quase nada. Ela também diz onde subir: em dinheiro, segurança, dado pessoal e regra de lei, $q$ e $S$ são maiores. Matthias Heindl e Stefan Biffl testaram essa ideia em um estudo de caso, ajustando o detalhe do rastreio ao valor, ao risco e à instabilidade de cada requisito. O esforço ficou em torno de 35% do rastreio completo, e os requisitos mais arriscados ou instáveis mereceram mais detalhe [@heindl2005]. É um caso só. Ele mostra que dá para gastar um terço, e não que o resto era inútil.

Duas parcelas ficam fora da fórmula e pesam de verdade. O elo **errado** tem custo negativo: manda a investigação para o lugar errado com confiança. E $S$ cresce com o tempo, porque a pessoa que sabia muda de time. Uma conta feita na semana da entrega sempre subestima o elo.

## Quem escreve não é quem lê
Se a conta fecha para a organização, por que o elo falta? Porque ela não fecha para a pessoa. Quem escreve paga $c$ hoje. Quem economiza $S$ é outra pessoa, daqui a oito meses.

Gotel e Finkelstein descreveram esse conflito entre quem estabelece o rastro e quem o usa. Quem está em posição de registrar vê uma tarefa opcional, de baixa prioridade, com desequilíbrio entre o trabalho e o benefício. Quem precisa do registro não consegue dizer de antemão tudo o que vai querer. E avisam que a tecnologia sozinha não resolve, porque o problema é social [@gotel1994, p. 4-5].

A economia chama isso de externalidade: o benefício escapa de quem paga. Há três saídas conhecidas, e cada uma tem um preço.

1. **Baixar o custo até ele sumir.** A ferramenta cria o ramo já com o número da tarefa, e o elo nasce como subproduto do trabalho. É a saída mais robusta. O preço é que o elo automático herda o erro: ramo criado na tarefa errada, elo errado em todos os commits.
2. **Devolver o benefício a quem escreve.** O mesmo elo monta as notas da versão, fecha a tarefa sozinho e poupa a pergunta "em que pé está?". Vlad Stirbu e Tommi Mikkonen seguiram esse caminho em software médico: acrescentaram rastreio ao GitHub para que a equipe trabalhasse como sempre e a documentação exigida saísse do próprio processo [@stirbu2021, p. 1-2]. É uma proposta com protótipo, e não uma medição de efeito.
3. **Obrigar.** Uma verificação recusa a entrega sem número. Funciona no mesmo dia e tem um efeito previsível: aparece a tarefa "diversos", com 212 commits ligados e nenhuma informação. Obrigue a existência só do que você também confere na qualidade.

O levantamento mais direto sobre o assunto é o de Marcela Ruiz, Jin Yang Hu e Fabiano Dalpiaz, com 55 respostas e 14 entrevistas. O custo aparece como freio, e ainda assim quem respondeu acredita que o benefício esperado é maior. O rastreio é feito à mão na maior parte dos casos, e ninguém espera que a automação substitua as pessoas [@ruiz2023]. São percepções de quem aceitou responder sobre rastreio, provavelmente gente que já se importa.

## Quanto o rastro ajuda a achar a mudança culpada
Um defeito apareceu entre a versão 2.3, que funcionava, e a 2.4, que falha. Entre elas há $n$ commits. Se você tem um teste que mostra a falha, dá para testar o commit do meio, descartar metade e repetir. O Git faz isso com `git bisect` [@gitbisect]. O número de testes é, no máximo, o logaritmo de $n$ na base 2, arredondado para cima.

| Commits entre as versões | Testes | Linhas a ler no fim, com 6.400 linhas mudadas |
|---|---|---|
| 64 pequenos | 6 | cerca de 100 |
| 8 médios | 3 | cerca de 800 |
| 1 só, tudo junto | 0 | 6.400 |

Juntar tudo em um commit economiza seis testes automáticos e cobra a leitura de 6.300 linhas a mais. A conta usa números inventados e commits do mesmo tamanho. O sentido dela não depende disso: a busca custa pouco em cada nível, e o tamanho do último degrau é o tamanho do seu commit.

E quando não há teste que reproduza a falha? Existe uma família de programas, chamada SZZ, que olha as linhas consertadas e volta na história para ver quem as escreveu por último. Giovanni Rosa e colegas compararam versões dela com casos em que a própria pessoa tinha escrito, no conserto, qual commit criou o defeito. A versão mais precisa acertou 66% do que apontou. A que mais achou recuperou 72% dos culpados, e só 9% do que ela apontava estava certo [@rosa2021, p. 8]. Compare com o custo de escrever "corrige um erro do commit `a1f`" no dia do conserto.

## O elo some na passagem, e ninguém apagou nada
Há uma perda que não depende de esquecimento. Muitos times juntam os commits de um ramo em um só antes de levá-los para a linha principal, com `git merge --squash`. A história fica curta e limpa. Veja o que acontece com um elo bem escrito. O exemplo usa um **trailer**, uma linha final no formato `chave: valor` que o Git sabe ler [@gittrailers].

| Onde | Mensagem do commit | Linha final | O elo existe? |
|---|---|---|---|
| No ramo de trabalho | "Cobra um frete por pedido" | `Tarefa: LOJA-12` | Sim |
| Na linha principal, depois da junção | "Ajustes do frete" | Nenhuma | **Não** |

Fizemos essa junção em um repositório de teste, e o Git devolveu exatamente isso: `LOJA-12` no ramo e um campo vazio na linha principal.

No ramo o elo existe. Na linha principal, que é de onde a versão sai, ele sumiu. Quem escreveu o commit fez tudo certo. A mensagem que vale é a última, escrita por quem juntou, e ela diz "Ajustes do frete". Se o ramo for apagado depois, como é costume, some também o original.

O aprendizado é geral: **confira o elo no ponto em que a versão nasce, e não no ponto em que a pessoa trabalha**. A conferência da primeira passada precisa olhar a linha principal. E a mensagem da junção é a mensagem que vai durar.

# linhas
## Cinco elos, cada um com um jeito próprio de falhar
O desenho da primeira passada mostra cinco registros. Entre eles há elos que falham por motivos diferentes, e por isso pedem remédios diferentes.

| Elo | O que ele prova | Como falha em silêncio | Quem percebe primeiro |
|---|---|---|---|
| Necessidade e tarefa | Que alguém precisava disto | A tarefa descreve a solução, e o pedido original ficou em uma conversa | Quem precisa decidir se pode desfazer |
| Tarefa e commit | Que esta mudança serviu a esta tarefa | Número trocado, tarefa "diversos", mudança de carona | Quem investiga o defeito |
| Commit e revisão | Que outra pessoa leu | Aprovação sem leitura, ou mudança feita depois da aprovação | Quase ninguém |
| Commit e versão | Que isto foi ao ar | Pacote montado fora do processo, etiqueta movida | Quem tenta reproduzir o defeito |
| Versão e uso | Que a necessidade foi atendida | Ninguém volta para olhar | A cliente, que continua pagando dois fretes |

**O primeiro elo pede conversa.** Nenhuma ferramenta escreve por que a cliente reclamou. A tarefa ganha uma linha de origem: quem, quando, com que palavras, e onde está a conversa. O modelo completo de tarefa é de [aula:ticket].

**O segundo pede hábito e verificação.** É o da aula.

**O terceiro pede regra de repositório.** A versão 1.2 da especificação SLSA, criada por consenso da indústria para a segurança da cadeia de software, tem uma trilha só para a guarda do código-fonte, com quatro níveis. No nível 2, a história do ramo é contínua e não pode ser reescrita, e o sistema emite atestados de quando a mudança foi feita, por quem e com que controles. No nível 4, duas pessoas de confiança revisam toda mudança em ramos protegidos [@slsa]. O texto define níveis de confiança. Não afirma que quem os alcança tem menos defeitos.

**O quarto pede máquina.** O processo que monta o pacote grava nele o identificador do commit. É o assunto de [aula:deondeveio], e a prova criptográfica é de [aula:sbom].

**O quinto pede uma data.** A tarefa fecha quando alguém verifica que os fretes duplicados acabaram, e não quando a mudança entra. Esse elo é o único que mostra se o trabalho serviu para alguma coisa, e é o que menos aparece nas ferramentas.

## Uma mensagem que sobrevive ao sistema de tarefas
O elo é um ponteiro, e ponteiro aponta para algo que pode sumir. Empresas trocam de sistema de tarefas. Quando trocam, `LOJA-12` vira um número sem dono.

Yingchen Tian e colegas estudaram o que faz uma boa mensagem de commit em cinco projetos Java abertos. A expectativa mais comum, em artigos, guias e entre 30 pessoas experientes consultadas, é que a mensagem diga **o que** mudou e **por quê**. Classificaram à mão 1.597 mensagens, e cerca de 44% precisavam melhorar. A falta mais comum era o motivo [@tian2022, p. 4 e 6].

O mesmo texto registra uma discordância que atinge esta aula em cheio. Uma escola diz que o link para a tarefa é o melhor jeito de dar o motivo, porque leva à discussão inteira. Outra diz que links envelhecem e, quando quebram, levam o motivo embora. O estudo adotou a primeira visão e contou link como motivo [@tian2022, p. 4]. Ou seja: os 44% seriam mais se a outra escola estivesse medindo.

Não é preciso escolher. Ponha o motivo em uma frase e o número em uma linha própria:

```
Cobra um frete por pedido, e não por caixa

Pedidos com duas caixas pagavam o frete em dobro.
A regra por peso ficou para a LOJA-19.

Tarefa: LOJA-12
Reverte-com: desligar "frete_unico"
```

A primeira linha diz o que mudou. A segunda parte sobrevive à troca de sistema. A última é para máquinas e pessoas com pressa. A chave `Reverte-com` é uma ideia desta aula: em uma emergência, a informação mais procurada é como voltar atrás. O jeito geral de escrever a mensagem é de [aula:mensagem].

## O nome do elo diz o que você pode concluir dele
"Ligado a" é um elo fraco. Quem encontra `LOJA-12` em um commit não sabe se ele cumpre a tarefa, corrige um erro dela, prepara o terreno ou desfaz tudo. Quatro nomes resolvem quase todos os casos:

- **Implementa.** A tarefa pode fechar quando este commit for ao ar.
- **Corrige.** Existe um commit anterior com defeito, e a mensagem diz qual.
- **Prepara.** Não muda nada para quem usa. Fechar a tarefa aqui seria mentira.
- **Reverte.** A necessidade voltou a ficar sem atendimento, e a tarefa reabre.

O quarto é o mais esquecido e o mais perigoso. Um relatório que conta elos vê o commit original e o que o desfez, soma dois e conclui que a tarefa está muito bem atendida.

## O Linux usa elos com nome, e ainda perde a conversa
O núcleo do Linux é mantido por uma comunidade espalhada pelo mundo, sem sistema único de tarefas. As regras de contribuição mostram outra solução para o mesmo problema. Cada mudança começa descrevendo o **problema**. Uma correção leva a linha `Fixes:`, com o identificador do commit que criou o defeito e o título dele. `Link:` aponta para a discussão. `Reported-by:` dá crédito a quem avisou, e vem acompanhada de `Closes:` com o endereço do aviso [@kernelpatches].

Três detalhes valem copiar.

- O título vai junto com o identificador. Se o identificador falhar, o texto ainda identifica o commit.
- A regra pede o link **e** uma explicação que se entenda sem recursos externos. É a saída que propusemos acima para a briga entre as duas escolas.
- Para citar uma pessoa em quase todas essas linhas é preciso ter a permissão dela [@kernelpatches]. O rastro também tem etiqueta.

E ainda assim a conversa se perde. Ralf Ramsauer, Daniel Lohmann e Wolfgang Mauerer estudaram o que acontece antes da entrada no repositório. As versões de uma mudança circulam por e-mail, são criticadas e refeitas, e na integração a ligação entre a mensagem e o commit desaparece. Eles a reconstruíram por semelhança de conteúdo, com resultado alto na comparação com um gabarito feito à mão [@ramsauer2019, p. 1-3 e 10]. O motivo do trabalho interessa a qualquer setor regulado: sem essa ligação, não há como mostrar que um processo aberto cumpre o que uma norma de segurança exige [@ramsauer2019, p. 1].

É o squash da parte anterior em escala planetária. O que se perde é o mesmo: não a mudança, e sim o caminho até ela.

## Quem lida com vidas também escolhe onde parar
Seria de esperar que a agência espacial americana exigisse tudo de todos. A regra de engenharia de software da NASA pede rastreio nos dois sentidos e varia a exigência com a **classe** do sistema [@nasaswe052].

| Elo exigido nos dois sentidos | Classes A, B e C | Classe D | Classe F |
|---|---|---|---|
| Requisito de nível maior e requisito de software | sim | não | sim |
| Requisito e perigo do sistema | sim | sim | não |
| Requisito e desenho | sim | não | não |
| Desenho e código | sim | não | não |
| Requisito e verificação | sim | sim | sim |
| Requisito e falha encontrada | sim | sim | sim |

Leia as duas últimas linhas. O que ninguém dispensa é ligar o pedido ao teste e o pedido à falha. O que cai primeiro é a ligação com o software. A ordem é quase a inversa da que as ferramentas de repositório oferecem, porque nelas o elo com o commit é o mais barato. Barato e necessário são perguntas diferentes.

## Um commit para três tarefas desfaz o elo
O elo supõe que a mudança tem um assunto. Kim Herzig e Andreas Zeller classificaram à mão mais de sete mil mudanças em cinco projetos Java e chamaram de **emaranhadas** as que juntavam assuntos. Até 15% das correções de defeito eram assim. Parece pouco. O efeito é maior que a causa: ao levar em conta os emaranhados, eles calcularam que pelo menos 16,6% dos arquivos, em média, estavam associados a defeitos com os quais não tinham relação [@herzig2013, p. 1].

Nove anos depois, um grupo grande liderado por Steffen Herbold olhou linha por linha, com quatro pessoas votando em cada uma. Nos commits de correção, estimaram que só de 17% a 32% das linhas mudadas consertavam o defeito. O resto era teste, documentação, arrumação. Contando só as linhas que vão ao ar, a parte sobe para 66% a 87% [@herbold2022, p. 5].

Os dois estudos servem a uma conclusão modesta: "esta linha foi mudada no commit da LOJA-12" e "esta linha existe por causa da LOJA-12" são frases diferentes. A segunda exige commits com um assunto só. Mudança de carona vai em um commit próprio, mesmo que pequeno, e o jeito de separar está em [aula:commit].

## O elo pode morar no código, e aí ele grita quando quebra
Até aqui o elo mora na mensagem. Há uma escola que o quer dentro do programa. O caminho mais comum é o teste: `test_frete_unico_por_pedido` liga a necessidade a uma prova que roda. Se alguém desfizer a regra, o teste falha e diz o nome dela. É o elo que a NASA não dispensa em nenhuma das classes da tabela.

Uma proposta de 2026 vai mais longe. Thorsten Schlathölter sugere gerar, a partir da lista de requisitos, um nome no próprio código para cada um. Funções e testes citam esse nome. Quando o requisito é retirado, o programa que ainda o cita deixa de compilar [@schlatholter2026, p. 1-2]. O elo velho vira erro na tela, e não surpresa na auditoria. É uma proposta de uma pessoa, ilustrada com um exemplo, sem avaliação em uso; o texto serve pela ideia.

| Onde o elo mora | Quando quebra | Preço |
|---|---|---|
| Em uma planilha à parte | Em silêncio | Alguém atualiza as duas pontas |
| Na mensagem do commit | Não muda mais; vale como história | O que ela aponta pode sumir |
| No nome de um teste | O teste falha | Só cobre o que se consegue testar |
| No código, gerado do requisito | Não compila | Prende o software ao sistema de requisitos |

As linhas não competem. A mensagem conta por que a mudança **foi feita**. O teste diz se a necessidade **continua atendida**. Quem tem só a mensagem não percebe que a regra foi desfeita em outra tarefa. Quem tem só o teste não sabe a quem perguntar se ele ainda faz sentido.

## Quatro medidas, e a que falta em quase todo painel
A fração ligada é a primeira medida, e é a mais fácil de enganar. Um conjunto honesto tem quatro.

1. **Completude.** Das mudanças que foram ao ar, quantas têm elo? É a conta da primeira passada.
2. **Correção.** Dos elos que existem, quantos apontam para o lugar certo? Exige que uma pessoa leia uma amostra.
3. **Alcance.** Em quantas mudanças o caminho vai do uso até a necessidade, sem parar no meio?
4. **Tempo de resposta.** Com um defeito de verdade na mão, em quantos minutos alguém chega ao pedido original?

A segunda costuma faltar porque dá trabalho. Dá menos do que parece, se a amostra for escolhida por sorteio.

::: teorema Regra do três
Se você confere $n$ elos sorteados e não encontra nenhum errado, pode afirmar, com 95% de confiança, que a fração de elos errados é menor que cerca de $3/n$.
:::

::: demonstracao
Se a fração errada for $e$, a chance de sortear $n$ elos e não achar nenhum errado é $(1 - e)^n$, com muitos elos no total. Procuramos o maior $e$ que ainda deixa essa chance em 5%: $(1 - e)^n = 0{,}05$. Tirando o logaritmo, $n \ln(1 - e) = \ln 0{,}05 \approx -3{,}00$. Para $e$ pequeno, $\ln(1 - e) \approx -e$, e portanto $e \approx 3/n$.
:::

Trinta elos conferidos sem erro garantem menos de 10% de erro; pela conta exata, 9,5%. Cem garantem menos de 3%. Se aparecer um erro nos trinta, o limite sobe para perto de 15%. Trinta elos são uma hora de trabalho para duas pessoas, uma vez por trimestre. Sorteie de verdade: conferir os trinta mais recentes mede a memória de quem ainda se lembra.

## Escrito, no ar, em efeito: três fatos, e cada um pede a sua prova
O caminho até aqui para na versão. Quem gerencia recebe uma pergunta que fica depois dela: "isto já vale para alguém?". São três fatos, e a palavra "pronto" cobre os três.

- **Escrito.** A mudança entrou na linha principal. Prova: o commit.
- **No ar.** A versão que a contém está publicada. Prova: a lista do que cada servidor está rodando.
- **Em efeito.** Alguém que usa já recebe o comportamento novo. Prova: olhar o que a pessoa vê, em cada lugar.

```svg alt="Três luzes em série: escrito, no ar e em efeito. Entre a segunda e a terceira há uma chave aberta, e a terceira está apagada" legenda="Leia da esquerda para a direita. Embaixo de cada luz está onde olhar para saber se ela acendeu. A chave aberta segura a terceira."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A terceira luz tem um interruptor próprio</text><path d="M98 92H136" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M144 92l-10 -6v12z" fill="#a9b7c6"/><path d="M208 92H238" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M282 92H292" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290 92H294" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 92l-10 -6v12z" fill="#a9b7c6"/><path d="M238 92L272 72" fill="none" stroke="#facc15" stroke-width="4"/><circle cx="238" cy="92" r="5" fill="#facc15"/><circle cx="282" cy="92" r="5" fill="#facc15"/><text x="260" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">chave</text><circle cx="66" cy="92" r="32" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(50 76) scale(1.33)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 12a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M7 8a4 4 0 0 0 4 4h4" /></g><text x="66" y="148" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">escrito</text><text x="66" y="178" font-size="15" fill="#a9b7c6" text-anchor="middle">prova:</text><text x="66" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">o commit</text><circle cx="176" cy="92" r="32" fill="#2f2447" stroke="#c084fc" stroke-width="3"/><g transform="translate(160 76) scale(1.33)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="176" y="148" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">no ar</text><text x="176" y="178" font-size="15" fill="#a9b7c6" text-anchor="middle">prova:</text><text x="176" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">a versão</text><circle cx="334" cy="92" r="32" fill="#17202c" stroke="#34d399" stroke-width="3" stroke-dasharray="6 5"/><g transform="translate(318 76) scale(1.33)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="334" y="148" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">em efeito</text><text x="334" y="178" font-size="15" fill="#a9b7c6" text-anchor="middle">prova:</text><text x="334" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">a tela</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M98 92H144M208 92H238"/></circle><text x="200" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">Desligada a chave, as duas primeiras acendem</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">e ninguém recebeu nada.</text></svg>
```

Entre o segundo e o terceiro costuma haver uma **chave**: a mudança vai ao ar desligada, e alguém a liga depois, por loja, por região ou por grupo. É uma boa técnica, e abre um buraco no rastro, porque ligar a chave não cria commit nenhum. Rezvan Mahdavi-Hezaveh e colegas reuniram práticas de uso dessas chaves em textos da indústria e em um questionário com gente de 38 empresas. Registrar para que a chave serve, definir o valor padrão e anotar cada mudança nela estão entre as práticas mais vistas [@mahdavi2019, p. 1]. O estudo diz o que as pessoas fazem, e não quanto isso ajuda.

Na prática da autora, os três fatos são conferidos por três caminhos diferentes, e cada um aceita três respostas: **sim, não e não consegui ver**. A terceira é a que mais protege. Se a tela de publicação não abriu, "não consegui ver" manda alguém olhar de novo; "sim" encerra o assunto com um palpite. O preço é uma resposta mais feia na reunião. Com um ambiente só e nenhuma chave, os dois últimos fatos são um, e a distinção vira enfeite. O vocabulário do "pronto" para uma equipe está em [aula:dod].

Mais uma armadilha mora na publicação. Publicar leva **tudo o que já entrou**, e não só a sua mudança. Antes de pedir que algo vá ao ar, leia a lista do que vai junto e de quem é.

## Duas listas e um terceiro estado: o que ninguém decidiu
Uma conferência com uma lista só, a dos commits com tarefa, trata todo o resto como falha. Aí nasce a tarefa "diversos". Com duas listas, a conversa muda.

```svg alt="Vinte mudanças caem em três cestos: 14 têm elo, 4 foram dispensadas com motivo e 2 ninguém decidiu" legenda="O cesto amarelo é o único que pede uma pessoa hoje. Com uma lista só, os dois últimos cestos seriam a mesma falha."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Vinte mudanças, e só duas pedem conversa</text><rect x="150" y="40" width="100" height="34" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="62" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">20</text><path d="M200 74V90H68" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M200 90H332" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M68 90V100" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M68 108l-6 -10h12z" fill="#a9b7c6"/><path d="M8 112H128L116 232H20Z" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(56 120) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 15l6 -6" /><path d="M11 6l.463 -.536a5 5 0 0 1 7.071 7.072l-.534 .464" /><path d="M13 18l-.397 .534a5.068 5.068 0 0 1 -7.127 0a4.972 4.972 0 0 1 0 -7.071l.524 -.463" /></g><rect x="30" y="152" width="12" height="12" rx="3" fill="#34d399"/><rect x="46" y="152" width="12" height="12" rx="3" fill="#34d399"/><rect x="62" y="152" width="12" height="12" rx="3" fill="#34d399"/><rect x="78" y="152" width="12" height="12" rx="3" fill="#34d399"/><rect x="94" y="152" width="12" height="12" rx="3" fill="#34d399"/><rect x="30" y="168" width="12" height="12" rx="3" fill="#34d399"/><rect x="46" y="168" width="12" height="12" rx="3" fill="#34d399"/><rect x="62" y="168" width="12" height="12" rx="3" fill="#34d399"/><rect x="78" y="168" width="12" height="12" rx="3" fill="#34d399"/><rect x="94" y="168" width="12" height="12" rx="3" fill="#34d399"/><rect x="30" y="184" width="12" height="12" rx="3" fill="#34d399"/><rect x="46" y="184" width="12" height="12" rx="3" fill="#34d399"/><rect x="62" y="184" width="12" height="12" rx="3" fill="#34d399"/><rect x="78" y="184" width="12" height="12" rx="3" fill="#34d399"/><text x="68" y="224" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">14</text><text x="68" y="254" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">tem elo</text><text x="68" y="296" font-size="14" fill="#e6edf3" text-anchor="middle">segue</text><path d="M200 90V100" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M200 108l-6 -10h12z" fill="#a9b7c6"/><path d="M140 112H260L248 232H152Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><g transform="translate(188 120) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v2.172a2 2 0 0 1 -.586 1.414l-4.414 4.414v7l-6 2v-8.5l-4.48 -4.928a2 2 0 0 1 -.52 -1.345v-2.227" /></g><rect x="162" y="152" width="12" height="12" rx="3" fill="#a9b7c6"/><rect x="178" y="152" width="12" height="12" rx="3" fill="#a9b7c6"/><rect x="194" y="152" width="12" height="12" rx="3" fill="#a9b7c6"/><rect x="210" y="152" width="12" height="12" rx="3" fill="#a9b7c6"/><text x="200" y="224" font-size="18" fill="#a9b7c6" text-anchor="middle" font-weight="700">4</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">dispensada</text><text x="200" y="296" font-size="14" fill="#e6edf3" text-anchor="middle">segue, com</text><text x="200" y="314" font-size="14" fill="#e6edf3" text-anchor="middle">o motivo</text><path d="M332 90V100" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M332 108l-6 -10h12z" fill="#a9b7c6"/><path d="M272 112H392L380 232H284Z" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><g transform="translate(320 120) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><rect x="294" y="152" width="12" height="12" rx="3" fill="#facc15"/><rect x="310" y="152" width="12" height="12" rx="3" fill="#facc15"/><text x="332" y="224" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">2</text><text x="332" y="254" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">ninguém</text><text x="332" y="274" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">decidiu</text><text x="332" y="296" font-size="14" fill="#e6edf3" text-anchor="middle">avisa hoje;</text><text x="332" y="314" font-size="14" fill="#e6edf3" text-anchor="middle">barra se é dinheiro</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 74V90H332V108"/></circle></svg>
```

Na prática da autora, a primeira lista é a das mudanças que **têm** elo. A segunda é a das **dispensadas de propósito**, com o motivo: digitação, formatação, versão de uma peça de fora. O que não está em nenhuma das duas é **novo**: ninguém decidiu ainda. A conferência deixa passar, avisa com o nome da mudança, e alguém escolhe a lista no mesmo dia.

Funciona porque separa escolha de descuido. Sem a segunda lista, "não tem elo" pode ser qualquer um dos dois. O preço é manter mais uma lista e recusar a tentação de jogar tudo na dispensa: se ela passa de um quarto das mudanças, a regra está larga. Onde a mudança mexe em dinheiro, acesso ou dado de gente, não use o modo que avisa. Ali o terceiro estado barra.

Combine também o que quer dizer **não veio nada**. Uma semana sem mudança em um sistema pode ser calma, pode ser trabalho fora do repositório e pode ser a conferência que não rodou. Peça que a conferência grave uma linha ao terminar, mesmo com zero. Sem essa linha, o zero não vale.

## O que esta mudança tornou falso em outro lugar?
O rastro costuma olhar para trás, até o pedido. Falta um olhar para os lados. Quando um prazo muda de sete para dez dias, o cartaz, o e-mail de aviso e o roteiro do atendimento continuam dizendo sete. Ninguém vê uma frase velha na lista de linhas alteradas, porque ela não foi alterada.

```svg alt="No centro, a mudança de 7 para 10 dias. Em volta, cinco lugares que ainda dizem 7: e-mail, cartaz, robô, balcão e nome da opção" legenda="O centro é o que aparece na revisão. As caixas amarelas não foram alteradas, e por isso ninguém as vê ali."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A mudança é uma linha; as frases falsas, cinco</text><circle cx="200" cy="164" r="56" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.9"/><circle cx="200" cy="164" r="88" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.6"/><circle cx="200" cy="164" r="120" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.35"/><circle cx="200" cy="164" r="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="200" y="160" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">7 → 10</text><text x="200" y="180" font-size="15" fill="#a9b7c6" text-anchor="middle">dias</text><rect x="12.0" y="48" width="100" height="58" rx="8" fill="#221d0c" stroke="#facc15" stroke-width="2"/><g transform="translate(50 52) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="62" y="97" font-size="15" fill="#e6edf3" text-anchor="middle">e-mail</text><rect x="288.0" y="48" width="100" height="58" rx="8" fill="#221d0c" stroke="#facc15" stroke-width="2"/><g transform="translate(326 52) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="338" y="97" font-size="15" fill="#e6edf3" text-anchor="middle">cartaz</text><rect x="4.0" y="146" width="100" height="58" rx="8" fill="#221d0c" stroke="#facc15" stroke-width="2"/><g transform="translate(42 150) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="54" y="195" font-size="15" fill="#e6edf3" text-anchor="middle">robô</text><rect x="296.0" y="146" width="100" height="58" rx="8" fill="#221d0c" stroke="#facc15" stroke-width="2"/><g transform="translate(334 150) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="346" y="195" font-size="15" fill="#e6edf3" text-anchor="middle">balcão</text><rect x="125.0" y="256" width="150" height="58" rx="8" fill="#221d0c" stroke="#facc15" stroke-width="2"/><g transform="translate(188 260) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="200" y="305" font-size="15" fill="#e6edf3" text-anchor="middle">nome da opção</text><circle class="move" cx="200" cy="164" r="40" fill="none" stroke="#facc15" stroke-width="2.5"><animate attributeName="r" values="40;122" dur="5s" begin="0s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0" dur="5s" begin="0s" repeatCount="indefinite"/></circle><circle class="move" cx="200" cy="164" r="40" fill="none" stroke="#facc15" stroke-width="2.5"><animate attributeName="r" values="40;122" dur="5s" begin="2.5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0" dur="5s" begin="2.5s" repeatCount="indefinite"/></circle><text x="200" y="340" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Todas ainda dizem sete.</text></svg>
```

Na prática da autora, cada mudança de regra leva uma pergunta antes e outra depois de construir: **que frase, em que lugar, esta mudança desmente?** Procura-se em documento, texto de tela, nome de opção, mensagem automática, cartaz e fala de quem atende. Cada achado vira parte da mesma tarefa, com dono.

O porquê: a pessoa atendida vive no lugar em que as duas versões se encontram. E o próximo assistente de IA lerá a frase velha como verdade. O preço é meia hora por mudança de regra e a descoberta de textos que ninguém sabe de quem são. Texto que é registro histórico fica como estava, com a data. Mudança que não altera o que alguém vê ou decide dispensa a pergunta.

## A entrega diz também o que ficou de fora
Um rastro completo mostra o que entrou. Daqui a um ano, alguém procurará o que **não** entrou, e a ausência parecerá defeito. "Por que o relatório não separa as lojas franqueadas?" Ninguém lembra que foi escolha.

Na prática da autora, toda entrega que fecha um pedido leva uma folha curta com quatro partes do mesmo tamanho: o que entrou; **o que não entrou, e por quê**; o que ninguém conseguiu confirmar, e quem pode; o que ainda depende de outra pessoa. A segunda parte cita a tarefa em que o assunto continua, ou diz que ele morreu e quem decidiu.

Funciona porque a escolha é barata de escrever no dia e impossível de reconstruir depois. O preço é político: a lista do que ficou de fora é a primeira coisa que alguém vai ler em voz alta. Mostre-a a quem pediu antes da reunião. Correção de um dia não precisa de folha. E ela nunca leva senha nem endereço interno: diga por qual canal passaram.

**Em uma frase:** siga a mudança até quem usa, e olhe para os lados no caminho.

# quebre
## O elo com número válido pode ser o mais enganoso
Na primeira passada, o padrão largo demais produziu um erro visível: `UTF-8` anotado como tarefa. Os erros caros são os silenciosos. O artigo de Rath e colegas abre com um exemplo real: em 2012, no projeto Groovy, alguém escreveu `GROVY-5082`, sem um dos "O". A busca pelo número correto nunca encontra esse commit [@rath2018, p. 2]. É uma falta que parece normal. O oposto também existe e é pior: digitar `LOJA-21` no lugar de `LOJA-12`, quando as duas tarefas existem. A conferência automática aceita, a revisão passa, e a mudança do frete vira parte da história do cadastro de clientes.

| Defeito | A conferência automática vê? | O que mostra que ele existe |
|---|---|---|
| Sem número | Sim | A contagem da primeira passada |
| Número que não existe | Sim | A consulta à lista de tarefas |
| Número que existe e é o errado | Não | Leitura de uma amostra |
| Número certo, tarefa sem motivo | Não | Tentar responder "por quê?" |
| Número certo, mudança com dois assuntos | Quase nunca | Ler o commit |
| Elo certo no ramo, perdido na junção | Só se olhar a linha principal | Conferir na hora da versão |

A conferência automática cobre duas das seis linhas. Isso não o torna inútil. Torna perigosa a frase "o rastreio está em 98%".

## Um avião em que a conversa sabia e o registro não
Em 5 de janeiro de 2024, um Boeing 737-9 da Alaska Airlines perdeu em voo o painel que fecha uma saída não usada da fuselagem. Sete passageiros e uma pessoa da tripulação tiveram ferimentos leves. A agência americana de segurança nos transportes, o NTSB, publicou a investigação em 2025 [@ntsb2025, p. i]. O relatório é, entre outras coisas, um estudo de rastreabilidade.

A história começa quatro meses antes, na fábrica. Uma inspeção achou cinco rebites com defeito ao lado do painel. Para trocá-los, era preciso abrir o painel, e para abri-lo era preciso retirar quatro parafusos. A regra da empresa dizia que mexer em uma instalação já aprovada exige um **registro de remoção**. O registro cancela a aprovação anterior, lista os passos para restaurar a peça e pede novas assinaturas [@ntsb2025, p. 43-45].

O registro nunca foi criado [@ntsb2025, p. 46]. O painel foi fechado sem os parafusos, e nenhuma inspeção do fechamento aconteceu [@ntsb2025, p. xi].

O que torna o caso precioso é o outro canal. A fábrica tinha uma ferramenta de comunicação, separada do sistema de registros, em que as equipes pediam ajuda umas às outras. As mensagens dali **não eram registros de produção** [@ntsb2025, p. 44]. E a conversa sabia de tudo.

- No dia 17 de setembro, uma mensagem diz que será preciso abrir ou remover a porta. Outra, no mesmo dia, avisa que, se houver remoção, ela precisa ser escrita antes [@ntsb2025, p. 47-48].
- No dia 18, uma mensagem informa que a porta está sendo aberta [@ntsb2025, p. 48].
- No dia 19, funcionários trocam textos sobre a remontagem do interior. Uma foto mostra o painel fechado, com três dos quatro pontos visíveis e sem parafuso em nenhum deles [@ntsb2025, p. 50-51].
- No dia 20, a inspetora dá a assinatura final. Ela contou que a assinatura não envolvia olhar o avião, e sim verificar no sistema que todos os passos do conserto dos rebites estavam assinados [@ntsb2025, p. 53].

```svg alt="Linha do tempo com duas colunas. Na do registro, nada em 17, 18 e 19 de setembro e tudo assinado no dia 20. Na da conversa, três avisos sobre a porta e os parafusos" legenda="Leia de cima para baixo. À direita, o que as pessoas diziam. À esquerda, o que o sistema oficial tinha sobre a abertura do painel. As frases são resumos do relatório."
<svg viewBox="0 0 400 380" font-family="system-ui"><rect width="400" height="380" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">o registro</text><text x="384" y="30" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">a conversa</text><path d="M200 44V318" stroke="#475569" stroke-width="2"/><rect x="174" y="62" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">17/9</text><rect x="14" y="50" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nada</text><rect x="236" y="50" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">se remover, tem</text><text x="311" y="93" font-size="15" fill="#a9b7c6" text-anchor="middle">de escrever antes</text><rect x="174" y="132" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">18/9</text><rect x="14" y="120" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="153" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nada</text><rect x="236" y="120" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="143" font-size="15" fill="#e6edf3" text-anchor="middle">a porta está</text><text x="311" y="163" font-size="15" fill="#a9b7c6" text-anchor="middle">sendo aberta</text><rect x="174" y="202" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">19/9</text><rect x="14" y="190" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="223" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nada</text><rect x="236" y="190" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">foto do painel</text><text x="311" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">sem parafusos</text><rect x="174" y="272" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="292" font-size="15" fill="#e6edf3" text-anchor="middle">20/9</text><rect x="14" y="260" width="150" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="283" font-size="15" fill="#e6edf3" text-anchor="middle">tudo assinado,</text><text x="89" y="303" font-size="15" fill="#a9b7c6" text-anchor="middle">tudo completo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M200 44V318"/></circle><text x="200" y="346" font-size="15" fill="#e6edf3" text-anchor="middle">O registro só confere o que foi aberto nele.</text><text x="200" y="368" font-size="15" fill="#a9b7c6" text-anchor="middle">Datas de setembro de 2023.</text></svg>
```

Leia a última linha outra vez. A inspetora fez o que o processo pedia, e conferiu a completude dos elos. Todos os elos que existiam estavam certos. **Faltava um que ninguém sabia que devia existir**, e um sistema de registros não acusa a falta do que nunca foi aberto. Quem investigou não conseguiu descobrir quem abriu o painel nem quem o fechou, mesmo com e-mails, mensagens, fotografias, cartões de ponto e entrevistas [@ntsb2025, p. 46 e 50-52].

Por que o registro faltou? O relatório não para em um descuido individual. Abrir aquele painel era raro. A pessoa mais experiente nisso estava de folga nos dois dias, e a chefia, segundo o relato de uma liderança da equipe, pediu a quem nunca tinha feito aquilo [@ntsb2025, p. 49-50]. A instrução sobre quando criar o registro era complexa e já aparecia em 16 questões de conformidade com a autoridade de aviação [@ntsb2025, p. 63]. A causa provável apontada é a falha da empresa em dar treino, orientação e supervisão suficientes para que as pessoas cumprissem o processo de remoção [@ntsb2025, p. xii].

::: exemplo A mesma cena em um time de software
A tarefa era corrigir o arredondamento do frete. Para testar, alguém desligou no servidor a verificação de estoque. Está na conversa do time, às 16h20: "desliguei a verificação, religo depois". A correção entra com número, revisão e versão, tudo verde. A verificação continua desligada. Nenhum elo está errado. Falta o registro de uma mudança que não passou pelo repositório.
:::

A lição para o time tem uma frase: **o trabalho preparatório também é mudança**. Se para fazer A foi preciso desfazer B, B ganha o seu registro na hora, com quem restaura. E a última verificação olha a coisa, e não só a papelada da coisa.

## Sem saber o que está no ar, o conserto piora o estrago
O elo entre commit e versão parece o mais entediante da corrente. A corretora Knight Capital mostra o que ele vale. Em 2012, um programa novo foi instalado em sete dos oito servidores. No oitavo ficou o antigo, e um código abandonado voltou a funcionar. Não havia procedimento escrito para a instalação, nem segunda pessoa para conferir, e ninguém percebeu [@sec2013, p. 6 e 8]. Outra aula conta o defeito do sinalizador reaproveitado, em [aula:explicito]. Aqui interessa o que veio depois.

Com as ordens erradas saindo aos milhões, a equipe agiu: retirou o programa **novo** dos sete servidores em que ele estava certo. Os sete passaram a fazer o mesmo que o oitavo, e o problema se multiplicou [@sec2013, p. 8]. O prejuízo passou de 460 milhões de dólares [@sec2013, p. 6]. Antes da abertura do mercado, um sistema interno já tinha enviado 97 mensagens automáticas citando o erro. Elas não tinham sido feitas para servir de alerta, e em geral ninguém as lia [@sec2013, p. 6-7]. Outra vez, a conversa sabia.

Voltar atrás supõe saber de onde se veio e onde se está. Uma lista de oito linhas, "servidor, versão, commit", respondia à pergunta que faltava: qual deles é diferente dos outros? A ordem do regulador não diz que uma lista assim teria evitado a perda, e esta é uma leitura da aula. O que ela documenta é a falta do procedimento e o efeito de agir às cegas.

## O que a pesquisa sustenta sobre o benefício
A primeira passada cita o melhor resultado disponível: 71 pessoas, 24% mais rápidas e 50% mais acertos com os elos [@mader2014]. Vale saber o que ele aguenta. Foi experimento em laboratório, com dois sistemas e tarefas de manutenção, e os elos dados às pessoas existiam e estavam corretos. Ele mede o valor de **usar** bons elos. Não mede o custo de mantê-los, nem o que acontece quando um em cada dez está errado.

O segundo pilar vem de projetos reais. Patrick Rempel e Patrick Mäder mediram a completude do rastreio em 24 projetos abertos médios e grandes e a compararam com a taxa de defeitos, em uma regressão de Poisson com vários níveis. Em três das quatro atividades estudadas, mais completude veio com menos defeitos. O resumo conclui que a completude diminui a taxa esperada [@rempel2017].

"Diminui" é mais do que o desenho do estudo entrega. Os projetos não foram sorteados para rastrear mais ou menos. Um time com tempo, revisão atenta e pouca rotatividade tende a ligar mais **e** a errar menos. A regressão tira do caminho as diferenças que foram medidas, e a calma de um time raramente é medida. Trate o resultado como uma associação consistente com o benefício, vinda de um estudo cuidadoso.

O retrato do conjunto está no mapeamento de Fangchao Tian e colegas, com 63 estudos de 2000 a 2020. Em 51 deles, 81%, o rastreio não tinha sido avaliado em ambiente industrial. Só dois relatavam adoção e medida em prática real, e nenhum artigo era assinado apenas por profissionais da indústria [@tian2021, p. 9 e 24]. As autorias pedem evidência industrial mais forte.

| Frase | O que a sustenta | Como dizer sem exagero |
|---|---|---|
| "Rastrear acelera a manutenção" | Experimento com 71 pessoas | "Em laboratório, com elos corretos, acelerou" |
| "Rastrear reduz defeitos" | Associação em 24 projetos | "Projetos com rastreio mais completo tinham menos defeitos" |
| "O retorno é de tantas vezes" | Não encontramos nesta busca | "No nosso time, medimos assim" |

## Registros ruins têm boas razões
Harold Garfinkel e Egon Bittner estudaram nos anos 1950 os prontuários de uma clínica psiquiátrica na Califórnia. Faltavam informações na maioria das pastas. A primeira hipótese é o desleixo. Garfinkel chegou a outra: as pessoas registravam de acordo com o que, para elas, era o jeito certo de trabalhar. Os prontuários eram falhos para quem queria fazer estatística. Para quem trabalhava na clínica, eram suficientes, desde que a leitora conhecesse as pessoas, os procedimentos e a história em comum. O texto original é de 1967; aqui seguimos a leitura de Rob Procter e colegas [@procter2022, p. 6].

A ideia vira do avesso o commit "ajustes" da primeira passada. No dia em que foi escrito, ele era adequado: as quatro pessoas do time sabiam do que se tratava. O registro não piorou depois. Mudou quem o lê. A mensagem foi escrita **para dentro**, com o conhecimento de todos como parte do texto, e foi lida de fora, por alguém sem esse conhecimento.

Isso muda o pedido que se faz ao time. "Escrevam mensagens melhores" soa como bronca e não diz o que fazer. "Escrevam para uma pessoa que entra no time em um ano" dá uma leitora. É também uma questão de inclusão. Quem chegou agora, quem trabalha em outro fuso, quem não estava no almoço, quem prefere ler a perguntar: todas dependem do que está escrito. O registro pobre preserva o poder de quem já sabe.

Há um limite honesto. Escrever tudo para qualquer leitora possível não tem fim, e quem tentasse não entregaria nada. O equilíbrio da parte anterior diz onde parar.

## Quando a máquina sugere o elo
Se faltam elos, por que não pedir a um programa que os encontre? A ideia é antiga, e os números merecem leitura calma.

O classificador de Rath usava o texto e o processo: quem fez, quando, que arquivos. Em commits que **já tinham** número, sugerir três tarefas trazia a certa em 96% das vezes, ao preço de duas sugestões erradas para cada certa: precisão de 33% [@rath2018, p. 1 e 8]. A prova difícil foi com commits sem número, avaliados por quatro pessoas. Somando os seis conjuntos da tabela, o programa sugeriu 168 pares, e 29 eram verdadeiros: 17% [@rath2018, p. 9]. Um dos motivos apontados é que muitos daqueles commits não pertenciam a tarefa nenhuma. O programa procurava um elo que não existia.

Modelos de linguagem melhoraram o quadro sem fechá-lo. Em 2026, Nouf Alturayeif e colegas testaram oito modelos em quatro conjuntos de dados. Com boas instruções, o método superou os anteriores na maioria das comparações. A conclusão deles é contida: o método acha por volta de 60% a 70% dos elos verdadeiros, isso ainda não dispensa a revisão humana, e o lugar da ferramenta é o apoio [@alturayeif2026, p. 38-39]. Os elos testados ligam requisitos a projeto, testes e normas, e não commits a tarefas.

E a revisão humana? Aqui está o resultado mais desconfortável. Alex Dekhtyar, Jane Huffman Hayes e colegas deram a pessoas listas de elos sugeridos, de qualidade variada. Quem recebeu listas ruins melhorou muito. Quem recebeu listas **boas** tendeu a piorá-las: aceitou elos falsos e retirou verdadeiros. Estudos seguintes viram dois sinais de erro, demorar demais em um elo e voltar atrás em uma decisão, com amostras pequenas demais para firmar a conclusão [@chitre2018, p. 2; @cuddeback2010].

Uma explicação possível é falta de contexto. Yalin Liu e colegas mostraram o motivo ao lado de cada elo sugerido e viram quem não conhecia o domínio julgar melhor. Eram oito estudantes de pós-graduação e 30 elos, e o efeito some quando cada domínio é olhado em separado [@liu2022, p. 8-9]. É um indício, e não uma regra.

::: exemplo Um protocolo que respeita esses números
1. A ferramenta sugere no momento do commit, quando quem escreveu ainda sabe a resposta. Uma pergunta por mudança, com no máximo três opções e a opção "nenhuma".
2. A sugestão mostra o motivo: "mesmo arquivo da LOJA-12, tarefa aberta há dois dias".
3. O elo confirmado por uma pessoa e o elo suposto por uma máquina ficam marcados de modo diferente, para sempre.
4. Recuperar o passado em massa só com objetivo e amostra conferida. Elo suposto não entra em prova para auditoria.
:::

O terceiro item é o que mais se esquece. Depois de misturados, os dois tipos ficam idênticos, e a dúvida contamina todos.

## Quando a máquina escreve, some o nome de quem escolheu
Um assistente de IA costuma preencher o elo melhor do que nós. O número da tarefa vem certo, a mensagem vem longa, a descrição vem com títulos. Kan Watanabe e colegas estudaram 33.596 mudanças enviadas por cinco agentes a projetos públicos. As descrições mais organizadas apareceram junto de respostas mais rápidas de quem revisa. A organização sozinha não garantia a entrada da mudança, e o grupo avisa que mudanças mais simples podem explicar parte do efeito [@watanabe2026, p. 2 e 4].

O que falta é outra coisa. Entre o pedido e o código, a máquina fez escolhas que ninguém pediu e ninguém viu. O desconto soma com o outro? Quem já pagou recebe de volta? O texto diz o que foi feito e cala que havia alternativa.

Na prática da autora, cada escolha registrada diz **de quem foi**: de uma pessoa, com data; de uma regra, e qual; ou do assistente, com o que ele não escolheu. A cada parada, ele mostra as escolhas que tomou sozinho, uma linha para cada. "Reabrir a 3" transforma a linha em pergunta.

```svg alt="Lista de quatro escolhas com o carimbo de quem as fez: uma pessoa, uma regra e, em duas, o assistente. A terceira, sobre o desconto de estudante, está em amarelo" legenda="À direita está de quem foi cada escolha. As do assistente trazem a alternativa que ele não tomou. A cinza pode ficar ali; a amarela, não."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A linha 3 devia ter sido uma pergunta</text><rect x="10" y="40" width="380" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="74" font-size="18" fill="#a9b7c6" text-anchor="start" font-weight="700">1</text><text x="48" y="63" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">20% antes das oito</text><text x="48" y="83" font-size="14" fill="#a9b7c6" text-anchor="start">Hortência, 9 de fevereiro</text><path d="M284 46V88" fill="none" stroke="#475569" stroke-width="1.5"/><g transform="translate(324 45) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="337" y="85" font-size="15" fill="#34d399" text-anchor="middle">pessoa</text><rect x="10" y="102" width="380" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="136" font-size="18" fill="#a9b7c6" text-anchor="start" font-weight="700">2</text><text x="48" y="125" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">valor com duas casas</text><text x="48" y="145" font-size="14" fill="#a9b7c6" text-anchor="start">regra da casa, item 4</text><path d="M284 108V150" fill="none" stroke="#475569" stroke-width="1.5"/><g transform="translate(324 107) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="337" y="147" font-size="15" fill="#6aaeff" text-anchor="middle">regra</text><rect x="10" y="164" width="380" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="198" font-size="18" fill="#a9b7c6" text-anchor="start" font-weight="700">3</text><text x="48" y="187" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">não soma com estudante</text><text x="48" y="207" font-size="14" fill="#a9b7c6" text-anchor="start">alternativa: somar</text><path d="M284 170V212" fill="none" stroke="#475569" stroke-width="1.5"/><g transform="translate(324 169) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="337" y="209" font-size="15" fill="#facc15" text-anchor="middle">assistente</text><rect x="10" y="226" width="380" height="54" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="24" y="260" font-size="18" fill="#a9b7c6" text-anchor="start" font-weight="700">4</text><text x="48" y="249" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">nome do arquivo</text><text x="48" y="269" font-size="14" fill="#a9b7c6" text-anchor="start">alternativa: manha.py</text><path d="M284 232V274" fill="none" stroke="#475569" stroke-width="1.5"/><g transform="translate(324 231) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="337" y="271" font-size="15" fill="#a9b7c6" text-anchor="middle">assistente</text><rect class="move" x="10" y="40" width="380" height="54" rx="9" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="y" values="40;102;164;164;226;40" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".7 0 .3 1;.7 0 .3 1;.7 0 .3 1;.7 0 .3 1;.7 0 .3 1" keyTimes="0.000;0.200;0.400;0.600;0.800;1.000"/></rect><text x="200" y="306" font-size="15" fill="#facc15" text-anchor="middle">Ela mexe em dinheiro, e a máquina escolheu.</text></svg>
```

Seis meses depois, "foi o sistema" não responde a ninguém, e o carimbo responde. O preço é ler a lista de verdade. Com cinquenta linhas, ninguém lê, então só entra o que era escolha para alguém de fora. Escolha que toca dinheiro, dado de gente, acesso ou regra não pertence a essa lista: devia ter sido pergunta antes. A linha que separa as duas é de [aula:resolvidorisco].

Há um segundo buraco, o do **silêncio**. Nove conferências automáticas começam, oito respondem, e o resumo diz "nenhum problema". A que morreu e a que não achou nada parecem iguais. Na prática da autora, a lista do que será conferido é gravada antes de começar. No fim, um programa compara a lista com o que voltou, e a falta de uma resposta vira "incompleto", nunca "aprovado". Se há uma conferência só e você a viu terminar, dispense a lista.

## Elo certo também envelhece
Um elo correto hoje pode estar errado em dois anos, sem que ninguém o toque. A tarefa é renomeada, o sistema é trocado, o requisito muda e o software segue apontando para a versão antiga. A manutenção de elos aparece na pesquisa como trabalhosa, sujeita a erro e cara, e um elo velho derruba a prova de segurança que se apoiava nele [@antoniol2017, p. 33].

Ponha um número para sentir o tamanho. Se 2% dos elos deixam de valer por mês, ao acaso, sobram $0{,}98^{12} \approx 78\%$ em um ano e $0{,}98^{24} \approx 62\%$ em dois. A taxa é inventada. Meça a sua com a mesma amostra de trinta, relida um ano depois.

A conta muda o conselho conforme o tipo de elo. O do commit para a tarefa é um **fato histórico**: naquele dia, a mudança serviu àquele pedido. Fatos assim quase não envelhecem, se o destino continuar legível. O do requisito para o software **em vigor** é uma afirmação sobre o presente, e apodrece a cada mudança dos dois lados. Um time pequeno que mantém bem os do primeiro tipo está em situação melhor que um time grande que criou os do segundo em um mutirão e nunca mais olhou.

## O elo vira vigilância quando muda de pergunta
Os mesmos registros que respondem "por que isto mudou?" respondem "quantas tarefas a Nara fechou?". Nada na ferramenta separa as duas perguntas. O que as separa é uma promessa do time, e ela costuma ser quebrada sem anúncio, em um painel novo.

Quando o elo passa a contar pontos, três coisas mudam. Quem ajuda os outros some, porque revisão, conversa e investigação deixam pouco rastro. Quem resolve o caso difícil parece lento. E o registro se adapta: tarefas são cortadas em fatias para render mais, e o commit cita a tarefa que rende. Esta sequência é um argumento da aula, coerente com o que se sabe sobre metas que viram alvo; não encontramos nesta busca um estudo que a meça em elos entre commit e tarefa.

O dado do Apache dá um motivo extra para recusar o placar. As pessoas ligavam de modos muito diferentes, e o estudo sugere influências como o tamanho da mudança e a experiência [@bachmann2010, p. 8]. Comparar pessoas pela fração ligada é comparar os tipos de trabalho que caíram na mão de cada uma.

Há também uma obrigação. O nome no commit é dado pessoal. Usá-lo para entender uma mudança e usá-lo para avaliar alguém são finalidades diferentes, e a segunda exige base legal, transparência e conversa. A lei é assunto de [aula:lgpd]; para o seu caso, procure a pessoa encarregada de dados ou uma advogada. A regra de convivência cabe em uma linha: **o painel mostra a versão, o sistema e a tarefa, e nunca uma lista de pessoas em ordem**.

## Quem escreveu o elo certo foi a primeira a ser achada
Uma rede fictícia de óticas entregou 212 óculos com o grau girado alguns graus fora do lugar. Quem usa sente dor de cabeça e culpa a armação nova. Às dez da manhã, uma franqueada ameaça ir à imprensa. Às dez e quatro, o time já tem um commit: "LENTE-88, arredonda o eixo da lente, a pedido do laboratório". Autora: Mirela.

O elo fez o que promete. Em quatro minutos levou do defeito à mudança, ao pedido e à versão. Adalgisa, a diretora, escreve ao grupo: "quem é Mirela?".

A resposta inteira levou três dias. O arredondamento sozinho não entortava lente nenhuma. Na mesma semana, alguém ajustou a máquina de corte, que passou a arredondar também. O segundo ajuste não tinha tarefa, commit nem data. Foi achado porque Josias, chefe do laboratório, disse na quinta-feira: "acho que fui eu".

Repare na injustiça embutida no método. **O rastro ilumina quem registrou.** Quem não registrou só aparece se falar. Entre as 10h04 de segunda e a tarde de quinta, uma pessoa cuidadosa carregou sozinha um erro de duas partes. O time inteiro assistiu e tirou uma conclusão sobre commits bem escritos.

Adalgisa também tinha uma razão. Às 18h ela precisava dizer algo a 40 franqueadas, e "estamos investigando" soa como desculpa. Um nome fecha a conversa. E ela ainda não sabia que havia uma segunda causa: ninguém sabia. Josias, por sua vez, teve medo de perder o cargo, e demorou três dias para vencer o medo. Chamar isso de covardia é cômodo para quem não estava no lugar dele.

**A ordem que veio depois.** Na semana seguinte, a diretora exigiu elo em 100% das mudanças, com relatório às sextas. A taxa foi de 61% a 98% em um mês. Aurélio, principal da rede, sorteou 40 mudanças e olhou a hora em que cada elo tinha sido escrito. Vinte e seis eram de sexta-feira, entre 16h e 18h, dias depois do trabalho. O número subiu, e a memória que ele deveria guardar já tinha ido embora.

Um experimento de outra área mostra o tamanho que essa distância pode ter. Arthur Stone e colegas pediram a pessoas com dor crônica que anotassem a dor três vezes por dia, em hora marcada. Quarenta delas usaram um diário de papel que, sem que soubessem, registrava quando era aberto. Pelas datas escritas, 90% das anotações estavam na hora. Pelo sensor, 11%. Em 32% dos dias, o diário nem foi aberto, e mesmo assim quase todas as anotações desses dias apareceram como feitas na hora. Com um diário eletrônico, que só aceitava a anotação no horário e avisava com um som, 94% ficaram na hora [@stone2002]. Dois cuidados: parte da equipe trabalhava na empresa do diário eletrônico, e pacientes anotando dor não são programadoras anotando tarefas. O que atravessa é a pergunta de Aurélio: **o registro foi feito quando a coisa aconteceu, ou quando a cobrança chegou?**

**A decisão.** Aurélio via duas saídas defensáveis.

Manter o relatório e apertar: recusar a mudança sem elo na hora de entregar. Adalgisa ganha um número verdadeiro para mostrar às franqueadas. O laboratório, que não passa por essa porta, continua invisível.

Tirar o relatório e mudar a pergunta: o painel passa a mostrar **defeitos cuja causa foi achada em um dia**, e o ajuste de máquina ganha uma linha em um caderno comum. Mede o que interessa e inclui Josias. Mas a diretora fica um trimestre sem o 98% que já tinha anunciado.

Ele recomendou a segunda, com uma condição que só Adalgisa podia cumprir. Ela escreveu à rede: "a causa foi a soma de dois ajustes. Um estava registrado, e por isso achamos metade da resposta em quatro minutos. O outro não estava, porque nunca demos ao laboratório um lugar para registrar". Uma franqueada respondeu que aquilo era lavar as mãos. Um nome teria soado melhor, por uma semana.

::: exercicio A mensagem das dez e quatro
O elo apontou uma pessoa do seu time, a causa ainda não está fechada, e a direção pergunta "quem foi?". Escreva a resposta à direção, para ser lida em dois minutos, e a mensagem à pessoa apontada. Depois diga onde, na sua empresa, uma mudança pode acontecer sem deixar rastro.
:::
::: solucao
À direção: "Às 10h04 achamos uma mudança ligada ao defeito, pedida pelo laboratório e revista por duas pessoas. Ela não explica tudo. Às 17h digo o que descartamos. Para as franqueadas, já dá para dizer: paramos o corte, e as 212 clientes recebem lente nova." À pessoa: "O seu registro nos poupou dias. O seu nome está no commit e não vai para a mensagem de fora. Quero a sua ajuda para achar o que falta. Como você está?" Lugares sem rastro costumam ser a configuração de uma máquina, uma planilha de parâmetros e o ajuste feito por telefone.

**Correção, de 0 a 5.** Separa a mudança achada da causa provada (1). Dá à direção algo que ela possa dizer hoje (1). Não envia o nome para fora, nem mente se perguntarem (1). Fala com a pessoa antes que ela saiba por outros (1). Aponta um lugar real sem rastro, com quem o usa (1).
:::

**Um degrau acima.** Quem é principal desenha o rastro pensando no pior dia: se ele só alcança quem programa, a culpa vai morar em quem programa. Uma diretora relê a própria frase das dez da manhã. Com "quem é Mirela?", ela ensinou à empresa inteira o preço de um commit claro, e os elos das sextas-feiras foram a resposta. A pergunta que teria trazido Josias na segunda era outra: "o que mais mudou nessa semana, em qualquer lugar?".

## No Brasil, a norma fala de operação, e a pesquisa fala de estratégia
Bancos ouvem que "o Banco Central exige rastreabilidade". Exige, e de outra coisa. A Resolução CMN 4.893 trata da segurança cibernética. Desde a alteração de dezembro de 2025, ela diz que os mecanismos de rastreabilidade devem abranger **transações e operações**: trilhas de auditoria do processamento de ponta a ponta, tempo de retenção definido e guarda segura das trilhas. O mesmo artigo manda aplicar os controles também no desenvolvimento de sistemas [@cmn4893, art. 3º]. O texto não menciona commit nem tarefa. Ligar mudança e pedido é um bom modo de sustentar esses controles, e apresentá-lo como letra da norma é um erro que a primeira auditora atenta desfaz. O tratamento completo fica em [aula:rastrear5274].

A pesquisa brasileira olhou menos para a ferramenta e mais para a falta de intenção. Na PUC-Rio, Marcelo Coutinho partiu de equipes que escrevem regras de negócio dentro do banco de dados e quase nunca ligam esse código ao requisito. Propôs começar pelas **metas de uso**: para que vamos rastrear, quem usa, em que tarefa. Um elo que nenhuma meta pede é supérfluo e deve sair. Ele reconhece que o processo inteiro pode não compensar em projetos pequenos ou que mudam pouco [@coutinho2014, p. 5, 47 e 65]. Na USP, Sávio Aleixo juntou revisão sistemática e estudo de caso e encontrou, na literatura, muitos problemas relatados e poucos benefícios explícitos [@aleixo2021]. Na Universidade Federal do Ceará, Vitor Lima atacou o trecho final, da montagem à implantação. Mostrou que os eventos ficam espalhados por repositório, ferramenta de integração, registro de pacotes e controle do ambiente, e tratou o rastreio como um problema de estruturar eventos [@lima2026]. Dos dois últimos lemos o resumo.

Os três juntos desenham o caminho todo: metas antes, dados no meio, eventos no fim. Nenhum mede o efeito em anos de uso. É um bom lugar para uma pesquisa nova.

## Do pedido ao resultado: o desconto que ninguém tinha recebido
O caso é composto e fictício, com números inventados. Uma rede tem 11 lavanderias de autosserviço. Serafina gerencia a equipe de sistemas. Argemiro é o principal. Hortência é a diretora.

**A pergunta.** Em 24 de março, Hortência escreve: "o desconto da manhã está no ar há três semanas, e as manhãs continuam vazias. Vamos encerrar?". O desconto era de 20% para quem lavasse antes das oito.

**A volta, elo por elo.** Serafina reserva quarenta minutos e chama quem não trabalhou naquilo.

```svg alt="Cinco paradas de cima para baixo: pedido, escrito e no ar com 11 lojas; em efeito com 4 de 11; e a pergunta se atendeu, sem resposta" legenda="Desça pela linha. As três primeiras paradas estavam no sistema de tarefas. As duas últimas só apareceram quando alguém foi olhar."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O caminho estreita onde ninguém olhava</text><path d="M36 62V310" fill="none" stroke="#475569" stroke-width="3"/><circle cx="36" cy="62" r="20" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(24 50) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="66" y="59" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pedido</text><text x="66" y="79" font-size="15" fill="#a9b7c6" text-anchor="start">2 de fevereiro</text><rect x="196" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="208" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="220" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="232" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="244" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="256" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="268" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="280" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="292" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="304" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="316" y="50" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="392" y="68" font-size="14" fill="#34d399" text-anchor="end" font-weight="700">11 lojas</text><circle cx="36" cy="124" r="20" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(24 112) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 12a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M7 8a4 4 0 0 0 4 4h4" /></g><text x="66" y="121" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">escrito</text><text x="66" y="141" font-size="15" fill="#a9b7c6" text-anchor="start">20 de fevereiro</text><rect x="196" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="208" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="220" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="232" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="244" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="256" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="268" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="280" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="292" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="304" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="316" y="112" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="392" y="130" font-size="14" fill="#34d399" text-anchor="end" font-weight="700">11 lojas</text><circle cx="36" cy="186" r="20" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(24 174) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="66" y="183" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">no ar</text><text x="66" y="203" font-size="15" fill="#a9b7c6" text-anchor="start">3 de março</text><rect x="196" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="208" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="220" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="232" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="244" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="256" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="268" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="280" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="292" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="304" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="316" y="174" width="9" height="24" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="392" y="192" font-size="14" fill="#34d399" text-anchor="end" font-weight="700">11 lojas</text><circle cx="36" cy="248" r="20" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><g transform="translate(24 236) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="66" y="245" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">em efeito</text><text x="66" y="265" font-size="15" fill="#a9b7c6" text-anchor="start">10 de março</text><rect x="196" y="236" width="9" height="24" rx="2" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="208" y="236" width="9" height="24" rx="2" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="220" y="236" width="9" height="24" rx="2" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="232" y="236" width="9" height="24" rx="2" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="244" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="256" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="268" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="280" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="292" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="304" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="316" y="236" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="392" y="254" font-size="14" fill="#facc15" text-anchor="end" font-weight="700">4 de 11</text><circle cx="36" cy="310" r="20" fill="#3f2020" stroke="#fb8b8b" stroke-width="2.5"/><g transform="translate(24 298) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="66" y="307" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">atendeu?</text><text x="66" y="327" font-size="15" fill="#a9b7c6" text-anchor="start">ninguém olhou</text><rect x="196" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="208" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="220" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="232" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="244" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="256" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="268" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="280" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="292" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="304" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="316" y="298" width="9" height="24" rx="2" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="392" y="316" font-size="14" fill="#fb8b8b" text-anchor="end" font-weight="700">0</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M36 62V310"/></circle><text x="200" y="356" font-size="15" fill="#a9b7c6" text-anchor="middle">Cada barrinha é uma loja. Datas inventadas.</text></svg>
```

- **Escrito?** Sim, em 20 de fevereiro, com tarefa e revisão.
- **No ar?** Sim, em 3 de março.
- **Em efeito?** Em 4 das 11 lojas, desde o dia 10. A chave era por loja. Quem ligou as quatro entendeu que as outras eram de um colega. O colega entendeu o contrário.
- **O que ficou falso?** O cartaz da porta: "abrimos às 7h, sem promoções".
- **Quem escolheu?** O desconto não somava com a carteirinha de estudante. Nada no pedido dizia isso. Estava na lista de escolhas do assistente, linha 3, que ninguém tinha aberto. Vinte e seis pessoas pagaram mais do que esperavam.
- **De onde veio o pedido?** De Nestora, que atende na loja da estação. A frase dela, na tarefa: "de noite não tem máquina livre, e de manhã a porta está fechada".

Nas quatro lojas com o desconto, as lavagens antes das oito foram de 30 para 42 por dia, somadas. Nas outras sete, de 52 para 53. A promoção não tinha fracassado. Em sete lojas, ela não tinha acontecido.

### O que foi dito na sala
Hortência tinha contado aos sócios, no dia 5, que o desconto estava valendo. "Então eu menti." Serafina respondeu: "Você repetiu o que a tarefa dizia. Ela dizia *concluída*, e queria dizer *publicada*. Essa palavra é minha para consertar".

Argemiro queria parar tudo e construir uma tela que mostrasse as chaves das 11 lojas. Era a coisa certa a construir, e levaria três semanas. Nestora, chamada para a conversa, perguntou quem ia devolver o dinheiro dos estudantes. A sala tinha passado vinte minutos sem tocar nisso.

### As opções, com o que cada uma piora
- **Encerrar.** Limpa a agenda e joga fora o único teste que estava dando sinal.
- **Ligar as sete lojas hoje à noite.** Rápido, e leva para mais lojas a regra do estudante que ninguém decidiu.
- **Decidir a regra, trocar o cartaz, devolver o dinheiro e ligar em dois grupos.** Mais oito dias de manhãs vazias.

Ficou a terceira. Hortência decidiu que os descontos somam, e assinou a linha 3 com a data.

### O que ficou por escrito
Quatro linhas na própria tarefa: a situação passou de "concluída" para "em efeito em 4 de 11"; a decisão do estudante, com o nome de Hortência; a devolução, com dona e prazo; e uma lista das chaves, em planilha, até a tela de Argemiro existir.

### O que ninguém previu
A publicação que corrigiu a regra levou junto outra mudança que esperava na fila, um arredondamento da tabela de preços. Durante um dia, três lojas cobraram um centavo a mais. Ninguém tinha lido a lista do que ia junto.

E a planilha de chaves trouxe nove que ninguém reconheceu. Duas estavam ligadas.

### O resultado
Quatro semanas depois, as sete lojas tinham ido de 53 para 64 lavagens antes das oito. A fila da noite, que era o pedido de Nestora, quase não mudou. **A mudança cumpriu a tarefa e não atendeu a necessidade.** O elo da origem mostrou por quê: a porta continuava fechada até as sete. A tarefa seguinte foi abrir duas lojas às seis, por um mês.

**Quem ganhou.** Quem lava cedo, os 26 estudantes, e a promoção, que teve um julgamento justo. **Quem perdeu.** Hortência, que corrigiu a própria frase diante dos sócios. Argemiro, que viu uma planilha fazer por três semanas o papel da tela dele. E o colega das chaves, que ouviu o assunto na frente de todos antes de ouvir a sós. Serafina pediu desculpas por isso no mesmo dia.

**Hora de mudar.** Quando a planilha tiver mais de vinte chaves, ou a segunda chave esquecida, a tela passa na frente do que estiver na fila.

## Quando não rastrear
- **Protótipo com data para morrer.** Uma linha no início, "isto será apagado em 30 dias", vale mais que cem elos.
- **Projeto de uma pessoa, sem obrigação externa.** Escreva o motivo na mensagem. O sistema de tarefas é opcional.
- **Erro de digitação, versão de dependência, formatação.** Uma categoria "manutenção", combinada antes, evita a tarefa inventada para agradar à verificação.
- **Quando ninguém nunca fez a pergunta.** Se em um ano o caminho de volta não foi usado, corte o detalhe pela metade e veja se alguém sente falta.

# agora
## Para segunda-feira: trinta minutos com um defeito de verdade
Antes de comprar ferramenta ou criar regra, faça o caminho de volta uma vez. Escolha um defeito real das últimas semanas e duas pessoas, de preferência uma que não tenha trabalhado nele. Marque o relógio.

1. **Em que versão está?** Anote como descobriram.
2. **Que commits entraram nela?** Se a resposta vier de memória, escreva "memória".
3. **A que tarefa pertence cada commit suspeito?**
4. **Quem precisava disso, e com que palavras pediu?** Leia a tarefa em voz alta.
5. **O que mais foi feito para que essa mudança entrasse?** Procure nas conversas do time, e não só no repositório. É a pergunta do painel do avião.
6. **Como voltar atrás?**

Pare aos trinta minutos, mesmo sem chegar ao fim. O lugar em que vocês pararam é o elo a consertar primeiro. Repita em três meses com outro defeito e compare onde parou.

## Um combinado de uma página
O texto abaixo é de um time fictício. Cada linha responde a uma decisão desta aula.

| Item | O combinado |
|---|---|
| Perguntas que queremos responder | Por que mudou? Quem conferiu? Em que versão entrou? Como volta? |
| Grão | Commit na linha principal. Não ligamos linhas nem arquivos |
| Elo obrigatório | `Tarefa: LOJA-n` no commit que entra na linha principal |
| Dispensa | Digitação, formatação e dependência usam `Tarefa: manutenção` |
| Motivo | Uma frase na mensagem, mesmo com o número da tarefa |
| Mais detalhe em | Dinheiro, segurança, dado pessoal, regra de lei: a tarefa cita a origem e o teste que comprova |
| Mudança fora do repositório | Vira tarefa na hora, com quem restaura e até quando |
| Quem confere | Um programa, na linha principal, ao montar a versão |
| Amostra | 30 elos sorteados por trimestre, lidos por duas pessoas |
| Uso proibido | Comparar pessoas |
| Validade | Revisto em seis meses. Elo que ninguém usou sai |

A linha "uso proibido" precisa estar escrita e assinada por quem poderia quebrá-la.

## A ficha de viagem de uma mudança, preenchida e em branco
Serve para a mudança sobre a qual alguém vai perguntar. Para as outras, o elo no commit resolve.

| Parada | O que se escreveu |
|---|---|
| Pedido, com as palavras de quem pediu | "De noite não tem máquina livre, e de manhã a porta está fechada." Nestora, 2 de fevereiro |
| O que foi escolhido, e por quem | 20% antes das oito: Hortência, 9 de fevereiro. Soma com o de estudante: Hortência, 25 de março |
| Escrito | Sim. Commit `7c2`, revisto em 20 de fevereiro |
| No ar | Sim. Versão 5.1, 3 de março. Foi junto: o recibo novo |
| Em efeito | 4 de 11 lojas, visto na tela de cada loja em 24 de março |
| Tornou falso | O cartaz da porta e a resposta pronta do atendimento |
| Ficou de fora, e por quê | O desconto não vale em feriado. Hortência, 9 de fevereiro |
| Não consegui ver | Se as máquinas antigas mostram o preço com desconto |
| A necessidade foi atendida? | Olhar em 28 de abril: fila depois das 19h |

O que faz a ficha valer são a primeira e a última linha. Sem elas, sobra um relatório de publicação. Para copiar:

```
Mudança: ____. Data desta ficha: ____.
Pedido, com as palavras de quem pediu: "____". Quem: ____. Quando: ____.
Escolha: ____. De quem foi (pessoa, regra ou IA): ____. Quando: ____.
Escrito: sim, não ou não consegui ver. Prova: ____.
No ar: sim, não ou não consegui ver. Prova: ____. Foi junto: ____.
Em efeito: ____ de ____ lugares. Prova: ____.
Tornou falso: ____. Dono: ____.
Ficou de fora, e por quê: ____.
Não consegui ver: ____.
A necessidade foi atendida? Olhar em: ____. Medida: ____.
```

## Três cargos seguem a mesma mudança
O que cada um faz, e o que não deve fazer pelos outros.

- **Principal.** Desenha onde o elo nasce sozinho; põe a chave no rastro; acha o lugar em que o caminho sempre quebra. **Não** decide a regra do desconto, nem segura o conserto de hoje para fazer a tela certa.
- **Gerente.** Faz a volta uma vez, com quem não trabalhou nela; corrige a palavra do relato; dá dono ao passo sem dono. **Não** procura quem errou no histórico, nem assina a regra de negócio para ganhar tempo.
- **Diretora.** Decide o que muda dinheiro e gente; pergunta "em efeito para quem?"; corrige em público o que disse em público. **Não** pede "100% rastreado", nem abre o histórico para saber quem fez.

As três perguntas cabem em uma reunião. "Onde o caminho quebra?" é de quem é principal. "Quem é dono do passo que faltou?" é da gerência. "O que isto muda para quem usa?" é da diretoria. Quando uma responde pela outra, a terceira pergunta costuma sumir.

## O que a IA prepara no rastro, e o que alguém assina
**Ela rascunha.** A ficha, a partir da tarefa, do commit, da revisão e da lista de publicação. A lista do que vai junto em cada versão, em palavras que a diretora entende.

**Ela compara.** O que a tarefa pediu com o que a mudança fez. O texto das telas com a regra nova.

**Ela acha.** Frases que ficaram falsas, chaves sem dono, tarefas fechadas sem ninguém ter olhado o uso.

**A pessoa decide e assina.** Cada escolha de regra. A resposta "em efeito", que exige alguém olhando a tela de verdade. E a frase que sai para fora.

**Como se confere.** Peça a prova ao lado de cada "sim": o identificador, a versão, a captura com hora. Abra uma delas por ficha, escolhida por você. Compare a lista do que devia ser conferido com o que voltou. E faça uma pergunta cuja resposta você já sabe: se a máquina errar essa, leia as outras com mais calma.

## A semana que vem, em 2 horas e 45 minutos
- **Segunda, 40 min.** Escolher uma mudança que a direção acha que está valendo e preencher a ficha com alguém que não trabalhou nela.
- **Terça, 40 min.** Listar as chaves que existem, com dono e estado. O que ninguém reconhece vai para o topo.
- **Quarta, 30 min.** Escolher uma regra que mudou no mês e procurar cinco lugares que ainda dizem o contrário.
- **Quinta, 25 min.** Ler as escolhas que o assistente tomou sozinho em uma entrega, com quem responde pela regra.
- **Sexta, 30 min.** Trocar a palavra "concluída" no relato por escrito, no ar ou em efeito, e avisar quem lê.

::: exercicio O aviso que saiu no jornal
A prefeitura fictícia de uma cidade anunciou que o prazo para contestar multas passou de 15 para 30 dias. Na tarefa, está "concluída". A mudança entrou no código no dia 4 e foi ao ar no dia 9, com uma chave por tipo de multa. Há seis tipos. Dois estão ligados. A tela de um terceiro não abriu quando você foi conferir. Escreva o estado em uma linha para a secretária, diga o que mais verificar antes de ligar o resto, e aponte uma escolha que só ela pode assinar.
:::
::: solucao
"O prazo de 30 dias está no ar desde o dia 9 e vale em 2 de 6 tipos de multa. Em um tipo não consegui ver. Em três, ainda valem 15 dias." Antes de ligar: a carta que acompanha a multa, o roteiro do atendimento e o aviso no site ainda podem dizer 15; e o que mais vai junto na próxima publicação. A escolha dela: quem recebeu multa entre o anúncio e o dia em que a chave for ligada tem 15 ou 30 dias? Quem responde sobre a lei é a procuradoria, e a pergunta precisa chegar lá com as datas.

**Correção, de 0 a 5.** Separa no ar de em efeito, com o número de tipos (1). Diz "não consegui ver" sem transformar em sim nem em não (1). Acha ao menos dois textos que ficaram falsos (1). Aponta as pessoas do intervalo (1). Não decide a regra pela secretária (1).
:::

## Quatro objeções que vão aparecer, e o que responder
**"Isso é burocracia."** Pode ser. Mostre a conta de $c$ e $S$ com os números do time e ofereça a data de revisão. Se ninguém usar o elo em seis meses, ele sai. Burocracia é o registro sem leitora.

**"A ferramenta já faz sozinha."** Faz o elo entre o ramo e a tarefa. Peça para ver a mensagem que chegou à linha principal e a origem escrita na tarefa. Se as duas estiverem boas, a pessoa tem razão, e você ganhou uma hora.

**"Está tudo na conversa do time."** Esteve também na fábrica do avião. A conversa é ótima para avisar e péssima para provar ausência: ninguém procura nela o que não sabe que aconteceu. A regra que funciona é curta: se a conversa mudou o sistema, ela vira tarefa no mesmo dia.

**"Precisamos de 100%."** Pergunte 100% de quê. A última correção de digitação ligada a uma tarefa inventada sobe o número e piora o registro. Proponha a frase que se sustenta: "todas as mudanças de regra, dado e segurança têm motivo escrito, e conferimos trinta por trimestre".

## Exercícios
::: exercicio 1. Que pergunta morre?
Uma cooperativa de leite registra de que fazenda veio cada caminhão, e mistura o leite de oito caminhões em cada tanque. Um tanque é reprovado no laboratório. (a) Que pergunta a cooperativa consegue responder? (b) Qual não consegue? (c) Diga duas mudanças que recuperam a pergunta perdida e o custo de cada uma.
:::

::: solucao
(a) Que oito fazendas **podem** ter causado o problema. (b) Qual delas causou. A mistura acabou com o rastro fino, e nenhum registro posterior o recupera.

(c) Guardar uma amostra lacrada de cada caminhão antes da mistura: custa frascos, geladeira e organização, e só gera exame quando há problema. Ou não misturar, com tanques menores: custa equipamento e tempo todos os dias. A primeira preserva a possibilidade de responder sem pagar pela resposta toda vez. No software, o equivalente é guardar os commits do ramo, mesmo juntando tudo na linha principal.
:::

::: exercicio 2. O caminho inteiro
Um time mede: 70% das tarefas têm origem escrita, 95% dos commits têm tarefa, 90% dos commits têm versão registrada. A gerente anuncia "rastreio de 85%", que é a média. (a) Dê o piso, o teto e o valor sob independência. (b) Ela tem dinheiro para levar um só elo a 95%. Qual? (c) Que dado mostraria que o valor real está perto do teto?
:::

::: solucao
(a) Piso: $1 - (0{,}30 + 0{,}05 + 0{,}10) = 0{,}55$. Teto: $0{,}70$. Independência: $0{,}70 \times 0{,}95 \times 0{,}90 \approx 0{,}60$. A média de 85% está fora da faixa possível, porque passa do teto.

(b) O da origem. O produto vai a $0{,}95 \times 0{,}95 \times 0{,}90 \approx 0{,}81$. Melhorar a versão levaria a $0{,}70 \times 0{,}95 \times 0{,}95 \approx 0{,}63$.

(c) A lista das mudanças que perdem algum elo. Se são quase sempre as mesmas, por exemplo as emergências, as faltas andam juntas e o valor fica perto do teto.
:::

::: exercicio 3. Quando a matriz se paga
Escrever o elo entre cada requisito e cada teste leva 12 minutos. Quando uma auditoria pergunta e o elo não existe, a equipe gasta 3 horas para reconstruí-lo. (a) Com que frequência a auditoria precisa perguntar para o elo compensar? (b) A auditoria sorteia 5% dos requisitos por ano, e o sistema vive 6 anos. Compensa? (c) O que a conta esquece?
:::

::: solucao
(a) $12 / 180 \approx 6{,}7\%$ dos requisitos, ao longo da vida do elo.

(b) A chance de um requisito ser sorteado pelo menos uma vez em seis anos é $1 - 0{,}95^6 \approx 26{,}5\%$. Passa de 6,7%: compensa.

(c) O custo de manter o elo quando o requisito muda, que pode dobrar os 12 minutos. O custo de um elo errado diante da auditoria, que é maior que o de um elo ausente. E o benefício fora da auditoria, como saber que testes rodar depois de uma mudança. Os dois primeiros empurram contra; o terceiro, a favor. Se os requisitos mudam duas vezes por ano, refaça a conta com $12 \times 13$ minutos: a versão inicial e doze atualizações. São 156 minutos, e o equilíbrio sobe para 87%.
:::

::: exercicio 4. Trinta sem erro
Duas pessoas conferiram 30 elos sorteados e não acharam erro. O relatório do time diz: "nossos elos estão 100% corretos". (a) Reescreva a frase. (b) Quantos elos seria preciso conferir, sem achar erro, para afirmar "menos de 2%"? (c) Os 30 elos vieram só dos commits de uma pessoa muito cuidadosa. O que muda?
:::

::: solucao
(a) "Em 30 elos sorteados não achamos erro. Com 95% de confiança, menos de 10% dos elos estão errados." (b) $3 / 0{,}02 = 150$. (c) A conta supõe sorteio entre todos os elos. Com uma pessoa só, a frase vale para os elos dela. O Apache mostrou que as pessoas ligam de modos diferentes, e é provável que também errem de modos diferentes.
:::

::: exercicio 5. O relatório que mente com números certos
Um painel mostra: "LOJA-31: 9 commits, 3 pessoas, concluída". Ao abrir, você encontra: 4 commits que implementam, 2 que preparam, 1 que reverte os 4, e 2 de arrumação que alguém pendurou ali. Em que estado está a necessidade? Que regra mudaria o painel?
:::

::: solucao
A necessidade está **sem atendimento**. O que implementava foi desfeito. O painel conta elos sem nome e por isso soma mudanças que se anulam.

A regra: a tarefa só é "concluída" quando existe um commit que implementa, presente na versão em uso, sem um "reverte" posterior. Os de arrumação saem para "manutenção". Um painel melhor mostraria "atendida na versão 2.4" ou "não atendida desde 12/03", em vez de contar commits.
:::

## Um caso de qualificação: a farmácia, a auditora e o prazo
::: exercicio 6. Vinte dias para provar o passado
A Farmácia Aurora é fictícia, assim como os números. O sistema dela calcula a dose máxima de alguns medicamentos vendidos no balcão. Um cliente comprou uma quantidade acima do permitido. A autoridade sanitária pede, em vinte dias, a demonstração de quem aprovou a regra em vigor naquela data e de quando ela mudou.

**Fatos.**
- 1.240 commits em dois anos; 62% citam tarefa.
- Os commits do módulo de doses são 58; 31 citam tarefa.
- O time junta commits com `--squash` e apaga o ramo. O serviço de repositório guarda as revisões, com comentários.
- A farmacêutica responsável aprovava regras por mensagem em um aplicativo de conversa. Ela saiu da empresa há sete meses.
- Um fornecedor oferece recuperar todos os elos com inteligência artificial em três dias, "com 91% de acerto".
- A diretoria quer entregar um relatório "100% rastreado" e, de quebra, saber quem do time "não registra direito".
- Uma desenvolvedora conta que, na semana da venda, a trava de dose foi desligada por duas horas para um teste. Está na conversa do time.

Escreva o plano de vinte dias e a resposta à diretoria. Trate de: (1) o que reconstruir e o que não reconstruir; (2) a oferta do fornecedor; (3) a mensagem da farmacêutica; (4) a trava desligada; (5) o pedido sobre as pessoas; (6) o que muda a partir de agora.
:::

::: solucao Uma resposta defensável, comentada
**(1) Escopo.** A pergunta tem um módulo e uma data. Reconstruir 1.240 commits é gastar o prazo no lugar errado. O alvo são os 58 do módulo de doses, e dentro deles os que estavam na versão em uso no dia da venda. Dos 27 sem tarefa, boa parte tem revisão guardada com comentários. Duas pessoas leem os 27 em separado e comparam. Cada elo ganha uma marca: "registrado na época", "reconstruído em dezembro de 2026, com base em", ou "não localizado".

**(2) Fornecedor.** "91% de acerto" não diz acerto em quê. Em commits que já tinham elo, ou nos que não tinham? Os 17% do estudo de Rath vieram do segundo tipo. Com 27 commits, a leitura humana cabe em dois dias. A ferramenta pode **sugerir** candidatos ao par de leitoras, e nenhum elo dela entra no relatório sem a fonte ao lado. Há ainda uma pergunta anterior: que dados sairiam da empresa?

**(3) Mensagem.** É prova relevante e frágil. Preserve a original, com data e contexto, sem editar. A pessoa saiu; é legítimo perguntar a ela, com educação e sem pressão. Quem avalia o valor da mensagem e a forma de apresentá-la é a advogada da empresa, e não o time.

**(4) Trava.** É o achado mais importante, e nenhum elo o mostraria. A venda pode ter acontecido nas duas horas. Escondê-lo seria uma falta grave, e a decisão de como comunicar é da direção com apoio jurídico. O time registra o fato hoje, com a hora, a fonte e quem soube. A desenvolvedora que contou precisa ser protegida: se ela sofrer por isso, a próxima não conta.

**(5) Pessoas.** Recuse, com o motivo. A fração ligada depende do tipo de trabalho de cada uma. O histórico foi reunido para responder à autoridade, e avaliar gente é outra finalidade. Ofereça no lugar a lista dos **pontos do processo** em que o elo se perde: a junção que apaga a mensagem, a aprovação por conversa.

**(6) Daqui em diante.** Aprovação de regra de dose passa a viver na tarefa, com nome e data. A verificação roda na linha principal. Desligar uma trava cria uma tarefa com hora para religar. Relatório honesto: "31 de 58 registrados na época, 22 reconstruídos com fonte, 5 não localizados", e nunca "100%". Os números 22 e 5 são um exemplo de como a frase ficaria.

**Outra resposta se sustenta:** contratar o fornecedor para os 1.240 em paralelo, como investimento e fora do relatório. É defensável se os elos supostos ficarem marcados e se alguém tiver uma pergunta para eles. Sem a pergunta, é um depósito de palpites.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Escopo | "Reconstruir tudo" | Restringe ao módulo | Restringe à versão em uso na data e justifica |
| Elo suposto | Mistura com o registrado | Separa em anexo | Marca origem, fonte e data em cada elo |
| Oferta | Aceita ou recusa pelo preço | Pergunta como mediram | Distingue os dois tipos de commit e pergunta sobre os dados |
| Trava desligada | Não aparece | Aparece como risco | É tratada como fato central, com proteção de quem contou |
| Pessoas | Entrega a lista | Recusa | Recusa e oferece o mapa do processo |
| Linguagem | "100% rastreado" | Percentual | Diz o que não foi localizado |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em equipes que juntam commits antes da entrega, que parte dos elos escritos nos ramos se perde na linha principal, e uma verificação na junção reduz essa perda?

**Método.** Série temporal interrompida, com grupo de comparação. Escolha de 10 a 20 projetos abertos que guardam as revisões. Meça, por semana, a fração de elos presentes na revisão e ausentes na linha principal. Metade adota uma verificação em uma data combinada; a outra metade segue como está.

**Dado.** Commits, revisões e tarefas públicas. Uma amostra de 200 elos lida por duas pessoas, com índice de concordância.

**Análise.** Diferença entre os grupos antes e depois, com intervalo de confiança por projeto, e não por commit, porque commits do mesmo projeto se parecem.

**Ameaças à validade.** Quem aceita participar já se importa. A verificação pode aumentar elos falsos: por isso a leitura da amostra é obrigatória. Projeto aberto difere de empresa.

**Ética.** Dado público também é dado de pessoas. Publique por projeto, sem nomes, e avise quem mantém o projeto antes.

# lembrar
## O que está firme, o que balança
| Afirmação | Força | De onde vem |
|---|---|---|
| Os elos faltam muito, e de modo desigual entre projetos | Medido em seis projetos | [@rath2018] |
| O elo que falta não falta ao acaso | Medido em um projeto, com amostra pequena | [@bachmann2010] |
| Elos corretos ajudam em tarefas de manutenção | Experimento de laboratório | [@mader2014] |
| Rastreio mais completo anda com menos defeitos | Associação em 24 projetos | [@rempel2017] |
| Pessoas pioram listas boas de elos sugeridos | Repetido em poucos estudos, do mesmo grupo | [@cuddeback2010; @chitre2018] |
| O elo se paga quando $q > c/S$ | Demonstrável, com números que são seus | Conta desta aula |
| Usar elos para dar nota estraga os elos | Argumento plausível, sem medida que tenhamos achado | Inferência desta aula |

## O debate de fundo: registrar na hora ou recuperar depois
::: debate Elo por construção ou elo por recuperação
**Por construção.** O elo nasce junto com a mudança, feito por quem sabe. É correto e barato. Exige disciplina constante e não cobre o passado.

**Por recuperação.** Um programa procura os elos quando alguém precisa. Não pesa em ninguém no dia a dia e cobre o passado. Entrega palpites, que pedem uma revisão que as pessoas fazem mal.

**Um terceiro caminho** aparece na meta que os próprios pesquisadores escreveram: a rastreabilidade ubíqua, tão embutida no processo que deixa de ser notada. A oficina de 2017 que revisou essa meta registrou avanço e avisou que as técnicas da pesquisa ainda não tinham entrado de fato na indústria [@antoniol2017, p. 7-8].

**Onde cada um tem razão.** O passado só tem a recuperação. O futuro merece a construção. O erro é usar a promessa da recuperação como licença para não registrar hoje: a máquina de amanhã terá de adivinhar o que você sabe agora.
:::

Uma segunda disputa corre por baixo. Gotel e Finkelstein disseram em 1994 que o problema mora antes do requisito. Quase toda a pesquisa automática que lemos para esta aula trabalha depois dele, entre artefatos que já são texto. O motivo é compreensível, porque ali há dados. Só que melhorar o que já é medível não resolve o elo entre a cliente e a tarefa.

## Três problemas em aberto, e como investigá-los
::: aberto O benefício aparece fora do laboratório?
**Por que está aberto:** 81% dos estudos mapeados não tinham avaliação industrial, e as autorias pedem essa evidência [@tian2021, p. 24 e 29].
**Método:** adoção escalonada, em que times de uma mesma empresa começam a verificar elos em datas sorteadas.
**Dado:** minutos do defeito até o pedido original, em defeitos reais; defeitos que voltam.
**Ameaça:** quem é observado muda de comportamento, e os times conversam entre si.
**O que mudaria a conclusão:** se o tempo não cair, o valor do elo está em outro lugar, como na prestação de contas, e o discurso precisa mudar.
:::

::: aberto Como a pessoa e a máquina deveriam dividir a conferência?
**Por que está aberto:** o melhor método com modelos de linguagem se apresenta como apoio a quem revisa [@alturayeif2026, p. 38-39], e revisar elos bons é justamente onde as pessoas erram [@chitre2018, p. 2].
**Método:** experimento com três braços: a pessoa sozinha, a pessoa com a sugestão, a pessoa com a sugestão e o motivo.
**Dado:** acertos contra um gabarito feito por quem escreveu os commits, e a confiança declarada.
**Ameaça:** gabarito feito meses depois também erra.
**O que mudaria a conclusão:** se a pessoa piora a máquina de modo estável, a revisão humana deve ser por amostra, e não elo por elo.
:::

::: aberto O elo com a necessidade pode nascer sozinho?
**Por que está aberto:** é a metade que Gotel e Finkelstein apontaram como a causa da maior parte dos problemas [@gotel1994, p. 4], e o levantamento de 2023 ainda encontra o rastreio feito à mão [@ruiz2023].
**Método:** acompanhar por um ano times que anexam a conversa original à tarefa, com resumo escrito pela pessoa que pediu.
**Dado:** quantas vezes o motivo original foi consultado e mudou uma decisão.
**Ameaça:** conversas têm dados pessoais, e pedir autorização muda quem aceita participar.
**O que mudaria a conclusão:** se quase ninguém consulta o motivo, a tarefa curta era suficiente.
:::

## O que levar desta aula
Quatro perguntas cabem em um cartão ao lado da tela:

1. Que pergunta este elo vai responder, e para quem?
2. Ele ainda existe na linha principal, de onde a versão sai?
3. O motivo está escrito também na mensagem, caso o sistema de tarefas suma?
4. O que fizemos para esta mudança caber, e onde isso está registrado?

A quarta é a mais curta e a que teria mudado a história do avião.
