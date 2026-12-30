# ideia
## Uma resposta é uma afirmação que alguém pode derrubar
Na primeira passada, um "sim" ganhou escopo, prova, data e dona. A engenharia de sistemas críticos chegou a uma estrutura parecida por outro caminho. Quem projeta um freio de trem ou um marca-passo precisa convencer outra pessoa de que ele é seguro, e aprendeu que "confie em nós" não convence. O nome do que se entrega é **caso de garantia**: um conjunto de provas organizado em um argumento que mostra que uma afirmação sobre o sistema se sustenta [@nist80053a, p. 8].

Repare no meio da frase. Há três peças, e não duas: a afirmação, a prova **e o argumento que liga uma à outra**. O questionário de segurança costuma pedir a primeira, às vezes a segunda, e quase nunca a terceira. É nela que mora boa parte dos enganos.

::: definicao Resposta sustentada, nesta aula
Uma resposta com seis campos: a **afirmação**, em uma frase que pode ser falsa; o **escopo**, que diz de quais sistemas, pessoas e lugares se fala; a **prova**, que outra pessoa consegue examinar; a **ligação**, que diz por que essa prova mostra essa afirmação; a **data** em que a prova foi produzida, com o que a faz perder a validade; e a **dona**, que responde pela frase e a corrige quando ela deixa de valer.
:::

A definição é da aula. O campo novo em relação à primeira passada é a ligação. Veja por que ele merece uma linha própria. A Trilho afirma: "quem administra o sistema entra com segundo fator". A prova é um relatório de acessos. A ligação é: "o relatório lista **todas** as contas de administração, inclusive as de emergência, e mostra o segundo fator em cada entrada do período". Se o relatório só lista as contas de pessoas, e existe uma conta de emergência com senha guardada no cofre, a prova é verdadeira e a afirmação é falsa. O defeito está na ligação.

## A auditoria já separou o que chamamos de "prova boa"
"Essa prova é boa?" mistura pelo menos três perguntas. A norma americana que diz a auditores de empresas abertas o que conta como evidência separa as três há muito tempo.

| Pergunta | O que a norma diz | Na folha da Trilho |
|---|---|---|
| Ela é **suficiente**? | É a medida da quantidade. Mais risco pede mais prova, e somar provas do mesmo tipo não conserta uma prova ruim [@as1105, § 5] | Cinco telas da mesma opção ligada valem por uma |
| Ela é **relevante**? | Depende da relação com a afirmação, do momento em que foi obtida e do nível de detalhe [@as1105, § 7] | O ensaio de 2025 fala do banco de dados antigo |
| Ela é **confiável**? | Depende da fonte e das circunstâncias. O que vem de fonte independente e o que o auditor obtém por conta própria pesa mais [@as1105, § 8] | Um relatório do sistema pesa mais que a memória de Noemi |

A norma tem ainda duas frases que servem de espelho para quem responde. A primeira: evidência inclui tanto o que apoia a afirmação quanto o que **a contradiz** [@as1105, § 2]. A segunda: perguntar às pessoas da empresa, sozinho, é pouco para concluir que um controle funciona [@as1105, § 17]. Um questionário é exatamente isso, uma pergunta às pessoas da empresa. O "sim" sem anexo começa a vida no degrau mais baixo da escada.

O NIST, órgão americano de padrões, dá nome aos três modos de subir. **Examinar** é ler documentos, configurações e registros. **Entrevistar** é conversar com quem faz. **Testar** é pôr o mecanismo ou a atividade em ação e comparar com o esperado [@nist80053a, p. 11]. Os três têm dois botões, profundidade e cobertura: quão fundo se olha e quantos itens se olham. Dizer "testamos" sem dizer a cobertura é como dizer "contei" sem dizer o quê.

## Nem todo arquivo gerado por uma ferramenta é uma prova
A saída fácil seria anexar tudo o que o sistema produz. Raiff dos Santos Silva, em mestrado na Universidade Federal de Campina Grande, tentou automatizar a coleta de provas de segurança em servidores na nuvem e precisou decidir o que contava. A regra a que chegou: a saída de uma ferramenta vira evidência **quando mostra que a atividade pedida por uma recomendação foi executada**, e nem toda saída passa por esse filtro sem uma análise antes [@silva2024, p. 55].

Ele mediu o tamanho da distância. Nas recomendações mais próximas do que uma ferramenta consegue verificar, os arquivos gerados satisfaziam 90,47% das condições. Nas mais distantes, que falam de processo e de decisão, só 20% [@silva2024, p. 105]. É um estudo de um ambiente, com um conjunto de ferramentas escolhido pelo autor. A direção faz sentido fora dele: quanto mais uma pergunta fala de gente decidindo, menos um relatório automático a responde.

Isso separa as perguntas do questionário em dois montes. "O disco é cifrado?" se responde com uma saída do sistema. "Vocês revisam os riscos com a direção?" se responde com uma ata, uma decisão e uma pessoa. Pedir à ferramenta a prova do segundo monte produz anexos bonitos que não ligam nada a nada.

## O questionário existe porque perguntar é barato
Por que tanta gente escolheu justamente o instrumento mais fraco? Jillian Kwong e Keri Pearlson, do MIT, entrevistaram especialistas em segurança, cadeia de suprimentos, direito e gestão ligados a pequenas e médias empresas. O resumo que publicaram põe os quatro métodos comuns lado a lado [@kwong2023, p. 1].

| Método | O que o torna atraente | O que o enfraquece |
|---|---|---|
| Questionário | Barato, fácil de aplicar e aceito em todo o setor | Autodeclaração; longo, às vezes com mais de mil perguntas; pouca resposta; vago demais para agir |
| Auditoria e certificado | Estabelece uma régua e gera documento | Retrata o dia em que foi feita; caro; depende de quem audita |
| Nota externa de segurança | Não é autodeclarada | Mostra um aspecto só |
| Teste direto | Um dos jeitos mais confiáveis | Custo, tempo, responsabilidade legal e permissões |

Só lemos o resumo público, de uma página, e ele não informa quantas pessoas foram ouvidas. Mesmo assim ele muda a pergunta. O questionário não sobrevive por ser bom. Sobrevive porque o custo dele cai quase todo em **quem responde**. Do lado de quem pergunta, a questão é quanto acreditar, e essa conta está em [aula:duedil]. Esta aula fica do outro lado da mesa.

## Existem mais respostas do que "sim" e "não"
O formulário tem duas caixas. A realidade tem pelo menos sete. Chamar cada uma pelo nome evita que todas virem "sim" por falta de lugar.

| Resposta honesta | O que ela quer dizer | O que precisa vir junto |
|---|---|---|
| Sim | Vale para todo o escopo da pergunta | Prova, data, dona |
| Em parte | Vale para um pedaço dele | O pedaço coberto, o que falta e até quando |
| Não | O controle não existe | O que reduz o risco hoje, e a decisão: fazer ou não fazer |
| Não, com compensação | Outro controle ataca o mesmo risco | Qual, por que equivale e quem aceitou |
| Herdado | Quem faz é um fornecedor seu | Nome dele, documento dele e a parte que continua sua |
| Não se aplica | O objeto da pergunta não existe aqui | O motivo, em uma linha |
| Não sabemos | Ninguém verificou | A data em que alguém vai verificar |

A quarta linha tem precedente formal. O questionário do setor de cartões oferece, ao lado do "sim" e do "não", um "sim" com controle compensatório, que só vale acompanhado de uma ficha explicando a troca [@rahaman2019, p. 16 da versão de 2020].

A última linha é a mais rara e a mais útil. "Não sabemos" é um estado do conhecimento da empresa, e não do controle. O disco da Trilho está cifrado ou não está, e isso já é um fato hoje. O que falta é alguém ter olhado. Quem escreve "sim" nesse caso acerta por sorte, e quem escreve "não" pode estar errado também.

```svg alt="Três caixas empilhadas: a afirmação em cima, a prova embaixo e, entre elas, a ligação, em amarelo tracejado" legenda="Leia de baixo para cima. A prova só sustenta a afirmação se a ligação for verdadeira. Escopo, data e dona valem para as três caixas."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="14" y="14" width="372" height="62" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="200" y="38" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Afirmação</text><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">quem administra usa segundo fator</text><path d="M200 76V112" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><rect x="60" y="112" width="280" height="58" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="135" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Ligação</text><text x="200" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">a lista tem todas as contas</text><path d="M200 170V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 206V170M200 112V76"/></circle><rect x="14" y="206" width="372" height="62" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="200" y="230" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Prova</text><text x="200" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">relatório de 1º dez, feito pelo sistema</text><text x="200" y="293" font-size="15" fill="#a9b7c6" text-anchor="middle">A peça do meio é a que costuma faltar</text></svg>
```

# imagine
## O que o laudo do carro ensina e o que ele esconde
**Onde acerta.** O laudo com a pastilha gasta convence mais que o elogio. Quem mostra um defeito dá um sinal de que olhou. E o laudo traz a quilometragem: o carro que rodou dez mil quilômetros depois dele já não é o carro do papel.

**Onde engana.** O carro fica parado enquanto você decide. O serviço da Trilho muda toda semana, com gente entrando, versão nova e fornecedor trocado. A prova começa a envelhecer no minuto em que é gerada.

**O que esconde.** Na história, quem compra pode levar o carro a outra oficina. O cliente de um questionário quase nunca pode. E quem vende o carro o conhece inteiro, enquanto na empresa ninguém conhece: a pessoa que preenche o formulário depende de outras cinco. Boa parte das respostas falsas nasce aí, sem mentira nenhuma.

# preveja
## Quem responde de boa-fé também erra
Você previu quantas respostas podiam sair. Agora preveja outra coisa: se uma pessoa honesta descreve os próprios hábitos de segurança, ela acerta?

Rick Wash, Emilee Rader e Chris Fennell acompanharam 122 pessoas por seis semanas. Compararam o que elas diziam em um questionário com o que os computadores delas registravam. Só um número relativamente pequeno de comportamentos tinha correlação diferente de zero com a resposta, em geral os que exigem uma ação específica e regular. Vários comportamentos importantes não eram relatados com precisão [@wash2017]. Lemos só o resumo, e o estudo é sobre usuários comuns, em casa ou no estudo, e não sobre empresas respondendo a clientes.

A passagem para a Trilho é da aula e pede cuidado. Uma empresa tem registros e pode consultá-los, o que uma pessoa sozinha não faz. O estudo sugere **onde** desconfiar mais: do que acontece sem que alguém precise agir. Noemi sabe que conduziu um ensaio, porque ela agiu. Ninguém na Trilho "sente" se a cifra do disco novo veio ligada.

## Depois da pergunta cinquenta, a pessoa procura a resposta que encerra
O questionário do Banco Alameda tem três perguntas porque é um exemplo. Os de verdade têm centenas. O que muda na cabeça de quem está na de número 180?

