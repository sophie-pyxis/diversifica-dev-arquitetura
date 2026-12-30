# ideia
## Uma referência serve a uma classe de sistemas, e você tem um
A primeira passada disse que o modelo do fornecedor é uma lista de conferência. Agora vale saber por que ele só pode ser isso, mesmo quando é muito bom.

A definição mais usada na pesquisa é de Samuil Angelov e colegas: uma arquitetura genérica, feita para uma **classe** de sistemas, que serve de base para desenhar as arquiteturas concretas dessa classe [@ataei2026, p. 3]. A palavra que decide é "classe". Quem escreve uma referência não sabe quantos pedidos o seu banco recebe, quem responde à auditoria nem que a Rita sai de férias em janeiro. E não pode saber: se soubesse, teria escrito a sua arquitetura, e ela serviria para mais ninguém.

Angelov, Jos Trienekens e Paul Grefen tiraram daí quatro diferenças em relação a uma arquitetura concreta [@angelov2008, p. 5-6]. Ela é genérica. Não tem um grupo claro de pessoas interessadas. Fica em um nível alto de abstração. E precisa de qualidades que uma arquitetura concreta não precisa ter, como a de ser aplicável em contextos diferentes. Os mesmos autores lembram que há quem recuse a palavra "arquitetura" para isso, e fale em conceitos úteis que captam pedaços de uma.

```svg alt="Três degraus ligados por setas: modelo de referência, para muitos sistemas; arquitetura de referência, para uma classe de sistemas; a sua arquitetura, para um problema" legenda="Cada seta é uma rodada de escolhas. A primeira foi feita por outra pessoa. A segunda é a única que você pode defender em uma reunião."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="14" y="14" width="248" height="62" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="138" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Modelo de referência</text><text x="138" y="62" font-size="15" text-anchor="middle" fill="#b9c5d2">as funções e o fluxo</text><text x="276" y="41" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">muitos</text><text x="276" y="62" font-size="15" text-anchor="start" fill="#b9c5d2">sistemas</text><path d="M138 76V98" stroke="#a9bdd3" stroke-width="2.5"/><path d="M138 108l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="108" width="248" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="134" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Arquitetura de referência</text><text x="138" y="156" font-size="15" text-anchor="middle" fill="#b9c5d2">peças, ligações, padrões</text><text x="276" y="135" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">uma classe</text><text x="276" y="156" font-size="15" text-anchor="start" fill="#b9c5d2">de sistemas</text><path d="M138 170V192" stroke="#a9bdd3" stroke-width="2.5"/><path d="M138 202l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="202" width="248" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="138" y="228" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A sua arquitetura</text><text x="138" y="250" font-size="15" text-anchor="middle" fill="#b9c5d2">com dono, custo e data</text><text x="276" y="229" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">um</text><text x="276" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">problema</text><text x="154" y="93" font-size="15" text-anchor="start" fill="#b9c5d2">escolhas de alguém</text><text x="154" y="187" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">as suas escolhas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M138 170V202"/></circle></svg>
```

O vocabulário confunde até quem trabalha com ele. Em um levantamento de 2014, 34% das pessoas disseram não haver um entendimento comum do termo, e algumas deram o TOGAF ou o ITIL como exemplo de arquitetura de referência [@ataei2026, p. 12]. A tabela separa os vizinhos.

| O que é | Serve para | Diz que tecnologia usar? | Exemplo no banco |
|---|---|---|---|
| Modelo de referência | Dividir um assunto em funções e mostrar o fluxo entre elas | Não | "Coletar, guardar, preparar, consultar" |
| Arquitetura de referência | Dar peças, ligações e padrões a uma classe de sistemas | Às vezes | O desenho de oito caixas do Gustavo |
| Padrão da casa | Fixar uma escolha para uma família de requisitos | Só a classe | "Aviso entre sistemas usa fila", de [aula:fased] |
| Método | Dizer em que ordem trabalhar | Não | O ciclo de [aula:togaf] |
| A arquitetura da empresa | Sustentar este negócio, com estas pessoas | Sim, com motivo | Seis funções, em volume pequeno |

As duas primeiras linhas vêm da literatura [@angelov2008, p. 3]. As outras são da aula.

## O próprio modelo diz o que não faz, e quase ninguém lê essa página
O exemplo público mais conhecido em dados é o volume 6 do conjunto sobre grandes volumes de dados publicado pelo NIST, o instituto de padrões dos Estados Unidos. Ele traz cinco papéis: quem **fornece** o dado, quem o **transforma** em resposta, quem oferece a **infraestrutura**, quem **consome** e quem **orquestra**, isto é, define os requisitos e confere se foram cumpridos. Em volta dos cinco, duas malhas: a de gestão e a de segurança com privacidade [@nist2019, p. 11-12].

O documento é honesto sobre os limites. Diz que não representa a arquitetura de nenhum sistema específico, que é uma ferramenta para descrever e discutir, e que não traz especificação detalhada para os sistemas de nenhuma organização, nem recomendação de integração entre produtos [@nist2019, p. 3]. Na folha de rosto há um aviso que surpreende: a série reúne perspectivas externas, e os relatórios **não representam posição oficial do NIST** [@nist2019, p. ii]. Quem escreve "aderente ao NIST" em uma proposta costuma não ter visto essa frase.

Compare agora os cinco papéis com as oito caixas do fornecedor.

| Papel ou malha do modelo público | Caixas do fornecedor | O que ficou de fora do desenho |
|---|---|---|
| Fornecer o dado | Nenhuma | O que a fonte promete entregar, quando e em que formato |
| Transformar | Coletar, preparar, consultar, treinar modelos | |
| Infraestrutura | Guardar, servir em tempo real | |
| Consumir | Nenhuma | Quem usa a resposta e o que faz com ela |
| Orquestrar | Nenhuma | Quem define a regra e confere se foi seguida |
| Malha de gestão | Operar | |
| Malha de segurança e privacidade | Controlar acesso | |

A correspondência é leitura da aula. O desenho do Gustavo cobre bem o que ele vende. As três linhas vazias são trabalho de gente: combinar com a fonte, ouvir quem usa, responder pela regra. Nenhuma delas aparece na fatura. Uma delas, como você vai ver, é justamente a que Rita pediu.

## Descrever o que existe ou convencer do que deveria existir
Duas referências com o mesmo desenho podem ter nascido de lugares opostos. Angelov e colegas chamam de **orientadas pela prática** as que resumem sistemas que já funcionam, e de **orientadas pela pesquisa** as que propõem o que ainda é difícil de construir. As primeiras descrevem o passado para prescrever o futuro. As segundas imaginam o futuro e, muitas vezes, nunca chegam a ser adotadas [@angelov2008, p. 4-5].

Há também dois objetivos: **facilitar** o desenho de quem começa, ou **padronizar** para que os sistemas conversem. Um mapeamento de três décadas, com 162 referências, encontrou facilitar como meta principal em cerca de 73,5% e padronizar em 26,5% [@ataei2026, p. 3 e 10-11]. A diferença muda a sua liberdade. Desviar de uma referência que facilita custa uma explicação. Desviar de uma que padroniza pode custar a conversa com o sistema vizinho.

E existe uma terceira origem, que a pesquisa trata pouco: a referência feita para vender. Ela não é falsa por isso. O fornecedor viu centenas de clientes e sabe onde eles tropeçam. Só convém ler o desenho com três perguntas:

1. Isto resume o que já funcionou, e em quantos lugares, ou propõe algo novo?
2. Isto quer me ajudar a desenhar, ou quer que eu fique compatível com alguém?
3. Quem escreveu ganha se eu usar mais caixas?

## O que o TOGAF mostra na porta, e o que ficou atrás dela
O TOGAF é do The Open Group, e os capítulos pedem cadastro. Não nos cadastramos. O que segue vem de duas páginas públicas, lidas em 30 de dezembro de 2026, e nenhum capítulo foi aberto.

A primeira é a da biblioteca. Ela arruma os documentos em quatro seções que vão do geral ao particular: os de base, os genéricos, os de um setor e os de uma organização [@togaflib]. É a mesma descida do desenho acima, aplicada a uma estante. Vale imitar: guarde o modelo público, a referência do fornecedor e o desenho do seu banco em prateleiras diferentes, com nomes diferentes. Quando ficam na mesma pasta, em um ano ninguém sabe qual deles manda.

A segunda é a de um modelo de referência para infraestrutura de informação integrada, que fazia parte do padrão. A página o apresenta como conteúdo **histórico**, baseado em versão anterior e ainda útil para compatibilidade com programas e máquinas antigos [@g179]. Uma referência tem idade. Quem adota sem anotar a versão perde a chance de saber quando ela envelheceu.

O que os capítulos dizem sobre escolher modelos de referência na fase de dados, esta aula não sabe e não inventa. O encaixe da escolha no ciclo está em [aula:fasec].

## Falta e imposição: os dois jeitos de não servir
A primeira passada tratou a adaptação como corte. Fica quem tem motivo, sai quem não tem. É metade do trabalho.

Diane Strong e Olga Volkoff acompanharam por três anos a implantação de um sistema de gestão pronto e estudaram os desajustes. Encontraram dois tipos em todos os seis domínios que analisaram. A **falta** é o que a organização precisa e o produto não traz. A **imposição** é o que o produto traz junto e obriga a organização a mudar [@strong2010]. Elas estudaram um sistema de gestão, e não uma arquitetura de dados. A transposição é da aula, e o par serve bem.

::: definicao Adaptar uma referência
Comparar o que ela traz com o que o problema pede e dar, a cada diferença, um destino e um motivo. São cinco destinos: **manter** o que encaixa; **adiar** o que ninguém pede ainda; **trocar** a peça por outra que cumpre o mesmo papel; **acrescentar** o que falta; e **recusar** o que faria mal.
:::

