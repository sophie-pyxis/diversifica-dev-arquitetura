# ideia
## O padrão original promete menos do que a fama dele
Gregor Hohpe e Bobby Woolf descreveram o modelo canônico em 2003, em um catálogo de padrões de mensagens. A pergunta deles é modesta: como diminuir as dependências entre aplicações que usam formatos diferentes? A resposta é um modelo **independente de qualquer aplicação**, usado nas mensagens que elas trocam [@hohpewoolf2003, p. 355-356].

Repare no que o texto não diz. Ele fala de "várias aplicações" que vão trabalhar juntas, e não da empresa inteira. Fala de mensagens, e não de bancos de dados. E avisa que, com poucas aplicações, o padrão pode complicar mais do que ajuda [@hohpewoolf2003, p. 356]. O capítulo avisa ainda que o modelo só precisa cobrir a parte dos dados que entra nas mensagens, e que quase toda empresa já fracassou ao menos uma vez com um modelo de dados corporativo [@hohpewoolf2003, p. 358]. A ambição de um modelo único para tudo veio de outro lugar.

No mesmo ano, Martin Fowler descreveu esse outro lugar. Em quase toda grande empresa ele encontrava um grupo encarregado de um modelo conceitual da companhia inteira. A observação dele: um modelo assim é muito grande, ou muito abstrato, ou as duas coisas, e nos dois casos pouca gente o entende. Quando a integração passa a ser por mensagens, dá para ter **vários** modelos canônicos, que podem se sobrepor e que cobrem só o que se comunica [@fowler2003].

::: definicao Modelo canônico de troca
Um conjunto de tipos de mensagem, com significado escrito, que serve de ponto de passagem entre os modelos de dois ou mais sistemas em **um assunto**. Ninguém é obrigado a usá-lo por dentro. Ele tem dono e versão.
:::

A definição é da aula. Ela junta as duas fontes e acrescenta o dono e a versão, que as próximas partes justificam.

## Quatro coisas diferentes atendem por esse nome
Muita discussão sobre modelo canônico é entre pessoas que falam de objetos diferentes. Antes de concordar ou discordar, descubra de qual delas se trata.

| O que está na mesa | Onde vive | O que obriga | Onde o curso trata |
|---|---|---|---|
| Formato comum de mensagem | Entre os sistemas | Traduzir na borda | Esta aula |
| Modelo de dados da empresa | Em um documento | Pensar igual | Aqui, em "Quebre de propósito" |
| Tabelas divididas por todos | Em um banco só | Gravar no mesmo lugar | [aula:bancocomum] |
| Glossário de termos | Em uma página | Falar igual | [aula:glossario] |

O primeiro é barato de abandonar: apague a tradução e o sistema continua funcionando. O terceiro é caro, porque o dado mora ali. Uma decisão boa sobre o primeiro vira uma decisão ruim quando alguém a executa como se fosse o terceiro.

A camada que protege cada sistema da língua dos outros é assunto de [aula:acl]. Por que a mesma palavra tem sentidos legítimos diferentes está em [aula:linguagem], e a escolha entre conformar-se e traduzir, em [aula:mapa].

Dentro do desenho guiado pelo domínio há ainda dois parentes próximos. No **núcleo compartilhado**, duas equipes dividem um pedaço do modelo e do próprio código, pequeno e só alterado em conjunto [@evans2015, p. 31]. Na **linguagem publicada**, elas não dividem código nenhum: traduzem de e para uma língua documentada, e muitos setores a adotam na forma de padrões de troca [@evans2015, p. 36]. O modelo canônico de troca é o segundo caso. Quando alguém o distribui como biblioteca que todos importam, ele escorrega para o primeiro sem que ninguém tenha decidido. Doze sistemas passam a depender da mesma versão do mesmo arquivo, e a independência que a mensagem dava vai embora.

## A área de bancos de dados quis unir tudo, e depois recuou
A ideia de um esquema só é mais velha que as mensagens. Em 1986, Carlo Batini, Maurizio Lenzerini e Shamkant Navathe compararam os métodos que existiam para juntar vários esquemas em um **esquema global e unificado**. O ponto de partida deles era um princípio da área: um banco de dados permite uma representação única e sem repetição de tudo o que uma organização administra [@batini1986].

Quatro anos depois, Amit Sheth e James Larson trabalharam com outra hipótese. Eles estudaram bancos federados: sistemas que cooperam e continuam **autônomos** e possivelmente diferentes entre si [@sheth1990]. A mudança de palavra é a mudança de projeto. No primeiro texto, a diferença entre os esquemas é o problema a eliminar. No segundo, ela é uma condição permanente, e o trabalho é fazer a cooperação caber nela.

Em 2004, Arnon Rosenthal, Len Seligman e Scott Renner olharam para o conjunto e reclamaram de outra coisa. Quase toda a pesquisa publicada ajudava a descobrir correspondências entre sistemas **já prontos**. Eles defenderam atuar antes, orientando as escolhas de significado dos sistemas novos [@rosenthal2004]. É a metade boa da ideia canônica: combinar cedo custa menos do que traduzir para sempre. O risco é combinar cedo demais, sobre conversas que ainda não existem.

## Dois problemas viajam juntos, e só um tem solução automática
Um desses autores já tinha separado, em 2001, as duas coisas que precisam acontecer para um sistema entender o dado de outro. Scott Renner escrevia sobre o Departamento de Defesa dos Estados Unidos, e a separação serve para o aeroporto sem mudar uma vírgula.

O primeiro passo é o **encontro de significado**: as duas pessoas precisam estar falando da mesma coisa do mundo. O segundo é lidar com a **diferença de representação**: nome, estrutura, unidade. Milhas e quilômetros são diferença de representação, e um programa resolve. "Chegada" é falta de encontro de significado, e nenhum programa resolve, porque a solução acontece na cabeça de quem conversa [@renner2001, p. 1-2].

Renner vai além, e a frase incomoda quem gosta de documento. O que conta é o **conhecimento** comum, e não a documentação comum. Duas pessoas podem aprovar a mesma definição, "aeronave é um veículo que se move pelo ar", e uma delas estar pensando em balões [@renner2001, p. 2]. A definição escrita ajuda. Ela não é necessária nem suficiente.

Isso muda o que se espera de um formato comum. Ele elimina muito trabalho de representação. Sobre o significado, ele só oferece uma ocasião: a reunião em que alguém pergunta "chegada de quê?".

## O formato tem três andares, e a briga costuma ser no andar errado
Padrões que duram separam o que se quer dizer do jeito de escrever. Três exemplos, de áreas que não se copiaram:

| Andar | ISO 20022, mensagens financeiras | EN 16931, fatura europeia | Saúde no Brasil |
|---|---|---|---|
| O que existe e o que significa | Conceitos e processos de negócio | Modelo semântico, com termos numerados | Modelo de informação |
| Como se organiza | Mensagens lógicas, com componentes | Ligação de cada termo a uma sintaxe | (junto com o de cima) |
| Como se escreve | Sintaxe, como XML | Duas sintaxes aceitas | Modelo computacional |

Fontes: o relatório do Banco Central do Brasil sobre o padrão ISO [@bcb2017, p. 8], a página da Comissão Europeia [@ceen16931] e o artigo 232 da norma do Ministério da Saúde, na redação de 2020 [@ms2020].

O caso europeu mostra a vantagem com clareza. O termo BT-27 é o nome do vendedor, com uma definição em uma frase e a regra de que aparece exatamente uma vez. Ele é escrito de um modo em uma sintaxe e de outro modo na outra. Quem lê qualquer uma das duas deve entender a **mesma** definição [@ceen16931].

```svg alt="Três andares ligados por setas: o significado, com a frase o avião toca a pista; a organização, com a regra de um pouso ou nenhum; e a escrita, em JSON" legenda="Leia de cima para baixo. O andar de cima é decidido por gente que conhece o voo. O de baixo pode ter várias versões sem mudar os outros dois."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="14" y="14" width="372" height="66" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="28" y="41" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">O que significa</text><text x="28" y="65" font-size="15" text-anchor="start" fill="#e6edf3">pouso: o avião toca a pista</text><path d="M200 80V94" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 99l-6 -9h12z" fill="#a9b7c6"/><rect x="14" y="100" width="372" height="66" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="28" y="127" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Como se organiza</text><text x="28" y="151" font-size="15" text-anchor="start" fill="#e6edf3">voo tem um pouso, ou nenhum</text><path d="M200 166V180" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 185l-6 -9h12z" fill="#a9b7c6"/><rect x="14" y="186" width="372" height="66" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="213" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Como se escreve</text><text x="28" y="237" font-size="15" text-anchor="start" fill="#e6edf3">{"pouso": "14:10-03:00"}</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M372 40V220"/></circle></svg>
```

Quando duas equipes discutem se o campo se chama `at_gate` ou `noPortao`, estão no andar de baixo, e um programa resolve a diferença. Quando discutem se o avião "chegou", estão no de cima. Pergunte em que andar está a conversa antes de marcar a segunda reunião.

::: limite O que esta aula leu
De Hohpe e Woolf, lemos no livro o capítulo do padrão. As normas ISO 20022 e EN 16931 são pagas, e as descrevemos pelo que o Banco Central e a Comissão Europeia publicam. Dos artigos de 1986, 1990 e 2004, lemos o resumo.
:::

# imagine
## O rádio acerta no tamanho, e o aeroporto de verdade já tropeçou em "chegada"
**Onde acerta.** O vocabulário do rádio cuida de um assunto, e fora dele cada pessoa fala como quiser. É o alcance que esta aula defende para um formato comum.

**Onde engana.** No rádio, quem fala e quem ouve passou por treinamento. Um programa que recebe uma mensagem não pede para repetir. Ele aceita um número plausível e age.

**O que esconde.** A analogia sugere que o combinado já veio pronto. Alguém teve de descobrir que uma palavra carregava dois fatos. E isso aconteceu mesmo.

O manual europeu de decisão colaborativa em aeroportos, publicado pela Eurocontrol, traz uma lista de siglas que parece escrita para o voo SC 210. O **ALDT**, hora real de pouso, equivale ao que o controle de tráfego chama de ATA, *actual time of arrival*. O **AIBT**, hora real em que o avião para na posição, equivale ao que a companhia aérea e o atendimento em solo chamam de... ATA [@eurocontrol2017, p. XI-XII]. A mesma sigla, no mesmo aeroporto, para dois instantes.

A solução deles foi a de Olívia: aposentar a palavra dividida e dar um nome a cada fato. Na lista de 16 marcos do voo, pouso é o sexto e parada na posição é o sétimo [@eurocontrol2017, p. 3-17]. O manual diz por que se deu ao trabalho: sem isso, os parceiros tomam decisões que se chocam, porque recebem informação "com significado divergente" [@eurocontrol2017, p. 1-1].