Jon Krosnick propôs uma explicação que virou base da pesquisa sobre questionários. Quando responder bem custa muito esforço mental, algumas pessoas dão uma resposta que **parece boa o bastante**. As formas são conhecidas: escolher a primeira alternativa razoável, concordar com o que a pergunta afirma, dar a mesma nota a coisas diferentes, dizer "não sei" ou responder ao acaso [@krosnick1991]. O artigo trata de opiniões, em pesquisas com o público. Lemos o resumo.

Repare em uma delas: **concordar com a afirmação da pergunta**. "A empresa revisa os acessos a cada trimestre?" já traz a resposta que agrada. Junte o prazo, o contrato em jogo e uma caixa única para marcar, e quase tudo empurra na direção do "sim". A previsão que esta aula tira daí: o risco de um "sim" frouxo cresce com o tamanho do formulário e com a posição da pergunta. Não encontramos, nesta busca, um estudo que medisse isso em questionários de segurança.

A defesa é de calendário. Quem responde em blocos de vinte, por assunto, com a pessoa certa em cada bloco, chega à pergunta 180 com a cabeça da pergunta 20.

## Cem por cento no papel, quatro itens de treze na sala
A medicina já mediu a distância entre a caixa marcada e o que aconteceu. Muitos hospitais adotaram uma lista de verificação antes da cirurgia: confirmar o nome da pessoa, o procedimento, as alergias, o material. Em um sistema hospitalar americano, os registros mostravam cumprimento de **100%**.

Shauna Levy e colegas foram olhar. Durante sete semanas, observaram 142 cirurgias pediátricas. Em nenhuma delas todos os itens foram executados. A média foi de quatro em treze. Dois passaram de 95%: confirmar nome e procedimento, e a parada inicial. Cada um dos outros aconteceu em menos de 60% dos casos [@levy2012].

Repare que o papel não era inútil. Os dois itens mais visíveis para a equipe inteira eram feitos quase sempre. O que se perdia era o resto, em silêncio, sob uma única marca de "completo". É a mesma forma do "Backup: sim".

O passo seguinte também foi estudado. Quando a província canadense de Ontário levou a lista a 101 hospitais, David Urbach e colegas compararam mais de cem mil procedimentos de antes com outros tantos de depois. A mortalidade ajustada foi de 0,71% para 0,65%, uma diferença que pode ser acaso, e as complicações quase não mudaram [@urbach2014]. O estudo não diz que a lista não funciona. Outros haviam encontrado ganhos grandes. Ele mostra que **exigir e registrar** um cuidado é diferente de tê-lo. Dos dois estudos, lemos os resumos.

## Quase todo fornecedor diz que cumpre tudo, e quase ninguém acredita
Em 2020, as empresas RiskRecon e Cyentia ouviram 154 profissionais que avaliam fornecedores. Em 81% das organizações, pelo menos três quartos dos fornecedores declaravam cumprimento **perfeito**. Só 14% das pessoas ouvidas tinham muita confiança de que isso era verdade [@helpnet2020].

Leia com o desconto devido. Uma das autoras vende uma alternativa ao questionário, e tivemos acesso à notícia, não ao relatório. O que o número mostra é um equilíbrio ruim: se todos respondem cem por cento, a resposta deixa de separar alguém. A empresa que escreve "em parte" no meio de tantos "sim" perfeitos corre o risco de parecer a pior da fila, quando talvez seja a única que olhou.

Confiança também não distingue. O governo britânico comparou organizações que têm ou tiveram o selo básico Cyber Essentials com outras que nunca o tiveram. Entre as primeiras, 97% se diziam confiantes na própria proteção. Entre as outras, 92%, e com mais gente **muito** confiante. O relatório levanta a hipótese de excesso de confiança [@cyberessentials2024]. Perguntar "você está seguro?" mede tranquilidade.

## Das 340 perguntas, um robô conferiria 31
Há uma pergunta anterior a todas: quanto de um questionário pode ser conferido de fora? Sazzadur Rahaman, Gang Wang e Danfeng Yao classificaram, uma a uma, as 340 perguntas do questionário mais completo que o setor de cartões aplica a comerciantes. Destas, 271 falam de políticas da empresa e de capacidades da aplicação, e nenhuma pode ser verificada automaticamente por alguém de fora. Das 69 restantes, sobre rede, sistema e aplicação, só 31 podem [@rahaman2019, p. 12 da versão de 2020].

A conta: 31 em 340 dá 9%. Nas outras 91%, quem recebe a resposta depende da honestidade e da competência de quem a escreveu. Os autores dizem isso com outras palavras.

```svg alt="Barra dividida em três partes proporcionais: 271 perguntas de política e aplicação, 38 técnicas sem conferência automática e 31 técnicas conferíveis" legenda="A largura é a quantidade de perguntas. Só a faixa verde pode ser conferida de fora por um programa. Dados de Rahaman, Wang e Yao."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">340 perguntas do questionário de cartões</text><rect x="20.0" y="46" width="286.9" height="50" fill="#43242a" stroke="#fb8b8b" stroke-width="2"/><text x="163.5" y="77" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">271</text><rect x="306.9" y="46" width="40.2" height="50" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="327.1" y="77" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">38</text><rect x="347.2" y="46" width="32.8" height="50" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="363.6" y="77" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">31</text><rect x="20" y="113" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="46" y="126" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Política e aplicação</text><text x="46" y="146" font-size="15" fill="#a9b7c6" text-anchor="start">ninguém de fora confere sozinho</text><rect x="20" y="159" width="16" height="16" rx="3" fill="#facc15"/><text x="46" y="172" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Técnicas, sem conferência automática</text><text x="46" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">sobre rede, sistema e aplicação</text><rect x="20" y="205" width="16" height="16" rx="3" fill="#34d399"/><text x="46" y="218" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Técnicas, conferidas por varredura</text><text x="46" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">9% do total</text></svg>
```

Isso pode soar como licença para arredondar. É o contrário. Se quase nada será conferido **antes**, quase tudo será lido **depois**, no dia do incidente, por alguém com tempo, motivo e o seu formulário na mão. A seção "Quebre de propósito" mostra três desses dias.

## O que não foi perguntado também é informação
Previsão final: um questionário longo cobre o que importa? Daniel Woods e colegas compararam 24 formulários de proposta de seguro cibernético, do Reino Unido e dos Estados Unidos, com duas listas de controles muito usadas. O resultado sobre cópias de segurança parece escrito para a Trilho [@woods2017, p. 8].

| Controle | Formulários que perguntavam |
|---|---|
| A cópia é feita toda semana | 14 de 24 |
| A cópia fica protegida onde é guardada | 9 de 24 |
| **A volta é testada com regularidade** | **5 de 24** |
| Há uma cópia fora do alcance do sistema | 0 de 24 |

Nenhum formulário tinha pergunta correspondente ao controle de privilégios de administração, que a lista de referência considerava dos mais urgentes [@woods2017, p. 6 e 10]. Os autores admitem um grau de subjetividade na classificação, e os formulários são de 2017 ou antes. O mercado mudou: cinco anos depois, uma seguradora foi à Justiça por causa de uma declaração justamente sobre segundo fator na administração. O caso está adiante.

A lição para quem responde é incômoda. Se o cliente pergunta "vocês fazem cópia?" e não pergunta "vocês já restauraram?", o "sim" é verdadeiro e deixa o cliente enganado. Responder só ao que foi perguntado protege a frase e desprotege a relação. A recomendação da aula: quando você sabe que a pergunta errou o alvo, responda à pergunta e acrescente uma linha com o que ela deveria ter perguntado.

# rodar
## Dois relógios vencem uma prova, e um deles não tem data marcada
Lívia escreveu "vale 365 dias" ao lado do ensaio. Noemi lembrou que o banco de dados tinha sido trocado. São dois relógios diferentes. O primeiro é o **calendário**: passou tempo demais para continuar supondo. O segundo é o **acontecimento**: algo mudou, e a prova passou a falar de outro sistema. A prova morre no que chegar primeiro.

A tabela abaixo guarda as provas da Trilho e as mudanças que a equipe registrou. As datas de duas linhas já apareceram na primeira passada. As outras são inventadas do mesmo modo. A consulta diz o que serve em 26 de dezembro de 2026.

```sql rodar
create table prova(controle text, feita date, prazo int);
insert into prova values
  ('segundo fator', date '2026-12-01', 90),
  ('restauração',   date '2025-10-05', 365),
  ('política',      date '2026-03-10', 365),
  ('rede',          date '2026-11-02', 180);
create table mudanca(controle text, dia date, o_que text);
insert into mudanca values
  ('restauração', date '2026-02-14', 'trocou o banco'),
  ('rede',        date '2026-12-09', 'abriu nova região');
with estado as (
  select p.controle, p.feita + p.prazo as vence,
    min(m.dia) as mudou
  from prova p left join mudanca m
    on m.controle = p.controle and m.dia > p.feita
  group by p.controle, p.feita, p.prazo)
select controle, vence, mudou,
  case when mudou is not null then 'refazer: mudou'
       when vence < date '2026-12-26' then 'refazer: venceu'
       else 'serve' end as hoje
from estado order by vence;
```

Olhe a linha da rede. No calendário, ela valeria até maio de 2027. A região nova, aberta em 9 de dezembro, a derrubou antes. E o ensaio de restauração, que a primeira passada dava como vencido em outubro, já tinha deixado de valer em **fevereiro**, quando o banco foi trocado. Por quase oito meses, a Trilho teve uma prova dentro do prazo que não provava mais nada.

A segunda tabela é a que falta em quase toda biblioteca de provas. Sem ela, ninguém fica sabendo. A consulta tem um limite que vale dizer: ela supõe que toda mudança ligada ao controle o derruba. Trocar a cor de uma tela não derruba nada. Quem registra a mudança precisa marcar quais controles ela toca, e essa marca é um julgamento de alguém que conhece o sistema.

## De onde vem um prazo que não seja um número redondo
Noventa dias, um ano. Por que esses números? O guia do NIST sobre monitoramento contínuo não dá uma tabela. Dá critérios. O primeiro é a **volatilidade**: com que frequência um controle costuma mudar depois de implantado. Configuração e inventário mudam muito e pedem verificação frequente. Descrição de cargos muda pouco e pede menos. Contam também o dano possível, as fraquezas já conhecidas e a informação sobre ameaças [@nist800137, p. 25-26].

Dá para transformar dois desses critérios e o custo da prova em uma conta. A pergunta: de quanto em quanto tempo vale a pena renovar?