```svg alt="Dois retângulos que se cruzam. À esquerda, só na referência: tempo real e treinar modelos. No meio: coletar, guardar, preparar, consultar, acesso e operar. À direita, só no problema: guardar a regra e combinar com a fonte" legenda="A reunião costuma discutir a faixa da esquerda, porque ela tem preço. A faixa da direita não tem caixa no desenho, e por isso ninguém pergunta por ela."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">A referência traz</text><text x="386" y="28" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">O problema pede</text><rect x="14" y="42" width="250" height="170" rx="8" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="42" width="250" height="170" rx="8" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="75" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">tempo real</text><text x="75" y="110" font-size="15" text-anchor="middle" fill="#e6edf3">treinar</text><text x="75" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">modelos</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">coletar</text><text x="200" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">guardar</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">preparar</text><text x="200" y="145" font-size="15" text-anchor="middle" fill="#e6edf3">consultar</text><text x="200" y="170" font-size="15" text-anchor="middle" fill="#e6edf3">acesso</text><text x="200" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">operar</text><text x="325" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">guardar a</text><text x="325" y="106" font-size="15" text-anchor="middle" fill="#e6edf3">regra</text><text x="325" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">combinar</text><text x="325" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">com a fonte</text><text x="75" y="240" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">imposição</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">encaixe</text><text x="325" y="240" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">falta</text><text x="75" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">adiar</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">manter</text><text x="325" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">acrescentar</text><text x="200" y="302" font-size="15" text-anchor="middle" fill="#e6edf3">Quem só corta nunca olha para a direita.</text></svg>
```

A faixa da direita é a que faz projetos caírem. Volte ao pedido da Rita: "quero provar qual regra valia em cada decisão". A primeira passada respondeu com coletar, guardar e consultar. Refaça a pergunta com um pedido de verdade. Em março, a regra pedia renda mínima de 1.500. Em junho, baixou para 1.300. Em setembro, alguém pergunta por que Zilda foi recusada em abril. O banco coletou o pedido dela, guardou e consegue consultar. E a regra de abril? Se ela morava em uma linha de programa que foi trocada em junho, não está em lugar nenhum.

Falta uma nona função: **guardar cada versão da regra e ligar a decisão à versão que valeu**. Ela não estava no desenho do fornecedor. Também não estava na conta de seis funções da primeira passada, que agora fica corrigida: são seis do modelo e ao menos uma da casa.

## Vizinhas que cuidam de um pedaço
Quantas camadas o dado atravessa, e o que cada uma promete, está em [aula:medallion]. Quando vale ter mais de um tipo de banco, em [aula:poliglota]. O preço de depender de quem desenhou, em [aula:lockin]. Se a organização tem condição de dividir os dados por domínio, em [aula:mesh]. Pontuar opções sem se enganar, em [aula:matrizestilo]. E transformar cada diferença em pacote de trabalho é assunto de [aula:lacuna]. Aqui o assunto é o passo do meio: receber um desenho feito para muitos e sair com um que responde por este problema.

# imagine
## O molde sabe costurar, e não sabe quem vai vestir
**Onde acerta.** O molde carrega experiência que ninguém precisa repetir. Quem o desenhou já errou a cava, a folga e a ordem das costuras. E ele lembra você do que não se vê na foto, como a costura lateral.

**Onde engana.** Um molde vem com tamanhos impressos, 38, 40, 42. Uma arquitetura de referência quase nunca traz o tamanho. Ela não avisa "para quem recebe mais de um milhão de registros por dia". Você descobre que era um casaco de neve quando já cortou o tecido.

**O que esconde.** Às vezes quem desenha o molde vende o tecido. Isso não estraga o molde. Explica por que a capa tem três camadas.

E a história da primeira passada só falou em deixar peças de fora. Pense em quem veste. Se a pessoa usa cadeira de rodas, o casaco precisa ser mais curto atrás e mais comprido na frente, e **não existe peça para isso no molde**. Nenhum corte resolve. É preciso desenhar uma peça nova, e anotar que ela é sua, porque a próxima edição do molde também não vai trazê-la.

# preveja
## Quem adota espera mais do que diz ter recebido
Samuil Angelov e colegas perguntaram a profissionais o que buscavam ao usar uma arquitetura de referência e o que conseguiram. A pesquisa é de 2014, e os números que seguem vêm da revisão que a retoma [@ataei2026, p. 12-13].

```svg alt="Barras em pares. Desenhar mais depressa: 61 por cento buscava, 35 por cento disse obter. Sistemas que conversam: 55 e 37 por cento" legenda="Compare as duas barras de cada par. A diferença é de 26 pontos no primeiro e de 18 no segundo. São opiniões das pessoas, e não medidas do sistema."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="96" y="12" width="18" height="16" rx="3" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="120" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">buscava</text><rect x="220" y="12" width="18" height="16" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="244" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">disse obter</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Desenhar mais depressa</text><rect x="14" y="70" width="280.59999999999997" height="26" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="304.59999999999997" y="89" font-size="16" text-anchor="start" fill="#b9c5d2">61%</text><rect x="14" y="102" width="161.0" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="185.0" y="121" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">35%</text><text x="14" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Sistemas que conversam</text><rect x="14" y="168" width="252.99999999999997" height="26" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="277.0" y="187" font-size="16" text-anchor="start" fill="#b9c5d2">55%</text><rect x="14" y="200" width="170.2" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="194.2" y="219" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">37%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#b9c5d2">O que as pessoas declararam, em 2014.</text></svg>
```

A leitura fácil é "referência não funciona". Os dados não dizem isso. Mais de um terço das pessoas disse ter desenhado mais depressa. O que eles dizem é que a promessa, na boca de quem adota, corre na frente do resultado. E ninguém explicou ainda o porquê: a revisão de 2026 registra a diferença como uma lacuna em aberto, sem explicação bem estabelecida [@ataei2026, p. 12].

## "Clientes grandes compram o pacote inteiro"
A frase da quinta linha do caso funciona melhor do que deveria. Paul DiMaggio e Walter Powell propuseram uma explicação em 1983. Diante da incerteza, organizações copiam umas às outras. Ficam parecidas, ganham aparência de legítimas, e isso não aumenta necessariamente a eficiência delas [@dimaggio1983].

Repare no que a frase esconde. "Compram" não é "usam". "Clientes grandes" têm equipes grandes para operar o que compraram. E a lista de quem comprou não inclui quem desistiu. A pergunta que desmonta a frase sem brigar é curta: **"desses clientes, quantos usam as oito, e posso falar com um do meu tamanho?"**

Jacky Swan, Sue Newell e Maxine Robertson estudaram indústrias de quatro países europeus e concluíram que a "melhor prática" anunciada por quem vende era ilusória e podia atrapalhar. Na prática, as empresas reconfiguravam o sistema para o próprio contexto. A diferença entre o discurso e o uso vinha de interesses diferentes: quem vende ganha com a solução padrão, quem usa tem um problema só seu [@swan1999]. Lemos só o resumo, e o estudo trata de sistemas de produção dos anos 1990. A tensão que ele descreve é a da reunião com o Gustavo.

## Três palpites para anotar antes de seguir
1. A caixa "coletar" é uma das oito. Quantas decisões de arquitetura cabem dentro dela: uma, três ou oito?
2. Entre referências gerais de dados publicadas por pesquisadores, quantas em cada dez tratam de guardar a descrição dos dados: quase todas, metade ou menos da metade?
3. Duas empresas dizem "seguimos 75% do modelo". Elas têm arquiteturas parecidas?

As respostas 1 e 3 estão na próxima parte. A 2 está em "O que as referências gerais esquecem", na parte sobre o que dá errado.

# rodar
## A folha do banco, com a nona linha
Iara volta à sala com a tabela que saiu da reunião. Desta vez há uma coluna de destino e uma de motivo, e o motivo precisa citar uma pessoa ou uma obrigação. Preços da primeira passada, inventados, em milhares por mês.

| Função | Destino | Motivo | Preço |
|---|---|---|---|
| Coletar | Manter | Davi e Rita | 4 |
| Guardar | Manter | Davi e Rita | 2 |
| Preparar | Manter | Davi: horários em formatos diferentes | 6 |
| Consultar | Trocar: o banco relacional que a equipe já opera | Volume pequeno; ver a conta abaixo | 5, a rever |
| Servir em tempo real | Adiar | Ninguém pede. Volta se a área de fraude assinar | 0 |
| Treinar modelos | Adiar | Ninguém pede. Volta com uma pergunta que a consulta não responde | 0 |
| Controlar acesso | Manter | Obrigação legal; dados pessoais | 3 |
| Operar | Manter | Davi: alguém atende no domingo | 5 |
| **Guardar versões da regra** | **Acrescentar** | Rita; não existe no modelo | a estimar |
| **Combinar com a fonte** | **Acrescentar** | A área de contas muda o formulário sem avisar | tempo de gente |

As duas últimas linhas custam pouco dinheiro e bastante conversa. Sem elas, o projeto entrega seis caixas ligadas e não responde à Rita.

## Abra uma caixa e conte as decisões
"Coletar" ocupa um retângulo. Yikang Huang e colegas revisaram 42 textos de profissionais sobre como trazer dados de um lugar a outro. Encontraram **8 decisões de arquitetura, com 59 opções** e 36 motivos para escolher entre elas [@huang2026, p. 1]. É a resposta do primeiro palpite. O estudo ainda está em avaliação por pares, usou textos de profissionais, e não artigos, e ouviu cinco especialistas.

