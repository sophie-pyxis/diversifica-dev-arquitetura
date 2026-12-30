# ideia
## A definição cabe em duas perguntas, e as duas falam de execução
O autor do C4 define contêiner como uma aplicação ou um lugar que guarda dados. Acrescenta que é algo que precisa estar em execução para o sistema funcionar, e resume a ideia como uma fronteira em volta de código que roda ou de dados guardados [@c4container]. As duas perguntas da primeira passada, "roda por conta própria?" e "guarda dados?", vêm daí.

::: definicao Contêiner, na leitura desta aula
Uma parte do sistema é um contêiner quando cumpre ao menos uma condição.

1. **Tem vida própria em execução.** Existe um momento em que ela pode ser iniciada, parada ou substituída sem que outra parte da equipe seja obrigada a parar com ela.
2. **Guarda dados que sobrevivem a quem os usa.** Se todas as aplicações forem desligadas e religadas, o conteúdo continua lá.

O texto oficial dá a ideia e uma lista de exemplos. A forma de teste, com "momento" e "sobrevivem", é desta aula.
:::

A lista oficial é mais larga do que a palavra sugere. Entram aplicação no servidor, página que roda no navegador, aplicativo de celular, programa de mesa, tarefa em lote, função sem servidor, esquema de banco, depósito de arquivos, pasta em disco e até um script de terminal [@c4container]. O que une essa lista não é tamanho, nem tecnologia, nem lugar. É a fronteira.

Por isso o nome. O autor conta que "processo", "aplicação", "servidor" e "unidade de implantação" já carregam suposições, e que escolheu uma palavra que não dissesse nada sobre o modo físico de executar. Ele mesmo reconhece o azar: depois, a palavra ficou famosa com outro sentido [@c4container].

## O outro contêiner é quase o oposto deste
O Instituto Nacional de Padrões dos Estados Unidos, o NIST, tem um guia de segurança para contêineres no sentido do Docker. Ali, contêiner é uma forma de empacotar e executar uma aplicação isolada das demais, sobre o mesmo núcleo de sistema operacional [@nist190, p. 3]. É um jeito de rodar.

O guia recomenda duas coisas que ajudam a separar os sentidos. A primeira: contêiner em execução não se conserta, se destrói e se troca por outro. A segunda: os dados devem morar **fora** dele, em um banco ou volume próprio, para que a próxima versão os encontre [@nist190, p. 4].

Compare com o C4. Lá, o banco de dados é um contêiner **porque** guarda. No guia do NIST, guardar é o que o contêiner não deve fazer.

| Pergunta | Contêiner no C4 | Contêiner no Docker |
|---|---|---|
| O que ele é? | Uma parte do desenho: aplicação ou dado guardado | Uma forma de empacotar e rodar um programa |
| Pode guardar dados de forma duradoura? | Sim. É uma das duas razões para existir | A orientação é que não [@nist190, p. 4] |
| Quantos aparecem? | Um por aplicação, mesmo com dez cópias no ar | Um por cópia em execução |
| Uma página no navegador é um? | Sim | Não |
| Quem precisa saber o número? | Quem entende o sistema | Quem opera as máquinas |

A coincidência existe, e o autor a menciona: às vezes há um para um entre os dois [@c4container]. É a coincidência que engana. A equipe vê três caixas e três contêineres no servidor, conclui que são a mesma coisa e, no primeiro dia de movimento alto, o servidor passa a ter nove. O desenho continua certo com três.

```svg alt="Portal, Aplicação e Banco são três contêineres no C4. No Docker, o Portal não tem nenhum, a Aplicação tem três cópias e o Banco gerenciado não tem nenhum" legenda="As duas somas dão três, por acaso, e não falam das mesmas coisas. Compare linha a linha. Com mais movimento, a direita passaria a nove, e a esquerda continuaria em três."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="82" y="28" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">no desenho C4</text><text x="286" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">em execução no Docker</text><rect x="18" y="46" width="128" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82" y="79" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><path d="M154 73H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="286" y="70" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">nenhum</text><text x="286" y="90" font-size="15" text-anchor="middle" fill="#a9b7c6">roda no navegador</text><rect x="18" y="122" width="128" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82" y="155" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Aplicação</text><path d="M154 149H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><rect x="190" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M203 134v30M216 134v30M229 134v30" stroke="#facc15" stroke-width="2"/><rect x="252" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M265 134v30M278 134v30M291 134v30" stroke="#facc15" stroke-width="2"/><rect x="314" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M327 134v30M340 134v30M353 134v30" stroke="#facc15" stroke-width="2"/><path d="M18 207v36a64.0 9 0 0 0 128 0v-36" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="82.0" cy="207" rx="64.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="82" y="236" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Banco</text><path d="M154 225H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="286" y="222" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">nenhum</text><text x="286" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">serviço gerenciado</text><text x="82" y="290" font-size="20" text-anchor="middle" fill="#6aaeff" font-weight="700">3</text><text x="286" y="290" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">3</text></svg>
```

O Kubernetes acrescenta uma terceira contagem. A menor unidade que ele implanta se chama Pod: um grupo de um ou mais contêineres que dividem rede e armazenamento e são sempre colocados juntos na mesma máquina [@k8spods]. Um Pod com a aplicação e um auxiliar que recolhe registros tem dois contêineres no sentido do Docker. No C4, conforme a pergunta, costuma ser um só.

## A pergunta das três da manhã é mais velha que o C4
Sônia pergunta "quais dessas eu consigo reiniciar?". Philippe Kruchten escreveu quase a mesma coisa em 1995, ao propor várias visões para uma arquitetura. Na visão de processos, um **processo** é um grupo de tarefas que forma uma unidade executável, e os processos marcam o nível em que a arquitetura pode ser controlada: iniciada, recuperada, reconfigurada e desligada [@kruchten1995, p. 4-5].

Leia os quatro verbos de novo. São verbos de plantão. A parte do contêiner que roda é parente direta dessa visão, e o autor do C4 cita o trabalho de Kruchten como inspiração [@c4faq]. A história do modelo é assunto de [aula:c4].

Duas diferenças importam aqui. Kruchten separa processos, máquinas e código em desenhos distintos, porque públicos distintos perguntam coisas distintas. O diagrama de contêineres junta, em uma folha, o que executa, a tecnologia e as responsabilidades. E ele põe o dado guardado no mesmo nível da aplicação, o que a visão de processos não faz por si. O ganho é que uma pessoa só lê uma folha. O preço é que a folha precisa ficar calada sobre muita coisa: o autor avisa que ela diz pouco sobre cópias, balanceadores, troca automática em caso de falha e outros temas de implantação, que mudam de ambiente para ambiente [@c4contdiag].

## Na teoria, é uma vista de peças e conexões em funcionamento
Em 1994, David Garlan e Mary Shaw propuseram olhar qualquer arquitetura como um grafo. Os nós são componentes que calculam ou guardam. As linhas são **conectores**, as interações entre eles: uma chamada, um aviso para muitos, uma consulta ao banco, um fluxo de dados [@garlan1994, p. 5-6]. O diagrama de contêineres é dessa família. Ele mostra o sistema funcionando, e não o código organizado em pastas.

Há uma lição escondida aí. No grafo deles, a linha tem tipo, tanto quanto o nó. Na prática das equipes, a caixa recebe nome, cor e tecnologia, e a linha recebe um traço. Metade da informação que separa um sistema bom de um ruim mora na metade menos cuidada do desenho.

A mesma origem explica por que a palavra "componente" confunde. Para Garlan e Shaw, o banco e o servidor são componentes. Para o C4, componente é o que fica **dentro** de um contêiner. Se você ler um artigo acadêmico depois desta aula, traduza: o componente do artigo costuma ser o contêiner do seu desenho.

## Quatro palavras vizinhas que trocam de lugar
Metade das brigas em volta do quadro é sobre palavra. Vale combinar quatro antes de desenhar.

**Componente.** No C4, é um grupo de funções relacionadas atrás de uma interface. Ele não se implanta sozinho, e todos os componentes de um contêiner rodam no mesmo espaço de processo [@c4comp]. O módulo de cobrança desta aula é candidato a componente. Quando vale desenhá-lo é assunto de [aula:c4comp].

**Biblioteca.** É código que viaja dentro de quem o usa. O autor diz que arquivos de biblioteca, módulos e pacotes tipicamente não são contêineres, porque organizam o código de dentro das aplicações [@c4container].

**Serviço.** É a palavra mais perigosa das quatro, porque todo mundo acha que sabe. Pesquisadores que estudaram a arquitetura da Meta encontraram 18.500 serviços ativos em um dia de dezembro de 2022. Ao retirar entidades que usavam o identificador de serviço de um jeito próprio, sobraram 7.400 [@huye2023, p. 423]. É a mesma empresa e o mesmo dia, e o número cai mais da metade quando se muda a definição. Os autores também criticam estudos anteriores por não dizerem o que contaram como serviço.

**Nó.** É o lugar onde uma cópia roda: máquina, nuvem, servidor de banco. Fica no diagrama de implantação [@c4deploy], que é assunto de [aula:c4din].

::: debate Precisa usar as palavras do C4?
O próprio autor diz que não. As equipes podem trocar os termos, desde que todos entendam a troca [@c4faqabs]. A Spotify fez isso. Ela manteve o jeito de desenhar e substituiu os níveis pelo modelo que já usava, em que "componente" é qualquer peça de software: um serviço, um site, um fluxo de dados **ou uma biblioteca** [@spotify2022].

Repare no efeito. No desenho que a empresa apresenta como equivalente ao de contêineres, uma biblioteca pode ganhar caixa. O desenho passa a responder "de que peças o sistema é feito, e quem é dono de cada uma?", e deixa de responder sozinho "o que precisa estar de pé?". Para um catálogo com milhares de peças, faz sentido. Para o plantão de quatro pessoas da locadora, atrapalharia. Trocar a palavra é livre. Trocar a pergunta sem avisar é que engana.
:::

## Onde a definição não decide por você
Toda definição tem beirada. Estas aparecem na primeira semana de uso.

