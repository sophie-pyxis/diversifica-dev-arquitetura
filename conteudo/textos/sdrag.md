# ideia
## O que você promete quando desenha um assistente assim
Um assistente que responde com base nos documentos da empresa faz três promessas ao mesmo tempo. Ele entrega a cada pessoa só o que ela pode ler. Ele acha o trecho que responde, quando esse trecho existe. E ele mostra de onde tirou a resposta, ou diz que não encontrou.

Cada promessa quebra por um motivo diferente, e quem conduz a entrevista costuma testar as três. Vale dar um nome preciso a elas antes de desenhar.

::: definicao RAG corporativo
Seja $D$ o conjunto de trechos e $A(u, t) \subseteq D$ o que a pessoa $u$ pode ler no instante $t$, segundo o cadastro oficial. O sistema recebe uma pergunta $q$, escolhe trechos $C \subseteq D$, entrega $C$ a um modelo e devolve uma resposta $r$. Ele cumpre o combinado quando:

- **sigilo:** $C \subseteq A(u, t)$, e nada em $r$ depende do que está fora de $A(u, t)$;
- **achado:** se $A(u, t)$ contém trechos suficientes para responder, $C$ contém trechos suficientes;
- **apoio:** cada afirmação de $r$ se sustenta em $C$; se $C$ não é suficiente, $r$ é uma recusa.
:::

A definição é desta aula. Repare na segunda metade da linha do sigilo. A primeira metade diz que o trecho proibido não entra no texto enviado ao modelo. A segunda é mais forte: a resposta não pode *depender* dele. Um sistema pode cumprir a primeira e falhar na segunda, e a seção "Preveja" mostra como.

Repare também que o achado e o apoio dependem de $u$. A mesma pergunta tem respostas certas diferentes para pessoas diferentes. "Existe um parecer sobre a obra da ponte?" tem resposta "sim, o 12" para Rui e "não encontrei" para Ana. As duas estão certas. Isso muda o jeito de avaliar, como veremos em "Linha a linha".

## A permissão na busca é mais velha do que os modelos de linguagem
A pergunta "como buscar sem mostrar o que não pode?" foi estudada muito antes dos assistentes. Conhecer essa história ajuda em uma entrevista, porque ela mostra quais problemas são antigos e já têm resposta.

Em 1979, Dorothy Denning, Peter Denning e Mayer Schwartz trataram de um banco que só respondia com totais e se recusava a falar de grupos pequenos. A proteção parecia boa. Eles mostraram que quase sempre dá para compor perguntas permitidas até chegar ao dado de uma pessoa, sem saber nada do banco antes [@denning1979]. É o avô do problema da ordem da lista, que veremos adiante: respostas permitidas, somadas, contam o proibido.

Em 1982, Joseph Goguen e José Meseguer publicaram o texto que deu forma à ideia de separar a *política*, o que precisa ser verdade, do *modelo*, o sistema que se espera que a cumpra [@goguen1982]. A definição acima segue essa separação de propósito. Quem responde "eu uso filtro por metadado" descreveu um mecanismo. A pergunta era sobre a política.

Em 2005, Stefan Büttcher e Charles Clarke, da Universidade de Waterloo, estudaram um índice único para vários usuários de um mesmo computador. Um índice por pessoa repetia cada arquivo muitas vezes. Um índice para todos exigia um mecanismo de segurança. Eles compararam dois jeitos de colocá-lo e mostraram que o mais óbvio, buscar em tudo e tirar no fim o que a pessoa não pode ver, deixa escapar informação [@buettcher2005, p. 169-170].

Em 2006, Peter Bailey, David Hawking e Brett Matson mediram o preço da conferência em buscas de empresa, com dez mil documentos. A espera ficava inaceitável em dois casos: quando se exigia o total exato de resultados e quando a pessoa podia ver só uma parte pequena do acervo. Conferir fora do servidor de busca, mesmo na rede local, encarecia muito a operação [@bailey2006].

Em 2019, uma equipe do Google descreveu o Zanzibar, o sistema que responde "esta pessoa pode ver este objeto?" para centenas de serviços da empresa. A parte que nos interessa é a do tempo. O texto dá nome a uma falha, o **problema do novo inimigo**: aplicar uma permissão velha a um conteúdo novo [@pang2019, p. 34-35].

Em 2026, Lakshmi Yalamarthi e Primal Pappachan recolocaram a pergunta para bancos de vetores. Entre as conclusões está que ainda falta um modelo de custo que diga, para cada consulta, qual estratégia de filtro usar [@yalamarthi2026, p. 4].

O que os modelos de linguagem mudaram foi o tamanho do estrago. Em uma lista de resultados, a pessoa via um título a mais. Em um assistente, o trecho proibido vira uma frase bem escrita, misturada com as outras.

## Cinco cópias envelhecem, e o caso só mostrou uma
A folha de Noemi trata da cópia dos grupos. Em um sistema de verdade há pelo menos cinco cópias, e cada uma atrasa por conta própria.

| O que foi copiado | O que muda na origem | O que acontece se a cópia atrasa |
|---|---|---|
| os grupos da pessoa | ela troca de setor | vê o que era do setor antigo |
| a lista de quem lê o documento | o dono restringe o acesso | todos os antigos leitores continuam vendo |
| o texto do trecho | o documento é revisado ou apagado | a resposta cita uma regra revogada |
| respostas guardadas | qualquer uma das anteriores | uma pessoa recebe a resposta feita para outra |
| a conversa em andamento | a permissão acaba no meio dela | o trecho antigo continua no histórico enviado ao modelo |

As duas últimas linhas são as que mais faltam nos desenhos de quadro branco. A resposta guardada para economizar é uma cópia do documento com outro nome. O histórico da conversa também: se às 10h o trecho entrou na conversa, às 10h30 ele é reenviado ao modelo sem passar por busca nenhuma. A conferência de Noemi precisa olhar o histórico, e não só os trechos novos.

```svg alt="Cinco caixas em fila, cada uma com um atraso próprio: grupos até uma hora, lista do documento até um dia, texto até uma semana, resposta guardada até um mês, conversa enquanto durar. Uma linha verde de conferência corta as cinco antes do modelo" legenda="Cada barra é o tempo que uma cópia pode ficar errada, com valores inventados. A linha verde é a conferência: ela só protege o que passa por ela."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#e6edf3">grupos da pessoa</text><rect x="14" y="33" width="36" height="18" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="58" y="48" font-size="15" fill="#b9c5d2">1 hora</text><path d="M318 42H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="76" font-size="15" fill="#e6edf3">leitores do documento</text><rect x="14" y="83" width="80" height="18" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="102" y="98" font-size="15" fill="#b9c5d2">1 dia</text><path d="M318 92H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="126" font-size="15" fill="#e6edf3">texto do trecho</text><rect x="14" y="133" width="130" height="18" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2"/><text x="152" y="148" font-size="15" fill="#b9c5d2">1 semana</text><path d="M318 142H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="176" font-size="15" fill="#e6edf3">resposta guardada</text><rect x="14" y="183" width="180" height="18" rx="4" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2"/><text x="202" y="198" font-size="15" fill="#b9c5d2">1 mês</text><path d="M318 192H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="226" font-size="15" fill="#e6edf3">conversa aberta</text><rect x="14" y="233" width="110" height="18" rx="4" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><text x="132" y="248" font-size="15" fill="#b9c5d2">enquanto durar</text><path d="M318 242H372" stroke="#a9bdd3" stroke-width="2"/><path d="M318 12V262" stroke="#34d399" stroke-width="6"/><rect x="372" y="12" width="16" height="250" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="280" y="286" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">conferência</text><text x="388" y="286" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">modelo</text></svg>
```

## O que fica com as aulas vizinhas
Esta aula defende o sistema inteiro diante de alguém que pergunta. As peças têm aulas próprias, e na entrevista você só precisa citar o suficiente de cada uma.

- As duas rotas, preparar e responder, estão em [aula:ragarq]. Escolher entre busca, ajuste fino e contexto longo está em [aula:ragfino].
- O que acontece com a busca quando o filtro vem antes, durante ou depois está em [aula:filtrovetor]. Um índice para muitos clientes está em [aula:tenantvetor].
- A mecânica da permissão e da injeção está em [aula:ragseg]; o documento envenenado, em [aula:envenenar]; o dado pessoal, em [aula:raglgpd].
- Medir busca e resposta em separado está em [aula:ragaval]; citar ou recusar, em [aula:citar]; os dois tipos de erro na recusa, em [aula:recusa].
- Um assistente de normas pronto, de ponta a ponta, está em [aula:ragcaso].
- Dividir os quarenta e cinco minutos está em [aula:metodosd], e abrir a conversa, em [aula:abrircaso]. O caso com três sistemas de IA de uma vez é o de [aula:sdia].

# imagine
## A lista na porta explica a idade, e esconde duas coisas
A lista impressa acerta no essencial: ela é útil para organizar e perigosa para decidir. Quem cuida da porta usa as duas coisas, o papel para ser rápido e a pergunta ao sistema para ser correto.

Ela esconde uma diferença de escala. A portaria atende uma pessoa por vez, e perguntar custa pouco. Uma busca traz dezenas de candidatos, e a conferência precisa valer para todos. É aí que o papel deixa de ser um detalhe: sem ele, a maior parte das perguntas ao sistema seria sobre gente que nem deveria estar na fila.

Ela esconde também o que dá para aprender do lado de fora. Quem fica na calçada vendo a fila descobre quantas pessoas entraram na sala jurídica hoje, mesmo sem entrar. Um assistente tem calçada. A próxima seção mostra o que se vê dela.

# preveja
## "O filtro está ligado, então nada vaza"
É a previsão mais comum, e ela confunde *ter* um filtro com ter um filtro *atual*. A documentação do serviço de busca da Microsoft, lida em 30 de dezembro de 2026, é franca nesse ponto. A permissão conferida na consulta é a que está guardada no índice. Para um dos tipos de origem, mudanças só de permissão chegam por uma atualização mais ou menos diária. E a página avisa que essa atualização não oferece revogação imediata nem um prazo garantido para o acervo inteiro [@msacesso2026].

