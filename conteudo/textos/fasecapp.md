# ideia
## "Fazem a mesma coisa" esconde quatro perguntas
A primeira passada cruzou aplicações com capacidades e achou três nomes na mesma linha. A tentação é concluir que há dois sobrando. A palavra que atrapalha é "mesma".

Duas aplicações podem fazer a mesma coisa em quatro sentidos, e eles não andam juntos.

| Pergunta | Iguais quando | No Alameda |
|---|---|---|
| Mesma **função**? | Entregam o mesmo resultado para o negócio | Portal e agência recebem pedidos |
| Mesmos **dados**? | Criam ou guardam registros do mesmo fato | Cadastro e central guardam o telefone da pessoa |
| Mesmo **público**? | Quem usa uma poderia usar a outra | Quem vai à agência muitas vezes não usa o portal |
| Mesmo **destino**? | O que derruba uma derruba a outra | As duas portas param quando a análise para |

A primeira pergunta é a única que a matriz da primeira passada responde. As outras três decidem se a repetição é desperdício, proteção ou engano.

::: definicao Desperdício e proteção, nesta aula
Uma repetição é **desperdício** quando tirar uma das cópias não deixa nenhuma capacidade, nenhum público e nenhum dado descoberto, nem em um dia comum nem no dia em que a outra falha. É **proteção** quando existe uma falha plausível em que só a cópia continua servindo. Fora dessas duas, sobra a repetição **aparente**: coisas diferentes com o mesmo nome.
:::

A definição obriga a dizer contra qual falha. "É a nossa redundância" não é uma resposta. "Se o portal cair em um sábado, a agência não abre, e portanto não protege" é.

## O que o padrão mostra em público sobre aplicações
O TOGAF pertence ao The Open Group, com direitos reservados, e o texto da fase C pede cadastro. Não o lemos, e nada aqui o reproduz. O que está à vista é a lista de guias da série. Um deles trata de como escolher blocos de construção para uma mudança [@g248]. A ideia de bloco, na forma em que a primeira passada a apresentou, separa o que se precisa do produto que entrega.

Essa separação muda a matriz. "Verificar identidade" é o que se precisa. "Portal versão 7" é um produto. Se a coluna da matriz traz nomes de produtos, cada troca de fornecedor a envelhece. Se traz o que é preciso, a matriz sobrevive ao contrato e continua útil para comparar propostas.

A outra metade da fase está em [aula:fasec]: que dado sustenta a promessa, com que qualidade e com que dono. Aqui os dados aparecem em um papel só, o de mostrar que duas aplicações com funções diferentes estão amarradas pelo mesmo registro.

## Cinco lugares onde se estudou coisa repetida
A arquitetura corporativa herdou a palavra redundância com sotaque de custo. Outras áreas a usam com outro sotaque.

**Engenharia.** Ali, redundante quer dizer com um caminho a mais. John Downer, que estudou a aviação, lembra que a palavra técnica é parecida com a comum e está em desacordo com ela [@downer2009, p. 4]. Um avião com dois motores tem um sobrando no sentido da planilha e nenhum sobrando no sentido da passageira.

**Administração pública.** O argumento de que a sobreposição entre órgãos pode proteger é de 1969 e aparece em [aula:racional]. Dan Felsenthal continuou a conversa em 1980. Ele separou três tipos de redundância em organizações e propôs critérios para julgar, caso a caso, se cada uma é desejável [@felsenthal1980]. Lemos o resumo, que não nomeia os tipos.

**Biologia.** Os seres vivos quase não têm cópias idênticas. Têm outra coisa, que James Whitacre descreve com o nome técnico de **degenerescência**: partes diferentes que conseguem cumprir a mesma função em certas condições e funções distintas em outras [@whitacre2010]. O termo soa mal e quer dizer algo bom. Em um artigo de opinião, ele defende que essa sobreposição parcial é uma fonte fundamental de robustez, e reconhece que ninguém sabe quanto da robustez dos seres vivos vem dela.

**Administração de empresas.** Nitin Nohria e Ranjay Gulati estudaram a folga de recursos e a inovação. Encontraram uma curva em forma de U invertido: pouca folga atrapalha, e folga demais também [@nohria1996]. É sobre recursos em geral, e não sobre sistemas. A forma da curva é o que interessa.

**Sistemas de informação.** Daniel Simon, Kai Fischbach e Detlef Schoder escreveram, em 2010, que um número crescente de organizações tinha perdido de vista o próprio conjunto de aplicações [@simon2010]. A gestão do portfólio nasce dessa perda, e começa tentando reduzir.

Da biologia sai a ideia mais útil para esta aula. O portal e a agência não são cópias. Um é um programa que a pessoa usa sozinha, e a outra é um balcão com gente. Eles se sobrepõem em "receber pedido" e se separam em todo o resto. É degenerescência, e a planilha a registra como duplicidade.

## Aplicação, capacidade e dado: o que se liga a quê
Três listas e três ligações sustentam a metade das aplicações.

- **Aplicação e capacidade.** Quem sustenta o quê. Mostra vazios e repetições.
- **Aplicação e dado.** Quem cria e quem lê. Mostra conflitos de origem e amarras escondidas.
- **Aplicação e aplicação.** Quem chama quem. Mostra o que cai junto.

Uma quarta ligação quase nunca aparece, e a primeira passada já pediu por ela: **aplicação e público**. Sem ela, a repetição que serve a gente diferente parece sobra.

O que cada forma de registrar essas ligações perde, e por que a célula vazia engana, está em [aula:catalogos]. A ordem dos desligamentos, a conta do rateio e o cuidado de sair sem deixar ninguém na mão estão em [aula:racional]. O que é uma capacidade está em [aula:capacidade]. Esta aula fica com o passo do meio: ler as ligações para saber **o que é repetição de quê**, antes de decidir o destino de qualquer sistema.

# imagine
## Onde a cozinha ajuda e o que ela esconde
**Onde acerta.** Três abridores e nenhuma concha: o total de utensílios não diz se dá para servir. E o abridor que também abre garrafa mostra que "abridor" era um nome, e não uma função.

**Onde engana.** Utensílios não dependem uns dos outros. Se um abridor quebra, os outros dois nem ficam sabendo. Em uma empresa, os três podem estar ligados na mesma tomada. A cozinha ficaria mais fiel se os abridores fossem elétricos e houvesse uma extensão só.

**O que esconde.** Alguém comprou o terceiro abridor. Talvez o primeiro ficasse trancado em um armário cuja chave estava com outra pessoa. Quem encontra três ferramentas iguais e pergunta "quem errou?" perde a informação. Quem pergunta "por que o outro não servia?" costuma descobrir um problema de acesso, de prazo ou de confiança que continuará ali depois do corte.

# preveja
## Prevemos que alguém sabe quantas aplicações existem
Peça o número de sistemas de uma organização grande e observe a segurança da resposta. Giliate Coelho Neto e Arthur Chioro fizeram o teste com uma pergunta concreta: quantos sistemas de informação em saúde, de base nacional, funcionavam no Brasil entre 2010 e 2018?

Eles leram documentos oficiais e fizeram pedidos pela Lei de Acesso à Informação. As respostas não se pareciam.

| Fonte | Quantos sistemas |
|---|---|
| Edital de contratação de 2010 | 49 |
| Plano de tecnologia de 2014-2015 | 129 |
| Relatório de gestão de 2011-2014 | 390, com 64 listados pelo nome |
| Contrato de 2013 | 31 |
| Primeira resposta ao pedido de informação | 465 |
| Segunda resposta ao mesmo pedido | 67 |
| Site do departamento de informática | 37 |

Os números são do quadro 1 do estudo, sem as duas fontes de recorte mais estreito [@coelho2021, p. 5]. Ninguém estava necessariamente mentindo. Cada fonte contava uma coisa: programas instalados nas máquinas, inclusive ferramentas; programas únicos; sistemas escolhidos como prioridade para um contrato. Um mesmo sistema de regulação aparecia nove vezes, uma por instalação regional [@coelho2021, p. 5].

Depois de juntar tudo e tirar repetições, sobraram 429 registros. Aplicando critérios escritos, chegaram a 54 sistemas [@coelho2021, p. 5]. De 31 a 465, a pergunta era a mesma e o verbo era outro.

Leve para a sua reunião: antes de discutir se há aplicações demais, escreva o que conta como **uma**.

## Prevemos que repetir funções é o que torna tudo complexo
É a premissa de quase todo programa de corte. Martin Mocker a testou com as 273 aplicações de um banco de investimento europeu. Ele separou quatro fontes de complexidade que a literatura misturava: a das ligações entre aplicações, a da variedade de tecnologias, a dos desvios em relação ao padrão e a da **sobreposição** de funções. Só a primeira se comportou como se supunha. As outras mostraram, em parte, efeitos opostos [@mocker2009].

Lemos o resumo, que não diz quais efeitos se inverteram nem de quanto. É um banco só. Mesmo assim, o resultado muda a ordem das perguntas: antes de contar repetidos, conte **ligações**. Outro estudo na mesma direção, com milhares de aplicações de uma montadora, está em [aula:racional].

## Prevemos que dois é mais seguro que um
"Temos dois, então estamos protegidos." A conta que sustenta a frase multiplica as chances de falha e só vale se as falhas forem independentes. John Knight e Nancy Leveson foram conferir essa independência em 1986.

Vinte e sete versões de um mesmo programa foram escritas em separado, a partir da mesma especificação, em duas universidades. Depois passaram por um milhão de testes. Cada versão, sozinha, era muito confiável. O número de testes em que mais de uma falhou foi bem maior do que a independência previa [@knight1986].

Pessoas que não conversaram erraram nos mesmos lugares, porque os lugares difíceis eram os mesmos. Lemos o resumo. A lição para a matriz: dois times que implementam a mesma regra ambígua não são duas opiniões independentes sobre ela.

## Prevemos que quem tem poucas ligações é inofensivo
Robert Lagerström, Carliss Baldwin, Alan MacCormack e Stephan Aier examinaram 103 aplicações de uma unidade de uma grande fornecedora de telecomunicações dos Estados Unidos, com 243 dependências [@lagerstrom2014]. Uma das aplicações tinha uma única outra dependendo dela de forma direta. Quando as dependências indiretas entravam na conta, passavam de cinquenta [@lagerstrom2014, p. 11-12 da versão preliminar].

Mais da metade da empresa estava atrás de uma porta que o diagrama mostrava com uma seta só. É o mesmo efeito do sistema central na atividade da primeira passada, em que duas aplicações falavam com ele e quatro paravam.

