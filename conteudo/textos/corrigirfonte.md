# ideia
## Quatro mudanças diferentes usam o mesmo nome
"O número mudou" é uma frase curta para quatro acontecimentos. Cada um pede um trabalho diferente, e quem os mistura ou pede desculpa sem ter errado, ou chama de novidade o que foi erro.

::: definicao Quatro mudanças, nesta aula
**Correção:** o valor já estava errado no dia em que foi escrito, e dava para saber. **Atualização:** o valor estava certo e o mundo mudou depois. **Revisão:** o valor era a melhor estimativa disponível e chegaram dados melhores. **Retirada:** o valor não se sustenta e nada entra no lugar dele.
:::

Os nomes são da aula; as fronteiras têm dono. O comitê internacional de editores de revistas médicas, o ICMJE, pede correção para erros de fato que deveriam ter sido percebidos na época da publicação. O que muda porque a ciência andou, ou porque há debate, não é erro, e vai para cartas ou novos artigos [@icmje]. Já a retratação, no vocabulário da NISO, a organização de normas de informação dos Estados Unidos, serve para avisar que as conclusões não são confiáveis. Ela vale para fraude e também para engano honesto [@niso2024, p. 2-3].

| Pergunta | Correção | Atualização | Revisão | Retirada |
|---|---|---|---|---|
| O valor antigo era certo naquele dia? | Não | Sim | Era o melhor possível | Não |
| Quem precisa rever o processo? | Quem escreveu | Ninguém, talvez o prazo de releitura | Quem usa sem dizer que é estimativa | Quem escreveu e quem aceitou |
| As decisões antigas ficam de pé? | Só depois de refeitas | Sim, até a data da mudança | Sim, com a margem dita | Não, se dependiam do valor |
| Frase honesta | "Eu errei" | "Mudou desde maio" | "Chegaram mais dados" | "Não use mais" |

E o caso de Iracema? A folha dela diz que o preço **agora** é 26. Não diz desde quando. Se a tabela mudou ontem, houve atualização. Se já era 26 no dia da proposta e ela copiou de uma página velha, houve correção, e a pergunta seguinte é quantos outros preços vieram da mesma página. Ela só descobre olhando a data de vigência que o fornecedor publica. Sem isso, o registro honesto é "não sei desde quando".

## Duas datas, e quase todo mundo guarda uma
A folha de Iracema traz 26/12/2026. É o dia em que ela **soube**. O dia em que o preço **passou a valer** é outra informação. As duas respondem a perguntas diferentes:

- *O que estava certo em novembro?* Precisa da data de vigência.
- *O que nós sabíamos em novembro?* Precisa da data de leitura.

Um auditor faz a segunda. Um cliente que reclama da conta faz a primeira. Quem trabalha com bancos de dados conhece o par como tempo de validade e tempo de registro, e a aula [aula:saldoreal] mostra o que acontece com um saldo quando só um deles existe. Em uma folha de papel, a solução custa uma coluna.

```svg alt="Linha do tempo com três marcas: a leitura de novembro com valor 20, a mudança do preço em dia desconhecido e a releitura em 26 de dezembro com valor 26; o trecho entre a mudança e a releitura aparece tracejado" legenda="Leia da esquerda para a direita. O trecho vermelho é o tempo em que a proposta estava errada e ninguém sabia. Sem a data de vigência, não dá para medir o tamanho dele."
<svg viewBox="0 0 400 194" font-family="system-ui"><rect width="400" height="194" fill="#0f1419"/><path d="M24 104H190" stroke="#34d399" stroke-width="6"/><path d="M190 104H300" stroke="#fb8b8b" stroke-width="6" stroke-dasharray="9 5"/><path d="M300 104H376" stroke="#6aaeff" stroke-width="6"/><circle cx="52" cy="104" r="10" fill="#0f1419" stroke="#34d399" stroke-width="4"/><circle cx="190" cy="104" r="10" fill="#0f1419" stroke="#fb8b8b" stroke-width="4"/><circle cx="300" cy="104" r="10" fill="#0f1419" stroke="#6aaeff" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 104H376"/></circle><text x="24" y="60" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">lido em novembro</text><text x="24" y="80" font-size="15" text-anchor="start" fill="#e6edf3">valor: 20</text><text x="190" y="28" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">o preço muda</text><text x="190" y="47" font-size="15" text-anchor="middle" fill="#fb8b8b">dia desconhecido</text><path d="M190 53V92" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/><text x="386" y="60" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">relido em 26/12</text><text x="386" y="80" font-size="15" text-anchor="end" fill="#e6edf3">valor: 26</text><path d="M190 124V136H300V124" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="245" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">errado sem saber</text><text x="245" y="178" font-size="15" text-anchor="middle" fill="#a9b7c6">quanto tempo? a folha não diz</text></svg>
```

## Mudar de ideia tem uma teoria, e ela explica por que guardar as parcelas
Desde os anos 1980 existe um ramo da lógica dedicado a uma pergunta: como uma pessoa racional muda o que acredita quando chega um fato que não combina com o resto? O marco é o trabalho de Carlos Alchourrón, Peter Gärdenfors e David Makinson, de 1985, conhecido pelas iniciais AGM. Eles estudaram duas operações: retirar uma afirmação de uma teoria e incluir uma nova sem deixar contradição. Para retirar, partem dos maiores conjuntos de crenças que **não** implicam mais o que se quer tirar [@agm1985].

O tema tem pesquisa forte no Brasil. Na Universidade de São Paulo, Márcio Ribeiro mostrou que o modelo AGM não serve para várias lógicas usadas em ontologias, os vocabulários formais da web, e propôs como adaptá-lo [@ribeiro2010]. Paulo de Tarso Guerra Oliveira levou a mesma teoria à verificação de programas e resume um dos princípios assim: ao receber informação nova, o agente não deve desistir de crenças sem necessidade [@oliveira2016].

O que isso tem a ver com uma proposta de 40 TB? Veja um caso em que a novidade chega pelo fim. Iracema acredita em três coisas: o preço é 20, o volume é 40, e a conta é preço vezes volume. Aí chega uma fatura de 1.040 reais, sem detalhe. Uma das crenças precisa cair. Qual?

::: demonstracao Uma só novidade admite mais de uma correção mínima
Sejam as crenças $p = 20$, $v = 40$ e a regra $c = p \cdot v$. Juntas, elas implicam $c = 800$. Chega o fato $c = 1.040$.

As três crenças e o fato não podem valer ao mesmo tempo, porque $800 \neq 1.040$. Retire uma crença por vez e veja se o resto fica coerente:

1. Sem o preço, sobra $v = 40$, e a regra dá $p = 1.040/40 = 26$. Coerente.
2. Sem o volume, sobra $p = 20$, e a regra dá $v = 1.040/20 = 52$. Coerente.
3. Sem a regra, sobram $p = 20$ e $v = 40$, e a conta passa a ter outra parcela, por exemplo uma taxa de 240. Coerente.

Cada saída abandona uma única crença, então nenhuma delas é maior que as outras. A coerência, sozinha, não escolhe. É preciso um dado de fora: reabrir a tabela, medir o volume ou ler o contrato. $\blacksquare$
:::

A prova é da aula e usa três frases, longe da generalidade do trabalho original. Ela justifica uma regra prática: **quem guarda só o total não sabe o que corrigir**. Com o preço, o volume e a regra registrados, cada um com sua fonte, o fato novo aponta para onde olhar. É por isso que a primeira linha da proposta traz as duas entradas, e não só os 800.

## Quem publica estimativas aprendeu a numerar as versões
Os institutos de estatística vivem disso. O PIB de um trimestre sai cedo, com dados incompletos, e muda várias vezes. Dean Croushore e Tom Stark, do Federal Reserve da Filadélfia, montaram uma coleção com os números americanos **como estavam** no meio de cada trimestre desde novembro de 1965. Chamaram cada retrato de *vintage*, safra, como a do vinho [@croushore2000, p. 4].

O exemplo deles assusta. O investimento das empresas americanas na primeira metade dos anos 1990 cresceu 5,7% ao ano pela safra de 1995. Pela safra de 1999, a mesma metade de década cresceu 2,7% [@croushore2000, p. 9]. Ninguém tinha mentido. Grande parte da diferença veio de outra maneira de calcular preços. Uma tese escrita em 1996 e outra escrita em 2000 discordariam sobre um passado já encerrado, as duas com o dado oficial na mão.

Jon Faust, John Rogers e Jonathan Wright separam dois motivos para uma revisão. Na **notícia**, o primeiro número já usava tudo o que se sabia, e a mudança veio de informação nova. No **ruído**, o primeiro número tinha erro de medida, e parte da correção era previsível [@faust2000, p. 2-3]. Eles testaram os sete países do G7. Nos Estados Unidos, as revisões eram quase imprevisíveis. Na Itália, no Japão e no Reino Unido, cerca de metade da variação das revisões podia ser prevista no dia do primeiro anúncio [@faust2000].

Leve a pergunta para o seu trabalho: *as minhas correções vão quase sempre para o mesmo lado?* Se o prazo sempre cresce e o custo sempre sobe, a mudança deixou de ser novidade. É ruído com direção, e a estimativa nasce torta. As aulas [aula:calibrar] e [aula:taxabase] tratam desse ajuste.

## O livro que já nasce com a coluna do erro
Há uma instituição brasileira que resolveu quase tudo isso no papel, e você já dependeu dela: o cartório. A Lei de Registros Públicos, de 1973, manda dividir cada folha do livro em três partes. Na esquerda vai o número. No centro, o registro. A da direita fica **vazia de propósito**, reservada para notas, averbações e retificações [@lei6015, art. 36].