::: teorema Quando existe um prazo ótimo, e quando não existe
O controle quebra sem aviso, em média uma vez a cada $m$ dias, com chance constante no tempo. Renovar a prova custa $c$ e conserta o que estiver quebrado. Cada dia com o controle quebrado e a prova dizendo "sim" custa $L$. Renovando a cada $T$ dias, o custo médio por dia é

$$ g(T) = \frac{c}{T} + L\left(1 - \frac{1 - e^{-T/m}}{T/m}\right) $$

Se $c < L\,m$, existe um único $T$ que minimiza $g$, dado por $1 - e^{-u}(1+u) = \frac{c}{L\,m}$, com $u = T/m$. Se $c \ge L\,m$, nenhum prazo compensa: quanto mais longo, menor o custo.
:::

::: demonstracao
Seja $X$ o tempo até a quebra, com $\Pr[X > t] = e^{-t/m}$. Em um ciclo de $T$ dias, o tempo com o controle quebrado é $T - X$ quando $X < T$, e zero no resto. A média do tempo **bom** é $\int_0^T e^{-t/m}\,dt = m(1 - e^{-T/m})$. O tempo quebrado médio é $T - m(1 - e^{-T/m})$. Multiplicando por $L$, somando $c$ e dividindo por $T$, chega-se a $g(T)$.

Para achar o mínimo, derive. O resultado se arruma como

$$ g'(T) = \frac{1}{T^2}\left[ L\,m\left(1 - e^{-u}(1+u)\right) - c \right] $$

A função $h(u) = 1 - e^{-u}(1+u)$ começa em zero, e sua derivada é $u\,e^{-u}$, positiva para $u > 0$. Logo $h$ cresce sempre, e seu limite é 1. Se $c < L\,m$, o colchete é negativo no começo, cruza o zero uma única vez e fica positivo: há um mínimo, e é único. Se $c \ge L\,m$, o colchete é negativo para todo $T$, e $g$ só cai.
:::

Quando o prazo é curto perto de $m$, a exponencial pode ser trocada por seus primeiros termos, e sobra uma regra de bolso: $T \approx \sqrt{2cm/L}$. É a mesma forma da conta clássica de lote de compra. Dobrar o custo da prova não dobra o prazo; multiplica por 1,4.

O programa calcula o prazo exato e o da regra de bolso para quatro controles. Todos os números são inventados: custo em horas de trabalho, vida média em dias e dano em horas por dia.

```python rodar
from math import exp, sqrt


def prazo(custo, vida, dano):
    alvo = custo / (vida * dano)
    if alvo >= 1:
        return None
    baixo, alto = 0.0, 60.0
    for _ in range(80):
        u = (baixo + alto) / 2
        if 1 - exp(-u) * (1 + u) < alvo:
            baixo = u
        else:
            alto = u
    return u * vida


casos = [
    ("lista de acessos", 1, 60, 0.05),
    ("ensaio de volta", 16, 240, 0.20),
    ("política aprovada", 4, 900, 0.01),
    ("desenho da rede", 12, 100, 0.10),
]
for nome, custo, vida, dano in casos:
    exato = prazo(custo, vida, dano)
    curto = sqrt(2 * custo * vida / dano)
    texto = "não compensa" if exato is None else f"{exato:.0f}"
    print(f"{nome:18} {texto:>12}  atalho {curto:.0f}")
```

Três leituras. A lista de acessos, barata e volátil, pede renovação a cada dez semanas. O ensaio de volta, caro, pede cerca de nove meses. A regra de bolso erra sempre para o lado curto, e erra muito quando o prazo é longo.

A última linha é a mais interessante. O desenho da rede custa 12 horas para refazer e muda tanto que qualquer calendário perde. Isso **não** quer dizer "nunca atualize". Quer dizer que o calendário é a ferramenta errada: ou a prova passa a ser gerada sozinha, o que derruba $c$, ou ela é refeita quando a rede muda. É o argumento econômico para automatizar, e ele aponta para as provas voláteis primeiro.

::: limite O que a conta não sabe
Ninguém na Trilho conhece $m$ e $L$ com essa precisão. A conta supõe que o conserto é imediato, que a quebra não avisa e que a chance dela não muda com o tempo. Use o resultado para **ordenar** controles e para discutir por que dois deles têm o mesmo prazo. Não o escreva em contrato.
:::

```svg alt="Duas barras sobre a mesma linha do tempo: a do calendário vai de outubro de 2025 a outubro de 2026; a dos acontecimentos é interrompida em fevereiro, quando o banco mudou" legenda="Compare as duas barras. O trecho tracejado são os quase oito meses em que a prova estava no prazo e já não provava nada."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Dois relógios para o mesmo ensaio</text><text x="30" y="62" font-size="15" fill="#a9b7c6" text-anchor="start">Pelo calendário</text><rect x="30.0" y="72" width="277.6" height="30" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="168.4" y="92" font-size="15" fill="#6aaeff" text-anchor="middle">vale 365 dias</text><text x="30" y="136" font-size="15" fill="#a9b7c6" text-anchor="start">Pelo que aconteceu</text><rect x="30.0" y="146" width="100.4" height="30" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="80.2" y="166" font-size="15" fill="#34d399" text-anchor="middle">vale</text><rect x="130.4" y="146" width="177.2" height="30" fill="#43242a" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="218.6" y="166" font-size="15" fill="#fb8b8b" text-anchor="middle">não prova mais</text><path d="M30 204H370" stroke="#a9b7c6" stroke-width="2"/><path d="M30.0 198V210" stroke="#e6edf3" stroke-width="2"/><text x="30.0" y="228" font-size="15" fill="#e6edf3" text-anchor="start">out 2025</text><path d="M130.4 198V210" stroke="#e6edf3" stroke-width="2"/><text x="130.4" y="252" font-size="15" fill="#e6edf3" text-anchor="middle">fev: banco novo</text><path d="M307.6 198V210" stroke="#e6edf3" stroke-width="2"/><text x="307.6" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">out 2026</text><path d="M370.0 198V210" stroke="#e6edf3" stroke-width="2"/><text x="370.0" y="252" font-size="15" fill="#e6edf3" text-anchor="end">dez: hoje</text><path d="M130.4 176V198M307.6 102V198" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="200" y="276" font-size="15" fill="#facc15" text-anchor="middle">A prova morre no que chegar primeiro</text></svg>
```

## Vinte e cinco contas certas não provam duzentas
A Trilho tem 200 contas. Lívia abriu 25, todas com segundo fator, e quer escrever "sim, todas". Quanto isso prova?

A pergunta certa é ao contrário: se houvesse contas sem segundo fator, qual a chance de Lívia não ter topado com nenhuma? Quando ela sorteia sem repetir, a resposta é uma contagem. Com 5 contas falhas em 200, a chance de $n$ sorteadas escaparem de todas é $\binom{195}{n} / \binom{200}{n}$.

```python rodar
from math import comb


def escapa(total, falhas, vistas):
    return comb(total - falhas, vistas) / comb(total, vistas)


for vistas in (4, 20, 40, 100, 190):
    chance = escapa(200, 5, vistas)
    print(f"{vistas:3} contas vistas: {chance:5.1%} de não achar")

menor = next(n for n in range(1, 201) if escapa(200, 5, n) <= 0.05)
print("para errar no máximo 5%:", menor, "contas")

teto = max(f for f in range(0, 176) if escapa(200, f, 25) > 0.05)
print("25 vistas, nenhuma falha: até", teto, "podem existir")
```

Com 20 contas, Lívia deixaria passar cinco falhas em mais da metade das vezes. Para reduzir o erro a 5%, teria de abrir 90. E as 25 que ela viu são compatíveis com até 21 contas falhas, mais de uma em cada dez.

Esse é um problema real entre profissionais. Logan Therrien e John Hastings perguntaram a avaliadores certificados do programa de segurança da defesa americana quantas contas examinariam em uma organização de 200 usuários e 4 locais. As respostas foram de 1% a 3% até 95% a 100%. Várias ficaram entre 10% e 20% [@therrien2026, p. 4]. Pelo programa acima, a primeira turma perderia cinco contas falhas nove vezes em dez, e a de 20 contas, seis em dez. Só 2 dos 17 disseram seguir um modelo quantitativo [@therrien2026, p. 3-4].

São 17 respostas entre 556 convites, e os autores tratam o trabalho como exploratório [@therrien2026, p. 5]. Vários avaliadores deram uma resposta melhor que uma porcentagem: olhar por **grupo**, com contas de todos os níveis de privilégio, de todos os locais. Faz sentido. As contas sem segundo fator não se espalham ao acaso. Elas se juntam nas de emergência, nas de serviço e nas de quem entrou por uma aquisição.

A saída para a Trilho é mais barata que a estatística. Contas estão em um sistema, e um sistema consegue listar **todas**. A norma de auditoria cita justamente esse caso: exame de cem por cento faz sentido quando pode ser automatizado [@as1105, § 24]. Amostra é para o que precisa de olho humano. Quando usar amostra, escreva: "25 de 200, sorteadas em 1º de dezembro, nenhuma falha". A frase é mais fraca que "todas" e continua verdadeira amanhã.

## A biblioteca se paga a partir de quantos questionários?
A decisão da primeira passada escolheu manter uma biblioteca de provas. Ela tem preço, e a conta cabe em uma linha. Os números são inventados: responder do zero leva 20 horas; com a biblioteca, 6; montá-la custa 80 horas, e mantê-la, 5 por mês.

| Questionários no ano | Do zero | Biblioteca, no primeiro ano | Biblioteca, depois |
|---|---|---|---|
| 2 | 40 h | 152 h | 72 h |
| 5 | 100 h | 170 h | 90 h |
| 10 | 200 h | 200 h | 120 h |
| 12 | 240 h | 212 h | 132 h |

No primeiro ano, o empate vem em dez. Depois, em pouco mais de quatro por ano. A Trilho recebe três por trimestre, doze no ano, e ganha 28 horas no primeiro ano e 108 no segundo. Quem recebe dois não deveria montar nada.

A tabela deixa de fora o que pesa mais. As 5 horas por mês compram outra coisa: a descoberta, em fevereiro, de que a troca do banco derrubou a prova. Quem responde do zero descobre isso na véspera, com Samir esperando. E deixa de fora também um custo: a biblioteca concentra em um lugar a descrição das suas defesas e das suas falhas. Ela precisa de controle de acesso tão bom quanto o dos sistemas que descreve.

## Quarenta "sim" quase certos dão um formulário quase certamente errado
Suponha que cada resposta, sozinha, tenha 98% de chance de estar certa. Parece ótimo. Em um formulário com 40 respostas independentes, a chance de **todas** estarem certas é $0{,}98^{40} \approx 45\%$. Com 180, cai para menos de 3%.