## Uma previsão para fazer antes de continuar
O Alameda tem duas portas de entrada, o portal e a agência. Cada uma, e cada sistema por trás delas, funciona 99,9% do tempo. Quantas horas por ano a segunda porta evita? Escreva um palpite: quase todas, metade ou uma parte pequena.

# rodar
## Quatro matrizes preenchidas, na ordem em que a conversa anda
A equipe do Alameda ampliou a folha da primeira passada. Entraram quatro nomes que ninguém tinha citado: o cadastro de clientes, o sistema de contratos, a fila do atendimento e a planilha de Rosa. O caso e os números são fictícios.

**Primeira matriz: quem sustenta cada capacidade.**

| Capacidade | Portal | Agência | Análise | Central | Cadastro | Contratos | Fila | Planilha |
|---|---|---|---|---|---|---|---|---|
| Receber o pedido | sim | sim | | | | | | |
| Verificar a identidade | sim | sim | sim | | | | | |
| Avaliar o risco | | | sim | | | | | |
| Criar a conta | | | | sim | | | | |
| Manter os dados da pessoa | | | | sim | sim | | | |
| Guardar o contrato | | | | | | sim | | |
| Responder dúvidas | | | | | | | sim | |
| Avisar a pessoa | | | | | | | | sim |

As casas vazias foram perguntadas, e a resposta foi não. A última linha deixou de ser um vazio e passou a ser algo pior: uma capacidade sustentada por uma planilha e uma pessoa.

**Segunda matriz: quem cria e quem lê.** C é cria ou altera, L é lê.

| Dado | Portal | Agência | Análise | Central | Cadastro | Contratos | Fila | Planilha |
|---|---|---|---|---|---|---|---|---|
| Pedido | C | C | L | | | | | |
| Evidência da identidade | | | C | | | | | |
| Telefone e endereço | L | L | L | C | C | L | | C |
| Conta | | L | | C | | | L | |
| Contrato assinado | | | | | | C | | |

Agora duas coisas aparecem que a primeira não mostrava. O portal e a agência **verificam a identidade e não gravam nada**: só a análise deixa prova. E o telefone da pessoa tem três origens. A planilha de Rosa é uma delas, porque ela corrige o número ali quando alguém liga reclamando, e a correção morre na planilha.

**Terceira matriz: quem usa, e quando.**

| Aplicação | Pedidos por mês | Quem não teria outro caminho | Quando funciona |
|---|---|---|---|
| Portal | 850 | Quem pede à noite ou longe da agência | Sempre |
| Agência | 150 | Quem não usa o portal ou precisa de ajuda com documentos | Dias úteis, das 10h às 16h |

O portal faz 85% dos pedidos. A agência faz 15% e, para muita gente desse grupo, faz 100%.

**Quarta matriz: quem chama quem.** A linha depende da coluna para trabalhar.

| Quem depende | Análise | Central | Cadastro |
|---|---|---|---|
| Portal | direto | por meio da análise | direto |
| Agência | direto | direto | por meio da análise |
| Análise | | direto | direto |
| Fila | | direto | |
| Contratos | | | direto |

Central, cadastro e planilha não dependem de ninguém. As quatro matrizes couberam em duas tardes. A terceira levou quinze minutos e mudou a decisão.

## Preencher sem inventar: três fontes e duas pessoas
Uma matriz preenchida por uma pessoa só, em uma tarde, retrata a memória dela. A equipe do Alameda usou três fontes para cada casa: a entrevista com quem **usa**, a entrevista com quem **mantém** e um rastro que ninguém digitou, como um registro de chamadas ou um contrato. Casa com uma fonte ganhou ponto de interrogação.

| Casa | Quem usa | Quem mantém | Rastro | Ficou |
|---|---|---|---|---|
| Agência verifica identidade | "Sim, eu confiro o documento" | "Não, isso é da análise" | Regra encontrada no programa da agência | sim |
| Cadastro mantém o telefone | "Está sempre velho" | "Sim" | Última alteração, há 14 meses, no exemplo sorteado | sim, com nota |
| Planilha avisa a pessoa | "Sim, todo dia" | Ninguém sabia que existia | 800 linhas no mês | sim |

Depois, Caio e Lúcia preencheram a primeira matriz separados. São 8 capacidades por 8 aplicações, 64 casas. Eles discordaram em 7 e concordaram em 57, ou 89%. Parece ótimo. Acontece que 48 dessas concordâncias eram casas que os dois deixaram vazias. Das 16 casas que **alguém** marcou, os dois marcaram 9: 56%.

O segundo número é o que importa, porque ninguém discute o vazio óbvio entre a fila do atendimento e a avaliação de risco. As sete casas em desacordo viraram a pauta da reunião seguinte. Quatro eram um problema de palavra: para Lúcia, conferir o documento já era verificar a identidade. A técnica de medir se duas pessoas aplicam o mesmo critério está em [aula:capacidade]; aqui ela serve para achar **onde** conversar.

## Medir a dependência inteira, e não só as setas
A equipe quis um número para acompanhar. O estudo da empresa de telecomunicações oferece um. Para cada aplicação, conte de quantas ela depende, direta ou indiretamente, incluindo ela mesma. Some tudo e divida pelo quadrado do número de aplicações. O resultado chama-se **custo de propagação**: a fração do conjunto que pode ser atingida, em média, quando uma aplicação escolhida ao acaso muda [@lagerstrom2014, p. 8 da versão preliminar].

| Aplicação | De quem depende, contando ela mesma | Quantas |
|---|---|---|
| Portal | Portal, análise, central, cadastro | 4 |
| Agência | Agência, análise, central, cadastro | 4 |
| Análise | Análise, central, cadastro | 3 |
| Fila | Fila, central | 2 |
| Contratos | Contratos, cadastro | 2 |
| Central | Central | 1 |
| Cadastro | Cadastro | 1 |
| Planilha | Planilha | 1 |
| Soma | | 18 |

São $18/64 \approx 28\%$. Um número sozinho diz pouco. O valor está em compará-lo antes e depois de uma proposta.

Uma foi feita na mesma semana: "o central podia consultar a análise antes de ativar a conta". Parece uma seta a mais. Com ela, central e análise passam a depender um do outro. O central vai de 1 para 3, e a fila, de 2 para 4. A soma sobe para 22, e o custo de propagação, para 34%. **Uma seta que fecha um círculo pesa mais do que uma seta que só acrescenta.**

```svg alt="Dois desenhos das mesmas quatro aplicações. No segundo, o central também chama a análise, e os dois formam um círculo" legenda="Mostra quatro das oito aplicações; a soma conta as oito. À direita, quem depende de um dos dois passa a depender do outro."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Uma seta que fecha um círculo</text><text x="100" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">hoje</text><rect x="8" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="51.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="106" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="149.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Agência</text><rect x="50" y="136" width="100" height="38" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="160.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Análise</text><rect x="50" y="212" width="100" height="38" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="236.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Central</text><path d="M54 106L77.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M84 135L74.1 132.3L81.0 125.1Z" fill="#a9b7c6"/><path d="M146 106L122.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M116 135L119.0 125.1L125.9 132.3Z" fill="#a9b7c6"/><path d="M88 174L88.0 202.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M88 211L83.0 202.0L93.0 202.0Z" fill="#a9b7c6"/><text x="100" y="276" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">soma 18, ou 28%</text><text x="300" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">com a seta nova</text><rect x="208" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="251.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="306" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="349.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Agência</text><rect x="250" y="136" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="300.0" y="160.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Análise</text><rect x="250" y="212" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="300.0" y="236.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Central</text><path d="M254 106L277.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M284 135L274.1 132.3L281.0 125.1Z" fill="#a9b7c6"/><path d="M346 106L322.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M316 135L319.0 125.1L325.9 132.3Z" fill="#a9b7c6"/><path d="M288 174L288.0 202.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M288 211L283.0 202.0L293.0 202.0Z" fill="#a9b7c6"/><path d="M314 212L314.0 184.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M314 175L319.0 184.0L309.0 184.0Z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 176V210H314V176H288"/></circle><text x="300" y="276" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">soma 22, ou 34%</text></svg>
```

::: limite O que o número não sabe
Ele trata toda dependência como igual. A fila consultar o central uma vez por dia conta o mesmo que o portal chamar a análise a cada pedido. Também não distingue mudança de queda: uma mudança bem combinada não atinge ninguém. Use-o para comparar duas versões do mesmo desenho, e nunca para comparar empresas de tamanho diferente.
:::

## Quantas horas a segunda porta evita
Agora o palpite do fim da parte anterior. Cada aplicação funciona 99,9% do tempo, e as falhas são tratadas como independentes. Receber um pedido e levá-lo até o fim precisa de uma porta, da análise, do central e do cadastro.

| Desenho | Conta | Parado por ano |
|---|---|---|
| Só o portal | $1 - 0{,}999^4$ | 35,0 horas |
| Portal ou agência | $1 - 0{,}999^3 \times (1 - 0{,}001^2)$ | 26,3 horas |

A segunda porta evita 8,7 horas, perto de um quarto. O resto continua, porque as duas portas dão para o mesmo corredor. Nenhuma porta a mais baixaria de 26,3.

A conta ainda é otimista com a agência. Ela abre das 10h às 16h e recebe 7 ou 8 pedidos em um dia útil normal. Se o portal parar uma terça inteira, umas 40 pessoas podem ir ao balcão. Reserva tem **horário** e **capacidade**, e a palavra "sim" em uma matriz não mostra nenhum dos dois.

Se a equipe quer proteger a abertura de contas, o dinheiro rende mais no corredor. Guardar o pedido e continuar depois, quando a análise ou o central voltar, tira os três do caminho imediato. A pessoa sai com um número de pedido, e não com um "tente mais tarde".

## Seis pares, seis respostas
Com as quatro matrizes na parede, a equipe foi par por par. A última coluna é o veredito, e nenhum saiu da primeira matriz sozinha.

| Par | Função | Dados | Público | O que derruba os dois | Veredito |
|---|---|---|---|---|---|
| Portal e agência, ao receber | Igual | Mesmo tipo | Diferente | Análise, central, cadastro | Manter: serve a gente diferente; protege pouco |
| Verificação no portal e na análise | Igual | Só a análise grava | Igual | A mesma regra mal entendida | Desperdício: a regra muda duas vezes por ano em três lugares |
| Telefone no cadastro e no central | Igual | Iguais, e discordam | Igual | Nada em comum | Conflito de dado: resolver o dono |
| Telefone na planilha | Igual | Mais atual que os outros | Só Rosa | Rosa sair de férias | Sintoma: falta um caminho para corrigir |
| Cadastro e a cópia noturna dele | Igual | Igual, de ontem | Igual | O mesmo prédio | Proteção pela metade: tirar a cópia do prédio |
| Contratos e a pasta da agência com os mesmos papéis | Igual | Iguais | Diferente | Nada em comum | Proteção sem intenção: decidir se fica, por causa do dado pessoal |

