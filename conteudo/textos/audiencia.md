# ideia
## O público de uma mensagem é quem vai agir com ela, e não quem está na lista de envio
A primeira passada disse para começar pela resposta que a pessoa procura e pela decisão que cabe a ela. Falta dizer quem é essa pessoa, porque a palavra "público" esconde pelo menos quatro.

Há quem **recebe** a mensagem. Há quem **decide** com ela. Há quem **repete** o que leu para outros, como Zilda faz no balcão. E há quem **sofre o efeito** e nunca é avisado, como a passageira que chega à noite para recarregar. Os quatro raramente são a mesma pessoa. A lista de envio só mostra o primeiro.

::: definicao Público, nesta aula
Um grupo de pessoas que toma a mesma decisão, ou faz a mesma ação, a partir dos mesmos fatos. Duas pessoas do mesmo departamento que decidem coisas diferentes são dois públicos. Duas de áreas distantes que farão a mesma coisa são um só.
:::

A definição é da aula. Ela tem uma consequência prática: a pergunta "quem vai ler?" vem depois da pergunta "o que muda no dia de cada pessoa, se isto for verdade?". Cargo, idade e formação ajudam pouco quando se sabe a decisão. E enganam quando ocupam o lugar dela.

O mesmo cuidado aparece na pesquisa sobre arquitetura de software. Satrio Rukmono e colegas entrevistaram 17 profissionais que explicam sistemas ou que precisam entendê-los. Quem explica tende a falar da parte técnica e a supor que o contexto do negócio é conhecido ou pouco importante. Quem ouve pede o porquê antes do como [@rukmono2025, p. 14]. Os dois lados falam do mesmo sistema. O que falta é a pergunta do outro.

## Duas tradições: o público que existe e o público que o texto cria
A retórica trata do assunto há mais de dois mil anos, e a pesquisa sobre escrita no trabalho o retomou no século XX. Uma parte dela pensa no público como **gente de carne e osso**: existe antes do texto, tem um cargo, uma dúvida e uma pressa, e dá para perguntar. Outra parte pensa no público como **um papel que o texto oferece**. Ao escrever "aprovem até sexta", Marta trata a diretoria como quem decide. Ao escrever "para conhecimento", trata as mesmas pessoas como quem assiste.

Rachel Spilka foi ver como isso acontece no trabalho. Acompanhou sete engenheiros que escreviam para vários públicos ao mesmo tempo. Nos casos mais bem-sucedidos, a conversa com os leitores foi o principal meio de adaptar o texto [@spilka1990]. Lemos só o resumo desse estudo. Ele aponta para a primeira tradição: o público se descobre conversando.

A segunda tradição corrige um exagero da primeira. Perguntar à diretoria o que ela quer saber pode render "me diga se está tudo bem". A resposta é sincera e coloca a diretoria no papel de quem é tranquilizado. Se a decisão das seis semanas é dela, a mensagem precisa oferecer outro papel. Por isso a pergunta de Marta na primeira passada foi "o que você precisa resolver com isto?", e não "o que você gostaria de saber?".

| Pergunta | O que costuma vir | O que ela descobre |
|---|---|---|
| O que você quer saber? | Uma lista longa, ou "se está tudo bem" | Preferência |
| O que você precisa resolver? | Um verbo e uma data | Decisão |
| O que vão lhe perguntar depois? | A pergunta de outra pessoa | O público seguinte |
| O que faria você parar tudo? | Um limite | O fato que não pode faltar |

A terceira pergunta é a que mais rende para quem está no meio do caminho. Zilda não decide nada sobre a migração. Ela precisa de uma frase que aguente ser repetida cinquenta vezes.

## O que pode mudar e o que não pode
Adaptar é uma palavra larga. Cabe nela escolher a ordem, e cabe também esconder o custo. Vale separar o que se mexe em três camadas.

**Ordem.** Qual fato vem primeiro. Muda sempre que a decisão muda.

**Palavras e detalhe.** "Idempotente" para a engenharia, "não paga duas vezes" para o balcão. Muda conforme o que a pessoa já sabe. A técnica de trocar as palavras sem perder exatidão é assunto de [aula:doisleitores].

**Seleção.** Quais fatos entram. É a camada perigosa. Deixar de fora o que não serve é um favor. Deixar de fora o que mudaria a decisão é tomar a decisão no lugar da pessoa.

A regra que separa os dois casos cabe em uma frase, e a seção "Linha a linha" vai demonstrá-la: **uma omissão só é inofensiva quando a pessoa faria a mesma coisa se soubesse.**

::: exemplo O custo, visto por três públicos
Os 90 mil da migração mudam a decisão da diretoria. Não mudam o que Zilda diz no balcão. Podem mudar o trabalho da engenharia, se o orçamento limitar as horas extras. O mesmo número é obrigatório em um texto, dispensável em outro e discutível no terceiro. Ninguém descobre isso olhando para o número. Descobre olhando para a ação.
:::

## Uma lei brasileira já exigiu duas versões do mesmo fato
O exemplo mais bem documentado de adaptação ao público está dentro de uma caixa de remédio. Em 2009, a Anvisa determinou que todo medicamento tenha duas bulas: uma para o paciente e outra para o profissional de saúde [@anvisa2009, art. 6º, § 5º].

As duas descrevem o mesmo produto. O que muda está escrito na norma. A do paciente vem em perguntas e respostas, com linguagem acessível e termos explicados. A do profissional vem em itens, com a terminologia da Classificação Internacional de Doenças [@anvisa2009, art. 6º, §§ 1º e 2º]. Até a letra muda: no mínimo 10 pontos para o paciente, 8 para o profissional [@anvisa2009, art. 5º, I].

A lista de perguntas do paciente parece ter sido escrita por alguém que ouviu pacientes. "Quando não devo usar este medicamento?" "O que devo fazer quando eu me esquecer de usar este medicamento?" "Quais os males que este medicamento pode me causar?" [@anvisa2009, Anexo I]. Cada título é uma decisão que a pessoa vai tomar sozinha, em casa.

Repare na última pergunta. A norma simplifica a linguagem e **não dispensa a má notícia**. As reações adversas aparecem na bula do paciente, agrupadas por frequência, com a gravidade quando couber [@anvisa2009, Anexo I]. É um modelo útil para qualquer empresa: a versão simples tem menos palavras difíceis e os mesmos riscos.

::: limite O que a norma manda e o que chega à pessoa
Lemos o texto publicado em 2009. A Anvisa alterou a norma depois, e quem trabalha com bulas precisa consultar a redação em vigor. E uma regra de escrita não garante compreensão, como a seção "Quebre de propósito" mostra com pacientes de Belo Horizonte.
:::

## O direito do consumidor cobra de quem escreve
Nas relações de consumo, a pergunta "quem tinha de se esforçar, quem escreveu ou quem leu?" tem resposta na lei. O Código de Defesa do Consumidor diz que um contrato não obriga a pessoa se ela não teve oportunidade de conhecer o conteúdo antes. Também não obriga se o texto foi redigido de modo a dificultar a compreensão do sentido e do alcance [@cdc, art. 46]. Na dúvida, a cláusula é interpretada a favor de quem consome [@cdc, art. 47].

A lei vai até a forma. No contrato de adesão, aquele que a pessoa aceita sem negociar, a letra precisa ter no mínimo corpo doze. A cláusula que limita um direito precisa vir em destaque, para ser entendida de imediato [@cdc, art. 54, §§ 3º e 4º].

Leia essas regras como uma teoria sobre público. Ter escrito não conta como ter avisado. O teste é se a pessoa a quem o texto se dirige poderia entendê-lo. E o que lhe é desfavorável merece **mais** destaque, e não menos.

Nada disso se aplica diretamente a uma mensagem interna. A transferência é da aula, e serve de espelho: quantas mensagens da sua empresa obrigariam alguém, se valesse a regra do artigo 46? Para um contrato de verdade, consulte uma advogada ou um advogado.

## Quatro vizinhos que se confundem com este assunto
**Persuadir** é mudar o que a pessoa quer. **Adaptar** é ajudá-la a decidir com o que é verdade. As técnicas se parecem e os estudos se misturam. Boa parte da evidência sobre adaptação vem de campanhas de saúde e de política, em que o sucesso é medido por quem mudou de ideia. Voltaremos a esse descompasso.

**Simplificar** é um dos meios de adaptar. Às vezes o público pede o contrário: mais detalhe, mais termos, mais condições.

**Personalizar** é escrever para uma pessoa. Aqui o assunto é um grupo que decide junto ou age igual.

**Influenciar** é conseguir a adesão de quem você não chefia. Tem aula própria, [aula:influencia], com as táticas e o que a pesquisa diz sobre elas.

Outras aulas cuidam do resto do caminho. A organização interna da mensagem, com conclusão, motivos e provas, está em [aula:piramide]. A abertura para quem não conhece o caso está em [aula:scqa]. A redação do pedido está em [aula:pedido]. Os números que vão à diretoria estão em [aula:execpainel]. As visões de uma mesma arquitetura, em desenhos, estão em [aula:visoes]. Aqui ficam três perguntas: quem é o público, o que ele precisa e como manter vários textos fiéis a um fato só.

# imagine
## O boletim acerta na chuva e engana sobre as pessoas
**Onde acerta.** A chuva não muda com quem pergunta. Um serviço de meteorologia que dissesse "chuva fraca" à escola e "chuva forte" à pescadora seria desmascarado na mesma tarde. A comparação guarda a regra principal: um fato, várias primeiras frases.

**Onde engana.** No boletim, as três pessoas não se falam. Em uma empresa, elas almoçam juntas. A diretora encontra Zilda no corredor, e a engenheira lê a mensagem do balcão porque alguém a encaminhou. Toda mensagem escrita para um público será lida por outro. Escreva cada uma como quem sabe disso.

**O que esconde.** Quem escreve o boletim não ganha nada com a chuva. Marta trabalha no projeto que atrasou. Ela tem um motivo para querer que o atraso pareça pequeno, mesmo sem perceber. A meteorologia também não conhece a chuva menos depois de falar com a pescadora. Com gente isso acontece: o que você diz a um público muda o que você lembra. Há experimentos sobre isso, e eles estão na próxima seção.

# preveja
## Quem sabe erra ao prever quem não sabe
Quem escreve costuma confiar na própria leitura: "está claro". A pesquisa tem um nome para o erro, **maldição do conhecimento**. Saber uma coisa atrapalha imaginar como é não saber.

