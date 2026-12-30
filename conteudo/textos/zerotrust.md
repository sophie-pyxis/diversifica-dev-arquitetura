# ideia
## A frase cabe em um adesivo, e a definição não cabe
"Nunca confie, sempre verifique" é a frase que acompanha o tema em congressos, propostas comerciais e camisetas. Ela é curta, repetível e impossível de cumprir ao pé da letra. Verificar é comparar o que alguém apresenta com alguma coisa em que você já acredita: um cadastro, um certificado, o relógio do servidor. Quem não confia em nada não tem com que comparar. A frase aponta uma direção e não diz onde parar.

O NIST, instituto de padrões dos Estados Unidos, publicou em 2020 uma definição que serve para trabalhar. Zero trust é um conjunto de ideias para reduzir a **incerteza** ao decidir acessos, um pedido de cada vez, com o menor privilégio possível, supondo que a rede já foi invadida [@rose2020, p. 4]. Três palavras dessa definição fazem o serviço que o adesivo não faz. *Incerteza* admite que o erro continua existindo. *Pedido* diz qual é a unidade da decisão. *Menor privilégio* diz o que entregar quando a resposta é sim.

O centro britânico de segurança cibernética chega ao mesmo lugar por outro caminho. Se você retira a confiança da rede, diz o guia, precisa **ganhar** confiança nas pessoas, nos aparelhos e nos serviços, e a quantidade necessária depende do valor do que está sendo aberto [@ncsc2026]. O exemplo do guia é o cardápio do almoço: não se pede a mesma prova para ver o cardápio e para ver dado pessoal. A palavra confiança, que o adesivo manda jogar fora, volta como a coisa a ser construída.

::: definicao Zero trust, nesta aula
Uma regra de decisão com quatro exigências. (1) O lugar de onde vem o pedido nunca é suficiente para autorizar. (2) Cada recurso é decidido em separado, por quem pede, com que aparelho e em que situação. (3) O que se concede é o menor acesso que resolve a tarefa, com prazo. (4) A decisão pode ser retirada durante o uso, quando um sinal muda. Se uma das quatro falta, existe um controle de acesso, talvez bom, e o nome é outro.
:::

A definição é da aula. Ela condensa os princípios 2, 3, 4 e 6 do NIST [@rose2020, p. 6-7] e serve para um uso modesto: ler uma proposta e perguntar qual das quatro ela entrega.

## Confiança zero é ausência de prova, e desconfiança é prova contra
O nome atrapalha a conversa com as pessoas. Otto, com nove anos de casa, ouve "confiança zero" e entende que alguém duvida do caráter dele. Há uma distinção antiga que ajuda a responder.

Em 1994, Stephen Marsh defendeu na Universidade de Stirling uma tese que tentava escrever a confiança em números, para que programas pudessem usá-la. A escala dele vai de menos um a mais um, e o zero fica no meio. Marsh faz questão de separar as duas coisas: confiança zero e desconfiança **não são o mesmo**. Você pode ter confiança zero em alguém porque acabou de conhecer a pessoa, ou porque é imparcial em relação a ela [@marsh1994, p. 75]. A desconfiança é um número negativo e precisa de motivo.

A tese trata de agentes de software e não fala de redes de empresa. A ligação é desta aula, e rende uma frase para o corredor: "o sistema trata você como alguém que ele ainda não conhece hoje, e não como alguém de quem ele suspeita". O registro de acesso, a tela de recusa e o tom do e-mail precisam combinar com essa frase. Quando não combinam, a pessoa acerta ao se ofender.

## A ideia tem mais de cinquenta anos, e o nome tem dono
Jerome Saltzer e Michael Schroeder publicaram em 1975 oito princípios para proteger informação em computadores. Quatro deles descrevem quase tudo o que a primeira passada mostrou [@saltzer1975]:

- **Mediação completa.** Todo acesso a todo objeto é conferido. O texto acrescenta um cuidado que parece escrito hoje: se o sistema guarda o resultado de uma conferência para ganhar velocidade, desconfie dessa memória, porque a autorização pode ter mudado.
- **Padrão seguro.** A situação normal é não ter acesso. O desenho diz quando permitir, e não quando proibir.
- **Menor privilégio.** Cada programa e cada pessoa usa o mínimo necessário para o trabalho.
- **Aceitação psicológica.** A proteção precisa caber no jeito como a pessoa pensa e trabalha. Senão, ela erra ou contorna.

O quarto princípio costuma ser esquecido nas apresentações, e boa parte desta aula trata do preço de esquecê-lo.

O que mudou de 1975 para cá foi o lugar da conferência. Os autores falavam de um computador com muitos usuários. As empresas cresceram, ligaram computadores entre si e passaram a conferir na borda: um muro forte, com tudo aberto do lado de dentro. A crítica ao muro também é antiga. O NIST conta que o Departamento de Defesa dos Estados Unidos já tinha um plano para proteger transações em vez de perímetros, que o Jericho Forum divulgou em 2004 a ideia de reduzir a confiança ligada ao lugar na rede, e que o nome *zero trust* foi dado mais tarde por John Kindervag, quando ele trabalhava na consultoria Forrester [@rose2020, p. 2].

Luiz Arruda, em dissertação na Universidade de Brasília, liga as duas pontas. Ele reconhece no zero trust o padrão seguro, a mediação completa e um terceiro princípio de 1975, o de compartilhar o mínimo de mecanismo entre usuários [@arruda2023, p. 58]. Essa genealogia protege de dois erros. Quem diz que é moda ignora cinquenta anos de fundamento. Quem diz que é revolução esconde que a parte difícil, manter a lista de quem precisa de quê, continua do tamanho que sempre teve.

## Princípio, arquitetura e produto são três compras diferentes
Quando Solange pergunta "quanto custa zero trust?", ela pode estar perguntando três coisas.

```svg alt="Três andares ligados por setas: o princípio, que muda em décadas; a arquitetura, que muda em anos; e o produto, que muda com o contrato" legenda="Leia de cima para baixo. Cada andar serve ao de cima. Quem compra o de baixo sem ter escrito os outros dois fica com uma ferramenta sem regra."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="20" y="14" width="360" height="64" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="36" y="41" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Princípio</text><text x="36" y="64" font-size="15" text-anchor="start" fill="#e6edf3">o lugar não autoriza</text><text x="368" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">muda em décadas</text><path d="M200 78V102" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 105l-6 -10h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M200 78V102"/></circle><text x="212" y="97" font-size="15" text-anchor="start" fill="#a9b7c6">vira um plano</text><rect x="20" y="106" width="360" height="64" rx="10" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="36" y="133" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Arquitetura</text><text x="36" y="156" font-size="15" text-anchor="start" fill="#e6edf3">quem decide, quem aplica</text><text x="368" y="133" font-size="15" text-anchor="end" fill="#a9b7c6">muda em anos</text><path d="M200 170V194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 197l-6 -10h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.8s" repeatCount="indefinite" path="M200 170V194"/></circle><text x="212" y="189" font-size="15" text-anchor="start" fill="#a9b7c6">é servida por</text><rect x="20" y="198" width="360" height="64" rx="10" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="225" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Produto</text><text x="36" y="248" font-size="15" text-anchor="start" fill="#e6edf3">o que você assina</text><text x="368" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">muda no contrato</text><text x="200" y="294" font-size="15" text-anchor="middle" fill="#34d399">comprar o de baixo não traz os de cima</text></svg>
```

O **princípio** é de graça e não faz nada sozinho. A **arquitetura** é o plano que diz que peças decidem, que peças aplicam, que sinais entram e quem mantém cada lista. O NIST a define como o plano de segurança da organização, com relações entre componentes, fluxos de trabalho e políticas [@rose2020, p. 4]. O **produto** é o que o fornecedor entrega: um portal, um agente instalado no computador, um serviço de identidade.

O próprio NIST descreve três caminhos de montagem e avisa que uma solução completa mistura os três [@rose2020, p. 11-13]:

| Caminho | O que puxa a regra | Combina com | O que ele deixa aberto |
|---|---|---|---|
| Governo de identidade | Quem é a pessoa ou o serviço | Sistemas em nuvem, visitantes na rede | A rede básica continua visível a quem entra nela |
| Microssegmentação | Em que pedaço da rede o recurso mora | Servidores próprios, sistemas antigos | Depende de um cadastro de identidade para funcionar por inteiro |
| Perímetro definido por software | Um controlador que abre caminhos sob pedido | Acesso remoto, várias redes | Mais uma peça central para manter no ar |

Um fornecedor de rede vende o segundo e chama de zero trust. Um fornecedor de identidade vende o primeiro e chama de zero trust. Os dois dizem a verdade sobre uma parte. A pergunta que organiza a reunião de compra é: "qual das quatro exigências da definição este produto entrega, e quem entrega as outras?".

## As fontes oficiais concordam no centro e divergem na borda
Ler quatro documentos oficiais lado a lado mostra o que é núcleo e o que é escolha de cada governo.

| Pergunta | NIST, 2020 | Reino Unido, revisto em 2026 | Governo dos EUA, 2022 | CMN, Brasil, 2025 |
|---|---|---|---|---|
| Que tipo de texto é? | Orientação, sem obrigação | Orientação | Ordem a órgãos federais, com prazo | Regra para instituições financeiras |
| A rede interna autoriza? | Não | Não, inclusive a sua | Não; a pessoa entra no aplicativo, e não na rede | Pede acesso limitado a pessoas e aparelhos autorizados |
| O aparelho conta? | Sim, conforme o estado | Sim, a saúde dele é um sinal | Ao menos um sinal do aparelho | Só dispositivos autorizados |
| Segundo fator | Para parte ou para todos os recursos | Autenticação forte conforme o valor | Para todos os servidores públicos, e resistente a isca | Para entrar na rede vindo de fora |
| Usa o nome zero trust? | Sim | Sim | Sim | Não, no trecho que lemos |

As fontes da tabela são [@rose2020, p. 6-8], [@ncsc2026], [@omb2022, p. 3, 5] e [@cmn5274].

A última coluna merece atenção. A Resolução CMN 5.274, de dezembro de 2025, exige mecanismos que limitem a rede corporativa a **usuários credenciados e dispositivos autorizados**, revisão periódica de permissões e múltiplos fatores para quem entra **a partir de ambientes externos** [@cmn5274]. Ela pede várias peças do modelo sem usar o nome. E a última exigência ainda distingue o lado de fora do lado de dentro. Um banco que cumpre só o texto pode continuar com um interior macio. Um banco que segue o NIST vai além do que essa frase pede. Os detalhes da norma ficam em [aula:cmn5274] e [aula:acessorede].

## O que fica com as aulas vizinhas
Esta aula cuida da **decisão de acesso** e do que a sustenta. Onde pôr a regra na entrada de um sistema é assunto de [aula:gateway]. Fazer serviços se identificarem entre si, com certificado que troca sozinho, é assunto de [aula:mesh]. Escrever a frase da política e testá-la está em [aula:politicaacesso]. Reduzir uma permissão ampla com prova de uso é de [aula:menorpriv]. A cifra que protege o caminho e as chaves por trás dela ficam em [aula:cripto].