A aplicação no servidor entrega também o JavaScript que roda no navegador. É uma peça ou duas? O autor responde pelo comportamento. Se quase tudo é página pronta, é um contêiner. Se há bastante código rodando no navegador, são dois, mesmo que os dois saiam do mesmo pacote, porque são dois espaços de execução que conversam pela rede [@c4container]. "Bastante" ficou por conta de quem desenha.

O banco é o servidor, o esquema ou a tabela? A lista oficial fala em esquema ou banco [@c4container]. E o autor usa esse mesmo caso para defender a disciplina das palavras: a frase "microsserviços não devem dividir um banco" muda de sentido conforme "banco" seja o servidor ou o esquema [@c4faqabs]. Voltamos a isso em "Linha a linha".

O depósito de arquivos é de um fornecedor de nuvem. É peça minha ou sistema de fora? A resposta oficial é tratar como contêiner. Você não opera o serviço, mas responde pelos depósitos que criou nele [@c4container]. O critério é a responsabilidade, e não o endereço da máquina.

Nos três casos, a decisão certa é a que deixa a pessoa que lê fazer a conta certa. Guarde essa frase, porque ela resolve mais dúvidas do que qualquer lista.

# imagine
## O que o food truck mostra e o que ele esconde
A comparação acerta no critério. Chapa, geladeira e maquininha têm em comum a tomada, e não a importância. O molho pode ser a razão de a fila existir. Continua sem tomada.

Ela acerta também na lista da geladeira. A geladeira não cozinha nada. Está ali porque guarda, e o que ela guarda sobrevive à troca da chapa. É o segundo motivo para ganhar uma caixa.

A comparação engana em três pontos.

**O gerador some da história.** Chapa e geladeira dependem da mesma energia. Se o gerador para, tudo para, e a lista de aparelhos não avisa. No sistema, o gerador é a máquina, a rede ou a conta de nuvem que várias caixas dividem. O diagrama de contêineres não mostra isso. O de implantação mostra.

**A segunda chapa também some.** Um food truck com duas chapas iguais aguenta a quebra de uma. A lista diria "chapa", uma vez. O número de cópias é informação de operação, e quem lê o desenho precisa saber que ele não está ali.

**Receita muda sem desligar a chapa.** Mudar o código de um módulo quase sempre pede publicar de novo a aplicação inteira. Nesse ponto, a cozinha é mais flexível do que o sistema, e é justamente aí que nasce a vontade de separar a cobrança.

# preveja
## Três atalhos levam a cinco caixas
Quem responde "5" na previsão não está distraído. Está usando um atalho que funciona em outros lugares. Os nomes abaixo são desta aula.

**O atalho do nome.** Se a equipe fala "a cobrança" todo dia, ela parece uma coisa. No quadro, coisa vira caixa. O atalho confunde a frequência na conversa com a existência em execução.

**O atalho da pasta.** O código da cobrança fica em uma pasta própria, ou até em um repositório próprio. A organização do código é visível para quem programa. A organização em execução não é. A pessoa desenha a que vê.

**O atalho da máquina.** É o erro contrário. "Está tudo no mesmo servidor, então é uma coisa só." Aplicação e banco na mesma máquina continuam sendo duas caixas, porque dá para reiniciar uma sem a outra, e o dado sobrevive.

| Atalho | O que a pessoa conta | O que faltou perguntar |
|---|---|---|
| Nome | Assuntos | "Isso liga e desliga sozinho?" |
| Pasta | Divisões do código | "Isso vai ao ar em separado?" |
| Máquina | Lugares | "O que mora aqui sobrevive ao resto?" |

## Caixas ambíguas aparecem até em desenhos de quem entende
Jalves Nicacio, então ligado também ao Instituto Federal de Alagoas, e Fabio Petrillo olharam 20 desenhos de arquitetura publicados em blogs técnicos de empresas como Amazon, LinkedIn, Netflix e Spotify. Em **todos** acharam ao menos um de dois problemas: caixas com bordas ou cores diferentes sem explicação, ou setas sem significado claro [@nicacio2021, p. 2]. Em um deles, a mesma forma servia para um serviço inteiro e para um pedaço do estado interno desse serviço [@nicacio2021, p. 3].

Os autores chamam essa análise de informal e dizem que uma revisão sistemática fica para depois. A amostra é pequena e foi escolhida por eles. Ainda assim, ela derruba uma desculpa comum: a de que a ambiguidade é coisa de quem está começando.

## A folha feita para dez minutos costuma durar mais
Há uma defesa comum para o desenho descuidado: "é só um rascunho". Sebastian Baltes e Stephan Diehl perguntaram a 394 pessoas que trabalham com software sobre o último esboço que tinham feito. A maioria era informal, e quase 60% nasceram em papel ou quadro branco. Mesmo assim, a maior parte foi usada por mais de uma semana e foi guardada [@baltes2014, p. 1, 7].

O rascunho vira documento sem que ninguém decida. Uma foto do quadro vai para uma pasta, e meses depois uma pessoa nova a abre sem ter estado na conversa. Três cuidados custam segundos no dia do rascunho: título com o nome do sistema, data, e o tipo em cada caixa. São os três que quem não estava lá não consegue adivinhar.

O levantamento teve participação voluntária e foi divulgado em redes e em um site de notícias de tecnologia. Ele descreve quem respondeu, e não a profissão inteira.

## Ter um desenho ajuda? Depende da pergunta
Dá trabalho manter a folha. Vale perguntar se ela muda alguma coisa.

Simon Schneider e colegas fizeram um experimento com 24 estudantes de mestrado em Hamburgo. Cada pessoa analisou duas aplicações de microsserviços parecidas: uma só com o código e uma descrição, outra também com um diagrama de fluxo de dados ligado às linhas do código. A nota média subiu de 4,79 para 6,75, em 9 pontos possíveis [@schneider2024, p. 3-5]. O maior ganho veio nas perguntas que exigiam conhecimento prévio da tecnologia, como "com quais serviços este aqui conversa?". Na pergunta em que o nome do serviço já entregava a resposta, o desenho quase não ajudou [@schneider2024, p. 8-9].

É o tipo de pergunta que um diagrama de contêineres responde. Mas há quatro cuidados.

1. O desenho do estudo é um diagrama de fluxo de dados com notas de segurança, e não um C4. A ponte entre os dois é inferência desta aula.
2. São estudantes com pouca experiência em ler Java. Quem conhece o sistema pode ganhar menos.
3. O desenho estava certo e ligado ao código. Um desenho velho pode ter efeito contrário, e isso não foi testado.
4. As mesmas pessoas passaram pelas duas condições, e o teste estatístico usado supõe grupos independentes. Um teste para medidas repetidas combinaria melhor com o plano do estudo.

Do outro lado está o experimento que Werner Heijstek descreve na tese de doutorado, com texto e diagrama lado a lado e 47 participantes. A aula [aula:c4] conta o estudo inteiro. Interessa aqui um resultado: em perguntas sobre quem se liga a quem, o diagrama não foi melhor que o texto, e quem se apoiou mais no texto acertou mais [@heijstek2012, p. 133]. O autor viu também um grupo que confiava demais no desenho e completava as lacunas por conta própria [@heijstek2012, p. 122].

Os dois resultados cabem juntos. No primeiro, o desenho entrou no lugar de **procurar no código**. No segundo, entrou no lugar de um **bom texto**. A folha vale muito quando a alternativa é abrir quarenta arquivos, e vale pouco quando já existe um parágrafo bem escrito. A conclusão prática desta aula: faça a folha e escreva a responsabilidade em cada caixa. O texto dentro do desenho não é enfeite.

# rodar
## A conversa de Igor e Sônia é uma classificação que se pode provar
O que a equipe fez no quadro tem uma forma exata. Vale vê-la, porque ela mostra onde a resposta é única e onde alguém precisa escolher.

Chame de $P$ o conjunto das partes do sistema que executam alguma coisa: portal, aplicação, cobrança, biblioteca. Diga que duas partes **andam juntas**, e escreva $x \sim y$, quando, em toda operação normal, iniciar ou parar uma inicia ou para a outra, porque as duas vivem no mesmo processo.

::: teorema As caixas que executam não dependem de quem desenha
Se "andam juntas" é decidido pelo processo em que cada parte vive, e cada parte vive em um só tipo de processo, então a relação divide $P$ em grupos sem sobra nem repetição. O número de caixas que executam é o número de grupos.
:::
::: demonstracao
Seja $f(x)$ o tipo de processo em que a parte $x$ vive. Por definição, $x \sim y$ exatamente quando $f(x) = f(y)$. Toda parte tem o mesmo processo que ela própria, então $x \sim x$. Se $f(x) = f(y)$, então $f(y) = f(x)$. Se $f(x) = f(y)$ e $f(y) = f(z)$, então $f(x) = f(z)$. A relação é reflexiva, simétrica e transitiva. Uma relação assim divide o conjunto em grupos separados que cobrem tudo, um para cada valor de $f$. $\blacksquare$
:::

Na locadora, $f$ vale "navegador" para o portal e "aplicação" para as outras três partes que executam. São dois grupos, logo duas caixas. O banco entra pela outra pergunta. Total: três.

A matemática é curta. O valor dela está na hipótese: **cada parte vive em um só tipo de processo**. A biblioteca de datas pode ser usada pela aplicação e também por uma tarefa noturna. Aí ela vive em dois processos, e a hipótese cai. A saída é não contar bibliotecas como partes, e sim como conteúdo de quem as usa. É o que o C4 faz ao dizer que bibliotecas organizam o código de dentro [@c4container].

O teorema também mostra o que ninguém precisa discutir em reunião. Dada a lista de processos, o número de caixas que executam está decidido. O que se discute é se a lista está certa, e isso se confere no servidor.

## Quanto custa acreditar que uma caixa é um plantão
A direção multiplicou três caixas por 2 mil. A primeira passada mostrou que as caixas estavam erradas. A multiplicação também merece uma visita, porque **plantão não se paga por caixa**.