As oito perguntas, com as nossas palavras, e as respostas do banco:

| Decisão escondida em "coletar" | No Banco Alameda |
|---|---|
| De que fontes vem o dado? | Do sistema de propostas e do sistema central |
| Para onde vai? | Para um lugar só, com cópia do original |
| Como é trazido: em lotes ou sem parar? | Um lote por dia, de madrugada |
| Com que implementação? | Rotina da casa; sem produto novo |
| O que dispara? | O relógio; e um botão, para refazer |
| Como é vigiado e governado? | Contagem na saída e na chegada; aviso a Davi |
| Em que ponto da preparação ele entra? | Guarda-se o original; prepara-se depois |
| Como é oferecido a quem precisa? | Uma tabela por assunto, com dono |

Uma pessoa entrevistada no estudo resumiu o limite de qualquer desenho: passar do conceito à implementação é diferente, porque o produto tem as próprias suposições sobre como as coisas deveriam funcionar [@huang2026, p. 11]. Outra achou que parte das opções não serviria para o caso dela. As duas têm razão. A lista completa protege de esquecer, e cansa quem já sabe o que quer.

## O tamanho que a referência não escreveu no molde
O modelo público nasceu para volumes que atropelam os métodos tradicionais [@nist2019, p. 1]. Qual é o volume do Alameda? Números do caso, inventados: 400 pedidos por dia, 12 registros por pedido, 2 mil caracteres por registro.

$$ 400 \times 12 \times 2\,000 = 9{,}6 \text{ milhões de caracteres por dia} $$

São cerca de 3,5 gigabytes por ano e **17,5 em cinco anos**. Cabe em um cartão de memória. Cabe, com folga, no banco relacional que a equipe já cuida.

Isso não torna a referência inútil. As **funções** continuam valendo: alguém precisa coletar, preparar e controlar o acesso, com 17 gigabytes ou com 17 mil vezes mais. O que deixa de valer é a **tecnologia** que o desenho sugere para cada uma, porque ela foi escolhida para outro tamanho. É a diferença entre copiar as funções e copiar as peças.

::: exemplo A pergunta do tamanho
Antes de discutir uma caixa, escreva o seu número ao lado dela: quantos registros por dia, quantas pessoas consultando, quantos minutos de espera são aceitáveis. Depois pergunte a quem trouxe o desenho: "a partir de que número esta peça começa a compensar?". Quem sabe responder conhece a peça. Quem não sabe conhece o folheto.
:::

## Quanto custa adiar, e quando adiar é o erro
"E se vocês precisarem no ano que vem?", perguntou Gustavo. A primeira passada respondeu com uma boa frase. Vamos responder com uma conta.

Manter pronta uma função que ninguém usa custa $c$ por mês. Se a necessidade chegar daqui a $m$ meses, adiar economiza $c \cdot m$. Em troca, chega uma conta de retrabalho $R$: refazer partes do que foi desenhado sem ela. Adiar compensa quando

$$ R < c \cdot m $$

Para o tempo real, $c = 12$ mil:

| A necessidade chega em | Adiar compensa se refazer custar menos de |
|---|---|
| 3 meses | 36 mil |
| 6 meses | 72 mil |
| 12 meses | 144 mil |
| 24 meses | 288 mil |

```svg alt="Reta que sobe de zero até 288 mil em 24 meses. Abaixo dela, adiar compensa; acima, construir já. Marcas em 3 meses, 36 mil, e em 12 meses, 144 mil" legenda="Marque o mês provável embaixo e o custo de refazer na vertical. O ponto caiu abaixo da reta: adie. Caiu acima: construa. O que decide é a inclinação, que é o preço mensal da caixa parada."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 34V214H330" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="159.0" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><path d="M56 154.0H320" stroke="#22303f" stroke-width="1.5"/><text x="48" y="99.0" font-size="15" text-anchor="end" fill="#b9c5d2">200</text><path d="M56 94.0H320" stroke="#22303f" stroke-width="1.5"/><path d="M56 214.0L320 41.20000000000002V214.0z" fill="#173a30"/><path d="M56 214.0L320 41.20000000000002" stroke="#facc15" stroke-width="3.5"/><text x="226.5" y="185.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">adiar compensa</text><text x="128.6" y="72.4" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">construir já</text><circle cx="89" cy="192.4" r="5" fill="#facc15"/><text x="99" y="206.4" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">36</text><circle cx="188" cy="127.60000000000001" r="5" fill="#facc15"/><text x="198" y="141.60000000000002" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">144</text><text x="122" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="188" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">12</text><text x="254" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">18</text><text x="320" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">24</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#b9c5d2">meses até a necessidade chegar</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#b9c5d2">Vertical: custo de refazer, em mil.</text></svg>
```

E se a necessidade **talvez** nunca chegue? Suponha 40% de chance de ela aparecer em três anos e, se aparecer, em média no mês 18. O tempo esperado de caixa parada é $0{,}4 \times 18 + 0{,}6 \times 36 = 28{,}8$ meses, ou 345,6 mil. O retrabalho só é pago em 40% dos casos. Então adiar compensa enquanto $0{,}4\,R < 345{,}6$, isto é, enquanto refazer custar menos de 864 mil.

A dúvida favorece a espera. É a parte da conta que o argumento "melhor prevenir" costuma esconder: prevenir algo que talvez não aconteça se paga todos os meses, com certeza.

::: limite Quando esta conta mente
Ela supõe que esperar não machuca ninguém. Se a função adiada protege pessoas, como o controle de acesso, o lado direito ganha um dano que não se mede em mil reais. Também supõe que dá para acrescentar depois. Algumas escolhas não voltam: **dado que não foi guardado em abril não existe em setembro**. Adie peças que se ligam depois. Não adie o que grava o passado.
:::

Por isso a nona função, guardar versões da regra, não tem conta de espera. Cada mês sem ela apaga um pedaço da prova. O preço de um dia sem gravar está em [aula:fasec].

## A caixa adiada tinha uma pessoa dentro
Volte à folha do banco, na linha que ninguém discutiu:

| Função | Destino | Motivo | Preço |
|---|---|---|---|
| Treinar modelos | Adiar | Ninguém pede. Volta com uma pergunta que a consulta não responde | 0 |

Iara lê a linha para a sala e já vai passar à próxima. Do outro lado da mesa, Nádia diz: "**Eu** peço".

Ela foi contratada há quatro meses para construir modelos. Deixou um emprego por isso. Desde outubro, arruma planilhas de horários com Davi, à espera da plataforma. A folha de Iara acaba de adiar a plataforma, e com ela o trabalho que lhe prometeram.

### O que a regra vê e o que ela não vê
Iara tem uma regra boa: uma função fica quando uma necessidade assinada a usa. "Eu gostaria de trabalhar nisso" não é uma necessidade do banco. Se a regra ceder para Nádia, cede amanhã para o Gustavo. Manter a caixa custa 15 mil por mês. Em um ano, são 180 mil para cumprir uma promessa que Iara não fez.

Nádia não está pedindo um favor. Ela tem uma hipótese sobre pedidos que demoram, e ninguém lhe perguntou qual. Está também com medo, e com motivo: quem fica sem função é a primeira linha do próximo corte.

Davi tem outro interesse e o confessa: gosta da ajuda. Se Nádia for para os modelos, ele volta a arrumar horários sozinho.

E há Helena, a diretora, que abriu a vaga depois de um evento em que "todo banco maduro" tinha uma equipe de modelos. Contratou a pessoa antes de ter a pergunta.

::: exercicio Antes de ler a saída de Iara
Escreva como você abriria a conversa com Nádia, em até seis linhas, sabendo que a caixa **não** vai voltar neste ano. Diga o que está decidido, o que não está e o que oferece.
:::
::: solucao
"Nádia, a função de modelos não entra neste ano: ela custa 15 mil por mês, e nenhuma área assinou uma necessidade. Isso está decidido. O que não está é o seu trabalho, e eu devia ter falado com você antes da reunião. Quero ouvir a sua hipótese sobre os pedidos que demoram. Tenho uma peça sem dona e queria saber se ela interessa a você. E, se não interessar, prefiro saber agora, para conversarmos com a Helena sobre a vaga."

**Correção, de 0 a 5.** Diz a má notícia inteira na primeira frase (1). Separa a caixa da pessoa (1). Assume o que faltou, sem culpar quem contratou (1). Oferece algo concreto, e não "novos desafios" (1). Deixa a porta aberta para um não (1).
:::

### Três caminhos, e nenhum devolve a promessa
**Manter a caixa para não magoar ninguém.** Nádia ganha o cargo e, em seis meses, uma plataforma sem uso com o nome dela na fatura.

**Adiar e não tocar no assunto.** É o mais comum. Ela continua nas planilhas, entende sozinha e sai na primeira oferta. O banco dirá que o mercado está aquecido.

**Adiar e conversar.** Foi o que Iara fez, com um dia de atraso. Ofereceu a nona função, a que não existe em modelo nenhum: guardar as versões da regra e ligar cada decisão à sua. É um problema difícil, sem dona, e o primeiro que a auditoria vai olhar. Junto, uma tarde por semana para testar a hipótese dela com os dados que já existem. **Data para decidir: 30 de junho.** Se uma área assinar a pergunta, a caixa volta à mesa.

Berrin Erdogan e Talya Bauer acompanharam 244 vendedoras e vendedores em 25 lojas de uma rede na Turquia. Quem se sentia qualificado demais para o posto tendia a estar menos satisfeito e a sair mais. Onde as pessoas tinham mais poder sobre o próprio trabalho, esses efeitos diminuíam [@erdogan2009]. Lemos o resumo. Uma loja não é uma equipe de dados, e o estudo mede o que as pessoas sentem, e não se o posto era mesmo pequeno. Ele apoia uma parte da aposta de Iara: dar a Nádia uma peça **para mandar**, e não uma lista de tarefas. Não promete que ela fique.