Jonathan Tullis e Brennen Feder mediram esse erro enquanto ele nascia. Em quatro experimentos, as pessoas estudavam respostas de perguntas de conhecimentos gerais e estimavam quantos novatos acertariam cada uma. Quando precisavam responder antes de estimar, estudar piorava a estimativa de dois modos. Elas passavam a achar que mais gente sabia. E ficavam piores em separar a pergunta fácil da difícil [@tullis2022, p. 1214].

O segundo efeito é o mais sério para quem escreve. Exagerar um pouco para cima se corrige com uma explicação a mais em todo lugar. Perder a noção de **onde** está a dificuldade não se corrige assim. Marta vai explicar com cuidado o que ninguém estranhou e passar direto pela palavra que derruba o leitor.

E o remédio óbvio falhou. Os autores reduziram o peso do próprio conhecimento na estimativa, e ela não ficou mais exata. A leitura deles é que o problema não é confiar demais em si. É não ter pistas sobre o outro [@tullis2022, p. 1214]. Pensar com mais força em Zilda não cria informação sobre Zilda.

::: limite Do questionário para a empresa
São perguntas de conhecimentos gerais, e não textos de trabalho. Os próprios autores lembram que, fora do laboratório, pode ser mais difícil perceber o que se sabe a mais. O estudo sustenta a direção do erro, e não o tamanho dele na sua equipe.
:::

## Onde encontrar pistas sobre quem lê
Se falta pista, e não esforço, o trabalho é juntar pistas. Elas costumam já existir. O quadro é da aula, e a ordem vai da mais barata à mais cara.

| Pista | O que mostra | Onde ela engana |
|---|---|---|
| Perguntas recebidas depois da última mensagem | A frase que faltou | Só fala quem tem confiança para perguntar |
| O que a pessoa repetiu para outros | O que sobrou na memória | Uma repetição boa pode ter sido decorada |
| Vinte minutos ao lado de quem usa | A situação em que o texto é lido | Um dia calmo não mostra a fila |
| Leitura do rascunho com "o que você vai fazer?" | A ação que o texto produz | Quem sabe que é teste lê melhor |

Uma conversa curta rende mais quando não é sobre o texto. Marta pode pedir a Zilda: "conte a última vez que um cartão falhou". A resposta traz as palavras que ela usa, o que o passageiro perguntou e a pressa. Nada disso apareceria em "o que você achou da mensagem?".

## Quinze redatores e trinta leitores acharam problemas diferentes
Talvez profissionais da escrita escapem. Menno de Jong e Leo Lentz pediram a quinze redatores técnicos que apontassem, em um folheto de informação pública, os problemas que os leitores teriam. O mesmo folheto foi testado com trinta pessoas do público. As duas listas quase não se sobrepuseram. Os redatores previram uma parte pequena do que os leitores relataram, apontaram muitos problemas que os leitores não relataram e concordaram pouco entre si [@dejong1996].

Lemos só o resumo. Ele sustenta uma conclusão modesta e incômoda: revisar com uma colega experiente e testar com o público são duas atividades diferentes. A primeira acha defeitos de texto. A segunda acha as perguntas que ficaram sem resposta.

O caso das manchetes é parecido. Hillary Shulman, David Markowitz e Todd Rogers analisaram cerca de 30 mil experimentos de dois sites de notícias. Manchetes mais simples recebiam um pouco mais de cliques. Depois, mostraram pares de manchetes a profissionais da escrita, muitos deles jornalistas, e pediram que adivinhassem a vencedora. O acerto médio foi de cerca de três em seis, igual ao de uma moeda [@shulman2024].

O mesmo estudo oferece uma explicação. Leitores comuns prestavam mais atenção às manchetes simples. Profissionais liam todas com o mesmo cuidado, simples ou complicadas [@shulman2024]. Quem vive de escrever lê de um jeito que o público não lê. A própria competência apaga a pista.

## Achamos que o texto longo e completo ganha
Todd Rogers e Jessica Lasky-Fink mandaram um pedido por e-mail a 7.002 dirigentes de distritos escolares. Metade recebeu 127 palavras. A outra metade recebeu 49. O texto curto era o longo sem cinco frases do meio. Responderam ao convite 2,7% de quem recebeu o longo e 4,8% de quem recebeu o curto [@rogers2020, p. 1-2].

Antes de ver o resultado, 148 pessoas foram convidadas a prever qual venceria. Para 67% delas, seria o longo [@rogers2020, p. 2].

A previsão errada tem uma origem compreensível. Cada frase foi escrita por um motivo, e quem escreveu lembra do motivo. Quem lê só vê o tamanho.

::: limite Clicar não é entender
O resultado mede cliques em uma pesquisa voluntária, com taxas baixas nos dois grupos. Quem conta é a própria dupla, em um artigo de jornal, e uma empresa ligada a eles vende comunicação para escolas. O estudo diz que cortar ajudou a obter uma ação simples. Não diz que a diretoria decide melhor com menos.
:::

## O que você diz a um público muda o que você lembra
O erro mais surpreendente não está na previsão sobre o outro. Está na memória de quem escreve.

O desenho é antigo e engenhoso. Você lê uma descrição ambígua de uma pessoa: "faz as coisas do jeito dela", que pode ser firmeza ou teimosia. Depois a descreve para alguém que já gosta, ou não gosta, dela. Quase todo mundo ajusta o tom. Mais tarde, pedem que você lembre o texto original. E a lembrança vem puxada para o lado do ajuste.

Gerald Echterhoff, Tory Higgins e Stephan Groll mostraram, em três estudos, quando isso acontece. A memória foi puxada quando a pessoa soube que o público tinha entendido a mensagem dela. Não foi quando soube que o público falhou. Também não foi quando o público era de um grupo de fora, em cujo julgamento ela confiava menos [@echterhoff2005]. O que muda a lembrança não é a frase dita. É a sensação de ter chegado a um acordo.

Federica Pinelli, Lila Davachi e Tory Higgins fizeram a versão que interessa a Marta: **dois públicos com opiniões opostas**. Na Universidade Columbia, 151 estudantes escreveram duas mensagens sobre a mesma pessoa. Ajustaram as duas, uma para cada lado. Depois receberam a notícia de que um dos públicos tinha entendido e o outro não. A lembrança dos fatos foi puxada para o lado do público que entendeu, fosse ele o primeiro ou o segundo [@pinelli2022, p. 177-180].

Leve isso para o projeto atrasado. Marta escreve para a diretoria em tom confiante, e a diretora responde "ótimo, muito claro". Escreve para a engenharia em tom de alerta, e ninguém responde. Dias depois, ao preparar um relatório de memória, o projeto parece mais seguro do que a folha dizia. Essa transferência é inferência da aula. O remédio, porém, custa pouco: **volte à folha de fatos a cada texto novo, e nunca ao texto anterior.**

::: limite Um efeito pequeno, e que sumiu em uma semana
No estudo com dois públicos, o efeito na lembrança foi pequeno e não apareceu quando 109 dessas pessoas repetiram o teste uma semana depois [@pinelli2022, p. 176-178]. No desenho clássico, com um público só, os autores relatam que ele já foi visto duas semanas mais tarde [@echterhoff2005, p. 257]. O material é sempre a personalidade de alguém, de propósito ambígua. Seis semanas de atraso são menos ambíguas. "Risco sob controle" é bastante.
:::

# rodar
## A folha de fatos troca muitas conferências por poucas
O meio dia de Marta foi gasto quase todo pondo os textos lado a lado. Com três públicos, isso cabe na tarde. Com dez, não caberia, e dá para saber por quê.

Suponha $m$ mensagens. Se cada uma precisa ser comparada com todas as outras, são $m(m-1)/2$ comparações. Se cada uma é comparada só com a folha, são $m$.

| Mensagens | Comparar todas entre si | Comparar cada uma com a folha |
|---|---|---|
| 3 | 3 | 3 |
| 4 | 6 | 4 |
| 6 | 15 | 6 |
| 10 | 45 | 10 |

Com três, o trabalho é igual. A folha começa a poupar tempo na quarta mensagem. Mesmo com três ela já faz algo que a comparação aos pares não faz: três textos podem concordar entre si e estar todos errados. Quem compara textos descobre **contradição**. Quem compara com a folha descobre também **erro**.

```svg alt="À esquerda, seis mensagens ligadas todas entre si por quinze linhas; à direita, as seis ligadas a uma folha central por seis linhas" legenda="Cada círculo é uma mensagem e cada linha é uma conferência. À direita, a folha também mostra quando todas estão erradas do mesmo jeito."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">todas entre si</text><text x="300" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">com a folha</text><path d="M157 85L100 52" stroke="#fb8b8b" stroke-width="1.6"/><path d="M157 151L100 52" stroke="#fb8b8b" stroke-width="1.6"/><path d="M157 151L157 85" stroke="#fb8b8b" stroke-width="1.6"/><path d="M100 184L100 52" stroke="#fb8b8b" stroke-width="1.6"/><path d="M100 184L157 85" stroke="#fb8b8b" stroke-width="1.6"/><path d="M100 184L157 151" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 151L100 52" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 151L157 85" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 151L157 151" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 151L100 184" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 85L100 52" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 85L157 85" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 85L157 151" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 85L100 184" stroke="#fb8b8b" stroke-width="1.6"/><path d="M43 85L43 151" stroke="#fb8b8b" stroke-width="1.6"/><circle cx="100" cy="52" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="157" cy="85" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="157" cy="151" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="100" cy="184" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="43" cy="151" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="43" cy="85" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L300 52" stroke="#34d399" stroke-width="2.2"/><circle cx="300" cy="52" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L357 85" stroke="#34d399" stroke-width="2.2"/><circle cx="357" cy="85" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L357 151" stroke="#34d399" stroke-width="2.2"/><circle cx="357" cy="151" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L300 184" stroke="#34d399" stroke-width="2.2"/><circle cx="300" cy="184" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L243 151" stroke="#34d399" stroke-width="2.2"/><circle cx="243" cy="151" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M300 118L243 85" stroke="#34d399" stroke-width="2.2"/><circle cx="243" cy="85" r="13" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="270" y="100" width="60" height="36" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="300" y="123" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">folha</text><text x="100" y="220" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">15 conferências</text><text x="300" y="220" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">6 conferências</text><text x="200" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">seis mensagens nos dois casos</text></svg>
```

Há um terceiro ganho. Quando um fato muda às 17h, a folha diz quais mensagens precisam de correção: as que usam aquele fato. Sem ela, alguém relê tudo.

