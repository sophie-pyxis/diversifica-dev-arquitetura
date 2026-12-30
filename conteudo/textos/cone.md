# ideia
## Um desenho, três afirmações diferentes
O cone aparece em aulas, propostas e discussões de prazo como um funil deitado: largo à esquerda, no início do projeto, e estreito à direita, no fim. Quem o mostra pode estar dizendo três coisas, e elas exigem provas diferentes.

1. **Uma descrição.** "Em projetos passados, os palpites do início erraram muito, e os do fim erraram pouco." Isso se verifica com registros.
2. **Uma crença sobre este projeto.** "Hoje eu acho que ele leva de 18 a 36 semanas." Isso é a faixa de Aurora. Ela pertence a alguém, em uma data, com certo conhecimento.
3. **Uma promessa.** "Nossa faixa vai encolher conforme avançarmos." Isso é uma previsão sobre as crenças futuras, e é a que mais engana.

A primeira passada desfez a terceira. A faixa de Vila Serena não encolheu com quatro semanas de espera, e encolheu com 200 fichas. Esta parte examina de onde veio o desenho, o que ele media e por que parece prometer tanto.

::: definicao Faixa, fator e cone
Para uma estimativa central $e$ e um **fator** $k \ge 1$, a faixa vai de $e/k$ a $e \cdot k$. Com $k=2$ e centro de 20 semanas, vai de 10 a 40. O **cone** é a sequência de fatores $k_1, k_2, \dots$ associada às etapas de um projeto, desenhada como se $k_1 \ge k_2 \ge \dots$ sempre.
A palavra importante é "como se". O desenho supõe a ordem decrescente. Ele não a demonstra.
:::

O fator multiplica e divide, em vez de somar e subtrair. É por isso que os rótulos clássicos são 4x em cima e 0,25x embaixo. A escolha tem uma boa razão: quem erra um prazo costuma errar em proporção. E tem uma consequência escondida sobre a média, que aparece em "Linha a linha".

## De onde saíram os números do desenho
O desenho mais conhecido foi popularizado por Steve McConnell. O texto da empresa dele dá fator 4 na ideia inicial, 2 na definição aprovada do produto, 1,5 com os requisitos completos e 1,25 com a interface desenhada [@mcconnell2008, p. 3]. A origem é um livro de Barry Boehm, de 1981.

Laurent Bossavit, que ensinava o cone, resolveu abrir o livro. Encontrou uma nota de rodapé na página 311 que avisa que as faixas foram determinadas **de forma subjetiva** e pretendem cobrir 80% dos casos [@bossavit2017]. Ele seguiu a trilha. Um artigo de 1990 citou o gráfico como resultado empírico validado. O livro de McConnell de 1996 citou esse artigo como pesquisa que sustenta a relação entre definição e precisão. A opinião de um especialista tinha virado medida, por citação. Bossavit confessa que ele mesmo caiu [@bossavit2017].

A história tem outro lado, que a crítica costuma omitir. Boehm voltou à figura. No manual do modelo COCOMO II, ela aparece com pontos: os tamanhos e esforços de **sete** produtos construídos a partir de uma mesma especificação vaga e **cinco** propostas enviadas à força aérea dos Estados Unidos em resposta a uma especificação detalhada [@cocomo1998, p. 6]. Os sete produtos variaram muito entre si; as cinco propostas, bem menos.

São doze pontos, de duas situações. Eles mostram algo real: **uma especificação mais precisa deixou os resultados mais parecidos.** Não acompanham um projeto ao longo do tempo. Comparam grupos diferentes, em etapas diferentes. É como fotografar crianças de cinco anos em uma escola e jovens de quinze em outra e chamar a montagem de "crescimento".

## Dois manuais, duas larguras
Existe uma segunda fonte clássica, menos citada. O laboratório de engenharia de software da Nasa publicou em 1990 um manual para gerentes com uma tabela de incerteza por etapa. O limite de cima é a estimativa vezes $1+u$; o de baixo, a estimativa dividida por $1+u$ [@sel1990, p. 3-2 e 3-3].

| Etapa concluída, no manual da Nasa | $u$ | Faixa para uma estimativa de 20 semanas |
|---|---|---|
| definição inicial | 1,00 | 10 a 40 |
| análise de requisitos | 0,75 | 11,4 a 35 |
| projeto preliminar | 0,40 | 14,3 a 28 |
| projeto detalhado | 0,25 | 16 a 25 |
| implementação | 0,10 | 18,2 a 22 |
| teste de sistema | 0,05 | 19 a 21 |

```svg alt="Dois funis sobrepostos em três etapas. O da Nasa, tracejado, é mais largo do que o de McConnell nos requisitos e no projeto" legenda="Os dois começam em 2x. Nos requisitos, um diz 1,5x e o outro, 1,75x; com o projeto preliminar, 1,25x e 1,4x. A aula alinhou as etapas, que têm nomes diferentes nos dois textos."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M86 128H360" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 5"/><polygon points="86,66 216,78 346,98 346,158 216,178 86,190" fill="#facc15" fill-opacity="0.12" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><polygon points="86,66 216,92 346,108 346,148 216,164 86,190" fill="#6aaeff" fill-opacity="0.22" stroke="#6aaeff" stroke-width="3" stroke-dasharray=""/><text x="74" y="72" font-size="15" fill="#a9b7c6" text-anchor="end">2x</text><text x="74" y="134" font-size="15" fill="#a9b7c6" text-anchor="end">1x</text><text x="74" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">0,5x</text><text x="86" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">definição</text><text x="216" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">requisitos</text><text x="346" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">projeto</text><text x="222" y="54" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Nasa, 1990</text><text x="222" y="34" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">McConnell</text></svg>
```

No mesmo ponto do projeto, os dois textos discordam. Com requisitos prontos, McConnell usa 1,5, e a Nasa, 1,75. A diferença parece pequena e não é: em 20 semanas, o limite de cima vai de 30 para 35. O alinhamento das etapas é desta aula, porque os nomes não coincidem.

O manual da Nasa também é mais honesto sobre a própria validade. Diz que os valores refletem a experiência daquele laboratório, em software de dinâmica de voo, com parâmetros tirados de três sistemas, e pede que cada leitor junte os seus [@sel1990, p. 3-1 e 3-3]. E acrescenta um conselho que muda o sentido do desenho: a boa prática é planejar **entre o centro e o limite de cima**. Os gerentes de lá contavam com 40% de crescimento do tamanho entre o projeto preliminar e o fim [@sel1990, p. 3-3]. Para quem fez a tabela, o cone nunca foi simétrico.

## O parente mais velho mora na engenharia de custos
Quem orça fábricas e estradas usa a mesma ideia há mais tempo, com outro nome: **classes de estimativa**. A associação internacional de engenharia de custos as numera, e o número maior indica o projeto menos definido. A tese de Lidiane Melo, na UFMG, resume as faixas típicas. Uma estimativa de classe 5, a mais precoce, pode variar de −20% a −50% para baixo e de +30% a +100% para cima. A de classe 4, de −15% a −30% e de +20% a +50%. A de classe 2, de −5% a −15% e de +5% a +20% [@melo2024, p. 52-55].

Duas diferenças em relação ao software saltam aos olhos. **As faixas são assimétricas**: há mais espaço para cima. E **a classe depende de quanto projeto existe, e não da data**. Uma obra que anda há um ano sem desenho detalhado continua na classe 5.

O Brasil tem uma versão pública disso. O instituto que reúne auditores de obras dos tribunais de contas publicou em 2012 uma orientação com a precisão esperada do orçamento em relação ao custo final: ±30% nos estudos preliminares, ±20% no anteprojeto, ±10% no projeto básico e ±5% no projeto executivo [@ibraop2012, p. 4]. O texto cita como referências as práticas da associação internacional, e estreita bastante o lado de cima.

Ele traz dois avisos que serviriam em qualquer capa de proposta de software. O grau de precisão **não justifica erro de projeto** nem dá direito a aditivo. E não pode ser embutido no preço como se fosse a margem de risco do construtor [@ibraop2012, p. 3-4]. A faixa descreve o que se sabe. Não é uma autorização para errar.

A lei brasileira de licitações segue a mesma escada, ao separar estudo preliminar, anteprojeto, projeto básico e projeto executivo, e exige do projeto básico um nível de precisão adequado para dimensionar a obra [@lei14133, art. 6]. A redação foi conferida em 28 de dezembro de 2026. Quando aplicar isso a um contrato real, procure a assessoria jurídica do órgão.

## O outro cone abre para o lado contrário
No noticiário, "cone da incerteza" é outra coisa: a figura dos furacões. O ponto estreito é a posição da tempestade agora, e o cone se abre para o futuro. O de software faz o oposto, e a comparação ajuda a entender os dois.

```svg alt="À esquerda, um cone que se fecha do início ao fim do projeto. À direita, um cone que se abre a partir da posição atual de um furacão" legenda="Siga o ponto amarelo em cada lado. O cone do projeto fala de previsões que ainda serão feitas. O do furacão fala de uma só previsão, feita agora."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><polygon points="24,44 24,136 176,94 176,86" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><path d="M24 90H176" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><polygon points="224,86 224,94 376,136 376,44" fill="#3a2a1a" stroke="#fb923c" stroke-width="3"/><path d="M224 90H376" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><g><circle cx="224" cy="90" r="11" fill="#0f1419" stroke="#e6edf3" stroke-width="3"/><path d="M224 74q14 2 16 14M224 106q-14-2-16-14" fill="none" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 90H176"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M236 90H376"/></circle><text x="100" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">projeto</text><text x="300" y="28" font-size="16" fill="#fb923c" text-anchor="middle" font-weight="700">furacão</text><text x="24" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">início</text><text x="176" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">fim</text><text x="224" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">agora</text><text x="376" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">dias</text><text x="100" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">errarei menos</text><text x="100" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">quando souber mais</text><text x="300" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">quanto mais longe,</text><text x="300" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">menos eu sei</text></svg>
```

O cone do furacão responde: *visto de hoje, onde a tempestade estará em cada hora futura?* Quanto mais longe, mais largo. O do software responde: *visto de cada etapa futura, quanto ainda errarei sobre o fim?* O primeiro é uma previsão feita em um só instante. O segundo é uma previsão sobre **as previsões que você ainda fará**.

O do software, por isso, promete mais do que o do furacão. Ele afirma que você vai aprender. O centro de furacões não promete aprender; ele refaz o desenho a cada poucas horas, com dados novos.

Há outra lição naquele cone. Ele é calculado com o erro médio das previsões dos dez anos anteriores, e o centro da tempestade termina dentro dele em cerca de dois terços das vezes [@broad2007, p. 654]. **Existe uma regra pública, um histórico e uma taxa de acerto conhecida.** Pergunte de onde vieram os números do cone no próximo slide de projeto que você vir. É raro alguém responder com qualquer das três coisas.