# imagine
## O prédio acerta na porta e esconde quem faz a lista
**Onde acerta.** Vinte ateliês, vinte portas, uma pergunta em cada uma. O NIST usa um exemplo parecido, o aeroporto: depois da inspeção, todo mundo que circula no saguão é tratado como confiável, porque a última conferência ficou para trás. Ele chama esse espaço de **zona de confiança implícita** e pede que ela seja a menor possível [@rose2020, p. 5]. O corredor do prédio antigo era uma zona dessas, do tamanho do prédio. No modelo novo, ela encolhe até o ateliê.

**Onde engana.** Uma porta física decide uma vez. Quem entrou, entrou. Na versão digital a porta continua olhando, e pode fechar com a pessoa lá dentro, no meio de uma frase. Isso protege, e também derruba uma apresentação às dez da manhã.

**O que esconde.** Alguém escreveu a lista de crachás. Alguém tira da lista quem saiu do coral em agosto. Alguém atende quando a leitora da porta quebra num sábado. A história mostra vinte portas e nenhuma dessas pessoas, e é nelas que o custo mora. Também não conta que as vinte leitoras consultam a mesma central: se a central cai, a ceramista fica do lado de fora com o forno ligado.

**E um detalhe de convivência.** Em um prédio com porta que registra tudo, dá para saber quanto tempo cada artista passa no banheiro. O registro nasceu para achar um ladrão e serve, sem nenhuma mudança técnica, para vigiar gente que trabalha. A parte "Quebre de propósito" volta a isso.

# preveja
## Quem aposta em Lia na sede está usando uma regra que já funcionou
Muita gente responde que Lia passa na sede, com a mesma naturalidade com que Solange perguntou para que serve a rede. A aposta tem uma razão histórica. Quando só havia computadores da empresa, em prédios da empresa, estar na rede era um bom indício de ser alguém da equipe. O lugar funcionava como resumo de várias provas.

Rory Ward e Betsy Beyer, do Google, descrevem quando o resumo parou de servir: equipes que trabalham na rua, aparelhos variados e sistemas fora do prédio. O perímetro deixou de coincidir com o endereço, e o interior deixou de ser um lugar protegido [@ward2014, p. 6]. O erro de previsão, então, é usar um atalho depois que o mundo que o sustentava mudou. Não há nada de tolo nele. Há um hábito com a data vencida.

## Quatro previsões que a pesquisa corrige
**"Com segundo fator, a conta está segura."** Está muito mais segura. Uma equipe da Microsoft estimou, em contas comerciais com atividade suspeita entre abril e setembro de 2022, que o segundo fator reduziu o risco de invasão em 99,22%. Entre contas cuja senha já tinha vazado, ele barrou 98,56% dos ataques [@meyer2023, p. 1, 3-4]. A diferença entre os dois números é a parte útil. No segundo grupo, 1,44% das tentativas passou. Em mil contas com senha vazada e atacadas, são cerca de 14. A frase da primeira passada, de que a senha roubada para no segundo fator, vale quase sempre, e nós a corrigimos lá para dizer isso.

**"Mais provas, mais segurança, e o resto fica igual."** O resto muda. No Google, Periwinkle Doerfler e colegas olharam os dois lados. Desafios ligados ao aparelho barraram mais de 94% das tentativas que vieram de isca e todas as automáticas. E, em uma amostra de 1,2 milhão de pessoas legítimas, 52% **não** conseguiram entrar naquela tentativa. Quase todas, 97%, acabaram entrando pouco tempo depois [@doerfler2019]. O estudo mede entradas que o sistema já achava suspeitas, em contas pessoais. Não transfira o 52% para a sua empresa. Transfira a pergunta: quantas pessoas certas tropeçam na nossa porta, e o que elas fazem em seguida?

**"Rede dividida é rede protegida."** Uma equipe da Universidade Macquarie, na Austrália, comparou duas redes reais antes e depois da divisão em pedaços. As ligações diretas permitidas caíram cerca de 95% nas duas. Na universidade, porém, a quantidade de máquinas que ainda se alcançava **de salto em salto** caiu só 5,6% [@basta2022, p. 6]. A parte "Veja acontecer" reproduz esse resultado em um exemplo pequeno e mostra de onde ele vem.

**"Isso é para empresa grande."** O NIST lista essa crença entre os obstáculos que encontrou, ao lado do medo de estragar a experiência de quem usa [@borchert2025, p. 5]. O guia responde que se trata de princípios, úteis em qualquer tamanho. Uma pesquisa com 64 profissionais da Ásia e do Pacífico encontrou o que mais pesa para as empresas menores: a complexidade de administrar identidades e de fazer isso crescer [@deng2026]. As duas fontes concordam mais do que parece. Os princípios cabem na fundação Tear. O pacote completo, com agente em cada máquina e central de monitoramento de plantão, talvez não caiba.

## O nome da coisa empurra a previsão
Há um viés mais discreto. "Zero" soa como um estado que se atinge. Quem ouve prevê um projeto com fim: compra, instala, declara pronto. As fontes oficiais dizem o contrário com todas as letras. A migração é um caminho, e a maioria das organizações vai conviver com os dois modelos, o do muro e o da decisão por pedido, **por tempo indefinido** [@rose2020, p. 36].

Ao ler um plano, procure a data de término. Se houver uma, pergunte o que acontece no mês seguinte com a lista de papéis, com o inventário de aparelhos e com as exceções. Uma arquitetura sem resposta para o mês seguinte é um muro novo com nome moderno.

# rodar
A manhã da fundação Tear mostrou três pedidos. Esta parte põe números em quatro perguntas que a equipe de Ravi vai enfrentar depois: de quanto em quanto tempo olhar, quanto o prazo custa em atenção, quando o alarme atrapalha mais do que ajuda e por que dividir a rede pode não mudar nada. Os programas abaixo rodam com Python puro. Os números de entrada são inventados para a aula; as contas, não.

## A janela entre o problema e a porta fechada
Um aparelho fica ruim no meio da sessão. O sistema olha de tempos em tempos. Quanto dura, em média, a exposição?

::: teorema Metade do intervalo
Se as conferências acontecem a cada $c$ minutos e o problema pode surgir em qualquer instante com a mesma chance, a exposição média até a próxima conferência é $c/2$ e a pior se aproxima de $c$.
:::

::: demonstracao
Chame de $x$ o tempo entre a última conferência e o problema. Pela hipótese, $x$ se distribui por igual entre $0$ e $c$. A próxima conferência acontece quando se completa $c$, e a exposição é $c - x$. A média de $x$ é $c/2$, então a média de $c - x$ é $c - c/2 = c/2$. Quando $x$ se aproxima de $0$, a exposição se aproxima de $c$ e não passa disso, porque há uma conferência ao fim de cada intervalo. $\blacksquare$
:::

A hipótese "com a mesma chance" é forte. Um ataque que espera a conferência passar para agir faz $x$ ficar perto de zero, e a exposição perto de $c$. Quem planeja contra acidente usa a média. Quem planeja contra alguém que observa usa o pior caso.

O programa faz a versão em minutos inteiros, com o problema surgindo em cada minuto possível, e acrescenta a carga: 12 pessoas, 8 horas.

```python rodar
def janela(intervalo):
    esperas = [(-m) % intervalo for m in range(1, intervalo + 1)]
    return sum(esperas) / intervalo, max(esperas)


pessoas, horas = 12, 8
for intervalo in (20, 10, 5, 1):
    media, pior = janela(intervalo)
    por_dia = pessoas * horas * 60 // intervalo
    print(
        f"a cada {intervalo:2} min: média {media:4.1f}, "
        f"pior {pior:2}, {por_dia:4} conferências por dia"
    )
```

Em minutos inteiros a média fica em $(c-1)/2$, um pouco abaixo de $c/2$, porque o problema que surge no minuto exato da conferência é visto na hora. Repare na coluna da direita. Dividir a exposição por dois custa o dobro de conferências, sempre. Não existe um ponto em que a conta fique barata; existe um ponto em que a equipe decide parar.

Há outra saída: não perguntar, e ser avisado. Em agosto de 2025, a OpenID Foundation publicou a versão final de um padrão para isso. Ele define oito avisos que um sistema manda a outro, entre eles *sessão revogada*, *credencial trocada*, *mudança na conformidade do aparelho* e *mudança no nível de risco* [@caep2025]. O aviso troca a janela média de $c/2$ pelo tempo de entrega. E traz uma dependência nova: se o aviso se perde, ninguém sabe que ele existiu. Por isso os dois andam juntos na prática recomendada por esta aula: aviso para a rapidez, conferência espaçada para apanhar o que se perdeu. É o mesmo raciocínio de um banco que recebe eventos e ainda assim confere totais no fim do dia, em [aula:reconciliar].

## O prazo da sessão se paga em atenção, e atenção também acaba
A equipe da folha fazia 96 pedidos por dia com o prazo de 60 minutos. Suponha 20 segundos para largar o que se fazia, confirmar e voltar.

| Prazo | Pedidos por dia | Minutos por dia, na equipe | Horas em 22 dias |
|---|---|---|---|
| 60 minutos para todos | 96 | 32 | 11,7 |
| 240 na sede e 60 fora | 42 | 14 | 5,1 |
| 240 minutos para todos | 24 | 8 | 2,9 |

Onze horas e meia por mês, em doze pessoas, parece pouco. Cormac Herley propôs em 2009 um jeito desconfortável de julgar esse "pouco". Se um ataque atinge 1% das pessoas por ano e cada vítima perde 10 horas para se recuperar, uma medida que evitasse **todos** os casos só compensaria, em tempo, se custasse menos de um segundo por dia a cada pessoa [@herley2009, p. 2]. A conta fecha: 10 horas são 36.000 segundos, 1% disso é 360, e 360 dividido por 365 dá 0,99.

O argumento tem um limite que Herley reconhece e que muda tudo aqui: ele fala de prejuízo que cai sobre a própria pessoa e se mede em horas dela. A folha de pagamento guarda dados de **todo mundo** da fundação. Se vazar, quem paga não é quem clicou. O tempo de Lia protege Otto. Isso justifica pedir mais de Lia, e também obriga a fundação a tratar o tempo dela como despesa, com nome e linha no orçamento, e não como obrigação moral.

O NIST dá faixas para comparar. No nível intermediário de garantia, a recomendação é pedir nova autenticação completa em até 24 horas e encerrar a sessão parada em até 1 hora. No nível mais alto, 12 horas são o limite, com 15 minutos de inatividade [@temoshok2025, p. 7, 9, 11]. Os 60 minutos fixos da fundação são mais curtos que os dois, e contam até para quem está digitando. Isso não prova que estejam errados. Prova que alguém precisa explicar por quê.

A melhor saída costuma ser trocar o tipo de prazo. Prazo por **inatividade** pega a mesa abandonada. Prazo por **sinal** pega o aparelho que piorou. Prazo por **relógio** pega os dois mal e irrita quem está trabalhando. O relógio serve de rede embaixo dos outros.

## Quando quase todo alarme barra a pessoa certa
O fornecedor oferece um "índice de risco" que derruba sessões suspeitas. Na demonstração, ele pega 90% dos casos ruins e erra só 2% dos bons. Parece ótimo. Falta uma informação: quantos casos ruins existem.

