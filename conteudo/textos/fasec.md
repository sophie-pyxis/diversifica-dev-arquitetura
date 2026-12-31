# ideia
## A promessa é uma frase, e a fase C procura as linhas que a tornam verdadeira
"Conta aberta em um dia útil" parece uma promessa sobre pessoas e filas. Para quem desenha dados, é uma frase que pode ser falsa. Alguém vai perguntar, um dia, se ela foi cumprida no caso de Teresa. A resposta vai sair de campos gravados, ou não vai sair.

A primeira passada deu a cada dado um dono. Esta parte sobe um degrau: quais dados, exatamente, sustentam a promessa, com que qualidade, e o que o banco faz no dia em que dois registros se desmentem.

::: definicao Sustentar uma promessa, nesta aula
Uma promessa é **sustentada** por um conjunto de dados quando quem tem esses dados, e mais nada, consegue dizer se ela foi cumprida em cada caso. Um dado de sustentação é um membro de algum conjunto assim. Se faltam dados para decidir, a promessa continua existindo no anúncio e deixa de existir na prova.
:::

A definição separa duas coisas que a reunião costuma misturar. O banco pode cumprir a promessa e não conseguir mostrar. E pode mostrar um número bonito sem ter cumprido. A fase C cuida das duas: do que precisa acontecer e do que precisa ficar registrado para alguém acreditar.

## O que o padrão mostra em público, e o que esta aula não leu
O TOGAF é um padrão do The Open Group, com direitos reservados. O texto das fases pede cadastro para ser lido, e a página pública não o reproduz. Por isso, nada aqui é citação da fase C. O que se vê sem entrar já informa: a página do padrão lista, entre os guias da série, três sobre arquitetura da informação, dedicados a dados mestres de cliente, metadados e análise [@c220]. A ficha do primeiro diz que ele trata de como implantar a gestão dos dados mestres de cliente em uma organização [@g21b].

A divisão em quatro domínios, negócio, dados, aplicações e tecnologia, é contada pela literatura que estudou o padrão por fora [@kotusev2016, p. 5]. A fase C fica com os dois do meio. Esta aula cuida dos dados. A metade das aplicações é assunto de [aula:fasecapp], e a organização dos documentos, de [aula:togafpartes].

## Três maneiras de começar, e cada uma esquece alguma coisa
Antes do TOGAF já se brigava sobre a ponta por onde puxar o fio.

O Business Systems Planning, da IBM, nasceu nos anos 1960, segundo o levantamento histórico de Kotusev. As edições seguintes usavam a palavra arquitetura para a relação entre processos do negócio e classes de dados [@kotusev2016, p. 1-2]. Começava-se, portanto, pelos **processos**, e os dados vinham a reboque. O Enterprise Architecture Planning, dos anos 1990, adotou os quatro domínios que o TOGAF também recomenda [@kotusev2016, p. 3 e 5]. Ali o trabalho de descrever **dados** vira uma etapa própria. O que aconteceu com quem tentou descrever todos os dados de uma vez está em [aula:catalogos], e não foi bonito.

Esta aula começa por uma terceira ponta, a **promessa**. Cada ponta tem um ponto cego.

| Começar por | Acha bem | Deixa passar |
|---|---|---|
| Processos | Quem usa o quê em cada passo | O dado que ninguém usa hoje e que alguém vai cobrar amanhã |
| Dados | Definições comuns, cadastros repetidos | O motivo de guardar cada coisa, e quando parar |
| Promessa | O que falta para provar o combinado | Obrigações que não estão na promessa, como guarda fiscal |

Michael Earl estudou como 27 empresas planejavam seus sistemas, ouvindo também gerentes de fora da informática. Encontrou cinco abordagens. A que pareceu funcionar melhor não era a mais metódica. Era a que ele chamou de organizacional [@earl1993]. Lemos o resumo, e ele não permite dizer mais do que isso. Serve de freio: a folha desta aula é uma ajuda para a conversa, e não um substituto dela.

## Quem já sabia sustentar uma frase com registros
A arquitetura corporativa chegou tarde a esse problema. Três profissões trabalham nele há mais tempo, e cada uma empresta uma ferramenta.

**A auditoria** pergunta quanta prova chega. A norma brasileira usa dois adjetivos: a evidência precisa ser suficiente, que é quantidade, e apropriada, que é qualidade [@nbcta500]. Ela também diz o que fazer quando uma fonte contradiz outra. Quem audita precisa decidir que procedimentos mudar ou acrescentar para resolver o assunto, e pensar no efeito disso sobre o resto do trabalho [@nbcta500, item 11]. A contradição não é um incômodo a esconder. É uma tarefa com consequência.

**A engenharia de segurança** pergunta como a prova se liga à frase. Quem precisa convencer uma autoridade de que um avião ou uma usina é seguro escreve um **caso de garantia**: a afirmação, a evidência e o argumento que leva de uma à outra. John Rushby, em um relatório de 2015, defende que cada passo do argumento seja dedutivo, para que a dúvida fique toda na evidência, onde pode ser examinada [@rushby2015, p. 6-8]. E propõe procurar de propósito o **derrotador**, a razão pela qual aquela evidência não garantiria aquela frase. É um remédio contra o viés de confirmação, a mania de achar só o que confirma o que já se quer [@rushby2015, p. 7, 8, 11].

**A pesquisa em bancos de dados** pergunta de quais linhas uma resposta saiu. Buneman, Khanna e Tan chamam de **testemunha** o conjunto de valores de um banco que é suficiente para produzir determinado resultado de uma consulta [@buneman2001, p. 324]. A palavra é perfeita para o nosso caso. O status "ativa" na tela é um resultado. Que linhas testemunham a favor dele?

| Profissão | A pergunta | O que a folha da fase C ganha |
|---|---|---|
| Auditoria | A prova é suficiente e apropriada? | Uma coluna de qualidade e um procedimento para contradição |
| Segurança | O argumento liga prova e frase? | A busca pelo derrotador antes do lançamento |
| Bancos de dados | Que linhas produzem a resposta? | A lista mínima de campos, sem sobra |

A combinação das três é proposta desta aula. Não encontramos, nesta busca, um método publicado que as junte para a fase C.

## Um registro intacto pode nunca ter merecido confiança
Há uma quarta profissão, mais velha que as três, e ela faz uma distinção que falta em quase toda reunião sobre qualidade de dados. É a arquivologia. Luciana Duranti a formulou em um artigo curto de 1995.

Um registro é **confiável** quando pode ser tratado como o próprio fato de que é prova. Isso depende de duas coisas, e só delas: a forma estar completa e o procedimento de criação ser controlado. Um registro é **autêntico** quando é o documento que diz ser, sem troca nem adulteração depois de pronto [@duranti1995, p. 6-7]. Provar que é autêntico não o torna mais confiável do que era ao nascer [@duranti1995, p. 7].

Traga isso para o Alameda. A hora do pedido completo está gravada em um banco de dados com cópia de segurança, controle de acesso e registro de alteração. Ninguém mexeu nela. Ela é autêntica. E reiniciava a cada documento reenviado, porque o procedimento que a cria estava errado. Todo o cuidado com a guarda protegia, com perfeição, um horário que nunca mereceu confiança.

| | Criação controlada | Criação solta |
|---|---|---|
| **Guarda controlada** | Sustenta a promessa | Erro bem guardado |
| **Guarda solta** | Era boa, e ninguém garante que ainda seja | Boato |

A casa de cima, à direita, é a mais comum nas empresas que investiram em tecnologia antes de conversar com quem digita. O investimento em guarda aparece no orçamento. A conversa sobre a criação custa uma tarde e não aparece em lugar nenhum. A tabela é desta aula; os dois conceitos são de Duranti.

O artigo traz ainda duas exigências de forma que cabem na folha: a data, que liga quem escreve ao que foi escrito, e a assinatura, que dá a alguém a responsabilidade pelo conteúdo [@duranti1995, p. 6]. Trinta anos depois, um campo sem hora e sem autor continua sendo um rascunho.

## Dados antes de aplicações, ou o contrário?
A fase tem duas metades, e a ordem entre elas é uma decisão do projeto. Quatro situações ajudam a escolher.

| Situação | Comece por | Por quê |
|---|---|---|
| Ninguém sabe qual registro vale | Dados | Trocar o programa mantém a briga, com tela nova |
| A troca de um sistema já está contratada | Aplicações | O pacote traz as próprias definições, e é preciso saber quais aceitar |
| A promessa depende de uma fonte de fora | Dados | O prazo e a cobertura da fonte limitam todo o resto |
| Dois sistemas fazem a mesma coisa para públicos diferentes | Aplicações | A dúvida é sobre função e público; os dados vêm em seguida |

No Alameda, a dúvida era quem podia dizer que uma conta existe. Os dados vieram primeiro. O critério é desta aula: **comece pela metade que contém a pergunta que ninguém sabe responder.** E prepare-se para voltar. A matriz de aplicações vai mostrar um sistema que ninguém lembrou, ele vai criar algum dado, e a folha ganha uma linha. Esse vai e vem é o assunto de [aula:iteracao].

## Fechar a conta: outra frase com definição
A palavra conta tem dois sentidos aqui, e o segundo vem da contabilidade.

::: definicao Fechar e não fechar
Dois registros **fecham** quando falam do mesmo fato, foram feitos por caminhos diferentes e concordam caso a caso. **Conciliar** é comparar os dois por uma chave, explicar cada diferença e corrigir o que estiver errado. Uma diferença explicada continua existindo na lista. Uma diferença apagada para o total bater é outra coisa, e tem nome pior.
:::

O pedaço "por caminhos diferentes" é o que dá valor. Se o painel copia o número do sistema central e depois se compara com ele, os dois concordam sempre. A comparação só ensina quando o segundo registro poderia ter discordado.

## O que fica com as vizinhas
Dono, nesta aula, é o sistema que cria o dado e a pessoa que responde por ele. As várias ideias dentro da palavra estão em [aula:donosdados3], e a troca de dono durante uma migração, em [aula:fonteverdade]. O papel de quem guarda e de quem decide é de [aula:papeldado]. Quando um dado chega cedo o bastante para servir está em [aula:metricadado]. O formato comum entre sistemas está em [aula:canonico], e as saídas para um banco dividido por vários, em [aula:bancocomum] e [aula:bancoserv]. Aqui o fio é um só: da frase da visão ao campo gravado, e de volta.