Seis repetições. Uma é desperdício claro. Duas são problema de dado, e apagar sistema não as resolve. Uma protege por acaso. Uma protege menos do que se pensa. Uma é gente diferente.

A quarta linha ensina o contrário do que a planilha sugere. O registro mais certo do telefone estava no lugar mais frágil. Quem apagasse a planilha primeiro, por ser "sistema irregular", perderia a melhor versão do dado.

::: experimento Faça com três pares seus
Escolha três pares de sistemas que alguém chama de repetidos. Preencha as cinco colunas com quem usa cada um, e não com quem os mantém. Antes, escreva o veredito que você espera. Conte quantos mudaram e que coluna mudou cada um. Se nenhuma mudou nada, desconfie das respostas da coluna do público: é a mais fácil de inventar.
:::

# linhas
## Tirar um de cada vez pode dar em lugares diferentes
A primeira passada testou a ausência de cada aplicação, uma por uma. É a conferência certa, e ela tem um limite: responde pela ausência de **uma**. Duas aplicações podem ser dispensáveis separadamente e indispensáveis juntas.

::: definicao Obrigação coberta
Uma **obrigação** é um trio: capacidade, público e dado. "Receber pedido, de quem não usa o portal, gravando o pedido" é uma. Uma aplicação **cobre** a obrigação se consegue cumpri-la sozinha. Um conjunto de aplicações é **completo** se cobre todas as obrigações, e é **enxuto** se deixa de ser completo quando se tira qualquer uma.
:::

::: teorema A ordem decide o tamanho
Partindo de um conjunto completo, retire uma aplicação dispensável de cada vez, até não haver mais nenhuma. O processo termina sempre em um conjunto completo e enxuto. Mas o número de aplicações que sobra pode depender da ordem.
:::

::: demonstracao
Cada retirada mantém o conjunto completo, por definição de dispensável. O conjunto é finito, então o processo para. Quando para, ninguém é dispensável, e isso é ser enxuto.

Para a segunda parte, um exemplo resolve. Há quatro obrigações: 1, 2, 3 e 4. A aplicação X cobre as quatro. Y cobre 1 e 2. Z cobre 3 e 4. O conjunto com as três é completo. Quem retira X primeiro para com duas, Y e Z. Quem retira Y e depois Z para com uma só, X. As duas paradas são enxutas.
:::

Há um comentário a fazer antes de alguém declarar vitória de X. O conjunto de uma aplicação é o menor, e é o que cai inteiro quando ela cai. O de duas perde metade. O teorema fala de cobertura, e a escolha entre as duas paradas depende do que a próxima seção calcula.

A consequência prática é modesta e evita um erro comum. Duas equipes que aplicam a mesma regra e chegam a listas diferentes podem estar as duas certas. **A ordem em que se conversa é uma decisão, e precisa ter dono.** O teste da ausência deve ser refeito depois de cada retirada, com a matriz atualizada, e não uma vez no começo.

O formato da obrigação também importa. Se a equipe escreve só a capacidade, a agência parece dispensável. Com o público dentro do trio, ela não é. A matriz não mudou. Mudou o que se exigiu dela.

## O ponto que ninguém desenhou
A outra pergunta é o contrário: não o que sobra, e sim o que não pode faltar.

::: teorema Onde duas alternativas viram uma
Suponha que uma capacidade possa ser cumprida por vários caminhos, e que cada caminho precise de um conjunto de aplicações, contadas as indiretas. A falha de uma única aplicação derruba a capacidade se, e somente se, essa aplicação está em **todos** os caminhos. E o tempo parado da capacidade é no mínimo o da pior aplicação que está em todos.
:::

::: demonstracao
Se a aplicação $a$ está em todos os caminhos, a falha dela interrompe cada um, e a capacidade para. Se existe um caminho sem $a$, a falha só de $a$ deixa esse caminho inteiro, e a capacidade continua. Para a segunda parte: sempre que $a$ está parada, a capacidade está parada. Logo o tempo parado da capacidade inclui todo o tempo parado de $a$, seja qual for a relação entre as falhas.
:::

A segunda frase do teorema não usa independência. Ela vale no pior dia, que é quando as falhas andam juntas. Nas matrizes do Alameda, os caminhos do portal e da agência têm três aplicações em comum: análise, central e cadastro. Comprar uma terceira porta não mexe nesse número.

É parecido com o que se prova na [aula:fasec] sobre dados insubstituíveis, e a coincidência é útil. A mesma pergunta, "o que está em todas as alternativas?", encontra o dado que não pode se perder e o sistema que não pode cair. Faça-a uma vez para os dois.

## Quanto vale pagar por dois
Suponha que o serviço único de identidade exista e fique parado 0,3% do tempo, cerca de 26 horas por ano. Cada hora parada custa 4 mil reais em trabalho refeito e gente que desiste. Manter um segundo caminho custa 60 mil por ano. Vale?

Depende de um número que ninguém tem à mão: que fração das falhas atinge os dois. Chame-a de $\beta$. Se o segundo caminho tem a mesma chance de falhar, o tempo parado que sobra é aproximadamente

$$ 8760 \times \left[ \beta p + \left( (1-\beta)\, p \right)^2 \right] \qquad p = 0{,}003 $$

O primeiro termo é a falha em comum. O segundo é a coincidência de duas falhas separadas, e é minúsculo.

| Falhas em comum | Horas que sobram | Horas evitadas | Valor evitado | Contra 60 mil |
|---|---|---|---|---|
| Nenhuma | 0,1 | 26,2 | 105 mil | Vale |
| 20% | 5,3 | 21,0 | 84 mil | Vale |
| 40% | 10,5 | 15,7 | 63 mil | Vale por pouco |
| 50% | 13,2 | 13,1 | 52 mil | Não vale |
| 80% | 21,0 | 5,3 | 21 mil | Não vale |

A virada fica perto de 43%. Acima disso, o banco paga pela sensação de ter dois. Isso desloca a negociação com o fornecedor: em vez de "quanto custa a reserva?", pergunte "o que derruba as duas?". Mesmo prédio, mesma rede, mesma versão, mesma regra e mesma equipe de plantão são cinco respostas frequentes.

O limite que as falhas em comum impõem a cópias está demonstrado em [aula:papeldado]. A conta acima acrescenta o preço.

```svg alt="Reta que desce de 105 mil a zero conforme aumentam as falhas em comum e cruza o custo de 60 mil em 43%" legenda="À esquerda do ponto vermelho, a reserva evita mais do que custa. À direita, custa mais do que evita."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A segunda cópia deixa de se pagar</text><path d="M54 56V214H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M54.0 83.0 L62.1 86.3 L70.3 89.5 L78.5 92.8 L86.6 96.1 L94.8 99.3 L102.9 102.6 L111.0 105.9 L119.2 109.1 L127.4 112.4 L135.5 115.7 L143.7 118.9 L151.8 122.2 L159.9 125.5 L168.1 128.8 L176.2 132.0 L184.4 135.3 L192.5 138.6 L200.7 141.8 L208.8 145.1 L217.0 148.4 L225.2 151.7 L233.3 154.9 L241.4 158.2 L249.6 161.5 L257.8 164.8 L265.9 168.1 L274.1 171.3 L282.2 174.6 L290.4 177.9 L298.5 181.2 L306.6 184.5 L314.8 187.7 L322.9 191.0 L331.1 194.3 L339.2 197.6 L347.4 200.9 L355.6 204.1 L363.7 207.4 L371.8 210.7 L380.0 214.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M54 139.0H380" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M193.6 139.0V214" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><circle cx="193.6" cy="139.0" r="7" fill="#fb8b8b"/><text x="376" y="130.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">custo: 60 mil</text><text x="110" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">valor evitado</text><text x="46" y="219.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="46" y="144.0" font-size="15" text-anchor="end" fill="#a9b7c6">60</text><text x="46" y="69.0" font-size="15" text-anchor="end" fill="#a9b7c6">120</text><text x="54" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">0%</text><text x="193.5932" y="234" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">43%</text><text x="376" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">falhas que atingem os dois caminhos</text><text x="8" y="48" font-size="15" text-anchor="start" fill="#a9b7c6">mil reais</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54.0 83.0 L62.1 86.3 L70.3 89.5 L78.5 92.8 L86.6 96.1 L94.8 99.3 L102.9 102.6 L111.0 105.9 L119.2 109.1 L127.4 112.4 L135.5 115.7 L143.7 118.9 L151.8 122.2 L159.9 125.5 L168.1 128.8 L176.2 132.0 L184.4 135.3 L192.5 138.6 L200.7 141.8 L208.8 145.1 L217.0 148.4 L225.2 151.7 L233.3 154.9 L241.4 158.2 L249.6 161.5 L257.8 164.8 L265.9 168.1 L274.1 171.3 L282.2 174.6 L290.4 177.9 L298.5 181.2 L306.6 184.5 L314.8 187.7 L322.9 191.0 L331.1 194.3 L339.2 197.6 L347.4 200.9 L355.6 204.1 L363.7 207.4 L371.8 210.7 L380.0 214.0"/></circle></svg>
```

::: limite De onde sairia o $\beta$
Não invente um. Olhe os últimos incidentes do banco e pergunte, de cada um, se o segundo caminho teria sobrevivido. Com dez incidentes, a resposta terá uma margem enorme, e ainda assim será melhor do que "são independentes". O modelo ignora também que o segundo caminho precisa ser ligado por alguém, e que esse alguém pode estar dormindo.
:::

## O que os portfólios medidos mostram
Medir ligações entre aplicações de empresas reais é raro, porque os dados são trabalhosos e a empresa raramente deixa publicar. Estes são os estudos que lemos, com o que cada um permite dizer.

| Conjunto medido | O que acharam | O que lemos |
|---|---|---|
| 103 aplicações e 243 dependências, unidade de telecomunicações [@lagerstrom2014] | 35 aplicações presas umas às outras em círculo; propagação de 25%; 64% no caminho principal | Versão preliminar, em parte |
| 407 componentes de uma farmacêutica, 191 deles aplicações [@maccormack2015] | 132 aplicações em um só círculo; estar nele prevê mudança mais cara | Versão de trabalho, em parte |
| 273 aplicações de um banco de investimento [@mocker2009] | Só a complexidade das ligações se comporta como se supunha | Resumo |
| 249 gestores, um questionário [@beese2022] | Mais complexidade, menos eficiência e flexibilidade | Partes do texto |
| 54 sistemas nacionais de saúde do Brasil [@coelho2021] | Quatro lógicas de funcionamento; notificações repartidas em vários sistemas parecidos | Partes do texto |