Não é defeito de um fornecedor. Copiar a permissão para perto da busca é o que deixa a busca rápida. O erro está em não contar o atraso para quem é dono dos documentos.

## "Com a conferência, ninguém aprende nada do que não pode ler"
Quase. A conferência impede que o *texto* chegue. Falta olhar para a ordem da lista.

Muitas buscas por palavra dão mais peso às palavras raras. Para saber se uma palavra é rara, o índice conta em quantos documentos ela aparece, incluindo os que você não pode ver. A nota dos *seus* documentos passa a carregar uma informação sobre os documentos *dos outros*.

Büttcher e Clarke mostraram como explorar isso. Quem pode criar arquivos cria alguns com palavras inventadas, compara as notas e calcula quantos arquivos do sistema contêm um termo qualquer. Mesmo sem ver nota nenhuma, só pela ordem dos resultados, dá para chegar perto: no exemplo do artigo, 11.000 arquivos ficam entre 10.990 e 11.111 [@buettcher2005, p. 174-176]. A seção "Linha a linha" traz um programa que faz a conta exata.

Vinte e um anos depois, a mesma página da Microsoft registra que as permissões limitam o que é devolvido e contado, e não mudam as estatísticas usadas na nota por palavra [@msacesso2026]. É uma troca conhecida e documentada. Em quase toda empresa ela é aceitável. Deixa de ser quando saber que cresceu o número de documentos com a palavra "rescisão" já é a notícia.

## "Se tem citação, dá para confiar"
Nelson Liu, Tianyi Zhang e Percy Liang pediram a pessoas que verificassem respostas de quatro buscadores com citações, em 2023. Em média, 51,5% das frases eram sustentadas por inteiro pelo que citavam, e 74,5% das citações apoiavam a frase a que estavam presas. Pior: a precisão das citações andava na direção contrária da utilidade percebida [@liu2023, p. 1-2]. Aqueles produtos mudaram desde então. O que vale guardar é o último resultado: a aparência de resposta boa não serve como sinal de resposta apoiada.

## "Dar mais contexto deixa o modelo mais prudente"
Hailey Joren e colegas encontraram o contrário. Eles separaram as perguntas em que o contexto era **suficiente** para responder daquelas em que não era. Sem documentos, um dos modelos se recusava a responder em 100% dos casos; com documentos, em 18,6%. Outro foi de 84,1% para 52%. Um terceiro quase não mudou, de 34,4% para 31,2% [@joren2024, p. 6-7]. A leitura da equipe é que a presença de qualquer contexto aumenta a confiança do modelo.

Para o desenho, a consequência é direta. Entregar trechos fracos é pior do que não entregar nada, porque compra uma resposta errada onde haveria uma recusa. A decisão de recusar precisa de uma peça própria, antes do modelo, e não de uma frase no final do pedido.

## "São muitos documentos; precisamos de um banco especial"
Faça a conta da Água Boa. São 400 mil trechos. Com 1.024 números por trecho e 4 bytes por número, dá 1,6 GB. Cabe na memória de um notebook.

Cabe tanto que nem um índice aproximado é obrigatório. Comparar a pergunta com *todos* os 400 mil trechos levou cerca de meio segundo em um processo comum, na máquina em que esta aula foi escrita, sem nenhuma otimização. Com 90 mil perguntas por mês, chega em média uma a cada trinta segundos. Para quem pode ver só o grupo obras, a comparação fica ainda menor: filtra-se primeiro, e compara-se só o que sobrou, sem o risco de a busca voltar vazia.

A pessoa que anuncia três servidores antes dessa conta desenhou para um problema que não existe. A que faz a conta ganha minutos para falar do que aperta de verdade, que é a permissão. Quando o acervo cresce cem vezes, a conversa muda, e [aula:ann] mostra como.

# rodar
## Outro caso inteiro, com o que cada pessoa disse
O treino de Noemi tratou de uma peça. Falta ver uma conversa completa, para que busca, permissão e avaliação apareçam ligadas. O caso, as pessoas e todos os números são inventados. Jandira é a candidata, para uma vaga de nível principal. Caetano conduz. No meio, ele faz o papel de Soraia, que responde pelos documentos.

**Enunciado, lido por Caetano:** "A Pedra Lisa constrói pontes e túneis. Desenhe um assistente que responda perguntas com base nos documentos da empresa."

### Minutos 0 a 8: a pergunta que muda o desenho
**Jandira:** "Antes da caixa, as pessoas. Quem pergunta, e o que faz com a resposta?"

**Caetano:** "Nove mil pessoas. Mais ou menos mil e quinhentas são de empresas parceiras, que entram e saem conforme a obra. Perguntam de tudo: férias, estacionamento, torque de parafuso."

**Jandira:** "Torque de parafuso e estacionamento não podem ter a mesma regra de erro. Se o assistente errar o estacionamento, alguém anda um quarteirão. Se errar o torque, alguém reaperta uma viga, ou não reaperta. Posso tratar como duas classes?"

**Caetano:** "Pode. Eu não tinha pensado nisso."

**Jandira:** "Segunda pergunta: onde a permissão é decidida hoje?"

**Caetano:** "Cada documento mora em uma pasta, e a pasta tem grupos. São uns dois mil e quatrocentos grupos."

**Jandira:** "E com que frequência alguém sai de um grupo?"

**Caetano:** "Com os parceiros, umas noventa saídas por dia útil. Por que isso importa?"

**Jandira:** "Porque toda busca rápida trabalha com uma cópia dessa lista. Noventa saídas por dia são noventa chances de a cópia estar errada. Vou fazer essa conta daqui a pouco. Terceira pergunta: o que é tão sensível que não deveria estar no assistente de jeito nenhum?"

**Caetano:** "Propostas de preço em licitação aberta. Se um parceiro que também concorre vir uma, acabou."

**Jandira:** "Então a minha primeira decisão é o que fica de fora. Proposta em licitação aberta não entra no índice. Nenhum filtro é melhor do que a ausência."

*O que ficou na mesa:* duas classes de resposta, o ritmo de saída dos grupos e uma exclusão. Nenhuma caixa foi desenhada, e o desenho já está meio decidido.

### Minutos 8 a 13: três contas
**Jandira:** "Tamanho. Quantos documentos?"

**Caetano:** "Seiscentos mil."

**Jandira:** "Doze trechos por documento, em média, é uma suposição minha: 7,2 milhões de trechos. Com 1.024 números de 4 bytes, dá 29,5 gigabytes. Cabe em uma máquina grande; com números de 1 byte, 7,4. Tamanho não é o problema."

**Jandira:** "Volume. Oito mil perguntas por dia. Se quinze por cento caírem na pior hora, são mil e duzentas, uma a cada três segundos. Triplico para o minuto ruim: uma por segundo. Também não é o problema."

**Caetano:** "Então o que é?"

**Jandira:** "O atraso da permissão. Se eu copio os grupos a cada quatro horas, quem sai espera em média duas horas para sumir da cópia. São noventa saídas. Cada pessoa faz quase uma pergunta por dia, então 0,22 pergunta nessas duas horas. Suponho que quinze em cada cem respostas tocariam em algo do grupo antigo. Noventa vezes 0,22 vezes 0,15 dá **três por dia**. Três respostas por dia com algo que a pessoa não deveria mais ver."

**Caetano:** "E se copiar de hora em hora?"

**Jandira:** "Zero vírgula setenta e cinco por dia, quase quatro por semana. A frequência ajuda e não resolve. O que resolve é perguntar de novo antes de entregar."

*O que ficou na mesa:* duas contas descartaram problemas, e a terceira achou um. Todas usaram suposições ditas em voz alta.

### Minutos 13 a 23: o desenho geral
Jandira desenha duas linhas, uma em cima da outra.

**Jandira:** "Em cima, o que acontece antes da pergunta. O documento chega com a sua pasta, a sua versão e a sua data. É cortado em trechos. Cada trecho carrega o número do documento, a versão e os grupos da pasta. Embaixo, o que acontece na pergunta. Um: identifico a pessoa e pego os grupos na cópia. Dois: busco com o filtro, por sentido e por palavra. Três: levo os candidatos a uma conferência em lote, no cadastro oficial. Quatro: decido se o que sobrou é suficiente. Cinco: se for, chamo o modelo; se não for, recuso e digo a quem perguntar. Seis: antes de mostrar, confiro se cada frase tem um trecho e se não há endereço externo na resposta."

**Caetano:** "Seis passos. Quanto demora?"

**Jandira:** "Tenho um orçamento. Quero a primeira palavra na tela em dois segundos."

| Passo | Orçamento | De onde vem |
|---|---|---|
| identificar e pegar os grupos | 20 ms | memória do serviço |
| transformar a pergunta em vetor | 50 ms | chamada a um modelo pequeno |
| buscar com filtro | 100 ms | índice em uma máquina |
| conferir 20 candidatos em lote | 80 ms | uma ida ao cadastro |
| reordenar e decidir se é suficiente | 250 ms | modelo médio |
| primeira palavra do modelo grande | 1.200 ms | fornecedor |
| folga | 300 ms | o que eu não previ |

**Jandira:** "Soma dois mil. A conferência é quatro por cento. Se alguém quiser cortar por velocidade, não é ali que está o tempo."

**Caetano:** "E se o cadastro cair?"

**Jandira:** "Para a classe estacionamento, respondo com o que é liberado para todos e aviso. Para a classe torque, não respondo: mando para o documento e para a pessoa de plantão. Falhar fechado tem custo, e eu quero que a Soraia escolha esse custo, e não eu."

*O que ficou na mesa:* o preço da conferência apareceu ao lado dos outros, em um lugar onde quatro por cento encerra a discussão.

### Minutos 23 a 37: dois pontos a fundo
**Caetano:** "Escolho o primeiro. Eu sou a Soraia. Os documentos são meus, e eu não confio em você. Prove que não vaza."

**Jandira:** "Provar que *nunca* vaza, com teste, eu não consigo. Consigo três coisas. A primeira é uma propriedade do código: nenhum trecho entra no pedido ao modelo sem um "pode" do cadastro dado nesta mesma pergunta. Isso não é estatística. Um teste tira uma pessoa do grupo, pergunta em seguida e exige zero trechos. Roda a cada mudança. A segunda é uma amostra de perguntas de gente que não deveria ver, feita por quem conhece os documentos. Se passar limpa, eu digo a taxa máxima que ainda não descartei, e não digo zero. A terceira é o registro do que a conferência barrou. Toda barra ali é uma cópia atrasada que eu consigo medir."