## O que pode ser respondido e o que só o tempo revela
A frase "a faixa diminui quando uma dúvida é respondida" precisa de um complemento. Nem toda incerteza é uma dúvida.

**Falta de conhecimento.** A qualidade do cadastro de creches já existe. Está nos arquivos, igual hoje e amanhã. Ninguém olhou. Uma semana de trabalho revela.

**Acaso futuro.** Alguém da equipe ficará doente em março? O servidor vai falhar? Nenhuma investigação de janeiro responde. Pode-se estimar a chance, preparar uma folga e esperar.

**Decisão alheia.** A regra de prioridade será votada pela câmara. Não é acaso nem um fato escondido. É a escolha de alguém, e pode ser influenciada, antecipada ou contornada.

Na engenharia de estruturas, a primeira costuma ser chamada de epistêmica e a segunda, de aleatória, e há um artigo conhecido cujo título pergunta se a distinção importa [@kiureghian2009]. Para decidir o que fazer na segunda-feira, importa. A terceira quase não aparece nos livros técnicos e domina os projetos públicos. As três ocupam a mesma linha na planilha de Aurora, e cada uma pede um verbo: **investigar, reservar, negociar**.

A separação também explica uma frustração comum. Uma equipe que investigou tudo o que podia ainda tem uma faixa. O que sobrou é acaso e decisão alheia. Pedir a ela mais estreitamento é pedir que invente.

## Uma faixa sem chance ao lado não diz nada
Ainda falta um pedaço da definição. "De 18 a 36 semanas" em quantos casos de cada cem? Sem essa parte, duas pessoas podem mostrar larguras diferentes e saber a mesma coisa.

Boehm escreveu 80% na nota de rodapé que quase ninguém leu. O centro de furacões usa o erro médio e acerta uns dois terços. A orientação brasileira para obras fala em "faixa de precisão esperada" e não informa a chance [@ibraop2012, p. 4]. O manual da Nasa também não. Quando alguém compara essas tabelas, compara réguas com unidades diferentes.

A chance muda muito a largura. Se o erro seguir a mesma curva lognormal, um fator 2 que cobre 80% dos casos precisa subir para 2,4 para cobrir 90%, e para 4 para cobrir 99%. **Uma equipe pode "estreitar" a faixa pela metade sem aprender nada: é suficiente trocar 99% por 80% e não avisar.** É uma borracha mais educada do que a do slide, e mais difícil de notar.

## Quem discorda de quem
::: debate O cone é útil ou atrapalha?
**McConnell** o defende como o **melhor caso possível**: o cone mostra o erro de estimadores habilidosos em projetos bem conduzidos. Quem não toma decisões que eliminem variação não terá um cone, e sim uma nuvem que dura até o fim [@mcconnell2008, p. 4-5].
**Bossavit** responde que, com essa ressalva, a figura deixou de poder ser desmentida: se a faixa encolhe, o cone acertou; se não encolhe, o projeto foi mal conduzido. Para ele, o desenho empresta autoridade a uma frase banal, a de que o futuro é incerto [@bossavit2017].
**Todd Little** foi aos dados. Em projetos de uma empresa de software, a faixa de incerteza ficou quase igual do começo ao fim [@little2006].
**Esta aula** fica com uma parte de cada um. De McConnell, a causa: decisões estreitam, calendário não. De Bossavit, a exigência de que a afirmação possa dar errado. De Little, a obrigação de medir o próprio cone antes de prometer um.
:::

Repare que McConnell e a primeira passada desta aula concordam no essencial. O texto dele diz que a faixa só diminui com decisões, e que a pergunta "se eu lhe der mais uma semana, você refina a estimativa?" não tem como ser atendida [@mcconnell2008, p. 4]. Breno discordaria desse último ponto. Uma semana de estimativa não refina nada. Uma semana de **fichas** refina. O que importa é o que se faz com ela.

# imagine
## O azulejo acerta quase tudo e engana em dois pontos
**Onde acerta.** O cano já está podre ou já está bom. Esperar não muda o cano nem o orçamento. A incerteza está na sua cabeça e na do pedreiro, e uma manhã de trabalho a tira de lá. É o retrato da falta de conhecimento.

**Onde engana, primeiro.** Quebrar o azulejo nem sempre encolhe o orçamento. Suponha que o cano esteja podre e que o estrago vá para dentro da parede, até onde ninguém vê. Antes, você imaginava de dois a vinte dias, apostando no lado bom. Agora sabe que está no lado ruim, e ele é larguíssimo. Você aprendeu, e a sua faixa prática **aumentou**. "Linha a linha" mostra quando isso acontece e por que a investigação valeu a pena mesmo assim.

**Onde engana, depois.** Um azulejo informa sobre o cano que está atrás dele. A reforma pode ter outro defeito, na fiação, que nenhum azulejo mostra. Quem escolhe onde quebrar escolhe também o que continuará sem saber. Costuma-se abrir a parede que dá menos trabalho, e não a que preocupa mais.

**O que esconde.** A manhã custou dinheiro, e a parede ficou aberta. Investigar tem preço, faz sujeira e atrasa a parte bonita. A pergunta honesta não é "vale a pena saber?". É "o que eu faria diferente se soubesse?". Se a resposta for "nada, vou reformar do mesmo jeito", deixe o azulejo em paz.

# preveja
## As pessoas atualizam pouco, tarde e na direção errada
A pergunta da primeira passada tem resposta desconfortável: depois de quatro semanas sem resposta, a faixa é a mesma. Muita gente prevê que diminui. A pesquisa ajuda a entender o que se passa com estimativas reais quando o tempo anda.

**Pouco.** Jirat Pasuksmit e colegas acompanharam 19.349 itens de trabalho em sete projetos abertos, depois de entrarem em um ciclo. Só 10% tiveram o tamanho estimado alterado. Entre os alterados, 57% subiram, e a subida típica foi de 58% a 100% [@pasuksmit2022, p. 2-4]. Estimativas ficam paradas quase sempre e, quando se mexem, dão um salto.

**Tarde.** Mariela Pluutus examinou, em trabalho de graduação na Universidade de Leiden, cinco anos de manutenção de um sistema, com 1.623 mudanças concluídas. Em 53,4% delas o esforço passou da primeira estimativa. O dado que interessa aqui é outro: **46,8% das revisões de estimativa foram registradas depois que a estimativa em vigor já tinha estourado** [@pluutus2026, p. 3 e 23]. Uma revisão feita depois do estouro não é previsão. É o registro de um fato consumado.

**Nem sempre para melhor.** Stephen MacDonell e Martin Shepperd compararam as estimativas originais e as revisadas de 16 projetos de uma mesma organização. O erro em tamanho, sem olhar a direção, caiu de 17.482 para 13.741 horas nas três fases principais, uns 21%. O erro **com sinal**, que mostra o viés, piorou: a soma das estimativas originais ficou 329 horas acima do realizado, e a das revisadas, 2.994 horas abaixo [@macdonell2003, p. 9-10]. As revisões ficaram mais próximas uma a uma e mais otimistas em conjunto.

**Presas ao primeiro número.** A revisão de MacDonell e Shepperd lembra um estudo de Magne Jørgensen e Dag Sjøberg: estimativas feitas muito cedo ganham um peso que não merecem, mesmo quando o andamento mostra que estavam erradas [@macdonell2003, p. 3]. Um número dito na primeira reunião vira referência para todos os seguintes. Quem anuncia 18 semanas "só para ter uma ideia" acabou de escolher o centro das próximas faixas.

O resultado sobre o sinal merece atenção, porque desfaz a leitura ingênua do cone. A faixa pode estreitar **em volta do lugar errado**. O desenho mostra largura. Não mostra centro.

## O olho procura a linha do meio
Em agosto de 2004, o furacão Charley avançava para a Flórida. Por mais de um dia, a linha central das previsões passou por Tampa. A região de Charlotte, ao sul, estava dentro do cone. Horas antes de tocar a terra, a tempestade virou, e foi ali que ela bateu. Muita gente não tinha saído. O diretor do centro de furacões lembrou que aquela área esteve no cone por quatro dias [@broad2007, p. 656-657].

Kenneth Broad e colegas reuniram entrevistas, jornais, pesquisas públicas e 962 comentários enviados ao serviço de meteorologia. Encontraram um padrão: as pessoas olhavam a linha, viam que ela não passava por sua cidade e se sentiam seguras. Outras achavam que fora do contorno não haveria dano. Os autores escrevem que a linha chega a **subverter a mensagem** de um desenho feito para mostrar incerteza [@broad2007, p. 663]. Eles também avisam que nada disso prova que a figura causou as decisões, porque sair de casa depende de muitas coisas [@broad2007, p. 658].

Leve isso para o slide de projeto. Mostre "18 a 36 semanas, provável 27", e a sala sairá com 27. Aurora fez bem em escrever só os limites. Se for preciso mostrar um centro, mostre também quantas vezes ele falhou.

::: exemplo Três previsões erradas sobre a própria faixa
**"Já passamos da metade do prazo, então já sabemos quase tudo."** A metade do calendário não é a metade das dúvidas. Muitas equipes começam pelo que sabem fazer.
**"Contratamos especialistas, a faixa vai cair."** Eles podem saber que ela deveria ser maior.
**"Nenhuma notícia ruim apareceu."** Alguém procurou?
:::

## Por que tanta gente espera em vez de olhar
Há uma razão boa e uma ruim para adiar a investigação. A boa: às vezes a resposta ficará mais barata sozinha. Se o fornecedor vai publicar a documentação no mês que vem, pagar para descobrir hoje é desperdício.

A ruim é o medo. Breno se ofereceu para contar os erros, e Lurdes temeu a má notícia. Enquanto ninguém olha, o plano de 18 semanas continua possível. A ignorância protege uma esperança. Aurora respondeu bem: a notícia já existe, e só falta ler.

Existe um teste para distinguir as duas razões. Pergunte: "em que data a resposta chega se não fizermos nada?". Se houver uma data e um motivo, esperar é um plano. Se a resposta for "vai ficando mais claro", é medo ou hábito.

# rodar
## O que duzentas fichas conseguem dizer
Breno pediu uma semana para sortear 200 fichas. Por que 200, e não 20 ou 2.000? A resposta mostra o que se compra com uma investigação.

Suponha que 60 das 200 tenham erro: 30%. O cadastro inteiro terá uma proporção parecida, e não idêntica. A margem usual, que cobre 95% dos sorteios, é
$$ 1{,}96\sqrt{\frac{p(1-p)}{n}} $$
Com $p = 0{,}30$ e $n = 200$, são 6,4 pontos percentuais: entre 24% e 36%.