O livro de confiabilidade do Google faz a conta por pessoas. A regra da casa é que ninguém passe mais de 25% do tempo de plantão, com duas pessoas ao mesmo tempo, a principal e a reserva. Com turnos de uma semana, uma equipe em um só lugar precisa de no mínimo oito pessoas [@sreoncall]. A conta é esta:

$$ \text{pessoas} = \frac{\text{pessoas de plantão ao mesmo tempo}}{\text{parte máxima do tempo}} = \frac{2}{0{,}25} = 8 $$

A locadora tem quatro pessoas. Com uma pessoa por vez, cada uma fica de plantão em uma semana de cada quatro, os mesmos 25%, mas sem reserva. Com duas por vez, cada uma passa metade das semanas de plantão. Nenhuma dessas contas usa o número de caixas.

Então o número de caixas não importa? Importa por outro caminho. Uma escala só atende várias caixas, desde que quem está nela entenda todas. Cada contêiner novo traz mais uma publicação, mais uma coisa para vigiar, mais um par de conexões que pode falhar e mais um assunto para aprender. O custo aparece no trabalho dentro da escala. Só vira outra escala quando a mesma pessoa já não dá conta, ou quando outra equipe assume.

::: exemplo O que responder à direção
"São três peças para vigiar: portal, aplicação e banco. Uma escala cobre as três. Se separarmos a cobrança, serão quatro peças na mesma escala, e passamos a cuidar também da conexão entre elas. Uma segunda escala só faria sentido com mais gente." O número de caixas entra na frase, e a conta de pessoas vem ao lado.
:::

Os 25% e as duas pessoas são a regra de uma empresa muito grande, contada por ela. Use a forma da conta e troque os números pelos seus. O que a lei brasileira diz sobre sobreaviso é assunto para o RH e o jurídico.

## Separar melhora uma coisa e piora outra, e dá para dizer qual
Igor quer separar a cobrança para que um erro dela não derrube a reserva. O desenho com uma caixa a mais parece mais seguro. Será?

Suponha que a parte de reserva funcione sem defeito em uma fração $r$ do tempo e a de cobrança em uma fração $b$, com falhas independentes. Suponha que um defeito grave em qualquer uma derrube o processo em que ela vive. A rede entre dois processos funciona em uma fração $n$.

::: teorema Quando a caixa nova protege a reserva
1. **Juntas**, a reserva funciona em $r \cdot b$ do tempo.
2. **Separadas, e a reserva não precisa da cobrança na hora**: funciona em $r$, que é maior ou igual a $r \cdot b$.
3. **Separadas, mas cada reserva chama a cobrança e espera**: funciona em $r \cdot b \cdot n$, que é menor ou igual a $r \cdot b$.
:::
::: demonstracao
No caso 1, o processo só está de pé se as duas partes estiverem sem defeito, e falhas independentes multiplicam. No caso 2, o defeito da cobrança fica no outro processo, e só $r$ conta. No caso 3, a reserva precisa de si mesma, da rede e da cobrança, e os três fatores se multiplicam. Como $b$ e $n$ ficam entre 0 e 1, $r \cdot b \cdot n \le r \cdot b \le r$. $\blacksquare$
:::

Com $r = b = 0{,}995$ e $n = 0{,}999$:

| Desenho | A reserva funciona em | Fora do ar em 30 dias |
|---|---|---|
| Juntas | 99,00% | 7,2 horas |
| Separadas, sem espera | 99,50% | 3,6 horas |
| Separadas, com espera | 98,90% | 7,9 horas |

Os números são inventados; a ordem das três linhas, não. **O que protege a reserva é ela não esperar pela cobrança.** A caixa nova sozinha não faz isso, e pode piorar. A decisão que importa está na seta, e as setas são assunto de [aula:assincc4].

O modelo deixa coisas de fora. Um defeito nem sempre derruba o processo. Falhas não são sempre independentes: as duas partes dividem o mesmo banco, e a queda dele para tudo nos três desenhos. E a versão separada costuma quebrar mais no começo, enquanto a equipe aprende a operar duas publicações.

## A folha completa da locadora, em palavras
Antes de abrir uma ferramenta, escreva a lista. O desenho é uma vista dela. Se a lista estiver errada, a figura só vai deixar o erro mais bonito.

| Caixa | Tipo e tecnologia | O que faz, em uma frase | Quem cuida |
|---|---|---|---|
| Portal | contêiner: JavaScript no navegador | Mostra ferramentas e recebe reservas | Equipe da locadora |
| Balcão | contêiner: aplicativo de tablet | Registra retirada e devolução na loja | Equipe da locadora |
| Aplicação de Locação | contêiner: Python | Decide preço, disponibilidade e cobrança | Equipe da locadora |
| Lembretes | contêiner: tarefa agendada em Python | Avisa na véspera da devolução | Equipe da locadora |
| Banco de Locações | contêiner: PostgreSQL | Guarda contratos e clientes | Equipe da locadora |
| Fotos | contêiner: depósito de arquivos | Guarda fotos do estado das ferramentas | Equipe da locadora |
| Pagamentos | sistema externo | Autoriza e estorna cartões | Empresa contratada |

O caso cresceu um pouco, para caber o que uma locadora de verdade teria. Quatro detalhes merecem atenção.

**A frase de responsabilidade evita uma caixa.** Quem lê "decide preço, disponibilidade e cobrança" encontra a cobrança sem precisar de uma caixa para ela. Igor queria que a cobrança não sumisse. Ela não some.

**Lembretes virou caixa, e a cobrança não.** Lembretes usa a mesma linguagem e talvez o mesmo repositório. Mas roda em outro horário, em outro processo, e pode falhar em silêncio sem que ninguém na loja perceba. Tem tomada própria.

**Pagamentos fica do lado de fora.** A equipe não opera nem publica essa peça. Ela aparece porque uma caixa de dentro fala com ela, o que o diagrama permite: pessoas e sistemas ligados diretamente aos contêineres entram como apoio [@c4contdiag].

**A coluna "quem cuida" não é exigida pelo C4.** Ela fica na lista, e não precisa ir para o desenho. É a primeira que o plantão procura.

# linhas
## Doze casos difíceis, com a decisão e o motivo
A lista da primeira passada tem cinco linhas, e cada uma se decide em segundos. As de um sistema real, nem sempre. Na tabela, "guia" quer dizer que a resposta está na documentação do C4. "Aula" quer dizer que a decisão é nossa, e você pode discordar com um motivo.

| A peça | Vira contêiner? | Motivo | De onde vem |
|---|---|---|---|
| Página que roda no navegador, com muito código | Sim, separada do servidor | São dois espaços de execução conversando pela rede | Guia [@c4container] |
| Site que devolve páginas prontas | Um só, com o servidor | O navegador só exibe | Guia [@c4container] |
| Função sem servidor | Sim | É executada por conta própria | Guia [@c4container] |
| Dez funções pequenas do mesmo assunto | Dez, ou um grupo com nome | Dez caixas podem esconder o desenho | Aula |
| Mesmo programa, iniciado como site e como tarefa noturna | Dois | Sobem, param e falham em separado | Aula |
| Script agendado | Sim | Um script de terminal está na lista oficial | Guia [@c4container] |
| Depósito de arquivos na nuvem | Sim | Você responde pelo que criou lá | Guia [@c4container] |
| Memória rápida (cache) em servidor próprio | Sim | Roda sozinha, e o sistema muda quando ela cai | Aula |
| Memória rápida dentro da aplicação | Não | Some quando a aplicação reinicia | Aula |
| Balanceador, firewall, servidor de nomes | Não | São nós de infraestrutura do desenho de implantação | Guia [@c4deploy] |
| Fila ou tópico | Sim, cada um | Guarda mensagens até alguém buscar | Guia [@c4filas] |
| Serviço de pagamento de outra empresa | Não: sistema externo | Outra organização o publica e responde por ele | Aula, a partir de [@c4sistema] |

Os casos marcados "aula" seguem a mesma regra: **escolha a forma que faz a pessoa de plantão contar certo**. O site e a tarefa noturna são o melhor exemplo. É o mesmo código, no mesmo repositório, publicado no mesmo instante. Com uma caixa só, ninguém pergunta "e se a tarefa não rodou esta noite?". Com duas, a pergunta aparece sozinha.

A linha das filas abre outra conversa: o que a seta que entra e sai delas promete. Ela continua em [aula:assincc4].

## O banco é o servidor ou o esquema?
Esta dúvida merece espaço próprio, porque a resposta muda o que o desenho diz sobre independência.

Rodrigo Laigner e colegas estudaram como sistemas de microsserviços cuidam dos dados. Juntaram artigos, nove aplicações de código aberto e respostas de mais de 120 profissionais. Descrevem três arranjos: tabelas próprias em um esquema dividido, um esquema para cada serviço no mesmo servidor, e um servidor para cada serviço. O último foi o preferido, com 43% das respostas [@laigner2021, p. 3349-3351]. Os outros dois, portanto, continuam vivos.

Veja o que o diagrama mostra em cada arranjo.

| Arranjo | No diagrama de contêineres | O que não aparece |
|---|---|---|
| Tabelas próprias, mesmo esquema | Uma caixa de dados, com duas setas chegando | Quem pode mexer em qual tabela |
| Um esquema para cada um, mesmo servidor | Duas caixas de dados | As duas caem juntas se o servidor cair |
| Um servidor para cada um | Duas caixas de dados | Quase nada |

O segundo e o terceiro arranjos geram **o mesmo desenho**, com comportamentos opostos na madrugada. Isso não é defeito do C4. O autor trata cada esquema como a coisa que existe na arquitetura e deixa o servidor para o desenho de implantação, porque no ambiente de teste os dois podem dividir uma máquina e em produção não [@c4container; @c4deploy]. É uma escolha que tem preço. Se você só tiver tempo para uma folha, escreva no rodapé: "os dois esquemas dividem um servidor".

O primeiro arranjo é o mais traiçoeiro, e o desenho ajuda. Duas aplicações com setas para a mesma caixa de dados são o retrato de um acoplamento. Uma mudança de tabela feita por uma pode quebrar a outra, sem que haja seta entre as duas. Os caminhos para sair dessa situação estão em [aula:bancocomum].