# imagine
## Onde a lista do time ajuda e o que ela esconde
**Onde acerta.** As duas listas de presença são registros do mesmo fato, feitos por caminhos diferentes. Comparar nome a nome mostra em minutos quem está em uma e falta na outra. E a lista de alergias, que ninguém tem, é o dado que só aparece quando alguém parte da promessa: "o lanche não vai fazer mal a ninguém".

**Onde engana.** No sábado, a capitã conta as pessoas no campo e a dúvida acaba. O fato está ali, à vista. Um banco quase nunca tem esse campo. Se a hora em que Teresa mandou o último documento não foi gravada, não existe um lugar aonde ir para olhar.

**O que esconde.** As listas falam de pessoas que não as leram. Quem tem alergia talvez não queira o nome em uma prancheta na mão de todo mundo. Todo dado que sustenta uma promessa é também um dado sobre alguém, e guardar mais prova do que o necessário cria outro problema. A parte sobre o que dá errado volta a isso.

# preveja
## Prevemos que o número existe porque ele está na tela
A maioria das pessoas que olha um painel supõe que o campo por trás do número significa o que o título diz. O caso mais bem documentado que encontramos sobre essa suposição vem da saúde dos veteranos dos Estados Unidos, e começa antes do escândalo.

A rede tinha uma meta: consulta em até 14 dias. O prazo era contado a partir da **data desejada**, a data em que a pessoa ou o profissional queria a consulta. Em dezembro de 2012, o órgão de auditoria do Congresso publicou que os tempos informados não eram confiáveis. O motivo estava no campo. A política e o treinamento não deixavam claro como registrar a data desejada, e o número dependia de cada atendente a registrar do mesmo jeito. Três deles mudavam a data conforme a vaga disponível, o que faria a espera informada parecer menor do que a vivida [@gao2012, resumo].

Repare no que falhou. A conta de subtrair estava certa. O dono do campo não existia. A regra de criação do campo era ambígua. E quem o preenchia era a mesma pessoa que tinha de encaixar a consulta.

Dois anos depois, a inspetoria do departamento foi a Phoenix. A direção local dizia que 86% das consultas de atenção primária ocorriam em até 7 dias da data desejada. A inspetoria sorteou consultas dos mesmos meses, procurou o primeiro indício de que a pessoa queria atendimento e estimou 59% [@vaoig2014b, p. 59]. Entre pacientes novos, a direção falava em 50% dentro de 14 dias. A amostra do mesmo mês deu cerca de 16% [@vaoig2014b, p. 59]. A história das pessoas que esperavam fora da lista está em [aula:medirea]. Aqui interessa a lição de desenho: **o começo do prazo é o dado mais disputado de qualquer promessa de tempo.**

::: exemplo A mesma disputa no Alameda
O anúncio diz "um dia útil". O relógio começa no primeiro envio, no pedido completo ou na hora em que a análise aceita o pedido como completo? Cada resposta é defensável e cada uma muda o número. A terceira tem um problema a mais: quem aciona o relógio é quem será medido por ele.
:::

## Prevemos que alguém vai notar o erro
"Se estivesse errado, o pessoal teria reclamado." A frase supõe que pessoas detectam erros em dados quando os encontram. Barbara Klein, Dale Goodhue e Gordon Davis testaram a ideia em dois experimentos de laboratório, publicados em 1997. A literatura anterior dizia que pessoas são fracas nisso. Eles mostraram que o desempenho muda quando a tarefa inclui, às claras, o objetivo de achar erros, e quando há incentivo para isso [@klein1997].

Lemos o resumo, que não traz o tamanho do efeito. A leitura prática é desta aula e tem dois lados. Não conte com a descoberta espontânea. E não conclua que gente não serve para conferir: peça a conferência, diga que tipo de erro procurar e dê tempo para ela.

## Prevemos que totais iguais querem dizer registros iguais
É a previsão mais comum e a mais cara. No fim do dia, o canal mostra 118 contas abertas. O sistema central mostra 118 contas ativas. A equipe marca a caixa verde e vai para casa.

As 118 de um lado podem não ser as 118 do outro. Seis pessoas podem ver "aberta" sem ter conta, e outras seis podem ter conta sem saber. A diferença dos totais é zero. A parte sobre a execução mostra com que frequência isso acontece, e a parte sobre o método prova por que o total é cego para esse erro.

## Prevemos que qualidade é uma propriedade do dado
Diane Strong, Yang Lee e Richard Wang olharam para projetos de qualidade de dados em organizações e argumentaram que ela precisa ser definida com quem usa. O texto abre com um número forte: em estudos citados por eles, de 50% a 80% dos registros criminais informatizados dos Estados Unidos eram imprecisos, incompletos ou ambíguos [@strong1997]. O número é de 1997 e veio de terceiros. Fica a ideia.

Uma guia de auditoria do Congresso dos Estados Unidos a transforma em regra de trabalho. Dado confiável, ali, é dado **aplicável** ao que se quer saber, **completo** o suficiente e **exato** o suficiente [@gao2019, p. 4]. E o texto avisa que a avaliação não dá um selo ao banco inteiro. Ela vale para aqueles dados, naquele uso [@gao2019, p. 6].

A consequência desmonta uma pergunta frequente. "Nossa base de clientes tem qualidade?" não tem resposta. "O horário do pedido completo serve para provar um prazo de um dia útil?" tem.

## Uma previsão para fazer antes de continuar
Escreva em um papel, com um número. De cada mil pedidos completos em um mês, em quantos o Alameda conseguiria provar que cumpriu o prazo, se tivesse de mostrar os dois horários? Guarde o papel. A próxima parte faz a conta.

# rodar
## Desmontar a frase, palavra por palavra
A equipe do Alameda pega a frase da visão e pergunta, de cada palavra, que campo a representa. O caso continua fictício, e os números também.

| Palavra da promessa | O que ela quer dizer aqui | Campo que a representa | Onde nasce |
|---|---|---|---|
| "conta" | Uma conta que recebe e paga, e não um cadastro | Número da conta e status ativa | Sistema central |
| "aberta" | Movimentável pela pessoa | Hora da ativação | Sistema central |
| "em um dia útil" | Até a mesma hora do dia útil seguinte | Calendário de dias úteis, com feriado local | Ninguém tinha pensado |
| começo implícito | O último documento exigido chegou | Hora do pedido completo | Canal |
| "para você" | A pessoa que pediu, e não outra | Pedido, evidência da identidade | Canal e análise |
| dentro da lei, sem dizer | A decisão seguiu a regra que valia | Versão da regra | Ninguém gravava |

Duas linhas apareceram sem que ninguém as pedisse. O calendário de feriados é um dado, tem dono e muda. Uma agência em cidade com feriado municipal trabalha com outro "dia útil". E a versão da regra, que a primeira passada já tinha achado, volta aqui por outro motivo: a promessa pública não fala dela, e a lei brasileira fala.

O que a frase não diz também conta. O banco não prometeu abrir conta para todo mundo. Uma recusa dentro do prazo cumpre a promessa ou não? A equipe decidiu que cumpre se a pessoa receber o motivo. Sem essa decisão, dois painéis honestos mostrariam percentuais diferentes.

## Quanto o silêncio de oitenta pedidos muda a conclusão
No mês do piloto houve 1.000 pedidos completos. A visão prometeu que nove em cada dez teriam conta no prazo. O relatório chegou com esta divisão.

| Situação do registro | Pedidos |
|---|---|
| Tem os dois horários, e o prazo foi cumprido | 862 |
| Tem os dois horários, e o prazo estourou | 58 |
| Falta um dos horários | 80 |
| Total | 1.000 |

A primeira versão do slide dizia 93,7%. É $862/920$: a conta usa só quem tem os dois horários e não avisa que tirou oitenta pessoas do denominador. Os oitenta podem estar todos dentro do prazo ou todos fora.

$$ \frac{862}{1000} = 86{,}2\% \quad \text{a} \quad \frac{862 + 80}{1000} = 94{,}2\% $$

A meta de 90% está **no meio** do intervalo. Com esses registros, o banco não sabe se cumpriu a promessa. Para passar de 90%, pelo menos 38 dos 80 precisam estar no prazo, porque $900 - 862 = 38$. Isso já é uma tarefa: procurar esses oitenta, começando pelos que faltam por um motivo só.

Procurar tem uma ordem. Se os oitenta vieram da agência que ficou sem rede na quinta-feira, é provável que tenham demorado mais, e supor que se parecem com os outros é otimismo. O uso de limites assim, em vez de um palpite, está em [aula:metricadado].

```svg alt="Régua de 80% a 100%. Uma faixa azul vai de 86,2% a 94,2%, com a meta de 90% dentro dela e o número do slide, 93,7%, perto da ponta direita" legenda="A faixa azul é tudo o que os registros permitem. À esquerda da meta, a promessa falhou; à direita, foi cumprida. O ponto vermelho escolheu um lado sem avisar."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A meta caiu dentro da dúvida</text><path d="M20 130H380" stroke="#64748b" stroke-width="3"/><path d="M20 124v12" stroke="#94a3b8" stroke-width="2"/><text x="20" y="156" font-size="15" text-anchor="start" fill="#a9b7c6">80%</text><path d="M110 124v12" stroke="#94a3b8" stroke-width="2"/><text x="110" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">85%</text><path d="M200 124v12" stroke="#94a3b8" stroke-width="2"/><text x="200" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><path d="M290 124v12" stroke="#94a3b8" stroke-width="2"/><text x="290" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">95%</text><path d="M380 124v12" stroke="#94a3b8" stroke-width="2"/><text x="380" y="156" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><rect x="132" y="100" width="144" height="26" rx="5" fill="#6aaeff" fill-opacity=".4" stroke="#6aaeff" stroke-width="2"/><text x="127.60000000000005" y="92" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">86,2%</text><text x="281.6" y="92" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">94,2%</text><path d="M200 62V136" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="200" y="56" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">meta: 90%</text><circle cx="267" cy="113" r="7" fill="#fb8b8b"/><path d="M267 122V180" stroke="#fb8b8b" stroke-width="2"/><text x="266.6" y="198" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">o slide dizia 93,7%</text><text x="20" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">862 provados no prazo + 80 sem registro</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M132 113H276"/></circle></svg>
```