| Fichas | Margem, se 30% têm erro | Trabalho, a 40 por dia |
|---|---|---|
| 50 | 12,7 pontos | pouco mais de 1 dia |
| 200 | 6,4 pontos | 5 dias |
| 800 | 3,2 pontos | 20 dias |

Quatro vezes mais fichas cortam a margem pela metade. **O primeiro dia de investigação rende muito mais do que o último.** O tamanho do cadastro quase não aparece na conta: 200 fichas informam sobre dez mil ou sobre cem mil com a mesma margem, desde que o sorteio seja de verdade. Pegar as 200 primeiras da gaveta mais próxima não é sorteio, e a fórmula deixa de valer.

A amostra também não faz tudo. Se nenhum erro grave aparecer em 200 fichas, ainda é possível que até cerca de 1,5% do cadastro o tenha. Em um cadastro de dez mil crianças, são 150. Um teste que não achou o problema estreita a faixa dele sem levá-la a zero.

## De porcentagem a semanas
Aurora não precisa saber a taxa de erro. Precisa saber quantas semanas. A passagem de uma coisa à outra foi feita por Breno, e nela há uma suposição escondida: quanto tempo leva corrigir uma ficha.

Digamos que 30% de 12 mil fichas sejam 3.600, e que cada uma tome 6 minutos. São 360 horas. Com uma pessoa a 38 horas por semana, dá 9,5 semanas, o centro da faixa de 9 a 10. Refaça com as pontas da margem: 24% dão 7,6 semanas, e 36%, 11,4. **A faixa que sai só da amostra é de 7,6 a 11,4, mais larga do que a de Breno.** Ele provavelmente usou outra informação, como a de que quase todos os erros são do mesmo tipo. Aurora deveria perguntar qual.

É um exercício saudável com qualquer faixa que encolheu. Peça a conta que liga a evidência ao número novo. Muitas vezes a investigação foi real, e o estreitamento foi maior do que ela permitia. Os números desta seção são inventados para a aula.

## Somar extremos não é somar chances
A faixa de Aurora junta três sortes ou três azares. "Se tudo der errado, 36." Para dar 36, o cadastro precisa ser péssimo, o acesso precisa demorar o máximo **e** a votação precisa ser a pior possível. A faixa de extremos é larga por construção, e ninguém sabe que chance ela cobre.

Suponha, para comparar, que cada dúvida possa cair em qualquer ponto da sua faixa com a mesma chance, e que elas não se influenciem. Então dá para calcular a faixa que contém 90% dos casos.

| Situação | Faixa de extremos | Largura | Faixa de 90% | Largura |
|---|---|---|---|---|
| nada investigado | 18 a 36 | 18 | 21,9 a 32,1 | 10,2 |
| só o cadastro (9 a 10) | 25 a 36 | 11 | 27,0 a 34,0 | 7,0 |
| só o acesso (5 a 6) | 20 a 33 | 13 | 22,3 a 30,7 | 8,4 |
| só a regra (2 a 3) | 19 a 34 | 15 | 21,7 a 31,3 | 9,6 |

Três coisas aparecem. O resultado final do caso, 29 semanas, estava confortável nas duas primeiras linhas, em qualquer das faixas. O centro andou de 27 para 30,5 com a resposta sobre o cadastro: **a faixa encolheu e mudou de lugar**. E as dúvidas não pesam em proporção à largura. Em extremos, resolver o cadastro, o acesso e a regra tira 7, 5 e 3 semanas. Na faixa de 90%, tira 3,2, 1,8 e 0,6. A maior dúvida vale ainda mais do que parecia, porque o que se soma são os quadrados, como mostra [aula:pert].

As duas faixas são legítimas. A de extremos serve para perguntar "o que é possível?". A de 90% serve para prometer. O erro é mostrar uma e deixar a sala entender a outra. Escreva sempre a chance ao lado. Como chegar a ela com honestidade é assunto de [aula:faixa].

## Vale a pena investigar? A conta que decide
A primeira passada ordenou as dúvidas por semanas de faixa encolhidas por semana gasta. É uma boa regra para começar. Ela tem um defeito: mede largura, e a prefeitura não paga por largura. Paga por decisões ruins.

Um caso. Lurdes pode anunciar a abertura para antes ou para depois do período de matrícula.

- **Adiar** custa 40 mil reais com certeza, de sistema antigo funcionando por mais tempo.
- **Anunciar cedo** não custa nada se o cadastro for bom. Se for ruim, custa 120 mil: mutirão, atendimento manual, famílias remarcadas.

Hoje, Aurora dá 50% de chance para cada estado do cadastro. Anunciar cedo custa, em média, 60 mil; adiar custa 40 mil. Sem saber mais nada, adia-se.

Agora imagine que alguém revele a verdade antes da decisão. Se for bom, anuncia-se cedo e o custo é zero. Se for ruim, adia-se: 40 mil. A média é 20 mil. **Saber a verdade economiza 20 mil**, a diferença entre 40 e 20. É o teto do que a investigação vale. Se a semana de Breno custar 6 mil, vale a pena. Se custasse 30 mil, não.

Uma amostra não revela a verdade inteira. O programa calcula quanto vale ver 5, 20, 50 ou 200 fichas, supondo que o cadastro bom tenha 10% de fichas com erro e o ruim, 30%. A primeira coluna é a crença de que ele é ruim.

```python rodar
from math import comb

ADIAR, ERRAR = 40, 120  # mil reais
RUIM, BOM = 0.30, 0.10  # fração de fichas com erro


def chance(k, n, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def custo(crenca, n):
    """Custo esperado de decidir depois de ver n fichas."""
    total = 0.0
    for k in range(n + 1):
        ruim = crenca * chance(k, n, RUIM)
        bom = (1 - crenca) * chance(k, n, BOM)
        total += min(ERRAR * ruim, ADIAR * (ruim + bom))
    return total


print("crença   sem ver", *(f"{n:>5}" for n in (5, 20, 50, 200)))
for crenca in (0.05, 0.33, 0.50, 0.95):
    antes = custo(crenca, 0)
    ganhos = [antes - custo(crenca, n) for n in (5, 20, 50, 200)]
    print(f"{crenca:6.0%}{antes:10.1f}", *(f"{g:5.1f}" for g in ganhos))
```

**Leia a linha de 50%.** Vinte fichas já compram 13 dos 20 mil possíveis. Cinquenta compram 18. As duzentas chegam aos 20, e as 150 últimas acrescentaram menos de 2 mil. Para *esta* decisão, Breno poderia ter voltado em um dia e meio.

**Leia as outras linhas.** Quem já acredita com 95% de certeza que o cadastro é ruim ganha quase nada: adiaria de qualquer jeito. Quem acredita que ele é bom ganha pouco. O valor máximo está perto de um terço, onde as duas opções custam o mesmo e uma informação pequena vira a decisão.

```svg alt="Triângulo verde do valor da informação em função da crença: zero nas pontas, máximo perto de um terço" legenda="Quanto vale saber a verdade, em milhares de reais, para cada crença inicial. Acima da linha amarela, o teste compensa. Nas pontas a decisão já está tomada, e saber não muda nada."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M52 30V196H380" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="52,196 159,63 372,196" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3.5"/><path d="M52 166H372" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="112" y="158" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">custo do teste: 6 mil</text><circle cx="212" cy="96" r="6" fill="#e6edf3"/><text x="224.0" y="92" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">hoje: 20 mil</text><text x="158.66666666666666" y="52.64999999999998" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">ponto de virada</text><text x="44" y="101" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="44" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="52" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="158.66666666666666" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">33%</text><text x="372" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="212" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">crença de que o cadastro é ruim</text></svg>
```

A conclusão contraria a intuição de que se deve investigar o que é mais incerto. **Investigue o que pode mudar a decisão.** Uma dúvida enorme que não muda nada vale zero. Uma dúvida pequena em cima do ponto de virada vale muito.

## A medicina chegou à mesma conta por outro caminho
Um exame também custa dinheiro, demora e às vezes machuca. Em 1980, Stephen Pauker e Jerome Kassirer derivaram dois limiares para a decisão de pedir um. Abaixo do primeiro, a doença é tão improvável que não se trata nem se examina. Acima do segundo, é tão provável que se trata sem examinar. **Só entre os dois o exame vale a pena**, porque só ali o resultado muda a conduta [@pauker1980].

É a figura do valor da informação, com outro nome nas pontas. A linha de 95% do programa é o paciente que será tratado de qualquer jeito. A linha de 5% é o que irá para casa. O exame pedido por hábito, que todos sabem que não mudará nada, tem um parente no mundo dos projetos: a prova de conceito que ninguém vai deixar reprovar.

A comparação traz mais um aprendizado. Médicas e médicos discutem a chance de o exame errar. Equipes quase nunca discutem a chance de o protótipo enganar. Um teste com 200 fichas de uma única escola pode dizer que o cadastro é ótimo e estar errado sobre a cidade. Anote, ao lado de cada investigação, **como ela poderia nos enganar**.

Martin Vilela, Gbenga Oluyemi e Andrei Petrovski mostraram o efeito em um caso da indústria do petróleo. Quando a imprecisão dos dados entrou na conta, o valor da aquisição caiu, e a decisão passou de "comprar os dados" para "não comprar" [@vilela2019]. Um dado confuso vale menos do que parece na hora em que se pede o orçamento dele.

## O quadro de dúvidas, preenchido
Lurdes terminou a primeira passada pedindo um nome e uma data para cada dúvida. Este é o quadro que Aurora poderia usar. As três últimas colunas são as que faltam em quase todo registro.

| Dúvida | Tipo | Faixa hoje | Quem responde e até quando | O que mudaria se soubéssemos | Quando paramos |
|---|---|---|---|---|---|
| Qualidade do cadastro | falta de conhecimento | 2 a 10 semanas | Breno, sexta-feira | data anunciada; mutirão ou não | 50 fichas, se a taxa sair de 15% a 25%, mais 150 |
| Acesso ao sistema antigo | decisão alheia | 3 a 9 semanas | Aurora pede hoje; resposta em 14 dias | ordem das tarefas; plano sem acesso | no 15º dia, segue sem ele |
| Regra de prioridade | decisão alheia | 1 a 5 semanas | assessora acompanha a votação | duas telas ou uma | não investigar; deixar a regra configurável |
| Falta de gente em março | acaso | 0 a 2 semanas | ninguém | nada | reservar 1 semana |

A quinta coluna faz o trabalho pesado. Se a célula ficar vazia, a dúvida é curiosidade. A sexta evita o vício oposto, o de investigar para sempre porque ainda há o que saber.

Veja a terceira linha. A melhor resposta a uma decisão alheia pode ser **deixar de depender dela**. Se a regra de prioridade virar um parâmetro do sistema, a votação pode sair em qualquer data. A faixa encolheu sem que ninguém tenha respondido nada. É um terceiro caminho, ao lado de investigar e reservar, e costuma ser uma decisão de arquitetura.