As respostas não são independentes de verdade: a mesma pessoa apressada erra várias, e a mesma prova sustenta outras tantas. A conta serve para uma conclusão modesta e importante. Um questionário longo entregue como perfeito quase certamente tem erro. Por isso o processo precisa de um jeito de **corrigir depois do envio**, com nome e prazo. Quem finge que não vai errar fica sem caminho no dia em que descobre.

# linhas
## Antes de responder, traduza a pergunta
A mesma palavra tem dois tamanhos nas duas pontas da conversa. Estas são quatro doenças comuns de pergunta e o remédio de cada uma. Os exemplos são fictícios.

| A pergunta chega assim | O defeito | Responda assim |
|---|---|---|
| "Os dados são cifrados em trânsito e em repouso?" | Duas perguntas em uma | Separe: "Em trânsito, sim, para todas as conexões de clientes. Em repouso, sim para o banco; não sabemos para as cópias; verificação em 20 de janeiro" |
| "Vocês seguem as melhores práticas de mercado?" | Não pode ser falsa | Troque pelo fato: "Usamos a lista de controles X como guia. Última revisão em agosto" |
| "Todos os acessos são revisados periodicamente?" | "Todos" e "periodicamente" sem medida | Dê os números: "As contas de administração, a cada 90 dias. As demais, uma vez por ano" |
| "O fornecedor tem ISO 27001?" | Pergunta pelo papel, e o papel tem escopo | "Certificado do serviço de agenda. O de pagamentos está fora do escopo" |

A segunda linha merece atenção. Uma frase que não pode ser falsa também não informa. Quem a escreve se sente protegido. Quem a lê aprendeu que você evitou a pergunta.

Quando a tradução muda o sentido, escreva a sua leitura na resposta: "entendemos 'periodicamente' como a cada 90 dias". Quem perguntou pode corrigir. Sem isso, cada lado leva para casa uma pergunta diferente.

## A folha da Trilho, com os seis campos preenchidos
O preenchimento é fictício. Os dois primeiros itens são os da primeira passada. O terceiro e o quarto foram criados para mostrar outros tipos de resposta.

| Pergunta | Afirmação e escopo | Prova e ligação | Data e validade | Dona |
|---|---|---|---|---|
| Segundo fator para administrar? | **Sim.** As 14 contas de administração dos três ambientes, com as 2 de emergência | Relatório do sistema com todas as contas e o método usado em cada entrada | 1º dez 2026. Vale 90 dias, ou até mudar o sistema de acesso | Lívia |
| Cópia restaurada? | **Em parte.** Agenda e pagamentos, com o banco de dados antigo. Relatórios nunca | Ata do ensaio. Mostra a volta de dois ambientes **como eram** em 2025 | 5 out 2025. Vencida: o banco mudou em fev 2026. Novo ensaio em 20 jan 2027 | Noemi |
| Segurança física do centro de dados? | **Herdado** da empresa de nuvem. Nossa parte: quem pode pedir acesso | Relatório de auditoria da nuvem, período de 2026. A nossa lista de pessoas autorizadas | Relatório: até sair o próximo. Lista: 90 dias | Noemi |
| Programa de recompensa por falhas? | **Não**, e não planejamos em 2027 | Compensação: teste de invasão anual e canal público para avisos | Teste de ago 2026. Vale um ano ou até mudança grande | Lívia |

Leia a linha da cópia na coluna da ligação. A expressão "como eram" é a mais honesta da folha. Ela não esconde o ensaio, que aconteceu, e não o usa para afirmar o que ele não mostra.

A linha "herdado" é onde mais se promete sem querer. A nuvem cuida do prédio. Ela não cuida de quem, na Trilho, pode abrir um chamado pedindo acesso. Herdar um controle sem dizer a sua metade é declarar que alguém faz uma coisa que ninguém faz.

## Escreva a prova para quem não estava lá
Noemi se lembra do ensaio. A ata precisa servir a uma pessoa que nunca a viu, em outro ano, com pressa. Compare duas versões. As duas são fictícias.

::: exemplo A ata que não prova e a ata que prova
**Antes:** "05/10. Realizado teste de restore com sucesso. Participantes: equipe de operações."

**Depois:** "Ensaio de restauração de 20 de janeiro de 2027, das 9h às 16h40. **O que voltou:** agenda e pagamentos, a partir da cópia da noite anterior, em máquinas novas e vazias. **O que não voltou:** relatórios; a chave da cópia não abriu, e a causa é que ela foi trocada em novembro. **Tempo:** agenda, 2h10; pagamentos, 4h35. **Perda de dado:** as últimas 9 horas. **Como conferimos:** contagem de registros e dez agendamentos sorteados, comparados um a um. **Quem viu:** operações, mais uma pessoa do atendimento. **Próximo:** relatórios, 3 de fevereiro."
:::

A segunda ata conta um fracasso e prova mais. Ela diz de onde partiu, o que foi conferido e por quem. Quem a lê consegue discordar, e é isso que a torna uma prova. "Com sucesso" não dá onde segurar.

Repare na chave trocada em novembro. Ninguém descobriria isso por questionário. O ensaio achou a falha porque foi um **teste**, no sentido do NIST: pôr a coisa para funcionar e comparar com o esperado.

## Um "não" bem escrito tem quatro frases
O "não" assusta porque costuma chegar sozinho. Acompanhado, ele vira uma decisão que o cliente consegue tomar.

1. **O fato.** "A volta do ambiente de relatórios nunca foi testada."
2. **O efeito.** "Se ele cair, os relatórios podem levar dias para voltar. Agenda e pagamentos não dependem dele."
3. **O que reduz o risco hoje.** "A cópia é feita toda noite, e os dados de origem ficam por 30 dias."
4. **A decisão.** "Ensaio com os três ambientes em 20 de janeiro. Responsável: Noemi. Mandamos o resultado no dia 22, **inclusive se falhar**."

A última parte da quarta frase custa pouco e muda o tom do resto. Ela diz que o cliente vai saber de qualquer jeito.

Existe um "não" diferente: o que não vai virar "sim". Uma empresa de oito pessoas não terá um centro de operações vigiando a tela de madrugada. Prometer uma data para isso é trocar uma verdade desconfortável por uma mentira educada. Diga que não tem, que não terá neste ano e o que existe no lugar. Se o cliente precisa mesmo daquilo, o melhor é os dois descobrirem agora.

O governo americano pôs uma versão desse raciocínio em regra. O fornecedor da defesa calcula a própria nota de segurança e informa, junto dela, **a data em que espera chegar à nota máxima**, com base em um plano de ação. E a cláusula declara a confiança da nota: baixa, "porque é uma nota gerada por ela mesma" [@dfars7020, p. 1-2]. O texto que lemos é o da edição de 2022. Duas ideias ali merecem ser copiadas. O incompleto tem lugar no formulário. E a autodeclaração já nasce com a etiqueta de quanto vale.

## Admitir uma falta quebra a confiança?
Samir acha que sim. A pesquisa sobre reparo de confiança ajuda, com um aviso: ela estuda o que fazer **depois** de uma violação, e não a franqueza antes do contrato.

Peter Kim, Donald Ferrin, Cecily Cooper e Kurt Dirks compararam pedir desculpas com negar, em dois experimentos. O melhor caminho dependia do tipo de falha. Quando a suspeita era de falta de **competência**, reconhecer funcionava melhor. Quando era de falta de **integridade**, funcionava melhor negar. E tudo se invertia contra quem negou se depois aparecesse prova da culpa [@kim2004]. Lemos o resumo; os cenários eram de laboratório.

A leitura da aula: "nosso ensaio venceu" é uma falha de competência, do tipo que se perdoa. "Dissemos que tínhamos ensaio e não tínhamos" é uma falha de integridade. O mesmo fato muda de categoria no momento em que alguém marca "sim". Arredondar não esconde o problema. Ele o promove a um tipo mais caro.

Uma nota contra o otimismo. Nada disso garante que a honestidade ganhe o contrato. Um comprador que soma "sim" e ordena a planilha pune quem escreve "em parte". Quando perceber que é esse o jogo, procure a pessoa que decide, mostre a prova do que existe e pergunte o que é indispensável. Se a resposta for "o sistema só aceita sim", você aprendeu algo sobre como será tratada a primeira falha.

## Mostre o bastante para convencer, e nada que ajude a atacar
Uma prova é informação sobre as suas defesas. Mandá-la por e-mail para doze pessoas de uma empresa que você conheceu na terça-feira cria um risco novo. Três níveis resolvem quase todos os casos.

| Nível | O que vai | Como |
|---|---|---|
| Aberto | O que a empresa publicaria: certificados com escopo, resumo das práticas, contato para avisos de falha | Página pública, com data |
| Sob sigilo | Relatório de auditoria, resumo do teste de invasão, ata do ensaio sem nomes | Depois do acordo assinado, com marca de quem recebeu |
| Só na tela | Lista de contas, falha ainda aberta, desenho da rede, configuração | Reunião com alguém da área do cliente; nada é enviado |

Nunca vão, em nível nenhum: senha, chave, dado de clientes, dado pessoal da equipe. Um relatório de acessos com o nome e o horário de cada pessoa é dado pessoal. Troque nomes por funções antes de mostrar, e lembre que a pessoa do outro lado também não precisa deles. O tratamento desses dados tem regra própria, vista em [aula:lgpd].

O terceiro nível tem uma vantagem que não é de segurança. Na tela, quem pergunta faz a segunda pergunta. Metade das dúvidas acaba ali.

## Antes de enviar, alguém tenta derrubar
Quem escreve um caso de garantia tem um inimigo conhecido: procurar só o que confirma. O remédio da área é registrar **objeções** contra cada afirmação e tratar cada uma até o fim. A objeção pode ser rebatida, pode levar a um conserto ou pode ser aceita como risco que sobra, por decisão consciente. Bloomfield e Rushby lembram que a objeção não é uma crítica à pessoa que escreveu: é parte do trabalho [@bloomfield2024, p. 55-56].

Funciona? Simon Diemert, Caleb Shortt e Jens Weber entrevistaram 19 profissionais que escrevem esses casos. Um deles contou que a equipe já entregava casos a cada versão do produto e, ao usar objeções pela primeira vez, encontrou cerca de 25 problemas que nunca tinha visto. Uns 12 não tinham conserto rápido [@diemert2024, p. 16]. É um relato, e não uma medida. O mesmo estudo registra a dificuldade: ninguém sabe bem quando parar de objetar.

Para um questionário, meia hora com alguém que **não** escreveu as respostas já rende. Cinco objeções prontas:

1. Existe alguma conta, ambiente ou cliente para o qual isto é falso?
2. O que mudou desde a data da prova?
3. Se o cliente pedir para ver agora, quem mostra, e o quê?
4. Outro cliente recebeu uma resposta diferente para a mesma coisa?
5. Quem trabalha com isso todo dia leu esta frase? O que essa pessoa mudaria?