O primeiro traz a imagem que vale guardar. As aplicações se dividiram em quatro grupos: 35 no **núcleo**, em que cada uma depende de todas as outras, direta ou indiretamente; 13 **compartilhadas**, que o núcleo usa; 18 **de controle**, que usam o núcleo; e 37 na **periferia**, com poucas ligações [@lagerstrom2014, p. 13 da versão preliminar]. São 66 no caminho principal, ou 64%.

```svg alt="Controle, com 18 aplicações, usa o núcleo, com 35, que usa as compartilhadas, com 13. Embaixo, 37 na periferia" legenda="Desenho da aula com os números do estudo. A seta quer dizer usa. No círculo vermelho, todas dependem de todas."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">103 aplicações, um caminho principal</text><rect x="8" y="76" width="88" height="84" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="52.0" y="123.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="52" y="108" font-size="26" text-anchor="middle" fill="#c084fc" font-weight="700">18</text><text x="52" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">controle</text><circle cx="184" cy="118" r="56" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="184" y="114" font-size="30" text-anchor="middle" fill="#fb8b8b" font-weight="700">35</text><text x="184" y="140" font-size="16" text-anchor="middle" fill="#e6edf3">núcleo</text><rect x="272" y="76" width="122" height="84" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="333.0" y="123.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="333" y="108" font-size="26" text-anchor="middle" fill="#34d399" font-weight="700">13</text><text x="333" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">compartilhadas</text><path d="M96 118L118.0 118.0" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M127 118L118.0 123.0L118.0 113.0Z" fill="#a9b7c6"/><path d="M240 118L262.0 118.0" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M271 118L262.0 123.0L262.0 113.0Z" fill="#a9b7c6"/><rect x="60" y="200" width="280" height="42" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">37 na periferia, com poucas ligações</text><text x="200" y="192" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">66 no caminho principal: 64%</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M60 168H340"/></circle></svg>
```

O segundo foi além de contar. A equipe perguntou aos responsáveis quanto tempo levariam para implantar, atualizar, trocar, desligar e integrar cada aplicação. Ficaram 77 com resposta utilizável. Com as características de cada aplicação, explicavam-se 18% da variação do custo. Somando o número de ligações **diretas**, 21%. Trocando-o pela informação de estar ou não no núcleo, 26%. Quando as duas entravam juntas, só a do núcleo contava [@maccormack2015, p. 18-19 do PDF].

Em uma frase: **a posição prevê melhor do que a quantidade de setas.** Nesta amostra, saber que a aplicação está no círculo informa mais sobre o custo de mudá-la do que contar as setas dela.

::: limite O tamanho dessa evidência
São estimativas de pessoas, e não custos medidos. É uma empresa, em um momento, e 58 das 77 aplicações da amostra estavam no núcleo. Uma explicação de 26% deixa três quartos sem explicar. Correlação não diz que tirar uma aplicação do núcleo baixaria o custo dela. Os próprios autores do estudo de telecomunicações escrevem que um conjunto de dados de uma unidade não chega e que faltam outros estudos [@lagerstrom2014, p. 15 da versão preliminar].
:::

## Repetição e ligação juntas: onde agir primeiro
Os dois eixos desta aula se cruzam. De um lado, a aplicação repete o que outra faz? Do outro, ela está no círculo, com muita coisa pendurada?

| | Fora do núcleo | Dentro do núcleo |
|---|---|---|
| **Repete outra** | Candidata boa ao fim: pouca gente depende | Perigo: todos citam a repetição, e tirar mexe em tudo |
| **É a única** | Deixe em paz, com um plano para o dia da falha | Prioridade de proteção, e não de corte |

A tabela é desta aula, montada com a definição de repetição e o resultado sobre o núcleo. Ela corrige um hábito: começar o programa de corte pela repetição mais falada, que pode estar na casa de cima à direita. O Alameda não tem círculo nenhum. O parente mais próximo é a análise, de que as duas portas dependem, e é nela que mora a regra de identidade repetida. A próxima seção mostra por que a ordem da mudança importa ali.

## A peça nova também entra na conta
A primeira passada escolheu um serviço único de identidade. A escolha continua boa, e as matrizes mostram o preço que ela esconde. São dois, e os dois cabem nas contas desta aula.

**O tempo parado.** O serviço entra no corredor, porque as duas portas passam a precisar dele. Com os mesmos 99,9% de cada peça, a conta muda.

| Desenho | Peças que toda porta usa | Parado por ano |
|---|---|---|
| Só o portal, como antes | 3 | 35,0 horas |
| Duas portas, como hoje | 3 | 26,3 horas |
| Duas portas e o serviço de identidade | 4 | 35,0 horas |

O serviço novo gasta, em tempo parado, tudo o que a segunda porta tinha poupado. Isso não derruba a decisão. Ela foi tomada para que a regra mude em um lugar, e não para ganhar disponibilidade. A equipe precisa saber que trocou uma coisa pela outra e decidir o que o portal faz nos minutos em que o serviço não responde: guardar o pedido e verificar depois é uma saída; aceitar sem verificar não é.

**A ordem das setas.** A decisão diz que portal, agência e análise passam a usar o serviço, e que no começo ele só repassa o pedido à análise. Lidas ao mesmo tempo, as duas frases fecham um círculo: a análise chama o serviço, que chama a análise. O teste da matriz pega isso antes do primeiro programa.

| Etapa | Quem chama quem | Soma dos alcances | Propagação |
|---|---|---|---|
| Hoje, com oito aplicações | As portas chamam a análise | 18 | 28,1% |
| 1. Com o serviço, são nove: as portas o chamam, e ele repassa à análise | Sem círculo | 24 | 29,6% |
| As duas coisas ao mesmo tempo | Serviço e análise em círculo | 25 | 30,9% |
| 2. A regra mora no serviço, e a análise o consulta | Sem círculo | 22 | 27,2% |

```svg alt="Três desenhos. Na etapa 1, a identidade chama a análise. Com as duas setas, forma-se um círculo. Na etapa 2, a análise chama a identidade" legenda="As portas também chamam a análise nas três; a seta foi omitida. O número é o custo de propagação das nove aplicações."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A ordem das setas decide</text><text x="68" y="54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">etapa 1</text><rect x="22" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="68.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">portas</text><rect x="12" y="126" width="112" height="36" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identidade</text><rect x="12" y="206" width="112" height="36" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">análise</text><path d="M68 100L68.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M68 125L63.0 116.0L73.0 116.0Z" fill="#a9b7c6"/><path d="M68 162L68.0 196.0" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M68 205L63.0 196.0L73.0 196.0Z" fill="#6aaeff"/><text x="68" y="268" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">29,6%</text><text x="200" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">as duas juntas</text><rect x="154" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">portas</text><rect x="144" y="126" width="112" height="36" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identidade</text><rect x="144" y="206" width="112" height="36" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">análise</text><path d="M200 100L200.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 125L195.0 116.0L205.0 116.0Z" fill="#a9b7c6"/><path d="M184 162L184.0 196.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M184 205L179.0 196.0L189.0 196.0Z" fill="#fb8b8b"/><path d="M216 206L216.0 172.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M216 163L221.0 172.0L211.0 172.0Z" fill="#fb8b8b"/><text x="200" y="268" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">30,9%</text><text x="332" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">etapa 2</text><rect x="286" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="332.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">portas</text><rect x="276" y="126" width="112" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identidade</text><rect x="276" y="206" width="112" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">análise</text><path d="M332 100L332.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M332 125L327.0 116.0L337.0 116.0Z" fill="#a9b7c6"/><path d="M332 206L332.0 172.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M332 163L337.0 172.0L327.0 172.0Z" fill="#34d399"/><text x="332" y="268" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">27,2%</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M176 164V204H208V164H176"/></circle></svg>
```

A regra prática sai da tabela: **a análise só passa a chamar o serviço no dia em que o serviço deixar de chamar a análise.** As duas ligações podem existir no plano, em datas diferentes. O número sobe na etapa 1 e cai abaixo do de hoje na etapa 2. Quem para no meio fica com o custo e sem o ganho, e esse meio-termo pode durar anos. Escreva a data da etapa 2 na mesma página da etapa 1.

Se as duas chamadas forem de operações diferentes, o círculo entre as aplicações pode não ser um círculo entre as operações. A matriz de aplicações é grossa demais para dizer. Ela aponta onde olhar mais de perto.

## Achar o círculo com lápis
Com oito aplicações, o olho acha um círculo. Com oitenta, não. Há um procedimento que não depende de programa.

1. Escolha uma aplicação. Anote todas as que ela alcança seguindo as setas.
2. Anote todas as que a alcançam, seguindo as setas ao contrário.
3. O que aparece nas duas listas está no círculo dela.
4. Tire esse grupo da folha e repita com uma das que sobraram.

::: teorema As duas listas acham o grupo inteiro
Chame de grupo de $a$ o conjunto das aplicações que $a$ alcança e que alcançam $a$, com ela mesma incluída. Duas aplicações quaisquer têm o mesmo grupo ou grupos sem nada em comum. Dentro de um grupo, todas dependem de todas, direta ou indiretamente.
:::

::: demonstracao
Se $b$ e $c$ estão no grupo de $a$, então $b$ alcança $a$ e $a$ alcança $c$. Juntando os dois caminhos, $b$ alcança $c$. Trocando os papéis, $c$ alcança $b$. Logo todas no grupo dependem de todas.

Agora suponha que os grupos de $a$ e de $d$ tenham uma aplicação $b$ em comum. Então $a$ alcança $b$, que alcança $d$, e o caminho de volta também existe. Portanto $d$ está no grupo de $a$. Tudo o que está no grupo de $d$ alcança $d$ e é alcançado por ela, e o mesmo raciocínio o põe no grupo de $a$. O argumento vale nos dois sentidos, e os grupos são iguais.
:::

A segunda frase do teorema permite apagar o grupo e continuar sem medo de ter de voltar a ele. A prova é um exercício conhecido sobre redes; a escrita é desta aula. É a mesma ideia que os estudos acima usam para separar o núcleo do resto.

## O círculo encolhe quando alguém decide encolhê-lo
Os estudos de portfólio fotografam um momento. Para ver um círculo ao longo do tempo, o melhor material que encontramos está um andar abaixo, nos arquivos de programas. Carliss Baldwin, Alan MacCormack e John Rusnak examinaram 1.286 versões de 17 programas. Em 67% delas havia um núcleo claro. Em média ele ocupava 16% dos arquivos, e o tamanho ia de 1% a 75% [@baldwin2014, p. 19 do manuscrito].

