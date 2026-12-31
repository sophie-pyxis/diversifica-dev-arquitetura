# ideia
## Visão, ponto de vista e preocupação são três peças, e confundi-las custa caro
A primeira passada usou a palavra visão no sentido da norma internacional de descrição de arquitetura. Vale separar as três peças que ela põe em jogo, porque quase toda reunião ruim sobre "a versão para a diretoria" mistura duas delas.

Uma **preocupação** é um interesse que alguém tem no sistema: o custo, a segurança, a hora em que o ônibus sai. Um **ponto de vista** é um conjunto de convenções para responder a certas preocupações: que perguntas entram, que notação se usa, como se lê. Uma **visão** é o resultado de aplicar o ponto de vista a um caso. A dissertação de Ademir Costa Júnior, da Universidade Federal de Sergipe, resume assim os conceitos da edição de 2011 [@costajunior2020, p. 23]. A edição de 2022, que é paga e não foi lida para esta aula, manteve a base; o resumo de James Martin, citado na primeira passada, conta o que mudou.

| Peça | Na Viação Linha Azul | Dura quanto? |
|---|---|---|
| Preocupação | "Quem manda parar se der errado às 4h?" | Enquanto houver operação de madrugada |
| Ponto de vista | Uma página, com hora, nome e telefone no alto, sem sigla | Serve para esta troca e para as próximas |
| Visão | A folha do plantão para a D-12 | Até a D-12 acabar ou mudar |

A utilidade da separação aparece na segunda decisão. Sem ponto de vista, cada mudança começa de uma folha em branco. Com ele, a equipe discute uma vez como falar com o plantão e depois só preenche.

::: definicao Visão, nesta aula
Uma descrição **parcial** de uma decisão ou de um sistema, tirada de uma fonte comum segundo um ponto de vista declarado, para que uma pessoa determinada consiga **decidir, agir ou conferir** algo sem precisar do resto.
:::

A última parte é acréscimo da aula. Ela muda o critério de qualidade. Uma visão não é boa porque é curta, bonita ou completa. É boa se quem a lê faz o que faria caso tivesse lido tudo.

## Cada público usa um verbo
Pergunte o que a pessoa fará cinco minutos depois de ler. As respostas cabem em três verbos, e cada um pede um recorte diferente.

| Verbo | Quem, na D-12 | Precisa ver | Não perdoa |
|---|---|---|---|
| **Decidir** | Diretoria | Opções, preço, o que faria mudar de ideia | Descobrir depois um risco conhecido |
| **Agir** | Plantão, motoristas | Sequência, limite, quem chamar | Ter que interpretar |
| **Conferir** | Auditoria, engenharia vizinha | Critério, evidência, versão | Não conseguir refazer o caminho |

A mesma pessoa troca de verbo. A diretora decide em março e confere em junho. Por isso "visão da diretoria" é um nome fraco, e "visão para aprovar o gasto da D-12" é um nome bom. Ele diz quando a folha deixa de servir.

## Três maneiras de adaptar, com três riscos diferentes
Adaptar ao público junta três operações que convém fazer uma de cada vez.

**Recortar** é escolher que fatos entram. O risco é deixar de fora o que mudaria a decisão.

**Traduzir** é trocar as palavras e manter o fato. "Evento de passagem na versão 2" vira "outros sistemas precisam ser atualizados antes de agosto". O risco é o fato mudar no caminho.

**Emoldurar** é escolher a comparação que acompanha o fato. "Cada ônibus para um dia" e "cinco ônibus fora por dia, durante seis semanas" descrevem a mesma troca em uma frota de 150. O risco é empurrar a decisão sem dizer nada falso.

Os três riscos têm defesas próprias. Contra o recorte ruim, um teste de suficiência, que aparece na parte sobre a execução. Contra a tradução infiel, a conferência com o dono do fato. Contra a moldura, mostrar as duas.

## De onde veio a ideia de várias visões
A arquitetura de software herdou a ideia da engenharia, que nunca tentou construir um prédio com uma planta só. A história do padrão, do texto de Philippe Kruchten em 1995 até hoje, e a prova de que uma visão não se deduz de outra estão em [aula:lentes]. Aqui interessa o motivo que Kruchten deu no resumo: separar as preocupações de quem usa, de quem desenvolve, de quem opera e de quem gerencia [@kruchten1995, p. 1]. As visões nasceram por causa das **pessoas**, e não das notações.

Fora da tecnologia, outras áreas chegaram ao mesmo lugar por necessidade. A medicina criou material próprio para quem vai escolher um tratamento, diferente do prontuário. O mercado de capitais obrigou os fundos a produzir uma folha para quem investe, separada do regulamento. O serviço público brasileiro ganhou uma lei sobre a linguagem usada com a população. As três experiências foram medidas ou regulamentadas com mais cuidado que a arquitetura, e esta aula aproveita as três.

## Uma decisão com três visões por lei: a caixa de remédio
Existe um exemplo brasileiro que quase toda pessoa já teve na mão. O registro de um medicamento é uma decisão só, tomada pela Anvisa com base em um conjunto de provas. Dela saem documentos diferentes para públicos diferentes, e a norma diz como.

A RDC 47, de 2009, separa a bula **para o paciente**, com conteúdo resumido e linguagem apropriada, da bula **para o profissional de saúde**, com detalhe técnico. A diferença chega à letra: no mínimo 10 pontos na primeira e 8 na segunda. Há ainda versões em braile e em fonte ampliada, de 24 pontos, e a embalagem vendida no balcão leva a bula do paciente, enquanto a de uso restrito a hospital leva a do profissional [@rdc47, art. 4º, 5º, 27 e 28]. O texto lido é o republicado em 2010, e a norma foi alterada depois; quem trabalha na área confere a redação vigente.

Repare em quatro escolhas de projeto que cabem em qualquer empresa. A fonte é uma só, o dossiê aprovado. Cada visão tem **público declarado no título**. A forma muda com o momento de uso: quem lê em casa precisa de letra maior. E a visão certa viaja junto com o objeto, sem depender de a pessoa procurar.

O que essa separação conseguiu e o que não conseguiu aparece na parte sobre o que dá errado. É um dos poucos casos em que alguém mediu.

## Vizinhas que parecem visões
- **Resumo.** Encurta tudo na mesma proporção. Uma visão pode ser mais longa que o original em um ponto e ignorar outro por inteiro.
- **Painel.** Mostra o que muda todo dia. Uma visão de decisão tem data e perde a validade.
- **Perguntas frequentes.** Responde ao que já perguntaram. A visão responde ao que a pessoa deveria perguntar antes de decidir.
- **Uma folha só para todos.** É uma alternativa séria, e não um erro. Alguns artefatos funcionam porque cada grupo lê neles uma coisa, como discute [aula:catalogos]. A escolha entre os dois caminhos volta na última parte.

O exemplo mais conhecido desse outro caminho vem da arquitetura corporativa. Jeanne Ross, Peter Weill e David Robertson chamam de diagrama central uma figura de **uma página** com os processos principais, os dados compartilhados, as tecnologias que ligam tudo e os clientes mais importantes [@ross2006, p. 50-51]. O valor que eles relatam não está em informar. A figura dá às gerências algo concreto para discutir: na companhia aérea Delta, negociá-la ajudou a direção e a área de TI a chegar a um entendimento comum [@ross2006, p. 52]. São casos contados pelos próprios pesquisadores, sem empresas de comparação.

Na Viação Linha Azul, essa página teria vender passagem, rodar a linha e fechar o caixa; os dados de cartão, ônibus e viagem; e os validadores que ligam uns aos outros. Ela não substitui a folha da D-12, porque não traz preço nem hora de voltar atrás. Serve para Renan perguntar a Sônia: "o que falta aqui?".

# imagine
## O que a obra na rua mostra e o que ela esconde
**Onde acerta.** Os três papéis dizem coisas diferentes e nenhum mente. A passageira não precisa saber da ladeira, e a oficina não precisa saber onde fica o ponto.

**Onde engana.** Na história, está claro quem é cada público. Na vida, a maior falha é o papel que ninguém escreveu: o da pessoa cega que não lê cartaz, o da escola que perde o horário da saída.

**O que esconde.** Alguém decidiu que a passageira não precisava saber da ladeira. Se o freio falhar, ela terá motivo para perguntar por que ninguém contou. Todo recorte é uma decisão sobre o que o outro não vai saber, e merece uma linha escrita: "esta folha não trata de...".

# preveja
## Quem explica acha que foi entendido
Antes de medir se a visão funciona, a equipe costuma apostar que sim. A aposta tem um viés conhecido.

Boaz Keysar e Anne Henly pediram a pessoas que dissessem frases ambíguas tentando passar um sentido específico a quem ouvia. Depois, quem falou estimou se tinha sido entendido. A estimativa saiu alta de forma consistente. Observadores que sabiam da intenção e só escutavam não cometiam o mesmo exagero [@keysar2002]. A notícia da universidade sobre o estudo, com 40 pares, traz os números: quando as pessoas achavam que tinham sido entendidas, em 46% das vezes não tinham. E elas tinham sido avisadas de que as frases eram ambíguas [@schonwald2002].

Vinte anos depois, o mesmo grupo foi ao extremo. Pessoas falaram em chinês com ouvintes que não sabiam chinês. Quem falava superestimou o quanto era compreendido, mesmo informado disso. E quem ouvia achou que tinha entendido bem mais do que entendeu [@lau2022].

A segunda metade do resultado é a que assusta em uma reunião. "Ficou claro?" recebe "sim" de quem não entendeu, e a pessoa não está mentindo. Troque a pergunta por uma tarefa: "me diga o que você vai fazer na segunda-feira às 4h se o leitor não ligar".

::: limite Frases curtas em laboratório
Os estudos usam frases isoladas, sem conversa de volta. Uma reunião permite perguntar e corrigir. O que se leva daqui é a direção do erro, e não o percentual.
:::

## O formato pesa menos do que a discussão sobre ele
Equipes gastam horas escolhendo entre texto, desenho e slides. A pesquisa recomenda gastar menos.

Neil Ernst e Martin Robillard deram a 65 pessoas a documentação de um mesmo sistema em dois formatos, narrativa corrida ou documento estruturado, e fizeram perguntas sobre a arquitetura. Não encontraram associação significativa entre formato e qualidade da resposta. O que mais pesou foi a pessoa já conhecer o sistema por dentro, por ter visto seu código-fonte [@ernst2023, p. 1]. Participaram estudantes de duas universidades canadenses, com um editor de diagramas.