## Seis caixas, 203 respostas para "quem cai junto?"
O caso do servidor dividido é um exemplo de algo mais geral, que dá para contar. A folha diz quais são as caixas. Ela não diz quais moram na mesma máquina.

Cada jeito de repartir as caixas em máquinas é uma divisão do conjunto em grupos. O número de divisões possíveis se chama número de Bell. Ele se calcula a partir dos anteriores: fixe uma caixa, escolha quantas das outras **não** moram com ela e reparta essas.

$$ B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k, \qquad B_0 = 1 $$

| Caixas suas no desenho | Jeitos de dividir em máquinas |
|---|---|
| 3 | 5 |
| 4 | 15 |
| 5 | 52 |
| 6 | 203 |
| 7 | 877 |

A locadora tem seis caixas próprias. O mesmo diagrama de contêineres combina com 203 arranjos, e cada um responde de um jeito à pergunta "se uma máquina parar, o que para com ela?". Na prática, muitos são absurdos: ninguém põe o tablet da loja dentro do servidor. Sobram dezenas.

O número não é um defeito da folha. É a medida exata do que ela escolheu calar, e o motivo para o desenho de implantação existir em separado. Use-o quando alguém disser "mas já temos o diagrama" em uma conversa sobre recuperação de desastre.

## O que se escreve dentro da caixa e em cima da seta
A caixa pede quatro coisas: nome, tipo, tecnologia e uma descrição curta. A seta pede um verbo coerente com a direção e, entre contêineres, o protocolo. São recomendações do guia de notação, que também desaconselha a palavra "usa" sozinha e pede uma legenda em todo desenho [@c4notacao]. O C4 não impõe forma nem cor.

Cada item responde a uma pergunta que alguém faria.

| Item | A pergunta que ele evita |
|---|---|
| Tipo, entre colchetes | "Isto é um programa, um banco ou um pedaço?" |
| Tecnologia | "Quem da equipe sabe mexer aqui?" |
| Descrição | "O que para de funcionar se isto parar?" |
| Verbo | "O que uma pede à outra?" |
| Protocolo | "Que porta e que credencial entram nessa conversa?" |

**A direção precisa de um combinado.** O autor aceita duas convenções: a seta como dependência ("lê de") ou como fluxo de dados ("envia para"). Pede só que o texto combine com a ponta [@c4faqdiag]. As duas dão setas contrárias em um caso comum. A aplicação lê do banco: pela dependência, a seta vai da aplicação ao banco; pelo fluxo de dados, vai do banco à aplicação.

Isso já aconteceu em público. Nicacio e Petrillo pegaram um desenho da Netflix, escreveram o arquivo que descreve aquele sistema e geraram a figura de novo com um programa. As setas saíram **invertidas** em relação ao original [@nicacio2021, p. 4]. Os dois desenhos estavam coerentes com o seu combinado. Faltava alguém dizer qual era.

Esta aula usa uma regra só: a seta sai de quem **inicia** a conversa. Ela tem uma vantagem para o plantão. Seguindo as setas ao contrário, você descobre quem sente a queda de uma peça.

**Cada seta também é uma permissão.** Se Lembretes tem uma seta "lê devoluções" para o banco, existe uma credencial que permite isso. A lista de setas, lida assim, vira uma lista do que cada peça precisa poder fazer. Lembretes lê; não grava. O Portal não tem seta para o banco, então não deveria ter senha dele. Quando a permissão real é maior que a seta, sobrou acesso. Quando a seta existe e a permissão não aparece em lugar nenhum, alguém está usando a credencial de outra peça. Reduzir o acesso até o tamanho da seta é assunto de [aula:menorpriv].

## Uma folha que se pode ler por programa
Se a lista está escrita, um programa consegue revisá-la. O exemplo abaixo guarda a locadora em Python e faz duas coisas: procura rótulos incompletos e responde quem pode sentir a parada de uma peça.

```python rodar
caixas = {
    "Portal": "JavaScript",
    "Balcão": "Kotlin",
    "Aplicação": "Python",
    "Lembretes": "",
    "Banco": "PostgreSQL",
    "Fotos": "depósito de arquivos",
}
fora = {"Pagamentos"}
setas = [
    ("Portal", "envia reserva", "HTTPS", "Aplicação"),
    ("Balcão", "registra devolução", "HTTPS", "Aplicação"),
    ("Aplicação", "grava locação", "SQL", "Banco"),
    ("Aplicação", "guarda foto", "HTTPS", "Fotos"),
    ("Aplicação", "usa", "HTTPS", "Pagamentos"),
    ("Lembretes", "lê devoluções", "", "Banco"),
]
for nome, tecnologia in caixas.items():
    if not tecnologia:
        print("falta a tecnologia em", nome)
for origem, verbo, protocolo, destino in setas:
    if verbo in ("", "usa", "acessa"):
        print("verbo vago:", origem, "->", destino)
    if not protocolo:
        print("sem protocolo:", origem, "->", destino)


def sentem(parada):
    achadas, novas = set(), {parada}
    while novas:
        novas = {o for o, _, _, d in setas if d in novas}
        novas -= achadas
        achadas |= novas
    return sorted(achadas)


for peca in ("Banco", "Fotos", "Portal"):
    print("se parar", peca, "->", sentem(peca) or "ninguém")
```

A primeira parte achou três falhas que ninguém precisa procurar com os olhos: Lembretes sem tecnologia, um "usa" e uma seta sem protocolo. A segunda respondeu que a parada do banco pode chegar a quatro peças, e que a parada das fotos pode chegar a três. Em Structurizr ou em outra ferramenta de desenho como código, a ideia é a mesma, com outra escrita.

```svg alt="O Banco parou. Seguindo as setas ao contrário, chega-se a Aplicação, Lembretes, Portal e Balcão, em amarelo. Fotos fica de fora" legenda="Comece no Banco, em vermelho, e ande contra as setas. Amarelo é quem pode sentir a parada. Fotos não fica amarela: ela não inicia conversa com ninguém."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M66 86L105.7 134.3" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M112 142L101.0 138.1L110.3 130.5z" fill="#facc15"/><path d="M200 86L173.0 133.3" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M168 142L167.8 130.3L178.2 136.3z" fill="#facc15"/><path d="M166 196L200.3 245.8" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M206 254L195.4 249.2L205.3 242.4z" fill="#facc15"/><path d="M334 86L265.9 246.8" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M262 256L260.4 244.5L271.4 249.1z" fill="#facc15"/><path d="M114 196L83.4 243.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M78 252L78.4 240.3L88.5 246.8z" fill="#a9bdd3"/><rect x="14" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="66.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="148" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Balcão</text><rect x="282" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="334.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Lembretes</text><rect x="78" y="144" width="124" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="140.0" y="175" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Aplicação</text><path d="M14 265v36a56.0 9 0 0 0 112 0v-36" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="70.0" cy="265" rx="56.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Fotos</text><path d="M170 265v36a58.0 9 0 0 0 116 0v-36" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><ellipse cx="228.0" cy="265" rx="58.0" ry="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="228" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Banco</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M206 254L166 196L66 86"/></circle><text x="392" y="206" font-size="15" text-anchor="end" fill="#facc15">a parada</text><text x="392" y="226" font-size="15" text-anchor="end" fill="#facc15">sobe contra</text><text x="392" y="246" font-size="15" text-anchor="end" fill="#facc15">as setas</text></svg>
```

Por que o resultado diz "pode sentir", e não "vai parar"? Porque há um limite que se prova.

::: teorema O desenho dá um teto para o estrago
Suponha que toda conversa entre peças esteja desenhada, com a seta saindo de quem inicia, e que uma peça só possa ser afetada pela parada de outra com quem ela inicia conversa, direta ou indiretamente. Então toda peça afetada pela parada de $x$ está entre as que alcançam $x$ seguindo as setas.
:::
::: demonstracao
Tome uma peça $y$ afetada pela parada de $x$. Pela hipótese, existe uma sequência $y = p_0, p_1, \dots, p_k = x$ em que cada $p_i$ inicia conversa com $p_{i+1}$. Como toda conversa está desenhada, há uma seta de cada $p_i$ para $p_{i+1}$. Logo $y$ alcança $x$ pelas setas. $\blacksquare$
:::

O contrário não vale. O Portal alcança Fotos, mas uma aplicação bem-feita mostra a ferramenta sem a foto e segue. **O diagrama diz quem investigar. Não diz quem caiu.** Para saber quem de fato para, é preciso conhecer o comportamento de cada seta: quem espera, por quanto tempo e o que faz quando a resposta não vem.

As duas hipóteses também falham na vida real. Uma seta esquecida derruba o teto. E existem caminhos que não são conversa: duas peças na mesma máquina, um certificado que vence para todas, uma tabela dividida. Por isso o desenho de implantação existe, e por isso a próxima parte trata do desenho que envelheceu.

## Uma caixa pode ser grande ou pequena demais
O teste das duas perguntas diz se algo **pode** ser caixa. Não diz se aquela divisão ajuda. O estudo da Meta mostra os dois exageros na mesma empresa.

Uma plataforma que hospeda modelos de aprendizado de máquina gerava um identificador de serviço para cada modelo. Em um dia qualquer, cerca de 60% dos serviços observados eram dela. Outra peça, um agendador de treinos, aparecia como um serviço só, com mais de 270 mil cópias em execução [@huye2023, p. 423]. No primeiro caso, uma ideia virou milhares de nomes. No segundo, um nome escondeu um mundo.

A regra que tiramos daí, e que é da aula: **desenhe uma caixa por papel, e não por identificador**. Mil funções geradas a partir do mesmo molde, com o mesmo dono e o mesmo modo de falhar, são uma caixa com a nota "uma por cliente". Um programa único que faz quatro trabalhos, com quatro donos e quatro modos de falhar, é uma caixa cuja descrição não cabe em uma frase. O primeiro caso se resolve no desenho. O segundo é um aviso sobre o sistema.