```svg alt="Linha do tempo de um voo com o pouso às 14h10 e a parada no portão às 14h28; o controle e a companhia chamam os dois instantes de ATA, e os nomes novos são ALDT e AIBT" legenda="Em cima, a mesma sigla para dois fatos. Embaixo, um nome para cada um. Siglas do manual da Eurocontrol; horários da aula."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Uma sigla, dois instantes</text><path d="M30 130H370" stroke="#94a3b8" stroke-width="3"/><circle cx="80" cy="130" r="9" fill="#6aaeff"/><circle cx="310" cy="130" r="9" fill="#34d399"/><text x="80" y="162" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">14h10</text><text x="310" y="162" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">14h28</text><text x="80" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">pouso</text><text x="310" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">no portão</text><rect x="24" y="48" width="126" height="46" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="240" y="48" width="140" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="87" y="67" font-size="15" text-anchor="middle" fill="#a9b7c6">controle diz</text><text x="87" y="87" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“ATA”</text><text x="310" y="67" font-size="15" text-anchor="middle" fill="#a9b7c6">companhia diz</text><text x="310" y="87" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“ATA”</text><path d="M80 94V119M310 94V119" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="80" y="216" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">ALDT</text><text x="310" y="216" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">AIBT</text><text x="195" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">nomes novos</text><text x="195" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b">18 min</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 130H310"/></circle></svg>
```

Há um detalhe que agrada a quem teme o modelo gigante. O mesmo manual afirma que não existe um padrão técnico da decisão colaborativa. O que ele exige é um mínimo: acordo entre todos os envolvidos sobre o formato e as convenções das mensagens trocadas [@eurocontrol2017, p. 7-8]. Os sistemas de cada parceiro continuam diferentes, com filtros e conversores na borda [@eurocontrol2017, p. 3-6].

# preveja
## Quem só fala e quem só ouve mudam a conta
A conta de 132 contra 24 supõe que todos enviam a todos. A aula [aula:soa] já mostrou que é preciso contar só os pares que se usam. Falta um ajuste, que vale para quase todo aeroporto, loja ou banco: em geral um sistema **produz** o fato e os outros o consomem.

Chame de $e$ o número de sistemas que enviam aquele assunto, de $r$ o número dos que recebem e de $m$ os pares em uso, com $m \le e \cdot r$. As traduções diretas são $m$. Com formato comum, são $e + r$: uma por remetente e uma por destinatário.

::: teorema Um remetente só dispensa o formato neutro
Se $e = 1$, o formato comum nunca reduz o número de traduções.
:::

::: demonstracao
Com um remetente, $m \le 1 \cdot r = r$. As traduções com formato comum são $1 + r$, e $1 + r > r \ge m$. Logo há sempre pelo menos uma a mais.
:::

A pista é a única que informa o pouso. Para esse campo sozinho, um formato neutro acrescentaria uma tradução e não tiraria nenhuma. O que os outros onze precisam é que a **pista** publique o pouso em um formato estável, com definição e aviso de mudança. É a linguagem publicada por quem é dono do fato, e o assunto volta em [aula:contrato].

O teorema conta as traduções de hoje. Hohpe e Woolf lembram um ganho que ele não vê: a troca futura de um sistema fica bem mais barata quando os outros falam com o formato comum, e não com ele [@hohpewoolf2003, p. 357]. Suponha que o sistema da pista seja substituído. Com onze traduções diretas a partir do formato interno dele, refazem-se onze. Com um formato que não é o interno, refaz-se uma. O contrato estável publicado pela pista dá o mesmo abrigo, desde que **não** seja uma cópia das tabelas dela.

O formato neutro ganha quando há vários remetentes do mesmo assunto: três sistemas de companhias aéreas que informam o portão, dois de bagagem, o plano de voo. Com $e = 4$ e $r = 9$, são até 36 traduções diretas contra 13.

Em alguns setores, os dois lados são enormes. Os planos de saúde brasileiros são obrigados a usar um padrão de troca com quem atende, o TISS. A tese de Rigoleta Dias conta cerca de 1.500 operadoras e 200 mil prestadores de serviço [@dias2011]. O número máximo de pares chega a 300 milhões. Com o formato comum, são umas 200 mil ligações com ele. Ninguém discute se compensa. A tese discute outra coisa, que é como fazer o padrão **evoluir**, e propõe separar um modelo de referência genérico e estável dos conceitos que mudam [@dias2011]. É a mesma separação entre andares que vimos em "A ideia".

::: exemplo A pergunta que poupa um projeto
Antes de propor um modelo canônico, desenhe uma tabela com os fatos nas linhas e os sistemas nas colunas. Marque **E** em quem envia e **R** em quem recebe. Se cada linha tem um E só, você precisa de bons donos e bons contratos. Se muitas linhas têm vários E, precisa de um formato neutro para elas.
:::

## O que é comum a todos encolhe depressa
O segundo palpite que falha é este: "somos do mesmo ramo, quase tudo será comum". Um modelo simples mostra por que não. Suponha que cada sistema use um campo qualquer com chance $p$, sem relação com os outros. A chance de o campo ser usado por **todos** os $n$ é $p^n$.

| Sistemas | $p = 0{,}8$ | $p = 0{,}95$ |
|---|---|---|
| 2 | 64% | 90% |
| 5 | 33% | 77% |
| 12 | 7% | 54% |

Mesmo com campos muito populares, a parte comum a doze sistemas é pequena. A suposição de independência é falsa na prática, porque sistemas parecidos usam campos parecidos. Ela serve para mostrar a direção, e a direção foi medida.

Xin Song e três colegas compararam os relatórios de 2020 de empresas chinesas de capital aberto, escritos em XBRL, um formato mundial de demonstrações financeiras. A pergunta: que parte dos elementos duas ou mais empresas têm em comum? Com duas empresas de setores diferentes, perto de metade. Conforme entram mais empresas, o número cai, e com 112 fica abaixo de 0,2 [@song2022].

O mesmo estudo olhou para o lado do padrão. Dos 225 elementos de valor monetário das demonstrações principais, cerca de 44% eram muito usados, 36% eram pouco usados e quase 19% não apareciam em empresa nenhuma. Ao mesmo tempo, as empresas informavam coisas que o padrão não previa, como metais preciosos [@song2022]. O formato tinha campos demais **e** de menos.

::: limite Como ler esse estudo
A amostra é grande, com 3.699 empresas no estudo de uso. O texto dá faixas diferentes para o resultado dentro de um mesmo setor: 0,25 a 0,40 nos gráficos descritos e "em torno de 0,19" na conclusão. Use a direção do achado, e não a segunda casa decimal. E demonstração contábil não é mensagem de operação: ali se quer comparar empresas, e não só trocar dados.
:::

## Três palpites para conferir antes da reunião
**"O nome é igual, então o dado é igual."** O aeroporto e a Eurocontrol respondem por esta aula. A versão medida desse erro, em pessoas, está em [aula:linguagem].

**"Campo opcional não custa nada."** Cada campo opcional é uma pergunta que alguém vai responder depois, sozinho e no meio de um plantão. A conta está em "Linha a linha".

**"Se existe padrão do setor, a integração está pronta."** Os padrões do setor trazem opções, e cada um escolhe as suas. Em saúde, pagamentos e faturas isso foi medido ou auditado, e os três casos estão em "Quebre de propósito".

# rodar
## Existe um tamanho bom de grupo, e ele não é o maior
Olívia cortou o modelo do aeroporto de 60 campos para sete. Quanto se deve cortar? Renner propôs um raciocínio que dá para transformar em conta. Um grupo que combina definições fica mais valioso quando cresce. O custo de manter o acordo também cresce, e a partir de certo ponto cresce **mais depressa** que o valor. Ele admite não ter fórmula para o ponto ótimo e oferece uma regra de bolso: todos no grupo deveriam entender todas as definições. Quando isso parecer difícil demais, divida [@renner2001, p. 5].

O programa monta uma versão mínima dessa ideia. São 12 sistemas, divididos em grupos de mesmo tamanho. Três custos, em dias de trabalho, com números inventados para a aula:

- cada sistema escreve duas traduções, a 5 dias cada;
- dentro de um grupo, cada par precisa se entender sobre as definições, a 2 dias por par;
- entre dois grupos, alguém mantém uma ponte onde os assuntos se tocam, a 8 dias.

```python rodar
SISTEMAS = 12
TRADUCAO = 5
REUNIAO = 2
PONTE = 8


def pares(n):
    return n * (n - 1) // 2


def custo(tamanho):
    grupos = SISTEMAS // tamanho
    traduz = SISTEMAS * 2 * TRADUCAO
    combina = grupos * pares(tamanho) * REUNIAO
    liga = pares(grupos) * PONTE
    return traduz, combina, liga


for tamanho in (2, 3, 4, 6, 12):
    traduz, combina, liga = custo(tamanho)
    total = traduz + combina + liga
    print(f"grupos de {tamanho:2}:", end=" ")
    print(f"{traduz} + {combina:3} + {liga:3} = {total}")
```

Um grupo de doze custa o mesmo que seis grupos de dois: 252 dias. No primeiro, o dinheiro vai para reunião. No segundo, vai para ponte. O melhor fica no meio, com três grupos de quatro. E todos ganham do caminho direto, que com 3 dias por tradução custaria 396.

```svg alt="Barras empilhadas para grupos de 2, 3, 4, 6 e 12 sistemas, com totais de 252, 192, 180, 188 e 252 dias; o menor total é o de grupos de 4" legenda="Cada barra soma três custos. O cinza é igual em todas. O amarelo cresce com o grupo, e o roxo cresce com o número de grupos. Números inventados."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Dias de trabalho, por tamanho do grupo</text><rect x="30" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="30" y="150.2" width="46" height="7.4" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="30" y="75.8" width="46" height="74.4" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="53" y="68.75999999999999" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">252</text><text x="53" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">2</text><rect x="104" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="104" y="142.7" width="46" height="14.9" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="104" y="113.0" width="46" height="29.8" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="127" y="105.96000000000001" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">192</text><text x="127" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">3</text><rect x="178" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="178" y="135.3" width="46" height="22.3" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="178" y="120.4" width="46" height="14.9" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="201" y="113.4" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">180</text><text x="201" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">4</text><rect x="252" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="252" y="120.4" width="46" height="37.2" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="252" y="115.4" width="46" height="5.0" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="275" y="108.44" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">188</text><text x="275" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">6</text><rect x="326" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="326" y="75.8" width="46" height="81.8" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="349" y="68.75999999999999" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">252</text><text x="349" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">12</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">sistemas em cada grupo</text><rect x="14" y="288" width="14" height="14" fill="#475569" stroke="#94a3b8"/><text x="34" y="301" font-size="15" text-anchor="start" fill="#e6edf3">traduzir</text><rect x="150" y="288" width="14" height="14" fill="#facc15" stroke="#94a3b8"/><text x="170" y="301" font-size="15" text-anchor="start" fill="#e6edf3">reunir</text><rect x="268" y="288" width="14" height="14" fill="#c084fc" stroke="#94a3b8"/><text x="288" y="301" font-size="15" text-anchor="start" fill="#e6edf3">fazer ponte</text></svg>
```