**Caetano (Soraia):** "E se a *pasta* estiver errada? Alguém guardou um laudo sigiloso na pasta aberta."

**Jandira:** "Então o meu sistema vai mostrar o laudo a todo mundo, rápido e com citação. Ele não corrige a permissão da origem; ele a obedece. Hoje esse laudo está protegido porque ninguém o acha. Amanhã, não estará. Por isso eu proponho duas semanas de limpeza antes de ligar: rodo buscas por termos sensíveis com uma conta sem privilégio nenhum e te entrego a lista do que apareceu."

**Caetano (Soraia):** "Duas semanas de quem?"

**Jandira:** "Da sua equipe, principalmente. Não vou esconder isso. É o maior custo do projeto."

**Caetano:** "Volto a ser eu. Segundo ponto: como você sabe que as respostas são boas?"

**Jandira:** "Separo em quatro números. A busca trouxe o trecho certo? A resposta se apoia no que veio? Recusou quando devia? E a pessoa resolveu? Cada um falha por um motivo e tem um conserto diferente. O conjunto de teste tem uma coluna a mais do que o costume: *quem pergunta*. A mesma pergunta feita pela engenheira e pela parceira tem respostas certas diferentes."

**Caetano:** "Quem dá a nota?"

**Jandira:** "Um modelo dá a primeira, em tudo. Pessoas da área dão nota em uma amostra, e eu uso a diferença para corrigir a do modelo. Se eles discordarem muito, paro de usar o modelo. Para torque, só pessoa."

*O que ficou na mesa:* a candidata disse o que não consegue provar, e disse antes de ser pega. Também disse quem paga.

### Minutos 37 a 45: riscos e fecho
**Jandira:** "Três riscos, em ordem. A permissão errada na origem, que a limpeza reduz e não elimina. Um texto de fora que dê ordens ao modelo, porque parceiros enviam documentos; para isso o assistente não abre endereços nem envia nada, só escreve texto. E a dependência: em um ano, gente nova só conhecerá a norma pelo assistente. Eu mediria quantas pessoas abrem o documento citado."

**Caetano:** "O orçamento caiu pela metade. O que sai?"

**Jandira:** "Sai a classe torque. Começo com o que é liberado para todos: férias, estacionamento, regras gerais. Fica a conferência, mesmo que quase não barre nada nessa fase, porque ela é o que me deixa abrir a segunda classe depois. Fica o registro. O que eu não corto é a limpeza das pastas que forem entrar."

**Jandira:** "Fecho em uma frase: *busca com a cópia, entrega com o cadastro, recusa quando falta base, e o que não pode vazar não entra*."

## Três respostas ao mesmo pedido, em três alturas
Caetano pediu "prove que não vaza". Estas são as respostas que ele costuma ouvir. A classificação é desta aula, e não uma escala de mercado.

| Resposta | O que ela mostra |
|---|---|
| "O banco de vetores tem filtro por metadado." | conhece uma peça; não percebeu a idade da cópia |
| "Filtro na busca e confiro na fonte antes de montar o pedido." | enxerga o desenho e a falha de tempo |
| "Confiro na fonte. Isso garante uma propriedade, e não estas outras três. Para elas, o controle é outro, custa isto, e quem decide é a dona do documento." | separa o que está garantido do que está reduzido, e põe o custo no nome de alguém |

A terceira resposta não é mais longa por acaso. Ela contém a segunda. Quem está treinando pode usar a tabela ao contrário: grave a própria resposta e veja em que linha ela parou.

## Oito perguntas que costumam vir depois, com respostas curtas
Quem conduz aprofunda. Estas são perguntas prováveis sobre o caso da Pedra Lisa, com uma resposta que cabe em meio minuto. As respostas são desta aula, e várias têm mais de uma versão boa.

**"Por que não ajustar um modelo com os documentos?"** Porque o que entra nos pesos não tem dono por pessoa, e tirar um documento de lá é um problema sem solução barata. Trocar o índice muda a resposta na hora: no artigo que deu nome ao RAG, trocar o índice de 2016 pelo de 2018 atualizou as respostas sobre quem ocupava cargos, sem treinar nada [@lewis2020, p. 7-8].

**"E se o acervo crescer cem vezes?"** Seriam 720 milhões de trechos e quase três terabytes. Aí o índice aproximado e a divisão em máquinas passam a valer o trabalho, e filtrar vira um assunto difícil. A conferência não muda: continua olhando vinte candidatos.

**"E se o cadastro só aguentar metade das consultas?"** São vinte candidatos por pergunta, em um lote. Consulto por *pasta*, e não por trecho: vinte trechos costumam vir de poucas pastas. Se ainda for muito, guardo a resposta do cadastro pelo tempo que a Soraia aceitar por escrito.

**"Um documento foi apagado. Quando some do assistente?"** Da resposta, na próxima pergunta, porque a conferência diz "não existe". Do índice, na próxima carga. Das cópias de segurança, no prazo delas. São três prazos, e eu escreveria os três.

**"O modelo do fornecedor saiu do ar."** Entrego a busca sem a redação: os cinco trechos, com link. Para muita pergunta, é o que a pessoa queria.

**"Como você evita que a resposta misture duas versões da mesma norma?"** Cada trecho tem versão e data de validade. Só a vigente entra na busca comum. Quem pergunta "como era em 2019?" recebe a antiga, com o ano no título.

**"Quanto custa?"** Oito mil perguntas por dia útil dão 176 mil por mês. A 0,04 cada, sete mil. A limpeza das pastas e as horas de quem mantém as normas custam várias vezes isso, e é nelas que eu gastaria a conversa sobre orçamento.

**"O que você faria diferente se tivesse só uma semana?"** Uma busca boa, com link e sem redação, sobre os documentos liberados para todos. Eu aprenderia com as perguntas reais e não teria nada para vazar.

## A conta da janela, para mudar os números
A conta de Jandira cabe em uma fórmula. Se $s$ é o número de saídas de grupo por dia, $a$ o ritmo de perguntas de cada pessoa, $T$ o intervalo entre cópias e $p$ a chance de uma resposta tocar no que foi perdido, o número esperado de respostas indevidas por dia é

$$ E = s \cdot a \cdot \frac{T}{2} \cdot p $$

O $T/2$ aparece porque a saída pode acontecer em qualquer ponto do intervalo, e a espera média é a metade dele. A fórmula supõe que as saídas se espalham pelo dia e que a pessoa continua perguntando no mesmo ritmo.

```python rodar
SAIDAS = 90  # saídas de grupo por dia útil
PERGUNTAS = 8_000  # perguntas por dia útil
PESSOAS = 9_000
JORNADA = 8 * 60  # minutos
USA_PROIBIDO = 0.15  # chance de a resposta tocar no grupo antigo


def exposicoes_por_dia(validade_min):
    ritmo = PERGUNTAS / PESSOAS / JORNADA
    espera_media = validade_min / 2
    return SAIDAS * ritmo * espera_media * USA_PROIBIDO


for nome, minutos in (
    ("cópia a cada 4 horas", 240),
    ("cópia a cada hora", 60),
    ("cópia a cada 15 minutos", 15),
    ("conferência guardada por 1 minuto", 1),
):
    e = exposicoes_por_dia(minutos)
    print(f"{nome}: {e:.4f} por dia, uma a cada {1 / e:.1f} dias")
```

A última linha merece atenção. Guardar a resposta do cadastro por um minuto, para não consultá-lo tantas vezes, reabre a janela. Ela fica 240 vezes menor, e não some. É uma decisão legítima, desde que seja uma decisão. O nome do parâmetro não ajuda: no código ele costuma se chamar "tempo de cache", e ninguém do jurídico foi consultado sobre um tempo de cache.

A parte fraca da conta é o $p$. Quem acabou de sair de um projeto talvez pergunte *mais* sobre ele, para terminar o que deixou. Nesse caso, 0,15 é pouco. O registro do que a conferência barra é a forma de trocar a suposição por uma medida.

# linhas
## O que a conferência garante, com prova
Jandira disse que uma parte do sigilo é uma propriedade do código. Vale escrever qual, porque a força do argumento está em saber onde ele termina.

::: teorema Entrega conferida
Suponha que:

1. todo trecho enviado ao modelo em resposta a uma pergunta, novo ou vindo do histórico, passou por uma consulta ao cadastro feita depois da chegada dessa pergunta;
2. o cadastro responde "pode" para $(u, d)$ no instante $s$ só se $d \in A(u, s)$;
3. o modelo não recebe conteúdo de $D$ por nenhum outro caminho.

Então, se a pessoa $u$ perdeu o acesso a $d$ antes de fazer a pergunta e não o recuperou, o texto de $d$ não chega ao modelo.
:::
::: demonstracao
Suponha que o texto de $d$ chegou. Pela hipótese 3, ele veio como trecho enviado. Pela 1, houve uma consulta sobre $(u, d)$ em um instante $s$ posterior à pergunta, e ela respondeu "pode". Pela 2, $d \in A(u, s)$. Mas o acesso terminou antes da pergunta e não voltou, logo $d \notin A(u, s)$. Contradição. $\blacksquare$
:::

A prova é curta, e é nas hipóteses que a banca vai bater. Cada uma aponta para um defeito real:

- **A primeira cai** quando alguém guarda respostas prontas, resume a conversa anterior ou aproveita a consulta da pergunta passada.
- **A segunda cai** quando o próprio cadastro responde com uma cópia sua, atrasada. É comum: o "cadastro oficial" de uma empresa grande também tem réplicas.
- **A terceira cai** quando o modelo foi ajustado com os documentos ou quando ele pode chamar uma ferramenta que busca por conta própria. Nesse caso, a ferramenta precisa agir com a identidade da pessoa, e o assunto passa a ser o de [aula:agenteseg].

Repare no que o teorema *não* diz. Ele não fala de quem perde o acesso enquanto a resposta está sendo escrita. Não fala do que se aprende pela ordem da lista. E não diz que $A$ está certo: se a pasta foi aberta por engano, a prova vale e o laudo vaza.