```svg alt="Folha de livro de cartório com três colunas: número, registro e margem; à margem do registro 412, uma retificação datada corrige o ano, e o texto original continua inteiro" legenda="O registro 412 não foi raspado nem reescrito. A correção mora ao lado, com data. A coluna da margem do 413 espera, vazia. Nome e datas são inventados."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="14" width="372" height="196" rx="4" fill="#e9e2cf"/><path d="M78 14V210M262 14V210" stroke="#9a8f74" stroke-width="2.5"/><path d="M22 74H70M86 74H254M270 74H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 98H70M86 98H254M270 98H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 122H70M86 122H254M270 122H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 146H70M86 146H254M270 146H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 170H70M86 170H254M270 170H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 194H70M86 194H254M270 194H378" stroke="#cfc5aa" stroke-width="1.5"/><text x="46" y="38" font-size="15" text-anchor="middle" fill="#4a4030" font-weight="700">nº</text><text x="170" y="38" font-size="15" text-anchor="middle" fill="#4a4030" font-weight="700">registro</text><text x="324" y="38" font-size="15" text-anchor="middle" fill="#7a1f1f" font-weight="700">à margem</text><text x="46" y="68" font-size="15" text-anchor="middle" fill="#1d232b">412</text><text x="92" y="68" font-size="15" text-anchor="start" fill="#1d232b">Nasceu em 3 de</text><text x="92" y="92" font-size="15" text-anchor="start" fill="#1d232b">maio de 1991, em</text><text x="92" y="116" font-size="15" text-anchor="start" fill="#1d232b">Santos, Ivete...</text><text x="272" y="92" font-size="15" text-anchor="start" fill="#7a1f1f">Retificado em</text><text x="272" y="116" font-size="15" text-anchor="start" fill="#7a1f1f">2/8/2019: o ano</text><text x="272" y="140" font-size="15" text-anchor="start" fill="#7a1f1f">é 1990.</text><text x="46" y="164" font-size="15" text-anchor="middle" fill="#1d232b">413</text><text x="92" y="164" font-size="15" text-anchor="start" fill="#1d232b">Nasceu em 9 de...</text><text x="200" y="236" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">o lugar do erro já estava impresso</text></svg>
```

Pare um momento nesse desenho. Quem o fez não supôs que as pessoas errariam pouco. Supôs que o erro viria, e deixou o lugar dele pronto antes da primeira linha.

Outras três regras da mesma lei completam o sistema:

- A correção é feita **à margem** do registro, com as indicações necessárias, e o original continua legível [@lei6015, art. 109].
- Emenda posterior que não siga a forma da lei é tratada como **inexistente**, sem efeito jurídico [@lei6015, art. 41]. A alteração silenciosa não é uma falta de etiqueta. Ela não vale.
- Erro evidente, que não exige investigação, o próprio oficial corrige, sem juiz [@lei6015, art. 110]. O resto passa por um procedimento.

A última regra é a que mais falta nas empresas. Ela separa a correção barata da cara. Quando tudo exige aprovação, ninguém corrige a vírgula nem o preço. Quando nada exige, qualquer pessoa reescreve o passado.

## O que fica para as aulas vizinhas
- Saber se a fonte presta, antes de usá-la, é assunto de [aula:avaliarfonte]. Aqui a fonte já foi aceita e **mudou**.
- Escrever ao lado de cada número se ele é fonte, conta sua ou hipótese é [aula:tresmarcas]. Separar fato de opinião é [aula:evidencia].
- Quando dois números atuais discordam, sem que nenhum tenha mudado, o caminho é [aula:conflitonumero].
- Quando o erro já saiu de casa e outras pessoas decidiram com ele, veja [aula:posmortemdado]. Lá estão os estudos sobre o que acontece com quem recebeu.

# imagine
## A etiqueta acerta em três coisas e esconde outras três
A etiqueta do ponto de ônibus é uma boa correção. Diz o valor novo, diz desde quando e deixa o antigo à vista. Quem chega sabe o que fazer.

Ela esconde, primeiro, quem **não passa** pelo ponto. A vizinha que fotografou o horário em março continua com a foto. Uma correção colada na fonte só alcança quem volta à fonte.

Esconde também **quem colou**. A etiqueta pode ser da empresa ou de um passageiro prestativo e enganado. Uma correção é uma afirmação como as outras e precisa de autoria.

E esconde **as contas feitas com o horário antigo**: a hora de acordar, a carona combinada, a consulta marcada. O ponto mostra dez minutos. A mudança verdadeira está na rotina de cada pessoa, e ninguém além dela sabe refazê-la. No trabalho é igual: você corrige o preço, e só quem usou o preço sabe o que mais precisa mudar. Por isso o aviso faz parte da correção.

# preveja
## Prevemos que a página continua a mesma
Quase ninguém volta a um link que já leu. A suposição escondida é que ele ainda mostra o que mostrava.

Shawn Jones e colegas testaram isso em grande escala. Partiram de artigos científicos publicados entre 1997 e 2012 que citavam páginas comuns da web: projetos, blogues, manuais. Em arquivos da internet, procuraram um retrato de cada página perto da data do artigo e compararam o texto com o da página viva. De 241.091 referências com retrato confiável, só 57.026, ou 23,65%, continuavam iguais. As outras 76,35% tinham mudado. A conta nem inclui 67.071 páginas que já não abriam [@jones2016].

Dois limites. Só havia retrato confiável para cerca de 30% das referências, e as páginas arquivadas podem ser diferentes das esquecidas. E "mudou" inclui trocas pequenas de texto, que talvez não toquem no trecho citado. Mesmo assim, a ordem de grandeza desmente a intuição. Um estudo anterior do mesmo grupo achou o problema em um de cada cinco artigos, e em sete de cada dez entre os que citavam páginas da web [@klein2014].

## Prevemos que copiamos direito
A outra suposição é que o erro, se houver, está na fonte. Muitas vezes está na nossa leitura dela.

A primeira passada cita uma revisão de 2015: em 28 estudos sobre artigos médicos, 25,4% das citações tinham algum problema [@jergas2015]. Fizemos com ela o que a aula pede e **reabrimos a fonte**. A mesma dupla, Christopher Baethge e Hannah Jergas, publicou uma atualização em 2025, com 46 estudos e 32.074 citações. O novo número é 16,9%, com intervalo de 14,1% a 20,0%. Os erros graves passaram de 11,9% para 8,0% [@baethge2025].

A tentação é concluir que as pessoas passaram a citar melhor. **Não foi isso.** A análise do tempo não mostrou melhora: a inclinação é praticamente zero. O que mudou foi o cálculo. Vários estudos contavam erros por obra citada, e não por vez em que ela era citada. Os autores estimaram o denominador que faltava em 22 estudos, e neles a taxa ficou em 12,7%. Nos 24 sem essa estimativa, ficou em 21,5% [@baethge2025].

Então a nossa linha no registro fica assim:

| Campo | Conteúdo |
|---|---|
| Valor antigo | 25,4% de citações com problema (2015, 28 estudos) |
| Valor novo | 16,9%, intervalo de 14,1 a 20,0 (2025, 46 estudos) |
| Tipo | Revisão: mais estudos e outro denominador |
| Não significa | Que as citações melhoraram |
| Efeito na aula | Nenhum no conselho: uma em cada seis ainda é motivo para reabrir |
| Quando soubemos | 30/12/2026 |

Repare na quarta linha. Dizer o que a mudança **não** significa evita que o próximo leitor conte a história errada. Heterogeneidade também importa: entre um estudo e outro, a taxa esperada vai de 5% a 46% [@baethge2025]. O valor da sua área pode estar em qualquer ponto dessa faixa.

## Prevemos que mudança pequena tem efeito pequeno
Seis reais parecem pouco. O tamanho da mudança, porém, não diz nada sozinho. O que importa é a distância até o ponto em que a frase final vira.

Na proposta de Iracema, a conclusão "cabe no teto" vira quando o preço passa de $900/40 = 22{,}50$. A folga era de 2,50, ou 12,5%. Um aumento de 12% não mudaria nada. Um de 13% derrubaria a proposta. O preço subiu 30%.

## Prevemos que, sem o número, a ideia cai junto
Parece lógico: se a base some, a crença some. Craig Anderson, Mark Lepper e Lee Ross mostraram que nem sempre. Eles deram a voluntários dois casos curtos que sugeriam uma relação entre gostar de risco e ser um bom bombeiro. Metade das pessoas via a relação positiva, e metade, a negativa. Depois os pesquisadores contaram tudo: os casos eram inventados. A crença sobreviveu ao desmentido. E o que parecia sustentá-la era a **explicação** que as próprias pessoas tinham construído para a relação [@anderson1980].

Pense em como uma proposta é escrita. O 800 aparece na primeira linha. Nas dez páginas seguintes, alguém explica por que guardar tudo é barato, moderno e prudente. Quando o 800 cai, as dez páginas continuam lá, bem escritas, e seguem convencendo.

Duas consequências práticas, que são leitura da aula. Corrija a explicação, e não só o número: marque os parágrafos que só existem porque a conta era 800. E, antes de defender a conclusão antiga com um argumento novo, faça um teste honesto: *se eu tivesse visto 26 desde o começo, teria proposto isto?*

## Prevemos que admitir vai custar caro
Costuma custar menos do que se teme. Em cinco experimentos com 2.420 pessoas do público, o cientista que dizia "parece que eu estava errado" foi considerado mais confiável do que o que recusava ou ficava calado [@evans2025]. São cenários escritos, e não o escritório de Abel, onde alguém perde orçamento. A aula [aula:historiaserro] examina essa pesquisa com calma, inclusive os casos em que ela não vale.

# rodar
## Quanto a conclusão aguenta antes de virar
Iracema refez a conta depois de achar o preço novo. Dá para fazer melhor: calcular **antes** até onde cada entrada pode andar sem derrubar a frase final. Com isso na mão, a releitura vira uma comparação de dois números.