A folha recebe 96 pedidos por dia, 2.112 por mês de 22 dias. Suponha 2 pedidos ruins no mês, o que já seria um mês péssimo.

```python rodar
pedidos = 96 * 22
ruins = 2
pega = 0.90
for engano in (0.05, 0.02, 0.005, 0.0005):
    certos = ruins * pega
    barrados = (pedidos - ruins) * engano
    parte = certos / (certos + barrados)
    print(
        f"erra {engano:.2%} dos bons: barra {barrados:5.1f} "
        f"pessoas certas; acerta {parte:.0%} dos alarmes"
    )
```

Com 2% de erro, o índice barra 42 vezes a pessoa certa e acerta 4% dos alarmes. A raiz é aritmética: 2% de muita gente boa é mais do que 90% de quase ninguém. Estatísticos chamam isso de **falácia da taxa de base**, e ela não depende da qualidade do fornecedor. Só ao errar 5 vezes em cada 10 mil é que o alarme passa a acertar na maioria.

::: teorema Quanto erro cabe
Seja $b$ a parcela de pedidos ruins, $d$ a parcela deles que o alarme pega e $f$ a parcela dos bons que ele barra. Mais da metade dos alarmes é verdadeira se, e somente se, $f < \dfrac{b\,d}{1-b}$.
:::

::: demonstracao
De todos os pedidos, uma parcela $b\,d$ é ruim e barrada, e uma parcela $(1-b)f$ é boa e barrada. A fração verdadeira dos alarmes é $\dfrac{b\,d}{b\,d + (1-b)f}$. Ela passa de $1/2$ exatamente quando $b\,d > (1-b)f$. Como $1-b$ é positivo, dividir por ele mantém o sinal e dá $f < b\,d/(1-b)$. $\blacksquare$
:::

No exemplo, $b = 2/2112$, cerca de 0,00095, e $d = 0{,}9$. O limite fica perto de 0,00085, ou menos de 1 erro em mil. Peça esse número ao fornecedor. A maioria das demonstrações mostra $d$ e cala sobre $f$.

A consequência de desenho: um sinal fraco não deve fechar a porta. Ele pode **pedir mais uma prova**, encurtar o prazo ou avisar uma pessoa. Fechar fica para sinais que quase nunca erram, como "este aparelho foi dado como roubado". O próprio NIST coloca o equilíbrio entre segurança, disponibilidade, facilidade de uso e custo dentro do princípio 6, o da reavaliação contínua [@rose2020, p. 7].

E provas somam erros. Se três conferências independentes barram, cada uma, 2% das pessoas certas, a parcela que passa pelas três é $0{,}98^3$, ou 94,1%. São 5,9% de gente certa do lado de fora, e cada fornecedor jurando que erra só 2%.

## Cortar ligações não é o mesmo que cortar alcance
O segundo caminho do NIST divide a rede em pedaços. A figura e o programa comparam três redes com 40 máquinas em quatro grupos e um servidor comum, que pode ser o de identidade, o de cópias de segurança ou o de atualizações.

```svg alt="Três redes com 40 máquinas e um servidor comum: na plana e na de grupos com servidor que fala com todos, tudo é alcançado; na terceira, só o grupo da máquina invadida e o servidor" legenda="Compare a segunda com a primeira. As ligações caíram de 1.640 para 440, e o alcance de quem invade não mudou. O que mudou o alcance foi o sentido da conversa do servidor comum."
<svg viewBox="0 0 400 402" font-family="system-ui"><rect width="400" height="402" fill="#0f1419"/><rect x="10" y="10" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Rede plana</text><text x="24" y="110" font-size="15" text-anchor="start" fill="#a9b7c6">1.640 ligações</text><text x="376" y="110" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">alcança 40</text><rect x="28" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><circle cx="200" cy="67" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="10" y="134" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Grupos, comum fala com todos</text><text x="24" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">440 ligações</text><text x="376" y="234" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">alcança 40</text><rect x="28" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><circle cx="200" cy="191" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="10" y="258" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="282" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Grupos, comum só responde</text><text x="24" y="358" font-size="15" text-anchor="start" fill="#a9b7c6">400 ligações</text><text x="376" y="358" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">alcança 10</text><rect x="28" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="119" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="132" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="145" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="158" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="106" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="119" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="132" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="145" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="158" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="232" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="245" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="258" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="271" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="284" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="232" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="245" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="258" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="271" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="284" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="310" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="323" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="336" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="349" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="362" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="310" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="323" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="336" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="349" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="362" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><circle cx="200" cy="315" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="24" y="377" width="10" height="13" rx="3" fill="#fb8b8b"/><text x="42" y="388" font-size="15" text-anchor="start" fill="#fb8b8b">alcançada</text><rect x="138" y="377" width="10" height="13" rx="3" fill="#4b5a6b"/><text x="156" y="388" font-size="15" text-anchor="start" fill="#a9b7c6">a salvo</text><circle cx="238" cy="383" r="7" fill="none" stroke="#facc15" stroke-width="3"/><text x="252" y="388" font-size="15" text-anchor="start" fill="#facc15">servidor comum</text></svg>
```

```python rodar
def alcance(setas, inicio):
    vistos, fila = {inicio}, [inicio]
    while fila:
        for vizinha in setas[fila.pop()]:
            if vizinha not in vistos:
                vistos.add(vizinha)
                fila.append(vizinha)
    return len(vistos) - 1


def redes():
    maquinas = [(g, i) for g in range(4) for i in range(10)]
    todas = maquinas + ["comum"]
    plana = {m: set(todas) - {m} for m in todas}
    grupo = {m: {x for x in maquinas if x[0] == m[0]} - {m} for m in maquinas}
    ida_volta = {m: v | {"comum"} for m, v in grupo.items()}
    so_ida = dict(ida_volta, comum=set())
    ida_volta["comum"] = set(maquinas)
    return {
        "plana": plana,
        "grupos, comum fala com todos": ida_volta,
        "grupos, comum só responde": so_ida,
    }


for nome, setas in redes().items():
    ligacoes = sum(len(v) for v in setas.values())
    total = alcance(setas, (0, 0))
    print(f"{nome}: {ligacoes} ligações, uma máquina invadida alcança {total}")
```

Na segunda rede, 73% das ligações sumiram, e quem invade uma máquina continua chegando às outras 40 posições. O caminho passa pelo servidor comum: a máquina invadida fala com ele, ele fala com todas. Na terceira, o servidor só **responde**. Quem invade alcança os nove vizinhos e o servidor, e para.

É a explicação do resultado que apareceu em "Preveja". A equipe de Macquarie registrou que as máquinas mais ligadas depois da divisão eram justamente as de serviços comuns de administração, como diretório, cópias de segurança e nomes. Na universidade havia mais delas, e o alcance em cadeia caiu 5,6%. Na organização de cuidados, caiu 27,3% [@basta2022, p. 6].

::: teorema O alcance não vê quantas ligações você cortou
Em uma rede com $n$ máquinas, é possível ter o alcance máximo com $n$ ligações de sentido único, enquanto a rede plana tem $n(n-1)$.
:::

::: demonstracao
Ponha as máquinas em círculo e deixe cada uma falar só com a seguinte. São $n$ ligações. De qualquer máquina, seguindo as setas, chega-se a todas as outras em até $n-1$ passos. O alcance é $n-1$, igual ao da rede plana, onde cada uma das $n$ máquinas fala com as $n-1$ restantes. $\blacksquare$
:::

O teorema é um aviso sobre indicador. "Reduzimos 95% das regras de rede" pode ser verdade e não dizer nada sobre até onde um invasor chega. O número que importa é o de alcance a partir de cada máquina, e ele se calcula com o próprio cadastro de regras, em uma tarde.

::: limite O que este modelo não representa
Alcançar não é invadir. Uma seta diz que a conversa é possível, e o invasor ainda precisa de uma falha ou de uma credencial do outro lado. O caminho mais longo também custa tempo e deixa rastro, e a equipe de Macquarie mede isso: na universidade, os caminhos de ataque mais curtos caíram de cerca de 1,6 milhão para 3.455 [@basta2022, p. 7]. O estudo trabalha com um grafo das duas redes, e não com ataques reais. Um dos quatro autores trabalha na ditno, empresa citada no próprio artigo entre as que vendem segmentação [@basta2022, p. 1].
:::

## A licença é uma linha da conta, e quase nunca a maior
O órgão de auditoria dos Estados Unidos descreve o custo sem dar valores: computação a mais, ferramentas novas, práticas novas e treinamento, que podem ser caros e demorados, além do trabalho de integrar peças que não foram feitas para conversar [@gao2022, p. 2]. Procuramos um custo total publicado e conferido por alguém de fora, e não encontramos. Sobra montar a própria conta. A tabela usa números inventados para a Tear, no primeiro ano.

| Linha | Conta | Reais no ano |
|---|---|---|
| Licença do serviço de identidade e do ponto de aplicação | 40 pessoas × 30 por mês × 12 | 14.400 |
| Aparelhos para quem não tem um em dia | 6 × 3.200 | 19.200 |
| Inventário e lista de papéis | 120 horas × 90 | 10.800 |
| Manter lista, exceções e balcão | 8 horas por mês × 12 × 90 | 8.640 |
| Espera de quem usa a folha, com prazo de 240 minutos | 2,9 horas por mês × 12 × 60 | 2.088 |
| **Total** | | **55.128** |

A licença é 26% da conta. Os aparelhos passam dela, e são a primeira linha a sumir da proposta, com a frase "requer dispositivo compatível". Quem lê essa frase já sabe quem vai pagar se ninguém perguntar.

Que redução de risco paga 55 mil reais por ano?

::: teorema A redução que empata
Seja $C$ o custo anual da medida, $P$ o prejuízo de um incidente e $p$ a chance anual dele, sem a medida. Se a medida leva essa chance para $p - \Delta$, ela se paga na média quando $\Delta \ge C/P$. Se $C/P > p$, nem a eliminação completa do risco paga a conta.
:::

::: demonstracao
O prejuízo médio anual cai de $pP$ para $(p-\Delta)P$, uma economia de $\Delta P$. Ela cobre o custo quando $\Delta P \ge C$, isto é, $\Delta \ge C/P$. A chance não fica negativa, então $\Delta \le p$. Se $C/P > p$, nenhum $\Delta$ permitido alcança o valor necessário. $\blacksquare$
:::

Suponha que um vazamento da folha custe 600 mil reais à fundação, entre atendimento, multa, processo e trabalho parado. Então $C/P$ é cerca de 0,092. A chance anual precisaria cair 9,2 pontos percentuais. Se hoje ela é de 15%, a medida teria de cortar 61% do risco. Se é de 5%, não há corte que pague.

Essa conta tem três usos honestos. Mostra que o tamanho do prejuízo e a chance de partida decidem mais do que o preço da licença. Mostra que vale separar as linhas: o segundo fator, sozinho, custa uma fração do total e é a parte com a melhor evidência. E mostra o que ela **não** responde, porque o prejuízo de Otto com o salário exposto não entra no caixa da fundação. A perda média também esconde o ano ruim, assunto de [aula:perdaesperada].