Na maioria dos programas, a proporção do núcleo ficou igual ou mudou devagar. Em quatro houve quedas bruscas. A mais bem documentada é a do navegador da Mozilla, em dezembro de 1998: o núcleo caiu de 680 arquivos, 29% do total, para 223, ou 15%. Foi uma reforma feita de propósito, com o objetivo declarado de tornar o programa mais fácil de mexer. Depois o programa mais que dobrou, e o núcleo quase não cresceu [@baldwin2014, p. 27 do manuscrito].

::: limite Arquivos não são aplicações
Uma equipe pode reorganizar os arquivos do próprio programa. Um portfólio tem donos, contratos e orçamentos diferentes, e soltar uma seta exige duas áreas de acordo. Os autores dizem que a amostra não representa o setor [@baldwin2014, p. 19 do manuscrito]. O caso mostra que o encolhimento é possível e que veio de decisão, e não do tempo. Não mostra que é barato, nem que melhorou o negócio.
:::

A unidade de telecomunicações, com 34% das aplicações no núcleo, está acima da média desses programas. A comparação é tentadora e fraca, porque as peças são outras. A pergunta útil é interna: o nosso círculo é maior ou menor do que no ano passado, e quem decidiu?

## A repetição permitida precisa estar escrita
Alexander Schneider desenvolveu, em dissertação de mestrado na Universidade Técnica de Munique, um método para reduzir repetição em uma indústria com mais de quatro mil aplicações [@schneider2011, p. 3]. Dois pontos dele costumam faltar nos programas de corte.

O primeiro: deve ser possível **deixar repetição de propósito** em certas áreas. Quando isso for decidido, a decisão precisa aparecer no desenho do futuro e ter justificativa [@schneider2011, p. 3]. Sem esse registro, a mesma dupla volta à lista de cortes todo ano, e todo ano alguém gasta uma tarde para explicar de novo.

O segundo: custo e benefício caem em lugares diferentes. Uma área pode perder a solução que lhe servia, e outra pode ganhar sem pagar nada. As duas coisas geram resistência [@schneider2011, p. 13]. Naquela empresa, as áreas tinham informática própria, e a decisão não podia vir de cima [@schneider2011, p. 3].

Uma ficha de meia página resolve a primeira parte. Esta foi preenchida para as duas portas do Alameda.

| Campo | Preenchido |
|---|---|
| O que se repete | Receber o pedido, no portal e na agência |
| Por que fica | Públicos diferentes; 15% dos pedidos vêm de quem usa o balcão |
| Contra que falha protege | Quase nenhuma: as duas dependem da análise, do central e do cadastro |
| O que precisa ser igual | A regra de identidade e o registro do pedido |
| O que pode ser diferente | A tela, a conversa, o horário |
| Quem responde | A chefia dos canais |
| Quando rever | Se a agência receber menos de 50 pedidos por mês durante um semestre, com uma visita ao balcão antes de decidir |

A terceira linha é a mais honesta da ficha. Ela impede que alguém use as duas portas como argumento de continuidade em uma reunião sobre risco.

## Uma linha a mais, e o sistema some da lista
A ficha acima registra a repetição que alguém decidiu manter. Existe outra maneira de um sistema repetido sobreviver: mexer na matriz antes que ela seja lida.

Uma arena esportiva fictícia vende lugares por três aplicações. A presidência anunciou que "o que estiver repetido será cortado", e na matriz de Vicente, o arquiteto principal, a linha **vender ingresso** tem três nomes.

| Capacidade | Sócios | Bilheteria | Camarotes |
|---|---|---|---|
| Vender ingresso | sim | sim | sim |

Dois dias depois, Jandira, diretora de camarotes, manda uma sugestão gentil: a linha está grosseira. Camarote não é ingresso, é relacionamento. Deveria haver uma linha "vender experiência". Com ela, o sistema de Jandira fica sozinho na própria linha, e fora da lista. Péricles, dos sócios, escreve no mesmo dia pedindo o contrário: uma linha mais larga, "atender o torcedor", em que o sistema dele cobre mais que todos.

Quem desenha as linhas decide quem está repetido. O efeito da divisão sobre o **dinheiro** está em [aula:mapacap]. Aqui ele aparece sobre a sobrevivência.

### Ela pode estar certa e interessada ao mesmo tempo
Jandira paga pelo sistema com a verba dela, montou a equipe e tem clientes que ligam de madrugada. Ela não inventou o argumento para enganar. O argumento apareceu porque era preciso um.

Michael Norton, Joseph Vandello e John Darley mostraram isso em seis experimentos sobre escolha de candidatos a emprego e a vagas de faculdade. As pessoas preferiam alguém por um motivo que não admitiam, e aumentavam o valor do critério em que essa pessoa era melhor. Pareciam imparciais aos outros **e a si mesmas** [@norton2004]. Lemos o resumo. Lá o motivo escondido era gênero ou raça, um assunto mais grave que um sistema de camarotes. O que emprestamos é o mecanismo: o critério escolhido depois do nome costuma servir ao nome. Descobrir o interesse de Jandira, porém, não refuta o que ela disse. Falta testar.

### Um teste só, para as três
Vicente responde com a definição que esta aula já deu. Uma linha se divide quando muda a **obrigação**: outro público sem alternativa, outro dado, outro resultado. E vale para todos, inclusive para o sistema de integração, que a própria arquitetura construiu e defende.

Ele senta com a equipe de Jandira e segue um camarote inteiro. Vender o lugar é igual às outras: escolher, pagar, receber a entrada. Só que a empresa compra a temporada e troca a cada jogo os nomes dos 14 convidados, com um contrato por trás. Esse dado não existe em nenhuma das outras duas.

| Capacidade | Sócios | Bilheteria | Camarotes |
|---|---|---|---|
| Vender o lugar | sim | sim | sim |
| Administrar convidados de um contrato | | | sim |

Jandira tinha metade da razão. A linha dela existe, com outro nome, e a venda continua repetida. A "atender o torcedor" de Péricles não passa: junta obrigações diferentes até que ninguém saiba o que se corta. E o teste cobrou da arquitetura também. O sistema de integração repetia, em uma das funções, algo que a bilheteria já fazia. Vicente pôs essa linha na lista com o próprio nome ao lado.

**O preço.** Jandira era a única diretora que pagava parte da arquitetura: duas das cinco pessoas da equipe saem do orçamento dela. No trimestre seguinte, uma saiu. Vicente sabia do risco. Teria sido confortável descobrir que "vender experiência" fazia sentido, e ele talvez nem notasse por que estava achando aquilo.

::: exercicio Divide ou não divide?
Na matriz de uma escola, "avisar a família" tem três sistemas: o da secretaria, o da enfermaria e o do transporte. A enfermaria pede uma linha própria, "cuidar da saúde". O transporte pede para juntar tudo em "comunicação". Aplique o teste da obrigação e escreva o que responde a cada um.
:::
::: solucao
Avisar que a criança passou mal exige um registro que os outros não têm e que nem todo mundo pode ler. Há uma obrigação diferente: linha própria, com nome de verbo, como "registrar atendimento de saúde". O envio do aviso continua repetido nos três. "Comunicação" não é uma capacidade que se possa testar, e fica de fora. Resposta à enfermaria: "você tem razão sobre o registro, e o envio segue na lista". Resposta ao transporte: "juntar esconderia o dado de saúde; que aviso seu não cabe na linha atual?".

**Correção, de 0 a 5.** Usa o mesmo teste nos dois pedidos (2). Separa a parte que é diferente da parte repetida (1). Responde ao argumento, e não ao interesse (1). Escreve a regra antes de decidir o próximo caso (1).
:::

**Um degrau acima.** Uma principal escreve a regra da linha **antes** de preencher a primeira casa e a mostra a quem será avaliado. Quando o pedido de mudança chega depois dos nomes, ele ainda é ouvido, e passa pela mesma régua. A presidência causou metade da cena: anunciou que contaria nomes repetidos, e as áreas foram mudar os nomes. Causou também a outra metade, ao deixar que uma área avaliada pagasse por quem avalia. A neutralidade de Vicente não deveria depender da coragem dele.

## Da matriz ao pacote de trabalho
A fase não termina na parede. Cada achado vira uma lacuna com responsável e prova, no mesmo formato da folha de dados da [aula:fasec].

| Hoje | Depois | Prova | Destino |
|---|---|---|---|
| Regra de identidade em três lugares | Um serviço, três usuários | Uma mudança de regra feita uma vez e vista nos três | Fase de oportunidades |
| Aviso por planilha | Aviso disparado pela ativação | Uma semana sem Rosa, com todos avisados | Fase de oportunidades |
| Telefone corrigido na planilha | Correção com caminho até o cadastro | Vinte correções sorteadas, achadas no cadastro | Equipe do cadastro |
| Cópia do cadastro no mesmo prédio | Cópia em outro lugar, testada | Uma volta completa a partir dela | Fase de tecnologia |
| Portal perde o pedido quando a análise para | Pedido guardado e retomado | Análise desligada por uma hora em teste | Fase de tecnologia |
| Ideia de o central consultar a análise | Recusada, com motivo escrito | Registro da decisão | Repositório |

A última linha é uma lacuna que não será preenchida. Escrevê-la evita que a ideia volte em seis meses com outro nome. O registro de decisão está em [aula:adr].

Uma coisa a matriz não resolve: quem ganha e quem paga. O serviço de identidade economiza trabalho do portal, da agência e da análise, e dá trabalho a uma equipe só. Se ninguém combinar quem a sustenta, em um ano os três voltam a ter a própria cópia. A conta de quem paga a saída está em [aula:racional].

# quebre
## O reserva recebeu o mesmo plano de voo e caiu do mesmo jeito
Em 28 de agosto de 2023, um feriado, o sistema que processa planos de voo no Reino Unido parou. A autoridade de aviação civil criou uma comissão independente, e o relatório final conta o que houve com clareza rara.

Havia um sistema principal e um secundário. Chegou o plano de um voo de Los Angeles a Paris. No arquivo, dois pontos de navegação muito distantes tinham a mesma sigla de três letras: um na Dakota do Norte e outro na França. O programa procurou o ponto de saída do espaço britânico, encontrou o errado e concluiu que o avião sairia antes de entrar. Diante do absurdo, fez o que fora programado para fazer: desligou-se, para não mandar dado corrompido aos controladores [@caa2024, p. 9].

O secundário percebeu e assumiu na hora. Recebeu o mesmo plano, fez a mesma busca, chegou ao mesmo absurdo e se desligou também. Entre a chegada do plano e a parada dos dois passaram-se cerca de 20 segundos [@caa2024, p. 10].