A conta mensal é $c = p \cdot v + t$, com preço $p$, volume $v$ e taxa fixa $t$. A conclusão "cabe no teto" vale enquanto $c \le 900$. Mexa em uma entrada por vez, com as outras paradas:

| Entrada | Valor na proposta | A conclusão vira em | Folga |
|---|---|---|---|
| Preço por TB | 20 reais | 22,50 reais | 12,5% |
| Volume | 40 TB | 45 TB | 12,5% |
| Taxa fixa | 0 | 100 reais | 100 reais |

Essa é a linha que falta em quase toda proposta: *vale enquanto o preço ficar abaixo de 22,50 e o volume abaixo de 45*. Ela responde sozinha à pergunta de entrevista da primeira passada, sobre o número desatualizado.

A tabela tem um buraco. Ela supõe que só uma coisa muda. Se o preço e o volume sobem juntos, na mesma proporção $x$, a conta vira $800(1+x)^2$, e o teto cai em

$$ x = \sqrt{\frac{900}{800}} - 1 \approx 6{,}07\% $$

Cada entrada aguentava 12,5% sozinha. As duas juntas aguentam 6%. É o aviso do exercício da primeira passada em forma de fórmula: duas correções que "cabem" separadas podem não caber somadas.

```svg alt="Gráfico com o preço na horizontal e o volume na vertical; uma curva separa a região em que a conta cabe em 900 da região em que passa; a proposta de 800 está dentro, o ponto de 1.040 está fora e o de 884 fica dentro, colado na curva" legenda="Abaixo da curva amarela, a conta cabe. O ponto azul é a proposta aprovada. O vermelho é o preço novo com 40 TB. O verde é a saída de guardar 34 TB, quase em cima da curva."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M96.4 33.8L101.6 39.1L106.7 44.2L111.9 49.1L117.0 53.9L122.2 58.6L127.3 63.1L132.5 67.5L137.7 71.8L142.8 75.9L148.0 80.0L153.1 83.9L158.3 87.8L163.4 91.5L168.6 95.2L173.8 98.8L178.9 102.2L184.1 105.6L189.2 108.9L194.4 112.1L199.5 115.3L204.7 118.4L209.8 121.4L215.0 124.3L220.2 127.2L225.3 130.0L230.5 132.7L235.6 135.4L240.8 138.1L245.9 140.6L251.1 143.2L256.2 145.6L261.4 148.0L266.6 150.4L271.7 152.7L276.9 155.0L282.0 157.2L287.2 159.4L292.3 161.6L297.5 163.7L302.7 165.7L307.8 167.7L313.0 169.7L318.1 171.7L323.3 173.6L328.4 175.5L333.6 177.3L338.8 179.1L343.9 180.9L349.1 182.6L354.2 184.3L359.4 186.0L364.5 187.7L369.7 189.3L374.8 190.9L380.0 192.5L380.0 230.0L50.0 230.0L50.0 30.0Z" fill="#12302a"/><path d="M96.4 33.8L101.6 39.1L106.7 44.2L111.9 49.1L117.0 53.9L122.2 58.6L127.3 63.1L132.5 67.5L137.7 71.8L142.8 75.9L148.0 80.0L153.1 83.9L158.3 87.8L163.4 91.5L168.6 95.2L173.8 98.8L178.9 102.2L184.1 105.6L189.2 108.9L194.4 112.1L199.5 115.3L204.7 118.4L209.8 121.4L215.0 124.3L220.2 127.2L225.3 130.0L230.5 132.7L235.6 135.4L240.8 138.1L245.9 140.6L251.1 143.2L256.2 145.6L261.4 148.0L266.6 150.4L271.7 152.7L276.9 155.0L282.0 157.2L287.2 159.4L292.3 161.6L297.5 163.7L302.7 165.7L307.8 167.7L313.0 169.7L318.1 171.7L323.3 173.6L328.4 175.5L333.6 177.3L338.8 179.1L343.9 180.9L349.1 182.6L354.2 184.3L359.4 186.0L364.5 187.7L369.7 189.3L374.8 190.9L380.0 192.5" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M50 24V230H384" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="70.625" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="173.75" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="276.875" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="380.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="42" y="197.5" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><text x="42" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="42" y="72.5" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="384" y="272" font-size="15" text-anchor="end" fill="#a9b7c6">preço por TB, em reais</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">volume, em TB</text><path d="M173.75 130.0H287.5" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><circle cx="173.8" cy="130.0" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><circle cx="297.5" cy="130.0" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><circle cx="297.5" cy="167.5" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M173.75 130.0H297.5V167.5"/></circle><text x="161.75" y="136.0" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">800</text><text x="310.5" y="132.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1.040</text><text x="285.5" y="187.5" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">884</text><text x="112" y="212" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">cabe em 900</text><text x="330" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">passa de 900</text></svg>
```

A saída de 34 TB dá 884 reais. Repare no desenho como ela fica perto da curva: a folga é de 16 reais por mês. Com o preço em 26, o teto só comporta 34,6 TB. Quem recomenda essa saída deveria dizer que o próximo aumento, de 48 centavos por TB, derruba tudo outra vez.

## Quantas conclusões viram quando uma fonte cai
A tabela da folga serve para uma conta. E quando a conclusão se apoia em vários estudos? Uma equipe de 2025 mediu isso em medicina, com um experimento natural enorme: o que acontece quando um ensaio clínico usado como prova é retratado.

Chang Xu e colegas acharam 1.330 ensaios retratados e 847 revisões que os somavam. Refizeram 3.902 sínteses sem eles. Em 8,4%, o efeito mudou de lado. Em 16,0%, mudou o veredito estatístico, de significativo para não significativo ou o contrário. Em 15,7%, o tamanho do efeito mudou mais da metade [@xu2025].

Leia o outro lado também: a maior parte ficou de pé. O que separa um grupo do outro? O número de estudos somados. Entre sínteses com 10 estudos e com 20 ou mais, a razão de chances de virar de lado foi de 2,63 [@xu2025]. Uma conclusão com muitos apoios independentes perde um e continua. Uma com dois ou três cai com o primeiro.

Vale o mesmo para uma proposta. A de Iracema tem um único preço, de um único fornecedor. Não há outro apoio. Ela está no grupo frágil, e por isso a releitura na véspera foi tão valiosa.

## O número brasileiro que muda de sinal
A direção de um número é a parte que as pessoas mais lembram. Rafael Cusinato, André Minella e Sabino Pôrto Júnior, no Banco Central, compararam o primeiro anúncio do PIB trimestral com o valor final, entre 1996 e 2008. Em 16% dos trimestres, o sinal estava trocado: crescimento anunciado virou queda, ou o contrário. Em 26%, a revisão foi maior do que o próprio crescimento [@cusinato2010, p. 14-15].

Há um alívio no mesmo estudo. Uma revisão para cima costuma ser seguida por outra para baixo no trimestre seguinte. Quando se soma o ano, parte do vaivém se cancela [@cusinato2010, p. 15]. A lição para quem apresenta: **o número agregado envelhece melhor do que o detalhado**. Se a decisão permite usar o anual, use. A aula [aula:metricadado] mostra o que as mesmas revisões fizeram com a medida usada para decidir juros.

## Qual fonte reabrir primeiro
Uma proposta séria tem dez, vinte fontes, e o tempo não alcança todas. A intuição manda reler a mais velha, ou a que mais muda. As duas erram, porque nenhuma olha para a conclusão.

Para cada fonte, junte quatro palpites: a chance $q$ de ela ter mudado, a chance $r$ de a mudança virar a conclusão, o prejuízo $L$ de seguir com a conclusão errada e o tempo $c$ que a releitura toma. O ganho esperado de reler é $qrL$. Ordene pela razão $qrL/c$, da maior para a menor, e releia nessa ordem até acabar o tempo.

::: demonstracao Por que a razão, e não o ganho
Suponha que as fontes podem ser relidas em parte, uma página por vez, com ganho proporcional ao tempo. Tome um plano que gasta algum tempo na fonte $B$ e deixa sobrar trecho não lido da fonte $A$, com $g_A/c_A > g_B/c_B$, em que $g = qrL$. Passe um pedaço pequeno de tempo $\varepsilon$ de $B$ para $A$. O ganho muda em

$$ \varepsilon\left(\frac{g_A}{c_A} - \frac{g_B}{c_B}\right) > 0 $$

O plano melhorou, então não era o melhor. Logo, no melhor plano, ninguém gasta tempo em uma fonte de razão menor enquanto sobra trecho de uma de razão maior. $\blacksquare$
:::

Fontes de verdade não se releem pela metade. Com fontes inteiras, a ordem pela razão é uma boa regra e pode falhar no fim da lista, quando o tempo que sobra não cabe na próxima. O argumento também supõe que os ganhos se somam, o que deixa de valer quando duas fontes ameaçam a mesma conclusão.

Os quatro palpites são grosseiros, e a ordem costuma resistir a isso. Dobrar o prejuízo de todas as fontes não troca nenhuma de lugar. O que muda a ordem é a relação entre elas, e sobre isso uma equipe consegue conversar: *o câmbio muda todo dia, e alguma vez ele mudou a nossa decisão?*

## De quanto em quanto tempo reabrir
"Reabra sempre" é um conselho impossível. Quem mantém revisões de evidência médica aprendeu isso com dor. A Cochrane começou atualizando quando surgia estudo novo, passou para cada dois anos e acabou decidindo por necessidade e prioridade. O grupo que escreveu o guia de atualização diz com todas as letras que não é possível nem sensato manter tudo atualizado o tempo todo [@garner2016].

Então, quando? Dá para montar um modelo pequeno. Suponha:

- cada releitura custa $c$ (tempo de alguém, em reais);
- a fonte muda ao acaso, em média $\lambda$ vezes por mês;
- depois que ela muda, cada mês sem saber custa $L$.

Você relê a cada $T$ meses. Qual $T$ gasta menos?