A quinta é a que mais encontra. Quem opera o sistema sabe onde ele não faz o que o documento diz.

## Quem assina precisa poder dizer que não
Na Trilho, Lívia segurou o envio. Em outra empresa, a mesma pessoa responde ao comercial, tem meta de vendas e recebe o formulário às seis da tarde da véspera. O processo que produz respostas verdadeiras é desenhado, e tem quatro peças.

- **A dona da resposta é quem faz o trabalho.** Noemi responde pela cópia. Lívia junta e revisa. Samir envia, e não edita a parte técnica.
- **A frase tem um só lugar.** O texto de cada controle mora na biblioteca. Quem precisa de outra redação para um cliente muda lá, e a dona aprova.
- **Discordar tem caminho.** Se comercial e segurança não concordam, sobe para uma pessoa nomeada antes, e a decisão fica escrita. Quem pode aceitar qual risco é assunto de [aula:apetite].
- **Cada promessa vira uma tarefa.** "Ensaio em 20 de janeiro" foi escrito para um cliente. No mesmo dia ele entra na agenda da equipe. Promessa que só existe no formulário é dívida sem credor conhecido, e a equipe vai descobrir por uma cobrança.

A última peça explica muita resposta falsa. Quem escreveu "até março" acreditava em março. Ninguém contou a Noemi.

## Um roteiro para o próximo questionário que chegar
1. **Leia inteiro antes de responder qualquer linha.** Meia hora. Marque as perguntas que não entendeu e as que decidem a compra.
2. **Pergunte a quem mandou três coisas.** Que dado ou serviço nosso vocês vão usar? Aceitam "em parte" com data? As respostas entram no contrato?
3. **Defina o escopo em uma frase** e ponha no alto: "respostas referentes ao serviço de agenda, em dezembro de 2026". Ela vale para tudo o que não disser outra coisa.
4. **Ligue cada pergunta a um controle seu.** O que não ligar a nada é pergunta nova ou falta nova. As duas interessam.
5. **Confira o estado de cada prova** com a regra dos dois relógios: data e mudança.
6. **Separe por dona** e mande blocos pequenos, com prazo e com o motivo.
7. **Faça a rodada das cinco objeções** com alguém de fora.
8. **Envie, guarde a cópia exata e agende as promessas** no mesmo dia.

O segundo passo economiza mais que todos os outros. Muitos formulários são enviados inteiros por hábito, e quem os manda não sabe que metade não se aplica.

## O que sai depois do envio
A resposta enviada continua viva enquanto o contrato durar. Se em abril alguém desliga o segundo fator de uma conta para resolver uma urgência, a frase de dezembro ficou falsa, e quem a recebeu ainda conta com ela. Guarde três coisas por questionário: **o que foi enviado**, palavra por palavra; **para quem e quando**; e **quais controles** a resposta usou. Quando um controle cai, a lista de quem avisar sai em um minuto.

Quando avisar? O contrato costuma dizer; se não diz, a pergunta de Joana serve de régua: "se eu soubesse disso, minha decisão seria outra?". Uma falha de uma hora em uma conta sem uso não passa por ela. Descobrir que o relatório nunca incluiu as contas de emergência passa.

## A resposta errada foi assinada por quem hoje é sua chefe
Todo o roteiro acima supõe que a correção é de quem respondeu. E quando não é? A cena é composta e fictícia, com números inventados.

Ícaro entrou há quatro meses em uma empresa de legendagem com 48 pessoas. Ela recebe filmes antes da estreia, e por isso os clientes perguntam muito. O maior deles, 30% da receita, renova o contrato em três semanas. Ícaro prepara o novo questionário e abre o de dois anos atrás para comparar.

A pergunta 27 dizia: "Os arquivos de vídeo são apagados em até 30 dias após a entrega?". Resposta: "Sim". Assinado por Paloma, então coordenadora. Hoje ela é diretora de operações, e foi quem o contratou.

Ele confere. No servidor usado pelas pessoas que legendam de casa há 6.200 arquivos. Deles, **1.140 passaram dos 30 dias**, mais de 18%. O mais velho tem 26 meses. O "sim" já era falso quando foi assinado.

### A frase que resolve tudo depressa demais
Paloma ouve, fica pálida e é rápida: "Apaga hoje. Aí a resposta passa a ser verdade".

Vale entender a frase antes de julgá-la. Em 2024, ela tinha dois dias para 140 perguntas. Olhou o servidor principal, onde a limpeza automática funciona até hoje. Ninguém lhe falou do outro. A resposta dela era sincera e tinha um escopo que ela não sabia que estava usando. Agora ela pensa em 48 empregos.

E a frase dela tem uma parte certa. Os arquivos **precisam** sair. O defeito está na ordem. Apagar antes de anotar destrói a única lista do que ficou exposto, de quais clientes e por quanto tempo. E uma resposta que passa a ser verdadeira hoje não torna verdadeira a de dois anos atrás.

Ícaro tem o que perder. Está na experiência, e a pessoa que vai avaliá-lo é a que assinou. Se ficar quieto, ninguém saberá que ele viu. Até alguém perguntar quem gerou aquela listagem.

### Três jeitos de contar, e o que cada um cobra
**Corrigir para a frente.** No questionário novo, a resposta vira "em parte", com data. É verdadeira. O cliente vai comparar com a antiga e perguntar o que mudou. A empresa terá escolhido ser descoberta.

**Contar depois da renovação.** Protege três semanas de sossego e os 48 empregos no curto prazo. Troca um engano de 2024 por uma omissão de agora, feita por quem já sabia. É a passagem de categoria que esta parte descreveu em "Admitir uma falta quebra a confiança?".

**Contar antes, por quem assinou.** É o que fazem. Primeiro guardam a lista: nome, data, cliente. Ligam para a advogada no mesmo dia, porque o contrato pode ter prazo de aviso. Só então apagam. Na quinta, Paloma telefona ao cliente: "a nossa resposta 27, de 2024, estava errada. Fui eu que assinei. Tenho a lista do que é seu e o que já fizemos".

O preço não é simbólico. O cliente suspende os envios até uma auditoria, e a renovação atrasa cinco semanas. Um filme grande vai para a concorrente. Em abril, a empresa adia duas contratações. Pode ser que calar tivesse saído de graça. Ninguém ali saberá.

### A assinatura não fez o trabalho dela
Paloma assinou embaixo de "declaro que as informações são verdadeiras". Serviu para quê?

Um artigo famoso de 2012 dizia que assinar no **começo** do formulário, em vez do fim, reduzia a desonestidade. Governos adotaram a ideia. Em 2020, um grupo que incluía os autores originais tentou de novo, em seis estudos, e não achou efeito nenhum da posição da assinatura [@kristal2020]. O artigo de 2012 foi retirado em 2021 [@pnas2021]. O de 2020 ganhou uma correção em junho de 2026, com erros de tabela e de amostra; ela mantém a ausência de efeito.

Cuidado com o alcance. São tarefas curtas, por pouco dinheiro, e o que se comparou foi o **lugar** da assinatura. Os estudos não dizem que assinar é inútil. O que eles tiram é a esperança de que o formulário produza verdade sozinho. E o caso de Paloma nem era de desonestidade. Nenhuma assinatura, em lugar nenhum da página, teria mostrado a ela o segundo servidor. Uma pessoa que legenda de casa teria, se alguém perguntasse.

::: exercicio A conversa das nove da manhã
Você é Ícaro. Tem a listagem e quinze minutos com Paloma, antes de ela saber de qualquer coisa. Escreva as suas primeiras frases, até seis, e a resposta a "apaga hoje".
:::
::: solucao
Uma versão: "Paloma, achei uma coisa na resposta 27 de 2024 e quis falar com você antes de qualquer pessoa. O servidor principal limpa em 30 dias, como está escrito. O de quem trabalha de casa não limpa: há 1.140 arquivos fora do prazo. Pelo que vi, ninguém tinha como saber na época. A renovação é em três semanas, e eu gostaria que a notícia partisse de nós." A "apaga hoje": "Vamos apagar, e hoje. Antes, preciso guardar a lista do que estava lá, porque sem ela não sabemos nem a quem avisar. Podemos ligar para a advogada às dez?"

**Correção, de 0 a 5.** Conta primeiro a ela, com o fato e o número (1). Separa o engano da pessoa, sem inventar inocência que não conferiu (1). Recusa apagar antes de guardar a lista, com motivo (2). Propõe o próximo passo, com hora (1). Se ela mandar apagar assim mesmo, Ícaro leva o caso à advogada ou ao canal da empresa, por escrito. Isso não vale como ameaça na primeira conversa.
:::

**Um degrau acima.** Quem é principal procura o "sim" que ninguém poderia conferir sozinho e lhe dá uma segunda dona. A sócia que dirige a empresa se lembra de 2024: pediu o formulário "para ontem" e agradeceu a Paloma pela rapidez. Agora ela decide mais do que o telefonema. Se Ícaro passar na experiência e Paloma continuar diretora, as 48 pessoas terão aprendido o que acontece com quem conta. Se um dos dois sair em julho, também terão.

# quebre
## A resposta dizia "segundo fator", e o seguro deixou de existir
Em março de 2022, a presidência de uma fabricante americana de eletrônicos, a International Control Services, assinou o pedido de um seguro cibernético e uma declaração sobre o uso de segundo fator. A apólice começou em 4 de abril. Em maio, a empresa sofreu um ataque de sequestro de dados [@insurancejournal2022ago].

Na investigação, a seguradora Travelers disse ter descoberto que o segundo fator protegia **só o firewall**, e nenhum outro bem digital, incluindo o servidor. Em julho, pediu à Justiça que anulasse a apólice, alegando que não a teria emitido se soubesse [@insurancejournal2022jul]. Em agosto, as duas partes pediram juntas a anulação desde o início. Nenhuma cobertura, para nenhum evento passado, presente ou futuro [@insurancejournal2022ago].

Compare com a primeira passada. A Trilho restaurou dois ambientes de três e respondeu "sim". A fabricante tinha segundo fator em um lugar e, segundo a acusação, declarou que o tinha no acesso de administração. É o mesmo arredondamento. A diferença está no que ele derrubou.

::: limite O que não se sabe
Lemos a imprensa do setor de seguros, e não o processo. O acordo encerrou o caso sem que um juiz decidisse se houve intenção. A empresa não respondeu ao pedido de comentário da reportagem. É possível que quem preencheu acreditasse na resposta, ou lesse a pergunta de outro jeito.
:::

A última frase do quadro é a que mais ensina. Se a pessoa **acreditava**, então faltou alguém perguntar "em quais sistemas?". Boa-fé não refaz a cobertura.

