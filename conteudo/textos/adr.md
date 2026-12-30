# ideia
## Duas histórias, o mesmo sistema
A parte curta diz que o sistema pronto mostra o que foi feito e o ADR guarda por quê. Vale perguntar se isso é uma questão de capricho. Com um sistema bem feito e nomes claros, o motivo não apareceria?

Não, e dá para mostrar.

::: teorema O sistema pronto não determina o motivo
Considere todas as histórias de decisão que uma equipe poderia ter vivido e a regra que leva cada história ao sistema que sobrou dela. Se duas histórias com motivos diferentes levam ao mesmo sistema, nenhum exame do sistema, por melhor que seja, distingue as duas.
:::

::: demonstracao
Examinar o sistema é seguir uma regra que recebe o sistema e devolve um motivo. Para o mesmo sistema, ela devolve sempre a mesma resposta. Se as histórias $h_1$ e $h_2$ têm motivos diferentes e produzem o mesmo sistema, a resposta estará errada em pelo menos uma delas.

Falta exibir o par. Em $h_1$, a equipe mostra "pendente" porque 3 de cada 100 ativações falham. Em $h_2$, mostra "pendente" porque uma norma exige aviso até a confirmação. A tela é a mesma, letra por letra.
:::

A diferença tem consequência prática. Em $h_1$, se as falhas acabarem, a tela pode mudar. Em $h_2$, não pode. Quem só tem o sistema está apostando em uma das duas histórias, e não recebe nenhum aviso disso.

O que se perde são os **caminhos que não foram seguidos** e as **razões para não segui-los**. Eles não deixam marca no produto. Se não forem escritos, a única cópia fica na cabeça de quem esteve lá.

## O que é, com precisão
::: definicao Registro de decisão de arquitetura
Um texto curto, datado e atribuído a pessoas, sobre **uma** decisão que afeta a estrutura, as qualidades ou os limites de um sistema. Ele traz: os fatos e as suposições em que a decisão se apoiou; as opções consideradas; a escolha; o motivo de cada recusa; os efeitos esperados, bons e ruins; e o que faria rever.
:::

A definição é da aula. Dela saem três propriedades que ajudam a julgar qualquer modelo de documento:

1. **É um testemunho com data.** Ele diz o que se sabia em 7 de maio, e não o que é verdade hoje.
2. **É sobre uma escolha.** Se não havia outra opção possível, o que existe é uma restrição, e ela cabe em uma linha de contexto.
3. **Serve a quem não estava presente.** Michael Nygard pede que se escreva como em uma conversa com uma pessoa que vai desenvolver o sistema no futuro [@nygard2011].

## Uma ideia de 1970 que levou quarenta anos para ficar curta
Guardar o raciocínio de um projeto é mais antigo do que o nome ADR. A história explica por que o formato é tão enxuto.

**1970: discutir por questões.** Werner Kunz e Horst Rittel propuseram o IBIS, um sistema para organizar debates em questões, posições e argumentos. A tese de Antony Tang conta o que aconteceu nos dez anos seguintes: várias tentativas de uso, e nenhuma passou da fase piloto [@tang2007, p. 30]. Vieram versões gráficas e notações para comparar perguntas, opções e critérios. Elas capturavam o debate inteiro. O preço era fazer com que alguém o digitasse.

**1986: fingir com honestidade.** David Parnas e Paul Clements publicaram um artigo com um título provocador, sobre um processo racional de projeto e como e por que fingi-lo. A tese é que ninguém projeta de modo perfeitamente racional, e que mesmo assim vale produzir os documentos que um processo racional teria deixado [@parnas1986, p. 1]. Há ali uma regra que a prática levou décadas para reencontrar: registrar todas as alternativas consideradas e recusadas, com o motivo de cada recusa [@parnas1986, p. 10].

**2005: a arquitetura vista como decisões.** Jeff Tyree e Art Akerman defenderam que documentar as decisões principais deixa a arquitetura mais transparente para quem é afetado por ela. No mesmo ano, Anton Jansen e Jan Bosch propuseram enxergar a arquitetura como um conjunto de decisões. Uwe van Heesch, Paris Avgeriou e Rich Hilliard citam os dois trabalhos entre os que propuseram modelos do que registrar em cada uma [@heesch2012, p. 1].

**2011: uma página, junto do projeto.** Nygard fez três cortes. Em vez de um grande documento, um arquivo pequeno por decisão. Em vez de uma ferramenta própria, texto comum na mesma pasta do programa. Em vez de um debate completo, contexto, decisão, situação e consequências [@nygard2011]. O próprio artigo está escrito no formato que propõe.

**2025: política pública.** Em novembro de 2025, o governo do Reino Unido publicou uma estrutura para registros de decisão no setor público, com níveis que vão do time ao governo inteiro [@govuk2025].

```svg alt="Linha do tempo vertical com cinco marcos: 1970, IBIS; 1986, Parnas e Clements; 2005, arquitetura como decisões; 2011, ADR de Nygard; 2025, Reino Unido" legenda="De cima para baixo. O registro encolheu até caber na rotina, e no caminho a opção recusada perdeu o lugar próprio."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M84 26V290" stroke="#64748b" stroke-width="3"/><circle cx="84" cy="36" r="8" fill="#c084fc"/><text x="66" y="42" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">1970</text><text x="106" y="37" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">IBIS</text><text x="106" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">guarda o debate inteiro</text><circle cx="84" cy="96" r="8" fill="#6aaeff"/><text x="66" y="102" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">1986</text><text x="106" y="97" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Parnas e Clements</text><text x="106" y="118" font-size="15" text-anchor="start" fill="#a9b7c6">pedem as opções recusadas</text><circle cx="84" cy="156" r="8" fill="#34d399"/><text x="66" y="162" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2005</text><text x="106" y="157" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">arquitetura como decisões</text><text x="106" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">modelos com muitos campos</text><circle cx="84" cy="216" r="8" fill="#facc15"/><text x="66" y="222" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">2011</text><text x="106" y="217" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">ADR de Nygard</text><text x="106" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">uma página, junto do projeto</text><circle cx="84" cy="276" r="8" fill="#f472b6"/><text x="66" y="282" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">2025</text><text x="106" y="277" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Reino Unido</text><text x="106" y="298" font-size="15" text-anchor="start" fill="#a9b7c6">orientação para o governo</text></svg>
```

O corte que tornou o formato popular também tirou uma peça. O modelo de Nygard não tem um lugar próprio para as alternativas. Parnas e Clements as exigiam. Martin Fowler, em 2026, recomenda listar as alternativas sérias, com prós e contras [@fowler2026]. A parte "Preveja" mostra que é justamente a peça que mais falta na prática.

## Cinco modelos, cinco apostas
| modelo | o que tem além de contexto, decisão e consequências | a aposta |
|---|---|---|
| Nygard, 2011 [@nygard2011] | situação | ser lido depende de ser curto |
| MADR, versão 4 [@madr4] | fatores da decisão, opções consideradas, pessoas consultadas e informadas, confirmação | a comparação é o centro; e alguém confere se foi cumprida |
| guia da AWS [@awsadr] | dono, revisão em reunião, lista de participantes | o processo importa tanto quanto o texto |
| Reino Unido, 2025 [@govuk2025] | partes consultadas, documentos de apoio, nível de quem decide | o registro também serve para subir ou não subir uma decisão |
| Fowler, 2026 [@fowler2026] | alternativas, grau de confiança, o que faria rever | uma decisão é uma aposta e deve dizer quanto se confia nela |

Nenhum é o certo. A escolha entre eles é uma troca, no sentido da aula [aula:tradeoff]: cada campo a mais dá informação a quem lê e cobra de quem escreve. A seção "Linha a linha" propõe um critério para decidir quais campos ficam.

## A tradição rival: propor em público antes de decidir
Comunidades de software livre chegaram ao mesmo problema por outro lado. Elas não têm uma sala. Quem decide mora em países diferentes, e muita gente que será afetada nunca foi apresentada. A solução foi a **proposta escrita**, discutida por semanas antes da decisão.

A linguagem Python usa as PEPs. O documento que rege o processo pede uma seção de ideias recusadas, com o raciocínio de cada recusa, e dá dois motivos: guardar o pensamento por trás da versão final e evitar que as mesmas ideias voltem à discussão [@pep1]. Quem propõe deve também documentar opiniões contrárias. Uma proposta recusada continua publicada, porque o texto considera importante ter registro desse fato [@pep1]. A linguagem Rust pergunta no próprio modelo: por que **não** deveríamos fazer isto? Que outros desenhos foram considerados? Qual é o impacto de não fazer nada [@rustrfc]?

| | ADR | proposta pública |
|---|---|---|
| momento | na decisão, ou logo depois | semanas antes |
| tamanho | uma ou duas páginas | o que for preciso |
| quem lê | quem mantém o sistema | qualquer pessoa afetada |
| opção recusada | uma linha ou parágrafo | uma seção |
| falha típica | registrar só a vencedora | discutir sem fim |

A proposta pública não garante o registro. Pankajeshwara Sharma, Bastin Savarimuthu e Nigel Stanger procuraram, nas mensagens da comunidade Python, a razão que levou cada proposta a ser aceita ou recusada: consenso, decisão do líder, falta de apoio. De 248 propostas decididas, acharam uma razão explícita para 193 [@sharma2021, p. 2-3]. Em uma comunidade que escreve tudo e pede motivos, **em mais de uma a cada cinco decisões não se achou, por escrito, como ela foi tomada**. E a busca exigiu três meses de trabalho em tempo integral [@sharma2021, p. 3].

As duas tradições se completam. Decisões grandes, com muita gente afetada, pedem proposta. O ADR é o resumo que fica quando a discussão acaba.

## Vizinhos que parecem ADR
- **Ata.** Conta quem disse o quê, em ordem de fala. O ADR conta o resultado, em ordem de raciocínio.
- **Mensagem de alteração do código.** Explica uma mudança pequena. Yingchen Tian e colegas leram quase 1.600 dessas mensagens em cinco projetos abertos muito ativos. Em cerca de 44% faltava o porquê ou o quê [@tian2022, p. 6]. Mesmo as boas falam da mudança, e não das opções deixadas de lado.
- **Documento de desenho.** Descreve a proposta inteira, com várias decisões dentro. É o assunto de [aula:docdesenho].
- **Política ou padrão.** Vale para casos futuros. Um ADR pode criar um padrão, mas registra o momento em que ele foi escolhido.
- **Registro de risco.** Diz o que pode dar errado e quem acompanha. O ADR diz por que se aceitou correr aquele risco.