**O preço.** Nádia aceitou até junho e disse, com todas as letras, que procuraria emprego em julho se nada mudasse. Iara escreveu isso na folha como risco. Davi perdeu metade da ajuda. E Helena precisou reconhecer, diante da equipe, que a vaga tinha vindo antes do problema.

**Um degrau acima.** Quem é principal acrescenta uma coluna à ficha de desvios: *quem trabalha nesta peça, e já falamos com essa pessoa?* Uma função adiada é barata no desenho e pode ser cara em gente. Para quem dirige, o molde também se copia no quadro de pessoal. Helena recusou o pacote do Gustavo e tinha comprado, meses antes, uma das oito caixas em forma de contratação.

## "Seguimos 75% do modelo" não diz quase nada
O fornecedor propõe um indicador: o banco usa seis das oito funções, então está 75% aderente. Quantas arquiteturas diferentes têm essa nota?

São as maneiras de escolher quais duas ficam de fora: $\binom{8}{2} = 28$. Uma delas corta tempo real e treino de modelos. Outra corta controle de acesso e operação. A primeira é prudente. A segunda é o desastre da parte "Quebre de propósito". **As duas tiram 75%.**

Mesmo se as duas transversais forem fixas, restam seis funções que podem entrar ou não, e $2^6 = 64$ arquiteturas possíveis, antes de escolher qualquer produto. A frase "seguimos o modelo" combina com todas. É a resposta do terceiro palpite, e o motivo de esta aula insistir no registro dos desvios: a informação está em **quais** peças mudaram e **por quê**, e nenhuma porcentagem carrega isso.

## Quantos projetos pagam uma referência feita em casa
Às vezes a organização decide ter a própria referência, para os seus times. Quando se paga?

Seja $I$ o esforço para criá-la, $s$ o que cada projeto economiza com ela e $a$ o que cada projeto gasta para aprendê-la. O ponto de equilíbrio é

$$ n = \frac{I}{s - a} $$

O esforço tem escala medida. Nos nove projetos de referência estudados em clientes de uma consultoria, ele foi de cerca de 4 mil a 97 mil horas; os dois maiores eram de bancos [@martinez2017, p. 6]. Tome o menor, 4 mil horas, e suponha, com números inventados, 300 horas de economia e 60 de aprendizado por projeto. Dá $4\,000 / 240 \approx 16{,}7$: **17 projetos** só para empatar.

O Alameda tem dois projetos de dados. Fazer uma referência própria seria vaidade cara. Para ele, a pública e a do fornecedor, lidas com lápis na mão, sobram. Note também o que acontece se o aprendizado subir de 60 para 250 horas: são 80 projetos. A documentação ruim não atrasa o retorno, ela o destrói.

# linhas
## Linha 1: separe a estrutura do produto antes de discutir o desenho
Quando um desenho mistura funções e marcas, a conversa escorrega para as marcas. Há um jeito rápido de separar as duas: procurar a **mesma** referência publicada para outro ambiente e ver o que muda.

Uma fornecedora de plataforma de dados, a Databricks, publica a referência dela em edições para três nuvens. Abrimos as três em 30 de dezembro de 2026. As faixas são as mesmas: fonte, entrada, transformação, consulta e processamento, entrega, análise e armazenamento. O que muda é o nome dentro de cada uma [@databricks2026].

| O que o desenho mostra | Edição AWS | Edição Google | O que isso ensina |
|---|---|---|---|
| Entrada contínua | IoT Core, Kinesis e DMS | Pub/Sub e Datastream | A função é estável; o nome é do lugar |
| Entrada em lote | AppFlow e Glue | Cloud Data Fusion | Idem |
| Armazenamento | S3 | Cloud Storage | Idem |
| Painéis | QuickSight | Looker | Idem |
| Transformar e consultar | A própria plataforma | A própria plataforma | O que **não** muda entre as edições é o que está à venda |

A última linha é leitura da aula, e é a mais útil. Compare edições e veja o que ficou parado. Se for uma função, é estrutura. Se for uma marca, é o produto de quem desenhou.

A página é transparente. Diz que as referências mostram só os serviços daquela nuvem e a própria plataforma, embora existam ferramentas de parceiros, e que os serviços foram escolhidos para ilustrar, sem esgotar as opções [@databricks2026]. A informação de que você precisa para não copiar está lá, em duas frases. O desenho é grande e as frases são pequenas.

## Linhas 2 e 3: desça da frase até a peça, e suba de volta
"Provar a regra usada" não é um requisito que uma caixa cumpra. É uma frase. Desmontá-la mostra o que precisa existir. A técnica é a de [aula:fasec]; aqui ela serve para conferir o modelo.

| O que Rita precisa mostrar | Dado necessário | Função que o traz | Está no modelo? |
|---|---|---|---|
| Qual pedido foi | Número do pedido | Coletar | Sim |
| O que a pessoa informou naquele dia | Cópia do pedido como chegou | Guardar | Sim, se guardar o original |
| Que regra valeu | Texto da regra, versão e período | Guardar versões da regra | **Não** |
| Que versão foi aplicada a este pedido | Ligação entre decisão e versão | Guardar versões da regra | **Não** |
| Quem mudou a regra, e com que autorização | Registro da mudança | Guardar versões da regra; operar | Em parte |
| A resposta em um prazo combinado | Uma consulta que alguém já testou | Consultar | Sim |

Agora suba: tome cada caixa do modelo e pergunte que linha da tabela ela sustenta. As caixas sem linha são imposições. As linhas sem caixa são faltas. O vaivém leva uma hora e é a adaptação inteira em miniatura.

Faça a descida **antes** de abrir o desenho do fornecedor. Quem vê oito caixas primeiro passa a formular necessidades que caibam em oito caixas.

## Linha 4: as funções que ninguém pede têm respaldo na lei
Na reunião, controle de acesso e operação sobreviveram porque Rita e Davi lembraram. Memória é um controle fraco. No Brasil, parte disso não depende de lembrança.

A Lei Geral de Proteção de Dados manda adotar medidas de segurança, técnicas e administrativas, para proteger dados pessoais. E diz que elas devem ser observadas **desde a fase de concepção** do produto ou serviço [@lei13709, art. 46]. Também manda manter registro das operações de tratamento [@lei13709, art. 37]. E pede que só se trate o mínimo necessário para a finalidade [@lei13709, art. 6º].

| Dever | O que muda na adaptação |
|---|---|
| Segurança desde a concepção | Controle de acesso não pode ir para a lista de adiadas |
| Registro das operações | Falta no desenho do fornecedor? Vira linha a acrescentar |
| Mínimo necessário | Uma caixa que coleta "tudo, porque pode ser útil" é imposição, e se recusa |

A terceira linha inverte o conselho habitual de guardar tudo. Aqui o **recusar** da definição ganha uso: não é adiar, é não fazer. Isto não é aconselhamento jurídico; quem interpreta a lei para o seu caso é a assessoria. O desenho a partir da lei está em [aula:lgpd].

Na referência do NIST, segurança e gestão são malhas que envolvem os cinco papéis, porque afetam todos eles [@nist2019, p. 10, 19]. O desenho diz a verdade. A proposta comercial, que lista oito itens com preço, transforma a malha em duas linhas que alguém pode riscar. Se você só puder mudar uma coisa na proposta do fornecedor, junte acesso e operação ao preço de cada outra função. O que não aparece sozinho não é cortado sozinho.

## Linha 5: transforme a frase do fornecedor em perguntas que ele pode responder
| Frase ouvida | Pergunta que a torna útil |
|---|---|
| "Clientes grandes compram o pacote inteiro" | Quantos usam cada parte depois de um ano? |
| "É o que as empresas maduras têm" | Alguma do nosso tamanho? Podemos conversar sem você na sala? |
| "Está tudo integrado" | O que acontece se eu trocar esta peça por outra? |
| "Segue o modelo do instituto tal" | Que papéis dele não estão no seu desenho? |
| "Vocês vão precisar disso no futuro" | Quanto custa ligar depois, por escrito? |

A última pergunta vale dinheiro: a resposta é o $R$ da conta de adiar. Um fornecedor que se compromete com esse número acabou de tornar a espera segura.

## O desvio se registra em uma linha, no dia em que nasce
Em 2005, Bas Graaf, Hylke van Dijk e Arie van Deursen publicaram a avaliação de uma referência que funcionava de verdade: a do programa que controla as copiadoras da Océ, uma fabricante de equipamentos de impressão. Ela servia a várias gerações de máquinas, e a avaliação encontrou poucos defeitos de projeto. O ponto fraco estava em outro lugar. As partes que podiam variar não estavam marcadas. E **não havia um jeito definido de registrar em que cada produto seguia a referência e em que se afastava dela** [@graaf2005, p. 70].

A consequência vai nos dois sentidos. A diferença não registrada atrapalha levar uma novidade da referência para o produto. E atrapalha trazer para a referência o que o produto ensinou [@graaf2005, p. 72].