## A nota era 104, passou a ser −142, e ninguém corrigiu
A MORSECORP, de Massachusetts, prestava serviços ao Exército e à Força Aérea dos Estados Unidos. Os contratos exigiam uma lista de controles de segurança, e a empresa calculava a própria nota. A escala vai de −203 a 110. Os fatos abaixo foram reconhecidos por ela no acordo com o Departamento de Justiça [@doj2025morse].

| Quando | O que aconteceu |
|---|---|
| Janeiro de 2021 | A empresa informa a nota **104** |
| Julho de 2022 | Uma consultoria contratada avisa que a nota é **−142** |
| Março de 2023 | Chega uma intimação do governo |
| Junho de 2023 | A nota é corrigida no sistema oficial |
| Março de 2025 | Acordo de 4,6 milhões de dólares |

```svg alt="Gráfico com uma linha alta em 104 de janeiro de 2021 a junho de 2023 e outra, baixa, em menos 142, que começa em julho de 2022" legenda="A linha de cima é o que o governo via. A de baixo é o que a empresa já sabia. O problema maior está na largura do trecho em que as duas convivem."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A nota declarada e a nota medida</text><path d="M56 46V238H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="57.0" font-size="15" fill="#a9b7c6" text-anchor="end">110</text><text x="50" y="120.3" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="50" y="237.0" font-size="15" fill="#a9b7c6" text-anchor="end">−203</text><path d="M56 115.3H384" stroke="#2a3139" stroke-width="2"/><path d="M76.0 55.5H356.0" stroke="#fb8b8b" stroke-width="4"/><path d="M249.8 196.9H356.0" stroke="#34d399" stroke-width="4" stroke-dasharray="7 5"/><path d="M249.8 55.5V196.9" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><text x="162.9" y="79.5" font-size="15" fill="#fb8b8b" text-anchor="middle">declarada: 104</text><text x="241.8" y="201.9" font-size="15" fill="#34d399" text-anchor="end">medida: −142</text><text x="302.9" y="126.8" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">11 meses</text><text x="302.9" y="146.8" font-size="15" fill="#facc15" text-anchor="middle">sem corrigir</text><text x="70.0" y="260" font-size="15" fill="#e6edf3" text-anchor="start">jan 2021</text><text x="249.8" y="260" font-size="15" fill="#e6edf3" text-anchor="middle">jul 2022</text><text x="362.0" y="260" font-size="15" fill="#e6edf3" text-anchor="end">jun 2023</text><text x="200" y="296" font-size="15" fill="#a9b7c6" text-anchor="middle">A escala vai de −203 a 110</text></svg>
```

A distância de 246 pontos chama a atenção. A lição para esta aula está no intervalo de **onze meses** entre a segunda e a quarta linha. Uma nota errada em 2021 pode ser engano. Em julho de 2022, a empresa passou a saber. A resposta antiga continuou no ar, e cada mês mudou a natureza dela.

O caso começou com uma denúncia de dentro, em uma lei que permite a quem denuncia receber parte do valor. Isso acrescenta uma razão prática às outras. Alguém na equipe sempre sabe. Uma cultura em que a pessoa consegue dizer "essa resposta está errada" e ver a correção sair protege a empresa melhor que qualquer revisão jurídica.

## A inspetoria foi conferir, e ninguém tinha conferido antes
Um caso pode ser azar. Em 2019, a inspetoria do Departamento de Defesa americano examinou como fornecedores protegiam informação do governo em sistemas próprios. O contrato os obrigava a seguir uma lista de controles. A inspetoria concluiu que não a seguiam de modo consistente: faltava segundo fator, havia senha fraca, falha conhecida sem correção e incidente sem registro [@fcw2019].

O achado mais útil está do outro lado do balcão. O departamento **não sabia** quanta informação sua estava com fornecedores nem conseguia dizer se eles a protegiam [@fcw2019]. A obrigação existia, a declaração existia, e faltava alguém com a tarefa de olhar. A autodeclaração sem conferência deixou os dois lados confortáveis por anos. Lemos a reportagem sobre o relatório, e não o relatório; ela não informa quantas empresas foram visitadas.

## O Brasil pediu a prova junto, e as respostas se contradisseram
O Tribunal de Contas da União fez, entre 2020 e 2021, algo muito próximo do questionário do Banco Alameda. Perguntou a organizações públicas federais sobre cópias de segurança, com um formulário na internet, e pediu anexos para as respostas principais. Das 422 procuradas, 410 responderam [@tcunoticia2021]. Olhe o que acontece com cada "sim" quando a pergunta seguinte chega.

| A pergunta | O que responderam |
|---|---|
| Vocês têm política de cópias? | 202 de 410 têm documento. Destas, 98 **não o aprovaram** formalmente [@tcunoticia2021] |
| Vocês testam a restauração? | 194 de 410 dizem que sim. Destas, 116 **não documentam** o teste [@tcubackup2021, p. 17] |
| Com que frequência testam a volta da base principal? | Das 176 que tinham dito testar, 11 respondem aqui que **não testam** [@tcubackup2021, p. 16] |

A terceira linha é um achado precioso. As mesmas pessoas, no mesmo formulário, algumas perguntas depois. Ninguém precisou visitar nada para encontrar as onze: a segunda pergunta pedia um número, e o "sim" não resistiu a ele.

O relatório é franco sobre os próprios limites. Não houve visita, a resposta é de quem respondeu, e pedir anexo reduz o risco de resposta irreal sem eliminá-lo. Quando os auditores acharam incongruências, as respostas foram mantidas como vieram [@tcubackup2021, p. 2 e 4]. Um formulário com anexo é melhor que um sem anexo, e continua sendo um formulário.

Duas técnicas saem daí para quem responde. Antes de escrever "sim", faça a si a pergunta seguinte: **com que frequência, quando foi a última, onde está o registro?** E leia o formulário inteiro procurando perguntas que falam do mesmo controle. O cliente vai compará-las.

## O certificado também pode dizer mais do que viu
Se a palavra do fornecedor é fraca, um certificado resolve? Rahaman, Wang e Yao montaram uma loja virtual com 35 falhas plantadas e contrataram seis serviços que verificam sites para o padrão do setor de cartões. Corrigiam só o que o serviço mandava corrigir e pediam o certificado. Os seis certificaram servidores que ainda tinham falhas graves. Depois, a equipe examinou 1.203 lojas reais, e 86% tinham ao menos uma violação que deveria reprová-las [@rahaman2019, p. 1-2 da versão de 2020].

Os autores tocam na causa: um verificador que vive de clientes aprovados tem motivo para ser gentil. E apontam a saída: esse mercado tem um conselho central, que poderia apertar o controle dos verificadores [@rahaman2019, p. 12 da versão de 2020]. O estudo cobre seis serviços de uma varredura automática, de um setor. Não vale para uma auditoria com gente dentro da empresa. Quem paga a auditoria e o que isso muda é assunto de [aula:duedil].

Há um segundo problema, mais discreto. Rock Stevens e colegas leram três padrões de conformidade americanos linha por linha e perguntaram: se uma empresa cumprir isto **ao pé da letra**, que riscos continuam? Encontraram 148 pontos. Especialistas examinaram 49 deles, confirmaram 36, acharam 10 plausíveis e rejeitaram 3 [@stevens2020, p. 1-2]. Entre as causas estão prazos mal definidos e frases sem sujeito, que não dizem quem deve fazer. Uma equipe treinada para preparar a visita dos auditores passou cerca de quatro meses nisso [@stevens2020, p. 7].

Para quem responde, a consequência é direta. "Cumprimos o padrão X" é uma afirmação sobre o padrão. O cliente ouve uma afirmação sobre segurança. Quando você souber de um risco que o padrão não cobre, a frase honesta tem as duas metades.

## Adotar para mostrar enfraquece o que se compra para proteger
Por que uma organização teria um controle só no papel? A sociologia das organizações tem uma resposta antiga: práticas são adotadas também para parecer legítimo diante de quem observa. Corey Angst, Emily Block, John D'Arcy e Ken Kelley levaram essa ideia aos vazamentos de dados. Juntaram mais de 5.000 hospitais americanos e 938 vazamentos, de 2005 a 2013, e separaram dois grupos: os que tendiam a adotar tecnologia de modo **simbólico** e os que a integravam ao trabalho [@angst2017, p. 893].

O resultado contrariou a expectativa dos próprios autores. Usar mais segurança não reduzia, sozinho, os vazamentos. No grupo simbólico, o investimento rendia menos. Onde a segurança entrava na rotina, os vazamentos caíam, e só depois de um tempo [@angst2017, p. 893].

Cuidado com o alcance. O grupo "simbólico" foi inferido a partir de características como idade, porte e tipo de hospital, e não observado por dentro. Os dados são de hospitais e de vazamentos conhecidos. Para esta aula, fica uma pergunta de boa qualidade sobre cada "sim": **alguém mudou o jeito de trabalhar por causa deste controle, ou ele só existe quando perguntam?**

## Passar na prova e continuar passando são coisas diferentes
A Verizon publica há anos dados de avaliações do padrão de cartões. O número interessante é o da verificação **no meio do período**, feita antes da validação anual formal. Em 2019, 27,9% das organizações mantinham todos os controles. Em 2020, 43,4%. Quase todas já tinham passado em uma validação anterior [@verizon2022, p. 82].

Ou seja, em 2020, mais da metade das que um dia mereceram o papel não o mereceria no dia da visita de meio de ano. Foram 98 de 173 avaliações, e o relatório avisa que a amostra não representa todas as empresas [@verizon2022, p. 143-144]. A Verizon vende esse tipo de serviço. O desvio, porém, costuma ser pequeno: em média, 4% dos controles estavam fora do lugar em 2020 [@verizon2022, p. 143].

Esse é o melhor argumento que encontramos para a coluna da validade. A prova não fica falsa por má-fé. Ela fica falsa porque a empresa continua funcionando.

## Mas exigir prova melhora alguma coisa?
Depois de tantos fracassos, o leitor pode concluir que declarações e selos são teatro. O melhor contraexemplo que encontramos vem do Reino Unido, e é um selo **barato**, em boa parte baseado em autoavaliação conferida.

O Cyber Essentials cobra cinco grupos de controles técnicos. José Such e colegas avaliaram os controles e concluíram que funcionam bem contra ataques remotos feitos com ferramentas comuns [@such2019]. Lemos o resumo. Na avaliação encomendada pelo governo, aparece um dado de seguros: 80% menos pedidos de indenização entre organizações com o selo, comparadas a outras com a mesma apólice e sem ele [@cyberessentials2024].

O dado não prova que o selo causou a diferença. Quem busca um selo pode já ser mais cuidadoso, e o próprio relatório discute como é difícil separar as causas [@cyberessentials2024]. As duas leituras são compatíveis com uma conclusão menor: um conjunto **curto** de controles, com pergunta específica e resposta conferida, faz mais que mil perguntas sem leitor.