::: teorema Intervalo de releitura
Se $\lambda T$ é pequeno, o custo médio mensal é aproximadamente $\dfrac{c}{T} + \dfrac{\lambda L T}{2}$, e o melhor intervalo é
$$ T^{*} = \sqrt{\frac{2c}{\lambda L}} $$
:::

::: demonstracao Primeiro o tempo de erro, depois o mínimo
Chame de $S$ o instante da primeira mudança depois de uma releitura. Com mudanças ao acaso em ritmo constante, $\Pr[S > s] = e^{-\lambda s}$. Dentro de um intervalo de tamanho $T$, o tempo vivido com valor velho é $T - \min(S, T)$. A média de $\min(S,T)$ é a área sob $\Pr[S>s]$ de $0$ a $T$:

$$ \mathbb{E}[\min(S,T)] = \int_0^T e^{-\lambda s}\,ds = \frac{1 - e^{-\lambda T}}{\lambda} $$

O custo por mês, exato, é então

$$ C(T) = \frac{c}{T} + \frac{L}{T}\left(T - \frac{1 - e^{-\lambda T}}{\lambda}\right) $$

Para $\lambda T$ pequeno, $e^{-\lambda T} \approx 1 - \lambda T + \lambda^2T^2/2$, e o parêntese vale cerca de $\lambda T^2/2$. Sobra $C(T) \approx c/T + \lambda L T/2$. Derivando e igualando a zero, $-c/T^2 + \lambda L/2 = 0$, o que dá $T^{*}$. A segunda derivada, $2c/T^3$, é positiva, então é um mínimo. $\blacksquare$
:::

A forma é a mesma do lote econômico de compra, e o problema geral de quando inspecionar algo que falha em silêncio é antigo na engenharia de confiabilidade. O uso aqui é da aula, com números inventados. Veja quanto a aproximação erra:

```python rodar
import math


def custo(T, c, lam, L):
    certo = (1 - math.exp(-lam * T)) / lam
    return (c + L * (T - certo)) / T


def melhor(c, lam, L):
    grade = [t / 100 for t in range(5, 2400)]
    return min(grade, key=lambda T: custo(T, c, lam, L))


c = 15
for nome, lam, L in [
    ("muda 1 vez por ano, erro caro", 1 / 12, 240),
    ("muda 1 vez por ano, erro menor", 1 / 12, 140),
    ("muda 1 vez em 3 anos", 1 / 36, 240),
    ("muda a cada 3 meses", 1 / 3, 240),
]:
    T = melhor(c, lam, L)
    aprox = math.sqrt(2 * c / (lam * L))
    print(f"{nome}: exato {T:.1f}, fórmula {aprox:.1f} meses")
    print(
        f"  custo {custo(T, c, lam, L):.0f} por mês;"
        f" relendo 1 vez por ano, {custo(12, c, lam, L):.0f}"
    )
```

O que o modelo ensina vale mais do que os números:

1. **A raiz quadrada amortece.** Se a fonte passa a mudar quatro vezes mais, o intervalo cai pela metade, e não a um quarto.
2. **O prazo depende do estrago, e não só da idade.** O mesmo preço merece releitura mensal em um contrato grande e anual em um panfleto. Por isso uma regra única da equipe, "preço vale três meses", é um começo e não um fim.
3. **Quem não conhece $\lambda$ não sabe o prazo.** Anote quantas vezes cada fonte mudou desde que você a acompanha. Depois de um ano, você tem uma estimativa sua.

## Reabriu e achou novidade: vale refazer o trabalho?
Ler de novo é barato. Refazer uma análise inteira não é. O grupo de Paul Garner propôs, para revisões médicas, três perguntas em ordem, com permissão para parar em qualquer uma [@garner2016]. Elas viajam bem para uma proposta de tecnologia:

1. **A pergunta ainda importa?** O grupo dá o exemplo de uma revisão sobre um soro que o mundo inteiro já adotou. O tema continua correto e deixou de precisar de resposta. Se a rede de escolas desistiu dos vídeos, o preço novo é curiosidade.
2. **Existe informação nova que conta?** Dados, métodos ou estudos. Uma tabela com outro desenho e os mesmos preços não conta.
3. **Ela mexe no resultado ou na credibilidade?** As duas entram. Um número famoso que ficou de fora pode não mudar a conclusão e, mesmo assim, fazer as pessoas desconfiarem dela.

O grupo recomenda publicar também a decisão de **não** atualizar, com o motivo. Parece burocracia. Pense em quem chega em março, vê uma proposta de novembro e não sabe se ela foi esquecida ou conferida. Uma linha resolve: *relida em 26/12; nada mudou; próxima releitura em fevereiro.*

## Reabrir na hora da decisão
O calendário tem um rival melhor quando a decisão tem data marcada: reabrir **na véspera do compromisso**. Aí a pergunta é outra. Vale gastar $c$ agora se a chance de a conclusão virar, vezes a perda, for maior que $c$.

No contrato de Iracema, a perda de assinar com o preço errado é de 140 reais por mês, ou 1.680 em um ano. Dez minutos de trabalho, digamos 15 reais. A releitura compensa se a chance de o preço ter passado de 22,50 for maior que $15/1.680$, menos de 1%. Com um preço que muda em média uma vez por ano, lido há três meses, a chance de ter havido **alguma** mudança já é de $1 - e^{-3/12} \approx 22\%$. Nem todas passam do limite, mas a conta não fica perto.

É por isso que o conselho cabe em uma frase: **releia por calendário o que fica publicado e releia na véspera o que você vai assinar.** O raciocínio completo, com o valor de uma informação antes da escolha, está em [aula:medirea].

::: limite Onde o modelo falha
Mudanças reais vêm em datas: reajuste em janeiro, lei no fim do ano, tabela nova no congresso do fornecedor. O modelo supõe acaso constante. Quando você conhece o calendário da fonte, use o calendário. E alguns estragos não cabem em $L$: uma dose de remédio, um direito de alguém. Nesses casos, releia sempre.
:::

# linhas
## O que quatro instituições exigem de uma correção
A folha de Iracema tem data, valor velho, valor novo, lugar e efeito. Parece intuição de pessoa cuidadosa. É também, quase item por item, o que organizações que corrigem todos os dias escreveram em suas normas.

| Exigência | ICMJE, revistas médicas | SciELO, revistas da América Latina e outros países | Crossref, registro de artigos | NISO, retratações |
|---|---|---|---|---|
| Aviso próprio, separado do texto corrigido | Sim | Sim, com número de identificação só dele | Sim | Sim |
| O que mudou, em palavras | Sim | Sim, no formato "onde se lia, leia-se" | Tipo da mudança | Motivo recomendado |
| Data | Data de cada mudança | Data de aprovação | A página lida não detalha | Data na primeira página |
| Versão antiga guardada | Todas as anteriores | O original permanece | Registro anterior ligado ao novo | O texto continua lá, com marca |
| Ligação nos dois sentidos | Citação do original | Um aponta para o outro | Sim | Sim, no alto da página |

A tabela é um resumo da aula, feito a partir de [@icmje], [@scielo2025, p. 3-9], [@crossref] e [@niso2024, p. 6-7]. As quatro concordam no essencial: **a correção é um documento, e não uma edição.** A Crossref desaconselha trocar o conteúdo no lugar, sem aviso separado, porque quem baixou o arquivo antes não consegue saber qual versão tem nas mãos [@crossref].

O guia brasileiro traz uma nuance que as outras não mostram. Certos dados precisam mudar **dentro** do original, porque outros sistemas os copiam: nome de autora, instituição, resumo, referência. Já uma tabela ou um parágrafo com erro continua como saiu, e quem conta a mudança é a errata [@scielo2025, p. 4-5]. A regra por trás é boa para qualquer empresa: corrija no lugar o que as máquinas vão ler, e conte ao lado o que as pessoas vão ler. Nos dois casos, com aviso.

O mesmo guia lista o que **não** pede errata: itálico esquecido, erro de letra que não muda o sentido [@scielo2025, p. 3]. Um registro cheio de vírgulas esconde o preço que subiu.

::: exemplo Até o guia de correção precisa de leitura atenta
A capa do guia que lemos diz maio de 2025. O rodapé de cada página diz "Versão agosto 2025". Para citá-lo, anotamos as duas datas e o dia da leitura, 30 de dezembro de 2026. É um caso pequeno do problema desta aula: um documento que mudou, e nem todas as suas partes ficaram sabendo.
:::

## Linhas 1 e 3: a conta e a conclusão são peças separadas
"40 TB a 20 reais" é entrada. "800 reais" é resultado. "Cabe no teto" é conclusão. São três camadas, e cada correção sobe por elas até parar:

- parou na **entrada**: o nome do fornecedor estava escrito errado;
- parou no **resultado**: a taxa de 15 reais levou a conta a 815, e a conclusão ficou;
- chegou à **conclusão**: o preço de 26 derrubou a frase;
- chegou à **decisão**: a assinatura de amanhã precisa ser revista.

A altura em que a mudança para define quem precisa ser avisado, e com que pressa.

| Até onde subiu | O que fazer | Quem avisar | Prazo razoável |
|---|---|---|---|
| Entrada | Corrigir e anotar | Ninguém em especial | Na próxima versão |
| Resultado | Corrigir, anotar, republicar | Quem guarda o número | Alguns dias |
| Conclusão | Refazer a frase | Quem leu a conclusão | No mesmo dia |
| Decisão | Parar e propor saídas | Quem decide e quem é afetado | Antes do próximo ato |

Os prazos são sugestão da aula. O que tem base é a ideia de níveis. O ICMJE usa a mesma escada: erro que não muda direção nem implicação pede correção; erro que derruba resultado e conclusão pode pedir retratação. No meio existe uma saída menos conhecida, a retratação **com republicação**, para engano honesto que muda muito, em trabalho cuja base continua válida [@icmje]. Em uma empresa, é o equivalente de recolher a proposta e entregar outra, com a explicação na primeira página.