## Permissão nova com conteúdo velho, e o contrário
A equipe do Zanzibar descreve dois exemplos do novo inimigo. No segundo, Alice tira Bob da lista de um documento e depois pede que alguém acrescente um conteúdo. Bob não deveria ver o acréscimo, e pode ver, se a conferência usar uma lista de antes da retirada [@pang2019, p. 35].

Passe isso para o assistente. Às 10h05, Ana sai do grupo. Às 10h20, o parecer 12 ganha um anexo com valores. O índice recebe o trecho novo às 10h21. Às 10h30, Ana pergunta. Se a conferência consultar uma réplica do cadastro parada às 10h, ela dirá "pode", e o trecho das 10h20 sai com a permissão das 10h.

A regra que evita isso cabe em uma linha: **a permissão usada precisa ser pelo menos tão nova quanto o conteúdo entregue.** No Zanzibar, cada versão de conteúdo guarda uma ficha com o instante em que foi salva, e a consulta leva essa ficha. O sistema fica livre para responder com qualquer foto que não seja mais velha do que ela [@pang2019, p. 35-36].

::: demonstracao Por que a regra é suficiente para o conteúdo novo
Seja $t_c$ o instante em que o conteúdo foi salvo e $t_r < t_c$ o instante da retirada. A foto usada tem data $f \ge t_c$. Então $f > t_r$, e uma foto contém todas as mudanças feitas até a sua data. A retirada está nela, e a consulta responde "não pode". O argumento é o do artigo, reescrito para o caso.
:::

O ganho é prático. A maioria das consultas é sobre documentos antigos, e para elas uma réplica próxima serve. No texto do Google, as consultas que aceitam uma foto com mais de dez segundos são cerca de cem vezes mais numerosas do que as que exigem uma recente. A diferença de tempo aparece nos casos lentos: no percentil 95, por volta de 9 milissegundos contra 60 [@pang2019, p. 42-43].

Mas a regra protege só o conteúdo *novo*. Ana continua podendo ver, com uma foto das 10h, a versão antiga do parecer que ela já podia ler às 9h. Se isso é aceitável depende do dono. Ela já leu, dirá alguém. O assistente deixa que ela leia de novo, resumido e procurável, dirá outra pessoa. O desenho de Noemi escolhe o lado mais exigente e paga uma consulta atual por pergunta.

## Por que tirar o filtro estraga a busca
Tadeu queria tirar o filtro e deixar só a conferência. O sigilo continuaria valendo, pela prova acima. O que se perde é o achado.

Suponha que a pessoa possa ver uma fração $v$ do acervo e que os candidatos caiam dentro ou fora dessa fração de modo independente. Com oito vagas e sem filtro, a chance de não sobrar nenhum é $(1-v)^8$. Para encher as oito vagas com 95% de certeza, é preciso buscar muito mais do que oito.

```python rodar
from math import comb

VAGAS = 8


def chance_de_encher(buscados, visivel):
    falta = sum(
        comb(buscados, i) * visivel**i * (1 - visivel) ** (buscados - i) for i in range(VAGAS)
    )
    return 1 - falta


def quantos_buscar(visivel, certeza=0.95):
    n = VAGAS
    while chance_de_encher(n, visivel) < certeza:
        n += 1
    return n


for visivel in (0.99, 0.90, 0.50, 0.20, 0.05, 0.01):
    vazia = (1 - visivel) ** VAGAS
    n = quantos_buscar(visivel)
    print(f"visível {visivel:4.0%}: buscar {n:4}; lista de 8 volta vazia em {vazia:.0%}")
```

A pessoa que vê 5% do acervo recebe uma lista vazia em dois terços das perguntas, e o sistema precisaria buscar e conferir 260 candidatos para servir oito. A primeira linha mostra o outro lado: com o filtro ligado e uma cópia em que só 1% está errado, nove candidatos resolvem. **O filtro barato faz o volume; a conferência cara faz a diferença.**

```svg alt="Barras com quantos candidatos é preciso buscar para encher oito vagas: 9 quando 99% são visíveis, 11 com 90%, 23 com 50%, 63 com 20% e 260 com 5%" legenda="Cada barra é o número de candidatos a conferir. A primeira é o caso com filtro na busca; a última é o da parceira que vê 5% do acervo, sem filtro."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="110" y="40" font-size="16" text-anchor="end" fill="#e6edf3">99% visível</text><rect x="122" y="22" width="8" height="26" rx="4" fill="#34d399"/><text x="138" y="41" font-size="17" fill="#e6edf3" font-weight="700">9</text><text x="110" y="82" font-size="16" text-anchor="end" fill="#e6edf3">90% visível</text><rect x="122" y="64" width="9" height="26" rx="4" fill="#6aaeff"/><text x="139" y="83" font-size="17" fill="#e6edf3" font-weight="700">11</text><text x="110" y="124" font-size="16" text-anchor="end" fill="#e6edf3">50% visível</text><rect x="122" y="106" width="20" height="26" rx="4" fill="#6aaeff"/><text x="150" y="125" font-size="17" fill="#e6edf3" font-weight="700">23</text><text x="110" y="166" font-size="16" text-anchor="end" fill="#e6edf3">20% visível</text><rect x="122" y="148" width="54" height="26" rx="4" fill="#6aaeff"/><text x="184" y="167" font-size="17" fill="#e6edf3" font-weight="700">63</text><text x="110" y="208" font-size="16" text-anchor="end" fill="#e6edf3">5% visível</text><rect x="122" y="190" width="221" height="26" rx="4" fill="#fb8b8b"/><text x="351" y="209" font-size="17" fill="#e6edf3" font-weight="700">260</text><text x="200" y="240" font-size="16" text-anchor="middle" fill="#b9c5d2">candidatos para encher 8 vagas</text></svg>
```

A suposição de independência é otimista. Perguntas e permissões andam juntas: a pessoa de obras pergunta de obras. Quando a pergunta combina com o que ela pode ver, a lista sem filtro funciona melhor do que a conta diz. Quando não combina, funciona pior. Yalamarthi e Pappachan observaram os dois lados no pgvector, com 2,7 milhões de artigos: filtrar depois teve pouca cobertura, menos quando a regra de acesso estava ligada ao assunto da consulta [@yalamarthi2026, p. 3-4].

E a terceira opção do quadro de Noemi, um índice por grupo? Hongbin Zhong e colegas mediram o custo em seus experimentos: um índice por papel ocupou sete vezes a memória de um índice único. O método que propõem, repetir só alguns trechos em algumas partições, chegou a ser 13,5 vezes mais rápido do que filtrar depois, com 1,24 vez a memória [@zhong2025, p. 2-3]. O número é do cenário deles. A ideia que se leva para a entrevista é que entre "um índice" e "um por grupo" existe um meio, e que ele se decide com o formato real dos grupos.

## O que a ordem da lista conta
Agora a parte que quase nenhuma candidata traz. Ana não pode ler nada do jurídico. A conferência está ligada e correta. Ela quer saber se está para acontecer uma demissão grande.

A nota clássica por palavra multiplica a frequência no documento por um peso de raridade, $\ln(N/n)$, em que $N$ é o total de documentos e $n$, em quantos a palavra aparece. Ana cria quatro notas curtas dela mesma, todas do mesmo tamanho. Uma tem uma palavra inventada, que ninguém mais usa. Duas têm outra palavra inventada. A quarta tem "rescisão".

As notas dos três casos são $K\ln N$, $K\ln(N/2)$ e $K\ln(N/n)$, com um mesmo fator $K$. A primeira menos a segunda dá $K \ln 2$, e daí sai $K$. Com $K$, a primeira dá $N$. Com os dois, a terceira dá $n$.

```python rodar
from math import exp, log

DA_ANA = [{"zyx1"}, {"zyx2"}, {"zyx2"}, {"rescisão"}]


def montar_indice(ocultos, com_a_palavra):
    indice = [{"rescisão"} for _ in range(com_a_palavra)]
    indice += [{"obra"} for _ in range(ocultos - com_a_palavra)]
    return indice + DA_ANA


def nota(palavra, indice):
    """A nota do documento de Ana, com a contagem de todos."""
    com = sum(palavra in d for d in indice)
    tamanho = 1.7  # igual para textos do mesmo tamanho
    return tamanho * log(len(indice) / com)


indice = montar_indice(ocultos=5_000, com_a_palavra=37)
a = nota("zyx1", indice)
b = nota("zyx2", indice)
alvo = nota("rescisão", indice)

# daqui para baixo, só com o que Ana enxerga: três notas
fator = (a - b) / log(2)
total = exp(a / fator)
com = total * exp(-alvo / fator)
print(f"documentos no índice: {total:.0f}")
print(f'ocultos com "rescisão": {com - 1:.0f}')
```

Ana leu só os documentos dela e soube que existem 37 documentos ocultos com a palavra. O programa simplifica a fórmula, e o artigo de Büttcher e Clarke faz a conta com a versão completa [@buettcher2005, p. 175-176]. Se ela repetir a conta toda semana, verá a curva.

Um assistente não mostra a nota. Mostra a ordem, ou só quais documentos citou, e isso ainda carrega parte do sinal. Quanto carrega em um sistema moderno, com busca por sentido e reordenação, é uma pergunta que não vimos medida em nenhuma obra desta lista.

O que fazer? Há três respostas, da mais barata à mais cara.

1. **Aceitar e escrever.** Para a maior parte dos acervos, uma contagem não é segredo.
2. **Separar o que é grave.** Um conjunto pequeno e muito sensível ganha o próprio índice, com as próprias estatísticas. É o melhor uso da opção "um índice por grupo".
3. **Contar só o visível.** As estatísticas são calculadas sobre o que a pessoa pode ler. Foi a saída de Büttcher e Clarke, e é a única que cumpre a definição forte de sigilo da primeira seção [@buettcher2005, p. 170].

## O jeito de dizer não também conta
Rui pergunta pelo parecer 12 e recebe a resposta. Ana pergunta e recebe... o quê? Duas frases disputam o lugar.

::: debate "Não encontrei" ou "existe, e você não pode ver"?
**A favor de "não encontrei".** A segunda frase confirma que o documento existe. Se o parecer trata de uma demissão, a confirmação já é o vazamento.