## O que merece um registro
O critério de Nygard são as decisões que afetam estrutura, qualidades, dependências, interfaces ou técnicas de construção [@nygard2011]. Na prática, a fronteira incomoda. No estudo de Bardha Ahmeti e colegas em uma empresa sueca, que veremos em detalhe, uma pessoa responsável por arquitetura disse que o mais difícil era decidir se algo contava como decisão ou como manutenção comum [@ahmeti2024, p. 12].

A aula [aula:decisao] deu uma régua: custo de voltar atrás e quantos times mudam junto. Há uma segunda, que serve quando a primeira empata: **alguém que não estava aqui vai estranhar isto?** O que parece um erro para quem chega, e não é, merece registro mesmo quando foi barato.

# imagine
## O bilhete que não estava lá
O bilhete no registro de água acerta no essencial: quem fechou sabia de algo que quem chega não sabe. Ele engana em dois pontos.

O primeiro é que o registro fechado **se vê**. A fita vermelha chama atenção e provoca a pergunta. Uma decisão de arquitetura quase nunca aparece. Ninguém tropeça em uma opção que foi recusada. Por isso o ADR precisa de um caminho até ele: um número na descrição da tela, um link no erro, uma linha na página do serviço.

O segundo é que o bilhete pode estar **errado**. O cano foi trocado no mês passado e ninguém tirou o papel. Um motivo escrito tem uma autoridade que um motivo lembrado não tem, e por isso um registro vencido pode ser pior do que nenhum. A aula [aula:adrvivo] trata desse problema.

## Quando a casa inteira esqueceu
Existe um caso público de bilhete perdido em grande escala. No fim dos anos 2000, os Estados Unidos precisavam refazer uma peça de uma ogiva antiga, a W76. Ela usa um material com o codinome Fogbank. O órgão de controle do Congresso relatou que a agência responsável tinha perdido o conhecimento de como fabricá-lo. Havia guardado poucos registros do processo nos anos 1980, e quase todas as pessoas com experiência na produção tinham se aposentado ou saído. Resolver os problemas de produção custou 69 milhões de dólares, e o programa atrasou pelo menos um ano [@gao2009].

O caso pede duas ressalvas. O que se perdeu ali foi *como fazer*, e não *por que escolher*. E o relatório não culpa só o esquecimento: a agência tinha um plano para esse risco e não o cumpriu direito [@gao2009]. Mesmo assim, ele mostra o mecanismo completo. Poucos registros não causam problema enquanto as pessoas estão. A conta chega quando as duas coisas faltam ao mesmo tempo.

# preveja
## "Isso a gente não esquece"
A pergunta da aula era sobre o que Noé conseguiria descobrir. A previsão que as equipes erram é anterior: achar que vão lembrar.

Antony Tang ouviu 81 profissionais com pelo menos três anos de experiência em desenvolvimento, em uma pesquisa que fez parte da tese dele na Universidade Swinburne, na Austrália. Quatro em cada dez disseram esquecer com frequência os motivos das próprias decisões [@tang2007, p. 70-71]. Diante de um sistema que não projetaram, 80% concordaram que, sem o motivo escrito, podem não entender por que certas escolhas foram feitas [@tang2007, p. 71].

São opiniões sobre si mesmo, de quem aceitou responder: foram 127 respostas para 547 convites, e 81 aproveitadas [@tang2007, p. 59]. Mas a tese tem também um teste mais direto. Tang levou nove especialistas em sistemas de pagamento, com 16,6 anos de experiência em média, a examinar o sistema de transferências de alto valor de uma agência do banco central da China. Quase todos tinham trabalhado nele ou em algo parecido [@tang2007, p. 124]. Eles receberam a especificação original e perguntas sobre o motivo do desenho.

| pergunta | acharam no documento | lembraram | deduziram | adivinharam |
|---|---|---|---|---|
| como o sistema resiste a falhas | 6 | 3 | 4 | 2 |
| por que três camadas separadas | 1 | 5 | 6 | 3 |
| por que mensagens assíncronas | 1 | 4 | 4 | 5 |
| por que uma conexão por banco | 3 | 4 | 1 | 6 |

Cada pessoa podia usar mais de um caminho, por isso as linhas passam de nove [@tang2007, p. 125-127]. Repare na mudança da primeira linha para as outras. A especificação respondia **o que** o sistema faz. Quando a pergunta virou **por quê**, as pessoas mais experientes que se podia encontrar passaram a deduzir e a adivinhar.

A segunda linha guarda o melhor detalhe. A dedução comum foi que as três camadas serviam para lidar com protocolos diferentes. O motivo registrado era outro: um grupo internacional de especialistas, na época, exigiu que as camadas fossem fisicamente separadas. Ao saber disso, algumas pessoas avaliaram que o desenho nem era o melhor [@tang2007, p. 126]. **Quem adivinha um motivo técnico para uma exigência antiga protege um desenho que ninguém mais precisa defender.**

O estudo é pequeno, com um sistema só e participantes escolhidos por conveniência, como a tese reconhece [@tang2007, p. 124]. Ele não prova uma lei. Mostra que experiência não substitui registro.

## O que as pessoas deixam de fora
Se você pedir a uma equipe que preveja a parte mais fraca dos próprios registros, ela costuma responder "os detalhes". Os dados apontam para outro lugar: o que pesa contra a escolha.

Na pesquisa de Tang, 62% consideravam importante o ponto fraco de um desenho. Só 36% o registravam com frequência [@tang2007, p. 69]. Com as restrições, a diferença quase some: 88% e 83%. Ele levanta a hipótese de que projetistas procurem, sem perceber, as razões favoráveis à escolha e deem menos atenção às contrárias [@tang2007, p. 65].

```svg alt="Barras em pares. Restrições: 88% acham importante e 83% registram. Trocas entre opções: 64% e 49%. Pontos fracos: 62% e 36%" legenda="Respostas de 81 profissionais na tese de Tang. Compare a distância entre as duas barras: ela cresce à medida que a informação enfraquece a escolha."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">■ acha importante</text><text x="384" y="26" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">■ registra com frequência</text><text x="16" y="58" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Restrições</text><rect x="16" y="67" width="282" height="18" rx="3" fill="#6aaeff"/><text x="305.6" y="82" font-size="15" text-anchor="start" fill="#e6edf3">88%</text><rect x="16" y="89" width="266" height="18" rx="3" fill="#facc15"/><text x="289.6" y="104" font-size="15" text-anchor="start" fill="#e6edf3">83%</text><text x="16" y="138" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Trocas entre opções</text><rect x="16" y="147" width="205" height="18" rx="3" fill="#6aaeff"/><text x="228.8" y="162" font-size="15" text-anchor="start" fill="#e6edf3">64%</text><rect x="16" y="169" width="157" height="18" rx="3" fill="#facc15"/><text x="180.8" y="184" font-size="15" text-anchor="start" fill="#e6edf3">49%</text><text x="16" y="218" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Pontos fracos</text><rect x="16" y="227" width="198" height="18" rx="3" fill="#6aaeff"/><text x="222.4" y="242" font-size="15" text-anchor="start" fill="#e6edf3">62%</text><rect x="16" y="249" width="115" height="18" rx="3" fill="#facc15"/><text x="139.2" y="264" font-size="15" text-anchor="start" fill="#e6edf3">36%</text></svg>
```

Quase vinte anos depois, com outro método, o retrato é parecido. Nicolás Miccio, Antonela Tommasel e Andrés Diaz-Pace, da Argentina, analisaram 4.316 ADRs de 547 projetos abertos, com ajuda de um modelo de linguagem conferido por amostragem [@miccio2026, p. 6-9]. O contexto e a decisão quase sempre estavam presentes e bem escritos. A parte de opções consideradas foi a mais problemática: faltava ou estava fora do lugar na maioria e, quando existia, muitas vezes não cumpria a função [@miccio2026, p. 13].

O estudo comparou os textos com o modelo MADR, que exige opções, e muitos projetos usavam outro. Além disso, um juiz automático erra. Ainda assim, os autores tiram uma conclusão que serve de aviso: registros de projetos abertos não devem ser tomados como exemplo a copiar, porque ensinam a guardar a solução e a esquecer a troca [@miccio2026, p. 14].

Os dois retratos juntos corrigem uma previsão comum. A equipe acha que vai faltar disposição para escrever. Falta mais do que isso: falta escrever **o que enfraquece a própria escolha**.

# rodar
## Quanto tempo dura a memória de um time
O caso do ADR 7 depende de um fato que parecia pequeno: Lia e Tomás mudaram de área. Quanto se pode contar com a presença de quem decidiu?

::: teorema Chance de restar alguém
Se $k$ pessoas participaram da decisão, cada uma permanece de um ano para o outro com probabilidade $s$, e as saídas são independentes, a chance de restar pelo menos uma depois de $t$ anos é
$$ R(t) = 1 - (1 - s^t)^k $$
:::

::: demonstracao
Cada pessoa continua depois de $t$ anos com probabilidade $s^t$, e já saiu com probabilidade $1 - s^t$. Pela independência, todas saíram com probabilidade $(1 - s^t)^k$. Restar ao menos uma é o caso contrário.
:::

Faça a conta do quinto ano, com três pessoas e saída de 20% ao ano, números inventados. Cada uma ainda está lá com chance $0{,}8^5 = 33\%$, e já saiu com chance 67%. As três saíram com chance $0{,}67^3 = 30\%$.

| Depois de | Resta alguém | Não resta ninguém |
|---|---|---|
| 1 ano | 99% | 1% |
| 2 anos | 95% | 5% |
| 3 anos | 88% | 12% |
| 5 anos | 70% | 30% |
| 8 anos | 42% | 58% |

Com três pessoas e saída de 20% ao ano, o primeiro ano engana: quase sempre há a quem perguntar. No quinto, em três de cada dez decisões não resta ninguém. No oitavo, em mais da metade.

A conta é otimista em dois pontos. Pessoas saem juntas, quando um projeto acaba ou uma área é cortada, e então a independência falha para pior. E quem fica também esquece, como a pesquisa de Tang indicou. O modelo serve para uma coisa: mostrar que **a falta do registro só dói depois que passou a hora de escrevê-lo**.

## Quando escrever se paga
Escrever custa. Fingir que não custa é um bom jeito de ver a prática abandonada em três meses. Um modelo simples ajuda a decidir onde gastar.

Seja $c$ o tempo para escrever, $p$ a chance de alguém precisar do motivo, $n$ o número de consultas nesse caso, $r$ o tempo para reconstruir o motivo sem registro e $\ell$ o tempo para ler. Escrever compensa quando
$$ p\,n\,(r - \ell) > c \quad\Longleftrightarrow\quad p > \frac{c}{n\,(r - \ell)} $$