E alivia quem responde? Um pouco. Usuários do selo estimaram gastar 264 minutos, em média, para avaliar um fornecedor sem ele, e 58 minutos a menos quando o fornecedor o tinha [@cyberessentials2024]. São estimativas de memória, e o relatório pede cautela. Repare que a maior parte do trabalho continua.

## Quanto mais específica a frase, mais ela obriga
Depois do ataque de 2020 à SolarWinds, a comissão de valores dos Estados Unidos processou a empresa e o responsável pela segurança dela, por declarações sobre práticas de segurança. Em julho de 2024, um juiz federal rejeitou a maior parte da ação, inclusive tudo o que tratava dos comunicados feitos depois do ataque.

Uma parte ficou de pé, e é a que interessa aqui: a **declaração de segurança** que a empresa mantinha no site desde 2017. O juiz escreveu que a acusação descrevia de modo plausível falsidades repetidas sobre a qualidade dos controles de acesso, e que elas eram relevantes para uma empresa que vende a clientes para quem segurança é essencial [@techtarget2024]. Ele avaliava se o processo podia continuar, e não se a acusação era verdadeira. Em novembro de 2025, a comissão desistiu do que restava [@register2025]. Ninguém provou nada em julgamento.

A página de segurança de uma empresa é um questionário respondido para todos ao mesmo tempo. Ela costuma ser escrita uma vez, por quem cuida da imagem, e raramente entra na lista de documentos a conferir. Ponha a sua lá.

Uma leitura cínica do caso seria escrever sempre de modo vago. O custo aparece do outro lado, porque a resposta vaga não serve a quem precisa decidir. O caminho desta aula é outro: específico **e** com data, escopo e exceção. "As 14 contas de administração, em 1º de dezembro" obriga muito menos do que "exigimos segundo fator", e informa muito mais.

## O que a lei brasileira diz sobre prometer o que não existe
A leitura abaixo é de 29 de dezembro de 2026, para estudo. Não é orientação jurídica. Antes de assinar, corrigir ou contestar uma resposta, fale com uma advogada ou um advogado.

| Texto | O que diz | O que isso lembra a quem responde |
|---|---|---|
| Código Civil, art. 422 | As partes devem agir com probidade e boa-fé na conclusão e na execução do contrato [@codigocivil2002, art. 422] | O dever não acaba na assinatura |
| Código Civil, art. 147 | O silêncio intencional sobre fato que a outra parte ignora é omissão dolosa, se provado que sem ela o negócio não se faria [@codigocivil2002, art. 147] | Calar de propósito sobre o ensaio que falhou tem nome |
| Código Civil, art. 113 | Negócios se interpretam conforme a boa-fé e os usos; conta o comportamento das partes depois de fechar [@codigocivil2002, art. 113] | "Sim" será lido no sentido que o cliente podia entender |
| Lei de Licitações, art. 155, VIII | Prestar declaração falsa na licitação ou na execução do contrato é infração do contratado [@lei14133, art. 155] | Vale para quem vende ao governo, também durante a execução |

O formulário vira obrigação quando o contrato o cita, e muitos citam: "as respostas do fornecedor integram este instrumento". Procure essa frase antes de responder, e não depois. O que ela faz e como negociá-la está em [aula:clausulas].

## Uma máquina que responde rápido também arredonda
Ferramentas de inteligência artificial prometem preencher o questionário em minutos, a partir das respostas antigas. O risco é óbvio para quem chegou até aqui: elas aprendem com o "sim" de 2025, que não tem data.

Um estudo de 2026 testou algo próximo. A equipe de Allison Wilson construiu um sistema que lê as provas de uma organização e diz se um controle está atendido. Testou em quatro organizações simuladas e 14 controles, com auditores avaliando. A nota para a precisão dos fatos foi 3,75 em 5. A nota para "a prova apresentada sustenta o resultado" foi 3,20. Os próprios autores apontam rótulos **permissivos demais** e um caso em que o sistema leu parte de uma planilha de equipamentos e concluiu sobre o todo [@wilson2026, p. 6]. A correção humana foi, muitas vezes, no sentido de apertar.

Parte da nota baixa vem de provas incompletas de propósito, como o texto avisa. O padrão dos erros é familiar mesmo assim: generalizar da parte para o todo e arredondar para cima. A máquina erra como a pessoa apressada, e mais depressa. O uso que se sustenta: ela acha na biblioteca o controle que a pergunta pede e rascunha a frase. Quem confere escopo, data e ligação é a dona. E prova que contém falha aberta não entra em ferramenta de terceiros sem que alguém autorize.

## Quem paga a conta do formulário
O questionário transfere trabalho e risco para baixo. A empresa grande manda; a pequena responde. Kwong e Pearlson registram que os grandes padrões não foram feitos para pequenas e médias empresas, e que é justamente nelas que as ferramentas pensadas para corporações falham [@kwong2023, p. 1]. O modelo da associação brasileira do mercado de capitais mostra uma medida melhor: vinte perguntas, com um "em desenvolvimento" entre as opções de uma delas, e o pedido do **registro do último teste** de restauração [@anbima, p. 13-16].

Dentro da empresa que responde, o peso também não se espalha por igual. Ele cai em quem conhece o sistema, no fim do dia, sem que alguém tire outra tarefa da lista. E quem assina carrega o risco pessoal: no processo da SolarWinds, o responsável pela segurança foi acusado junto com a empresa, e a comissão só desistiu dois anos depois. Pedir a uma pessoa que assine o que ela não pode verificar, com prazo que não deixa verificar, é uma injustiça antes de ser um risco.

Se você é quem **manda** questionários, três gestos custam pouco. Corte as perguntas cuja resposta nunca mudou uma decisão sua. Aceite o documento que a empresa já preparou para outro cliente. E leia o "em parte" como sinal de cuidado, dizendo isso em voz alta, porque a próxima empresa vai ouvir falar.

# agora
## Exercícios, da frase ao caso de banca

::: exercicio 1. Conserte quatro respostas
Todas são fictícias. Diga o defeito de cada uma e reescreva.

(a) "Utilizamos criptografia de nível militar em todos os nossos sistemas."
(b) "Backup: sim (diário)." A pergunta era: "Vocês conseguem se recuperar da perda total de um ambiente?"
(c) "Certificados ISO 27001." O serviço contratado roda em uma empresa comprada no mês passado.
(d) "Revisão de acessos: sim." Prova: uma planilha de 11 meses atrás. A política da empresa manda revisar a cada três.
:::

::: solucao
(a) Não pode ser falsa e não diz onde. "O banco de produção e as cópias são cifrados. As planilhas exportadas pelo atendimento não são. Prova: relatório de configuração de 3 de dezembro."

(b) Responde a outra pergunta. Fazer cópia não é conseguir voltar. "Fazemos cópia diária. A volta completa foi testada em um ambiente, em agosto, e levou cinco horas. Os outros dois ainda não foram testados; ensaio em 20 de janeiro."

(c) Escopo. "Temos certificado para o serviço A. O serviço que vocês vão usar veio de uma empresa adquirida em novembro e **está fora** dele. Para esse serviço, mostramos hoje os controles 1, 2 e 3."

(d) A prova contradiz a afirmação. Se a política diz três meses e a última revisão tem onze, a prova mostra que o controle **falhou** três vezes. "A política pede revisão trimestral. A última foi em janeiro. Fazemos a próxima até o dia 15." Mandar a planilha sem comentário seria deixar o cliente descobrir sozinho.
:::

::: exercicio 2. O tamanho da amostra
Uma empresa tem 60 servidores. Alguém verificou 12, sorteados, e todos estavam atualizados. (a) Se 6 estivessem desatualizados, qual a chance de os 12 sorteados escaparem de todos? (b) Escreva a frase honesta para o formulário. (c) O que você proporia no lugar da amostra?
:::

::: solucao
(a) $\binom{54}{12} / \binom{60}{12} \approx 24{,}5\%$. Uma em cada quatro vezes, a amostra pareceria perfeita com 10% dos servidores desatualizados.

(b) "Verificamos 12 de 60 servidores, sorteados em 5 de dezembro. Os 12 estavam atualizados." Quem lê tira a própria conclusão.

(c) Uma listagem dos 60, gerada pelo sistema que os administra. Se existir um servidor que esse sistema não enxerga, ele é o mais importante da lista, e vale procurá-lo por outro caminho, como a conta da nuvem.
:::

::: exercicio 3. O prazo ótimo muda para que lado?
Use o teorema do prazo. Sem refazer a conta toda, diga para que lado vai o prazo ótimo e por quê, se: (a) a prova passa a custar um quarto, porque foi automatizada; (b) o sistema passa a mudar duas vezes mais; (c) o dano por dia dobra. Depois mostre, pela regra de bolso, o tamanho de cada mudança.
:::

::: solucao
A condição é $h(u) = \frac{c}{Lm}$, com $h$ crescente e $T = u\,m$.

(a) O lado direito cai, então $u$ cai e o prazo **encurta**. Pela regra $T \approx \sqrt{2cm/L}$, um quarto do custo dá metade do prazo. Automatizar não serve só para gastar menos: serve para conferir mais.

(b) Aqui $m$ cai à metade. A regra de bolso diz que o prazo se divide por $\sqrt{2} \approx 1{,}4$. O lado direito, porém, **dobra**. Se ele passar de 1, deixa de existir prazo ótimo, e o calendário perde o sentido. É o caso do desenho da rede.

(c) O lado direito cai à metade, e o prazo se divide por cerca de 1,4.

Os efeitos de (b) e (c) sobre a regra de bolso são iguais e sobre a condição de existência são opostos: mais dano justifica conferir; mais mudança pode tornar inútil conferir por calendário.
:::

::: exercicio 4. Duas respostas para a mesma cópia
A primeira passada contou que dois clientes da Trilho receberam prazos diferentes para a mesma cópia de segurança. O cliente A recebeu "volta em 4 horas". O cliente B, "volta em 24 horas". O ensaio de 2025 levou 9 horas em dois ambientes. O que cada cliente precisa saber, e o que você faz primeiro?
:::

::: solucao
Primeiro, descubra se as frases são sobre a mesma coisa. "Quatro horas" pode ser a meta e "24 horas", o compromisso do contrato. Se for isso, as duas podem ser verdadeiras com nomes diferentes, e o erro foi não dizer qual era qual.

Se as duas falam do que a empresa **consegue**, a de A é falsa: o único fato é 9 horas, com o banco antigo. A recebeu a informação errada na direção perigosa e deve ser avisado, com o fato e a data do próximo ensaio. B recebeu uma promessa que o fato não contradiz.