## Cada dia sem gravar tem um preço diferente
Faltam três coisas no Alameda: um dono só para o status, a versão da regra e a hora do primeiro envio. A equipe só consegue fazer uma por quinzena. A pergunta da primeira passada era o que não dá para recuperar depois. Dá para pôr números nela.

São perto de 50 decisões por dia útil, porque foram 1.000 pedidos em cerca de 20 dias úteis. Uma quinzena tem 10 dias úteis.

| Falta | O que se perde por quinzena de espera | Volta depois? |
|---|---|---|
| Dono do status | 10 dias com perto de uma pessoa por dia vendo a tela errada | O registro volta. O susto, não |
| Versão da regra | 500 decisões sem regra anotada | Em parte, se o histórico de regras for confiável |
| Hora do primeiro envio | 500 começos de espera | Sim, por 6 meses, pelo registro técnico |

A leitura ingênua da frase "o que não dá para recuperar" manda gravar a regra primeiro. A tabela complica. A regra e o primeiro envio têm um caminho de volta, ainda que ruim. As pessoas com a tela errada não têm. E o conserto do status depende de mudar o canal, que leva a quinzena inteira. Já guardar o histórico das regras com início e fim é uma tarde de trabalho.

A equipe fez o histórico na primeira tarde, começou o status no dia seguinte e pediu à infraestrutura que não apagasse o registro técnico. **Antes de escolher entre três consertos caros, procure a versão barata de cada um que segura a perda.** É um conselho desta aula, e ele só aparece quando alguém escreve a terceira coluna.

## O número com erro de registro também engana
Suponha agora que os horários existam e que alguns estejam errados. Rita sorteou registros e refez a história de cada um. Dos marcados "no prazo", 4% tinham estourado: quando a pessoa reenviava um documento ilegível, o canal reiniciava a hora do pedido completo. Dos marcados "fora", 10% tinham cumprido.

| Marcado como | Pedidos | De fato no prazo | Conta |
|---|---|---|---|
| No prazo | 862 | 96% | 827,5 |
| Fora do prazo | 58 | 10% | 5,8 |
| Soma | 920 | | 833,3 |

$833{,}3 / 920 = 90{,}6\%$. O número do slide era 93,7%. Quatro por cento de erro em um campo que ninguém vigiava comeu três pontos do indicador e quase toda a folga até a meta.

A epidemiologia conhece o problema desde que passou a usar exames de triagem. Rogan e Gladen mostraram, em 1978, que a proporção de exames positivos é uma má estimativa de quantas pessoas têm a doença, e deram a correção [@rogan1978]. Nosso registro é um exame que às vezes erra. O cuidado com a proporção de cada grupo está em [aula:taxabase].

::: limite O que esta conta supõe
Os 4% e os 10% vieram de uma amostra e têm a própria margem. A correção supõe que o erro seja o mesmo o mês todo. Se a regra do canal mudou no dia 15, faça duas contas. E a correção conserta a média: ela não diz **quais** pessoas foram contadas errado.
:::

## O dia em que o número certo é o pior
O conserto de um relógio parece assunto de dados. Veja o que acontece com ele em uma distribuidora de energia fictícia, que promete religar a luz em até 4 horas.

Safira, a arquiteta principal, descobre que o relógio começa quando a equipe de campo é **despachada**. Entre a primeira ligação de quem ficou no escuro e o despacho passam, em média, 35 minutos. A folha da promessa diz "da queda à volta". Ela corrige a regra e refaz o último mês.

| Régua | Quedas | Religadas em 4 horas | Taxa |
|---|---|---|---|
| Começa no despacho | 12.000 | 10.920 | 91% |
| Começa na primeira ligação | 12.000 | 9.360 | 78% |

Ninguém trabalhou pior. São 1.560 casas que já esperavam mais de quatro horas e agora aparecem. A meta é 90%.

### Seis semanas ruins para uma boa notícia técnica
Valter, diretor de operação, pede que a mudança espere. A assembleia de acionistas é em seis semanas. E há algo que o incomoda mais: o prêmio das equipes de campo depende dos 90%. "Tem gente que sobe em poste no temporal. Vou dizer que perderam o prêmio porque você trocou o relógio?"

A área de relações com clientes quer publicar já. Ouve todo dia a frase "vocês dizem quatro horas e eu esperei cinco". A imprensa terá a manchete pronta: *serviço piora 13 pontos*. E a empresa vizinha, que usa a régua do despacho, vai parecer melhor.

Cada um tem razão em alguma coisa, e quem ficou no escuro não está na sala.

### Quem procura mais, acha mais
A medicina tem um caso medido desse castigo. Nos hospitais dos Estados Unidos, a taxa de trombose depois de cirurgia era um indicador público de qualidade. Karl Bilimoria e colegas cruzaram dados de 2.786 hospitais. Os que pediam mais exames de imagem achavam mais tromboses: 13,5 por mil no quarto que mais procurava, contra 5,0 no que menos procurava. Os hospitais com mais sinais de boa estrutura seguiam mais a prevenção e tinham taxa **pior**, 6,4 contra 4,8 por mil [@bilimoria2013]. O nome é viés de vigilância. Quem lesse a tabela escolheria o hospital que olha menos.

Lemos o resumo. São associações, e parte da diferença pode vir de pacientes mais graves. Trazer isso para um relógio de religação é leitura nossa. O mecanismo é o que interessa: **uma medida que melhora pune quem a melhorou, se ninguém avisar que a régua mudou.**

### O que Safira pode decidir, e o que não pode
Ela pode dizer que régua corresponde à promessa. Não pode publicar passando por cima de um diretor, nem prometer às equipes um prêmio que é da folha de pagamento. E há uma parte que não se negocia com ninguém: o que já foi informado ao regulador com a régua antiga. Isso vai ao jurídico no mesmo dia, com os dois números, antes de qualquer conversa sobre data.

Para o resto, ela leva a Valter uma proposta de quatro linhas.

1. As duas réguas saem juntas por três meses, na mesma página. O cuidado com essa conta dupla está em [aula:fasea].
2. O prêmio das equipes segue a régua antiga até dezembro. Depois, muda a meta junto com o relógio.
3. Os 35 minutos viram trabalho com responsável. São da central de atendimento, e não de quem sobe no poste.
4. Quem anuncia é Valter, antes da assembleia, e não depois.

A quarta é a mais dura. "Descobrimos que contávamos errado" dito por ele em maio é uma correção. Descoberto por um acionista em julho, é outra coisa.

**O preço.** A manchete saiu do mesmo jeito. A empresa vizinha continuou com 92% no quadro da associação do setor. E Valter fez o anúncio sem citar o nome de Safira, o que a chateou, até ela notar que ele também não citou o da central de atendimento.

::: exercicio O anúncio de cinco frases
Uma biblioteca promete devolver em 3 dias a resposta a pedidos de compra de livros. Contava só os dias em que a comissão se reunia. Contando todos os dias, a taxa cai de 88% para 61%. Escreva o anúncio aos leitores, em até cinco frases, e diga quem deveria assiná-lo.
:::
::: solucao
Uma versão: "Até junho, contávamos só os dias de reunião da comissão. Contando os dias em que você espera, respondemos no prazo a 61% dos pedidos, e não a 88%. O trabalho não piorou; a conta antiga é que não era a sua. Publicaremos os dois números até setembro. A comissão passa a se reunir duas vezes por semana, e em outubro dizemos se adiantou". Assina a direção da biblioteca, que prometeu os três dias, e não a pessoa que achou o erro.

**Correção, de 0 a 5.** Dá os dois números e diz qual corresponde à espera (2). Separa mudança de régua de mudança de serviço (1). Diz o que será feito com a diferença (1). Assina quem prometeu (1).
:::

**Um degrau acima.** Uma principal prepara a queda antes de consertar a régua: quem perde dinheiro com ela, quem vai perguntar, quem fala primeiro. A presidente da distribuidora decide, na primeira reação, se haverá um segundo conserto. Se a pergunta dela for "por que caiu?", as outras áreas vão guardar os seus relógios. Se for "o que mais estamos medindo do nosso lado?", alguém levanta a mão. E o prêmio atrelado aos 90% foi ela quem assinou, sem perguntar onde o relógio começava.

## O dia em que 118 e 118 não eram a mesma coisa
Agora a conciliação de uma terça-feira, já depois do piloto, com mais agências e perto do dobro do movimento. O canal diz que mostrou "aberta" para 118 pedidos. O central diz que ativou 118 contas. A equipe compara pelo número do pedido.

| Comparação pela chave | Casos |
|---|---|
| Estão nos dois | 112 |
| Só no canal | 6 |
| Só no central | 6 |
| Pedidos diferentes envolvidos | 124 |

Doze diferenças, e nenhuma aparecia no total. O passo seguinte é dar uma causa a cada uma.

| Causa | Só no canal | Só no central | O que fazer |
|---|---|---|---|
| Virada do dia: um lado gravou 23h58 e o outro 0h04 | 3 | 3 | Esperar um dia e conferir se some |
| Mesmo pedido com número digitado diferente | 1 | 1 | Corrigir a chave e registrar quem corrigiu |
| Conta recusada que o canal mostrou aberta | 2 | 0 | Avisar as duas pessoas hoje |
| Conta aberta na agência, sem aviso ao canal | 0 | 2 | Mandar o aviso; achar o caminho que faltou |

Seis das doze eram só relógio. Duas eram um erro de chave visto pelos dois lados. Quatro mexiam com a vida de alguém, e duas delas eram urgentes: gente que ia passar o cartão achando que tinha conta. **Uma lista de diferenças sem causa trata as doze como iguais.**