Na conta pendente, escrever leva 1 hora. Se alguém precisar do motivo, vai consultá-lo 3 vezes, e cada consulta poupa $3 - 0{,}25 = 2{,}75$ horas. São 8,25 horas poupadas. O empate fica em $1 / 8{,}25 = 12\%$.

| Decisão | Escrever | Chance de precisar | Consultas | Sem registro | Com registro | Poupa, em média | Empata com chance de |
|---|---|---|---|---|---|---|---|
| banco de dados | 2 h | 60% | 4 | 5 h | 0,25 h | 11,4 h | 11% |
| conta pendente | 1 h | 50% | 3 | 3 h | 0,25 h | 4,1 h | 12% |
| cor do botão | 1 h | 10% | 1 | 0,5 h | 0,25 h | 0,03 h | nenhuma |

Os valores são inventados, e a lição está na última coluna. Para a escolha do banco de dados, uma chance de 11% de alguém perguntar já paga as duas horas de escrita. Para a cor do botão, nenhuma chance paga. A régua "documente tudo" e a régua "documente nada" erram pelo mesmo motivo: ignoram que $r$ varia muito de uma decisão para outra.

A fórmula deixa de fora o maior custo. Ela conta o tempo para *reconstruir* o motivo. Não conta o prejuízo de reconstruir **errado**, como fizeram os especialistas do sistema de pagamentos com as três camadas. Por isso ela dá um piso, e não o valor.

Quanto custa escrever, medido? Van Heesch e colegas acompanharam um projeto que registrou decisões em três tipos de visão, mais completas do que um ADR. O trabalho todo tomou cerca de 0,65% do esforço de desenvolvimento, ou 39 minutos a cada 100 horas [@heesch2012, p. 15]. É um projeto só, com o apoio de quem propôs o método. Como ordem de grandeza, desmonta o argumento de que não dá tempo.

## Um registro que ninguém acha vale zero
A fórmula esconde uma terceira chance: a de o registro ser **encontrado** por quem precisa. Chame-a de $a$. O ganho passa a ser $a\,p\,n\,(r-\ell)$. Se só uma em cada quatro pessoas acha o texto, a decisão do banco de dados precisa de 42% de chance de consulta para empatar, e não de 11%.

As pessoas procuram. Na pesquisa de Tang, três de cada quatro que faziam manutenção disseram consultar a documentação com frequência antes de mudar o sistema [@tang2007, p. 70]. Procuram, porém, no ponto em que a dúvida nasce: no programa, no alerta, na tela de configuração. Quase ninguém abre a pasta de decisões por curiosidade.

Por isso, uma hora gasta em levar o caminho até lá rende mais do que uma hora melhorando o texto. O número do ADR em um comentário ao lado da linha estranha custa dez segundos. É o investimento com o melhor retorno desta aula.

## Se compensa, por que não se faz?
Na pesquisa de Tang, o motivo mais citado para não registrar foi falta de tempo ou verba, com 60,5%. Falta de padrão veio depois, com 42%. Só 9,9% disseram que registrar não é útil [@tang2007, p. 67]. As pessoas acreditam no valor e não fazem.

A economia tem um nome para isso. O custo cai em quem escreve, hoje. O benefício vai para outra pessoa, depois. Jonathan Grudin descreveu o padrão em 1994, ao estudar por que ferramentas de trabalho em grupo fracassavam: a diferença entre quem faz o trabalho e quem recebe o benefício é o primeiro dos oito desafios da lista dele [@grudin1994]. Aviral Gupta e colegas aplicam a mesma leitura aos ADRs em 2026: quem projeta paga na hora, e quem mantém o sistema colhe depois [@gupta2026, p. 1].

::: exemplo O jogo em números
Uma equipe tem seis pessoas. Escrever um registro custa 1 hora a quem escreve e poupa 30 minutos a cada uma das outras cinco, ao longo do ano. O grupo ganha 2,5 horas e gasta 1. Quem escreve perde 1 e não recebe nada pelo próprio texto, porque já sabe o motivo. Se cada pessoa olhar só para a própria conta, ninguém escreve. As seis ficam pior do que se todas escrevessem.
:::

Daí saem três remédios, e nenhum deles é pedir mais disciplina.

1. **Dar benefício imediato a quem escreve.** Fowler aponta que o ato de escrever esclarece o pensamento, sobretudo em grupo, porque traz à tona divergências [@fowler2026]. Quem escreve *antes* de decidir recebe críticas a tempo de aproveitá-las. Quem escreve depois só paga.
2. **Reduzir $c$.** Um modelo curto, no lugar em que a pessoa já trabalha.
3. **Tornar o registro parte da entrega.** Se a mudança só é aprovada com o registro ao lado, o custo deixa de ser um favor.

O primeiro é o mais forte, e muda o momento da escrita. **O ADR rende mais como rascunho de decisão do que como certidão dela.**

# linhas
## Contexto: fato, suposição e previsão são três coisas
As linhas 3 e 4 do ADR 7 são fatos, e podem ser conferidas. Muitos contextos misturam três espécies de frase sem avisar:

| espécie | exemplo | como escrever |
|---|---|---|
| fato | em abril, 3 de cada 100 ativações falharam | número, data e onde conferir |
| suposição | o sistema central não vai mudar neste ano | "supomos que", e quem pode confirmar |
| previsão | o volume deve dobrar em dezembro | faixa, e quem estimou |

A separação importa porque as três vencem de modos diferentes. Um fato envelhece devagar. Uma suposição pode cair em uma tarde. Uma previsão tem data para ser conferida.

Nygard pede linguagem neutra nessa parte: forças técnicas, políticas, sociais e de projeto, descritas como fatos, com a tensão entre elas à vista [@nygard2011]. "Políticas" está ali de propósito. "A diretoria quer estrear antes do concorrente" é um fato que pesou. Se ficar de fora, a pessoa do futuro vai procurar uma explicação técnica que nunca existiu, e provavelmente vai inventar uma.

### A linha que ninguém queria assinar
O contexto completo do ADR 7, mais adiante, traz uma frase curta: "a tela nova estreia em 20 de maio". Ela teve três versões em um dia. Esta parte da história é a que não aparece no texto pronto.

| versão | quem defendeu | o que ela faz com quem lê |
|---|---|---|
| "A diretora Vera exigiu a estreia em 20 de maio" | Tomás | mostra de onde veio a pressão, e acusa |
| nada: tirar a linha | Lia | parece que o time escolheu esperar por gosto |
| "A tela estreia em 20 de maio, data da campanha das agências, confirmada por Vera" | ninguém, no começo | diz o fato, a causa e a quem perguntar |

Tomás tem uma razão boa e uma que ele demora a dizer. A boa: com mais três semanas, o time teria estudado como acelerar a ativação. Quem ler "não avaliada" sem saber da data vai achar que foi descuido. A outra aparece quando Lia insiste: "se der errado em julho, eu quero que esteja escrito".

Lia também tem duas. O registro fica em uma pasta que a auditoria abre, e pôr o nome da diretora ali, naquele tom, parece uma armadilha. E ela precisa de Vera no mês que vem. "Se eu publicar isso, ela nunca mais me conta por que uma data é uma data."

### Quando quem lê muda o que se escreve
Christopher Hood descreveu esse encontro entre transparência e medo de culpa na administração pública. Exigir registro aberto pode não mudar nada, pode ter efeitos colaterais e pode até **produzir o contrário**, com menos informação no papel [@hood2007]. É um artigo de argumento, lido no resumo, e não uma medida.

Há um número vizinho. Entre 950 gestores de um órgão público, 80% disseram ter tomado ao menos uma decisão **defensiva** no último ano, isto é, uma opção pior para a organização e mais segura para quem decide. A causa principal que os autores apontam é o modo como o time reage a uma falha: procurar o culpado ou procurar o motivo [@artinger2018]. Lemos o resumo. São respostas sobre si mesmo, e o estudo trata de decisões, e não de registros. A ligação com o ADR é da aula: um texto escrito para servir de prova esconde quase tanto quanto um texto calado.

### Cinco minutos no telefone
A saída não estava no texto. Lia liga. "Vera, estamos escrevendo por que a tela mostra 'pendente'. A data de 20 de maio pesou. Posso escrever que é por causa da campanha? E uma pergunta: com três semanas a mais, olharíamos uma opção que hoje fica de fora."

Vera demora a responder. "Ninguém me disse que a data custava alguma coisa." Ela explica que as agências já imprimiram o material. Adiar custaria caro, e ela mantém o dia 20. "Escreva. E escreva o que ficou de fora também."

A terceira versão nasceu ali. A data virou um fato conferível. "Não avaliada" ganhou um motivo. E a pergunta que faltava, **quanto custa esta data?**, foi feita a quem podia responder.

**O preço da escolha.** Tomás perdeu o seguro que queria: a frase não aponta para ninguém. Lia levou um pedido novo, o de avisar Vera sempre que uma data dela fechar uma opção, e isso dá trabalho. E se a campanha fosse segredo? O registro diria "prazo definido fora do time; motivo em local restrito, com Lia". O que ele não pode dizer é um motivo técnico que não existiu.

::: exercicio Escreva a pressão como um fato
Um time trocou de fornecedor de mapas porque o presidente da empresa prometeu isso em um jantar com o novo fornecedor. O rascunho do registro diz: "escolhido por ser mais robusto". Escreva a linha de contexto, em até três frases, e diga a quem você a mostraria antes de publicar.
:::
::: solucao
Uma versão: "O fornecedor foi definido pela presidência em 3 de junho, antes da comparação técnica. Não avaliamos outros. O time decidiu a partir daí como isolar o mapa, para que a troca futura custe pouco." Mostraria à presidência, ou a quem responde por ela, com uma pergunta: "há um motivo do negócio que deva constar?".

**Correção, de 0 a 5.** Tira o motivo falso (2). Diz quem definiu e quando, sem adjetivo e sem contar o jantar (1). Separa o que veio pronto do que o time decidiu (1). Mostra a frase à pessoa citada antes de publicar, e aceita corrigi-la (1). Suspeita de vantagem pessoal não se resolve em um ADR: existe o canal de ética.
:::

**Um degrau acima.** Quem é principal percebe quando os contextos de uma pasta só têm razões técnicas. Datas e preferências de quem manda existem em toda empresa; se nunca aparecem, alguém aprendeu a não escrevê-las. Uma diretora lê esse silêncio como notícia sobre ela. Vera soube do preço da própria data por um telefonema que quase não aconteceu. Ela passou a dizer, junto com cada prazo, **o que faria mudar o prazo**.