Depois, uma frase só na biblioteca: "Medido: 9 horas, dois ambientes, outubro de 2025, banco anterior. Meta: 4 horas. Compromisso em contrato: 24 horas." Três números com três nomes acabam com a contradição. O que é meta e o que é compromisso está em [aula:sla].
:::

## Caso de qualificação: a véspera do contrato que salvava o ano
A Marola é fictícia, e os números são inventados. Ela tem 35 pessoas e vende um sistema de agendamento de exames. Um hospital regional quer contratá-la por três anos. O contrato vale 40% da receita atual. O questionário tem 160 perguntas e vence amanhã, às 18h. A resposta fará parte do contrato. A situação às 14h de hoje:

1. 118 respostas têm prova dentro do prazo.
2. 21 têm prova vencida; em nove delas o sistema mudou depois.
3. 12 são "não", com alguma compensação.
4. 6 ninguém sabe responder. Uma delas: "dados de pacientes aparecem em registros de erro?"
5. A pergunta 88: "Houve incidente com dado pessoal nos últimos 24 meses?" Em junho, um arquivo com 40 agendamentos ficou acessível por engano durante dois dias. Os registros não mostram acesso. O caso foi tratado e documentado, sem comunicação a ninguém.
6. A pergunta 131: "O teste de invasão anual foi feito por empresa independente?" Foi feito pela irmã de uma sócia, que tem uma empresa do ramo.
7. A diretora comercial propõe marcar "sim" nas 21 vencidas, "porque já foi verdade", e resolver depois. Um concorrente respondeu 160 "sim".
8. A pessoa que cuida da segurança trabalha sozinha e está de férias até segunda. Deixou o telefone.

::: exercicio 5. O que você entrega amanhã às 18h?
Em até uma página: o que vai em cada grupo, o que dizer nas perguntas 88 e 131, o que faz com as seis sem resposta, se liga ou não para quem está de férias, e que mensagem acompanha o envio. Diga que fato novo mudaria a sua posição.
:::

::: solucao Solução comentada
**Antes de escrever, uma ligação.** Para o hospital: "vocês aceitam respostas parciais com data? O prazo é para o formulário inteiro?". Custa cinco minutos e pode mudar todo o resto. Quase ninguém a faz.

**As 118.** Vão com prova listada, e não anexada. Sorteie dez e confira se a ligação se sustenta. Se três caírem, as outras 108 deixam de ser confiáveis, e a mensagem precisa dizer isso.

**As 21.** Separe. Nas nove em que o sistema mudou, a resposta é "em parte" ou "em nova verificação", com data. Nas outras 12, se alguém que conhece o sistema declara por escrito que nada mudou, vai "sim, verificado em tal data; renovação em tal data". A proposta da diretora comercial põe no contrato 21 frases sem sustentação, nove delas provavelmente falsas.

**As 12.** Vão como "não", com a compensação. Marque quais viram "sim" e quais nunca virão.

**As seis.** "Não sabemos; resposta até o dia 15." Menos uma. A dos registros de erro trata de dado de saúde e se verifica hoje mesmo, com uma busca feita por alguém da equipe técnica. Se aparecerem dados, a empresa acaba de achar um problema que importa mais que o contrato.

**A pergunta 88.** A resposta é **sim**, com quatro linhas: o que houve, quantos registros, o que os registros mostram e não mostram, o que mudou. "Não houve acesso" é mais forte que o fato; o fato é "não encontramos acesso nos registros". Antes de enviar, alguém com formação jurídica olha o caso de junho. A decisão de não comunicar pode ter sido certa ou errada, e responder ao hospital sem revê-la seria criar uma segunda versão da história. O dever de comunicar incidentes está em [aula:mapanormas].

**A pergunta 131.** Depende do sentido de "independente". Diga o vínculo: "feito por empresa externa; uma das donas é parente de uma sócia nossa. Podemos contratar outra para o próximo, em março". Quem descobre um parentesco sozinho passa a duvidar das outras 159.

**A pessoa de férias.** Uma mensagem, com uma pergunta, e o direito explícito de não responder. A empresa que depende dela para isso tem um problema de desenho, e as férias não são o lugar de resolvê-lo.

**A mensagem.** "Respondemos às 160. Em 118, há prova em dia. Em 12, a resposta é não, com o que fazemos no lugar. As demais têm data. Chamamos a atenção para as de número 88 e 131. Se alguma destas for indispensável para assinar, preferimos saber agora."

**Outra resposta defensável.** Pedir dez dias de prazo e entregar tudo de uma vez. Perde pontos se o hospital tiver edital com data fixa; ganha se as seis perguntas sem resposta forem centrais.

**Resposta fraca.** Mandar tudo como "sim" e confiar no conserto. Ou recusar o contrato por pureza, sem perguntar o que era indispensável.

**O que mudaria a posição.** Dados de pacientes nos registros de erro: suspende o envio daquela resposta e abre um incidente. O hospital dizer que "em parte" elimina: a decisão passa a ser da direção, por escrito, e não de quem preenche.

**Critérios de correção (10 pontos).** Separa as nove das 12 (2). Responde "sim" na 88 com fato e limite do fato, e manda rever a decisão antiga (2). Declara o vínculo na 131 (1). Trata a pergunta dos registros como urgente (1,5). Pergunta ao hospital antes de decidir (1). Testa uma amostra das 118 (1). Trata as férias com respeito (0,5). Escreve uma mensagem que facilita a decisão do outro lado (1).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Pedir data e escopo ao lado de cada resposta muda o que as empresas declaram?

**Método.** Uma organização compradora sorteia seus próximos 80 fornecedores entre dois formulários com as mesmas 30 perguntas. No primeiro, sim ou não. No segundo, as sete respostas desta aula, com campo de data. Depois, a equipe confere cinco itens verificáveis em todos, com permissão.

**Medidas.** Proporção de "sim"; proporção de "sim" que a conferência desmente; tempo de resposta; desistências, por porte da empresa.

**Análise.** Compare por sorteio, com quem desistiu incluído. A medida principal é a segunda, definida antes de começar. Com 40 empresas e cinco itens em cada grupo, os itens da mesma empresa não são independentes; a análise precisa tratar a empresa como unidade.

**Ameaças à validade.** Quem sabe que será conferido responde melhor nos dois grupos, o que encolhe a diferença. Cinco itens fáceis de conferir não representam os outros 25. E a compradora pode, sem querer, tratar pior quem admite faltas.

**Cuidados.** Ninguém perde contrato por causa do estudo, isso é dito por escrito, e as falhas encontradas vão só para a empresa que as tem.

# lembrar
## O que está em disputa
**Exigir a declaração ajuda ou atrapalha?** Os Estados Unidos deram as duas respostas em poucos anos. Uma regra obrigava quem vende programas ao governo a assinar uma declaração padrão sobre práticas de desenvolvimento seguro. Em janeiro de 2026, o órgão de orçamento a revogou, dizendo que ela impunha processos não provados e pesados e punha a conformidade acima do investimento em segurança. Cada agência passou a definir o que pede, conforme o risco, e o formulário antigo virou opcional [@omb2605, p. 1].

A favor da revogação, há tudo o que você leu sobre formulários que ninguém confere. Contra ela, há um argumento simples: uma declaração assinada cria alguém que responde. O caso MORSECORP só foi possível porque havia uma nota escrita, com data. Sem nenhum documento, quem compra perde até a chance de se queixar. O memorando não cita estudo para nenhum dos lados, e não encontramos, nesta busca, um que comparasse os dois períodos.

**Prova contínua substitui a data?** A ideia é atraente: o cliente acompanha o controle em tempo real, e ninguém mais escreve "vale 90 dias". O trabalho de Campina Grande mostra até onde isso chega hoje: cobre bem o que uma ferramenta verifica e mal o que depende de decisão e processo [@silva2024, p. 105]. Um painel verde sobre o que é cômodo medir pode esconder o resto com mais eficiência que um formulário.

**Dar um número à confiança?** Profissionais que escrevem casos de garantia desconfiam. Dos 19 entrevistados por Diemert e colegas, 13 tinham opinião negativa sobre métodos quantitativos, e só dois os usaram em um sistema real [@diemert2024, p. 16-17]. Um deles resumiu que um número sem base na realidade é pior que número nenhum. A conta do prazo ótimo, nesta aula, merece a mesma desconfiança: serve para comparar e perguntar.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| Que parte dos "sim" de um questionário de segurança é falsa? | Conferir uma amostra de itens com permissão, por uma equipe independente, em empresas sorteadas | Quem aceita ser conferido é quem está melhor |
| Admitir uma falta custa contratos? | Experimento com compradores reais avaliando fichas fictícias iguais, com e sem "em parte" | Ficha fictícia não tem prazo nem chefe |
| Quantos itens uma amostra de provas precisa ter? | Aplicar várias regras de amostragem a populações conhecidas e comparar o que escapa | Falhas agrupadas, que a teoria simples ignora |
| Uma ferramenta de IA arredonda mais que uma pessoa? | As mesmas provas, com falhas plantadas, para pessoas e máquinas, avaliadas às cegas | Provas inventadas são mais limpas que as reais |
| Em quanto tempo cada tipo de prova deixa de valer? | Acompanhar controles automatizados por dois anos e registrar cada quebra | Só dá para acompanhar o que já é automatizado |

Therrien e Hastings tratam a terceira como lacuna do método de avaliação que estudaram [@therrien2026, p. 5]. Wilson e colegas dizem que não existe base pública para medir a quarta em auditorias de tecnologia [@wilson2026, p. 1]. As outras três foram formuladas pela aula, a partir dos limites das obras lidas.

## O que mudaria esta aula
- Um estudo que conferisse respostas em centenas de empresas e achasse poucas falsas enfraqueceria a desconfiança que atravessa o texto.
- Se compradores premiassem o "em parte" de forma consistente, o conselho de admitir a falta deixaria de ser arriscado. Se punissem sempre, precisaria vir com um plano para sobreviver à punição.
- As leis citadas foram lidas em 29 de dezembro de 2026. Confira a redação antes de usar.

## Perguntas para a segunda-feira
1. Quais respostas nossas que já estão com clientes deixaram de ser verdade?
2. Que controle tem prova, e que prova tem data?
3. O que mudou no sistema desde então, e quem registra isso?
4. Se o cliente pedir para ver hoje, quem mostra, em que tela?
5. Que "sim" nosso vale só para uma parte?
6. Quem pode dizer "essa resposta não sai", e já disse alguma vez?
7. Que promessa feita em formulário não está na agenda de ninguém?

**Quando fazer menos.** Um cliente pequeno, um serviço sem dado de pessoas, dez perguntas por ano: responda à mão, com data, e guarde uma cópia. A biblioteca se paga quando a mesma pergunta volta pela terceira vez. O que nunca se dispensa é o escopo. "Sim, para isto" cabe em qualquer formulário.