# linhas
## O caminho de um pedido, da cozinha de Lia até a folha
A regra da Tear cabe em três linhas. Por trás dela há uma conversa entre peças, e saber quem fala com quem mostra onde a coisa quebra. O NIST divide o ponto de decisão em dois [@rose2020, p. 9]:

1. Lia abre a folha. O pedido para no **ponto de aplicação**, a única peça que fica no caminho dos dados.
2. Ele leva a pergunta ao **motor de política**. O motor junta o que sabe: quem é Lia, que papel tem, como está o aparelho, o que a folha exige.
3. O motor responde sim ou não e **registra** a resposta com o motivo.
4. O **administrador de política** executa a decisão. Cria a credencial daquela sessão e manda o ponto de aplicação abrir.
5. Durante o uso, a mesma dupla pode mandar fechar.

Separar quem decide de quem executa parece burocracia até o dia de investigar um acesso indevido. Se o motor disse não e a porta abriu, o defeito está na execução. Se ele disse sim, está na regra ou no cadastro. São equipes, consertos e culpas diferentes.

Há uma regra de desenho escondida na lista. As peças que decidem conversam por um canal próprio, separado do caminho dos dados [@rose2020, p. 9]. Quem alcança a folha não deveria alcançar o motor. O gateway de uma API é um candidato natural a ponto de aplicação, com o limite que [aula:gateway] explica: ele sabe quem é a pessoa, e não sabe se aquele recibo é dela. Essa última pergunta continua dentro do sistema.

## Linha 1: três provas, e o que cada uma deixa passar
A primeira linha da regra pede segundo fator, papel e aparelho. Cada prova responde a uma pergunta e se cala sobre as outras.

| Prova | O que ela mostra | O que ela não mostra | Como costuma falhar |
|---|---|---|---|
| Segundo fator | Alguém com o celular de Lia está presente | Que é Lia, e que ela quer isto | Aprovação por hábito; código digitado em página falsa |
| Papel | A fundação disse que Lia cuida da folha | Que ela ainda cuida | Mudou de função e ninguém avisou |
| Aparelho em dia | O sistema tem as correções conhecidas | Que ele está limpo | O agente que informa o estado parou, ou mente |

A falha da primeira linha tem nome nas normas. O NIST descreve a **fadiga de autenticação**: alguém dispara muitos pedidos de aprovação até que a pessoa aceite um para se livrar do incômodo. Por isso, a versão de 2025 deixou de aceitar o botão isolado de aprovar e passou a exigir que um código passe de uma tela para a outra [@temoshok2025, p. 20].

O governo dos Estados Unidos foi mais longe com os próprios servidores. O memorando de 2022 manda abandonar métodos que não resistem a iscas, e cita SMS, ligação, códigos de uso único e notificações de aprovação [@omb2022, p. 7]. O que resiste é uma prova que só funciona no site verdadeiro, como a chave física ou a credencial guardada no aparelho e ligada ao endereço. O mesmo memorando manda acabar com a troca periódica de senha e com a exigência de caracteres especiais, porque elas levam a senhas piores no uso real [@omb2022, p. 8]. Se a sua empresa anuncia zero trust e ainda obriga a trocar a senha a cada 60 dias, ela somou um rito novo a um antigo.

A terceira linha é a mais honesta quando o programa admite a dúvida. Um aparelho pode estar *em dia*, *atrasado* ou *sem notícia*. O terceiro estado é o que as equipes esquecem de desenhar. O Google tratou assim: um aparelho que deixa de mandar notícias tem a confiança reavaliada, do mesmo jeito que um aparelho que muda [@osborn2016, p. 28].

## Linha 2: o papel é a parte mais barata de escrever e a mais cara de manter
"Lia cuida da folha" cabe em uma linha. Mantê-la verdadeira por cinco anos exige que alguém conte ao sistema quando Lia sair de férias, trocar de área ou for embora. No Google, a base de pessoas conversa com os processos de recursos humanos e muda quando alguém entra, sai ou troca de função [@ward2014, p. 7]. Essa ligação vale mais que o motor de política. Um motor excelente com um cadastro velho decide errado com rapidez e registro completo.

O NIST acrescenta uma ressalva que contraria a prática. Um conjunto de permissões dado a várias pessoas pode ser visto como papel, mas a permissão deveria ser atribuída **a cada pessoa**, e não só porque ela parece caber em um papel [@rose2020, p. 18]. Na Tear, isso quer dizer perguntar se todas as 12 pessoas da folha precisam de tudo: quem confere benefícios precisa ver salário? Quem fecha o mês precisa do endereço? O método para reduzir, com registro de uso na mão, está em [aula:menorpriv]. A comparação entre papéis e atributos em escala está em [aula:rbac].

## Linha 3: o prazo é o único controle que funciona quando todos os outros erram
A permissão que vence tem uma virtude rara. Ela não depende de ninguém perceber o erro. Um papel dado por engano na segunda, com prazo, some sozinho. Um papel dado por engano sem prazo dura até a próxima revisão, que pode nunca chegar.

Existe uma distinção que as três linhas da primeira passada juntam para caber na folha. **Prazo da sessão** é por quanto tempo a decisão de hoje vale. **Prazo da permissão** é até quando Lia está na lista. O primeiro se mede em minutos ou horas, e o segundo em meses. Encurtar a sessão para compensar uma lista que ninguém revisa cansa as 12 pessoas todos os dias e deixa intacto o problema da décima terceira, que saiu em março.

O princípio de Saltzer e Schroeder sobre memória volta aqui. Toda sessão é uma decisão guardada. Eles aceitavam guardar, com a condição de atualizar o que foi guardado quando a autorização muda [@saltzer1975]. Pergunte ao fornecedor: "se eu tirar Lia da lista agora, em quanto tempo a sessão aberta dela fecha?". A resposta honesta é um número. No Google, uma mudança de estado chegava às portas em menos de um segundo na maioria dos casos, e em vários minutos quando dependia de um sistema que precisava ser consultado de tempos em tempos [@osborn2016, p. 31, 33].

## Linhas 4 a 6: por que a mesma Lia recebe duas respostas
A Lia da linha 4 e a da linha 6 são a mesma pessoa. O sistema não decide sobre pessoas. Decide sobre a **combinação** de pessoa, aparelho, recurso e momento. O NIST chama essa combinação de sujeito autorizado: usuário, aplicação ou serviço, e aparelho, juntos [@rose2020, p. 4].

Há dois jeitos de transformar a combinação em resposta [@rose2020, p. 19]:

- **Por critérios.** Todas as provas precisam passar. É o que a Tear faz. A recusa tem um motivo que se consegue dizer em uma frase.
- **Por pontos.** Cada sinal soma ou tira, com um peso, e a porta abre acima de um limite. Um aparelho atrasado pode ser compensado por uma rede conhecida.

O segundo parece mais inteligente e tem dois custos. Lia recebe "pontuação insuficiente" e não sabe o que consertar. E o peso vira uma política escondida em um número que ninguém aprovou: se a rede da sede vale 40 pontos e o limite é 60, alguém decidiu que o lugar vale dois terços da confiança. O NIST lembra que os pesos podem ser um algoritmo proprietário do fornecedor [@rose2020, p. 19]. Nesse caso, a fundação terceirizou a regra sem perceber.

Para a folha, prefira critérios. Deixe os pontos para **pedir mais uma prova**, onde o erro custa vinte segundos em vez de um dia de trabalho.

## Juntar com "e" fecha, juntar com "ou" abre
A ordem das linhas da regra decidiu quem entrava na parte do atalho. Por trás há um fato de lógica que serve para revisar qualquer política em um minuto.

::: teorema Uma condição a mais
Seja $A$ o conjunto de pedidos que uma regra aceita e $L$ o conjunto dos que vêm da rede da sede. (1) Exigir também a rede aceita $A \cap L$, que nunca é maior que $A$. (2) Aceitar também quem está na rede aceita $A \cup L$, que nunca é menor que $A$ e contém **todos** os pedidos da rede.
:::

::: demonstracao
(1) Um pedido em $A \cap L$ está em $A$, por definição. Logo $A \cap L \subseteq A$. (2) Um pedido em $A$ está em $A \cup L$, logo $A \subseteq A \cup L$. Um pedido em $L$ também está em $A \cup L$, logo $L \subseteq A \cup L$, sem que nenhuma outra prova tenha sido examinada. $\blacksquare$
:::

"Se está na sede, abrir" é um **ou** disfarçado de primeira linha. Todas as provas seguintes ficam sem efeito para quem está na sede. "Se está na sede, abrir por mais tempo, depois das provas" mexe só no prazo, e o conjunto de quem entra não muda.

Leve daqui um hábito de revisão. Em uma política com exceções, sublinhe cada "ou", cada "exceto" e cada "liberar se". Para cada um, escreva o nome de uma pessoa concreta que passa **só** por ali. Se a pessoa for uma visitante com um cabo de rede, a regra está errada.

O outro lado do teorema também cobra. Cada "e" a mais nunca deixa entrar mais gente errada e nunca deixa entrar mais gente certa. Segurança e exclusão crescem juntas quando só se somam provas.

## O lugar como sinal: três usos legítimos
"A rede não autoriza" não quer dizer "ignore a rede". O NIST inclui o lugar entre os atributos que a política pode olhar [@rose2020, p. 6-7]. Três usos se sustentam:

- **Ajustar o prazo**, como a Tear fez com os 240 minutos, depois das provas.
- **Levantar dúvida.** O mesmo usuário em duas cidades com vinte minutos de diferença merece mais uma prova. O exemplo aparece até no padrão de avisos entre sistemas [@caep2025].
- **Diminuir ruído.** Um filtro na rede corta tentativas automáticas antes que cheguem à porta e poupa o motor.

O quarto uso, o de substituir uma prova, é o que o modelo proíbe. E todos os três têm um efeito que precisa ser dito: quem trabalha de casa, da estrada ou de um hotel recebe mais perguntas. Se a equipe remota é também a que tem mais gente com filhos pequenos, ou a que mora longe porque o aluguel perto da sede não cabe no salário, a regra técnica distribui incômodo por renda e por cuidado. Meça a quantidade de pedidos por grupo antes que alguém precise reclamar.

## Serviços também pedem acesso, e ninguém aprova por eles
Boa parte dos pedidos não tem gente do outro lado. O programa que gera recibos lê a folha às duas da manhã. Ele não tem celular para confirmar segundo fator.

O NIST estendeu o modelo para esse caso em 2023. A ideia central é trocar o endereço de rede pela **identidade do serviço**, provada por credencial própria, e aplicar as regras com gateways, ajudantes ao lado de cada serviço e uma infraestrutura que emite essas identidades [@chandramouli2023]. A decisão de adotar uma malha para isso tem conta própria, e ela está em [aula:mesh].

Para a Tear, a versão modesta resolve: o programa de recibos tem uma identidade só dele, lê só os campos do recibo, só no horário em que roda, e a credencial vence. O erro frequente é proteger a porta das pessoas com três provas e deixar ao lado uma conta de serviço com senha eterna e acesso a tudo. O NIST lista esse risco entre as ameaças próprias do modelo: um programa pode ter uma barra de autenticação mais baixa que a de uma pessoa para executar tarefas administrativas [@rose2020, p. 31].