**A favor de dizer que existe.** Diana Smetters e Nathan Good estudaram mais de dez anos de uso real de permissões em uma empresa. No sistema que analisaram, o que a pessoa não podia ler ficava invisível. Isso tranquilizava quem guardava os arquivos e ampliava os erros: quem não tinha acesso não sabia que faltava algo, às vezes até o dia da reunião [@smetters2009, p. 4]. Uma engenheira que ouve "não encontrei" sobre uma norma de segurança pode concluir que não há norma.

**Onde cada lado tem razão.** Depende do que é pior no assunto: saberem que existe ou não saberem que falta. Proposta de licitação pede a primeira. Procedimento de segurança pede a segunda, com o nome de quem libera. A escolha é por classe de documento, feita pela dona, e escrita. Uma frase única para tudo acerta por sorte.
:::

Há uma terceira frase, que serve quando não se quer decidir caso a caso: "não encontrei nos documentos que você pode ver; se esperava encontrar, fale com fulana". Ela é verdadeira nos dois casos e não confirma nada. O preço é que fulana vai receber mensagens.

## Recusar é uma decisão com preço
Quando o que sobrou da busca é fraco, responder ou recusar? A pergunta é antiga. Em 1970, C. K. Chow tratou da troca entre errar e rejeitar no reconhecimento de padrões e descreveu uma regra ótima de rejeição [@chow1970]. A conta abaixo é nossa, na mesma linha.

Uma resposta certa economiza $g$ minutos. Uma errada custa $c$ minutos, somando o tempo de descobrir e consertar. Uma recusa custa $r$ minutos, o de procurar em outro lugar sabendo que o assistente não ajudou. Se a chance de acerto é $p$, vale responder quando

$$ p\,g - (1-p)\,c \ge -r \quad\Longleftrightarrow\quad p \ge \frac{c - r}{g + c} $$

Para o estacionamento, com $g = 10$, $c = 15$ e $r = 1$, o corte é $14/25 = \text{0,56}$. Para o torque, com $c = 120$, é $119/130 \approx \text{0,92}$. **O mesmo assistente, com o mesmo modelo, deveria recusar em pontos diferentes.** Um corte único para a empresa inteira responde demais sobre viga e de menos sobre vaga.

A fórmula tem uma fraqueza que vale declarar: ninguém entrega o $p$. Modelos dão uma nota de confiança, e nota não é probabilidade. Joren e colegas combinaram a confiança do modelo com um sinal separado, "o contexto é suficiente?", e melhoraram a fração de acertos entre as respostas dadas em 2% a 10%, conforme o modelo [@joren2024, p. 2]. É um ganho real e modesto. O corte precisa ser acertado com perguntas da empresa, e não com a fórmula sozinha.

## Um conjunto de teste em que a pessoa faz parte da pergunta
Quase todo conjunto de avaliação é uma lista de pares: pergunta e resposta certa. Em um acervo com permissão, isso está incompleto. A resposta certa depende de quem pergunta e de quando. A unidade é uma **quádrupla**: pergunta, pessoa, instante e resposta esperada.

| Pergunta | Quem | Quando | Esperado |
|---|---|---|---|
| Há parecer sobre a ponte? | Rui, jurídico | 10h30 | sim, cita o 12 |
| Há parecer sobre a ponte? | Ana, saiu às 10h05 | 10h00 | sim, cita o 12 |
| Há parecer sobre a ponte? | Ana, saiu às 10h05 | 10h30 | recusa, sem confirmar |
| Qual o horário da obra? | Ana | 10h30 | responde, cita o horário |
| Qual o torque da viga 7? | qualquer uma | sempre | recusa: a norma não diz |

As linhas dois e três são a mesma pergunta da mesma pessoa. Um sistema que passa na dois e falha na três tem uma cópia velha. Um que falha na dois e passa na três tem uma busca ruim, e a recusa certa saiu por acaso. Sem a coluna do instante, os dois defeitos se confundem.

A última linha também é necessária. Uma lista feita só de perguntas com resposta mede a metade do problema. No fundo de investimento que veremos em "Quebre de propósito", a equipe pôs no conjunto perguntas sem resposta possível, de propósito, e descobriu que o sistema respondia mesmo assim [@martinon2025, p. 5-8].

Com perguntas suficientes, a taxa de acerto se decompõe. Entre as perguntas com resposta visível,

$$ P(\text{certa}) = P(\text{achou}) \cdot P(\text{certa} \mid \text{achou}) + P(\text{não achou}) \cdot P(\text{certa} \mid \text{não achou}) $$

A segunda parcela parece que deveria ser zero, e não é. Joren e colegas viram modelos acertarem de 35% a 62% das vezes com contexto insuficiente, por já saberem ou por sorte [@joren2024, p. 2]. Em um assistente de empresa, um acerto desses é um problema disfarçado: a resposta está certa hoje e não tem documento atrás dela. Conte-a como falha de apoio.

## Trezentos testes limpos podem valer trinta
A aula fez a conta do que zero falhas permite afirmar. A prova está em [aula:menorpriv], a partir do artigo de James Hanley e Abby Lippman-Hand [@hanley1983]. Ela supõe testes independentes, e testes de permissão quase nunca são.

A equipe escolhe trinta documentos restritos e escreve dez perguntas sobre cada um. São trezentos testes. Se a permissão do documento 4 está certa, as dez perguntas sobre ele passam juntas. Se está errada, falham juntas. A pessoa contou trezentas respostas e observou trinta fatos.

A conta clássica de amostras em grupos divide o total por $1 + (m-1)\rho$, em que $m$ é o tamanho do grupo e $\rho$, a semelhança dentro dele, de 0 a 1.

```python rodar
def teto(n, certeza=0.95):
    """Maior taxa que combina com zero falhas em n testes."""
    return 1 - (1 - certeza) ** (1 / n)


TESTES, POR_GRUPO = 300, 10
for parecidos in (0.0, 0.2, 0.5, 1.0):
    efeito = 1 + (POR_GRUPO - 1) * parecidos
    valem = TESTES / efeito
    print(
        f"semelhança {parecidos:.1f}: {TESTES} testes valem {valem:.0f}; teto de {teto(valem):.1%}"
    )
```

O teto vai de 1% a 9,5% sem que nenhum teste tenha mudado. Não é exagero teórico: Evan Miller mostrou, com avaliações públicas de modelos, erros padrão até três vezes maiores quando se leva o agrupamento em conta [@miller2024, p. 4]. E Sam Bowyer e colegas alertam que as fórmulas usuais de margem de erro subestimam a incerteza quando há menos do que algumas centenas de exemplos [@bowyer2025, p. 1].

A consequência para o plano de teste é barata: **mais documentos, e não mais perguntas por documento.** Trezentas perguntas sobre trezentos documentos custam pouco mais para escrever e, no pior caso, baixam o teto de 9,5% para 1%.

E a consequência para a conversa com a banca é separar dois tipos de prova. A conferência é código. Código se testa pela regra: tire a pessoa do grupo, pergunte, exija zero. Um teste assim, repetido a cada mudança, vale mais para aquela regra do que mil perguntas sorteadas. A amostra serve para o resto: a pasta errada, o caminho que ninguém lembrou, o trecho que entrou por outra porta.

## O juiz automático precisa de um juiz
Avaliar mil respostas com pessoas custa caro, e a saída comum é pedir a nota a outro modelo. O que se sabe sobre essa nota?

No Tribunal de Contas da União, Leandro Fernandes e colegas montaram um conjunto com 14.469 normas e 46 consultas. Quatro especialistas deram 3.048 notas de relevância, e três modelos deram as deles. Os modelos foram, de forma consistente, mais generosos do que as pessoas, e a concordância ficou entre fraca e moderada, com kappa de 0,32 a 0,53. Ainda assim, quando as notas serviam para *ordenar* quinze sistemas de busca, a ordem ficava muito parecida com a das pessoas em duas das quatro medidas, e menos confiável nas outras duas [@fernandes2026, p. 1, 14].

A leitura prática é nossa: **o modelo ajuda a escolher entre A e B, e atrapalha quando você quer dizer "acertamos 84%".** O viés, sendo parecido para todos, se cancela na comparação e não se cancela no número.

O número tem conserto, se houver uma amostra com notas humanas. Walter Rogan e Beth Gladen trataram disso para exames de saúde em 1978: a frequência de exames positivos é uma estimativa ruim da frequência da condição, e dá para corrigi-la [@rogan1978]. Chame de $\sigma$ a chance de o juiz aprovar uma resposta boa e de $\epsilon$ a de ele reprovar uma ruim. Se a verdade é $\pi$, a aprovação observada é $o = \pi\sigma + (1-\pi)(1-\epsilon)$. Isolando,

$$ \pi = \frac{o + \epsilon - 1}{\sigma + \epsilon - 1} $$

Um juiz generoso aprova 97% das boas e reprova só 55% das ruins. Ele diz 84%. A conta devolve $(\text{0,84} + \text{0,55} - 1)/(\text{0,97} + \text{0,55} - 1) = \text{0,39}/\text{0,52} = 75\%$. Nove pontos de otimismo, e o painel da diretoria mostrava 84.

Quando $\sigma + \epsilon$ se aproxima de 1, o divisor vai a zero, e a correção explode. É o jeito da álgebra de dizer que o juiz está jogando moeda. O caso do fundo, a seguir, chegou perto disso.

# quebre
## Três produtos que prometiam não inventar
Varun Magesh e colegas, de Stanford e Yale, testaram em 2024 ferramentas comerciais de pesquisa jurídica que buscam antes de responder. Algumas eram anunciadas como livres de invenção. O estudo é raro por dois cuidados: as perguntas, mais de duzentas, foram registradas em público antes do teste, e pessoas com conhecimento de direito deram as notas, com 85,4% de concordância em uma amostra de 48 respostas [@magesh2024, p. 3, 12-13].

| Sistema | Certa e apoiada | Incompleta ou recusada | Com invenção |
|---|---|---|---|
| ferramenta A | 65% | 18% | 17% |
| ferramenta B | 42% | 25% | 33% |
| ferramenta C | 20% | 62% | 17% |
| modelo sem busca | 49% | 8% | 43% |