## Linha 4: a data de quem leu
A primeira versão desta aula dizia que a data mostrava até quando a proposta antiga estava certa. **Estava errado, e corrigimos em 30 de dezembro de 2026.** A linha 4 traz o dia da leitura. O preço pode ter mudado semanas antes. Uma boa linha separa as duas datas e admite quando uma falta: *lido em 26/12/2026; vigência não informada na tabela.*

## Duas datas em ação: a correção que corrige a correção
Correções também chegam fora de ordem. Suponha que, em 28 de dezembro, o fornecedor responda: o preço foi a 25 em 15 de novembro e a 26 em 1º de dezembro. A folha com duas datas recebe tudo sem apagar nada:

| Linha | Soubemos em | Vale desde | Preço |
|---|---|---|---|
| 1 | 12/11 | não informado | 20 |
| 2 | 26/12 | não informado | 26 |
| 3 | 28/12 | 15/11 | 25 |
| 4 | 28/12 | 1/12 | 26 |

Agora faça três perguntas, e repare que as respostas não se contradizem:

- *Que preço valia em 20 de novembro?* **25**, pela linha 3.
- *Que preço nós achávamos que valia, naquele dia?* **20**, a única linha que existia.
- *Em 27 de dezembro, o que responderíamos sobre 20 de novembro?* **Não sei.** A linha 2 já tinha chegado, sem dizer desde quando.

A terceira resposta é a que protege pessoas. Se alguém perguntar por que a proposta de 12 de novembro usou 20, a folha mostra que naquele dia o preço ainda não tinha mudado. Foi **atualização**, e Iracema não errou. Se a linha 3 dissesse "desde 1º de novembro", teria sido correção. O mesmo registro decide entre as duas, meses depois, sem depender da memória de ninguém.

## Linha 5: anotar o que ficou igual
"Volume: continua em 40 TB" parece desperdício de tinta. Ela diz que alguém **olhou**. Sem essa linha, a pessoa que confere em março não sabe se o volume foi verificado ou esquecido.

Há um segundo motivo, mais lógico. Na demonstração de "A ideia", uma conta de 1.040 admitia três explicações. Afirmar que o volume continua em 40, com a data em que isso foi medido, elimina uma delas.

## Parar de refazer é seguro quando o valor sai igual
A escada tem uma promessa escondida: se a correção parou no resultado, ninguém dali para cima precisa mexer em nada. Isso é verdade sempre?

::: demonstracao A mudança morre onde o valor não muda
Organize a proposta em etapas. Cada valor $x$ é calculado por uma regra fixa, a partir de outros valores: $x = f(y_1, \dots, y_k)$. Uma entrada foi corrigida. Refaça as etapas em ordem, cada uma depois das que a alimentam.

Se, ao refazer, todos os $y_i$ usados por $x$ saíram iguais aos antigos, então $f(y_1,\dots,y_k)$ é igual ao antigo, porque a regra é a mesma. Por indução na ordem das etapas, todo valor cujos caminhos até a entrada corrigida passam por pontos que não mudaram fica como estava. $\blacksquare$
:::

A prova é curta, e as **premissas** é que ensinam. São duas, e cada uma tem um jeito conhecido de falhar.

*Os caminhos estão todos escritos.* No caso das escolas, a taxa de 15 reais levou a conta a 815, e a frase "cabe no teto" continuou. Só que a diretora Neide anotou, no caderno, "sobram 100 reais para legendas". Esse valor também dependia da conta, e não estava na folha. Agora sobram 85.

*A regra é fixa.* Se Abel aprovou porque a conta era "uns 800", a regra dele não era "menor que 900". Era uma sensação, e sensações mudam com 815. Pergunte às pessoas que decidiram que regra elas usaram. Às vezes nem elas sabiam que havia uma.

## Copiar cinco vezes é apostar cinco vezes
O número errado da seção "Quebre de propósito" estava digitado. Cada cópia digitada é uma chance de esquecer. Se a pessoa que corrige acerta cada cópia com 90% de chance, independentemente das outras, acertar todas tem estas chances:

| Cópias do número | Chance de corrigir todas |
|---|---|
| 1 | 90% |
| 3 | 73% |
| 5 | 59% |
| 8 | 43% |

Com cinco cópias, o descuido de uma em dez vira quase um cara ou coroa. O 90% é inventado, e a queda não depende dele. Há dois remédios: ter um lugar só e apontar os outros para ele, que é a aula [aula:umafonte]; ou, quando o slide precisa do número escrito, manter a lista "onde aparecia". O primeiro remédio evita o trabalho. O segundo só o organiza.

## Citar de um jeito que a mudança apareça
Dá para preparar a correção antes de ela existir. Um grupo internacional de dados de pesquisa, a Research Data Alliance, escreveu 14 recomendações para citar dados que mudam. A base são quatro ideias: guardar versões; marcar a hora de cada alteração; guardar a pergunta que gerou o recorte, com a hora em que foi feita; e guardar uma impressão digital do resultado, um código curto que muda se o conteúdo mudar [@rauber2021, p. 2-3].

O grupo pensou em bancos de dados enormes. A versão de escritório cabe em uma linha:

| Recomendação | No banco de dados | Na sua proposta |
|---|---|---|
| Versão | Estados antigos recuperáveis | PDF da tabela de preços na pasta |
| Hora | Cada inclusão e exclusão marcada | "Lido em 26/12/2026, 14h" |
| Pergunta | Consulta guardada | "Linha 'armazenamento padrão', região Sul, preço cheio" |
| Impressão digital | Código do resultado | Os três números vizinhos, copiados junto |

A última linha é um truque manual. Se você anotar, além do 20, os preços das linhas de cima e de baixo, a próxima pessoa descobre em segundos se está na mesma tabela. E a terceira linha resolve a dúvida mais comum: *o preço mudou, ou eu estou olhando para outro produto?*

## Um registro completo, preenchido
Copie e adapte. O caso é o da aula.

```text
CORREÇÃO 03 | proposta "Vídeos de aulas", versão 2
O que mudou        preço por TB: de 20 para 26 reais
Tipo               não sabemos: atualização ou correção
Lido em            26/12/2026, 14h, por Iracema
Vale desde         não informado; pergunta enviada ao fornecedor
Fonte              tabela pública do fornecedor, cópia anexada
Continua igual     volume, 40 TB, medido em 26/12/2026
Conta              40 × 26 = 1.040 reais por mês (era 800)
Conclusão antiga   "cabe no teto de 900"
Conclusão nova     passa do teto em 140 reais por mês
Vira de novo se    preço abaixo de 22,50 ou volume até 34,6 TB
Onde aparecia      slide 4, planilha de custo, e-mail de 12/12
Avisados           Abel (falado, 15h); Neide e mais 3 (e-mail, 16h)
Falta              resposta de 2 pessoas; revisar em 27/12
```

Três campos costumam faltar nos registros reais, e são os que mais ajudam:

- **Cópia anexada.** A página do fornecedor vai mudar de novo. Existe um padrão da internet para pedir a uma página o seu estado em certa data, o Memento, que dá nome ao recurso original, às versões passadas e ao serviço que encontra a versão certa [@rfc7089]. Ele depende de alguém ter guardado o retrato. Guarde o seu.
- **Onde aparecia.** É a lista que evita a correção pela metade do quadro "Quebre de propósito".
- **Falta.** Uma correção sem pendência escrita parece terminada antes de estar.

```svg alt="Quatro degraus subindo: entrada, resultado, conclusão e decisão; uma seta tracejada da taxa de 15 para no segundo degrau e uma seta cheia do preço de 26 chega ao quarto" legenda="Cada correção sobe até parar. A taxa de 15 mexe no resultado, e a frase continua de pé. O preço de 26 chega à decisão. A altura diz quem precisa saber hoje."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="20" y="186" width="88" height="36" rx="5" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="64" y="211" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">entrada</text><rect x="112" y="142" width="88" height="80" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="156" y="167" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">resultado</text><rect x="204" y="98" width="88" height="124" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="248" y="123" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">conclusão</text><rect x="296" y="54" width="88" height="168" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="340" y="79" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">decisão</text><path d="M64 172L64 160L152 116" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="156" cy="114" r="7" fill="#6aaeff"/><text x="20" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">taxa de 15</text><text x="20" y="82" font-size="15" text-anchor="start" fill="#6aaeff">para no resultado</text><path d="M44 172V150L300 22" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="304" cy="20" r="7" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M44 172V150L300 22"/></circle><text x="20" y="20" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">preço de 26</text><text x="20" y="38" font-size="15" text-anchor="start" fill="#fb8b8b">chega à decisão</text></svg>
```

## A conversa com quem já aprovou, frase por frase
Abel disse "isso já estava aprovado". Ele não está sendo teimoso à toa: aprovou em público e vai ter de voltar atrás em público. A ordem das frases ajuda.

1. **O fato, com data.** "Reabri a tabela hoje. O preço é 26, e a proposta usava 20." Sem adjetivo e sem "infelizmente".
2. **O efeito, na unidade que ele usa.** "A conta vai a 1.040. O teto que você aprovou é 900." Abel não aprovou um preço por TB. Aprovou um teto.
3. **O que continua de pé.** "O volume está confirmado, e a necessidade das escolas não mudou." Quem ouve uma correção costuma supor que tudo caiu.
4. **As saídas, com o custo de cada uma.** Duas ou três, e a sua recomendação.
5. **O próximo ato e a hora.** "Preciso da sua escolha até as 17h, porque a assinatura é amanhã."

Falta uma frase que muita gente esquece: **"a sua decisão foi boa com o número que eu dei"**. Se ela for verdadeira, diga. Ela separa a escolha de Abel, que estava certa, da entrada que mudou. E deixa a porta aberta para ele concordar sem se desmentir.