```svg alt="Duas colunas de 118 casos. Em cada uma, 112 aparecem nos dois sistemas e 6 aparecem só naquele" legenda="Os blocos de cima são os mesmos pedidos. Os de baixo são pessoas diferentes. O total soma os dois blocos e esconde o segundo."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">118 = 118, com doze diferenças</text><text x="95" y="58" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Canal</text><rect x="20" y="68" width="150" height="112" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="95" y="120" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">112</text><text x="95" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">nos dois</text><rect x="20" y="186" width="150" height="46" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="95" y="206" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="95" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">só no canal</text><text x="95" y="260" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">total: 118</text><text x="305" y="58" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Central</text><rect x="230" y="68" width="150" height="112" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="305" y="120" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">112</text><text x="305" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">nos dois</text><rect x="230" y="186" width="150" height="46" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="305" y="206" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="305" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">só no central</text><text x="305" y="260" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">total: 118</text><path d="M172 124H228" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="114" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">=</text><text x="200" y="216" font-size="24" text-anchor="middle" fill="#fb8b8b" font-weight="700">≠</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M172 124H228"/></circle></svg>
```

## Com que frequência o total engana
Suponha que faltas e sobras aconteçam de forma independente, com média de três por dia de cada lado, na forma que os livros chamam de Poisson: contagens de eventos raros e soltos. Em quase todo dia haverá alguma diferença. O total só fica igual quando o número de faltas é exatamente o de sobras.

Somando os casos em que os dois números coincidem e não são zero, a chance dá 16,4%. Entre os dias que têm alguma diferença, isso é perto de um em cada seis. Uma equipe que confere só o total passaria batida por um dia ruim a cada semana, mais ou menos.

O modelo é generoso. Erros costumam andar aos pares, porque uma troca de número cria uma falta e uma sobra ao mesmo tempo. Nesse caso o total bate **sempre**.

## Conferir todo dia ou no fim do mês
Se 0,5% das contas nasce com status errado, o Alameda produz $118 \times 0{,}005 = 0{,}59$ erro por dia. Em 22 dias úteis, são 13. Quem concilia no fim do mês encontra os 13 de uma vez, com idade média de 10,5 dias úteis. Quem concilia todo dia quase sempre encontra nenhum, um ou dois, com menos de um dia.

A quantidade de erros é a mesma. Mudam três coisas: quantas pessoas estão erradas ao mesmo tempo, há quanto tempo, e quanto alguém ainda se lembra do caso. A última é a que mais pesa em uma investigação, e nenhuma planilha a mostra.

::: experimento Faça com um dia de trabalho seu
Escolha dois lugares que registram o mesmo fato: pedidos e entregas, presença e pagamento, reservas e chegadas. Pegue um dia só. Antes de comparar, escreva quantas diferenças você espera. Compare o total. Depois compare pela chave, linha por linha, e dê a cada diferença uma destas causas: relógio, chave, falta, sobra ou valor. Guarde as que não couberem. Elas costumam ser o achado.
:::

# linhas
## Que dado pode faltar sem derrubar a prova
A folha da primeira passada trata os cinco dados como iguais. Eles não são. Alguns podem ser reconstruídos por outro caminho, e outros não têm substituto. Dá para dizer isso com precisão, usando a palavra que veio dos bancos de dados.

::: definicao Testemunha mínima e dado insubstituível
Fixe uma pergunta que a promessa provoca. Uma **testemunha** é um conjunto de campos que, sozinho, responde à pergunta. Ela é **mínima** se deixa de responder quando se tira qualquer campo. Um campo é **insubstituível** para aquela pergunta se, sem ele, nenhum conjunto dos campos restantes responde.
:::

A equipe do Alameda listou as testemunhas das três perguntas da diretoria.

| Pergunta | Primeira testemunha | Segunda testemunha |
|---|---|---|
| Cumprimos o prazo? | Hora do pedido completo e hora da ativação | Hora do pedido completo e hora do aviso à pessoa, quando o aviso saiu dentro do prazo |
| Por que este pedido foi aceito? | Evidência e versão da regra | Evidência, hora da decisão e histórico das regras com início e fim de cada uma |
| Quanto a pessoa esperou? | Hora do primeiro envio e hora da ativação | Registro técnico de acesso do canal, guardado por 6 meses, e hora da ativação |

::: teorema Insubstituível é o que está em todas
Suponha que acrescentar campos nunca atrapalhe a resposta. Um campo é insubstituível para uma pergunta que tem resposta se, e somente se, ele pertence a todas as testemunhas mínimas dela.
:::

::: demonstracao
Se o campo $x$ falta em alguma testemunha mínima $T$, então $T$ responde sem ele, e $x$ é substituível. Isso prova que todo insubstituível está em todas.

Agora o contrário. Suponha que $x$ esteja em todas as testemunhas mínimas e que, mesmo assim, algum conjunto $C$ sem $x$ responda. Tire de $C$, um por um, os campos cuja falta não impede a resposta. Como $C$ é finito, o processo para, e o que sobra é uma testemunha mínima. Ela não contém $x$, porque $C$ não continha. Contradição.
:::

O teorema é curto e muda a ordem do trabalho. Leia a tabela por ele. A **evidência** está nas duas testemunhas da segunda pergunta: perdeu, acabou. A **hora do pedido completo** está nas duas da primeira. A **versão da regra**, que parecia o buraco mais grave, tem um caminho alternativo: se o banco guardar o histórico das regras, com data de início e de fim, e a hora de cada decisão, a versão pode ser deduzida.

Isso não absolve quem não a grava. O caminho alternativo exige que o histórico esteja certo, que a troca de regra tenha acontecido na hora escrita e que nenhuma decisão tenha usado a versão velha por engano. Gravar a versão junto da decisão custa um campo. Reconstruí-la custa três suposições. O que o teorema oferece é uma saída para o passado: as decisões de março talvez ainda possam ser explicadas.

A primeira espera também tem uma saída com data de validade. O registro técnico de acesso some em 6 meses. **Um substituto com prazo pede ação antes do prazo**, e essa linha entrou no topo da lista da equipe.

```svg alt="Grade com quatro campos e dois caminhos. A evidência aparece nos dois; a versão da regra só no primeiro; a hora da decisão e o histórico só no segundo" legenda="Cada coluna é um conjunto que responde à pergunta sozinho. A linha marcada nas duas colunas é a que não tem substituto."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Por que este pedido foi aceito?</text><text x="232" y="62" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">caminho 1</text><text x="334" y="62" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">caminho 2</text><rect x="8" y="72" width="384" height="40" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="18" y="98" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">evidência</text><circle cx="232" cy="92" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="232" y="98" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><circle cx="334" cy="92" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="98" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="18" y="142" font-size="15" text-anchor="start" fill="#e6edf3">versão da regra</text><circle cx="232" cy="136" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="232" y="142" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><circle cx="334" cy="136" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><text x="18" y="186" font-size="15" text-anchor="start" fill="#e6edf3">hora da decisão</text><circle cx="232" cy="180" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><circle cx="334" cy="180" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="186" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="18" y="230" font-size="15" text-anchor="start" fill="#e6edf3">histórico das regras</text><circle cx="232" cy="224" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><circle cx="334" cy="224" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="230" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">▲ evidência: insubstituível nesta pergunta</text></svg>
```

## A folha completa: oito dados e o que cada um deve à promessa
A matriz da primeira passada diz quem cria e quem lê. Para sustentar a promessa faltam outras colunas. Esta é a folha preenchida pela equipe.

| Dado | Quem cria | Quem responde | Qualidade que a promessa pede | Contra o que se compara |
|---|---|---|---|---|
| Pedido | Canal ou agência | Chefia do canal | Um número só por pedido, nunca reaproveitado | Lista da agência |
| Hora do primeiro envio | Canal | Chefia do canal | Existe em todo pedido, mesmo no incompleto | Registro de acesso |
| Hora do pedido completo | Canal | Chefia da operação | Não reinicia quando um documento é reenviado | Hora de cada documento |
| Evidência da identidade | Análise | Risco | Diz a fonte consultada e a hora | Resposta guardada da fonte |
| Versão da regra | Análise | Risco | Aponta para um texto que ainda existe | Histórico de regras |
| Hora da ativação | Central | Operação do central | A hora do fato, e não a do lote | Primeiro movimento da conta |
| Status da conta | Central | Operação do central | Um valor só, com motivo na recusa | O que o canal mostrou |
| Calendário de dias úteis | Área de operações | Uma pessoa com nome | Feriado municipal incluído até o dia 1 do mês anterior | Calendário da agência |

Três colunas merecem explicação.

**Quem responde** é uma pessoa ou chefia, e não um sistema. O sistema cria, e alguém precisa atender o telefone quando a criação sai errada. A diferença entre as duas é assunto de [aula:donosdados3].

**A qualidade** está escrita como exigência da promessa. "Hora da ativação com precisão de milissegundos" não aparece, porque a promessa fala em dia útil. "Não reinicia quando um documento é reenviado" aparece, porque isso derrubou três pontos do indicador.

**Contra o que se compara** é a coluna que quase nenhuma folha tem. Se a resposta for "nada", o dado é uma declaração sem testemunha. Pode estar certo. Ninguém tem como saber.

## Quanta precisão o relógio precisa ter
O central ativa as contas e grava a hora em lotes. O canal usa o próprio relógio. Quando um pedido leva 23 horas e 50 minutos, o prazo foi cumprido?

::: teorema A faixa em que o relógio não decide
Suponha que cada horário gravado possa se afastar do verdadeiro em até $e$. Seja $D$ o prazo e $r$ a duração calculada com os horários gravados. Se $r \le D - 2e$, o prazo foi cumprido. Se $r > D + 2e$, não foi. Entre os dois, os registros são compatíveis com as duas respostas.
:::

::: demonstracao
A duração verdadeira $v$ é a diferença de dois horários, cada um com erro de no máximo $e$. Logo $r - 2e \le v \le r + 2e$. Se $r \le D - 2e$, então $v \le D$. Se $r > D + 2e$, então $v > D$. Para $r$ no intervalo do meio, tome o começo e o fim com erros de tamanho $e$ em sentidos opostos: uma escolha dá $v = r - 2e \le D$, e a outra dá $v = r + 2e$. Esta passa de $D$ sempre que $r > D - 2e$. As duas situações produzem o mesmo registro.
:::