## Por onde começar, e por que esta aula discorda um pouco do NIST
A Tear começou pela folha, um recurso de risco alto. O NIST sugere o contrário: uma organização **pode querer** começar por um processo de risco baixo, porque a interrupção não atinge a casa inteira, e levar os críticos depois de ganhar experiência. O mesmo texto diz também que um sistema usado por um grupo identificado, como o de compras, pode ser melhor primeiro passo do que um que todo mundo usa, como o e-mail [@rose2020, p. 39].

A folha atende à segunda sugestão, com 12 pessoas, e contraria a primeira. A escolha se defende com três condições, e sem elas o conselho do NIST é melhor:

1. Existe um caminho de emergência ensaiado, para o dia do pagamento.
2. A regra nova roda antes em **modo de observação**, anotando o que recusaria sem recusar.
3. Quem é dona do processo, e não só a segurança, aceita a data.

O modo de observação merece destaque, porque foi o que permitiu ao Google mudar sem parar. A equipe criou um simulador que rodava no computador de cada pessoa, com a rede antiga ainda valendo, e registrava o que a rede nova teria bloqueado. Só mudavam de rede os aparelhos cujo tráfego já passaria [@peck2017, p. 51]. Uma fundação do tamanho da Tear faz isso com um registro e uma planilha durante duas semanas.

## Cinco degraus, e a prova que libera o seguinte
O NIST descreve a migração como um ciclo: levantar o que existe, avaliar o risco, escrever a política, implantar, observar e voltar ao começo [@rose2020, p. 37-40]. Para uma equipe pequena, a ordem abaixo põe uma prova em cada passagem. A proposta é da aula.

| Degrau | O que se faz | Prova para subir |
|---|---|---|
| 1. Saber | Lista de recursos, pessoas, programas e aparelhos de **um** processo | A lista tirada do registro bate com a que a dona do processo escreveu |
| 2. Observar | A regra roda e só anota | Duas semanas com menos de uma recusa indevida por dia |
| 3. Provar identidade | Segundo fator resistente a isca, contas individuais | Nenhuma conta compartilhada; duas formas de recuperar acesso |
| 4. Fechar | A regra passa a valer, com exceções de dono e prazo | Tempo para voltar a trabalhar depois de um não: minutos |
| 5. Cortar o atalho antigo | A rede deixa de abrir o recurso; o caminho velho é desligado | Tentativa a partir da sede, sem provas, recusada |

O degrau 5 é o que mais convém cobrar em uma apresentação de resultados. Enquanto o caminho antigo existe, a fundação tem duas portas e trancou uma.

As exceções do degrau 4 têm um desenho testado. No Google, cada uma nascia com **dona** e **data de vencimento**, cobradas por programa e não por memória. A pressão ficava sobre quem mantinha o serviço que não se adaptava, e não sobre quem o usava. O artigo também conta o preço: com o tempo, ficou mais difícil responder à pergunta "por que me negaram?" [@osborn2016, p. 32].

## Medir maturidade não é medir proteção
Quem procura um roteiro encontra modelos de maturidade. O do governo dos Estados Unidos organiza o esforço em cinco áreas, identidade, aparelhos, redes, aplicações e dados, com três temas que atravessam todas: visibilidade, automação e governança [@omb2022, p. 4]. Tentamos abrir o modelo completo, da agência CISA, e o site recusou a leitura automática; o que está aqui vem do memorando que o adota.

O modelo serve para conversar: mostra que uma organização pode ter identidade excelente e nenhuma ideia de que aparelhos possui. Arruda usou o da CISA em um órgão federal brasileiro, com um método em que as próprias pessoas que decidem constroem os pesos, e o ganho relatado foi entender melhor o problema e a ordem dos controles [@arruda2023, p. 57-58]. É um bom ganho. Repare que ninguém mediu incidentes.

O risco aparece quando o nível vira meta. "Chegar ao nível 3 até dezembro" leva a comprar o que pontua. O nível descreve o que a organização **instalou**, e não o que um invasor consegue fazer. Ao lado de cada nota de maturidade, ponha uma medida de resultado: o alcance a partir de uma máquina qualquer, o tempo para fechar uma sessão, a parcela de contas com segundo fator resistente. O que acontece com um número que vira alvo está em [aula:goodhart].

# quebre
## O que foi medido, e o que ninguém mediu
Uma proposta comercial costuma trazer um número grande de redução de risco. Procuramos de onde um número desses poderia vir. A figura resume o que encontramos.

```svg alt="Quatro barras de evidência, da mais direta para a menos: segundo fator, segmentação, conferência contínua e o conjunto" legenda="Quanto mais longa a barra, mais direta é a medida que encontramos. O tamanho é um juízo desta aula, e não um número de estudo. O conjunto, que é o que se vende, tem a barra mais curta."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="16" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Segundo fator</text><text x="384" y="30" font-size="15" text-anchor="end" fill="#a9b7c6">contas reais, em duas empresas</text><rect x="16" y="40" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="40" width="330" height="16" rx="5" fill="#34d399"/><text x="16" y="98" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Segmentação</text><text x="384" y="98" font-size="15" text-anchor="end" fill="#a9b7c6">duas redes, em modelo</text><rect x="16" y="108" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="108" width="250" height="16" rx="5" fill="#facc15"/><text x="16" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Conferência contínua</text><text x="384" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">pouco publicada</text><rect x="16" y="176" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="176" width="130" height="16" rx="5" fill="#facc15"/><text x="16" y="234" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">O conjunto</text><text x="384" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">sem grupo de comparação</text><rect x="16" y="244" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="244" width="60" height="16" rx="5" fill="#fb8b8b"/><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">barra maior: evidência mais direta (juízo da aula)</text></svg>
```

| Peça | O que se mediu | Onde | O que falta |
|---|---|---|---|
| Segundo fator | Queda de 99,22% no risco de invasão de contas | Contas comerciais da Microsoft, 2022 [@meyer2023, p. 4] | Sorteio: quem liga o segundo fator pode ser mais cuidadoso em tudo |
| Desafio ligado ao aparelho | Mais de 94% das iscas e 100% dos robôs barrados | Contas do Google [@doerfler2019] | Contas de trabalho, com ataque dirigido e paciente |
| Segmentação | Ligações diretas 95% menores; alcance em cadeia, de 5,6% a 27,3% menor | Duas redes, em modelo de grafo [@basta2022, p. 6] | Ataques reais, antes e depois |
| Decisão por sessão e reavaliação contínua | Descrição de quem implantou | Google e laboratório do NIST [@osborn2016; @borchert2025] | Efeito separado do resto, custo publicado |
| A arquitetura inteira | Opinião de profissionais e correlação com incidentes | Questionários e bases de incidentes [@aiello2024; @menard2025] | Comparação com organizações parecidas que não adotaram |

Os dois estudos do segundo fator foram feitos por quem vende ou opera o serviço medido. Isso não os invalida: só essas empresas têm os dados. Pede leitura dupla. O artigo da Microsoft é claro sobre o método, uma amostra revisada à mão e uma estimativa para o conjunto, e termina recomendando o que a empresa oferece [@meyer2023, p. 2-4]. A ressalva sobre o sorteio é desta aula.

O laboratório do NIST é outro caso instrutivo. Em 2025 ele publicou 19 montagens feitas com produtos de 24 fornecedores [@borchert2025, p. 1]. É prova de que as peças **encaixam**. Não é prova de que a organização montada sofre menos. O guia não promete isso, e propostas que o citam às vezes prometem.

Uma revisão de 91 artigos publicados entre 2016 e 2025 chega à mesma lacuna: as perguntas sobre benefício no mundo real diante da complexidade, do consumo de recursos e da experiência de quem usa continuam, em grande parte, sem resposta [@gambo2025]. O órgão de auditoria dos Estados Unidos pôs a pergunta em forma de política pública: que metas e medidas ajudariam a justificar o investimento? [@gao2022, p. 2].

Nesta busca não encontramos nenhum estudo que comparasse, com grupo de controle, organizações com e sem a arquitetura completa. A busca foi em inglês e português, em bases abertas, em dezembro de 2026. Isso não prova que não exista.

## A tese que quis provar o todo
Samuel Aiello defendeu em dezembro de 2024, na Dakota State University, uma tese com a pergunta certa no título: qual é o impacto do zero trust na prevenção de ataques? Vale lê-la com calma, porque ela mostra por que a resposta é difícil.

Ele ouviu 138 profissionais de segurança, 78,3% deles na América do Norte [@aiello2024, p. 60, 98]. No meio do trabalho, o texto afirma que os ambientes com zero trust se saíram melhor em todos os casos [@aiello2024, p. 65]. Um dos testes que a tese apresenta diz outra coisa. Organizações com e sem uma das ferramentas associadas ao modelo, a que vigia a configuração da nuvem, relataram acesso indevido em proporções parecidas: 29 contra 32 respostas, sem diferença estatística ($p = 0{,}332$) [@aiello2024, p. 118].

No fim, os limites são listados com franqueza. A amostra é de conveniência. Os dados são o que cada pessoa contou, sem conferência. Quem respondeu já conhecia o tema. E não houve **grupo de comparação** de organizações sem zero trust, o que torna difícil afirmar vantagem [@aiello2024, p. 176-177].

Um leitor apressado cita a página 65. Um leitor cuidadoso cita a 177. Ao receber um estudo em uma proposta, vá primeiro à seção de limites e procure duas coisas: com quem se comparou, e quem contou os incidentes.

## Dez anos de vazamentos e um resultado incômodo
Philip Menard, Elizabeth Reyes e Ray Bateman seguiram outro caminho. Usaram uma década de incidentes reunidos pela Verizon para inferir, a partir do que deu errado, que práticas faltavam. O resumo conta que alguns aspectos do zero trust aparecem ligados a **menos** incidentes e outros a **mais** [@menard2025].

Lemos só o resumo, e ele não diz quais são quais. Mesmo assim, o sinal trocado ensina. Três explicações cabem, e nenhuma exige que a prática faça mal:

- **Quem foi atacado reforçou.** A ferramenta veio depois do incidente e aparece junto com ele.
- **Quem olha mais, acha mais.** Uma organização com bom registro conta incidentes que a outra nem percebeu.
- **Quem é mais atacado compra mais.** Bancos aparecem com mais controles e mais ataques.

As três são hipóteses desta aula. Servem para os dois lados: um gráfico em que os adotantes sofrem menos também pode ser só o retrato de quem tem mais dinheiro.

## O caso que todo mundo cita, contado por quem fez
O Google publicou uma série de artigos sobre a própria mudança, o BeyondCorp. É o relato mais detalhado que existe em público e foi escrito por funcionários da empresa. Leia com as duas informações na cabeça.

**O que foi bem.** O acesso deixou de depender da rede, e o trabalho de usar e manter a VPN caiu muito. Em um ano de migração automática, mais da metade dos aparelhos já estava na rede sem privilégio [@peck2017, p. 52].

**O que levou tempo.** Antes daquele ano houve outros. Só a primeira camada, a que identifica o aparelho ao ligar o cabo, levou anos. Mais alguns se passaram até o inventário poder decidir [@peck2017, p. 51].