## Um modelo de linguagem é uma caixa?
Sistemas que chamam modelos de linguagem trouxeram dúvidas novas para a mesma folha. O teste continua servindo.

O modelo de um fornecedor, acessado pela rede, é um sistema externo: outra organização o publica e muda. Um modelo que a sua equipe hospeda é um contêiner. A coleção de textos usada nas buscas guarda dados, e é outro. O texto da instrução que você envia ao modelo vive dentro da aplicação e não ganha caixa.

E o "agente"? Andreas Rausch e Stefan Wittek descreveram três sistemas desse tipo, feitos com a indústria, em uma adaptação do C4. Os agentes aparecem no nível de componentes. No de contêineres ficam os programas, o banco e o servidor do modelo, com o protocolo em cada linha [@rausch2026, p. 2-4]. A lição que eles relatam interessa a qualquer sistema: ao escrever só o protocolo na linha, perderam a informação do **que** passava por ela [@rausch2026, p. 5]. "HTTPS" diz por onde. "Envia o contrato para resumir" diz o quê. Em um sistema que manda texto de clientes para fora da empresa, a segunda frase é a que a área de privacidade procura.

## Quando são quarenta caixas
Com sete caixas, uma folha serve. Com quarenta, a mesma folha vira um emaranhado que ninguém abre. O autor do C4 avisa que uma tela maior não resolve, porque o esforço de ler cresce junto, e propõe dividir em vários desenhos do mesmo nível, cada um com um foco [@c4faq].

O exemplo dele é de um sistema com oito serviços. Em vez de uma figura com os oito, oito figuras: cada uma põe um serviço no meio e mostra quem fala com ele e com quem ele fala. A perda também é dita: some a visão do todo [@c4faq].

Na prática, três cortes funcionam. A sugestão de quando usar cada um é desta aula.

| Corte | Mostra | Bom para |
|---|---|---|
| Uma peça e seus vizinhos | Uma caixa no centro e as setas que chegam e saem dela | Plantão e quem vai mudar aquela peça |
| Uma jornada | As caixas que uma reserva atravessa | Conversa com produto e análise de demora |
| Um grupo com nome | Um par de aplicação e banco como uma moldura fechada | Visão geral com dez molduras |

O que torna isso viável é a lista. Se cada figura é desenhada à mão, quarenta figuras são quarenta coisas para corrigir. Se todas saem do mesmo arquivo, trocar o nome de uma caixa troca em todas. O programa de "Uma folha que se pode ler por programa" já tem o necessário: "vizinhos de X" é um filtro sobre a lista de setas.

Cuidado com um corte tentador: tirar da figura as setas "menos importantes" sem avisar. O teto que provamos depende de toda conversa estar desenhada. Se a figura é parcial, escreva no título: "contêineres da reserva; conversas com Lembretes não aparecem".

## O aplicativo no bolso das pessoas tem muitas versões
O Balcão e o Portal estão na mesma linha da tabela de tipos, e se comportam de modos opostos no dia da mudança. O Portal chega novo a cada visita. O aplicativo instalado muda quando a pessoa atualiza, e há quem passe meses sem atualizar.

O desenho mostra uma caixa. Em execução, existem a versão de hoje, a do mês passado e a de um tablet esquecido na gaveta da segunda loja, todas falando com a mesma aplicação. A caixa não está errada. Falta um aviso na descrição: "versões antigas continuam em uso". Essa frase muda a decisão de quem pensa em apagar um campo da resposta. O jeito de mudar com duas versões no ar é assunto de [aula:expandir].

O mesmo vale, em escala menor, para qualquer peça com várias cópias trocadas aos poucos. Durante a troca, duas versões da Aplicação de Locação atendem juntas por alguns minutos. **Uma caixa é um papel que alguém cumpre, e não uma cópia.**

## A borda do sistema é uma decisão sobre pessoas
O retângulo tracejado em volta das caixas diz "isto é nosso". O guia define sistema de software pela equipe: algo que um time constrói, possui, responde por ele e enxerga por dentro. Muitas vezes a borda do sistema é a borda do time [@c4sistema].

Uma consequência surpreende quem trabalha com microsserviços. Enquanto um time só cuida de tudo, cada serviço aparece como um grupo de contêineres dentro da mesma borda, em geral a aplicação e o seu banco. Quando cada serviço ganha um time, o guia passa a tratá-lo como sistema próprio, com o seu próprio desenho [@c4micro]. A aula [aula:lentes] acompanha essa mudança. Para esta, fica a regra: não procure a caixa "microsserviço" no diagrama de contêineres. Ela não existe. Existe um par de caixas, e o par pode ganhar uma moldura com nome.

A borda também decide quais detalhes você tem direito de mostrar. Dentro dela, você conhece a tecnologia. Fora, muitas vezes, só supõe. Desenhar por dentro o sistema de outra equipe é publicar um palpite com cara de fato.

### A caixa que não passou no teste tinha três pessoas
A regra das duas perguntas às vezes tira da parede uma caixa em que alguém trabalha. Esta cena é composta e fictícia.

Na Rádio Maré Alta, um desenho de quatro caixas está na parede há dois anos: Programação, Acervo, Comerciais e Banco. Micaela aplica o teste. Programação liga e desliga. Acervo e Banco guardam o que não pode sumir. **Comerciais** é um módulo dentro do mesmo programa da Programação: não sobe sozinho, não cai sozinho. Vira componente e sai da folha.

Nivaldo cuida de Comerciais, com mais duas pessoas. Ele olha a versão nova e pergunta, baixo:

"E a gente, está onde?"

Micaela responde o que qualquer pessoa cuidadosa responderia: "isso não muda nada no trabalho de vocês". Nivaldo não discute. Na semana seguinte aparece com uma proposta técnica: separar Comerciais em um serviço próprio, "para isolar falhas".

### Três explicações, e só uma é técnica
**A falha existe.** Em um ano, dois defeitos de Comerciais derrubaram a rádio. Separar teria isolado os dois. A proposta merece conta.

**A caixa era um crachá.** Quem visita a rádio lê a parede. Sem caixa, três pessoas somem da única figura que todos conhecem. Adam Grant, Justin Berg e Daniel Cable estudaram algo vizinho, os nomes de cargo. Em um serviço de saúde, quem criou para si um título que dizia o próprio valor relatou menos esgotamento cinco semanas depois, e os dois grupos de comparação, não [@grant2014]. Título não é caixa de diagrama. O estudo só ajuda a levar a sério uma ideia: o nome com que o trabalho aparece mexe com quem o faz.

**A caixa valia dinheiro.** Micaela só descobre esta perguntando. No ano passado, o setor de pessoas definiu a faixa de "líder de sistema" pelo desenho da parede. Sem caixa, Nivaldo pode perder a faixa na próxima revisão.

Antes de saber disso, Micaela tinha pensado em apego. É a leitura errada e a mais à mão. Graham Brown e colegas viram por que ela é perigosa. Onde há confiança, as pessoas defendem menos o território. Quando alguém o defende mesmo assim, os colegas o julgam com mais dureza [@brown2013]. Em uma equipe que se dá bem, portanto, Nivaldo tem mais motivo para não dizer a verdade e embrulhá-la em "isolar falhas". Dos dois estudos, lemos os resumos.

### O que a separação custaria
Nivaldo e Micaela fazem a conta juntos. Separar leva 120 horas, e manter uma publicação a mais leva 6 horas por mês: 192 horas no primeiro ano. Os dois defeitos do ano passado tomaram 14 horas de conserto, somadas, e 50 minutos de silêncio no ar. Um teste automático antes de publicar teria pegado ambos, por umas 20 horas de trabalho. Os números são inventados, e a conclusão vale só para eles: hoje, separar é caro para o que resolve.

Micaela poderia **devolver a caixa** à folha. Compraria paz, e no próximo plantão alguém tentaria reiniciar Comerciais sozinho. Poderia **tirar e seguir**, com a regra do seu lado, e perder a confiança de quem conhece aquele código. Ela escolhe **separar as duas perguntas que a parede respondia de uma vez**. A folha de contêineres diz o que roda. Ao lado, do mesmo tamanho, uma tabela diz quem cuida do quê, e Comerciais está lá, com três nomes e o que para se o módulo falhar.

Falta o dinheiro, que não é dela. Micaela escreve ao setor de pessoas, com cópia para Nivaldo: "o desenho mudou por um critério técnico; a responsabilidade dele não mudou; peço que a faixa não use este desenho como prova". A resposta demora um mês. Nesse mês, Nivaldo fica sem saber, e Micaela também não pode prometer.

::: exercicio Dê a notícia antes da parede
Você vai tirar da folha a caixa "Relatórios", cuidada por Selma há seis anos, porque é uma biblioteca dentro de outro programa. Escreva a mensagem a ela, em até cinco frases, antes de publicar.
:::
::: solucao
Uma versão: "Selma, na próxima versão da folha de contêineres, Relatórios deixa de ser uma caixa, porque roda dentro do Faturamento e não liga nem desliga sozinho. O seu trabalho e a sua responsabilidade continuam iguais, e vão aparecer na tabela 'quem cuida do quê', na mesma página. Há alguma decisão que usa a caixa hoje, como acesso, plantão, cargo ou verba? Se houver, resolvo com quem decide antes de publicar, na sexta. E se eu errei no critério, me mostra onde."

**Correção, de 0 a 5.** Conta antes de publicar e dá a razão técnica em uma frase (1). Diz onde o trabalho dela vai aparecer (1). Pergunta o que mais depende da caixa (2). Não promete cargo nem emprego que não são seus (1). "Isso não muda nada" tira um ponto: você ainda não sabe.
:::

**Um degrau acima.** Quem é principal pergunta, antes de mudar um desenho muito visto, o que mais foi pendurado nele. A diretora da rádio tem um problema maior do que Nivaldo. Enquanto a faixa salarial depender de aparecer como caixa, cada módulo terá um bom motivo técnico para virar serviço. Ela aprovou essa regra por ser objetiva e rápida de aplicar. Em dois anos, o sistema teria o formato da folha de pagamento.