No piloto, os lotes do central saem a cada 15 minutos, e a equipe usou $e = 15$ minutos para os dois relógios. A faixa cega tem uma hora de largura, de 23h30 a 24h30. Trinta e sete dos 920 pedidos com horário caíram nela. Reduzir o lote para 5 minutos encolhe a faixa para 20 minutos. Isso custa menos do que discutir trinta e sete casos por mês.

```svg alt="Barra de 22 a 26 horas. Até 23h30 o prazo foi cumprido, depois de 24h30 estourou, e entre os dois há uma faixa com interrogação" legenda="O tamanho da faixa amarela é quatro vezes o erro de um relógio. Relógio melhor encolhe a faixa. Prazo mais folgado tira gente de dentro dela."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Onde o relógio não decide</text><rect x="30" y="70" width="128" height="50" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="158" y="70" width="85" height="50" fill="#3a3216" stroke="#facc15" stroke-width="2"/><rect x="242" y="70" width="128" height="50" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="94" y="100" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">cumpriu</text><text x="200" y="100" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="306" y="100" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">estourou</text><text x="157.5" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">23h30</text><text x="242.5" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">24h30</text><path d="M200 54V68M200 122V130" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="50" font-size="15" text-anchor="middle" fill="#e6edf3">prazo: 24h</text><text x="200" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">37 dos 920 pedidos caem na faixa amarela</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#a9b7c6">erro de cada relógio: até 15 minutos</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M158 110H242"/></circle></svg>
```

O resultado também diz quando **não** gastar. Se a promessa fosse de cinco dias úteis e quase ninguém chegasse perto do limite, o lote de 15 minutos não mudaria nenhuma conclusão.

## Por que o total é cego
A terça-feira das duas listas de 118 não foi azar. É um limite do método.

::: teorema Total igual não prova registro igual
Sejam $A$ e $B$ os conjuntos de pedidos registrados em dois sistemas, cada pedido com uma chave única. Então $|A| - |B|$ é igual ao número de sobras, os que estão só em $A$, menos o número de faltas, os que estão só em $B$. Os totais coincidem se, e somente se, sobras e faltas são em mesmo número. Os registros coincidem se, e somente se, as duas quantidades são zero.
:::

::: demonstracao
Todo elemento de $A$ está também em $B$ ou está só em $A$. Portanto $|A| = |A \cap B| + s$, em que $s$ é o número de sobras. Do mesmo modo, $|B| = |A \cap B| + f$, em que $f$ é o número de faltas. Subtraindo, $|A| - |B| = s - f$, que é zero exatamente quando $s = f$. Já $A = B$ significa que não há elemento em um e não no outro, isto é, $s = 0$ e $f = 0$.
:::

O mesmo vale para dinheiro, com um agravante: além de faltas e sobras, valores diferentes para a mesma chave também se compensam. Um pagamento de 50 lançado como 80 e outro de 80 lançado como 50 somem no total.

Daí sai uma escada de conferência. Cada degrau pega o que o anterior deixou passar e custa um pouco mais.

| Degrau | Compara | Não vê |
|---|---|---|
| 1. Contagem | Quantos de cada lado | Trocas entre casos |
| 2. Soma de valores | Dinheiro de cada lado | Valores que se compensam |
| 3. Chave a chave | Quem está em cada lado | Conteúdo diferente com a mesma chave |
| 4. Chave e conteúdo | Status, valor e hora de cada um | Erro igual dos dois lados |
| 5. Caso refeito com a pessoa | O registro com o mundo | Quase nada; é caro, e por isso é amostra |

O quarto degrau tem um limite que merece nome. Se os dois sistemas copiam do mesmo lugar, erram juntos. Só o quinto, uma dúzia de casos por mês refeitos com quem viveu, encosta no mundo. Foi ele que achou os 4%.

## Quando a conta não fecha: o que fazer, em que ordem
A folha termina em um combinado escrito **antes** do primeiro erro. Improvisar essa decisão às seis da tarde, com um cliente na linha, dá sempre razão ao sistema de quem fala mais alto.

| Passo | Quem | Até quando | O que a pessoa vê |
|---|---|---|---|
| 1. Parar de afirmar o que está em dúvida | Canal | Na hora | "Estamos conferindo", com prazo |
| 2. Proteger quem pode sair prejudicado | Atendimento | No mesmo dia | Uma ligação, e não uma tela |
| 3. Dar uma causa: relógio, chave, falta, sobra, valor | Quem concilia | 1 dia útil | |
| 4. Decidir qual registro vale | O dono do dado | 1 dia útil | |
| 5. Corrigir na origem, com o valor antigo guardado | Sistema que cria | 2 dias úteis | A resposta final e o motivo |
| 6. Corrigir as cópias e avisar quem já usou o errado | Cada leitor | 3 dias úteis | |
| 7. Perguntar se a causa vai repetir | Dono e arquitetura | Na semana | |

Os dois primeiros passos vêm antes da investigação de propósito. Descobrir quem errou leva um dia. A pessoa que está no caixa com um cartão que não passa não tem esse dia.

O passo 4 pede cuidado com um reflexo: "vale o central". Valer é resultado de ter autoridade **e** de o registro estar certo. O dono do dado pode olhar e dizer "o nosso está errado". A regra do dono decide quem fala. Ela não decide o que é verdade.

O passo 5 traz uma obrigação que se esquece na pressa. Corrigir por cima apaga a prova de que o banco mostrou outra coisa. Guarde o valor antigo, a hora da troca e quem trocou.

## Duas datas para cada fato
Seis das doze diferenças da terça-feira eram virada do dia. Elas somem quando se separa a hora em que algo **aconteceu** da hora em que o banco **ficou sabendo**.

| Pedido | Ativada em | Gravada em | O relatório de terça, tirado na terça | O mesmo relatório, tirado na quarta |
|---|---|---|---|---|
| 5512 | terça, 23h58 | quarta, 0h04 | não conta | conta |
| 5513 | terça, 15h10 | terça, 15h10 | conta | conta |

O relatório de terça mudou sozinho na quarta-feira, e ninguém errou. Com as duas datas, a equipe consegue responder a duas perguntas diferentes: "o que aconteceu na terça?" e "o que sabíamos na noite de terça?". A segunda é a que protege quem tomou uma decisão honesta com informação incompleta.

A versão da regra segue a mesma lógica. A regra vale a partir de uma data. Ela entrou no sistema em outra. Uma decisão tomada entre as duas usou o que estava no sistema, e o registro precisa mostrar isso.

## O que sai desta metade da fase
A folha não é o produto final. Ela alimenta as fases seguintes, e quem as conduz precisa de frases que possam ser conferidas. A equipe transformou cada falta em uma lacuna com quatro partes.

| Hoje | Depois | Como saber que ficou pronto | Quem recebe |
|---|---|---|---|
| Canal e central gravam o status | Só o central grava; o canal mostra | Um mês de comparação pela chave sem diferença de status | Fase de oportunidades |
| Ninguém grava a versão da regra | A análise grava junto da evidência | Dez decisões sorteadas, refeitas por alguém de fora | Fase de oportunidades |
| A hora do pedido completo reinicia | Ela não muda depois de gravada | Reenvio de documento em teste, e a hora fica igual | Equipe do canal, já |
| O banco não sabe o que a fonte de identidade não cobre | Lista escrita, revista por semestre | A lista existe, com data e nome | Jurídico e risco |
| Ninguém compara os dois sistemas | Conciliação diária com causa | Trinta dias de listas com todas as causas preenchidas | Operação |

A terceira coluna é a que muda conversas. "Melhorar a qualidade dos dados" não tem fim. "Dez decisões sorteadas, refeitas por alguém de fora" tem.

Repare que a terceira linha não esperou. Era um defeito, com conserto de dois dias, e derrubava três pontos do indicador. Nem tudo o que a arquitetura encontra é assunto de arquitetura. O que entra na lista de investimento e o que se resolve hoje é o tema de [aula:lacuna], e o acompanhamento até o aceite, de [aula:requisitos].

A tecnologia que vai guardar tudo isso ainda não foi escolhida, e é bom que não tenha sido. A folha diz à [aula:fased] o que ela precisa cumprir: não perder a hora do fato, guardar o valor antigo, entregar o registro do parceiro mesmo que o parceiro suma.

## O que a norma brasileira acrescenta à folha
A promessa é do banco. Algumas linhas da folha não são escolha dele.

**Abrir conta pede confronto.** A regra do Conselho Monetário Nacional sobre contas de depósitos manda adotar procedimentos que permitam verificar e validar a identidade e a qualificação de quem abre a conta, e também a autenticidade das informações dadas, inclusive comparando-as com bancos de dados públicos ou privados [@cmn4753, art. 2º]. É uma conciliação exigida em norma, feita antes de a conta existir. As informações precisam ser mantidas atualizadas depois [@cmn4753, art. 2º, § 4º].

**Decisão automática pede explicação.** A Lei Geral de Proteção de Dados dá à pessoa o direito de pedir revisão de decisões tomadas só por tratamento automatizado que afetem os interesses dela. Quem decidiu precisa fornecer, quando solicitado, informações claras sobre critérios e procedimentos, respeitado o segredo comercial [@lgpd, art. 20]. Sem a versão da regra, o Alameda não tem o que fornecer.

**Corrigir pede aviso.** O Código de Defesa do Consumidor dá à pessoa acesso aos cadastros e registros sobre ela, e às fontes deles. Se ela achar um erro, pode exigir a correção imediata, e quem mantém o arquivo tem cinco dias úteis para comunicar a mudança a quem recebeu a informação errada [@cdc, art. 43 e § 3º]. É o passo 6 da nossa ordem, escrito em lei em 1990. Para cumpri-lo, o banco precisa saber **quem leu** o valor antigo, e a coluna dos leitores deixa de ser enfeite.

**Guardar pede motivo.** A mesma lei limita o tratamento ao mínimo necessário para a finalidade [@lgpd, art. 6º, III] e inclui, entre os princípios, a exatidão e a atualização dos dados conforme a necessidade [@lgpd, art. 6º, V]. As duas frases seguram a folha pelos dois lados. Um campo que não ajuda a responder nada sai. Um campo que fica precisa estar certo.