**O que resistiu.** Programas que não falam a língua da web: editores de projeto que dependem de pasta de rede, programas antigos que abrem conexões próprias, servidores de licença. Cada um virou um projeto [@peck2017, p. 51-53]. A empresa reconhece uma vantagem rara: a maior parte dos aplicativos mais usados já funcionava no navegador [@peck2017, p. 52]. A sua talvez não tenha essa sorte.

**O que deu errado no cadastro.** Um número de série digitado com letras trocadas, uma peça movida de um computador para outro no conserto. Uma parcela pequena de registros errados podia trancar centenas ou milhares de pessoas para fora [@osborn2016, p. 33].

**O que virou volume.** O intermediário devolvia cerca de 12 milhões de páginas de recusa por dia. Descobrir a causa de uma só podia tomar minutos de uma pessoa experiente. A resposta foi construir um portal que explica o motivo e o conserto em linguagem comum [@escobedo2017, p. 41-42]. O número inclui toda recusa do intermediário, por qualquer razão, e não só gente certa barrada por engano.

**O que não se sabe.** O artigo diz que os ganhos de produtividade superam com folga o custo, segundo estimativas aproximadas da equipe [@peck2017, p. 52]. As estimativas não foram publicadas. Também não há número de incidentes antes e depois. Quem usa o BeyondCorp para justificar um orçamento está usando um exemplo de que **dá para fazer**, em uma empresa de tecnologia do tamanho do Google, e não uma medida de quanto rende.

## Quando a porta depende de uma peça, a peça vira a porta
No modelo antigo, a queda do diretório atrapalhava. No novo, para tudo. O NIST é direto: os recursos não se conectam sem a permissão do administrador de política, e um erro de operação ou a queda de um serviço na nuvem pode impedir a organização inteira de funcionar [@rose2020, p. 28].

A conta em série ajuda a dimensionar. Se o provedor de identidade fica no ar 99,9% do tempo, o motor de política 99,9% e o serviço que informa o estado do aparelho 99,8%, e a porta precisa dos três, o conjunto fica em $0{,}999 \times 0{,}999 \times 0{,}998$, cerca de 99,6%. Em um mês de 720 horas, são quase 2,9 horas sem porta. Nenhum dos três descumpriu o contrato. A multiplicação supõe falhas independentes, e nem sempre são: os três podem morar no mesmo provedor.

O que a Tear decide **antes** da primeira queda:

| Quando falta | Para a folha | Para a agenda de eventos |
|---|---|---|
| Sinal do aparelho | Pedir mais uma prova e encurtar o prazo | Abrir |
| Motor de política | Manter as sessões abertas até vencerem; não abrir novas | Usar a última decisão, por algumas horas |
| Provedor de identidade | Acesso de emergência, com duas pessoas e registro | Esperar |

A tabela é uma proposta da aula. O importante é que exista e que as duas colunas sejam diferentes. "Fechar tudo" é seguro para a informação e perigoso para as pessoas no dia do pagamento. O acesso de emergência precisa funcionar **sem** a peça que caiu, ficar guardado fora do dia a dia, avisar quando usado e ser testado. A discussão sobre abrir ou fechar na falha está em [aula:gateway].

Há uma segunda concentração, de poder. Quem edita a regra do motor abre qualquer porta. O NIST trata a tomada do processo de decisão como a primeira das ameaças próprias do modelo [@rose2020, p. 28]. Quem administra o motor deveria passar pela regra mais dura da casa, com duas pessoas para mudar política e registro que elas mesmas não apagam.

## Quem fica do lado de fora
"Aparelho em dia" parece um critério neutro. Ele pergunta pela máquina e responde sobre a renda.

No Brasil, 65% de quem usa a internet usa **só o celular**. A média esconde a escada:

```svg alt="Barras com a parcela de usuários de internet que usam só o celular: classe A 5%, B 35%, C 67%, D e E 87%, Brasil 65%" legenda="Cada barra é uma parcela de quem usa a internet. Um acesso que exige computador administrado parte daqui. A pesquisa conta quem usa só o celular; ela não conta a idade do aparelho."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="14" y="40" font-size="15" text-anchor="start" fill="#e6edf3">Classe A</text><rect x="140" y="22" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="22" width="10" height="26" rx="6" fill="#facc15"/><text x="388" y="41" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">5%</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3">Classe B</text><rect x="140" y="70" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="70" width="70" height="26" rx="6" fill="#facc15"/><text x="388" y="89" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">35%</text><text x="14" y="136" font-size="15" text-anchor="start" fill="#e6edf3">Classe C</text><rect x="140" y="118" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="118" width="134" height="26" rx="6" fill="#facc15"/><text x="388" y="137" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">67%</text><text x="14" y="184" font-size="15" text-anchor="start" fill="#e6edf3">Classes D e E</text><rect x="140" y="166" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="166" width="174" height="26" rx="6" fill="#facc15"/><text x="388" y="185" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">87%</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Brasil</text><rect x="140" y="214" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="214" width="130" height="26" rx="6" fill="#6aaeff"/><text x="388" y="233" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">65%</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#a9b7c6">usam a internet só pelo celular, 2025</text></svg>
```

A mesma pesquisa mostra 73% entre pessoas pretas, 69% entre pardas e 54% entre brancas, e 84% entre quem tem ensino fundamental contra 24% entre quem tem superior [@cetic2025]. São entrevistas presenciais com 24.535 pessoas, feitas de março a agosto de 2025. O dado fala de quantos equipamentos a pessoa usa, e não de quão velho é o celular dela. A ponte entre as duas coisas é inferência nossa, e a próxima fonte a sustenta só em parte.

Daniel Thomas, Alastair Beresford e Andrew Rice acompanharam 20.400 aparelhos Android entre 2011 e 2015. Em média, 87,7% estavam expostos a pelo menos uma de 11 falhas graves conhecidas, e cada aparelho recebia 1,26 atualização por ano. O gargalo era o fabricante, e não o desleixo de quem usa [@thomas2015]. O estudo tem mais de dez anos, a situação dos aparelhos mudou, e os voluntários instalaram um programa de pesquisa. O mecanismo continua de pé: **a pessoa não consegue corrigir o que o fabricante parou de corrigir**. Quando a tela diz "atualize seu aparelho" e não há atualização, a tradução é "compre outro".

Elissa Redmiles, Sean Kross e Michelle Mazurek derrubam o preconceito que costuma acompanhar essa conversa. Em 3.000 entrevistas por telefone nos Estados Unidos, com amostra representativa do censo, pessoas com menos escolaridade relataram incidentes em número igual ou **menor** que as demais [@redmiles2017]. Quem tem menos estudo não apareceu ali como o elo fraco.

E há quem desista em silêncio. Kat Krol e colegas acompanharam 21 clientes de bancos britânicos. Uma pessoa trocou de banco para não usar o aparelhinho de senhas. As autoras e os autores avisam que a amostra tinha gente acostumada à tecnologia, e que, se até esse grupo sofreu, pessoas mais velhas e menos habituadas provavelmente se afastam do serviço [@krol2015, p. 1, 9-10]. Nenhum painel de segurança mostra essa perda. Ela aparece, quando aparece, como uma cliente a menos em outra planilha.

Do outro lado da balança, a exigência bem feita é tolerada. Em uma universidade dos Estados Unidos que obrigou o segundo fator, as pessoas o acharam incômodo e razoavelmente simples de usar, e a diferença entre quem foi obrigado e quem quis foi menor que a esperada [@colnago2018]. Obrigar não condena a medida. Obrigar sem alternativa condena algumas pessoas.

O que a Tear pode fazer, em ordem de custo:

1. **Fornecer o aparelho** a quem precisa dele para trabalhar. Se a regra é da fundação, o custo também é. Exigir aparelho novo da pessoa e chamar de política de segurança é transferir despesa.
2. **Oferecer mais de um segundo fator**, inclusive uma chave física barata para quem não tem ou não quer usar o próprio celular. O NIST manda prever alternativas para perda, dano e bateria descarregada [@temoshok2025, p. 70].
3. **Separar o recurso.** Ver o próprio recibo não precisa das mesmas provas que abrir a folha inteira. Otto pode ver o dele em um celular antigo, em uma tela que não guarda nada.
4. **Manter um balcão.** Uma pessoa que confirma identidade e resolve. Sem balcão, a exclusão não aparece em relatório nenhum.

Barreiras de leitura, de movimento, de memória ou de conexão também contam. Um código de seis números que vence em 30 segundos é um teste de velocidade. Dar mais tempo e mais de um caminho ajuda a equipe inteira, inclusive quem está com uma criança no colo.

Para o público em geral, a primeira passada já avisou: o NIST escreveu os princípios para o trabalho dentro da organização e com parceiros, porque uma empresa não impõe política interna a clientes [@rose2020, p. 7]. O governo dos Estados Unidos fez a mesma separação. Para servidores, o segundo fator resistente a isca é obrigatório. Para o público, precisa ser uma **opção** oferecida [@omb2022, p. 5, 9].

## Vinte e seis exceções para oito pessoas
A seção anterior olhou para quem não consegue cumprir a regra. Há também quem consiga não cumprir. A cena é composta e fictícia, com números inventados.

Uma exportadora de flores tem 130 pessoas. Seis meses depois de exigir segundo fator, papel e aparelho em dia, Otoniel, que responde pela segurança, conta as exceções concedidas.

| Grupo | Pessoas | Exceções | Por pessoa |
|---|---|---|---|
| Diretoria | 8 | 26 | 3,25 |
| Vendas, que viaja | 9 | 14 | 1,56 |
| Todo o resto | 113 | 12 | 0,11 |

Metade das exceções está com 6% das pessoas. Uma parte disso é viagem, e a segunda linha ajuda a ver quanto. Outra parte, não. Das 26 da diretoria, 17 não tinham prazo e continuam abertas. São as contas que alcançam preços, contratos e folha.

Ninguém pediu privilégio com essa palavra. Cada pedido era razoável, urgente e feito por telefone a quem atende o suporte.

### Quarta-feira, 14h20
Dione é analista de suporte, no segundo ano de casa. O telefone toca. "É a Estela. Estou na feira, o meu computador morreu, comprei outro aqui. Preciso da tabela de preços para uma reunião às 15h. Libera este aparelho, por favor."

Estela é a diretora comercial. A voz parece a dela. Dione sabe duas coisas ao mesmo tempo. Que uma voz ao telefone não prova quem fala. E que, no ano passado, um colega disse não a um diretor e passou a ser "aquele que não ajuda".

A regra da casa permite que o suporte libere "em caso justificado". Quem escreveu isso empurrou a decisão da empresa para a pessoa com menos poder de recusar.

Dione pode liberar em dois minutos. Provavelmente era mesmo Estela, e a exceção número 27 ficaria aberta como as outras. Pode negar e citar a política, com razão, enquanto a reunião acontece sem tabela. Faz o seguinte: "esse aparelho eu não consigo liberar para ninguém. Consigo abrir a tabela para leitura, na tela, depois que você confirmar pelo segundo fator do seu celular. Vou ligar para o seu número cadastrado, e a gente faz junto". Leva 25 minutos, entre a ligação de volta e uma senha esquecida.