## A partir de quantos leitores vale escrever três textos
Escrever separado custa caro para quem escreve. Escrever um texto só custa pouco e passa o trabalho para quem lê. Dá para comparar os dois preços na mesma moeda, que é o tempo.

Os números a seguir são inventados. Três mensagens custam quatro horas, ou 240 minutos, da equipe. Com um texto único, cada pessoa gasta 2 minutos a mais procurando a sua parte. Uma em cada cinco não acha, ou não tem certeza, e pergunta. Cada pergunta toma 12 minutos, somando quem pergunta e quem responde.

O custo extra por leitor é $2 + 0{,}2 \times 12 = 4{,}4$ minutos. As três mensagens se pagam quando o número de leitores $N$ satisfaz

$$ 4{,}4\,N > 240 \quad\Longleftrightarrow\quad N > 54{,}5 $$

Com 55 leitores, empata. A empresa de ônibus tem 85 entre diretoria, engenharia e balcão: o texto único custaria 374 minutos, pouco mais de seis horas. Só que ninguém veria essas seis horas. Elas apareceriam picadas, dois minutos aqui, uma ligação ali, na conta de quem não escreveu.

::: limite O que a conta deixa de fora
Ela trata todos os minutos como iguais e supõe que toda dúvida vira pergunta. A pior dúvida é a que a pessoa resolve sozinha e errado. Se Zilda disser a um passageiro que o cartão vai parar, o custo não está em nenhum dos dois lados. Use a conta para achar o tamanho do problema. Para públicos pequenos com decisões caras, como uma diretoria de cinco pessoas, a razão para escrever separado é o preço do erro, e não o tempo.
:::

A mesma conta diz quando **não** separar. Se todos fazem a mesma coisa, o texto único não obriga ninguém a procurar. Os 2 minutos e as perguntas somem, e sobra só o custo de escrever três vezes.

## Adaptar funciona, e o efeito é menor do que se anuncia
A pergunta seguinte é se adaptar muda alguma coisa além do conforto de quem lê. A saúde pública estuda isso há décadas, com folhetos sobre cigarro, comida e exames.

Seth Noar, Christina Benac e Melissa Harris reuniram estudos de material impresso feito sob medida, com 58.454 participantes no total. O efeito médio sobre o comportamento foi uma correlação de 0,074 [@noar2007]. Paul Krebs e colegas juntaram 88 intervenções feitas com ajuda de computador. O efeito médio foi de 0,17 desvio padrão, com intervalo de 0,14 a 0,20. Corrigido para estudos que podem não ter sido publicados, caiu para 0,15 [@krebs2010]. Os dois números dizem a mesma coisa em unidades diferentes: o efeito existe e é pequeno.

Keven Joyal-Desmarais e colegas foram além da saúde. Reuniram 702 experimentos, com 206.482 participantes, em que a mensagem combinava, ou não, com os objetivos e valores de quem a recebia. O efeito médio foi uma correlação de 0,20, com intervalo de 0,18 a 0,22 [@joyaldesmarais2022].

O detalhe mais útil está em **com o que** se compara a mensagem adaptada.

```svg alt="Três barras: 0,30 contra a mensagem contrária, 0,19 contra a neutra e 0,17 contra a genérica" legenda="Quanto maior a barra, maior a vantagem. A maior delas aparece quando a rival atrapalha. Dados de Joyal-Desmarais e colegas (2022)."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Vantagem da mensagem adaptada sobre:</text><text x="20" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">a que contraria o que a pessoa busca</text><rect x="20" y="66" width="300" height="22" rx="4" fill="#fb8b8b"/><text x="328.0" y="83" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">0,30</text><text x="20" y="118" font-size="15" fill="#a9b7c6" text-anchor="start">a que não toca no que ela busca</text><rect x="20" y="124" width="190" height="22" rx="4" fill="#6aaeff"/><text x="218.0" y="141" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">0,19</text><text x="20" y="176" font-size="15" fill="#a9b7c6" text-anchor="start">uma genérica</text><rect x="20" y="182" width="170" height="22" rx="4" fill="#34d399"/><text x="198.0" y="199" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">0,17</text><text x="20" y="222" font-size="15" fill="#a9b7c6" text-anchor="start">correlação média; zero seria nenhuma diferença</text></svg>
```

Contra uma mensagem que contraria o que a pessoa busca, a adaptada ganha por 0,30. Contra uma mensagem genérica, por 0,17 [@joyaldesmarais2022, p. 37]. Quase metade da vantagem aparente, portanto, vem de comparar com um texto que atrapalha. A leitura da aula é que **o maior ganho está em não mandar o texto errado**, e não em esculpir o texto perfeito. Mandar à diretoria um memorando sobre regiões de nuvem é o erro caro. Entre uma mensagem genérica decente e uma sob medida, a diferença encolhe.

Outro achado da mesma revisão ajuda a escolher onde gastar esforço. Combinar com o **contexto**, isto é, com a situação em que a pessoa está, rendeu mais do que combinar com características individuais: 0,22 contra 0,17 [@joyaldesmarais2022, p. 37]. Isso combina com a definição da aula: a decisão e o momento importam mais do que o perfil.

::: limite Persuadir foi medido, decidir bem não foi
Esses estudos contam sucesso como mudança de atitude, intenção ou comportamento. Uma mensagem que convence melhor não é, por isso, uma mensagem que informa melhor. Não encontramos, nesta busca, uma metanálise sobre mensagens adaptadas dentro de empresas com a qualidade da decisão como medida. Usar esses números para prometer que "a diretoria vai aprovar mais" seria um mau uso duplo: do dado e da diretoria.
:::

## Uma carta para as famílias de 130 mil estudantes
Um caso de sucesso ajuda a ver o que "não mandar o texto errado" quer dizer. Na Califórnia, a escola é obrigada por lei a avisar a família quando a criança falta demais. A carta padrão tinha 382 palavras, nível de leitura de ensino médio e tom de punição. A equipe de Todd Rogers reescreveu o texto com menos palavras, linguagem mais comum e tom de apoio, e sorteou qual carta iria para as famílias de 130 mil estudantes [@rogers2020, p. 3].

A nova carta reduziu as faltas do mês seguinte mais do que a antiga. A estimativa da equipe é de um efeito 40% maior [@rogers2020, p. 3].

Vale desmontar esse número. Ele compara dois efeitos, e não duas quantidades de faltas. Se a carta antiga evitasse uma falta em cada dez alunos, a nova evitaria 1,4. O artigo de jornal não dá o valor de partida. E três coisas mudaram juntas: tamanho, linguagem e tom. Não dá para saber qual ajudou.

O que o caso ensina é anterior ao número. A carta antiga cumpria a lei e tinha sido escrita **para a lei**. O público dela era um tribunal imaginado, que um dia perguntaria se a escola avisou. A família recebia uma cópia da defesa da escola. Muitas mensagens internas têm esse leitor escondido: a auditoria, o futuro culpado, a chefia em cópia. Antes de escrever, pergunte de quem o texto está se protegendo.

## Conhecer a pessoa em detalhe rende menos do que parece
Se adaptar por grupo ajuda, adaptar por pessoa ajudaria mais? Ben Tappin e colegas testaram a versão mais ambiciosa da ideia, com anúncios políticos nos Estados Unidos. Um modelo de aprendizado de máquina escolhia, para cada pessoa, a mensagem que mais a convenceria. A comparação era com mandar a todos a melhor mensagem única, já testada antes.

O experimento teve 5.284 pessoas. Na média de duas propostas, a escolha sob medida rendeu 5,96 pontos percentuais de apoio, contra 3,48 da melhor mensagem única. A vantagem ficou clara em uma das propostas e não na outra. E usar mais características da pessoa não melhorou o resultado: escolher por uma só, como o partido, já dava o que havia para dar [@tappin2023].

Há duas lições para quem escreve em uma empresa. A primeira: **uma** boa divisão, feita pela decisão de cada grupo, provavelmente captura quase tudo. Não invente sete versões. A segunda: a rival que perdeu por pouco, em um dos casos, foi a **melhor mensagem única, testada**. Quem não tem tempo de escrever três pode testar uma.

As duas são inferências da aula. O estudo é sobre opinião política, com mensagens prontas e pesquisa on-line.

## Reescrever a página do INSS ajudou até quem tem pós-graduação
O ganho em compreensão tem evidência brasileira. Heloisa Fischer de Medeiros Pires, em sua dissertação na PUC-Rio, reescreveu em linguagem simples a página do INSS sobre o auxílio-doença. Quarenta e dois adultos com pós-graduação leram uma das duas versões e fizeram um teste de doze pontos.

| Medida | Página original | Página reescrita |
|---|---|---|
| Acertos na primeira leitura | 9,0 | 10,5 |
| Releituras | 1,3 | 0,5 |
| Tempo no teste, em segundos | 223 | 184,5 |

As três diferenças passaram no teste estatístico escolhido [@pires2021, p. 178-182, 192]. O ponto que mais surpreende é quem leu. Eram pessoas com pós-graduação. Com o texto original, uma em cada quatro terminou o teste sem reler. Com o reescrito, mais da metade [@pires2021, p. 192]. Escrever para quem tem menos estudo ajudou quem tem mais.

::: limite Por que esse resultado pede uma repetição
A autora aponta os problemas com franqueza. Os grupos ficaram diferentes: 48% das pessoas do texto simples tinham especialização ou MBA, contra 10% no outro grupo, e todas as da área de Letras caíram no texto simples. De 64 participações, 22 foram descartadas [@pires2021, p. 198]. Os testes foram de um lado só, isto é, procuravam apenas melhora. A direção é plausível. O tamanho exato pode mudar com grupos mais parecidos.
:::

# linhas
## Quando deixar um fato de fora não faz falta
A linha 4 da folha traz o custo, e o comentário da primeira passada diz que o balcão só precisa dele se alguém perguntar. Dá para transformar esse bom senso em um critério que se confere.

Pense em uma pessoa que vai escolher uma ação. O que é melhor para ela depende dos fatos. A mensagem completa conta todos. A mensagem curta conta uma parte.

::: definicao Mensagem suficiente
Uma mensagem é suficiente para um público quando, para cada situação possível, a melhor ação de quem leu só essa mensagem é também a melhor ação de quem conhece todos os fatos.
:::