Se a resposta for "deixe como está", registre a conversa: o que foi informado, a quem, quando, e o que a pessoa decidiu. Não é ameaça. É a mesma folha, com mais uma linha. Discordar e seguir com a decisão tem uma aula própria, [aula:discordar].

## O registro também serve para quem escreve programas

A mesma folha tem parentes técnicos. O registro de decisões de arquitetura guarda a decisão antiga e aponta para a que a substituiu, em vez de apagar: veja [aula:adrvivo]. O histórico de versões do código diz quem mudou o quê, e nem sempre diz por quê: veja [aula:rastrearmudanca]. Nenhum dos dois avisa quem usou o valor. Essa parte continua sendo trabalho de gente.

# quebre
## A correção que ninguém anuncia
O exemplo da primeira passada tem um parente pior: a correção feita por inteiro, certa, e **em silêncio**. O número fica bom e o histórico fica falso.

René Aquarius e colegas procuraram esse comportamento em artigos científicos já publicados. Encontraram 131 que tinham sido alterados sem nenhum aviso, entre 2005 e 2024. Em 92, o que mudou foi o conteúdo: figuras, dados, texto. Quatro receberam depois um aviso oficial, e 11 acabaram retratados [@aquarius2025]. Esse número não é uma taxa. Os autores juntaram casos que eles e outras pessoas já tinham notado, e uma alteração perfeita não deixa rastro. É um piso.

Por que é tão ruim, se o valor final está certo? Porque quem leu antes e quem leu depois passam a discordar sem saber o motivo. E porque some a informação mais útil para a próxima pessoa: *aqui já houve um problema*. Os autores notam que um leitor futuro examinaria com menos rigor um trabalho cujos defeitos foram apagados [@aquarius2025].

## A nota que corrigiu sem dizer que houve erro
O relatório de 2007 do painel do clima da ONU, o IPCC, dizia em um dos volumes que as geleiras do Himalaia tinham probabilidade muito alta de sumir até 2035. A frase estava errada. Como ela passou por revisores e editores é contado em [aula:avaliarfonte]. Aqui interessa o que aconteceu **depois**.

O erro virou notícia. O painel levou mais de um mês para publicar uma nota. Um comitê independente, montado pelas academias de ciências a pedido da ONU, leu essa nota e registrou o defeito: ela não dizia se tinha havido erro nem se sairia uma errata [@iac2010, p. 54]. O comitê apontou causas comuns em qualquer organização. A vaga de comunicação estava aberta. A equipe que escreveu o volume já tinha sido desfeita. Ninguém tinha poder claro para aprovar uma correção pequena entre duas reuniões anuais. A recomendação incluiu um comitê executivo com autoridade para isso [@iac2010].

Compare com outros erros do mesmo relatório. Quando vieram as queixas seguintes, o painel respondeu mais depressa, ora explicando por que a notícia estava errada, ora admitindo o engano [@iac2010, p. 55].

A conclusão geral sobre a ação humana no clima não dependia da frase das geleiras, e muitos cientistas disseram isso. Ainda assim, o comitê relata pesquisas de opinião com queda da confiança no período [@iac2010, p. 2]. Não dá para saber quanto dessa queda veio do erro, quanto da nota e quanto de outra polêmica da mesma época.

**Três perguntas para a sua equipe**, tiradas desse caso: quem pode aprovar uma correção hoje, sem esperar reunião? Quem responde quando a equipe que escreveu já não existe? A nossa nota usa a palavra "erro" quando houve erro?

## O e-mail de agosto que ainda valia em dezembro
Em 2006, uma propriedade rural na Escócia procurava quem arrendasse um terreno de caça de aves. Um administrador escreveu um e-mail em agosto com a estimativa da população de aves, para tranquilizar um interessado. As contagens tinham sido feitas nas áreas mais povoadas, e a estimativa saiu muito acima da realidade. O interessado desistiu.

Outro apareceu. O mesmo e-mail foi repassado a ele em outubro. Ele criou uma empresa para fazer o negócio, e o contrato foi assinado entre dezembro e janeiro. A população de aves era bem menor do que a prometida.

Os tribunais anteriores acharam que a empresa não podia reclamar: quando o e-mail foi enviado, ela nem existia. Em 2014 a Suprema Corte do Reino Unido decidiu o contrário. Uma afirmação feita para convencer alguém a fechar um contrato **continua sendo feita** até a assinatura, salvo se for retirada ou se a outra parte descobrir a verdade. Quem afirmou segue responsável pela exatidão [@cramaso2014, parágrafos 16 a 30]. O juiz lembra que a regra alcança também a frase que era verdadeira quando dita e deixou de ser antes do contrato [@cramaso2014, parágrafo 22].

Leia de novo a tarde de Iracema com essa ideia. O slide de novembro dizia "cabe no teto". Enquanto ninguém o retira, ele continua dizendo.

No Brasil, o Código Civil chega perto por outro caminho. Os contratantes devem guardar probidade e boa-fé na conclusão e na execução do contrato (artigo 422). E o silêncio **intencional** sobre um fato que a outra parte ignora é omissão dolosa, se ficar provado que sem ele o negócio não teria sido feito (artigo 147) [@codigocivil]. Para companhias abertas, a Comissão de Valores Mobiliários inclui a modificação de projeções já divulgadas entre os exemplos de fato que pode ser relevante, e pode mandar corrigir ou republicar uma informação [@cvm44, art. 2 e 3].

::: limite Isto não é orientação jurídica
O caso escocês trata de contrato entre partes, e não de um slide interno. Países diferem. Se uma afirmação sua antiga pode ter levado alguém a assinar, procure uma pessoa advogada antes de escrever a correção.
:::

## Julgar a decisão de ontem com o número de hoje
Há uma injustiça que a correção torna possível. Em dezembro, com o 26 na tela, alguém pergunta: "como vocês aprovaram uma proposta que não cabia no teto?". Em novembro ela cabia.

Croushore e Stark montaram a coleção de safras justamente porque esse erro era comum na pesquisa. Testava-se um método de previsão com os dados já revisados, que ninguém tinha na época, e concluía-se algo sobre a qualidade dele. O aviso dos autores é ter muito cuidado ao escolher qual safra será chamada de "realidade", porque definições e métodos mudam entre elas [@croushore2000, p. 11].

Para avaliar uma **decisão**, use o número que existia no dia. Para avaliar a **situação**, use o melhor número de hoje. Uma reunião que mistura os dois castiga quem decidiu bem com dado ruim e absolve quem decidiu mal e teve sorte. A folha de correções é o que permite separar as duas conversas, e por isso ela protege também quem aprovou. Diga isso a Abel.

## Quase todo mundo guarda a dúvida para si
Em um questionário anônimo com 316 cientistas, 44% disseram ter perdido a confiança em pelo menos um achado seu. Só 17% desses casos eram públicos. A amostra não representa todos os cientistas, e os autores avisam disso [@rohrer2021]. O projeto que gerou os dados está em [aula:historiaserro]. Aqui interessam os motivos do silêncio, porque cada um pode ser resolvido por desenho:

| Motivo declarado | Quantos | O que a sua equipe pode mudar |
|---|---|---|
| Não tinha certeza suficiente | 68% | Aceitar registro com "ainda investigando" |
| Achou desnecessário, pouca atenção | 46% | Escrever antes o que merece aviso |
| Não queria magoar colegas | 33% | Falar do número, e não de quem digitou |
| Não havia lugar para publicar | 25% | Ter uma página fixa de correções |
| Não sabia como dizer | 25% | Ter um modelo pronto, como o desta aula |

Repare que quase nada nessa lista pede coragem. Pede um formulário e uma combinação.

## Quem se corrige paga menos do que quem é corrigido
Susan Lu e colegas acompanharam o que acontece com os trabalhos **anteriores** de um autor depois que um artigo dele é retratado. As citações a eles caem, em média, 6,9% ao ano, comparadas às de trabalhos parecidos. Quando os próprios autores comunicaram o erro, essa perda não apareceu [@lu2013].

É um dado animador, com uma armadilha. Só 21,9% das retratações eram autodeclaradas [@lu2013]. Quem se denuncia pode ser diferente em outras coisas: erro mais leve, reputação mais sólida, revista melhor. O estudo compara, não sorteia. A leitura segura é que a autocorreção **anda junto** de um dano menor.

No Brasil, Priscila Rubbo examinou 238 retratações da área de engenharia na base Web of Science. Na maioria dos casos, quem retratou foram os editores, de um a dois anos depois da publicação [@rubbo2018]. Entre os 1.330 ensaios clínicos de Xu, só 9,2% das retratações partiram dos autores [@xu2025]. A correção espontânea é a exceção em toda parte onde foi medida.

## Corrigir os outros custa caro, e a conta vai para quem reclama
David Allison e colegas passaram 18 meses tentando consertar erros graves em artigos de nutrição e obesidade. Trataram de mais de 25 e pararam: faltava tempo. Uma revista levou 11 meses para decidir. Outras cobravam para publicar a carta que apontava o erro; em um caso, 1.716 dólares [@allison2016]. É um relato de experiência, de um grupo só, e não uma medida do sistema.

Nos jornais acontece coisa parecida. Em 2.700 reportagens de diários americanos, só uma em cada dez pessoas que notaram um erro sobre si avisou a redação. Muitas achavam que a correção não adiantaria, ou temiam represália [@maier2007].

Se poucas correções chegam até você, há duas explicações: o seu trabalho é ótimo, ou reclamar dá trabalho. Um canal com nome, prazo e resposta permite descobrir qual das duas vale.

## Quem paga pela correção raramente é quem errou
A primeira passada pergunta quem paga: os vídeos, o orçamento ou o prazo. Vale insistir, porque toda correção redistribui custos.