Restou a digitação manual. O sistema processava de 700 a 800 planos por hora em um dia cheio. As pessoas conseguiam perto de 60 [@caa2024, p. 11]. Mais de 700 mil passageiros foram afetados, e o custo total ficou provavelmente entre 75 e 100 milhões de libras [@caa2024, p. 4].

Passe o caso pelas colunas da nossa tabela de pares.

| Coluna | Principal e secundário | Automático e manual |
|---|---|---|
| Função | Igual | Igual |
| O que derruba os dois | O mesmo dado, o mesmo programa | Quase nada em comum |
| Capacidade | Igual | Menos de 10% |

O secundário protegia contra a quebra da máquina, e para isso servia. Não protegia contra um dado que o programa não sabia tratar. O caminho manual era proteção de verdade contra essa falha, e pequeno demais para o dia. E o relatório reconhece o que funcionou: nenhuma ocorrência de segurança foi registrada por causa do evento [@caa2024, p. 11]. O desligamento era a escolha segura. Faltou perguntar o que aconteceria **depois** dele.

```svg alt="Um plano de voo entra no sistema principal e no secundário, com o mesmo programa, e os dois param. Embaixo, a digitação manual segue com 60 planos por hora" legenda="Os dois de cima compartilham a entrada e o programa. O de baixo não compartilha quase nada e é pequeno."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O mesmo plano, duas vezes</text><rect x="8" y="92" width="92" height="56" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="54.0" y="125.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="54" y="116" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">plano</text><text x="54" y="136" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">de voo</text><rect x="150" y="50" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="216.0" y="77.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">principal</text><rect x="150" y="146" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="216.0" y="173.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">secundário</text><path d="M100 110L141.6 81.1" fill="none" stroke="#facc15" stroke-width="3"/><path d="M149 76L144.5 85.2L138.8 77.0Z" fill="#facc15"/><path d="M100 130L141.6 158.9" fill="none" stroke="#facc15" stroke-width="3"/><path d="M149 164L138.8 163.0L144.5 154.8Z" fill="#facc15"/><path d="M296 63l18 18M314 63l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="324" y="77" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">parou</text><path d="M296 159l18 18M314 159l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="324" y="173" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">parou</text><text x="216" y="125" font-size="15" text-anchor="middle" fill="#a9b7c6">mesmo programa</text><rect x="8" y="214" width="384" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="241.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="200" y="241" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">à mão: outro caminho, 60 em vez de 700 por hora</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 110L149 76"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 130L149 164"/></circle></svg>
```

A pergunta que fica para o seu banco: o seu segundo caminho recebe a mesma entrada, com o mesmo programa? Então ele é uma segunda máquina, e não uma segunda chance. Como a comunicação falhou naquele dia é outra história, contada em [aula:primeirahora].

## O conserto da cópia derrubou o original
Mais de sete meses antes, em janeiro, o sistema que avisa pilotos sobre riscos nos aeroportos dos Estados Unidos tinha parado. A nota oficial da agência diz que, segundo a revisão preliminar, prestadores de serviço apagaram arquivos sem intenção enquanto corrigiam a sincronização entre o banco de dados principal e o de reserva [@faa2023].

A nota é curta e preliminar, e não explica o mecanismo. O que ela afirma já serve de alerta. Manter duas cópias iguais exige um trabalho que uma cópia só não exige, e esse trabalho encosta nas duas ao mesmo tempo. Downer descreve o mesmo efeito na aviação: os mecanismos que administram a redundância são eles próprios peças críticas, já causaram desastres e não podem ser duplicados sem fim, porque alguém teria de administrar a duplicação [@downer2009, p. 7].

Na sua matriz, acrescente uma linha para o que fica **entre** as cópias: o sincronizador, o balanceador, a pessoa com acesso às duas. É uma aplicação. Costuma não ter dono.

## Três sistemas hidráulicos e um pedaço de metal
Downer conta o caso que melhor mostra a diferença entre número e independência. Em 1989, o motor da cauda de um DC-10 explodiu. O avião podia voar com os outros dois. Tinha também três sistemas hidráulicos, cada um capaz de mover os comandos. Os estilhaços cortaram os três [@downer2009, p. 2-3].

A conta de confiabilidade tratava três sistemas. O espaço físico tratava um lugar, por onde os três passavam. Em arquitetura de aplicações, o lugar por onde tudo passa costuma ser um serviço de autenticação, um certificado, uma equipe ou um contrato de nuvem.

## O serviço de identidade que todos usavam parou por 47 minutos
A decisão da primeira passada tem um precedente grande e bem contado. Em 14 de dezembro de 2020, os serviços do Google que pedem para entrar com uma conta ficaram fora do ar por 47 minutos. O correio, os documentos, a agenda e o painel da nuvem são produtos diferentes, com equipes diferentes. Todos perguntavam a um mesmo serviço quem era a pessoa [@google2020].

O serviço estava no meio de uma mudança, de um sistema de cotas antigo para um novo. Um pedaço do antigo ficou ligado e informava que o uso era **zero**. Depois de um prazo de tolerância, a automação olhou o zero e cortou o espaço. O banco de contas parou de gravar, as leituras ficaram velhas, e o serviço recusou os pedidos, porque foi feito para recusar dado velho [@google2020].

Três coisas do relato servem à matriz.

**A dependência escondida ficava embaixo.** Uma folha com produtos e contas mostraria a seta para a identidade. Não mostraria a seta da identidade para o controle de cotas. Pergunte à peça que todos usam de quem **ela** depende.

**A repetição provisória foi o gatilho.** Dois sistemas de cota conviviam durante a migração, e um deles mentia sem intenção. Repetição com data para acabar também precisa de ficha, com a pergunta: o que o antigo continua dizendo, e quem acredita?

**A trava protegia contra o que alguém já tinha imaginado.** Havia conferências para mudanças de cota exageradas. Nenhuma cobria o caso de um único serviço com uso informado como zero [@google2020].

| | Antes de juntar | Depois de juntar |
|---|---|---|
| Mudar a regra | Em cada produto | Em um lugar |
| Alcance de uma falha | Um produto | Todos os que perguntam quem é a pessoa |
| Investimento em proteger a peça | Repartido e pequeno | Concentrado, e só se alguém o fizer |

A tabela é leitura desta aula. O caso não prova que cada produto deveria ter a própria identidade; vários serviços de senha malcuidados também falham, e ninguém publica o relatório. Ele mostra o que o Alameda está comprando. Quem junta precisa gastar na peça única uma parte do que economizou nas outras três.

::: limite Quem conta
O relato é da própria empresa, e uma correção de quatro dias depois ampliou a lista do que foi afetado: a primeira versão dizia que as contas de serviço não tinham sido atingidas, e parte delas teve erros [@google2020].
:::

## A cópia existia para quase todos
Em setembro de 2025, um incêndio em um centro de dados em Daejeon, na Coreia do Sul, danificou 96 sistemas de governo. Um deles guardava os arquivos de trabalho de servidores públicos, que deviam usá-lo no lugar do próprio computador. A perda está contada em [aula:cortar]; aqui interessa o que sobrou. Segundo o ministério, a maioria dos sistemas tinha cópia em outro local. Aquele não tinha, porque a estrutura dele, de grande capacidade e baixo desempenho, não permitia cópia externa [@korea2025].

A mesma reportagem traz o alívio. Os documentos formais também passavam por outro sistema, o de aprovações, e poderiam ser recuperados dali quando ele voltasse [@korea2025]. A reportagem não o descreve como reserva. Era sobreposição parcial, a degenerescência da biologia, e protegia uma parte. O órgão que tinha mandado guardar tudo só no sistema perdido foi o mais atingido.

::: limite Uma fonte, dias depois
O relato é de um jornal, de 1º de outubro, dias depois do incêndio, com base em informações do governo. Não abrimos relatório técnico oficial.
:::

A lição incomoda quem racionaliza. "Todos os documentos em um só lugar" é um bom princípio até o dia em que o lugar acaba. Antes de proibir a segunda cópia, garanta que a primeira tenha uma.

## No Brasil: cinquenta e quatro sistemas e a razão de cada um
O levantamento da saúde brasileira mostra repetição com causa. Volte aos 54 sistemas. Os autores os dividiram pela lógica com que funcionam: 2 de cadastro, 14 de monitoramento de eventos, 26 de controle de programas ou repasses federais e 12 de apoio a serviços [@coelho2021, p. 10]. Chama a atenção deles a fragmentação das notificações: sistemas diferentes, com fluxos de dados parecidos, sob a mesma área do ministério [@coelho2021, p. 9].

De onde vieram? De equipes de tecnologia dentro dos departamentos. Uma cuidava de 13 sistemas, com 20 profissionais. Outra, de 25, com 29 [@coelho2021, p. 9]. O texto diz que elas foram criadas porque o departamento central não dava conta dos pedidos [@coelho2021, p. 2]. Quando os pesquisadores pediram a lista ao departamento central, a resposta foi que ele não acompanhava nem controlava esses sistemas [@coelho2021, p. 8].

Leia como arquitetura e a história muda de tom. Cada sistema repetido foi a solução mais rápida para uma necessidade real. O custo caiu em outro lugar: no posto de saúde, onde a mesma profissional alimenta dezenas de telas com dados redundantes, com retrabalho e risco de inconsistência [@coelho2021, p. 2]. **Quem decide criar o sistema não é quem digita duas vezes.**

O estudo não conclui que descentralizar é errado. Ele registra vantagens, como agilidade e proximidade do problema, ao lado dos riscos de duplicar e de perder padrão [@coelho2021, p. 11]. E aponta uma saída que aconteceu: o sistema da atenção básica integrou por completo 11 sistemas nacionais em uso nela [@coelho2021, p. 12]. Repare no recorte. Não foi "unificar a saúde". Foi unificar o que uma mesma equipe, em um mesmo posto, preenchia.

::: limite Quem conta, e até quando
Um dos autores ocupou cargo de chefia na área de tecnologia do ministério, e o artigo informa isso [@coelho2021, p. 4]. É uma vantagem de acesso e um ponto de vista. O retrato termina em 2018.
:::

## Vinte e cinco anos de duplicidade por escrito
A queixa é antiga. Tania Tait estudou, em tese de doutorado na Universidade Federal de Santa Catarina, em 2000, as empresas estaduais de informática. Oito empresas deram prioridade de 0 a 3 aos problemas no desenvolvimento de sistemas. A duplicidade de informações, causada por várias fontes de atualização, ficou em quarto lugar, com média 1,6. Antes dela vieram a manutenção excessiva de sistemas antigos, com 2,1, a falta de documentação, com 2,0, e os sistemas defasados, com 1,8 [@tait2000, p. 173-174]. Em um dos casos estudados de perto, os dados de um mesmo documento eram digitados em aplicações isoladas [@tait2000, p. 157].