```svg alt="A referência em cima e a sua arquitetura embaixo, com o registro de desvios no meio. Uma seta desce com a novidade; outra sobe com o que se aprendeu" legenda="Quem só pensa em conformidade desenha a seta que desce. A que sobe é a que mantém a referência viva, e ela depende do mesmo registro."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="90" y="16" width="220" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A referência</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">versão e data</text><rect x="90" y="206" width="220" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="230" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A sua arquitetura</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#b9c5d2">o que roda hoje</text><rect x="110" y="112" width="180" height="52" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="134" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Registro de desvios</text><text x="200" y="154" font-size="15" text-anchor="middle" fill="#b9c5d2">o quê e por quê</text><path d="M100 70V196" stroke="#a9bdd3" stroke-width="2.5"/><path d="M100 206l-6 -11h12z" fill="#a9bdd3"/><path d="M300 206V80" stroke="#a9bdd3" stroke-width="2.5"/><path d="M300 70l-6 11h12z" fill="#a9bdd3"/><text x="84" y="132" font-size="15" text-anchor="end" fill="#b9c5d2">desce</text><text x="84" y="152" font-size="15" text-anchor="end" fill="#b9c5d2">a novidade</text><text x="314" y="132" font-size="15" text-anchor="start" fill="#b9c5d2">sobe</text><text x="314" y="152" font-size="15" text-anchor="start" fill="#b9c5d2">o que</text><text x="314" y="172" font-size="15" text-anchor="start" fill="#b9c5d2">se aprendeu</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M300 206V72"/></circle><text x="200" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">Sem o registro, as duas setas param.</text></svg>
```

Esta é a ficha do banco. Cada desvio ocupa uma linha.

| Nº | Peça da referência | O que fizemos | Por quê | O que perdemos | Quem decidiu | Volta à mesa quando |
|---|---|---|---|---|---|---|
| 1 | Servir em tempo real | Adiamos | Nenhuma necessidade a usa | Retrabalho estimado em 90 mil se chegar | Iara, 14/01/2027 | A área de fraude assinar pedido com data |
| 2 | Treinar modelos | Adiamos | Idem | Pouco: liga-se depois | Iara, 14/01/2027 | Houver pergunta que a consulta não responde |
| 3 | Consulta em plataforma própria | Trocamos pelo banco relacional | 17,5 gigabytes em cinco anos; a equipe já o opera | Uma migração, se o volume crescer muito | Davi, 14/01/2027 | Passar de 500 gigabytes ou de 1 minuto por consulta |
| 4 | Não existe | Acrescentamos: versões da regra | Rita precisa provar a regra de cada decisão | Três semanas de trabalho; peça só nossa para manter | Rita, 14/01/2027 | O fornecedor oferecer algo equivalente |
| 5 | Coletar "todos os campos" | Recusamos | Dado sem finalidade declarada | Não dá para responder perguntas ainda não feitas | Rita, 14/01/2027 | Houver finalidade escrita |

Os números de gatilho são do caso. Quatro campos merecem defesa.

**O que perdemos.** Sem ele, a ficha é propaganda. Toda adaptação perde algo, e o desvio 5 perde de verdade: um dia alguém vai querer aquele campo.

**Quem decidiu.** Uma pessoa, com data. "O projeto" não atende telefone.

**Volta à mesa quando.** É o que separa adiar de esquecer. A condição precisa ser visível para quem não estava na reunião.

**A versão da referência**, no alto da ficha: nome, edição e data de leitura. Sem ela, daqui a dois anos ninguém sabe se a diferença nasceu de uma escolha sua ou de uma mudança do modelo.

Falta escrever também o que **não** é desvio. Se a referência diz que a peça é variável, usar a variante não precisa de linha. Se só discorda do nome, anote a tradução e siga. Uma ficha com quarenta linhas não é lida por ninguém. Quando uma linha pede mais que uma frase de explicação, ela merece um registro de decisão completo, como os de [aula:adrmodelo].

## Uma referência boa diz onde você pode mexer
Algumas facilitam esse trabalho. A que Pouya Ataei publicou em 2024 marca quais componentes são variáveis e orienta o que fazer com eles. Do catálogo de dados, por exemplo, diz que pode ser reduzido ou omitido em organizações com poucas fontes, quando a origem de cada dado não é uma preocupação grande [@ataei2024].

O conselho é bom, e repare na condição. O banco tem duas fontes e **tem** preocupação com a origem. Lendo só a primeira metade, o catálogo sairia. Lendo a frase inteira, fica. Omitir uma peça porque a referência permite também é uma decisão sua.

A arquitetura comum de produção estatística, criada por institutos oficiais de vários países, vai pelo outro caminho. Quem já usa outro padrão pode **mapear** o que tem para o que ela pede, sem reconstruir do zero. E, quando uma restrição impede o cumprimento completo, ela aceita que se cumpra o que for praticável, porque ainda assim há ganho [@cspa2014, p. 16]. Traduzido para a ficha: "cumpre com adaptação" é um destino legítimo, desde que alguém escreva qual.

## Teste o desenho com cenários antes de assinar
Avaliar uma referência é difícil para quem a criou. Os métodos comuns pedem que as pessoas interessadas contem situações concretas, e uma referência não tem um grupo claro de interessados nem um contexto concreto. Os cenários viram milhares, um por contexto possível, ou ficam tão gerais que não testam nada [@angelov2008, p. 7-8]. Para conseguir gente do negócio, Angelov e colegas ofereceram um curso de cinco horas sobre o assunto e receberam 25 pessoas [@angelov2008, p. 10].

Quem **adota** está em posição melhor, e quase nunca usa a vantagem. Você tem um contexto, tem interessados e sabe o nome deles. O que é impossível para o autor cabe em uma tarde sua. Esta inferência é da aula.

A Océ mostra o que se acha. Com dezesseis cenários, a maioria já era atendida pelo desenho. Um, porém, expôs um defeito sério: a referência não aceitava mais de um caminho para o papel, necessário para imprimir frente e verso [@graaf2005, p. 67, 70]. A mesma avaliação registra o que faltou: as áreas de marketing e de manutenção não foram consultadas, e isso limitou a visão [@graaf2005, p. 67].

Quatro cenários para o banco, com o que o desenho do fornecedor responde:

| Cenário | Resposta que o banco precisa | O desenho atende? |
|---|---|---|
| Em setembro, alguém contesta uma recusa de abril | A regra de abril, em até dois dias úteis | Não: falta a função |
| A área de contas muda o formulário em uma sexta-feira | O lote para e avisa Davi, em vez de gravar errado | Em parte: detecta falha, e não mudança de sentido |
| Uma cliente pede para apagar os dados dela | Todas as cópias localizadas em um lugar só | O desenho não menciona |
| A pessoa que opera sai da empresa | Outra assume em duas semanas | Depende da peça, e não do desenho |

Quatro linhas, e três revelam trabalho que não tem caixa. Chame para a sala alguém da manutenção. Foi quem a Océ esqueceu, e costuma ser quem conhece o cenário que dói.

## Quando a referência muda de edição, compare três coisas, e não duas
Dois anos depois, sai a edição nova. A reação comum é comparar a nova com o que o banco tem. São dois desenhos, muitas diferenças e nenhuma explicação. Falta o terceiro: **a edição que vocês usaram**. Com os três, cada diferença se explica sozinha.

| A referência mudou aqui? | Nós tínhamos desviado aqui? | O que fazer |
|---|---|---|
| Não | Não | Nada |
| Não | Sim | O desvio continua valendo; confira só o gatilho |
| Sim | Não | Avaliar a novidade: em princípio, ela serve |
| Sim | Sim, e agora ela traz o que acrescentamos | Aposentar a peça da casa, se a nova cumprir o mesmo |
| Sim | Sim, e em outra direção | Sentar e decidir de novo; é o único caso que pede reunião |

No banco, suponha que a edição nova traga um módulo de versões de regra. É a quarta linha. O desvio 4 previu isso no campo do gatilho: "o fornecedor oferecer algo equivalente". A conversa começa com a pergunta certa, e não com a surpresa de alguém que descobre, tarde, que mantinha à mão algo que já vinha pronto.

Quem trabalha com código conhece essa comparação de três pontas, usada para juntar versões de um texto. Ela só funciona porque alguém guardou a origem comum. Por isso o nome e a edição da referência vão no alto da ficha.

# quebre
## O que se mediu sobre usar uma referência
O fornecedor diz que ela acelera. A arquiteta diz que ela evita esquecer. O que a pesquisa encontrou?

Pouya Ataei e quatro colegas, entre eles Elisa Nakagawa, da Universidade de São Paulo, reuniram 57 publicações de 1994 a 2026 e deram nota à força da evidência de cada uma. **Nenhuma chegou à faixa mais alta**, a de grandes estudos em empresas ou experimentos controlados. Quase metade, 47,4%, propõe conceitos ou métodos com validação limitada [@ataei2026, p. 10]. O texto é um preprint de dezembro de 2026, ainda sem revisão por pares, e uma pessoa só atribuiu as notas.

| O que se diz | O que existe de evidência |
|---|---|
| Acelera o desenho | 61% buscavam, 35% disseram obter, em um levantamento de 2014 |
| Faz os sistemas conversarem | 55% buscavam, 37% disseram obter, no mesmo levantamento |
| Transfere conhecimento | É a meta mais citada; não acharam estudo controlado que a meça |
| Melhora a qualidade do sistema | Um experimento controlado, em um caso, com ganho em facilidade de mudar |
| É usada na indústria | 35 de 162 referências, 21,6%, chegaram aos dois níveis mais altos de maturidade |

Todas as linhas vêm da mesma revisão [@ataei2026, p. 3 e 10-13]. A conclusão dos autores cabe em uma frase: usar uma referência é uma decisão de contexto, e não uma boa prática por padrão [@ataei2026, p. 24].

Os nove profissionais que eles entrevistaram deram a maior nota de importância a uma lacuna: falta prova de que usar a referência **cause** qualidade [@ataei2026, p. 11, 13]. A recomendação prática é medir antes. Anote, antes de adotar, quanto tempo uma decisão de desenho leva e quantos defeitos aparecem. Sem o "antes", o "depois" não prova nada [@ataei2026, p. 23].