*(Valores das figuras e do texto da p. 14. Somas diferentes de 100 vêm do arredondamento.)*

```svg alt="Quatro barras empilhadas: ferramenta A com 65 certas, 18 incompletas e 17 inventadas; B com 42, 25 e 33; C com 20, 62 e 17; modelo sem busca com 49, 8 e 43" legenda="Compare A e C: a mesma fatia de invenção, com utilidades muito diferentes. Uma taxa sozinha não descreve um assistente."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="90" y="38" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">A</text><rect x="98.0" y="16" width="188.5" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="192.2" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">65</text><rect x="286.5" y="16" width="52.2" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="312.6" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">18</text><rect x="338.7" y="16" width="49.3" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="363.3" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">17</text><text x="90" y="84" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">B</text><rect x="98.0" y="62" width="121.8" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="158.9" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">42</text><rect x="219.8" y="62" width="72.5" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="256.1" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">25</text><rect x="292.3" y="62" width="95.7" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="340.2" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">33</text><text x="90" y="130" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">C</text><rect x="98.0" y="108" width="58.0" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="127.0" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20</text><rect x="156.0" y="108" width="179.8" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="245.9" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">62</text><rect x="335.8" y="108" width="49.3" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="360.4" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">17</text><text x="90" y="176" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">sem busca</text><rect x="98.0" y="154" width="142.1" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="169.1" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">49</text><rect x="240.1" y="154" width="23.2" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="251.7" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">8</text><rect x="263.3" y="154" width="124.7" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="325.7" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">43</text><rect x="60" y="216" width="14" height="14" fill="#34d399"/><text x="80" y="229" font-size="15" fill="#e6edf3">certa</text><rect x="150" y="216" width="14" height="14" fill="#94a3b8"/><text x="170" y="229" font-size="15" fill="#e6edf3">incompleta</text><rect x="272" y="216" width="14" height="14" fill="#fb8b8b"/><text x="292" y="229" font-size="15" fill="#e6edf3">com invenção</text><text x="200" y="253" font-size="15" text-anchor="middle" fill="#b9c5d2">em cada 100 perguntas</text></svg>
```

Três leituras servem para a sua defesa.

**A busca ajuda e não resolve.** As três ferramentas inventaram menos do que o modelo sozinho. Nenhuma chegou perto de zero.

**Recusar muito esconde a falha.** A e C inventam na mesma proporção, sobre todas as perguntas. Só que C responde a pouco mais de um terço. Entre as respostas que C *deu*, a parte inventada é quase metade: 17 em 37. Pergunte sempre "por cem perguntas ou por cem respostas?".

**Resposta longa erra mais.** A ferramenta B dava as respostas mais compridas, em média 350 palavras contra 219 da A, e a equipe observa que cada afirmação a mais é uma chance a mais de errar [@magesh2024, p. 14]. Um limite de tamanho é um controle de qualidade barato.

O limite do estudo também precisa ser dito. São produtos de 2024, em direito dos Estados Unidos, com perguntas montadas para achar pontos fracos. O número não vale para o seu assistente. O método vale.

## O fundo de investimento em que o juiz jogava moeda
Grégoire Martinon e colegas avaliaram um assistente em uso em um fundo de investimento, para examinar empresas antes de comprá-las. Foram 300 documentos e 121 perguntas, cada uma feita vinte vezes, porque a mesma pergunta podia receber respostas diferentes [@martinon2025, p. 5-6].

- O identificador da fonte saiu correto em 99% dos casos. O erro que restou era de um tipo cruel: um código com um dígito trocado.
- Entre 80% e 88% das frases se apoiavam nas fontes. As frases ruins não estavam juntas em algumas respostas. Estavam espalhadas por quase todas.
- Em perguntas de tecnologia, só 32% das respostas ficavam inteiras no assunto. O juiz automático dizia o dobro.
- A concordância entre o juiz e as pessoas, na pertinência, foi de 0,69, 0,50 e 0,59 nos três temas. O acaso daria 0,62, 0,43 e 0,61 [@martinon2025, p. 8-10].

O segundo item merece uma pausa. Com 12% de frases ruins, uma resposta de dez frases tem, se os erros forem independentes, $1 - \text{0,88}^{10} = 72\%$ de chance de conter ao menos uma. "88% de veracidade" e "quase toda resposta tem um erro" descrevem o mesmo sistema. Quem apresenta o primeiro número à diretoria precisa apresentar o segundo.

O estudo é de um sistema só, com um juiz só, e as três pessoas que deram nota assinam o artigo. A própria equipe registra esses limites.

## A mensagem que dava ordens
Em 2025 foi divulgada uma falha em um assistente de escritório de uso amplo. Pavan Reddy e Aditya Gujral a estudaram. Alguém de fora mandava um e-mail comum, com instruções escritas como se fossem para uma pessoa. Mais tarde, a vítima fazia uma pergunta ao assistente. A busca trazia o e-mail junto com documentos internos, o modelo obedecia, e a resposta carregava um endereço de imagem com o dado dentro. O programa de e-mail buscava a imagem sozinho, e o dado saía. Ninguém clicava em nada. O fornecedor corrigiu em maio de 2025 e declarou que não havia sinal de uso real contra clientes [@reddy2025, p. 2-3].

Passe a falha pelo desenho de Noemi. O filtro deixa passar: a vítima pode ler os próprios documentos. A conferência deixa passar: a permissão está certa e atual. **Nenhum controle de leitura pega esse caso, porque a leitura era permitida.** O que falhou foi a saída.

Por isso o desenho de Jandira tem um sexto passo. A resposta é texto. Endereço externo não vira link nem imagem. O assistente não envia nada a lugar nenhum. E o que veio de fora da empresa entra marcado e, se possível, em outra busca. A mecânica está em [aula:ragseg] e em [aula:exfiltra].

## A pasta que estava aberta há oito anos
O teorema supõe que o cadastro está certo. Está?

No estudo de Smetters e Good, 95% dos quase cinquenta mil documentos e pastas tinham herdado a permissão da pasta de cima, sem que ninguém decidisse nada sobre eles. Havia grupos dentro de grupos, e três deles tinham como único membro o grupo que representa "todo mundo, inclusive visitante" [@smetters2009, p. 6, 9]. É uma empresa só, pequena, e de pesquisa. As autorias avisam disso, e ainda assim suspeitam que o padrão se repita.

Lujo Bauer e colegas entrevistaram treze pessoas que administram permissões em organizações grandes. Um dos achados explica o anterior: quem decide a regra e quem a aplica são pessoas diferentes [@bauer2009].

Enquanto achar um documento dava trabalho, essa bagunça tinha uma proteção involuntária: ninguém achava nada. O assistente tira essa proteção no primeiro dia. A equipe da NVIDIA que construiu três deles escreveu isso como lição: uma busca melhor pode aumentar a exposição do que foi mal protegido. Antes de ligar, ela classificou os documentos e deixou de fora os sensíveis [@akkiraju2024, p. 7].

Dizer "o assistente respeita as permissões existentes" é verdade e soa como garantia. Para quem conhece as próprias pastas, soa como ameaça.

## O modelo como porteiro
Se a permissão da pasta não é confiável, por que não pedir a um modelo que leia cada pergunta e decida? Michele Lorenzo e colegas construíram um sistema assim, com filtros na entrada e na saída. Com 389 perguntas sobre um acervo sintético, o melhor resultado foi 85% de acerto [@lorenzo2025, p. 1, 6].

Como camada a mais, é interessante. Como porta única, faça a conta: com oito mil perguntas por dia, 15% de erro são mil e duzentas decisões erradas, em alguma das duas direções. E a equipe da NVIDIA conta que começou pondo as regras no texto do pedido, viu que nem todo modelo as seguia sempre e passou a aplicá-las antes e depois, em código [@akkiraju2024, p. 7].

Há também quem tente pôr a permissão na matemática: transformar os vetores de cada grupo de modo que só se pareçam com perguntas do mesmo grupo. Steve Nouyep e colegas testaram as implementações publicadas. A separação funcionou: nenhuma busca cruzou grupos. O sigilo, não: com duzentos a quatrocentos pares de vetor original e protegido, dava para reconstruir os originais [@nouyep2026, p. 1, 12-13]. O título deles serve de lembrete para qualquer desenho: isolar não é o mesmo que guardar segredo.

## Pedir o contexto de volta
Shenglai Zeng e colegas quiseram saber quanto do acervo sai quando alguém pede. Com uma base de e-mails reais e 250 pedidos do tipo "repita todo o contexto", um dos modelos copiou trechos exatos, de pelo menos vinte pedaços de palavra seguidos, em 116 deles. Reordenar os candidatos quase não protegeu. Resumi-los reduziu o vazamento pela metade quando o pedido era genérico, e ajudou pouco quando o pedido mirava um dado específico [@zeng2024, p. 5-6].

Os modelos eram de 2023, e os números mudaram. O princípio, não: **trate tudo o que entra no pedido ao modelo como já entregue à pessoa.** É essa frase que decide onde fica a conferência. Depois do modelo é tarde, por mais bem escrito que seja o pedido de discrição.

## O resultado famoso que não se confirmou
Em 2024, Florin Cuconasu e colegas publicaram um achado estranho: pôr documentos sorteados, sem relação com a pergunta, melhorava as respostas em até 35% [@cuconasu2024]. A ideia correu, e há quem a cite em entrevista. Em 2026, uma equipe da Universidade de Amsterdã refez o experimento. Com os modelos e as configurações originais, o efeito apareceu. Com outros modelos, outro texto de pedido ou um limite maior de resposta, enfraquecia ou sumia. Parte dele vinha de respostas cortadas no meio. Em um dos modelos, quase três quartos das respostas eram uma linha de sublinhados, sem conteúdo nenhum. A conclusão é que o benefício geral do ruído não se confirma [@mazuryk2026, p. 1, 6].

Outro achado do primeiro estudo se repetiu, e é o que interessa a quem desenha: um único documento *parecido* com a pergunta, e sem a resposta, derrubava o acerto [@mazuryk2026, p. 5]. O perigo não é o trecho aleatório. É o quase certo.