## Decisão: uma frase que alguém pode descumprir
"Mostraremos 'pendente' até a ativação ser confirmada" pode ser verificada. Alguém abre a tela e vê. "Vamos priorizar a transparência com o cliente" não pode. O teste é perguntar que mudança no sistema desrespeitaria o registro. Se nenhuma, o texto é uma intenção.

O MADR reserva um campo opcional para isso, a confirmação: como se verifica que a decisão está sendo cumprida [@madr4]. Uma parte dessa verificação pode virar teste automático, assunto de [aula:fitness].

## Alternativas: a anatomia de uma boa recusa
Uma recusa útil tem quatro elementos. O desafio da primeira passada pediu os quatro:

1. **O que a opção tinha de bom.** Se nada, ela era um espantalho.
2. **O fato que a derrubou.** De preferência, um que já esteja no contexto.
3. **De quem é o critério.** "Recusada pela segurança" é diferente de "recusada por nós".
4. **O que a traria de volta.**

O segundo elemento pede cuidado. Compare "recusada porque não atende à latência" com "recusada porque, no teste de 12 de março, respondeu em 900 ms, e o limite é 300". A primeira encerra a conversa pela autoridade. A segunda permite que alguém refaça o teste.

Existe uma recusa honesta que quase ninguém escreve: "não avaliamos". O conserto da primeira passada usa essa frase. Ela dá menos conforto na revisão e mais informação no futuro. **Uma opção não avaliada é uma porta aberta; uma opção mal recusada é uma porta pintada na parede.**

## Consequências: para quem, quanto e quando
Nygard insiste em listar todas as consequências, e não só as positivas [@nygard2011]. As linhas 6 e 7 fazem isso, e a 7 faz mais: nomeia quem paga, a pessoa que espera e o atendimento.

Três perguntas melhoram essa parte. Para quem piora? Quanto, com uma faixa? A partir de quando se saberá? "O atendimento recebe mais perguntas" vira "esperamos de 40 a 80 contatos a mais por semana; Yara confere em julho". Agora a consequência é uma previsão que pode falhar, e uma previsão que falha ensina.

## Quais campos merecem ficar
Cada campo de um modelo é uma aposta em uma pergunta futura. Davide Falessi e colegas testaram essa ideia em dois experimentos, com 75 estudantes de mestrado ao todo. O valor de cada tipo de informação mudava conforme a tarefa de quem lia. Guardar só o que tinha sido útil em pelo menos metade das vezes resultava em cerca de metade do documento completo [@falessi2013].

Isso dá um método para montar o modelo do seu time, melhor do que copiar o de outra empresa:

1. Liste as três situações em que alguém voltou a uma decisão no último ano. Por exemplo: um incidente, uma auditoria, uma pessoa nova.
2. Para cada uma, escreva a pergunta que a pessoa tinha.
3. Mantenha os campos que respondem a pelo menos uma das perguntas. Corte os outros.
4. Refaça o exercício em um ano.

Há um piso que não se corta: fato, escolha, recusa com motivo, o que piora. Sem eles, o texto deixa de ser o registro de uma escolha.

## Por que uma decisão por registro
A regra parece burocracia. Ela tem uma razão que se calcula.

::: lema Registros grandes vencem mais cedo
Se um registro contém $m$ decisões independentes, e cada uma muda em um ano com probabilidade $q$, a chance de o registro inteiro continuar válido depois de $t$ anos é $(1-q)^{mt}$. Ela cai a cada decisão acrescentada.
:::

::: demonstracao
Cada decisão resiste um ano com probabilidade $1-q$ e $t$ anos com probabilidade $(1-q)^t$. As $m$ juntas resistem com o produto, $(1-q)^{mt}$. Como $0 < 1-q < 1$, o valor diminui quando $m$ cresce.
:::

Suponha que cada decisão tenha 15% de chance de mudar em um ano, um número inventado. Com três decisões no mesmo registro, a chance de todas valerem depois de um ano é $0{,}85 \times 0{,}85 \times 0{,}85 = 61\%$.

| Decisões no registro | Tudo vale após 1 ano | Tudo vale após 3 anos |
|---|---|---|
| 1 | 85% | 61% |
| 3 | 61% | 23% |
| 6 | 38% | 5% |
| 12 | 14% | menos de 1% |

Com seis decisões no mesmo arquivo e 15% de chance de mudança por ano, depois de três anos quase nenhum registro está inteiro. A pessoa lê uma página em que quatro partes valem e duas não, sem saber quais. Com uma decisão por arquivo, o registro vence sozinho e é trocado sozinho.

O preço da regra é a fragmentação. Uma pasta com oitenta arquivos não mostra a forma do sistema. Van Heesch e colegas propõem, por isso, outras visões além do detalhe de cada decisão, como a das relações entre decisões e a da ordem no tempo [@heesch2012, p. 4]. Um índice com uma linha por registro já resolve boa parte.

## A corrente que ninguém desenha
Decisões se apoiam em decisões. Nygard já notava que as consequências de um registro tendem a virar o contexto dos seguintes [@nygard2011]. O problema aparece quando a primeira cai.

Priyabanta Sandulu, Islam Mesabah e Sebastian Vollmer estudaram isso em 2026, com 1.060 ADRs de 36 repositórios. Chamaram de **premissa** uma decisão anterior que, se fosse revertida, obrigaria a rever a atual [@sandulu2026, p. 2]. Em uma amostra de 60 registros, 58 premissas tiveram a classificação acordada. Em 16 delas, mais de uma em cada quatro, o texto do registro **não mencionava** a decisão em que se apoiava [@sandulu2026, p. 2].

```svg alt="Quatro caixas. O ADR 11 substitui o ADR 2. O ADR 5 se apoia no 2 e o cita. O ADR 9 também se apoia no 2, por uma linha tracejada, e não o cita" legenda="As setas azul e vermelha são o mesmo tipo de apoio. Uma busca por ADR 2 encontra o ADR 5. O 9 passa despercebido."
<svg viewBox="0 -10 400 292" font-family="system-ui"><rect y="-10" width="400" height="292" fill="#0f1419"/><rect x="16" y="20" width="150" height="58" rx="10" fill="#232b35" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="91" y="45" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 2</text><text x="91" y="65" font-size="15" text-anchor="middle" fill="#d3dde8">substituído</text><rect x="234" y="20" width="150" height="58" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="309" y="45" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 11</text><text x="309" y="65" font-size="15" text-anchor="middle" fill="#d3dde8">decisão nova</text><rect x="16" y="180" width="150" height="58" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="91" y="205" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 5</text><text x="91" y="225" font-size="15" text-anchor="middle" fill="#d3dde8">cita o ADR 2</text><rect x="234" y="180" width="150" height="58" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="309" y="205" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 9</text><text x="309" y="225" font-size="15" text-anchor="middle" fill="#d3dde8">não cita nada</text><path d="M234 49H176" stroke="#34d399" stroke-width="2.5"/><path d="M166 49l11 -6v12z" fill="#34d399"/><text x="200" y="14" font-size="15" text-anchor="middle" fill="#34d399">substitui</text><path d="M70 180V88" stroke="#6aaeff" stroke-width="2.5"/><path d="M70 78l-6 11h12z" fill="#6aaeff"/><text x="82" y="124" font-size="15" text-anchor="start" fill="#6aaeff">apoia-se em</text><path d="M270 180L146 86" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 6"/><path d="M137 79l12 2-7 9z" fill="#fb8b8b"/><text x="232" y="124" font-size="15" text-anchor="start" fill="#fb8b8b">apoio não escrito</text><text x="200" y="266" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">O ADR 9 ficou sem apoio, e ninguém soube</text></svg>
```

A classificação foi feita por dois modelos de linguagem e conferida em parte por uma pessoa, e os projetos são todos abertos. Os próprios autores buscaram também dependentes que ficaram velhos depois de uma troca e confirmaram poucos casos [@sandulu2026, p. 7]. O tamanho do estrago, portanto, não está medido. O risco é claro, e a prevenção custa uma linha: "apoia-se em ADR 2".

Escreva a ligação no registro **novo**, que ainda pode mudar. Quando o ADR 2 cair, uma busca por "apoia-se em ADR 2" devolve a lista do que rever.

## O caminho em volta do texto
O registro é o que sobra de um processo, e o processo decide a qualidade dele. O guia da AWS descreve um que cabe em uma reunião curta. Cada ADR tem um dono. A reunião começa com 10 a 15 minutos de **leitura em silêncio**, com comentários por escrito. Depois, o dono passa por cada comentário com o grupo. O resultado é um de três: aceito, volta para ajuste ou recusado, e a recusa leva o motivo, para evitar a mesma discussão no futuro [@awsadr].

A leitura em silêncio parece um detalhe. Ela resolve dois problemas de uma vez. Ninguém finge que leu. E quem fala menos em reunião tem o mesmo tempo que quem fala mais para apontar um defeito.

O teste de um bom processo é curioso: **de vez em quando, um ADR precisa ser recusado**. Se todos os registros da pasta foram aceitos na primeira leitura, eles estão sendo escritos depois da decisão, e a revisão virou carimbo.

## Quem aprova depende do alcance
O modelo britânico usa uma escada de quatro degraus: um time; vários times de um programa; um departamento; o governo inteiro. A orientação é decidir no degrau mais baixo possível e subir quando a decisão afeta quem está fora dele. A estrutura é recomendada em todos os níveis e obrigatória só para as decisões que atravessam órgãos [@govuk2025].