::: limite O que esta tabela não autoriza
"Não há prova forte de que funciona" é diferente de "há prova de que não funciona". O levantamento de 2014 pergunta a percepção de quem usou, e tem mais de dez anos. E quase tudo vem de engenharia de software em geral; sobre referências **de dados** especificamente, não encontramos estudo que compare projetos com e sem uma.
:::

## Nove projetos, 28 pessoas e nenhum número de economia
O estudo mais detalhado por dentro é o de Silverio Martínez-Fernández e colegas, em uma consultoria internacional, a everis. Foram nove projetos de referência em clientes: bancos, seguradoras, indústria e governo. Responderam 28 pessoas, em três papéis: quem desenhou, quem construiu as peças comuns e quem fez aplicações em cima delas [@martinez2017, p. 6-7].

O lado bom: 82% citaram custo de desenvolvimento menor, por reaproveitar peças, e 78%, manutenção melhor. O lado ruim: 63% citaram a curva de aprendizado; 28%, a perda de liberdade; 22%, ficar parado esperando que a peça comum ganhasse uma função [@martinez2017, p. 9-10].

Agora o que está nas entrelinhas.

- **Ninguém mostrou números.** As arquitetas e os arquitetos explicaram por que o custo caía e não deram estimativa de quanto [@martinez2017, p. 9].
- **O peso não cai em quem desenha.** Nenhum arquiteto citou complexidade como desvantagem. Quem construía e usava citou [@martinez2017, p. 10-11].
- **Aprender o básico leva duas semanas; entender a fundo, mais de um ano.** É o relato de uma pessoa que fazia aplicações [@martinez2017, p. 13].
- **Quem fornece a referência ganha com ela.** Um arquiteto disse que ser conhecido como autor de referências de sucesso dá prestígio. Outro, que depois de definir a referência de um cliente há mais chance de desenvolver as aplicações dele, porque já a conhece [@martinez2017, p. 12].

O último ponto não é denúncia. A empresa participou do estudo e deixou a frase no artigo. É um mapa de interesses, e ele vale para qualquer proposta: o desenho que facilita a sua vida também facilita a próxima venda.

::: limite Quem escolheu a amostra
Os projetos foram indicados por dois gerentes da própria consultoria, e os autores avisam que eles podem ter escolhido os mais bem-sucedidos. Parte das pessoas nunca tinha trabalhado sem uma referência [@martinez2017, p. 14-15]. É um retrato rico de uma casa, contado por quem mora nela.
:::

## O que as referências gerais esquecem
João Pedro de Carvalho Castro, Maria Júlia De Grandi e Cristina Dutra de Aguiar, da Universidade de São Paulo e da Federal de Minas Gerais, fizeram uma pergunta concreta: qual referência serve para montar um repositório de dados científicos que outras pessoas consigam achar, abrir e reaproveitar? Analisaram 323 registros e ficaram com 23 trabalhos [@castro2025, p. 1, 6].

Sete eram referências gerais para grandes volumes de dados, entre elas algumas muito citadas. As sete permitem análise em escala. **Três cuidam dos metadados**, a descrição que diz o que o dado significa e de onde veio. **Nenhuma** permite achar o dado original pela descrição, e nenhuma cumpre os princípios que o repositório precisava cumprir [@castro2025, p. 7-8]. É a resposta do segundo palpite: menos da metade.

As referências não estavam erradas. Foram feitas para responder rápido a perguntas sobre muito dado, e fazem isso. Quem as copiasse para outro fim montaria um sistema veloz em que ninguém acha nada, e descobriria a falta depois de pronto. O que acontece com um lugar assim está em [aula:pantano].

O mesmo artigo traz o melhor exemplo que achamos de adaptação honesta. O grupo tinha criado duas referências para o mesmo fim. Uma deixa o dado original com quem o produziu, e ganha flexibilidade e respeito à propriedade do dado. A outra junta tudo em uma nuvem, e ganha desempenho e menos trabalho para quem fornece. Cada uma abre mão do que a outra protege, e os autores escrevem isso com todas as letras [@castro2025, p. 10, 12]. **Mesmos autores, mesmo assunto, mesmos princípios, dois desenhos opostos.** Se nem uma equipe só chega a um desenho único, desconfie de quem traz o "modelo certo" pronto.

## A referência pode estar torta antes de chegar a você
Angelov e colegas propuseram que uma referência tem mais chance de sucesso quando três coisas combinam: o **contexto** em que nasceu, o **objetivo** e o **desenho**. Uma que quer padronizar o mercado inteiro e foi escrita por três pessoas de um laboratório, sem os fabricantes, está torta por dentro. A proposta veio de uma análise de 24 referências, em que o desalinhamento andava junto com os problemas relatados [@ataei2026, p. 14].

Outros grupos usaram a mesma régua em áreas novas. Em uma, só uma de oito referências estava alinhada. Em outra, cinco de 24 não tinham alinhamento nenhum entre objetivo, contexto e desenho [@ataei2026, p. 14]. E, no mapeamento de três décadas, entre as que chegaram a ser aplicadas na indústria, 77% tinham tido a participação dela na criação [@ataei2026, p. 15].

A régua olha para trás. Ninguém a testou como previsão: classificar primeiro, esperar, e ver quem deu certo [@ataei2026, p. 15]. Use-a como conversa, e não como nota. Três perguntas a traduzem para a sua mesa: quem estava na sala quando isto foi escrito? O objetivo declarado combina com o nível de detalhe? Alguém parecido conosco participou?

## O que se perde ao copiar a de um fornecedor
John Klein e colegas, ao criar uma referência para a área de defesa, explicaram por que não aproveitaram as que existiam: eram gerais demais ou não eram neutras em relação a fornecedor [@klein2016]. Lemos só o resumo, e ele resume o dilema da aula. A pública não decide. A do fornecedor decide por você.

Copiar a segunda parece economizar tempo. A conta do que fica pelo caminho:

| O que se perde | Como aparece na prática | O que salva |
|---|---|---|
| **O lado de fora do desenho** | Ferramentas que o fornecedor não vende não aparecem, e a equipe conclui que não existem | Comparar com um modelo neutro, papel por papel |
| **O tamanho** | Peças para milhões de registros, usadas por centenas | Escrever o seu número ao lado de cada caixa |
| **O motivo** | Ninguém sabe por que a peça está ali, e ninguém se atreve a tirá-la | A coluna "por quê" da ficha |
| **As faltas** | O que não tem caixa não é discutido | Descer da necessidade antes de abrir o desenho |
| **A saída** | As ligações entre peças usam o formato da casa do fornecedor | Perguntar, por peça, com que ela pode ser trocada |
| **A mesa de negociação** | O desenho já está na ata quando o preço chega | Adaptar antes de pedir proposta |

A quinta linha tem aula própria, [aula:lockin]. A sexta é a mais esquecida. Um desenho aprovado com o nome do produto dentro dele é uma compra decidida, sem que ninguém tenha comparado preço.

::: debate Copiar, adaptar ou começar do zero
**Copiar** tem defensores sérios. Quem usa a peça como ela vem recebe correção, documentação e gente treinada. Cada adaptação é uma coisa a mais para manter sozinho. Isso pesa mais quando a equipe tem três pessoas.

**Começar do zero** tem um argumento bom: ninguém fica preso à imaginação alheia. Tem um custo conhecido: esquecer o que não dói no primeiro mês, como acesso, cópia de segurança e operação.

**Adaptar** custa a disciplina de registrar. Sem o registro, é a pior das três: tem as peças estranhas da cópia e a solidão de quem começou do zero.

**Onde cada uma tem razão.** Copie quando o seu problema é o comum e o seu tamanho é o do molde. Comece do zero quando não há referência para a sua classe. No resto, adapte, e desconfie de si mesmo se a ficha passar de dez linhas. Dez desvios em oito caixas dizem que você escolheu a referência errada.
:::

O "dez linhas" é palpite de prática da aula.

## Uma referência que avisa o preço na entrada
A arquitetura comum dos institutos de estatística, de 2014, faz algo raro. Entre as mudanças que pede a quem aderir, inclui um **senso de compromisso**: aceitar que nada será otimizado para o uso local, porque o alvo é o uso corporativo ou internacional [@cspa2014, p. 10]. Também avisa que foi pensada para institutos com maturidade em arquitetura e um ambiente técnico moderno, e que cobre a produção estatística, e não a empresa inteira [@cspa2014, p. 6].

É a etiqueta que falta no desenho do Gustavo: para quem é, o que cobre, o que você abre mão.

Em 2017, o mesmo grupo produziu a primeira versão de uma arquitetura comum **de dados** estatísticos. E aprovou para 2018 uma segunda fase, para chegar a uma versão mais robusta, **validada contra casos de uso**, com orientação para implantar [@hlgmos2018, p. 4-5]. A ordem merece atenção: o desenho veio antes da validação. Quem adotou a primeira versão ajudou a testá-la, sabendo ou não.

O que não sabemos: quantos institutos a usam hoje e com que resultado. A página do grupo recusou a nossa leitura, e os relatórios que abrimos contam o que foi produzido, e não o que mudou em cada instituto.

## O IBGE adaptou, e a segunda versão ficou menor
A Diretoria de Geociências do IBGE precisava descrever como se produz informação geográfica oficial. Em 2018 não achou referência semelhante, no Brasil ou fora. Partiu então de uma que servia a um assunto vizinho: o modelo internacional de processos de produção **estatística**, que o próprio instituto já usava. Manteve a estrutura e a lógica, e mudou o conteúdo para o que é próprio de mapas, medidas da Terra e meio ambiente [@ibge2025, p. 8-9].