## O monólito modular mostra para que serve o teste
A primeira passada disse que os módulos de um monólito modular são componentes. Ruoyu Su e Xiaozhou Li resumiram 64 textos da indústria sobre esse estilo e encontraram descrições que não fecham entre si. Uma lista de características diz que a aplicação funciona como **um** processo. Na mesma lista, os módulos podem ser implantados com autonomia, e cada um pode rodar em uma máquina virtual dedicada [@su2024mod, p. 2].

As frases não podem valer ao mesmo tempo para o mesmo sistema. O teste do contêiner separa os casos em segundos. Todos os módulos sobem e caem juntos? Uma caixa, seja qual for o nome que a equipe dê. Um módulo roda em outra máquina, com processo próprio? É outra caixa, mesmo que a apresentação diga "monólito". O que o módulo ganha com fronteiras boas por dentro, sem sair do processo, está em [aula:modular].

É esse o serviço da definição estreita: ela não elogia nem condena o estilo. Ela impede que duas pessoas digam a mesma palavra e paguem contas diferentes.

# quebre
## Cinco caixas que viraram uma: o caso do Istio
Na locadora, três caixas nunca existiram de verdade. No Istio, cinco existiram, foram operadas por muita gente e deixaram de valer a pena.

O Istio é um programa de código aberto que cuida do tráfego entre serviços. A parte que comanda, o plano de controle, nasceu com cinco microsserviços: configuração do tráfego, identidade, validação, injeção e um quinto, que aplicava políticas e recolhia medidas. O relato publicado na *IEEE Software* foi escrito por Nabor Mendonça, da Universidade de Fortaleza, com três pessoas do Google ligadas ao projeto [@mendonca2021, p. 18-19, 21].

O retorno de quem usava foi duro. Os ganhos prometidos eram publicar e crescer cada parte em separado, e isolar a segurança. Na maioria das instalações, uma só equipe instalava e operava as cinco peças, sempre juntas. Quase todo o gasto de máquina vinha de uma única função, então crescer as outras em separado valia pouco. E as peças tinham poderes tão parecidos que invadir uma equivalia a invadir qualquer outra [@mendonca2021, p. 19].

Menos de três anos depois do lançamento, quatro das cinco viraram um programa só, o istiod. A quinta foi retirada, e o trabalho dela passou para outra parte do sistema [@mendonca2021, p. 18-19].

```svg alt="Em cima, cinco caixas separadas: Pilot, Citadel, Galley, Injector e Mixer. Embaixo, uma caixa istiod com quatro partes tracejadas dentro" legenda="Borda cheia é o que se liga e desliga; tracejada é divisão interna. Os nomes ficaram, e o número de coisas para operar caiu. Desenho desta aula, a partir do relato de Mendonça e colegas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">antes: cinco peças para ligar</text><rect x="12" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="47" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Pilot</text><rect x="88" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="123" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Citadel</text><rect x="164" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="199" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Galley</text><rect x="240" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="275" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Injector</text><rect x="316" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="351" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Mixer</text><path d="M200 102v26" stroke="#a9b7c6" stroke-width="3"/><path d="M200 138l-8 -12h16z" fill="#a9b7c6"/><text x="20" y="168" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">depois: uma</text><rect x="12" y="182" width="376" height="92" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="204" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">istiod</text><rect x="24" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="65" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Pilot</text><rect x="114" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="155" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Citadel</text><rect x="204" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="245" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Galley</text><rect x="294" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="335" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Injector</text><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">tracejado: parte de dentro</text><text x="200" y="321" font-size="15" text-anchor="middle" fill="#a9b7c6">o trabalho do Mixer foi para os proxies</text></svg>
```

O detalhe mais útil para esta aula vem no fim do relato. Por dentro, a separação lógica continuou, e cada capacidade seguiu com a própria interface [@mendonca2021, p. 19]. Em C4: cinco contêineres viraram um, e os nomes foram para o desenho de componentes. **Nada do que era importante deixou de ter nome. Mudou o que precisa ser ligado.**

A equipe conta também por que errou. Confundiu a própria experiência de operar com a de quem instalaria o programa [@mendonca2021, p. 20]. É a pergunta de Sônia feita à pessoa errada. "Quais dessas eu consigo reiniciar?" depende de quem é "eu".

::: limite O que esse caso não prova
É um relato de quem tomou a decisão, publicado depois que ela deu certo na visão de quem escreve. Não traz medida de antes e depois. E o programa é instalado por clientes, situação em que os próprios autores dizem que muitas peças atrapalham mais. Um banco que opera o próprio sistema, com dez equipes, pode chegar ao contrário.
:::

## Outros três que voltaram, e quanto acreditar
Ruoyu Su, Xiaozhou Li e Davide Taibi procuraram, em artigos e em textos da indústria, organizações que saíram de microsserviços e voltaram para uma aplicação só. Selecionaram 32 textos e acharam quatro casos: Istio, o monitoramento de vídeo do Prime Video, Segment e InVision [@su2024voltar].

Os motivos se repetem: custo, complexidade, dificuldade de crescer, desempenho e organização do time. No Prime Video, a empresa declarou uma redução de mais de 90% no custo de infraestrutura daquele serviço [@su2024voltar]. O número circula muito, quase sempre sem três avisos. É declarado pela própria empresa. Vale para uma ferramenta interna, e não para o Prime Video inteiro. E parte do gasto vinha do jeito de passar imagens entre as peças, que um outro desenho com várias caixas também poderia corrigir. O último aviso é leitura desta aula.

Quatro casos em 32 textos também dizem algo sobre o outro lado. Eles não informam quantas organizações separaram e ficaram satisfeitas. Quem volta escreve um texto. Quem está bem costuma não escrever.

## Quanto custa uma linha entre duas caixas
No desenho, separar é riscar uma linha. Na máquina, a chamada que era interna passa a atravessar a rede, com dados empacotados na ida e na volta. Dá para ver o preço em um estudo que passou pelo meio do caminho.

Diogo Faustino e colegas, em Lisboa, levaram um sistema de literatura do monólito para um monólito modular e dele para microsserviços. Mediram o tempo de resposta médio de quatro funções, executadas 50 vezes em sequência, com duas quantidades de dados [@faustino2022, p. 7]. Uma delas, a listagem de fontes:

| Versão | Caixas de aplicação | 100 fragmentos | 720 fragmentos |
|---|---|---|---|
| Monólito | 1 | 17 ms | 61 ms |
| Monólito modular | 1 | 22 ms | 629 ms |
| Microsserviços | várias | 438 ms | 4.317 ms |

```svg alt="Três barras: monólito 17 milissegundos, monólito modular 22, microsserviços 438" legenda="O comprimento é o tempo médio. As duas primeiras versões têm uma caixa de aplicação; a terceira, várias. Com 720 fragmentos o quadro muda: 61, 629 e 4.317. Dados de Faustino e colegas, um sistema acadêmico."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">listagem de fontes, 100 fragmentos</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3">monólito</text><rect x="20" y="72" width="10.9" height="22" rx="3" fill="#34d399"/><text x="38.8675799086758" y="89" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">17 ms</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">monólito modular</text><rect x="20" y="134" width="14.1" height="22" rx="3" fill="#6aaeff"/><text x="42.06392694063927" y="151" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">22 ms</text><text x="20" y="188" font-size="15" text-anchor="start" fill="#e6edf3">microsserviços</text><rect x="20" y="196" width="280.0" height="22" rx="3" fill="#fb8b8b"/><text x="308.0" y="213" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">438 ms</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo médio de resposta</text></svg>
```

A leitura fácil seria "a rede custa vinte vezes". A tabela não deixa. Com mais dados, **o monólito modular já ficou dez vezes mais lento**, sem rede nenhuma, porque os módulos passaram a trocar cópias de dados em vez de objetos ligados. A fronteira custou antes da linha. A linha custou de novo. E na função que não dependia da quantidade de fragmentos, a diferença foi bem menor: de 29 para 155 ms, no cenário menor [@faustino2022, p. 7].

Grzegorz Blinowski e colegas chegaram a um resultado compatível por outro caminho. Construíram a mesma aplicação em quatro versões. Em uma máquina só, a versão única atendeu mais pedidos que a separada. A diferença foi pequena na função que calculava muito. Na função leve, a versão única atendeu mais que o dobro em .NET e 1,37 vez em Java, porque passar o pedido adiante custava quase tanto quanto o trabalho [@blinowski2022, p. 20364-20365]. Nos testes em nuvem, com a porta de entrada em outra máquina, essa diferença deixou de ser percebida [@blinowski2022, p. 20368]. Isso sugere uma regra de bolso, que é desta aula: **quanto menor o trabalho feito do outro lado, mais cara é a linha**. As duas medições são de aplicações de teste ou de um sistema acadêmico, e nenhuma prevê o seu número.

## Guardar dentro da caixa errada
A confusão entre os dois sentidos de contêiner tem uma versão que perde dados. A pessoa ouve que "o banco é um contêiner", o que é verdade no C4. Sobe então o banco em um contêiner Docker, sem volume externo. Funciona por semanas. Um dia alguém troca o contêiner por uma versão nova, que é o procedimento recomendado para esse tipo de peça [@nist190, p. 4], e os dados vão embora com o antigo.

O desenho pode avisar sem crescer. Na caixa do banco, escreva a tecnologia e onde o dado fica: "PostgreSQL gerenciado", "PostgreSQL com volume próprio". São três palavras. O resto é do desenho de implantação.

## O desenho envelhece, e cada fonte da verdade é meio cega
O guia oficial diz que o diagrama de contêineres muda devagar, com exceção de sistemas com muitos microsserviços ou funções [@c4faqdiag]. Em uma empresa como a Meta, serviços nascem e são aposentados todos os dias [@huye2023, p. 423]. Na locadora, uma peça nova por ano já é notícia. O ritmo muda, e o problema é o mesmo: ninguém avisa o desenho.

A alternativa é tirar o desenho de algo que não mente. Existem três fontes, e cada uma tem um ponto cego.