## Meça o seu próprio cone em uma tarde
O antídoto para um cone de livro é o registro da casa. São precisos uns dez trabalhos concluídos, com pelo menos duas estimativas cada um, feitas em etapas diferentes. O roteiro:

1. Para cada trabalho e cada etapa, anote três números: o total previsto na época, o que já tinha sido gasto e o total real.
2. Calcule duas razões. **Do total**: real dividido por previsto. **Do restante**: (real − gasto) dividido por (previsto − gasto).
3. Ponha as razões em ordem, por etapa. Descarte mentalmente a maior e a menor. As que sobram nas pontas dão uma faixa rústica de 80%, com dez trabalhos.
4. Olhe o meio da lista. Se a razão do meio for 1,3, a casa erra o centro, e estreitar a faixa não resolve.

Veja um exemplo inventado, com dez projetos.

| Etapa | Razão do total: ponta baixa, meio, ponta alta | Razão do restante |
|---|---|---|
| proposta | 0,8 · 1,3 · 2,6 | 0,8 · 1,3 · 2,6 |
| requisitos prontos | 0,9 · 1,3 · 2,1 | 0,9 · 1,4 · 2,4 |
| metade do prazo | 0,9 · 1,2 · 1,5 | 0,8 · 1,4 · 2,3 |

A coluna do meio conta uma história animadora. A da direita conta outra: esta casa chega à metade do prazo sem saber prever melhor o que falta. E o centro está sempre acima de 1. O primeiro remédio é multiplicar as propostas por 1,3. O segundo é descobrir que dúvidas ficam para a segunda metade.

Dez trabalhos dão uma medida grosseira. Mesmo assim, ela tem o que falta à maioria dos cones em circulação: uma origem.

# linhas
## Aprender encolhe a incerteza em média, e só em média
A frase central desta aula pode ser demonstrada, e a demonstração traz uma surpresa. Seja $X$ a duração do projeto, desconhecida, e $Y$ o resultado de uma investigação, que ainda não foi feita. Antes dela, a incerteza é a variância $\text{Var}(X)$. Depois de ver um resultado $y$, passa a ser $\text{Var}(X \mid Y = y)$.

::: teorema A incerteza média depois de aprender nunca é maior
$\displaystyle E\big[\text{Var}(X \mid Y)\big] = \text{Var}(X) - \text{Var}\big(E[X \mid Y]\big) \le \text{Var}(X)$
A igualdade vale só quando a investigação não move a previsão central, seja qual for o resultado.
:::

::: demonstracao
Chame $M = E[X \mid Y]$, a previsão depois do resultado. Escreva $X - E[X] = (X - M) + (M - E[X])$. Eleve ao quadrado e tire a média. O termo cruzado é $2E[(X-M)(M - E[X])]$. Fixado $Y$, o segundo fator é constante e a média do primeiro é zero, logo o termo cruzado some. Sobra
$$ \text{Var}(X) = E[(X-M)^2] + E[(M - E[X])^2] = E[\text{Var}(X \mid Y)] + \text{Var}(M) $$
Como $\text{Var}(M) \ge 0$, segue o resultado. Ela é zero apenas quando $M$ não varia.
:::

O que o teorema dá e o que ele não dá:

- **Ele não fala de tempo.** Não há calendário na fórmula. Esperar é uma investigação cujo resultado é sempre o mesmo: $M$ não se move, e a igualdade vale. É a resposta da primeira passada em forma de conta.
- **O quanto se ganha é o quanto a previsão pode mudar.** $\text{Var}(M)$ mede isso. Uma investigação da qual todos já sabem o resultado não estreita nada. Se você só faz testes que sempre passam, não está aprendendo.
- **Vale para a média dos resultados possíveis.** Um resultado específico pode deixar a faixa maior.

## Um azulejo que alarga a faixa
O último ponto merece um exemplo. Você acha que há 80% de chance de o cano estar bom, e o conserto levar de 2 a 3 dias. Nos outros 20%, está podre, e leva de 4 a 20. Dentro de cada faixa, qualquer valor é igualmente provável.

| Momento | Previsão central | Desvio padrão |
|---|---|---|
| antes de abrir | 4,4 dias | 4,3 dias |
| abriu, cano bom | 2,5 dias | 0,3 dia |
| abriu, cano podre | 12 dias | 4,6 dias |

O desvio cresceu no caso ruim: de 4,3 para 4,6. Na média dos dois, a variância caiu de 18,8 para 4,3, e o teorema está satisfeito. **Quem abriu a parede e viu a faixa aumentar não foi enganado pela teoria.** Tirou o resultado menos comum.

Emmanuel Letier, David Stefan e Earl Barr registram o mesmo fato em um trabalho sobre decisões de arquitetura: a informação nova pode aumentar ou diminuir a incerteza. Eles acrescentam que, na prática, o aumento costuma denunciar excesso de confiança na faixa inicial [@letier2014, p. 3].

Isso leva a uma distinção útil. Se a faixa de Aurora é o conjunto de **tudo o que se julga possível**, de 18 a 36, nenhuma investigação pode levá-la para fora dali. Uma resposta só risca possibilidades. Se, depois do teste, a faixa for de 25 a 41, não houve aprendizado dentro do modelo. O modelo estava errado: alguém não tinha imaginado 41. A reação certa muda. No primeiro caso, atualize o plano. No segundo, **desconfie também das outras linhas da planilha**, porque foram escritas pela mesma imaginação.

## O cone que se desenha sozinho
Há um motivo para a faixa do total encolher mesmo quando ninguém aprende nada. Ele engana muita gente experiente.

Suponha que a equipe seja sempre igualmente ruim para prever o que **falta**: erra por um fator 2, para mais ou para menos, do primeiro ao último dia. Seja $d$ a fração já feita. O feito é conhecido. O total previsto vai de
$$ d + \frac{1-d}{2} \quad \text{a} \quad d + 2(1-d) $$

| Feito | Total, em relação ao centro | Fator entre as pontas |
|---|---|---|
| 0% | 0,50 a 2,00 | 4,0 |
| 25% | 0,63 a 1,75 | 2,8 |
| 50% | 0,75 a 1,50 | 2,0 |
| 75% | 0,88 a 1,25 | 1,4 |
| 90% | 0,95 a 1,10 | 1,2 |

```svg alt="Duas linhas vermelhas paralelas em 2x e 0,5x, e um funil azul que se fecha entre elas conforme o trabalho avança" legenda="As linhas vermelhas não se aproximam: a equipe prevê o que falta sempre com o mesmo erro. O funil azul se fecha assim mesmo, porque o já feito entra na conta do total."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M56 54H350M56 186H350" stroke="#fb8b8b" stroke-width="3.5"/><polygon points="56,54 71,56 86,59 101,61 116,64 131,67 146,69 161,72 176,75 191,78 206,81 221,85 236,88 251,91 266,95 281,99 296,103 311,107 326,111 341,115 341,122 326,125 311,127 296,130 281,133 266,135 251,138 236,141 221,144 206,147 191,151 176,154 161,157 146,161 131,165 116,169 101,173 86,177 71,181 56,186" fill="#6aaeff" fill-opacity=".25" stroke="#6aaeff" stroke-width="3"/><text x="46" y="59" font-size="15" fill="#a9b7c6" text-anchor="end">2x</text><text x="46" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">1x</text><text x="46" y="191" font-size="15" fill="#a9b7c6" text-anchor="end">0,5x</text><text x="350" y="42" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">erro sobre o que falta</text><text x="74" y="114" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">erro sobre o total</text><text x="56" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="206" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">quanto já foi feito</text><text x="341" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">95%</text></svg>
```

Sai um cone perfeito. Nenhuma dúvida foi respondida, e a habilidade de prever não melhorou. O que mudou é que uma parte crescente do total virou passado. O guia de custos do governo dos Estados Unidos descreve o mecanismo sem disfarce: as estimativas ficam mais certas à medida que **custos reais substituem estimativas anteriores** [@gao2020, p. 23].

A diferença prática é enorme. Uma equipe com 75% feito mostra um total com erro de 1,4 e parece segura. A diretoria, porém, não decide sobre o que já foi gasto. Decide sobre o que falta, e ali o erro continua de 4 para 1. **Peça sempre a faixa do que falta.** É a única que serve para decidir continuar, parar ou contratar.

O mecanismo também oferece uma forma de reler a briga entre o cone e os dados de Little. Quem mede o erro sobre o total verá um estreitamento quase obrigatório. Quem mede sobre o restante pode ver uma linha reta. O resumo de Little diz que a faixa ficou quase igual ao longo do projeto [@little2006]; não tivemos acesso ao texto completo para verificar a definição usada. A pergunta a fazer a qualquer gráfico de cone é essa: *dividido por quê?*

## Simétrico no desenho, torto na média
Os rótulos 4x e 0,25x são simétricos em proporção. O olho conclui que o centro é a melhor aposta para o orçamento. Não é.

Suponha que o erro siga a curva lognormal, com o ponto do meio na linha central, e que as pontas cubram 80% dos casos, como na nota de Boehm. A média fica acima do meio, porque dobrar acrescenta mais do que cortar pela metade retira. Com desvio $s$ no logaritmo, a média é o ponto do meio vezes $e^{s^2/2}$. E $s = \ln(k)/1{,}28$.

| Fator nas pontas | Média em relação ao centro |
|---|---|
| 4 | 1,80 |
| 2 | 1,16 |
| 1,5 | 1,05 |
| 1,25 | 1,02 |

Na ideia inicial, quem tem dez projetos com o mesmo centro e reserva dez vezes esse centro ficará, em média, **80% abaixo** do necessário. Não é preciso que ninguém seja otimista. É aritmética de quantidades que se multiplicam. No fim do cone, o efeito desaparece.

O manual da Nasa recomendava planejar entre o centro e o limite de cima [@sel1990, p. 3-3]. Agora há uma razão matemática para o conselho.

## Por que os projetos aprovados atrasam mesmo com estimadores neutros
Bossavit estranhou a simetria por outro motivo: projetos atrasam muito mais do que adiantam [@bossavit2017]. Uma explicação é o otimismo, que fica para [aula:atraso]. Existe outra, que não culpa ninguém.

Cinco fornecedores avaliam o mesmo trabalho. Todos são honestos e erram para os dois lados com igual frequência. A prefeitura escolhe o menor preço. O escolhido não é um fornecedor qualquer: é aquele cujo erro, desta vez, foi mais para baixo.

::: teorema Escolher o menor cria atraso
Se $n$ estimativas independentes têm, cada uma, 50% de chance de ficar abaixo do custo real, a menor fica abaixo com probabilidade $1 - 2^{-n}$.
:::