Rodi Jolak e colegas compararam desenho e texto em quatro experimentos com 240 estudantes. O desenho provocou mais discussão ativa e ajudou a lembrar dos detalhes. No **entendimento**, a diferença global não foi significativa [@jolak2020, p. 1 e 24]. Quando o texto foi reescrito com boa organização e com os motivos das escolhas, as pessoas passaram a lembrar mais e a discutir mais do que com o texto original.

| Pergunta | Resposta dos dois estudos |
|---|---|
| Desenho ou texto? | Desenho, se o objetivo é conversar e lembrar; no entendimento, sem diferença clara |
| Que estrutura de documento? | Não apareceu diferença |
| O que faz diferença, então? | O que a pessoa já conhece e o motivo escrito ao lado da escolha |

A terceira linha é a que muda a segunda-feira. Antes de escolher o formato, descubra o que o público já viu do sistema. E escreva o porquê: ele ajuda mesmo quando o formato é o errado.

## "Provável" é uma palavra diferente em cada cabeça
Na tradução, o erro mais comum está nas palavras de chance. A engenharia escreve "é improvável que a volta falhe". Quem escreveu pensava em 5%. Quem leu pode ter entendido um em cada quatro.

Bonnie Wintle e colegas testaram isso com 924 pessoas, usando a tabela oficial que os serviços de inteligência dos Estados Unidos adotam para traduzir palavras em faixas de número. Cada pessoa dizia que faixa de números a frase queria transmitir. Sem ajuda, essa faixa coincidia em média 32% com a oficial. Com a tabela completa a um clique de distância, 39%, e menos da metade das pessoas clicou alguma vez. Com o número entre parênteses, **no meio da frase**, a coincidência subiu para 66% [@wintle2019].

A lição de projeto é precisa: a definição precisa estar no lugar em que o olho passa. Glossário no fim do documento é o equivalente do clique que ninguém dá. Escreva "improvável (cerca de 5%)".

E assumir a dúvida em público custa menos do que se teme. Em cinco experimentos com 5.780 pessoas, um deles no site de notícias da BBC, mostrar a incerteza de um número reduziu pouco a confiança nele e em quem o divulgou. A queda apareceu sobretudo quando a incerteza vinha em palavras, e não em faixa numérica [@vanderbles2020]. A equipe que esconde a faixa "para não perder credibilidade" está pagando um preço alto por um ganho pequeno.

## Resumir economiza tempo e pode não mudar escolha nenhuma
Outra aposta comum: se a diretoria recebesse uma página clara, decidiria melhor. Existe um experimento que testou uma versão dessa ideia, com regra de verdade.

A comissão de valores mobiliários dos Estados Unidos autorizou os fundos a entregar um prospecto resumido no lugar do completo. John Beshears, James Choi, David Laibson e Brigitte Madrian deram um ou outro a pessoas que precisavam montar uma carteira. Quem recebeu o resumo terminou em 22,5 minutos, contra 31,2 de quem recebeu o texto completo. As escolhas foram as mesmas. E o erro mais caro continuou: mesmo com um mês de prazo, as pessoas escolhiam fundos com taxa de entrada alta [@beshears2009, p. 11-14].

Dá para ler de dois jeitos. O otimista: poupar nove minutos sem piorar nada é um bom resultado. O severo: se as pessoas erravam por não entender o que é uma taxa de entrada, encurtar o texto não ensina isso. **Uma visão curta resolve falta de tempo. Não resolve falta de conceito.** Quando o público não conhece a ideia, a folha precisa de uma frase a mais, e não de uma a menos.

# rodar
## Uma visão é suficiente quando o que falta não mudaria a decisão
A primeira passada distribuiu fatos por público e contou quantos cada um recebeu. Contar não diz se a folha serve. A pergunta certa é outra: **existe algo que ficou de fora e que faria esta pessoa escolher diferente?**

Dá para escrever isso com precisão. Chame de $\Omega$ o conjunto de situações possíveis. Em cada situação $\omega$, a pessoa bem informada escolheria $d(\omega)$. A visão $V$ mostra uma parte: ela transforma cada situação naquilo que aparece na folha, $V(\omega)$.

::: definicao Visão suficiente
$V$ é suficiente para a decisão $d$ quando duas situações que produzem a mesma folha pedem sempre a mesma escolha:

$$ V(\omega) = V(\omega') \;\Rightarrow\; d(\omega) = d(\omega') $$
:::

Lido ao contrário, o critério vira um teste que cabe em uma conversa. Tente imaginar dois mundos em que a folha sairia **igual** e a escolha certa seria **diferente**. Se conseguir, falta um fato.

A D-12 tem quatro fatos que podem ir para um lado ou para o outro: o custo cabe no orçamento, o risco de parada é baixo, a volta foi ensaiada, o cartão antigo já saiu de circulação. As regras de decisão abaixo são inventadas. A diretoria aprova se o custo cabe **e** se o risco é baixo ou, sendo alto, a volta foi ensaiada. Dá para experimentar os recortes no papel e ficar com os menores que servem.

Comece pela diretoria e escreva os mundos que a regra distingue. O cartão antigo não entra na regra dela, então pode ficar fora da lista.

| Custo | Risco | Volta | Escolha certa da diretoria |
|---|---|---|---|
| Cabe | Baixo | Ensaiada | Aprovar |
| Cabe | Baixo | Não ensaiada | Aprovar |
| Cabe | Alto | Ensaiada | Aprovar |
| Cabe | Alto | Não ensaiada | Adiar |
| Não cabe | Qualquer um | Qualquer uma | Adiar |

Suponha uma folha só com o custo. As quatro primeiras linhas chegam iguais à mesa, com a palavra "cabe", e a quarta pede outra escolha. O custo sozinho não decide. Junte o risco: a terceira e a quarta ainda chegam iguais. Só a volta separa as duas. Repita o exercício para cada público e o resultado é este.

| Público | Regra inventada | Menor folha que serve | O que acontece com um fato a menos |
|---|---|---|---|
| Diretoria | Aprova se o custo cabe e se o risco é baixo ou a volta foi ensaiada | Custo, risco e volta | Sem a volta, aprovar e adiar ficam com a mesma folha |
| Operação | Risco baixo: escala normal. Risco alto com volta ensaiada: plantão com volta. Senão, não começa | Risco e volta | Sem a volta, plantão e não começar ficam com a mesma folha |
| Engenharia | Um formato se o cartão antigo já saiu; dois, se ainda circula | Cartão | Sem ele, não há como escolher |

Olhe a linha da diretoria. A folha dela na primeira passada tinha dois fatos, o custo e a parada de um dia. Pela regra, ela precisa também saber se a volta foi ensaiada, um fato que todo mundo classificaria como "da operação". O desafio da primeira passada mostrou que faltava o risco. O teste mostra que, mesmo com o risco, ainda faltaria um. A fronteira entre "assunto de diretoria" e "assunto técnico" não segue o organograma. Segue a regra de decisão.

```svg alt="Dois mundos com o mesmo custo. Em um a volta foi ensaiada, no outro não. A folha sai igual e a decisão certa é aprovar em um e adiar no outro" legenda="Desça pelas duas colunas. As situações diferem, a folha sai igual, e a escolha certa é outra. Quando isso acontece, a visão é insuficiente. O fato que falta é o que separa os dois mundos."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Mesma folha, respostas opostas</text><rect x="12" y="44" width="182" height="84" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="103" y="66" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">mundo 1</text><text x="103" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">custo cabe</text><text x="103" y="112" font-size="15" text-anchor="middle" fill="#34d399">volta ensaiada</text><path d="M103 128L103 143" stroke="#94a3b8" stroke-width="2.5"/><path d="M103 152l-6 -11h12z" fill="#94a3b8"/><rect x="38" y="152" width="130" height="56" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="103" y="176" font-size="15" text-anchor="middle" fill="#1d2630" font-weight="700">folha</text><text x="103" y="197" font-size="15" text-anchor="middle" fill="#1d2630">custo cabe</text><path d="M103 208L103 225" stroke="#94a3b8" stroke-width="2.5"/><path d="M103 234l-6 -11h12z" fill="#94a3b8"/><rect x="38" y="234" width="130" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="103" y="256" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">aprovar</text><rect x="206" y="44" width="182" height="84" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">mundo 2</text><text x="297" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">custo cabe</text><text x="297" y="112" font-size="15" text-anchor="middle" fill="#fb8b8b">volta sem ensaio</text><path d="M297 128L297 143" stroke="#94a3b8" stroke-width="2.5"/><path d="M297 152l-6 -11h12z" fill="#94a3b8"/><rect x="232" y="152" width="130" height="56" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="297" y="176" font-size="15" text-anchor="middle" fill="#1d2630" font-weight="700">folha</text><text x="297" y="197" font-size="15" text-anchor="middle" fill="#1d2630">custo cabe</text><path d="M297 208L297 225" stroke="#94a3b8" stroke-width="2.5"/><path d="M297 234l-6 -11h12z" fill="#94a3b8"/><rect x="232" y="234" width="130" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="256" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">adiar</text><text x="200" y="186" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">=</text><text x="200" y="259" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">≠</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#e6edf3">Com risco alto nos dois, falta uma linha na folha.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M103 130V150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M297 130V150"/></circle></svg>
```

::: teorema Acrescentar fatos nunca estraga a suficiência, e a união serve a todos
Se $V$ é suficiente para $d$ e $W$ mostra tudo o que $V$ mostra, então $W$ é suficiente para $d$. Em consequência, se $V_1, \dots, V_n$ são suficientes para as decisões $d_1, \dots, d_n$, a folha que mostra tudo de todas é suficiente para cada uma.
:::