Na saída de guardar 34 TB, quem paga são as pessoas dos vídeos cortados. Se a escolha for "os menos assistidos", saem primeiro as aulas da escola pequena, a disciplina com poucos alunos, o vídeo com legenda para quem não ouve. Cada um deles tem poucas visualizações pelo mesmo motivo que o torna necessário. A conta de 884 reais não mostra isso.

Há também o custo de ser quem avisa. A estagiária que acha o preço errado e a diretora que o acha têm o mesmo dado e recebem reações diferentes. Se só pessoas com cargo conseguem abrir uma correção, os erros vistos de baixo ficam onde estão.

Três cuidados cabem na folha. Escreva **quem é afetado** ao lado de quem decide. Ouça essa pessoa antes de escolher a saída, e não depois. E aceite correção sem perguntar o cargo de quem a trouxe.

## O assistente que aprendeu a versão errada

Uma correção alcança quem volta à fonte. E quem pergunta a um modelo de linguagem, treinado com cópias?

Sébastien Gracia mediu isso em outubro de 2026 com um material raro: textos com versão errada e versão certa **oficiais**. São as correções de leis da União Europeia, os erros reconhecidos em padrões da internet e os artigos retratados. Em um conjunto público de leis usado para treinar modelos, 95,5% das 2.082 correções que podiam ser testadas não tinham chegado: o texto continuava como saiu da primeira vez [@gracia2026].

Depois ele perguntou a cinco modelos sobre 59 erros corrigidos. Quando a resposta escolhia um lado, trazia a versão errada em 45% das vezes. Uma única resposta, em 295, disse que não sabia. Aí vem a parte útil. Com as duas versões na tela, sem rótulo, os modelos acertavam 53%, quase uma moeda. Quando cada versão trazia **a data e a palavra que indica correção**, os quatro modelos maiores acertaram de 99% a 100% [@gracia2026].

Há motivos para cautela. É um texto sem revisão por pares, de um autor só, ligado a uma empresa. Quem julgou as respostas foi outro modelo, e a mais frequente classe de erro é a mais discutível. O autor diz tudo isso, e também que não provou que as respostas vieram daqueles dados.

Um estudo revisado aponta na mesma direção. Mike Thelwall e colegas pediram a um modelo que avaliasse 217 artigos retratados ou com problema sério, 30 vezes cada. Nenhum dos 6.510 relatórios mencionou a retratação [@thelwall2025].

Tire daí uma razão nova para uma regra velha. Data e tipo da mudança, escritos **junto do número**, ajudam pessoas e máquinas. Um painel com o valor certo e sem história deixa o assistente da empresa no cara ou coroa. O que declarar quando um assistente ajudou você está em [aula:usoia].

## Corrigir demais também quebra
Existe o excesso oposto. Uma equipe que republica o relatório a cada oscilação ensina as pessoas a esperar a próxima versão, e a não usar nenhuma. No estudo de Croushore e Stark, trocar o dado da época pelo dado revisado mudava muito uma previsão isolada. Na média de períodos longos, a qualidade das previsões quase não dependia da safra [@croushore2000, p. 15].

A saída vem de quem publica muito: **datas fixas para revisões, e aviso imediato só para erro**. O leitor sabe quando esperar mudança normal. Fora do calendário, a mudança chama atenção, como deve.

E a própria correção pode errar. Se o 26 que Iracema viu fosse de outra categoria de armazenamento, ela teria derrubado uma proposta boa. A folha com fonte e cópia anexada protege nos dois sentidos: permite desfazer.

# agora
## Exercícios, da classificação à demonstração
::: exercicio 1. Que tipo de mudança é?
Classifique cada caso em correção, atualização, revisão ou retirada. Diga que informação falta, se faltar.
1. A população do bairro era 41 mil pela estimativa; o censo contou 38 mil.
2. O salário mínimo do documento é o do ano passado.
3. A planilha somou uma linha a menos.
4. O estudo que sustentava o ganho de 30% foi retratado por dados inventados.
5. O preço na proposta é 20; a tabela de hoje mostra 26.
:::
::: solucao
1. Revisão: a estimativa era o melhor disponível, e chegou contagem. 2. Depende da data do documento. Se foi escrito no ano passado, atualização; se foi escrito agora, correção. 3. Correção: dava para saber no dia. 4. Retirada: não entra outro número no lugar, e a frase que dependia dele sai. 5. Não dá para dizer sem a data de vigência. Quem respondeu "atualização" supôs o que não estava escrito.
:::

::: exercicio 2. Ache o ponto em que a frase vira
Uma migração vai consumir 320 horas a 150 reais, mais uma licença de 12.000. O teto é 65.000, e a proposta diz "cabe". Calcule o limite de cada entrada, com as outras paradas. Depois, quanto as horas e o valor da hora podem subir **juntos**, na mesma proporção?
:::
::: solucao
A conta dá $320 \times 150 + 12.000 = 60.000$. Folga de 5.000.
- Horas: $(65.000 - 12.000)/150 = 353{,}3$, ou 10,4% a mais.
- Valor da hora: $53.000/320 = 165{,}63$, também 10,4%.
- Licença: $65.000 - 48.000 = 17.000$, ou 41,7% a mais.
- Horas e valor juntos: $48.000(1+x)^2 = 53.000$, então $x = \sqrt{53/48} - 1 \approx 5{,}1\%$.

A licença é a entrada mais comentada nas reuniões e a que menos ameaça a conclusão.
:::

::: exercicio 3. Escolha o que reabrir primeiro
Você tem uma hora antes da reunião e três fontes para reler, 30 minutos cada. A chance de cada uma ter mudado, e a chance de a mudança virar a conclusão se houver, são palpites da equipe.

| Fonte | Mudou? | Se mudou, vira a conclusão? |
|---|---|---|
| Preço do fornecedor | 40% | 50% |
| Volume medido | 30% | 10% |
| Câmbio do dia | 90% | 5% |

Quais duas você relê? O que o câmbio ensina?
:::
::: solucao
Multiplique: preço $0{,}4 \times 0{,}5 = 20\%$; volume $3\%$; câmbio $4{,}5\%$. Releia o preço e o câmbio. O câmbio quase sempre muda, e por isso parece urgente. O preço muda menos e ameaça mais. Se os três estragos possíveis tiverem tamanhos diferentes, multiplique também pelo prejuízo. E diga na reunião que o volume não foi relido.
:::

::: exercicio 4. Conserte o aviso
Reescreva: *"Atualizamos o relatório. Favor desconsiderar versões anteriores."*
:::
::: solucao
Uma resposta possível: *"Corrigimos a página 3 do relatório de custos. O preço por TB era 20 e é 26; o erro foi nosso, copiamos uma tabela antiga. A conta mensal passa de 800 para 1.040 reais e fica acima do teto de 900. Se você usou os 800 em algum pedido, ele precisa ser refeito. A versão antiga continua na pasta, marcada. Dúvidas até quinta com Iracema."*

O original esconde cinco coisas: o que mudou, quanto, por quê, o que fazer e com quem falar. E a palavra "atualizamos" disfarça uma correção.
:::

::: exercicio 5. Demonstre a regra do intervalo
No modelo de releitura, mostre que, no melhor intervalo aproximado, o gasto com releituras é igual ao gasto com erro não percebido. Depois calcule $T^{*}$ para $c = 30$, $\lambda = 1/6$ por mês e $L = 500$ por mês, e diga por que desconfiar do resultado.
:::
::: solucao
Em $T^{*} = \sqrt{2c/(\lambda L)}$, a primeira parcela vale $c/T^{*} = \sqrt{c\lambda L/2}$. A segunda vale $\lambda L T^{*}/2 = \sqrt{c \lambda L/2}$. São iguais. Se na sua equipe uma das duas é muito maior que a outra, o intervalo está errado, mesmo que você não conheça $\lambda$ com precisão.

Com os números, $T^{*} = \sqrt{60 \cdot 6/500} \approx 0{,}85$ mês, uns 26 dias. Desconfie porque $\lambda$ é um palpite e porque o modelo supõe mudanças ao acaso. A raiz ajuda: se $\lambda$ for na verdade o dobro, o intervalo certo cai para 18 dias, e não para 13.
:::

::: exercicio 6. Duas mudanças que se escondem
Mostre com números que duas correções podem deixar o total igual e, mesmo assim, a proposta errada. O que isso diz sobre conferir só o total?
:::
::: solucao
Preço de 20 para 25, volume de 40 para 32: $25 \times 32 = 800$, o mesmo total. A frase "cabe no teto" continua certa. Mas oito TB de vídeos ficaram fora, e a promessa às escolas era guardar 40. Em geral, qualquer par com $p \cdot v = 800$ passa na conferência do total. Conferir o total testa uma equação com duas incógnitas. Confira as entradas.
:::

## Um caso de qualificação: as cestas de janeiro
O município fictício de Serra Clara vai contratar cestas de alimentos por 12 meses. Você escreveu a nota técnica em 10 de novembro: **1.200 famílias, 85 reais por cesta, 1.224.000 reais por ano, dentro do teto de 1.300.000**. O jornal local publicou esse valor. A assinatura é depois de amanhã. Hoje, ao reabrir as fontes, você encontra:

- um e-mail do fornecedor, **de 28 de outubro**, com o preço de 92 reais, que ninguém tinha aberto;
- o cadastro social com 1.350 famílias, em 20 de dezembro;
- um aviso da equipe do cadastro: de 60 a 130 registros podem estar repetidos;
- um pedido da secretaria: "não mexa em nada até a assinatura".

**Tarefa.** Em até duas páginas: (a) classifique cada mudança; (b) refaça a conta com a faixa de incerteza; (c) diga o que é preciso saber antes de assinar e o que pode esperar; (d) escreva o aviso ao jornal, em três frases; (e) responda à secretaria.