::: demonstracao
A menor fica acima do custo real só quando todas ficam. Pela independência, isso tem probabilidade $(1/2)^n$. O complemento dá o resultado.
:::

Com cinco propostas, são 97%. O tamanho do estouro depende da largura do cone no momento da escolha. Com as mesmas curvas lognormais, em simulação feita para a aula, o custo mediano ficou 84% acima da menor de cinco propostas quando o fator era 2, e 25% acima quando o fator era cerca de 1,3.

**Quanto mais cedo se escolhe pelo menor número, mais caro é o engano.** Magne Jørgensen estudou esse efeito de seleção em estimativas de software [@jorgensen2013]. O mesmo raciocínio vale dentro de casa: quando a diretoria aprova, entre vinte ideias, as que parecem mais baratas, ela está recolhendo os erros para baixo. Essa extensão é desta aula.

## O valor de saber, em três linhas
A conta de Lurdes tem forma geral. Seja $a$ uma opção, $\omega$ o estado do mundo e $C(a, \omega)$ o custo. O **valor da informação perfeita** é
$$ V = \min_a E[C(a, \omega)] - E\left[\min_a C(a, \omega)\right] $$

::: teorema Saber nunca prejudica quem decide sozinho
$V \ge 0$, e $V = 0$ quando existe uma opção que é a melhor em todos os estados.
:::