Nove anos depois, Romero Guimarães, em dissertação na Universidade Federal de Pernambuco, descreveu o governo daquele estado. Fornecedores, pessoal, materiais e programas de governo já tinham cadastro central. Cidadão e órgão, não. Cada sistema tinha o próprio código para eles, e era impossível juntar informações entre sistemas [@guimaraes2009, p. 103-104].

Olhe o que tinha sido resolvido e o que não. Fornecedor, folha e material têm dinheiro, prestação de contas e uma secretaria com poder sobre todas as outras. Cidadão, não. A leitura é desta aula: **a repetição some primeiro onde alguém com autoridade precisa do total.** Se ninguém precisa do total de "pessoa", cada área continua com a sua. Só em 2023 uma lei federal fez de um número, o CPF, a chave única do cidadão nos serviços públicos; [aula:federar] conta o que ela manda.

## Juntar também tem um modo de falhar
Depois desses casos, vale defender a repetição de quem quer eliminá-la depressa, com três perguntas.

**A sobreposição estava absorvendo diferenças?** Dois sistemas com a "mesma" função podem atender regras que mudam por motivos diferentes. Juntos, cada mudança de um lado passa a precisar de aprovação do outro.

**O sistema único aguenta a fila dos dois?** Aguentar carga é a parte fácil de medir. A outra é a fila de pedidos de mudança.

**Quem perde o atalho?** A planilha de Rosa era o único lugar em que uma cliente conseguia corrigir o telefone no mesmo dia.

O questionário de Jannis Beese e colegas, com 249 gestores, dá um motivo para não desistir da arrumação. Nas organizações com pouca gestão da arquitetura, mais complexidade na organização vinha com mais complexidade na tecnologia. Naquelas em que a gestão era adequada, essa relação não aparecia [@beese2022]. São respostas de gestores sobre a própria casa, e metade delas veio de organizações com mais de 5 mil pessoas [@beese2022, p. 8-9]. Não prova que a gestão causa a diferença. Sugere que a complexidade do negócio não precisa virar, sozinha, complexidade de sistemas.

::: debate Uma organização deve ter um sistema só para cada capacidade?
**A favor.** Uma regra, um lugar para mudar, uma resposta. Cada cópia custa licença, gente e risco de discordar.

**Contra.** Um lugar só é também um lugar que cai. E a organização paga pela uniformidade com lentidão: quem tem uma necessidade diferente espera ou contorna.

**Quando cada lado acerta.** Para **regra** que precisa ser igual para todos, como identidade e prevenção à fraude, um lugar. Para **acesso**, mais de um, porque pessoas são diferentes. Para **dado**, um dono e cópias declaradas. Para **continuidade**, dois caminhos que não compartilhem o que mais falha. A pergunta "um ou dois?" não tem resposta para a aplicação inteira. Tem para cada uma dessas quatro partes.
:::

## O que não encontramos
Procuramos um estudo que seguisse um conjunto de aplicações antes e depois de um corte de repetidas e medisse o tempo parado, e não só o custo. Não encontramos, nesta busca. Também não achamos medição de propagação entre aplicações de um banco ou órgão público brasileiro. As buscas de tese brasileira sobre portfólio de aplicações também não trouxeram medição de repetição ou de ligações.

# agora
## Um roteiro de meia tarde para as quatro matrizes
1. Escolha uma jornada, e não a empresa. Escreva de cinco a oito capacidades que ela pede. (20 min)
2. Preencha capacidade por aplicação. Marque com interrogação a casa que tem uma fonte só. (40 min)
3. Escreva cinco dados da jornada e quem cria cada um. Circule os que têm dois criadores. (30 min)
4. Pergunte quem usa cada aplicação repetida e quem não teria outro caminho. (30 min)
5. Desenhe quem chama quem e siga as setas até o fim, a partir de cada porta. (30 min)
6. Escreva o veredito de cada par repetido e a falha contra a qual ele protege. (30 min)

Leve para a sala alguém que atende o público e alguém que mantém o sistema mais antigo. As duas pessoas conhecem as aplicações que a lista oficial esqueceu.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Desperdício, proteção ou engano?
Dê o veredito e diga o que falta perguntar. (a) Uma biblioteca tem dois catálogos: um na internet e um fichário de papel, atualizado toda semana. (b) Uma clínica grava o convênio da pessoa na recepção e de novo no faturamento, digitado por outra pessoa. (c) Uma cooperativa tem dois programas chamados "controle de estoque": um conta sacas no armazém e o outro conta sacas prometidas em contrato.
:::
::: solucao
(a) Pode ser proteção: o fichário funciona sem luz e sem rede. Falta saber se alguém o usa quando a rede cai e quem não usa a internet. (b) Desperdício e fonte de erro: mesma função, mesmo dado, mesmo público. Falta perguntar por que o faturamento não confia na recepção; a resposta pode ser um defeito a consertar antes de juntar. (c) Repetição aparente. Saca guardada e saca prometida são fatos diferentes. Juntar esconderia a pergunta mais importante, que é a diferença entre as duas. O conserto é o nome.
:::

::: exercicio 2. Leia as duas matrizes
Três aplicações de uma escola: Matrícula, Notas e Portal da família. Matrícula e Portal aparecem em "atualizar o contato da família". Na matriz de dados, Matrícula cria o contato, Portal também cria, e Notas lê do Portal. Uma família muda de telefone e avisa na secretaria. O que acontece quando a professora procura o número em Notas? Que linha das matrizes mostra isso?
:::
::: solucao
A secretaria altera em Matrícula. Notas lê do Portal, que ficou com o número antigo. A professora liga para o telefone errado, e nenhum sistema quebrou. A matriz de capacidades mostra só dois nomes na mesma linha. Quem explica é a de dados: dois criadores e um leitor preso a um deles. Tirar o Portal da linha não resolve se Notas continuar lendo dali. Primeiro se decide o dono do contato; depois, de onde cada um lê.
:::

::: exercicio 3. Onde está o círculo?
Seis aplicações. A chama B. B chama C. C chama A e D. E chama A. F não chama ninguém e ninguém a chama. Ache o círculo pelo procedimento das duas listas, calcule o custo de propagação e diga o que muda se C deixar de chamar A.
:::
::: solucao
De A se alcançam A, B, C e D. Alcançam A: A, B, C e E. Nas duas listas estão A, B e C: é o círculo. As contagens são A 4, B 4, C 4, D 1, E 5 e F 1, soma 19, e $19/36 \approx 53\%$. Sem a seta de C para A, ficam A 4, B 3, C 2, D 1, E 5 e F 1, soma 16, e $16/36 \approx 44\%$. O círculo some. Repare que A e E continuam alcançando o mesmo de antes: quebrar o círculo ajudou quem está no fim da corrente, e não quem está no começo.
:::

::: exercicio 4. A reserva de trinta mil
Um serviço de pagamento fica parado 0,5% do ano. A hora parada custa 2 mil reais. Um segundo caminho, tão bom quanto o primeiro, custa 30 mil por ano. Nos últimos dez incidentes, seis teriam derrubado os dois caminhos. Vale a pena? O que muda se a causa mais frequente, um certificado vencido que os dois usam, for resolvida e a parte comum cair para 25%?
:::
::: solucao
São $8760 \times 0{,}005 = 43{,}8$ horas por ano, ou 87,6 mil reais. Com $\beta = 0{,}6$, sobram 26,3 horas, e o segundo caminho evita perto de 35 mil. Contra 30 mil, passa raspando. Só que 6 em 10 é uma amostra minúscula: com $\beta = 0{,}7$, evitaria 26 mil, e não valeria. Com $\beta = 0{,}25$, evita 65 mil, e vale com folga.

A resposta boa nota a ordem. Consertar o certificado custa pouco, melhora o primeiro caminho sozinho e ainda faz o segundo valer mais. Primeiro a causa comum, depois a cópia. E a conta precisa ser refeita, porque sem o certificado o serviço para menos do que 0,5%.
:::

::: exercicio 5. Prove
Uma empresa tem $n$ aplicações e nenhum círculo. Mostre que alguma delas não depende de nenhuma outra. Depois mostre que, nesse caso, o custo de propagação é no máximo $\frac{n+1}{2n}$.
:::
::: solucao
Comece em qualquer aplicação e siga uma seta de saída, depois outra, e assim por diante. Se toda aplicação tivesse uma seta de saída, o passeio nunca terminaria. Como há $n$ aplicações, alguma se repetiria, e o trecho entre as duas visitas seria um círculo. Contradição. Logo alguma não depende de ninguém.

Para o limite, considere um par de aplicações diferentes. Sem círculo, no máximo uma alcança a outra. Há $n(n-1)/2$ pares, e cada um soma no máximo 1. Cada aplicação também conta a si mesma, o que dá mais $n$. O total é no máximo $n(n-1)/2 + n = n(n+1)/2$. Dividindo por $n^2$, sai $\frac{n+1}{2n}$.

Com $n = 8$, o limite é 56%. Um custo de propagação acima desse valor, portanto, **prova** que existe um círculo. O contrário não vale: abaixo dele pode haver círculo, como nos 34% da proposta recusada pelo Alameda.
:::

## Um caso de qualificação: a rede que tinha tudo em dobro
::: exercicio 6. Cinco papéis sobre a mesma rede
A Rede Jatobá é fictícia, e os números foram inventados. São doze postos de saúde e um hospital, que passaram a ter uma direção só. A visão aprovada diz: "a pessoa conta a sua história uma vez". A diretoria quer cortar um terço das 24 aplicações em um ano. Chegam cinco papéis.

1. **Matriz de capacidades:** três aplicações em "agendar consulta": a do hospital, a dos postos e um grupo de mensagens mantido por quatro postos da zona rural.
2. **Matriz de dados:** alergias são registradas no prontuário do hospital e no dos postos. Ninguém lê os dois.
3. **Dependências:** o custo de propagação é de 58%. A equipe de tecnologia afirma que "não existe círculo nenhum".
4. **Incidentes:** em doze meses, sete paradas da agenda do hospital. Em cinco, a dos postos também parou. As duas entram pelo mesmo serviço de senha.
5. **Uso:** o grupo de mensagens marca 6% das consultas da rede e 71% das consultas daqueles quatro postos.

A proposta da mesa: "unificar as três agendas na do hospital em seis meses; economia de duas aplicações e fim da redundância". Escreva o parecer em até duas páginas. Trate de: (1) o que os papéis permitem dizer; (2) que repetição é desperdício, proteção, conflito ou gente diferente; (3) a primeira mudança; (4) o que fazer com a meta de um terço; (5) a prova de que deu certo.
:::