::: teorema O preço de uma omissão
Seja $u(a, \theta)$ o quanto a ação $a$ vale quando os fatos são $\theta$, com um número finito de ações e de situações, todas com probabilidade positiva. A pessoa escolhe a ação de maior valor esperado com o que sabe. Então a mensagem curta nunca rende, em média, mais do que a completa. E rende o mesmo exatamente quando é suficiente.
:::

::: demonstracao
Agrupe as situações que produzem a mesma mensagem curta $s$. Quem recebe $s$ escolhe uma ação $a_s$, igual para todas as situações do grupo. Quem conhece $\theta$ escolhe $a_\theta$, a melhor para aquela situação.

Em cada situação, $u(a_\theta, \theta) \ge u(a_s, \theta)$, pela definição de $a_\theta$. Multiplicar pelas probabilidades e somar dá a primeira parte: a média de quem sabe tudo é maior ou igual.

A soma só empata se cada parcela empatar, porque todas as probabilidades são positivas e nenhuma diferença é negativa. Cada parcela empata quando $a_s$ também é uma melhor ação em $\theta$. Isso, para toda situação, é a definição de mensagem suficiente.
:::

A prova é curta e resolve muita discussão de corredor. "É informação demais para eles" deixa de ser opinião. Vira uma pergunta com resposta: **existe alguma situação em que eles agiriam diferente se soubessem?** Se existe, a omissão tem preço, e quem paga é o leitor.

Volte ao fato novo do exercício da primeira passada, as duas noites sem recarga.

| Público | Ação sem o fato | Ação com o fato | Pode omitir? |
|---|---|---|---|
| Diretoria | aprova as seis semanas | aprova, ou pede outra data | não |
| Balcão | nada | avisa quem recarrega à noite | não |
| Contabilidade | lança o custo | lança o custo | sim |
| Passageiras da noite | chegam e não conseguem | recarregam antes | não, e ninguém as incluiu |

A última linha é a que vale a tabela. O critério serve para cortar e serve, mais ainda, para descobrir quem ficou fora da lista.

::: limite Duas coisas que o teorema não vê
Ele supõe que ler é de graça, e a seção anterior mostrou que não é. Com custo de leitura, uma mensagem insuficiente pode ainda ser a melhor, se o fato omitido muda pouco e o texto fica muito mais curto. Diga então onde o resto está. O teorema também supõe que saber só serve para agir. Uma pessoa pode ter direito a um fato que não muda nada no que ela fará. A demissão de uma colega é um exemplo.
:::

## Falar em público disciplina, e às vezes cala
Marta pôs os três textos na mesma mesa antes de enviar. Por que isso segura a verdade? Joseph Farrell e Robert Gibbons, economistas, responderam em 1989 com um modelo pequeno o bastante para caber aqui.

Uma pessoa sabe se o projeto está **bem** ou **mal**. Ela fala com dois públicos. Falar não custa nada e ninguém pode verificar na hora. Cada público age conforme o que acredita. Quem fala tem seus próprios interesses.

Chame de $v_1$ o que ela ganha com o primeiro público por dizer a verdade, em vez de mentir, quando o projeto vai bem. $v_2$ é o mesmo ganho quando o projeto vai mal. Para o segundo público, $w_1$ e $w_2$. Um valor negativo quer dizer que mentir compensaria.

::: teorema Honestidade em particular e em público [@farrellgibbons1989, p. 5]
Uma fala em particular com o primeiro público pode ser acreditada quando $v_1 \ge 0$ e $v_2 \ge 0$. Com o segundo, quando $w_1 \ge 0$ e $w_2 \ge 0$. Uma fala única, ouvida pelos dois, pode ser acreditada quando $v_1 + w_1 \ge 0$ e $v_2 + w_2 \ge 0$. Logo, se há honestidade possível com cada um em particular, há também em público, e o contrário não vale.
:::

::: demonstracao
Se o público acredita, dizer a verdade rende $v_i$ e mentir rende zero, pela forma como os ganhos foram definidos. A fala só merece crédito se a pessoa não tem vantagem em mentir em nenhuma das duas situações. Isso dá as condições para um público. Diante dos dois ao mesmo tempo, a mesma frase produz os dois efeitos, e os ganhos se somam.

Se os quatro números são positivos ou nulos, as duas somas também são. Para ver que o contrário falha, tome $v_1 = 3$, $v_2 = 2$, $w_1 = -1$ e $w_2 = -1$. Em particular, o segundo público não deveria acreditar. Em público, as somas são 2 e 1, e a fala merece crédito.
:::

Os autores distinguem cinco casos [@farrellgibbons1989, p. 7]. Três interessam a quem coordena um projeto.

- **Um público disciplina o outro.** É o exemplo da demonstração. Marta teria um pequeno motivo para dizer ao fornecedor que está tudo adiantado. Com a diretoria na cópia, a frase precisa servir para os dois.
- **Os dois se disciplinam.** Com cada um em separado ela mentiria, e em direções opostas: à diretoria diria que falta pouco, ao comercial diria que falta muito. Falando aos dois, nenhuma das mentiras compensa.
- **Um público estraga a conversa com o outro.** Se o motivo para mentir ao segundo é forte, a presença dele tira o crédito de tudo. Uma pessoa pode contar a verdade sobre um erro ao time e não conseguir contá-la com o cliente na sala.

```svg alt="Plano com uma região verde no canto superior direito dentro de uma região azul maior; o ponto do exemplo está na azul, fora da verde" legenda="Cada ponto é um interesse possível diante do segundo público, com o primeiro fixo em 3 e 2. A região azul é o que a presença do primeiro acrescenta."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><rect x="104" y="30" width="256" height="168" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="30" width="160" height="120" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M40 150H360M200 30V270" stroke="#a9b7c6" stroke-width="1.5"/><text x="280" y="80" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">honesta até</text><text x="280" y="100" font-size="15" fill="#34d399" text-anchor="middle">em particular</text><text x="152" y="72" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">honesta só</text><text x="152" y="92" font-size="15" fill="#6aaeff" text-anchor="middle">em público</text><text x="280" y="232" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">sem crédito</text><text x="280" y="252" font-size="15" fill="#fb8b8b" text-anchor="middle">em público</text><circle cx="168" cy="174" r="6" fill="#facc15"/><text x="158" y="192" font-size="15" fill="#facc15" text-anchor="middle">exemplo</text><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">para cima: ganho pela verdade se vai mal</text><text x="200" y="296" font-size="15" fill="#a9b7c6" text-anchor="middle">para a direita: ganho pela verdade se vai bem</text></svg>
```

O terceiro caso é o aviso. Pôr todos em cópia não é sempre o caminho honesto. Às vezes é o jeito mais rápido de não ouvir nada. A regra que a aula tira do modelo: **a mensagem pode ser separada; a folha de fatos, não.** Cada público sabe que a folha existe, onde está e que os outros a leem. O efeito disciplinador vem daí, e cada conversa continua possível.

::: limite O que o modelo supõe
Dois estados, dois públicos, fala que não custa, ninguém confere e ninguém lembra. Os autores deixam a reputação de fora de propósito [@farrellgibbons1989, p. 4]. Em uma empresa, quem mente em março é lembrado em junho, e isso ajuda a honestidade em particular. Lemos a versão de trabalho de fevereiro de 1989, anterior à publicada em revista.
:::

## A mensagem que todos sabem que todos leram pesa mais
Existe um argumento contra separar que a economia levou a sério. Quando várias pessoas precisam agir em conjunto, não importa só o que cada uma sabe. Importa o que cada uma **acha que as outras sabem**. Uma mensagem única, vista por todos, serve de ponto de encontro.

Stephen Morris e Hyun Song Shin mostraram, em 2002, que essa força tem um lado ruim: em certas condições, uma informação pública mais precisa pode piorar o resultado do grupo. Lars Svensson refez a leitura do modelo e concluiu quase o contrário. Salvo em circunstâncias muito especiais, mais informação pública é boa, e o trabalho original deveria ser lido como defesa da transparência [@svensson2005]. Lemos o resumo de Svensson, que apresenta os dois lados. O modelo de Morris e Shin nós não lemos diretamente.

A discussão nasceu de bancos centrais. Para uma equipe, ela sugere uma pergunta antes de separar as mensagens: **este grupo precisa agir junto?** Se a engenharia desliga o sistema às 22h e o balcão para de recarregar às 22h, os dois precisam da mesma hora e precisam saber que o outro a tem. Escreva então uma frase comum, idêntica nas três mensagens, e diga que é idêntica: "a mesma frase foi enviada à engenharia e ao balcão". Foi o que a primeira passada fez com "a recarga fica fora do ar em duas noites". A ordem é de cada público. O ponto de encontro é de todos.

## "Simultâneo" é uma palavra da lei
A primeira passada pediu para escolher entre enviar tudo às 18h e avisar o balcão antes. Para uma empresa com ações na bolsa, há casos em que essa escolha não existe.

A Resolução 44 da Comissão de Valores Mobiliários trata do **ato ou fato relevante**, em resumo, aquele que pode influir no preço das ações ou na decisão de investir. Um atraso na implantação de um projeto está na lista de exemplos da própria norma [@cvm44, art. 2º, parágrafo único, XVIII]. Ela manda divulgar o fato de modo amplo e imediato, ao mesmo tempo em todos os mercados em que a ação é negociada [@cvm44, art. 3º]. A divulgação oficial precisa vir antes de qualquer outra fala sobre o assunto, ou junto com ela. Isso inclui a imprensa e as reuniões com investidores, analistas ou público selecionado [@cvm44, art. 3º, § 3º]. E o texto deve ser claro, preciso e em linguagem acessível ao público investidor [@cvm44, art. 3º, § 5º].

A norma junta as três ideias desta aula: fato único, mesma hora, palavras que o público entende. E acrescenta uma que faltava. Contar antes a um grupo escolhido pode ser vantagem indevida, mesmo quando tudo o que se contou é verdade.

Existe uma exceção. A administração pode deixar de divulgar quando entender que a revelação põe em risco um interesse legítimo da companhia. Se a informação escapar, precisa divulgar imediatamente [@cvm44, art. 6º]. Guardar silêncio é permitido em certos casos. Escolher quem sabe primeiro, não.

A leitura é da aula e não serve de orientação jurídica. Antes de avisar qualquer pessoa sobre algo que possa mexer com ações, fale com a área de relações com investidores ou com o jurídico.

## Quando só dá para mandar um texto
Às vezes separar não é possível. O edital é um só, a ata é uma só, e o comunicado ao mercado precisa ser o mesmo para todos. O problema muda: agora vários públicos dividem a mesma página, e alguém vai esperar mais do que outro.