::: demonstracao
Para qualquer opção fixa $a'$, $\min_a C(a,\omega) \le C(a', \omega)$ em cada estado. Tirando médias, $E[\min_a C] \le E[C(a',\omega)]$. Como vale para todo $a'$, vale para o que minimiza o lado direito. Logo $V \ge 0$. Se uma opção $a^*$ é a melhor em todos os estados, os dois termos são $E[C(a^*,\omega)]$, e $V = 0$.
:::

Letier e colegas levaram essa ideia, criada na análise de decisão dos anos 1960, para requisitos e arquitetura de software. Eles alertam para uma confusão comum: **sensibilidade não é valor**. Um parâmetro pode mexer muito no resultado e não valer nada, se nunca altera a escolha [@letier2014, p. 3-4]. Citam também a experiência de um consultor com 20 casos de investimento em tecnologia: a maioria das variáveis tinha valor zero, e as que mais valiam eram as que o cliente nunca tinha medido [@letier2014, p. 3]. É um relato de prática, e não um estudo controlado.

O teorema tem uma condição no título. *Quem decide sozinho.* Em uma organização, a informação chega a outras pessoas, que reagem. Uma faixa de 25 a 36 pode ser usada contra quem a trouxe, pode vazar antes da hora ou pode derrubar um projeto bom. Nesses casos saber pode custar caro a alguém, e a matemática de uma pessoa só não vê. É por isso que "Quebre de propósito" fala de poder.

## Por qual dúvida começar, quando uma delas pode acabar com tudo
A primeira passada avisou: uma dúvida capaz de derrubar o projeto merece resposta mesmo com retorno baixo. Dá para dizer a ordem exata.

Imagine testes que reprovam o projeto se falharem. O teste $i$ custa $c_i$ e tem chance $p_i$ de reprovar, sem influência entre eles. Se um reprova, para-se, e os demais nem são pagos.

::: teorema A ordem que gasta menos
O custo esperado é mínimo quando os testes são feitos em ordem crescente de $c_i / p_i$.
:::

::: demonstracao
Tome uma ordem qualquer e dois testes vizinhos, $i$ antes de $j$. Seja $q$ a chance de chegar até eles. O trecho custa $q\,[c_i + (1-p_i)c_j]$. Trocando os dois, custa $q\,[c_j + (1-p_j)c_i]$. O que vem depois não muda, porque a chance de passar pelos dois é a mesma. A primeira ordem é melhor quando
$$ c_i + (1-p_i)c_j \le c_j + (1-p_j)c_i \iff p_j c_i \le p_i c_j \iff \frac{c_i}{p_i} \le \frac{c_j}{p_j} $$
Se uma ordem tem vizinhos fora dessa sequência, trocá-los não aumenta o custo. Repetindo, chega-se à ordem crescente, e nenhuma é melhor.
:::

O resultado é antigo em inspeção de sistemas, e uma revisão recente percorre as variantes em que ele falha, como testes com dependência ou precedência [@unluyurt2025, p. 25-29].

Na creche: o cadastro custa 1 semana e tem 10% de chance de inviabilizar o projeto; o acesso, 2 semanas e 40%; a regra, 5 semanas e 40%. As razões são 10, 5 e 12,5. A melhor ordem é acesso, cadastro, regra, com custo esperado de 5,3 semanas. A ordem da primeira passada, cadastro antes, dá 5,5. **A diferença pequena é informação também: quando duas ordens quase empatam, comece pela que a equipe consegue iniciar hoje.**

## Responder é um dos jeitos de encolher, e há outros dois
Esta aula insiste em responder dúvidas. A faixa também encolhe por dois outros caminhos legítimos, e eles são subestimados porque não parecem pesquisa.

**Desligar.** Fazer com que a resposta deixe de importar. A regra de prioridade como parâmetro do sistema é um caso. Outro: importar as fichas como estão e corrigi-las quando a família aparecer, em vez de limpar tudo antes. A qualidade do cadastro continua desconhecida e sai do caminho da data.

**Cortar.** Tirar da promessa a parte incerta. "Em 24 semanas, inscrição nova pelo sistema. As antigas continuam no processo atual até o meio do ano." A faixa da promessa encolheu porque ela ficou menor.

| Caminho | O que se paga | Quando é a melhor opção | O risco |
|---|---|---|---|
| Responder | dias de investigação | a resposta existe e é barata | investigar o que não muda nada |
| Desligar | construção mais flexível, talvez para sempre | a resposta depende de outros ou vai mudar de novo | pagar por flexibilidade que ninguém usará |
| Cortar | valor que fica para depois | há uma parte útil sem a dúvida | o "depois" que nunca chega |

Os três passam no teste da borracha, porque em todos algo mudou de verdade: o conhecimento, o projeto ou a promessa. Apagar o 36 do slide não muda nenhum dos três. Na refinaria da próxima parte, havia a opção de desligar: estudar o projeto com outro petróleo, sem depender da sócia. A tese de Lidiane Melo registra que alternativas assim não foram estudadas na fase em que deveriam ser [@melo2024, p. 115].

## Quando se comprometer: em degraus, e não de uma vez
Adiar o compromisso até o cone fechar é o conselho mais repetido. McConnell sugere uns 30% do caminho como ponto razoável [@mcconnell2008, p. 6]. O conselho esquece que esperar também custa, e que muitos compromissos podem ser partidos.

Compare três jeitos de contratar o sistema de creches, com a faixa de 18 a 36 semanas aberta.

| Jeito | Quem carrega a dúvida | O que acontece se o cadastro for ruim |
|---|---|---|
| Preço fechado para tudo, hoje | o fornecedor, no papel | ele cobra margem alta, ou renegocia sob pressão |
| Por hora, sem limite | a prefeitura | paga tudo, e ninguém tem pressa de descobrir |
| Em degraus | cada parte, no que controla | a etapa 1 mostra, e a etapa 2 é contratada com a faixa nova |

No terceiro, contrata-se primeiro a resposta: duas semanas para contar fichas e testar o acesso, com preço fixo e o direito de parar. O contrato grande vem depois, sobre uma faixa que diminuiu com fatos. O preço dos degraus é uma segunda negociação e o risco de a melhor equipe não esperar.

A lei brasileira de licitações reconhece o problema quando a contratação acontece cedo. Na contratação integrada, em que a empresa também elabora o projeto básico, o edital precisa trazer uma matriz que distribua os riscos, e os ligados à escolha da solução ficam com quem a escolheu [@lei14133, art. 22]. É a ideia desta seção em linguagem jurídica: **quem contrata na ponta larga do cone deve escrever quem fica com a largura.**

## As três regras em uma frase
As três regras desta aula, juntas, cabem em uma frase. Se a dúvida pode **matar** o projeto, ordene por custo dividido pela chance. Se pode **mudar uma decisão**, compare o custo com o valor de saber. Se só **alarga a faixa**, use as semanas encolhidas por semana gasta.

# quebre
## O que acontece quando alguém mede o cone
A afirmação "a incerteza diminui ao longo do projeto" parece pedir um teste. Poucos o fizeram, e os resultados não formam um coro.

**Software, uma empresa.** Todd Little usou os registros da Landmark, onde trabalhava. A precisão das estimativas de duração seguiu uma lognormal, e a faixa de incerteza ficou quase idêntica ao longo do projeto, em conflito com a leitura popular do cone [@little2006]. É uma empresa só, com estimativas feitas para relatórios de andamento.

**Software, a equipe de Boehm.** Pongtip Aroonvatanaporn, Chatchai Sinthop e Barry Boehm partem de uma queixa: feita a estimativa inicial, pouco se faz para recalibrá-la. Construíram um acompanhamento que reestima o esforço conforme o código aparece, e apresentam dados de projetos dentro do cone [@aroonvatanaporn2010]. Do resumo se tira a intenção: **o estreitamento foi produzido por um procedimento**, e não observado à toa.

**Diques na Holanda.** Erfan Hoseini, Marian Bosch-Rekveldt e Marcel Hertogh têm o conjunto mais próximo do que gostaríamos de ver. São 29 obras contra enchentes, com estimativas em três momentos antes da construção. A reserva para imprevistos caiu de 20,3% do custo na exploração para 17,7% no plano e 14,9% na contratação. O espalhamento entre projetos também caiu: o desvio foi de 6,7 para 4,6 pontos [@hoseini2020, p. 5]. É um cone, medido.

Só que o centro andou muito enquanto a faixa fechava. O custo total estimado mudou, entre o primeiro e o último momento, de −65% a +169%, conforme o projeto. Em 13 dos 28 casos, caiu [@hoseini2020, p. 6-9]. **A reserva inicial de uns 20% não cobria mudanças desse tamanho.** As equipes reduziram a margem declarada, e a realidade tinha passeado muito além dela.

::: limite Uma leitura cuidadosa desse estudo
O texto afirma que a parcela da reserva destinada ao "desconhecido desconhecido" cresceu entre a primeira e a última etapa. A tabela impressa mostra o contrário: de 81,4% para 72,5% [@hoseini2020, p. 10]. Não sabemos qual dos dois está certo, e por isso esta aula não usa essa conclusão. As fases terminam na contratação: o estudo não diz como ficou o custo final das obras.
:::

**Tamanho de software na Nasa.** George Mathew, Tim Menzies e Jairus Hihn reúnem um quadro pequeno e revelador: 14 projetos da agência, com o erro da estimativa de tamanho antes da análise e, de novo, antes da programação. Em 13 há os dois valores. Em **dez, o erro é idêntico nas duas etapas**. Em três, diminuiu; em um deles, de 206% para 10% [@mathew2016, p. 8]. Entre um momento e outro houve análise e projeto, e quase nenhuma estimativa se mexeu. O quadro não conta por quê: talvez ninguém tenha refeito a conta. De novo, a etapa passou e o número ficou.

O mesmo trabalho tem uma segunda lição. Os autores testaram quanto os erros de tamanho prejudicam a estimativa de esforço em modelos como o COCOMO, e acharam pouco: errar o tamanho em até 100% não mudou o erro do esforço de forma estatisticamente detectável, porque as outras incógnitas do modelo já erravam mais [@mathew2016, p. 1]. Muita energia vai para refinar a contagem do que será construído. Naqueles modelos, essa era a dúvida errada.

**Um satélite universitário.** Emily Clements acompanhou, em dissertação no MIT, a incerteza sobre a massa de um pequeno satélite. Uma medida de espalhamento caiu de 10,6 kg depois da revisão preliminar para 3,9 kg na revisão crítica [@clements2013, p. 57-58]. Entre as duas houve uma mudança completa de missão, porque a antena planejada não funcionaria. Depois dela, o item mais incerto passou a ser o chicote de cabos, em que ninguém tinha começado a pensar. Quando o protótipo foi montado, os cabos pesaram um terço do previsto [@clements2013, p. 58 e 93].

A dissertação também reúne o que se sabe do setor. Em um conjunto de 10 sistemas, a massa cresceu em média 43% ao longo do programa, e a orientação usual era reservar 30% [@clements2013, p. 51].

::: limite Os projetos que não aparecem nas contas
Quase todos esses números vêm de projetos que chegaram ao fim, ou pelo menos à etapa final do estudo. Os holandeses escolheram 29 entre 79 obras, as que tinham passado da fase anterior à construção e guardado documentos [@hoseini2020, p. 4]. Os 16 projetos de MacDonell e Shepperd estavam todos concluídos [@macdonell2003, p. 3]. Um projeto cancelado porque a faixa explodiu não tem "valor real" para comparar, e some da figura. É provável que os cones publicados sejam mais comportados do que os da vida. A inferência é desta aula: nenhum dos estudos mede o tamanho desse efeito.
:::

Junte tudo. A faixa **declarada** costuma encolher. A faixa **verdadeira** encolhe quando algo é resolvido. E o centro se move mais do que a faixa declarada previa. A primeira frase é sobre papéis; a segunda, sobre conhecimento; a terceira, sobre humildade.

## A refinaria que atravessou os portões sem as respostas
O Brasil tem um caso público, auditado e doloroso. A Petrobras tinha, nos anos 2000, um processo de aprovação em fases exatamente para fechar o cone: em cada portão, exige-se mais definição, e a diretoria pode continuar, adiar, refazer ou cancelar [@tcu2021, p. 8-9]. A refinaria Abreu e Lima, em Pernambuco, passou por ele.

| Portão | Custo estimado, em bilhões de dólares | O que não se sabia |
|---|---|---|
| 1, setembro de 2005 | 2,4 | as características da mistura de petróleos; os termos da sociedade com a estatal venezuelana |
| 2, dezembro de 2006 | 4,1 | a sociedade continuava indefinida |
| 3, novembro de 2009 | 13,4 | obras já contratadas sem projeto básico adequado |
| Durante a execução | 20,1 | |

```svg alt="Barras de custo estimado: 2,4, 4,1, 13,4 e 20,1 bilhões de dólares; uma linha amarela marca o teto de 6,08 no terceiro portão" legenda="A barra de 2009 passou muito do teto que o próprio processo da empresa admitia. O projeto seguiu. Valores do tribunal de contas (2021) e de Melo (2024)."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="60" y="176" width="50" height="20" rx="4" fill="#6aaeff"/><text x="85" y="168.32" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2,4</text><text x="85" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2005</text><rect x="142" y="162" width="50" height="34" rx="4" fill="#6aaeff"/><text x="167" y="154.38" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4,1</text><text x="167" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2006</text><rect x="224" y="86" width="50" height="110" rx="4" fill="#fb8b8b"/><text x="249" y="78.12" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">13,4</text><text x="249" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2009</text><rect x="306" y="31" width="50" height="165" rx="4" fill="#fb8b8b"/><text x="331" y="23.180000000000007" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">20,1</text><text x="331" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">depois</text><path d="M206 146H292" stroke="#facc15" stroke-width="4"/><text x="198" y="132.144" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">teto: 6,08</text><path d="M44 196H372" stroke="#94a3b8" stroke-width="2.5"/><text x="208" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">bilhões de dólares, a cada portão</text></svg>
```

O próprio processo previa uma faixa. O custo no terceiro portão poderia superar o do segundo em até 50%, algo como 6,08 bilhões. Veio 13,4 [@melo2024, p. 111]. A resposta tinha atravessado a parede do cone, e o projeto seguiu.

Leia o caso pela pergunta desta aula: *que dúvida estava aberta, e quem a respondeu?*

**A dúvida barata.** A refinaria processaria uma mistura de petróleo brasileiro e venezuelano. As análises de laboratório que mostraram que os dois não podiam ser misturados ficaram prontas no fim de 2007, depois do segundo portão. Obrigaram a incluir uma segunda unidade de destilação [@melo2024, p. 109]. Examinar amostras custa muito menos do que uma refinaria. Era o azulejo.

**A dúvida alheia.** Dois órgãos internos recomendaram que o dinheiro da fase seguinte dependesse da definição da sociedade [@melo2024, p. 115-116]. É a regra "decisão alheia: negocie ou não dependa". A recomendação não foi seguida, e a sócia saiu anos depois sem aportar nada [@melo2024, p. 114].

**A decisão que pulou o cone.** Em 2009, um plano de antecipação contratou obras com o projeto ainda conceitual. O tribunal de contas descreve a sequência como um empreendimento imaturo levado adiante, com premissas alteradas para que o indicador econômico ficasse positivo [@tcu2021, p. 10-12].

O caso também envolve corrupção, apurada em outros processos, e seria errado reduzi-lo a um problema de estimativa. O tribunal aponta condutas, e não falta de método. É justamente o que interessa: **havia portões, faixas e regras. O que faltou foi alguém poder dizer não.** Um cone desenhado na parede não segura uma decisão já tomada.

## O eleitor britânico e as quatrocentas prefeituras
O contraste vem de um projeto menor. O manual de serviços do governo britânico conta o caso do registro eleitoral on-line. A equipe percebeu que teria de se integrar aos sistemas de mais de 400 administrações locais. Se isso fosse impossível, o serviço não funcionaria. Foi nisso que ela trabalhou na fase inicial, em vez de começar pela tela [@govukalpha].

O mesmo manual manda fazer protótipos só complexos o bastante para testar a ideia, e avisa que o código da fase será jogado fora. A fase dura de 6 a 8 semanas, e é aceitável decidir ao fim dela que não vale continuar [@govukalpha].

São três regras que o cone não traz: escolha a suposição mais arriscada, gaste o mínimo para testá-la e aceite parar. O caso é contado pelo próprio governo e sem números de resultado. Vale como exemplo de ordem, e não como prova de sucesso.

## A borracha tem muitos donos
A primeira passada mostrou alguém trocando 36 por 24 em um slide. Ana Magazinius, Sofia Börjesson e Robert Feldt perguntaram a 15 profissionais de seis grandes empresas como isso acontece. Treze relataram alguma distorção de estimativa [@magazinius2012, p. 18].

O motivo mais citado para **reduzir** foi pressão da gestão, por 7 pessoas em 4 empresas; vender uma ideia veio em seguida, com 6 em 3. Para **aumentar**, foi esconder outras atividades dentro da estimativa, por 6 em 4 [@magazinius2012, p. 17]. São 15 entrevistas em empresas de um tipo só. Elas mostram que o fenômeno existe e como funciona, e não o quanto é comum.

O achado que merece ir para a parede é a simetria. A gestão corta porque supõe gordura. A equipe engorda porque sabe que haverá corte. **Cada lado reage ao outro, e a faixa verdadeira não é dita por ninguém.** Os autores separam com clareza duas mudanças: aprender algo novo é motivo legítimo para alterar uma estimativa; todo o resto é distorção [@magazinius2012, p. 3-4].

A separação dá um teste de uma pergunta para qualquer faixa que mudou: *o que ficamos sabendo entre a versão de ontem e a de hoje?* Se a resposta for um fato, houve aprendizado. Se for uma reunião, foi a borracha.

## Há projetos que precisam abrir antes de fechar
O funil tem uma suposição de forma: a incerteza começa no máximo e só desce. Em trabalho de criação, o caminho costuma ser outro. Tyson Browning descreve o desenvolvimento de produtos como um exercício de redução de incerteza e, no mesmo texto, lembra que as voltas são de dois tipos. Umas são planejadas, para refinar partes que dependem uma da outra. Outras são impostas por informação que chega tarde. As duas aumentam a incerteza do prazo [@browning1998, p. 1-3].

Um exemplo na creche. Na segunda semana, uma diretora conta que metade das famílias se inscreve por um grupo de mensagens, com a ajuda de uma vizinha, e nunca verá a tela. O projeto agora é outro, e a faixa cresce. No desenho do funil, isso aparece como fracasso. Na vida das famílias, foi a melhor notícia do mês: descobriu-se na segunda semana, e não na inauguração.

Uma equipe avaliada pela faixa que encolhe aprende a não fazer a pergunta que a aumentaria. **Se o gráfico só pode descer, alguém está segurando a caneta.** Um indicador mais saudável acompanha duas coisas: quantas dúvidas foram respondidas e quantas novas foram encontradas. No começo de um trabalho criativo, a segunda deveria ser alta. No fim, deveria ser quase zero. Se ela for zero desde o primeiro dia, isso não é sinal de segurança. É sinal de que ninguém perguntou.

## Quando investigar vira esconderijo
O erro oposto existe e recebe menos atenção. Uma equipe pode investigar para sempre. Há sempre mais uma dúvida, e estudar é mais seguro do que entregar.

A simulação das fichas mostrou o limite. Depois de 50 fichas, as 150 seguintes valiam menos de 2 mil reais para aquela decisão. Continuar seria comprar conforto. Sinais de que a investigação passou do ponto:

- ninguém consegue dizer que decisão depende do próximo resultado;
- os últimos dois testes confirmaram o que já se achava;
- a data da resposta foi adiada duas vezes;
- quem investiga é também quem seria cobrado pela entrega.

Há dúvidas que só a construção responde. A recepção descobre o que falta na tela quando a usa. Nesses casos, a melhor investigação é uma fatia pequena e verdadeira do sistema, nas mãos de quem vai usá-lo. O cone clássico, organizado em fases de papel, tem dificuldade para enxergar isso. McConnell trata projetos em ciclos curtos como uma sequência de cones pequenos, e reconhece o preço: perde-se a previsão de longo prazo sobre custo, prazo e escopo juntos [@mcconnell2008, p. 6].

## A promessa saiu antes da pergunta
Uma rede de hotéis, fictícia, vai trocar o sistema de reservas. Leia a história pelas datas.

**Fevereiro.** A equipe de Ester diz à chefia: "de 14 a 30 semanas, sem termos olhado os contratos com as agências". A chefia leva "a partir de 14" à diretoria.

**Março.** Em uma feira do setor, Baltazar, diretor comercial, promete a doze agências que elas venderão pelo sistema novo em 20 semanas. Ele não mentiu. O número que chegou até ele era 14, e ele ainda deu folga. A presidente aplaude no palco.

**Abril.** Quim, analista, passa uma semana lendo os 180 contratos. Descobre que 45, um em cada quatro, têm tarifa combinada à mão, que o sistema novo não aceita. A faixa passa a ser de 22 a 32 semanas. Ficou mais estreita, de 16 para 10 semanas de largura. E já não contém a promessa.

Este é o azulejo que ninguém queria quebrar. A equipe aprendeu, como a aula recomenda. A conta chega à mesa de quem não estava quando a dúvida foi apagada.

### Quem leva a notícia
Quim se oferece: foi ele quem achou. Ester hesita, com razão. Leslie John, Hayley Blunden e Heidi Liu fizeram onze experimentos sobre quem entrega má notícia. As pessoas passam a gostar menos de quem a traz, mesmo quando sabem que ele não tem culpa, e mais ainda quando a notícia é inesperada. Chegam a supor que ele queria aquilo [@john2019]. Quim, o mais novo da sala, pagaria por ter lido.

O mesmo estudo traz a saída. A antipatia diminui quando quem ouve percebe que a intenção do mensageiro é boa [@john2019]. Lemos o resumo. São situações montadas, e não uma relação de anos entre duas áreas.

Ester considera três formas.

- **Um relatório com cópia para todos.** Ninguém poderá dizer que não soube. Baltazar descobrirá junto com os subordinados, e vai se defender antes de pensar.
- **Ester e o chefe resolvem calados e correm.** Poupa a cena. Apaga a única informação nova do trimestre, e a equipe paga com noites uma promessa que não fez.
- **Ester e Quim vão a Baltazar antes de qualquer reunião, com a notícia e um caminho.**

Ela faz a terceira e começa pelo motivo: "Viemos hoje porque você ainda tem tempo de falar com as agências antes que elas façam planos. As 20 semanas não cabem para todos os contratos. Cabem, com boa chance, para 135 dos 180".

Baltazar fica bravo por uns minutos. Depois pergunta a Quim quais agências têm tarifa especial. Três das doze. A conversa mudou de "vocês me deixaram na mão" para "para quem eu ligo primeiro?".

### Quem prometeu é quem conversa com as agências
Aqui há uma decisão desconfortável. A área técnica poderia escrever às agências e explicar. Ester recusa: a promessa é de Baltazar, e só ele pode trocá-la por outra. Ela dá a folha, com as duas datas e o que foi descoberto. Ele dá a cara. E Ester aceita a parte dela em voz alta: a frase "a partir de 14" saiu da equipe sem o 30 ao lado, e ninguém reclamou quando a ponta sumiu. Como oferecer a troca às agências é assunto de [aula:renegociar], e a diferença entre prever e prometer, de [aula:estimativa].

**O preço da escolha.** Uma das três agências foi para a concorrência. O projeto passou a ter duas entregas, e manter o sistema antigo por mais dez semanas custa dinheiro. O comercial, que vivia de anunciar primeiro, terá de perguntar antes da próxima feira.

::: exercicio A notícia com destino
Você descobriu algo que torna impossível uma data que outra pessoa prometeu a clientes. Escreva as três primeiras frases da conversa com ela, em particular, e a frase em que você assume a sua parte. Diga também o que faria se ela respondesse: "não comente isso com ninguém".
:::
::: solucao
"Vim antes da reunião porque você ainda pode avisar os clientes. A data de junho não cabe: um em cada quatro contratos precisa de conferência manual. Consigo confirmar junho para os outros três quartos." A sua parte: "quando você perguntou, eu disse a data boa e não insisti na ruim". Ao pedido de silêncio: "Entendo que você queira contar do seu jeito. Preciso atualizar o plano até sexta. Você quer falar com a direção antes disso, ou vamos juntos?".

**Correção, de 0 a 5.** O motivo de ir vem primeiro e é útil a quem ouve (1). A notícia é um fato conferido, com número (1). Há algo que ainda pode ser cumprido (1). Assume uma parte real, sem teatro (1). Não aceita esconder, e oferece tempo e companhia (1).
:::

**Um degrau acima.** Quem é principal segue a faixa pelo caminho e vê onde ela perdeu a ponta: entre a equipe e a chefia, na hora de caber em um slide. Uma diretora olha para o próprio aplauso. A presidente elogiou no palco uma data que ninguém tinha conferido, e fez isso diante de todos os outros diretores. Eles aprenderam o que rende aplauso. A regra que falta é dela: data a cliente só sai com o nome de quem a estimou e a lista do que ainda não se sabe.

## Quem paga pela faixa larga, e quem paga pela estreita
Uma faixa pública distribui riscos. Vale ver para onde eles vão.

**As famílias.** Lurdes fala no rádio. Uma mãe que ouve "entre 25 e 36 semanas" precisa decidir hoje se aceita um emprego. A faixa honesta não resolve a vida dela; transfere a incerteza da prefeitura para quem tem menos margem. Dizer a verdade é necessário e não é suficiente. A prefeitura deveria perguntar o que pode oferecer enquanto não sabe: uma lista de espera com resposta garantida, um atendimento provisório.

**Quem trouxe a notícia.** Breno encontrou os erros, e o melhor cenário piorou sete semanas. Em muitos lugares, ele seria lembrado como a pessoa que atrasou o projeto. O cadastro já estava ruim quando ele chegou. Uma organização que confunde quem acha com quem causa fica, em pouco tempo, sem ninguém que procure.

**O fornecedor pequeno.** Contrato de preço fechado assinado na ponta larga do cone passa todo o risco a quem assina. Empresas grandes embutem a margem ou renegociam depois. As pequenas quebram. Assinar cedo e barato não eliminou a incerteza: escolheu quem a carrega.

**O cone como desculpa.** Há também o abuso do outro lado. "Estamos na ponta larga do cone" pode servir para nunca se comprometer. O antídoto é o mesmo das duas pontas: uma dúvida com nome, um dono e uma data. Uma faixa sem lista de dúvidas é só um pedido de paciência.

# agora
## Exercícios, da faixa à decisão

::: exercicio 1. Leia três faixas
Um time informa, em três meses seguidos, a faixa do prazo total: 10 a 40 semanas; 14 a 32; 20 a 28. No primeiro mês nada estava feito; no segundo, 6 semanas de trabalho tinham sido gastas; no terceiro, 14. (a) Calcule o fator entre as pontas do total em cada mês. (b) Calcule o fator do que falta. (c) O time aprendeu?
:::

::: solucao
(a) 40/10 = 4,0; 32/14 = 2,3; 28/20 = 1,4.
(b) O que falta: 10 a 40, fator 4,0; 8 a 26, fator 3,25; 6 a 14, fator 2,3.
(c) Sim, e menos do que o total sugere. O fator do total caiu de 4 para 1,4. O do restante caiu de 4 para 2,3. Boa parte do estreitamento veio de trabalho já feito. Para decidir se vale continuar, use a segunda sequência.
:::

::: exercicio 2. O que cada verbo resolve
Classifique em falta de conhecimento, acaso futuro ou decisão alheia, e diga se cabe investigar, reservar ou negociar: (a) o sistema antigo exporta em um formato aberto?; (b) choverá na semana da mudança?; (c) o sindicato aceitará o novo horário?; (d) os usuários vão entender a tela?; (e) o fornecedor vai falir?
:::

::: solucao
(a) Falta de conhecimento: exporte um arquivo hoje. (b) Acaso: reserve dias e tenha lona. (c) Decisão alheia: converse já, e desenhe um plano que funcione nos dois casos. (d) Falta de conhecimento, com uma condição: só se responde mostrando a tela a pessoas de verdade. (e) Mistura. A situação financeira de hoje é um fato e pode ser investigada. O que acontecerá em um ano é acaso, e pede cláusula de saída.
Se você hesitou em (e), acertou no principal. As categorias servem para dividir a dúvida em pedaços tratáveis, e não para etiquetá-la.
:::

::: exercicio 3. A investigação que não vale
Uma escola decide entre dois sistemas de notas. O sistema A custa 50 mil. O B custa 30 mil se a integração funcionar e 90 mil se não. A diretora dá 80% de chance de funcionar. (a) Qual opção tem menor custo esperado? (b) Quanto vale saber a verdade antes? (c) Um teste perfeito custa 9 mil. Compensa? (d) Com que chance o valor do teste é máximo?
:::

::: solucao
(a) B: 0,8 × 30 + 0,2 × 90 = 42 mil, contra 50.
(b) Sabendo, escolhe-se B quando funciona e A quando não: 0,8 × 30 + 0,2 × 50 = 34. O valor é 42 − 34 = 8 mil.
(c) Não, por mil reais. Um teste de 3 mil que acertasse quase sempre compensaria.
(d) Quando as duas opções empatam: 30p + 90(1−p) = 50, logo p = 2/3. Ali o valor é 50 − (2/3 × 30 + 1/3 × 50) = 13,3 mil.
A escola que está mais segura precisa menos do teste. Se a diretora admitir que os 80% são um chute e podem ser 65%, o teste de 9 mil passa a valer.
:::

::: exercicio 4. Demonstre que esperar não ajuda
Use o teorema da variância média para mostrar que uma "investigação" $Y$ independente de $X$ deixa a incerteza igual, para todo resultado, e não só na média. Depois dê um exemplo em que esperar ajuda, e diga por que ele não contradiz o resultado.
:::

::: solucao
Se $Y$ é independente de $X$, a distribuição de $X$ dado $Y = y$ é a própria distribuição de $X$, para todo $y$. Logo $\text{Var}(X \mid Y=y) = \text{Var}(X)$ sempre. O teorema confirma: $E[X \mid Y] = E[X]$ é constante, sua variância é zero, e a igualdade vale.
Esperar ajuda quando algo relacionado a $X$ se revela durante a espera: o fornecedor publica a documentação, a câmara vota. O calendário, nesse caso, traz um $Y$ que **não** é independente. O que informou foi a votação, e não as semanas. Quem espera deveria saber dizer qual é o $Y$.
:::

::: exercicio 5. A ordem dos testes
Um projeto tem quatro testes eliminatórios e independentes, com custo em dias e chance de reprovar: licença (10; 0,5), desempenho (4; 0,1), segurança (6; 0,3), acesso a dados (1; 0,05). Qual ordem gasta menos? Qual é o custo esperado? O que muda se a licença demorar 60 dias para sair, sem dar trabalho a ninguém?
:::

::: solucao
As razões são 20, 40, 20 e 20. Licença, segurança e acesso empatam; desempenho vai por último. Na ordem acesso, segurança, licença, desempenho: 1 + 0,95 × 6 + 0,95 × 0,7 × 10 + 0,95 × 0,7 × 0,5 × 4 = 1 + 5,7 + 6,65 + 1,33 = 14,7 dias. As outras ordens entre as três primeiras dão o mesmo valor.
Com 60 dias de espera e nenhum trabalho, a licença deve ser pedida **no primeiro dia**, em paralelo. O teorema supõe testes um de cada vez e custo em esforço. Quando o custo é calendário, inicie cedo o que espera por outros. É por isso que Aurora pediu o acesso na mesma semana das fichas.
:::

## Um caso de qualificação: o prazo do prefeito
::: exercicio 6. O comunicado
Uma cidade fictícia de 90 mil habitantes vai trocar o sistema de marcação de consultas. Você assessora a secretária de saúde. O material sobre a mesa:

- A equipe técnica informou, em janeiro, de 20 a 60 semanas. Em março, depois de oito semanas, informou de 30 a 50. Na ata de março há uma frase: "faixa reduzida a pedido do gabinete".
- Uma consultora entregou um gráfico em cone: "em março, a incerteza típica é de ±25%". A fonte citada é "literatura".
- Duas dúvidas abertas: 40% dos cadastros podem estar duplicados (ninguém contou); e o laboratório estadual ainda não disse se aceitará a integração.
- O prefeito quer anunciar 1º de outubro, daqui a 28 semanas, em um evento na sexta-feira.
- Um analista contou 60 cadastros por conta própria e achou 21 duplicados. O chefe pediu que ele não divulgasse "para não criar alarme".

Números inventados. A secretária pede: o que dizer ao prefeito, em uma página, e o que fazer até sexta.
:::

::: solucao Uma resposta defensável, comentada
**A faixa de março não é de março.** De 20–60 para 30–50, a pedido. Não há fato novo entre as duas. Volte à de janeiro e desconte o que foi feito em oito semanas, se alguém souber dizer. O fato de o limite de baixo ter **subido** de 20 para 30 pode conter informação. Pergunte à equipe por quê.

**O gráfico da consultora não se aplica.** Os ±25% correspondem, nos desenhos conhecidos, a um projeto com a interface já desenhada ou com o projeto detalhado. Aqui há um cadastro não contado e uma integração não aceita. A etapa se mede pelo que está resolvido, e não pelo mês.

**O dado do analista é o melhor da mesa.** São 21 em 60, ou 35%. A margem é de uns 12 pontos: entre 23% e 47%. Depende de como ele escolheu os 60; pergunte. O resultado apoia o temor da equipe. O pedido de silêncio é o achado mais grave da pasta. Agradeça a ele por escrito e inclua o número no comunicado interno.

**O que dizer ao prefeito.** "Outubro está dentro do possível e longe do provável. A faixa honesta de hoje vai de pouco antes de outubro até o meio do ano que vem. Duas respostas a mudam. Uma, a contagem dos cadastros, eu trago em duas semanas. A outra depende de um telefonema seu ao governo do estado." O prefeito quer anunciar algo; ofereça o que é verdade: o início da limpeza dos cadastros, com um número para o cidadão conferir os próprios dados. Isso informa a população **e** reduz a dúvida.

**Até sexta.** Sortear 200 cadastros (dois dias de duas pessoas). Pedir ao laboratório uma resposta por escrito, com data. Preparar o plano em que o laboratório diz não. Marcar a data em que a nova faixa será apresentada, com qualquer notícia.

**O preço.** O prefeito perde a manchete da data. A secretária gasta capital político. Se ele insistir em outubro, registre por escrito a faixa e as duas dúvidas, e peça a ele que assine a escolha. A decisão é dele. A previsão não.

**Outra resposta que se sustenta:** anunciar outubro para **uma** unidade de saúde, com os cadastros dela já limpos, e nenhuma data para o resto. Reduz o escopo em vez de apagar a faixa. É preferível se existir uma unidade pequena e disposta, e se o anúncio não esconder que é um piloto.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Faixa | Usa a de março | Desconfia da redução | Separa o que veio de fato e o que veio de pedido |
| Cone | Cita os ±25% | Diz que falta fonte | Mostra que a etapa depende do que está resolvido |
| Dado novo | Ignora | Usa os 35% | Dá a margem, pergunta pelo sorteio e protege quem contou |
| Recomendação | "Aguardar" | Contar e telefonar | Dá dono, data, preço e algo verdadeiro para anunciar |
| Poder | Não aparece | Nota a pressão | Registra quem decide e quem carrega o risco |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em contratos públicos de tecnologia no Brasil, a faixa do que falta encolhe entre o planejamento e a entrega, ou só a do total?

**Método.** Reúna de 20 a 30 contratos com pelo menos três versões de prazo ou custo publicadas, em portais de transparência e diários oficiais. Para cada versão, registre data, valor previsto, valor já executado e motivo declarado da mudança. Defina as regras de leitura antes de começar.

**Medidas.** Para cada versão, a razão entre o valor final e o previsto, sobre o total e sobre o restante. Compare o espalhamento das duas razões por etapa.

**Análise.** Gráfico das duas razões em escala logarítmica, por etapa, com intervalo para o desvio. Se só a primeira formar um cone, a hipótese do cone que se desenha sozinho ganha apoio.

**Ameaças.** Contratos cancelados não têm valor final, e são provavelmente os mais incertos: conte-os e diga quantos são. Aditivos podem ter escopo novo, e não erro de previsão. A execução publicada pode atrasar em relação à real.

**Ética.** Documentos públicos, sem nome de servidores no texto. O objetivo é o processo, e não a caça a culpados.

# lembrar
## O que está em disputa hoje
**Lei, meta ou retrato?** McConnell trata o cone como limite do que se consegue, e exige trabalho para alcançá-lo [@mcconnell2008]. O guia do governo dos Estados Unidos o descreve como efeito que ocorre conforme riscos se resolvem ou se realizam e os custos reais entram na conta [@gao2020, p. 23]. Little o contesta com dados [@little2006]. Os três podem estar olhando para coisas diferentes: o melhor caso, o total e a experiência de uma empresa. Enquanto cada gráfico não disser o que está dividido por quê, a discussão não termina.

**Medir a faixa ou medir a decisão?** Quase toda a literatura de estimativa busca faixas menores e mais certeiras. A análise de decisão responde que faixa menor não é um fim [@letier2014]. Um projeto pode ter uma faixa enorme e uma decisão óbvia, e o contrário. Se a segunda tradição estiver certa, boa parte do esforço de estimar é gasto no lugar errado.

**Fases ou ciclos?** O cone nasceu em um mundo de etapas, com requisitos antes de projeto. Equipes que entregam a cada duas semanas aprendem de outro jeito: pelo uso. Falta uma figura tão boa quanto a do cone para esse caso. Um candidato é a lista de dúvidas abertas, com a soma das larguras, atualizada a cada ciclo. Ela sobe quando se descobre algo, e uma subida é boa notícia no começo.

## Três perguntas abertas e como investigar cada uma
::: aberto Com que frequência uma investigação alarga a faixa?
**Por que está aberta:** Letier e colegas afirmam que o aumento acontece e o atribuem em geral a excesso de confiança inicial [@letier2014, p. 3]. Não encontramos, nesta busca, uma contagem em projetos reais.
**Método:** acompanhar 15 equipes por seis meses, anotando a faixa antes e depois de cada investigação planejada.
**Dado:** pares de faixas, com a data e o tipo da investigação.
**Ameaça:** quem sabe que é observado tende a mostrar faixas que encolhem.
**O que mudaria a conclusão:** se quase nenhuma faixa aumentar, as equipes podem estar investigando só o que já sabem, ou escondendo os aumentos.
:::

::: aberto Avisar cedo muda o que se faz?
**Por que está aberta:** no estudo de Leiden, quase metade das revisões veio depois do estouro, e um aviso aos 75% do consumo previu quase tão bem quanto um modelo estatístico [@pluutus2026, p. 3]. O trabalho mostra que o aviso acerta. Não testa se as equipes mudam de atitude ao recebê-lo.
**Método:** ligar o aviso em metade das equipes, sorteadas, durante um trimestre.
**Dado:** momento da revisão, conversa com o cliente, tamanho do estouro.
**Ameaça:** avisos demais são ignorados; registre quantos foram abertos.
**O que mudaria a conclusão:** se o aviso só antecipar a conversa sem reduzir o estouro, ele ainda pode valer, porque o cliente decide com tempo.
:::

::: aberto Como mostrar uma faixa sem que o olho escolha a linha?
**Por que está aberta:** Broad e colegas mostraram que a figura dos furacões é mal lida e pediram testes com o público antes de publicar [@broad2007, p. 651 e 663]. Para prazos de projeto, não encontramos teste equivalente.
**Método:** experimento com quatro versões da mesma previsão: só limites, limites com centro, vinte datas possíveis em pontos, frase com frequências.
**Dado:** a data que cada pessoa diz que "vai acontecer" e a decisão que toma.
**Ameaça:** participantes sem nada em jogo leem com mais calma do que uma diretoria.
**O que mudaria a conclusão:** se nenhuma versão evitar a escolha do centro, a saída é deixar de comunicar datas e comunicar compromissos com condição.
:::

## Leve isto para a segunda-feira
Quando alguém pedir uma faixa menor, leve seis perguntas:

1. Qual é a dúvida mais larga, e ela é falta de conhecimento, acaso ou decisão de outra pessoa?
2. O que faríamos diferente se soubéssemos a resposta?
3. Quanto custa a versão mais barata dessa resposta? Vinte fichas já seriam suficientes?
4. Quem responde, e em que dia voltamos a conversar com qualquer notícia?
5. A faixa que estamos mostrando é do total ou do que falta?
6. O que ficamos sabendo desde a última versão?

**Quando não usar.** Em um trabalho pequeno e reversível, faça e veja. Quando existe histórico de trabalhos parecidos, o seu próprio registro vale mais do que qualquer cone de livro. Quando a data é fixa e o que varia é o conteúdo, a faixa interessante é a do que cabe até lá, e a conversa é a de [aula:renegociar]. E não mostre o desenho do cone para acalmar uma sala. Ele promete um futuro mais claro, e quem precisa cumprir a promessa é a lista de dúvidas.