Três decisões registradas no documento valem para qualquer adaptação.

- **O nome.** Trocaram "processos de negócio" por "processos de produção", para deixar claro do que se tratava, e mantiveram a sigla em inglês, porque as pessoas já a usavam e porque ela facilita a comparação com o modelo de origem [@ibge2025, p. 5].
- **O teste com gente.** A primeira versão passou por uma oficina com cerca de 80 técnicos. A segunda foi aberta a comentários de toda a diretoria e depois simulada em produtos reais, com cerca de 30 [@ibge2025, p. 8].
- **O corte.** A segunda versão, publicada em 2025, baixou de **46 para 35 processos**. Entre os que saíram estavam os dedicados só a metadados, porque cuidar da descrição dos dados atravessa a produção inteira e não cabe em uma etapa [@ibge2025, p. 10].

O último ponto confirma, por outro caminho, as malhas do NIST. Uma função transversal desenhada como caixa vira tarefa de alguém no fim da fila. E a redução contraria a intuição de que adaptar é sempre acrescentar.

::: limite Quem conta a história
O documento é do próprio IBGE, e não uma avaliação externa. Ele descreve o modelo e as mudanças; não mede se a produção ficou melhor. E trata de processos, que são parentes das arquiteturas de referência, e não a mesma coisa.
:::

## Quem propõe a referência costuma ser quem a avalia
Olhe como as referências de dados são testadas.

Daniel de Souza, em dissertação na Universidade de Brasília, propôs uma para processar dados em fluxo e a testou montando uma arquitetura concreta. O experimento mostra bem uma troca técnica: contar visitantes distintos de forma aproximada usou cerca de 57 mil quilobytes de memória, contra 1,68 milhão da contagem exata, com erro perto de 2% [@souza2015, p. 54]. Isso prova que **aquela técnica** funciona. Não compara a referência com o que a equipe faria sem ela.

Andreiwid Corrêa, em tese na Universidade de São Paulo, fez a primeira metade do trabalho de um jeito difícil de superar: tirou os requisitos dos problemas encontrados em **561 sites de municípios brasileiros** que divulgam contas públicas. A validação usou a percepção de pessoas de fora e um protótipo [@correa2017]. Lemos só o resumo.

A de Ataei foi avaliada em uma subsidiária de uma empresa com mais de 6 mil pessoas, com um protótipo e um método de análise conhecido [@ataei2024]. Um caso.

São trabalhos honestos, com o que uma pessoa consegue fazer em um mestrado ou doutorado. O padrão, porém, é claro: quem cria avalia, uma vez, pouco depois de criar. Ninguém volta três anos depois para ver o que sobrou. É por isso que a sua ficha de desvios vale mais do que parece. Ela é a observação que a literatura não tem.

## Quem paga quando o desenho vem pronto
**Quem constrói em cima.** Na consultoria estudada, quem fazia aplicações foi quem mais citou a curva de aprendizado: nove de dez [@martinez2017, p. 10]. Essas pessoas raramente estão na reunião que escolhe. Convide uma.

**A equipe pequena.** Uma referência pensada para um banco nacional, adotada por uma cooperativa, dá a três pessoas o trabalho de vinte. O desenho não mostra quantas mãos ele pede. Pergunte.

**Quem está no dado.** A caixa "coletar" não distingue o endereço de uma empresa do endereço de uma pessoa ameaçada. Uma referência geral não sabe quem está nos seus registros. Se há crianças, saúde ou localização, a adaptação começa por aí, e não pela tecnologia.

**Quem não foi imaginado.** Se o modelo supõe que toda fonte é um sistema ligado à rede, a unidade que manda planilha uma vez por mês vira "exceção". O nome certo é outro: é uma fonte que o desenho não previu. Isso é falta do desenho, e não da unidade.

# agora
## Um roteiro de cinco encontros
1. **Primeiro encontro, sem desenho na sala.** Escreva as necessidades, uma frase cada, com o nome de quem assina. Desça cada frase até o dado e a função que ela exige.
2. **Segundo encontro.** Escreva os seus números: registros por dia, pessoas consultando, espera aceitável, quantas pessoas operam.
3. **Terceiro encontro.** Abra um modelo neutro e a referência do fornecedor. Compare papel por papel. Marque imposições e faltas.
4. **Quarto encontro.** Dê um destino a cada diferença: manter, adiar, trocar, acrescentar ou recusar. Faça a conta de adiar nas duas caixas mais caras.
5. **Quinto encontro.** Preencha a ficha de desvios, com a versão da referência no alto. Convide uma pessoa que vai construir em cima e uma que vai atender no domingo. Pergunte a cada uma: "o que falta aqui?"

O número de encontros é sugestão da aula. A ordem importa mais: quem abre o desenho no primeiro encontro raramente volta ao passo 1.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Que destino é este?
Dê um dos cinco destinos, com uma frase de motivo: (a) a referência traz um catálogo de dados, e a biblioteca tem três tabelas e uma pessoa; (b) traz um banco especializado em textos, e a equipe já opera um relacional com busca em texto que atende; (c) não diz nada sobre apagar os dados de quem pede; (d) manda coletar a localização do celular de quem abre o aplicativo do coral; (e) traz controle de acesso, e ninguém pediu.
:::

::: solucao
(a) Adiar, ou trocar por uma página com a descrição das três tabelas. A função fica; a peça espera. (b) Trocar: mesmo papel, outra peça, já conhecida. (c) Acrescentar. É falta, e tem apoio em lei. (d) Recusar. Não há finalidade que justifique, e adiar deixaria a porta aberta. (e) Manter. "Ninguém pediu" não é motivo para tirar uma função transversal.

Repare em (a) e (b): a função e a peça tiveram destinos diferentes. Quem dá um destino só para a caixa inteira perde essa diferença.
:::

::: exercicio 2. Estrutura ou produto?
Você recebe duas edições da mesma referência. Na edição 1: "entrada por Alfa, armazenamento em Beta, transformação em Zeta, painéis em Gama". Na edição 2: "entrada por Delta, armazenamento em Épsilon, transformação em Zeta, painéis em Teta". O que é estrutura, o que é ilustração e o que está à venda? Que pergunta você faz?
:::

::: solucao
Estrutura: as quatro funções, iguais nas duas. Ilustração: Alfa, Beta, Gama e seus pares, que mudam conforme o ambiente. À venda: Zeta, a única marca que não mudou.

A pergunta: "que parte do que escrevermos em Zeta funciona fora dela, e o que teremos de reescrever?" Não é acusação. É o tamanho da corda, assunto de [aula:lockin].
:::

::: exercicio 3. A conta da espera
Uma função custa 8 mil por mês parada. O fornecedor promete, por escrito, ligá-la depois por 70 mil. (a) A partir de que mês adiar compensa? (b) Uma diretora diz que a necessidade chega em 6 meses, com certeza. O que você recomenda? (c) E se ela disser "talvez, uns 30%, em algum momento dos próximos dois anos", com média no mês 12 se acontecer?
:::

::: solucao
(a) $70 / 8 = 8{,}75$. Se a necessidade chegar do nono mês em diante, adiar compensa.

(b) Em 6 meses, adiar economiza 48 mil e custa 70. Construa já, se a certeza for real. Peça que ela assine a necessidade, com data. Metade das certezas some nesse pedido, e essa proporção é palpite nosso.

(c) Meses esperados de caixa parada: $0{,}3 \times 12 + 0{,}7 \times 24 = 20{,}4$. Economia: 163,2 mil. Retrabalho esperado: $0{,}3 \times 70 = 21$ mil. Adiar compensa com folga. Antes de assinar, faça a pergunta que a conta não faz: enquanto espera, some algum dado que não dá para recuperar?
:::

::: exercicio 4. A mesma nota
Um órgão mede a "aderência" das secretarias a um modelo com 10 funções. Duas secretarias tiraram 80%. (a) Quantas combinações dão essa nota? (b) Se 3 das 10 são transversais e obrigatórias, em quantas delas falta ao menos uma transversal? (c) Proponha uma medida melhor.
:::

::: solucao
(a) $\binom{10}{2} = 45$. (b) As que cortam só funções comuns são $\binom{7}{2} = 21$. Nas outras, $45 - 21 = 24$, falta ao menos uma transversal. **Mais da metade das maneiras de tirar 80% deixa um buraco de segurança ou de operação.**

(c) Três números, em vez de um: transversais presentes, de 3; diferenças com motivo e responsável, do total de diferenças; e diferenças com o gatilho de revisão vencido. Uma secretaria com 60% e tudo explicado está melhor que uma com 80% e nenhum motivo.
:::

::: exercicio 5. A ficha que não serve
Critique e reescreva: "Desvio 4. Não usamos o módulo de qualidade por questões estratégicas. Impacto: baixo. Responsável: TI. Revisão: quando oportuno."
:::

::: solucao
"Questões estratégicas" esconde o motivo. "Baixo" não diz para quem. "TI" não atende. "Quando oportuno" não chega nunca.

Reescrita, com fatos inventados: "Desvio 4. Não ligamos o módulo de qualidade. Motivo: custa 9 mil por mês, e hoje há duas tabelas, conferidas por contagem diária. Perdemos: a contagem não percebe valor errado, e um endereço trocado passa. Decidiu: Caio, 03/02/2027. Volta à mesa: com cinco tabelas, ou no primeiro erro que chegar a um cliente."

A versão boa é mais longa e admite uma fraqueza. É por isso que ela convence.
:::