| De onde tirar | O que ela vê | O que ela não vê |
|---|---|---|
| Arquivo que descreve a implantação | As peças declaradas e de quem dependem para subir | Conversas que ninguém declarou, e peças criadas à mão |
| Tráfego e registros em execução | Quem falou com quem, de verdade | Quem não falou durante a observação |
| Código-fonte | As chamadas que podem acontecer | Endereços que só existem na configuração |

A terceira coluna é, em boa parte, inferência desta aula. Alguns pedaços têm fonte. Tomas Cerny e colegas revisaram as técnicas de reconstrução e concluíram que as ferramentas para microsserviços se apoiam mais na execução, enquanto a análise do código ainda estava pouco desenvolvida em 2022 [@cerny2022]. O guia do C4 sugere registros e rastros de execução como fonte para desenhar contêineres [@c4faqdiag].

No Brasil, Alcides Mignoso e Silva, em dissertação da Universidade Federal de São Carlos, construiu um mapa de dependências em tempo real para o Kubernetes sem mexer nas aplicações: a ferramenta observa a rede e conta conexões. Ele relata os limites da própria medida. Usou uma janela única de cinco minutos e avisa que janelas menores ou maiores poderiam mudar o grafo [@silva2025, p. 91]. Aplique isso aos Lembretes da locadora. A tarefa roda uma vez por noite. Um mapa feito às dez da manhã, com janela de cinco minutos, jura que ela não existe.

::: exemplo Um combinado que cabe em uma equipe pequena
O desenho mora em um arquivo de texto, junto do código. Toda mudança que cria, remove ou religa uma caixa traz a mudança no arquivo, na mesma revisão. Uma vez por trimestre, alguém compara o arquivo com o que está no ar e com uma semana inteira de tráfego. Diferença achada vira pergunta, e não correção automática: às vezes quem está errado é o sistema.
:::

## O programa que desenha por você
Marco De Luca e colegas testaram um processo em que um modelo de linguagem lê um repositório e escreve a documentação da arquitetura, com uma seção de contêineres. Vinte e duas pessoas avaliaram o texto gerado para repositórios em que tinham trabalhado. A avaliação geral foi boa. O defeito mais citado, com 32 menções, foi o desenho: incompleto, confuso ou errado. A visão de implantação veio em segundo [@deluca2026, p. 1, 9].

Faz sentido com tudo o que vimos. O repositório mostra pastas, e o modelo cai no atalho da pasta. O que roda separado, o que divide servidor e quem cuida de cada peça costumam morar fora do código. Use o rascunho automático como lista de candidatos, e passe cada nome pelas duas perguntas.

## Quando esta folha não é a certa
O autor do C4 diz para que ele foi pensado: sistemas feitos sob medida, em qualquer linguagem e em qualquer lugar. Ele reconhece dois casos em que o modelo serve menos. Um é o programa embarcado em equipamento. O outro é a solução que nasce de um produto pronto com muita configuração, e ele cita SAP e Salesforce. Mesmo ali, os dois primeiros desenhos podem ajudar [@c4faq].

Acrescente três situações do dia a dia, que são leitura desta aula.

- **Um programa e um banco, e mais nada.** Duas caixas e uma seta cabem em uma frase no arquivo de apresentação do projeto. Desenhe quando surgir a terceira peça.
- **A pergunta é "em que ordem?".** Quem investiga uma reserva que sumiu precisa da sequência dos passos. O desenho certo é o dinâmico, em [aula:c4din].
- **A pergunta é "quem decide isso?".** Nenhuma caixa responde. A conversa é sobre donos e papéis, e um desenho técnico na mesa costuma atrasá-la.

Uma comparação feita no Brasil ajuda a não tratar o C4 como resposta única. Leonardo Barreto, na Universidade Federal do Amazonas, comparou o C4 com o modelo 4+1 em contexto ágil. O resumo da dissertação informa que não houve diferença significativa na correção da documentação produzida [@barreto2024]. O nome do método decide menos do que o cuidado de quem o usa.

## O que a folha cala, e quem paga pelo silêncio
Um desenho limpo pode dar conforto demais. Três silêncios machucam gente que não estava na sala.

**Dados de pessoas.** O banco da locadora guarda nome, documento e endereço. A caixa diz só "guarda contratos e clientes". A Lei Geral de Proteção de Dados manda que quem trata dados pessoais mantenha registro das operações que realiza [@lgpd, art. 37]. A lista de caixas que guardam é um bom começo para esse registro, porque obriga a olhar também para o depósito de fotos e para a tarefa que lê telefones. Não é o registro. Faltam finalidade, base legal, prazo e outras informações que a pessoa encarregada vai pedir.

**O trabalho de quem opera.** "Uma caixa a mais" parece barato para quem desenha e não atende o telefone. Convide quem está no plantão para a conversa em que a caixa nasce. Na primeira passada, foi a pergunta de Sônia que resolveu o quadro.

**O mapa nas mãos erradas.** Tecnologias, protocolos e o caminho até o banco ajudam quem defende e quem ataca. Versão exata, endereço e credencial não pertencem a este desenho. Decida quem pode ver a folha com o mesmo cuidado que dá ao código.

# agora
## Cinquenta minutos para a primeira folha
Um roteiro para uma equipe que nunca fez a sua. Os tempos são sugestão desta aula.

1. **Dez minutos, em silêncio.** Cada pessoa escreve em papéis os nomes das peças do sistema, sem conversar. As diferenças entre as listas são o material da reunião.
2. **Quinze minutos, duas perguntas.** Passe cada papel por "liga e desliga sozinho?" e "guarda o que não pode sumir?". Quem atende o plantão responde primeiro. O que receber dois "não" vai para um canto chamado "dentro de alguma caixa".
3. **Dez minutos, uma frase por caixa.** Escreva o que ela faz. Se a frase precisar de "e também" duas vezes, anote. É assunto para outro dia.
4. **Dez minutos, setas em voz alta.** "O Portal envia reserva à Aplicação por HTTPS." Seta que ninguém consegue ler sai do quadro.
5. **Cinco minutos, o teste da parada.** Escolha uma caixa e siga as setas ao contrário. Pergunte a quem opera: "foi isso que aconteceu da última vez?".

O quinto passo é o único que confere a folha com a realidade. Não o corte.

## Exercícios
::: exercicio 1. Conte as caixas
Uma biblioteca comunitária tem: um site com páginas prontas, feito em PHP; o mesmo código executado de madrugada para calcular atrasos; uma planilha em um disco dividido, com as doações; um banco MySQL; e uma biblioteca de código para gerar códigos de barras. Quantos contêineres?
:::
::: solucao
Quatro. O site é um: o navegador só exibe páginas prontas. A execução da madrugada é outro, porque começa, termina e falha em separado, mesmo sendo o mesmo código. O banco é o terceiro. A planilha é o quarto: um arquivo em disco dividido é um lugar que guarda dados, e perder as doações seria grave. A biblioteca de código de barras viaja dentro do site.

A planilha é a que mais se esquece, porque ninguém a chama de sistema.
:::

::: exercicio 2. Três desenhos para dois arranjos
Dois serviços, Reservas e Entregas, dividem um servidor PostgreSQL. No arranjo A, os dois usam o mesmo esquema. No arranjo B, cada um tem o seu. Desenhe em palavras os dois diagramas de contêineres. Que pergunta de plantão nenhum dos dois responde?
:::
::: solucao
A: três caixas, Reservas, Entregas e "Banco da loja", com duas setas chegando ao banco. B: quatro caixas, cada serviço com o seu banco, e uma seta em cada par.

Nenhum responde "se o servidor de banco cair, quem para?". Em A, o desenho sugere a resposta certa por acaso. Em B, ele sugere que os dois são independentes, e não são. A resposta mora no desenho de implantação ou em uma linha de rodapé.
:::

::: exercicio 3. A caixa nova ajuda?
A reserva funciona sem defeito em 99,8% do tempo e a cobrança em 99,0%. A rede entre processos, em 99,95%. Falhas são independentes. Calcule a fração em que a reserva funciona (a) com tudo junto, (b) em caixas separadas sem espera e (c) em caixas separadas, com a reserva chamando a cobrança e esperando. Qual é a decisão que importa?
:::
::: solucao
(a) 0,998 × 0,990 = 0,98802, ou 98,80%. (b) 0,998, ou 99,80%. (c) 0,998 × 0,990 × 0,9995 = 0,98753, ou 98,75%.

Separar sem espera corta a parada em seis vezes: de 1,20% para 0,20%. Separar com espera piora um pouco. A decisão que importa é se a reserva precisa da resposta da cobrança para continuar. O número de caixas é consequência.
:::

::: exercicio 4. Prove ou derrube
"Se do diagrama eu concluo que a peça $y$ não alcança a peça $x$, então a parada de $x$ não afeta $y$." Em que condições a frase é verdadeira? Dê um contraexemplo realista.
:::
::: solucao
Ela é a contrapositiva do teorema do teto, e vale sob as mesmas duas hipóteses: toda conversa está desenhada, e o efeito só anda por conversas iniciadas.

Contraexemplo com desenho completo: Balcão e Lembretes não se alcançam. Mas a Aplicação, que atende o Balcão, roda na mesma máquina que Lembretes. Lembretes trava em um laço, deixa de avisar clientes e toma toda a memória. O Balcão para. O efeito andou pela máquina, que não é conversa. A segunda hipótese falhou.

Contraexemplo com a primeira hipótese: a tarefa noturna lê um arquivo que a aplicação grava, e ninguém desenhou o arquivo.
:::

::: exercicio 5. Conserte sem ver o código
Você recebe um diagrama com estas caixas: "API", "Regras", "Utilitários", "Kubernetes", "PostgreSQL" e "Clientes (tabela)". As setas dizem "usa". Que perguntas você faz antes de mexer, e o que espera que sobre?
:::
::: solucao
Perguntas: "Regras" liga sozinha ou vive dentro da "API"? "Utilitários" é biblioteca? "PostgreSQL" é o servidor ou o esquema em que fica a tabela? O que a "API" pede ao banco?