::: limite O que esse modelo diz e o que ele não diz
Ele não diz que quatro é o número certo. Baixe o custo da reunião de 2 para 1 dia, e o melhor passa a ser dois grupos de seis. Baixe a ponte de 8 para 2, e passam a ganhar quatro grupos de três. O que se sustenta é a **forma**: quando o acordo custa por par e a separação custa por ponte, os dois extremos são caros. O modelo também supõe que qualquer divisão é possível. Na vida real, a fronteira segue o assunto, e não a aritmética.
:::

Os defensores do modelo único costumam apresentar só o custo da tradução. Os críticos, só o da reunião. Uma conversa honesta põe os três números na mesma folha.

## Quem muda o formato marca a agenda dos outros
O formato comum tem um custo que as traduções diretas não têm: ele **sincroniza**. Se a pista muda algo que só a limpeza usa, a mudança direta envolve duas equipes. Se o campo está no formato comum e a mudança quebra a leitura antiga, envolve doze.

Conte com números inventados. Cada um dos 12 sistemas pede 1,5 mudança por ano: são 18 pedidos. Suponha que um terço quebre a compatibilidade, seis por ano, e que cada sistema gaste 2 dias para se adaptar.

| Como publicar | Dias por ano | Espera média de quem pediu |
|---|---|---|
| Uma versão a cada pedido que quebra | $6 \times 12 \times 2 = 144$ | Curta |
| Duas janelas fixas por ano | $2 \times 12 \times 2 = 48$ | 3 meses |

A segunda linha supõe que se adaptar a três mudanças juntas custa o mesmo que a uma, o que é otimista. Mesmo assim ela explica por que formatos muito usados acabam com **calendário**.

O sistema de pagamentos brasileiro mostra os dois extremos no mesmo documento. Em dezembro de 2026, o Banco Central comunicou as datas da versão 5.14 do catálogo de mensagens do sistema financeiro. A data-limite dos pedidos, o dia da publicação, a homologação e a entrada em produção vêm com meses de antecedência [@bcb2026].

O trecho sobre o Pix é o mais instrutivo. Nas mensagens que liquidam o pagamento, as versões 5.13 e 5.14 convivem em produção por **12 horas**: da meia-noite ao meio-dia de 27 de junho de 2027. Nesse intervalo, todos precisam saber **receber** as duas, e cada participante escolhe qual **enviar** [@bcb2026].

Agora compare com os pagamentos entre países. Um comitê do Banco de Compensações Internacionais, o CPMI, publicou em 2023 um conjunto de regras de uso do ISO 20022. O formato antigo e o novo conviviam na rede Swift, com fim marcado para novembro de 2025. Só para **alinhar o uso** do formato novo, depois disso, o comitê deu mais dois anos, até o fim de 2027 [@cpmi2023, p. 1].

| | Pix, versão 5.14 | Pagamentos entre países |
|---|---|---|
| Prazo | 12 horas de convivência | Dois anos para alinhar o uso |
| O que muda | Uma versão do mesmo formato | O jeito de preencher um formato já adotado |
| Quem decide | Um regulador, para quem ele autoriza | Ninguém obriga: o comitê recomenda |

A última linha está escrita no relatório: as regras não são exigência regulatória, e um pagamento fora delas não é recusado [@cpmi2023, p. 1, 4].

A convivência não é boa nem má em si. Ela é proporcional à dificuldade de reunir todo mundo no mesmo dia. A pergunta útil para o seu formato é: **quem tem autoridade para marcar o meio-dia?** Se a resposta é "ninguém", planeje meses. A quantidade de versões que isso deixa vivas é a conta de [aula:soa].

::: exemplo A ordem que evita a parada
Primeiro todos aprendem a **ler** a versão nova. Só depois alguém começa a **escrever** nela. O comunicado do Banco Central segue essa ordem: a obrigação é de receber as duas, e o envio é livre durante a janela. Inverta e o primeiro que se adiantar derruba os outros. O passo a passo geral está em [aula:paralela].
:::

## O preço de mudar sobe a cada adesão
Há um terceiro custo, que só aparece com o tempo. No primeiro mês, dois sistemas usam o formato do voo, e trocar um nome é uma conversa de corredor. No terceiro ano, são doze, mais duas companhias aéreas que ninguém conhece pessoalmente.

Hanseth e colegas chamam de **base instalada** esse peso que se acumula. A resistência não vem só dos programas. Ela cresce com o número de pessoas e organizações envolvidas, e existe o risco de todos esperarem que outro comece [@hanseth1996].

A conta ajuda a escolher o momento. Suponha que mudar um nome custe 2 dias por sistema e que a confusão causada pelo nome ruim custe 1 dia por mês, no total. Com dois sistemas, trocar custa 4 dias e se paga em 4 meses. Com doze, custa 24 dias e leva dois anos. O defeito é o mesmo, e a decisão correta mudou porque se esperou.

Daí uma regra que parece contraditória: **seja lento para incluir um campo e rápido para corrigi-lo no começo.** Os primeiros meses são a única época barata. Use-os com dois sistemas e o caso mais chato que houver, e só então convide o terceiro.

## Os 18 minutos, vistos por quem projeta o formato
Volte ao portão 6. O que o formato poderia ter feito em cada momento?

| Momento | O que houve | Que peça do formato teria ajudado |
|---|---|---|
| Alguém criou "chegada" | Dois fatos, um nome | A frase de definição, escrita antes do tipo |
| A pista preencheu | Usou o sentido dela | O nome de quem informa, junto do campo |
| A mensagem passou | Tipo e formato corretos | Nada: verificação de tipo não vê sentido |
| A limpeza leu | Usou o sentido dela | Um exemplo com os dois instantes no mesmo voo |
| A equipe esperou | 18 minutos | Um aviso quando a espera se repete em vários voos |

A terceira linha merece uma pausa. Validação confere **representação**. Quase todo o investimento em ferramentas de formato vai para ela, e o erro mais caro acontece na linha de cima e na de baixo.

# linhas
## O que um formato precisa distinguir: a condição exata
A folha da equipe tem um defeito nas linhas 5 e 6. Dá para dizer em uma frase quando um formato comum tem esse defeito, e a frase vale para qualquer assunto.

Chame de $X$ o conjunto de situações possíveis de um voo. Um destino $j$ precisa saber alguma coisa delas, e isso é uma função $t_j$: para a limpeza, $t_j(x)$ é a hora em que o avião para. O formato comum é outra função, $e$, que leva cada situação a uma mensagem. O destino só vê a mensagem. A pergunta é se ele consegue recuperar o que precisa.

::: teorema O formato serve a um destino quando não confunde o que ele distingue
Existe uma tradução $d_j$ com $t_j = d_j \circ e$ se, e somente se, para todas as situações $x$ e $x'$,
$$ e(x) = e(x') \;\Rightarrow\; t_j(x) = t_j(x') $$
:::