## Questão de qualificação: o ônibus das sete horas
::: exercicio 6. O Consórcio Jequi
O Consórcio Jequi, fictício, reúne 14 municípios que contratam transporte escolar. O comitê decide em duas semanas se assina uma plataforma de dados. Os documentos:

- **Proposta do fornecedor.** Uma referência com dez funções, por 96 mil por mês. "Três redes iguais às de vocês já usam." Sem previsão por aprendizado de máquina, 61 mil.
- **Necessidade 1, secretárias de educação.** Saber, até as 7h do dia seguinte, quantas crianças foram transportadas por rota.
- **Necessidade 2, controle interno.** Refazer a conta paga às transportadoras em qualquer mês dos últimos cinco anos.
- **Necessidade 3, associação de famílias.** Receber aviso quando o ônibus atrasar mais de 10 minutos. O pedido está assinado e tem data: início das aulas.
- **Volume.** 380 ônibus, uma posição a cada 30 segundos, 6 horas por dia, 200 dias por ano, cerca de 100 caracteres por posição.
- **Regra de pagamento.** Mudou quatro vezes em cinco anos. O sistema guarda a atual. Perguntado, o fornecedor respondeu: "a regra fica na aplicação de vocês".
- **Fontes.** Nove municípios têm rastreador nos ônibus. Cinco mandam planilha uma vez por mês.
- **Equipe.** Duas pessoas. Uma sai em março.
- **Referências.** Das três redes citadas, uma respondeu: "usamos os painéis; o resto está desligado".

Escreva a recomendação em uma página, com a ficha de desvios, o que falta descobrir e o que faria você mudar de posição.
:::

::: solucao
**O que os documentos dizem quando se cruzam.** São $380 \times 120 \times 6 = 273.600$ posições por dia, perto de 13 por segundo. Por ano, 54,7 milhões, uns 5,5 gigabytes. Pequeno para a referência, que foi feita para muito mais.

**A armadilha.** Quem decorou a primeira passada vai adiar o tempo real. Aqui ele tem nome, assinatura e data: a necessidade 3. Fica. O que não precisa ficar é a peça grande. Treze registros por segundo e um aviso com tolerância de 10 minutos cabem em algo modesto.

**A falta.** A necessidade 2 não é atendida por nenhuma das dez funções. Sem as quatro regras antigas, nenhum mês anterior à última mudança pode ser refeito. A resposta do fornecedor está correta, e ela diz de quem é o trabalho. É a tarefa mais urgente, porque quem lembra das regras antigas pode ser a pessoa que sai em março.

**A fonte que o desenho não viu.** Cinco dos 14 municípios mandam planilha mensal. Para eles, as necessidades 1 e 3 são impossíveis com qualquer plataforma. Assinar sem dizer isso promete aviso a famílias que não vão receber.

**As crianças.** Posição de ônibus com lista de passageiras revela onde uma criança está. A lei manda tratar dados de crianças e adolescentes no melhor interesse deles, com regras próprias [@lei13709, art. 14]. Guardar a posição separada da lista, com acesso curto e registrado, entra antes da primeira linha de tecnologia. Peça parecer a quem responde por isso no consórcio.

**Resposta A: adaptar, em duas etapas.** Agora: recuperar as regras antigas, ligar os nove municípios, contagem diária e aviso simples. Depois: os cinco que faltam, com um acordo de envio diário ou rastreador. Aprendizado de máquina adiado, com gatilho. Pedir preço por função, e não pelo pacote.

**Resposta B: começar sem plataforma.** Uma pessoa, um banco comum e três meses de medida. Defensável, porque a equipe é minúscula e uma das redes citadas usa só os painéis. O risco é a saída em março: com uma pessoa, qualquer coisa feita em casa fica frágil.

**Resposta C: contratar operado pelo fornecedor, com escopo cortado.** Defensável pelo mesmo motivo que enfraquece B. Exige saída escrita e dados em formato aberto.

**O que menos se sustenta** é assinar as dez funções, ou as nove, "porque três redes iguais usam". Uma delas já contou que não usa.

**O que descobrir antes.** Onde estão as regras antigas, em papel ou em memória; quantas crianças moram nos cinco municípios sem rastreador; quanto custa cada função separada; quem fica com o telefone às 6h da manhã.

**O que mudaria a recomendação.** Se as regras antigas não existirem mais, a necessidade 2 precisa ser renegociada com o controle interno, e nenhuma arquitetura resolve.

**Critérios de correção.** Uma boa resposta (1) faz a conta do volume e a usa; (2) mantém o tempo real e troca a peça; (3) acha a falta das regras e a põe em primeiro lugar; (4) diz às famílias dos cinco municípios o que não vai acontecer; (5) trata a localização de crianças antes da tecnologia; (6) usa a resposta da rede citada sem tomá-la por prova geral, já que é uma só; (7) registra desvios com perda e responsável. Perde ponto quem escolhe entre A, B e C sem dizer o que faria a escolha mudar.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Em projetos de dados que partiram de uma referência, registrar o motivo de cada desvio reduz o tempo para decidir quando a referência muda de versão?

**Método.** Escolher de seis a dez projetos que usem a mesma referência pública. Reconstruir os desvios por comparação entre o desenho e o que roda. Classificar cada um: com motivo registrado, com motivo só na memória, sem motivo conhecido. Apresentar às equipes uma mudança real da referência e medir o tempo até a decisão, com a gravação da conversa.

**Dado.** Desenhos, registros de decisão e entrevistas. Sem nomes de pessoas nem de clientes.

**Ameaças à validade.** Equipes que registram podem ser melhores em tudo. Uma saída é comparar desvios **dentro** da mesma equipe, os registrados e os não registrados. A comparação feita por quem pesquisa também erra: peça a uma segunda pessoa que classifique uma parte, e informe quanto as duas concordam.

**O que mudaria a conclusão.** Se os desvios sem registro forem decididos tão depressa quanto os outros, a ficha serve para prestar contas, e não para decidir. Ainda teria valor, com outro nome.

# lembrar
## O que está firme e o que é aposta
**Firme, por raciocínio.** Uma referência serve a uma classe e, por isso, não pode conhecer o seu tamanho, as suas fontes nem a sua regra. Uma porcentagem de aderência não distingue um corte prudente de um buraco. Adiar compensa enquanto refazer custar menos que a mensalidade dos meses de espera, desde que nenhum dado se perca nesse tempo.

**Firme, por documento.** O modelo do NIST diz que não é a arquitetura de nenhum sistema, e a série avisa que não é posição oficial do instituto. O IBGE adaptou um modelo internacional e, na segunda versão, passou de 46 para 35 processos.

**Medido, com cautela.** Quem adota busca mais do que declara obter. A curva de aprendizado é a queixa mais comum na consultoria estudada. Entre sete referências gerais de dados, três cuidam de metadados. São percepções, um caso e uma revisão com critérios próprios.

**Aposta desta aula.** Que a ficha de desvios melhora as decisões seguintes. O caso da Océ mostra o problema que surge sem ela. Não achamos estudo que meça o ganho de tê-la.

## Três discussões abertas
**A referência causa qualidade, ou boas equipes usam referências?** A revisão de 2026 trata essa pergunta como a lacuna mais importante para quem trabalha na área [@ataei2026, p. 13]. *Como investigar:* medir tempo de decisão e defeitos antes da adoção, e comparar com uma unidade parecida que ainda não adotou. *Ameaça:* a unidade que adota primeiro costuma ser a mais animada.

**Quanto dura uma referência em um campo que muda depressa?** Um dos entrevistados da mesma revisão contou que a onda atual de inteligência artificial faz equipes descartarem referências estabelecidas e recomeçarem; os autores dizem que falta acompanhar isso ao longo do tempo [@ataei2026, p. 15, 20]. *Como investigar:* seguir as versões de uma referência pública e contar, a cada edição, quantas peças mudaram de nome, quantas mudaram de função e quantas sumiram. *O que mudaria a conclusão:* se as funções ficarem e só os nomes mudarem, a velocidade do campo é menor do que parece.

**Quem lê a referência daqui em diante?** Sete dos nove entrevistados ligaram o futuro delas a programas de inteligência artificial: como leitores que montam sistemas a partir do desenho, ou como a força que as torna velhas [@ataei2026, p. 20]. Se um programa vai montar o sistema a partir da referência, ele vai construir as dez caixas, porque ninguém lhe contou das outras. Esta última frase é inferência da aula, e dá um experimento barato: entregue a referência com e sem a ficha de desvios, e compare o que sai.

## O que faria esta aula mudar de conselho
Um estudo que acompanhasse cópias fiéis e adaptações por alguns anos e mostrasse as cópias com menos falhas e menos custo, mesmo em organizações pequenas. O argumento de quem copia é sério: peça padrão tem mais gente cuidando. Se os dados o confirmassem, o melhor conselho seria mudar o problema para caber no molde. Em alguns assuntos, como folha de pagamento, talvez já seja.

## Para a segunda-feira
1. Ache a referência que o seu projeto diz seguir. Anote o nome, a edição e a data. Se ninguém souber a edição, você já tem o primeiro desvio.
2. Escreva o seu número ao lado de três caixas do desenho.
3. Procure uma necessidade assinada que não tenha caixa. É a pergunta que ninguém fez.
4. Escolha a peça mais cara sem uso e pergunte quanto custa ligá-la depois, por escrito.
5. Preencha uma linha da ficha, com o campo "o que perdemos". Mostre a quem discordou da decisão.

E quando **não** fazer nada disto? Com uma fonte, uma pergunta e uma pessoa que lê a resposta, uma consulta agendada resolve, e a referência pede uma leitura de dez minutos, para não esquecer o acesso e a cópia de segurança. Volte a ela quando aparecer a segunda fonte ou a primeira auditoria.