Três decisões resolvem a maior parte dos casos.

**Quem vem primeiro.** A tentação é pôr primeiro quem manda. O critério da aula é outro: primeiro quem perde mais por não achar a sua frase, contando quantas pessoas são e o tamanho do erro. No aviso do ônibus, o balcão vem antes da diretoria se o texto é único, porque a diretoria tem até sexta e o balcão tem dez minutos.

**Placas de entrada.** A segunda linha diz onde cada um encontra a sua parte: "Balcão: item 1. Engenharia: item 2. Diretoria: item 3". Quem lê a placa não precisa ler o resto, e sabe que o resto existe.

**Uma frase comum.** O fato que serve a todos aparece uma vez, no começo, com as mesmas palavras que serão usadas depois. Se cada parte o repete de um jeito, os públicos vão comparar e perguntar qual vale.

O texto único em partes tem uma vantagem que as mensagens separadas não têm: cada público vê o que foi dito ao outro. É a disciplina do modelo de Farrell e Gibbons sem precisar de reunião. O preço é o tamanho, e a conta da seção "Veja acontecer" diz quem o paga.

## A ficha de público, preenchida
Este é o modelo que Marta poderia usar na próxima vez. Uma coluna por público, uma página no total. Os fatos são os do caso fictício.

| Campo | Diretoria | Engenharia | Balcão |
|---|---|---|---|
| O que decide ou faz | aprova prazo e verba | muda o cadastro | responde na fila |
| Até quando | sexta | começa na segunda | hoje, 16h |
| Pergunta que traz | "o que vocês querem de mim?" | "já posso começar?" | "o cartão funciona?" |
| Primeira frase | Aprovem até sexta seis semanas a mais, por 90 mil | O cadastro passa a gravar em outra região | Os cartões atuais continuam funcionando |
| Fato que não pode faltar | custo e duas noites sem recarga | data de corte | duas noites sem recarga |
| Onde está o resto | folha de fatos | folha de fatos | folha de fatos |
| Quem leu o rascunho | Helena | Bia | Zilda |
| O que essa pessoa disse que faria | "aprovo se o contrato permitir" | "paro a carga de domingo" | "aviso quem recarrega à noite" |

As duas últimas linhas são a parte que quase ninguém preenche. Elas trocam "ficou claro?" por "o que você vai fazer agora?". A primeira pergunta convida a um sim educado. A segunda mostra se a mensagem chegou.

A lei brasileira passou a pedir o mesmo dos órgãos públicos. A Política Nacional de Linguagem Simples, de novembro de 2025, lista dezoito técnicas para textos dirigidos ao cidadão. A última é testar com o público-alvo se a mensagem está compreensível [@lei15263, art. 5º, XVIII].

A linha "onde está o resto" também tem função. Ela permite que uma mensagem curta seja honesta. Quem quiser conferir encontra a folha, igual para todos.

# quebre
## O fato que existia na engenharia e não existia no manual
Em outubro de 2018 e em março de 2019, dois aviões Boeing 737 MAX caíram. Morreram 346 pessoas. A comissão de transportes da Câmara dos Estados Unidos investigou o projeto e publicou o relatório em 2020. Uma parte dele é sobre comunicação.

O avião tinha um programa novo, o MCAS, que podia mover o estabilizador e baixar o nariz sem ordem de quem pilotava. O fato era conhecido dentro da empresa. O relatório mostra como ele foi contado a cada público.

**Dentro da empresa.** Em junho de 2013, a ata de uma reunião registrou uma estratégia: descrever o programa como acréscimo a um sistema que já existia. Apresentá-lo como função nova poderia aumentar a exigência de certificação e de treinamento [@house2020, p. 19].

**A uma companhia aérea.** Em 2014, uma apresentação de 75 páginas descrevia o MCAS em dois slides. A informação não chegou aos pilotos dela [@house2020, p. 118].

**Ao regulador.** Em março de 2016, a aprovação para ampliar o alcance do programa saiu. Horas depois, a empresa pediu ao regulador que as menções a ele fossem retiradas do manual de operação. O argumento era que ele não seria percebido pela tripulação e só agiria muito fora da operação normal [@house2020, p. 119]. O relatório não encontrou evidência sobre se quem fez o pedido tinha sido avisado da mudança.

**Aos pilotos.** A grande maioria não foi informada de que o programa existia [@house2020, p. 118].

Em audiência, o presidente da empresa explicou o critério: dar o que a pessoa precisa para voar, em vez de detalhes do sistema, para não pôr mais informação do que a útil [@house2020, p. 98]. Leia de novo. É quase a frase desta aula. A comissão respondeu que a explicação não combinava com a ata de 2013, que falava de custo [@house2020, p. 98-99].

O critério da seção anterior separa as duas coisas. Existe alguma situação em que um piloto agiria diferente se soubesse? A investigação do primeiro acidente concluiu que, sem saber do MCAS, a tripulação poderia confundi-lo com outro sistema, que move o estabilizador mais devagar [@house2020, p. 99]. A omissão tinha preço. Quem decidiu que ela não tinha foi quem ganhava com a omissão.

::: limite O que não se pode concluir daqui
O relatório é da equipe da maioria de uma comissão parlamentar, e não de uma investigação técnica de acidente. Ele próprio diz ser difícil saber se houve intenção de enganar ou mau julgamento [@house2020, p. 99]. Os acidentes tiveram várias causas, e ninguém pode afirmar que uma linha no manual os teria evitado. O caso serve aqui por um motivo: mostra que "não confundir o leitor" e "evitar custo" podem usar as mesmas palavras.
:::

## O público esquecido pode ser quem decide
No 737 MAX, a informação não desceu até quem operava. No ônibus espacial Challenger, em 1986, ela não subiu até quem decidia.

Na véspera do lançamento, engenheiros da empresa que fabricava os foguetes recomendaram por escrito não lançar abaixo de 53 graus Fahrenheit, perto de 12 graus Celsius. A direção da empresa mudou de posição. A comissão presidencial concluiu que quem autorizou o lançamento não sabia de três coisas: os problemas recentes com as vedações, essa recomendação inicial e a oposição que os engenheiros mantiveram. E escreveu que, sabendo de tudo, dificilmente teriam lançado [@rogers1986, p. 82].

Note o mecanismo. Ninguém precisou mentir. A comissão descreve uma tendência a segurar problemas sérios e tentar resolvê-los em casa, em vez de levá-los adiante [@rogers1986, p. 104]. A leitura da aula é que isso também é adaptar: em cada andar, alguém decide que o público de cima não precisa do problema, porque ele já foi tratado. Algumas adaptações razoáveis, em sequência, produziram uma decisão tomada no escuro.

O teste da omissão pega esse caso, desde que seja feito em relação a quem decide, e não a quem recebe a próxima mensagem. A quem cabia decidir, e quem tinha poder de parar, é assunto de [aula:quemdecide].

## A versão de boa-fé do mesmo erro
O relatório traz um segundo episódio, mais difícil de julgar. Depois do primeiro acidente, o regulador preparou um aviso urgente aos pilotos. O rascunho citava o MCAS. A versão final não citou.

A justificativa foi dada por escrito ao Congresso. Introduzir o nome de um sistema que não constava na documentação poderia causar confusão em uma emergência. Era melhor que a tripulação se concentrasse no procedimento já conhecido [@house2020, p. 199].

É um argumento de adaptação legítimo. Numa emergência, uma palavra desconhecida atrapalha. E ele só existe porque a palavra tinha sido retirada antes. Uma omissão cria a razão para a próxima: "não podemos falar disso agora, eles nunca ouviram falar".

Guarde o padrão. Quando alguém disser que um público "não está preparado" para um fato, pergunte quem deveria tê-lo preparado e quando. O que fazer durante uma crise está em [aula:incpolitico].

## Seis sinais de que a adaptação virou manobra
Os dois acidentes pertencem a mundos distantes de uma empresa de ônibus. Os sinais são os mesmos em escala pequena. A lista é da aula, tirada dos casos acima.

1. **O argumento é sobre o leitor, e o ganho é de quem escreve.** "Eles não vão entender" aparece junto com "isso vai gerar mais trabalho".
2. **O fato que sai é sempre o ruim.** Uma edição honesta também corta boas notícias inúteis.
3. **Ninguém do público participou da escolha.** A frase "eles não precisam" foi dita por alguém que não é "eles".
4. **A mudança no texto não acompanha a mudança no fato.** O alcance do programa cresceu, e a descrição diminuiu.
5. **Pedem para não encaminhar.** Uma mensagem que não aguenta ser lida por outro público está dizendo algo diferente a cada um.
6. **A omissão pede outra omissão.** Para manter a primeira versão, é preciso cortar também na segunda.

Um sinal sozinho não prova má-fé. O segundo e o quinto aparecem em casos legítimos: um dado pessoal, uma negociação, uma investigação. Com dois ou mais, pare e leve a mensagem a alguém do público, ou a quem responda por ele.

## "Não dá para prever" virou "não vai acontecer"
Em 31 de março de 2009, especialistas se reuniram por uma hora em L'Aquila, na Itália, depois de semanas de pequenos tremores. Seis dias depois, um terremoto matou 308 pessoas [@demichelis2024, p. 541-542].

Na reunião, segundo falas publicadas pela revista Nature e reproduzidas por Roger Pielke, especialistas disseram que um grande tremor era improvável e não podia ser descartado [@pielke2011, p. 2]. Ao público, em uma entrevista na televisão, um representante da defesa civil disse que não havia motivo para ver nos pequenos tremores o anúncio de um grande. Recomendou voltar para casa e tomar uma taça de vinho [@demichelis2024, p. 542].

Alessandro Demichelis e Malvina Ongaro apontam o ponto exato em que o fato mudou. De "é impossível prever um terremoto" passou-se a "está previsto que não haverá". Uma frase fala do que não se sabe. A outra finge saber [@demichelis2024, p. 547-548].

```svg alt="Três caixas em sequência: na reunião, não dá para prever nem descartar; na entrevista, não há motivo para esperar um grande; em casa, não vai acontecer" legenda="De cima para baixo, o que se disse e o que se entendeu. A incerteza some no segundo passo. Resumo da aula, e não citação."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="12" width="372" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="35" font-size="15" fill="#a9b7c6" text-anchor="middle">na reunião</text><text x="200" y="58" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">não dá para prever nem descartar</text><path d="M200 74V86" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 94l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="94" width="372" height="60" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="117" font-size="15" fill="#a9b7c6" text-anchor="middle">na entrevista</text><text x="200" y="140" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">não há motivo para esperar um grande</text><path d="M200 156V168" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 176l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="176" width="372" height="60" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="199" font-size="15" fill="#a9b7c6" text-anchor="middle">em casa</text><text x="200" y="222" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">não vai acontecer</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M30 20V230"/></circle></svg>
```