::: demonstracao
**Ida.** Suponha que $d_j$ existe. Se $e(x) = e(x')$, então $t_j(x) = d_j(e(x)) = d_j(e(x')) = t_j(x')$.

**Volta.** Suponha a implicação. Para cada mensagem $m$ que $e$ produz, escolha qualquer $x$ com $e(x) = m$ e defina $d_j(m) = t_j(x)$. A escolha não importa: outra situação $x'$ com a mesma mensagem dá o mesmo $t_j$, pela hipótese. Logo $d_j(e(x)) = t_j(x)$ para todo $x$.
:::

O programa procura contraexemplos. Ele compara os voos dois a dois e avisa quando a mensagem é igual e a necessidade é diferente.

```python rodar
from itertools import combinations

voos = {
    "SC 210": {"pouso": "14h10", "portao": "14h28"},
    "SC 318": {"pouso": "14h10", "portao": "14h19"},
    "SC 455": {"pouso": "15h02", "portao": "15h20"},
}
precisa = {"radar": ["pouso"], "limpeza": ["portao"]}
formatos = {
    "so chegada": ["pouso"],
    "dois campos": ["pouso", "portao"],
}


def visao(voo, campos):
    return tuple(voos[voo][c] for c in campos)


def confunde(leva, quer):
    return [
        f"{a} e {b}"
        for a, b in combinations(voos, 2)
        if visao(a, leva) == visao(b, leva) and visao(a, quer) != visao(b, quer)
    ]


for nome, leva in formatos.items():
    for destino, quer in precisa.items():
        achados = confunde(leva, quer) or "nada"
        print(f"{nome} -> {destino}: confunde", achados)
```

Com o campo "chegada" preenchido pelo pouso, os voos 210 e 318 produzem a mesma mensagem. Nenhuma tradução, por mais cuidadosa que seja, devolve à limpeza a diferença de nove minutos. A informação acabou **antes** de o programa dela começar.

Três consequências práticas saem do teorema.

**O menor formato suficiente é definido pelos destinos.** Ele precisa separar duas situações quando algum destino as separa, e só nesse caso. Um campo que nenhum destino usa não melhora nada. É a versão exata do conselho de Fowler, de cobrir só o que se comunica [@fowler2003].

**Futuro é um destino.** Auditoria, estatística do ano que vem e o sistema que ainda não existe também querem coisas. Escreva quem são. "Pode ser útil" não é um destino; "a agência reguladora pede o horário de pouso todo mês" é.

**O meio pobre estraga os ricos.** Se dois sistemas com dados detalhados conversam por um formato mais grosseiro, a conversa fica do tamanho do formato. O CPMI registra isso nos pagamentos: a tradução entre o padrão antigo da rede Swift e os padrões de cada país às vezes corta dados, atrasa o processamento e encarece [@cpmi2023, p. 2].

## Voltar é mais difícil do que ir
E se a limpeza quiser devolver a mensagem à pista, sem perda? A pesquisa sobre mapeamentos entre esquemas estuda essa pergunta há mais de vinte anos. O resultado central, revisto por Marcelo Arenas e três colegas, é desanimador: é **raro** que um mapeamento tenha inverso no sentido estrito [@arenas2009, p. 6].

O exemplo deles cabe em uma linha. Se a origem tem pares $(x, y)$ e o destino guarda só $x$, não há como reconstruir $y$ [@arenas2009, p. 5]. Os autores estudam então noções mais fracas de volta, que recuperam o que dá e deixam o resto em aberto.

Compor também surpreende. Traduzir de A para o comum e do comum para B deveria ser o mesmo que traduzir de A para B. Só que, em uma linguagem muito usada para escrever essas regras, a composição de duas regras permitidas pode **não** ser escrita na mesma linguagem [@arenas2009, p. 3]. Para quem projeta, a lição é de prudência: teste o caminho completo, origem até destino, e não cada metade. As leis de ida e volta e o teste que as confere estão em [aula:tradutor].

## Campo opcional é uma decisão que alguém vai tomar sem você
Se o formato tem $k$ campos opcionais e independentes, existem $2^k$ formas válidas da mesma mensagem.

| Opcionais | Formas válidas |
|---|---|
| 1 | 2 |
| 3 | 8 |
| 7 | 128 |
| 10 | 1.024 |

Quem recebe precisa saber o que fazer com cada uma. Ninguém testa 1.024. O que acontece de verdade é que cada equipe testa as três que já viu e trata o resto como erro, ou como nada.

O problema não é o campo faltar. É faltar **sem motivo**. Um horário de portão ausente pode querer dizer que o avião ainda não parou, que o sensor falhou, que o voo foi cancelado ou que quem enviou não conhece o campo. Quatro ações diferentes, uma mensagem só. No padrão de saúde FHIR, a extensão mais usada em 125 guias de implementação foi a que explica o motivo da ausência, *data-absent-reason*, com 49 usos entre as extensões oficiais [@kramer2022].

Uma regra que cabe na parede: **todo campo opcional tem uma frase que diz o que significa a falta dele.** Se ninguém souber escrever a frase, o campo não está pronto.

## Núcleo, restrição e extensão: três movimentos, e só um conserva a conversa
Padrões grandes sobrevivem porque deixam cada comunidade se ajustar. Há dois jeitos de ajustar, e eles têm efeitos opostos.

A fatura europeia dá nome aos dois. Uma **especificação de uso** (CIUS) só aperta: ela torna obrigatório o que era opcional ou proíbe um valor. Toda mensagem válida na especificação continua válida no núcleo. Se não continua, o que se fez foi uma **extensão** [@ceregistro]. O modelo de troca de dados de voo, o FIXM, usa a mesma divisão: um núcleo com dados válidos no mundo inteiro e extensões para necessidades de cada comunidade [@fixm].

A restrição parece segura. Afinal, todos continuam dentro do padrão. O teorema seguinte mostra onde está a armadilha.

::: teorema Duas partes conformes podem não conseguir trocar nada
Seja $N$ o conjunto das mensagens válidas no núcleo. Existem restrições $P \subseteq N$ e $Q \subseteq N$ com $P \cap Q = \emptyset$ sempre que o núcleo tiver um campo opcional.
:::

::: demonstracao
Seja $f$ o campo opcional. Defina $P$ como as mensagens de $N$ com $f$ presente e $Q$ como as mensagens de $N$ com $f$ ausente. As duas são restrições legítimas: uma torna $f$ obrigatório, a outra o proíbe. Nenhuma mensagem tem $f$ presente e ausente. Logo a interseção é vazia, e quem só aceita $Q$ recusa tudo o que vem de $P$.
:::

Isso já aconteceu em escala de país. Nos anos 1980 e 1990, os padrões de rede do modelo OSI traziam tantas opções que cada governo publicou o seu "perfil", com a escolha dele. Ole Hanseth, Eric Monteiro e Morten Hatling concluem que dois perfis nacionais tinham **mais chance de ser incompatíveis do que de combinar** [@hanseth1996].

A condição que garante a troca é outra. Chame de $S$ o que o remetente pode enviar e de $A$ o que o destinatário aceita. É preciso que $S \subseteq A$. "Os dois seguem o padrão" diz apenas que $S \subseteq N$ e $A \subseteq N$, e disso não se tira nada. Peça o par, e não o certificado.

```svg alt="Um retângulo, o núcleo, contém duas elipses que não se tocam, os perfis P e Q; um retângulo tracejado, a extensão, atravessa a borda do núcleo" legenda="P e Q estão dentro do padrão e não trocam nada entre si. A extensão leva mensagens que quem só conhece o núcleo não entende."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="14" y="38" width="290" height="184" rx="14" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="159" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Núcleo: tudo o que é válido</text><ellipse cx="88" cy="106" rx="64" ry="52" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><ellipse cx="230" cy="106" rx="64" ry="52" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="88" y="100" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Perfil P</text><text x="88" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">exige o campo</text><text x="230" y="100" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Perfil Q</text><text x="230" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">proíbe o campo</text><path d="M159 60V152" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><text x="134" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">nada em comum</text><rect x="256" y="168" width="134" height="48" rx="10" fill="#2a1f3d" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="323" y="188" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Extensão</text><text x="323" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">passa da borda</text></svg>
```

## O campo mais difícil é o que diz de qual voo se fala
Seis dos sete campos do aeroporto descrevem o voo. Um deles o **identifica**, e é nele que os formatos comuns costumam quebrar primeiro. "SC 210" existe todo dia. A empresa parceira vende o mesmo avião com outro número. Se o voo de ontem atrasou até hoje, há dois "SC 210" na mesma manhã.

É por isso que a data está entre os sete campos. E a data também pede ficha: de partida ou de chegada, no fuso de onde? Um identificador comum precisa de três garantias.

1. **Um valor aponta para um fato só.** Número mais data de partida, no horário do aeroporto de origem, resolve quase todos os casos.
2. **O valor não muda durante a vida do fato.** Se o voo é remarcado, a data do identificador continua a original, e a nova vai em outro campo.
3. **Alguém o emite.** Se dois sistemas podem criar o voo, os dois criarão o mesmo voo com nomes diferentes.

Renner chama o primeiro passo de qualquer troca de achar uma coisa do mundo que interesse aos dois lados [@renner2001, p. 1]. O identificador é onde esse passo fica gravado. Quando ele está errado, todos os outros campos estão certos sobre o voo errado.

O cadastro nacional de pessoas do SUS mostra o mesmo em escala de país: boa parte do esforço está em identificar cada cidadão de forma única antes de trocar qualquer dado sobre ele [@ms2026, p. 3].

## Às vezes o sistema é que precisa mudar
A conta de traduções supõe que toda tradução é possível. A dissertação de Laylla Cerqueira, na Universidade Federal do Espírito Santo, mostra um caso em que não era. Ela usou uma ontologia, que é um modelo formal dos conceitos de um domínio, como **interlíngua** entre ferramentas de desenvolvimento de software [@cerqueira2016, p. 14].

Uma das ferramentas controlava problemas relatados pelos usuários. A interlíngua distinguia oito fases na vida de um problema, como avaliado, resolvido e revisado. A ferramenta, do jeito que vinha, não. Foi preciso criar nela novas situações, um novo fluxo e novos campos, para que o que a língua comum pedia tivesse onde morar [@cerqueira2016, p. 93-94].

Pelo teorema, era previsível: a origem não distinguia o que o destino precisava. O conserto saiu do tradutor e foi parar no processo de trabalho de alguém. A avaliação foi feita pela própria autora e fora de um ambiente real, limite que ela declara [@cerqueira2016, p. 119-120]. Guarde a pergunta: **este campo existe na origem, ou estamos pedindo que alguém passe a trabalhar de outro jeito?**

## As listas mudam mais que o formato
O campo "situação" do voo aceita alguns valores: previsto, pousado, no portão, cancelado. Essa lista é parte do formato? Parece que sim, e tratá-la assim custa caro.

A fatura europeia dá a medida. A norma com os termos é a de 2017. As **listas de códigos** que ela usa, como moedas e tipos de imposto, saíram na primeira versão em março de 2019 e estavam na 18 em novembro de 2026 [@ceartefatos]. São 18 versões da lista para uma do modelo. Elas têm até calendário: em geral, uma data em maio e outra em novembro.

O CPMI recomenda o mesmo para pagamentos: usar as listas de códigos **externas**, mantidas à parte, em vez de valores presos na mensagem [@cpmi2023, p. 11].

Para o aeroporto, a regra prática tem três partes. A lista mora em um lugar próprio, com versão própria. Quem lê precisa saber o que fazer com um valor que não conhece, e "tratar como erro" é quase sempre a pior escolha. E um valor nunca muda de sentido: aposente o antigo e crie outro. Se "pousado" passar a querer dizer "no portão", os 18 minutos voltam sem que campo nenhum tenha mudado.

## A ficha de um campo cabe em sete linhas
O conserto do aeroporto foi escrever uma frase e um responsável. Uma ficha completa tem um pouco mais.

| Linha da ficha | Exemplo: "no portão" |
|---|---|
| O que aconteceu | O avião parou na posição, com os calços colocados |
| O que **não** é | Não é a hora do pouso, nem a prevista |
| Quem informa | O pátio; na falta dele, o sensor do portão |
| Quando chega | Até 1 minuto depois do fato |
| Como se escreve | Data e hora com fuso, `2026-12-29T14:28-03:00` |
| O que significa a falta | O avião ainda não parou, ou o voo foi cancelado: veja a situação |
| Quem usa hoje | Limpeza, bagagem, painéis |

A ficha é da aula. A segunda linha evita mais brigas que todas as outras. A última é a que mantém o formato pequeno: quando ela ficar vazia, o campo pode sair.

O manual da Eurocontrol faz algo parecido para cada um dos 16 marcos, com origem, momento, qualidade esperada do dado e efeito de cada um [@eurocontrol2017, p. 3-17 a 3-24]. O exemplo real é mais longo que o nosso e tem as mesmas perguntas.

## Quem manda no formato, e por quanto tempo
Eric Evans avisa de um perigo que explica por que o formato comum não deve ser o modelo interno de ninguém. Um modelo usado como língua de troca fica **congelado**: ele já não pode acompanhar as necessidades do sistema que o criou [@evans2015, p. 36]. Se a pista emprestar as tabelas dela como formato do aeroporto, a pista perde o direito de mexer nas próprias tabelas.

Então o formato é de ninguém, e precisa de alguém. Renner propõe um painel com quem usa, quem constrói e gente treinada em escrever definições. O trabalho do painel só acaba quando todos os que trocam os dados **conhecem** as definições. E os sistemas existentes não são obrigados a mudar por dentro: cada responsável decide pelo custo e pelo benefício [@renner2001, p. 4-5].

Três regras de entrada resumem essa forma de cuidar:

1. Um campo entra quando dois sistemas já o trocam, ou têm data para trocar.
2. Um campo entra com a ficha preenchida.
3. Um campo sai quando a linha "quem usa hoje" ficar vazia por duas versões.

A primeira regra é a colheita de que Fowler fala: o modelo comum nasce das conversas que já existem, em vez de ser planejado inteiro no começo [@fowler2003].

# quebre
## O plano da empresa inteira foi estudado, e o placar é ruim
A primeira proposta de Olívia, com 60 campos, tem parentes ilustres. No começo dos anos 1990, pesquisadores estudaram um método que várias empresas tinham adotado, o **planejamento estratégico de dados**: mapear as funções do negócio, derivar as necessidades de dados e desenhar uma arquitetura para tudo.

Dale Goodhue e três colegas analisaram quatro casos em detalhe e resumiram cinco relatados antes. O argumento a favor era forte no papel. A pesquisa de campo encontrou **mais evidência de problemas do que de sucesso**. Eles concluíram que o método não serve a toda situação. E que talvez não seja o melhor caminho nem para desenhar uma arquitetura de dados, por quatro motivos: exige pessoas talentosas por muito tempo, custa caro, erra e entrega um resultado abstrato demais [@goodhue1992].

O Departamento de Defesa dos Estados Unidos viveu a sua versão. A política de padronizar os dados de toda a organização deu bons resultados em alguns bolsões, e não entregou a integração do conjunto. A saída proposta por Renner começa por negar a premissa: **não supor um padrão único** e trabalhar por comunidades de interesse, cada uma com o assunto que precisa trocar [@renner2001, p. 1].

São relatos de casos, de décadas e setores diferentes, e casos ruins atraem mais estudo que os bons. Ainda assim, não encontramos nesta busca um estudo com medida que mostre um modelo único de empresa inteira funcionando como prometido.

::: debate "É uma ideia horrível" ou "falta fazer direito"?
**Stefan Tilkov**, consultor, escreveu em 2015 o ataque mais citado. Pessoa e Contrato são coisas diferentes em contextos diferentes, e isso é a realidade, e não um defeito de implementação. O processo de acordo produz um formato cheio de campos opcionais, porque cada um insiste no seu, e com esquisitices herdadas de sistemas antigos [@tilkov2015].

**Hohpe e Woolf** mostram o ganho que ele deixa de lado: com seis aplicações que conversam entre si, são 30 tradutores contra 12, com empate em três [@hohpewoolf2003, p. 357]. O livro diz que o número cresce de forma exponencial [@hohpewoolf2003, p. 356]; pela conta dele mesmo, $n(n-1)$, o crescimento é quadrático. O conselho é ficar com o modelo comum, salvo quando o desempenho não permite, porque cada mensagem passa por duas traduções [@hohpewoolf2003, p. 358]. Esta aula põe mais uma exceção: o assunto que tem um remetente só.

**Onde os dois combinam.** Tilkov aceita um modelo comum com três cuidados: deixar as partes independentes serem definidas por quem responde por elas, padronizar **pedaços pequenos** em vez do mundo e deixar as equipes **puxarem** o que lhes serve, sem empurrão do centro [@tilkov2015]. Isso é muito próximo do que esta aula chama de formato por assunto.

**A leitura da aula:** a briga é sobre o alcance, e os textos são opinião de gente experiente, sem medição. O que decide o seu caso é quantos remetentes há no mesmo assunto e quem vai cuidar das fichas.
:::

## A saúde tentou três vezes, e cada tentativa corrigiu a anterior com exagero
A organização HL7 cria padrões de troca de dados de saúde há décadas. A história dela é o melhor laboratório que existe sobre o tamanho de um modelo comum.

**Versão 2: frouxa e muito usada.** Ela se espalhou pelos hospitais. Só que cada instalação exigia muita adaptação local, e a mesma mensagem acabou com sentidos diferentes de um lugar para outro [@mandel2016].

**Versão 3: completa e pesada.** A resposta foi um modelo de referência capaz de expressar qualquer afirmação clínica de forma consistente. Levou cerca de 15 anos. Foi criticada por ser inconsistente até na própria documentação, complexa e cara de implantar [@bender2013]. A complexidade levou a sistemas incompatíveis [@mandel2016]. O modelo que ia acabar com a diferença produziu mais diferença.

**FHIR: núcleo pequeno e extensão prevista.** O terceiro desenho parte de peças concretas, como Paciente e Receita, e cobre o que a maioria usa. O resto entra por perfis e extensões. A regra prática ficou conhecida como 80/20.

Um pesquisador foi medir se a regra se cumpre. Mark Kramer analisou quase três mil perfis, de 125 guias de implementação. A proporção real está mais perto de **65/35**: um terço do que os guias consideram essencial não está no núcleo [@kramer2022]. A proliferação de perfis ganhou até apelido. E a falta de um lugar para procurar o que já existe cobra o preço: na versão publicada do estudo, ele encontrou 31 extensões diferentes para registrar o sexo no nascimento.

::: limite O que os 65/35 permitem dizer
A medida conta elementos que os guias marcaram como de suporte obrigatório, e nem todo guia usa essa marca. O próprio autor lembra que a regra dos 80/20 nunca quis ser estatística. O estudo mostra quanto se personaliza. Ele não mede quantas trocas falharam por causa disso.
:::

A rede nacional de dados em saúde do Brasil também escolheu o FHIR, com uma adaptação própria [@ufgrnds, p. 16, 30]. A lição das três tentativas não é que o terceiro desenho venceu. É que **núcleo pequeno exige um serviço de achados e perdidos para as extensões**, com gente cuidando. Sem isso, a frouxidão da versão 2 volta pela porta do lado.

## Um formato próprio, bem feito, que foi abandonado
O mesmo período tem um caso menos contado e mais útil para quem trabalha em uma empresa. Em 2010, uma equipe de Harvard e do Hospital Infantil de Boston quis que aplicativos médicos rodassem em qualquer prontuário eletrônico. Faltava um formato para trocar dados pequenos, como uma receita ou uma medida de pressão. A equipe olhou os padrões da época, não achou nenhum que servisse e criou os próprios modelos [@mandel2016].

O trabalho era enxuto e aberto. De 2011 a meados de 2013, os fornecedores de prontuário **não se interessaram**. Entre os motivos que deram, um não tinha a ver com técnica: o modelo não havia sido feito junto com a comunidade de padrões da área [@mandel2016].

No segundo semestre de 2013, a equipe tomou uma decisão rara. Largou os modelos próprios e adotou o FHIR, que ainda era um rascunho e cobria mais assuntos. Ficou com o que era dela: a forma de abrir o aplicativo, a autorização e um conjunto **mínimo** de perfis [@mandel2016]. O projeto cresceu depois de desistir do seu modelo.

São os autores contando a própria história, com o cuidado que isso pede. Mesmo assim, duas perguntas saem daqui para a sua reunião. O formato que estamos criando existe porque o do setor não serve, ou porque não olhamos direito? E quem precisa adotá-lo ajudou a escrevê-lo?

## Quando a própria padronização produz desordem
Durante três anos, Ole Hanseth e três colegas acompanharam a padronização do prontuário eletrônico em um hospital da Noruega. O que eles observaram contraria a intuição de que mais padrão dá mais ordem. A complexidade gerou efeitos colaterais que **minaram os próprios objetivos** da padronização [@hanseth2006]. Quem força um formato sobre práticas diferentes empurra a diferença para outro lugar, onde ninguém está olhando.

Jan Damsgaard e Duane Truex tinham chegado perto disso em 2000, com mensagens comerciais entre empresas. O título do artigo compara o padrão ao leito de Procusto, o bandido da mitologia que cortava ou esticava os hóspedes para caberem na cama. Para eles, esses padrões funcionam como uma linguagem viva: precisam querer dizer coisas diferentes no nível da instituição e no nível local, e nunca serão um "esperanto". A recomendação é oferecer uma gramática básica que cada relação ajusta [@damsgaard2000].

A versão com números vem das demonstrações financeiras dos Estados Unidos. Roger Debreceny e colegas examinaram as extensões criadas por empresas entre abril de 2009 e junho de 2010. **Quarenta por cento eram desnecessárias**: já existia no padrão um elemento com o mesmo sentido [@debreceny2011]. A pessoa não achou, ou não reconheceu, e criou outro. O formato ficou maior sem dizer nada de novo.

## O Brasil trocava 257 mensagens onde cabiam 13
Em 2017, um grupo coordenado pelo Banco Central, com bancos, associações e operadoras de infraestrutura, comparou o padrão brasileiro de mensagens com o ISO 20022. O recorte era a transferência de fundos.

Para os mesmos processos, o padrão doméstico usava **257 mensagens**. O internacional precisava de **13** [@bcb2017, p. 14, 16]. O relatório explica a diferença sem culpar ninguém, e a explicação é uma aula de modelagem.

**O padrão brasileiro foi desenhado por sistema.** Pedir uma transferência entre clientes era a mensagem STR0008 em uma infraestrutura e a PAG0108 em outra. O pedido é o mesmo. O internacional foi desenhado por **função**, e usaria a pacs.008 nos dois casos [@bcb2017, p. 16].

**Cada finalidade ganhou uma mensagem.** Depósito judicial, uma. Conta-salário, outra. No desenho por função, a mensagem é a mesma, e a finalidade é um campo dela [@bcb2017, p. 16].

**O mesmo papel recebeu muitos nomes.** Quem recebe o dinheiro aparecia como cliente creditado, creditado, cedente, destinatário e investidor, em campos distintos com a mesma função [@bcb2017, p. 18]. E o inverso também acontecia: um campo só carregava informações diferentes conforme o preenchimento [@bcb2017, p. 19].

```svg alt="257 quadradinhos vermelhos acima de 13 verdes; embaixo, as mensagens STR0008 e PAG0108 apontam para uma só, a pacs.008" legenda="Cada quadradinho é um tipo de mensagem para transferir fundos, no estudo de 2017. Embaixo, um exemplo: dois sistemas, um pedido só. Dados do Banco Central; desenho da aula."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Padrão doméstico: 257 mensagens</text><rect x="16" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><text x="14" y="134" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Padrão internacional: 13 mensagens</text><rect x="16" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="26" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="36" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="46" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="56" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="66" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="76" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="86" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="96" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="106" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="116" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="126" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="136" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><path d="M14 172H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">O mesmo pedido, desenhado por função</text><rect x="14" y="208" width="100" height="34" rx="7" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="64" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">STR0008</text><rect x="130" y="208" width="100" height="34" rx="7" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="180" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">PAG0108</text><path d="M236 225H270" stroke="#a9b7c6" stroke-width="2.5"/><path d="M280 225l-10 -6v12z" fill="#a9b7c6"/><rect x="286" y="208" width="100" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="336" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">pacs.008</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M236 225H280"/></circle></svg>
```

Agora a parte que uma leitura apressada pula. O grupo **não** recomendou a troca. Avaliar custo e benefício ficou fora do trabalho. Os participantes do mercado disseram que o padrão doméstico atendia bem e que se preocupavam com o custo de mudar. O benefício maior seria nas operações entre países [@bcb2017, p. 37-38]. O levantamento também contou 26 normas que precisariam de ajuste [@bcb2017, p. 33].

O que aconteceu depois ajuda a fechar a história. O sistema que liquida o Pix, construído do zero, usa mensagens do padrão internacional, entre elas a pacs.008 [@bcb2026]. Os serviços antigos seguiram com o catálogo que tinham. **Sistema novo entra no padrão do setor; sistema antigo muda quando houver outro motivo para mudar.** A frase é da aula, e o caso combina com ela.

E a lição do relatório que serve para qualquer empresa é outra. O maior ganho relatado foi ter escrito os processos e descoberto mensagens que ninguém usava mais [@bcb2017, p. 31, 37]. Boa parte do valor de um modelo comum está em fazer o inventário.

## Adotar o padrão do setor não encerra o assunto
O ISO 20022 já é usado ou planejado por 78% dos 56 operadores de sistemas de pagamento que responderam a uma pesquisa em 2021 [@cpmi2023, p. 2]. Parece o fim da história. O mesmo relatório passa 60 páginas explicando por que não é: cada país usa o padrão do seu jeito, e a variação pode desfazer o benefício [@cpmi2023, p. 3].

Um exemplo. O padrão tem uma mensagem própria para devolver um pagamento. Alguns mercados preferem usar a de transferência comum, com um código particular que quer dizer "isto é uma devolução" [@cpmi2023, p. 11]. A mensagem é válida. O sentido só existe para quem conhece o código.

O remédio foi um padrão **sobre** o padrão, com 12 requisitos de uso. E o detalhe mais útil é o que ficou de fora. Três propostas caíram depois da consulta pública. Uma criava um campo só para marcar que o pagamento é entre países. Outra acrescentava um carimbo de hora. A terceira, um sinal de conformidade. Quem respondeu achou que o custo superava o ganho. Para as duas primeiras, campos que já existiam resolviam. A terceira pareceu desnecessária por enquanto [@cpmi2023, p. 7].

Um comitê que consegue dizer não a três dos próprios campos está funcionando. Se o seu nunca recusou nenhum, desconfie.

A fatura europeia passou pelo mesmo caminho. A norma recebeu 600 comentários em consulta e foi aprovada por unanimidade [@ce2017, p. 3]. A avaliação oficial elogiou a flexibilidade e avisou na mesma frase que ela pode levar a uma proliferação excessiva de especificações e extensões, que deveriam ser vigiadas e limitadas [@ce2017, p. 5]. Quanto mais extensões, maior o custo e menor o benefício do padrão [@ce2017, p. 6]. O registro público lista 21 delas: 14 restrições e 7 extensões, várias empilhadas sobre outras [@ceregistro]. A inscrição é voluntária, então o número real pode ser maior.

## No Brasil, a regra aprendeu a não carregar o leiaute
A nota fiscal eletrônica talvez seja o formato comum mais usado do país. Ela é obrigatória, cobre um assunto só e muda sempre. A página oficial do ajuste que a criou lista **43 alterações** desde a republicação de 2017 [@confaz2005]. Em maio de 2026, mais uma nota técnica incluiu campos e verificações para os impostos novos da reforma tributária [@crcsp2026].

Como um formato sobrevive a isso? A regra jurídica não descreve os campos. Ela diz que a nota segue o leiaute do Manual de Orientação do Contribuinte [@confaz2005]. O que é estável fica na norma, e o que muda fica no manual.

O Ministério da Saúde chegou à mesma separação pelo caminho difícil. Em 2026, uma nota técnica propôs instituir o modelo de informação do cadastro nacional de pessoas do SUS. A primeira versão trazia uma tabela com todos os campos, domínios e regras dentro da portaria. A versão nova trocou a tabela por uma descrição dos blocos de dados, e mandou o detalhe para um portal, para poder atualizá-lo sem refazer a norma a cada vez [@ms2026, p. 5].

Vale copiar em qualquer escala. Na ata do comitê, escreva o assunto, o dono e as regras de mudança. Os campos ficam em um arquivo com versão. Lembre que o segundo documento também tem poder: quem edita o portal muda o sistema dos outros, e precisa avisar.

Há ainda um exemplo brasileiro de crescimento por colheita. O modelo de resultado de exame da rede nacional nasceu em 2020 só para covid-19. Ganhou outras doenças conforme foram necessárias. Em 2025, a apresentação oficial registrou o acordo entre União, estados e municípios para uma revisão que o abre a qualquer exame de laboratório [@ms2025]. Começou com uma pergunta urgente, e não com o mapa de toda a medicina.

## O comitê demora mais quando há dinheiro na escolha
Por que combinar um campo leva meses? Uma parte é complexidade. Outra é interesse. Timothy Simcoe mediu isso nos padrões da internet entre 1993 e 2003. A cada ponto percentual a mais de participação de empresas em um comitê, o padrão demorou 7,8 dias a mais que documentos sem disputa. O caso inteiro, com os limites, está em [aula:tecnicapolitica]. Aqui interessa a conclusão dele: a demora cresce quando os participantes têm preferência por uma solução e pouco com que compensar os outros [@simcoe2010, p. 1-2].

Na reunião do aeroporto, "qual nome usar" é barato de ceder. "De quem é o sistema que informa a hora oficial" pode valer um contrato. Quando a discussão sobre um campo travar, pergunte o que cada lado perde se a outra definição vencer. A resposta costuma estar fora do dicionário.

## Quem o formato deixa de fora
Um campo obrigatório é uma afirmação sobre o mundo: todo caso tem isto. Quando a afirmação é falsa, quem paga é a pessoa que não cabe.

A nota técnica do cadastro do SUS traz o exemplo mais claro. O identificador preferencial das pessoas é o CPF [@ms2026, p. 2]. Só que existe gente sem registro civil de nascimento, e portanto sem CPF. A mesma proposta que cria o modelo inclui um identificador **provisório**, para garantir que essas pessoas tenham acesso ao atendimento [@ms2026, p. 4, 6]. A exceção foi escrita no modelo, e não deixada para a atendente resolver.

Quem desenha o formato quase nunca é quem fica de fora dele. Três perguntas ajudam a notar antes:

- Que pessoa, produto ou situação real **não tem** este dado?
- O que o sistema faz com ela hoje: recusa, inventa um valor ou registra a falta?
- Quem reclamaria, e essa pessoa tem como chegar até nós?

Há também o erro oposto, o de mandar demais. Um formato com todos os campos entrega a todos os destinos dados que só um deles usa. Quando são dados de pessoas, isso encontra um limite legal: a LGPD restringe o tratamento ao mínimo necessário para a finalidade [@lgpd]. A linha "quem usa hoje" da ficha responde às duas perguntas, a do tamanho e a da lei. Se um campo com dado pessoal chega a doze sistemas e três o usam, há nove cópias para explicar. A decisão sobre cada caso pede a pessoa encarregada de proteção de dados.

Valores inventados para passar na validação são a forma mais comum de um formato comum mentir. O campo está cheio, e o painel de qualidade fica verde.

## "Linha: 99": o formulário que ensina a mentir
São seis da tarde. Wilma cadastra uma viola que levou 190 horas para ficar pronta. O formato comum pede a linha do produto, de 01 a 40. Nenhuma serve, e ela digita 99, "outros". Pede o modelo, e ela digita 0000. Pede as horas de fabricação por unidade, e aceita no máximo 8. Ela digita 8. O sistema agradece.

A fábrica de instrumentos, o ateliê e os números desta cena são fictícios. A fábrica faz 41 mil peças por ano. No ano passado, comprou um ateliê de seis pessoas que faz 52. O formato "Produto" já existia, com nove sistemas ligados a ele, e foi estendido ao ateliê sem mudar um campo.

### O que o relatório viu
| No ano | Fábrica | Ateliê, pelo formato | Ateliê, de verdade |
|---|---|---|---|
| Receita | R\$ 28,7 milhões | R\$ 754 mil | R\$ 754 mil |
| Horas de fabricação | 61.500 | 416 | 9.880 |
| Receita por hora | R\$ 467 | R\$ 1.812 | R\$ 76 |

Na segunda coluna de números, o ateliê parece quase quatro vezes mais produtivo que a fábrica. Cleusa, a diretora, fez o que o relatório pedia: dobrou a meta para 104 instrumentos, com as mesmas seis pessoas. Seriam 3.293 horas por pessoa no ano, o dobro do que cada uma já trabalha.

Ninguém mentiu por vontade. Wilma obedeceu ao campo.

### O limite de 8 horas tinha uma boa razão
Aderbal cuida do formato e é da fábrica. O limite nasceu depois que alguém digitou 80 em vez de 8, e o planejamento parou uma linha por um dia. Cada campo que muda custa dois dias em cada um dos nove sistemas, ou 18 ao todo. Quando ouve "o ateliê é diferente", ele lembra que as cinco oficinas da fábrica já disseram a mesma frase, e em quatro delas não era verdade.

No comitê do formato há seis votos: cinco da fábrica e um do ateliê. Wilma propôs mudar o limite uma vez. Perdeu por cinco a um, em quatro minutos, e não voltou ao assunto.

### Não caber custa, mas depende de quem olha
Ezra Zuckerman estudou empresas americanas na bolsa, de 1985 a 1994. As que não eram acompanhadas pelos analistas especializados nos setores delas valiam menos [@zuckerman1999]. Quem não cabe na gaveta de quem avalia paga um desconto, mesmo sem ter feito nada errado.

Lionel Paolella e Rodolphe Durand olharam para escritórios de advocacia de Londres, Nova York e Paris e acharam o **contrário**: os que atravessavam categorias eram mais bem avaliados, e mais ainda quando a combinação era ampla. A explicação que propõem está em clientes que esperam serviço sofisticado e valorizam a mistura [@paolella2016]. Lemos os dois resumos. Bolsa e advocacia não são formulários. O par deixa uma pergunta útil: quem vai ler este campo, e com que gaveta na cabeça?

### Três consertos, três contas
**Abrir a linha 41, "peça única", e tirar o limite.** São 18 dias da equipe de Aderbal, e o erro do 80 volta a ser possível para as 41 mil peças.

**Uma extensão do ateliê, com as horas certas.** Três dias. O relatório da diretoria não lê extensões, e a meta de 104 continuaria de pé.

**Tirar as horas do formato para o ateliê.** Venda e estoque seguem comuns, porque ali os dois mundos se parecem. Nas horas, o ateliê envia "não se aplica", e o relatório mostra isso escrito, no lugar do 8.

Wilma e Aderbal levam a terceira. Ela tem um preço que os dois dizem em voz alta. Cleusa perde a tabela única que compara tudo. Wilma passa a entregar um relatório próprio, todo mês. E o número verdadeiro fica à vista: 76 reais por hora, contra 467. O 8 falso protegia o ateliê dessa conversa, até o dia em que virou meta. Alguém pode perguntar se vale a pena manter seis pessoas fazendo violas. Wilma prefere responder a essa pergunta a continuar escondida em "outros".

::: exercicio Noventa segundos com um voto em seis
Você representa a área pequena no comitê do formato, e a última proposta caiu em quatro minutos. **Fale**, sem ler, por até um minuto e meio. Grave e ouça.
:::
::: solucao
Uma fala possível: "Eu trouxe uma viola. Ela levou 190 horas. No nosso sistema, levou 8, porque o campo não aceita mais, e esse 8 é meu: fui eu que digitei. Com ele, o relatório diz que rendemos quase quatro vezes o que a fábrica rende, e a nossa meta dobrou para algo que não cabe no ano. Eu sei por que o limite existe, e ele protege vocês de um erro que já parou uma linha. Por isso não peço para mudá-lo. Peço que as horas do ateliê saiam deste formato e que o relatório escreva 'não se aplica'. Custa três dias a uma pessoa. O que vocês perdem é a comparação direta, e hoje ela está errada. Alguém aqui usa essas horas para algo que eu não conheço?"

**Correção, de 0 a 5.** Mostra o dano em um caso concreto (1). Admite a própria parte, sem se humilhar (1). Reconhece a razão da regra (1). Pede algo de tamanho conhecido e diz o que os outros perdem (1). Termina com uma pergunta que pode mudar a proposta (1). Perde um ponto quem passa do tempo, e outro quem usa "vocês nunca nos ouvem".
:::

**Um degrau acima.** Uma principal procura os 99 e os 0000 de cada formato. São o lugar em que alguém desistiu de avisar. Cleusa tinha uma meta de qualidade: "100% dos campos preenchidos". Conseguiu. Ela também aceitou que o peso no comitê acompanhasse o volume, o que parece justo e garante que a exceção perca sempre. A meta impossível do ateliê foi escrita com um número que ela mesma tinha mandado existir.

# agora
## Um roteiro para a segunda-feira
Escolha **um** assunto que vários sistemas trocam. Uma semana resolve os cinco primeiros passos.

1. **Liste as mensagens que existem.** Não pergunte o que cada sistema tem. Pergunte o que ele manda e para quem.
2. **Monte a tabela de E e R.** Fatos nas linhas, sistemas nas colunas. Separe os fatos com um remetente só: para esses, peça um contrato ao dono e pare.
3. **Procure a palavra dividida.** Para cada campo com mais de um remetente, peça a duas pessoas de áreas diferentes que escrevam, sozinhas, o que ele quer dizer. Compare.
4. **Veja se o setor já tem um padrão.** Se tiver, comece por ele, mesmo que use uma parte pequena.
5. **Escreva as fichas do que sobrou.** Se passar de 15 campos, você juntou dois assuntos.
6. **Ligue dois sistemas.** Só dois, com o caso mais chato que você conhece.
7. **Marque a primeira revisão.** Data, dono, e a pergunta "que campo ninguém usou?".

O número 15 é um alarme da aula, e não resultado de pesquisa. Ele existe para provocar a conversa.

## A página que o dono do formato mantém
Um formato comum precisa de um documento curto que qualquer pessoa ache. Este é o do aeroporto, preenchido.

| Item | O que está escrito |
|---|---|
| Assunto | Operação do voo: do pouso à saída do portão |
| Fora do assunto | Pessoal, lojas, passageiros, preço |
| Dona | Olívia, da integração; na falta dela, Benedito |
| Remetentes | Pista, pátio, 3 companhias aéreas |
| Leitores | Limpeza, bagagem, painéis e outros 6 |
| Identificador | Número do voo e data de partida, no horário da origem |
| Campos | 7, cada um com ficha |
| Padrão do setor usado | Nomes dos marcos da Eurocontrol, com tradução |
| Como pedir um campo | Quem envia e quem lê pedem juntos |
| Quando muda | Março e setembro; correção urgente, com 5 dias de aviso |
| Convivência | A versão antiga é lida por 90 dias |
| Se discordarem | A diretora de operações decide em 10 dias |

A linha "como pedir um campo" faz sozinha metade do trabalho de governança. Quem quer um campo precisa trazer a outra ponta da conversa. Pessoal e lojas não tinham ninguém para trazer.

Os nomes e prazos são inventados. Mantenha a página com menos de uma tela. Se ela precisar de um manual para ser lida, o formato já cresceu.

## Quando o formato comum não é a resposta
| Situação | Melhor caminho |
|---|---|
| Dois ou três sistemas | Tradução direta, testada dos dois lados |
| Um remetente e muitos leitores | Contrato publicado pelo dono do fato; veja [aula:contrato] |
| Existe padrão do setor, e o parceiro já o usa | O padrão na borda, e o seu modelo por dentro |
| Os sistemas são da mesma equipe | Um módulo comum, com o custo descrito em [aula:modular] |
| O objetivo é um relatório único | Uma camada analítica com definições; veja [aula:glossario] |
| Duas áreas não concordam nem sobre o que discordam | Uma oficina de vocabulário antes de qualquer formato; veja [aula:linguagem] |

A quinta linha engana muita gente. Relatório quer comparar o passado inteiro. Mensagem quer agir sobre o próximo minuto. Um formato que tenta as duas coisas fica grande demais para a mensagem e instável demais para o relatório.

## Como sair de um modelo único que já existe
Talvez você tenha herdado o modelo de 60 campos, em uso há oito anos. Apagar não é opção, e reclamar não ajuda. Uma sequência que respeita quem depende dele:

1. **Meça o uso.** Conte, por um mês, que campos chegam preenchidos e que destinos os leem. É a tabela do XBRL feita em casa.
2. **Congele a entrada.** Nenhum campo novo no modelo velho. Pedidos novos viram formatos por assunto.
3. **Recorte o primeiro assunto.** Escolha o que tem mais remetentes e um dono disposto. Leve só os campos em uso.
4. **Publique os dois por um tempo.** O formato novo sai do velho por tradução. Compare os valores e guarde as diferenças.
5. **Mude os leitores, um por vez.** Quem lê decide a data, dentro de um prazo combinado.
6. **Tire os campos órfãos.** Em lotes, com aviso.
7. **Pare quando parar de valer.** Um resto pequeno e estável pode ficar onde está.

O passo 1 costuma mudar a conversa. A discussão sobre se o modelo é bom ou ruim vira uma lista, com nomes e números. A técnica de conviver com duas versões está em [aula:paralela], e a camada que protege o sistema novo do vocabulário velho, em [aula:acl].

## Uma conversa sobre um campo, em vinte minutos
Duas pessoas, um campo, uma folha. Este roteiro serve para o momento em que alguém diz "mas isso é óbvio".

- **"Conte a última vez que você usou esse dado."** Uma história, com hora e lugar. A definição vem depois.
- **"O que teria acontecido se o valor fosse outro?"** Mostra que decisão depende dele.
- **"Existe um caso em que ele não existe?"** Aqui aparecem os cancelados, os estrangeiros, os que não têm documento.
- **"Quem saberia antes de você que ele está errado?"** Aponta o dono verdadeiro.
- **"Se só pudéssemos mandar metade, qual?"** Separa o fato da conveniência.

Escrevam juntos a linha "o que não é". Se ela sair em menos de um minuto, vocês já concordavam. Se levar quinze, a reunião se pagou.

## Exercícios
::: exercicio 1. Remetentes e destinatários
Uma rede de bibliotecas tem 3 sistemas que registram empréstimos e 7 que os consultam. Dos 21 pares possíveis, 15 têm uso. A troca de "novo endereço da pessoa" sai de um sistema só para 6 leitores. Quantas traduções poupa o formato comum em cada assunto? O que você recomenda?
:::

::: solucao
**Empréstimos:** diretas, 15. Com formato comum, $3 + 7 = 10$. Poupa 5. **Endereço:** diretas, 6. Com formato comum, $1 + 6 = 7$. Piora em 1, como diz o teorema.

Recomende um formato comum para empréstimos e um contrato publicado pelo dono para o endereço. Um formato único para os dois assuntos esconderia que só um deles compensa. E o endereço é dado pessoal: confira quais dos 6 leitores precisam dele.
:::

::: exercicio 2. O formato serve?
O formato "consulta" de um posto de saúde leva a data e a situação, que pode ser *realizada* ou *não realizada*. A agenda precisa saber se a vaga ficou livre com antecedência. A gestão precisa saber quantas pessoas faltaram sem avisar. Use o teorema para dizer se o formato serve a cada uma. Conserte com o mínimo.
:::

::: solucao
Pegue duas situações: a pessoa cancelou na véspera, e a pessoa faltou. As duas produzem a mesma mensagem, *não realizada*. A agenda as distingue, porque no primeiro caso a vaga ficou livre com antecedência. A gestão também as distingue. O formato não serve a nenhuma das duas, e nenhuma tradução resolve.

Conserto mínimo: trocar a situação por três valores, *realizada*, *cancelada* e *falta*, e acrescentar o momento do cancelamento. A agenda precisa do momento; a gestão, só dos três valores. Repare que o motivo do cancelamento não entra: ninguém o pediu, e ele pode revelar um dado de saúde.
:::

::: exercicio 3. Conformes e mudos
O núcleo de um formato de pedido tem os campos opcionais *cupom* e *mensagem de presente*. A loja A torna o cupom obrigatório. A loja B proíbe cupom e torna a mensagem obrigatória. A transportadora C aceita qualquer pedido do núcleo. Quem consegue mandar para quem? Quantas formas válidas tem o núcleo?
:::

::: solucao
O núcleo tem $2^2 = 4$ formas. A envia as 2 formas com cupom. B envia a única forma sem cupom e com mensagem. C aceita as 4.

A pode mandar para C, e B também, porque o que enviam está contido no que C aceita. A e B não trocam nada entre si, se cada uma só aceita o que envia: a interseção é vazia. As três estão "conformes ao padrão". O certificado certo é por par: *A envia para C, versão 3, testado em tal data*.
:::

::: exercicio 4. A forma da curva
No modelo do programa, troque o custo da ponte de 8 para 20 dias. Sem rodar, diga se o tamanho ideal do grupo sobe ou desce. Depois confira. O que na sua empresa faria a ponte ser cara?
:::

::: solucao
Ponte cara favorece menos grupos, e portanto grupos maiores. A conta: grupos de 4 custam $120 + 36 + 3 \times 20 = 216$; grupos de 6 custam $120 + 60 + 20 = 200$; o grupo único continua em 252. O melhor passa de 4 para 6.

Pontes ficam caras quando os assuntos se tocam em muitos pontos, quando o identificador é diferente dos dois lados ou quando as equipes não se falam. Se a ponte entre dois grupos dá muito trabalho, desconfie da fronteira: talvez seja um assunto só.
:::

::: exercicio 5. Leitura crítica
Um fornecedor mostra o relatório brasileiro de 2017 e diz: "o ISO 20022 reduz as mensagens em 95%, então adotá-lo corta os custos de integração em 95%". O que está certo e o que está errado?
:::

::: solucao
**A conta das mensagens está certa.** $1 - 13/257 \approx 0{,}949$.

**A conclusão não segue.** O número de tipos de mensagem não mede trabalho. As informações que estavam em 257 tipos continuam existindo, agora como valores de campos, e alguém precisa tratá-las. O relatório diz com todas as letras que não avaliou custo e benefício. Os participantes tinham justamente essa dúvida.

**O recorte também importa.** A comparação é da transferência de fundos, e não do catálogo inteiro.

**O que dizer ao fornecedor:** "o relatório mostra que desenhar por função evita repetição. Quanto isso vale para nós depende de quantas mensagens usamos e de quem mais já fala o padrão. O senhor tem um cliente que mediu?".
:::

::: exercicio 6. Questão de qualificação: a rede de hospitais
A Rede Aurora, fictícia, comprou cinco hospitais em quatro anos. São 14 sistemas clínicos de 6 fornecedores. O resultado de exame sai de 4 sistemas e é lido por 11; dos 44 pares, 31 têm uso. A internação sai de 5 sistemas, um por hospital, e é lida por 9. A diretoria pede "um modelo único do paciente", com 180 campos, em 18 meses. Dois fornecedores já exportam no padrão FHIR; um cobra 90 mil reais por interface nova. A equipe de laboratório quer começar já, com um formato próprio de 12 campos. O hospital maior não usa CPF para recém-nascidos e pessoas sem documento, e cria um número interno. Há 3 pessoas na integração. Escreva a recomendação em duas páginas, com o que faria você mudar de ideia.
:::

::: solucao
**Uma resposta defensável: dois formatos por assunto, sobre o padrão do setor, e um acordo de identificação antes de tudo.**

*Conta.* Exames: 31 traduções diretas contra $4 + 11 = 15$. Internação: até 45 contra 14. Os dois assuntos compensam. O paciente com 180 campos não é um assunto; é a união de muitos.

*Primeiro mês: identidade.* Sem saber que duas pessoas são a mesma, todo o resto erra. Adotar o CPF quando existe, um identificador provisório da rede quando não existe e uma regra para ligar os dois depois. O caso do hospital maior não é exceção a eliminar. É requisito.

*Meses 2 a 6: exames.* Usar o recurso do FHIR com um perfil da rede, partindo dos 12 campos do laboratório. A equipe ganha o começo rápido que pediu, e a rede não ganha um formato órfão. Testar por par, remetente com destinatário.

*Meses 7 a 12: internação.* Mesma receita, com as fichas escritas por gente dos cinco hospitais.

*Dinheiro e gente.* Três pessoas não mantêm 180 campos. Negociar a interface do fornecedor que cobra 90 mil como parte da renovação do contrato.

*Como falar com a diretoria.* O desejo por trás do pedido é ver o paciente inteiro. Isso é uma **tela** ou um relatório, que junta assuntos com dono, e não uma mensagem de 180 campos.

*O que me faria mudar de ideia.* Se os hospitais forem trocar todos os sistemas por um só em dois anos, a maior parte das traduções é descartável, e só a identificação vale o esforço. Se o padrão do setor não cobrir bem exames de um dos hospitais, um formato próprio temporário é melhor que esperar.

**Critérios de correção.** Conta por assunto, com pares em uso (2 pontos). Identificação tratada antes e com as pessoas sem documento incluídas (2). Uso do padrão sem supor que ele resolve tudo (2). Resposta ao pedido da diretoria sem desprezá-lo (1). Plano que cabe em três pessoas (1). Condição de mudança verificável (2). Defender o modelo único é possível, desde que a resposta diga quem mantém as fichas e como evita os campos opcionais sem motivo.
:::

## Um projeto de pesquisa pequeno e viável
**Pergunta.** Em um formato comum em uso, que proporção dos campos tem leitor?

**Por que vale.** O estudo chinês mediu o que quem escreve preenche. Não encontramos nesta busca uma medida equivalente do que quem **lê** usa, dentro de empresas.

**Método.** Escolha um formato com pelo menos cinco leitores. Durante quatro semanas, registre os campos preenchidos em uma amostra das mensagens. Nos leitores, procure no código que campos são lidos. Classifique cada campo: escrito e lido, escrito e não lido, lido e nunca preenchido.

**Dado.** Só nomes de campos e contagens. Nenhum valor, para não coletar dado pessoal.

**Ameaças à validade.** Código que lê a mensagem inteira e guarda parece leitor de tudo; trate como categoria à parte. Um campo raro pode ser vital, como o aviso de cancelamento: pergunte antes de chamar de inútil. Uma empresa só não permite generalizar.

**O que mudaria uma decisão.** Se a maioria dos campos não tiver leitor, a primeira ação é tirar, e não padronizar mais.

# lembrar
## O que se sabe, com o grau de certeza de cada coisa
| Afirmação | Que tipo de apoio existe |
|---|---|
| Com muitos remetentes, um formato comum reduz traduções | Aritmética; vale sempre |
| Com um remetente só, não reduz | Demonstração desta aula |
| O formato precisa distinguir o que os destinos distinguem | Demonstração; o princípio é antigo na área |
| Modelos de dados da empresa inteira dão mais problema que resultado | Estudos de caso e relatos, publicados em 1992 e 2001 |
| A parte comum a todos encolhe com o número de participantes | Medido em demonstrações contábeis |
| Núcleos pequenos acabam muito estendidos | Medido em perfis de saúde |
| Um formato por assunto funciona melhor em empresas | Opinião de profissionais; sem medição que tenhamos encontrado |

A última linha é a recomendação central da aula, e é a que tem o apoio mais fraco. Ela combina com os casos e com a conta dos grupos. Um estudo que comparasse as duas escolhas em empresas parecidas poderia derrubá-la.

## Nenhum formato fica pronto
Enrico Coiera, que estuda informática em saúde na Austrália, propôs uma conjectura: em um sistema aberto, que muda e recebe coisas de fora, **não é possível criar um padrão único, persistente e definitivo** [@coiera2023, p. 5]. Ele a escreveu de modo que possa ser derrubada: ache padrões que passem um tempo razoável sem atualização, sem variantes e sem concorrentes.

Se ele tiver razão, a pergunta deixa de ser "como fazer o formato certo?". Passa a ser "quanto de ajuste vamos precisar, e onde ele acontece?". O texto oferece três arranjos.

| O mundo da conversa é... | Arranjo | No aeroporto |
|---|---|---|
| Estável e parecido em toda parte | Todos usam o mesmo padrão | O formato do voo |
| Variado, com mudança moderada | Adaptadores no meio | As companhias parceiras |
| Muito variado ou imprevisível | Cada lado se ajusta na hora | Um pedido inédito, por telefone |

A tabela segue a classificação de Coiera [@coiera2023, p. 14-15], e os exemplos são da aula. A ideia que mais provoca vem no fim: padronizar ajuda a trabalhar em conjunto, e **dá para trabalhar em conjunto sem padronizar** [@coiera2023, p. 2]. O custo total é a soma do que se combina antes com o que se ajusta depois. Zero de um lado sai caro do outro.

Hanseth e colegas chegaram a um ponto parecido pelo lado das redes. Um padrão muito usado fica difícil de mudar, porque a mudança precisa chegar a todo mundo. E um padrão que não consegue mudar morre. A saída é preparar a mudança desde o começo, com peças pequenas e fronteiras que deixem trocar uma sem mexer nas outras [@hanseth1996].

## Os modelos de linguagem vão aposentar o formato comum?
O argumento é tentador. Se um programa traduz qualquer formato em qualquer outro, a conta de 132 traduções perde a força. O que já foi medido pede calma.

**Quando a tarefa é estreita, vai muito bem.** Yikuan Li e colegas pediram a um modelo que transformasse trechos de texto clínico sobre remédios em registros FHIR. A coincidência exata com a anotação humana passou de 90% em todos os elementos, em 3.671 casos [@li2023]. Os próprios autores avisam que o modelo pode inventar um código que não existe quando não acha um parecido.

**Quando a tarefa é achar correspondência entre esquemas, vai mais ou menos.** Álvaro Riquelme e colegas testaram o mapeamento de tabelas de um hospital para o FHIR. O tipo de recurso saiu certo em todos os casos. O campo certo, entre 67% e 74% das vezes, no melhor cenário [@riquelme2025]. Marcel Parciak e colegas compararam jeitos de perguntar. O resultado piora com contexto de menos **e** com contexto demais, e o uso que eles recomendam é ajudar uma pessoa a começar [@parciak2024].

A diferença entre os estudos tem explicação. No primeiro, o destino e o significado estavam fixados, com exemplos. Nos outros, era preciso **descobrir** o significado pelos nomes e pelas descrições. É a separação de Renner outra vez. A representação está ficando barata. O encontro de significado continua dependendo de alguém saber o que "chegada" quer dizer ali.

A leitura da aula: esses modelos mudam a conta a favor de **mais formatos, menores**, porque a ponte fica mais barata de escrever. Eles não mudam o teorema. Se a informação não está na mensagem, nenhum tradutor a devolve, e um tradutor que escreve bem pode devolver um valor plausível no lugar. Exija que o programa responda "não há como saber".

## O que ainda está em aberto
**Quanto padronizar antes e quanto ajustar depois?** Coiera trata a escolha como um problema de pesquisa e pede medidas de desempenho dos padrões em uso [@coiera2023, p. 7, 14]. *Como investigar:* acompanhar dois formatos parecidos, um rígido e um flexível, e somar as horas de acordo e as de conserto. *Ameaça:* equipes diferentes escolhem formatos diferentes por motivos que também afetam o conserto.

**Como fazer uma extensão ser achada?** Kramer propõe um registro com curadoria e publicação mais rápida que a do padrão [@kramer2022]. *Como investigar:* medir quantas extensões novas repetem uma existente, antes e depois de um registro assim. *Ameaça:* julgar se duas extensões dizem o mesmo é, de novo, um problema de significado.

**Dá para medir a qualidade de um formato antes de adotá-lo?** O estudo chinês mede sobra e falta de campos em relação ao uso [@song2022]. *Como investigar:* aplicar a mesma medida a formatos de mensagem. *Ameaça:* o que falta no formato também some da amostra, porque ninguém consegue registrar.

## Cinco perguntas para uma revisão de arquitetura
Se você só tiver dez minutos com quem propõe um modelo canônico, use estas. Elas vêm, na ordem, da conta, do teorema, dos perfis, dos casos e da pessoa que fica de fora.

1. Quantos sistemas **enviam** esse assunto hoje?
2. Que decisão cada leitor toma com a mensagem, e o formato distingue o que ela precisa?
3. O teste é por par, ou por "conformidade com o padrão"?
4. Que campo vocês já recusaram, e por quê?
5. Que caso real não cabe no formato, e o que acontece com ele?

Boas respostas à quarta e à quinta valem mais que um diagrama bonito. Elas mostram que alguém já viveu com o formato.

## O que mudaria a conclusão desta aula
Eu recomendaria um modelo mais amplo se aparecesse um estudo com várias empresas, medida antes e depois, em que o modelo único reduzisse o tempo de integração **e** o número de campos opcionais ficasse estável. Recomendaria menos formato comum se traduções automáticas passassem a dizer, com acerto conhecido, quando não sabem.

Até lá, a frase que cabe no bolso é a do começo, com três emendas. Padronize a conversa sobre **um** assunto, **quando há mais de um falando**, com **alguém que cuide das palavras**.