::: demonstracao
Suponha $W(\omega) = W(\omega')$. Como $W$ mostra tudo o que $V$ mostra, o que aparece em $V$ pode ser lido em $W$, e então $V(\omega) = V(\omega')$. Pela suficiência de $V$, $d(\omega) = d(\omega')$. Isso prova a primeira parte. A folha com tudo mostra o que cada $V_i$ mostra, e a primeira parte se aplica a cada uma.
:::

O teorema dá razão a quem defende o documento único: em termos de informação, ele nunca é pior. O argumento contra ele é outro. Quarenta páginas às 4h são suficientes no papel e insuficientes na prática, porque a pessoa não chega até o fato. **Suficiência limita por baixo; atenção limita por cima.** A boa visão mora entre as duas.

::: limite O que o teste não vê
Ele supõe que você conhece a regra de decisão do público. Quase sempre ela não está escrita, e perguntar "que resposta faria você dizer não?" é a forma de descobri-la. Ele também trata todo erro como igual. Na vida, uma folha que falha em uma situação rara e barata pode ser boa o bastante. E o menor recorte nem sempre é único: se dois fatos andam sempre juntos, qualquer um dos dois serve, e a escolha fica com o que o público entende melhor.
:::

## Quando só cabem três linhas, qual delas vale mais?
O teste de suficiência responde sim ou não. A folha real tem tamanho, e alguma coisa vai ficar de fora. Para escolher, dê a cada fato um preço: quanto se espera perder se ele for ruim e quem decide não souber.

É uma multiplicação de dois números, a chance e a perda. Os números abaixo são palpites inventados para a D-12, em milhares de reais.

| Linha da folha | Fato | Chance de ser ruim | Perda se ninguém avisar | Quanto vale a linha | Perda que ainda sobra |
|---|---|---|---|---|---|
| 1 | Volta não ensaiada | 30% | 400 | 120 | 155 |
| 2 | Outros sistemas atrasam | 40% | 200 | 80 | 75 |
| 3 | Fornecedor encerra o suporte | 90% | 50 | 45 | 30 |
| 4 | Greve na semana da troca | 5% | 600 | 30 | 0 |
| 5 | Marca do aparelho muda | 50% | 0 | 0 | 0 |

Quanto vale a linha é a chance vezes a perda. Sem folha nenhuma, a perda esperada é 120 + 80 + 45 + 30 + 0 = 275 mil. Cada linha escrita desconta a sua parte.

Três linhas eliminam 245 dos 275 mil. A quarta vale 30. A quinta, a marca do aparelho, não vale nada para esta decisão, mesmo que renda a conversa mais animada da reunião: se mudar a marca não muda a escolha, a linha é decoração.

A conta inverte uma ordem conhecida. O fim do suporte é quase certo, com 90% de chance, e por isso costuma abrir as apresentações. Ele fica em terceiro, porque a perda é pequena. A volta não ensaiada tem 30% e fica em primeiro. **Ordene pela consequência de não saber, e não pela certeza do fato.**

Duas ressalvas. A soma supõe que as perdas não se misturam, e muitas se misturam: outro sistema atrasado **e** volta não ensaiada pode custar mais que os dois separados. E a greve, com 5% de chance, some da folha de três linhas embora traga a maior perda isolada. Para esse tipo de fato, guarde um espaço fixo: "o pior que pode acontecer, mesmo improvável".

## Quem escolhe o que mostrar consegue mover a decisão sem mentir
Até aqui, quem fez a folha queria que o outro decidisse bem. Suponha agora que a equipe quer muito que a D-12 seja aprovada. Ela não vai mentir. Só vai escolher que ensaio fazer antes da reunião.

Emir Kamenica e Matthew Gentzkow mostraram em 2011 até onde isso vai. No exemplo que abre o artigo, uma promotora precisa apresentar o resultado completo da investigação que escolheu. A juíza sabe que ela quer condenar e raciocina corretamente. Sabe também que 30% das pessoas acusadas são culpadas. Com a investigação bem desenhada, 60% são condenadas [@kamenica2011, p. 2591].

Leve isso para a viação. Diga que 40% dos planos como este são seguros e que a diretoria aprova quando a chance de o plano ser seguro chega a 70%. Um ensaio perfeito separaria os bons dos ruins, e ela aprovaria 40% das vezes. Um ensaio mais "generoso", que sempre passa os planos seguros e também passa alguns inseguros, aprova mais. A tabela traz o melhor ensaio para quem quer o sim, em quatro situações.

| Planos seguros | Chance exigida | Inseguros que passam | Aprovação com esse ensaio | Aprovação com ensaio perfeito |
|---|---|---|---|---|
| 40% | 70% | 29% | 57% | 40% |
| 40% | 90% | 7% | 44% | 40% |
| 60% | 70% | 64% | 86% | 60% |
| 30% | 50% | 43% | 60% | 30% |

Refaça a primeira linha com 100 planos. Os 40 seguros passam. Para que eles sejam 70% dos aprovados, os aprovados precisam ser 40 ÷ 0,70, cerca de 57. Então cabem 17 inseguros entre os 60, ou 29%. A última linha é a da juíza: 30% viram 60%.

Na primeira linha, a aprovação sobe de 40% para 57%. A diretoria recebe um resultado verdadeiro, sabe como o ensaio foi feito e ainda assim aprova planos que não aprovaria se visse tudo. Existe um teto para essa manobra, e ele cabe em uma fração.

::: teorema O teto da persuasão honesta
Se a chance inicial de o plano ser seguro é $p$ e a diretoria exige chance de pelo menos $t$, com $p < t$, nenhum ensaio honesto leva a aprovação acima de $p/t$.
:::

```svg alt="Duas barras de 100 planos. Com ensaio perfeito, 40 aprovados, todos seguros. Com ensaio escolhido, 57 aprovados, 17 deles inseguros" legenda="Cada barra tem 100 planos. Em verde, os seguros aprovados; em vermelho tracejado, os inseguros aprovados. A linha amarela é o teto do teorema: com exigência de 70%, nenhum ensaio honesto passa dali."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">De cada 100 planos, quantos passam?</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#e6edf3">ensaio perfeito</text><rect x="20" y="66" width="360" height="38" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="20" y="66" width="144.0" height="38" rx="6" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="92.0" y="91" font-size="15" text-anchor="middle" fill="#e6edf3">40 seguros</text><text x="300" y="91" font-size="15" text-anchor="middle" fill="#a9b7c6">60 recusados</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#e6edf3">ensaio escolhido por quem quer o sim</text><rect x="20" y="150" width="360" height="38" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="20" y="150" width="144.0" height="38" rx="6" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="92.0" y="175" font-size="15" text-anchor="middle" fill="#e6edf3">40 seguros</text><rect x="164.0" y="150" width="61.2" height="38" fill="#fb8b8b" fill-opacity=".45" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 3"/><text x="194.6" y="175" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">17</text><text x="304" y="175" font-size="15" text-anchor="middle" fill="#a9b7c6">43 recusados</text><text x="217" y="212" font-size="15" text-anchor="end" fill="#fb8b8b">inseguros aprovados</text><path d="M225 141V200" stroke="#facc15" stroke-width="3" stroke-dasharray="4 4"/><text x="234" y="212" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">teto</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">Nenhum resultado foi falsificado.</text></svg>
```

::: demonstracao
Seja $A$ a probabilidade total de aprovação. A diretoria só aprova diante de resultados em que a chance de ser seguro é pelo menos $t$. Juntando todos esses resultados, a probabilidade de "aprovado e seguro" é pelo menos $tA$. Ela não pode passar da probabilidade de ser seguro, que é $p$. Então $tA \le p$, isto é, $A \le p/t$.
:::

Para $p = 0{,}40$ e $t = 0{,}70$, o teto é $0{,}571$, o valor da tabela. Repare no que a fração diz: quanto mais exigente quem decide, menor o espaço para manobra. E quando a diretoria exige 90%, a folga cai para 4 pontos.

O remédio prático sai do próprio modelo. A vantagem de quem apresenta vem de escolher o ensaio **em silêncio**. Combine antes, com quem decide, que prova será feita e que resultado significa "não". Uma pergunta resolve metade dos casos: "este teste poderia ter dado errado? O que vocês fariam?".

::: limite O que o modelo supõe
Todos raciocinam com perfeição e conhecem as chances de partida. Nenhuma diretoria é assim. O resultado vale como alerta por um motivo simples de dizer: se a manobra funciona até com quem não erra, funciona com quem tem pressa.
:::

## Dar um ensaio a quem discorda muda a conta
Fixar o critério antes é uma defesa. A outra é não deixar um lado só escolher a prova. Volte à primeira linha da tabela: de cada cem planos, 57 são aprovados, 40 deles seguros e 17 não.

Suponha que uma pessoa que desconfia do plano, da auditoria ou da garagem, possa refazer a verificação de uma parte dos aprovados, sorteada, com um ensaio que não erra. Se ela verifica metade, espera-se que caiam entre 8 e 9 dos 17 inseguros. A chance de um plano que passou por tudo ser seguro sobe de 70% para $40/(40 + 8{,}6) \approx 82\%$. Se verifica todos, sobra a separação perfeita, e a manobra acaba.

O sorteio tem um segundo efeito, que a conta não mostra. Quem desenha o primeiro ensaio sabe que pode ser verificado. Passar um plano inseguro deixa de ser um ganho certo e vira uma aposta com o próprio nome. Por isso a verificação não precisa ser grande. Ela precisa ser **sorteada e feita por quem não ganha com o sim**.

Em uma decisão única, como a D-12, não há o que sortear. O equivalente é entregar metade da agenda do ensaio a quem é contra: "escolha você o ônibus, a hora e a falha". Se a equipe resiste a esse convite, a diretoria acaba de aprender alguma coisa.

## Quantas folhas valem o trabalho de manter?
O documento único é suficiente para todos, e cada folha a mais dá trabalho. Existe um ponto em que separar compensa, e uma conta grosseira ajuda a achá-lo.

Chame de $n_i$ o número de leitores do público $i$ e de $L_i$ as linhas de que ele precisa. O documento único tem $U$ linhas, a união de todas. Se ler uma linha leva $r$ minutos e manter uma folha a mais custa $m$ minutos por versão, separar em $k$ folhas compensa quando

$$ r \sum_i n_i \,(U - L_i) \;>\; m\,(k-1) $$

O lado esquerdo é o tempo que as pessoas gastam lendo o que não usam. O direito é o trabalho extra de quem mantém.

| | Leitores e linhas | Um documento de 27 linhas | Três folhas | Diferença |
|---|---|---|---|---|
| Viação inteira | 8 da diretoria (10), 40 do plantão (8), 12 da engenharia (15) | 13,5 h | 4,8 h | 8,7 h poupadas |
| Projeto pequeno | 5 de cada, mesmas linhas | 3,4 h | 1,4 h | 2,0 h poupadas |

Os números são inventados, com meio minuto por linha. Se manter cada folha extra custa três horas por versão, duas extras custam seis. Separar vale a pena no primeiro caso e não vale no segundo. O número de leitores e a frequência das versões decidem mais do que a vontade de agradar.

A conta trata todos os minutos como iguais, e eles não são. Um minuto perdido às 4h40, com sete ônibus parados, pesa mais que uma hora de leitura na véspera. Quando existe um público que age sob pressão, faça a folha dele mesmo que a conta diga não, e deixe os outros dividirem o documento comum.

## Quantas cópias da data você aguenta manter?
A data copiada da primeira passada ficou velha em dois de três documentos. Se cada cópia tem 10% de chance de ser esquecida em uma mudança, três cópias dão $1 - 0{,}9^3 \approx 27\%$ de chance de alguma ficar errada. Com oito, 57%. A conta supõe esquecimentos independentes e só serve para dar a escala.

Ela justifica guardar o fato uma vez. Não resolve o caminho de volta. Quando a operação corrige a hora na folha dela, essa correção precisa chegar à fonte, e há jeitos certos e errados de fazer isso. As leis desse caminho de ida e volta são assunto de [aula:tradutor]. Para a D-12, uma regra modesta serve: **ninguém corrige a visão; corrige-se o fato, e a visão é gerada de novo**.

# linhas
## Cada linha da fonte precisa de quatro companheiras
A lista de fatos da D-12 trazia o texto e os públicos. Para aguentar um projeto de verdade, cada fato pede mais quatro informações, e cada uma evita um tipo de briga.

| Campo | Exemplo | Que briga evita |
|---|---|---|
| Dono | Lia, operação | "Quem disse isso?" |
| Data e versão | 12/03, versão 3 | "A minha folha diz outra coisa" |
| Certeza | Medido, estimado ou combinado | "Vocês prometeram" |
| Verbo do público | Diretoria decide; plantão age | "Por que me mandaram isto?" |

O campo da certeza é o mais esquecido. "Cada ônibus para por 1 dia" pode ser a média de um ensaio com três ônibus ou a promessa do fornecedor. Na folha do engenheiro, a diferença aparece em uma nota. Na da diretoria, ela some, e a estimativa vira compromisso. O caso mais conhecido desse apagamento é o do slide sobre o ônibus espacial Columbia, contado em [aula:mamensageiro]: a frase que dizia o tamanho da ignorância estava lá, no fim da página e em letra pequena.

## Quatro regras que ligam as folhas entre si
Guardar o fato uma vez impede a data errada. Não impede que duas folhas, ambas atualizadas, digam coisas incompatíveis. A norma chama de **correspondências** as relações entre partes da descrição, e de regras de correspondência as frases que elas precisam cumprir. Escreva poucas, em português, e confira antes de publicar.

| Regra | Como conferir na D-12 | O que ela pega |
|---|---|---|
| Todo fato citado em duas folhas tem o mesmo número e a mesma certeza | Buscar a etiqueta do fato, como F3, nas três folhas | "40 minutos" sem dizer que foi um ônibus só |
| Toda promessa da folha da diretoria aponta para quem a cumpre em outra folha | "Volta garantida" tem horário e nome na folha do plantão? | Promessa sem dono |
| Todo limite técnico que muda uma ação aparece na folha de quem age | O limite de quatro ônibus está na folha do plantão? | O dado que existia e não chegou |
| Todo risco escrito em qualquer folha aparece na lista comum | Comparar a lista comum com as três folhas | O risco que só a engenharia conhece |

As duas primeiras uma ferramenta confere. As duas últimas pedem alguém que conheça o trabalho. Quanta incoerência é tolerável enquanto se corrige, e por que zerar tudo pode ser um erro, está em [aula:lentes].

Repare na terceira. Ela é a que mais salva e a que menos aparece em modelos prontos, porque atravessa a fronteira entre quem sabe o limite e quem sofre a consequência.

## A ficha do ponto de vista, preenchida
O ponto de vista é a parte que se reaproveita. Uma página resolve. Esta é a do plantão da viação, com dados fictícios.

| Campo | Ponto de vista "plantão da madrugada" |
|---|---|
| Quem lê | Quem coordena a garagem entre 22h e 6h |
| Em que momento | Em pé, com barulho, talvez pelo celular |
| O que faz depois | Continua, para ou volta ao aparelho antigo |
| Perguntas que respondemos | Como sei que deu errado? Até que horas posso voltar? Quem decide comigo? |
| O que mudaria a escolha | Hora, quantidade de ônibus já trocados, volta ensaiada |
| Convenções | Uma folha; hora no alto; verbos no imperativo; nenhum nome de sistema |
| De onde saem os fatos | Registro da D-12, gerado na véspera |
| O que esta folha não mostra | Custo e contrato. Estão na folha da diretoria |
| Como testamos | Duas pessoas do turno seguem a folha em um ônibus parado |
| Dona | Lia; revista a cada troca de aparelho |

Três campos merecem defesa. **O que mudaria a escolha** é o teste de suficiência em forma de pergunta. **O que esta folha não mostra** transforma uma omissão em informação: quem lê sabe que existe algo e onde está. **Como testamos** separa quem escreveu de quem julga.

## Uma boa folha de decisão se parece com material de paciente
A medicina enfrenta o problema da diretoria todos os dias: uma pessoa sem formação técnica precisa escolher, com consequências, entre opções que não domina. Há décadas ela testa material feito para isso, chamado de **apoio à decisão do paciente**.

A revisão Cochrane atualizada em 2024 reuniu 209 estudos com sorteio e 107.698 participantes. Comparado ao cuidado usual, o material aumentou o conhecimento em 11,9 pontos em uma escala de 100, com intervalo de 10,6 a 13,2 e certeza alta. Quase dobrou a chance de a pessoa perceber corretamente os riscos (1,94 vez, de 1,61 a 2,34) [@stacey2024].

A própria definição do material serve de roteiro. No mínimo, ele torna a decisão explícita, traz as opções com benefícios e danos e ajuda a pessoa a perceber o que importa para ela [@stacey2024]. Compare com a página que sua diretoria recebeu na última vez. Costuma haver muito sobre a solução e pouco sobre as três coisas:

1. **Qual é a decisão?** "Aprovar 900 mil em 18 meses para trocar os validadores, até 30 de março." Uma frase, com prazo.
2. **Quais são as opções, incluindo não fazer nada?** Cada uma com ganho, perda e chance, na mesma unidade.
3. **O que está em jogo para quem decide?** "Se previsibilidade pesa mais que custo, a opção B ganha."

::: limite Paciente não é diretoria
Os estudos são sobre tratamentos e exames. A pessoa escolhe para si, com tempo e sem plateia. A transferência é uma analogia desta aula, com um motivo: o problema de informação é parecido. Faça a sua medida: pergunte a três pessoas, dois dias depois, quais eram as opções.
:::

## Na passagem de turno, uma ordem fixa ajudou
O plantão da viação lembra outro momento da medicina: a troca de equipe em um hospital, quando a informação sobre cada pessoa internada muda de mãos em minutos.

Amy Starmer e colegas acompanharam nove hospitais antes e depois de um programa que padronizou essa passagem, com uma sequência fixa para fala e texto, treinamento e observação. Em 10.740 internações, os erros médicos caíram 23%, de 24,5 para 18,8 por 100. O tempo de trabalho não piorou [@starmer2014].

O estudo compara antes e depois, sem hospitais de controle, e o programa tinha várias partes. Não dá para creditar tudo à sequência. O que ele sustenta é modesto e útil: a ordem combinada foi parte de um conjunto que funcionou, e não atrasou ninguém. Uma folha de plantão com os mesmos campos, na mesma ordem, em toda decisão, poupa a pessoa de procurar às 4h.

## Mostre o mesmo número de dois lados
Frases equivalentes podem levar a escolhas diferentes. O experimento mais famoso pede que se escolha entre programas contra uma doença, descritos em vidas salvas ou em mortes. Nikolay Rachev e colegas o repetiram com 88.181 pessoas de 47 países, entre março e maio de 2020. O efeito apareceu, maior que o habitual, e variou bastante de um país para outro [@rachev2021]. Eles lembram que repetições anteriores, com 6.344 pessoas em 36 amostras, tinham dado um tamanho de 0,62 em uma medida padronizada, menor que o do estudo original.

Os mesmos autores fazem uma ressalva que evita exagero. O efeito não se ligou ao cumprimento das medidas de saúde, e eles sugerem que mudar a moldura de mensagens públicas pode ter alcance limitado [@rachev2021].

Para a sua folha, a defesa custa uma linha. Escreva os dois lados:

- "95% dos cartões antigos continuam valendo por 90 dias; **5%, cerca de 4 mil pessoas, precisam trocar antes**."
- "Cada ônibus para um dia; **são cinco fora por dia, durante seis semanas**."

```svg alt="À esquerda, um ônibus e a frase 1 dia parado. À direita, seis fileiras de cinco blocos e a frase 6 semanas com 5 parados por dia" legenda="Os dois quadros descrevem a troca de 150 aparelhos, cinco por dia. Cada bloco amarelo é um dia útil com cinco ônibus fora. Quem recebe só um dos quadros imagina outro projeto."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A mesma troca, duas frases</text><rect x="12" y="44" width="182" height="170" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">por ônibus</text><g fill="none" stroke="#6aaeff" stroke-width="3"><rect x="66" y="96" width="74" height="42" rx="7"/><path d="M66 116H140"/><circle cx="84" cy="141" r="7" fill="#0f1419"/><circle cx="122" cy="141" r="7" fill="#0f1419"/></g><text x="103" y="178" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1 dia parado</text><text x="103" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">parece pouco</text><rect x="206" y="44" width="182" height="170" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="297" y="68" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">pela frota</text><rect x="224" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><text x="297" y="184" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">6 semanas</text><text x="297" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">5 parados por dia</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">As duas são verdadeiras. Mostre as duas.</text></svg>
```

Quem recebe só o primeiro pedaço da frase pode aprovar com tranquilidade e se surpreender na garagem.

## A lei brasileira já descreve como escrever para quem não é da área
Desde 14 de novembro de 2025 existe uma Política Nacional de Linguagem Simples. A Lei 15.263 vale para a comunicação de todos os Poderes e de todos os níveis de governo com a população. Ela define linguagem simples como um conjunto de técnicas em que palavras, estrutura e leiaute permitem encontrar a informação, compreendê-la e usá-la [@lei15263, art. 4º].

O artigo 5º traz dezoito técnicas. Várias são de redação: frase curta, ordem direta, uma ideia por parágrafo. Três são de arquitetura da visão:

- as informações mais importantes aparecem primeiro;
- siglas vêm depois do nome completo, e termos técnicos são explicados no próprio texto;
- **o texto é testado com o público-alvo** para ver se a mensagem está compreensível.

A última é rara em norma e quase inexistente em empresa. E o artigo 6º lembra um público que a maioria dos projetos esquece: quando a comunicação se dirige a comunidades indígenas, deve haver também, sempre que possível, uma versão na língua delas.

O tamanho do público atingido por texto difícil é grande. Heloisa Fischer, Claudia Mont'Alvão e Erica Rodrigues, da PUC-Rio, citam o indicador de alfabetismo funcional de 2018: 29% das pessoas de 15 a 64 anos no Brasil só localizavam informação literal em textos muito simples, ou nem isso, e 12% estavam no nível proficiente [@fischer2020, p. 212]. Se a D-12 muda o cartão de quem anda de ônibus, o cartaz do ponto é a visão com mais leitores e a que menos gente revisa.

A lei obriga a administração pública. Uma viação privada, concessionária ou não, deve verificar com a área jurídica que regras de informação ao consumidor e de acessibilidade se aplicam a ela.

## Quantas pessoas ler antes de imprimir
A lei manda testar com o público. Com quantas pessoas? Há uma conta que ajuda a sair do "nenhuma" e a não parar no "duzentas".

Suponha que um problema de compreensão atinja uma fração $p$ dos leitores. A chance de ele aparecer pelo menos uma vez em um teste com $n$ pessoas, escolhidas sem viés, é $1 - (1-p)^n$.

| O problema atinge | 3 pessoas | 5 pessoas | 15 pessoas |
|---|---|---|---|
| metade dos leitores | 88% | 97% | quase 100% |
| 3 em cada 10 | 66% | 83% | quase 100% |
| 1 em cada 10 | 27% | 41% | 79% |

Três leitoras acham os tropeços grandes. Nenhum teste pequeno acha o que afeta uma em dez, e é aí que costumam estar as pessoas com deficiência visual, com pouca escolaridade ou que falam outra língua. A saída é não sortear: **convide de propósito** duas ou três pessoas de cada grupo que tem mais a perder. A tabela vale para "aparecer uma vez". Ela não mede quantos entendem, e para isso é preciso uma amostra de verdade.

Ler não é testar. Peça uma ação: "o que você faria com este cartão na segunda-feira?".

## A folha precisa funcionar sem cor, sem figura e sem quem a explique
Uma visão que depende de um slide projetado e de alguém falando só existe durante a reunião. Quem faltou, quem lê com leitor de tela e quem abre no celular às 4h recebem outra coisa.

A lei de linguagem simples pede linguagem acessível à pessoa com deficiência e remete ao Estatuto da Pessoa com Deficiência [@lei15263, art. 5º]. A regra das bulas, citada no começo, vai ao detalhe e prevê braile e letra ampliada. Para uma folha de projeto, quatro cuidados resolvem a maior parte:

- **A cor repete o que a palavra já disse.** "Atrasado", em vermelho. Nunca só o vermelho.
- **Todo desenho tem uma frase que diz a conclusão.** Quem não vê a figura recebe o mesmo recado, e quem vê sabe o que procurar.
- **A tabela tem cabeçalho e uma informação por célula.** Assim ela é lida na ordem certa em voz alta.
- **A folha se sustenta sozinha.** Peça a alguém que não esteve na reunião para contar o que ela diz.

O quarto cuidado é o melhor teste barato que existe para todos os outros. Ele beneficia quem tem deficiência e também quem estava no hospital, quem entrou na empresa ontem e a própria autora, daqui a um ano.

## Um regulador que fixou a ordem e proibiu a contradição
O mercado de fundos no Brasil resolveu por norma dois problemas desta aula. A Resolução 175 da Comissão de Valores Mobiliários exige que o fundo aberto ao público em geral tenha uma **lâmina**, a folha com as informações básicas, mantida em dia [@cvm175, art. 14].

O primeiro problema é a comparação. A administradora pode mudar a aparência da lâmina, e não pode mudar a ordem das informações nem o conteúdo do modelo. Duas lâminas de fundos diferentes ficam lado a lado, linha com linha. O segundo é a contradição. Qualquer material de divulgação precisa ser consistente com a lâmina e apresentado junto com ela [@cvm175, art. 19].

Transforme isso em regra interna. A folha da diretoria tem **ordem fixa**, igual em todas as decisões do ano. E nenhum slide circula sem apontar para ela e sem concordar com ela. A norma de arquitetura chama relações desse tipo de correspondências: regras escritas sobre como partes da descrição se ligam. O mercado de capitais deu a elas força de norma, com fiscalização. Dentro de uma empresa, a força equivalente é alguém poder devolver um slide que contradiz a folha.

# quebre
## A visão que faltou: os pilotos do 737 MAX
A data copiada da primeira passada é um erro de manutenção. O próximo caso é mais grave, porque a visão foi diminuída de propósito, e a justificativa soa como o conselho desta aula.

O Boeing 737 MAX recebeu um programa de controle de voo, o MCAS, que podia empurrar o nariz do avião para baixo sem comando de quem pilotava. Dois aviões caíram, na Indonésia em outubro de 2018 e na Etiópia em março de 2019, e 346 pessoas morreram. A comissão de transportes da Câmara dos Estados Unidos investigou e publicou o relatório final em setembro de 2020.

Em março de 2016, a empresa pediu à agência de aviação, e obteve, a retirada das menções ao MCAS do manual de operação e do material de treinamento [@house2020, p. 98]. Quem pilotava não sabia que o programa existia. No mesmo período, a empresa guardava o resultado de um teste em simulador: um piloto de testes da própria casa tinha levado mais de dez segundos para reagir a um acionamento indevido e considerou a situação catastrófica. Essa informação não chegou à agência nem às companhias aéreas [@house2020, p. 98].

Agora a justificativa. Perguntado sobre a retirada, o então presidente da empresa respondeu que a intenção era dar o material de que os pilotos precisavam para voar, sem ensinar detalhes do sistema, e não colocar mais informação do que a útil [@house2020, p. 98]. Tire o contexto, e é um bom argumento para uma visão enxuta. A comissão mostrou o outro lado: atas internas de 2013 ligavam a discrição ao receio de mais certificação, mais treinamento e mais custo [@house2020, p. 98-99].

```svg alt="Duas causas, o sistema antigo em atuação normal e o novo com leitura errada, levam ao mesmo sinal para quem pilota; o manual não cita o sistema novo" legenda="As duas caixas de cima são causas diferentes. As duas chegam a quem pilota como o mesmo sinal. O manual, embaixo, não dizia que a segunda existia. É o teste de suficiência reprovado em um caso real."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Dois motivos, um sinal, um manual calado</text><rect x="12" y="42" width="182" height="58" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="103" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">sistema antigo</text><text x="103" y="88" font-size="15" text-anchor="middle" fill="#34d399">atuação normal</text><rect x="206" y="42" width="182" height="58" rx="8" fill="#3b1f24" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">sistema novo</text><text x="297" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">leitura errada</text><path d="M103 100L150 127" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 136l-6 -11h12z" fill="#94a3b8"/><path d="M297 100L250 127" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 136l-6 -11h12z" fill="#94a3b8"/><rect x="70" y="136" width="260" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="162" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">o nariz se move sozinho</text><path d="M200 176L200 195" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 204l-6 -11h12z" fill="#94a3b8"/><rect x="46" y="204" width="308" height="64" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="200" y="230" font-size="16" text-anchor="middle" fill="#1d2630" font-weight="700">manual do piloto</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#1d2630">não cita o sistema novo</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">A mesma folha para dois casos diferentes.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 178V202"/></circle></svg>
```

Aplique o teste de suficiência. Existem duas situações em que a folha do piloto sairia igual e a ação certa seria diferente? Sim: o compensador se move porque o sistema antigo atuou, ou porque o novo atuou por erro. O relatório do acidente na Indonésia, citado pela comissão, aponta que sem saber do MCAS a tripulação poderia confundir os dois [@house2020, p. 99]. A folha era curta, limpa e **insuficiente**.

Três regras saem daqui:

1. **Quem age precisa saber o que pode acontecer sem o seu comando.** Isso nunca é detalhe técnico.
2. **"Eles não precisam saber" é uma afirmação a provar.** Quem a faz escreve o motivo e quem perde se ela estiver errada.
3. **Quando cortar uma informação também poupa dinheiro de quem corta, outra pessoa decide o corte.**

A falha teve muitas causas além desta, e a comissão discute várias. O que o alcance da mudança tem a ver com risco está em [aula:resolvidorisco].

## Anos depois, a bula do paciente ainda é difícil de ler
A bula em duas versões acertou no desenho. A medição conta uma história mais modesta, e ela interessa a quem acha que criar uma visão por público encerra o assunto.

Juliana Didonet, no mestrado da Universidade Federal do Rio Grande do Sul, pediu a pessoas idosas que lessem a bula de um remédio para pressão. Um grupo de 47 leu a versão escrita pela regra de 1997, e outro, de 41, a versão da regra de 2003. A nota média de compreensão foi de 66 para 68 pontos. Em geral, as pessoas entendiam. O obstáculo estava antes: muitas contaram que nem liam, por causa da letra miúda, do excesso de informação e dos termos técnicos [@didonet2007].

Danillo Roseno voltou ao assunto em 2024, em tese de doutorado na mesma universidade, já com a regra de 2009 em vigor. Aplicou fórmulas de dificuldade de leitura às bulas de 53 medicamentos muito vendidos. A seção sobre como usar o remédio saiu entre as mais simples. A dos males que ele pode causar foi a mais difícil em uma das ferramentas. A conclusão é que o texto continua inacessível para grande parte da população [@roseno2024].

Leia o detalhe com calma. A parte que diz **o que fazer** está entre as mais claras. A parte que diz **o que pode dar errado** continua difícil. É a mesma assimetria da folha de projeto, em que o plano vem em frases curtas e o risco, em jargão.

::: limite O que estes trabalhos medem
Só os resumos foram lidos. O primeiro estudo é anterior à separação das bulas em duas e compara grupos pequenos. O segundo mede o texto com fórmulas, e não gente lendo. Fórmula de leitura não sabe se a frase curta está certa.
:::

## Quatro doenças que se curam de jeitos diferentes
| Doença | Sintoma | Causa provável | Cura |
|---|---|---|---|
| Visão órfã | Ninguém sabe se ainda vale | Fato sem dono | Data e dono no rodapé; apagar a vencida |
| Visão espelho | Duas folhas dizem o mesmo | Público definido por cargo, e não por verbo | Juntar |
| Visão vitrine | Só notícia boa | Quem escreve ganha com o "sim" | Outra pessoa escreve a parte do risco |
| Visão depósito | Cresce a cada revisão | Medo de ser acusado de omitir | Campo "não mostra", com endereço do resto |

A última é curiosa. O medo de omitir produz folhas que ninguém lê, o que omite tudo. O remédio não é coragem, é o campo que diz onde o resto está.

## O que as pessoas reclamam de verdade
Crescencio Lima Neto e colegas, da Universidade Federal da Bahia, perguntaram a profissionais o que atrapalha na documentação de arquitetura que recebem. Foram 147 participantes na pesquisa inteira, 31 deles no Brasil [@limaneto2015, p. 1]. Entre os brasileiros, as queixas mais citadas foram informação desnecessária, com 40% das respostas, e documento desatualizado, com 30%. "Serve a grupos demais" apareceu com 10% [@limaneto2015, p. 6].

O recorte é pequeno, e as respostas são abertas e agrupadas pelos autores. Com 31 pessoas, dez pontos são três respostas. Ainda assim, a ordem ajuda a priorizar: tirar o que não serve e datar o que fica resolve mais queixas do que redesenhar.

## O padrão existe, e três organizações pararam no primeiro degrau
Costa Júnior transformou a edição de 2011 da norma em uma escada de cinco níveis e avaliou três organizações, uma pública, uma privada e uma de economia mista. As três ficaram no nível 1, o de quem não tem uma forma definida de descrever a arquitetura [@costajunior2020, p. 57]. Uma delas já identificava ambiente, sistema e interessados. Faltavam outros itens do degrau seguinte.

São três casos, com respostas da própria organização, e a escada exige todos os itens de um nível para subir. Isso castiga quem faz bem quase tudo. O mapeamento da mesma dissertação traz um dado mais incômodo: dos 19 estudos que diziam usar a norma, parte falava em visões sem dizer quais tinha usado [@costajunior2020, p. 36]. Citar o padrão e segui-lo são coisas diferentes.

A leitura desta aula é prática. Uma equipe que preenche a ficha do ponto de vista para dois públicos já faz o que essas três organizações não faziam. O nome da norma no rodapé acrescenta pouco.

## Trocar o termo difícil pode trocar o fato
A folha para fora da área costuma nascer de uma revisão com uma instrução só: "tire o jargão". Três exemplos mostram o que se perde quando ninguém confere depois. São inventados, com base em erros comuns.

| No registro | Na folha | O que mudou |
|---|---|---|
| "Volta ensaiada em um veículo: 40 min" | "A volta leva 40 minutos" | Um ensaio virou garantia |
| "Dados cifrados em trânsito" | "Seus dados estão protegidos" | Uma etapa virou o caminho inteiro |
| "Sem perda observada em 30 dias" | "Não há perda de dados" | Ausência de observação virou ausência de fato |

O padrão é o mesmo nos três: a frase simples é **mais forte** que a original. O jargão carregava uma restrição, e a restrição foi embora com ele. O inverso, a frase mais fraca, também acontece e incomoda menos, porque ninguém cobra uma promessa modesta.

A conferência leva um minuto por linha. Dê a folha à dona do fato, sem o registro ao lado, e pergunte: "você assinaria esta frase?". Se ela responder "mais ou menos", pergunte que palavra falta. Quase sempre é um "até", um "em um" ou um "quando".

## Dividir o público pode esconder a discordância
Cada área com a sua folha traz conforto. Traz também um risco: se um fato incômodo está só na folha da engenharia, ele entra na sala com uma pessoa, e não com cinco. Grupos tendem a conversar sobre o que todos já sabem, e o fato que só uma pessoa conhece costuma ser citado menos. A evidência e os números estão em [aula:board].

A defesa é barata. Todas as folhas da D-12 têm, no mesmo lugar, uma caixa igual para todos, com **três fatos que ninguém pode ignorar**. Um deles é sempre o principal motivo contra. Se a engenharia acha que oito semanas são poucas para os outros sistemas mudarem de formato, isso aparece na folha da diretoria com as palavras da engenharia.

## O modelo de linguagem escreve bonito e entende menos o leitor
Gerar uma folha por público a partir de uma fonte parece tarefa feita para um modelo de linguagem. Dois estudos recentes pedem calma, cada um por um motivo.

Miryala Sathvika, Rudra Dhar e Karthik Vaidhyanathan geraram 4.137 visões de arquitetura a partir do código de 340 repositórios abertos. As visões saíam válidas na forma. Erravam a **altura**: ficavam no nível do código quando o público precisava da arquitetura. A melhor abordagem ainda falhava em clareza em 22,6% dos casos e acertava o nível de detalhe em metade [@sathvika2026, p. 1].

Yue Guo e colegas testaram resumos em linguagem simples de textos de saúde com 150 pessoas. Nas notas de impressão, os resumos do modelo pareciam iguais aos escritos por gente. No teste de compreensão, os escritos por gente levaram a um entendimento significativamente melhor. As métricas automáticas não acompanharam o julgamento humano [@guo2025].

O segundo resultado é a versão nova do "ficou claro?". O texto agrada, a pessoa acha que entendeu, e o entendimento não veio. Use o modelo para o rascunho e para procurar contradição entre folhas. Mantenha a pessoa em dois lugares: na escolha do que entra e no teste com quem vai usar.

## Quem perde quando a adaptação funciona bem demais
Adaptar é também decidir o que o outro merece saber. Três efeitos ruins aparecem mesmo com boa intenção.

**A versão rebaixada.** A folha da operação chega sem o motivo da mudança, "para não confundir". Quem trabalha na garagem percebe. E perde a informação que permitiria avisar que o plano não funciona na chuva.

**O público que não foi convidado.** A lista de interessados é feita por quem está na sala. Na D-12, faltam a pessoa cega que usa o som do aparelho, a cobradora cujo posto pode acabar, quem compra passagem em dinheiro. Como achar quem falta e que direitos essas pessoas têm é tema de [aula:stake].

**A tradução que apaga a dúvida.** Cada degrau tira um "talvez". No fim, a diretoria vê uma certeza que ninguém na engenharia tem.

::: debate Uma folha por público ou uma folha para todos?
**A favor de várias:** cada pessoa age em um momento, com um verbo. A folha certa chega a tempo. A medicina mostra ganho de conhecimento com material feito para quem escolhe.

**A favor de uma só:** todos veem o mesmo, a discordância aparece, não há contradição a conferir, e ninguém decide pelo outro o que ele não vai saber. O teorema desta aula diz que, em informação, ela nunca perde.

**Em que condição cada lado acerta:** use uma só quando o grupo é pequeno, conversa junto e a decisão é uma. Use várias quando as pessoas agem em horas e lugares diferentes ou quando a folha comum passa do que alguém consegue ler no momento de agir. Nos dois casos, mantenha a fonte aberta: qualquer pessoa pode ler a folha de qualquer outra. Essa última regra tira a maior parte do veneno da adaptação.
:::

## "Tire a linha dos postos"
Renan fecha as folhas da D-12. Na lista comum de riscos, ele escreveu: "O leitor novo dispensa a cobrança manual em 9 de cada 10 viagens. A empresa estuda o que fazer com 62 postos de cobrança." Sônia lê e devolve com um bilhete:

"Tire a linha dos postos de todas as folhas. Não há decisão. Falo com o sindicato no dia 20."

Naquela tarde, Neide, cobradora há dezesseis anos, para Renan no pátio. "Li a folha do plantão. Diz que, se o leitor falhar, a gente cobra na mão. E quando ele não falhar?"

O caso é fictício, como os números.

### Ninguém está mentindo ainda
Sônia tem um bom motivo. Um número solto vira manchete no grupo de mensagens, e três alternativas ainda estão de pé: transferir, treinar para a fiscalização, encerrar. Falar antes do sindicato quebraria um acordo. Neide precisa saber se renova o aluguel em junho. Lia, do plantão, vai pedir às cobradoras que aprendam o aparelho novo, e não quer descobrir com elas que o treinamento tinha outro nome. Renan pode tirar uma linha de uma folha. Ele não pode tirar a pergunta do pátio.

O teste de suficiência, visto antes, dá a resposta técnica: para o plantão, a linha não muda nenhuma ação da madrugada, então pode sair. Só que Neide não lê como plantão. Ela lê como quem vai perder ou não o posto, e para essa leitora a folha ficou insuficiente no instante em que alguém a cortou.

### Três frases para o pátio
| O que Renan pode dizer | O que acontece depois |
|---|---|
| "Não tem nada, fique tranquila." | Alivia hoje. No dia 20, tudo o que ele escreveu vira suspeito, inclusive a hora de voltar ao aparelho antigo |
| "São 62 postos." | É o fato, e não é a decisão. Quebra o combinado com o sindicato e entrega a Neide um medo sem opções |
| "Existe um estudo sobre os postos. Não há decisão. Não posso dar detalhes, e quem vai falar com vocês é a Sônia, no dia 20." | É verdade, tem limite e tem data. O pátio passa duas semanas ruins |

Renan não disse nenhuma na hora. Respondeu: "é uma pergunta séria, e eu volto aqui amanhã cedo". Subiu e disse a Sônia: "Eu tiro a linha. Não digo que não há nada. Você me autoriza a terceira frase?".

Sônia autorizou, e mudou uma coisa no próprio plano: antecipou o sindicato para o dia 12.

**O preço.** Foram oito dias de boato em vez de silêncio, e dois motoristas espalharam que eram duzentos postos. Sônia perdeu dias de preparo e foi à mesa com uma alternativa a menos calculada. Renan gastou confiança com ela para guardar a de Neide. A folha ganhou uma linha que quase ninguém escreve: "Esta folha não trata dos postos de cobrança. Sônia fala sobre isso no dia 12."

Calar também pode ser defendido. Se a conversa fosse no dia seguinte, ou se a lei exigisse sigilo até lá, "não posso falar disso, e amanhã você saberá" seria mais honesto que uma explicação pela metade. O que a empresa deve comunicar, a quem e quando, em caso de cortes, é pergunta para o jurídico antes de ser tema de folha.

### O que uma fábrica ouviu, e a outra não
David Schweiger e Angelo DeNisi acompanharam uma fusão recém-anunciada. Uma fábrica recebeu um programa de comunicação realista sobre o que viria. Outra recebeu informação limitada. Em quatro coletas ao longo do tempo, o programa reduziu os efeitos ruins do anúncio, a diferença se manteve, e algumas medidas voltaram perto do que eram antes [@schweiger1991].

Lemos o resumo. São duas fábricas, e qualquer outra diferença entre elas pode ter ajudado. O estudo também não testa a frase de Renan, que informa pouco. Ele contraria uma crença comum entre quem dirige, a de que dizer cedo só espalha medo. O medo já estava no pátio antes de Neide abrir a boca.

::: exercicio Diga que há algo que não pode dizer
A sua equipe pergunta se o escritório vai fechar. Você sabe que há um estudo e foi proibida de dar detalhes. Escreva a resposta em até cinco frases, sem mentira e sem quebrar o sigilo. Depois escreva o que pediria a quem impôs o sigilo.
:::

::: solucao
Um exemplo: "Há uma conversa sobre o escritório, e eu não posso contar o que sei dela. Nenhuma decisão foi comunicada a mim. Quem vai falar com vocês é a Paula, até o dia 15; se ela não falar, eu aviso que o prazo passou. Até lá, nada muda no trabalho de vocês. O que cada um precisa saber para resolver a própria vida neste mês? Eu levo as perguntas." O pedido a quem impôs o sigilo: uma data, o nome de quem fala, e a permissão para dizer que o assunto existe.

**Correção, de 0 a 5.** Não nega o que sabe (1). Diz que há um limite, sem insinuar o conteúdo (1). Dá data e nome (1). Recolhe as perguntas de quem ouve (1). Pede algo concreto a quem decide (1).
:::

**Um degrau acima.** Quem é principal negocia o limite antes que a pergunta chegue: ao receber um segredo, sai da sala com a frase que pode dizer. Sem ela, vai improvisar no pátio. Uma diretora na cadeira de Sônia pode reparar na ordem que escolheu. Aprovou a D-12 com o preço, a parada e a volta, e soube dos 62 postos na mesma semana. A folha da diretoria, a que ela assinou, não trazia os postos no campo "o que está em jogo". Se o assunto cabia no estudo, cabia na decisão. O bilhete a Renan tirou uma linha das folhas dos outros. A primeira folha de onde ela sumiu foi a dela.

# agora
## Quinze minutos com cada público, antes de escrever
A folha começa por uma conversa, e não por um modelo. Este roteiro cabe em quinze minutos e vale para os três verbos.

1. "O que você vai fazer logo depois de ler?" A resposta diz se a pessoa decide, age ou confere.
2. "Que resposta faria você dizer não, ou parar?" Aqui sai a regra de decisão.
3. "Conte a última vez em que recebeu algo assim. O que faltou?" Histórias rendem mais que preferências.
4. "Onde você vai estar, e com quanto tempo?" Isso define o tamanho e o formato.
5. "Quem mais será afetado e não está nesta lista?"

Feita a folha, faça o teste de volta com uma tarefa. Entregue, espere a pessoa ler e peça: "me diga o que você faria se acontecesse isto". Escolha uma situação que a folha deveria cobrir e uma que ela não cobre. Se na segunda a pessoa inventar uma resposta em vez de procurar ajuda, falta o campo "esta folha não mostra".

## A folha da diretoria para a D-12, preenchida
O caso é fictício, e os números foram inventados.

| Parte | Conteúdo |
|---|---|
| Decisão | Aprovar até 30/03 a troca dos 150 validadores, com início em 03/05/2027 |
| Opções | A: trocar em seis semanas, 900 mil. B: trocar em doze semanas, 1,05 milhão, menos ônibus parados por dia. C: não trocar; o fornecedor encerra o suporte em dezembro |
| O que muda entre A e B | Cinco ônibus fora por dia contra dois ou três; mais seis semanas com dois aparelhos em uso |
| O principal contra | Na opinião da engenharia, oito semanas são pouco para os outros sistemas lerem o formato novo |
| Certeza | Custo: contrato. Parada de um dia por ônibus: ensaio com três veículos. Prazo dos outros sistemas: estimativa |
| Volta | Ensaiada em 12/03 em um ônibus: 40 minutos. Não ensaiada com cinco ao mesmo tempo |
| O que faria mudar de ideia | Ensaio de volta com cinco ônibus acima de três horas |
| Não está aqui | Escala, treinamento e detalhes técnicos: registro da D-12, seções 3 e 5 |
| Versão | 3, de 14/03; substitui a de 02/03 |

Duas linhas dão trabalho e valem o esforço. O **principal contra** leva a autoria de quem discorda. **O que faria mudar de ideia** protege a diretoria contra um ensaio escolhido para dar certo: o critério foi escrito antes.

## As outras duas folhas, tiradas da mesma fonte
Compare a folha de cima com estas. Os fatos comuns têm o mesmo código, F3 para a volta e F4 para o cartão antigo.

**Folha do plantão, uma página, letra grande.**

| Passo | O que fazer |
|---|---|
| Antes de começar | Conferir se há no máximo cinco ônibus na lista da noite |
| Leitor não liga em 10 minutos | Voltar ao aparelho antigo. Leva cerca de 40 minutos por ônibus (F3; medido em um só) |
| Mais de quatro para voltar, ou passou das 5h | Parar. Ligar para Lia. Liberar a saída com cobrança manual |
| Passageira com cartão antigo | Aceitar até 1º de agosto (F4) |
| Esta folha não mostra | Custo e contrato. Quem quiser ler: registro da D-12, no mural da garagem |

**Cartaz do ponto, para quem usa o ônibus.**

| Parte | Texto |
|---|---|
| Título | O leitor de cartão vai mudar a partir de 3 de maio |
| O que muda para você | Seu cartão atual funciona até 1º de agosto de 2027 (F4). Depois, você precisa de um novo |
| O que fazer | Troque sem pagar nada em qualquer terminal. Leve um documento |
| Se der problema | O ônibus não pode deixar você na rua por causa do leitor. Ligue para o número deste cartaz |
| Outras formas | Este aviso também está em áudio no terminal e em braile no balcão |

As três folhas têm tamanhos, verbos e tons diferentes. Nenhuma contradiz a outra. O cartaz faz uma promessa, a de não deixar ninguém na rua, e pela segunda regra das correspondências ela precisa aparecer na folha do plantão. Aparece, como cobrança manual. Se não aparecesse, o cartaz estaria mentindo por antecipação.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Recorte, tradução ou moldura?
Classifique o que aconteceu com o fato original "a taxa de falha do leitor subiu de 0,1% para 0,3%": (a) "a falha triplicou"; (b) "997 em cada mil leituras funcionam"; (c) a folha da diretoria não menciona a taxa; (d) "a cada mil passageiros, três vão precisar aproximar o cartão de novo".
:::

::: solucao
(a) Moldura: verdadeira, e sugere desastre. (b) Moldura oposta: verdadeira, e sugere que nada mudou. (c) Recorte: pode ser correto se a taxa não muda a decisão, e precisa estar no campo "não mostra". (d) Tradução, com uma moldura neutra: conta o que acontece com alguém. A versão mais honesta junta (d) com a comparação: "eram um em mil, passam a ser três". Quem lê vê o tamanho e a mudança.
:::

::: exercicio 2. Dois mundos
Uma folha para o plantão diz: "Se o leitor não ligar, volte ao aparelho antigo". Ache duas situações em que a folha seria a mesma e a ação certa seria diferente. Reescreva.
:::

::: solucao
Situação 1: são 3h, um ônibus falhou, há tempo de voltar. Situação 2: são 5h30, doze ônibus falharam, e voltar todos atrasa a saída. Na segunda, o certo pode ser sair com cobrança manual. A folha não tem hora nem quantidade. Uma versão melhor: "Até 5h e com até quatro ônibus: volte ao aparelho antigo. Depois das 5h ou com mais de quatro: ligue para Lia e libere a saída com cobrança manual." Os limites precisam vir da operação, e não de quem escreve.
:::

::: exercicio 3. O teto
Uma equipe calcula que 50% dos projetos parecidos com o seu dão certo. O comitê aprova quando acredita em pelo menos 80%. Qual é a maior frequência de aprovação que um piloto honesto, desenhado para agradar, consegue? E se o comitê exigir que o piloto reprove pelo menos nove em cada dez projetos ruins?
:::

::: solucao
O teto é $0{,}50/0{,}80 = 0{,}625$. Um piloto perfeito aprovaria 50%, e a diferença de 12,5 pontos são projetos ruins aprovados. Eles formam 25% dos ruins, porque $0{,}125/0{,}50 = 0{,}25$. Com a exigência, só 10% dos ruins passam: a aprovação cai para $0{,}50 + 0{,}10 \times 0{,}50 = 0{,}55$, e a chance de um aprovado ser bom sobe para $0{,}50/0{,}55 \approx 0{,}91$. O comitê ganhou ao fixar o critério do teste, sem pedir nenhum relatório a mais.
:::

::: exercicio 4. A folha mínima
Uma escola decide se faz a excursão. Vai se houver ônibus **e** se a previsão for boa **ou** existir lugar coberto. As famílias precisam decidir se mandam casaco: mandam se a previsão for ruim. Escreva a menor folha para cada uma e a menor folha única que serve às duas.
:::

::: solucao
Para a escola: ônibus, previsão e lugar coberto. Nenhum pode sair. Sem o ônibus, dois mundos iguais na folha pedem respostas opostas; o mesmo vale para os outros dois quando o terceiro está na posição certa. Para as famílias, a previsão sozinha é suficiente. A folha única é a união, que coincide com a da escola. Aqui o documento único custa duas linhas a mais para as famílias, e vale a pena. A decisão muda quando a folha da escola tem trinta linhas.
:::

::: exercicio 5. Suficiência com fatos amarrados
Suponha que, em todos os casos possíveis, "o fornecedor assinou" aconteça exatamente quando "o prazo está garantido". Mostre que a menor folha suficiente pode não ser única. Qual das duas você usaria com a diretoria?
:::

::: solucao
Seja $d$ uma decisão que depende só do prazo. A folha $V_1$ mostra o prazo e é suficiente. A folha $V_2$ mostra a assinatura. Se $V_2(\omega) = V_2(\omega')$, a assinatura é igual nos dois mundos; pela hipótese, o prazo também é, e então $d(\omega) = d(\omega')$. Logo $V_2$ também é suficiente. As duas têm um fato só, e tirar esse fato deixa uma folha vazia, que não é suficiente se $d$ varia. São duas folhas mínimas diferentes.

Com a diretoria, use o prazo, que é o que ela decide, e deixe a assinatura como evidência. Há um motivo a mais: a ligação entre os dois fatos pode acabar, e quem olhava a assinatura continuaria tranquilo.
:::

::: exercicio 6. A revisão que incomoda
Um colega escreveu a folha da diretoria e deixou de fora a preocupação da engenharia, "para não alarmar". Escreva o que você diria a ele, em quatro frases.
:::

::: solucao
Uma possibilidade: "Entendo o cuidado, e a folha está clara. A diretoria aprovaria do mesmo jeito se soubesse disso? Se sim, a frase não custa nada, e a gente se protege. Se não, estamos decidindo por ela; vamos pôr o ponto com as palavras da engenharia e com o que estamos fazendo a respeito." A resposta usa o teste de suficiência no lugar de uma acusação, e oferece um jeito de escrever.
:::

## Um caso de qualificação: três folhas e um acidente pequeno
::: exercicio 7. A noite de 10 de maio
A troca da Linha Azul começou. Na madrugada de 10 para 11 de maio, sete dos ônibus do dia ficaram com o leitor apagado. Às 4h40, quem estava no plantão voltou três ao aparelho antigo e deixou quatro na garagem. Às 7h, duas linhas ficaram sem ônibus por 50 minutos, em um bairro sem outra opção. Uma passageira perdeu a sessão de hemodiálise e foi remarcada.

As folhas em uso eram mais antigas e piores que as mostradas acima. Você recebe quatro documentos:

- **Folha da diretoria, versão 3:** "volta ensaiada: 40 minutos por ônibus".
- **Folha do plantão, versão 2:** "se o leitor falhar, volte ao aparelho antigo. A decisão é do plantão até as 5h."
- **Registro da engenharia:** "a volta só foi ensaiada em um ônibus; com mais de quatro em fila, o carregador não dá conta". Escrito em 20 de abril, em uma página que o plantão não acessa.
- **Mensagem do fornecedor, de 6 de maio:** "lote com defeito conhecido; verificar números de série". Foi enviada ao setor de compras.

A diretora escreve: "A folha dizia 40 minutos. Quem errou?" Responda em até duas páginas: (1) o que cada folha deixou de dizer e para quem; (2) a resposta à pergunta da diretora; (3) as mudanças nas três folhas até a noite seguinte e o que muda no processo em um mês; (4) o que dizer à passageira e ao bairro.
:::

::: solucao Uma resposta defensável, comentada
**(1) O que faltou.** A diretoria leu "40 minutos por ônibus" sem o tamanho do ensaio. Um fato medido em um veículo virou promessa para a frota. O plantão recebeu uma regra que não distingue um ônibus de sete, e não recebeu o limite do carregador, que existia por escrito. O defeito do lote chegou a quem compra e não a quem instala. Nenhum documento mentiu. Dois fatos decisivos não tinham público marcado.

**(2) "Quem errou?"** Quem estava no plantão seguiu a folha. A pergunta útil é que decisão a folha permitia tomar. Uma resposta possível à diretora: "A folha que eu assinei escondia de você que o ensaio foi com um ônibus. A do plantão não tinha o limite de quatro. Os dois dados existiam na casa desde abril." Assumir a parte de quem escreve abre espaço para as outras áreas falarem. Atenção ao efeito contrário: se a resposta virar busca de culpa, o próximo registro da engenharia não será escrito.

**(3) Mudanças.** *Até a noite seguinte:* folha do plantão com limite ("mais de quatro, chame Lia, libere com cobrança manual"), lista dos números de série suspeitos na porta da garagem, no máximo quatro trocas por noite. Folha da diretoria com a linha corrigida e a mudança de ritmo: a troca passa a levar mais tempo, e o custo sobe ou o prazo escorrega. Diga qual dos dois. *Em um mês:* todo fato novo exige público e certeza; aviso de fornecedor entra no registro, e não em caixa de correio; ensaio de volta com quatro ônibus, com o critério de reprovação escrito antes.

**(4) A quem foi atingido.** À passageira, contato direto de uma pessoa com nome, o que aconteceu em duas frases, transporte garantido para as próximas sessões. Ao bairro, um aviso no ponto e nos canais que as pessoas usam, em linguagem simples: o que houve, o que mudou, para quem ligar às 6h. A área jurídica diz o que mais é devido; a informação não espera por ela.

**Outra resposta também se sustenta:** parar a troca por uma semana, ensaiar a volta em escala e só então retomar. Custa a janela do fornecedor e protege quem depende do ônibus. É preferível se o bairro continuar sem alternativa. Também se sustenta manter as folhas e mudar só a fonte, com público obrigatório em cada fato, se a equipe provar que as folhas são geradas dela.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | "Faltou comunicação" | Aponta o fato que faltou em cada folha | Mostra dois mundos iguais na folha com ações diferentes |
| Resposta à diretora | Nomeia uma pessoa | Explica o sistema | Assume a parte de quem escreveu e protege os próximos avisos |
| Mudança | "Melhorar a comunicação" | Corrige as folhas | Corrige a fonte e fixa antes o critério do novo ensaio |
| Pessoas | Não aparecem | Pede desculpas | Resolve o transporte dela e escolhe um canal que o bairro usa |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma folha com o campo "o que esta folha não mostra" aumenta a chance de a pessoa procurar ajuda quando a situação não está coberta?

**Método.** Experimento com sorteio. Dois grupos recebem a mesma folha de plantão, uma com o campo e outra sem, com o mesmo tamanho total. Cada pessoa resolve oito situações curtas: quatro cobertas pela folha e quatro não cobertas.

**Dado.** Para cada situação, uma de três respostas: age conforme a folha, inventa uma ação ou procura ajuda. Registre o protocolo e o tamanho da amostra antes. Para detectar uma diferença de 20 pontos, de 30% para 50%, com 80% de poder e teste de 5%, são cerca de 93 pessoas por grupo, contando uma resposta por pessoa.

**Análise.** Modelo com efeito de pessoa e de situação, porque as oito respostas de alguém se parecem. Relate o acerto nas cobertas também: se o campo fizer as pessoas pedirem ajuda para tudo, ele tem um custo.

**Ameaças à validade.** Estudantes sentados não são gente em pé às 4h. Repita uma parte com quem trabalha em plantão. E o campo pode funcionar por ser novidade.

**Ética.** Situações fictícias, participação voluntária, nenhum dado sobre desempenho entregue a chefias.

# lembrar
## O que está firme, o que é razoável e o que ninguém mediu
**Firme, porque é prova.** Uma folha serve quando o que falta não mudaria a decisão. Acrescentar fatos nunca tira a suficiência. Um ensaio honesto e escolhido a dedo aumenta a aprovação até um teto de $p/t$.

**Medido, com limites.** Quem fala superestima o quanto foi entendido. O número entre parênteses vence a palavra e o glossário. Material feito para quem escolhe aumenta o conhecimento, em saúde. Resumo economiza tempo e pode não mudar a escolha. O formato do documento pesou menos que a familiaridade com o sistema, em estudantes.

**Opinião de quem faz.** A ficha do ponto de vista, a ordem das linhas pela consequência e a regra de deixar todas as folhas abertas são propostas desta aula.

**Sem medida que tenhamos encontrado.** Se três visões tiradas de uma fonte levam a decisões melhores de arquitetura do que um documento só, em organizações reais, meses depois.

## A discussão de fundo: informar ou persuadir?
Toda folha para a diretoria tem duas leituras. Na primeira, a equipe técnica presta um serviço: organiza o que sabe para que outra pessoa escolha. Na segunda, ela defende uma proposta, e a folha é a sua melhor peça.

O modelo de Kamenica e Gentzkow mostra que as duas podem usar apenas fatos verdadeiros. A diferença está em quando o critério foi escolhido. Quem informa define que resultado seria "não" e só então mede. Quem persuade escolhe a medida depois de saber o que ela tende a mostrar.

Há quem ache a segunda postura inevitável: quem estudou meses tem opinião, e fingir neutralidade engana mais. O argumento é forte, e a resposta possível não é esconder a opinião. É separar os lugares. A folha traz os fatos na ordem combinada. No fim, uma linha assinada: "a equipe recomenda A, e o que nos faria mudar é...". Quem lê sabe onde termina o relato e começa a defesa.

A influência legítima, e o ponto em que ela vira manipulação, é tema de [aula:influencia].

## Três perguntas abertas e como investigar cada uma
::: aberto A folha por público melhora a decisão ou só a satisfação?
**Por que está aberta:** o experimento dos fundos achou menos tempo e a mesma escolha [@beshears2009, p. 13], e o de resumos gerados por modelo achou boa impressão com pior compreensão [@guo2025]. Gostar da folha não é prova.
**Método:** comitês reais recebem, por sorteio, a folha por público ou o documento comum, em decisões parecidas. Seis meses depois, avalia-se quantas surpresas eram fatos conhecidos por alguém na data.
**Dado:** atas, folhas entregues e registro de surpresas, classificado por duas pessoas que não sabem o grupo.
**Ameaça:** decisões de arquitetura são poucas e diferentes entre si. Será preciso juntar várias organizações.
**O que mudaria a conclusão:** surpresas em igual número nos dois grupos tirariam o motivo do trabalho extra.
:::

::: aberto Quem revisa a altura do texto gerado?
**Por que está aberta:** Sathvika e colegas encontraram visões válidas na forma e presas no nível do código, e pedem métricas que avaliem a abstração, a compreensão das pessoas interessadas e a cobertura das preocupações [@sathvika2026, p. 9].
**Método:** gerar folhas para três públicos a partir da mesma fonte e medir a ação de quem lê, em vez de pedir nota.
**Ameaça:** os modelos mudam mais depressa que os estudos. Registre versão, instrução e data, e publique as folhas.
**O que mudaria a conclusão:** se as pessoas agirem igual com folhas geradas e revisadas em dois minutos, a revisão pode encolher.
:::

::: aberto Uma sala com folhas diferentes conversa pior?
**Por que está aberta:** a pesquisa sobre grupos sugere que o fato conhecido por uma só pessoa é citado menos, e a adaptação cria fatos assim. Não encontramos estudo que teste isso com visões de arquitetura.
**Método:** grupos de quatro resolvem um caso; metade recebe folhas por papel, metade recebe folhas por papel **mais** a caixa comum com três fatos.
**Dado:** gravação, contagem de fatos citados, qualidade da decisão contra um gabarito definido antes.
**Ameaça:** em laboratório ninguém tem cargo a defender.
**O que mudaria a conclusão:** se a caixa comum não aumentar a citação dos fatos exclusivos, a defesa proposta nesta aula é fraca.
:::

## O que faria esta aula mudar de conselho
Um experimento com gente de plantão mostrando que a folha única, bem indexada, leva à ação certa no mesmo tempo que a folha dedicada derrubaria a principal razão para manter várias. Uma medida do custo de manter fonte e públicos em dia que superasse o que se perde com contradições também. E, se os modelos passarem a responder perguntas sobre a fonte com fidelidade comprovada, a visão pode deixar de ser uma folha e virar uma conversa. Nesse dia, a pergunta da aula continua de pé: alguém precisa avisar a pessoa do que ela não sabia que devia perguntar.

## Leve isto para a segunda-feira
1. Pegue a última página que você mandou à direção. Imagine dois mundos em que ela sairia igual e a escolha certa seria outra. Achou? Escreva a linha que falta.
2. Acrescente um campo no rodapé: "esta folha não mostra...", com o endereço do resto.
3. Troque cada "provável" e "improvável" por palavra **mais** número entre parênteses.
4. Antes do próximo piloto, escreva e assine o resultado que faria a equipe dizer não.
5. Peça a três pessoas do público que contem o que fariam depois de ler. Escolha uma que costuma ser esquecida.

**Quando não usar.** Com cinco pessoas na mesma sala, uma folha comum e uma conversa vencem três visões. Quando a decisão já foi tomada, não produza uma "visão para aprovação": comunique o que foi decidido e por quem. E quando o público pede o documento inteiro, entregue. Ele pode ter percebido o que você deixou de fora.