O caso mostra também por que a mensagem mudou. A reunião foi convocada para acalmar a população, depois que um técnico anunciou por conta própria um tremor próximo [@demichelis2024, p. 542, 547]. Para Pielke, os especialistas falavam de outra coisa: de quem tinha autoridade para falar de terremotos. O público ouviu sobre o terremoto [@pielke2011, p. 2-3]. Quem escreve com uma resposta pronta para um rival costuma deixar sem resposta quem perguntou.

Em 2012, seis especialistas e o representante foram condenados em primeira instância. Na apelação, os seis foram absolvidos, e o representante teve a pena reduzida a dois anos, decisão mantida depois [@demichelis2024, p. 542]. A discussão sobre a justiça desse processo continua. A lição de escrita não depende dela: **confira se a incerteza sobreviveu à tradução.** É o primeiro fato a sumir quando um texto é simplificado. Palavras para dizer quanto se sabe estão em [aula:probabilidade].

## Um texto para o público pode assustar o público
A bula do paciente é o melhor exemplo brasileiro de adaptação bem regulada. Juliana Moreira Pinto foi perguntar a pacientes o que acontece quando eles a leem. A dissertação dela, na UFMG, analisou bulas feitas depois da norma e entrevistou usuários de um centro de saúde de Belo Horizonte e de uma associação de pessoas cegas.

Alguns consideravam a bula uma fonte importante. Pessoas com menos escolaridade diziam ler e não entender certas partes [@pinto2013, p. 126]. Outras entendiam, e o efeito foi o oposto do desejado: a lista de reações e contraindicações dava medo de tomar o remédio, ou vontade de desistir do tratamento [@pinto2013, p. 128].

Há uma ressalva que a autora faz. A imagem que muitos tinham era a das bulas antigas, porque ainda não tinham lido a nova. O estudo, então, não prova que a versão nova assusta. Prova que o leitor chega com a memória da versão anterior.

Esse resultado incomoda porque a saída fácil está proibida. Tirar os riscos deixaria a pessoa tranquila e desprotegida. O que a norma tenta é dar tamanho ao risco, com frases como "ocorre em menos de 0,01% dos pacientes" [@anvisa2009, Anexo I]. Para uma empresa, a tradução é direta: um risco sem tamanho assusta, e um risco escondido trai. Diga qual é, quão provável é e o que fazer.

## Traduzir não garante que ficou mais claro
Mariana Lima Ceppi comparou, na Universidade Federal do Ceará, dois editais públicos do governo do estado em duas versões: a original e a adaptada para linguagem simples. O texto mudou de modo mensurável, e a apresentação e a organização melhoraram. Mas parte dos indicadores de clareza, como o uso de verbos no lugar de substantivos, deu resultado ambíguo. A conclusão dela é que o ganho de inteligibilidade não ficou inequívoco. A hipótese é que o molde administrativo do original condicionou a adaptação [@ceppi2025].

O estudo mediu textos, e não leitores, e são dois editais. Combinado com o do INSS, ele deixa uma pergunta de trabalho: a versão para o público foi escrita a partir da **pergunta** do público, ou a partir do **documento** que já existia? A primeira passada mostrou Marta fazendo a segunda coisa. Reordenar um texto feito para outra pessoa conserva o esqueleto dele.

## A ambiguidade às vezes é de propósito, e há quem a defenda
Esta aula trata contradição como defeito. Eric Eisenberg passou a carreira sustentando que nem toda falta de clareza é falha. Em um artigo de 1984 e nos ensaios seguintes, chamou de **ambiguidade estratégica** o uso de frases que cada grupo pode ler do seu jeito. Segundo a resenha de Sandra Evans, ele não propõe trocar dados por ambiguidade. Propõe reconhecer que interpretações diferentes convivem, e que isso pode ajudar pessoas a agir juntas sem ter concordado em tudo [@evans2009, p. 887-888].

Pense em "vamos crescer cuidando das pessoas". Cada área lê o que precisa, e ninguém é obrigado a brigar hoje pela definição. Para um valor ou uma direção, isso pode ser útil.

::: debate Onde a ambiguidade ajuda e onde ela trai
A resenha registra uma falta: Eisenberg poderia tratar mais da ética do uso [@evans2009, p. 889]. A aula propõe uma fronteira. Uma frase ambígua é aceitável quando **nenhuma ação concreta depende da leitura**, ou quando todos sabem que o assunto está em aberto. Deixa de ser quando dois públicos vão agir de modos incompatíveis por terem lido coisas diferentes, e quem escreveu sabia. "A migração termina no segundo semestre" é aceitável em um mural. É traição na mensagem de quem vai contratar gente para julho.

O teste de pôr as mensagens lado a lado ajuda aqui também. Leia a frase ambígua com os olhos de cada público e pergunte o que cada um fará na segunda-feira. Se as ações se chocam, a frase não une. Ela adia a briga e aumenta a conta.
:::

## Muitas versões envelhecem em velocidades diferentes
O último problema aparece depois do envio. Crescêncio Lima Neto e colegas perguntaram a 147 profissionais de software, 31 deles no Brasil, como usam a documentação de arquitetura. Entre os pedidos mais frequentes estavam dois: que ela estivesse atualizada e que fosse específica para quem lê, para a tarefa e para o contexto [@limaneto2015, p. 1, 7].

Os dois pedidos brigam. Cada versão específica é mais um texto para atualizar. Entre participantes do Brasil, um quarto disse que a documentação raramente era atualizada depois de uma mudança [@limaneto2015]. Com seis versões, a chance de uma delas estar vencida cresce, e quem a lê não sabe.

A folha de fatos reduz o problema sem resolvê-lo. Três hábitos ajudam. Ponha data e dono em cada mensagem. Dê prazo de validade às versões: "vale até a migração terminar". E apague as que venceram, em vez de deixá-las no lugar onde a próxima pessoa vai achá-las.

Antes do prazo de validade há outra pergunta: este documento muda a decisão de quem? O texto certo na hora errada também custa, porque alguém escreve, alguém lê e alguém mantém. O quadro vem da prática da autora, com o caso da recarga.

| Documento | Que decisão muda | Quem lê | Quando rever |
|---|---|---|---|
| Pedido de comentários | Como mudar o cadastro, enquanto está em aberto | Engenharia e balcão | Fecha na data marcada |
| Registro da decisão | Manter ou desfazer a mudança de região | Quem mexer no cadastro daqui a um ano | Quando o motivo mudar |
| Roteiro | Aprovar as seis semanas | Diretoria | A cada data que muda |
| Lista de riscos | Quem cuida das duas noites sem recarga | Quem responde por cada risco | Toda semana, até a migração terminar |
| Painel de custo | Seguir, cortar ou pedir mais que os 90 mil | Diretoria | Todo mês |

Se a segunda coluna ficar vazia, ainda não escreva. Se ninguém da terceira abriu o documento desde a última revisão, pergunte o que a pessoa usou no lugar dele. Como escrever cada um está em [aula:docdesenho], [aula:adr] e [aula:riscoarq].

## Todo documento técnico tem um par na língua do negócio
O registro da mudança de região ficou pronto, com quatro páginas corretas. Helena abriu, leu o título e perguntou: "isso muda alguma coisa para mim?". Mudava 90 mil. O texto dizia isso na terceira página, com outras palavras.

Na prática da autora, um documento técnico que atravessa a equipe não sai sozinho. Ele tem um **par**: poucas linhas que contam a mesma decisão em custo, prazo e risco. Os fatos são os da folha; os que não estavam nela são inventados para o quadro.

| Documento | Na língua da técnica | O par |
|---|---|---|
| Registro da decisão | O cadastro passa a gravar em outra região | Custa 90 mil e seis semanas. Se não fizermos, os dados continuam em um lugar onde não podem ficar |
| Desenho da solução | As gravações param enquanto a base muda de lugar | A recarga fica fora do ar em duas noites. Os cartões continuam funcionando |
| Lista de riscos | A volta à versão anterior foi testada com metade dos cadastros | Se der errado, duas noites podem virar quatro. Testar tudo custa mais três dias |
| Padrão para outros times | Repetir uma gravação não muda o resultado | Uma falha na recarga não cobra o passageiro duas vezes |
| Painel de custo | O armazenamento cresceu 12% no mês | Neste ritmo, os 90 mil acabam antes da última semana. Apagar cópias antigas resolve |

O par não traduz linha por linha. Ele passa pelo teste da omissão: fica o que mudaria a decisão de Helena. Três cuidados o mantêm honesto. Ele nasce da folha de fatos, e não da memória de quem escreveu o original. Ele aponta para o original. E ele leva a dúvida junto: "testado com metade" não pode virar "testado".

Às vezes o par não sai. Há duas explicações, e as duas ajudam. A decisão pode não ter efeito fora da equipe, e então o documento técnico é suficiente. Ou tem efeito, e ninguém perguntou ainda. Marta descobre qual das duas com uma pergunta a Helena: "o que doeria mais, gastar, atrasar ou parar?".

A resposta também volta para o lado técnico. "Posso gastar. Não posso parar na semana da volta às aulas." Essa frase entra no registro como restrição, com o nome de quem a disse, e muda a data das duas noites. Um par bem feito é uma conversa nos dois sentidos.

## A mesma folha em voz alta: poucos segundos por público
O quadro do par funciona no papel. Na sexta, Marta tem um lugar na reunião da diretoria. São trinta minutos para sete assuntos. Ela conhece o projeto inteiro, e isso é parte do problema: chega com tudo na cabeça e pode sair sem ter dito o pedido.

Na prática da autora, meia hora de reunião pede **de um a dois minutos** seus. Marta escreve três falas, uma para cada sala da semana, e conta o tempo lendo em voz alta.

| Sala | O que ela diz | Tempo |
|---|---|---|
| Diretoria | "Peço seis semanas e 90 mil, até hoje. A recarga para em duas noites. Se não aprovarem, os dados continuam onde não podem ficar" | 20 s |
| Engenharia | "O cadastro muda de região na segunda. A volta foi testada com metade dos registros. Preciso de alguém para testar a outra metade" | 20 s |
| Balcão | "Os cartões continuam funcionando. Em duas noites não haverá recarga, e as datas estão neste papel" | 15 s |