Li as normas no texto oficial ou no da Câmara dos Deputados, em 29 de dezembro de 2026. A aplicação a um caso concreto é da área jurídica.

## Quando o dono mora fora da casa
A resposta da consulta de identidade vem de fora. O banco lê e não cria. Nenhuma reunião interna muda isso, e a folha precisa de quatro linhas a mais para cada dado assim.

1. **Quando chega.** O prazo combinado, e o que o banco faz se ele estourar.
2. **O que falta de propósito.** Que pessoas a fonte não cobre. Quem não está nela não é suspeito. É só alguém que ela não conhece.
3. **Como se corrige.** Se a pessoa disser que a fonte está errada, quem recebe a reclamação, e em quanto tempo a correção volta.
4. **O que se guarda.** A resposta exata que chegou, com a hora. A fonte pode mudar amanhã, e a decisão foi tomada com a de hoje.

A segunda linha é a que mais protege gente. A próxima parte começa por um caso brasileiro em que ela vale bilhões.

# quebre
## Uma promessa que depende de um registro que não chega
Quando uma pessoa morre, o pagamento do benefício dela precisa parar. A promessa é clara, e o instituto de previdência não tem como cumpri-la sozinho. O dado nasce em outro lugar: no cartório, que registra o óbito e deve enviá-lo a um sistema nacional, o Sirc, em um dia útil.

O Tribunal de Contas da União examinou esse sistema em 2025. Encontrou pagamentos a 275,8 mil pessoas já falecidas, somando R\$ 4,4 bilhões entre 2016 e fevereiro de 2025, contando benefícios e também salários de servidores [@tcu2025]. As causas se encaixam na folha desta aula, uma a uma.

| O que o tribunal achou | Linha da folha que faltou |
|---|---|
| 13,1 milhões de óbitos fora do sistema | O que falta na fonte |
| Famílias que não vão ao cartório | O fato nunca vira registro |
| Cartórios que levam mais de nove dias | Quando chega |
| 35% dos registros com falha de identificação | A qualidade que a promessa pede |
| Diferenças em relação à base da Receita Federal | Contra o que se compara |
| Vácuos de regra e falta de coordenação entre os órgãos | Quem responde |

Todos os achados da coluna da esquerda são do tribunal [@tcu2025]. A coluna da direita é leitura desta aula.

A linha que mais ensina é a segunda. A família que não registra a morte não está fraudando ninguém. Pode morar longe, não ter dinheiro para a viagem ou não saber que precisa; a notícia do tribunal não diz o motivo, e estes são hipóteses desta aula. Nenhuma melhoria no sistema de destino alcança esse caso, porque o dado nunca nasceu. **Antes de cobrar qualidade de um registro, pergunte quanto custa para alguém criá-lo.**

O caso também mostra o lado perigoso da correção. Entre as determinações está convocar para prova de vida quem consta como falecido e continua recebendo [@tcu2025]. É razoável, e entre essas pessoas pode haver gente viva registrada por engano. Para ela, a carta que chega diz que está morta até provar o contrário. O passo 2 da nossa ordem, proteger antes de investigar, foi escrito pensando nela.

::: limite O que não lemos
Os números vêm da notícia oficial do tribunal, e não do acórdão inteiro. O valor é uma estimativa por cruzamento de bases, e bases que se cruzam também erram. A lei e o prazo de envio foram lidos ali, e não na fonte legal.
:::

## A decisão saiu, e o papel que a explicava não foi anexado
A segunda história é a da versão da regra, em tamanho nacional. O instituto decide parte dos pedidos de aposentadoria automaticamente, com base no cadastro que guarda vínculos, salários e contribuições de cada pessoa.

O tribunal auditou esses controles nas contas de 2021. Em 70% dos casos verificados, as pendências que existiam no cadastro da pessoa foram desconsideradas na decisão. O tribunal avisa que muita gente pode estar recebendo **menos** do que deveria. O extrato do cadastro, que ele chama de fundamental para entender a decisão, não foi juntado ao processo eletrônico. E não havia periodicidade definida para avaliar a qualidade das decisões, nem registro dos problemas achados e do que se fez com eles [@tcu2024].

Leia com as testemunhas na mão. O extrato é a evidência. Sem ele no processo, a pessoa que discorda precisa reconstruir a própria vida de trabalho para contestar uma conta que ninguém lhe mostrou. O prejuízo de um dado faltando raramente cai sobre quem deixou de gravá-lo.

Outra auditoria, do mesmo ano, foi ao cadastro. Achou informações incompletas sobre vínculos e contribuições, relações de trabalho com empresas inexistentes e datas anteriores à abertura da empresa. E mandou estudar uma mudança para evitar que o tempo de contribuição do cadastro seja diferente do tempo que aparece no extrato do benefício [@tcu2024b]. São dois registros do mesmo fato, na mesma casa, que não fechavam.

Três anos antes, o tribunal já tinha comparado a folha de pagamento com as bases da Receita Federal e da Justiça Eleitoral. Em dezembro de 2020, 5,2 milhões de registros, ou 11,1%, tinham algum nível de divergência. Entre as causas estavam digitação, migração de dados entre sistemas e falta de regra e de controle interno [@tcu2021].

Um número desses pede a pergunta da terça-feira: quantos são relógio, quantos são chave e quantos são gente prejudicada? A notícia não separa. Divergência de grafia no nome e benefício pago a quem não existe entram na mesma soma.

## O cadastro que ninguém tinha definido para que servia
A Controladoria-Geral da União olhou o mesmo cadastro por outro ângulo, em 2018 e 2019, e a causa que ela apontou está acima da tecnologia. O cadastro não tinha sido instituído por norma específica. Isso deixava imprecisas a finalidade e a composição dele e impossibilitava avaliar se cada acesso era adequado e necessário [@cgu2019]. O decreto que tratava da governança não criava instâncias em que os órgãos envolvidos pudessem agir juntos [@cgu2019].

É a linha "de que promessa este dado cuida?" respondida com silêncio. Sem finalidade escrita, qualquer uso parece legítimo, e ninguém sabe dizer se a qualidade é suficiente. Suficiente para quê?

A regra federal mudou depois. O Decreto 13.201, de 9 de dezembro de 2026, trata a exatidão, a completude, a consistência e a confiabilidade como princípio da política de governança de dados [@decreto13201, art. 5º, VI]. E prevê uma estrutura mínima em cada órgão: instância estratégica, executivo de dados, curadores corporativos e curadores de dados [@decreto13201, art. 10]. O texto tem vinte dias no momento em que esta aula é escrita. Nomear papéis é o começo, e a pesquisa sobre o que acontece depois está em [aula:donosdados3].

## Quando o livro-razão era de outra empresa
O caso mais próximo do Alameda aconteceu nos Estados Unidos, em 2024. A Synapse era uma empresa de tecnologia que ligava aplicativos financeiros a bancos. As pessoas abriam conta no aplicativo. O dinheiro ficava em bancos, em contas conjuntas. Quem sabia quanto era de cada pessoa eram os registros mantidos fora do banco [@fdic2024, p. 80138].

A empresa pediu recuperação judicial em abril. Em maio, um dos bancos congelou os depósitos. A explicação dele foi que a empresa lhe negou o acesso ao sistema em que via os usuários, os saldos e as transações [@fdic2024, p. 80138]. A pessoa nomeada pela justiça para administrar o caso teve dificuldade de chegar aos dados, em parte porque os empregados com as senhas tinham sido dispensados. Depois de chegar, os registros não fechavam com os dos bancos. E o dinheiro depositado parecia menor do que o devido às pessoas [@fdic2024, p. 80138].

A autoridade que garante depósitos recebeu mais de mil queixas e perguntas. Parte dos clientes usava aquela conta para as despesas do dia a dia [@fdic2024, p. 80135].

| Pergunta da folha | A resposta de 2024 |
|---|---|
| Que promessa? | "Seu dinheiro está em um banco, e é seu" |
| Que dado a sustenta? | A lista de quanto cada pessoa tem |
| Quem o cria? | Uma empresa que não é o banco |
| Contra o que se compara? | O saldo total no banco, que não diz de quem é |
| O que acontece se a empresa acabar? | Ninguém tinha a resposta pronta |

```svg alt="Três caixas ligadas: o aplicativo mostra o saldo, a empresa do meio guarda a lista de quanto é de quem e o banco guarda um total conjunto. A do meio está tracejada" legenda="Esquema da aula, simplificado. A caixa tracejada tem o único dado que liga o dinheiro às pessoas. As outras duas não conseguem refazê-lo sozinhas."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O banco tinha o total. A lista era de outro.</text><rect x="12" y="60" width="108" height="86" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="66" y="90" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Aplicativo</text><text x="66" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">a pessoa vê</text><text x="66" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">o saldo</text><rect x="146" y="60" width="108" height="86" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="90" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">No meio</text><text x="200" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">quanto é</text><text x="200" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">de quem</text><rect x="280" y="60" width="108" height="86" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="334" y="90" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Banco</text><text x="334" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">um total</text><text x="334" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">conjunto</text><path d="M120 103H146M254 103H280" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">Se o do meio acaba, sobra dinheiro sem nome</text><text x="200" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">e gente com nome sem dinheiro.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 154H334"/></circle><path d="M66 154H334" stroke="#475569" stroke-width="1.5" stroke-dasharray="3 4"/></svg>
```

A autoridade propôs uma regra em outubro daquele ano. O banco teria acesso direto, contínuo e sem restrição aos registros de quem são os donos do dinheiro, inclusive na quebra do parceiro. E faria a conciliação ao menos no fechamento de cada dia [@fdic2024]. O texto reconhece que diferenças de horário acontecem e devem ser tratadas como parte do trabalho.

::: limite O que se pode dizer deste caso
A proposta afirma que muitos fatos da quebra são disputados entre as partes e que os eventos que a motivaram não são [@fdic2024, p. 80138]. Contamos só esses. Ela diz também que os próprios aplicativos mantinham livros com o saldo de cada cliente. O desenho e a tabela juntam em uma caixa tudo o que ficava fora do banco. Não encontramos, nesta busca, a versão final da regra nem a retirada dela. As páginas citadas são as do diário oficial americano.
:::