O curso usa uma escada de cinco. Ela é um **modelo original de Sophie Pyxis**, autora do curso, publicado no projeto [adr_hub](https://github.com/sophie-pyxis/adr_hub). Vem da experiência profissional dela, e não encontramos estudo que a compare com outra. Duas perguntas dão o nível. **Quem muda junto?** O alcance escolhe o degrau. **Quanto custa voltar?** Se for caro, a decisão sobe um.

```svg alt="Cinco faixas empilhadas. Da menor, embaixo, à maior, em cima: 1 operacional, um time; 2 componente, partes de um sistema; 3 plataforma, vários times; 4 estratégico, uma unidade de negócio; 5 princípio, a organização toda" legenda="A largura da faixa é o alcance. Cada bolinha é uma área que assina: uma até o nível 3, duas no 4, três no 5. A seta lembra que um desfazer caro sobe a decisão um degrau."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="14" y="14" width="372" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="26" y="35" font-size="16" font-weight="700" fill="#c084fc">5 princípio</text><text x="26" y="54" font-size="15" fill="#e6edf3">a organização toda</text><circle cx="368" cy="39" r="7" fill="#c084fc"/><circle cx="348" cy="39" r="7" fill="#c084fc"/><circle cx="328" cy="39" r="7" fill="#c084fc"/><rect x="14" y="72" width="320" height="50" rx="8" fill="#40243a" stroke="#f472b6" stroke-width="2"/><text x="26" y="93" font-size="16" font-weight="700" fill="#f472b6">4 estratégico</text><text x="26" y="112" font-size="15" fill="#e6edf3">uma unidade de negócio</text><circle cx="316" cy="97" r="7" fill="#f472b6"/><circle cx="296" cy="97" r="7" fill="#f472b6"/><rect x="14" y="130" width="264" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="151" font-size="16" font-weight="700" fill="#6aaeff">3 plataforma</text><text x="26" y="170" font-size="15" fill="#e6edf3">vários times</text><circle cx="260" cy="155" r="7" fill="#6aaeff"/><rect x="14" y="188" width="212" height="50" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="26" y="209" font-size="16" font-weight="700" fill="#34d399">2 componente</text><text x="26" y="228" font-size="15" fill="#e6edf3">partes de um sistema</text><circle cx="208" cy="213" r="7" fill="#34d399"/><rect x="14" y="246" width="170" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="26" y="267" font-size="16" font-weight="700" fill="#facc15">1 operacional</text><text x="26" y="286" font-size="15" fill="#e6edf3">um time</text><circle cx="166" cy="271" r="7" fill="#facc15"/><path d="M318 250V206" stroke="#facc15" stroke-width="2.5"/><path d="M318 196l-6 11h12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M318 250V206"/></circle><text x="318" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">Voltar é caro?</text><text x="318" y="290" font-size="15" font-weight="700" text-anchor="middle" fill="#facc15">Sobe um degrau.</text></svg>
```

Cada degrau tem quem aprova e o que a página precisa trazer. As exigências se somam: o nível 3 pede também o que o 2 pede. Preenchida para o Banco Alameda:

| nível e alcance | exemplo no banco | quem aprova | o que a página exige |
|---|---|---|---|
| **1 operacional**: um time, reversível | trocar a biblioteca de datas da tela | liderança técnica do time | registro curto |
| **2 componente**: vários componentes de um sistema | o ADR 7: a tela, a ativação e o aviso ao atendimento | liderança técnica do sistema | comentários de quem é vizinho, de preferência; há dado pessoal? |
| **3 plataforma**: vários times | um serviço único de avisos para todos os canais | arquitetura | comentários obrigatórios, custo básico, superfície de ataque (as portas novas por onde alguém pode entrar) |
| **4 estratégico**: uma unidade de negócio | trocar o fornecedor do cadastro de contas | arquitetura e gerência do negócio | custo total em 3 anos, análise de privacidade |
| **5 princípio**: a organização toda | "dado pessoal não entra em teste sem proteção" | arquitetura, negócio e jurídico | todos os campos, avaliação de impacto, trilha de auditoria, revisão anual |

O nível costuma ser descoberto em uma conversa. Tomás abriu o ADR 7 como nível 1: "é a nossa tela". Yara perguntou quem atenderia as ligações de quem visse "pendente". A tela, a ativação e o aviso ao atendimento mudavam juntos, e o registro passou ao nível 2. Nada na tela tinha mudado. Mudou quem precisava ser ouvido.

O segundo critério também aparece em coisa pequena. A biblioteca de datas é nível 1 enquanto só desenha a tela. Se ela passar a gravar datas em milhões de contas, trocar de ideia exige converter tudo, e a mesma escolha vira nível 2.

Duas regras sustentam a tabela. **O nível 1 não passa pela arquitetura.** Se passar, ela vira fila, e os times aprendem a decidir antes e registrar depois. **Quem aprova assina junto.** "A arquitetura não deixou" dá lugar a "a decisão foi esta, estas pessoas a assinaram, por este motivo".

### O que um programa confere, e o que fica com as pessoas
O `adr_hub` transforma parte do modelo em regra que o programa cobra. Lemos o código da versão 3, a que está em uso, em 30 de dezembro de 2026. Ele não é uma cópia da tabela, e as diferenças ensinam:

| assunto | no modelo | no projeto publicado |
|---|---|---|
| quem aprova | muda com o nível | igual em todos: outra pessoa, com permissão para aprovar; ninguém aceita o próprio registro |
| opções comparadas | a tabela não diz a partir de que nível | campo obrigatório a partir do 3 |
| custo | básico no 3, de três anos no 4 | campo obrigatório a partir do 4 |
| privacidade | pergunta no 2, análise no 4 | campo obrigatório a partir do 4 |
| evidência ligada | não é uma linha da tabela | sem ela, os níveis 4 e 5 não são aceitos |
| pedido de comentários | obrigatório a partir do 3 | existe como tipo de registro, e o programa não o exige |
| nível 5 | jurídico, avaliação de impacto, revisão anual | pede o mesmo que o 4 |

O projeto acrescenta uma regra que vale copiar: **um registro de nível menor não substitui um de nível maior**. Um time não derruba, sozinho, um princípio da organização. E o registro 0002 do próprio projeto avisa que a regra de aprovação deve mudar quando algum nível pedir duas pessoas ou um grupo com nome. Até lá, a assinatura do jurídico depende de gente que conhece a tabela. O programa vê se o campo tem texto. Se o nível está certo, só uma pessoa diz.

### Onde a escada para de ajudar
Outras respostas ao mesmo problema usam menos degraus. O governo britânico usa quatro, todos por alcance. A carta da Amazon aos acionistas separa só dois tipos de decisão, pela volta: a que não tem retorno pede método e consulta, e a que se reabre fica com uma pessoa ou um grupo pequeno [@bezos2016, p. 5]. O modelo desta aula junta os dois critérios, e paga por isso com mais regras. Em uma empresa estudada com quinze entrevistas, a escada que existia na prática tinha dois degraus: o time decidia sobre os seus componentes, e o que passava dele subia para grupos de arquitetura ou para um comitê técnico [@dasanayake2017, p. 5].

Regra demais tem custo medido. Bert George e colegas reuniram 25 estudos sobre regras que pesam sem ajudar, 20 deles no setor público. A relação com o desempenho da organização é negativa e pequena, −0,11 em uma escala que vai de −1 a 1. Com a satisfação e a motivação de quem trabalha, é de −0,15. E o peso é maior quando a regra foi criada **pela própria organização**, e não imposta de fora [@george2021, p. 17, 21 e 22 do manuscrito]. São, na maioria, respostas a questionários, que mostram associação. Nenhum estudo tratou de registros de decisão. O recado cabe aqui mesmo assim: esta escada é regra da casa, e cada degrau precisa merecer o lugar.

A cada trimestre, conte quantas decisões caíram em cada nível e quantos dias esperaram. Se quase tudo sobe para o 3, a descrição dos níveis está errada. Se ninguém usa o 4, junte-o a um vizinho. Uma empresa de três times pode começar com três degraus: um time, vários times, todo mundo. Os defeitos de quem usa mal a escada estão em [aula:antiadr]. O fórum que recebe as que sobem é assunto de [aula:board]; o prazo de cada nível, de [aula:relogiodecisao].

## O direito administrativo resolveu este problema antes
Há uma área que discute há mais de um século o que é uma decisão bem justificada: o direito público. O Estado decide sobre a vida das pessoas, e elas precisam poder contestar. A lei brasileira do processo administrativo federal exige que certos atos sejam **motivados**, com indicação dos fatos e dos fundamentos jurídicos. A motivação deve ser explícita, clara e congruente [@lei9784, art. 50].

Leia a exigência como quem lê um modelo de documento:

| o que a norma pede | onde aparece em um ADR |
|---|---|
| fatos e fundamentos [@lei9784, art. 50] | contexto |
| necessidade e adequação da medida, inclusive em face das possíveis alternativas [@lindb, art. 20, parágrafo único] | alternativas |
| consideração das consequências práticas [@lindb, art. 20] | consequências |
| decisões de colegiado motivadas em ata ou termo escrito [@lei9784, art. 50, § 3º] | registro, e não memória da reunião |
| circunstâncias que limitaram quem agiu [@lindb, art. 22, § 1º] | contexto da época |

A Lei de Introdução às Normas do Direito Brasileiro, a LINDB, ganhou esses artigos em 2018. O do artigo 20 é notável: a motivação precisa mostrar por que a medida é adequada **diante das alternativas**. Foi a peça que o modelo de Nygard deixou sem lugar próprio.

A doutrina acrescenta duas regras que qualquer equipe pode tomar emprestadas. Eugênia Cavalcanti as reúne na dissertação que defendeu na Universidade Federal de Pernambuco.

**O motivo vem antes ou junto.** A motivação deve ser anterior ou contemporânea ao ato. Depois, só em situação excepcional, e demonstrando que os motivos já existiam quando se decidiu [@cavalcanti2004, p. 32]. Um autor que ela cita trata como desleal ocultar os motivos e fabricá-los só quando a decisão é contestada [@cavalcanti2004, p. 26].

**O motivo declarado prende.** Pela teoria dos motivos determinantes, quem enuncia um motivo se vincula a ele: se o motivo não ocorreu, o ato perde a validade, mesmo quando havia liberdade para decidir [@cavalcanti2004, p. 29].

Traduzida para arquitetura, a segunda regra é exigente. Se o ADR diz "escolhemos por causa do custo" e o custo estava errado, a decisão perdeu o apoio. Ela pode até continuar boa. Só que precisa de outro motivo, escrito e datado, em outro registro. Trocar o motivo em silêncio não vale.

A comparação tem limites. A lei protege pessoas contra o poder do Estado e não se aplica ao ADR de uma empresa privada. Aqui ela é usada como fonte de ideias, e não como obrigação. Órgãos públicos têm deveres próprios de motivação, e a dúvida concreta é para a assessoria jurídica.

# quebre
## Motivos que aparecem depois do problema: o TSB
A aula [aula:tradeoff] contou a migração do banco britânico TSB, em 2018, pelo lado das opções. O mesmo relatório é o melhor caso público que encontramos sobre a falta de registro.

A investigação fez uma pergunta que um ADR responde: por que migrar quase tudo de uma vez? O relatório informa que não viu nenhuma evidência da época de que os riscos dessa escolha tenham sido apresentados ao conselho ou discutidos por ele [@slaughter2019, p. 63]. O banco afirmou que a escolha tinha se apoiado em aconselhamento externo. Não apontou documento que mostrasse isso [@slaughter2019, p. 63-64].

Sem documentos, restou perguntar às pessoas, anos depois. A justificativa mais comum foi que o dono da plataforma antiga não aceitaria fases. A apuração mostrou que ninguém tinha feito a pergunta formalmente. Algumas pessoas tinham ouvido isso de terceiros e acreditavam de boa-fé. Outras deveriam saber que não era assim [@slaughter2019, p. 66].

Houve ainda um piloto com clientes novos, previsto no plano de 2015. Ele teria posto a plataforma à prova com pouca gente. Saiu do plano no fim daquele ano, e o relatório conclui que os motivos da retirada não estão claros [@slaughter2019, p. 65]. Uma proteção importante sumiu, e não ficou nem uma linha dizendo por quê.

Um detalhe fecha o caso. Em uma mensagem de 2018, uma diretora escreveu a um colega que os documentos do conselho praticamente silenciavam sobre a razão de não ter migrado por produto [@slaughter2019, p. 67]. As próprias pessoas envolvidas sabiam onde estava o buraco.

::: exemplo O que uma página teria mudado
Não sabemos se um registro teria evitado a crise. É honesto dizer isso. Sabemos o que ele teria forçado. A linha "alternativa: migrar por fases; recusada porque o Lloyds não aceita" pede a pergunta seguinte: "onde está a resposta do Lloyds?". O valor do campo não está em guardar a resposta. Está em tornar visível que ela não existe.
:::

O relatório foi encomendado pelo conselho do próprio banco, feito por advogados, e o banco contestou a relevância desse ponto [@slaughter2019, p. 67]. Lemos o capítulo sobre a escolha e parte do sumário, e não as 262 páginas.

## A pasta que morre no quinto registro
O destino mais comum de um ADR é ser o último. Georg Buchgeher e colegas procuraram registros em projetos abertos no GitHub. O uso ainda era baixo e crescia a cada ano. Cerca de metade dos repositórios que tinham ADRs tinha só de um a cinco [@buchgeher2023]. O grupo lê isso como sinal de que a ideia foi experimentada e não adotada de vez. Onde o uso era sistemático, escrever era trabalho de duas ou mais pessoas, por um período longo.

O que diferencia? O estudo de Ahmeti, Linder, Groner e Wohlrab oferece pistas de dentro. Durante três meses, elas introduziram ADRs em dois times de uma empresa sueca, responsáveis por um sistema usado por 19 mil funcionários [@ahmeti2024, p. 5-6]. Compare o antes e o depois, em uma escala de 1 a 4:

| afirmação | antes (6 respostas) | depois (9 respostas) |
|---|---|---|
| temos orientação clara sobre o que documentar | 2,0 | 2,9 |
| estou satisfeita com o modo como documentamos | 2,5 | 3,1 |

Os números são pequenos demais para um teste, e os dois grupos não têm o mesmo tamanho [@ahmeti2024, p. 7-10]. Quatro observações valem mais do que as médias:

- **O modelo mudou por pedido do time.** Na oficina inicial, as pessoas pediram duas partes a mais: opções consideradas e etiquetas para busca [@ahmeti2024, p. 4].
- **Lembrar deixou de ser tarefa de alguém.** Uma pessoa disse gostar de não precisar mais guardar aquilo na cabeça [@ahmeti2024, p. 10-11].
- **O lugar decide o uso.** O registro guardado com o projeto é achado por quem mexe naquele serviço, e fica invisível para os outros times. O estudo não resolveu esse problema [@ahmeti2024, p. 12-13].
- **Faltou critério para o que registrar**, mesmo com sete orientações escritas [@ahmeti2024, p. 11-12].

O terceiro item merece ação imediata. Uma decisão que atravessa serviços precisa morar em um lugar comum e ser citada em cada um. A aula [aula:repositorio] trata desse lugar.

## Arrumar a história ou inventar uma história
Parnas e Clements defendem "fingir" o processo racional. A palavra incomoda, e a distinção que ela esconde é a mais importante desta aula.

Eles comparam com a matemática. Uma demonstração publicada é diferente da primeira que se encontrou: está limpa, na ordem que ajuda quem lê. Ninguém chama isso de fraude, porque quem lê quer saber se o teorema é verdadeiro, e não como foi a descoberta [@parnas1986, p. 10]. Um ADR pode fazer o mesmo com a **ordem**. Pode apresentar três opções lado a lado quando a terceira surgiu por acaso no corredor.

O que ele não pode é trocar os **motivos**. Compare:

| arrumar, legítimo | inventar, falso |
|---|---|
| pôr as opções em ordem de leitura | acrescentar uma opção que ninguém considerou |
| cortar as idas e vindas | dizer que houve teste, quando não houve |
| juntar três conversas em uma decisão | esconder que a escolha veio de cima |
| escrever depois, com a data em que se escreveu | escrever depois, com a data da decisão |

A última linha é um teste prático. Registros feitos depois são úteis, e às vezes são os únicos possíveis em um sistema antigo. O que não pode faltar é uma frase no alto: "escrito em março de 2027, a partir de mensagens e da memória de duas pessoas". Quem lê ajusta a confiança.

## O Brasil já testou um registro obrigatório de decisão
O que acontece quando um país inteiro manda registrar problema, alternativas e consequências? Há uma resposta parcial, e ela é brasileira.

Desde 2020, um decreto federal regula a análise de impacto regulatório, a AIR, feita antes de uma agência criar uma norma. O relatório precisa descrever as alternativas, **inclusive a de não fazer nada**, expor os impactos de cada uma, compará-las e indicar a sugerida com fundamento [@decreto10411, art. 6º]. É um ADR em escala de Estado, com regras melhores do que as de quase todas as empresas.

Flavio Saab, em tese na Universidade de Brasília, avaliou 21 análises feitas por agências federais em 2021, com notas de 0 a 5 transformadas em percentual [@saab2023, p. 19 e 54-57]. Compare a presença do campo com o que havia dentro:

| critério | nota média |
|---|---|
| identificou alternativas | 62% |
| considerou "não agir" | 56% |
| mostrou evidência dos impactos | 18% |
| analisou o risco das alternativas | 1% |

Todas as análises trouxeram alternativas. Muitas vezes, a opção de não agir foi eliminada cedo, com argumento superficial [@saab2023, p. 54]. O campo estava lá. A comparação, não.

As entrevistas da mesma tese dão dois motivos que qualquer empresa reconhece. Segundo algumas pessoas ouvidas, quem decide apoia a análise para se proteger de responsabilização futura, sem se importar com a qualidade dela [@saab2023, p. 80]. E a obrigatoriedade criou uma demanda maior do que as equipes conseguiam atender: parte dos relatórios saiu sem a qualidade desejada [@saab2023, p. 87].

São 21 casos de um ano só, avaliados por critérios que o autor escolheu na literatura. A prática pode ter melhorado depois. Ainda assim, a tese deixa um aviso para quem quer impor ADR a uma empresa toda. **Tornar obrigatório aumenta o número de documentos. O que aumenta a qualidade é alguém ler e devolver.** Comece pelas decisões caras, com leitura de verdade, e amplie quando houver gente para ler. A segunda frase é inferência da aula.

## Prestar contas muda o pensamento ou só a fala?
Muita gente defende o ADR com um argumento psicológico: quem sabe que vai se explicar pensa melhor. A pesquisa sobre prestação de contas é menos animadora do que o argumento.

Jennifer Lerner e Philip Tetlock revisaram essa literatura em 1999. As perguntas deles já trazem a dúvida: em que condições prestar contas reduz, não altera ou **aumenta** os vieses? Muda como as pessoas pensam, ou só o que dizem que pensam [@lerner1999]? Um ADR escrito para agradar uma comissão conhecida pode virar um exercício de adivinhar o que ela quer ler.

Welton Chang e colegas testaram duas formas de cobrança em um torneio de previsões, com mais de mil pessoas sorteadas em grupos, durante dez meses. Umas respondiam pelo **processo**, por pensar do jeito certo. Outras respondiam pelo **resultado**, por acertar. Quem prestava contas foi melhor do que quem não prestava. Entre os dois modos, cobrar o resultado rendeu previsões mais certeiras. Cobrar o processo fez as pessoas compartilharem melhor o que sabiam [@chang2017, p. 610].

Previsões são diferentes de arquitetura: têm resposta certa em semanas. A leitura para o ADR é da aula. Ele é um instrumento de prestação de contas pelo processo. Deve-se esperar dele o que essa forma rende, conhecimento compartilhado. Para acertar mais, falta a outra metade: **voltar às consequências previstas e conferir**. Um registro que nunca é comparado com o que aconteceu ensina a escrever, e não a decidir.

## Quando uma máquina escreve o registro
Se o custo é o obstáculo, a tentação é grande: gravar a reunião e pedir o ADR a um modelo de linguagem. Lucas Costa da Silva e Kiev Gama, da Universidade Federal de Pernambuco, construíram uma ferramenta assim e a testaram em cinco reuniões reais, quatro de estudantes e uma de um projeto de pesquisa em saúde [@silva2026, p. 4].

O resultado anima. De 23 decisões apontadas por quatro pessoas experientes, a ferramenta captou cerca de 18. Quem participou concordou com a decisão extraída em 52 de 55 avaliações [@silva2026, p. 5].

Os erros instruem mais. Em um registro, apareceu que o sistema deveria suportar mais de 5.000 usuários ativos por dia. Ninguém disse isso na reunião. O número veio de um ADR de **outro projeto**, usado como referência [@silva2026, p. 4]. Em outros, uma hipótese em discussão virou decisão aceita [@silva2026, p. 5].

Pense no que isso faz com o propósito do documento. Um contexto inventado e bem escrito é o pior caso possível: tem a autoridade do registro e nenhum fato por trás. E quem poderia desmentir é justamente quem vai sair do time.

Xiyu Zhou e colegas avaliaram cinco modelos escrevendo motivos para cem problemas de arquitetura. Dos argumentos que especialistas não tinham citado, cerca de dois terços foram considerados úteis, e entre 1,6% e 3,2%, enganosos [@zhou2025, p. 1]. A taxa parece baixa. Só que um argumento útil dado por uma máquina depois do fato **não é o motivo da decisão**. É uma razão possível, que se ajusta ao que foi feito. A demonstração do começo da aula vale para ela também.

Há um uso em que a ordem se inverte e o risco cai: a máquina pergunta e a pessoa responde. "Você citou custo; onde está o número?" "Que opção ficou de fora?" Ruoyu Su e colegas mostram outro uso promissor, o de conferir se o programa respeita registros já escritos. Os modelos foram bem quando a decisão era visível no programa e pior quando dependia de infraestrutura ou de conhecimento da organização [@su2026, p. 1].

## Quem perde com um bom registro
Um registro distribui poder, e vale olhar para quem fica sem ele.

- **Quem não estava na sala.** O ADR congela a versão de quem escreveu. Se o atendimento foi contra e não foi ouvido, o texto dirá "a equipe decidiu". Registre a discordância e o nome da área que discordou, com a concordância da pessoa.
- **Quem chega e quer mudar.** "Isso já foi decidido no ADR 12" pode encerrar uma conversa que o registro deveria abrir. O campo de revisão existe para proteger quem propõe a mudança.
- **Quem escreve em uma língua que não é a sua**, ou tem dificuldade com texto longo. Se a forma do texto virar medida de competência, ideias boas perdem para redações boas. Aceite rascunhos em tópicos, áudio transcrito e escrita a quatro mãos.
- **Quem é citado.** O histórico do projeto não se apaga. Dados de clientes, falhas de segurança ainda abertas e avaliações sobre pessoas não entram em um ADR. No lugar deles, ponha um link para o local restrito.
- **Quem errou.** Se o registro for usado para achar culpado, o próximo sairá vago. A LINDB manda considerar as circunstâncias práticas que limitaram a ação de quem decidiu [@lindb, art. 22, § 1º]. É uma boa regra para qualquer revisão de incidente.

::: limite O que a evidência permite prometer
Há boa evidência de que o motivo se perde e de que as pessoas não o reconstroem bem. Há um experimento com 75 estudantes de mestrado em que o valor de cada informação sobre o motivo depende da atividade que ela apoia [@falessi2013]. Não encontramos, nesta busca, estudo que compare times com e sem ADR por tempo suficiente para medir custo de manutenção ou incidentes. O estudo sueco durou três meses, e as próprias autoras dizem que foi pouco para avaliar a chegada de gente nova [@ahmeti2024, p. 11]. Defenda a prática pelo que se sabe. "Reduz em X% o custo" não tem fonte.
:::

# agora
## Um roteiro para o próximo registro
1. **Comece antes de decidir.** Abra o arquivo quando a dúvida aparecer, com a situação "proposto". Quem escreve antes recebe crítica a tempo.
2. **Escreva dois ou três fatos com número, data e onde conferir.** Marque o que é suposição.
3. **Liste as opções de verdade.** Para cada uma, o que tem de bom. Se houver só uma, pergunte se isto é uma decisão ou uma restrição.
4. **Escreva a decisão como uma frase que alguém possa descumprir.**
5. **Escreva o que piora, para quem e quanto.** Mostre essa linha à pessoa citada.
6. **Diga em que outros registros este se apoia.**
7. **Diga o que faria rever.**
8. **Peça leitura em silêncio, por escrito, a alguém de fora do time.** Uma pergunta só: "o que você não conseguiria explicar a outra pessoa depois de ler?".
9. **Aceite com data e nomes, e ponha o número do registro onde a dúvida vai surgir**: na descrição da tela, no alerta, na página do serviço.
10. **Marque a conferência.** Em três ou seis meses, compare as consequências previstas com o que aconteceu.

Quando **não** escrever: a escolha se desfaz em um dia e não vai parecer estranha a ninguém; ou ainda não há decisão, e o que existe é uma discussão. Não escreva também para se proteger. Um texto feito como defesa esconde justamente o que o futuro precisa saber.

## O ADR 7, completo
**ADR 7: mostrar a conta como pendente até a confirmação**

**Situação.** Nível 2, componente. Proposto em 4 de maio de 2026 por Lia (produto) e Tomás (engenharia). Aceito em 7 de maio por Nair, liderança técnica do sistema de contas, depois de ouvir Yara (atendimento). Apoia-se em: ADR 2, ativação feita pelo sistema central.

**Contexto.** Fatos: a ativação leva até um dia, conforme o painel de abril; 3 de cada 100 falharam no mês. Suposição: o sistema central não muda neste ano, a confirmar com a área dona dele. Pressão: a tela nova estreia em 20 de maio.

**Decisão.** Mostraremos "pendente" até a ativação ser confirmada pelo sistema central.

**Alternativas.** *Mostrar "aberta" ao receber o pedido.* Agrada na hora e reduz contatos. Recusada porque, com 3% de falhas, a conta sumiria da tela de algumas pessoas. Volta à mesa se as falhas caírem para menos de 1 em cada 1.000. *Não mostrar nada até ativar.* Não promete nada. Recusada porque pessoas repetem o pedido quando não veem retorno. Volta se houver aviso por mensagem na hora. *Acelerar a ativação.* Não avaliada: depende de outra área.

**Consequências.** Melhora: ninguém tenta usar uma conta que não existe. Piora: a pessoa espera até um dia; o atendimento deve receber de 40 a 80 contatos a mais por semana. Yara confere em julho.

**Rever se** a ativação passar a levar menos de um minuto, se as falhas caírem abaixo de 1 em cada 1.000 ou se os contatos passarem de 80 por semana.

São cerca de 250 palavras. Os números são inventados. A aula [aula:adrmodelo] constrói outro registro, do começo ao fim.

## O ADR 1: como este banco decide
O primeiro registro de uma pasta deveria ser sobre o próprio processo. Sem ele, cada ADR reabre a discussão sobre quem pode aprovar. Este também é fictício.

**Situação.** Nível 5, princípio: vale para o banco inteiro. Proposto por Lia (produto) e Tomás (engenharia). Aceito em 2 de março de 2026 pela gerência de arquitetura, pela diretoria de produtos e pelo jurídico.

**Contexto.** Em fevereiro, 11 decisões esperaram a mesma reunião, 9 dias em média. Sete envolviam um time só.

**Decisão.** Usamos os cinco níveis: operacional, componente, plataforma, estratégico e princípio. O time aprova o nível 1 sozinho. Quem propõe indica o nível, e quem aprova confirma. Um registro passa por proposto, em comentário e aceito ou recusado; depois, pode ser substituído ou aposentado. Ele fica na pasta do sistema, e os de nível 3 a 5 entram também no índice comum. Partes obrigatórias: fatos, opções com o motivo da recusa, o que piora e quem assina.

**Alternativas.** *Tudo passa pela arquitetura.* Dá uma visão única. Recusada: 7 de 11 esperariam sem precisar. *Cada time decide tudo.* Acaba com a espera. Recusada: 4 de 11 atingiam outros times.

**Consequências.** Melhora: a rotina sai no dia. Piora: a arquitetura às vezes descobrirá tarde uma escolha local de que discorda.

**Rever** em março de 2027, ou antes, se mais da metade das decisões de um trimestre subir ao nível 3.

## Registrar uma decisão antiga
Sistemas herdados chegam sem motivo nenhum. Dá para escrever um registro depois, desde que ele diga o que é. O método é de quem trabalha com arquivos: separar a fonte da interpretação.

| fonte | o que ela prova | cuidado |
|---|---|---|
| código e testes da época | o que foi feito, e quando | não diz por quê |
| mensagens e tarefas | o que alguém disse naquele dia | uma voz, talvez não a de quem decidiu |
| ata ou apresentação | o que foi mostrado | pode calar sobre o que se recusou |
| memória das pessoas | hipóteses e nomes | muda com o tempo e com o resultado |

Escreva cada motivo com um grau: **documentado** na época; **relatado** por duas pessoas que não combinaram; **deduzido** por quem escreve. E ponha a data de hoje. No caso do TSB, a justificativa mais repetida pelas pessoas era relatada por várias e não tinha documento. Era o sinal de que precisava ser conferida.

## Exercícios
::: exercicio Básico: classificar frases
Diga se cada frase é fato, suposição, previsão, decisão, recusa ou consequência. (a) "O fornecedor deve manter o preço em 2027." (b) "Guardaremos as fotos por 90 dias." (c) "Em maio, 12% dos envios falharam." (d) "O banco de grafos ficou de fora porque ninguém do time o opera." (e) "A pessoa precisará enviar a foto de novo se mudar de aparelho."
:::
::: solucao
(a) Suposição, disfarçada de previsão. Não há faixa nem quem estimou. Conserte com "supomos que", e com quem confirma. (b) Decisão: dá para descumprir. (c) Fato: tem número e mês; falta dizer onde conferir. (d) Recusa com motivo. O motivo é um fato sobre o time e muda se alguém for contratado, então vale escrever o que a traria de volta. (e) Consequência ruim, com quem paga identificado.
:::

::: exercicio Básico: consertar uma consequência
Reescreva: "A solução pode trazer algum impacto de desempenho."
:::
::: solucao
Uma boa versão: "A tela de extrato passa de 0,4 para cerca de 0,9 segundo em 95% das consultas, segundo o teste de 3 de junho. Quem sente mais é quem usa celular antigo. Medimos de novo em agosto; se passar de 1,2 segundo, revemos."

Ela troca "pode" por um valor, "algum" por uma faixa, e diz quem sente, quando se confere e o que faria mudar. Se ainda não há teste, escreva isso: "não medimos; o teste está marcado para 3 de junho".
:::

::: exercicio Intermediário: quando a escrita se paga
Um registro custa 90 minutos. Você acredita que haverá duas consultas, cada uma poupando 2 horas menos os 15 minutos de leitura. Com que chance de uso ele empata? O que muda se reconstruir o motivo errado causar, em um de cada cinco casos, um retrabalho de 40 horas?
:::
::: solucao
Cada consulta poupa 1,75 hora; duas poupam 3,5 horas. O empate está em 1,5/3,5 = 43%.

Com o retrabalho, o uso evita também 0,2 × 40 = 8 horas em média. O ganho vai para 3,5 + 8 = 11,5 horas, e o empate cai para 1,5/11,5 = 13%.

A resposta completa nota duas coisas. O erro raro e caro domina a conta, então vale discutir os 20% e as 40 horas antes de discutir os 90 minutos. E o ganho supõe que o registro será encontrado. Se só metade das pessoas o acha, o empate dobra, para 26%.
:::

::: exercicio Avançado: a corrente de premissas
Uma equipe tem quatro registros. ADR 1: um único banco de dados para todo o sistema. ADR 4: relatórios lidos direto desse banco, à noite. ADR 6: cópia de segurança uma vez por dia. ADR 9: cada serviço passa a ter o seu banco; substitui o ADR 1. O ADR 9 não cita os outros. O que precisa ser revisto? Escreva a linha que faltou.
:::
::: solucao
O ADR 4 se apoia no 1: com vários bancos, não há um lugar só para ler o relatório. Precisa ser revisto já, porque o relatório para de funcionar ou, pior, passa a trazer só parte dos dados sem avisar. O ADR 6 também se apoia, de um jeito menos visível. A cópia diária de um banco é um retrato coerente. Cópias de vários bancos, em horários diferentes, não são. O texto dele provavelmente não menciona o ADR 1. É uma premissa implícita, como as que Sandulu e colegas encontraram.

A linha que faltou no ADR 9: "substitui o ADR 1; obriga a rever o 4 e o 6; Ana responde pelos dois até 30 de setembro".

Uma objeção possível é que o ADR 6 continua válido, porque cada banco pode ter a própria cópia. É defensável se nenhum processo cruza dois serviços. A nota depende de dizer essa condição.
:::

::: exercicio Qualificação: três versões do mesmo motivo
**O caso, fictício.** Uma cooperativa de crédito envia o extrato aos associados por uma fila, com até seis horas de atraso. Uma associação de defesa do consumidor reclamou. A diretoria quer saber por que se escolheu assim, em 2023, e se pode mudar. Não há ADR. Você tem:

1. Uma mensagem de março de 2023, de quem liderava a engenharia: "vai por fila, o central não aguenta consulta de dia".
2. Uma apresentação de abril de 2023 à diretoria, com o título "Extrato moderno", que fala em economia de 30% e não menciona atraso.
3. A lembrança do diretor atual, que entrou em 2024: "foi exigência da auditoria".
4. Um teste de carga de fevereiro de 2023: o sistema central suportava o dobro do volume da época.
5. A pessoa que liderava a engenharia saiu e aceita conversar por 30 minutos.

Escreva o registro retrospectivo, em até uma página, e a recomendação à diretoria. Diga quais duas perguntas você faria na conversa.
:::
::: solucao
**O que os dados permitem.** Há um motivo *documentado na época*, o da mensagem: proteger o sistema central. Há um *documento que o contradiz em parte*: o teste mostrava folga. A economia aparece na apresentação e pode ter sido um motivo ou só o argumento de venda. A exigência da auditoria é um relato de quem não estava lá, sem documento. A apresentação à diretoria não menciona o atraso: a consequência ruim não foi mostrada a quem aprovava.

**Perguntas para a conversa.** "Você conhecia o teste de fevereiro quando escreveu a mensagem?" Ela separa engano de cautela: talvez o receio fosse do crescimento, e não do volume da época. "Que outra opção alguém defendeu, e por que caiu?" Evite perguntar "foi por causa da auditoria?", porque a pergunta oferece a resposta.

**Um registro aceitável** traz no alto "escrito em 2026, a partir de três documentos e uma conversa". Declara o motivo provável com o grau de cada fonte. Registra a contradição, sem resolvê-la por conta própria. E diz "não encontramos documento da auditoria; a área foi consultada em tal data".

**A recomendação** não depende de vencer a disputa histórica. O que importa para 2026 é medir a carga de hoje. Duas saídas são defensáveis. Repetir o teste e, com folga, consultar na hora. Ou manter a fila, reduzir o atraso e informar o horário do dado na tela, se a medição mostrar aperto. As duas precisam de um ADR novo, com a consequência para o associado escrita e mostrada à diretoria. Se há reclamação formal, a área jurídica entra antes da resposta.

**Correção, de 0 a 10.** Dois pontos por separar documentado, relatado e deduzido. Dois por não esconder o teste que contradiz a mensagem. Um por tratar o relato da auditoria como hipótese a conferir. Dois por perguntas que não sugerem a resposta. Um por notar que a consequência ruim não chegou à diretoria. Dois por uma recomendação apoiada em medição atual, e não no motivo antigo. Quem conta uma história única e bem amarrada, sem apontar a contradição, não passa de quatro.
:::

## Um estudo pequeno que dá para fazer
**Pergunta.** Ter as alternativas recusadas no registro muda o que uma pessoa nova propõe?

**Método.** Escreva dois registros do mesmo caso, idênticos, menos por uma parte: um traz duas alternativas recusadas com motivo, e o outro não. Sorteie qual cada participante lê. Depois apresente um pedido de mudança e peça uma proposta por escrito, em 20 minutos. Duas pessoas, sem saber qual versão foi lida, contam quantas propostas repetem uma opção já recusada sem citar fato novo, e quantas apontam que um fato mudou.

**Dado.** Com 30 pessoas em cada grupo, só um efeito grande aparece. Diga isso no plano, publicado antes da coleta.

**Ameaças.** Um caso escrito é mais limpo do que um sistema real. A pessoa que recebeu as alternativas pode repetir menos por obediência, e não por entendimento; por isso a segunda contagem importa tanto quanto a primeira.

**O que mudaria a prática.** Se o grupo com alternativas propuser menos *também* quando um fato mudou, o registro está inibindo revisões. Seria um motivo para dar mais destaque à condição de volta do que à recusa.

# lembrar
## O registro aceito pode mudar?
::: debate Imutável ou mantido em dia
**Não se mexe.** Nygard manda conservar o registro antigo e marcá-lo como substituído [@nygard2011]. Fowler diz que, uma vez aceito, o registro nunca deve ser reaberto nem alterado: outro toma o lugar dele [@fowler2026]. O guia da AWS trata os registros aceitos e os recusados como documentos imutáveis [@awsadr]. O argumento é histórico. Se o texto muda, perde-se a resposta à pergunta "o que se sabia naquele dia?".

**Mantém-se em dia.** A orientação do Reino Unido inclui um passo de revisar e **atualizar** o ADR com regularidade, para refletir mudanças no contexto ou nas consequências [@govuk2025]. O argumento é prático. Quem chega quer saber o que vale hoje, e não reconstruir uma corrente de cinco arquivos.

**Em que condição cada lado tem razão.** Eles respondem a perguntas diferentes. O testemunho precisa ser fixo; a orientação precisa ser atual. O conflito desaparece quando se separam as duas coisas. O registro fica como está. Um índice, com uma linha por decisão, diz o que vale hoje e aponta para o registro certo. Acrescentar uma nota datada no fim, sem tocar no texto, também preserva os dois. Esta conciliação é da aula. O que nenhuma das posições aceita é alterar o motivo antigo sem deixar rastro.
:::

O histórico do repositório guarda cada versão do arquivo, e por isso alguém pode dizer que a discussão é inútil. Ela não é. Ninguém compara versões sem ter um motivo para desconfiar. Um texto trocado parece original.

## O motivo cabe no papel?
::: debate O que se pode transmitir por escrito
**Não cabe, para Peter Naur.** Em 1985, ele defendeu que programar é construir uma teoria sobre como o programa se relaciona com o mundo. Essa teoria vive nas pessoas e não pode ser inteiramente expressa. O exemplo dele é um compilador. Um segundo grupo recebeu o programa comentado, muita discussão de projeto por escrito e conselhos de quem o fez. Mesmo assim, propôs extensões que destruiriam a força do desenho, e só a conversa com o grupo original mostrou isso. Anos depois, já sem essa conversa, a estrutura original ainda era visível e tinha perdido o efeito [@naur1985, p. 228-229]. A conclusão é dura: refazer a teoria de um programa só pela documentação é impossível [@naur1985, p. 235].

**Cabe o bastante, para Parnas e Clements.** Um ano depois, eles escreveram que anos mais tarde quem mantém o sistema encontraria as respostas nos documentos, incluindo as alternativas recusadas [@parnas1986, p. 10].

**Em que condição cada um tem razão.** Naur fala da compreensão que permite *estender* bem um desenho. Parnas fala de respostas a perguntas *específicas*. O teste de Tang fica entre os dois: com os motivos diante de si, as pessoas entenderam escolhas que tinham deduzido errado, e puderam até criticá-las. Um ADR responde "por que não mostramos 'aberta'?". Ele não ensina a pensar como a equipe que o escreveu.
:::

A consequência é prática. O registro não substitui a passagem de conhecimento entre pessoas. Ele a torna melhor: quem chega já leu o que está escrito e usa a conversa para o que não está. Se o time inteiro vai mudar, planeje semanas de trabalho em dupla, e não só uma pasta em ordem.

## O que ainda está em aberto
::: aberto Registros mudam o resultado de um sistema?
**Pergunta.** Times que registram decisões gastam menos para mudar o sistema dois anos depois? Miccio e colegas pedem estudos ao longo do tempo e em empresas, porque quase tudo o que se sabe vem de projetos abertos [@miccio2026, p. 14].

**Como investigar.** Em uma empresa com muitos times, introduza a prática em datas sorteadas e compare, antes e depois, o tempo de mudanças que atravessam decisões antigas. **Ameaça.** Times que aceitam participar já são mais organizados; o sorteio da data ajuda e não elimina isso. **Mudaria a conclusão** ver o mesmo ganho em times que só receberam uma hora semanal livre para conversar sobre o sistema: nesse caso, o que ajuda é o tempo, e não o documento.
:::

::: aberto Achar as premissas que ninguém escreveu
**Pergunta.** Dá para avisar que um registro ficou sem apoio quando a decisão de baixo cai? No estudo de 2026, o melhor modelo aberto escolhido antes do teste alcançou F1 de 0,756, uma medida que vai de 0 a 1 e combina acertos e omissões. Comparar palavras alcançou 0,466 [@sandulu2026, p. 1].

**Como investigar.** Rodar a busca em registros de empresas, com quem os escreveu dizendo quais premissas são reais. **Ameaça.** Os rótulos do estudo vieram de modelos de linguagem, que podem concordar no mesmo erro. **Mudaria a conclusão** descobrir que quem escreveu aponta premissas que nenhum modelo vê: seria sinal de que elas não estão no texto, e só uma pergunta feita na hora as captura.
:::

::: aberto De quem é o motivo que a máquina escreveu
**Pergunta.** Quando um modelo redige o ADR e a pessoa aprova, o motivo continua sendo o dela? Os estudos medem se a decisão foi captada e se o argumento é útil [@silva2026; @zhou2025]. Não encontramos, nesta busca, um que meça se a pessoa consegue, meses depois, defender o texto sem ele.

**Como investigar.** Dois grupos registram a mesma decisão, um escrevendo e o outro aprovando um rascunho automático. Três meses depois, cada pessoa explica a escolha sem consultar nada. **Ameaça.** Quem aprova com cuidado aprende também; é preciso medir o tempo de leitura. **Mudaria a conclusão** não haver diferença entre os grupos. Aí o argumento de que escrever organiza o pensamento perderia força, e a automação pareceria muito mais segura.
:::

## O que levar daqui
O sistema guarda a escolha. O registro guarda o que ela deixou para trás: os fatos daquele dia, os caminhos recusados e o preço aceito. Nenhum exame do sistema recupera isso, e a memória das pessoas dura menos do que o sistema.

Três hábitos fazem quase todo o trabalho. Escreva **antes** de decidir, porque é quando a escrita ajuda quem escreve. Escreva o que **enfraquece** a sua escolha, porque é o que mais falta. E **volte** às consequências previstas, porque é aí que a equipe aprende a decidir.

Quando estiver em dúvida sobre uma frase, pense em Noé. Ele chega em março, não conhece ninguém e tem uma boa ideia. **O registro serve para que ele não precise adivinhar, e para que possa discordar com um fato na mão.** As falhas mais comuns desses textos, e como consertá-las, são o assunto de [aula:antiadr].