O resto do preparo é prever perguntas, e elas mudam com a sala. Helena vai perguntar "e se não aprovarmos?". Zilda, "o que digo a quem ficou sem recarga?". Ao lado de cada uma, a resposta curta e o fato da folha que a sustenta. A ficha completa de preparo está em [aula:reuniao].

Ler em voz alta não é capricho. Oliver Niebuhr e Benjamin Tucker gravaram pessoas fazendo a mesma apresentação de cinco minutos três vezes seguidas. Com a repetição, houve menos pausas silenciosas, mais curtas, a fala ficou mais rápida, e as hesitações no meio da frase diminuíram muito [@niebuhr2026]. É o resumo de um trabalho de congresso, sem o número de participantes, e ele mede fluência, e não clareza. A aula tira daí dois cuidados. O tempo contado na primeira leitura costuma sobrar na terceira. E fluência engana quem fala: uma frase dita sem tropeço ainda pode não ter sido entendida.

### A terceira coluna do glossário
Um glossário comum tem o termo e a definição. O da autora tem uma coluna a mais: **como dizer a quem não é da área**.

| Termo | O que é | Como dizer na diretoria |
|---|---|---|
| Região | O lugar físico onde os dados ficam guardados | "O país onde os nossos dados moram" |
| Migração | Levar os dados de uma base para outra e conferir | "A mudança de endereço do cadastro" |
| Reversão | Voltar à versão anterior se algo falhar | "O caminho de volta, se der errado" |
| Janela | O período combinado para parar o sistema | "As duas noites sem recarga" |

Bia, da engenharia, lê a terceira coluna e reclama: "mudança de endereço não é migração, falta a conferência". Ela tem razão, e o interesse dela é legítimo: quem responde pelo sistema às três da manhã não quer que a diretoria pense que foi uma cópia. Marta teme outra coisa: se falar em reversão, a sala vai concordar com a cabeça e não vai perguntar.

Dá para medir parte desse medo. Em um estudo com 1.826 pessoas, o jargão no trabalho reduziu a intenção de **perguntar** e de compartilhar informação [@bullock2025]. Lemos o resumo. É intenção declarada, e não o que as pessoas fazem em uma sala com a chefia. Mesmo assim, muda a leitura do silêncio. Ninguém perguntou nada, e isso pode ser entendimento ou vergonha.

Perguntar "o que é isso?" tem preço diferente para cada pessoa. A diretora mais antiga pergunta e parece rigorosa. O diretor que chegou no mês passado pergunta e teme parecer despreparado. Por isso a tradução é trabalho de quem fala. Marta podia usar os termos certos e explicar cada um, o que protege a precisão e consome o tempo. Escolhe a terceira coluna, e aceita uma perda: a frase de Bia fica no papel, com a conferência, e a fala leva cinco palavras a mais, "e conferir registro por registro".

::: exercicio Uma linha para cada coluna
Escolha três termos do seu trabalho. Preencha as três colunas e leia a terceira para alguém de fora. Peça que a pessoa conte, com as palavras dela, o que vai acontecer.
:::
::: solucao
Um exemplo, de uma cozinha escolar. **Ficha técnica:** o documento com ingredientes, quantidades e preparo de cada prato. Na reunião de famílias: "a receita que garante o mesmo prato em todas as escolas". A mãe que ouviu contou: "então dá para saber se tem leite". Ela achou um uso que a definição não mostrava.

**Correção, de 0 a 5.** A segunda coluna é exata (1). A terceira dispensa outro termo técnico (1) e não promete mais do que a segunda (1). A outra pessoa contou de volta (1), e você mudou algo por causa do que ouviu (1).
:::

**Um degrau acima.** Uma principal mantém um glossário só, com a terceira coluna aprovada pelas duas pontas, para que três equipes não traduzam o mesmo termo de três jeitos. Uma diretora usa a posição que tem: faz a primeira pergunta "básica" da reunião. Para ela custa pouco, e autoriza todas as outras. Se ela só percebe que não entendeu na hora da conta, a sala aprendeu a protegê-la da dúvida, e ela ajudou a ensinar.

## Quem fica fora da lista
Toda ficha de público tem colunas que faltam. As pessoas esquecidas costumam ser as mesmas: quem trabalha à noite, quem é contratada por outra empresa, quem não usa e-mail, quem lê em outra língua, quem usa leitor de tela.

A lei e a norma citadas aqui têm artigos que existem porque alguém lembrou. A bula precisa ser oferecida de graça em formato especial a quem tem deficiência visual e a pede [@anvisa2009, art. 36]. A comunicação oficial dirigida a comunidades indígenas deve ter versão na língua delas, sempre que possível [@lei15263, art. 6º].

Há também uma questão de poder. Quem escreve decide quem é "a diretoria", com direito ao custo e ao risco, e quem é "o balcão", com direito a uma frase tranquila. Zilda pode ter uma opinião sobre as duas noites. A versão curta não pede essa opinião. Um campo simples corrige parte disso: em toda mensagem, diga **a quem responder se isto estiver errado ou for ruim para você**.

# agora
## Exercícios, da primeira frase à demonstração
::: exercicio Quem são os públicos?
Uma biblioteca municipal vai fechar às 18h, e não às 21h, durante três meses de obra. A bibliotecária fez a lista de envio: "funcionários, prefeitura, usuários". Aponte dois públicos escondidos nessas palavras e escreva a primeira frase de cada um.
:::

::: solucao
"Usuários" junta gente que faz coisas diferentes. Quem estuda à noite precisa de outro lugar: "De março a maio, a biblioteca fecha às 18h; a sala da escola ao lado abre até as 22h". Quem tem livro para devolver precisa saber do prazo: "Livros que vencem depois das 18h podem ser devolvidos no dia seguinte, sem multa".

"Funcionários" também junta. A equipe da noite perde o turno, e a da manhã, não. Para a primeira, a frase é sobre trabalho e precisa de conversa antes de texto. Outras respostas servem, se cada público tiver uma ação própria. Um grupo separado só por idade ou bairro não passa no teste da definição.
:::

::: exercicio A omissão tem preço?
Para cada fato, diga se pode ser omitido na mensagem ao público indicado. Use o teste "a pessoa agiria diferente se soubesse?".
(a) À equipe de vendas: o novo sistema foi escrito em outra linguagem.
(b) À equipe de vendas: durante uma semana, o estoque mostrado pode estar atrasado em até quatro horas.
(c) À diretoria: a equipe discordou da data por quatro votos a três.
:::

::: solucao
(a) Pode. Nenhuma venda muda.

(b) Não pode. Com a informação, a pessoa confere antes de prometer a entrega.

(c) Depende, e é a melhor das três. Se a data já foi decidida e nada pode mudar, talvez a diretoria aja igual. Mas uma divisão tão estreita sugere risco, e uma diretoria que soubesse poderia pedir um plano para o caso de atraso. Como existe uma situação plausível em que ela agiria diferente, o fato entra. Escreva sem nomes: "a equipe ficou dividida sobre a data; a principal preocupação é o teste de carga".
:::

::: exercicio Quando separar as mensagens?
Quatro mensagens custam 5 horas da equipe. Com um texto único, cada pessoa perde 1 minuto procurando, e 10% perguntam, a 15 minutos por pergunta. A partir de quantos leitores vale separar? O que muda se um dos quatro públicos tiver só três pessoas, que decidem um contrato de 2 milhões?
:::

::: solucao
O custo por leitor é $1 + 0{,}1 \times 15 = 2{,}5$ minutos. Cinco horas são 300 minutos. Então $N > 300/2{,}5 = 120$.

Para as três pessoas do contrato, a conta de minutos não serve. Elas custam 7,5 minutos no texto único, e a razão para escrever separado é outra: a chance de uma decisão errada vezes o tamanho dela. Um ponto percentual a menos de chance de erro, em um erro que custe 200 mil, vale 2 mil. Isso paga a mensagem delas mesmo com 30 leitores no total. A resposta completa separa os dois motivos: tempo para os públicos grandes, preço do erro para os pequenos.
:::

::: exercicio Honestidade diante de dois públicos
No modelo de Farrell e Gibbons, uma gerente fala com a equipe e com o cliente. Com a equipe, $v_1 = 2$ e $v_2 = 1$. Com o cliente, $w_1 = 3$ e $w_2 = -4$. Em que conversas ela merece crédito? Qual dos casos é este? O que mudaria com um contrato que cobrasse 5 por uma mentira descoberta quando o projeto vai mal?
:::

::: solucao
Com a equipe em particular, sim: os dois números são positivos. Com o cliente em particular, não: quando o projeto vai mal, mentir compensa. Em público, a primeira soma é $5$ e a segunda é $1 - 4 = -3$. Também não.

É o caso em que um público estraga a conversa com o outro. Com o cliente na sala, a equipe deixa de poder acreditar no que ouve.

A multa muda $w_2$ de $-4$ para $-4 + 5 = 1$, supondo que a mentira sempre seja descoberta. Com chance $p$ de descoberta, o novo valor é $-4 + 5p$. Em particular com o cliente, é preciso $p \ge 0{,}8$. Em público, a condição é $1 - 4 + 5p \ge 0$, isto é, $p \ge 0{,}6$. A presença da equipe reduz a fiscalização necessária: outra vez a disciplina entre públicos, agora ajudada por um contrato.
:::

::: exercicio Demonstre um limite para o corte
Uma mensagem omite um fato que é verdadeiro com probabilidade $\varepsilon$. Quando ele é verdadeiro, agir sem saber custa no máximo $D$ a mais do que agir sabendo. Quando é falso, não custa nada. Ler o fato custa $c$ a cada pessoa. Mostre que omitir compensa sempre que $\varepsilon D < c$. Depois explique por que essa conta é perigosa na mão de quem escreve.
:::

::: solucao
A perda média por omitir é no máximo $\varepsilon D + (1-\varepsilon)\cdot 0 = \varepsilon D$. A economia de leitura é $c$. Se $\varepsilon D < c$, a economia supera a maior perda possível, e omitir compensa.

O perigo está em quem estima. Os três números pertencem ao leitor: a chance, o dano e o tempo dele. Quem escreve os escolhe sem perguntar, e tem motivo para achar $\varepsilon$ pequeno. No caso do 737 MAX, a justificativa para tirar o programa do manual foi que ele agiria muito fora da operação normal. É uma afirmação sobre $\varepsilon$. A regra prática: só use esta conta quando o próprio público, ou alguém que responda por ele, concordar com os números.
:::