A lição para a fase C cabe em uma linha: **quem não pode ler o dado que sustenta a própria promessa terceirizou a promessa.** O contrato precisa dizer como o banco obtém os registros no pior dia, e alguém precisa ter testado. O desenho dessa cláusula é assunto de [aula:contratonuvem].

## Uma base elogiada, e um quarto dos registros fora da semana
Nem todo caso é desastre. Otávio Lima avaliou, em dissertação de mestrado na Universidade Federal do Espírito Santo, os registros brasileiros de tuberculose de 2015 a 2019. São 360.344 [@lima2022, p. 29]. Ele usou atributos publicados por um órgão de saúde dos Estados Unidos para avaliar sistemas de vigilância.

O preenchimento dos campos obrigatórios que interessam a todos os casos era muito alto: faltavam 0,01% no tipo de entrada e 0,40% no exame de HIV [@lima2022, p. 30]. O prazo contava outra história. Em 89.223 registros, 24,8%, a notificação foi feita sete dias ou mais depois do diagnóstico [@lima2022, p. 31]. O critério adotado aceitava até 30% de atraso, e a base foi considerada oportuna [@lima2022, p. 28 e 32].

Duas lições. **Completo não quer dizer a tempo**, e a folha precisa das duas colunas. E a mesma medida, 75% em uma semana, é boa ou ruim conforme a promessa: serve para estudar a doença ao longo dos anos e serve menos para procurar, esta semana, quem dormiu no mesmo quarto que a pessoa doente.

Há um detalhe que um leitor atento desta aula acharia. A dissertação informa 181.305 registros com atraso de um dia ou mais e os chama de 48,72% do total [@lima2022, p. 31]. A divisão dá 50,3%. Uma das duas cifras está errada, e o texto não permite saber qual. Por isso não a usamos. Pela régua do autor, esse atraso de um dia fez a base ser classificada como inconsistente, embora oportuna e útil para estudos [@lima2022, p. 31-32]. Contas que não fecham também aparecem em trabalhos cuidadosos, e a atitude certa é a mesma: não escolher a que agrada.

## Guardar tudo também quebra a promessa
Depois de tantos casos de dado faltando, a tentação é gravar o máximo. Há três motivos para resistir.

**A lei.** O mínimo necessário é um limite, e não um conselho. Guardar a foto do documento por dez anos "porque um dia pode servir" precisa de uma obrigação que o sustente. A conversa sobre quando apagar está em [aula:descarte].

**A atenção.** Cada campo com dono, regra de qualidade e conferência custa horas toda semana. Uma folha com oitenta linhas não é conferida. Com oito, é.

**A pessoa.** Provar mais para o banco costuma significar pedir mais ao cliente. Três documentos reenviados para "fechar a evidência" são três dias da vida de alguém. A promessa era de um.

O teste é voltar às perguntas. Que pergunta este campo ajuda a responder? Quem vai fazê-la, e quando? Se a única resposta é "vai que", o campo sai.

::: debate Um dono só para cada dado, sempre?
**A favor.** Quando dois discordam, alguém precisa ter a última palavra. Haug e colegas perguntaram a 787 indústrias dinamarquesas sobre as barreiras à qualidade dos dados mestres, organizadas em doze tipos, com peso diferente conforme o tamanho da empresa [@haug2013]. Lemos o resumo, que não diz qual pesou mais. Um dono único dá a quem corrige um lugar para bater.

**Contra.** O endereço de uma pessoa é um para o cartão, outro para a cobrança judicial, outro para o entregador. Forçar um dono único pode apagar diferenças verdadeiras. E o dono escolhido pode ser quem menos sofre com o erro.

**Quando cada lado acerta.** Se os dois registros falam do **mesmo fato**, um dono. O status da conta é assim. Se falam de fatos parecidos com o mesmo nome, dê nomes diferentes e um dono a cada um. A pergunta que separa os casos: se os dois valores forem diferentes, um deles está necessariamente errado?
:::

## O que não encontramos
Procuramos um estudo que comparasse organizações que derivaram os dados de uma promessa com outras que partiram dos processos ou dos dados. Não encontramos, nesta busca. Também não achamos medida de quanto custa manter uma folha como esta em um banco brasileiro. O método desta aula se apoia em normas de auditoria, em prova sobre conjuntos e em casos de falha. Casos de falha têm um defeito conhecido: mostram o que faltou em quem caiu, e não quantos viveram bem sem aquilo.

# agora
## Um roteiro de duas horas para a primeira folha
1. Escreva a promessa como ela aparece para a pessoa, sem traduzir. (10 min)
2. Sublinhe cada palavra que pode ser contestada e escreva o campo que a representa. (20 min)
3. Escreva três perguntas que alguém de fora faria se desconfiasse. (10 min)
4. Para cada pergunta, liste as testemunhas. Circule o que está em todas. (30 min)
5. Dê a cada campo um criador, uma pessoa que responde e um registro contra o qual comparar. (30 min)
6. Combine os dois primeiros passos do dia em que a conta não fechar. (20 min)

O passo 3 funciona melhor com alguém do atendimento na sala. Quem ouve reclamação sabe que pergunta vem.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Que campo falta?
Uma transportadora promete "entrega em dois dias ou o frete é devolvido". Ela grava a hora da compra, a hora da saída do depósito e a hora em que o entregador apertou "entregue". Escreva a pergunta que uma cliente irritada faria e diga que registro falta para respondê-la.
:::
::: solucao
"Eu não recebi. Como vocês sabem que entregaram?" O botão é uma declaração de quem é medido por ele. Falta um registro feito por outro caminho: um código que só a cliente tem, uma assinatura, uma foto da porta. A foto cria outro dado pessoal e pede cuidado. Falta também o calendário: dois dias corridos ou úteis? Uma boa resposta percebe que "hora da compra" não diz quando o pagamento foi aprovado, e que a empresa vai querer começar dali.
:::

::: exercicio 2. O intervalo
De 400 pedidos, 300 têm registro completo e cumpriram o prazo, 20 têm registro completo e não cumpriram, e 80 estão sem um dos horários. A meta é 80%. A empresa sabe se cumpriu? E se a meta fosse 70%?
:::
::: solucao
O intervalo vai de $300/400 = 75\%$ a $380/400 = 95\%$. Para 80%, não sabe: seriam precisos 320, e faltam 20 dos 80 sem registro. Para 70%, sabe que sim, sem procurar nada, porque o pior caso já passa. O percentual $300/320 = 93{,}75\%$ não responde a nenhuma das duas.
:::

::: exercicio 3. Causa de cada diferença
Entre a lista de presença de um curso e a lista de certificados há cinco diferenças: (a) Ana e "Anna" com a mesma data de nascimento; (b) Bento tem certificado e nenhuma presença; (c) Célia tem presença completa e nenhum certificado; (d) a presença de Davi foi lançada um dia depois do fechamento; (e) Elza tem 75% na presença e 57% no certificado. Dê a causa e o primeiro gesto.
:::
::: solucao
(a) Chave: juntar as duas e registrar quem decidiu que são a mesma pessoa; mesma data de nascimento é indício, e não prova. (b) Sobra: não acuse; o registro de presença pode ter falhado. (c) Falta: é a urgente, porque alguém ficou sem o que conquistou. (d) Relógio: com as duas datas, a diferença some. (e) Valor: os algarismos trocados sugerem digitação; vale a origem, a lista de presença, depois de olhar o papel.
:::