::: solucao Leitura dos papéis
**O papel 3 se desmente.** Com 24 aplicações e nenhum círculo, o custo de propagação não passa de $25/48 \approx 52\%$, pelo exercício 6. Se é 58%, há círculo, ou a conta está errada, ou a lista de setas está. Qualquer das três respostas precisa vir antes de mexer na agenda.

**As duas agendas não se protegem.** Em cinco das sete paradas caíram juntas, e o serviço de senha explica por quê. Como reserva, a repetição vale pouco. Com sete casos, a proporção verdadeira pode ser bem diferente de 71%, e a causa comum apontada pesa mais do que o percentual.

**O grupo de mensagens é a única porta independente** entre as três, e é frágil: depende de quem o mantém e carrega dado de saúde em um lugar que ninguém controla. Os 6% da rede escondem os 71% daqueles postos.

**A visão não fala de agenda.** "Contar a história uma vez" fala das alergias. O papel 2 é o único que contraria a promessa, e pode machucar alguém. A proposta da mesa não o cita.
:::

::: solucao Duas respostas defensáveis
**Resposta A: o dado primeiro.** Começar pelas alergias: cada prontuário passa a mostrar o que o outro registrou, com origem e data, antes de qualquer fusão. As agendas ficam como estão por seis meses. O serviço de senha ganha uma segunda entrada. Ganha segurança para a pessoa e cumpre a visão. Perde a meta do ano e exige explicar por que nada foi desligado.

**Resposta B: uma agenda só, por etapas.** Juntar hospital e postos, que já caem juntos, e assim abrir mão de pouca proteção. Tratar o serviço de senha antes. Manter o grupo de mensagens até que os quatro postos tenham uma porta que funcione com a rede que existe lá, e tirar dele os dados de saúde desde já. Mostrar as alergias em paralelo, com uma solução simples. Ganha uma redução visível e uma regra de agenda só. Corre o risco de ocupar a equipe com a fusão e deixar o dado para depois.

As duas pedem que a direção troque "um terço das aplicações" por algo que a pessoa atendida perceba. As duas vão aos quatro postos antes de decidir. As duas refazem a conta do papel 3.
:::

::: solucao Critérios de correção
**Aprovação:** percebe que a repetição das agendas tem causa comum; separa os 6% dos 71%; põe as alergias acima da agenda; não desliga o grupo de mensagens sem substituto; dá uma prova que alguém possa conferir.

**Distinção:** usa o limite do exercício 6 para contestar o papel 3; diz que sete paradas são poucas para um percentual; trata o serviço de senha antes das duas agendas; protege o dado de saúde do grupo sem tirar o acesso das pessoas; propõe a frase nova da meta.

**Reprovação:** aceita "fim da redundância" como benefício; conta o grupo de mensagens como irregularidade a eliminar; soma aplicações desligadas como resultado; propõe um sistema único de saúde para tudo.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Entre os sistemas que uma organização chama de reserva, quantos teriam continuado de pé nos incidentes que ela já viveu?

**Método.** Escolha uma organização que guarde registros de incidentes por dois anos. Liste os pares declarados como principal e reserva. Para cada incidente do principal, duas pessoas leem o registro em separado e respondem se a causa também atingiria a reserva: sim, não ou não dá para saber. Meça a concordância antes de juntar. Compare o resultado com a palavra "redundante" nos documentos.

**Dado.** Registros de incidente, matriz de dependências e documentos de continuidade. Retire nomes de pessoas antes de analisar. Quem estava de plantão não é objeto do estudo.

**Ameaças à validade.** Incidentes em que a reserva funcionou talvez nem tenham sido registrados, o que faria as reservas parecerem piores. Os registros descrevem a causa que alguém aceitou escrever. E uma organização que deixa abrir os registros não é uma organização qualquer.

**O que mudaria a conclusão desta aula.** Se quase todas as reservas sobreviveram às causas registradas, a insistência em falhas comuns é exagerada para sistemas de empresa.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**Provado.** Quem corta uma aplicação dispensável por vez termina em um conjunto enxuto, e o tamanho dele pode depender da ordem. Uma aplicação que está em todos os caminhos põe um piso no tempo parado, qualquer que seja o número de portas. Custo de propagação acima de $\frac{n+1}{2n}$ prova que há um círculo.

**Medido, com limites.** Em uma unidade de telecomunicações, um terço das aplicações formava um círculo só. Em uma farmacêutica, estar no círculo dizia mais sobre o custo estimado de mudar do que o número de ligações diretas. Em um banco, de quatro tipos de complexidade, só o das ligações se comportou como se supunha. Cada estudo é de uma organização. Em 27 versões de um mesmo programa, as falhas coincidiram mais do que a independência previa.

**Contado por quem investigou.** Um reserva com o mesmo programa parou pela mesma entrada. Uma correção na sincronização entre original e cópia acabou apagando arquivos. Um serviço de identidade usado por todos os produtos parou, e todos pararam com ele. Vários sistemas nacionais nasceram porque o departamento central não atendia.

**Escolha desta aula.** Os quatro sentidos de "mesma"; incluir o público na obrigação; escrever a ficha da repetição permitida; exigir que a palavra redundância venha com o nome de uma falha.

## A discussão de fundo: ordem ou folga
Atrás da matriz há duas ideias sobre o que é uma organização bem desenhada.

Para a primeira, a repetição é um sintoma. Ela mostra que ninguém tinha a visão do todo, e o trabalho da arquitetura é devolver essa visão. A gestão de portfólio nasce daí, e a queixa de organizações que perderam de vista os próprios sistemas lhe dá razão [@simon2010].

Para a segunda, a folga é o que permite aprender e resistir. Um sistema em que cada peça é única está ajustado ao mundo de ontem. A biologia de Whitacre está desse lado, com partes parecidas que não são iguais [@whitacre2010]. A curva de Nohria e Gulati avisa que folga demais também atrapalha [@nohria1996].

As duas brigam menos quando se pergunta **de que nível** se fala. Regra repetida é quase sempre sintoma: ela vai divergir. Caminho repetido, com causas de falha diferentes, é folga útil. Dado repetido sem dono é um conflito esperando a data. Quem discute "redundância" sem dizer se fala de regra, de caminho ou de dado pode ter razão e estar respondendo a outra pessoa.

## Quem paga pela repetição, e quem paga pelo corte
A conta da repetição costuma cair sobre quem digita. No posto de saúde, no balcão, na secretaria da escola, alguém repete o mesmo telefone em três telas. Esse trabalho não aparece em nenhum orçamento de tecnologia.

A conta do corte cai sobre quem usava a porta menos usada. Quinze por cento dos pedidos, seis por cento das consultas: números assim parecem arredondamento e são pessoas que não têm o outro caminho. A matriz de público existe para que elas estejam na sala, ao menos por escrito.

Há uma terceira conta, menos visível. A pessoa que criou a planilha resolveu um problema que ninguém quis ver. Quando a arquitetura chega e a chama de irregular, ela aprende a esconder a próxima. Agradeça antes de substituir. Pergunte o que a planilha faz que o sistema não fazia. É a entrevista mais barata de toda a fase.

## Três perguntas abertas
::: aberto O que acontece com o tempo parado depois de um corte de repetidas?
**Por que está aberta:** não encontramos estudo que o tenha medido; os que lemos olham estrutura ou custo.
**Método:** acompanhar organizações que juntaram aplicações, com dois anos de registros antes e dois depois, e comparar com pares que não foram juntados no mesmo período.
**Ameaça:** juntam-se primeiro as aplicações mais problemáticas, e elas melhorariam de qualquer jeito.
**O que mudaria a conclusão:** se o tempo parado não subir, a cautela desta aula com caminhos repetidos perde força.
:::

::: aberto Tirar uma aplicação do círculo barateia a mudança dela?
**Por que está aberta:** o estudo da farmacêutica mostra uma associação em um momento, com custos estimados por quem mantém os sistemas [@maccormack2015]. Os autores do estudo de telecomunicações apontam outra falta: o método diz quem está no núcleo e não diz quais peças o mantêm unido [@lagerstrom2014, p. 16 da versão preliminar].
**Método:** medir horas reais de mudança em aplicações antes e depois de sair do círculo, e em outras que ficaram.
**Ameaça:** quem solta uma aplicação costuma reescrevê-la no mesmo projeto. A melhora pode vir da reescrita.
:::

::: aberto Quanto da repetição é diferença de público?
**Por que está aberta:** as medidas que lemos contam funções e ligações. Nenhuma registra quem ficaria sem caminho.
**Método:** em um conjunto de aplicações declaradas repetidas, entrevistar usuárias e usuários de cada uma e classificar os motivos para não usar a outra.
**Ética:** a pessoa pode temer que a resposta sirva para tirar o sistema dela. Diga para que serve a pesquisa e quem verá o quê. Não entregue à direção a lista de quem usa a aplicação menos usada.
:::

## O que faria esta aula mudar de conselho
Se estudos em várias organizações mostrassem que aplicações repetidas caem quase sempre em momentos diferentes, a exigência de nomear a falha seria um excesso de zelo. Se mostrassem que o círculo não prevê nada quando se controla o tamanho e a idade das aplicações, contar setas seria suficiente. E se a leitura automática de programas e chamadas passar a preencher as matrizes com erro pequeno, a tarde de entrevistas mudará de função: em vez de descobrir as ligações, servirá para perguntar o que nenhum rastro mostra, que é quem precisa e por quê.

## Leve isto para a segunda-feira
1. Escolha uma aplicação que alguém chama de reserva. Escreva o nome da falha contra a qual ela protege. Se ninguém souber, você achou uma pergunta.
2. Pegue um par "repetido" e preencha as cinco colunas. Comece pela do público.
3. Siga as setas a partir da porta mais usada até o fim. Anote o que aparece em todas as portas.
4. Procure a planilha que corrige um sistema. Agradeça a quem a mantém e pergunte o que falta no sistema.
5. Leia a próxima proposta que acrescenta uma ligação e pergunte se ela fecha um círculo.

**Quando não usar.** Com três aplicações e uma equipe, desenhe em um guardanapo e siga em frente. Durante um incidente, a matriz não ajuda se já não estava pronta. E se o destino do sistema já foi decidido por contrato, use a hora para planejar a saída com cuidado, que é o assunto de [aula:racional].

As aplicações estão ligadas às capacidades e aos dados. Falta escolher onde e com que elas vão rodar. O requisito que saiu daqui, guardar o pedido e continuar quando o corredor voltar, é o começo da conversa em [aula:fased].