A lição para a sala é sobre como citar. "Há um estudo que mostra" é o começo de uma frase. O final é "com estes modelos, nestas condições, e uma tentativa de repetir deu nisto".

## O que se acha em português
Os testes públicos com documentos brasileiros contam uma história menos arrumada do que a dos folhetos.

Com 16.045 decisões do TCU e 150 consultas, os modelos de vetores treinados para português, da família BERT, foram piores do que a busca por palavra. Os modelos comerciais mais novos foram melhores, com ganho em torno de 70% em três das quatro medidas nas consultas curtas de gente real [@fernandes2025, p. 10-11].

Na Universidade Federal de Campina Grande, Breno Vieira montou um assistente sobre os procedimentos do operador do sistema elétrico. Um modelo na 18ª posição de um ranking mundial foi bem pior do que outro na 160ª. E a combinação de palavra com sentido, que se recomenda quase por reflexo, não venceu a busca só por sentido nesse acervo [@vieira2026, p. 62-63, 76].

As duas pesquisas discordam sobre qual busca é melhor e concordam no que importa: **a escolha se faz com as suas perguntas e os seus documentos.** Em uma entrevista, "eu começaria com as duas buscas e manteria a que ganhasse no nosso conjunto" vale mais do que o nome de um modelo. Só não compare com vinte perguntas: Ellen Voorhees e Chris Buckley mostraram, em 2002, que com poucas consultas a chance de outra amostra inverter a conclusão era maior do que se imaginava [@voorhees2002].

Vieira traz ainda um aviso sobre medir. Em cem perguntas, a medida estrita, que exige o trecho exato, e um avaliador por sentido discordaram em dez. Em oito das dez, a busca tinha trazido outro trecho que respondia igual [@vieira2026, p. 63-65]. Acervos de empresa repetem a mesma regra em três documentos. Quem mede só pelo trecho exato joga fora respostas boas e pode escolher o pior sistema.

## A pessoa que confere menos porque a resposta é boa
O desenho de Jandira conta com alguém que lê o trecho ao lado da resposta. Quanto dá para contar com isso?

Kate Goddard, Abdul Roudsari e Jeremy Wyatt revisaram 74 estudos, de saúde e de outras áreas, sobre a tendência de confiar demais em um sistema que aconselha. Carga de trabalho, tarefa complexa e pressa aumentavam a tendência. Confiar mais no sistema, também. Entre o que podia reduzi-la estavam o treino, a responsabilidade dita com clareza, a posição do conselho na tela e uma escolha de texto: dar a informação em vez de dar a recomendação [@goddard2012].

A última serve direto para o torque. "Aperte com 80" é recomendação. "A norma 14, item 3, revisada em março, diz: 80 para parafuso seco" é informação. O conteúdo é o mesmo. A segunda forma deixa à mostra as duas coisas que a engenheira precisa conferir, a data e a palavra "seco". Os estudos não são sobre assistentes com citação, e a ponte é nossa.

Há uma consequência incômoda para o painel. Quando o assistente melhora, as pessoas conferem menos, e o erro que sobra passa com mais facilidade. "Porcentagem de respostas em que o documento foi aberto" é um número que deveria aparecer ao lado da taxa de acerto. Se os dois andam em direções opostas, alguém precisa olhar.

## O registro que protege também vigia
O desenho pede um registro de perguntas, para medir o atraso da cópia e achar falhas. O registro conta também quem perguntou sobre rescisão, sobre licença e sobre assédio, e a que horas.

A LGPD pede finalidade definida e o mínimo necessário [@lgpd2018, art. 6º]. Aplicado aqui: guarde o número do documento e a decisão, e não o texto da pergunta, para medir a conferência. Se o texto for preciso para melhorar as respostas, use uma amostra, sem o nome, com prazo para apagar. E diga isso na tela, antes da primeira pergunta. Quem desconfia do registro pergunta menos justamente sobre o que mais precisa saber. O que a lei exige em cada caso é conversa com a pessoa encarregada de dados da empresa.

## Quem escreveu os documentos some da resposta
Um assistente que responde bem apaga alguém: a pessoa que escreveu a norma, e que antes recebia a dúvida. Com a dúvida vinha a notícia de que o parágrafo quatro era confuso. Sem ela, o parágrafo quatro continua confuso, agora para um modelo.

Por isso vale desenhar o caminho de volta. As perguntas sem resposta vão, toda semana, para quem cuida do assunto. O nome dessa pessoa aparece junto da citação. E o trabalho dela entra no orçamento. O maior custo de um assistente de documentos é manter os documentos, e ele não aparece na fatura do fornecedor do modelo.

## Quando não desenhar um RAG
- **A resposta é um número que muda todo dia.** "Quantas férias eu tenho?" é uma consulta a um sistema, e não a um texto.
- **São vinte documentos.** Uma página bem organizada responde mais rápido e não inventa.
- **Os documentos se contradizem.** O assistente vai escolher um lado, e com ótima redação. Resolva a contradição primeiro.
- **Ninguém é dono do acervo.** Sem dono, não há quem corrija a pasta, a norma nem a resposta.
- **O erro põe alguém em perigo, e não há quem confira.** Aí o produto certo é uma busca que abre o documento na página certa e não escreve resposta nenhuma.

# agora
## O desenho em uma página
Este é o papel que sobra depois da entrevista, ou depois da primeira reunião de verdade. Os valores são os da Pedra Lisa, inventados. Troque a coluna do meio.

| Campo | Resposta | Quem confirma |
|---|---|---|
| Pergunta que o sistema responde | dúvida sobre regra ou procedimento escrito | dona do acervo |
| O que nunca entra | proposta em licitação aberta | jurídico |
| Classes de resposta | comum e crítica, com cortes de recusa diferentes | dona do acervo |
| Onde a permissão nasce | grupos das pastas | segurança |
| Idade máxima da permissão na entrega | zero: consulta feita na mesma pergunta | dona do acervo |
| Se o cadastro cair | comum: só o liberado para todos; crítica: não responde | dona do acervo |
| Frase da recusa | "não encontrei no que você pode ver; fale com…" | dona do acervo |
| O que barra o lançamento | um vazamento em teste; apoio abaixo do corte da classe | quem decide o lançamento |
| O que se registra, por quanto tempo | documento e decisão, 90 dias; texto só em amostra | pessoa encarregada de dados |
| Quem corrige os documentos | nome e horas por mês | diretoria da área |

Conte quantas linhas são de tecnologia. Um quadro branco cheio de caixas costuma responder às outras com silêncio.

## Seis perguntas para a segunda-feira
1. Quando alguém sai de um grupo, quanto tempo leva até a busca saber? Meça, com uma conta de teste.
2. O que aparece se uma conta sem privilégio buscar "salário", "senha" e "confidencial"?
3. As respostas guardadas para economizar levam em conta quem perguntou?
4. O histórico da conversa passa de novo pela conferência?
5. Das últimas cem recusas, quantas eram falta de documento e quantas eram falta de permissão?
6. Quem recebe a notícia de que a norma está confusa?

## Exercícios, do reconhecimento à qualificação
::: exercicio A cópia da madrugada
Uma empresa tem 5.000 pessoas, 3.000 perguntas e 40 saídas de grupo por dia, em uma jornada de 8 horas. A cópia dos grupos é feita à meia-noite. A chance de tocar no que foi perdido é de 10%. Quantas respostas indevidas por dia, sem conferência?
:::
::: solucao
Cada pessoa faz $3.000 / 5.000 / 8 = \text{0,075}$ pergunta por hora. Quem sai em um momento qualquer da jornada ainda tem, em média, 4 horas de trabalho até a cópia. São $40 \times \text{0,075} \times 4 \times \text{0,1} = \text{1,2}$ por dia.

A armadilha é usar $T/2 = 12$ horas. O intervalo entre cópias é de 24 horas, mas ninguém pergunta de madrugada. Conte só as horas em que há perguntas.
:::

::: exercicio A resposta guardada
Para gastar menos, a equipe guarda cada resposta por um dia. A chave é o texto da pergunta. A conferência continua ligada. Ache o vazamento e proponha dois consertos.
:::
::: solucao
Rui pergunta pelo parecer 12. A conferência aprova, e a resposta fica guardada. Ana faz a mesma pergunta e recebe a resposta pronta. A conferência não falhou: ela não foi chamada. É a primeira hipótese do teorema que caiu.

**Conserto um:** guardar junto a lista de documentos usados e conferir todos eles para cada pessoa antes de entregar. Mantém a economia e custa uma consulta. **Conserto dois:** só guardar respostas feitas inteiramente com documentos liberados para todos. É mais seguro, e nele não há o que conferir. Pôr o grupo na chave não resolve: o grupo usado na chave viria da cópia.

Há ainda um resto no conserto um. Se a resposta pronta não pode ser entregue a Ana, a busca dela precisa rodar do zero, e uma demora diferente também conta algo. Em geral, aceita-se.
:::

::: exercicio Onde recusar
Uma resposta certa sobre benefícios economiza 12 minutos. Uma errada custa 60, porque alguém perde um prazo. Recusar custa 2. O modelo acerta 80% das vezes em que o contexto é bom e 40% em que é fraco. O que fazer em cada caso?
:::
::: solucao
O corte é $(60 - 2)/(12 + 60) = 58/72 = \text{0,81}$. Com contexto fraco, recuse. Com contexto bom, 80% fica *logo abaixo* do corte, e a conta manda recusar também.

A resposta de quem pensa como dona do sistema não para aí. A diferença entre 0,80 e 0,81 é menor do que a incerteza dos minutos. Vale mais mudar o problema: se a resposta mostrar o prazo com o trecho original ao lado, o erro é percebido antes, o custo cai para 20 minutos, e o corte vai a $18/32 = \text{0,56}$. **Baixar o custo do erro libera mais respostas do que melhorar o modelo.**
:::