::: exercicio 4. O que é insubstituível
Uma pergunta tem três testemunhas mínimas: $\{a, b\}$, $\{a, c, d\}$ e $\{a, b', d\}$. Que campos são insubstituíveis? O orçamento permite proteger dois campos com cópia e conferência. Quais, se cada um dos outros tem a mesma chance de se perder?
:::
::: solucao
Só $a$ está nas três. Ele é o primeiro. Para o segundo, com $a$ garantido, sobram $\{b\}$, $\{c, d\}$ e $\{b', d\}$. Proteger $b$ garante a resposta sozinho, porque completa a primeira testemunha. Proteger $d$ ainda depende de $c$ ou de $b'$ sobreviverem. A escolha é $b$. A lição: depois do insubstituível, procure completar uma testemunha inteira, em vez de espalhar proteção.
:::

::: exercicio 5. Prove
Um dado é conciliado todo dia por contagem, soma de valores e chave a chave. Mostre que as três conferências podem dar certo e os dois registros ainda serem diferentes. Que conferência falta?
:::
::: solucao
Tome dois pedidos, 1 e 2. Em um sistema, os valores são 50 e 80. No outro, 80 e 50. A contagem é 2 dos dois lados. A soma é 130. As chaves são as mesmas. Os registros são diferentes nos dois casos. Falta comparar o conteúdo de cada chave, o quarto degrau. E nem esse pega um erro igual dos dois lados, como um valor lido da mesma fonte errada: só comparar com o mundo resolve.
:::

## Um caso de qualificação: a promessa das férias escolares
::: exercicio 6. Cinco papéis que não fecham
A prefeitura de Vila Aurora é fictícia, e os números foram inventados. A visão aprovada diz: "nenhuma criança da rede fica sem almoço nas férias". O programa entrega cestas às famílias inscritas. Depois do primeiro mês, chegam cinco papéis.

1. **Educação:** 4.200 crianças inscritas, tiradas da matrícula de março.
2. **Assistência social:** 4.200 cestas entregues, tiradas da planilha dos centros comunitários.
3. **Saúde:** 310 famílias da zona rural sem telefone atualizado. "Não conseguimos avisar."
4. **Ouvidoria:** 95 reclamações de quem não recebeu. Quarenta citam mudança de escola depois de março.
5. **Auditoria interna:** em uma amostra de 60 cestas da planilha, 9 têm assinatura ilegível ou ausente.

O gabinete quer publicar: "100% das crianças atendidas". Escreva o parecer em até duas páginas. Trate de: (1) o que os números permitem dizer; (2) que dados sustentariam a promessa; (3) dono, qualidade e conferência de cada um; (4) o que fazer amanhã com as 95 famílias; (5) o que publicar.
:::

::: solucao Leitura dos dados
**Os dois 4.200 não provam nada juntos.** Totais iguais convivem com qualquer número de trocas. As 95 reclamações mostram que há faltas. Se o total bate, há sobras: famílias com duas cestas, crianças que saíram da rede ou cestas sem destino. Falta comparar por criança.

**A promessa fala de crianças, e as cestas são de famílias.** Uma família com três crianças recebeu uma ou três? Ninguém definiu a unidade.

**O denominador tem data.** A matrícula de março não conhece quem chegou em maio. É a falta na fonte, e a promessa diz "nenhuma criança da rede".

**A amostra.** Nove de 60 são 15%. Com esse tamanho, o intervalo de 95% vai de cerca de 8% a 26%. Assinatura ausente não quer dizer cesta não entregue. Quer dizer que não há prova.

**Entregar não é almoçar.** A cesta é um meio. Se a promessa é almoço, alguém precisa perguntar a algumas famílias. A equipe pode decidir que prometeu cesta e corrigir a frase. É mais honesto do que medir uma coisa e anunciar outra.
:::

::: solucao Duas respostas defensáveis
**Resposta A: segurar o anúncio e fechar a conta em dez dias.** Comparar as duas listas por criança, com a matrícula de hoje. Publicar "4.200 cestas entregues; estamos conferindo quem ficou de fora", com um número de telefone. Ganha credibilidade e acha as faltas. Perde a data política e pode desanimar quem trabalhou.

**Resposta B: anunciar o que é provado e abrir a porta.** Publicar no mesmo dia "cestas entregues em todos os centros; se a sua família não recebeu, venha até sexta", com carro de som na zona rural. A conciliação corre em paralelo. Ganha as famílias mais depressa. Corre o risco de fila, e de atender duas vezes quem já recebeu. Para este programa, atender duas vezes é um erro barato.

As duas recusam o "100%". As duas tratam as 95 famílias **amanhã**, antes da investigação, sem pedir que provem que não receberam. E as duas tomam cuidado com a lista de quem reclamou: ela tem criança, endereço e necessidade, e não pode circular em grupo de mensagens.
:::

::: solucao Critérios de correção
**Aprovação:** percebe que os totais não se confirmam; compara por criança; acha a unidade trocada e a matrícula velha; atende as 95 antes de investigar; recusa o 100%.

**Distinção:** calcula o intervalo da amostra e não confunde falta de assinatura com falta de cesta; dá dono, qualidade e conferência a pelo menos quatro dados; mostra quem paga por cada tipo de erro; protege os dados das famílias; propõe a frase exata do anúncio.

**Reprovação:** soma 95 às 4.200; pede comprovante às famílias que reclamaram; propõe um sistema novo como primeira medida; publica 97,7%.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em quantas promessas públicas com prazo, de órgãos brasileiros, os dados publicados permitem a uma pessoa de fora dizer se o prazo foi cumprido?

**Método.** Reúna as cartas de serviço de 40 órgãos sorteados. De cada uma, extraia as promessas com prazo. Para cada promessa, duas pessoas aplicam em separado o mesmo roteiro: há começo definido, há fim definido, há número de casos sem registro, há segunda fonte. Meça a concordância entre as duas antes de juntar.

**Dado.** Documentos públicos e, quando faltar, pedido pela Lei de Acesso à Informação. O pedido também é dado: anote o prazo e a qualidade da resposta.

**Ameaças à validade.** Órgão que publica mais pode parecer pior, por mostrar as próprias falhas. Carta de serviço pode estar velha. E o roteiro mede se a prova existe, e não se o serviço é bom.

**O que mudaria a conclusão desta aula.** Se quase todas as promessas já trouxerem começo, fim e casos sem registro, a folha resolve um problema que o setor público não tem.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**Provado.** Totais iguais não provam registros iguais. O dado insubstituível é o que aparece em todas as testemunhas. Um relógio impreciso deixa uma faixa em que os registros não decidem. São resultados sobre conjuntos e somas, e não dependem de empresa.

**Documentado por auditoria.** Uma meta de prazo pode ser informada durante anos com um campo inicial ambíguo. Um registro que nasce fora da casa pode faltar aos milhões. Uma empresa pode ficar sem saber de quem é o dinheiro que guarda. São casos, com causa apontada por quem auditou.

**Medido, com limites.** Pessoas detectam mais erros quando alguém pede que os procurem, em laboratório. Um quarto das notificações de tuberculose passou de uma semana, em uma base nacional.

**Escolha desta aula.** Começar pela promessa; dar causa a cada diferença; proteger antes de investigar; ter oito linhas e não oitenta.

## A discussão de fundo: registro como retrato ou como compromisso
Há duas maneiras de entender o que é um dado de sustentação.

Na primeira, ele é um **retrato** do que aconteceu. É bom se for fiel. A auditoria e a ciência falam assim, e os teoremas desta aula também.

Na segunda, ele é um **compromisso**. Quando o central grava "ativa", ele não está descrevendo uma conta que já existia. Está criando a conta. O registro faz a coisa acontecer, como a assinatura faz o contrato. A fronteira entre registro que constitui e registro que relata está em [aula:fonteverdade].

Para o desenho, a diferença é prática. Um retrato errado se corrige. Um compromisso errado precisa ser **desfeito**, com efeito para quem confiou nele. A pessoa que viu "aberta" na tela talvez tenha dado aquele número de conta ao novo empregador. Trocar o valor no banco de dados não avisa o empregador. Por isso o passo 6 da nossa ordem existe.

## Quem carrega o peso da prova
Volte aos casos e pergunte quem precisou provar o quê. A pessoa viva que consta como morta. A trabalhadora que discorda do tempo de contribuição. O cliente do aplicativo que não consegue mostrar o próprio saldo. Em todos, o registro falhou de um lado, e o trabalho de consertar caiu do outro.

A lei brasileira de consumo conhece o desequilíbrio. Entre os direitos básicos está a facilitação da defesa, com a possibilidade de inverter o ônus da prova em favor do consumidor no processo civil. O juiz decide isso quando a alegação é verossímil ou quando a pessoa está em desvantagem [@cdc, art. 6º, VIII]. Traduzindo para o desenho: em uma disputa, pode ser o banco quem terá de mostrar o registro. Quem não o gravou descobre ali quanto valia. O alcance dessa regra em cada caso é pergunta para a área jurídica.

Uma arquitetura pode escolher a quem cobrar a prova antes de qualquer juiz. Quando a conta não fecha, a dúvida corre contra quem? O Alameda decidiu que, por dez dias, corre contra o banco: a pessoa mantém o que lhe foi mostrado, dentro de um limite de valor, enquanto se investiga. Custa dinheiro. É também o que faz o banco consertar a origem depressa. Essa regra é uma escolha de negócio e pede aprovação de quem responde pelo risco. O papel da fase C é pôr a pergunta na mesa antes do primeiro caso.

## Três perguntas abertas
::: aberto Partir da promessa produz uma lista melhor?
**Por que está aberta:** não encontramos comparação. Earl viu que a abordagem mais metódica não foi a mais eficaz em 27 empresas [@earl1993].
**Método:** duas equipes, sorteadas, preparam a lista de dados do mesmo serviço. Uma parte da promessa e a outra, dos sistemas. Seis meses depois, conte as perguntas reais de clientes e auditores que cada lista permitiria responder.
**Ameaça:** as equipes conversam, e a promessa escolhida pode ser fácil demais.
**O que mudaria a conclusão:** se a lista tirada dos sistemas responder a tantas perguntas quanto a outra, a ordem defendida aqui é gosto.
:::

::: aberto O argumento dedutivo ajuda ou engessa?
**Por que está aberta:** Rushby chama a própria proposta de radical e diz que falta saber se ela é viável na prática [@rushby2015, p. 8].
**Método:** pegue dez promessas de um órgão e escreva o argumento de cada uma nos dois estilos. Peça a revisoras independentes que procurem derrotadores, com tempo igual. Compare quantos acham.
**Ameaça:** quem escreve no estilo novo capricha mais.
:::

::: aberto Qual é o custo, para a pessoa, de uma diferença não resolvida?
**Por que está aberta:** as auditorias que lemos somam dinheiro público. Nenhuma mede o tempo de quem precisou provar que estava viva ou que tinha trabalhado.
**Método:** entrevistar pessoas que contestaram um registro errado, com linha do tempo de cada passo, distância percorrida e renda perdida.
**Ética:** quem conta uma história dessas a revive. Consentimento, pausa e devolução do resultado. A lista de participantes é ela própria um dado que precisa de dono.
:::

## O que faria esta aula mudar de conselho
Dois achados. Uma série de promessas em que o total bateu e a comparação por chave não achou nada, por anos, em sistemas variados, diria que a conferência barata chega. E dados mostrando que organizações com folhas curtas esquecem obrigações com mais frequência do que as de inventário amplo inverteriam a recomendação de começar por oito linhas.

Uma mudança técnica também pesaria. Se cada fato fosse gravado uma vez só, em um lugar que todos leem, a conciliação interna perderia o objeto. Ela continuaria necessária na fronteira: com o cartório, com o parceiro, com o mundo.

## Leve isto para a segunda-feira
1. Pegue a promessa mais repetida da sua organização e procure o campo que marca o **começo** do prazo. Pergunte a três pessoas o que ele significa.
2. Peça o número de casos **sem registro** ao lado do próximo percentual que alguém apresentar.
3. Escolha dois sistemas cujo total sempre bate e compare um dia pela chave.
4. Descubra que dado seu nasce fora da casa. Pergunte o que acontece se o parceiro fechar amanhã.
5. Escreva os dois primeiros passos do dia em que a conta não fechar, e quem liga para a pessoa.

**Quando não usar.** Com um sistema só e uma equipe pequena, a conversa resolve. Quando a promessa ainda está sendo negociada, volte à visão: não há dado que sustente uma frase que ninguém aprovou. E quando a diretoria já decidiu o número que quer publicar, a folha vai atrapalhar. Leve-a assim mesmo.

A outra metade da fase pergunta que sistemas fazem esses dados existir, e o que acontece quando dois fazem a mesma coisa. É o assunto de [aula:fasecapp].