## Um caso de qualificação: o mesmo atraso, quatro mensagens
A cooperativa de saúde Vale do Ipê, seus números e suas pessoas são inventados. Ela atrasou a troca do sistema de agendamento. Em um mês, saíram as quatro mensagens abaixo. Você foi chamada para dizer, em uma página, o que está errado, o que corrigir hoje e o que mudar no processo.

**Fatos da folha interna, de 3 de junho.**
1. A troca passa de 30 de junho para 15 de setembro.
2. No teste, 4 de cada 100 consultas remarcadas sumiram da agenda.
3. O custo extra é de 140 mil, ainda não aprovado.
4. A causa das consultas perdidas não é conhecida.

**Mensagens.**
- *Conselho, 5 de junho:* "Para garantir a qualidade, ajustamos o cronograma para o terceiro trimestre. O projeto segue sob controle."
- *Médicas e médicos, 6 de junho:* "O novo sistema entra em 15 de setembro. Até lá, nada muda."
- *Atendimento, 12 de junho:* "Confirmem por telefone toda consulta remarcada."
- *Pacientes, 20 de junho:* "Estamos melhorando para você. Em breve, novidades."

**Outros fatos.** O atendimento perguntou três vezes por que precisava telefonar. A gerente do projeto diz que o conselho "só quer saber se está sob controle, eu perguntei". O teste usou consultas de verdade em duas das doze unidades, e o sistema novo continua ligado nelas. Uma conselheira leu a mensagem do atendimento por acaso.

::: solucao Uma resposta defensável, e onde outra boa resposta discordaria
**O erro mais grave** não é de tom. Nas duas unidades de teste, consultas de pacientes podem estar sumindo agora. Os pacientes dessas unidades são um público, têm uma ação clara e não foram avisados. A mensagem de 20 de junho não os ajuda.

**Hoje.** Aos pacientes das duas unidades que remarcaram consulta: "Sua consulta remarcada pode não ter sido registrada. Vamos ligar até amanhã para confirmar. Se preferir, ligue para nós." À equipe médica das duas unidades: a frase "nada muda" é falsa para elas e precisa ser corrigida. Ao atendimento: o motivo, que ele pediu três vezes. Ao conselho: "A troca atrasa para 15 de setembro. No teste, 4% das consultas remarcadas sumiram, e ainda não sabemos por quê. Pedimos 140 mil e a decisão de manter ou desligar o teste nas duas unidades."

**O que estava errado em cada texto.** O conselho não recebeu três fatos que mudariam a decisão dele: o custo, a perda e a causa desconhecida. "Sob controle" contradiz "não sabemos a causa". A resposta que a gerente ouviu do conselho é uma preferência, e não uma decisão. "Terceiro trimestre" também esconde: 15 de setembro cabe nele, e julho também.

**No processo.** Uma folha com data e dona, uma pessoa de cada público lendo o rascunho e a pergunta "quem mais sofre o efeito?" antes de enviar.

**Onde uma boa resposta pode discordar.** Alguém pode recomendar desligar o teste antes de avisar qualquer pessoa, porque isso para o dano. É defensável, se o aviso aos já atingidos sair no mesmo dia. Alguém pode avisar os pacientes de todas as doze unidades. O argumento é a confiança; o custo é alarmar quem não corre risco. A resposta precisa dizer qual dos dois erros prefere e por quê.

**O que falta saber.** Quantas consultas foram remarcadas nas duas unidades desde o início do teste; se alguma era urgente; quem autorizou o uso de consultas de verdade; se há obrigação legal de comunicar.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Quem é o público | Os quatro da lista | Percebe as duas unidades | Percebe pacientes já atingidos e começa por eles |
| Contradição | "O tom muda" | "Sob controle" contra "causa desconhecida" | Mostra que "nada muda" é falso para parte do público |
| Omissão | "Faltou transparência" | Lista os fatos que faltam | Liga cada fato à decisão que ele mudaria |
| Correção | Reescreve tudo | Mensagens com ação e data | Ordem de envio justificada pelo dano |
| Incerteza | Inventa uma causa | Diz que não se sabe | Diz o que fazer enquanto não se sabe |

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Uma pessoa do público, ao ler o rascunho, acha problemas que duas colegas experientes não acham?

**Método.** Junte oito mensagens reais antes do envio, com autorização. Para cada uma, duas colegas de quem escreveu listam os problemas que o público terá. Depois três pessoas do público leem e respondem a duas perguntas: "o que você vai fazer agora?" e "o que você ainda precisa saber?". Alguém que não participou junta as listas sem saber de quem veio cada item.

**Dado.** Quantos problemas cada grupo achou, quantos aparecem nas duas listas e quantos levaram a uma mudança no texto.

**Ameaças à validade.** Oito mensagens são poucas. Quem lê sabendo que é teste lê com mais cuidado. As colegas podem achar problemas verdadeiros que três leitores não encontraram: ausência na lista do público não prova que o problema não existe. Registre a gravidade, e não só a quantidade.

**O que mudaria a conclusão.** Se as listas coincidirem quase todas, a revisão entre colegas é suficiente para esse tipo de mensagem, e o estudo de 1996 não vale para a sua equipe.

# lembrar
## O que está firme e o que ainda é aposta
**Firme.** Quem sabe tem dificuldade em prever o que os outros não sabem, e pensar com mais força não resolve. Quem escreve profissionalmente também erra a previsão. Mensagens adaptadas mudam atitude e comportamento um pouco mais do que as genéricas, em centenas de experimentos. Uma omissão é inofensiva quando não mudaria nenhuma ação, e isso se demonstra.

**Provável.** Ajustar a mensagem a um público puxa a memória de quem escreveu. O efeito aparece em laboratório, com descrições ambíguas de pessoas, e é pequeno no estudo com dois públicos. Reescrever um texto oficial em linguagem simples ajuda até quem estudou muito. O estudo brasileiro aponta para isso, com grupos pouco equilibrados.

**Aposta.** Que três mensagens bem adaptadas melhoram as **decisões** de uma empresa. É o conselho desta aula, e ele se apoia em lógica, em casos e em estudos vizinhos. Um experimento que meça a decisão, dentro de uma organização, é o que falta.

## Quatro discussões que continuam
**Saúde e política valem para o trabalho?** Quase toda a evidência forte mede persuasão. Quem a usa para justificar mensagens internas muda de pergunta sem avisar. A direção do efeito provavelmente se mantém, porque o mecanismo, menos esforço para achar o que importa, é comum. O tamanho ninguém sabe.

**Uma mensagem única e testada, ou várias?** O estudo de Tappin e colegas mostra a rival forte: a melhor mensagem única, escolhida com teste [@tappin2023]. Para uma equipe pequena, testar uma mensagem pode render mais do que escrever quatro sem testar nenhuma.

**A inteligência artificial resolve?** Um programa gera três versões em segundos. Isso derruba o custo de escrever e não mexe no de conferir. Pela conta da seção "Veja acontecer", o trabalho passa a ser quase todo de comparar com a folha. Um texto fluente e errado é mais difícil de pegar do que um rascunho torto. Também não há, no programa, a pessoa do balcão. Esta parte é opinião da aula, sem estudo por trás.

**Transparência total seria melhor?** Mandar a folha inteira a todos elimina a escolha de quem escreve, e com ela o abuso. Mas transfere o esforço para quem lê, e quem tem menos tempo ou menos estudo perde mais. A saída da aula é a dupla: mensagem curta para cada público e folha aberta para todos.

## Perguntas em aberto e como investigar cada uma
**Adaptar melhora a decisão, ou só a adesão?** Joyal-Desmarais e colegas mostram que o efeito varia muito de um estudo para outro, e que em parte dos casos a mensagem adaptada pode até render menos [@joyaldesmarais2022]. *Método:* dar a grupos de gestoras e gestores o mesmo caso, com mensagem genérica, adaptada ou adaptada com um risco omitido, e medir se a decisão muda quando deveria. *Dado:* a escolha, comparada com a de quem leu a folha inteira. *Ameaça:* caso de laboratório, sem consequência. *Mudaria a conclusão:* se quem leu a versão adaptada decidisse com mais segurança e não com mais acerto.

**A folha de fatos protege a memória de quem escreve?** Pinelli e colegas estudaram dois públicos e uma conversa curta [@pinelli2022]. *Método:* repetir o desenho com fatos de projeto e sortear metade das pessoas para reler a fonte antes da segunda mensagem. *Dado:* o tom da lembrança uma semana depois. *Ameaça:* o efeito original já era pequeno; será preciso muita gente. *Mudaria a conclusão:* nenhum desvio nos dois grupos, o que tornaria o cuidado desnecessário.

**Como a linguagem simples funciona fora da pós-graduação?** Pires pede amostras maiores e grupos mais homogêneos em estudos futuros [@pires2021, p. 198], e Ceppi pede testes experimentais com amostras que representem a população [@ceppi2025, p. 97]. *Método:* sortear, em um posto de atendimento, qual versão da carta cada pessoa recebe. *Dado:* quem conclui o pedido e quantas vezes volta. *Ameaça:* a pessoa do balcão explica por conta própria e apaga a diferença. *Mudaria a conclusão:* ganho só em quem já lê bem.

## Uma folha para a segunda-feira
1. Escolha a próxima mensagem que vai para mais de um grupo. Escreva os fatos em uma folha, numerados, com data e dona.
2. Para cada grupo, complete a frase: "com isto, esta pessoa vai...". Se dois grupos completam igual, junte-os.
3. Pergunte: quem sofre o efeito e não está na lista?
4. Para cada fato que ficou de fora, faça a pergunta da omissão. Se houver dúvida, o fato entra.
5. Escreva a primeira frase de cada mensagem a partir da folha, e não da mensagem anterior.
6. Peça a uma pessoa de cada público que leia e diga o que vai fazer. Não pergunte se ficou claro.
7. Compare cada texto com a folha. Procure contradição, risco omitido e incerteza que virou certeza.
8. Diga em cada texto onde está a folha e a quem responder.
9. Na semana seguinte, anote as perguntas que chegaram. Cada uma é uma primeira frase que faltou.

**Quando não usar isto.** Em uma emergência, um texto só, com uma ação só. Quando todos farão a mesma coisa, um texto só. Quando a notícia muda a vida de alguém, conversa antes de texto. E quando a lei manda divulgar a todos ao mesmo tempo, nenhuma versão sai antes da oficial.