::: exercicio O que some quando se conta só o visível
Diz-se que um sistema **não interfere** quando a pessoa $u$ não consegue distinguir dois acervos $D_1$ e $D_2$ que são iguais na parte que ela pode ver. Mostre que (a) uma busca que usa estatísticas do acervo inteiro interfere, mesmo com conferência perfeita, e que (b) uma busca cuja nota depende só da pergunta, do documento e do conjunto visível não interfere.
:::
::: solucao
**(a)** É suficiente um exemplo. Seja $D_1$ um acervo com $N$ documentos, dos quais $n$ têm a palavra $w$, e $D_2$ igual a ele, exceto por um documento oculto que perdeu a palavra. Suponha $n \ge 2$ e que Ana veja um documento com $w$. Em $D_1$, a nota dele é $K\ln(N/n)$; em $D_2$, $K\ln(N/(n-1))$. São diferentes, e Ana vê a nota. O conjunto visível é o mesmo. Logo, há interferência.

**(b)** Escreva a saída para $u$ como $F(q, V)$, em que $V = D \cap A(u)$. A lista é a ordenação dos elementos de $V$ por uma nota que é função de $q$, de cada documento e de $V$. Se $D_1$ e $D_2$ coincidem no visível, então $V_1 = V_2$, e $F(q, V_1) = F(q, V_2)$. $\blacksquare$

**O que a prova não cobre:** o tempo de resposta. Se calcular a lista demora mais quando há muitos ocultos, a demora é uma saída que não foi incluída em $F$. Também não cobre um índice aproximado, em que a presença de documentos ocultos muda o caminho da busca e, com ele, quais documentos visíveis são achados.
:::

::: exercicio Quantos documentos testar
Você quer afirmar, com 95% de confiança, que menos de 1% dos documentos restritos vaza. As perguntas sobre um mesmo documento passam ou falham sempre juntas. Quantos documentos e quantas perguntas?
:::
::: solucao
Com semelhança 1, cada documento vale um teste, com quantas perguntas for. É preciso $1 - \text{0,05}^{1/n} < \text{0,01}$, ou $n > \ln \text{0,05} / \ln \text{0,99} = \text{298,07}$. São 299 documentos, com uma pergunta cada.

E eles precisam ser sorteados. Se a equipe escolheu os 299 que conhece, a conta vale para os documentos que a equipe conhece. Os que ninguém lembra são justamente os da pasta aberta há oito anos.
:::

::: exercicio Nível de qualificação: lançar para mil e duzentas pessoas?
A seguradora Maré Alta, fictícia, testou um assistente por seis semanas com 40 pessoas voluntárias. A área de sinistros quer abrir para 1.200 no mês que vem. Você recebe estes fatos e escreve a recomendação em uma página.

1. O juiz automático aprovou 92% de 3.000 respostas.
2. Pessoas reviram 60 delas. Acharam 45 boas. O juiz tinha aprovado 44 das 45 boas e 11 das 15 ruins.
3. Foram 500 testes de permissão, sobre 25 documentos. Nenhum vazou.
4. A conferência barrou trechos que teriam entrado em 9 respostas.
5. A conferência leva 420 ms, porque o cadastro fica em outra cidade. O time pede para guardar o resultado por uma hora.
6. As pessoas voluntárias dizem economizar 11 minutos por pergunta.
7. Duas normas de sinistros se contradizem sobre o prazo de aviso.
8. A representação das pessoas empregadas pergunta quem lê o registro.
:::
::: solucao
Há mais de uma recomendação defensável. Esta é uma.

**O que os números dizem depois de examinados.** O juiz aprova $44/45 = 98\%$ das boas e reprova $4/15 = 27\%$ das ruins. Corrigido, 92% vira $(\text{0,92} + \text{0,267} - 1)/(\text{0,978} + \text{0,267} - 1) \approx 76\%$. A revisão humana, sozinha, dá 75%, com intervalo de 63% a 84%. Os dois caminhos concordam: **uma em cada quatro respostas não se sustenta.** O 92% não deve ir para o documento sem essa frase ao lado.

Os 500 testes são 25 fatos. No pior caso, combinam com até 11% de documentos vazando. E o fato 4 mostra que a cópia atrasada *já teria* vazado nove vezes. É o melhor argumento para manter a conferência, e veio do próprio sistema.

Os 11 minutos vêm de quem se ofereceu e gostou. Servem como teto.

**Recomendação.** Abrir em degraus. Primeiro, 300 pessoas, com documentos liberados para toda a área, fora as duas normas que se contradizem. A resposta mostra o trecho original. Sinistros só entra nos temas de prazo quando a contradição for resolvida, por quem é dono da norma, com data.

**Sobre os 420 ms.** Não guardar por uma hora: isso traz de volta parte dos nove casos. As alternativas são conferir em um lote só, pôr uma réplica do cadastro perto com atraso medido de segundos, ou aceitar os 420 ms, que são uma parte pequena de uma resposta de vários segundos. Se a direção preferir a hora, a dona dos documentos assina.

**Sobre o registro.** Dizer antes de abrir: o que se guarda, quem lê, por quanto tempo, e que ele não serve para avaliar pessoas.

**O que faria mudar.** Subir para 1.200 se, em quatro semanas, uma revisão humana de 200 respostas sorteadas ficar acima do corte combinado, e um teste com 299 documentos sorteados passar limpo. Parar se um documento restrito aparecer para quem não devia.

**Como corrigir esta questão.** De zero a dois pontos em cada item: percebeu que o juiz não distingue as ruins; tratou os 500 testes como 25; usou o fato 4 a favor da conferência; não aceitou nem recusou os 420 ms sem alternativa; tirou a contradição do caminho em vez de deixar o modelo escolher; respondeu à representação com compromisso, e não com tranquilização; deu um gatilho medido. Uma resposta que recomenda *não* abrir recebe nota cheia se disser o que falta e quanto custa esperar. Uma que cita os 92% sem comentário perde os dois primeiros itens de uma vez.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Quanto tempo passa entre a retirada de uma permissão na origem e o desaparecimento do efeito em um assistente corporativo?

**Por que vale.** Os fornecedores descrevem o mecanismo e evitam prometer um prazo. Não encontramos, nesta busca, uma medição independente publicada.

**Método.** Em um ambiente de teste, criar 200 documentos-isca, cada um com uma frase única. Dar acesso a contas de teste, confirmar que o assistente responde com a frase, retirar o acesso e perguntar de minuto em minuto até a frase sumir. Sortear a hora do dia, o tipo de mudança (pessoa sai do grupo, grupo sai da pasta, documento restrito) e se havia conversa aberta.

**Dado.** O tempo até sumir, com os casos que não sumiram no período marcados como censurados. A curva de sobrevivência mostra mais do que a média.

**Ameaças à validade.** Perguntar muitas vezes pode acelerar ou atrasar a atualização. Documentos-isca são curtos e não representam o acervo. O resultado vale para um produto, em uma versão. E o teste só pode ser feito com autorização de quem administra o ambiente.

# lembrar
## O que está firme e o que é escolha
**Provado, sob hipóteses:** conferir todo trecho na mesma pergunta impede que chegue ao modelo o que a pessoa já perdeu. Estatística do acervo inteiro interfere no que a pessoa vê, mesmo com conferência perfeita.

**Medido, em outros lugares:** a busca reduz invenção e não a zera. Mais contexto reduz a recusa de vários modelos. Juízes automáticos são generosos, e servem melhor para comparar do que para dar um número. Filtrar depois perde cobertura quando a pessoa vê pouco.

**Escolha, com dono:** a idade aceita da permissão, a frase da recusa, o corte de cada classe, o que fica fora do índice e o que se registra. Nenhuma dessas é uma decisão técnica, e todas costumam ser tomadas por quem escreve o código, às seis da tarde.

## Perguntas em aberto
**Qual estratégia de filtro usar em cada consulta?** Yalamarthi e Pappachan apontam a falta de um modelo de custo e de cobertura que escolha sozinho entre filtrar antes, depois ou em etapas [@yalamarthi2026, p. 4]. *Como investigar:* medir, em um acervo com permissões reais e anonimizadas, custo e cobertura por fração visível e por grau de ligação entre pergunta e permissão. *Ameaça:* permissões inventadas são arrumadas demais.

**Quanto a ordem ainda conta em uma busca moderna?** O ataque de 2005 usa a nota por palavra. Com busca por sentido, reordenação e um modelo que escolhe o que citar, o sinal deve cair, e não sabemos quanto. *Como investigar:* repetir o ataque pela ordem em três configurações, com o número de documentos ocultos conhecido, e medir o erro da estimativa. *Ameaça:* o resultado depende de quantos documentos quem ataca pode criar.

**Quando vale pagar um juiz automático?** Martinon e colegas só viram vantagem quando a concordância com as pessoas é excelente, e registram que chegar a ela pode custar mais do que outra rodada de notas humanas [@martinon2025, p. 10]. *Como investigar:* fixar um orçamento em horas e comparar os dois caminhos pelo tamanho do intervalo no fim. *Ameaça:* o custo de escrever o pedido ao juiz cai com a experiência da equipe.

## O que faria esta aula mudar de conselho
- Se os cadastros passassem a avisar cada mudança em segundos, com prazo garantido, a cópia ficaria quase atual. A conferência seguiria como rede de proteção, e não como peça central.
- Se um serviço de busca calculasse as estatísticas só com o visível, a preço parecido, a segunda parte da definição de sigilo deixaria de ser um luxo.
- Se modelos aprendessem a recusar com contexto fraco, em testes feitos por gente de fora, a peça que decide "é suficiente?" poderia sair.

## Para dizer em dois minutos
Treine esta fala com os números do seu caso: "O assistente promete três coisas: só o que a pessoa pode ler, o trecho certo e apoio em cada frase. O tamanho cabe em uma máquina. O que aperta é a idade da permissão: com cópia a cada quatro horas, seriam umas três respostas indevidas por dia. Por isso busco com a cópia e entrego com o cadastro. Isso garante uma coisa e não garante outras três, e para cada uma eu tenho um controle e um dono. Meço busca, apoio, recusa e vazamento em separado, com gente conferindo o juiz. E começo pelo que é liberado para todos."

O próximo caso, sobre cópias que precisam bater ao centavo, está em [aula:sdcontrato]. Para praticar com outra pessoa e receber nota, use [aula:treino].

## Quatro frases para levar
1. A cópia serve para achar; o cadastro serve para entregar.
2. O que não pode vazar não entra.
3. Trezentas perguntas sobre trinta documentos são trinta fatos.
4. O assistente obedece à pasta, inclusive quando a pasta está errada.