A tabela abre às 14h45. O pedido de desconto, que exigia a planilha inteira, não anda. O cliente fecha metade do que se esperava e promete conversar em outubro. Estela escreve ao presidente ainda no corredor da feira: "a nossa segurança está vendendo flores para a concorrência".

### Cada lado, sem caricatura
Estela responde por metade da receita e estava sozinha, em pé, em outro fuso. Ela aprovou a regra em janeiro. Não imaginou que "aparelho em dia" incluía aquele, comprado às pressas. Otoniel precisa que a regra sobreviva e sabe que ela morre no dia em que o presidente mandar abrir. Dione precisa que alguém acima diga, antes da próxima ligação, que ela agiu certo.

### O que a pesquisa ajuda a ver
Adam Beautement, Angela Sasse e Mike Wonham entrevistaram 17 pessoas de duas grandes empresas sobre por que cumprem ou não as regras de segurança. Propuseram uma imagem: cada pessoa tem um **orçamento** de esforço para gastar com a regra. Cada interrupção consome um pedaço, e quando ele acaba vêm os atalhos [@beautement2008, p. 6-7 do manuscrito].

A imagem defende Estela melhor do que o e-mail dela. Quem viaja gasta mais desse orçamento por semana. E complica a defesa. Se a diretoria nunca gasta o seu, porque pede e é atendida, ela decide sobre um custo que não sente. Esta última frase é leitura da aula. O estudo é de entrevistas, não separou diretoria dos demais e não mediu incidentes.

### Quinta-feira
Otoniel leva a tabela ao presidente antes que o e-mail vire uma ordem. Não defende a regra inteira. Propõe três mudanças. Dois computadores de viagem, sempre em dia, por 9.600 reais. O suporte perde o poder de abrir exceção e ganha uma frase: "isso quem decide é o Otoniel, vou ligar para ele com você na linha". E toda exceção nasce com data, inclusive a do presidente. As 17 abertas vencem em dez dias.

Custa mais do que os computadores. Na primeira semana, dois diretores ficam sem acesso em uma manhã, porque ninguém leu o aviso. Otoniel passa a atender ligações às 6h. E a venda daquela quarta não volta.

::: exercicio A ligação das 14h20
Você é Dione, e a regra ainda é a antiga. Escreva o que diz a Estela, em até cinco frases, e a mensagem de duas linhas que manda a Otoniel logo depois.
:::
::: solucao
Uma versão, a Estela: "Consigo ajudar, e vai dar tempo de abrir a tabela antes das 15h. O aparelho novo eu não libero para ninguém, porque não sei o que há nele. Vou desligar e ligar para o seu celular cadastrado, e você confirma por lá. Aí a tabela abre só para leitura. O que mais você precisa para a reunião, além dela?" A Otoniel: "Estela está na feira com aparelho não cadastrado; abri a tabela para leitura às 14h45, com segundo fator. Ela precisa da planilha de desconto e vai reclamar. A decisão é sua."

**Correção, de 0 a 5.** Começa pelo que dá para fazer (1). Confirma por um caminho que já existia antes da ligação (2). Diz o limite como regra para todos, e não como suspeita sobre ela (1). Sobe o caso na hora, com fato e com o que falta (1). Perde dois pontos quem pede a prova pela própria ligação.
:::

**Um degrau acima.** Quem é principal ordena as exceções por alcance, e não por quantidade, e começa pelas 17 sem data. A leitura da diretoria é mais dura. Oito pessoas aprovaram uma regra para 130 e a gastaram pelo telefone, cada uma achando que era a única. O presidente percebe que a primeira exceção sem prazo da lista é a dele.

## O registro que protege também vigia
O princípio 7 pede coletar o máximo possível de informação sobre o estado dos aparelhos, da rede e das comunicações [@rose2020, p. 7]. O mesmo documento, 25 páginas depois, avisa que parte desse tráfego tem informação privada e pede que a organização identifique os riscos, informe as pessoas e, quando for o caso, peça consentimento [@rose2020, p. 32].

As duas frases brigam. "O máximo possível" não é um critério que a lei brasileira aceite com tranquilidade, porque ela trabalha com finalidade e necessidade, como mostra [aula:lgpd]. E um agente instalado no celular **pessoal** de alguém pode enxergar aplicativos, lugares e horários que não são da conta de ninguém na fundação.

Três limites que cabem em uma página de política:

- O agente informa **estado**, e não conteúdo: versão, cifra ligada, tela bloqueada. Escreva a lista e mostre a quem instala.
- O registro de acesso serve à segurança e tem prazo. Usá-lo para medir produtividade ou pontualidade muda a finalidade e pede outra decisão, com outra base e outra conversa. O assunto continua em [aula:dadospessoastime].
- Aparelho pessoal com agente é escolha de verdade só quando existe alternativa. Se a única alternativa é não trabalhar, chame de exigência e forneça o aparelho.

## A mesma pergunta, feita aos fornecedores
A visitante do atalho entrou pela rede. Muita gente entra por contrato. Thiago do Amaral, na Universidade de Brasília, aplicou os princípios à cadeia de fornecimento digital: em cada relação, perguntar que confiança está implícita e que controle a substitui, com uma lista de verificação e três ataques reais como teste [@amaral2022].

O exercício rende uma pergunta para a reunião de renovação. O programa de proteção instalado em todos os computadores, com permissão total e atualização automática, é a peça em que a fundação mais confia. Quem verifica essa peça? O princípio não tem exceção para o fornecedor que vende o princípio.

## Quando não usar, ou não usar agora
- **Não existe lista de quem usa o quê.** O NIST coloca o inventário de pessoas, aparelhos, processos e fluxos como base, e avisa que conhecimento incompleto costuma terminar em processo parado, porque o motor nega por falta de informação [@rose2020, p. 36-37]. Faça a lista primeiro.
- **O sistema aceita senha compartilhada.** Decidir por pessoa não faz sentido quando cinco pessoas são "financeiro". Separe as contas antes.
- **O sistema controla uma máquina e a demora machuca alguém.** Uma bomba, um elevador, um equipamento de hospital. Ali a disponibilidade vem primeiro e o desenho é outro, com gente da área.
- **O problema é outro.** Se os vazamentos vêm de planilha enviada por e-mail a quem podia vê-la, a porta está certa e o dado saiu pela janela. Zero trust não protege contra quem tem permissão e a usa mal. O NIST diz isso: uma pessoa com credencial e aparelho válidos ainda alcança o que lhe foi concedido [@rose2020, p. 29].

# agora
## Quarenta minutos na segunda-feira
Escolha **um** recurso e preencha esta folha com quem cuida dele. Não é preciso comprar nada para começar.

| Pergunta | Resposta da Tear, para a folha |
|---|---|
| Que recurso é, e o que dói se vazar? | Folha de pagamento; salário, endereço e conta de todas as pessoas |
| Quem usa hoje, por nome? | 12 pessoas, da lista tirada do registro de acesso, e não da memória |
| Quem usa e não é pessoa? | O programa de recibos, às duas da manhã |
| Que provas pedimos? | Segundo fator, papel e aparelho em dia |
| O lugar entra em quê? | Só no prazo, depois das provas |
| Quando a permissão da lista vence? | Em 6 meses; o recurso humano confirma cada nome |
| Em quanto tempo uma sessão fecha se eu tirar alguém? | Medido em teste: preencher com um número |
| O que acontece se o provedor de identidade cair no dia 5? | Acesso de emergência com duas pessoas; ensaiado em março |
| Quem não consegue cumprir a regra, e qual é o caminho dela? | Duas pessoas sem aparelho em dia; a fundação empresta |
| Que número olhamos toda semana? | Pessoas certas barradas, e minutos até voltarem a trabalhar |

As linhas que mais ficam em branco são a terceira, a sétima e a nona. São também as que mais ensinam.

## Exercícios
::: exercicio 1. Princípio, arquitetura ou produto?
Classifique cada frase e diga o que falta nela: (a) "Compramos o portal e estamos em zero trust." (b) "Nenhum pedido é aceito só por vir da rede interna." (c) "O motor fica em duas regiões, e o ponto de aplicação guarda a última decisão por uma hora."
:::

::: solucao
(a) Fala de **produto**. Faltam a regra, a lista de quem usa o quê e quem a mantém. (b) É o **princípio**. Falta dizer o que é aceito no lugar. (c) É **arquitetura**, e das boas, porque diz o que acontece na falha. Falta dizer para quais recursos a última decisão pode ser reaproveitada: para a agenda de eventos, sim; para a folha, talvez não.
:::

::: exercicio 2. A janela e o aviso
A Tear confere os sinais a cada 10 minutos e passa a receber também avisos, que chegam em 30 segundos. Um em cada 20 avisos se perde. Qual é a exposição média, contando em tempo contínuo? E se a equipe, confiante nos avisos, espaçar a conferência para 60 minutos?
:::

::: solucao
Com 95% de chance, a exposição é de 0,5 minuto. Com 5%, o aviso se perde e vale a conferência, com média de 5 minutos. A média total é $0{,}95 \times 0{,}5 + 0{,}05 \times 5 = 0{,}475 + 0{,}25 = 0{,}725$ minuto. (Quando o aviso chega, a conferência pode vir antes dele, o que diminui um pouco esse valor; desprezamos o efeito.)

Com conferência a cada 60 minutos: $0{,}475 + 0{,}05 \times 30 = 1{,}975$ minuto. A média continua pequena, e o pior caso foi de 10 para 60 minutos. Quem olha só a média aprova a mudança. Quem pensa em alguém capaz de **impedir** o aviso de sair não aprova, porque nesse caso a exposição é a da conferência, sempre.
:::

::: exercicio 3. Quanto erro cabe
Um hospital fictício tem 50.000 acessos por mês a prontuários e estima 5 indevidos. O alarme pega 80% deles. Qual é a maior taxa de erro sobre acessos legítimos para que mais da metade dos alarmes seja verdadeira? Quantas pessoas certas seriam barradas por mês com uma taxa de 1%?
:::

::: solucao
$b = 5/50000 = 0{,}0001$ e $d = 0{,}8$. O limite é $b\,d/(1-b) = 0{,}00008/0{,}9999$, cerca de 0,00008, ou 8 em cada 100 mil. Com 1%, são quase 500 pessoas certas barradas por mês, em troca de 4 acessos indevidos detidos. Em um hospital, barrar tem outro custo além do tempo. O sinal pode servir para **revisar depois**, e não para fechar a porta. [aula:politicaacesso] discute quando deixar entrar e conferir depois.
:::

::: exercicio 4. A exceção que engoliu a regra
Leia a política: "Exige segundo fator, papel e aparelho em dia, **exceto** para diretoria em viagem, **ou** quando o suporte liberar por telefone." Reescreva sem perder as duas necessidades reais que ela atende.
:::

::: solucao
Cada exceção é um "ou", e pelo teorema da união cada uma abre um caminho em que nenhuma prova é examinada. Duas pessoas concretas: alguém que diz ser da diretoria em um hotel, e alguém com boa voz ao telefone.