::: solucao
**(a)** O preço é **correção**: a informação estava na caixa de entrada antes da nota. O cadastro é **atualização**: em novembro havia 1.200, em dezembro há mais. A faixa de repetidos é **revisão** em andamento.

**(b)** Tirando os repetidos, são de 1.220 a 1.290 famílias.

| Preço | 1.220 famílias | 1.290 famílias |
|---|---|---|
| 85 | 1.244.400 | 1.315.800 |
| 92 | 1.346.880 | 1.424.160 |

Com 92 reais, o teto cai em **toda** a faixa, e cairia até com as 1.200 famílias antigas, que dariam 1.324.800. O preço decide sozinho. Os repetidos não mudam o veredito; mudam o tamanho do pedido de verba.

**(c)** Antes de assinar: confirmar por escrito se 92 ainda vale. Pode esperar: a limpeza final do cadastro. Quem propôs adiar tudo até o cadastro ficar perfeito escolheu a incerteza errada.

**(d)** *"A nota de 10 de novembro trazia um erro nosso: o preço da cesta é 92 reais, e não 85. Com ele, o custo anual passa do teto de 1.300.000 reais. Publicaremos a nota corrigida, com a conta aberta, até sexta-feira."* Sem o número final, porque ele ainda não existe.

**(e)** Não há uma única resposta certa. Uma defensável: *"Não vou alterar a nota sem registro, e não posso deixar que ela sustente a assinatura. Levo hoje três saídas: pedir verba, negociar o preço ou começar com 1.170 famílias e regra pública de prioridade."* Outra, também defensável, adia a assinatura por uma semana e paga cestas avulsas em janeiro. As duas dizem quem fica sem comida, e isso é obrigatório.
:::

| Critério | Insuficiente | Bom | Excelente |
|---|---|---|---|
| Classificação | Chama tudo de atualização | Separa preço e cadastro | Usa a data do e-mail para mostrar que era erro |
| Conta | Um número só | Mostra a faixa | Mostra que o preço decide sozinho |
| Prioridade | Espera ter tudo | Separa o que decide | Diz o custo de esperar, em cestas |
| Aviso | "Atualizamos o valor" | Diz valor antigo e novo | Admite o erro sem inventar o total final |
| Pressão | Obedece ou acusa | Recusa e explica | Recusa, oferece saídas e registra o pedido |
| Pessoas | Não aparecem | Citadas | A saída diz quem espera, por quanto tempo e com que regra |

## Na entrevista: contar uma correção em um minuto
Quem entrevista costuma perguntar por um número que mudou. A resposta tem cinco partes, na mesma ordem da folha: *o que eu tinha dito, o que encontrei, o que a mudança fez com a conclusão, a quem contei e o que passei a fazer diferente.*

Com o caso da aula: "Propus guardar 40 TB por 800 reais ao mês. Na véspera, reabri a tabela e o preço tinha ido de 20 para 26. A conta passou do teto. Avisei a diretoria no mesmo dia, com duas saídas prontas. Desde então, toda proposta minha traz o preço em que a conclusão vira."

São uns 30 segundos. Se perguntarem mais, você tem a folha. Contar um erro com mais profundidade é assunto de [aula:historiaserro].

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em relatórios públicos republicados, quantas mudanças de número vêm com aviso, e quantas mexem na conclusão?

**Método.** Estudo documental. Escolha antes uma lista de 40 a 60 relatórios de órgãos que publicam em PDF, com cópias em um arquivo da internet. Compare a primeira versão com a atual. Duas pessoas classificam cada mudança, sem conversar, pela escada da aula: entrada, resultado, conclusão, decisão.

**Dado.** Pares de versões, com data de captura. Registre também os pares idênticos: são o denominador.

**Análise.** Proporção de mudanças sem aviso, com intervalo de confiança. Concordância entre as duas pessoas. Compare órgãos que têm página de erratas com os que não têm.

**Ameaças à validade.** O arquivo guarda mais as páginas visitadas. Uma mudança entre duas capturas não aparece. Órgãos com página de erratas podem ser mais cuidadosos em tudo, então a comparação não prova que a página causa o cuidado.

**Ética.** Avise cada órgão antes de publicar um caso, com prazo para resposta. É a regra que você está pedindo a eles.

# lembrar
## O que está firme e o que é escolha
**Firme.** Páginas citadas mudam com frequência [@jones2016]. Citar errado é comum, mesmo entre especialistas, e não melhorou nas últimas décadas na medicina [@baethge2025]. Conclusões com poucos apoios viram mais quando um apoio cai [@xu2025]. Estes são resultados medidos, cada um na sua área.

**Provável.** Admitir o erro costuma proteger a confiança mais do que negar, em experimentos com cenários [@evans2025]. Falta testar onde há dinheiro e hierarquia.

**Escolha.** Os quatro nomes, a escada de quatro degraus e os prazos de aviso são desta aula. Outra equipe pode cortar diferente. O que não muda é a necessidade de haver um corte combinado antes, e não na hora do aperto.

## Debates que continuam
**Trocar no lugar ou publicar ao lado?** A Crossref prefere o documento separado [@crossref]. O ICMJE pede os dois: aviso e versão nova, com as antigas guardadas [@icmje]. O SciELO divide por tipo de dado [@scielo2025, p. 4-5]. Os três casos supõem um texto com fim. Um painel que muda todo dia não tem "versão publicada", e o registro precisa virar parte do dado. É o caminho de [aula:saldoreal].

**Corrigir tudo ou deixar o passado?** O ICMJE admite que, em trabalhos com mais de dez anos, um editor pode decidir razoavelmente que a correção não se justifica: as pessoas e os dados sumiram e o efeito é menor [@icmje]. A objeção é forte: uma fonte antiga e muito usada pode causar mais dano do que uma nova e esquecida. O critério da aula seria o uso, e não a idade.

**Corrigir aumenta a confiança de quem?** Os experimentos com cientistas são otimistas [@evans2025]. Um levantamento com cidadãos suecos sobre notícias é menos: há pouca tolerância a erros, e só quem já confia na imprensa aprecia as correções [@karlsson2016]. As duas coisas podem conviver. No primeiro caso, as pessoas julgavam alguém que elas não conheciam, comparado a outro que negava. No segundo, falavam de uma instituição sobre a qual já tinham opinião. Se a sua equipe já é vista com desconfiança, não conte com o aviso para consertar a relação. Avise porque alguém pode estar usando o número.

**Quem deve pagar?** Hoje paga quem encontra o erro, em horas e às vezes em taxas [@allison2016]. Uma empresa pode inverter isso com uma regra barata: quem aponta um erro com evidência recebe resposta em dois dias e aparece nos agradecimentos.

## Três perguntas abertas
::: aberto Avisar do limite antes evita o apego ao número?
**Por que está aberta:** os estudos lidos aqui examinam a correção depois do erro. Não encontramos, nesta busca, um teste do aviso prévio "a conclusão vira em 22,50" em decisões de empresa.
**Método:** sortear equipes que recebem a mesma proposta, metade com a linha do limite. Semanas depois, mudar o preço.
**Dado:** quantas refazem a conclusão, em quanto tempo, e quantas defendem o número antigo.
**Ameaça:** em exercício, ninguém perde o emprego por insistir.
**O que mudaria a aula:** se a linha não fizer diferença, ela vira cortesia, e não proteção.
:::

::: aberto Quantas correções nunca chegam a existir?
**Por que está aberta:** o trabalho sobre alterações silenciosas reúne casos achados, sem taxa [@aquarius2025], e o questionário sobre perda de confiança usou uma amostra que não representa os cientistas [@rohrer2021].
**Método:** guardar cópias diárias de uma amostra sorteada de páginas e comparar por um ano.
**Dado:** mudanças com e sem aviso, por tipo.
**Ameaça:** mudanças de formato parecem mudanças de conteúdo; é preciso leitura humana.
**O que mudaria a aula:** uma taxa muito baixa tornaria o prazo de releitura menos urgente do que o cuidado ao copiar.
:::

::: aberto Uma pessoa retira a crença ou só acrescenta a nova?
**Por que está aberta:** a teoria lógica diz como um agente racional deveria mudar [@agm1985; @oliveira2016]. Pessoas costumam guardar o antigo ao lado do novo, como discute [aula:posmortemdado].
**Método:** dar um número, corrigi-lo e, dias depois, pedir decisões que dependem dele sem citá-lo.
**Dado:** quantas decisões usam o valor antigo, com e sem a explicação do motivo da mudança.
**Ameaça:** lembrar do teste muda o comportamento.
**O que mudaria a aula:** se a explicação do motivo ajudar muito, o campo "tipo" passa a ser o mais importante da folha.
:::

## O que faria esta aula mudar de conselho
Ela aconselha a registrar, refazer a conclusão e avisar. Mudaria se um estudo com equipes de verdade mostrasse que avisos frequentes fazem as pessoas ignorarem os graves. Nesse caso, o conselho seria avisar menos, com um limiar escrito, e publicar o resto em uma página que ninguém é obrigado a ler. A própria aula já mudou duas vezes por reabrir fontes: o número das citações erradas e a frase sobre a data. As duas mudanças estão contadas no texto, e não escondidas.

## Leve isto para a segunda-feira
1. Abra a sua última proposta. Escreva embaixo da conclusão: *vira se...*
2. Ache a fonte do número mais importante e leia de novo, hoje. Anote a data da leitura e a de vigência.
3. Procure esse número em outros três lugares: slide, planilha, e-mail.
4. Combine com a equipe quem pode aprovar uma correção sem reunião.
5. Crie a página de correções **antes** de precisar dela. A primeira linha pode ser pequena.

**Quando não usar tudo isto.** Um rascunho que só você leu não precisa de registro: conserte e siga. Um texto com letras trocadas também não. E se o número antigo não sustentou nenhuma decisão, uma linha com data é suficiente. O cuidado cresce com o estrago possível.