O mais provável é que sobrem duas caixas: a aplicação, com um nome que diga o que ela faz, e o banco. "Kubernetes" é onde a aplicação roda e vai para a implantação. "Clientes" é uma tabela dentro do banco. O desenho misturava quatro níveis: componente, biblioteca, infraestrutura e tabela. Consertar níveis misturados é o assunto de [aula:diagramaruim].

O que não vale é apagar antes de perguntar. "Regras" pode ser mesmo um serviço separado, com um nome ruim.
:::

::: exercicio 6. Leia o estudo com cuidado
Um colega afirma: "um experimento provou que diagrama de contêineres aumenta o acerto em 41%". Ele se refere ao estudo de Schneider e colegas. Aponte três problemas na frase e escreva uma versão defensável.
:::
::: solucao
Primeiro, o desenho testado era um diagrama de fluxo de dados com anotações de segurança, ligado ao código. Segundo, os 41% são a diferença relativa entre médias: 4,79 e 6,75, em 9 pontos. Terceiro, "provou" é demais para 24 estudantes, dois sistemas e um tipo de tarefa.

Versão defensável: "em um experimento com 24 estudantes de mestrado, quem teve um diagrama correto e ligado ao código respondeu melhor a perguntas sobre dois sistemas que não conhecia. É razoável esperar algo parecido de um diagrama de contêineres bem mantido, mas isso não foi testado ali".
:::

::: exercicio 7. O mapa das dez da manhã
Uma ferramenta que observa a rede desenhou a locadora sem Lembretes e com uma conversa que ninguém reconhece: da Aplicação para um endereço de fora. Uma pessoa propõe apagar Lembretes do desenho oficial. O que você faz com cada diferença?
:::
::: solucao
Lembretes: confira o horário da tarefa. Se a observação durou cinco minutos pela manhã, a ausência não diz nada. Amplie para um dia inteiro. Se ainda assim ela não aparecer, a notícia é outra: a tarefa parou de rodar, e ninguém percebeu.

O endereço desconhecido: trate como pergunta de segurança antes de tratar como desenho. Pode ser uma biblioteca que envia estatísticas, um serviço esquecido ou algo pior. Só depois de saber o que é, desenhe ou bloqueie.

Nos dois casos, a diferença entre o mapa e a folha gerou uma pergunta melhor do que qualquer um dos dois sozinho.
:::

## Um caso de qualificação: a clínica das duas verdades
::: exercicio 8. Caso com mais de uma resposta defensável
A Clínica Vila Nova é fictícia. O sistema tem uma aplicação com quatro módulos (agenda, prontuário, faturamento e laudos), um banco e um depósito de exames em imagem. Duas equipes de cinco pessoas publicam a mesma aplicação uma vez por semana.

Os fatos: laudos usa um programa pesado, que já derrubou a agenda três vezes no semestre. Agenda e prontuário trocam dados a cada clique. Faturamento fala com oito convênios e muda todo mês. O contrato com a rede municipal exige listar onde há dado de paciente. A direção quer "quatro microsserviços até dezembro", porque um fornecedor desenhou assim. O diagrama atual, feito por esse fornecedor, já mostra quatro contêineres.

Entregue: (a) o diagrama de hoje, em lista; (b) uma proposta com no máximo uma caixa nova; (c) o que a sua proposta não resolve; (d) um fato que faria você mudar de ideia.
:::
::: solucao
**(a)** Hoje são três contêineres, e não quatro: a aplicação, o banco e o depósito de exames. O desenho do fornecedor mostra o desejo, sem dizer que é desejo. A primeira correção é o título: "proposta" ou "hoje".

**(b)** A proposta mais forte separa **laudos**. É o módulo com defeito provado que derruba os outros, tem outro perfil de máquina e pode receber o pedido e responder depois. Se a agenda não espera pelo laudo, o ganho é o do caso 2 do teorema.

Separar **faturamento** também se defende, pelo ritmo de mudança. Mas publicar mais vezes a aplicação inteira pode resolver o ritmo sem caixa nova, e não há fato dizendo que faturamento derruba alguém.

Separar **agenda e prontuário** é a pior opção com estes dados. Eles conversam a cada clique, e cada clique viraria uma travessia da rede.

**(c)** A proposta deixa as duas equipes na mesma publicação. Deixa o banco como ponto único. E, se laudos continuar lendo as tabelas de prontuário, há uma nova seta para o mesmo banco e um acoplamento que o desenho mostra e ninguém resolveu.

**(d)** Exemplos aceitáveis: descobrir que o programa pesado pode ter memória limitada dentro da aplicação, o que tiraria o motivo da separação; ou a chegada de uma terceira equipe dedicada a convênios.

**Critérios de correção.** Até 2 pontos por distinguir hoje de proposta. Até 3 por ligar a caixa nova a um fato do caso, e não a um estilo. Até 2 por dizer quem espera por quem. Até 2 por listar os dois lugares com dado de paciente, **banco e depósito de exames**, e notar que laudos separado também o recebe. Até 1 pelo fato que mudaria a decisão. Quem defende os quatro serviços pode receber nota alta se mostrar quem opera cada um e o que faz com a conversa a cada clique.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pessoas com o mesmo sistema em mãos desenham as mesmas caixas depois de aprender o teste das duas perguntas?

**Método.** Escolha três sistemas de código aberto com arquivo de implantação. Recrute 30 pessoas com experiência em desenvolvimento. Metade recebe a definição oficial. A outra metade recebe a definição e o teste das duas perguntas, com um exemplo. Cada pessoa lista os contêineres dos três sistemas, em ordem sorteada.

**Medida.** A concordância entre as pessoas de cada grupo, peça por peça, com um índice que desconte o acaso, e a distância até uma lista feita antes por duas especialistas. Registre também o tempo.

**Ameaças.** As especialistas podem ter aprendido o teste com os pesquisadores, o que favorece um grupo. Três sistemas são poucos para generalizar. Quem participa sabe que está sendo avaliado e pensa mais do que pensaria na rotina.

**O que já ajudaria.** Mesmo sem diferença entre os grupos, o estudo mostraria **em quais peças** as pessoas discordam. Filas, tarefas agendadas e esquemas são as nossas apostas.

# lembrar
## O que está firme, o que é costume e o que é aposta
| Afirmação | Situação |
|---|---|
| Contêiner é aplicação ou dado guardado; biblioteca e módulo tipicamente não são | Definição do autor do modelo [@c4container] |
| Uma caixa por processo, sem depender de quem desenha | Provado aqui, se cada parte vive em um só tipo de processo |
| A caixa nova só protege quem não espera por ela | Provado aqui, com falhas independentes |
| O desenho dá um teto para quem sente uma parada | Provado aqui, se nada estiver faltando no desenho |
| Um diagrama correto ajuda quem não conhece o sistema | Um experimento com estudantes e outro tipo de diagrama [@schneider2024] |
| A seta sai de quem inicia a conversa | Costume. O guia aceita também o fluxo de dados [@c4faqdiag] |
| Fila, tarefa agendada e cache como caixas próprias | Fila está no guia [@c4filas]. As outras duas são convenção útil |
| Diagrama de contêineres melhora o trabalho da equipe | Aposta. Não encontramos, nesta busca, um estudo com grupo de comparação |

## O debate: desenhar à mão ou extrair do que roda?
De um lado, quem defende o desenho escrito por pessoas. Ele diz a **intenção**: a caixa que ainda não existe, a seta que não deveria existir. Um mapa extraído da rede mostra as duas aplicações falando com o mesmo banco e não sabe que isso foi um erro.

Do outro, quem defende o desenho extraído. Ele diz o **fato**, e ninguém precisa lembrar de atualizá-lo. A Spotify gera seus desenhos dos metadados do catálogo e descreve o resultado com cuidado: eles ficam em dia com o desenho **pretendido**, como está expresso nos metadados [@spotify2022]. Até o desenho automático, ali, parte de algo que uma pessoa declarou.

A posição desta aula é que os dois respondem a perguntas diferentes, e que o valor está em compará-los. Uma folha que nunca é confrontada com o que roda vira lembrança. Um mapa que nunca é confrontado com a intenção vira inventário. O que mudaria esta posição: um estudo mostrando que equipes só com o mapa extraído decidem tão bem quanto equipes com os dois.

## Problemas em aberto
::: aberto Quanto as pessoas concordam sobre as caixas?
A definição parece clara, e Nicacio e Petrillo acharam ambiguidade em todos os vinte desenhos que olharam [@nicacio2021]. A amostra era informal, e os desenhos não eram C4. Falta medir a concordância entre pessoas treinadas. O projeto da parte anterior é um começo.
:::

::: aberto O desenho extraído acha degradação?
Cerny e colegas concluíram que as ferramentas mostram bem as chamadas entre serviços, mas não apoiam a investigação da piora da arquitetura ao longo do tempo [@cerny2022]. Um caminho: guardar a lista de caixas e setas a cada semana, por dois anos, e ver se certos sinais, como dois serviços no mesmo esquema, aparecem antes de incidentes. A ameaça principal é que equipes com mais incidentes também registram melhor.
:::

::: aberto Um modelo de linguagem distingue caixa de pasta?
De Luca e colegas mostram que os desenhos são a parte mais fraca da documentação gerada [@deluca2026]. Não separam, no resultado que lemos, quanto do erro é confundir módulo com contêiner. Dá para testar com repositórios em que o arquivo de implantação é escondido do modelo e usado depois como gabarito.
:::

## Leve isto para a segunda-feira
- Escolha a folha que a sua equipe já tem e pergunte de cada caixa: "consigo reiniciar só isto?" e "isto guarda algo que não pode sumir?".
- Procure o arquivo, a planilha ou a tarefa agendada que ninguém desenhou. Quase sempre existe um.
- Troque um "usa" por um verbo. Se o verbo não vier, pergunte se a seta existe.
- Escreva no título se a folha mostra **hoje** ou uma **proposta**.
- Antes de pedir uma caixa nova, complete a frase: "com ela, tal parte deixa de esperar por tal outra". Sem essa frase, o ganho é de organização, e uma divisão por dentro talvez o entregue por menos.