As necessidades são reais: a diretora viaja com aparelho emprestado, e o suporte precisa resolver casos. Uma versão melhor: "Em viagem, usar o aparelho de empréstimo da fundação, que já sai em dia. O suporte pode dar **quatro horas** de acesso a quem confirmar identidade por um segundo caminho já cadastrado; a liberação aparece no registro com o nome de quem liberou e de quem pediu, e a pessoa responsável pelo recurso recebe o aviso." As exceções viraram caminhos com prova, prazo e dono.
:::

::: exercicio 5. Prove que tempo e gente certa andam juntos
Mostre que, se uma política exige $k$ provas independentes e cada uma barra uma fração $f_i$ das pessoas certas, a fração de pessoas certas barradas nunca diminui quando se acrescenta uma prova. Em que condição ela não muda?
:::

::: solucao
A fração que passa por todas é $P_k = \prod_{i=1}^{k} (1 - f_i)$, pela independência. Acrescentar a prova $k+1$ dá $P_{k+1} = P_k\,(1 - f_{k+1})$. Como $0 \le 1 - f_{k+1} \le 1$, temos $P_{k+1} \le P_k$, e a fração barrada $1 - P$ não diminui. Ela só fica igual se $f_{k+1} = 0$ ou se $P_k = 0$, isto é, se ninguém passava antes. Sem independência, a conclusão continua: o conjunto de quem passa por $k+1$ provas está contido no de quem passa por $k$. A independência só serve para calcular o tamanho. $\blacksquare$
:::

## Um caso de qualificação: a cooperativa e a proposta de seis meses
A **Cooperativa Rio Manso** é fictícia, e os números foram inventados. Ela tem 420 pessoas: 90 no escritório, 310 em entregas e 20 em tecnologia. Um fornecedor propõe "zero trust completo em seis meses". Você recebe estes fatos, e alguns se contradizem:

- A proposta promete reduzir em 80% o risco de incidente e cita "estudos internacionais", sem nome.
- O último incidente começou com a senha de um prestador e chegou ao servidor de cópias de segurança em quatro horas.
- As 310 pessoas das entregas usam o próprio celular para ver rota e recibo. Um levantamento informal diz que "uns 40%" não recebem mais atualização. O fornecedor diz que são 10%.
- A direção quer o mesmo padrão para todo mundo, "para ser justo".
- O provedor de identidade atual ficou fora do ar três vezes no ano, somando 11 horas.
- A equipe de tecnologia calcula 260 regras de rede. Ninguém sabe dizer para que servem 90 delas.
- O orçamento cobre a licença ou a compra de 120 aparelhos, e não os dois.

**Sua tarefa.** Em duas páginas: (1) o que recomendar para os próximos seis meses, com ordem e critério de parada; (2) o que recusar da proposta e por quê; (3) que dois fatos você confirma antes de assinar; (4) que número a direção vai olhar todo mês.

::: solucao Uma resposta defensável, e outra
**Resposta A: começar pelo caminho do incidente.** Segundo fator resistente a isca para os prestadores e para os 20 da tecnologia, separação do servidor de cópias para que ele só responda, e prazo de vencimento em toda conta de prestador. Nada disso exige a licença completa. O incidente de quatro horas teve dois elos, a senha e o alcance, e os dois são atacados. O critério de parada é uma medida: a partir da conta de um prestador, quantas máquinas se alcança? Se em três meses o número não cair, rever.

**Resposta B: começar pelas entregas.** São 310 pessoas e o maior grupo sem proteção. Uma tela de rota e recibo que não guarda nada no aparelho dispensa exigir celular em dia e tira o dado do celular velho. É defensável se o recibo tiver dado pessoal sensível, e perde força porque o incidente conhecido não passou por ali.

**O que recusar nas duas.** O número de 80%, até que o fornecedor mostre o estudo, a população e a comparação. O "mesmo padrão para todo mundo": igualdade de regra com aparelhos desiguais vira desigualdade de acesso. O prazo de seis meses para "completo", diante do que o NIST e o Google contam sobre duração.

**O que confirmar.** A parcela de celulares sem atualização, com uma amostra de 60 pessoas sorteadas, porque 10% e 40% levam a decisões diferentes. E o que fazem as 90 regras sem dono, em modo de observação, antes de apagar qualquer uma.

**O provedor de identidade.** Onze horas em um ano são cerca de 0,13% do tempo, o que parece pouco. No modelo novo, essas horas passam a parar as entregas. Acesso de emergência entra no primeiro mês, e não no último.
:::

::: limite Como corrigir
Até 10 pontos. **2** por ligar a primeira ação ao caminho real do incidente ou justificar outro começo com um fato do caso. **2** por tratar o alcance do servidor de cópias, e não só a senha. **2** por dar um caminho a quem não tem aparelho em dia, com custo da cooperativa. **2** por recusar o número sem fonte e dizer que prova aceitaria. **1** por prever a queda do provedor. **1** por um indicador que inclua pessoas certas barradas. Perde pontos quem promete prazo para o todo, quem exige aparelho novo das pessoas sem dizer quem paga e quem repete o adesivo no lugar do argumento.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma organização que passa a exigir aparelho em dia, quem é barrado, por quanto tempo e o que faz em seguida?

**Por que interessa.** Os estudos que encontramos medem invasões evitadas ou opinião de profissionais. O outro lado da porta aparece pouco, e quase sempre em contas pessoais ou em bancos.

**Método.** Entrada escalonada: as áreas recebem a regra em datas sorteadas, uma por mês. As que ainda não receberam servem de comparação para as que já receberam. Em cada mês, registrar recusas por grupo de cargo, tempo até voltar a trabalhar e chamados ao suporte. Completar com 15 entrevistas curtas com pessoas barradas mais de uma vez.

**Dado.** Registro do ponto de aplicação, sem nome, com cargo e tipo de aparelho. Só com autorização da organização, aviso às pessoas e avaliação ética.

**Ameaças.** As áreas conversam entre si, e quem ainda não entrou pode comprar aparelho antes. O suporte melhora com a prática e mascara o efeito nas últimas áreas. Uma área com três pessoas identifica quem é quem mesmo sem nome: junte grupos pequenos.

**O que mudaria a conclusão.** Se a parcela barrada for parecida entre cargos e faixas de salário, a preocupação desta aula com exclusão perde força **naquele** lugar, e vale publicar do mesmo jeito.

# lembrar
## O que está firme, o que é costume e o que é aposta
**Firme por lógica.** Um atalho com "ou" anula as provas seguintes. Reduzir ligações não garante reduzir alcance. Com poucos casos ruins, quase todo alarme barra a pessoa certa. São demonstrações, e valem em qualquer empresa.

**Medido, com alcance limitado.** O segundo fator diminui muito a invasão de contas nos serviços que o estudaram [@meyer2023; @doerfler2019]. A segmentação reduz e alonga caminhos em dois casos reais, e serviços comuns mal cuidados desfazem parte do ganho [@basta2022].

**Costume bem fundamentado.** Negar por padrão, conferir todo acesso, dar o mínimo: a justificativa é de 1975 e continua convincente [@saltzer1975]. É argumento de projeto, e não medida.

**Aposta.** Que a arquitetura inteira reduz incidentes o bastante para pagar o que custa. Pode ser verdade. Ainda não encontramos quem tenha mostrado com comparação.

## O debate: o nome ajuda ou atrapalha?
**Ajuda**, dizem os fatos da própria difusão. O governo dos Estados Unidos conseguiu, sob essa bandeira, mandar todos os órgãos adotarem segundo fator resistente a isca e inventário de aparelhos com data marcada [@omb2022, p. 3-5, 28]. O NIST juntou 24 fornecedores no mesmo laboratório. Um nome que move orçamento tem valor.

**Atrapalha**, dizem as consequências. Entre os obstáculos que o NIST registrou está a falta de entendimento e de linguagem comum sobre o que é a coisa [@borchert2025, p. 5]. Arruda conta duas implementações e três padronizações na literatura que examinou, com grande variação entre organizações [@arruda2023, p. 58]. Um termo que cobre portal de acesso, divisão de rede e política de recursos humanos serve a quem vende e confunde quem compra.

A posição desta aula: use o nome para conseguir a reunião e troque-o por frases verificáveis dentro dela. "A partir de junho, nenhum acesso à folha é aceito só pela rede" pode ser testado na sexta-feira. "Estaremos em zero trust em junho" não pode.

## Problemas em aberto
::: aberto O efeito do conjunto
**Pergunta:** quanto a arquitetura reduz incidentes, separada do segundo fator? **Método:** entrada escalonada entre filiais ou órgãos parecidos, com a mesma equipe contando incidentes em todos. **Dado:** registros de incidentes com definição fixada antes. **Ameaça:** incidente grave é raro, e um ano com poucas unidades não tem força para mostrar diferença. A lacuna é apontada pela revisão de 2025 [@gambo2025] e, como pergunta de política, pelo órgão de auditoria [@gao2022, p. 2].
:::

::: aberto Programas que administram a própria segurança
**Pergunta:** que prova exigir de um agente de software que muda regras de acesso? O NIST deixou isso registrado como questão em aberto em 2020 [@rose2020, p. 30-31], antes de os agentes baseados em modelos de linguagem virarem produto. **Método:** exercícios controlados em que alguém tenta convencer o agente a ampliar um acesso. **Ameaça:** o resultado envelhece a cada versão do modelo.
:::

::: aberto Quem paga o atrito
**Pergunta:** como o custo da verificação se distribui por cargo, renda e lugar de trabalho? O estudo do Google mostra a parcela de pessoas que tropeça, e o resumo que lemos não a separa por grupo [@doerfler2019]. **Método:** o projeto da parte "Agora você". **Ameaça:** quem desiste some do registro, e é justamente quem interessa.
:::

::: aberto Empresas pequenas
**Pergunta:** qual é o menor conjunto de medidas que entrega a maior parte do benefício a uma organização sem equipe de segurança? O piloto de 2026 propõe três etapas, identidade, separação do que vale mais e monitoramento dirigido, e avisa que a proposta ainda não foi validada [@deng2026]. **Dado:** 34 das 64 respostas vieram de empresas pequenas e médias, e o estudo só mediu percepção.
:::

## O que faria esta aula mudar de opinião
- Um estudo com comparação mostrando queda grande de incidentes atribuível ao conjunto. A frase "aposta" sairia daqui.
- Um estudo mostrando que o segundo fator sozinho explica quase todo o ganho. Então o conselho para a Tear seria parar nele e gastar o resto em cópias de segurança.
- Um padrão aberto e adotado para informar o estado do aparelho sem agente e sem revelar mais nada. O argumento sobre vigilância perderia boa parte da força.
- Uma mudança na Resolução CMN 5.274 ou no texto do NIST. As duas foram lidas em 29 de dezembro de 2026.

## Para levar, em cinco perguntas
1. Este pedido passaria se viesse de um hotel? Se a resposta muda, o lugar ainda autoriza.
2. Se eu tirar uma pessoa da lista agora, em quantos minutos a sessão dela fecha?
3. A partir desta máquina, quantas outras se alcança, de salto em salto?
4. Quantas pessoas certas barramos nesta semana, e quem são elas?
5. No dia em que o provedor de identidade cair, quem abre a folha, e quem fica sabendo?
